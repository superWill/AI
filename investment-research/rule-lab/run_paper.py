"""One paper-trading cycle: refresh data, apply the rules, update state/ and state/STATUS.md.
No orders are sent anywhere; this script has no API keys and never asks for one.

    ../.venv/bin/python run_paper.py
"""
from pathlib import Path

import pandas as pd

from rulelab import page, paper, strategy

HERE = Path(__file__).resolve().parent
# v1: his primary rules as stated. Left out: R02b/R04x/R06q/R08h (variants of the same idea, would
# double the exposure) and R02c (the control he says NOT to trade).
PAPER_RULES = {"R01", "R02a", "R03", "R04", "R05", "R06", "R07", "R08"}
# v2 (started 2026-12-01): only what survived v1 — breakout, and the short half of the Korea lead.
PAPER_RULES_V2 = {"R04", "R10"}
ACCOUNTS = {"v1": (HERE / "state", PAPER_RULES), "v2": (HERE / "state" / "v2", PAPER_RULES_V2)}


def main() -> None:
    d, qqq, alts = strategy.load(refresh=True)
    allsig = strategy.all_signals(d, qqq, alts)
    now = pd.Timestamp.now(tz="UTC")
    for name, (sdir, ruleset) in ACCOUNTS.items():
        paper.use(sdir)
        res = paper.run_once([s for s in allsig if s.rule in ruleset], d, now=now)
        md = (f"# 纸面账户状态（{name}）\n\n> 更新于 {now:%Y-%m-%d %H:%M} UTC，由 `run_paper.py` 生成。纸面交易，不涉及真实资金。\n"
              f"> 规则：{'、'.join(sorted(ruleset))}\n\n" + paper.summary() + "\n")
        (sdir / "STATUS.md").write_text(md)
        print(f"{name}: opened={res['opened']} closed={res['closed']} open={res['open']} equity={res['equity']:.4f}")
    page.render(d, ACCOUNTS, now, HERE / "state" / "signals.html")


if __name__ == "__main__":
    main()
