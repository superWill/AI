"""Event gate (v3): do not fade a move while a prediction market says news is breaking on that name.

Hypothesis (RULES.md section 7): the fade / buy-the-dip rules (R01, R02a, R03) lose when the move
they fade is news rather than flow. A liquid event market tied to the underlying that repriced by
>= MOVE over the last ~24h is taken as "news is breaking". While that is true the entry is skipped.

How it stays reproducible: every hour the runner appends what Polymarket showed to an append-only
log (state/pm/snapshots.csv). A signal's decision uses only log rows stamped at or before its entry
time, so re-running later gives the same decision. If there is no fresh snapshot (the run was
missed, the request failed, or there is no baseline 24h earlier yet) the gate is "unknown" and the
signal passes: the gate can only remove trades it has evidence against.

Read-only: public Polymarket search endpoint, no keys, no orders. All thresholds below were fixed
on 2026-12-09 before any v3 result existed.
"""
from __future__ import annotations

import csv
import dataclasses
import json
import os
import re
import time
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

import pandas as pd
import requests

from .engine import Signal

PM_DIR = Path(__file__).resolve().parent.parent / "state" / "pm"
SNAP = PM_DIR / "snapshots.csv"
SNAP_COLS = ["time", "symbol", "market", "price", "volume", "title"]
DECISION_COLS = ["key", "rule", "symbol", "side", "entry", "decision", "change", "title"]
SEARCH = "https://gamma-api.polymarket.com/public-search"

# --- thresholds, fixed 2026-12-09 ---------------------------------------------------------------
MOVE = 0.10        # an event market repriced by >= 10 points ...
BASE_MIN_H = 24    # ... against its price 24-30 hours earlier
BASE_MAX_H = 30
FRESH_H = 3        # the newer snapshot must be at most 3 hours older than the signal's entry
MIN_VOL = 25_000   # event volume in USD; thinner markets are one person's opinion
KEEP_DAYS = 10     # log rows older than this are pruned (decisions only ever look 33 hours back)

# Rules that bet a move is noise. Gated copies get a new id so the accounts' journals differ.
GATED = {"R01": "R11", "R02a": "R12", "R03": "R13"}           # v3: Polymarket
GATED_KALSHI = {"R01": "R14", "R02a": "R15", "R03": "R16"}    # v4: same gate, Kalshi as the source

# Markets whose price is just the underlying's price in another wrapper: they move with every tick
# and say nothing about news. Matched against "<event title> | <market question>".
PRICE_DERIVED = re.compile(
    r"\$\s?\d|\bhit\b|\breach(es)?\b|\bdips? to\b|\bfinish\b|\bcloses?\b|\bclosing\b|\babove\b|\bbelow\b|"
    r"\bbetween\b|\bprice\b|market cap|largest company|up or down|\bmove on\b|all[- ]time high|\bATH\b", re.I)

# symbol -> [(search query, regex that must match the title)]. Conservative on purpose: a keyword
# that also means something else ("Meta", "Apple", "Circle", "AMD") needs a tighter pattern.
KEYWORDS: Dict[str, List[Tuple[str, str]]] = {
    "TSLAUSDT": [("Tesla", r"\bTesla\b|\bTSLA\b")],
    "MSTRUSDT": [("MicroStrategy", r"MicroStrategy|\bMSTR\b")],
    "AMZNUSDT": [("Amazon", r"\bAmazon\b|\bAMZN\b")],
    "CRCLUSDT": [("Circle", r"\bCircle\b.*(\bCRCL\b|USDC|stablecoin)|\bCRCL\b|\bUSDC\b")],
    "COINUSDT": [("Coinbase", r"\bCoinbase\b")],
    "METAUSDT": [("Meta Platforms", r"\bMeta Platforms\b|\bMeta\b.*\b(META|Zuckerberg|Facebook|Instagram)\b|\bZuckerberg\b")],
    "NVDAUSDT": [("NVIDIA", r"\bNVIDIA\b|\bNVDA\b"), ("Jensen Huang", r"Jensen Huang")],
    "GOOGLUSDT": [("Alphabet", r"\bAlphabet\b|\bGOOGL?\b"), ("Google", r"\bGoogle\b")],
    "QQQUSDT": [("Fed decision", r"\bFed\b|\bFOMC\b")],
    "SPYUSDT": [("Fed decision", r"\bFed\b|\bFOMC\b")],
    "AAPLUSDT": [("Apple", r"\bApple\b.*\b(AAPL|iPhone|Tim Cook|earnings|revenue)\b|\bAAPL\b")],
    "MUUSDT": [("Micron", r"\bMicron\b")],
    "SNDKUSDT": [("SanDisk", r"\bSan[Dd]isk\b|\bSNDK\b")],
    "AMDUSDT": [("AMD", r"\bAMD\b|Advanced Micro")],
    "SPCXUSDT": [("SpaceX", r"\bSpaceX\b|\bSPCX\b")],
    "SKHYUSDT": [("SK hynix", r"\bSK ?[Hh]ynix\b|\bHynix\b")],
    "SKHYNIXUSDT": [("SK hynix", r"\bSK ?[Hh]ynix\b|\bHynix\b")],
    "BTCUSDT": [("Bitcoin", r"\bBitcoin\b|\bBTC\b")],
    "ETHUSDT": [("Ethereum", r"\bEthereum\b|\bETH\b")],
}

_session = requests.Session()
_session.headers["User-Agent"] = "rulelab-readonly"
# The hourly launchd job has no shell proxy settings. If Polymarket is only reachable through a
# proxy, name it in RULELAB_PM_PROXY; it is used for these requests only (Binance stays direct).
if os.environ.get("RULELAB_PM_PROXY"):
    _session.proxies = {"https": os.environ["RULELAB_PM_PROXY"], "http": os.environ["RULELAB_PM_PROXY"]}


BUDGET_S = 90  # one snapshot may spend at most this long on the network; the hourly job must not stall


def _search(query: str) -> list:
    """Open events matching `query`. Raises after two failed attempts."""
    for attempt in range(2):
        try:
            r = _session.get(SEARCH, params={"q": query, "limit_per_type": 40}, timeout=8)
            if r.status_code == 200:
                return r.json().get("events", []) or []
        except requests.exceptions.RequestException:
            pass
        time.sleep(1)
    raise RuntimeError(f"polymarket search failed: {query}")


def _price(market: dict) -> Optional[float]:
    try:
        p = json.loads(market.get("outcomePrices") or "[]")
        return float(p[0]) if p else None
    except (ValueError, TypeError):
        return None


def qualifying(events: Iterable[dict], pattern: str) -> List[dict]:
    """Rows worth logging from one search result: open, liquid, about the name, not price-derived."""
    pat, rows = re.compile(pattern, re.I), []
    for ev in events:
        if ev.get("closed") or float(ev.get("volume") or 0) < MIN_VOL:
            continue
        for m in ev.get("markets") or []:
            if m.get("closed"):
                continue
            title = f"{ev.get('title', '')} | {m.get('groupItemTitle') or m.get('question') or ''}"
            px = _price(m)
            if px is None or not pat.search(title) or PRICE_DERIVED.search(title):
                continue
            rows.append({"market": str(m.get("id")), "price": round(px, 4),
                         "volume": round(float(ev.get("volume") or 0)), "title": title[:160]})
    return rows


def snapshot(now: pd.Timestamp, symbols: Iterable[str] = None) -> int:
    """Append one snapshot per symbol to the log. A symbol whose request failed gets no rows at all,
    which later reads as "unknown"; so does every symbol not reached within BUDGET_S. If the first
    three queries all fail the endpoint is treated as unreachable and the rest are not tried.
    Returns the number of symbols recorded. Never raises."""
    stamp = now.floor("s").isoformat()
    out, done, cache, failed, t_start = [], 0, {}, set(), time.monotonic()
    for sym in (symbols or KEYWORDS):
        rows, ok = {}, True
        for query, pattern in KEYWORDS.get(sym, []):
            try:
                if query in failed:
                    raise RuntimeError("already failed this run")
                if query not in cache:
                    if time.monotonic() - t_start > BUDGET_S or (len(failed) >= 3 and not cache):
                        raise TimeoutError("budget spent, or the endpoint is unreachable")
                    cache[query] = _search(query)
                for r in qualifying(cache[query], pattern):
                    rows[r["market"]] = r
            except Exception:
                failed.add(query)
                ok = False
                break
        if not ok:
            continue
        done += 1
        out.append({"time": stamp, "symbol": sym, "market": "_ok", "price": "", "volume": "", "title": ""})
        out += [{"time": stamp, "symbol": sym, **r} for r in rows.values()]
    return done if out and append_log(out, now, SNAP) else 0


def append_log(rows: List[dict], now: pd.Timestamp, path: Path) -> bool:
    """Add one snapshot's rows to a log file, dropping rows older than KEEP_DAYS. Never raises."""
    try:
        old = load_log(path)
        keep = old[old["time"] >= now - pd.Timedelta(days=KEEP_DAYS)] if len(old) else old
        path.parent.mkdir(parents=True, exist_ok=True)
        new = pd.DataFrame(rows, columns=SNAP_COLS)
        new["time"] = pd.to_datetime(new["time"], utc=True)
        pd.concat([keep, new]).to_csv(path, index=False, quoting=csv.QUOTE_MINIMAL)
        return True
    except Exception:
        return False


def load_log(path: Path = None) -> pd.DataFrame:
    p = path or SNAP
    if not p.exists():
        return pd.DataFrame(columns=SNAP_COLS).astype({"time": "datetime64[ns, UTC]"})
    df = pd.read_csv(p, dtype={"market": str, "symbol": str, "title": str})
    df["time"] = pd.to_datetime(df["time"], utc=True)
    return df


def news_live(log: pd.DataFrame, symbol: str, t: pd.Timestamp) -> Tuple[Optional[bool], float, str]:
    """(fired, biggest move, its title) for `symbol` as of `t`, using only log rows stamped <= t.
    fired is None when there is no fresh snapshot or no baseline 24-30h before it."""
    rows = log[(log["symbol"] == symbol) & (log["time"] <= t)]
    ok = rows[rows["market"] == "_ok"]["time"]
    fresh = ok[ok > t - pd.Timedelta(hours=FRESH_H)]
    if fresh.empty:
        return None, 0.0, ""
    s1 = fresh.max()
    base = ok[(ok <= s1 - pd.Timedelta(hours=BASE_MIN_H)) & (ok > s1 - pd.Timedelta(hours=BASE_MAX_H))]
    if base.empty:
        return None, 0.0, ""
    s0 = base.max()
    mk = rows[rows["market"] != "_ok"]
    now_px = mk[mk["time"] == s1].set_index("market")
    old_px = mk[mk["time"] == s0].set_index("market")["price"]
    best, title = 0.0, ""
    for market, r in now_px.iterrows():
        if market in old_px.index:
            ch = float(r["price"]) - float(old_px[market])
            if abs(ch) > abs(best):
                best, title = ch, str(r["title"])
    return abs(best) >= MOVE, best, title


def apply(signals: List[Signal], log: pd.DataFrame, now: pd.Timestamp,
          decisions: Path = None, ids: Dict[str, str] = None) -> List[Signal]:
    """Signals for the gated account: fade rules get their new id and lose the entries the gate blocks;
    everything else passes through untouched.

    A decision is made once, when the entry time has arrived, from log rows stamped at or before the
    entry, and written to `decisions` (pass / block). After that the file is the authority: the log
    is pruned after KEEP_DAYS, and a blocked entry must stay blocked when its evidence is gone.
    "Unknown" (no usable snapshot) passes and is not recorded; it cannot later turn into a block,
    because no row stamped before the entry can still be added."""
    ids = ids or GATED
    first = log["time"].min() if len(log) else None
    recorded: Dict[str, str] = {}
    if decisions is not None and decisions.exists():
        d = pd.read_csv(decisions, usecols=["key", "decision"])
        recorded = dict(zip(d["key"], d["decision"]))
    by_group: Dict[str, List[Signal]] = {}
    for s in signals:
        if s.rule in ids:
            by_group.setdefault(s.group or s.key, []).append(s)
    verdicts: Dict[str, Tuple[Optional[bool], float, str]] = {}
    out, new_rows = [], []
    for s in signals:
        if s.rule not in ids:
            out.append(s)
            continue
        relabeled = dataclasses.replace(
            s, rule=ids[s.rule], group=s.group.replace(s.rule, ids[s.rule], 1) if s.group else "")
        if s.key in recorded:
            if recorded[s.key] != "block":
                out.append(relabeled)
            continue
        gid = s.group or s.key
        if gid not in verdicts:
            res: Tuple[Optional[bool], float, str] = (None, 0.0, "")
            if first is not None and first <= s.entry <= now:
                for leg in by_group[gid]:  # a pair is blocked if either leg has news
                    r = news_live(log, leg.symbol, s.entry)
                    if r[0] or (r[0] is not None and res[0] is None):
                        res = r
                    if r[0]:
                        break
            verdicts[gid] = res
        fired, change, title = verdicts[gid]
        if fired is not None:
            new_rows.append({"key": s.key, "rule": s.rule, "symbol": s.symbol, "side": s.side,
                             "entry": s.entry.isoformat(), "decision": "block" if fired else "pass",
                             "change": round(change, 4), "title": title})
        if not fired:
            out.append(relabeled)
    if new_rows and decisions is not None:
        decisions.parent.mkdir(parents=True, exist_ok=True)
        fresh_file = not decisions.exists()
        with decisions.open("a", newline="") as f:
            w = csv.DictWriter(f, fieldnames=DECISION_COLS)
            if fresh_file:
                w.writeheader()
            w.writerows(new_rows)
    return out
