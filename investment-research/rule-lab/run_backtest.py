"""Backtest every rule on all cached history and write reports/<date>-backtest.md.

    ../.venv/bin/python run_backtest.py            # refresh data, then test
    ../.venv/bin/python run_backtest.py --offline  # use the cache as is
"""
import sys
from pathlib import Path

import pandas as pd

from rulelab import report, rules, strategy
from rulelab.engine import FEE, MIN_TRADES, SLIP_CRYPTO, SLIP_TRADFI, no_overlap, stats, to_trades, verdict

HERE = Path(__file__).resolve().parent


def by_side(trades: pd.DataFrame, rid: str) -> str:
    t = trades[trades["rule"] == rid]
    rows = ["| 方向 | 次数 | 胜率 | 扣费后均值 | 超额均值 |", "|---|---|---|---|---|"]
    for name, g in (("韩股涨 → 做多", t[t["note"].str.contains(r"=\+")]), ("韩股跌 → 做空", t[t["note"].str.contains("=-")])):
        if len(g):
            rows.append(f"| {name} | {len(g)} | {(g['net'] > 0).mean():.0%} | {g['net'].mean() * 100:+.2f}% | {g['excess'].mean() * 100:+.2f}% |")
    return "\n".join(rows)


def main() -> None:
    d, qqq, alts = strategy.load(refresh="--offline" not in sys.argv)
    trades = to_trades(strategy.all_signals(d, qqq, alts), d, rules.TRADFI)
    out = HERE / "reports"
    out.mkdir(exist_ok=True)
    trades.to_csv(out / "trades.csv", index=False)

    # Exploratory only: how sensitive is R01 to its threshold? Not used for the verdict.
    sens = ["| 阈值 | 次数 | 胜率 | 扣费后均值 |", "|---|---|---|---|"]
    for thr in (0.02, 0.03, 0.04, 0.05, 0.06):
        sig = []
        for s in rules.US_EQUITY:
            sig += rules.weekend_dislocation(d[(s, "1h")], s, thr=thr)
        st = stats(to_trades(no_overlap(sig), d, rules.TRADFI))
        sens.append(f"| {thr:.0%} | {st['n']} | " + (f"{st['win']:.0%} | {st['mean'] * 100:+.2f}% |" if st["n"] else "— | — |"))

    span = report.spans(trades)
    today = pd.Timestamp.now().strftime("%Y-%m-%d")
    passed = [r for r in strategy.RULES if r not in strategy.POSTHOC and verdict(stats(trades[trades["rule"] == r])) == "通过"]
    md = f"""# 规则回测 {today}

> 自动生成，命令 `run_backtest.py`。规则定义与出处见 [`../RULES.md`](../RULES.md)，方法与局限见 [`../README.md`](../README.md)。

## 判定口径（事先写死）

- 超额 = 扣费后收益 − 同一标的、同方向、同持有时长的无条件平均收益。做多一个本来就在涨的东西不算本事，所以判定看超额。
- 通过：成交 ≥ {MIN_TRADES} 次，扣费后均值为正，超额均值为正，且超额按时间前后两半都为正。
- t 值低于 2 的"通过"只是没被否定，不等于被证实。
- 不通过：成交 ≥ {MIN_TRADES} 次但不满足上一条。
- 样本不足：成交 < {MIN_TRADES} 次，不下结论。
- 成本：每边手续费 {FEE:.2%}；滑点加密主流 {SLIP_CRYPTO:.2%}、股票代币 {SLIP_TRADFI:.2%}。一笔交易扣两边。

## 结果

{report.table(trades)}

通过的规则：{"、".join(passed) if passed else "无"}。

## 各规则的样本区间

""" + "\n".join(f"- {r}：{s}" for r, s in span.items()) + f"""

## R01 按标的

{report.by_symbol(trades, "R01")}

## R04 按标的

{report.by_symbol(trades, "R04")}

## R06 按方向

{by_side(trades, "R06")}

## R04u 汇总口径

R04u 覆盖 {trades[trades["rule"] == "R04u"]["symbol"].nunique()} 个币。币池按今天的成交量选，活下来的才在里面，结果偏乐观。

## R06n 按方向（闪迪）

{by_side(trades, "R06n")}

## R01 阈值敏感度（仅供参考，不参与判定）

""" + "\n".join(sens) + """

## 读这张表要记住的

- R09、R10 是看了第一版结果之后写的，回测数字必然好看，只有纸面账户里之后的表现算数。
- 这些规则全部来自同一个人的帖子，阈值是我在看结果之前定的；换阈值重跑再挑好看的，就是过拟合。
- 股票代币 2026 年才上线，R01、R03、R06 的历史只有几个月，且正好是他发帖的那段行情。
- R08 的币池是按今天的成交量选的，已经死掉的币不在里面，结果偏乐观。
- 成交价用的是小时线或日线的开盘价，没有模拟盘口深度；周末股票代币的真实滑点可能比假设的大。
"""
    f = out / f"{today}-backtest.md"
    f.write_text(md)
    print(md)
    print(f"\nwritten: {f}")


if __name__ == "__main__":
    main()
