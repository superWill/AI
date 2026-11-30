"""Markdown rendering of backtest statistics."""
from __future__ import annotations

from typing import Dict

import pandas as pd

from .engine import stats, verdict
from .strategy import POSTHOC, RULES


def _pct(x) -> str:
    return "—" if x is None or x != x else f"{x * 100:+.2f}%"


def table(trades: pd.DataFrame) -> str:
    rows = ["| 规则 | 内容 | 次数 | 胜率 | 扣费后均值 | 中位数 | 超额均值 | 超额 t 值 | 超额前半 | 超额后半 | 判定 |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for rid, desc in RULES.items():
        st = stats(trades[trades["rule"] == rid])
        if st["n"] == 0:
            rows.append(f"| {rid} | {desc} | 0 | — | — | — | — | — | — | — | 样本不足 |")
            continue
        rows.append(f"| {rid} | {desc} | {st['n']} | {st['win']:.0%} | {_pct(st['mean'])} | "
                    f"{_pct(st['median'])} | {_pct(st['excess'])} | {st['t']:.2f} | {_pct(st['first_half'])} | "
                    f"{_pct(st['second_half'])} | {verdict(st)}{'（事后，不算数）' if rid in POSTHOC else ''} |")
    return "\n".join(rows)


def by_symbol(trades: pd.DataFrame, rid: str) -> str:
    t = trades[trades["rule"] == rid]
    if t.empty:
        return "（无成交）"
    rows = ["| 标的 | 次数 | 胜率 | 扣费后均值 | 超额均值 |", "|---|---|---|---|---|"]
    for sym, g in sorted(t.groupby("symbol"), key=lambda kv: -len(kv[1])):
        rows.append(f"| {sym} | {len(g)} | {(g['net'] > 0).mean():.0%} | {_pct(g['net'].mean())} | {_pct(g['excess'].mean())} |")
    return "\n".join(rows)


def spans(trades: pd.DataFrame) -> Dict[str, str]:
    out = {}
    for rid in RULES:
        t = trades[trades["rule"] == rid]
        if len(t):
            out[rid] = f"{t['entry'].min():%Y-%m-%d} 至 {t['entry'].max():%Y-%m-%d}"
    return out
