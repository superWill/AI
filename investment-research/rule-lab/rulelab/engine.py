"""Signals -> trades -> statistics -> verdict.

A Signal says: at the OPEN of the bar starting at `entry`, take `side` in `symbol`; close at the
OPEN of the bar starting at `exit`. Rules only look at bars that closed before `entry`.
Signals sharing a `group` are legs of one trade (a pair); the trade return is the mean of its legs.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional

import numpy as np
import pandas as pd

# Per-side cost assumptions (fraction of notional). Taker fee + slippage.
FEE = 0.0005
SLIP_CRYPTO = 0.0005
SLIP_TRADFI = 0.0015  # thin books at night / weekends

# Verdict thresholds, fixed before looking at results.
MIN_TRADES = 30


@dataclass(frozen=True)
class Signal:
    rule: str
    symbol: str
    side: int  # +1 long, -1 short
    entry: pd.Timestamp
    exit: pd.Timestamp
    interval: str = "1h"
    group: str = ""
    note: str = ""

    @property
    def key(self) -> str:
        return f"{self.rule}|{self.symbol}|{self.side}|{self.entry.isoformat()}"


def cost_per_side(symbol: str, tradfi: set) -> float:
    return FEE + (SLIP_TRADFI if symbol in tradfi else SLIP_CRYPTO)


def price_at(bars: pd.DataFrame, ts: pd.Timestamp) -> Optional[float]:
    """Open of the bar starting exactly at ts; None if that bar does not exist (yet)."""
    try:
        return float(bars.at[ts, "open"])
    except KeyError:
        return None


def no_overlap(signals: List[Signal]) -> List[Signal]:
    """One open position per (rule, symbol): drop signals that start before the previous one exits.
    Grouped (pair) signals pass through untouched — pair rules de-overlap themselves."""
    out, busy = [], {}
    for s in sorted(signals, key=lambda x: x.entry):
        if s.group:
            out.append(s)
            continue
        k = (s.rule, s.symbol)
        if k in busy and s.entry < busy[k]:
            continue
        busy[k] = s.exit
        out.append(s)
    return out


_STEP = {"1h": pd.Timedelta(hours=1), "4h": pd.Timedelta(hours=4), "1d": pd.Timedelta(days=1)}


def drift(bars: pd.DataFrame, hold_bars: int) -> float:
    """Unconditional mean return of holding `hold_bars` bars, entered at every bar open.
    This is what a long position earns with no rule at all; a rule must beat it."""
    o = bars["open"]
    return float((o.shift(-hold_bars) / o - 1).mean())


def to_trades(signals: List[Signal], data: Dict[tuple, pd.DataFrame], tradfi: set) -> pd.DataFrame:
    """Realised trades (both prices known). One row per trade; pair legs are averaged.
    `excess` = net return minus the same-side, same-holding-period drift of that symbol."""
    legs, cache = [], {}
    for s in signals:
        bars = data[(s.symbol, s.interval)]
        p0, p1 = price_at(bars, s.entry), price_at(bars, s.exit)
        if p0 is None or p1 is None:
            continue
        gross = s.side * (p1 / p0 - 1)
        net = gross - 2 * cost_per_side(s.symbol, tradfi)
        hb = max(1, int(round((s.exit - s.entry) / _STEP[s.interval])))
        ck = (s.symbol, s.interval, hb)
        if ck not in cache:
            cache[ck] = drift(bars, hb)
        legs.append({"rule": s.rule, "symbol": s.symbol, "side": s.side, "entry": s.entry, "exit": s.exit,
                     "entry_px": p0, "exit_px": p1, "gross": gross, "net": net,
                     "excess": net - s.side * cache[ck], "group": s.group or s.key, "note": s.note})
    if not legs:
        return pd.DataFrame(columns=["rule", "symbol", "entry", "exit", "gross", "net", "excess", "note"])
    df = pd.DataFrame(legs)
    agg = df.groupby("group", sort=False).agg(
        rule=("rule", "first"), symbol=("symbol", lambda x: "/".join(x)), entry=("entry", "first"),
        exit=("exit", "first"), gross=("gross", "mean"), net=("net", "mean"), excess=("excess", "mean"),
        note=("note", "first"))
    return agg.sort_values("entry").reset_index(drop=True)


def stats(trades: pd.DataFrame) -> dict:
    n = len(trades)
    if n == 0:
        return {"n": 0}
    r = trades["net"].to_numpy()
    x = trades["excess"].to_numpy() if "excess" in trades else r  # what the verdict is based on
    half = n // 2
    sd = x.std(ddof=1) if n > 1 else float("nan")
    cum = np.cumsum(r)
    return {
        "n": n,
        "win": float((r > 0).mean()),
        "mean_gross": float(trades["gross"].mean()),
        "mean": float(r.mean()),
        "median": float(np.median(r)),
        "excess": float(x.mean()),
        "t": float(x.mean() / (sd / np.sqrt(n))) if sd and sd > 0 else float("nan"),
        "first_half": float(x[:half].mean()) if half else float("nan"),
        "second_half": float(x[half:].mean()),
        "max_dd": float((np.maximum.accumulate(cum) - cum).max()),
        "start": trades["entry"].min(), "end": trades["entry"].max(),
    }


def verdict(st: dict) -> str:
    """通过 / 不通过 / 样本不足 — thresholds fixed in advance (see README)."""
    if st.get("n", 0) < MIN_TRADES:
        return "样本不足"
    if st["mean"] > 0 and st["excess"] > 0 and st["first_half"] > 0 and st["second_half"] > 0:
        return "通过"
    return "不通过"
