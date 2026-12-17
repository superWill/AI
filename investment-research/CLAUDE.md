# investment-research · 工作纪律

> 跨项目纪律见 [`../CLAUDE.md`](../CLAUDE.md)。本文件只补**投研特有**的。
> 目录结构 / 日更流程见 [`README.md`](README.md)；agent 提示词见 [`agents/`](agents/)。
> 姊妹版 `../investment-research-2007-apple/` 是互补不替代，重叠 ticker 两边都要更新、互不覆盖。

## 数据：不臆造，知识截止 2026-01

- 价格、市值、财务数据——**不凭空造**。2026-02 之后的事实必须 WebSearch 拉 + 引用来源（URL / 季报页码）。
- 估值不确定 → 标「(待核实)」，不要装确信。
- 改了 `tickers/<T>.md` 的估值/市值 → 跑 `scripts/audit_notes.py` 查陈旧；改了导航/生成页 → 跑 `scripts/build_html_site.py`。

## 账户硬约束（来自 memory）

- **期权：可用但只走两条正道**（2026-07-23 确认有权限、可卖 put）：cash-secured put（愿接货价=收钱的限价单）+ 备兑 call。禁区：买短期虚值博方向、裸卖 call、对正在减仓的内存/SOXX 腿（MU/SKHY/NVDA/TSM）卖 put、用期权放大 SOXX 敞口。短 put 义务必须记入 `portfolios/`（见 `ibkr-options-playbook`）。
- **不赌涨跌（2026-12-17 起，持有人确立）**：不买期权博方向、不做空、不碰杠杆或反向 ETF、不在事件前开仓博结果；理由里只有价格词的买卖一律不做。实在想做，出口只有卖现金担保看跌和卖备兑看涨，且不豁免五问、第七问、期权禁区和仓位上限。用户提出方向性交易时，先指回这条。全文见 `portfolios/2026-12-17-no-direction-bets-principle.md`。
- 组合真实风险对象是**半导体周期不是大盘**：betaSOXX 0.89 / betaSPY 2.31。风险讨论锚定 SOXX（见 `portfolio-soxx-factor-risk`）。

## 新名字先过 `value-investor`（2026-11-16 起）

- 组合里没有的标的，用户问「能不能买 / 值不值得买 / 买一点」时，**先派 `value-investor` 子 agent 出判决，再回答**，不要自己直接给分析。判决落到 `tickers/<T>.md`。
- 判决「不懂，过」→ 如实转述并停在那里；不要接着用 EV/IRR 把它绕过去（那是 `probability-analyst` 的活，两者分歧要并排摆出来）。
- 起因：2026-11-15 用户连问三次 ANT，三次都没调用它。
- 语料：股东信 1977–1997 在 `data/brk-annual-reports/letters/`，年报全文 1998–2025 在 `data/brk-annual-reports/txt/`（本机，不进仓库；缺了跑 `scripts/fetch_buffett_letters.py`）。

## 估值先列假设（2026-12-04 起，常驻）

- 任何估值、「便宜还是贵」、分部加总、反推定价，**先走 `.claude/skills/valuation-assumptions/SKILL.md`**：假设表（取值 / 依据 / 区间或概率 / 什么会证明它错）→ 重复计算检查表（负债守恒、资产和它的收益只算一次、全摊薄股本、递延税）→ 多口径区间 + 现价要求什么 + 敏感度。
- 没有假设表的估值结论不发出。起因：段永平点评伯克希尔估值帖「全资子公司的债务也是债务……PE 为什么是 12」；我们的 BRK-B 7/30 三段拆解犯过同样的错。

## 表达纪律

- 不给「目标价」「建议买入/卖出」——给的是**论点变化 + 可选动作 + 三档情景（悲观/基准/乐观）IRR**。
- 持仓状态只在 `portfolios/` 记，研究记录不等于持仓记录，避免双源真相。

## 环境

```bash
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/fetch_quotes.py
```

## 提交流程（2026-08-17 起，本项目覆盖 [`../CLAUDE.md`](../CLAUDE.md) 的分支纪律）

- **直接在 `main` 上提交，不开分支。** 上层 `../CLAUDE.md` 的「一类改动一个 branch / 在 main 上先开 branch」**对投研不适用**——用户已明确改为 main 直提。
- **每次调研产出落盘后可直接 commit + push，不必每次征求同意。** 这是常驻授权，仅限本目录。
- 用 `docs(investment): ...` scope。

### ⚠️ 但这三条是硬约束，每次都要做

1. **提交前先确认当前分支**：`git branch --show-current`。（曾因未确认而在分支切换后提错位置。）
2. **只 stage `investment-research/`**：`git add investment-research/`，然后必须验证零跨目录混入：
   `git diff --cached --name-only | grep -v "^investment-research/"` —— 有输出就停下。
3. **这是 monorepo，`/Users/songzijian/Coding/AI` 下同时跑着 embedded-gateway / iOS 等其他会话的改动**（见 memory `stay-in-investment-lane`）。**绝不 `git add .`、绝不 `git commit -a`。**
