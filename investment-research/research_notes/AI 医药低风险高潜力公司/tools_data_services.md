# 给 AI 制药「卖铲子」的上市公司：工具、数据、算力、外包服务（截至 2026-12-23）

> 调研日 2026-12-23。行情与估值倍数统一取 **2026-12-22 收盘**，来源 stockanalysis.com 各公司 statistics 页（数据站注明源自 S&P Global Market Intelligence）——**单一二手来源，已开原页，未与交易所或公司文件交叉核对**。
> 标签：`[KNOWN]` 有出处；`[COMPUTED]` 本文计算；`[INFERRED]` 推断；`[GUESS]` 无依据。置信度 HIGH / MED / LOW。
> 「(摘)」= 只看到搜索摘要、没有打开原文。未标「(摘)」的网页事实 = 已开原页。「一手」= 公司新闻稿 / SEC 文件 / 监管机构；「二手」= 数据站、媒体；「三手」= 转述媒体的评论或聚合稿。
> 本文只陈列事实，不给买卖建议、目标价或「值得买」的判断。数据站上的分析师目标价一律未转录。
> 与本机已有笔记的关系：`research_notes/量子安全与AI医药股票/ai_biology.md`（12-21）已覆盖 TWST / ILMN / TXG / SDGR / CERT 的 Q3 财务细节，`reports/生物药绕不开的供应商.md`（12-16）已覆盖 FDA 动物试验时间线与 12-15 估值表，`tickers/TWST.md`、`tickers/CRL.md`、`tickers/ISRG.md` 有判决档。本文对这些只补新增与变化，重复处直接引用本地文件。

---

## 每家公司自己披露的 AI 相关收入、订单或客户数

### Takeaway

22 家里，**只有 Twist 把 AI 客户收入写成了美元数**（FY2026 $5,910 万，FY2027 指引内假设 $1 亿）。其余给的是「计数」而不是收入：IQVIA「已部署 400 多个 AI 代理」、Doximity「190 多家机构购买 AI 套件」、Veeva「Vault AI 按订阅费 10% 定价、采用在扩大」。Thermo Fisher、Danaher、Illumina、Agilent、Waters、Bruker、Sartorius、Lonza、ICON、Medpace、Charles River、Certara、Schrödinger、Cadence（OpenEye）、NVIDIA（医疗）、Alphabet（Isomorphic）**均未单列 AI 相关收入**。

### Cited Findings

**有美元数的**

- **Twist (TWST)**：AI 药物发现收入 FY2025 $2,150 万 → FY2026 $5,910 万（+175%）；FY2027 收入指引 $5.50–5.60 亿，其中假设 AI 药物发现 $1 亿。`[KNOWN, 一手 8-K + 二手电话会转录, HIGH]` — 本地 `tickers/TWST.md`；[FY26 8-K EX-99.1](https://www.sec.gov/Archives/edgar/data/0001581280/000158128026000053/twst-2026930xex991.htm)
  - 占比：$5,910 万 ÷ $4.594 亿 = 12.9%；FY27 假设 $1 亿 ÷ 指引中值 $5.55 亿 = 18.0%。`[COMPUTED, HIGH]`
  - CEO 称 AI 药物发现的订单三位数增长在 FY2027「可能延续」。`[KNOWN, 二手, MED]`(摘) — [R&D World](https://www.rdworldonline.com/?p=84367)
  - 公司表示从 FY27 Q1 起增加按客户群的披露；Wolfe 会议上提到一个 NGS 客户使其 NGS 占比接近 20%（口径不清，与「无单一客户超 10%」的旧说法可能不是同一量法）。`[KNOWN, 二手, LOW-MED]`(摘) — [Investing.com 会议转录](https://ng.investing.com/news/transcripts/twist-bioscience-at-wolfe-research-conference-strategic-growth-amid-challenges-93CH-2215004)
  - 2026-09 Eli Lilly 将 Twist 定为其 AI 平台的首选抗体数据供应商。`[KNOWN, 二手, LOW-MED]`(摘) — [MT](https://www.mt.co.kr/en/stock/2026/10/04/2026100416350670564)

**只有计数或定价、没有收入的**

- **Veeva (VEEV)**，FY27 Q3（截至 2026-10-31，12/03 发布）新闻稿原话（已开原文转载）：
  - 「Adoption of Vault AI agents, which help users work more productively inside Vault applications」「also expanding」「supported by a simple 10% pricing model.」
  - 「Veeva's agentic labor platform, Veeva Falcon, is advancing rapidly.」「Customers are now live with Falcon MLR for commercial」；Falcon Clinical Intake 有早期采用者兴趣；安全与注册代理在开发中。
  - **未披露** AI 代理收入、付费客户数。`[KNOWN, 一手新闻稿经 finviz 转载, HIGH]` — [Veeva FY27 Q3 新闻稿](https://finviz.com/news/429939/veeva-announces-fiscal-2027-third-quarter-results)
  - 定价细节：Vault AI 按客户 Vault 订阅费的 10% 收（第一年 5%），不限用量、不按 token 计费，算力成本由 Veeva 承担；此前（2025-10 公告、2026-03 电话会）是按用量 / token 计费。Falcon 如何定价未查到。`[KNOWN, 二手, MED]`(摘) — [Contract Pharma 2026-10-22](https://www.contractpharma.com/?p=94710)；[SaaS Rise](https://www.saasrise.com/news/veeva-shifts-vault-ai-to-flatfee-model-at-10-of-subscription-c6c0063a-5453-4c5f-8265-aec12504bb64)
  - 同季非 AI 的订单事实：新增 28 家 Vault CRM 客户（含 4 家前 20 大药企）；前 20 大药企 CRM 决策全部做完，Veeva 拿到 14 家；200 多家客户已上线。`[KNOWN, 一手, HIGH]` — 同上新闻稿
- **IQVIA (IQV)**，Q3'26 新闻稿（已开原文转载）CEO 原话片段：「increased penetration of AI-powered solutions with over 400 AI agents deployed to date」。新闻稿里与 AI 相关的只有这一句加公司简介里的「Healthcare-grade AI®」套话；**未给 AI 收入**。`[KNOWN, 一手经 finviz 转载, HIGH]` — [IQVIA Q3'26 新闻稿](https://finviz.com/news/408579/iqvia-reports-third-quarter-2026-results)
  - 电话会口径为 415 个代理；分析师称临床订单为四年最强，管理层把一部分归因于 AI 工具。`[KNOWN, 二手, MED]`(摘) — [StockStory](https://stockstory.org/us/stocks/nyse/iqv/news/earnings-call/iqv-q3-deep-dive-ai-adoption-and-clinical-momentum-drive-growth-guidance-raised)
  - 2026-03：公司称已申请 100 多项 AI 专利、部署 150 多个代理、前 20 大药企中 19 家已开始把 IQVIA 代理接入工作流。`[KNOWN, 一手新闻稿, MED]`(摘) — [BusinessWire 2026-03-16](https://www.businesswire.com/news/home/20260316372554/en/)
  - 代理数 150+（3 月）→ 400+（10 月）。`[COMPUTED, 基于两条摘要, MED]`
- **Doximity (DOCS)**，FY27 Q2（截至 2026-09-30，11/05 发布）：190 多家机构已购买其 AI 套件（上季 165 家）；AI 支出同比增长 6 倍多；非 GAAP 毛利率从上季 92% 降到 88%；AI Search 收入预计在 2027 日历年「逐步」爬坡，因为项目要过医学-法务审核。**未给 AI 收入**。`[KNOWN, 二手转述电话会与新闻稿, MED]`(摘) — [Fierce Healthcare](https://www.fiercehealthcare.com/ai-and-machine-learning/doximity-expands-clinical-ai-footprint-more-190-health-systems)；[新闻稿转载](https://finviz.com/news/417627/doximity-announces-fiscal-2027-second-quarter-financial-results)
- **Certara (CERT)**：未单列 AI 收入。可核对的是软件订单：Q3 软件订单 $4,690 万（+15%），过去 12 个月 $2.024 亿（+8%）；服务订单 $4,560 万（−5%）。`[KNOWN, 一手, HIGH]`(摘，数字与本地笔记已开原文一致) — [Certara Q3 新闻稿](https://www.certara.com/pressrelease/certara-reports-third-quarter-2026-financial-results/)
- **Schrödinger (SDGR)**：未单列 AI 收入。AI 产品 Bunsen（代理式「co-scientist」）Q2 开始早期试用。Q3 ACV $4,470 万（+17%），过去四季 $2.14 亿；软件收入 $3,820 万（+6%），托管软件 $1,720 万（+49%）。`[KNOWN, 一手经二手, MED]`(摘) — [SDGR Q3 新闻稿转载](https://finviz.com/news/415915/schrodinger-reports-third-quarter-2026-financial-results)；财务细节见本地 `ai_biology.md`

**未单列，只有管理层说法或合作新闻的**

- **Thermo Fisher (TMO)**：未单列。Q3 电话会 CEO 提到电镜上的 AI 软件被药企用于自动化流程和基于结构的药物发现、新推出 AI 临床研究助手；管理层对 AI 驱动的需求表态正面，但**没有量化**其对长期有机增长的贡献。`[KNOWN, 二手电话会摘要, LOW-MED]`(摘) — [stockhub 电话会摘要](https://stockhub.kr/en/insights/20261021-tmo-cy26q3-earnings-call)
  - 合作：2025-10 与 OpenAI（聚焦 PPD 临床试验业务）；2026-01-12 与 NVIDIA（仪器智能化、实验室自动化）。行业媒体称后者细节少于前者，且是四个月内第四个 AI 合作。`[KNOWN, 一手新闻稿 + 二手评论, MED]`(摘) — [OpenAI 合作](https://www.businesswire.com/news/home/20251016668531/en/)；[NVIDIA 合作](https://www.businesswire.com/news/home/20260112999582/en/)；[R&D World](https://www.rdworldonline.com/?p=80560)
- **Danaher (DHR)**：未单列。CEO Rainer Blair 在 Q1'26 电话会（2026-04-21）原话：「AI is a tailwind in the short and long term, and we are well positioned」。`[KNOWN, 二手转录, MED]`(摘) — [Motley Fool 转录](https://www.fool.com/earnings/call-transcripts/2026/04/21/danaher-dhr-q1-2026-earnings-call-transcript/)
  - 2026-11-20 与 Microsoft 合作，在 Azure / Foundry 上建仪器代理平台；首个产品是 Molecular Devices 的 MetaXpress Acquire AI Assistant（年内上市），其余 2027 年；平台仍在开发中。公司自报的 Leica 显微镜早期测试：新手用时最多少 83%、步骤最多少 68%。`[KNOWN, 一手新闻稿经转载 + 二手, MED]`(摘) — [新闻稿转载](https://finviz.com/news/425703/danaher-collaborates-with-microsoft-to-make-scientific-instruments-agentically-connected-and-laboratories-more-intelligent)；[MedTech Dive](https://www.medtechdive.com/news/danaher-partners-with-microsoft-to-create-an-agentic-ai-platform/875437/)
- **Illumina (ILMN)**：未单列。Q3 新闻稿只有 CEO 一句「为 AI 改变对人类生物学的理解打基础」。Billion Cell Atlas 过半、GSK 加入、BioInsight 与 SpliceAI2 见本地笔记（已开一手准备稿）。`[KNOWN, 一手, HIGH]` — 本地 `ai_biology.md`；[Q3 8-K](https://www.sec.gov/Archives/edgar/data/0001110803/000111080326000202/q326earningsrelease.htm)(摘)
- **10x Genomics (TXG)**：未单列。Sentira Single Cell（由 Anthropic 的 Claude 驱动的自然语言分析）是产品新闻，无收入披露。`[KNOWN, 一手经本地笔记, MED]` — 本地 `ai_biology.md`
- **Agilent (A)**：未单列。FY26 Q4 新闻稿没有与 AI 或自主实验室挂钩的收入数字，管理层提到了两者。`[KNOWN, 二手对一手的概括, MED]`(摘) — [Agilent Q4 FY26 8-K](https://www.sec.gov/Archives/edgar/data/0001090872/000109087226000082/exhibit991-q426pressrelease.htm)
- **Waters (WAT)**、**Bruker (BRKR)**、**Sartorius**：本轮检索到的 Q3 / 九个月业绩材料里未出现 AI 相关收入或订单口径。`[KNOWN, 基于搜索摘要的缺席观察, LOW-MED]`(摘) — [Waters Q3 8-K](https://www.sec.gov/Archives/edgar/data/0001000697/000119312526444400/d22941dex991.htm)；[Bruker Q3 8-K](https://www.sec.gov/Archives/edgar/data/0001109354/000119312526446176/brkr-ex99_1.htm)；[Sartorius 九个月新闻稿](https://www.sartorius.com/en/company/newsroom/corporate-news/2026-nine-month-results-sartorius-group-1886514)
- **Lonza**：未单列；2026-10-14 资本市场日与 Q3 更新里未见 AI。唯一找到的是 2025 年报称用生成式 AI 改进项目管理、降低行政开销——是内部降本，不是收入。`[KNOWN, 二手对一手的概括, LOW-MED]`(摘) — [Lonza CMD 公告](https://live.deutsche-boerse.com/nachrichten/Lonza-Upgrades-Organic-Growth-Model-and-Mid-term-Financial-Ambitions-at-Capital-Markets-Day-Q3-2026-In-Line-with-Expectations-a0f26432-ccc4-47b0-b1db-94f9c178ea53)
- **ICON (ICLR)**：Q3 业绩检索结果里没有 AI 内容。`[KNOWN, 缺席观察, LOW-MED]`(摘) — [ICON Q3 新闻稿](https://www.iconplc.com/news-events/press-releases/icon-reports-third-quarter-2026-results)
- **Medpace (MEDP)**：未单列；CEO 的 AI 表态是负面的，见下一节。
- **Charles River (CRL)**：未单列 AI 或新方法学（NAMs）收入。能找到的最接近数字：收购的 PathoQuest（用测序替代动物做病毒安全性检测）预计 2026 年收入 $1,500–2,000 万。`[KNOWN, 二手转述公司公告, MED]`(摘) — [CRL 业务更新](https://www.barchart.com/story/news/37006367/charles-river-laboratories-provides-business-updates)
- **Cadence (CDNS) · OpenEye / Cadence Molecular Sciences**：**未单列**，Cadence 只报公司整体。2026.2 版 Orion 加入生成式设计（Brood）；2026-06-23 公司博客称整合 NVIDIA BioNeMo 代理工具的 Orion Agentic AI 预计 2026 下半年给早期客户。查到的具名客户（Pfizer、Sygnature）是旧新闻、无日期。`[KNOWN, 公司网站, MED]`(摘) — [OpenEye 新闻](https://www.eyesopen.com/news/announcing-release-of-2026.2-orion-small-molecule-discovery-suite)；[Cadence 博客](https://community.cadence.com/cadence_blogs_8/b/corporate-news/posts/accelerating-drug-discovery-with-agentic-ai-and-computational-science)
- **NVIDIA (NVDA) · BioNeMo / 医疗**：**公司不把医疗或生命科学作为分部披露**。Q3 FY27（截至 2026-10-25）只报数据中心 $1,076 亿、边缘计算 $82 亿。`[KNOWN, 一手新闻稿, HIGH]`(摘) — [NVIDIA Q3 FY27](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)
  - 流传的「医疗年收入约 $10 亿」是一位 JPMorgan 分析师对 FY26 的**预测**，不是公司报告数。`[KNOWN, 三手, LOW]`(摘) — [Benzinga](https://benzinga.com/z/42974082)
  - 2026-01-12：NVIDIA 与 Lilly 宣布共建 AI 实验室，双方计划 5 年内在人才、基础设施和算力上投入最多 $10 亿——这是联合承诺，不是 NVIDIA 的收入。同日宣布 BioNeMo 扩展与 Thermo Fisher 合作。`[KNOWN, 一手新闻稿, MED-HIGH]`(摘) — [NVIDIA–Lilly](https://nvidianews.nvidia.com/news/nvidia-and-lilly-announce-co-innovation-lab-to-reinvent-drug-discovery-in-the-age-of-ai)；[BioNeMo](https://nvidianews.nvidia.com/news/nvidia-bionemo-platform-adopted-by-life-sciences-leaders-to-accelerate-ai-driven-drug-discovery)
- **Alphabet (GOOG) · Isomorphic Labs / AlphaFold**：Isomorphic 不单列，并在 Other Bets 内。Q3'26 Other Bets 收入 $3.72 亿（上年 $3.44 亿），经营亏损 $20.47 亿（上年 $14.26 亿）；10-Q 把亏损扩大主要归因于员工薪酬。电话会只提到 Isomorphic 在用 Argon 支持药物设计。`[KNOWN, 一手 10-Q, HIGH]`(摘) — [Alphabet Q3'26 10-Q](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000084/goog-20260930.htm)
  - Other Bets 收入占 Alphabet 当季收入 $1,275.77 亿的 0.29%。`[COMPUTED, HIGH]`
- **Intuitive Surgical (ISRG，仅作对照)**：不是 AI 制药供应商，无相关口径。财务见下文风险读数与本地 `tickers/ISRG.md`。

### Inferences

- `[INFERRED, HIGH]` 「报表上看得到 AI 收入」按严格口径只有 Twist 一家（本地笔记另记金斯瑞只给了「翻倍」、没给金额）。其余公司的 AI 披露是活动量（代理数、购买机构数）或定价规则，无法换算成收入。
- `[INFERRED, MED]` Veeva 把 Vault AI 从按用量改成订阅费的固定 10%，意味着如果全面采用，AI 对订阅收入的理论上限就是约 10% 的加价（第一年 5%）；实际采用率公司没有披露，所以这只是定价规则的算术含义，不是预测。
- `[INFERRED, MED]` Doximity 是这批公司里唯一能在利润表上看到 AI **成本**的：毛利率一个季度掉 4 个百分点，而 AI 收入被公司自己推到 2027 年。
- `[INFERRED, MED]` NVIDIA 与 Alphabet 即使医疗 / Isomorphic 业务做得很好，对各自总收入的占比也极小（Other Bets 整体 0.29%）；把它们当作「AI 制药敞口」在算术上不成立。

### Gaps

- IQVIA 2026-12-01 投资者日的内容（AI 目标、利润率目标）：检索未命中，未查到。
- Thermo Fisher、Danaher Q3 电话会关于 AI 的原话：只拿到二手摘要，未开转录原文。
- NVIDIA 医疗 / 生命科学垂直的任何公司口径收入：未查到。
- Isomorphic Labs 的收入、与 Lilly / Novartis 的里程碑收款金额：未查到。
- Veeva Falcon 的定价与付费客户数：未查到。
- Agilent、Waters、Bruker、Sartorius、Lonza、ICON 的「未提 AI」是基于搜索摘要的缺席观察，未逐份通读新闻稿与电话会，不能当作「公司从未提及」。

---

## AI 对它是增量还是威胁：正反两面的证据

### Takeaway

2026 年市场实际交易过「AI 是威胁」：2 月起临床外包股因 AI 代理发布而下跌，4 月 OpenAI 发布生命科学模型后临床前外包股再跌；但同期 Q3 的订单数据方向相反（Medpace 新签创纪录、IQVIA 四年最强、ICON 订单出货比 1.56）。湿实验一侧，唯一找到的量化估计（咨询公司调查）是单个项目的实验数降约四分之一、项目数增加后总实验量只降约 5%、高复杂度实验占比从 30% 升到 46%。动物试验一侧，FDA 的单抗指南至今仍是草案，Charles River 的订单和指引在上调，但公司自己的 10-K 把取消动物试验列为重大不利风险。

### Cited Findings

**临床外包（IQV / ICLR / MEDP，及 TMO 的 PPD）**

- 威胁侧——股价：Reuters 2026-03-31 报道，IQVIA、Medpace、Charles River 自 2 月 Anthropic 发布高级 AI 代理后大幅下跌，担心药企把试验工作收回内部；药企与 AI 公司的一波合作加剧了担忧。报道标题的立场是「抛售可能误判了颠覆风险」。具体跌幅未拿到。`[KNOWN, 二手 Reuters 经转载, MED]`(摘；两个转载页打开后正文为空) — [MarketScreener 转载](https://www.marketscreener.com/news/ai-led-selloff-in-contract-research-firms-may-be-misjudging-disruption-risk-ce7e51dedc88ff23)
  - 利益披露：触发事件涉及 Anthropic，本笔记由 Anthropic 的模型撰写，这里只按媒体报道记录，不作评价。
- 威胁侧——公司自己的话：Medpace CEO August Troendle 在 Q4'25 电话会（2026-02）称，表面上看 AI 对服务公司是「净负面」，因为自动化会随时间降低收入潜力；2026 年不预期有任何生产率优势，投入可能抵消早期收益；Q1'26 电话会重申 AI 要先投入才有净节省。`[KNOWN, 二手转录, MED]`(摘) — [Motley Fool Q4'25 转录](https://www.fool.com/earnings/call-transcripts/2026/02/10/medpace-medp-q4-2025-earnings-call-transcript/)；[Q1'26 电话会要点](https://www.marketbeat.com/instant-alerts/medpace-q1-earnings-call-highlights-2026-04-23/)
  - 当日股价跌 14%，但检索到的来源把主因归为取消率升高，不是 AI 表态；另一篇评论则归因于 CEO 对 AI 问题的回答。两种归因并存，未能裁定。`[KNOWN, 二手 / 三手冲突, LOW]`(摘) — [Fintool](https://fintool.com/app/research/companies/MEDP/earnings/Q4%202025)；[Clinical Leader](https://www.clinicalleader.com/doc/joel-white-s-q-cro-breakdown-strong-bookings-a-sell-off-that-didn-t-match-and-the-disruption-gap-nobody-is-talking-about-0001)
- 威胁侧——时间压缩：TD Cowen 估计完全 AI 化的后期试验可从 58 个月缩到 47 个月（少 11 个月）；分析师预期会出现按 AI 效率分成的新合同形式。`[KNOWN, 三手（卖方估计经媒体转述）, LOW]`(摘) — 同上 MarketScreener 转载
- 增量侧——订单：
  - IQVIA Q3'26 净新签 $32 亿（+15%），订单出货比 1.2；研发服务合同积压 $326 亿，未来 12 个月可转收入约 $94 亿（+10%）。`[KNOWN, 一手经转载, HIGH]` — [IQVIA Q3 新闻稿](https://finviz.com/news/408579/iqvia-reports-third-quarter-2026-results)
  - Medpace Q3'26 净新签 $8.734 亿（+10.6%，历史最高）；期末积压约 $32 亿（+5.6%）。`[KNOWN, 一手经二手, MED-HIGH]`(摘) — [Medpace Q3 8-K](https://www.sec.gov/Archives/edgar/data/0001668397/000166839726000034/medp-20261021exx991.htm)
  - ICON Q3'26 净新签 $31.5 亿，订单出货比 1.56，连续四季高于 1.3；积压 $245 亿。`[KNOWN, 一手经二手, MED-HIGH]`(摘) — [ICON Q3 新闻稿](https://www.iconplc.com/news-events/press-releases/icon-reports-third-quarter-2026-results)
- 反向证据（订单数字本身的质量）：
  - IQVIA 同季把积压下调约 $21 亿，原因是清理超过 18 个月不活跃的试验；公司称不影响历史业绩、2026 指引、订单出货比。有评论质疑此前积压口径的可靠性。`[KNOWN, 一手 + 三手评论, HIGH / LOW]` — 同上 IQVIA 新闻稿；[Panabee](https://www.panabee.com/news/iqvia-earnings-q4-2026)(摘)
  - ICON 订单强，但 Q3 收入同比 −2.9%，且毛订单 $37.89 亿中取消 $6.39 亿。`[KNOWN, 一手经二手, MED-HIGH]`(摘) — 同上 ICON 新闻稿
  - 取消占毛订单 16.9%（$6.39 亿 ÷ $37.89 亿）。`[COMPUTED, MED]`
- 2026-12-18 一篇行业专栏把 CRO 订单激增解读为 2027 年产能和费率趋紧的信号。`[KNOWN, 三手评论, LOW]`(摘) — [Clinical Leader](https://www.clinicalleader.com/doc/the-cro-booking-boom-is-a-warning-secure-rates-and-capacity-early-in-2027-0001)

**临床前外包与动物试验（CRL）**

- 监管侧时间线（本地报告已核，一手）：2025-04-10 FDA 路线图 → 2025-12-02 单抗指南草案（建议对部分单抗取消或减少长期灵长类毒理研究）→ 2026-03 新方法学通用考虑指南草案（意见截止 05-19）→ 2026-04 一周年报告 → 2026-09 直接最终规则（改法规用语）。`[KNOWN, 一手 FDA, HIGH]` — 本地 `reports/生物药绕不开的供应商.md`；[FDA 单抗草案新闻稿](https://www.fda.gov/news-events/press-announcements/fda-releases-draft-guidance-reducing-testing-non-human-primates-monoclonal-antibodies)(摘)；[RAPS 2026-03-18](https://www.raps.org/news-and-articles/news-articles/2026/3/fda-drafts-guidance-on-animal-testing-alternatives)(摘)
- **本轮未查到单抗指南定稿的证据**：FDA 新方法学页面仍把它列为 2025 年草案；检索未命中 2026-11 / 12 的新动作。`[KNOWN, 基于搜索摘要, MED]`(摘) — [FDA NAMs 页面](https://www.fda.gov/science-research/science-and-research-special-topics/new-approach-methodologies-nams)
- 威胁侧：
  - CRL 的 10-K 写明取消研究用动物「可能对业务有重大不利影响」。`[KNOWN, 二手转述, MED]` — 本地供应商报告引 [The Capitol Forum](https://thecapitolforum.com/?p=3958)
  - 安全评价分部约占收入 60%；用猴与单抗研究占比公司不披露。`[COMPUTED / KNOWN, HIGH]` — 本地 `tickers/CRL.md`
  - 2026-04-16 OpenAI 发布生命科学模型 GPT-Rosalind 后，一篇分析称临床前 CRO 板块下跌，理由是早期研发效率提升；同文认为受影响的主要是文献筛选类任务。跌幅未给。`[KNOWN, 三手分析稿, LOW]`(摘) — [TradingKey](https://www.tradingkey.com/analysis/stocks/us-stocks/261793997-openai-gpt-rosalind-cro-tradingkey)；发布本身 — [OpenAI](https://openai.com/index/introducing-gpt-rosalind)(摘)
  - CRL 在 2026-02-25 宣布把含新方法学和小分子 AI 平台的欧洲发现资产（5 个站点）卖给 IQVIA，现金 $1.45 亿加最多 $1,000 万或有对价；原定 Q2 交割。`[KNOWN, 一手新闻稿 + 二手, MED-HIGH]`(摘) — [IQVIA 新闻稿](https://www.businesswire.com/news/home/20260225724183/en/)；[Fierce](https://www.fiercepharma.com/cro/charles-river-sells-manufacturing-and-discovery-businesses-fulfill-promised-strategic-pivot)
- 增量 / 无影响侧：
  - CRL Q3'26 有机 +4.7%，安全评价 +5.9%；2026 有机增长指引从年初的「−1% 到持平」上调到「至少 +1.5%」。`[KNOWN, 一手, HIGH]` — 本地 `tickers/CRL.md`（Q3 8-K）；年初指引 — [Q4'25 电话会转录](https://www.fool.com/earnings/call-transcripts/2026/02/18/charles-river-crl-earnings-call-transcript/)(摘)
  - 管理层：减少动物试验「是演进不是革命」；AI 是长期辅助技术，「没有迫近的颠覆」。`[KNOWN, 二手, MED]`(摘) — [Fierce Biotech](https://www.fiercebiotech.com/research/charles-river-coo-says-animal-testing-evolution-and-not-revolution-company-digs-new)
  - 2026-01 CRL 仍花约 $5.07 亿买下柬埔寨猴场。`[KNOWN, 一手, HIGH]` — 本地 `tickers/CRL.md`
  - 反向的反向：研究模型与服务分部 Q3 有机 −0.6%，年初指引里该分部为低到中个位数下降。`[KNOWN, 一手, HIGH]`(摘)

**试剂耗材、仪器、测序（TMO / DHR / ILMN / TXG / A / WAT / BRKR / Sartorius / TWST）**

- 唯一找到的量化估计：Oliver Wyman 对 150 位研发高管的调查——83% 称已在试点或更大规模部署 AI 药物发现工具，近半数已用于生产；单个项目的实体实验数预计降约四分之一，但项目数增加抵消大部分，总实验量仅比今天低约 5%；高复杂度实验占比 3–5 年内从 30% 升到 46%（复杂实验 +46%、常规实验 −27%）；报告自己提示「用量更高不等于收入更高」，部分需求会以外包服务形式购买。`[KNOWN, 二手（咨询公司调查，有业务利益）, LOW-MED]`(摘) — [Oliver Wyman](https://www.oliverwyman.com/en/insights/ai-drug-discovery-reinvest-savings/)
- 威胁侧——股价：William Blair 分析师称其覆盖的工具股曾因「湿实验过时论」承受巨大压力。`[KNOWN, 二手卖方, LOW-MED]`(摘) — [William Blair 播客页](https://www.williamblair.com/Insights/How-AI-Is-and-Isnt-Rewriting-the-Life-of-a-Drug-Podcast)
- 增量侧——论点：同一分析师认为 AI 若产出更多候选分子，会带来更多湿实验验证需求。这是卖方观点，不是数据。`[KNOWN, 二手卖方, LOW]`(摘) — 同上
- 增量侧——数据：Twist 的 AI 药物发现收入 +175%（见上一节）是这条论点在报表上唯一的直接证据。`[KNOWN, HIGH]`
- 与 AI 无关的需求读数（防止误归因）：
  - TMO Q3 有机 +6%，CEO 归因于药企和生物技术、工业与应用市场的客户活动走强；当季含约 $6,000 万关税退款带来的调整后营业利润。`[KNOWN, 二手转述一手, MED]`(摘) — [finviz](https://finviz.com/news/405542/thermo-fisher-scientific-reports-9-revenue-growth-as-third-quarter-earnings-beat-estimates)
  - DHR：生物工艺耗材高个位数增长来自已上市疗法的需求；设备订单 Q1 +30% 以上，Q2 管理层称处于「多年资本开支周期的早期」，驱动是产能回流。`[KNOWN, 二手转录, MED]`(摘) — [Motley Fool Q2 转录](https://www.fool.com/earnings/call-transcripts/2026/07/21/danaher-dhr-q2-2026-earnings-call-transcript/)
  - ILMN：临床耗材增长、科研耗材下降。`[KNOWN, 一手, HIGH]` — 本地 `ai_biology.md`
  - BRKR：Q3 科学仪器分部有机 −0.4%，并计提 $1.745 亿商誉减值。`[KNOWN, 一手经二手, MED-HIGH]`(摘) — [Bruker Q3 8-K](https://www.sec.gov/Archives/edgar/data/0001109354/000119312526446176/brkr-ex99_1.htm)

**软件与数据（VEEV / CERT / SDGR / DOCS）**

- Veeva：AI 定价从按用量改为固定比例（见上一节）；前 20 大药企 CRM 决策 14 家归 Veeva，即 6 家没选它。`[KNOWN, 一手, HIGH]`；「6 家」`[COMPUTED, HIGH]`
- Schrödinger：前 9 月软件收入 $1.063 亿，低于上年同期 $1.169 亿。`[KNOWN, 一手 10-Q, HIGH]` — 本地 `ai_biology.md`
- 同行样本减少：Simulations Plus 2026-10-06 被私有化退市。`[KNOWN, 一手, HIGH]` — 本地 `ai_biology.md`
- Doximity：收入 +4%，AI 支出 6 倍增长，毛利率下降；一篇评论称留存指标走弱。`[KNOWN, 二手 / 三手, MED / LOW]`(摘) — [finviz 评论](https://finviz.com/news/418110/doximity-beats-its-own-guide-and-raises-again-but-eroding-retention-metrics-put-the-ai-reacceleration-story-on-trial)

**下游客户的状态**

- Isomorphic Labs：2026-05 B 轮 $21 亿，2026-11-17 C 轮 $50 亿（Greenoaks 与 Sequoia 领投）；估值未披露（Bloomberg 报道过约 $500 亿的洽谈）；CEO 1 月称 2026 年底前开始首批临床试验（此前目标是 2025 年底）；截至检索到的报道，没有 Isomorphic 设计的化合物进入人体给药的确认。`[KNOWN, 一手新闻稿 + 二手, MED]`(摘) — [Isomorphic 融资稿](https://www.isomorphiclabs.com/press/isomorphic-labs-funding)；[City AM](https://www.cityam.com/?p=2479401)；[Investing.com 延期报道](https://www.investing.com/news/stock-market-news/googlebacked-ai-drug-discovery-startup-isomorphic-labs-delays-clinical-trial-timeline-4456134)
- 本地笔记记录：截至 2026-12 没有任何 AI 发现的药获批（二手，未重核 FDA 数据库）。— 本地 `ai_biology.md`

### Inferences

- `[INFERRED, MED]` 2026 年的证据结构是「股价先按威胁定价、订单随后按增量或无影响兑现」。但订单是滞后且可取消的量（IQVIA 清掉 $21 亿、ICON 取消占毛订单约 17%），不能当作对「AI 不构成威胁」的证明——AI 压缩试验周期的影响如果存在，会先出现在单个合同金额和费率上，而这两项三家都不披露。
- `[INFERRED, MED]` Medpace CEO 是这批公司里唯一公开说 AI 对自家模式「表面上净负面」的管理层；IQVIA 则把 AI 讲成订单驱动。两家做的是同一类生意，说法相反，至少有一方的表述不是在描述事实而是在管理预期。
- `[INFERRED, MED]` Charles River 的情况是三个事实并存：监管草案未定稿、订单和指引上调、公司把新方法学和 AI 资产卖给了 IQVIA 同时加码买猴场。这说明管理层的资本配置押的是动物试验需求延续，而不是替代技术。
- `[INFERRED, LOW-MED]` 对耗材与仪器公司，2026 年有机增速的差异（Waters +10%、Agilent +6.6%、Thermo +6%、Danaher +3%、Bruker +0.7%）能被终端市场结构（已上市药的生产耗材、临床 vs 学术科研）解释，本轮没有找到任何一家把增速变化归因于 AI 的量化披露。把这些公司的涨跌归因于 AI，缺少证据。
- `[INFERRED, LOW, post-hoc]` 「AI 带来更多湿实验」与「AI 减少湿实验」两种说法都能事后解释 2026 年的数据；Oliver Wyman 的 −5% 总量估计若成立，两者对总量都接近中性，影响主要在结构（复杂实验、外包）。这是事后容纳，不是预测。

### Gaps

- 2026 年 2–4 月临床外包股的具体跌幅：Reuters 原文未能打开，未查到可靠数字。
- FDA 单抗指南是否已定稿、2026-09 直接最终规则的生效状态：只有搜索摘要，未开 Federal Register。
- CRL 用猴 / 单抗研究占收入比、新方法学收入总额：公司不披露（2025 年曾有约 $2 亿的说法，凭记忆未核）。
- IQVIA 收购 CRL 发现资产是否已交割：未查到。
- 任何一家 CRO 的单合同金额或费率变化：未披露。
- 耗材公司按「AI 药物发现客户」拆分的需求：除 Twist 外无人披露。
- ICON、Thermo Fisher（PPD / Clario）管理层对 AI 影响的原话：未取到。

---

## 风险读数（每家一行）

### Takeaway

按负债看，净现金的是 Veeva、Medpace、Doximity、Intuitive、NVIDIA、Alphabet 以及三家仍亏损的 Twist、10x、Schrödinger；杠杆最高的是 IQVIA（数据站口径净负债 / EBITDA 约 4.5 倍，公司口径 3.45 倍）、Sartorius、Thermo Fisher、Bruker、Charles River、Waters。按最近一次指引，本轮查到的公司里**没有一家下调全年收入指引**；Certara 是收窄到低位（2–3%），Intuitive 是收窄手术量区间，Bruker 是维持。Twist、10x、Schrödinger 无市盈率可言。

### Cited Findings

行情与倍数：stockanalysis.com statistics 页，2026-12-22 收盘，`[KNOWN, 单一二手, MED]`，已开原页。净负债 / EBITDA 为本文用该页「净现金（负债）÷ EBITDA（过去 12 个月）」所算，`[COMPUTED, MED]`，与公司自报的调整后口径不同。营业利润率为数据站过去 12 个月口径（GAAP 性质，数据站未说明调整项）。预期市盈率的口径数据站未注明。增速与指引来自公司最近一期披露，多数为 (摘)。

| 公司 | 过去 12 个月收入 | 最近一期增速（口径） | 营业利润率 | 净负债 / EBITDA 或净现金 | 最近一次指引 | 市盈率（过去 / 预期）· 市销率 | 12/22 收盘 · 市值 |
|---|---|---|---|---|---|---|---|
| TMO | $473.5 亿 | Q3 报告 +9%，有机 +6% | 19.1% | 净负债 $353.1 亿，2.91 倍 | **上调**：2026 收入 $477–482 亿，有机 4% | 37.9 / 26.6 · 5.62 | $718.05 · $2,660.5 亿 |
| DHR | $256.1 亿 | Q3 报告 +8.5%，核心 +3.0%（剔呼吸道 +5.5%） | 22.0% | 净负债 $221.0 亿，2.68 倍 | **上调**每股收益：$8.57–8.62（原 $8.45–8.60） | 38.9 / 26.1 · 6.52 | $237.43 · $1,670.4 亿 |
| ILMN | $45.4 亿 | Q3 +4.2%；剔关税退款有机 +4.7% | 19.1% | 净负债 $9.76 亿，0.86 倍 | **上调**：$46.4–46.6 亿（原 $46.0–46.4 亿） | 39.9 / 39.0 · 7.74 | $232.47 · $351.5 亿 |
| TWST | $4.594 亿（FY26） | FY26 +22%（基本有机） | −28.8% | 净现金 $4.72 亿 | FY27 首次指引 $5.50–5.60 亿（非上调 / 下调） | 无（亏损）· 18.71 | $126.08 · $86.0 亿 |
| TXG | $6.186 亿 | Q3 +1% | −10.6% | 净现金 $5.00 亿 | 小幅**上调**：$6.25–6.35 亿 | 无 / 154.4 · 市销率页面未返回 | $69.07 · $90.9 亿 |
| A | $75.5 亿（FY26） | FY26 报告 +8.7%，核心 +6.6%；Q4 核心 +8.3% | 26.2% | 净负债 $20.1 亿，0.89 倍 | FY27 首次指引 $80.0–81.5 亿，核心 +5–7% | 35.8 / 27.1 · 6.87 | $184.28 · $518.8 亿 |
| WAT | $56.1 亿 | Q3 原有业务有机 +9%（固定汇率 +10%）；总收入因并入 BD 业务翻倍 | 16.0% | 净负债 $49.2 亿，2.80 倍 | **上调**：收入 $64.79–64.97 亿（中值 +$4,300 万），调整后每股收益 $14.60–14.70 | 430.8（并购会计失真）/ 30.2 · 8.44 | $481.60 · $473.3 亿 |
| BRKR | $35.1 亿 | Q3 报告 +1.6%，有机 +0.7% | 9.2% | 净负债 $16.2 亿，2.94 倍 | **维持**：2026 有机 +1–2%；收入区间因汇率调整 | 无（亏损，含 $1.745 亿商誉减值）/ 25.0 · 2.54 | $58.47 · $89.3 亿 |
| Sartorius（SRT3） | €36.6 亿 | 九个月报告 +4.9%，固定汇率剔关税 +8.1% | 17.8% | 净负债 €36.8 亿，3.76 倍（公司口径 3.33 倍） | **维持并细化**：固定汇率 +5–9% 取中值附近 | 85.5 / 68.1 · 5.10 | €300.30 · €186.9 亿（口径可能有偏差，未核实） |
| Lonza | CHF 68.7 亿 | 2026 指引固定汇率 +11–12% | 23.5% | 净负债 CHF 36.8 亿，1.54 倍 | 上半年后**上调**，Q3 确认；资本市场日上调中期目标 | 无（过去 12 个月净亏）/ 34.1 · 7.20 | CHF 708.20 · CHF 494.6 亿 |
| VEEV | $36.0 亿 | FY27 Q3 +18%，订阅 +16% | 30.5% | 净现金 $75.8 亿 | **上调**：FY27 $37.14–37.17 亿（原 $36.82–36.87 亿） | 42.1 / 27.5 · 12.42 | $273.02 · $447.1 亿 |
| IQV | $173.1 亿 | Q3 +8.0%，固定汇率 +8.6% | 13.9% | 净负债 $138.9 亿，4.45 倍（公司口径 3.45 倍） | **上调**：$173.5–175.0 亿 | 32.9 / 19.8 · 2.59 | $271.82 · $448.0 亿 |
| ICLR | $82.3 亿 | Q3 −2.9% | 9.8% | 净负债 $27.0 亿，2.55 倍 | 收入**上调**至 $81–82 亿（主因代垫费用）；每股收益收窄 | 38.5 / 19.1 · 1.96 | $215.18 · $161.2 亿 |
| MEDP | $28.4 亿 | Q3 +8.5% | 21.4% | 净现金 $5.34 亿 | 每股收益**上调**；收入 $28.35–28.55 亿 | 35.7 / 33.5 · 6.34 | $643.33 · $180.0 亿 |
| CRL | $39.8 亿 | Q3 报告 −2.2%，有机 +4.7% | 14.3% | 净负债 $26.5 亿，2.91 倍（未必含 12 月可转债） | **上调**：有机 ≥ +1.5% | 420.4（一次性项目失真）/ 27.3 · 4.20 | $348.38 · $166.9 亿 |
| CERT | $4.258 亿 | Q3 +4%（软件 +11%，服务 −2%） | 5.8% | 净负债 $0.84 亿，0.83 倍 | **收窄到低位**：全年 +2–3% | 无 / 27.6 · 3.86 | $10.76 · $16.4 亿 |
| SDGR | $2.692 亿 | Q3 +19%（软件 +6%） | −49.6% | 净现金 $2.62 亿 | **上调** ACV 与药物发现收入（$7,500–8,500 万，原 $6,500–7,500 万） | 无 · 6.92 | $24.81 · $18.6 亿 |
| CDNS | $61.3 亿 | Q3 +22% | 29.9% | 净负债 $12.7 亿，0.57 倍 | **上调**（年内第三次）：$63.9–64.2 亿 | 55.2 / 29.5 · 12.43 | $277.71 · $762.0 亿 |
| NVDA | $3,618.1 亿 | Q3 FY27 +103% | 66.1% | 净现金 $380.2 亿 | Q4 指引 $1,300 亿 ±3%（高于 Q3） | 14.5 / 9.4 · 8.97 | $134.93 · $3.25 万亿 |
| GOOGL | $4,711.0 亿 | Q3 +24.7%（本文计算） | 33.3% | 净现金 $1,147.7 亿 | 不给收入指引 | 15.2 / 21.0 · 7.57 | $289.92 · $3.56 万亿 |
| DOCS | $6.616 亿 | FY27 Q2 +4% | 27.1% | 净现金 $7.04 亿 | 收入**上调**至 $6.78–6.83 亿；调整后 EBITDA 指引仍低于年初 | 42.0 / 20.9 · 8.15 | $30.23 · $53.9 亿 |
| ISRG（对照） | $115.8 亿 | Q3 +22%；da Vinci 手术量约 +14% | 31.7% | 净现金 $40.4 亿，无有息债 | 手术量区间**收窄**到 14–15%（原 13.5–15.5%） | 52.2 / 35.7 · 12.93 | $431.72 · $1,496.5 亿 |

数据站页面链接：[TMO](https://stockanalysis.com/stocks/tmo/statistics/)、[DHR](https://stockanalysis.com/stocks/dhr/statistics/)、[ILMN](https://stockanalysis.com/stocks/ilmn/statistics/)、[TWST](https://stockanalysis.com/stocks/twst/statistics/)、[TXG](https://stockanalysis.com/stocks/txg/statistics/)、[A](https://stockanalysis.com/stocks/a/statistics/)、[WAT](https://stockanalysis.com/stocks/wat/statistics/)、[BRKR](https://stockanalysis.com/stocks/brkr/statistics/)、[SRT3](https://stockanalysis.com/quote/etr/SRT3/statistics/)、[LONN](https://stockanalysis.com/quote/swx/LONN/statistics/)、[VEEV](https://stockanalysis.com/stocks/veev/statistics/)、[IQV](https://stockanalysis.com/stocks/iqv/statistics/)、[ICLR](https://stockanalysis.com/stocks/iclr/statistics/)、[MEDP](https://stockanalysis.com/stocks/medp/statistics/)、[CRL](https://stockanalysis.com/stocks/crl/statistics/)、[CERT](https://stockanalysis.com/stocks/cert/statistics/)、[SDGR](https://stockanalysis.com/stocks/sdgr/statistics/)、[CDNS](https://stockanalysis.com/stocks/cdns/statistics/)、[NVDA](https://stockanalysis.com/stocks/nvda/statistics/)、[GOOGL](https://stockanalysis.com/stocks/googl/statistics/)、[DOCS](https://stockanalysis.com/stocks/docs/statistics/)、[ISRG](https://stockanalysis.com/stocks/isrg/statistics/)

增速与指引的出处（除注明外均为 (摘)）：

- TMO — [finviz 转述 Q3](https://finviz.com/news/405542/thermo-fisher-scientific-reports-9-revenue-growth-as-third-quarter-earnings-beat-estimates)；Q4 有机增长指引 4%，低于 Q3。`[KNOWN, 二手, MED]`
- DHR — [Q3 8-K EX-99.1](https://www.sec.gov/Archives/edgar/data/0000313616/000031361626000201/dhr-20261021xex991.htm)。`[KNOWN, 一手经摘要, MED-HIGH]`
- ILMN — [Q3 8-K](https://www.sec.gov/Archives/edgar/data/0001110803/000111080326000202/q326earningsrelease.htm)；[securities.io](https://www.securities.io/illumina-raises-2026-guidance-as-q3-revenue-climbs-to-1-13-billion/)。`[KNOWN, MED-HIGH]`
- A — [FY26 Q4 8-K](https://www.sec.gov/Archives/edgar/data/0001090872/000109087226000082/exhibit991-q426pressrelease.htm)；FY26 每股收益含 $0.07 关税退款净收益（Q4）。`[KNOWN, 一手经摘要, MED-HIGH]`
- WAT — [Q3 8-K](https://www.sec.gov/Archives/edgar/data/0001000697/000119312526444400/d22941dex991.htm)；Q3 总收入 $17.67 亿，其中原有业务 $8.71 亿、并入业务 $8.96 亿；GAAP 每股收益 $0.82（上年 $2.50）。`[KNOWN, 一手经摘要, MED-HIGH]`
- BRKR — [Q3 8-K](https://www.sec.gov/Archives/edgar/data/0001109354/000119312526446176/brkr-ex99_1.htm)；非 GAAP 营业利润率 16.3%（上年 12.3%）；FY27 展望为低到中个位数有机增长（二手）。`[KNOWN, MED]`
- Sartorius — [九个月新闻稿](https://www.sartorius.com/en/company/newsroom/corporate-news/2026-nine-month-results-sartorius-group-1886514)；九个月收入约 €27.4 亿，underlying EBITDA 约 €8.28 亿，利润率 30.2%；净负债 / underlying EBITDA 3.33（年末 2025 为 3.55）出自中文转载稿。`[KNOWN, 一手 + 二手, MED]`
- Lonza — [资本市场日公告](https://live.deutsche-boerse.com/nachrichten/Lonza-Upgrades-Organic-Growth-Model-and-Mid-term-Financial-Ambitions-at-Capital-Markets-Day-Q3-2026-In-Line-with-Expectations-a0f26432-ccc4-47b0-b1db-94f9c178ea53)；CORE EBITDA 利润率指引 33–34%；汇率逆风约 2–3%。`[KNOWN, 一手经摘要, MED]`
- VEEV — [FY27 Q3 新闻稿](https://finviz.com/news/429939/veeva-announces-fiscal-2027-third-quarter-results)（已开）：GAAP 营业利润 $3.021 亿（利润率 31.7%），非 GAAP 45.7%；现金 $18.69 亿 + 短期投资 $58.58 亿；前九个月回购 $5.464 亿。原指引区间出自 [fourweekmba](https://fourweekmba.com/ai-veeva-revenue-rises-18-to-953m-q4-guide-holds-it-flat/)(摘)。Q4 收入指引 $9.50–9.53 亿，与 Q3 的 $9.534 亿持平。`[KNOWN, 一手, HIGH]`
- IQV — [Q3 新闻稿](https://finviz.com/news/408579/iqvia-reports-third-quarter-2026-results)（已开）：现金 $22.49 亿，债务 $160.67 亿，净负债 $138.18 亿，净杠杆 3.45 倍；调整后 EBITDA 指引 $40.25–40.55 亿。指引中值从 $173.8 亿到 $174.3 亿出自二手(摘)。`[KNOWN, 一手, HIGH]`
- ICLR — [Q3 新闻稿](https://www.iconplc.com/news-events/press-releases/icon-reports-third-quarter-2026-results)；调整后 EBITDA $3.369 亿（16.6%）；当季回购 $4 亿；2027 年管理层口头说「中个位数收入增长可能」，非正式指引。`[KNOWN, MED-HIGH]`
- MEDP — [Q3 8-K](https://www.sec.gov/Archives/edgar/data/0001668397/000166839726000034/medp-20261021exx991.htm)；2027 指引 2 月给。`[KNOWN, MED-HIGH]`
- CRL — 本地 `tickers/CRL.md`（已核一手）。
- CERT — [Q3 新闻稿](https://www.certara.com/pressrelease/certara-reports-third-quarter-2026-financial-results/)；本地 `ai_biology.md`。
- SDGR — [Q3 新闻稿转载](https://finviz.com/news/415915/schrodinger-reports-third-quarter-2026-financial-results)；本地笔记记 ACV 指引 $2.22–2.32 亿。
- CDNS — [Q3 8-K](https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000116/cdns10262026ex9901.htm)；积压 $82 亿；新增回购授权 $25 亿。`[KNOWN, MED-HIGH]`
- NVDA — [Q3 FY27 新闻稿](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)；Q4 毛利率指引 71–72%（Q3 为 74.8%）；指引不含中国数据中心算力收入。`[KNOWN, 一手经摘要, MED-HIGH]`
- GOOGL — [Q3 10-Q](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000084/goog-20260930.htm)；$1,275.77 亿 ÷ $1,023.46 亿 − 1 = +24.7% `[COMPUTED, HIGH]`；净利润含 $82 亿 SpaceX 投资未实现损失。数据站的自由现金流 $197.5 亿与利润率 50% 受投资损益和资本开支影响，不宜直接解读。
- DOCS — [FY27 Q2 新闻稿转载](https://finviz.com/news/417627/doximity-announces-fiscal-2027-second-quarter-financial-results)；调整后 EBITDA 指引 $3.17–3.25 亿，年初为 $3.23–3.35 亿。`[KNOWN, MED]`
- ISRG — [Q3 新闻稿转载](https://finviz.com/news/404822/intuitive-announces-third-quarter-earnings)；Bloomberg 称手术量增速为四年最弱，盘后跌约 7%；Reuters 称美国 +10%、海外 +20%。本地 `tickers/ISRG.md` 另记 $4.5 亿反垄断和解与两家对手进入美国。`[KNOWN, 二手, MED]`

### Inferences

- `[INFERRED, HIGH]` 「已盈利」这个筛选条件会直接排除 Twist（营业利润率 −28.8%）、10x（−10.6%）、Schrödinger（−49.6%）；Bruker 过去 12 个月 GAAP 净亏、Lonza 过去 12 个月净亏、Certara 净亏，三者经营层面为正但净利润为负，是否算「已盈利」取决于口径，报告作者需要明示。
- `[INFERRED, MED]` Waters 与 Charles River 的过去 12 个月市盈率（430 倍、420 倍）是并购会计与一次性亏损造成的，没有信息量；两者只能看预期市盈率或 EV/EBITDA，而预期口径数据站未说明。
- `[INFERRED, MED]` 多家公司 2026 年的增速和每股收益里有关税退款（Thermo 约 $6,000 万、Agilent $0.07 / 股、Illumina $7,900 万计入成本减项），同比读数偏高，2027 年基数会不利。Agilent 自己已在 FY27 指引里剔除说明。
- `[INFERRED, MED]` IQVIA 的杠杆在两个口径下差 1 倍（4.45 vs 3.45），差异来自 EBITDA 的调整项；它是这批公司里负债率最高的，且同季刚做过积压下调。ICON 除杠杆外还有 2026 年完成的收入确认调查与重述（见下一节）。
- `[INFERRED, MED]` NVIDIA 与 Alphabet 的倍数（过去市盈率 14.5、15.2）反映的是整个公司的状况，与医药业务无关；把它们放进本表只为对照，不能据此读出任何关于 AI 制药敞口的信息。

### Gaps

- 各公司「有机增速」的全年口径：表内多为最近一个季度，Twist / Agilent 为财年。全年有机数需各自年报，2026 年报尚未发布。
- 数据站营业利润率与公司非 GAAP 口径差异大（如 Bruker 9.2% vs 16.3%，Veeva 30.5% vs 45.7%）；本表未逐家对账。
- TXG 的市销率：数据站页面抓取未返回该字段；按市值 $90.9 亿 ÷ 收入 $6.186 亿约 14.7 倍 `[COMPUTED, MED]`。
- Sartorius 市值口径（优先股 vs 普通股合计）：本地报告已标注可能有偏差，本轮未核。
- CRL 的净负债是否已反映 12 月 $11.5 亿可转债与赎回 2028 年票据：数据站未说明，未核。
- Lonza 2026 上半年实际收入与利润数字：本轮未取一手。
- NVDA 12/22 当日 −4.6%、SDGR 当日 −7.15% 的原因：未查。

---

## 2026-02 之后的重要事件

### Takeaway

改变风险读数的事件集中在外包服务一侧：ICON 的收入确认调查与重述、IQVIA 的积压下调、Charles River 的资产剥离与 12 月发行可转债、Thermo Fisher $88.75 亿买下 Clario。工具与软件一侧是 Waters 并入 BD 业务、Veeva 改 AI 定价、Isomorphic 一年内融 $71 亿但尚无人体给药确认。AI 模型发布（2 月 Anthropic 代理、4 月 OpenAI GPT-Rosalind）两次触发外包股下跌。

### Cited Findings

以下除注明外均为 (摘)。

- **2026-02（Anthropic 代理发布）→ 03-31 Reuters**：临床外包股下跌，见上节。`[KNOWN, 二手, MED]` — [MarketScreener 转载](https://www.marketscreener.com/news/ai-led-selloff-in-contract-research-firms-may-be-misjudging-disruption-risk-ce7e51dedc88ff23)
- **2026-02-10 Medpace Q4'25**：股价当日 −14%；取消率升高；CEO 称 AI 表面上对服务公司净负面。`[KNOWN, 二手, MED]` — [Motley Fool](https://www.fool.com/earnings/call-transcripts/2026/02/10/medpace-medp-q4-2025-earnings-call-transcript/)
- **2026-02-12 ICON**：披露审计委员会调查会计做法，可能高估收入，撤回 2025 指引，股价大跌。**04-29**：调查结束，2023、2024 年收入被高估（每年低于此前公告的 2% 上限），2025 年有类似问题但影响更小；重述 2023、2024 及 2025 前九个月；将披露内控重大缺陷；公司称不影响客户、运营或现金流。当日盘前涨 14%。`[KNOWN, 一手新闻稿 + 二手, MED-HIGH]` — [ICON 02-12](https://www.businesswire.com/news/home/20260212455719/en/icon-plc-provides-update-on-timing-of-fourth-quarter-and-full-year-2025-earnings-results-and-investigation-into-accounting-practices/)；[ICON 04-29](https://www.businesswire.com/news/home/20260429630635/en/ICON-Provides-Update-on-Audit-Committee-Investigation-and-Timing-of-Fourth-Quarter-and-Full-Year-2025-Financial-Results/)；[Irish Times](https://www.irishtimes.com/business/2026/02/12/icon-shares-slump-after-it-reveals-it-may-have-overstated-revenues/)；[Bloomberg Tax](https://news.bloombergtax.com/financial-accounting/icon-up-as-audit-committee-completes-probe-reaffirms-no-impact)
- **2026-02-25 Charles River**：宣布出售 CDMO 业务（给 GI Partners）和欧洲发现资产（给 IQVIA，$1.45 亿现金 + 最多 $1,000 万）。本地档案记 5 月剥离完成并确认净亏损 $1.817 亿。`[KNOWN, 一手 + 二手, MED-HIGH]` — [Fierce](https://www.fiercepharma.com/cro/charles-river-sells-manufacturing-and-discovery-businesses-fulfill-promised-strategic-pivot)；本地 `tickers/CRL.md`
- **2026-03 FDA**：新方法学通用考虑指南草案。`[KNOWN, MED-HIGH]` — [RAPS](https://www.raps.org/news-and-articles/news-articles/2026/3/fda-drafts-guidance-on-animal-testing-alternatives)
- **2026-03-16 IQVIA**：发布 IQVIA.ai 平台，称部署 150 多个代理。`[KNOWN, 一手, MED]` — [BusinessWire](https://www.businesswire.com/news/home/20260316372554/en/)
- **2026-03-24 Thermo Fisher**：完成收购 Clario，$88.75 亿现金，另有 2027-01 支付 $1.25 亿和最多 $4 亿与 2026–27 业绩挂钩的或有对价；并入实验室产品与生物制药服务分部；公司预期第五年协同带来约 $1.75 亿调整后营业利润。`[KNOWN, 一手 8-K / 新闻稿, HIGH]` — [BusinessWire](https://www.businesswire.com/news/home/20260324226576/en/Thermo-Fisher-Scientific-Completes-Acquisition-of-Clario-Holdings-Inc)；[8-K](https://www.sec.gov/Archives/edgar/data/97745/000009774526000066/a03242026_thermofisherscie.htm)
- **2026-04-16 OpenAI**：发布 GPT-Rosalind；一篇分析称临床前外包股随后下跌。`[KNOWN, 一手发布 + 三手归因, MED / LOW]` — [Axios](https://axios.com/2026/04/16/openai-models-life-sciences-drugs)；[TradingKey](https://www.tradingkey.com/analysis/stocks/us-stocks/261793997-openai-gpt-rosalind-cro-tradingkey)
- **2026-05 与 2026-11-17 Isomorphic Labs**：B 轮 $21 亿、C 轮 $50 亿。`[KNOWN, MED]` — [Isomorphic](https://www.isomorphiclabs.com/press/isomorphic-labs-funding)；[City AM](https://www.cityam.com/?p=2479401)
  - 两轮合计 $71 亿。`[COMPUTED, MED]`
- **2026-09 FDA**：直接最终规则，修改药物研发法规用语以容纳新方法。`[KNOWN, 一手经本地报告, HIGH]` — 本地 `reports/生物药绕不开的供应商.md`
- **2026-10-06 Simulations Plus 退市**（同行样本减少）。`[KNOWN, 一手, HIGH]` — 本地 `ai_biology.md`
- **2026-10-14 Lonza**：资本市场日上调有机增长模型与中期目标，称转型为纯 CDMO 已完成。`[KNOWN, 一手, MED]` — [公告](https://live.deutsche-boerse.com/nachrichten/Lonza-Upgrades-Organic-Growth-Model-and-Mid-term-Financial-Ambitions-at-Capital-Markets-Day-Q3-2026-In-Line-with-Expectations-a0f26432-ccc4-47b0-b1db-94f9c178ea53)
- **2026-10-22 前后 Veeva**：Vault AI 改为订阅费 10% 的固定定价。`[KNOWN, 二手, MED]` — [Contract Pharma](https://www.contractpharma.com/?p=94710)
- **2026-10-27 IQVIA Q3**：积压下调约 $21 亿；上调指引。`[KNOWN, 一手，已开, HIGH]` — [新闻稿](https://finviz.com/news/408579/iqvia-reports-third-quarter-2026-results)
- **2026-11-03 Waters Q3**：并入原 BD 生物科学与诊断业务后的季度，整合称快于计划，2026 年收入协同 $5,000 万。`[KNOWN, 一手经摘要, MED-HIGH]` — [8-K](https://www.sec.gov/Archives/edgar/data/0001000697/000119312526444400/d22941dex991.htm)
- **2026-11-04 Bruker Q3**：商誉减值 $1.745 亿。`[KNOWN, MED-HIGH]` — [8-K](https://www.sec.gov/Archives/edgar/data/0001109354/000119312526446176/brkr-ex99_1.htm)
- **2026-11 Schrödinger**：宣布以 €2,200 万收购 ENPICOM；交割未核。`[KNOWN, 二手, LOW-MED]` — 本地 `ai_biology.md`
- **2026-11-17 NVIDIA Q3 FY27**：收入 $1,158 亿。同一来源称 Colette Kress 任临时 CEO、董事会不打算恢复黄仁勋 CEO 职务——**单一二手来源，本轮未核一手**。`[KNOWN, 一手财务 / 二手人事, MED-HIGH / LOW]` — [新闻稿](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)；[Guru3D](https://www.guru3d.com/story/nvidia-q3-fy2027-usd-1158-billion-revenue-data-center-usd-1076-billion-usd-130-billion-q4/)
- **2026-11-20 Danaher–Microsoft** 仪器代理平台。见第一节。
- **2026-11-23 Agilent FY26 Q4** 与 FY27 指引。见风险读数。
- **2026-12-03 Veeva FY27 Q3**。见第一节。
- **2026-12-08 / 12-10 Charles River**：定价并发行 0.50% 2032 年到期可转债 $10 亿，加超额配售共 $11.5 亿；初始转股价约 $455.81；$7,320 万买上限期权；所得用于赎回 2028 年到期 4.25% 票据、偿还部分循环贷款。同期宣布通过 Frontage 私有化收购其生物分析与药代业务（约占 Frontage 2025 年收入 $2.567 亿的 40%）。担保性质（有担保 / 无担保）两个来源说法不一。`[KNOWN, 律所与公司公告, MED]` — [Davis Polk](https://www.davispolk.com/experience/charles-river-laboratories-1-15-billion-convertible-notes-offering)；[发行公告转载](https://finviz.com/news/430546/charles-river-laboratories-announces-proposed-convertible-senior-notes-offering)；[RTT](https://www.rttnews.com/3721830/charles-river-crl-prices-offering-worth-1-bln-at-455-per-share.aspx)
  - Frontage 被收购业务的收入约 $1.03 亿（$2.567 亿 × 40%）。`[COMPUTED, MED]`
  - 转股价 $455.81 比 12/22 收盘 $348.38 高 30.8%。`[COMPUTED, MED]`
- **2026-12-01 IQVIA 投资者日**：新闻稿确认日期；内容未查到。`[KNOWN, 一手，已开, HIGH]`（仅日期）

### Inferences

- `[INFERRED, MED]` 2026 年外包服务一侧出现了三起「数字本身需要打折」的事件（ICON 重述、IQVIA 积压下调、Medpace 取消率），都与 AI 无关，但都发生在市场用订单数据反驳「AI 威胁论」的同一年。读这些公司的订单时，账面质量是独立于 AI 的风险项。
- `[INFERRED, MED]` Thermo Fisher（Clario）、IQVIA（CRL 发现资产）、Waters（BD 业务）、CRL（Frontage、猴场）的增长里并购成分高；按本仓库的有机增长筛子，这几家的报告增速不能直接当作需求读数。表中已尽量给出有机 / 核心口径。
- `[INFERRED, LOW-MED]` Isomorphic 一年融 $71 亿，是「下游客户靠融资而非药品收入付账」的最大单一样本。它买工具和算力的钱是真的，但来源是股权融资；这与 Twist 自己提示的 AI 客户资金来源是同一类风险。

### Gaps

- ICON 重述后的最终数字、2025 年报是否已提交、内控缺陷整改进度：04-29 之后未查到。
- IQVIA 投资者日内容；IQVIA–CRL 资产交易的交割确认。
- CRL 收购 Frontage 业务的对价与交割时间：本地笔记记「约 $4.70 亿」来自二手新闻列表，本轮未能核实。
- NVIDIA CEO 变动：只有单一二手来源，未核公司公告；本仓库 `notes/cases/` 有相关案例，报告作者应以其为准。
- 2026-12-19 之后各公司是否有新公告：未系统检索。
- Reuters 03-31 原文的跌幅数字与分析师原话：两个转载页正文均未加载，未取到。

---

## 来源与阅读边界

- 已开原页：22 个 stockanalysis statistics 页；Veeva FY27 Q3 新闻稿（finviz 转载）；IQVIA Q3'26 新闻稿（finviz 转载）。本机文件：`research_notes/量子安全与AI医药股票/ai_biology.md`、`tickers/TWST.md`、`tickers/CRL.md`、`tickers/ISRG.md`（关键事实段）、`reports/生物药绕不开的供应商.md`（动物试验与估值段）。`tickers/WST.md` 只看了目录，West 不在本轮覆盖名单内。
- 其余网页事实均为搜索摘要，已标 (摘)。打开失败：HPCwire（403）、MarketScreener 与 Stockopedia 的 Reuters 转载（正文为空）。
- 未使用仓库 `scripts/` 下任何脚本；未直接下载 SEC 文件；未执行 git。
- 引用本文价格与倍数时必须写「2026-12-22 收盘，stockanalysis，单一二手」。

`[RULES I BROKE]`：研究指引建议约 10 次、不超过 15 次工具调用，本轮因覆盖 22 家公司用了约 90 次（多为并行）。大量条目停在 (摘) 而非一手原文，置信度已相应压到 MED 或以下。
