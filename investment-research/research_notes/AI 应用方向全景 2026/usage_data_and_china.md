# AI 实际用途的横向量化证据 + 中国 AI 应用（截至 2026-12）

> 读法说明
> - 每条事实后的标签：**一手**（公司/机构自己披露或原始数据）、**二手**（媒体或聚合站转述）、**估算**（第三方模型推算）、**调查**（问卷，受访者自报）。
> - 「检索摘要」= 该数字来自搜索结果摘要，我没有打开原文逐字核对；「已读原文」= 我抓取了原页面。
> - 利益相关：Anthropic 是 Economic Index 的发布方，也是 Menlo Ventures 的被投公司；OpenRouter 是自家流量的发布方（偏个人开发者与创业公司）；Ramp 的客户偏科技型企业；各家 ARR 多为公司融资期间自报。这些在对应条目里重复标注。
> - 找不到的写「未找到」，没有估。全文不含买卖建议与目标价。
> - 本次检索调用约 30 次；2026 年下半年的若干数字（QuestMobile 三季度、BTOS 11–12 月、PitchBook 分类别融资）没有检到，见各节 Gaps。

---

## 问题一：按 token 和按收入，编程占 AI 用量的多大比例？2026 年怎么变的？

### Takeaway
按**钱**算，编程是企业 AI 应用里最大的一类：Menlo 估算 2026 年企业应用层支出 773 亿美元中编程占 340 亿美元（约 44%），其中七成落在 Claude Code 和 Codex 两个实验室自有产品上。按 **token** 算，编程的份额反而被稀释：OpenRouter 2026 年报里「软件实现」只占已分类 token 的 18%，因为便宜的开放权重模型和批量分类/打标任务把 token 总量推高了 25 倍，而钱仍集中在闭源模型上。

### Cited Findings

**OpenRouter《State of AI 2026》（一手，已读原文；数据期 2025-12 至 2026-11；发布方即平台本身，用户偏个人开发者和创业公司）**
- 全年处理 3.13×10^15 个 token、2,090 亿次请求，token 同比约 25 倍。— [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)；[Stripe 博客同一数据](https://stripe.com/blog/analyzing-quadrillions-of-tokens-processed-on-openrouter-2026)
- 任务分类：「软件实现」是最大任务，占已分类 token 的 18%，均价 0.15 美元/百万 token；「分类与打标」占 16%，均价 0.10 美元；媒体类（图像/视频/语音）约占已分类**支出**的 12%，但只占 token 约 1%。— [同上](https://openrouter.ai/state-of-ai-2026.md)
- 「智能体密钥」（自动化程序调用）占 token 的比例从 2025-12 的 19% 升到 2026-11 的 79%；占支出 54%；只占请求次数 21%。智能体 token 在 2026 年 2 月初首次超过人工 token，11 月 23 日当周为人工的 8.3 倍。— [同上](https://openrouter.ai/state-of-ai-2026.md)
- 10 月均值：智能体请求约 86,200 token/次，人工请求约 3,500 token/次；智能体对话平均 112 轮，人工 6 轮；智能体 80% 的请求调用工具，人工 1%。— [同上](https://openrouter.ai/state-of-ai-2026.md)
- 编程的「token 份额」与「支出份额」严重背离：10–11 月软件实现任务里，DeepSeek V4.1 Flash 1017 占 token 33%；Claude Opus 5.5 占 token 3.5% 但占支出 27%。编程支出上 Claude 在 52 周里领先 44 周，Anthropic 份额从 1 月 19 日当周的 76% 降到 11 月 9 日当周的 39%；Moonshot、Z.ai、DeepSeek 三家合计占编程支出 34%（2025-12 初为 4%）。— [同上](https://openrouter.ai/state-of-ai-2026.md)
- 开放权重模型占 token 从 31% 升到 78%（11 月 23 日当周），但闭源模型仍拿走近四分之三的支出。前十大开放权重实验室中七家在中国，处理了 83% 的开放权重 token。— [同上](https://openrouter.ai/state-of-ai-2026.md)
- 混合价格：每百万付费 token 从 1 月第一周的 0.88 美元降到 11 月 23 日当周的 0.14 美元（−84%）；降幅拆解为提示缓存 33 个点、转向开放权重 28 个点、输入占比上升 16 个点、新模型 3 个点。付费支出全年 8.4 倍，付费 token 52 倍。— [同上](https://openrouter.ai/state-of-ai-2026.md)
- 上一版（2025-12 的 arXiv 论文，基于 100 万亿 token）是 2025 年「编程类目」份额的出处；我记得的结论是编程类目在 2025 年从一成出头升到五成以上，但**这个数字本次没有重新打开原文核对**，口径（类目）也与 2026 年报的「任务」分类不同，两者不能直接连成一条线。— [arXiv 2601.10088](https://arxiv.org/abs/2601.10088)

**Menlo Ventures《2026: The State of Enterprise AI》（估算 + 调查，已读原文；Menlo 是 Anthropic 的投资人；市场规模是 Menlo 自下而上估算的年化收入，问卷为 Morning Consult 2026-09-08 至 09-26 访问近 400 位美国企业决策者）**
- 企业 AI「使用」支出：截至 2026-09 为 1,768 亿美元，2025 年为 330 亿美元（5.4 倍），2024 年 85 亿美元，2023 年 17 亿美元。— [Menlo 2026 报告](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- 应用层 773 亿美元（2025 年 190 亿美元）。其中编程 340 亿美元（7.7 倍）；Claude Code + Codex 240 亿美元，占编程 70%；其余所有编程工具约 101 亿美元（2.9 倍）。— [同上](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- 企业聊天/办公助手 250 亿美元（3.0 倍）；编程 + 聊天助手合计占应用支出 76%。— [同上](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- 其余横向应用合计 88 亿美元：客户成功 27 亿、IT 16 亿、销售 14 亿、营销 12 亿、人力 9 亿。垂直应用合计 101 亿美元：医疗 37 亿、法律 18 亿。— [同上](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- 实验室自有应用合计 400 亿美元（Claude Code/Codex 240 亿 + 企业版 Claude/ChatGPT/Gemini 155 亿，后者占聊天与办公支出 62%）。— [同上](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- 企业 LLM API 支出份额：Anthropic 55%（上年 40%）、OpenAI 31%（27%）、Google 9%（21%）。开源模型占支出 4%、占用量 19%。— [同上](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)

**Anthropic Economic Index（一手，发布方是模型公司本身，只反映 Claude 的用户）**
- 2026 年 3 月报告（2 月数据）：计算机与数学类职业相关任务占 Claude.ai 对话的 35%；报告称编程任务持续从 Claude.ai 的辅助式使用迁往一方 API 的自动化流程，Claude Code 在 API 抽样流量中占比很大；Claude.ai 前十大任务占流量 19%。（检索摘要）— [Economic Index 2026-03](https://www.anthropic.com/research/economic-index-march-2026-report)
- 2026 年 1 月报告（2025-11 数据）：Claude.ai 上「增强」类对话占 52%（+5 个点）、「自动化」类 45%（−4 个点）；一方 API 客户前十大任务占流量 32%（此前 28%）。（检索摘要）— [Economic Index 2026-01](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report)
- 2026 年 6 月报告（4 月 10 日至 6 月 10 日，聊天与 Cowork）：代码与技术类产出约占对话的六分之一；个人用途占比工作日约 35%、周末接近 50%；最常见产出是解释 17%、文档与报告 15%、指导建议 11%。Opus 服务了 54% 的 Claude Code 会话，而聊天/Cowork 只有 10%。（已读原文）— [Economic Index 2026-06](https://www.anthropic.com/research/economic-index-june-2026-report)
- 同一报告的问卷（约 9,700 名关联样本，调查）：计算机与数学类职业占受访者约 30%，而在美国就业中占 4%；自报收益为速度 86%、范围 82%、质量 69%、节省成本 27%。— [同上](https://www.anthropic.com/research/economic-index-june-2026-report)

**OpenAI 消费端研究（一手，数据到 2025 年年中，只覆盖消费者套餐）**
- 约 30% 的消费端用量与工作相关、约 70% 非工作；49% 的消息是「询问」、40% 是「执行」（起草、规划、编程）、11% 是「表达」；报告把编程描述为小众用途，写作是最常见的工作任务。（检索摘要）— [OpenAI: How people are using ChatGPT](https://openai.com/index/how-people-are-using-chatgpt/)

### Inferences
- 按 Menlo 口径计算：编程占企业应用支出 340/773 ≈ 44%，占企业 AI 使用总支出 340/1,768 ≈ 19%。这是我用上面两个数做的除法，不是 Menlo 报的比例。
- 「编程占比」取决于在哪一层量：消费端聊天（ChatGPT 研究）里是小头；Claude 聊天端约六分之一到三分之一；企业应用支出里约四成半；开发者网关的 token 里约两成、但支出份额远高于 token 份额。四个数字量的是四个不同人群，不能互相替代。
- 2026 年的变化方向有三条相互印证的证据：(1) Menlo 编程支出 7.7 倍，快于应用层整体的约 4 倍；(2) OpenRouter 智能体流量从 19% 到 79%；(3) Anthropic 称编程从聊天窗口迁往 API/Claude Code。三者都指向「编程从人敲对话变成程序自己跑」，而三家里有两家（Anthropic、Menlo）对这个结论有利益。
- token 总量的增长主要是便宜 token：付费 token 52 倍而支出只有 8.4 倍，所以用 token 量来推断收入或算力需求会高估很多。

### Gaps
- OpenRouter 2026 年报没有给出与 2025 年同口径的「编程类目占 token 百分比」逐月序列；只有任务分类的 18%。同口径的年度变化未找到。
- OpenAI 2026 年的新一版用量研究未找到；Codex 的收入或 token 占比未找到。
- Anthropic 2026 年 6 月之后的 Economic Index 报告未检到（可能存在而搜索没返回）。
- Google（Gemini）没有可比的用途分类披露，未找到。

---

## 问题二：多大比例的美国企业在生产中使用 AI？还在上升吗？

### Takeaway
官方统计口径（Census BTOS，问「过去两周是否在任一业务职能中使用 AI」）在 2026 年 5 月是 19.8%，到 10 月各规模组都在 21%–41% 之间，仍在上升但斜率不陡；按付费交易量的 Ramp 指数 11 月为 57.8%，3 月刚过 50%，8 月出现过一次几乎停涨。两者差距来自样本（Ramp 客户偏科技型）和口径，且都不等于「在生产中使用」——没有哪个来源直接量「生产」。

### Cited Findings

**美国普查局 BTOS（一手统计，调查性质：企业自报）**
- 2025-12 至 2026-05，全国 AI 使用率在 17%–20% 之间；截至 2026-05-03 为 19.8%。250 人以上企业 37%，4 人及以下企业不到 20%；信息业 39.7%，金融保险 33.9%。（检索摘要）— [Census: Large Firms With at Least 20 Employees Biggest AI Users](https://census.gov/library/stories/2026/05/ai-use-businesses.html)
- 问题措辞在 2025-11-17 改过：旧问法是「在生产商品或服务中使用 AI」，新问法是「在任一业务职能中使用」，前后不可直接比较。旧口径下 2023 年底各规模组约 3%–5%，2025-09 约 7%–13%。（已读原文，二手：个人博客整理普查局数据）— [Simon Willison 2026-11-02](https://simonwillison.net/2026/Nov/2/census-bureau-super-intelligence/)
- 2026-10-22 发布（参考日 10-04，六期滚动平均）：250 人以上 40.7%，100–249 人 33.5%，50–99 人 27.9%，20–49 人 23.8%，1–4 人 23.3%，10–19 人 22.1%，5–9 人 21.1%。2026 年 2 月时 250 人以上约 30%。（二手，同上）— [Simon Willison 2026-11-02](https://simonwillison.net/2026/Nov/2/census-bureau-super-intelligence/)
- 同一来源称：自 2026-10-19 起问卷措辞再次改动（改问 "Super Intelligence or SI"，文中归因于第 14434 号行政令），已发布数字仍是旧的 AI 措辞。这意味着 10 月之后的序列可能再次断档。我没有在普查局原始页面上核对这一条。（二手）— [同上](https://simonwillison.net/2026/Nov/2/census-bureau-super-intelligence/)；普查局的措辞说明文件在 [AI Question Wording Updates](https://www.census.gov/hfp/btos/downloads/AI%20Question%20Wording%20Updates.pdf)（未打开）
- 相关的官方/央行研究（只见标题，未读）：美联储 FEDS Notes《Monitoring AI Adoption in the US Economy》2026-04-03；Census/NBER 工作论文《The Microstructure of AI Diffusion》；明尼阿波利斯联储《AI adoption in business grows steadily but unevenly》。— [FEDS Notes](https://www.federalreserve.gov/econres/notes/feds-notes/monitoring-ai-adoption-in-the-u-s-economy-20260403.html)；[CES-WP-26-25](https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-25.html)；[Minneapolis Fed](https://www.minneapolisfed.org/article/2026/ai-adoption-in-business-grows-steadily-but-unevenly)

**Ramp AI Index（一手交易数据，样本为 Ramp 自己的企业客户，偏科技型；只算付费，免费工具不计）**
- 付费使用 AI 的企业占比：2026-11 为 57.8%，10 月 56.7%；其中 Anthropic 45.6%、OpenAI 40.6%。（检索摘要）— [Ramp AI Index](https://ramp.com/data/ai-index)
- 2026-03 首次过半，为 50.4%，一年前为 35%。— [Ramp 2026-04 AI Index](https://ramp.com/data/april-2026-ai-index)
- 8 月只上升 0.4 个点；头部企业的人均 AI 支出在 8 月下滑。— [TechCrunch 2026-09-09](https://techcrunch.com/2026/09/09/ai-spend-per-employee-slumped-at-top-firms-in-august-summer-doldrums-or-a-warning-sign/)
- 8 月分规模：小型 50%、中型 63%、大型 67%；分行业：科技与媒体 81%、金融保险 74%、制造 61%、零售 49%。同一摘要还提到平均 token 成本从 3 月高点 1.15 美元/百万降到 0.68 美元/百万。（检索摘要，转引自 MUFG 周报，三手）— [MUFG AI Weekly](https://www.mufgamericas.com/sites/default/files/document/mufgamericas_com/2026-11/AI_Weekly_9_25_AI_Adoption_Spreading.pdf)
- 2025-02 至 2026-02，企业月度 AI 支出为 4 倍。— [Ramp 2026-02](https://ramp.com/velocity/ai-index-february-2026)

**其他调查（全部为调查，标注二手的未读原文）**
- Menlo：企业采用率从 55% 升到 65%；平均支出为上年的 4.7 倍（计划是 1.9 倍），中位数 2.2 倍（计划 1.8 倍）。（已读原文）— [Menlo 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- McKinsey：44% 的组织称已在全企业范围规模化 AI，上年为 38%。（检索摘要，二手，原始报告未定位）— [TechTarget 综述](https://www.techtarget.com/it-strategy/opinion/Enterprise-AI-got-better-but-the-ROI-didnt)
- 一项研究机构数据称 93% 的中国职场受访者使用 AI 工具，全球平均 58%（来源机构名在摘要中未给出）。— [新华网 2026-11-18](https://www.xinhuanet.com/liangzi/20261118/07789d1b7a304353800e2d3453fd775f/c.html)

**实测的生产率与劳动力市场影响（学术/央行；全部为检索摘要，未读原文）**
- 企业高管调查（NBER w34836《Firm Data on AI》）：到 2026 年年中 AI 对就业影响很小；高管估计过去三年 AI 把劳动生产率提高约 0.5%。— [NBER w34836](https://www.nber.org/system/files/working_papers/w34836/w34836.pdf)
- 另一份约 750 位高管的 NBER 调查：预计 2026 年 AI 导致的总就业下降不到 0.4%（按企业规模与行业加权）。摘要没有指明对应哪一篇，可能是 w34984。— [NBER w34984](https://www.nber.org/system/files/working_papers/w34984/w34984.pdf)
- Brynjolfsson、Chandar、Chen（2025）：生成式 AI 普及后，AI 暴露度最高职业中 22–25 岁员工的就业相对下降 13%。这条是其他论文的转引，原始出处链接本次未取到。— 转引见 [arXiv 2603.05565](https://arxiv.org/abs/2603.05565)
- 反面证据：丹麦研究得到对个人收入与工时「精确估计的零效应」；另一篇论文认为 AI 暴露岗位在 ChatGPT 之前就已恶化。— [arXiv 2601.02554](https://arxiv.org/abs/2601.02554)（丹麦研究的原始链接未取到）
- Fairlie 与 Wu（NBER w35796，2026）：对应届大学毕业生失业率的早期估计；摘要只给出「2026 年夏季年轻非大学毕业生失业率更低」这一句。— [NBER w35796](https://www.nber.org/system/files/working_papers/w35796/w35796.pdf)

**过热与落空的证据**
- MIT NANDA 报告（2025）：95% 的生成式 AI 试点没有走到规模化；基于 150 次访谈、350 名员工问卷、300 个公开部署的分析；该数字本身有争议。（调查）— [Fortune 2025-08-18](https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/)
- Gartner（822 位负责人，调查 + 预测）：预计近三分之一的生成式 AI 转型项目会在 2026 年底前被放弃。— [Computerworld](https://www.computerworld.com/article/3478532/nearly-one-in-three-genai-projects-will-be-scrapped.html)
- S&P Global（1,000 多位北美与欧洲受访者）：报告 AI 项目失败的企业比 2024 年多；年份较早。— [CIO Dive](https://www.ciodive.com/news/ai-project-fail-data-SPGlobal/742590/)
- Metrigy（756 家公司）：近三分之一把失败归因于没有投资回报，45.3% 归因于数据分散；但同一机构的标题结论是多数试点进入了生产。— [No Jitter](https://www.nojitter.com/ai-automation/most-ai-pilots-continue-to-production-metrigy-finds)
- 一项 2026 年 3 月对 650 位负责人的调查：78% 在跑智能体试点，14% 达到有意义规模的生产。（三手，原始机构未定位）— [BankInfoSecurity](https://www.bankinfosecurity.com/most-ai-pilots-never-take-flight-a-29361)
- OpenRouter：2,734 个被追踪的企业账户中 57% 在 11 月比 6 月发送了更多 token，其中 31% 的支出持平或下降；全平台支出直到 11 月最后一周才超过 10 月水平。— [OpenRouter State of AI 2026](https://openrouter.ai/state-of-ai-2026.md)
- 用户数下滑的类别：QuestMobile 口径下 DeepSeek 是中国前三大助手中唯一同比下滑的，月活同比 −20.3%（见问题五）。— [东方财富 2026-07-17](https://finance.eastmoney.com/a/202607173809881378.html)

### Inferences
- 「还在涨吗」：两个序列都在涨，但都在变慢。BTOS 新口径从 2026 年 2 月到 10 月，大企业约 30%→41%，全国从 5 月的 19.8% 到 10 月的 21%–23%（小企业组）；Ramp 从 3 月 50.4% 到 11 月 57.8%，8 个月涨 7.4 个点，而此前 12 个月涨了约 15 个点。
- 增长的重心从「多少企业在用」转到「每家用多少」：Menlo 的平均支出 4.7 倍对中位数 2.2 倍，说明增量集中在少数重度用户；OpenRouter 的「token 增而支出平」说明用量上升不等于厂商收入同步上升。
- 生产率的硬证据仍然很薄：能找到的最好数字是高管自报的三年 0.5%，属于调查。就业方面，年轻人在高暴露职业中受损的结果与「零效应」的结果并存，没有定论。
- 试点失败率的各个数字（95%、80%、三分之一、14% 进入生产）定义互不相同，不能平均，也不能当作同一件事的多次测量。

### Gaps
- BTOS 2026 年 11–12 月的全国数字未找到；10 月新措辞下的首批结果未找到。
- 没有任何来源直接度量「在生产环境中使用」；BTOS 量的是「过去两周用过」，Ramp 量的是「付过钱」。
- Stanford AI Index 2026、McKinsey State of AI 2026 的原始报告未打开，a16z 2026 年企业调查未找到。
- St. Louis Fed 的生成式 AI 工时/生产率序列 2026 年更新未找到。
- 同行评审期刊上 2026 年发表的生产率实验未检到，上面列的都是工作论文。

---

## 问题三：2026 年应用层收入相对基础设施资本开支有多大？

### Takeaway
Menlo 估算的企业应用层年化收入约 773 亿美元，企业 AI 使用总支出约 1,768 亿美元；同期四家超大规模云厂商 2026 年资本开支指引合计约 7,250–7,600 亿美元。应用层收入约为这四家资本开支的十分之一，把模型 API 和推理都算上也只有约四分之一。两家头部实验室的年化收入合计约 1,300–1,500 亿美元，其中相当一部分已包含在 Menlo 的数字里。

### Cited Findings
- 四家（Microsoft、Alphabet、Amazon、Meta）2026 年资本开支：一季报后汇总为 7,250 亿美元，比上年 4,100 亿美元高 77%；二季报后 Statista 汇总约 7,600 亿美元（2025 年 4,130 亿美元）。（二手汇总，原始为各公司指引）— [Tom's Hardware](https://www.tomshardware.com/tech-industry/big-tech/big-techs-ai-spending-plans-reach-725-billion)；[Statista 图表](https://www.statista.com/chart/35046/)
- 分公司（二季报后，检索摘要）：Microsoft 维持 1,900 亿美元；Alphabet 1,800–1,900 亿美元并称 2027 年将「显著」增加；Meta 下限上调到 1,300 亿美元（区间原为 1,250–1,450 亿）；Amazon 维持接近 2,000 亿美元。来源之间对 Meta、Alphabet 区间有出入。— [Yahoo Finance](https://finance.yahoo.com/markets/article/magnificent-7-earnings-rush-reveals-ai-spending-surge-with-hyperscaler-capex-set-to-reach-725-billion-in-2026-224901707.html)
- 年初的口径是 6,500 亿美元。— [Bloomberg 2026-02-06](https://www.bloomberg.com/news/articles/2026-02-06/how-much-is-big-tech-spending-on-ai-computing-a-staggering-650-billion-in-2026)
- Menlo（估算）：企业 AI 使用支出 1,768 亿美元 = 基础设施 995 亿美元（前沿模型推理、推理平台、智能体基础设施）+ 应用 773 亿美元；另有「构建」支出 1,025 亿美元（训练算力 872 亿、训练数据与服务 153 亿）。前沿三家实验室拿走使用支出的 69%（1,227 亿美元）。AI 占公有云收入比例超过 30%（上年 6%）。— [Menlo 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- Menlo：新增 AI 支出的来源——55% 是新预算，22% 来自软件预算，13% 是原有 SaaS 厂商把产品转成 AI，9%（126 亿美元）转给了 AI 原生厂商；应用类 SaaS 增速因此从 +13% 降到 +11%。— [同上](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- Anthropic 年化收入：2026-04 约 300 亿美元（公司口径，经 VentureBeat）；7 月底约 650 亿美元（Bloomberg，经 Yahoo）；10 月 31 日约 810 亿美元，据称来自其修订版 S-1；2026 年前九个月确认收入 332 亿美元。后两项来自聚合站，我没有看到 S-1 原文。（二手）— [VentureBeat](https://venturebeat.com/technology/anthropic-says-it-hit-a-30-billion-revenue-run-rate-after-crazy-80x-growth)；[Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/anthropic-revenue-run-rate-hits-111710007.html)；[Exploding Topics](https://explodingtopics.com/blog/anthropic-revenue)
- OpenAI：Sacra 称季度收入一季度 57 亿、二季度 67 亿美元，7 月年化 400 亿美元；9 月底年化约 500 亿美元；Bloomberg 报道公司预期年底至少 700 亿美元。另有来源称 9 月底已接近 700 亿美元——**各来源互相矛盾**。企业业务据称超过收入的 50%。广告业务 8 月年化 10 亿美元。（二手 + 估算）— [Sacra](https://sacra.com/research/openai)；[The Decoder](https://the-decoder.com/openai-revenue-keeps-surging-as-company-seeks-30-billion-in-fresh-capital/)；[SiliconANGLE 2026-08-31](https://siliconangle.com/2026/08/31/openai-says-its-ad-business-has-already-hit-1b-in-annualized-revenue/)
- ChatGPT 周活：2026-08 达 10 亿，11 月 2 日称 12 亿。（二手）— [AI Magazine](https://aimagazine.com/news/openais-billion-users-us-852bn-valuation-and-stargate)；[Sacra](https://sacra.com/research/openai)

### Inferences
- 我做的除法（估算，分母取 7,250–7,600 亿美元）：应用层 773 亿 ÷ 资本开支 ≈ 10%–11%；企业使用总支出 1,768 亿 ÷ 资本开支 ≈ 23%–24%；加上「构建」支出后的 2,793 亿 ÷ 资本开支 ≈ 37%–39%。分子是年化收入、分母是当年现金支出，且分母只含四家公司（不含 Oracle、CoreWeave、xAI、中国厂商等），所以真实比例更低。
- 分子里有重复：训练算力 872 亿美元本身就是云厂商的收入，也是资本开支要回收的对象；实验室收入又是应用公司的成本。把各层收入相加会重复计数，不能当作「终端需求」。
- Menlo 只算企业，不含消费者订阅和广告。OpenAI 称企业业务过半，意味着其另一半（按 500–700 亿年化算，约 250–350 亿美元）不在 Menlo 的 1,768 亿里。消费端全行业合计未找到。
- 应用层里实验室自有产品占 400/773 ≈ 52%，独立应用公司拿到的约 373 亿美元。这一点对「应用层机会在谁手里」的判断比总量更要紧。

### Gaps
- 三季报后的四家资本开支最新合计未检到（本仓库自己的周复盘笔记里可能有，我没有读）。
- 全口径（企业 + 消费者 + 广告）的生成式 AI 应用收入估计未找到；Sequoia、a16z 的 2026 年版本未找到。
- OpenAI 的付费订阅人数、Codex 收入未找到。
- Google、Microsoft 的 AI 应用收入（Gemini、Copilot）单列数字未找到。

---

## 问题四：哪些 AI 原生应用公司过了 1 亿 / 10 亿美元 ARR？分别在什么类别？

### Takeaway
过 10 亿美元 ARR 的独立应用公司，能找到来源的只有编程类的 Cursor（据报 2025-11 约 10 亿、2026-06 超过 40 亿美元）；其余被检到的都在 1.5–6 亿美元区间，分布在应用生成、语音、法律、医疗、企业搜索、客服。这张表的数字几乎全部来自聚合站转述公司自报，可信度低，应当只用来排序量级。

### Cited Findings

**ARR 表（除特别注明外均为二手：聚合站转述公司自报或媒体报道；公司在融资期自报数字有利益）**

| 公司 | 类别 | 最近可查 ARR | 时点 | 标签与备注 | 来源 |
|---|---|---|---|---|---|
| Cursor (Anysphere) | 编程 | 超过 40 亿美元 | 2026-06 | 二手；轨迹为 2025-11 约 10 亿 → 2026-02 20 亿 → 04 30 亿。维基百科条目称 SpaceX 以约 600 亿美元收购、2026-08 交割；我没有找到一手公告 | [Clink 聚合](https://clinkbill.com/arr-leaderboard/cursor)；[Wikipedia](https://en.wikipedia.org/wiki/Cursor_(company)) |
| ElevenLabs | 语音 | 约 6 亿美元 | 2026-09 | 二手；摘要称为公司披露，但具体出自哪一页未能确认；2025 年底为 3.3 亿美元 | [Clink ARR 榜](https://clinkbill.com/arr-leaderboard)（归属不确定） |
| Lovable | 应用生成 | 4 亿美元（2026-02 公司宣布）；后续融资报道引用 5 亿美元；另有博客称 6 亿美元 | 2026-02 起 | 二手；三个数字来自三个来源，未能互相印证 | [Mezha](https://mezha.net/eng/news/lovable_surpasses_400/)；[NewMarketPitch](https://newmarketpitch.com/blogs/news/ai-infrastructure-first-1b-arr) |
| Harvey | 法律 | 3.5 亿美元以上；另一来源称 2026-09 披露 4 亿美元；2026-01 为 1.9 亿美元 | 2026 年 | 二手，来源之间不一致；2026-03 以 110 亿美元估值融资 2 亿美元 | [NewMarketPitch](https://newmarketpitch.com/blogs/news/ai-infrastructure-first-1b-arr)；[Wikipedia](https://en.wikipedia.org/wiki/Harvey_(software)) |
| OpenEvidence | 医疗（医生端） | 约 3 亿美元 | 2026-07 | 二手；估值有 120 亿与 150 亿美元两个说法 | [Lounge 聚合](https://ai.lounge.ai/arr/openevidence) |
| Glean | 企业搜索 | 约 3 亿美元 | 未注明 | 二手，单一来源 | [NewMarketPitch](https://newmarketpitch.com/blogs/news/ai-infrastructure-first-1b-arr) |
| Sierra | 客服智能体 | 1.5 亿美元以上 | 未注明 | 二手，单一来源，日期未核 | [NewMarketPitch](https://newmarketpitch.com/blogs/news/ai-infrastructure-first-1b-arr) |
| Abridge | 医疗记录 | 未找到 | — | — | — |

- 实验室自有应用的量级远大于上表：Menlo 估算 Claude Code + Codex 合计 240 亿美元，企业版 Claude/ChatGPT/Gemini 合计 155 亿美元。（估算）— [Menlo 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
- 一家聚合站称 Bloomberg 报道 Moonshot AI（Kimi）2026-08 年化收入达 10 亿美元；我没有看到 Bloomberg 原文。（三手）— [NewMarketPitch](https://newmarketpitch.com/blogs/news/ai-infrastructure-first-1b-arr)
- 腾讯某季「AI 相关产品」季度收入 123.76 亿元人民币、年化 495 亿元——摘要把它归给腾讯，但季度和口径我没有核实。（二手，待核实）— [杭州网 2026-11-27](https://ori.hangzhou.com.cn/ornews/content/2026-11/27/content_9377544.htm)

**2026 年风险投资（二手为主，未读各机构原始报告）**
- Crunchbase：2026 年三季度全球风投约 1,590 亿美元，其中 AI 相关约 1,020 亿美元（64%）；环比 −25%，同比 +53%；27 家公司单轮融资 10 亿美元以上，约占总额三分之一。— [Crunchbase News](https://news.crunchbase.com/venture/global-vc-funding/)；[AI Weekly 转述](https://aiweekly.co/alerts/crunchbase-logs-27-billion-dollar-rounds-in-q3-2026-as-ai-grabs-102b-or-64-of)
- CB Insights（二手转述）：三季度全球 1,872 亿美元，年初至今 6,983 亿美元。与 Crunchbase 的总额不一致，定义不同。— [Let's Data Science 转述](https://letsdatascience.com/news/cb-insights-reports-q3-2026-vc-funding-surge-driven-by-ai-ed964a42)
- PitchBook-NVCA（三手转述，需核实）：AI 占美国交易金额的比例一季度 88.4%、二季度 84.1%、三季度 65.9%。— [Streamline Feed](https://streamlinefeed.co.ke/news/ai-takes-most-venture-capital-q3-2026-mega-rounds)
- 北美三季度风投约 920 亿美元，环比 −35%，AI 约占三分之二。（二手）— [ValueAdd VC](https://valueaddvc.com/pulse/north-america-q3-2026-funding-falls-35-percent)

### Inferences
- 按类别看，能过 10 亿美元的只有编程；而编程里最大的两块（Claude Code、Codex）属于模型实验室。独立公司里第二梯队（3–6 亿美元）是语音、应用生成、法律、医疗、企业搜索，与 Menlo 的品类支出排序（编程 ≫ 助手 > 医疗 > 客服 > 法律）大体一致，但 Menlo 的品类数是它自己估的，两者不独立。
- 这张表存在幸存者偏差和自报偏差：ARR 定义各家不同（年化月收入、合同额、含不含用量计费），且多在融资前后披露。
- 风投的 AI 占比在三季度从约 85% 回落到约 65%（如果 PitchBook 的转述准确），与北美总额环比 −35% 同时出现。这可能只是上半年几笔超大轮次的基数效应，单凭这两个数分不清是降温还是波动。

### Gaps
- 按应用类别（编程/医疗/法律/客服/机器人等）拆分的 2026 年融资额未找到；PitchBook、CB Insights 原始报告未打开。
- 表中没有一个数字来自公司一手公告页面；Cursor 被收购一事只有维基百科和聚合站。
- Perplexity、Midjourney、Suno、Character.AI、Replit、Cognition、Decagon、Abridge、Runway 等 2026 年末 ARR 未检索或未找到。
- 消费类 AI 应用（陪伴、图像、视频）的收入排名未找到。

---

## 问题五：中国——哪些应用类别有最大的已验证使用量？有哪些变现方式？

### Takeaway
已验证使用量最大的是消费端通用助手和云端模型调用：AI 原生 App 月活 2026 年 5 月约 4.99 亿，豆包一家 3.82 亿；豆包大模型日均 token 2026 年 6 月超过 180 万亿。变现主要不在助手本身，而在三处：云与模型调用（火山引擎、阿里云）、广告与电商效率（腾讯广告同比 +20% 左右）、以及已有业务的降本。消费端助手基本免费，订阅收入未找到可靠数字。2026 年 API 价格从「集体降价」转为部分涨价。

### Cited Findings

**消费端助手（QuestMobile，第三方面板估算；检索摘要，经媒体转载）**
- AI 原生 App 合计月活：2026-03 为 4.4 亿；2026-05 为 4.99 亿，同比 +85.4%。— [澎湃：QuestMobile 2026 年一季度 AI 应用洞察](https://www.thepaper.cn/newsDetail_forward_33016996)；[界面：QuestMobile 2026 半年报](https://m.jiemian.com/article/14760182.html)
- 2026-03：豆包 3.45 亿、千问 1.66 亿、DeepSeek 1.27 亿。千问在春节红包活动后从 2025-11 的第 6 位升到第 2 位。— [新浪财经 2026-04-21](https://finance.sina.com.cn/tech/roll/2026-04-21/doc-inhvfyth6884808.shtml)
- 2026-06：豆包 3.82 亿；千问 1.67 亿（另一报道写约 1.41 亿，**两个来源不一致**）；DeepSeek 约 1.30 亿，是前三中唯一同比下滑的，同比 −20.3%；元宝 4,984 万，排第四。— [澎湃：QuestMobile 2026 上半年盘点](https://www.thepaper.cn/newsDetail_forward_33582491)；[东方财富 2026-07-17](https://finance.eastmoney.com/a/202607173809881378.html)；[香港01](https://www.hk01.com/熱爆話題/60377351/內地ai原生app用戶量排行-deepseek未進前二-冠軍月活用戶近4億)
- Kimi 的月活未找到。2026 年三季度及之后的 QuestMobile 数字未找到。

**云端调用量（一手：公司与官员披露）**
- 豆包大模型日均 token：2026-03 突破 120 万亿（三个月翻倍）；2026-06-23 火山引擎称突破 180 万亿，较 2024-05 的 1,200 亿增长 1,500 倍。公司把驱动力归为 AI 视频创作与智能体。— [同花顺 2026-06-23](https://news.10jqka.com.cn/20260623/c677639006.shtml)；[东方财富 2026-04-03](https://finance.eastmoney.com/a/202604033695601617.html)
- 同一场合披露：火山引擎在中国公有云 MaaS 市场份额 49.5%，排第一（公司引用的第三方口径，机构名未核）。— [东方财富 2026-06-23](https://finance.eastmoney.com/a/202606233779280565.html)
- 全国口径：2026-03 中国日均 token 调用量突破 140 万亿，2024 年初为 1,000 亿（媒体引用中国发展高层论坛上的披露；国家数据局自己的发布页未找到）。— [新华网 2026-04-03](https://www.news.cn/tech/20260403/c4f28c9bcccd4ed98456c07122f03a0b/c.html)
- 注意：全国 140 万亿与豆包一家 120 万亿是同月数字，若都准确则豆包占绝大部分，或两者口径不同；我无法判断哪一种。
- 海外开发者侧：OpenRouter 上中国实验室处理了 83% 的开放权重 token，DeepSeek 一家占开放权重 token 的 46%；但在美国企业 API 支出里，Kimi、DeepSeek、GLM、Grok 等合计不到 5%。— [OpenRouter](https://openrouter.ai/state-of-ai-2026.md)；[Menlo 2026](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)

**定价与变现**
- 2026 年风向从 2024 年的集体降价转为集体涨价：GLM、Seedance、HY2.0 Instruct 等有提价动作，报道归因于算力供给趋紧。— [澎湃：告别价格战](https://m.thepaper.cn/newsDetail_forward_33027436)；[澎湃：从集体降价到集体涨价](https://m.thepaper.cn/detail/32870636)
- 一篇博客引用「摩根士丹利 8 月研报」称中国大模型 API 平均输入价格同比上涨约 48%、输出上涨约 80%——来源是 CSDN 博客，未能核实，**不建议引用为事实**。— [CSDN 博客](https://deepseek.csdn.net/6a83c098662f9a54cb9e0a06.html)
- 价格仍远低于美国闭源模型：OpenRouter 上 DeepSeek 混合价从 0.34 降到 0.03 美元/百万 token（−90%），Anthropic 为 0.82 美元；但 Moonshot 的 Kimi K3.1 Pro 比 K2 贵 175%、GLM 5.3 贵 36%。DeepSeek V4.1 Flash 1017 约 0.02 美元/百万，对 Opus 5.5 的 0.59 美元。— [OpenRouter](https://openrouter.ai/state-of-ai-2026.md)
- 2026-02-09 至 02-15 当周，中国模型 token 调用量 4.12 万亿，首次超过美国模型的 2.94 万亿（平台口径在摘要中未说明，疑为 OpenRouter）。— [澎湃：从集体降价到集体涨价](https://m.thepaper.cn/detail/32870636)
- 消费端订阅/会员收入：未找到任何可靠数字。

**广告、电商、短视频（公司财报的二手解读；检索摘要）**
- 腾讯：广告收入 2026 年一季度同比 +20%、二季度 +22%，解读归因于 AI 定向与 AI 生成素材；三季度 Non-IFRS 经营盈利 680.73 亿元、同比 −6%，原因是新 AI 产品投入。— [36氪：2026 Q1 财报解读](https://36kr.com/p/3808627478519558)；[亿邦动力 2026-11-21](https://www.ebrun.com/20261121/721756.shtml)
- 阿里：AI 云与算力服务收入同比 +53%，AI 相关产品收入连续 13 个季度三位数同比增长；FY2026 净利润 1,021.27 亿元、同比 −19%。— [腾讯新闻转载 2026-08-31](https://news.qq.com/rain/a/20260831A09YFV00)
- 字节跳动：2026 年上半年收入约 1,200 亿美元、同比 +30%、净利润 200 亿美元；国内广告、电商、本地生活增速放缓，增量主要来自海外 TikTok 电商。（二手，非上市公司，数字来源为媒体报道）— [虎嗅](https://www.huxiu.com/article/4891881.html)
- 拼多多：营收同比基本持平，经营利润同比 +25%，在线营销服务及其他收入 +12%，交易服务收入 −12%（季度未在摘要中注明，应为 2026 年三季度）。未见公司把变化归因于 AI。— [亿邦动力 2026-11-21](https://www.ebrun.com/20261121/721756.shtml)
- 千问、豆包的购物/电商导流数据：未找到。

**编程工具（厂商自报，一手但未经独立核实）**
- 字节 TRAE：年度开发者报告称月活超过 160 万、全年近 6,000 万次会话、生成近 1,000 亿行代码；2025 年底报道称全球 600 万开发者。— [腾讯新闻 2025-12-29](https://news.qq.com/rain/a/20251229A065ZX00)
- 阿里：Qoder 全系产品用户超过 500 万；通义灵码于 2026-05 更名为 Qoder CN 并入该体系。— [界面](https://www.jiemian.com/article/14788309.html)
- 腾讯 CodeBuddy 用户数、各公司 AI 生成代码占比：未找到。
- 侧面证据：OpenRouter 上小米 MiMo-V2.5 连续 11 周领跑编程 token（峰值 44%），DeepSeek 编程 token 份额全年从 3% 升到 36%。— [OpenRouter](https://openrouter.ai/state-of-ai-2026.md)

**企业与政府部署**
- 2025 年全年：政务行业大模型中标项目数同比 +593%、披露金额 +275%，按金额排各行业第一。— [中新网 2026-01-16](https://www.chinanews.com.cn/cj/2026/01-16/10553026.shtml)
- 中央网信办与国家发改委联合发布《政务领域人工智能大模型部署应用指引》。— [同上](https://www.chinanews.com.cn/cj/2026/01-16/10553026.shtml)
- 2025 年 1–11 月主流云厂商累计中标 291 个大模型项目、金额超过 21 亿元，百度智能云 95 个项目、约 7.1 亿元居首；科大讯飞 2025 年全年 210 个项目、约 23.16 亿元。（二手）— [AIbase](https://www.aibase.com/zh/news/24007)
- 量级提示：全年公开中标金额是几十亿元人民币，与豆包的调用量或美国企业支出不在一个数量级；招标只覆盖公开采购，不含互联网公司自用和私有部署。
- 2026 年上半年的中标统计、DeepSeek 在政务/央国企的部署数量：未找到可靠来源。

**硬件、自动驾驶、人形机器人（只列标题数字）**
- AI 眼镜：IDC 称 2026 年一季度全球出货 356.6 万台（同比 +130.1%），中国 61 万台（+23.5%）；IDC 预测 2026 年中国智能眼镜出货约 491.5 万台（+77.7%）。「中国厂商占全球 45%」与「中国约占全球 20.8%」两个说法口径不同。（估算/预测，二手）— [新浪财经 2026-06-22](https://finance.sina.com.cn/jjxw/2026-06-22/doc-inieexuf2628352.shtml)；[腾讯新闻 2026-03-16](https://news.qq.com/rain/a/20260316A078U000)
- 小马智行 2026 年三季度（一手财报，经媒体）：总营收 2.99 亿元（+75.2%），Robotaxi 收入 1.19 亿元（+165.4%），占营收 39.9%；截至 9 月 30 日车队 2,768 辆；Uber 等伙伴承诺合计部署超过 4,000 辆。— [界面](https://m.jiemian.com/article/15347087.html)；[新浪财经](https://cj.sina.com.cn/articles/view/5099546123/12ff4e60b00102eezu)
- 萝卜快跑：截至 2026-10 覆盖 30 城（二手）；车队与订单数未找到。— [钛媒体](https://www.tmtpost.com/8210512.html)
- AI 玩具、AI 手机出货量；宇树、优必选 2026 年人形机器人出货量或订单：未找到。

**政策**
- 国务院 2025-08「人工智能+」行动意见的量化目标：到 2027 年新一代智能终端、智能体等应用普及率超过 70%，到 2030 年超过 90%。— [新华网 2026-05-25](https://www.news.cn/tech/20260525/062f159ce5d548dc8826965341e12524/c.html)
- 2026 年政府工作报告首次提出「深化拓展人工智能+」并推广智能体；4 月底中央政治局会议表述升级为「全面实施」。— [中新网 2026-03-05](https://www.chinanews.com.cn/cj/2026/03-05/10581748.shtml)；[新华网 2026-05-25](https://www.news.cn/tech/20260525/062f159ce5d548dc8826965341e12524/c.html)
- 一篇 2025 年底的报道称 2025 年中国智能体市场规模约 4,509 亿元（机构估算，口径不明，数字偏大，存疑）。— [新浪财经 2025-11-10](https://finance.sina.com.cn/roll/2025-11-10/doc-infwvuii2025858.shtml)
- 算力出口管制：检到的内容几乎都是 2025 年的——H20 需出口许可（英伟达称损失约 55 亿美元）、中国监管方一度禁止采购 H20 与 RTX Pro 6000D、华为昇腾 910C 量产。— [SCMP](https://www.scmp.com/tech/tech-war/article/3306793/us-nvidia-h20-restrictions-could-be-shot-arm-domestic-ai-chips-huaweis)；[SemiAnalysis](https://newsletter.semianalysis.com/p/huawei-ascend-production-ramp)
- 2026 年管制的最新状态及其对应用的可量化影响：未找到。唯一间接线索是上面「算力趋紧导致 API 涨价」的报道。

### Inferences
- 按已验证规模排序（我的排序，依据上面的数字）：(1) 消费端助手——用户数最大，约 5 亿月活，高度集中于豆包；(2) 云端模型调用——token 量最大，一年内翻数倍；(3) 广告/电商内嵌的 AI——没有单独的使用量数字，但它是财报里最清楚的收入归因（腾讯广告 +20% 以上）；(4) 编程工具——百万级月活，比美国的收入规模小得多；(5) 政企项目——公开金额为几十亿元量级；(6) 眼镜、Robotaxi、人形机器人——出货或车队在千到百万台量级，收入很小。
- 与美国的结构差异：美国的钱主要来自企业为编程和助手按用量/席位付费；中国的消费端助手免费，变现绕道云、广告和电商。相应地，中国模型在全球 token 榜上份额很高，在美国企业支出里份额不到 5%——token 份额不等于收入份额，这一点在中国模型上最明显。
- DeepSeek 是「用户下滑但调用上升」的例子：App 月活同比 −20%，而其模型在 OpenRouter 开放权重 token 中占 46%–65%。App 热度与模型被调用是两回事。
- 「价格战结束」的说法只对一部分成立：旗舰模型（Kimi、GLM）提价，低价档（DeepSeek Flash、MiniMax）继续降到每百万 token 两三美分。

### Gaps
- 2026 年下半年的中国助手月活/日活（QuestMobile 三季度、10–11 月）未找到；Kimi、文心、讯飞星火等未找到。
- 豆包、千问、元宝的付费订阅人数与收入，助手内广告或电商导流的金额：未找到。
- 国家数据局关于全国 token 调用量的 2026 年下半年官方数字未找到。
- 抖音、快手、拼多多把 AI 归因到广告或 GMV 的一手财报表述未找到（字节不上市）。
- AI 手机、AI 玩具出货量，宇树/优必选 2026 年出货量与订单，萝卜快跑车队与订单数：未找到。
- 2026 年美国算力出口管制的现状，以及国产算力缺口对应用上线的量化影响：未找到 2026 年来源。
- Caixin、LatePost、The Information 的付费内容未能读取。
