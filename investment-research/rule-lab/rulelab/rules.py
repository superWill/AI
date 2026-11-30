"""Rules distilled from @thankUcrypto's stated judgments (see ../RULES.md for sources).

Every threshold here was fixed before running the backtest. Each function returns Signals;
it may only use bars that have closed before the signal's entry time.
"""
from __future__ import annotations

from typing import Dict, List

import numpy as np
import pandas as pd

from .engine import Signal

NY = "America/New_York"
H = pd.Timedelta(hours=1)
D = pd.Timedelta(days=1)

# Binance TradFi perpetuals (US equities / ETFs); thin at night and on weekends.
US_EQUITY = ["TSLAUSDT", "MSTRUSDT", "AMZNUSDT", "CRCLUSDT", "COINUSDT", "METAUSDT", "NVDAUSDT",
             "GOOGLUSDT", "QQQUSDT", "SPYUSDT", "AAPLUSDT", "MUUSDT", "SNDKUSDT", "AMDUSDT",
             "SPCXUSDT", "SKHYUSDT"]
KR = "SKHYNIXUSDT"
TRADFI = set(US_EQUITY) | {KR}
MAJORS = ["BTCUSDT", "ETHUSDT"]
TREND = ["BTCUSDT", "ETHUSDT", "ZECUSDT", "DOGEUSDT", "HYPEUSDT"]


def _ny(naive: pd.Timestamp) -> pd.Timestamp:
    """Wall-clock New York time -> UTC timestamp (DST-safe)."""
    return naive.tz_localize(NY).tz_convert("UTC")


# R01 ---------------------------------------------------------------------------------------
def weekend_dislocation(bars: pd.DataFrame, symbol: str, thr: float = 0.04, rule: str = "R01",
                        follow: bool = False) -> List[Signal]:
    """Stock perp drifts >= thr from Friday's cash close while the cash market is shut -> fade it,
    close after Monday's cash open (10:00 ET). follow=True trades WITH the move instead (R09)."""
    out = []
    close = bars["close"]
    local = bars.index.tz_convert(NY)
    for day in sorted({t.normalize().tz_localize(None) for t in local[local.weekday == 4]}):
        ref_t = _ny(day + pd.Timedelta(hours=15))  # bar 15:00-16:00 ET, closes at the cash close
        if ref_t not in close.index:
            continue
        ref = close.at[ref_t]
        w0, w1 = _ny(day + pd.Timedelta(hours=20)), _ny(day + pd.Timedelta(days=2, hours=17))
        exit_t = _ny(day + pd.Timedelta(days=3, hours=10))
        win = close[(close.index >= w0) & (close.index < w1)]
        dev = win / ref - 1
        hit = dev[dev.abs() >= thr]
        if hit.empty:
            continue
        t = hit.index[0]
        out.append(Signal(rule, symbol, (1 if follow else -1) * int(np.sign(hit.iloc[0])), t + H, exit_t,
                          note=f"dev={hit.iloc[0]:+.1%} vs Fri close"))
    return out


# R02 ---------------------------------------------------------------------------------------
def sharp_drop(bars: pd.DataFrame, symbol: str, thr: float = 0.03, hold: int = 24,
               weekend_only: bool = False, rule: str = "R02a") -> List[Signal]:
    """One-hour drop >= thr (liquidation-style) -> buy, hold `hold` hours."""
    r = bars["close"].pct_change()
    hit = r[r <= -thr]
    if weekend_only:
        hit = hit[hit.index.weekday >= 5]
    return [Signal(rule, symbol, +1, t + H, t + H * (1 + hold), note=f"1h={v:+.1%}") for t, v in hit.items()]


def grind_down(bars: pd.DataFrame, symbol: str, total: float = 0.05, worst: float = 0.015,
               hold: int = 24, rule: str = "R02c") -> List[Signal]:
    """24h decline >= total with no single hour worse than `worst` (orderly selling) -> buy.
    He says NOT to buy these; the rule is the control: it should lose."""
    c = bars["close"]
    r = c.pct_change()
    r24 = c / c.shift(24) - 1
    hit = r24[(r24 <= -total) & (r.rolling(24).min() > -worst)]
    return [Signal(rule, symbol, +1, t + H, t + H * (1 + hold), note=f"24h={v:+.1%}") for t, v in hit.items()]


# R03 ---------------------------------------------------------------------------------------
def kr_us_premium(us: pd.DataFrame, kr: pd.DataFrame, us_sym: str = "SKHYUSDT", kr_sym: str = KR,
                  thr: float = 0.05, window: int = 72, rule: str = "R03") -> List[Signal]:
    """US-listed vs Korea-listed SK hynix: when the log price ratio is >= thr away from its
    72h median, bet on convergence; close one hour after the next Korean cash open (01:00 UTC)."""
    df = pd.concat([us["close"].rename("us"), kr["close"].rename("kr")], axis=1).dropna()
    lr = np.log(df["us"] / df["kr"])
    dev = lr - lr.rolling(window).median().shift(1)
    out, free_at = [], None
    for t, v in dev.dropna().items():
        if abs(v) < thr or (free_at is not None and t + H < free_at):
            continue
        entry = t + H
        exit_t = (entry + pd.Timedelta(hours=2)).normalize() + pd.Timedelta(hours=1)
        if exit_t < entry + pd.Timedelta(hours=2):
            exit_t += D
        # skip Korean weekends: move to the next weekday open
        while exit_t.weekday() >= 5:
            exit_t += D
        side_us = -int(np.sign(v))
        g = f"{rule}|{entry.isoformat()}"
        out.append(Signal(rule, us_sym, side_us, entry, exit_t, group=g, note=f"dev={v:+.1%}"))
        out.append(Signal(rule, kr_sym, -side_us, entry, exit_t, group=g, note=f"dev={v:+.1%}"))
        free_at = exit_t
    return out


# R04 ---------------------------------------------------------------------------------------
def breakout(bars: pd.DataFrame, symbol: str, lookback: int = 60, hold: int = 5,
             bull_only: bool = True, rule: str = "R04") -> List[Signal]:
    """Daily close above the highest close of the prior `lookback` days -> long, hold `hold` days.
    bull_only: only while price is above its 200-day average (his "牛市" qualifier)."""
    c = bars["close"]
    sig = c > c.shift(1).rolling(lookback).max()
    if bull_only:
        sig &= c > c.rolling(200).mean()
    return [Signal(rule, symbol, +1, t + D, t + D * (1 + hold), interval="1d", note=f"{lookback}d high")
            for t in sig[sig].index]


# R05 ---------------------------------------------------------------------------------------
def green_streak(bars: pd.DataFrame, symbol: str, k: int = 6, hold: int = 6, rule: str = "R05") -> List[Signal]:
    """k consecutive green 4h candles ("4小时级别没一根阴线") -> stay long another `hold` bars."""
    green = (bars["close"] > bars["open"]).astype(int)
    streak = green.groupby((green == 0).cumsum()).cumsum()
    step = pd.Timedelta(hours=4)
    return [Signal(rule, symbol, +1, t + step, t + step * (1 + hold), interval="4h", note=f"{k} green 4h")
            for t in streak[streak == k].index]


# R06 ---------------------------------------------------------------------------------------
def asia_leads(kr: pd.DataFrame, target_sym: str, thr: float = 0.02, rule: str = "R06",
               sides: tuple = (1, -1)) -> List[Signal]:
    """Korean cash session (00:00-07:00 UTC) in SK hynix moves >= thr -> same direction in a US
    name from 07:00 UTC until that day's US cash close (16:00 ET). sides=(-1,) keeps only the
    "Korea fell -> short" half (R10)."""
    out = []
    o, c = kr["open"], kr["close"]
    for day in pd.date_range(kr.index[0].normalize(), kr.index[-1].normalize(), freq="D"):
        if day.weekday() >= 5:
            continue
        t0, t1 = day, day + pd.Timedelta(hours=6)
        if t0 not in o.index or t1 not in c.index:
            continue
        ret = c.at[t1] / o.at[t0] - 1
        if abs(ret) < thr or int(np.sign(ret)) not in sides:
            continue
        exit_t = _ny(day.tz_localize(None) + pd.Timedelta(hours=16))
        out.append(Signal(rule, target_sym, int(np.sign(ret)), day + pd.Timedelta(hours=7), exit_t,
                          note=f"KR session={ret:+.1%}"))
    return out


# R07 ---------------------------------------------------------------------------------------
def catchup_down(btc: pd.DataFrame, qqq_close: pd.Series, q_thr: float = 0.04, b_thr: float = 0.01,
                 hold: int = 5, rule: str = "R07") -> List[Signal]:
    """Nasdaq down >= q_thr over 5 sessions while BTC is down less than b_thr over 5 days
    ("没跌的会补跌") -> short BTC for `hold` days."""
    q5 = qqq_close / qqq_close.shift(5) - 1
    b5 = btc["close"] / btc["close"].shift(5) - 1
    out = []
    for day, v in q5[q5 <= -q_thr].items():
        day = pd.Timestamp(day).tz_localize("UTC") if pd.Timestamp(day).tzinfo is None else pd.Timestamp(day)
        day = day.normalize()
        if day in b5.index and b5.at[day] >= -b_thr:
            out.append(Signal(rule, "BTCUSDT", -1, day + D, day + D * (1 + hold), interval="1d",
                              note=f"QQQ5d={v:+.1%} BTC5d={b5.at[day]:+.1%}"))
    return out


# R08 ---------------------------------------------------------------------------------------
def weekend_leader(daily: Dict[str, pd.DataFrame], hedge: bool = False, min_names: int = 15,
                   rule: str = "R08") -> List[Signal]:
    """Last weekend's best-performing alt is bought for this weekend (Sat 00:00 -> Mon 00:00 UTC).
    hedge=True shorts BTC against it, isolating "leader persistence" from the market's direction."""
    opens = pd.DataFrame({s: b["open"] for s, b in daily.items()})
    sats = opens.index[opens.index.weekday == 5]
    out, prev = [], None
    for sat in sats:
        mon = sat + 2 * D
        if mon not in opens.index:
            wk = None
        else:
            wk = (opens.loc[mon] / opens.loc[sat] - 1).drop(labels=["BTCUSDT"], errors="ignore").dropna()
        if prev is not None and len(prev) >= min_names:
            leader = prev.idxmax()
            if pd.notna(opens.at[sat, leader]):
                g = f"{rule}|{sat.isoformat()}" if hedge else ""
                out.append(Signal(rule, leader, +1, sat, mon, interval="1d", group=g,
                                  note=f"prev weekend {prev.max():+.1%}"))
                if hedge:
                    out.append(Signal(rule, "BTCUSDT", -1, sat, mon, interval="1d", group=g))
        prev = wk
    return out
