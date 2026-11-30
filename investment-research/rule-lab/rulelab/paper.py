"""Paper trading: no orders are ever sent. Positions are simulated from the same Signals the
backtest uses, filled at bar opens, with the same cost assumptions.

State lives in state/paper.json; every fill is appended to state/journal.csv.
Sizing: each trade risks a fixed fraction of current equity as notional, no leverage.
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


JOURNAL_COLS = ["time", "action", "rule", "symbol", "side", "price", "notional", "pnl", "equity", "note"]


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


def run_once(signals: List[Signal], data: Dict[tuple, pd.DataFrame], now: pd.Timestamp = None) -> dict:
    """Advance the paper account to `now`: close what is due, open what newly triggered.
    Only signals whose entry falls after the account's start are taken, so history is never traded."""
    now = now or pd.Timestamp.now(tz="UTC")
    st = _load()
    if st["started"] is None:
        st["started"] = now.isoformat()
    started = pd.Timestamp(st["started"])
    seen = set(st["seen"])
    actions = {"opened": 0, "closed": 0}

    def close_due() -> None:
        for key, pos in list(st["open"].items()):
            exit_t = pd.Timestamp(pos["exit"])
            px = price_at(data[(pos["symbol"], pos["interval"])], exit_t) if exit_t <= now else None
            if px is None:
                continue
            cost = cost_per_side(pos["symbol"], TRADFI)
            pnl = pos["notional"] * (pos["side"] * (px / pos["entry_px"] - 1) - 2 * cost)
            st["equity"] += pnl
            del st["open"][key]
            actions["closed"] += 1
            _log({"time": exit_t.isoformat(), "action": "close", "rule": pos["rule"], "symbol": pos["symbol"],
                  "side": pos["side"], "price": px, "notional": round(pos["notional"], 4),
                  "pnl": round(pnl, 4), "equity": round(st["equity"], 4), "note": pos["note"]})

    # 1) exits
    close_due()

    # 2) entries
    groups: Dict[str, int] = {}
    for s in signals:
        groups[s.group or s.key] = groups.get(s.group or s.key, 0) + 1
    for s in sorted(signals, key=lambda x: x.entry):
        if s.key in seen or s.entry < started or s.entry > now:
            continue
        px = price_at(data[(s.symbol, s.interval)], s.entry)
        if px is None:
            continue
        seen.add(s.key)
        used = sum(p["notional"] for p in st["open"].values())
        if used + st["equity"] * FRACTION / groups[s.group or s.key] > st["equity"] * MAX_GROSS:
            _log({"time": s.entry.isoformat(), "action": "skip", "rule": s.rule, "symbol": s.symbol,
                  "side": s.side, "price": px, "equity": round(st["equity"], 4), "note": "敞口已满，未开仓"})
            continue
        notional = st["equity"] * FRACTION / groups[s.group or s.key]
        st["open"][s.key] = {"rule": s.rule, "symbol": s.symbol, "side": s.side, "interval": s.interval,
                             "entry": s.entry.isoformat(), "exit": s.exit.isoformat(), "entry_px": px,
                             "notional": notional, "note": s.note}
        actions["opened"] += 1
        _log({"time": s.entry.isoformat(), "action": "open", "rule": s.rule, "symbol": s.symbol,
              "side": s.side, "price": px, "notional": round(notional, 4), "equity": round(st["equity"], 4),
              "note": s.note})

    # 3) anything opened late (the account was not run for a while) may already be due
    close_due()

    st["seen"] = sorted(seen)
    st["last_run"] = now.isoformat()
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False))
    return {**actions, "equity": st["equity"], "open": len(st["open"]), "started": st["started"]}


def summary() -> str:
    st = _load()
    lines = [f"- 起始资金：{START_EQUITY:.2f} U（纸面）",
             f"- 当前权益：{st['equity']:.4f} U",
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
