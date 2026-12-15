# AI 在软件开发与横向企业知识工作中的应用（截至 2026-12-15）

> 标注口径：**【一手】**= 公司公告 / 财报 / SEC 文件 / 报告原文；**【二手】**= 媒体或研究机构转述；**【估计】**= 第三方估算；**【调查】**= 问卷调查。
> 核实深度：**(已开原文)** = 本次直接打开了该页面；**(仅检索摘要)** = 只看到搜索摘要，未打开原文，使用前应复核。
> 置信度：HIGH ≥80% / MED 50–80% / LOW 20–50%。单一来源的数字一律封顶 MED。
> 范围：全球，不含中国本土产品。不含买卖建议与目标价。

---

## 问题一：2026 年底最大的 AI 编程产品是谁、增长多快？前沿实验室的 API 收入里有多少是编程？

### Takeaway
编程是目前唯一被多家公司财报和 SEC 文件同时证实的「十亿美元级以上」AI 应用品类：Cursor 并入 SpaceX 后 48 天贡献 $6.08 亿收入（折年约 $46 亿），Anthropic 2026 上半年收入 $162.86 亿且主要是按量计费，Lovable、Replit 等面向非程序员的建站工具年化收入在 $5–6 亿量级。但「API 收入里编程占多少」没有任何一家公司披露过——Anthropic 的 S-1 没有 Claude Code 单列收入，只能靠间接指标推。

### Cited Findings

**A. 编码助手 / IDE（人在回路）**

- Cursor（Anysphere）：SpaceX 于 2026-08-14 完成收购，隐含股权价值 $600 亿，GAAP 收购对价 $425 亿，另有 $234 亿归属于收购后服务期的股权奖励；自交割日至 2026-09-30，Cursor 为 SpaceX 合并报表贡献收入 **$6.08 亿**。【一手，已开原文，HIGH】 — [SpaceX 8-K 附件](https://www.sec.gov/Archives/edgar/data/0001181412/000162828026066482/spaceexplorationtechnologi.htm)
- 同一文件未披露 Cursor 的 ARR、客户数、用户数、单独成本或备考收入。【一手，已开原文】 — [SpaceX 8-K 附件](https://www.sec.gov/Archives/edgar/data/0001181412/000162828026066482/spaceexplorationtechnologi.htm)
- Cursor 年化收入的二手数字彼此不一致：2026 年 6 月 B2B 年化约 $26 亿（AI Magazine 引 Reuters）；2026 年 5 月年化 $30 亿（维基百科引 Bloomberg）。两者口径可能不同（仅 B2B vs 全部）。【二手，仅检索摘要，MED】 — [AI Magazine](https://aimagazine.com/news/cursor-the-ai-coding-agent-spacex-bought-in-a-us-60bn-deal)；[Wikipedia: Cursor (company)](https://en.wikipedia.org/wiki/Cursor_(company))
- Cursor 早期里程碑：2025-01 过 $1 亿年化，2025-06 过 $5 亿，2025-06 以 $99 亿估值融资 $9 亿。【二手，仅检索摘要，HIGH】 — [Wikipedia: Cursor (company)](https://en.wikipedia.org/wiki/Cursor_(company))
- Cursor 据称已于 2026-11-30 更名为 Grok Build。【二手，单一聚合来源，LOW–MED，待核实】 — [AI Business Weekly](https://aibusinessweekly.net/p/claude-code-statistics)
- GitHub Copilot：最后一次披露的付费订阅数是 2026 年 1 月财报会上的 470 万，同比 +75%。【一手经二手转述，仅检索摘要，HIGH】 — [TechCrunch 2026-01-29](https://techcrunch.com/2026/01/29/satya-nadella-insists-people-are-using-microsofts-copilot-ai-a-lot)
- 微软 FY27 Q1 财报会（2026-10-28）没有更新 GitHub Copilot 订阅数。Nadella 称：代理生成的 PR 过去 6 个月增长 6 倍，平台上超过三分之一的 PR 由代理发起；按量计费生效后，GitHub 代理功能的 credit 消耗翻倍以上；MAI Code Flash 上月在 GitHub Copilot 内有 300 万用户。CFO Hood 称 M365 商业云超预期是因为「GitHub Copilot 采用和使用更强」。【一手电话会实录，已开原文，HIGH】 — [Motley Fool 实录](https://www.fool.com/earnings/call-transcripts/2026/10/29/microsoft-msft-q1-2027-earnings-call-transcript/)
- GitHub Copilot 于 2026-06-01 从「premium request」改为按量计费（GitHub AI Credits，1 credit = $0.01）；代码补全仍不限量。各套餐含多少 credit，不同来源说法冲突（Pro 含 1,000 还是 1,500），未对照 GitHub 官方文档。【二手，仅检索摘要，MED】 — [clearly.sh](https://www.clearly.sh/blog/github-copilot-premium-requests-ai-credits-explained-2026)；[Developers Digest](https://www.developersdigest.tech/rate-limits/copilot)

**B. 自主编码代理（终端 / 云端代理）**

- Claude Code：公司最后一次披露的独立数字是 2026-02-12，年化收入 >$25 亿，自 1 月 1 日翻倍，企业占一半以上；此前 2025-09 为 >$5 亿、2025-11 为 $10 亿。【一手经二手转述，仅检索摘要，HIGH】 — [Constellation Research](https://constellationr.com/insights/news/anthropics-claude-code-revenue-doubled-jan-1)；[AI Business Weekly](https://aibusinessweekly.net/p/claude-code-statistics)
- Anthropic 的 S-1（2026-10-26）和 S-1/A（2026-11-02）**没有** Claude Code 的单列收入、用户数或收入占比。【二手转述文件内容，已开转述页，HIGH】 — [AI Business Weekly](https://aibusinessweekly.net/p/claude-code-statistics)；[PPC Land](https://ppc.land/anthropics-ipo-filing-shows-16-3bn-of-revenue-and-no-plan-to-sell-ads/)
- 「Claude Code 2026 年 5 月年化 $80 亿」这个数字：Sacra 页面未注明来源，FourWeekMBA 自己说是外推，AI Business Weekly 称无法追溯并已删除。【估计，LOW，不应引用为事实】 — [Sacra](https://sacra.com/research/anthropics-s1/)；[FourWeekMBA](https://fourweekmba.com/ai-claude-code-run-rate-agentic-layer/)；[AI Business Weekly](https://aibusinessweekly.net/p/claude-code-statistics)
- S-1 披露（经 The New Stack 等转述）：非编程的 Enterprise 用户月均花费低于 $75，而使用 Claude Code 的前 5% 用户花费约为其 20 倍。【一手经二手转述，MED】 — [PPC Land](https://ppc.land/anthropics-ipo-filing-shows-16-3bn-of-revenue-and-no-plan-to-sell-ads/)
- OpenAI Codex：周活用户 2026 年 2 月不足 100 万 → 4 月 8 日 300 万（Altman）→ 6 月初 500 万 → 7 月 14 日 800 万（该数字合并了 ChatGPT Work，不是纯 Codex）。约五分之一用户是非开发者的知识工作者，增速是开发者的三倍多。未找到 Codex 收入数字。【一手公司自报经二手转述，仅检索摘要，MED】 — [Constellation Research](https://constellationr.com/insights/news/openai-touts-broadening-codex-usage-5-million-weekly-active-users)；[Axios 2026-06-02](https://axios.com/2026/06/02/openai-codex-knowledge-workers)；[The New Stack](https://thenewstack.io/gpt-5-6-codex-user-surge/)
- JetBrains Developer Ecosystem 2026（15,000+ 专业开发者，2026 年 5–7 月）：90% 每周至少一次在工作中使用编码代理，68% 每天使用；工作中使用的工具份额：Claude Code 39%（1 月为 18%）、GitHub Copilot 21%（1 月 29%）、OpenAI Codex 16%（1 月约 3%）、Cursor 12%（1 月 18%）。【调查，经二手转述，MED】 — [@IT (ITmedia)](https://atmarkit.itmedia.co.jp/ait/spv/2609/21/news019.html)；[AI Business Weekly](https://aibusinessweekly.net/p/claude-code-statistics)
- Stack Overflow 2026 开发者调查：66% 使用编码代理，63% 使用聊天机器人，17% 不用 AI 工具；近半数在「容易核对」时信任 AI 输出，只有 6.6% 愿意把重要决定交给它。样本量两处说法不同（30,000+ vs 16,664）。【调查，仅检索摘要，MED】 — [Stack Overflow Blog](https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/)；[The Register](https://theregister.com/software/2026/10/10/stack-overflow-survey-finds-devs-hooked-on-ai-but-not-totally-sold-on-its-judgment/5301662)
- Menlo Ventures（2026-11，约 400 名美国企业决策者调查）：Claude Code + Codex 合计约占企业编程支出 $340 亿中的 $240 亿（70%），未拆分两者。【调查型估计，经二手转述，LOW–MED】 — [AI Business Weekly](https://aibusinessweekly.net/p/claude-code-statistics)

**C. 面向非程序员的应用生成器（vibe coding）**

- Lovable：2026 年 2 月 ARR $4 亿（146 名员工）；2026-06 称年化收入超 $5 亿、每周 100 万个新项目；其 ARR 定义是「上月收入 ×12」。【一手公司自报经二手，仅检索摘要，MED–HIGH】 — [TechCrunch 2026-03-11](https://techcrunch.com/2026/03/11/lovable-says-it-added-100m-in-revenue-last-month-alone-with-just-146-employees/)；[Bloomberg 2026-03-12](https://www.bloomberg.com/news/articles/2026-03-12/vibe-coding-startup-lovable-hits-400-million-recurring-revenue)；[TechCrunch 2026-06-09](https://techcrunch.com/2026/06/09/lovable-says-it-has-hit-500m-in-annualized-revenue-with-1-million-new-projects-a-week/)
- Lovable 之后报道称超过 $6 亿；Sacra 估计 2026 年 9 月为 $6 亿；8 月以 $133 亿估值融资 $4 亿。【二手 / 估计，仅检索摘要，MED】 — [AI Magazine](https://aimagazine.com/news/lovable-europes-vibe-coding-platform-crosses-us-600m-arr)；[Sacra: Lovable](https://www.sacra.com/c/lovable)；[VKTR](https://www.vktr.com/ai-platforms/lovable-raises-400-million-at-133-billion-valuation/)
- Replit：Sacra 估计 2026 年 4 月年化 $5.25 亿（2025 年底 $3 亿）；2026 年 3 月融资估值 $90 亿。【估计，仅检索摘要，MED】 — [Sacra](https://sacra.com/research/replit-passes-500m-year/)

**D. 前沿实验室收入与编程占比的间接证据**

- Anthropic 收入（S-1，经 PPC Land 转述）：2024 年 $3.86 亿；2025 年 $45.85 亿；2026 Q1 $47.31 亿；Q2 $115.55 亿；上半年 $162.86 亿；Q2 营业利润 $9.74 亿（唯一披露的盈利季度）；上半年营业亏损 $6.93 亿；算力与基础设施成本占 Q2 收入 48%（2025 Q1 为 251%）。【一手经二手转述，已开转述页，HIGH】 — [PPC Land](https://ppc.land/anthropics-ipo-filing-shows-16-3bn-of-revenue-and-no-plan-to-sell-ads/)
- Anthropic Q3 2026 收入约 $168–170 亿（文件只给了倍数，美元数是转述方换算）。【二手换算，MED】 — [PPC Land](https://ppc.land/anthropics-ipo-filing-shows-16-3bn-of-revenue-and-no-plan-to-sell-ads/)；[Sacra](https://sacra.com/research/anthropics-s1/)
- Anthropic 客户结构（截至 2026-09-30）：过去十二个月收入 >$10 万的客户 11,900+（一年前 950+）；>$100 万的 1,900+；>$1,000 万的约 250；净收入留存约 900%（不含 Pro/Max 订阅者）；前五大客户约占前九个月收入 25%；云市场渠道（Amazon/Google/Microsoft）约占上半年收入 48%；约 7% 的收入来自后来被认定违反使用或商业条款的客户。【一手经二手转述，已开转述页，MED–HIGH】 — [PPC Land](https://ppc.land/anthropics-ipo-filing-shows-16-3bn-of-revenue-and-no-plan-to-sell-ads/)
- 按量计费（API + Claude Code）约占 Anthropic 上半年收入 80%（约 $130.6 亿 / $162.9 亿）。此数来自二手博客，PPC Land 的转述中说文件未给出拆分——**两个二手来源互相矛盾**。【二手，LOW–MED，待对照 S-1 原文】 — [FocusAlpha](https://focusalpha.ai/blog/anthropic-ipo-s1-financial-model-2028-revenue)；矛盾见 [PPC Land](https://ppc.land/anthropics-ipo-filing-shows-16-3bn-of-revenue-and-no-plan-to-sell-ads/)
- Anthropic 年化收入（run-rate）序列，来源质量不一：2025 年底约 $90 亿 → 2026-04 公司称 >$300 亿 → 2026-05 $470 亿（随 Series H 披露）→ 7 月底 $650 亿（CNBC 引投资者更新）→ 10 月约 $700 亿（Sacra 估计）→ 10 月 31 日 $810 亿（二手博客；但 PPC Land 称文件中该数字为空白）。另有一篇称 9 月已过 $1,000 亿（引 NYT），与上述序列冲突。【混合；$300 亿与 $470 亿为公司口径 HIGH，其余 LOW–MED】 — [VentureBeat](https://venturebeat.com/technology/anthropic-says-it-hit-a-30-billion-revenue-run-rate-after-crazy-80x-growth)；[OfficeChai](https://officechai.com/ai/anthropic-says-its-revenue-run-rate-has-now-touched-47-billion/)；[Sacra](https://sacra.com/research/anthropics-s1/)；[DigestAI](https://digestai.news/story/anthropic-ipo-filing-reveals-81b-annualized-run-rate-and-79-usage-base)；[Enterprise DNA](https://enterprisedna.co/resources/news/anthropic-100-billion-revenue-run-rate-ipo-november-2026)
- Sacra 称 Cursor 是 Anthropic 的「头号客户」，并称 Meta 把内部 Claude Code 用量削减 50%、微软削减约 35%；均未注明出处。【估计/未注明来源，LOW】 — [Sacra](https://sacra.com/research/anthropics-s1/)
- OpenAI：Reuters 报道 2026 年 9 月年化收入近 $500 亿（经二手博客转述）；企业收入占比的三个二手说法相差一个数量级（$50 亿+ vs $400 亿），不可用。【二手，仅检索摘要，LOW–MED】 — [Second Talent](https://www.secondtalent.com/resources/chatgpt-statistics/)；[Value Add VC](https://valueaddvc.com/blog/openai-enterprise-revenue-2026-what-we-know-about-contracts-seats-and-arr)；[Enterprise DNA](https://enterprisedna.co/resources/news/openai-enterprise-revenue-overtakes-consumer-40-billion-arr-2026/)
- OpenRouter《State of AI 2026》（2025-12 至 2026-11，共 3.13 quadrillion 即约 3,130 万亿 token、2,090 亿次请求，年 token 量增长 25 倍）：
  - 付费 token 增长 52 倍，支出只增长 8.4 倍，混合单价从每百万 token $0.88 降到 $0.14（−84%）。
  - 「代理型」密钥 11 月发出 79% 的 token（2025-12 约 19%），占支出 54%；10 月代理型请求平均约 86,200 token，人工请求约 3,500；代理型用量的 99% 是输入 token。
  - 编程支出份额：Anthropic 1 月 19 日当周 76% → 11 月 9 日当周 39%；OpenAI 在 9 月 28 日当周以 28% 对 25% 超过 Anthropic（四周滚动）；三家开放权重实验室（Moonshot 13%、Z.ai 12%、DeepSeek 9%）合计 34%，一年前 4%。编程 token 份额：DeepSeek 从 3% 升到 36%。
  - 报告**没有**给出编程占全部 token 或全部支出的总占比；最接近的是「软件实现」占已分类 token 的 18%。
  - 报告自述「OpenRouter 不是整个市场」；价格图只含付费用量，不含自带密钥、转售与内部账户。
  【一手报告，已开原文，HIGH（对 OpenRouter 自身）；对全市场代表性 LOW】 — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- Anthropic Economic Index（2026-03 报告）：编程仍是最常见用途，计算机与数学类职业任务占 Claude.ai 对话的 35%；编程正从 Claude.ai 转向一方 API 上的自动化工作流。【一手，仅检索摘要，MED】 — [Anthropic Economic Index 2026-03](https://www.anthropic.com/research/economic-index-march-2026-report)

### Inferences
- [COMPUTED] Cursor 8 月 14 日至 9 月 30 日共 48 天贡献 $6.08 亿，简单折年约 $46 亿（608 ÷ 48 × 365）。这高于年中 $26–30 亿的二手数字，方向一致但不能直接当 ARR：收购会计可能调整递延收入，也不清楚是否含与 SpaceX 内部的交易。置信度 MED。
- [INFERRED] 按可核实收入排序，2026 年底的编程产品大致是：Claude Code（最后披露 >$25 亿，之后未再披露，真实规模很可能大得多但没有一手数字）≈ Cursor（折年约 $46 亿）> GitHub Copilot（付费 470 万，收入未披露）> Codex（只有用户数）> Lovable（约 $6 亿）≈ Replit（约 $5 亿，估计）。Claude Code 与 Cursor 谁更大，现有一手证据无法判定。
- [INFERRED] 「编程占 API 收入多少」只能给区间，不能给点：下界约 18%（2026-02 Claude Code ÷ 全公司 run-rate，且只算 Claude Code 自己，不含 Cursor 等客户的 API 消耗）；上界没有可靠锚。前五大客户占 25%、Cursor 被称为头号客户、Claude Code 重度用户花费是普通企业用户 20 倍，三条合起来指向「编程是 Anthropic 收入的最大单一来源」，但具体比例属于 [GUESS]。
- [INFERRED] 份额变化很快且方向不利于先行者：JetBrains 调查里 Copilot 与 Cursor 半年内份额各掉约三分之一，Codex 从 3% 到 16%；OpenRouter 上 Anthropic 的编程支出份额十个月内从 76% 掉到 39%。编程工具的切换成本看起来很低。
- [INFERRED] token 量增 52 倍而支出只增 8.4 倍，说明「用量」类指标（token、work unit）会严重高估收入增长，读任何以用量为主的披露都要打折。

### Gaps
- Claude Code 2026 年 2 月之后的收入：**未找到**一手数字。S-1 原文超过抓取上限，未能直接打开；所有 S-1 数字均为二手转述。
- 编程占 Anthropic / OpenAI API 收入的比例：**未找到**，两家均未披露。
- Codex 收入、GitHub Copilot 收入与最新付费数：**未找到**。
- Cursor 独立的 ARR、毛利率、对 Anthropic 的采购额：**未找到**；模型成本吃掉多少毛利没有一手数据。
- Windsurf、Devin（Cognition）、Amazon Q Developer / Kiro、Google 的编码产品、Bolt、v0：本次未检索到 2026 年下半年的可靠数字，**未覆盖**。
- Anthropic 是否已完成 IPO、定价与日期：检索结果只到「预计 11 月上市」，**未核实**。

---

## 问题二：哪些企业代理品类有可度量结果的生产部署，哪些主要还是试点？

### Takeaway
有收入规模和生产证据的只有两类：客服代理（Agentforce、Fin、Sierra，按解决量计费，有公开的解决率）和 IT/员工服务流程（ServiceNow，AI 合同额目标 $17 亿）。办公套件副驾驶有席位规模（M365 Copilot 3,000 万付费席位）但缺少结果指标；销售/营销代理、财务/人力/采购后台、安全运营代理基本只有产品发布和厂商说法，没有可核对的收入或结果数字。

### Cited Findings

**A. 客服代理 —— 有规模收入，有结果指标**

- Salesforce Agentforce：FY27 Q2（2026 年 8 月）披露 Agentforce ARR 超过 $15 亿，同比 +240% 以上；Agentforce + Data 360 ARR 近 $39 亿。【一手经二手转述，仅检索摘要，MED–HIGH】 — [Let's Data Science](https://letsdatascience.com/news/salesforce-drops-agentforce-arr-from-q3-results-reports-72b-bf781284)
- Salesforce FY27 Q3 新闻稿（2026-12-02）**不再披露 Agentforce ARR**，改报「Agentic Work Units」：累计 152 亿、Q3 为 72 亿，且 Q3 口径新并入了 Fin 和 Qualified，历史未重述。同稿：季度收入 $116 亿（+13%，含 Informatica $4.7 亿）；Slackbot 月活 200 万+，环比 +75%；高级版许可约占 Sales/Service Cloud 许可的 6%；Salesforce MCP 服务器周调用环比增长 6 倍以上；公布了供 Claude、Copilot、ChatGPT 等外部代理接入的「无界面平台访问」定价。【一手，已开原文，HIGH】 — [Salesforce FY27 Q3 新闻稿](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)
- Salesforce 于 2026-06 宣布以约 $36 亿收购 Fin（原 Intercom），2026-09-10 完成；10-Q 记对价约 $33.5 亿现金，并称 Fin 的财务结果「不重大」；Fin 有 30,000+ 客户。【一手 10-Q 与新闻稿经二手，仅检索摘要，HIGH】 — [CNBC 2026-06-15](https://www.cnbc.com/2026/06/15/salesforce-ai-customer-service-fin-acquistion.html)；[BigDATAwire](https://www.hpcwire.com/bigdatawire/this-just-in/salesforce-completes-acquisition-of-fin/)；[Salesforce 10-Q (2026-10-31)](https://www.sec.gov/Archives/edgar/data/0001108524/000110852426000260/crm-20261031.htm)
- Salesforce 于 2026-04-01 完成收购 Qualified（营销/入站线索代理），10-Q 记对价 $12 亿。【一手，仅检索摘要，HIGH】 — [Salesforce 10-Q (2026-07-31)](https://www.sec.gov/Archives/edgar/data/0001108524/000110852426000190/crm-20260731.htm)
- Fin 解决率：厂商自报 7,000+ 客户平均 71%（2025-12 第三方转述为 67%）；一份独立实测在 500 张真实工单上只有 38%。【厂商一手 vs 独立小样本，仅检索摘要，MED】 — [Fin 官网对比页](https://fin.ai/learn/fin-vs-sierra)；[rework 汇总](https://resources.rework.com/tools/ai-agents/best-ai-agents-for-customer-service-2026)
- Fin 定价：公开价 $0.99 / 次解决。Sacra 称 Fin ARR 约 $4 亿、增速 27%。【定价为厂商公开；ARR 为估计，仅检索摘要，MED】 — [Fin 官网](https://fin.ai/learn/sierra-vs-decagon-vs-ada)；[Sacra](https://sacra.com/research/sierra-vs-decagon/)
- Sierra：2026-05 以约 $158 亿估值完成 $9.5 亿 E 轮；ARR 估计不一——Sacra 称 2026-05 约 $2 亿、2026-10 约 $4 亿（2025 年底 $1.3 亿）；创始人自述「七个季度到 $1 亿，八个季度到 $1.5 亿」。不公布价格，第三方估计约 $1.5 / 次解决、首年 $15–35 万。【估计，仅检索摘要，LOW–MED】 — [Sacra](https://sacra.com/research/sierra-vs-decagon/)；[everything-pr](https://everything-pr.com/sierra-ai)
- Decagon：2026-01 以 $45 亿估值融资 $2.5 亿；ARR 只有 $3,500 万与约 $7,000 万两个互相矛盾的第三方估计。【估计，仅检索摘要，LOW】 — [Wikipedia: Decagon](https://en.wikipedia.org/wiki/Decagon_(company))；[dragapp](https://www.dragapp.com/blog/decagon-vs-sierra/)
- Klarna：员工数从 2022 年约 5,527 降到 2025 年约 2,907，主要靠自然流失和冻结招聘；AI 助手自称相当于 700→800 名全职客服；但公司也曾从市场、工程、法务抽调员工回补客服。CEO 预计 2030 年前再减约三分之一。【公司自述经二手，仅检索摘要，MED】 — [Fortune 2026-02-17](https://fortune.com/2026/02/17/klarnas-ceo-dario-amodei-ai-white-collar-workforce-shrink-2030/)；[CX Today](https://www.cxtoday.com/contact-center/klarna-redeploys-staff-to-customer-service-pulls-from-marketing-engineering-and-legal-teams/)

**B. IT 服务 / 员工服务流程 —— 有合同额，结果指标偏厂商口径**

- ServiceNow Q3 2026（2026-10-28）：AI 净新增 ACV 同比 +65%；$100 万以上 AI 交易数增长 4.5 倍；把年底 AI ACV 目标从 $15 亿上调到 $17 亿（年内第二次上调）；Control Tower 净新增 ACV 同比 6 倍以上；EmployeeWorks 不到三个季度达到 $1 亿 ACV；年初至今生产环境中的代理消耗同比 13 倍；订阅收入 $39.88 亿（+21%）。同时：大型 AI 交易的部署支持使 Q3 订阅收入减少约 25 个基点、Q4 预计 50 个基点；财报后股价大跌。【一手经二手转述，仅检索摘要，MED–HIGH】 — [Efficiently Connected](https://www.efficientlyconnected.com/servicenow-q3-2026-agentic-ai-results/)；[Quartr](https://quartr.com/events/servicenow-inc-now-q3-2026_3gnKPsN5)

**C. 办公套件副驾驶 —— 有席位规模，缺结果证据**

- Microsoft 365 Copilot 付费席位：2026-01 为 1,500 万 → 2026-04-29 披露 2,000 万 → 2026-07（FY26 Q4）超过 3,000 万。【一手经二手转述，仅检索摘要，MED–HIGH】 — [GCN](https://gcn.com/microsoft-365-copilot-added-million-paying/20188/)；[LicenseQ](https://licenseq.com/microsoft-fy27-q1-results-explained/)
- FY27 Q1（2026-10-28）微软**没有更新**席位数，CFO 被直接问到时确认不更新。披露的是：日活环比近 +50%、同比 5 倍以上；50,000+ 席位的客户数同比 8 倍以上；Volkswagen 计划部署到 33 万+ 员工；90% 的 Copilot 查询走 Auto 模式（跨模型路由）；高级席位（M365 Copilot、E5、E7 合计）「已达数百万付费席位」；M365 商业付费席位增长 5%（上季 7%）。【一手电话会实录，已开原文，HIGH】 — [Motley Fool 实录](https://www.fool.com/earnings/call-transcripts/2026/10/29/microsoft-msft-q1-2027-earnings-call-transcript/)；[UC Today](https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing)
- 微软代理平台指标（同一电话会）：Agent 365 注册表中 5,000 万+ 代理，环比 +30% 以上；经 Purview 审计的代理活动 76 亿+，环比 5 倍；Foundry 客户 12 万+，收入同比增长两倍以上。【一手电话会实录，已开原文，HIGH】 — [Motley Fool 实录](https://www.fool.com/earnings/call-transcripts/2026/10/29/microsoft-msft-q1-2027-earnings-call-transcript/)
- Slackbot 月活 200 万+（见上 Salesforce 新闻稿）。【一手，已开原文】 — [Salesforce FY27 Q3 新闻稿](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)

**D. 企业搜索 / 知识助手 —— 有收入，规模中等**

- Glean：2026-05-28 宣布 ARR 超 $3 亿，距 $1 亿约 15 个月（2025-12 为 $2 亿）。TechCrunch 指出其采用消耗模式，$3 亿「不能完全算传统 ARR」。【一手公司公告 + 二手评论，仅检索摘要，HIGH】 — [Glean 新闻稿](https://glean.com/press/glean-surpasses-300m-arr-unrivaled-enterprise-context-fuels-ai-adoption)；[TechCrunch 2026-05-28](https://techcrunch.com/2026/05/28/gleans-top-line-crosses-300m-as-ai-budget-cutting-becomes-its-major-selling-point/)

**E. 销售 / 营销代理 —— 以收购和发布为主**

- 唯一硬数据是 Salesforce 以 $12 亿买下 Qualified（见上）。未找到任何销售/营销代理产品的独立收入或转化结果数据。【一手，仅检索摘要】 — [Salesforce 10-Q (2026-07-31)](https://www.sec.gov/Archives/edgar/data/0001108524/000110852426000190/crm-20260731.htm)
- MIT NANDA 报告的一个旁证：约一半生成式 AI 预算投向销售和营销，而较清晰的回报出现在枯燥的后台自动化。【研究报告经二手，仅检索摘要，MED】 — [agentmodeai 评述](https://agentmodeai.com/the-mit-genai-pilot-failure-claim/)

**F. 安全运营 —— 捆绑进平台，无单列收入**

- CrowdStrike：Charlotte AI 改为随合格模块附带的平台权益并按月给 credit；2026-03 发布 Charlotte AI AgentWorks 生态；截至 2026 年 8 月季度末 ARR $58.4 亿（+25%）。Charlotte AI 收入不单列，也不公布价格。【一手新闻稿经检索，仅检索摘要，MED–HIGH】 — [CrowdStrike IR](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-launches-charlotte-ai-agentworks-ecosystem-building)；[Flamingo](https://www.flamingo.run/blog/crowdstrike-charlotte-ai)
- 微软 FY27 Q1 电话会未提及 Security Copilot；GitHub Advanced Security 收入同比 +50% 以上。【一手电话会实录，已开原文】 — [Motley Fool 实录](https://www.fool.com/earnings/call-transcripts/2026/10/29/microsoft-msft-q1-2027-earnings-call-transcript/)

**G. 财务 / 人力 / 采购后台 —— 基本是厂商说法**

- 检索到的内容几乎全是厂商指南：应付账款是最常见的首个落点，其次是对账和月结；一份指南自己承认这些「还不算代理项目，更像高级 RPA 或 AI 增强」。「代理可自动解决 80% 应付异常」是营销文案，不是测量数据。【厂商内容，仅检索摘要，LOW】 — [Houseblend](https://www.houseblend.io/articles/ai-agents-finance-cfo-guide-2026)；[ChatFin](https://chatfin.ai/blog/ap-automation-by-ai-agents-the-complete-2026-accounts-payable-forecast/)

### Inferences
- [INFERRED] 按证据强度分三档：**规模收入已证实** —— 客服代理（Agentforce 8 月 ARR >$15 亿）、IT/员工服务流程（ServiceNow AI ACV 目标 $17 亿）、办公副驾驶（3,000 万付费席位，按 $30/席/月的标价上限粗算年化约 $108 亿，但 $30 标价来自训练记忆、本次未核实，实际折扣也未知，[COMPUTED 上限，非收入]）、企业搜索（Glean $3 亿）。**有产品无数字** —— 安全运营、销售/营销。**主要是试点和厂商说法** —— 财务/人力/采购。
- [INFERRED] 两家龙头同一季度都停止披露最直接的指标（Salesforce 不报 Agentforce ARR，微软不报 Copilot 席位），改报用量类指标（work unit、日活）。结合 OpenRouter「token 增 52 倍、支出增 8.4 倍」的事实，用量指标对收入的指示力弱。停报的原因两家都没解释，把它解读为增长放缓属于 [GUESS]，但作为投资者应把「指标口径变更」本身记为一个未解决的疑点。
- [INFERRED] 客服是唯一有独立可比结果指标（解决率）的品类，而且厂商自报（67–71%）与独立小样本实测（38%）差距很大——真实水平取决于工单类型，厂商数字应视为上限。
- [INFERRED] 人员影响的公开证据仍集中在 Klarna 一家，且它既减员又回补客服，不能当作「AI 替代客服已被证实」的干净样本。
- [INFERRED] 独立客服代理公司正在被平台收编（Fin → Salesforce $36 亿，Qualified → Salesforce $12 亿）；Fin 有 30,000+ 客户而财务结果对 Salesforce「不重大」，说明该品类单家收入规模相对大型 SaaS 仍小。

### Gaps
- Agentforce 2026 年 8 月之后的 ARR、付费交易数：**未找到**（公司停止披露）。
- M365 Copilot 2026 年 7 月之后的席位数、Copilot 收入、活跃率（付费席位中实际使用的比例）：**未找到**。
- Google Workspace Gemini、Amazon Q Business、Workday、SAP Joule、UiPath、Zendesk、Palo Alto Cortex AgentiX、Microsoft Security Copilot 的采用或收入数字：检索未返回可用结果，**未找到**。
- Harvey 等垂直法律产品不在本题范围，未检索到 ARR。
- Salesforce「削减 4,000 名客服」一类人员影响说法：本次检索**未能核实**。
- 客服解决率的大样本独立研究：**未找到**，只有厂商数字和一份 500 工单的评测。
- 各品类的毛利率 / 单位经济（每次解决的模型成本 vs $0.99–2 的售价）：**未找到**一手数据。

---

## 问题三：定价怎么变（按席位 / 按结果 / 按用量），对存量 SaaS 厂商意味着什么？

### Takeaway
编程已经率先从订阅制转向按量计费（GitHub Copilot 2026-06 改 credit 制，Anthropic 收入以消耗为主），客服转向按解决次数计费（$0.99–2 / 次）；微软管理层明确说「编程之外会慢」。对存量 SaaS 的冲击目前主要体现在估值和席位增速放缓上，而不是已证实的收入下滑。

### Cited Findings

- Nadella（FY27 Q1 电话会）：「我们的商业模式正从按席位订阅扩展到包含消耗，扩大 TAM 和 ARPU」；编程领域消耗模式会更快，因为开发者习惯按量付费。Hood：「编程之外会更慢」，M365 ARPU 增长中的按量部分主要来自 GitHub Copilot。使用按量 Copilot credit 的客户数当季增长 75% 以上。【一手电话会实录，已开原文，HIGH】 — [Motley Fool 实录](https://www.fool.com/earnings/call-transcripts/2026/10/29/microsoft-msft-q1-2027-earnings-call-transcript/)；[LicenseQ](https://licenseq.com/microsoft-fy27-q1-results-explained/)
- 微软把 Copilot、E5、Entra、Agent 365 打包成 E7 套件，「数千家客户」已购买。【一手电话会实录，已开原文，HIGH】 — [Motley Fool 实录](https://www.fool.com/earnings/call-transcripts/2026/10/29/microsoft-msft-q1-2027-earnings-call-transcript/)
- GitHub Copilot 2026-06-01 起改为按量计费（AI Credits）。【二手，仅检索摘要，MED】 — [clearly.sh](https://www.clearly.sh/blog/github-copilot-premium-requests-ai-credits-explained-2026)
- 按结果计费的公开价：Fin $0.99 / 次解决；Agentforce 约 $2 / 次对话；Zendesk $1.50–2.00 / 次自动解决；Sierra 不公布，第三方估约 $1.5 / 次解决。【Fin 为厂商公开价；其余二手，仅检索摘要，MED】 — [Fin 官网](https://fin.ai/learn/sierra-vs-decagon-vs-ada)；[Taskade 汇总](https://www.taskade.com/blog/saaspocalypse-explained)；[myaskai](https://myaskai.com/blog/decagon-ai-sierra-ai-comparison-2026)
- Salesforce 公布了供外部代理（Claude、Copilot、ChatGPT）接入其平台的「无界面访问」定价；高级版（含新的 Max 版）约占 Sales/Service Cloud 许可的 6%，环比近 +30%。【一手，已开原文，HIGH】 — [Salesforce FY27 Q3 新闻稿](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)
- Glean 采用消耗模式，媒体指出其「ARR」因此不是严格的经常性收入。【二手，仅检索摘要，MED】 — [TechCrunch 2026-05-28](https://techcrunch.com/2026/05/28/gleans-top-line-crosses-300m-as-ai-budget-cutting-becomes-its-major-selling-point/)
- Pilot 的统计（经 Forbes 转述）：纯按席位定价的 SaaS 公司占比 12 个月内从 21% 降到 15%，混合定价从 27% 升到 41%。【调查/统计经二手，仅检索摘要，MED】 — [Forbes 2026-02-06](https://www.forbes.com/sites/petercohan/2026/02/06/saaspocalypse-now-ai-is-disrupting-saas---but-not-all-software-is-doomed/)
- 「SaaSpocalypse」：2026-02-03 单日软件、金融服务、资管类股票市值蒸发约 $2,850 亿，常被归因于 Anthropic 发布 Claude Cowork 及对席位被代理替代的担忧；Forbes 称 2026 年软件股跌幅超过 20%、市值减少约 $1 万亿；另有来源称 2026 年 5 月软件板块录得 2001 年以来最好单月。【二手，仅检索摘要，数字口径不一，LOW–MED】 — [Forbes 2026-02-06](https://www.forbes.com/sites/petercohan/2026/02/06/saaspocalypse-now-ai-is-disrupting-saas---but-not-all-software-is-doomed/)；[Taskade](https://www.taskade.com/blog/saaspocalypse-explained)
- 存量厂商的基本面读数：Salesforce FY27 Q4 收入指引同比 +8–10%，全年 +11–12%（其中 Informatica 贡献略高于 3 个点）；微软 M365 商业付费席位增速从 7% 降到 5%；ServiceNow 订阅收入 +21% 但大型 AI 交易的部署支持在拖累收入确认。【一手 / 一手经二手，HIGH / MED】 — [Salesforce FY27 Q3 新闻稿](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)；[LicenseQ](https://licenseq.com/microsoft-fy27-q1-results-explained/)；[Efficiently Connected](https://www.efficientlyconnected.com/servicenow-q3-2026-agentic-ai-results/)
- 微软 Copilot Fusion 被定位为「前沿水平质量、更低成本」（管理层口径：最多快 40–45%、成本低 75–77%，前后两处数字不一致）；90% 的 Copilot 查询走跨模型自动路由。【一手电话会实录，已开原文，HIGH】 — [Motley Fool 实录](https://www.fool.com/earnings/call-transcripts/2026/10/29/microsoft-msft-q1-2027-earnings-call-transcript/)

### Inferences
- [INFERRED] 定价迁移的顺序是：编程（已完成，按 token/credit）→ 客服（按解决次数，价格已公开且趋同在 $1–2）→ 办公套件（仍按席位，叠加按量 credit 和更贵的捆绑档）。存量厂商的应对不是放弃席位，而是「席位 + 用量 + 高价捆绑」三层叠加。
- [COMPUTED] Salesforce 全年收入增速 11–12% 扣掉 Informatica 略高于 3 个点，有机增速约 8–9%。即 Agentforce ARR 增长 240% 的同时，公司整体有机增速并没有加速——AI 收入目前是替代或补位，而不是净增量，至少在合并报表上看不出来。置信度 MED。
- [INFERRED] 按量计费把模型成本下降的好处传给客户（OpenRouter 单价一年降 84%），厂商要靠用量增长跑赢单价下跌。按结果计费则把模型失败的成本留在厂商一侧。两种模式下毛利都比传统 SaaS 更不确定，但没有一手毛利数据可以验证。
- [INFERRED] 存量厂商面对的新问题是「被外部代理当成数据库」：Salesforce 专门给 Claude / Copilot / ChatGPT 的无界面访问定价，说明它预期一部分使用不再经过自己的界面和席位。这对席位数是利空、对平台用量是利多，净效果未知。
- [INFERRED, post-hoc] 「代理减少席位」的叙事能解释 2 月的抛售，但它事先并不能预测哪家厂商受损；到目前为止可核对的只有席位增速放缓（微软 7%→5%），没有公司披露因 AI 导致的席位净减少。

### Gaps
- 任何存量 SaaS 厂商因客户用 AI 而出现席位净流失的一手数据：**未找到**。
- 按结果 / 按量计费产品的毛利率：**未找到**。
- Agentforce 的 Flex Credits、AELA 等具体价目在 Q3 新闻稿中未出现，**未核实**当前价格。
- 「约 40% 的企业合同含按结果计费条款」「73% 的 AI 平台采用消耗或结果定价」等说法无一手出处，**不采用**。
- 2026 年全年软件板块的准确涨跌幅：来源口径冲突，**未核实**。

---

## 问题四：有哪些失败证据（低回报研究、被放弃的试点、可靠性上限）？

### Takeaway
失败证据真实存在，但质量普遍不高：最常被引用的「95% 试点无回报」方法论受质疑，Gartner 的「40% 代理项目将被取消」是预测不是测量。较硬的证据是行为层面的——开发者使用率很高而信任度很低，METR 承认已经无法可靠测量生产率效应，以及龙头厂商停止披露最直接的采用指标。

### Cited Findings

- METR（2026-02-24 更新）：新实验的数据对当前 AI 工具的生产率效应「给出的是不可靠的信号」，原因是选择效应——开发者不愿参加禁用 AI 的任务；METR 正在修改研究设计。2025 年 7 月的原始结论（有经验的开源开发者使用 AI 时完成任务慢 19%，而他们自认为快了约 20%）现在被 METR 自己标注为「历史性」结果。【一手，仅检索摘要，HIGH】 — [METR 2026-02-24](https://metr.org/blog/2026-02-24-uplift-update/)；[METR 2025-07-10](https://metr.org/blog/2025-07-10-early-2025-AI-experienced-os-dev-study)
- 二手称 METR 更新中方向上转为约 18% 提速，但置信区间很宽，且 METR 自己说中心估计不可信。【二手，仅检索摘要，LOW】 — [Medium](https://medium.com/@NMitchem/something-flipped-in-december-423e8b808262)
- TechCrunch（2026-05-29）与 The Next Web：METR 无法重复其研究，因为开发者拒绝在没有 AI 的条件下工作。【二手，仅检索摘要，MED】 — [TechCrunch](https://techcrunch.com/2026/05/29/coders-are-refusing-to-work-without-ai-and-that-could-come-back-to-bite-them/)；[The Next Web](https://thenextweb.com/news/developers-refuse-work-without-ai-coding-productivity-paradox)
- Stack Overflow 2026：只有 6.6% 的受访者愿意让 AI 做重要决定；78.7% 认为来源标注重要；2025 年的数据是不信任（46%）多于信任（33%）。【调查，仅检索摘要，MED】 — [The Register](https://theregister.com/software/2026/10/10/stack-overflow-survey-finds-devs-hooked-on-ai-but-not-totally-sold-on-its-judgment/5301662)；[Stack Overflow Blog](https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/)
- MIT NANDA《The GenAI Divide: State of AI in Business 2025》：核心发现是只有 5% 的定制企业 AI 工具进入生产；「95% 的生成式 AI 试点没有可度量的财务回报」是执行摘要中的另一句话。样本描述在不同转述中不一致（52 次访谈 + 153 份会议问卷，vs 约 150 次访谈 + 350 份员工问卷 + 300 个公开部署）；衡量窗口是试点后约 6 个月的损益。Wharton 的 Kevin Werbach 公开表示找不到 95% 的推导过程。**未找到 2026 年的后续版本。**【研究报告 + 批评，仅检索摘要，对「95%」这个数 LOW】 — [报告 PDF 镜像](https://cloudelligent.com/wp-content/uploads/2026/02/v0.1_State_of_AI_in_Business_2025_Report.pdf)；[lawzava 批评](https://lawzava.com/blog/2026-09-21-the-statistic-nobody-can-reconstruct/)；[agentmodeai 评述](https://agentmodeai.com/the-mit-genai-pilot-failure-claim/)
- Gartner：预计到 2027 年底超过 40% 的代理式 AI 项目将被取消，原因是成本上升、商业价值不清、风险控制不足；并称只有约 130 家厂商提供真正的代理能力，其余是「agent washing」。这是预测，不是已发生的统计；原始发布日期在转述中不一致（2025-06 vs 2026-02）。【分析机构预测经二手，仅检索摘要，MED】 — [Forbes 2026-07-07](https://www.forbes.com/sites/robertszczerba/2026/07/07/why-40-of-agentic-ai-projects-may-be-canceled-by-2027/)；[Deployed Labs](https://www.deployedlabs.com/blog/why-ai-agent-projects-fail-2026-data)
- 「78% 的企业在试点代理、不到 15% 进入生产」「McKinsey：约 20% 的组织在某个职能规模化了代理」——来自二手博客，互相不一致，未见原始报告。【调查经二手，仅检索摘要，LOW】 — [beri.net](https://www.beri.net/article/ai-agent-adoption-enterprise-2026-gartner-idc)
- 「代理平均 ROI 171%」出自厂商（PagerDuty / CrewAI）自办调查。【厂商调查，LOW，不采用为证据】 — [AgentMarketCap](https://agentmarketcap.ai/blog/2026/04/12/gartner-40-percent-agentic-ai-project-cancellation-2027)
- 客服解决率落差：Fin 自报 67–71%，独立 500 工单实测 38%。【见问题二】 — [rework 汇总](https://resources.rework.com/tools/ai-agents/best-ai-agents-for-customer-service-2026)
- Klarna 在宣称 AI 相当于 700–800 名客服之后，又从其他部门抽调员工回补客服；同一报道引 Gartner 预测：有此类替代计划的企业半数将在 2027 年前放弃。【二手，仅检索摘要，MED】 — [CX Today](https://www.cxtoday.com/contact-center/klarna-redeploys-staff-to-customer-service-pulls-from-marketing-engineering-and-legal-teams/)
- 披露倒退：Salesforce FY27 Q3 不再报 Agentforce ARR 且未说明原因；微软 FY27 Q1 不更新 M365 Copilot 席位数。【一手，已开原文，HIGH】 — [Salesforce FY27 Q3 新闻稿](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)；[Motley Fool 实录](https://www.fool.com/earnings/call-transcripts/2026/10/29/microsoft-msft-q1-2027-earnings-call-transcript/)
- 交付摩擦：ServiceNow 称大型 AI 交易的部署支持使订阅收入确认减少 25–50 个基点。【一手经二手，仅检索摘要，MED】 — [Efficiently Connected](https://www.efficientlyconnected.com/servicenow-q3-2026-agentic-ai-results/)
- 需求端削减的传闻：Sacra 称 Meta 将内部 Claude Code 用量削减 50%、微软削减约 35%，未注明来源。【未注明来源，LOW】 — [Sacra](https://sacra.com/research/anthropics-s1/)
- 滥用占比：Anthropic S-1 称前九个月约 7% 的收入来自后来被认定违反使用或商业条款的客户。【一手经二手转述，MED】 — [PPC Land](https://ppc.land/anthropics-ipo-filing-shows-16-3bn-of-revenue-and-no-plan-to-sell-ads/)
- 代理的成本结构：OpenRouter 上代理型请求平均 86,200 token（人工 3,500），99% 为输入 token，平均 112 轮对话。【一手报告，已开原文，HIGH】 — [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)

### Inferences
- [INFERRED] 看空一方最常引用的两个数字（95%、40%）都不是好证据：一个推导不明，一个是预测。看多一方的数字（ROI 171%、解决率 71%）是厂商自报。**双方都缺独立测量**，这本身是最重要的结论。
- [INFERRED] 编程是采用证据最强的领域，同时也是「生产率到底提高多少」最测不准的领域：METR 承认无法再做对照实验。收入增长证明了付费意愿，不证明产出增长——两者不能互相替代。
- [INFERRED] 高使用率 + 低信任度（66% 使用代理、6.6% 愿意托付重要决定）意味着代理目前仍工作在「人工复核」模式下；复核成本没有被任何厂商指标计入。
- [INFERRED] 代理每次请求的上下文是人工的约 24 倍且几乎全是输入 token，这使代理的经济性高度依赖缓存和单价继续下降；一旦单价停止下降，按结果或固定价计费的厂商毛利最先受压。属推断，无一手毛利数据支持。
- [INFERRED] 可靠性上限的直接量化证据（长任务成功率、生产事故统计）在本次检索中没有出现；现有「失败证据」多为组织与采购层面，而不是技术层面的测量。

### Gaps
- 2026 年发布的、有对照组的企业 AI 回报研究（MIT NANDA 后续、McKinsey / BCG 2026 调查原文、Stanford AI Index 2026）：**未找到**原文，只有二手转述。
- METR 2026 年关于任务时间跨度（time horizon）的最新读数：本次**未检索**。
- 被公开放弃的大型代理部署案例（具名公司、金额）：**未找到**。
- 代理导致的生产事故、安全事件统计：**未找到**。
- AI 生成代码对缺陷率、返工率、代码库质量的 2026 年大样本数据（如 DORA、GitClear）：本次**未检索到**。
- 「Meta / 微软削减 Claude Code 用量」：**未能核实**出处。
