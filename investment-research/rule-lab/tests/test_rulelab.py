"""Unit tests on synthetic bars: no network. Run: ../.venv/bin/python -m unittest discover -s tests"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rulelab import engine, gate, kalshi, paper, rules, watch  # noqa: E402
from rulelab.engine import Signal  # noqa: E402


def bars(start, closes, freq="1h"):
    idx = pd.date_range(start, periods=len(closes), freq=freq, tz="UTC")
    c = pd.Series(closes, index=idx, dtype=float)
    o = c.shift(1).fillna(c.iloc[0])
    return pd.DataFrame({"open": o, "high": np.maximum(o, c), "low": np.minimum(o, c), "close": c, "volume": 1.0})


class EngineTest(unittest.TestCase):
    def test_trade_return_and_costs(self):
        b = bars("2026-01-05", [100, 100, 110, 110, 110])
        s = Signal("X", "BTCUSDT", +1, b.index[1], b.index[3])
        t = engine.to_trades([s], {("BTCUSDT", "1h"): b}, set())
        self.assertAlmostEqual(t["gross"][0], 0.10)
        self.assertAlmostEqual(t["net"][0], 0.10 - 2 * (engine.FEE + engine.SLIP_CRYPTO))

    def test_short_and_tradfi_cost(self):
        b = bars("2026-01-05", [100, 100, 90, 90])
        s = Signal("X", "MUUSDT", -1, b.index[1], b.index[3])
        t = engine.to_trades([s], {("MUUSDT", "1h"): b}, {"MUUSDT"})
        self.assertAlmostEqual(t["gross"][0], 0.10)
        self.assertAlmostEqual(t["net"][0], 0.10 - 2 * (engine.FEE + engine.SLIP_TRADFI))

    def test_unfinished_trade_is_excluded(self):
        b = bars("2026-01-05", [100, 100, 100])
        s = Signal("X", "BTCUSDT", +1, b.index[1], b.index[-1] + pd.Timedelta(hours=5))
        self.assertEqual(len(engine.to_trades([s], {("BTCUSDT", "1h"): b}, set())), 0)

    def test_pair_is_one_trade(self):
        b1, b2 = bars("2026-01-05", [100, 100, 110, 110]), bars("2026-01-05", [50, 50, 50, 50])
        legs = [Signal("P", "A", +1, b1.index[1], b1.index[3], group="g"),
                Signal("P", "B", -1, b1.index[1], b1.index[3], group="g")]
        t = engine.to_trades(legs, {("A", "1h"): b1, ("B", "1h"): b2}, set())
        self.assertEqual(len(t), 1)
        self.assertAlmostEqual(t["gross"][0], 0.05)

    def test_no_overlap(self):
        t0 = pd.Timestamp("2026-01-05", tz="UTC")
        h = pd.Timedelta(hours=1)
        sig = [Signal("X", "A", 1, t0, t0 + 5 * h), Signal("X", "A", 1, t0 + 2 * h, t0 + 7 * h),
               Signal("X", "A", 1, t0 + 5 * h, t0 + 9 * h), Signal("X", "B", 1, t0 + h, t0 + 3 * h)]
        self.assertEqual(len(engine.no_overlap(sig)), 3)

    def test_excess_removes_drift(self):
        b = bars("2026-01-05", [100 * 1.01 ** i for i in range(50)])  # +1% every bar, no skill needed
        s = Signal("X", "BTCUSDT", +1, b.index[5], b.index[10])
        t = engine.to_trades([s], {("BTCUSDT", "1h"): b}, set())
        self.assertGreater(t["net"][0], 0.04)
        self.assertLess(t["excess"][0], 0)  # costs only: the rule added nothing over holding

    def test_verdict(self):
        mk = lambda r: pd.DataFrame({"gross": r, "net": r, "excess": r, "entry": pd.date_range("2026-01-01", periods=len(r), tz="UTC")})
        self.assertEqual(engine.verdict(engine.stats(mk([0.01] * 10))), "样本不足")
        self.assertEqual(engine.verdict(engine.stats(mk([0.01] * 40))), "通过")
        self.assertEqual(engine.verdict(engine.stats(mk([0.03] * 20 + [-0.01] * 20))), "不通过")
        self.assertEqual(engine.verdict(engine.stats(mk([-0.01] * 40))), "不通过")


class RulesTest(unittest.TestCase):
    def test_sharp_drop_enters_next_bar_no_lookahead(self):
        b = bars("2026-01-05", [100] * 5 + [95] + [96] * 30)
        sig = rules.sharp_drop(b, "BTCUSDT")
        self.assertEqual(len(sig), 1)
        self.assertEqual(sig[0].entry, b.index[6])  # the bar after the drop
        self.assertEqual(sig[0].exit, b.index[6] + pd.Timedelta(hours=24))
        self.assertEqual(sig[0].side, 1)

    def test_grind_excludes_sharp_days(self):
        slow = bars("2026-01-05", [100 * 0.997 ** i for i in range(40)])
        self.assertTrue(rules.grind_down(slow, "BTCUSDT"))
        sharp = bars("2026-01-05", [100] * 10 + [93] * 30)
        self.assertFalse(rules.grind_down(sharp, "BTCUSDT"))

    def test_weekend_dislocation_fades_and_exits_monday(self):
        # Fri 2026-07-10. Flat at 100 through the cash close, wick to 106 on Saturday.
        idx = pd.date_range("2026-07-09", "2026-07-14", freq="1h", tz="UTC")
        c = pd.Series(100.0, index=idx)
        c[pd.Timestamp("2026-07-11 12:00", tz="UTC"):pd.Timestamp("2026-07-11 14:00", tz="UTC")] = 106.0
        b = pd.DataFrame({"open": c, "high": c, "low": c, "close": c, "volume": 1.0})
        sig = rules.weekend_dislocation(b, "MUUSDT")
        self.assertEqual(len(sig), 1)
        self.assertEqual(sig[0].side, -1)
        self.assertEqual(sig[0].entry, pd.Timestamp("2026-07-11 13:00", tz="UTC"))
        self.assertEqual(sig[0].exit, pd.Timestamp("2026-07-13 14:00", tz="UTC"))  # Mon 10:00 EDT

    def test_weekend_dislocation_ignores_weekday_moves(self):
        idx = pd.date_range("2026-07-06", "2026-07-10 18:00", freq="1h", tz="UTC")
        c = pd.Series(100.0, index=idx)
        c.iloc[30:] = 110.0
        b = pd.DataFrame({"open": c, "high": c, "low": c, "close": c, "volume": 1.0})
        self.assertEqual(rules.weekend_dislocation(b, "MUUSDT"), [])

    def test_green_streak_fires_once_per_run(self):
        b = bars("2026-01-05", list(range(100, 112)), freq="4h")
        self.assertEqual(len(rules.green_streak(b, "BTCUSDT", k=6)), 1)

    def test_breakout_needs_new_high(self):
        b = bars("2026-01-01", [100] * 70 + [101] + [100] * 10, freq="1D")
        sig = rules.breakout(b, "BTCUSDT", bull_only=False)
        self.assertEqual(len(sig), 1)
        self.assertEqual(sig[0].entry, b.index[71])

    def test_premium_pair_has_two_opposite_legs(self):
        n = 120
        us = bars("2026-08-03", [100.0] * 100 + [108.0] * (n - 100))
        kr = bars("2026-08-03", [100.0] * n)
        sig = rules.kr_us_premium(us, kr)
        self.assertEqual(len(sig) % 2, 0)
        self.assertGreaterEqual(len(sig), 2)
        self.assertEqual(sig[0].side, -1)  # short the rich leg
        self.assertEqual(sig[1].side, +1)
        self.assertEqual(sig[0].exit.hour, 1)
        self.assertGreaterEqual(sig[0].exit - sig[0].entry, pd.Timedelta(hours=2))


class DataTest(unittest.TestCase):
    def test_get_retries_network_errors(self):
        from unittest import mock
        import requests
        from rulelab import data
        ok = mock.Mock(status_code=200, json=lambda: [1])
        with mock.patch.object(data._session, "get", side_effect=[requests.exceptions.SSLError("eof"),
                                                                    requests.exceptions.ReadTimeout("slow"), ok]) as g, \
                mock.patch.object(data.time, "sleep"):
            self.assertEqual(data._get("/x", {}), [1])
            self.assertEqual(g.call_count, 3)

    def test_get_gives_up_after_five(self):
        from unittest import mock
        import requests
        from rulelab import data
        with mock.patch.object(data._session, "get", side_effect=requests.exceptions.ConnectionError("down")) as g, \
                mock.patch.object(data.time, "sleep"):
            with self.assertRaises(requests.exceptions.ConnectionError):
                data._get("/x", {})
            self.assertEqual(g.call_count, 5)


class WatchTest(unittest.TestCase):
    def _px(self, closes, vols=None):
        idx = pd.bdate_range("2026-11-19", periods=len(closes))
        c = pd.Series(closes, index=idx, dtype=float)
        return pd.DataFrame({"High": c * 1.02, "Low": c * 0.98, "Close": c, "Volume": vols or [100.0] * len(closes)})

    def test_summarize_changes_and_range(self):
        s = watch.summarize(self._px([100, 90, 80, 85, 90, 95, 110], vols=[100, 100, 100, 100, 100, 100, 300]))
        self.assertAlmostEqual(s["d1"], 110 / 95 - 1)
        self.assertAlmostEqual(s["d5"], 110 / 90 - 1)
        self.assertAlmostEqual(s["hi"], 112.2)
        self.assertAlmostEqual(s["lo"], 78.4)
        self.assertAlmostEqual(s["vol_ratio"], 3.0)

    def test_summarize_short_history(self):
        self.assertIsNone(watch.summarize(pd.DataFrame(columns=watch.COLS)))
        s = watch.summarize(self._px([50]))
        self.assertIsNone(s["d1"])
        self.assertIsNone(s["d5"])
        self.assertIsNone(s["vol_ratio"])

    def test_section_renders_without_files_and_flags_stale_and_price_condition(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = watch.CACHE, watch.WATCH_DIR
            watch.CACHE, watch.WATCH_DIR = Path(tmp) / "c", Path(tmp) / "w"
            try:
                now = pd.Timestamp("2026-12-10 03:00", tz="UTC")
                page = watch.section("ZZZ", "Nobody", now, refresh=False)
                self.assertIn("还没有检查记录", page)
                self.assertIn("还没有行情数据", page)
                watch.CACHE.mkdir()
                watch.WATCH_DIR.mkdir()
                self._px([100, 60]).to_csv(watch.CACHE / "watch_ZZZ.csv")
                (watch.WATCH_DIR / "zzz.json").write_text(
                    '{"updated": "2026-12-01", "headline": "<b>x</b>", "dates": [{"date": "2026-12-15", "what": "d"}],'
                    ' "conditions": [{"what": "p", "px_below": 65}], "news": [{"text": "n", "url": "javascript:alert(1)"}]}')
                page = watch.section("ZZZ", "Nobody", now, refresh=False)
                self.assertIn("已 9 天没更新", page)
                self.assertIn("还有 5 天", page)
                self.assertIn("已到：现价 $60.00", page)
                self.assertNotIn("<b>x</b>", page)
                self.assertNotIn("javascript:", page)
            finally:
                watch.CACHE, watch.WATCH_DIR = old

    def test_sync_takes_only_strictly_newer_remote_and_survives_failure(self):
        from unittest import mock
        import subprocess as sp
        with tempfile.TemporaryDirectory() as tmp:
            old = watch.WATCH_DIR
            watch.WATCH_DIR = Path(tmp)
            try:
                (Path(tmp) / "zzz.json").write_text('{"updated": "2026-12-02", "headline": "local"}')

                def fake(remote):
                    def run(cmd, **kw):
                        return sp.CompletedProcess(cmd, 0, stdout=remote, stderr="")
                    return run
                with mock.patch.object(watch.subprocess, "run", fake('{"updated": "2026-12-02", "headline": "same day"}')):
                    self.assertFalse(watch.sync_check("ZZZ"))
                with mock.patch.object(watch.subprocess, "run", fake('{"updated": "2026-12-03", "headline": "newer"}')):
                    self.assertTrue(watch.sync_check("ZZZ"))
                self.assertEqual(watch.load_check("ZZZ")["headline"], "newer")
                with mock.patch.object(watch.subprocess, "run", fake("not json")):
                    self.assertFalse(watch.sync_check("ZZZ"))
                with mock.patch.object(watch.subprocess, "run", side_effect=sp.TimeoutExpired("git", 1)):
                    self.assertFalse(watch.sync_check("ZZZ"))
                self.assertEqual(watch.load_check("ZZZ")["headline"], "newer")
            finally:
                watch.WATCH_DIR = old


class PaperTest(unittest.TestCase):
    def test_open_then_close_updates_equity(self):
        with tempfile.TemporaryDirectory() as tmp:
            paper.STATE_DIR = Path(tmp)
            paper.STATE, paper.JOURNAL = Path(tmp) / "paper.json", Path(tmp) / "journal.csv"
            b = bars("2026-01-05", [100, 100, 100, 110, 110, 110])
            d = {("BTCUSDT", "1h"): b}
            s = Signal("X", "BTCUSDT", +1, b.index[2], b.index[4])
            old = Signal("X", "BTCUSDT", +1, b.index[0], b.index[1])
            r = paper.run_once([old, s], d, now=b.index[1])  # account starts here; nothing yet
            self.assertEqual((r["opened"], r["closed"]), (0, 0))
            r = paper.run_once([old, s], d, now=b.index[2])
            self.assertEqual((r["opened"], r["open"]), (1, 1))
            r = paper.run_once([old, s], d, now=b.index[2])  # idempotent
            self.assertEqual(r["opened"], 0)
            r = paper.run_once([old, s], d, now=b.index[5])
            self.assertEqual((r["closed"], r["open"]), (1, 0))
            c = engine.FEE + engine.SLIP_CRYPTO  # entry fee on 10 notional, exit fee on the 11 it became
            self.assertAlmostEqual(r["equity"], 100 + 10 * 0.10 - 10 * c - 11 * c, places=6)
            self.assertAlmostEqual(r["cash"], r["equity"], places=9)

    # --- accounting version 2 (2026-12-02, after the Codex review) ---

    @staticmethod
    def _done(data, now):
        """What the loader would return at `now`: finished bars only."""
        return {k: df[df.index + pd.Timedelta(k[1]) <= now] for k, df in data.items()}

    def _walk(self, start, n, seed, freq="1h"):
        rng = np.random.default_rng(seed)
        idx = pd.date_range(start, periods=n, freq=freq, tz="UTC")
        c = pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.01, n))), index=idx)
        o = c.shift(1).fillna(100.0)
        return pd.DataFrame({"open": o, "high": np.maximum(o, c), "low": np.minimum(o, c), "close": c, "volume": 1.0})

    def _run(self, tmp, name, signals, data, times):
        paper.use(Path(tmp) / name)
        res = None
        for now in times:
            res = paper.run_once(signals, self._done(data, now), now=now)
        j = pd.read_csv(paper.JOURNAL) if paper.JOURNAL.exists() else pd.DataFrame()
        return res, j

    def test_fee_at_entry_and_unrealized_loss_in_net_value(self):
        with tempfile.TemporaryDirectory() as tmp:
            b = bars("2026-01-05", [100, 100, 100, 100, 80, 80, 80, 80, 80, 80])
            d = {("BTCUSDT", "1h"): b}
            s = Signal("X", "BTCUSDT", +1, b.index[2], b.index[9])
            paper.use(Path(tmp) / "a")
            paper.run_once([s], d, now=b.index[1])
            r = paper.run_once([s], self._done(d, b.index[3]), now=b.index[3])  # filled at 100, still flat
            self.assertEqual(r["open"], 1)
            self.assertAlmostEqual(r["cash"], 99.99, places=9)
            self.assertAlmostEqual(r["equity"], 99.99, places=9)
            r = paper.run_once([s], self._done(d, b.index[6]), now=b.index[6])  # marked at 80
            self.assertAlmostEqual(r["unrealized"], -2.0, places=9)
            self.assertAlmostEqual(r["equity"], 97.99, places=9)

    def test_new_position_is_sized_on_net_value(self):
        with tempfile.TemporaryDirectory() as tmp:
            b = bars("2026-01-05", [100, 100, 100, 50, 50, 50, 50, 50, 50, 50, 50, 50])
            d = {("BTCUSDT", "1h"): b}
            first = Signal("X", "BTCUSDT", +1, b.index[2], b.index[11])
            second = Signal("Y", "BTCUSDT", +1, b.index[6], b.index[11])
            paper.use(Path(tmp) / "a")
            paper.run_once([first, second], d, now=b.index[1])
            paper.run_once([first, second], self._done(d, b.index[8]), now=b.index[8])
            st = json.loads(paper.STATE.read_text())
            nv = 100 - 10 * (engine.FEE + engine.SLIP_CRYPTO) - 5  # cash after the first fee, minus the 50% loss on 10
            self.assertAlmostEqual(st["open"][second.key]["notional"], nv * paper.FRACTION, places=9)

    def test_ledger_is_the_same_however_often_the_account_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            h = self._walk("2026-01-05", 24 * 30, 1)
            day = h.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"})
            d = {("BTCUSDT", "1h"): h, ("BTCUSDT", "1d"): day, ("MUUSDT", "1h"): self._walk("2026-01-05", 24 * 30, 2)}
            sig = [Signal("SEQ", "BTCUSDT", +1, h.index[30 + 10 * i], h.index[35 + 10 * i]) for i in range(14)]
            sig += [Signal("DAY", "BTCUSDT", +1, day.index[3], day.index[8], "1d"),
                    Signal("DAY", "BTCUSDT", -1, day.index[9], day.index[14], "1d")]
            # hourly entries that land in the day after a daily exit, before that exit's bar has finished
            sig += [Signal("MU", "MUUSDT", -1, day.index[8] + pd.Timedelta(hours=k), day.index[8] + pd.Timedelta(hours=k + 9))
                    for k in (3, 7, 26)]
            sig += [Signal("MU", "MUUSDT", -1, h.index[40 + 37 * i], h.index[70 + 37 * i]) for i in range(8)]
            self.assertEqual(len({x.key for x in sig}), len(sig))
            t0, end = h.index[5], h.index[24 * 25]
            hours = list(pd.date_range(t0, end, freq="1h"))
            runs = {"hourly": hours, "every7h": [t0] + hours[7::7] + [end], "oneshot": [t0, end],
                    "restart": [t0] + hours[1:200] + [hours[199]] + [end]}  # a repeated run, then a long gap
            out = {name: self._run(tmp, name, sig, d, times) for name, times in runs.items()}
            ref, jref = out["hourly"]
            self.assertGreaterEqual(int((jref["action"] == "open").sum()), 20)
            self.assertEqual(jref.duplicated(["action", "rule", "symbol", "time"]).sum(), 0)
            for name, (res, j) in out.items():
                pd.testing.assert_frame_equal(j, jref, obj=name)
                self.assertAlmostEqual(res["cash"], ref["cash"], places=9, msg=name)
                self.assertAlmostEqual(res["equity"], ref["equity"], places=9, msg=name)
                self.assertEqual(res["open"], ref["open"], msg=name)

    def test_version_1_state_is_carried_over(self):
        with tempfile.TemporaryDirectory() as tmp:
            paper.use(Path(tmp))
            paper.STATE.write_text(json.dumps({"equity": 100.0, "started": "2026-01-05T00:00:00+00:00",
                                               "last_run": None, "open": {}, "seen": []}))
            b = bars("2026-01-05", [100] * 6)
            r = paper.run_once([], {("BTCUSDT", "1h"): b}, now=b.index[3])
            st = json.loads(paper.STATE.read_text())
            self.assertEqual((st["version"], st["cash"], r["equity"]), (2, 100.0, 100.0))


class GateTest(unittest.TestCase):
    """The event gate (v3). Synthetic log rows only: no network."""

    T = pd.Timestamp("2026-12-10 07:00", tz="UTC")

    def log(self, rows):
        df = pd.DataFrame(rows, columns=gate.SNAP_COLS)
        df["time"] = pd.to_datetime(df["time"], utc=True)
        return df

    def two_snaps(self, old, new, sym="NVDAUSDT", t1="2026-12-10 06:05", t0="2026-12-09 06:05"):
        return self.log([[t0, sym, "_ok", None, None, ""], [t0, sym, "m1", old, 90000, "NVIDIA files 10-Q"],
                         [t1, sym, "_ok", None, None, ""], [t1, sym, "m1", new, 90000, "NVIDIA files 10-Q"]])

    def test_qualifying_keeps_only_liquid_open_event_markets_about_the_name(self):
        ev = lambda title, vol, q, closed=False: {"title": title, "volume": vol, "closed": closed, "markets": [
            {"id": 1, "question": q, "outcomePrices": "[\"0.4\", \"0.6\"]", "closed": False}]}
        events = [ev("Nvidia files its Q3 10-Q by...?", 44000, "December 9"),
                  ev("What will NVIDIA (NVDA) hit in December?", 900000, "↓ $120"),   # price-derived
                  ev("NVIDIA restatement?", 9000, "by March 31"),                      # too thin
                  ev("Will Micron beat earnings?", 80000, "Yes"),                      # another name
                  ev("NVIDIA CEO out?", 500000, "by June", closed=True)]               # closed
        rows = gate.qualifying(events, gate.KEYWORDS["NVDAUSDT"][0][1])
        self.assertEqual([r["title"] for r in rows], ["Nvidia files its Q3 10-Q by...? | December 9"])
        self.assertEqual(rows[0]["price"], 0.4)

    def test_fires_on_a_ten_point_move_and_not_on_less(self):
        self.assertEqual(gate.news_live(self.two_snaps(0.70, 0.55), "NVDAUSDT", self.T)[0], True)
        self.assertEqual(gate.news_live(self.two_snaps(0.70, 0.61), "NVDAUSDT", self.T)[0], False)
        self.assertEqual(gate.news_live(self.two_snaps(0.70, 0.55), "MUUSDT", self.T)[0], None)  # other symbol

    def test_unknown_without_a_fresh_snapshot_or_a_baseline(self):
        stale = self.two_snaps(0.70, 0.40, t1="2026-12-10 03:00", t0="2026-12-09 03:00")
        self.assertIsNone(gate.news_live(stale, "NVDAUSDT", self.T)[0])                # newest is 4h old
        no_base = self.two_snaps(0.70, 0.40, t0="2026-12-09 20:00")                    # baseline only 10h back
        self.assertIsNone(gate.news_live(no_base, "NVDAUSDT", self.T)[0])
        self.assertIsNone(gate.news_live(self.log([]), "NVDAUSDT", self.T)[0])

    def test_rows_stamped_after_the_entry_are_ignored(self):
        log = self.two_snaps(0.70, 0.69)
        late = self.log([["2026-12-10 07:05", "NVDAUSDT", "_ok", None, None, ""],
                         ["2026-12-10 07:05", "NVDAUSDT", "m1", 0.20, 90000, "NVIDIA files 10-Q"]])
        self.assertEqual(gate.news_live(pd.concat([log, late]), "NVDAUSDT", self.T)[0], False)

    def test_apply_relabels_blocks_and_remembers(self):
        fade = Signal("R01", "NVDAUSDT", 1, self.T, self.T + pd.Timedelta(hours=8))
        dip = Signal("R02a", "BTCUSDT", 1, self.T, self.T + pd.Timedelta(hours=24))
        trend = Signal("R04", "BTCUSDT", 1, self.T, self.T + pd.Timedelta(days=5), interval="1d")
        log = pd.concat([self.two_snaps(0.70, 0.50), self.two_snaps(0.30, 0.32, sym="BTCUSDT")])
        now = self.T + pd.Timedelta(hours=1)
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "gate.csv"
            out = gate.apply([fade, dip, trend], log, now, f)
            self.assertEqual(sorted((s.rule, s.symbol) for s in out), [("R04", "BTCUSDT"), ("R12", "BTCUSDT")])
            dec = pd.read_csv(f)
            self.assertEqual(dict(zip(dec["rule"], dec["decision"])), {"R01": "block", "R02a": "pass"})
            # the log has since been pruned: the block must survive, and nothing is written twice
            again = gate.apply([fade, dip, trend], self.log([]), now + pd.Timedelta(days=30), f)
            self.assertEqual(sorted(s.rule for s in again), ["R04", "R12"])
            self.assertEqual(len(pd.read_csv(f)), 2)

    def test_unknown_passes_and_is_not_recorded(self):
        fade = Signal("R01", "NVDAUSDT", 1, self.T, self.T + pd.Timedelta(hours=8))
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "gate.csv"
            out = gate.apply([fade], self.log([]), self.T + pd.Timedelta(hours=1), f)
            self.assertEqual([s.rule for s in out], ["R11"])
            self.assertFalse(f.exists())

    def test_a_pair_is_blocked_when_either_leg_has_news(self):
        g = f"R03|{self.T.isoformat()}"
        legs = [Signal("R03", "SKHYUSDT", -1, self.T, self.T + pd.Timedelta(hours=18), group=g),
                Signal("R03", "SKHYNIXUSDT", 1, self.T, self.T + pd.Timedelta(hours=18), group=g)]
        log = pd.concat([self.two_snaps(0.5, 0.5, sym="SKHYUSDT"), self.two_snaps(0.5, 0.8, sym="SKHYNIXUSDT")])
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(gate.apply(legs, log, self.T + pd.Timedelta(hours=1), Path(d) / "g.csv"), [])
        quiet = pd.concat([self.two_snaps(0.5, 0.5, sym="SKHYUSDT"), self.two_snaps(0.5, 0.52, sym="SKHYNIXUSDT")])
        with tempfile.TemporaryDirectory() as d:
            out = gate.apply(legs, quiet, self.T + pd.Timedelta(hours=1), Path(d) / "g.csv")
            self.assertEqual({s.rule for s in out}, {"R13"})
            self.assertEqual(len({s.group for s in out}), 1)
            self.assertTrue(out[0].group.startswith("R13|"))

    def test_snapshot_survives_a_dead_network_and_round_trips(self):
        saved = gate._search, gate.PM_DIR, gate.SNAP
        try:
            with tempfile.TemporaryDirectory() as d:
                gate.PM_DIR, gate.SNAP = Path(d), Path(d) / "snapshots.csv"

                def dead(q):
                    raise RuntimeError("offline")
                gate._search = dead
                self.assertEqual(gate.snapshot(self.T, ["NVDAUSDT"]), 0)
                self.assertFalse(gate.SNAP.exists())
                gate._search = lambda q: [{"title": "NVIDIA files its 10-Q by...?", "volume": 50000, "closed": False,
                                           "markets": [{"id": 7, "question": "December 9", "closed": False,
                                                        "outcomePrices": "[\"0.69\", \"0.31\"]"}]}]
                self.assertEqual(gate.snapshot(self.T - pd.Timedelta(hours=25), ["NVDAUSDT"]), 1)
                gate._search = lambda q: [{"title": "NVIDIA files its 10-Q by...?", "volume": 50000, "closed": False,
                                           "markets": [{"id": 7, "question": "December 9", "closed": False,
                                                        "outcomePrices": "[\"0.30\", \"0.70\"]"}]}]
                self.assertEqual(gate.snapshot(self.T - pd.Timedelta(minutes=55), ["NVDAUSDT"]), 1)
                fired, change, title = gate.news_live(gate.load_log(), "NVDAUSDT", self.T)
                self.assertTrue(fired)
                self.assertAlmostEqual(change, -0.39)
                # rows older than KEEP_DAYS are dropped on the next write
                self.assertEqual(gate.snapshot(self.T + pd.Timedelta(days=gate.KEEP_DAYS + 2), ["NVDAUSDT"]), 1)
                self.assertEqual(gate.load_log()["time"].nunique(), 1)
        finally:
            gate._search, gate.PM_DIR, gate.SNAP = saved


class KalshiTest(unittest.TestCase):
    """Kalshi as the gate's feed (v4). No network."""

    T = pd.Timestamp("2026-12-10 07:00", tz="UTC")

    def mkt(self, ticker, bid, ask, vol, title="When will NVIDIA file its 10-Q?", sub="Before Dec 16"):
        return {"ticker": ticker, "yes_bid_dollars": bid, "yes_ask_dollars": ask, "volume_fp": vol,
                "title": title, "yes_sub_title": sub}

    def test_match_events_maps_names_and_drops_price_wrappers_and_whole_categories(self):
        ev = lambda series, title, cat="Financials": {"series_ticker": series, "title": title, "category": cat}
        got = kalshi.match_events([
            ev("KXJENSENOUT", "Jensen out as NVIDIA CEO?"),
            ev("KXCOMPANYACTIONMERGER", "When will Tesla and SpaceX merge?"),
            ev("KXBTCEVENT", "Bitcoin at 9:30am ET · US CPI", "Crypto"),          # a price at a clock time
            ev("KXHUANGNW", "Jensen Huang's net worth on Dec 31, 2026"),          # a price in disguise
            ev("KXEARNINGSMENTIONNVDA", "What will NVIDIA say during their next earnings call?", "Mentions"),
            ev("KXMICRONESIAPRES", "Micronesian presidential election winner?", "Elections"),
            ev("KXFEDDECISION", "Fed decision in Jan 2027?", "Economics")])
        self.assertEqual(got, {"NVDAUSDT": ["KXJENSENOUT"], "TSLAUSDT": ["KXCOMPANYACTIONMERGER"],
                               "SPCXUSDT": ["KXCOMPANYACTIONMERGER"],
                               "QQQUSDT": ["KXFEDDECISION"], "SPYUSDT": ["KXFEDDECISION"]})

    def test_qualifying_uses_the_midpoint_of_a_tight_two_sided_quote(self):
        rows = kalshi.qualifying([
            self.mkt("A", "0.6000", "0.6400", "52000.00"),
            self.mkt("B", "0.5700", "0.7000", "52000.00"),     # spread 0.13
            self.mkt("C", "0.6000", "0.6400", "1196.35"),      # too few contracts
            self.mkt("D", "0.0000", "0.0100", "52000.00"),     # no bid
            self.mkt("E", "0.4000", "0.4200", "900000", title="Fed funds rate after Jan 2027 meeting?", sub="Above 4.50%"),
            self.mkt("F", None, "0.4200", "900000")])
        self.assertEqual([(r["market"], r["price"]) for r in rows], [("A", 0.62)])

    def with_tmp(self, fn):
        saved = kalshi.SNAP, kalshi.UNIVERSE, kalshi._series_markets, kalshi._get
        try:
            with tempfile.TemporaryDirectory() as d:
                kalshi.SNAP, kalshi.UNIVERSE = Path(d) / "k.csv", Path(d) / "u.json"
                fn(Path(d))
        finally:
            kalshi.SNAP, kalshi.UNIVERSE, kalshi._series_markets, kalshi._get = saved

    def test_snapshot_round_trip_feeds_the_same_gate(self):
        def body(d):
            uni = {"scanned": "2026-12-08T00:00:00+00:00", "symbols": {"NVDAUSDT": ["KXJENSENOUT"]}}
            kalshi._series_markets = lambda s: [self.mkt("KXJENSENOUT-27MAR", "0.3400", "0.3600", "521156")]
            self.assertEqual(kalshi.snapshot(self.T - pd.Timedelta(hours=25), uni), len(gate.KEYWORDS))
            kalshi._series_markets = lambda s: [self.mkt("KXJENSENOUT-27MAR", "0.5400", "0.5600", "600000")]
            kalshi.snapshot(self.T - pd.Timedelta(minutes=55), uni)
            log = gate.load_log(kalshi.SNAP)
            fired, change, _ = gate.news_live(log, "NVDAUSDT", self.T)
            self.assertTrue(fired)
            self.assertAlmostEqual(change, 0.20)
            self.assertEqual(gate.news_live(log, "MUUSDT", self.T)[0], False)   # read, nothing there: no news
            fade = Signal("R01", "NVDAUSDT", 1, self.T, self.T + pd.Timedelta(hours=8))
            quiet = Signal("R01", "MUUSDT", 1, self.T, self.T + pd.Timedelta(hours=8))
            out = gate.apply([fade, quiet], log, self.T + pd.Timedelta(hours=1), d / "gate.csv", gate.GATED_KALSHI)
            self.assertEqual([(s.rule, s.symbol) for s in out], [("R14", "MUUSDT")])
        self.with_tmp(body)

    def test_a_series_that_cannot_be_read_makes_only_its_symbols_unknown(self):
        def body(d):
            uni = {"scanned": "2026-12-08T00:00:00+00:00",
                   "symbols": {"NVDAUSDT": ["KXJENSENOUT"], "TSLAUSDT": ["KXTSLA"]}}
            kalshi._series_markets = lambda s: None if s == "KXTSLA" else []
            self.assertEqual(kalshi.snapshot(self.T - pd.Timedelta(minutes=55), uni), len(gate.KEYWORDS) - 1)
            log = gate.load_log(kalshi.SNAP)
            self.assertNotIn("TSLAUSDT", set(log["symbol"]))
            kalshi._series_markets = lambda s: None                                  # endpoint down
            self.assertEqual(kalshi.snapshot(self.T, uni), 0)
            self.assertEqual(kalshi.snapshot(self.T, {"scanned": None, "symbols": {}}), 0)   # no universe yet
        self.with_tmp(body)

    def test_an_incomplete_scan_never_replaces_the_cached_universe(self):
        def body(d):
            old = {"scanned": "2026-11-20T00:00:00+00:00", "events": 5, "symbols": {"NVDAUSDT": ["KXJENSENOUT"]}}
            kalshi.UNIVERSE.write_text(json.dumps(old))

            def dead(path, params):
                raise RuntimeError("offline")
            kalshi._get = dead
            self.assertEqual(kalshi.universe(self.T)["symbols"], old["symbols"])     # stale, scan failed: keep
            pages = [{"events": [{"series_ticker": "KXTSLA", "title": "Tesla deliveries in Q1 2027",
                                  "category": "Financials"}], "cursor": "next"},
                     {"events": [], "cursor": ""}]
            kalshi._get = lambda path, params: pages.pop(0)
            self.assertEqual(kalshi.universe(self.T)["symbols"], {"TSLAUSDT": ["KXTSLA"]})
            self.assertEqual(json.loads(kalshi.UNIVERSE.read_text())["events"], 1)
        self.with_tmp(body)


if __name__ == "__main__":
    unittest.main()
