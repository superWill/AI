# 大型药企里 AI 实际起了多大作用（截至 2026-12-23）

> 调研日 2026-12-23。只陈列事实，不给买卖建议、目标价或「值得买」的判断。
> 标注：`[KNOWN]` 有来源；`[COMPUTED]` 用已引数字算出；`[INFERRED]` 推断；`[GUESS]` 无依据。置信度 HIGH / MED / LOW。
> 「(摘)」= 只看到搜索摘要，没打开原文。「凭记忆未核」= 来自训练记忆，本次没查。「未查到」= 查了没有。
> 来源手数：公司新闻稿 / 监管文件 = 一手；BioSpace、finviz、investingnews 全文转载新闻稿 = 一手经转载；Reuters 等记者报道 = 二手；聚合站（stockanalysis）和转述研报 = 二手或三手，逐条注明。
> 与本机已有笔记的分工：AI 原生小公司（RXRX、GENB、Insilico、Iambic 等）见 `research_notes/量子安全与AI医药股票/ai_pharma.md`，这里不重复。LLY 经营数字取自 `tickers/LLY.md`（2026-12-15 版）；`tickers/NVO.md` 停在 2026-07-17，本笔记的 NVO 数字是新查的。

---

## 1. 每家公开披露的 AI 投入与合作；哪些分子进了临床、到几期

### Takeaway
15 家都有可核对的 AI 动作，但披露出**明确现金金额**的很少：礼来给 Insilico 首付 $1.15 亿、阿斯利康给 insitro 首付 $4,000 万和给石药首付 $1.10 亿、GSK 给 Noetik $5,000 万（首付加近期里程碑）、默沙东对 Google Cloud「最多 $10 亿」、礼来与 NVIDIA「五年最多 $10 亿」。**没有一家大药企披露过一个由 AI 发现、已进入 3 期的自有分子**；能点名的只有「AI 帮某个已有分子省了时间」（赛诺菲 lunsekimig）和「没有 AI 就不会做」的早期候选物（BMS 镰状细胞病候选物，阶段未披露）。

### Cited Findings

**行业底数**

- 截至 2026-03，全行业 129 个 AI 参与的候选药物、分属 69 家公司，8 个月前是约 117 个，多数在早期；统计者芝加哥大学 Waqas Haque 原话：「I don't know if those drugs are going to be more successful than non-AI drugs, and I don't think they're going to be approved any quicker.」— [Reuters 2026-11-20，经 Investing.com 转载，全文已读](https://www.investing.com/news/stock-market-news/big-pharma-with-eye-on-anthropic-says-ai-is-shrinking-drug-discovery-timelines-5041287) `[KNOWN，二手，HIGH]`
- 2026 ASCO 摘要统计：117 个 AI 参与资产、63 家公司进入人体干预试验，只有 8 个做完 2 期。(摘) — [IntuitionLabs 汇总 PDF](https://intuitionlabs.ai/pdfs/ai-discovered-drugs-clinical-trials-2026.pdf) `[KNOWN，三手，LOW-MED]`
- 截至 2026-12 没有 AI 发现的药获美国批准；走得最前的计算来源分子是武田 zasocitinib（物理模拟平台，不是生成式模型），PDUFA 在 2027 Q1。— [本机笔记 ai_pharma.md](/Users/songzijian/Coding/AI/investment-research/research_notes/量子安全与AI医药股票/ai_pharma.md) `[KNOWN，本机笔记引一手，HIGH]`

**逐家（2026 年事项为主；2025 年及更早的合作凡未重查的都标「凭记忆未核」）**

| 公司 | 自建算力 / 模型 | 2026 年对外 AI 合作（金额） | 已披露进入临床的 AI 来源分子 |
|---|---|---|---|
| **LLY** | LillyPod 超算，1,016 块 NVIDIA GPU，2026-02 投入运行；TuneLab 对外开放模型 | NVIDIA 联合实验室，五年共同投入最多 $10 亿（2026-01-12）；Insilico 首付 $1.15 亿、总额约 $27.5 亿（2026-03-29）；Chai Discovery（2026-01，金额未披露）；Biolojic（2026-12-01，里程碑 >$10 亿，首付未披露）；Edison Scientific（2026-12-17，未披露） | 未查到公司点名的分子 |
| **NVO** | Waltham 实验室投资 $2.50 亿（机器人 + 机器学习，二手） | OpenAI（2026-04-14，全企业，未披露）；AWS（2026-08）；Anthropic（2026-09-16，未披露） | 未查到 |
| **AZN** | 自研 REINVENT 生成化学框架 | insitro 首付 $4,000 万 + 里程碑约 $14.6 亿（2026-10）；石药集团 AI 平台口服候选物，首付 $1.10 亿 + 开发里程碑最多 $16.2 亿 + 销售里程碑最多 $36 亿；收购 Modella AI（2026-01，未披露） | 石药合作明确是临床前；insitro 在靶点阶段。进入临床的：未查到 |
| **NVS** | Data42 数据平台 | Chai Discovery 抗体发现（2026-07，未披露）；公司幻灯片列出的外部合作方：Isomorphic、Generate、Schrödinger、Relation、Chai、Anthropic、Palantir、AWS、Microsoft 等 | 未查到 |
| **Roche** | NVIDIA AI factory：新增 2,176 块 Blackwell GPU（美国与欧洲本地），云加本地合计 >3,500 块（2026-03-16） | Chai（2026-11-05，未披露，二手）；Genentech–Earendil（2026-09，>$15 亿，二手）；Genentech–Hanmi HM17321 首付 $1.90 亿（二手库标为 AI 设计，原文未读） | Recursion 合作：Genentech 已行使第一个已验证靶点选择权（靶点，不是临床分子） |
| **SNY** | 未查到算力数字 | Earendil Labs（2026-01，标题最多 $25.6 亿，首付未查到）；Owkin 五年 K Pro 许可（金额未查到）；Recursion 合作 2026 年触发 $1,000 万选择权里程碑 | lunsekimig：不是 AI 发现；公司称 AI 帮它跳过一个剂量选择试验、省下至少一年 |
| **MRK** | 与 NVIDIA 合作的开源小分子模型 KERMT | Google Cloud，多年、最多 $10 亿（2026-04-22），覆盖研发、注册、生产、商业 | 未查到 |
| **PFE** | 两年内部署 >1,200 块 GPU（2025 Q4 电话会口径） | Boltz 独家模型（2026-01-08，未披露，二手） | 未查到 |
| **ABBV** | 未查到 | Iambic 小分子发现（2026-09；Iambic 披露 10 月收到首付 $4,700 万）；Valkai（临床开发 AI，未披露） | 未查到 |
| **AMGN** | NVIDIA DGX SuperPOD（冰岛 deCODE）；生成式生物学平台 | OpenAI GPT-Rosalind 首批用户（2026-04）；2026 年新签发现类合作：未查到 | 未查到 |
| **JNJ** | 未查到 | Isomorphic Labs 多靶点、跨模态合作（2026-01-20，未披露） | 未查到 |
| **GSK** | 未查到 | Noetik 虚拟细胞模型非独家许可，$5,000 万首付加近期里程碑（2026-01-08）；Relation Therapeutics 最多 $1.10 亿（2026-07） | 未查到 |
| **BMY** | 未查到 | Anthropic 全企业协议（2026-05，未披露） | 一个镰状细胞病候选物，公司称没有 AI 系统就不会开发；阶段未披露 |
| **REGN** | Regeneron Genetics Center（人类遗传数据，非生成式 AI） | TriNetX：获 3 亿人去标识化病历访问权，Regeneron 最多投资 $2 亿（2026-04） | 未查到 |
| **VRTX** | 未查到 | 未查到 2026 年 AI 合作 | 未查到 |

逐条来源与标签：

- **LLY**：NVIDIA 实验室、LillyPod、Chai、Insilico、Biolojic、Edison 均见 [本机笔记 ai_pharma.md 第 4 节](/Users/songzijian/Coding/AI/investment-research/research_notes/量子安全与AI医药股票/ai_pharma.md)（引 [NVIDIA 新闻稿](https://nvidianews.nvidia.com/news/nvidia-and-lilly-announce-co-innovation-lab-to-reinvent-drug-discovery-in-the-age-of-ai)、[NVIDIA 博客](https://blogs.nvidia.com/blog/2026/02/26/lilly-ai-factory-live/)、[Reuters](https://www.reuters.com/business/healthcare-pharmaceuticals/eli-lilly-extends-partnership-with-insilico-medicine-ai-powered-drug-discovery-2026-03-30/)）`[KNOWN，一手 / 二手，HIGH]`。本次另由二手追踪表复核了 NVIDIA $10 亿与 Insilico $1.15 亿 / $27.5 亿两组数字 — [IntuitionLabs 追踪表，已读](https://intuitionlabs.ai/articles/big-pharma-hyperscaler-ai-deals-tracker-2026) `[KNOWN，三手，MED]`
- **LLY TuneLab**：成员公司超过 150 家；合作方贡献的数据把训练集扩大 30%，约 70 万个数据点；模型从预测 16 个终点扩到 100 多个；礼来原始数据覆盖几十万个分子、生成成本超过 $10 亿。— [Drug Discovery Trends 2026-11-23，已读](https://www.drugdiscoverytrends.com/lillys-tunelab-passes-150-members-as-partners-expand-its-training-set-by-30/) `[KNOWN，二手，MED-HIGH]`
- **LLY**：「2025 年以来签了 16 笔 AI 交易」。(摘) — [Pharmaceutical Technology](https://www.pharmaceutical-technology.com/newsletters/novo-nordisk-openai-drug-development-partnership) `[KNOWN，二手，LOW-MED]`
- **LLY–Isomorphic（2024-01，首付 $4,500 万、里程碑最多 $17 亿）**：凭记忆未核。2026 年进展与已付里程碑：未查到。`[KNOWN，凭记忆未核，MED]`
- **NVO**：OpenAI 2026-04-14 宣布，年底前完成全面整合（摘）— [njbiz](https://njbiz.com/novo-nordisk-openai-ai-drug-development/)；Anthropic 2026-09-16 宣布，金额未披露（摘）— [Pharm Exec](https://pharmexec.com/view/novo-drug-discovery-collaboration-anthropic)；诺和「不向前沿模型实验室提供专有数据用于训练」，在研发中使用 Anthropic 模型和 Claude Science — [Reuters 2026-11-20](https://www.investing.com/news/stock-market-news/big-pharma-with-eye-on-anthropic-says-ai-is-shrinking-drug-discovery-timelines-5041287) `[KNOWN，二手，MED-HIGH]`。Waltham $2.50 亿见本机笔记引 RxCode `[KNOWN，二手，MED]`
- **AZN**：insitro 与石药数字。(摘) — [AstraZeneca 新闻稿](https://www.astrazeneca.com/content/astraz/media-centre/press-releases/2026/astrazeneca-announces-new-strategic-collaboration-with-insitro-for-difficult-to-treat-cardiometabolic-diseases.html)；[Fierce Biotech](https://www.fiercebiotech.com/biotech/astrazeneca-inks-15b-insitro-deal-ai-enabled-target-discovery)；[Law360](https://law360.com/articles/2353125)；Modella — [Yahoo 转载](https://www.yahoo.com/news/articles/astrazeneca-acquire-modella-ai-speed-171033899.html) `[KNOWN，摘，MED]`。石药交易的签署日期各来源不一致，未核。
- **NVS**：外部合作方名单取自公司 2026-11-19「AI R&D Panel」幻灯片（单页，已读原 PDF）；该页**没有任何数字**。— [Novartis Meet Management 2026 AI panel PDF](https://www.novartis.com/sites/novartis_com/files/meet-novartis-management-2026-AI-panel.pdf) `[KNOWN，一手，HIGH]`。Chai（摘）— [The Pharma Letter](https://www.thepharmaletter.com/biotech-news/chai-discovery-expands-ai-antibody-work-with-novartis) `[KNOWN，摘，MED]`。Novartis CEO 加入 Anthropic 董事会（摘）— [BioSpace](https://www.biospace.com/business/novartis-ceo-joins-anthropic-board-embedding-ai-in-the-heart-of-biopharma) `[KNOWN，摘，MED]`。Novartis–Isomorphic 2024-01 首付 $3,750 万：凭记忆未核。
- **Roche**：GPU 数字与「已公布的药企最大 GPU 规模」的自述 — [Roche 新闻稿 2026-03-16，已读](https://www.roche.com/media/releases/med-cor-2026-03-16) `[KNOWN，一手，HIGH]`；该新闻稿没有给金额、周期或分子数量。Chai、Earendil、Hanmi 见本机笔记（二手）`[KNOWN，二手，MED]`
- **SNY**：Earendil $25.6 亿（摘）— [BioWorld](https://www.bioworld.com/articles/727792-ai-drug-discovery-brings-2b-sanofi-deal-to-1-year-old-earendil)；Owkin（摘）— [MarketScreener](https://www.marketscreener.com/news/owkin-and-sanofi-enter-multi-year-collaboration-to-co-develop-next-generation-biopharma-agents-backe-ce7f5dddde8df325)；lunsekimig 与「不向前沿实验室提供专有数据」— [Reuters 2026-11-20](https://www.investing.com/news/stock-market-news/big-pharma-with-eye-on-anthropic-says-ai-is-shrinking-drug-discovery-timelines-5041287) `[KNOWN，二手，MED-HIGH]`。Sanofi–Formation Bio–OpenAI 是 2024-05 的合作，不是 2026 年新签（摘）— [HealthManagement](https://healthmanagement.org/c/healthmanagement/PressRelease/sanofi-formation-bio-and-openai-announce-first-in-class-ai-collaboration) `[KNOWN，摘，MED]`
- **MRK**：Google Cloud 最多 $10 亿，在 Google Cloud Next 宣布，未设固定年限。(摘) — [TechTarget](https://www.techtarget.com/pharmalifesciences/news/366642021/Merck-inks-1-billion-AI-drug-development-deal-with-Google-Cloud)；[BNN Bloomberg 转 Reuters](https://www.bnnbloomberg.ca/business/company-news/2026/04/22/merck-to-partner-with-google-cloud-on-ai-initiatives/) `[KNOWN，摘，MED]`。不要和德国 Merck KGaA（与 Valo 的交易）混淆。
- **PFE**：2026-12-15 电话会称 2026 年在规模化 AI 上「有实质进展」，目标是本十年末成为「AI-native」组织；>1,200 块 GPU。(摘) — [Pfizer 12-15 电话会逐字稿 PDF](https://s206.q4cdn.com/795948973/files/doc_events/2026/Dec/15/PFE-Transcript-2026-12-15.pdf) `[KNOWN，摘，MED]`。同日 2027 指引新闻稿里 AI 只出现在前瞻性风险语句中 — [finviz 转载新闻稿，已读](https://finviz.com/news/433512/pfizer-reaffirms-full-year-2026-guidance-and-provides-full-year-2027-guidance) `[KNOWN，一手经转载，HIGH]`
- **ABBV**：Q3 新闻稿点名 Valkai 与 Iambic 两项合作，并把「使用人工智能的相关风险」列入前瞻性风险。— [AbbVie Q3 新闻稿，BioSpace 转载，已读](https://biospace.com/press-releases/abbvie-reports-third-quarter-2026-financial-results) `[KNOWN，一手经转载，HIGH]`。Iambic 收到首付 $4,700 万见本机笔记引 Iambic Q3 新闻稿 `[KNOWN，HIGH]`
- **AMGN**：GPT-Rosalind 首批用户含 Amgen、Moderna。(摘) — [Bloomberg Law](https://news.bloomberglaw.com/private-equity/openai-takes-on-google-with-new-ai-model-aimed-at-drug-discovery) `[KNOWN，摘，MED]`。Amgen–Generate（2022，首付 $5,000 万）：凭记忆未核。Q3 新闻稿正文没有提 AI — [Amgen Q3 新闻稿，已读](https://www.amgen.com/newsroom/press-releases/2026/11/amgen-reports-third-quarter-2026-financial-results) `[KNOWN，一手，HIGH]`
- **JNJ**：Isomorphic 负责计算预测与设计，J&J 负责实验和后续开发；对手方法律实体为 Janssen Biotech。(摘) — [Isomorphic 公告](https://www.isomorphiclabs.com/articles/isomorphic-labs-enters-into-a-research-collaboration-with-johnson-johnson)；[pharmaphorum](https://pharmaphorum.com/news/jj-bets-isomorphic-ai-powered-drug-hunt) `[KNOWN，摘，MED]`
- **GSK**：Noetik（摘）— [Business Wire](https://www.businesswire.com/news/home/20260108468293/en/GSK-Licenses-Noetiks-AI-Foundation-Models-in-Anchor-Partners_to-Transform-Cancer-Therapeutic-Research-and-Development)；Relation 最多 $1.10 亿（摘，另一处标题写 $1.00 亿，未核）— [Bloomberg Law](https://news.bloomberglaw.com/health-law-and-business/gsk-strikes-ai-deal-with-uk-biotech-to-boost-early-pipeline) `[KNOWN，摘，MED]`。GSK 首席科学官 Tony Wood 称把 Anthropic 视为「another competitor」— [Reuters 2026-11-20](https://www.investing.com/news/stock-market-news/big-pharma-with-eye-on-anthropic-says-ai-is-shrinking-drug-discovery-timelines-5041287) `[KNOWN，二手，HIGH]`
- **BMY**：Anthropic 协议（摘）— [Fierce Pharma](https://fiercepharma.com/pharma/bristol-myers-taps-anthropic-claude-enterprise-wide-ai-adoption-speed-drug-rd-global)；镰状细胞病候选物与首席研究官 Robert Plenge 的说法 — [Reuters 2026-11-20](https://www.investing.com/news/stock-market-news/big-pharma-with-eye-on-anthropic-says-ai-is-shrinking-drug-discovery-timelines-5041287) `[KNOWN，二手，MED-HIGH]`
- **REGN**：TriNetX（摘）— [Regeneron 新闻稿](https://investor.regeneron.com/news-releases/news-release-details/regeneron-collaborates-trinetx-access-de-identified-electronic)。Q3 新闻稿没有提 AI — [BioSpace 转载，已读](https://biospace.com/press-releases/regeneron-reports-third-quarter-2026-financial-and-operating-results) `[KNOWN，一手经转载，HIGH]`
- **VRTX**：Q3 新闻稿没有提 AI — [BioSpace 转载，已读](https://biospace.com/press-releases/vertex-reports-third-quarter-2026-financial-results) `[KNOWN，一手经转载，HIGH]`
- **名单外更相关的一家：武田（TAK）**。zasocitinib NDA 优先审评、PDUFA 2027 Q1；2026 年与 Iambic 合作（里程碑可超 $17 亿，已付里程碑 $100 万 + $400 万）。— 本机笔记 ai_pharma.md 引武田与 Iambic 新闻稿 `[KNOWN，一手，HIGH]`
- **Isomorphic Labs 首次人体试验**：2026-01 把目标推到 2026 年底；本次检索只返回 2025 年的旧报道，是否已启动：未查到。— [本机笔记引 Reuters 2026-01-20](https://www.reuters.com/business/healthcare-pharmaceuticals/google-backed-ai-drug-discovery-startup-isomorphic-labs-delays-clinical-trial-2026-01-20/) `[KNOWN，二手，MED]`

### Inferences
- `[INFERRED，HIGH]` 大药企的 AI 支出分三种，量级差一个数量级：通用模型与云（默沙东–Google、诺和–OpenAI、BMS–Anthropic，覆盖全公司）、自建算力（礼来、罗氏）、买发现阶段资产（礼来–Insilico、阿斯利康–石药）。只有第三种直接对应「分子」。
- `[COMPUTED]` 能核对到的 2026 年 AI 类**现金首付**合计很小：礼来–Insilico $1.15 亿 + 阿斯利康–石药 $1.10 亿 + 阿斯利康–insitro $0.40 亿 + GSK–Noetik $0.50 亿 + 艾伯维–Iambic $0.47 亿 ≈ $3.6 亿，对比这四家买方 2026 年收入指引或 TTM 合计约 $2,640 亿（LLY $915 亿中值、AZN $624 亿、GSK $445 亿、ABBV $660 亿）。约 0.14%，量级是千分之一。
- `[INFERRED，MED]` 赛诺菲和诺和都明确说不把专有数据交给前沿模型公司训练；礼来反过来用 TuneLab 向小公司换数据。数据归属是这些合作里最一致的边界。
- `[INFERRED，MED]` Vertex 和 Regeneron 在本次检索里几乎没有「AI」披露；Regeneron 的差异化表述是人类遗传学。没查到不等于没做。

### Gaps
- 各家进入临床的 AI 来源分子清单：没有一家公司给出，也没有公开统计。
- 礼来、诺华与 Isomorphic 合作的 2026 年里程碑付款：未查到。
- 赛诺菲–Earendil、赛诺菲–Owkin、诺和–OpenAI / Anthropic、BMS–Anthropic、J&J–Isomorphic、辉瑞–Boltz 的金额：未披露或未查到。
- 阿斯利康–石药交易日期：来源冲突，未核。
- Fierce Biotech「Big Pharmas showcase 'measurable impact' of AI」原文：返回 403，没读到。
- Roche Pharma Day 2026 幻灯片（2026-09-28）：文件超过抓取上限，只有搜索摘要。
- 2025 年及更早的合作（Sanofi–Exscientia、Amgen–Generate、AZ–Absci、Genentech–Recursion 首付等）：凭记忆，本次没重核，未写入表格数字。

---

## 2. AI 在报表上能看到什么：研发周期、成功率、研发费用率

### Takeaway
公司自己量化的只有**早期发现阶段的时间**和**文书工作的时间**，来源是高管对记者或在投资者活动上的口头说法，不在财报或监管文件里。**没有一家公司披露临床成功率因 AI 提高**；诺华管理层自己说 AI 尚未被证明能提高人体试验成功率。研发费用率在能算出的 7 家里，6 家同比上升或持平。

### Cited Findings

**公司自己的量化（原话或转述）与出处**

| 公司 | 量化内容 | 出处与几手 | 标签 |
|---|---|---|---|
| NVS | 项目启动到候选药物的平均时间从 3 年降到「about 18 months to two years」（研究负责人 Fiona Marshall）；AI 帮助确定了肾病领域优先推进的 5 个靶点 | Reuters 2026-11-20（二手，已读） | `[KNOWN，HIGH]` |
| NVS | 2026-11-19 投资者日：早期发现从 3–4 年降到 2.5 年以内；90% 的临床数据报告由 AI 起草；审阅时间减 25%；入组预测准确度提高 50%。管理层同场表示很多 AI 设计的分子仍过不了基础细胞实验，AI 尚未被证明能提高人体试验成功率 | Longbridge 转华尔街见闻转 JPMorgan 研报（三手，已读转述页）| `[KNOWN，三手，LOW-MED]` |
| NVS | CEO 在 CNBC 称 5–10 年内开发周期可从 12 年降到 8 年、人体试验成功率从 8% 升到 12%。**这是预测，不是已实现** | 同上（三手） | `[KNOWN，三手，LOW-MED]` |
| NVO | 新分子的设计–制造–测试循环从约 8 轮降到 3 轮，每轮从 8 周降到 4 周 | Reuters 2026-11-20 | `[KNOWN，二手，HIGH]` |
| SNY | lunsekimig 靠 AI 省下至少一年（跳过一个剂量选择试验）；预计两年内把早期发现时间缩短 20–25%、五年内或许一半，覆盖 100 多个项目（Matt Truppo）。后半句是预期 | Reuters 2026-11-20 | `[KNOWN，二手，HIGH]` |
| AZN | 「There is no part of the discovery through development pipeline where we are not using AI.」（Sharon Barr）；目标是把选靶点和设计分子的时间减半；REINVENT 已把确定分子结构的时间减半 | 引语：Reuters 2026-11-20（已读）；「减半」：(摘) | 引语 `[KNOWN，HIGH]`；减半 `[KNOWN，摘，LOW-MED]` |
| BMY | CEO 预期 AI 带来周期时间比几年前缩短 30%。预期，非已实现 | (摘)，Reuters / Fierce | `[KNOWN，摘，LOW-MED]` |
| Roche | 研发周期到 2026 年底比 2023 年底缩短约 19 个月，较上年活动再快约 8 个月；自动化与 AI 被列为驱动因素之一 | (摘)，Roche Pharma Day 2026 幻灯片 | `[KNOWN，摘，MED]` |
| Roche | Genentech 近 90% 符合条件的小分子项目在用 AI | (摘)，R&D World 转述 NVIDIA 吹风会（二手） | `[KNOWN，摘，LOW-MED]` |
| MRK | 临床研究报告初稿从 2–3 周降到 3–4 天，平均工时从 180 小时降到 80 小时，错误减半（2025-06 公司口径）；首席数字官称 Google 技术把多国报销申报材料的编制时间和成本减半 | (摘)，Reuters 系报道与 R&D World | `[KNOWN，摘，MED]` |
| AMGN | 生成式生物学平台使蛋白工程速度提高到 3 倍、发现时间减半（2025-12 公司文章） | (摘)，Amgen 官网文章 | `[KNOWN，摘，MED]` |
| LLY | 未量化。TuneLab 负责人 Aliza Apple 对前沿模型公司的评价：「It would be great for them to cure one, and then let's talk about the rest.」LillyPod 负责高管称它会加快开发，但是「piecemeal」式的 | Reuters 2026-11-20（已读）；Fierce Biotech (摘) | `[KNOWN，HIGH / 摘 MED]` |
| PFE、ABBV、JNJ、GSK、REGN、VRTX | 未量化 | 各家 Q3 新闻稿均未给 AI 数字（已读的：PFE、ABBV、AMGN、JNJ、REGN、VRTX）| `[KNOWN，HIGH]` |

来源链接：[Reuters 2026-11-20](https://www.investing.com/news/stock-market-news/big-pharma-with-eye-on-anthropic-says-ai-is-shrinking-drug-discovery-timelines-5041287)；[Longbridge 转述](https://longbridge.com/en/news/306777315)；[Roche Pharma Day PDF（未能打开）](https://assets.roche.com/f/176343/x/51deda2587/20260928_final_pharma-day-2026-publish-1.pdf)；[R&D World](https://www.rdworldonline.com/roche-claims-pharmas-largest-gpu-footprint-at-nvidias-flagship-gtc-event/)；[R&D World：Merck–Google](https://www.rdworldonline.com/mercks-1-billion-google-pact-to-provide-backbone-for-ai-projects)；[Amgen 文章](https://www.amgen.com/stories/2025/12/bio-meets-tech-how-amgen-is-designing-the-medicines-of-tomorrow)；[Fierce Biotech：LillyPod](https://www.fiercebiotech.com/biotech/lilly-debuts-nvidia-supercomputer-fanfare-and-focus-escaping-traditional-pharma-lifecycle)。

- Reuters 的总括句：今年一些大药企的早期工作时间被 AI 缩短了「as much as half」，依据是各家首席科学家的说法。— 同上 Reuters `[KNOWN，二手，HIGH；内容是公司自述]`
- 行业调查：Capgemini 2025 年 8–9 月问卷（500 人），受访者自报靶点识别平均省时约 28%、化合物筛选 20%、生物标志物识别 22%。(摘) — [Capgemini PDF](https://www.capgemini.com/wp-content/uploads/2026/01/120126CRI_Gen-AI-in-Lifesciences-_Final-interactive.pdf) `[KNOWN，摘，问卷自报，LOW-MED]`

**研发费用率（Q3'26 对 Q3'25，用各家新闻稿数字计算）**

| 公司 | Q3'26 研发 / 收入 | Q3'25 研发 / 收入 | 公司给的原因 |
|---|---|---|---|
| PFE | $3,016M / $16,583M = 18.2% | $2,546M / $16,654M = 15.3% | 未归因 AI |
| ABBV | $2,567M / $17,404M = 14.7% | $2,319M / $15,776M = 14.7% | — |
| AMGN | $2,111M / $10,365M = 20.4% | $1,900M / $9,557M = 19.9% | 早期研究与业务拓展 |
| MRK | $4,537M / $18,085M = 25.1% | $4,234M / $17,276M = 24.5% | 含 SciBrunch 许可 $4 亿 |
| JNJ | $4,652M，公司口径 18.3% | $3,672M（比率未给） | 研发同比 +26.7% |
| REGN | $1,794.7M / $5,116M = 35.1% | $1,475.0M / $3,754M = 39.3% | 分母因赛诺菲分成 +68% 变大 |
| VRTX | $1,320.6M / $3,440.8M = 38.4% | $977.7M / $3,076.4M = 31.8% | 肾病建设、并入 Crinetics |

`[COMPUTED，分子分母均取自各家 Q3 新闻稿，HIGH]` 来源：[PFE](https://biospace.com/press-releases/pfizer-reports-strong-third-quarter-2026-results-and-raises-2026-guidance)；[ABBV](https://biospace.com/press-releases/abbvie-reports-third-quarter-2026-financial-results)；[AMGN](https://www.amgen.com/newsroom/press-releases/2026/11/amgen-reports-third-quarter-2026-financial-results)；[MRK，investingnews 转载](https://investingnews.com/merck-co-inc-rahway-n-j-usa-announces-third-quarter-2026-financial-results-highlights-multiple-milestones-advancing-broad-diverse-pipeline/)；[JNJ，finviz 转载](https://finviz.com/news/401522/johnson-johnson-reports-q3-2026-results-raises-2026-guidance)；[REGN](https://biospace.com/press-releases/regeneron-reports-third-quarter-2026-financial-and-operating-results)；[VRTX](https://biospace.com/press-releases/vertex-reports-third-quarter-2026-financial-results)。

- 辉瑞 2027 年调整后研发指引 $110–120 亿，高于 2026 年的 $108–118 亿，同期收入指引下降。— [finviz 转载新闻稿](https://finviz.com/news/433512/pfizer-reaffirms-full-year-2026-guidance-and-provides-full-year-2027-guidance) `[KNOWN，一手经转载，HIGH]`
- 再生元把 2026 年 GAAP 研发指引从 $65.00–66.35 亿上调到 $66.00–67.35 亿。— [REGN Q3 新闻稿](https://biospace.com/press-releases/regeneron-reports-third-quarter-2026-financial-and-operating-results) `[KNOWN，一手经转载，HIGH]`

### Inferences
- `[INFERRED，HIGH]` 可核对的量化都落在两段：早期发现（靶点到候选物）和文书（临床研究报告、申报材料）。花钱最多、耗时最长的 2–3 期临床，没有一家给出已实现的缩短数字，除了赛诺菲 lunsekimig 这一个案。
- `[INFERRED，HIGH]` 所有量化都是公司自述，没有审计，也没有统一口径（诺华同一件事有「3 年 → 18–24 个月」和「3–4 年 → 2.5 年以内」两个版本，后者是三手）。
- `[INFERRED，MED]` 研发费用率没有下降迹象。7 家里只有再生元下降，原因是收入分母跳升。AI 目前在利润表上表现为新增投入（算力、许可、首付），不是节省。
- `[INFERRED，MED]` 早期发现即使缩短一半，按诺华 CEO 自己给的 12 年总周期，对上市时间的影响也只有一到两年，而且要等现在的早期项目走完临床才看得到，时间在 2030 年代。

### Gaps
- 临床成功率（分期）因 AI 的可核对变化：没有任何公司披露。
- 各家 10-K / 20-F 中关于 AI 的正式表述与资本化金额：本次没读年报原文。
- 礼来 12-07 创新日是否给了 AI 量化：本机档案只读到逐字稿约前 36%，礼来投资者网站对抓取返回 403；未查到。
- 阿斯利康、诺华、罗氏、赛诺菲、诺和、GSK、BMS、礼来的 Q3 研发费用率：新闻稿摘要页没给研发数字或没读到，未算。

---

## 3. 风险读数（每家一行）

### Takeaway
风险差异主要来自三件与 AI 无关的事：单一产品集中度（礼来 tirzepatide 约 66%、默沙东 Keytruda 约 48%、再生元约 53% 来自赛诺菲分成、Vertex 约 95% 来自囊性纤维化）、专利到期的时间（默沙东、BMS、辉瑞集中在 2027–2028）、以及净负债（艾伯维约 $705 亿最高；再生元和 Vertex 是净现金）。2026 年美国药价政策已披露的量化影响极少：辉瑞给了 2027 年专利到期影响 $50 亿，安进给了 Enbrel 净价 −14%，其余公司的 Q3 新闻稿没有量化最惠国定价或关税。

### Cited Findings

**每家一行**（收入与增速取 Q3'26 或前 9 月；TTM 收入与净负债取 stockanalysis 2026-12-23 页面，二手，资产负债表日期页面未注明；前两大产品占比为本笔记计算）

| 公司 | 最近收入与增速 | 前两大产品占比 | 主要专利到期（凭记忆未核，除注明外） | 净负债（−）/ 净现金（+） | 2026 美国药价政策的已披露影响 |
|---|---|---|---|---|---|
| **LLY** | Q3 $243.97 亿，+39%（量 +53% / 价 −15%）；2026 指引 $910–920 亿 | tirzepatide（Mounjaro + Zepbound）Q3 65.9%；第二大：未单列 | tirzepatide 美国 2036；Trulicity 2027；Verzenio 2031（FY25 10-K，本机档案） | 约 −$405 亿（9/30，10-Q，本机档案） | Trulicity、Verzenio 入选 2028 年谈判；Medicare GLP-1 过渡计划 7/1 启动；美国价格 Q3 −7%。净价未披露 |
| **NVO** | Q3 DKK 792 亿，+4%（固定汇率）；2026 指引 −2% 至 +2%；TTM $507 亿 | 肥胖业务 Q3 DKK 261 亿 = 33.0%；Ozempic 单品：未查到 | semaglutide 美国约 2031–2032 | −$134 亿 | 2027-01-01 起 Wegovy 目录价约 −50%、Ozempic 约 −35%，公司称会压 2027 年现金流；Ozempic / Wegovy 的谈判价 2027 年生效 |
| **AZN** | 前 9 月 $468.81 亿，+7%（固定汇率）；指引中高个位数增长；TTM $624 亿 | 单品未查到；肿瘤 47%、心血管肾代谢 19% | Farxiga、Brilinta 已失去独占（公司新闻稿）；Tagrisso 约 2032 | −$262 亿 | 新闻稿未量化。Farxiga 2026 年谈判价生效，Calquence 2027 年 |
| **NVS** | Q3 $145.22 亿，+4%；前 9 月 $420.43 亿，+2%；指引低个位数增长 | Cosentyx 12.8% + Kisqali 12.5% = 25.3%（Q3） | Entresto 已被仿制（Q3 −38%）；Cosentyx、Kisqali 年份未核 | −$374 亿（9/30；年初 −$219 亿） | Cosentyx、Kisqali 入选 2028 年谈判；仿制药竞争拖累 Q3 增长 9 个百分点。最惠国 / 关税未量化 |
| **Roche** | 前 9 月 CHF 464.93 亿，+6%（固定汇率）/ +1%（瑞郎）；指引中个位数；TTM $779 亿 | Ocrevus 11.4% + Hemlibra 8.1% = 19.5%（占集团）；占制药 25.0% | Ocrevus 约 2029；老产品（Avastin、Herceptin 等）前 9 月再少 CHF 4 亿 | −$292 亿 | 新闻稿未提最惠国 / 关税；提到 $500 亿美国投资。Xolair 入选 2028 年谈判后因生物类似药上市被剔除 |
| **SNY** | Q3 €144.44 亿，+14.3%（固定汇率）；前 9 月 €365.50 亿，+15.2%；指引低双位数（low-teens）；TTM $579 亿 | Dupixent Q3 €57 亿 = 39.5%；第二大：未查到 | Dupixent 美国约 2031；公司只说要在其到期后保住利润，没给年份 | −$158 亿 | 新闻稿未提 |
| **MRK** | Q3 $180.85 亿，+5%；前 9 月 $509.78 亿，+5%；指引 $668–673 亿 | Keytruda（含 Qlex）47.6% + Gardasil 11.0% = 58.6%（Q3） | Keytruda 美国 2028；Januvia 已被仿制（Q3 −39%，公司新闻稿） | −$443 亿 | 新闻稿未提 IRA / 最惠国 / 关税。Januvia 2026 年谈判价、Janumet 2027 年 |
| **PFE** | Q3 $165.83 亿，持平；2026 指引 $620–640 亿；**2027 指引 $580–610 亿** | Eliquis 约 15.5%（推算）；第二大：未查到 | 公司口径：2027 年专利到期产品收入同比约 −$50 亿；Ibrance、Xtandi 约 2027，Eliquis 美国 2028 | −$491 亿 | 2026 指引含仿制药竞争约 −$11 亿；最惠国 / TrumpRx / IRA 只列为风险因素、未量化；Xeljanz 入选 2028 后因仿制药上市被剔除 |
| **ABBV** | Q3 $174.04 亿，+10.3%；前 9 月 $493.96 亿，+10.9% | Skyrizi 31.9% + Rinvoq 14.9% = 46.8%（前 9 月） | Humira 已被生物类似药侵蚀（前 9 月 −35.4%）；Skyrizi、Rinvoq 2030 年代（年份未核） | −$705 亿 | 新闻稿只列一般性风险。Botox 入选 2028 年谈判，但因 AbbVie v. HHS 法院命令暂无谈判价；Vraylar、Linzess 2027 年 |
| **AMGN** | Q3 $103.65 亿，+8%；2026 指引 $389–397 亿 | Repatha 10.5% + Evenity 7.2% = 17.7%（Q3） | Prolia / Xgeva 已被生物类似药侵蚀（−45% / −47%）；Enbrel 美国约 2029 | −$408 亿（债务 $540 亿 − 现金 $132 亿，9/30） | **Enbrel 净价 −14%，公司明确归因于 2026 年生效的 Medicare Part D 定价**；Otezla 2027 年 |
| **JNJ** | Q3 $253.99 亿，+5.9%；2026 指引 $1,010–1,014 亿 | Darzalex 约 16.7%（摘）；第二大：未查到 | Stelara 已被生物类似药侵蚀（拖累创新药增长约 690 个基点）；Darzalex 约 2029 | −$274 亿 | 新闻稿未提。Erleada 入选 2028 年谈判。Q3 诉讼相关税前调整 $55.19 亿（滑石粉和解方案） |
| **GSK** | Q3 £89 亿，+5%（固定汇率）；指引 +3–5% 上半区；TTM $445 亿 | 未查到（特药 £39 亿 = 约 44%，疫苗 £26 亿 = 约 29%，是板块不是产品） | dolutegravir 约 2028–2029 | −$277 亿 | 未查到。Trelegy、Breo 2027 年谈判价，Anoro 2028 年 |
| **BMY** | Q3 $130.7 亿，+7%；2026 指引 $497.5–502.5 亿 | Eliquis 35.9%（Q3）；Opdivo 金额未查到 | Eliquis 美国 2028、Opdivo 2028 | −$319 亿 | 未查到量化。Eliquis 2026 年谈判价已生效，但 Q3 Eliquis 仍 +25%；Orencia 入选 2028 年 |
| **REGN** | Q3 $51.16 亿，+36%；前 9 月 $130.12 亿，约 +24% | 赛诺菲合作收入 53.2% + Eylea HD 与 Eylea 美国 21.5% = 74.7%（Q3） | Eylea（2 mg）已面临竞争（美国 −41%）；Dupixent 约 2031 | **+$161.5 亿**（现金与有价证券 $188.6 亿 − 长期债务 $19.9 亿 − 融资租赁 $7.2 亿，9/30） | 新闻稿提到「2026 年 4 月与美国政府的协议」，未量化；关税列为风险 |
| **VRTX** | Q3 $34.41 亿，+12%；2026 指引 $131.5–132.5 亿 | 囊性纤维化约 95.1%（Q3，扣除 Journavx、Casgevy、Palsonify 后的余数） | Trikafta 约 2037 | **约 +$33 亿**（聚合站）；公司口径现金 $98 亿、Q3 新借定期贷款 $45 亿 | 新闻稿未提；CF 净价同比上升 |

行内来源与标签：

- LLY 全行：[tickers/LLY.md](/Users/songzijian/Coding/AI/investment-research/tickers/LLY.md)（引 Q3 8-K、10-Q、FY25 10-K）`[KNOWN，本机档案引一手，HIGH]`
- NVO：Q3 数字、指引、降价、肥胖业务 DKK 261 亿 — [stockanalysis 新闻，已读](https://stockanalysis.com/news/novo-nordisk-q3-2026-profit-beats-raises-outlook/) `[KNOWN，二手，MED-HIGH]`；占比 `[COMPUTED]`
- AZN：[AstraZeneca 9M / Q3 新闻稿页，已读](https://www.astrazeneca.com/media-centre/press-releases/2026/9m-and-q3-2026-results.html) `[KNOWN，一手，HIGH]`
- NVS：[securities.io 转述新闻稿，已读](https://www.securities.io/novartis-raises-fy-core-operating-income-guidance-as-q3-sales-rise-4/) `[KNOWN，二手，MED-HIGH]`；诺华官网新闻稿返回 403。占比 `[COMPUTED]`
- Roche：[Roche 2026-10-22 新闻稿，已读](https://www.roche.com/media/releases/med-cor-2026-10-22) `[KNOWN，一手，HIGH]`；占比 `[COMPUTED]`
- SNY：[Sanofi Q3 新闻稿，已读](https://www.sanofi.com/en/media-room/press-releases/2026/2026-10-30-06-30-00-3392028) `[KNOWN，一手，HIGH]`；占比 `[COMPUTED]`
- MRK：[investingnews 转载新闻稿，已读](https://investingnews.com/merck-co-inc-rahway-n-j-usa-announces-third-quarter-2026-financial-results-highlights-multiple-milestones-advancing-broad-diverse-pipeline/) `[KNOWN，一手经转载，HIGH]`；占比 `[COMPUTED]`
- PFE：[Q3 新闻稿，BioSpace 转载](https://biospace.com/press-releases/pfizer-reports-strong-third-quarter-2026-results-and-raises-2026-guidance)；[2027 指引新闻稿，finviz 转载](https://finviz.com/news/433512/pfizer-reaffirms-full-year-2026-guidance-and-provides-full-year-2027-guidance) `[KNOWN，一手经转载，HIGH]`。Eliquis 占比由「+$5.13 亿、+25%」反推当季约 $25.7 亿 `[COMPUTED，近似，MED]`
- ABBV：[Q3 新闻稿](https://biospace.com/press-releases/abbvie-reports-third-quarter-2026-financial-results) `[KNOWN，一手经转载，HIGH]`；占比 `[COMPUTED]`
- AMGN：[Q3 新闻稿](https://www.amgen.com/newsroom/press-releases/2026/11/amgen-reports-third-quarter-2026-financial-results) `[KNOWN，一手，HIGH]`；净负债 `[COMPUTED]`
- JNJ：[Q3 新闻稿，finviz 转载](https://finviz.com/news/401522/johnson-johnson-reports-q3-2026-results-raises-2026-guidance) `[KNOWN，一手经转载，HIGH]`；Darzalex $42.4 亿 (摘) — [BioSpace](https://www.biospace.com/j-js-innovative-medicines-carried-q3-as-medtech-disappoints-but-newer-medicines-absent) `[KNOWN，摘，MED]`
- GSK：[Investegate 公告页（正文被截断，只读到摘要）](https://www.investegate.co.uk/announcement/rns/gsk--gsk/3rd-quarter-results/9844531)；指引区间 (摘) `[KNOWN，摘，MED]`
- BMY：[finviz 新闻摘要，已读](https://finviz.com/news/411707/bristol-myers-squibb-reports-7-rise-in-q3-revenue-to-1307-billion-and-raises-2026-sales-outlook) `[KNOWN，二手，MED-HIGH]`；占比 `[COMPUTED]`
- REGN：[Q3 新闻稿](https://biospace.com/press-releases/regeneron-reports-third-quarter-2026-financial-and-operating-results) `[KNOWN，一手经转载，HIGH]`；占比与净现金 `[COMPUTED]`
- VRTX：[Q3 新闻稿](https://biospace.com/press-releases/vertex-reports-third-quarter-2026-financial-results) `[KNOWN，一手经转载，HIGH]`；CF 占比是把未拆分的余数全部当作 CF `[COMPUTED + INFERRED，MED]`
- 净负债与 TTM 收入（除 LLY、AMGN、REGN、NVS 外）：stockanalysis 各公司 statistics 页，2026-12-23 读取，均为美元折算 — [NVO](https://stockanalysis.com/stocks/nvo/statistics/)、[AZN](https://stockanalysis.com/stocks/azn/statistics/)、[RHHBY](https://stockanalysis.com/stocks/rhhby/statistics/)、[SNY](https://stockanalysis.com/stocks/sny/statistics/)、[MRK](https://stockanalysis.com/stocks/mrk/statistics/)、[PFE](https://stockanalysis.com/stocks/pfe/statistics/)、[ABBV](https://stockanalysis.com/stocks/abbv/statistics/)、[JNJ](https://stockanalysis.com/stocks/jnj/statistics/)、[GSK](https://stockanalysis.com/stocks/gsk/statistics/)、[BMY](https://stockanalysis.com/stocks/bmy/statistics/)、[VRTX](https://stockanalysis.com/stocks/vrtx/statistics/) `[KNOWN，二手聚合站，未与报表核对，MED]`
- 专利到期年份：除 LLY（10-K）和表内注明「公司新闻稿」的已发生事项外，**全部凭记忆未核** `[KNOWN，凭记忆未核，LOW-MED]`

**政策事实（2026）**

- IRA 第三轮（2028 年生效）入选 15 个药，CMS 2026-01-27 公布，首次包含 Part B 药：Trulicity（Medicare 支出 $49.0 亿）、Biktarvy（$39.0 亿）、Orencia（$24.5 亿）、Cosentyx（$23.3 亿）、Erleada（$19.5 亿）、Kisqali（$15.8 亿）、Entyvio（$14.8 亿）、Verzenio（$14.3 亿）、Botox（$11.4 亿）、Lenvima（$10.9 亿）、Xolair（$10.8 亿）、Rexulti（$10.8 亿）、Xeljanz（$10.1 亿）、Anoro Ellipta（$8.1 亿）、Cimzia（$7.9 亿）；另有 Tradjenta 重新谈判。合计 $270 亿，约占 Part B + D 支出 6%。— [CMS 情况说明 PDF，已读原件](https://www.cms.gov/files/document/factsheet-medicare-negotiation-selected-drug-list-ipay-2028.pdf) `[KNOWN，一手，HIGH]`
- 上述药品对应公司（Trulicity、Verzenio = LLY；Cosentyx、Kisqali = NVS；Orencia = BMY；Erleada = JNJ；Botox = ABBV；Xolair = Roche / NVS；Xeljanz = PFE；Anoro = GSK）：CMS 文件不列厂商，对应关系凭记忆未核 `[KNOWN，凭记忆未核，MED-HIGH]`
- CMS 2026-11-23 公布 2028 年谈判价：13 个药（12 个新谈 + Tradjenta），估计净节省 45%、$92 亿；Xeljanz（仿制药 2026-06 上市）和 Xolair（可互换生物类似药 2026-10 上市）不设谈判价；Botox 因 AbbVie v. HHS 的法院命令暂无谈判价。逐药价格该文未列。— [AJMC 2026-11-24，已读](https://www.ajmc.com/view/cms-sets-negotiated-prices-for-13-more-medicare-drugs-for-2028) `[KNOWN，二手，HIGH]`
- 前两轮名单：2026 年生效 10 个（Eliquis、Enbrel、Entresto、Farxiga、Imbruvica、Januvia、Jardiance、NovoLog / Fiasp、Stelara、Xarelto）；2027 年生效 15 个（含 Ozempic / Rybelsus / Wegovy、Calquence、Ibrance、Xtandi、Otezla、Vraylar、Linzess、Pomalyst、Janumet、Trelegy、Breo）。因仿制药或生物类似药上市被剔除：Entresto、NovoLog、Stelara、Xarelto 自 2027-01-01；Farxiga、Januvia、Janumet、Ofev、Pomalyst 自 2028-01-01。— [CMS 谈判项目页面，已读](https://www.cms.gov/priorities/medicare-prescription-drug-affordability/overview/medicare-drug-price-negotiation-program/selected-drugs-negotiated-prices) `[KNOWN，一手，HIGH]`
- 最惠国定价协议：2025-07 收到白宫信函的 17 家大药企到 2026-04 下旬全部签署；2026-08-31 又有 9 家中型公司签署，合计 26 家，白宫称覆盖 89% 的品牌药市场。(摘) — [Fierce Pharma](https://www.fiercepharma.com/pharma/white-house-unveils-next-round-mfn-pricing-deals-9-midsized-drugmakers)；[Pharmaceutical Commerce](https://www.pharmaceuticalcommerce.com/view/faq-inside-the-latest-mfn-deals-signed-by-nine-drugmakers) `[KNOWN，摘，MED]`。17 家的具体名单本次只在摘要里看到 Pfizer、AstraZeneca、Lilly、Novo、Amgen、Regeneron；Vertex 是否在内：未查到。
- 关税：2026-04-02 总统公告，对未在美国生产且未签定价协议的专利药征 100% 关税，分 2026-07-31 和 09-29 两批生效；有获批回流计划的 20% 起步；同时有最惠国协议和回流承诺的可享 0% 至 2029-01-20；仿制药和生物类似药不征；英国税率 10%。(摘) — [白宫公告](https://www.whitehouse.gov/presidential-actions/2026/04/adjusting-imports-of-pharmaceuticals-and-pharmaceutical-ingredients-into-the-united-states/)；[EY 税务快讯](https://taxnews.ey.com/news/2026-0787) `[KNOWN，摘，MED]`
- 公司对最惠国协议的量化：多数公司称已计入 2026 指引、影响小；辉瑞 CEO 称影响「不是不重要」；礼来称降价对财务展望有负面影响但会被覆盖人群扩大抵消；协议没有公开条款文本。(摘) — [Axios 2026-02-19](https://www.axios.com/2026/02/19/big-pharma-trump-drug-price-deals)；[BioSpace](https://www.biospace.com/policy/despite-mfn-deals-drug-pricing-will-dog-pharma-into-2026) `[KNOWN，摘，MED]`
- 截至 2026-12 中，超过 100 万 Medicare 受益人在美国减重药准入计划下拿到 GLP-1 处方。— [RAPS Regulatory Recon 2026-12-17，已读](https://www.raps.org/resource/recon-gsk-signs-1-4b-deal-for-copd-asthma-biotech-clement-harmony-biosciences-strikes-up-to-1-1b-deal-for-neurelis.html) `[KNOWN，二手，MED-HIGH]`

### Inferences
- `[INFERRED，HIGH]` 按「前两大产品占比」排序，集中度最高的是 Vertex（约 95%，一个疾病领域）、再生元（约 75%）、礼来（约 66%，一个分子）、默沙东（约 59%）；最分散的是安进（约 18%）、罗氏（约 20%）、诺华（约 25%）、强生（单品约 17%）。
- `[INFERRED，HIGH]` 2027–2028 年专利到期最集中的是辉瑞（公司自己给出 2027 年 −$50 亿）、BMS（Eliquis、Opdivo）、默沙东（Keytruda）。这三家同时净负债 $319–491 亿。
- `[INFERRED，MED]` 诺华净负债前 9 月增加约 $155 亿，同期有 del-desiran $19 亿减值；增加额与 2025-10 宣布的 Avidity 收购规模接近（收购金额凭记忆未核）。
- `[INFERRED，MED]` IRA 的影响在报表上已经可见但被量盖住：BMS 的 Eliquis 在谈判价生效的第一年仍 +25%，安进的 Enbrel 净价 −14% 但销售额 +5%。「入选谈判 = 收入下降」不成立，要看销售扣减和量的变化。
- `[INFERRED，MED]` 没有任何一家把 AI 列为对冲专利到期或药价压力的已量化因素。

### Gaps
- 净负债：多数取自聚合站，没有逐家对 10-Q / 半年报；罗氏、赛诺菲、诺和、GSK、阿斯利康为美元折算值，报表日期未注明。
- 前两大产品：阿斯利康、GSK 的单品销售额没读到；赛诺菲、辉瑞、强生的第二大产品、诺和的 Ozempic 单品、BMS 的 Opdivo 金额未查到。
- 专利到期年份：除礼来外全部凭记忆，需对各家年报专利表。
- 最惠国协议对每家 2026 / 2027 年的金额影响：公司未披露。17 家名单未逐家核对。
- 2028 年谈判价的逐药数字：未查到（CMS 数据文件没打开）。
- 关税对各家的金额影响：未查到任何公司量化。
- FY2025 全年收入与增速：没有逐家重查，本表用 Q3 / 前 9 月 / TTM 代替。

---

## 4. 2026-02 之后的重要事件

### Takeaway
下半年的大事几乎都是传统意义上的获批、三期读数和并购，没有一件由 AI 驱动。对各家论点改动最大的：辉瑞 2027 年收入指引下降、默沙东一年内两笔合计 $147 亿的收购费用、诺华两个 3 期失败加 $19 亿减值、诺和 CagriSema 获批同时宣布 2027 年目录价大幅下调、BMS / 强生的 milvexian 第二个 3 期失败。

### Cited Findings

**指引变化**

- **PFE**：2026-12-15 给出 2027 年收入 $580–610 亿（2026 年 $620–640 亿）、调整后每股收益 $2.70–2.90（2026 年 $2.95–3.05）；新品与收购产品约 +20% 的增长「more than offset by a negative year-over-year revenue impact of approximately $5.0 billion」；假设 2026、2027 年均不回购。— [finviz 转载新闻稿](https://finviz.com/news/433512/pfizer-reaffirms-full-year-2026-guidance-and-provides-full-year-2027-guidance) `[KNOWN，一手经转载，HIGH]`
- **LLY**：2026 指引从 2 月的 $800–830 亿上调到 Q3 后的 $910–920 亿；2027 指引未给。— [tickers/LLY.md](/Users/songzijian/Coding/AI/investment-research/tickers/LLY.md) `[KNOWN，HIGH]`
- **NVO**：2026 指引从 −6% 至 0% 上调到 −2% 至 +2%；自由现金流指引 DKK 600–700 亿；Q3 计提 DKK 87 亿非现金减值（ziltivekimab 后期试验未达主要终点，另有生产网络缩减）。— [stockanalysis 新闻](https://stockanalysis.com/news/novo-nordisk-q3-2026-profit-beats-raises-outlook/) `[KNOWN，二手，MED-HIGH]`
- **SNY**：2026 销售增长指引从约 10% 上调到低双位数（low-teens），每股收益中双位数增长。— [Sanofi Q3 新闻稿](https://www.sanofi.com/en/media-room/press-releases/2026/2026-10-30-06-30-00-3392028) `[KNOWN，一手，HIGH]`
- **NVS**：核心营业利润指引从低个位数下降改为持平至低个位数增长；销售指引不变。— [securities.io](https://www.securities.io/novartis-raises-fy-core-operating-income-guidance-as-q3-sales-rise-4/) `[KNOWN，二手，MED-HIGH]`
- **MRK**：2026 销售指引收窄到 $668–673 亿；非 GAAP 每股收益 $2.77–2.82（含 Cidara $90 亿、Terns $57 亿、SciBrunch $4 亿的研发费用；前 9 月 GAAP 每股收益为 −$0.21）。— [investingnews 转载新闻稿](https://investingnews.com/merck-co-inc-rahway-n-j-usa-announces-third-quarter-2026-financial-results-highlights-multiple-milestones-advancing-broad-diverse-pipeline/) `[KNOWN，一手经转载，HIGH]`
- **BMY**：2026 收入指引上调到 $497.5–502.5 亿；调整后每股收益 $6.35–6.55，含收购在研项目费用与许可收入的 −$0.60 影响；Q3 调整后毛利率 68.4%（上年 72.9%）。— [finviz 新闻摘要](https://finviz.com/news/411707/bristol-myers-squibb-reports-7-rise-in-q3-revenue-to-1307-billion-and-raises-2026-sales-outlook) `[KNOWN，二手，MED-HIGH]`
- **ABBV**：2026 调整后每股收益上调到 $13.95–13.99。**AMGN**：收入指引 $389–397 亿。**JNJ**：销售指引 $1,010–1,014 亿、调整后每股收益 $11.05–11.15。**VRTX**：收入指引 $131.5–132.5 亿。**AZN、Roche、GSK**：维持。— 各家 Q3 新闻稿（链接见第 3 节）`[KNOWN，HIGH；GSK 为摘，MED]`

**获批**

- **NVO**：FDA 2026-12-17 批准 Glemway（cagrilintide + semaglutide，原 CagriSema），每周一次；标签口径 68 周减重 20.4%（安慰剂 2.8%），另一估计口径 22.7%（安慰剂 2.3%）。(摘) — [Novo Nordisk 公告](https://www.novonordisk.com/news-and-media/news-and-ir-materials/FDA-approves-Novos-Glemway-CagriSema-the-first-dual-GLP-1-and-amylin-peptide-combination-treatment-for-weight-loss.html)；[STAT 2026-12-17](https://statnews.com/2026/12/17/fda-approves-cagrisema-weight-loss-treatment-glemway)；[Fierce Pharma](https://www.fiercepharma.com/pharma/cagrisema-becomes-glemway-novo-fda-nod-brings-amylin-combo-approach-obesity) `[KNOWN，摘，多源一致，MED-HIGH]`
- **LLY**：Foundayo（orforglipron）2026-12-11 美国获批 2 型糖尿病；retatrutide TRIUMPH-5 头对头减重 28.9%，计划 2027 Q1 递交。— [tickers/LLY.md](/Users/songzijian/Coding/AI/investment-research/tickers/LLY.md)（档案注明礼来公告只读到摘要）`[KNOWN，摘 / 二手，MED]`
- **Roche**：giredestrant（商品名 Wilserdly）2026-11-16 获批联合依维莫司用于 ESR1 突变晚期乳腺癌，11-23 获批单药辅助治疗早期乳腺癌（3 期 lidERA：侵袭性复发或死亡风险 −30%）。(摘) — [ASCO Post](https://ascopost.com/articles/2026/11-november/fda-approves-adjuvant-giredestrant-monotherapy-for-early-stage-breast-cancer/)；[AJMC](https://www.ajmc.com/view/fda-approves-first-new-early-stage-bc-hormone-therapy-in-over-20-years) `[KNOWN，摘，MED-HIGH]`。fenebrutinib 美国申报获受理并获优先审评 — [Roche 2026-10-22 新闻稿](https://www.roche.com/media/releases/med-cor-2026-10-22) `[KNOWN，一手，HIGH]`
- **NVS**：FDA 批准 Khondaya（ianalumab）用于重度干燥综合征，2026-12 中旬。(摘) — [RAPS 2026-12-15](https://www.raps.org/resource/recon-fda-approves-novartis-khondaya-for-sj-gren-s-capricor-sheds-ceo-45-of-workforce.html) `[KNOWN，摘，MED]`
- **AZN**：自 2025 Q4 业绩以来主要地区 47 项获批，含 4 个新药首次获批（Etcamah、Baxfendy、Klygefa、Amlypave）；年内 12 个 3 期项目阳性读数。— [AstraZeneca 9M 新闻稿](https://www.astrazeneca.com/media-centre/press-releases/2026/9m-and-q3-2026-results.html) `[KNOWN，一手，HIGH]`
- **ABBV**：FDA 批准 Juvmo（tavapadon，帕金森病）和 Skyrizi 皮下诱导用于克罗恩病。— [AbbVie Q3 新闻稿](https://biospace.com/press-releases/abbvie-reports-third-quarter-2026-financial-results) `[KNOWN，一手经转载，HIGH]`
- **REGN**：Pasatru（garetosmab）2026-08 获批；Ordspono 重新申报获受理，目标日 2027-02。— [REGN Q3 新闻稿](https://biospace.com/press-releases/regeneron-reports-third-quarter-2026-financial-and-operating-results) `[KNOWN，一手经转载，HIGH]`
- **VRTX**：Casgevy 2026-07 获批用于 2 岁以上儿童；povetacicept（IgA 肾病）加速批准申请 PDUFA 为 2026-11-30。结果：未查到。— [VRTX Q3 新闻稿](https://biospace.com/press-releases/vertex-reports-third-quarter-2026-financial-results) `[KNOWN，一手经转载，HIGH]`
- **JNJ**：Imaavy 获批温抗体型自身免疫性溶血性贫血；Ottava 手术机器人获 FDA 上市许可。— [JNJ Q3 新闻稿](https://finviz.com/news/401522/johnson-johnson-reports-q3-2026-results-raises-2026-guidance) `[KNOWN，一手经转载，HIGH]`

**三期读数**

- **BMY / JNJ**：milvexian 的 LIBREXIA Stroke 3 期 2026-12-14 公布未达主要终点；此前 LIBREXIA ACS 已因无效终止；只剩对比阿哌沙班的 LIBREXIA AF，顶线预计 2027 Q1。(摘) — [TCTMD](https://www.tctmd.com/news/milvexian-misses-primary-endpoint-librexia-stroke-trial)；[HCPLive 2026-12-14](https://www.hcplive.com/view/milvexian-fails-to-reduce-recurrent-stroke-phase-3-librexia-stroke-trial) `[KNOWN，摘，多源一致，MED-HIGH]`。BMY 当日 −8.4% 只见于 finviz 侧栏标题 `[KNOWN，二手标题，LOW-MED]`
- **NVS**：del-desiran 的 3 期 HARBOR（1 型强直性肌营养不良）未达主要终点，计提约 $19 亿减值；pelacarsen 的 3 期 HORIZON 未达心血管主要终点；remibrutinib 在复发型多发性硬化的两项 3 期达到主要终点，重症肌无力试验因无效分析停止。— [securities.io](https://www.securities.io/novartis-raises-fy-core-operating-income-guidance-as-q3-sales-rise-4/) `[KNOWN，二手，MED-HIGH]`
- **Roche**：fenebrutinib 在 FENhance 1 / 2 中较特立氟胺减少复发 51% / 58%；giredestrant evERA 发表于 NEJM。— [Roche 新闻稿](https://www.roche.com/media/releases/med-cor-2026-10-22) `[KNOWN，一手，HIGH]`
- **AMGN**：dazodalibep（干燥综合征）3 期达终点；Imdelltra 一线维持治疗小细胞肺癌改善总生存；MariTide 多项 3 期进行中，尚无读数；FDA 要求 Tavneos 自愿退出美国市场，安进申请听证。— [Amgen Q3 新闻稿](https://www.amgen.com/newsroom/press-releases/2026/11/amgen-reports-third-quarter-2026-financial-results) `[KNOWN，一手，HIGH]`
- **MRK**：ESMO 2026：sac-TMT 的 TroFuse-005 死亡风险 −32%；intismeran + Keytruda 的 INTerpath-001 复发或死亡风险 −42%。sac-TMT 子宫内膜癌申请 PDUFA 2027-06-15。— [investingnews 转载新闻稿](https://investingnews.com/merck-co-inc-rahway-n-j-usa-announces-third-quarter-2026-financial-results-highlights-multiple-milestones-advancing-broad-diverse-pipeline/) `[KNOWN，一手经转载，HIGH]`。2026-12-16 默沙东复方降脂药后期试验成功 — [RAPS 2026-12-17](https://www.raps.org/resource/recon-gsk-signs-1-4b-deal-for-copd-asthma-biotech-clement-harmony-biosciences-strikes-up-to-1-1b-deal-for-neurelis.html) `[KNOWN，二手，MED]`
- **PFE**：Elrexfio 的 MagnetisMM-32 中期分析达到无进展生存主要终点；Litfulo 白癜风 3 期阳性。— [PFE Q3 新闻稿](https://biospace.com/press-releases/pfizer-reports-strong-third-quarter-2026-results-and-raises-2026-guidance) `[KNOWN，一手经转载，HIGH]`
- **ABBV**：lutikizumab 化脓性汗腺炎 3 期 INTREPID 达主要终点，计划 2027 下半年申报。— [AbbVie Q3 新闻稿](https://biospace.com/press-releases/abbvie-reports-third-quarter-2026-financial-results) `[KNOWN，一手经转载，HIGH]`

**并购与大额交易**

- **AZN**：2026-12-15 宣布收购 Rhythm Pharmaceuticals，每股现金 $128.00，股权价值约 $101 亿；另有每股 $14.00 的或有价值权（约 $11 亿，取决于监管里程碑）；预计 2027 上半年完成。(摘) — [Rhythm 8-K 附件](https://www.sec.gov/Archives/edgar/data/0001649904/000110465926137100/tm2631842d1_ex99-1.htm)；[STAT 2026-12-15](https://www.statnews.com/2026/12/15/astrazeneca-acquires-rhythm-pharmaceuticals-obesity-imcivree/) `[KNOWN，摘，多源一致，MED-HIGH]`
- **GSK**：2026-12-16 宣布以最多 $14 亿收购 Clement Therapeutics（慢阻肺、哮喘），为 2026 年第四笔收购。— [RAPS 2026-12-17](https://www.raps.org/resource/recon-gsk-signs-1-4b-deal-for-copd-asthma-biotech-clement-harmony-biosciences-strikes-up-to-1-1b-deal-for-neurelis.html) `[KNOWN，二手，MED-HIGH]`。Nuvalent 收购抬高利息、压低每股收益增速 (摘) `[KNOWN，摘，MED]`
- **VRTX**：收购 Crinetics，股权价值约 $100 亿（扣现金后 $90 亿），2026-09 完成；为此新借 $45 亿定期贷款。— [VRTX Q3 新闻稿](https://biospace.com/press-releases/vertex-reports-third-quarter-2026-financial-results) `[KNOWN，一手经转载，HIGH]`
- **MRK**：Cidara（研发费用 $90 亿）、Terns（$57 亿）。— 同上默沙东新闻稿 `[KNOWN，HIGH]`
- **ABBV**：完成收购 Apogee Therapeutics。金额：未查到。— [AbbVie Q3 新闻稿](https://biospace.com/press-releases/abbvie-reports-third-quarter-2026-financial-results) `[KNOWN，HIGH]`
- **REGN / SNY**：2026-10 扩大抗体合作，赛诺菲付首付 $10 亿（再生元 Q4 确认为合作收入），另有最多 $70 亿里程碑；成本与利润全球对半。— [REGN Q3 新闻稿](https://biospace.com/press-releases/regeneron-reports-third-quarter-2026-financial-and-operating-results) `[KNOWN，一手经转载，HIGH]`
- **PFE**：信达生物许可合作，一次性在研项目费用 $6.5 亿；Blackstone 为 berobenatide 项目共同出资最多 $15 亿至 2028 年。— [PFE 两份新闻稿](https://finviz.com/news/433512/pfizer-reaffirms-full-year-2026-guidance-and-provides-full-year-2027-guidance) `[KNOWN，一手经转载，HIGH]`
- **LLY**：前 9 月业务拓展现金支出 $182 亿；10 月收购 Merida，最高 $29 亿。— [tickers/LLY.md](/Users/songzijian/Coding/AI/investment-research/tickers/LLY.md) `[KNOWN，HIGH]`
- **JNJ**：滑石粉卵巢癌诉讼提出和解方案，Q3 诉讼相关税前调整 $55.19 亿；骨科业务分拆进行中，Q3 分拆费用 $3.69 亿。— [JNJ Q3 新闻稿](https://finviz.com/news/401522/johnson-johnson-reports-q3-2026-results-raises-2026-guidance) `[KNOWN，一手经转载，HIGH]`

**与 AI 直接相关的 2026-02 后事件**（细节见第 1 节）

- LillyPod 投入运行（02）；Roche–NVIDIA AI factory（03-16）；Lilly–Insilico（03-29）；Novo–OpenAI（04-14）；Merck–Google Cloud（04-22）；BMS–Anthropic（05）；Novartis–Chai（07）；GSK–Relation（07）；Novo–Anthropic（09-16）；AbbVie–Iambic（09）；AstraZeneca–insitro（10）；Novartis 投资者日 AI 环节（11-19）；Reuters 行业综述（11-20）；Lilly–Biolojic（12-01）；Lilly–Edison（12-17）。`[KNOWN，来源与置信度见第 1 节]`
- Anthropic 同意以约 $4 亿收购 Coefficient Bio；OpenAI 收购 Orchestra Bio（金额未披露）。(摘) — [BioSpace](https://biospace.com/business/ai-giant-anthropic-leans-into-life-sciences-with-400m-coefficient-bio-catch)；[eMarketer](https://www.emarketer.com/content/openai-acquires-drug-development-ai-platform-compete-lucrative-pharma-contracts) `[KNOWN，摘，MED]`

### Inferences
- `[INFERRED，HIGH]` 2026 年下半年改变各家收入预期的事件全部是专利、定价、临床读数和并购。AI 合作没有出现在任何一家的指引调整理由里。
- `[INFERRED，MED]` 大药企 2026 年的收购规模远大于 AI 投入：默沙东两笔收购计入的研发费用合计 $147 亿、Vertex $100 亿（股权价值）、阿斯利康 $101 亿（已宣布未完成）、礼来前 9 月业务拓展现金 $182 亿，对比全行业可核对的 AI 现金首付约 $3.6 亿（第 1 节）。管线补充仍主要靠买临床资产。
- `[INFERRED，MED]` 前沿模型公司自己在买生物公司（Anthropic、OpenAI），礼来和 GSK 的高管公开把它们称为「合作者」和「竞争者」。供应商变竞争者是这一年新出现的关系，后果未知。

### Gaps
- povetacicept 11-30 的审评结果、Regeneron cemdisiran 的 FDA 决定：未查到。
- AbbVie–Apogee、GSK–Nuvalent 的金额与完成日期：未查到。
- 诺和 9 月以后的重组细节、amycretin 数据：未查到。
- 礼来 Q4 以及各家 2027 年指引（除辉瑞外）：尚未发布，按惯例在 2027-01 底至 02 月。
- 2026-02 至 2026-07 的事件覆盖不完整：本次检索以 Q3 财报和 11–12 月新闻为主，上半年的获批与读数没有系统梳理。
- 多条 12 月事件只有搜索摘要（Glemway、Wilserdly、Khondaya、Rhythm、milvexian），数字需在使用前对原文。
