"""Load the data every rule needs and produce the full, de-overlapped signal list.
Shared by the backtest and the paper trader so both run exactly the same rule code."""
from __future__ import annotations

import warnings
from typing import Dict, List, Tuple

import pandas as pd

from . import data, rules
from .engine import Signal, no_overlap

Data = Dict[Tuple[str, str], pd.DataFrame]

# id -> one-line description (the long form with sources lives in RULES.md)
RULES = {
    "R01": "周末股票代币偏离周五收盘 ≥4% → 反向，周一开盘后平",
    "R02a": "BTC/ETH 一小时跌 ≥3% → 买入持有 24 小时",
    "R02b": "同上，只算周末",
    "R02c": "对照：24 小时阴跌 ≥5% 且无单小时大跌 → 买入（他说不能买）",
    "R03": "海力士美股/韩股价差偏离 72 小时中位数 ≥5% → 赌收敛，韩股开盘后平",
    "R04": "日线创 60 日新高且在 200 日线上 → 做多 5 天",
    "R04x": "同上，不加 200 日线过滤",
    "R05": "连续 6 根 4 小时阳线 → 再做多 24 小时",
    "R06": "韩股时段海力士涨跌 ≥2% → 同向做美光到美股收盘",
    "R06q": "同上，标的换成 QQQ",
    "R07": "纳指 5 日跌 ≥4% 而比特币几乎没跌 → 做空比特币 5 天",
    "R08": "上周末涨幅第一的山寨币 → 本周末做多",
    "R08h": "同上，同时做空比特币对冲",
    # --- 第二版：从第一版的结果里推出来的，全部是事后规则（见 RULES.md 第五节）---
    "R09": "事后：R01 反过来——周末偏离 ≥4% → 顺着做，周一开盘后平",
    "R10": "事后：R06 只留做空——韩股时段海力士跌 ≥2% → 做空美光到美股收盘",
    "R06n": "复核：R06 原样搬到闪迪（没看过的标的）",
    "R10n": "复核：R10 原样搬到闪迪",
    "R04u": "复核：R04 原样搬到成交量前 40 的其它币",
}

# Rules written after seeing v1 results. Their backtest numbers are in-sample by construction.
POSTHOC = {"R09", "R10"}


def _qqq_close() -> pd.Series:
    """QQQ daily closes: Yahoo for history, falling back to the QQQ perp if Yahoo is unavailable."""
    f = data.CACHE / "QQQ_yahoo_1d.csv"
    try:
        import yfinance as yf
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            s = yf.download("QQQ", start="2019-06-01", auto_adjust=False, progress=False)["Close"].squeeze().dropna()
        if len(s) > 100:
            s.index = pd.DatetimeIndex(s.index).tz_localize(None)
            s.rename("close").to_csv(f, index_label="time")
            return s
    except Exception:
        pass
    if f.exists():
        return pd.read_csv(f, index_col="time", parse_dates=["time"])["close"]
    perp = data.klines("QQQUSDT", "1d", "2026-04-01")["close"]
    perp.index = perp.index.tz_localize(None)
    return perp


def load(refresh: bool = True) -> Tuple[Data, pd.Series, List[str]]:
    d: Data = {}
    for s in rules.US_EQUITY + [rules.KR]:
        d[(s, "1h")] = data.klines(s, "1h", "2026-01-01", refresh)
    for s in rules.MAJORS:
        d[(s, "1h")] = data.klines(s, "1h", "2020-01-01", refresh)
    for s in rules.TREND:
        d[(s, "1d")] = data.klines(s, "1d", "2019-09-01", refresh)
        d[(s, "4h")] = data.klines(s, "4h", "2020-01-01", refresh)
    alts = [s for s in data.top_usdt_perps(40) if s not in ("BTCUSDT",)]
    for s in alts + ["BTCUSDT"]:
        if (s, "1d") not in d:
            d[(s, "1d")] = data.klines(s, "1d", "2021-01-01", refresh)
    return d, _qqq_close(), alts


def all_signals(d: Data, qqq: pd.Series, alts: List[str]) -> List[Signal]:
    sig: List[Signal] = []
    for s in rules.US_EQUITY:
        sig += rules.weekend_dislocation(d[(s, "1h")], s)
    for s in rules.MAJORS:
        b = d[(s, "1h")]
        sig += rules.sharp_drop(b, s, rule="R02a")
        sig += rules.sharp_drop(b, s, weekend_only=True, rule="R02b")
        sig += rules.grind_down(b, s)
    sig += rules.kr_us_premium(d[("SKHYUSDT", "1h")], d[(rules.KR, "1h")])
    for s in rules.TREND:
        sig += rules.breakout(d[(s, "1d")], s, bull_only=True, rule="R04")
        sig += rules.breakout(d[(s, "1d")], s, bull_only=False, rule="R04x")
        sig += rules.green_streak(d[(s, "4h")], s)
    sig += rules.asia_leads(d[(rules.KR, "1h")], "MUUSDT", rule="R06")
    sig += rules.asia_leads(d[(rules.KR, "1h")], "QQQUSDT", rule="R06q")
    sig += rules.catchup_down(d[("BTCUSDT", "1d")], qqq)
    daily = {s: d[(s, "1d")] for s in alts + ["BTCUSDT"]}
    sig += rules.weekend_leader(daily, hedge=False, rule="R08")
    sig += rules.weekend_leader(daily, hedge=True, rule="R08h")
    for s in rules.US_EQUITY:
        sig += rules.weekend_dislocation(d[(s, "1h")], s, rule="R09", follow=True)
    kr = d[(rules.KR, "1h")]
    sig += rules.asia_leads(kr, "MUUSDT", rule="R10", sides=(-1,))
    sig += rules.asia_leads(kr, "SNDKUSDT", rule="R06n")
    sig += rules.asia_leads(kr, "SNDKUSDT", rule="R10n", sides=(-1,))
    for s in alts:
        if s not in rules.TREND:
            sig += rules.breakout(d[(s, "1d")], s, bull_only=True, rule="R04u")
    return no_overlap(sig)
