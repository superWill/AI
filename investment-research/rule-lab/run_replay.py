"""Replay the paper account over the last N days, hour by hour, into state/replay/ (the live
paper account in state/ is not touched). Same rules, same sizing, same costs as run_paper.py.

    ../.venv/bin/python run_replay.py 30        # v1 account rules
    ../.venv/bin/python run_replay.py 180 v2    # v2 account rules
"""
import shutil
import sys
from pathlib import Path

import pandas as pd

from rulelab import paper, strategy
from run_paper import ACCOUNTS

HERE = Path(__file__).resolve().parent


def main() -> None:
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    d, qqq, alts = strategy.load(refresh="--offline" not in sys.argv)
    end = pd.Timestamp.now(tz="UTC").floor("h")
    start = end - pd.Timedelta(days=days)
    name = next((a for a in sys.argv[2:] if a in ACCOUNTS), "v1")
    if name in ("v3", "v4"):
        sys.exit(f"{name} cannot be replayed: the event gate needs the prediction-market log, which only exists "
                 "from 2026-12-09 onward. Its only evidence is the forward paper account.")
    sig = [s for s in strategy.all_signals(d, qqq, alts) if s.rule in ACCOUNTS[name][1] and s.entry >= start]

    out = HERE / "state" / "replay" / name
    shutil.rmtree(out, ignore_errors=True)
    paper.use(out)

    curve = []
    for now in pd.date_range(start, end, freq="1h"):
        res = paper.run_once(sig, d, now=now)
        curve.append((now, res["equity"]))
    eq = pd.Series(dict(curve))
    peak = eq.cummax()
    j = pd.read_csv(paper.JOURNAL) if paper.JOURNAL.exists() else pd.DataFrame(columns=paper.JOURNAL_COLS)
    closed = j[j["action"] == "close"]
    md = [f"# 纸面回放（{name}）：最近 {days} 天", "",
          f"> {start:%Y-%m-%d %H:%M} 至 {end:%Y-%m-%d %H:%M} UTC，逐小时推进。规则、仓位、成本与 `run_paper.py` 相同。",
          "> 这是历史回放，不是样本外：这段行情正是规则来源的帖子所在的时段。", "",
          f"- 期末权益：{eq.iloc[-1]:.2f} U（起始 {paper.START_EQUITY:.0f} U，{(eq.iloc[-1] / paper.START_EQUITY - 1) * 100:+.2f}%）",
          f"- 最大回撤：{((eq / peak - 1).min()) * 100:.2f}%",
          f"- 开仓 {int((j['action'] == 'open').sum())} 笔，平仓 {len(closed)} 笔，因敞口已满跳过 {int((j['action'] == 'skip').sum())} 笔",
          f"- 未平仓：{res['open']} 笔", ""]
    if len(closed):
        g = closed.groupby("rule")["pnl"].agg(["count", "sum", "mean", lambda x: (x > 0).mean()])
        g.columns = ["n", "sum", "mean", "win"]
        md += ["| 规则 | 平仓笔数 | 胜率 | 累计盈亏 (U) | 单笔均值 (U) |", "|---|---|---|---|---|"]
        md += [f"| {r} | {int(v['n'])} | {v['win']:.0%} | {v['sum']:+.3f} | {v['mean']:+.4f} |" for r, v in g.iterrows()]
        worst, best = closed.nsmallest(3, "pnl"), closed.nlargest(3, "pnl")
        md += ["", "最好的三笔：" + "；".join(f"{r.rule} {r.symbol} {r.pnl:+.2f}U（{r.time[:10]}）" for r in best.itertuples()),
               "", "最差的三笔：" + "；".join(f"{r.rule} {r.symbol} {r.pnl:+.2f}U（{r.time[:10]}）" for r in worst.itertuples())]
    text = "\n".join(md) + "\n"
    (out / "REPLAY.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
