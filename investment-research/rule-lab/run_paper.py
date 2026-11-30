"""One paper-trading cycle: refresh data, apply the rules, update state/ and state/STATUS.md.
No orders are sent anywhere; this script has no API keys and never asks for one.

    ../.venv/bin/python run_paper.py
"""
from pathlib import Path

import pandas as pd

from rulelab import paper, strategy

HERE = Path(__file__).resolve().parent
# Primary rules only. Left out: R02b/R04x/R06q/R08h (variants of the same idea, would double the
# exposure) and R02c (the control he says NOT to trade).
PAPER_RULES = {"R01", "R02a", "R03", "R04", "R05", "R06", "R07", "R08"}


def main() -> None:
    d, qqq, alts = strategy.load(refresh=True)
    sig = [s for s in strategy.all_signals(d, qqq, alts) if s.rule in PAPER_RULES]
    res = paper.run_once(sig, d)
    now = pd.Timestamp.now(tz="UTC")
    md = f"# 纸面账户状态\n\n> 更新于 {now:%Y-%m-%d %H:%M} UTC，由 `run_paper.py` 生成。纸面交易，不涉及真实资金。\n\n" + paper.summary() + "\n"
    (HERE / "state" / "STATUS.md").write_text(md)
    print(f"opened={res['opened']} closed={res['closed']} open={res['open']} equity={res['equity']:.4f}")


if __name__ == "__main__":
    main()
