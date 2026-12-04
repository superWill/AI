# investment-research · 给 Codex 和其他代理的工作约定

> Claude Code 读 `CLAUDE.md`；Codex 读本文件。两者规则相同，以 `CLAUDE.md` 为准，本文件只列 Codex 必须照做的部分和 playbook 路径。
> Codex 不能调用 Claude Code 的 skill / 子 agent，**直接打开下面列的 `SKILL.md` 当操作手册逐步执行**。

## 必须遵守

1. **估值先列假设（2026-12-04 起）**：任何估值、便宜还是贵、分部加总、反推定价，按 [`.claude/skills/valuation-assumptions/SKILL.md`](.claude/skills/valuation-assumptions/SKILL.md) 执行——假设表、重复计算检查表、多口径区间、现价要求什么、敏感度。没有假设表的估值结论不输出。
2. **不臆造数据**：2026-02 之后的事实必须联网查并引用来源；价格、市值、财务数字标出处（一手优先：10-K / 10-Q / S-1）。
3. **不给目标价、不给买入 / 卖出建议**：给论点变化、可选动作、三档情景；「不动」写成默认分支并写出后果。
4. **新标的先出 value-investor 判决**：按 [`.claude/skills/ticker-verdict/SKILL.md`](.claude/skills/ticker-verdict/SKILL.md) 和 [`.claude/agents/value-investor.md`](.claude/agents/value-investor.md)；判「不懂，过」就停，不用估值算术绕过去。
5. **持仓状态只在 `portfolios/`**。
6. **提交**：只 stage `investment-research/`，验证 `git diff --cached --name-only | grep -v "^investment-research/"` 无输出；绝不 `git add .`、绝不 `git commit -a`；信息用 `docs(investment): ...`、单引号。

## 其他 playbook

| 场景 | 文件 |
|---|---|
| 估值、分部加总、反推 | `.claude/skills/valuation-assumptions/SKILL.md` |
| 新标的判决 | `.claude/skills/ticker-verdict/SKILL.md` |
| 建 / 更新个股档案 | `.claude/skills/ticker-file/SKILL.md` |
| 周复盘 | `.claude/skills/weekly-review/SKILL.md` |
| 冷门公司阅读训练（烟蒂股、特殊事件、困境债券） | `.claude/skills/obscure-reading/SKILL.md`；筛选脚本 `scripts/screen_obscure.py` |
| 子 agent 提示词（价值、概率、财报、持仓纪律） | `.claude/agents/` |
