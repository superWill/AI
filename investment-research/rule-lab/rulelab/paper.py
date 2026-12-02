"""Paper trading: no orders are ever sent. Positions are simulated from the same Signals the
backtest uses, filled at bar opens, with the same cost assumptions.

State lives in state/paper.json; every fill is appended to state/journal.csv.
Net value = cash (fees already paid) + unrealized P&L. Each new position's notional is a fixed fraction of
net value just before the fill; open positions are not resized afterwards. No leverage.
The 10% is a notional share, not a cap on loss.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Dict, List

import pandas as pd

from .engine import Signal, cost_per_side, price_at
from .rules import TRADFI

STATE_DIR = Path(__file__).resolve().parent.parent / "state"
STATE, JOURNAL = STATE_DIR / "paper.json", STATE_DIR / "journal.csv"
START_EQUITY = 100.0  # USDT
FRACTION = 0.10  # notional per trade as a share of equity (pair legs split it)
MAX_GROSS = 1.0  # total open notional never exceeds equity: no leverage


def use(state_dir: Path) -> None:
    """Point the module at another account's state directory (one directory per account)."""
    global STATE_DIR, STATE, JOURNAL
    STATE_DIR, STATE, JOURNAL = state_dir, state_dir / "paper.json", state_dir / "journal.csv"


JOURNAL_COLS = ["time", "action", "rule", "symbol", "side", "price", "notional", "fee", "pnl", "cash", "equity", "note"]


def _load() -> dict:
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {"equity": START_EQUITY, "started": None, "last_run": None, "open": {}, "seen": []}


def _log(row: dict) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    new = not JOURNAL.exists()
    with JOURNAL.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=JOURNAL_COLS)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in JOURNAL_COLS})


ACCT_VERSION = 2  # 2026-12-02: mark-to-market net value, fees charged when incurred, events in time order
GRACE_BARS = 3  # how many bar-lengths to wait for a missing fill bar before giving up on it


def _mark(data: Dict[tuple, pd.DataFrame], symbol: str, t: pd.Timestamp):
    """Last close known at t: the latest bar, on any loaded interval for the symbol, that had finished by t.
    Using only finished bars keeps the result the same whenever the account is run."""
    best_end, best_px = None, None
    for (sym, iv), df in data.items():
        if sym != symbol or df is None or df.empty or "close" not in df:
            continue
        d = pd.Timedelta(iv)
        i = df.index.searchsorted(t - d, side="right") - 1
        if i < 0:
            continue
        end = df.index[i] + d
        if best_end is None or end > best_end:
            best_end, best_px = end, float(df["close"].iloc[i])
    return best_px


def _unrealized(st: dict, data: Dict[tuple, pd.DataFrame], t: pd.Timestamp) -> float:
    total = 0.0
    for pos in st["open"].values():
        px = _mark(data, pos["symbol"], t)
        if px is not None:
            total += pos["notional"] * pos["side"] * (px / pos["entry_px"] - 1)
    return total


def run_once(signals: List[Signal], data: Dict[tuple, pd.DataFrame], now: pd.Timestamp = None) -> dict:
    """Advance the paper account to `now`.

    Entries and exits are booked strictly in time order (exits first on a tie), so running every hour and
    catching up after a gap give the same ledger. An event whose fill bar has not arrived yet holds back
    everything after it. Net value = cash (fees already paid) + unrealized P&L; new positions are sized at
    FRACTION of net value just before the fill. Only signals entering after the account's start are taken."""
    import heapq

    now = now or pd.Timestamp.now(tz="UTC")
    st = _load()
    if st["started"] is None:
        st["started"] = now.isoformat()
    if "cash" not in st:  # version-1 state: no open positions were ever marked, so cash is the old equity
        st["cash"] = st["equity"]
    st["version"] = ACCT_VERSION
    started = pd.Timestamp(st["started"])
    seen = set(st["seen"])
    actions = {"opened": 0, "closed": 0}
    groups: Dict[str, int] = {}
    for s in signals:
        groups[s.group or s.key] = groups.get(s.group or s.key, 0) + 1

    heap, n = [], 0
    for key, pos in st["open"].items():
        heap.append((pd.Timestamp(pos["exit"]), 0, n, "x", key))
        n += 1
    for s in signals:
        if s.key not in seen and started <= s.entry <= now:
            heap.append((s.entry, 1, n, "e", s))
            n += 1
    heapq.heapify(heap)

    def net(t: pd.Timestamp) -> float:
        return st["cash"] + _unrealized(st, data, t)

    while heap and heap[0][0] <= now:
        t, _, _, kind, item = heap[0]
        if kind == "x":
            pos = st["open"][item]
            df = data[(pos["symbol"], pos["interval"])]
            px = price_at(df, t)
            if px is None:
                later = df.index[df.index > t]
                if now - t <= GRACE_BARS * pd.Timedelta(pos["interval"]) or not len(later):
                    break  # the fill bar is not in yet: wait, and hold back everything after it
                heapq.heapreplace(heap, (later[0], 0, n, "x", item))  # bar never came: fill at the next one
                n += 1
                pos["note"] = (pos.get("note") or "") + "｜原定平仓时点无行情，顺延"
                continue
            heapq.heappop(heap)
            cost = cost_per_side(pos["symbol"], TRADFI)
            gross = pos["notional"] * pos["side"] * (px / pos["entry_px"] - 1)
            exit_fee = pos["notional"] * (px / pos["entry_px"]) * cost
            unpaid = 0.0 if pos.get("fee_in") else pos["notional"] * cost  # version-1 positions paid nothing at entry
            st["cash"] += gross - exit_fee - unpaid
            pnl = gross - exit_fee - (pos.get("entry_fee", 0.0) if pos.get("fee_in") else unpaid)
            del st["open"][item]
            actions["closed"] += 1
            _log({"time": t.isoformat(), "action": "close", "rule": pos["rule"], "symbol": pos["symbol"],
                  "side": pos["side"], "price": px, "notional": round(pos["notional"], 4), "fee": round(exit_fee + unpaid, 6),
                  "pnl": round(pnl, 4), "cash": round(st["cash"], 4), "equity": round(net(t), 4), "note": pos["note"]})
            continue

        s = item
        px = price_at(data[(s.symbol, s.interval)], t)
        if px is None:
            if now - t <= GRACE_BARS * pd.Timedelta(s.interval):
                break
            heapq.heappop(heap)
            seen.add(s.key)
            _log({"time": t.isoformat(), "action": "skip", "rule": s.rule, "symbol": s.symbol, "side": s.side,
                  "cash": round(st["cash"], 4), "equity": round(net(t), 4), "note": "入场时点无行情，放弃"})
            continue
        heapq.heappop(heap)
        seen.add(s.key)
        nv = net(t)
        notional = nv * FRACTION / groups[s.group or s.key]
        used = sum(p["notional"] for p in st["open"].values())
        if nv <= 0 or used + notional > nv * MAX_GROSS:
            _log({"time": t.isoformat(), "action": "skip", "rule": s.rule, "symbol": s.symbol, "side": s.side,
                  "price": px, "cash": round(st["cash"], 4), "equity": round(nv, 4), "note": "敞口已满，未开仓"})
            continue
        fee = notional * cost_per_side(s.symbol, TRADFI)
        st["cash"] -= fee
        st["open"][s.key] = {"rule": s.rule, "symbol": s.symbol, "side": s.side, "interval": s.interval,
                             "entry": s.entry.isoformat(), "exit": s.exit.isoformat(), "entry_px": px,
                             "notional": notional, "entry_fee": fee, "fee_in": True, "note": s.note}
        heapq.heappush(heap, (s.exit, 0, n, "x", s.key))
        n += 1
        actions["opened"] += 1
        _log({"time": t.isoformat(), "action": "open", "rule": s.rule, "symbol": s.symbol, "side": s.side,
              "price": px, "notional": round(notional, 4), "fee": round(fee, 6), "cash": round(st["cash"], 4),
              "equity": round(net(t), 4), "note": s.note})

    unreal = _unrealized(st, data, now)
    st["equity"] = st["cash"] + unreal
    st["seen"] = sorted(seen)
    st["last_run"] = now.isoformat()
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False))
    return {**actions, "equity": st["equity"], "cash": st["cash"], "unrealized": unreal,
            "open": len(st["open"]), "started": st["started"]}


def summary() -> str:
    st = _load()
    lines = [f"- 起始资金：{START_EQUITY:.2f} U（纸面）",
             f"- 净值：{st['equity']:.4f} U = 现金 {st.get('cash', st['equity']):.4f}（已扣已发生的费用）+ 未实现盈亏 {st['equity'] - st.get('cash', st['equity']):+.4f}",
             f"- 记账版本：{st.get('version', 1)}",
             f"- 开始时间：{st['started'] or '尚未开始'}",
             f"- 上次运行：{st['last_run'] or '—'}",
             f"- 未平仓：{len(st['open'])} 笔"]
    if JOURNAL.exists():
        j = pd.read_csv(JOURNAL)
        closed = j[j["action"] == "close"]
        if len(closed):
            g = closed.groupby("rule")["pnl"].agg(["count", "sum", "mean"])
            lines += ["", "| 规则 | 已平仓 | 累计盈亏 (U) | 单笔均值 (U) |", "|---|---|---|---|"]
            lines += [f"| {r} | {int(v['count'])} | {v['sum']:+.4f} | {v['mean']:+.4f} |" for r, v in g.iterrows()]
    for key, p in st["open"].items():
        lines.append(f"- 持仓 {p['rule']} {p['symbol']} {'多' if p['side'] > 0 else '空'} "
                     f"@ {p['entry_px']}，{p['exit'][:16]} 平")
    return "\n".join(lines)
