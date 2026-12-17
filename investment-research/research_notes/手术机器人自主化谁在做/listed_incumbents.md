# 上市手术机器人公司的「自主化 / 物理 AI」进度（截至 2026-12-18）

> 检索日 2026-12-18。标签：[KNOWN]=来源里直接写明；[COMPUTED]=我用来源数字算的；[INFERRED]=推断；[GUESS]=无依据。置信度 HIGH/MED/LOW。
> 来源层级：**一手**=公司新闻稿/SEC 申报/同行评议论文；**一手·转载**=逐字稿或新闻稿的第三方转载；**二手**=行业媒体；**二手·搜索摘要**=只看到搜索引擎摘要、未打开原文核对（置信封顶 LOW-MED）。
> 自主等级用 Lee 等 2024（npj Digital Medicine）的 LASR 0–5 级。凡是论文没有评级的系统，等级是我按定义套的，标 [INFERRED]。
> 仓库里已有的内容（Hugo/Ottava 获批时间线、dV5 力反馈 8%、远程手术 2028H1、I&A 降价等）见 `research_notes/Intuitive Surgical 业务拆解/` 与 `tickers/ISRG.md`，这里只补新内容或引用其结论。
> 不含目标价与买卖建议。

## 0. 自主等级标尺与全景（先读这一节）

### Takeaway
FDA 已放行的手术机器人里，最高只到 3 级（有条件自主），而且 3 级的三台都不在大型上市公司手里；软组织多孔腔镜机器人（da Vinci、Hugo、Ottava）全部是 1 级，即每个动作都由医生遥控。今天真正「机器自己执行一步」的商业化案例集中在**边界清楚、组织不怎么动**的场景：前列腺水刀切除、骨面铣削、毛囊提取、持镜。

### Cited Findings
- [KNOWN, HIGH] LASR 定义：1 级=医生持续控制全部动作，机器只做滤抖、触觉边界等辅助；2 级=医生选定后机器执行并监控预编程的单项任务，但不能自己定方案参数；3 级=机器提出针对该病人的方案，医生选或改，机器执行；4 级=机器自己选最优方案，医生批准后执行；5 级=全程无须医生批准。— 一手 [Lee et al. 2024, PMC11053143](https://pmc.ncbi.nlm.nih.gov/articles/PMC11053143/)
- [KNOWN, HIGH] 该综述覆盖 2015–2023 年 FDA 放行的 49 个系统：1 级 42 个（86%），2 级 4 个（8%），3 级 3 个（6%），4、5 级为零。— 同上
- [KNOWN, HIGH] 2 级四台：Senhance（Asensus，自动持镜/眼动控镜）、CorPath GRX（Corindus/西门子医疗，一组自动化导丝导管动作）、AquaBeam（Procept，按治疗图由机器控制水刀切除前列腺组织）、TMINI（Think Surgical，手持式、按 CT 规划补偿医生手部运动）。— 同上
- [KNOWN, HIGH] 3 级三台：iSR'obot Mona Lisa 2.0（Biobot，提出靶向穿刺方案并自动定位针导）、TSolution One（Think Surgical，规划软件出方案，主动式机器人自动铣骨，医生旁观）、ARTAS iX（Venus Concept，图像引导逐个毛囊单位对准提取）。— 同上
- [KNOWN, HIGH] 论文对 da Vinci 的描述是主从式系统，「机器不自动完成任务，完全由医生控制」；FDA 自 2015 年起主张用「机器人辅助手术器械」而不是「手术机器人」，以强调已放行系统没有自主性。— 同上；[Nature 页](https://www.nature.com/articles/s41746-024-01102-y)

### Inferences
- [INFERRED, MED] 「谁在把简单重复步骤交给机器」的答案按组织类型分层：硬组织（骨）和固定腺体（前列腺）已经商业化到 2–3 级；会变形、会出血的软组织缝合、打结、吻合，在所有上市公司的已上市产品里都还是 0 步自主。
- [INFERRED, MED] 综述截止 2023 年，之后放行的 Monogram mBôS（2025）、HYDROS（2024）、Ottava（2026）、Hugo 美国版（2025）都没有被评级，下文对它们的等级是我按定义推的。

### Gaps
- 未查到 2024 年之后更新的同类综述（把 2024–2026 新放行系统纳入评级）。
- Mako、ROSA、CyberKnife、Monarch、Ion、Yomi 在该综述中未被提及（抓取摘要如此，未逐表核对原文附表）。

## 1. Intuitive Surgical（ISRG）

### Takeaway
da Vinci 5 今天没有任何一步是机器自己做的；2026 年公司第一次把「受监督的自主」写进公开框架（五层能力栈的最顶层），但明确说是「更长期愿景」、没有时间表。在研且最接近落地的自动化是**第四臂自动控制**和语音界面，远程手术预计 2028 上半年拿到若干许可。

### Cited Findings
- [KNOWN, HIGH] 2026-07-23（外科机器人学会年会前）公司发布 AI 框架「能力栈」五层：好数据 → 有意义的洞察 → 术中引导 → 增强灵巧度（AI 辅助的精度与控制）→ 受监督的自主（AI 扩展医生能力，同时医生保持问责与控制）。受监督的自主被称为「更长期的愿景」「不是要拿掉外科医生」，**未给时间表**。— 一手·转载 [GlobeNewswire via Finviz](https://finviz.com/news/371870/intuitive-shares-vision-for-an-ai-enabled-future-of-healthcare)；原始页 [Intuitive IR](https://investor.intuitivesurgical.com/news-releases/news-release-details/intuitive-shares-vision-ai-enabled-future-healthcare)（本轮直接抓取返回 403）
- [KNOWN, HIGH] 同一新闻稿：数据基础是全球累计 2,000 多万台 da Vinci 手术；公司做了一个从手术视频里提取「临床推理」（风险评估、下一步规划）的数据集，自称其视觉语言与推理模型在手术理解任务上胜过通用模型，论文为预印本、在同行评议中（公司自述，未经独立验证）。— 同上
- [KNOWN, HIGH] 同日现场远程手术演示：一名医生在加州 Sunnyvale 的 dV5 远程主控台，另一名在亚特兰大的 dV5 旁，在仿组织模型上做带力反馈和器械共享控制的操作（含吻合器击发）。新闻稿注明该软件仅供演示、在研、安全有效性未确立、任何地区都不可销售或投入使用。— 同上
- [KNOWN, MED] 搜索摘要称 Intuitive 用 NVIDIA Omniverse 与 Isaac for Healthcare 搭手术环境数字孪生、在仿真里训练手术 AI 模型；dV5 的算力架构与 NVIDIA 合作。Finviz 转载的 7/23 新闻稿正文里**没有**提 NVIDIA，这条来自另一来源，本轮未打开核对。— 二手·搜索摘要 [R&D World](https://www.rdworldonline.com/a-surgeon-and-intuitive-exec-explain-what-da-vinci-5s-10000x-computing-leap-actually-looks-like-inside-and-outside-the-or/)
- [KNOWN, HIGH] Q3 2026 电话会（2026-10-21）CEO Dave Rosa 原话：团队在 dV5 上继续开发数字与 AI 能力，「including a voice-activated user interface and automated fourth arm control」；「AI-controlled motion in surgery has the potential to improve efficiency and outcomes」，「but it is early and must earn the confidence of regulators, surgeons, care teams and patients」。远程临场是远程手术的基础，远程手术「we expect several regulatory clearances in the first half of 2028」。— 一手·转载 [Motley Fool 逐字稿](https://www.fool.com/earnings/call-transcripts/2026/10/21/intuitive-surgical-isrg-q3-2026-earnings-call-transcript/)
- [KNOWN, HIGH] 同一电话会：已获准或在推的效率功能是「surgeon-initiated tool eject and multi-arm targeting」，管理层把它们归为提升效率和「surgeon autonomy」。注意公司口中的 autonomy 多数时候指**医生不依赖床旁助手的自主性**，不是机器自主。— 同上；二手 [MedTech Dive](https://www.medtechdive.com/news/Intuitive-Q4-general-surgery-acute-care-da-Vinci-robot-2026-outlook/809847/)
- [KNOWN, HIGH] 规模数字（Q3 2026 电话会）：dV5 全球装机 2,000 多台、18,000 多名医生用过；dV5 占 Q3 美国手术四分之一以上；全球每天 1 万多台 da Vinci 手术；Q3 约 8% 的 dV5 手术用了力反馈器械。— 同上
- [KNOWN, MED] 2026-05 公司发布 100 多项 dV5 更新，包括手机登录主控台、远程临场，以及预计 2026 年晚些时候（待监管放行）的数字标尺；当时披露 dV5 装机 1,400 多台、手术 38 万多台。— 二手·搜索摘要 [Intuitive IR 新闻稿](https://investor.intuitivesurgical.com/news-releases/news-release-details/intuitive-announces-innovations-advance-quintuple-aim)（抓取 403，未读原文）
- [KNOWN, MED] 2026 年在研的带腕多发施夹器，管理层同样用「满足医生对更多自主的需求」来描述。— 二手 [MassDevice](https://www.massdevice.com/intuitive-says-davinci-systems-exceeded-expectations-it-wants-more/)

### Inferences
- [INFERRED, HIGH] da Vinci 全系按 LASR 是 1 级。力反馈、滤抖、吻合器的组织压榨感知与击发节奏调整属于「辅助」，不是机器执行步骤。
- [INFERRED, MED] 第四臂自动控制如果获批，会是 Intuitive 第一个 2 级功能（机器自己移动一条臂），性质接近 Senhance 的自动持镜，而不是缝合或切除。它是「把最简单的重复动作先交给机器」这条路上最可能的第一步。
- [INFERRED, MED] Intuitive 的相对优势在数据层：2,000 多万台累计手术、每天 1 万多台、dV5 每台记录力和运动数据。但数据多不等于可以训练出能过审的自主动作，公司自己也说「还早」。
- [INFERRED, LOW] 五层栈把「增强灵巧度」放在自主之前，暗示下一步商业化形态是医生动作上的 AI 修正（例如稳定、限力、对准），而不是机器独立完成一步。时间未知。

### Gaps
- 自动持镜（内镜自动跟随）在 da Vinci 上是否已放行：未查到。
- SureForm 吻合器「智能击发」的具体自动化程度：Q3 2026 电话会未提，本轮未查到一手说明。
- Case Insights 的使用量、续费率、单独收入：未查到（与仓库旧笔记的缺口相同）。数字化业务收入并入服务收入，无单列。
- 「受监督的自主」「增强灵巧度」任何一项的 FDA 申报计划或时间：未查到，公司明确没给。
- 抓取结果里有一句 Rosa 的「surpassing 200,000 cumulative da Vinci procedures」，对象不明（可能是某个子平台或某类器械），未核对上下文，不引用为结论。
- 2026 投资者日是否有更具体的自主路线图：未查到。

## 2. Medtronic、Johnson & Johnson、Stryker、Zimmer Biomet、Globus、Smith+Nephew

### Takeaway
软组织这边（Hugo、Ottava）2026 年的 AI 都停在「数据平台 + 术中提示」，没有任何机器执行的步骤；骨科这边机器按术前规划限定切割边界早已量产（Mako 累计 250 多万台），而 **Zimmer Biomet 在 2026-11-16 向 FDA 递交了全自主版 Monogram 膝关节机器人的 510(k)**，是大型上市公司里第一份「机器自己切骨、医生脚踏启动」的申报，目标 2027 年上市。

### Cited Findings

**Medtronic（Hugo / Touch Surgery）**
- [KNOWN, HIGH] 2026-07-21 发布 Touch Surgery Aide：手术室内的 AI 计算平台，可在术中实时处理视频与过程数据、同时跑多个 AI 应用，底层用 NVIDIA 的 Holoscan、CUDA、TensorRT。首个应用 Instrument Exit Point 已获 FDA 放行：器械移出镜头视野时给视觉提示。公司用语是「越来越自动化的支持」，计划以后扩到腹腔镜手术，未给日期。— 一手 [Medtronic 新闻稿](https://news.medtronic.com/2026-07-21-A-new-era-for-surgery-with-real-time-AI-Medtronic-to-unveil-Touch-Surgery-TM-Aide,-the-next-generation-compute-platform-for-the-operating-room-at-Society-of-Robotic-Surgery-2026)；二手 [MedTech Dive](https://www.medtechdive.com/news/medtronic-adds-real-time-ai-to-hugo-robot/)
- [KNOWN, HIGH] Touch Surgery 生态在全球 1,500 多间手术室使用（术前规划、培训、术中远程带教、术后分析）。— 二手 [MedTech Dive](https://www.medtechdive.com/news/medtronic-adds-real-time-ai-to-hugo-robot/)
- [KNOWN, HIGH] Hugo 美国适应症进度（泌尿 2025-12、普外 2026-11-17、妇科已申报未见获批）见仓库旧笔记 `competition_moat.md` 第 12–18 行，此处不重复。

**Johnson & Johnson（Ottava / Monarch / Polyphonic）**
- [KNOWN, HIGH] 2026-12-03 J&J 宣布 Monarch 泌尿平台在美国上市，首批商业病例在 UCI Health 完成；首个应用是肾结石手术，计划扩到整个腔内泌尿。— 一手 [J&J 新闻稿](https://www.jnj.com/media-center/press-releases/johnson-johnson-launches-monarch-platform-for-urology-in-the-u-s-first-commercial-cases-completed)；二手 [Urology Times 2026-12-07](https://www.urologytimes.com/view/monarch-robotic-platform-launches-in-the-us-for-kidney-stone-procedures)
- [KNOWN, HIGH] J&J 用 NVIDIA Isaac for Healthcare 做 AI 仿真来开发 Monarch 泌尿平台（虚拟手术室、术前摆位演练）；NVIDIA 2026 年 GTC 新闻稿称 J&J 用 Isaac Sim 和 Cosmos 的后训练流程来训练和验证 Monarch 泌尿平台的系统。— 一手 [J&J 新闻稿](https://jnj.com/media-center/press-releases/johnson-johnson-to-advance-robotics-development-with-nvidia-isaac-for-healthcare)；一手 [NVIDIA 新闻稿](https://nvidianews.nvidia.com/news/nvidia-and-global-robotics-leaders-take-physical-ai-to-the-real-world)
- [KNOWN, MED] Polyphonic for Ottava：云端视频库，术后可看同步的病例视频、指标和机器人数据。2026-05 宣布与阿布扎比卫生部、AWS、NVIDIA 部署 Polyphonic，每台手术进入一个结构化匿名数据集，作为手术 AI 开发的「获批数据源」。Polyphonic AI Fund（2025-06 启动，NVIDIA 与 AWS 在评审委员会）已有 2026 年度获奖名单。— 二手·搜索摘要 [J&J Polyphonic for Ottava 页](https://www.jnjmedtech.com/en-US/products/digital/polyphonic-digital-ecosystem/ottava/)；[BusinessWire 2026-05-21](https://www.businesswire.com/news/home/20260521559549/en)；[J&J 2026 awardees](https://www.jnj.com/innovation/ai-surgery-innovations-polyphonic-fund-2026-awardees/)
- [KNOWN, HIGH] Ottava 获批与首装时间线见仓库旧笔记 `competition_moat.md` 第 20–23 行。

**Stryker（Mako）**
- [KNOWN, HIGH] 截至 2026-07-16 新闻稿：Mako 累计 250 多万台手术、47 个国家；手持式 Mako RPS（全膝）2026 年初有限上市、7 月美国全面上市。— 一手 [Stryker 新闻稿](https://www.stryker.com/us/en/about/news/2026/stryker-expands-mako-robotics-portfolio.html)
- [KNOWN, MED] 装机在 2026 年初超过 3,000 台；Mako 4 上计划 2026 年中推出翻修髋、脊柱、肩关节应用。— 二手 [Citeline](https://insights.citeline.com/medtech-insight/business/strategy/stryker-taps-ascs-with-mako-rps-as-mako-4-drives-record-robot-installations-MTS3GZM6P5GE7DZZAKYJO77ASM)；二手 [Finviz/Zacks](https://finviz.com/news/293738/syk-stock-gains-as-q4-earnings-sales-beat-on-strong-mako-adoption)
- [KNOWN, MED] Q3 2026：公司净销售 65 亿美元、有机增长 7.7%，骨科 29 亿美元（+5.7%）；全年有机增长指引下调到 6.5–7.0%。管理层称网络安全事件和 7 月 SAP 上线干扰了 Mako RPS 等的商业执行；美国 OrthoTec（Mako 与电动工具带动）增长 18%。— 一手·转载 [新闻稿 via Morningstar](https://www.morningstar.com/news/globe-newswire/9856339/stryker-reports-third-quarter-2026-operating-results)；二手·搜索摘要 [Zacks](https://zacks.com/stock/news/3019663/syk-q3-earnings-call-highlights-softer-demand-and-revised-outlook)；[MDDI](https://www.mddionline.com/orthopedic/stryker-s-ortho-slowdown-forces-a-reset-on-2026-expectations)

**Zimmer Biomet（ROSA / Monogram）**
- [KNOWN, HIGH] Zimmer 2025 年以约 1.77 亿美元收购 Monogram Technologies。收购时机器人是半自主的全膝置换系统；Monogram 在开发全自主版：免手持、脚踏启动。— 二手 [MedTech Dive 2026-11-20](https://www.medtechdive.com/news/zimmer-submits-monogram-robot-to-fda/875347/)
- [KNOWN, HIGH] 公司发言人确认已为自主版 Monogram 递交 510(k)；CEO Ivan Tornos 在投资者会议上说是「周一」递交（Becker's 报道为 2026-11-16 递交、11-19 在 Jefferies 伦敦会议披露）。Tornos 希望 2027 年获批，比原计划 2028 年提前；他说 510(k) 是 90 天审评，但「不意外会和 FDA 来回几轮，因为这是全新的技术」。— 同上；二手 [Becker's](https://www.beckersspine.com/?p=78914)；二手 [MDDI](https://www.mddionline.com/robotics/zimmer-biomet-files-510-k-for-monogram-robot-after-ceo-dodges-friday-the-13th)
- [KNOWN, MED] Tornos 称临床试验零安全事件，机器人加快了备骨和术前标志点采集（公司口径，文章未给试验地点与例数）。Stifel 会议上两名骨科医生认为有潜力明显省时、减少器械托盘、提高精度，自动切骨还能减轻医生体力负担（分析师 Rick Wise 的研究纪要转述）。— 二手 [MedTech Dive](https://www.medtechdive.com/news/zimmer-submits-monogram-robot-to-fda/875347/)
- [KNOWN, MED] 半自主的 mBôS 已于 2025-03 获 FDA 放行（AI 导航、全膝）；计划 2027 年初配 Persona 膝关节假体上市。Monogram 与 ROSA 的差别之一是可用 CT 影像。— 二手·搜索摘要 [MedTech Dive 收购背景](https://www.medtechdive.com/news/zimmer-why-acquire-monogram-robotics/753204/)；同上 MedTech Dive 2026-11-20

**Globus Medical**
- [KNOWN, MED] Q3 2026：Enabling Technologies（机器人与导航）收入 3,490 万美元，同比 +24%，来自更多一次性卖断和服务收入；部署的机器人与导航台数（卖、租合计）同比 +73%。全公司净销售 7.637 亿美元（−0.7%）。FDA 在该季关闭了 2024-07 针对 ExcelsiusGPS 的警告信。— 一手·转载/二手·搜索摘要 [新闻稿 via Finviz](https://finviz.com/news/417606/globus-medical-reports-third-quarter-2026-results-and-announces-a-500-million-increase-to-the-share-repurchase-program)；[StockStory](https://stockstory.org/us/stocks/nyse/gmed/news/earnings-call/gmed-q3-2026-deep-dive-product-launch-delays-and-nevro-drag-outlook-margin-improvement-offsets)
- [KNOWN, MED] 2025 全年 Enabling Technologies 收入 1.41 亿美元（2023 年为 1.54 亿）；公司把这块业务转向租赁；不预期关节置换机器人 ExcelsiusFlex 在 2026 年贡献大额收入。— 二手·搜索摘要 [OrthoWorld](https://www.orthoworld.com/globus-expects-durable-above-market-growth-post-ma-phase/)；[Zacks](https://www.zacks.com/stock/news/2929060/gmed-s-robotics-leasing-shift-could-build-recurring-revenue)

**Smith+Nephew**
- [KNOWN, HIGH] Q3 2026 交易更新（2026-11-04）：收入 15.51 亿美元（+3.4%）；CORI 在两位数增长产品名单里；全年基础收入增长下调到约 3%。新膝关节 LANDMARK 为发挥 CORI 能力而设计，骨水泥版计划 2027 Q2 上市；CORI Hip 与 CORI Hip Impactor 计划 2027 Q1、Q3 上市。— 一手 [RNS via Investegate](https://www.investegate.co.uk/announcement/rns/smith-nephew--sn./smith-nephew-third-quarter-2026-trading-update/9856829)

### Inferences
- [COMPUTED, HIGH] Globus 机器人与导航占 Q3 收入约 4.6%（34.9 ÷ 763.7）。
- [INFERRED, MED] 等级判断（论文未评）：Hugo、Ottava = 1 级；Mako、ROSA 膝、CORI、Velys、ExcelsiusGPS = 1 级偏上（医生手持或推动工具，机器只限定边界或摆好导向器，不自己切）；mBôS 半自主版 = 2 级；全自主版 Monogram 若获批 = 2–3 级，与 Think Surgical TSolution One 同类。
- [INFERRED, MED] 骨科「边界限定」在商业上早已成立，但它卖的是**精度和假体拉动**，不是省人：医生仍全程握着锯。Monogram 自主版是第一份把「握锯」这一步也交出去的大公司申报，FDA 用 510(k) 路径还是要求更多数据，是 2027 年最值得盯的监管样本。
- [INFERRED, MED] Medtronic 和 J&J 的 NVIDIA 合作目前都落在仿真、术中视频推理和数据平台，没有一条指向已申报的自主动作。「物理 AI」在这两家 2026 年的公开材料里是开发工具，不是产品功能。
- [INFERRED, LOW] Monarch 泌尿的肾结石手术里有机器人辅助的经皮穿刺对准和碎石抽吸控制，可能含 2 级成分；本轮没有读到一手技术说明，不下结论。

### Gaps
- Hugo、Ottava 美国装机数与手术量：未披露（同旧笔记）。Medtronic FY27 Q2 电话会关于 Hugo 的原话：本轮未查到。
- Medtronic、J&J 管理层关于「自主」的时间表原话：未查到。
- Stryker 不单列 Mako 收入；Q3 2026 的 Mako 装机数、机器人膝/髋渗透率：未查到（逐字稿未打开）。
- Zimmer 不单列 ROSA 收入与装机；Monogram 试验的地点、例数、终点：未查到（训练记忆里是印度的多中心试验，未联网核实，不作为事实）。
- Monogram 收购的每股价格与或有价值权条款：未核对。
- Smith+Nephew CORI 装机数：未查到。
- J&J Velys（膝关节、脊柱）2026 年进展：未检索。
- 以下为训练记忆、本轮未联网核实，仅供写作者判断是否需要补查：Mako 的 AccuStop 触觉边界是医生握持锯片、机器在规划边界外锁停 [KNOWN-训练记忆, HIGH]；Medtronic Mazor、Globus ExcelsiusGPS 是机械臂自动移到规划的钉道位置并保持，医生自己钻孔置钉 [KNOWN-训练记忆, HIGH]。

## 3. Procept BioRobotics（PRCT）：是不是商业化程度最高的「自主执行」案例

### Takeaway
按「机器执行组织切除、已规模化收费」这个口径，Aquablation 是上市公司里量最大的：2026 年美国手术指引 5.4–5.6 万台、收入指引 3.9–4.1 亿美元，且公司是纯粹靠这一个术式吃饭。但它在学术评级里只是 2 级（医生画治疗图，机器照图切），不是 3 级；论手术累计量，骨科的 Mako（250 多万台，1 级）大得多。

### Cited Findings
- [KNOWN, HIGH] AquaBeam 在 LASR 中被评为 2 级：治疗图建好后，由机器控制的水刀完成前列腺组织切除。— 一手 [Lee et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11053143/)
- [KNOWN, HIGH] Q3 2026（截至 9/30）：总收入 9,830 万美元（+18%）；美国收入 8,580 万美元，其中系统与租赁 2,470 万（同比持平）、手柄与耗材 5,390 万（+21%）、服务 730 万；国际 1,250 万（+32%）。美国手术 13,400 多台（约 +22%）。美国装机 858 台（Q2 末 816 台）；当季交付 62 台 HYDROS，其中 20 台是置换，新机美国均价约 49.5 万美元。毛利率 66%，净亏损 2,650 万美元，现金约 2.214 亿美元。— 一手 [SEC 8-K 附件](https://www.sec.gov/Archives/edgar/data/0001588978/000158897826000036/prct_q32026earningsrelease.htm)
- [KNOWN, HIGH] 2026 全年指引（重申）：收入 3.9–4.1 亿美元（+27% 到 +33%），美国手术 5.4–5.6 万台（+25% 到 +29%），毛利率约 65%，调整后 EBITDA 亏损 3,000–3,500 万美元。— 同上
- [KNOWN, HIGH] 新闻稿把 HYDROS 称为「唯一由 AI 驱动、提供 Aquablation 治疗的机器人技术」。WATER IV（Aquablation 对比根治性前列腺切除、用于前列腺癌的随机试验）数据预计 2027 上半年。— 同上
- [KNOWN, MED] 第三方点评：Q3 收入比一致预期低约 1.8%；美国手术量环比基本持平（Q2 约 13,100 台）；总收入增速逐季放缓；重申的全年指引要求 Q4 明显加速。— 二手 [Earnings Whispers via Finviz](https://finviz.com/news/416366/procept-biorobotics-misses-as-us-procedures-stall-sequentially-leaving-a-steep-fourth-quarter-to-carry-its-reaffirmed-guidance)

### Inferences
- [COMPUTED, HIGH] 美国每台手术的手柄与耗材收入约 4,020 美元（5,390 万 ÷ 13,400）。
- [COMPUTED, MED] 由指引增速反推 2025 年：收入约 3.07–3.08 亿美元（390÷1.27；410÷1.33），美国手术约 4.3 万台（54,000÷1.25；56,000÷1.29）。
- [COMPUTED, MED] 美国每台装机年化约 63 台手术（13,400×4 ÷ 858），即每台机器每周一台多一点，利用率很低。
- [INFERRED, MED] Aquablation 是「医生规划 + 机器执行切除」这一模式里**唯一一家收入几乎全部来自该自主步骤的上市公司**，所以它是观察「机器执行能不能卖出溢价、能不能让医院多做手术」最干净的样本。它的短板也清楚：还在亏损、手术量环比停滞、单机利用率低。
- [INFERRED, LOW] HYDROS 的 AI 规划（自动识别解剖并建议治疗轮廓）如果算作「机器提出针对病人的方案、医生修改确认」，按定义接近 3 级；论文只评了上一代 AquaBeam。

### Gaps
- HYDROS 的 FirstAssist AI 具体自动化了哪些规划步骤、医生修改率：本轮未查到一手说明（新闻稿只写「AI 驱动」）。
- 切除后的止血（电凝）仍由医生手动完成这一点来自训练记忆，未联网核实。
- 累计 Aquablation 手术总量、2025 年实际收入与手术数（上面是反推值）：未直接查到。
- Aquablation 相对 TURP/HoLEP 的手术时间与周转对比的 2026 年数据：未检索。

## 4. 其它上市小公司：谁有真实收入

### Takeaway
有成规模收入的只有 SS Innovations（印度，2026 上半年 2,500 万美元）和 Stereotaxis（季度约 900 万美元）；Microbot 单季 7.2 万美元，Vicarious 还没有产品。这几家的卖点是低价或远程操控，没有一家已上市产品含机器自主执行的手术步骤（Stereotaxis 的磁导航有部分自动化导管移动，本轮未核实）。

### Cited Findings
- [KNOWN, MED] SS Innovations（SSII，SSi Mantra）：Q2 2026 收入 1,390 万美元（+39.4%）；上半年 2,500 万美元（+65.6%）。Q2 新装机数来源冲突：一处 30 台（+30.4%），另一处表格为 38 台。Q1 2026 收入 1,110 万美元，并在印尼、菲律宾获远程手术监管批准。公司预计 FDA 在 2027 Q1 末前完成对 SSi Mantra 510(k) 的审评。— 二手·搜索摘要 [Q2 新闻稿 via Barchart](https://www.barchart.com/story/news/3828715/ss-innovations-reports-second-quarter-2026-financial-results)；[Q1 新闻稿 via Finviz](https://finviz.com/news/353912/ss-innovations-reports-first-quarter-2026-financial-results)
- [KNOWN, LOW] SSII Q3 2026：每股亏损 3 美分（上年同期 2 美分），当季卖出 11 台，财报后股价跌约 24%；管理层把收入下降部分归因于转向对医院集团和政府卫生机构的多台打包销售。仅 Zacks 一处来源，原文抓取失败，收入数未取得。— 二手·搜索摘要 [Zacks](https://www.zacks.com/stock/news/3034095/ssi-stock-declines-24-as-q3-loss-widens-year-over-year)
- [KNOWN, MED] Stereotaxis（STXS）Q3 2026（2026-11-10 发布）：系统收入 300 万美元（上年 190 万），经常性收入 590 万美元（同比 +6%，环比 −4%）；同时宣布最高 2,400 万美元可转债融资，首期 1,200 万。— 一手·转载 [GlobeNewswire via Morningstar](https://www.morningstar.com/news/globe-newswire/9874751/stereotaxis-reports-2026-third-quarter-financial-results-business-updates)
- [KNOWN, MED] Microbot Medical（MBOT，LIBERTY 一次性外周血管介入机器人，已获 FDA 放行，远程操作）：Q3 2026 收入 7.2 万美元（Q2 为 24.1 万）；手术量环比 +44%；客户 12 家（6 月末 10 家）；现金约 6,200 万美元；毛利为负。— 二手 [Finviz](https://finviz.com/news/423309/microbot-medical-reports-q3-revenue-of-72000-as-liberty-system-procedure-volumes-rise-44)
- [KNOWN, MED] Vicarious Surgical（RBOT）：无上市产品。2026 年现金消耗指引先定约 3,500 万美元，2026-03 下调到约 1,900 万；目标 2026 年底设计冻结；2025-12 完成一次活体猪实验。2025-12 新闻稿写纽交所 RBOT，2026-03 新闻稿写 OTCID: RBOT。— 一手 [BusinessWire 2026-03-06](https://www.businesswire.com/news/home/20260306148650/en/)；[BusinessWire 2025-12-15](https://www.businesswire.com/news/home/20251215000624/en/)
- [KNOWN, HIGH] Asensus 的 Senhance 在 LASR 中是 2 级，自动化的是持镜：自动镜头控制与眼动控镜。— 一手 [Lee et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11053143/)
- [KNOWN, HIGH] CorPath GRX（Corindus，西门子医疗旗下）是 2 级：一组自动化的导丝、导管操作动作。— 同上

### Inferences
- [COMPUTED, MED] Stereotaxis Q3 2026 合计收入约 890 万美元（300 万 + 590 万）。
- [INFERRED, MED] Vicarious 从纽交所转到场外交易（两份新闻稿的代码前缀不同），具体退市日期未核实。
- [INFERRED, MED] 小公司里唯一「自动持镜」已放行并卖过的是 Senhance，而它的母公司 Asensus 已被 Karl Storz 私有化，不再是可投资的上市标的。持镜这一最简单的重复动作，目前没有一家独立上市公司靠它拿到像样收入。
- [INFERRED, LOW] SSII 的增长靠价格和印度本土市场，自主化不是它的卖点；它的远程手术批准（印尼、菲律宾）走在 Intuitive 前面，但那是遥控距离变长，不是机器自主。

### Gaps
- Asensus 被 Karl Storz 收购的时间、价格，以及 Luna 系统 2026 年进展：本轮搜索无结果（训练记忆：2024 年完成、每股 0.35 美元，未联网核实）。
- Monteris（NeuroBlate 激光消融）：未检索到；训练记忆里它是非上市公司，未核实。
- Stereotaxis 磁导航的自动化功能细节与 2026 年新系统（MAGiC、GenesisX）状态：未检索。
- SSII Q3 2026 收入、累计装机与手术数：未取得一手数字。
- Moon Surgical（Maestro，持镜与牵拉，非上市）、CMR Surgical（非上市）：搜索无结果，未覆盖。
- 中国、韩国上市公司（微创机器人、天智航、Curexo 等）：不在本轮范围，未检索。

## 5. 植发、牙科、眼科等细分：已商业化的机器自主步骤

### Takeaway
植发的 ARTAS 是学术评级里少数的 3 级系统，但它的母公司 Venus Concept 已在 2026-03 被私有化，不再上市；牙科的 Yomi 仍是「机器引导、医生钻」；眼科白内障机器人还在早期人体试验。这三个细分目前**没有一家可投资的美股上市纯标的**。

### Cited Findings
- [KNOWN, HIGH] ARTAS iX（Venus Concept）在 LASR 中是 3 级：图像引导逐个毛囊单位对准，以最佳角度提取。— 一手 [Lee et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11053143/)
- [KNOWN, MED] 2025-06 Venus Concept 签约把植发业务（ARTAS 与 NeoGraft）以 2,000 万美元现金卖给 Meta Healthcare Group，原定 2025 Q3 交割；Q3 2025 财报称植发收入下降、受待决出售延迟影响。— 二手 [RTTNews](https://www.rttnews.com/3545032/venus-concept-to-sell-venus-hair-business-to-meta-healthcare-for-20m-in-all-cash-deal.aspx)；[Q3 2025 新闻稿 via Barchart](https://www.barchart.com/story/news/36095127/venus-concept-announces-third-quarter-2025-financial-results)
- [KNOWN, MED] Venus Concept 的简式合并于 2026-03-30 完成，公司现由 Madryn 私有持有；该新闻稿的公司简介仍把 ARTAS iX 和 NeoGraft 列为自家产品。— 一手·转载 [Barchart](https://www.barchart.com/story/news/1090540/venus-concept-announces-completion-of-common-stock-sale-and-short-form-merger)
- [KNOWN, HIGH] Neocis Yomi S：FDA 510(k) 放行函日期 2025-10-28，定义为「计算机化机器人导航系统」，在种植牙的规划和手术阶段**辅助**医生；AI 功能包括自动标出牙神经等关键结构；可由一名医生用脚踏和触屏操作。截至 2026-01 报道，Yomi 平台累计完成 10 万多次备洞。Neocis 非上市。— 一手 [FDA K252376](https://www.accessdata.fda.gov/cdrh_docs/pdf25/K252376.pdf)；二手 [The Robot Report](https://www.therobotreport.com/neocis-yomi-platform-completes-over-100000-osteotomies/)；[MassDevice](https://www.massdevice.com/neocis-unveils-next-gen-ai-dental-robot/)
- [KNOWN, MED] 眼科：Horizon Surgical 的 Polaris 仍在研，2025 年在 10 名患者上完成首次机器人辅助白内障手术的首次人体研究，继续收集数据以备 FDA 申报；ForSight Robotics 2026-08 称其 JASPER 平台在早期临床中完成 26 名患者的白内障手术。两家均非上市。— 二手 [MedTech Dive](https://www.medtechdive.com/news/intuitive-AI-Ion-robot-Horizon-Surgical-cataract/802589/)；[The Robot Report](https://www.therobotreport.com/why-cataract-surgery-is-an-eye-opening-challenge-for-robots/)

### Inferences
- [INFERRED, MED] ARTAS 说明一件事：技术上到了 3 级并不等于生意成立。它的植发业务整体只卖 2,000 万美元，交割还拖延，母公司最终退市。自主等级和商业价值不是一回事。
- [INFERRED, MED] Yomi 按定义是 1 级偏上（触觉引导，医生自己推进钻头），与 Mako 同类。
- [INFERRED, LOW] 白内障手术里已经量产的「机器自动完成」步骤其实是飞秒激光（切口、撕囊、碎核），它不叫机器人，却是眼科里最接近 2 级的已商业化步骤；这条基于训练记忆，本轮未检索。

### Gaps
- ARTAS 出售给 Meta Healthcare Group 是否已交割：未查到交割公告，状态不明。
- Perceptive（全自动牙体预备机器人，非上市）2026 年进展与 FDA 状态：搜索无结果。
- 牙科、眼科里有无上市公司拥有已放行的 2 级以上机器人：未查到。
- 放疗（Accuray CyberKnife 按计划自动投照并追踪呼吸）严格说不属于手术，但它是「机器按规划自主执行」量产最久的例子；训练记忆，本轮未检索，是否纳入由写作者决定。

## 6. 「每台手术省 15–20 分钟能提升接诊能力」有没有实证

### Takeaway
手术室每分钟成本有可靠数字（加州口径约 36–37 美元/分钟），但「省下的分钟能变成多做一台」这一步缺乏实证支持：经典仿真研究的结论恰好相反，每台省十几二十分钟通常不足以在正常工作时间内多排一台，除非手术本身很短或同时压缩非手术时间。

### Cited Findings
- [KNOWN, HIGH] Childers 与 Maggard-Gibbons（JAMA Surgery 2018）：用加州 2014 财年医院财务数据，手术室时间平均成本 36–37 美元/分钟；其中直接成本 20–21 美元，工资福利占 13–14 美元。— 一手 [JAMA Surgery](https://jamanetwork.com/journals/jamasurgery/fullarticle/2673385)；[PMC](https://pmc.ncbi.nlm.nih.gov/articles/5875376)
- [KNOWN, HIGH] 作者本人提醒：拿「省的分钟 × 36 美元」当节省额会高估，因为间接成本、人员福利等不会因单台缩短而下降；更早的各研究估计在 7 到 100 多美元/分钟之间。— 二手（作者访谈）[AJMC](https://www.ajmc.com/view/what-are-the-implications-of-the-costs-of-operating-room-time)
- [KNOWN, MED] 1999 年计算机仿真研究（爱荷华大学 Dexter 团队条目）：要在正常工作时间内多排一台，每台需要缩短的时间很大。对 1–15 间手术室、平均手术时长 1、2、3 小时的科室，分别需要缩短 30–39 分钟、79–110 分钟、105–206 分钟；结论是增加台数靠改进排程比靠缩短每台时长更可行。— 一手条目 [Univ. of Iowa 文献库](https://iro.uiowa.edu/esploro/outputs/journalArticle/Decrease-in-case-duration-required-to/9983983625102771)；二手摘要 [Stanford Health Care](https://stanfordhealthcare.org/publications/307/307435.html)
- [KNOWN, LOW] 搜索摘要中的另两条：一篇周转时间综述认为可实现的台间时间压缩太小，不足以在正常时段多做手术；一项关节置换「并行流程」研究把每台非手术时间减少 36 分钟（约 50%），每间手术室每天的关节置换从 2.6 台升到 3.4 台。具体对应哪条 URL 未逐一核对。— 二手·搜索摘要 [Anesthesiology 2005](https://asa2.silverchair.com/anesthesiology/article-pdf/103/2/401/358758/0000542-200508000-00024.pdf)；[Anesthesiology 2008](https://asa2.silverchair.com/anesthesiology/article-pdf/109/1/25/655865/0000542-200807000-00007.pdf)

### Inferences
- [COMPUTED, HIGH] 按 36–37 美元/分钟，省 15–20 分钟的**账面**成本是 540–740 美元/台；按只算直接成本的 20–21 美元，是 300–420 美元/台。这是上限，实际可兑现的更少（Childers 的提醒）。
- [INFERRED, MED] 「省 15–20 分钟 → 多做一台」只在两种条件下成立：手术本身约 1 小时以内且一天排很多台（按 Dexter 的数，1 小时手术要每台省 30–39 分钟才够，15–20 分钟仍差一截），或者省的是可叠加的非手术时间（周转、麻醉并行）。对平均 2–3 小时的多孔腔镜手术，单靠自动化某一步省 15–20 分钟，换不出一台。
- [INFERRED, MED] 所以这句话最站得住的场景是短平快的高频术式：全膝置换（机器切骨）、前列腺增生水刀、白内障、植发。这也正是第 0 节里自主等级已经做到 2–3 级的那几类。对 Intuitive 的疝、胆囊（约 1 小时级）有一定意义，对前列腺癌根治、结直肠意义小。
- [INFERRED, LOW] 机器自主执行的经济价值更可能体现在**人**而不是**分钟**上：减少床旁助手、降低医生体力负担（Stifel 会上骨科医生的说法）、让一名医生可同时监督，而不是直接多排一台。这点没有量化数据。

### Gaps
- 没有查到任何一项研究直接测量「手术机器人的某个自动化功能省了多少分钟、医院因此多做了多少台」。这是整个论点里最缺的一块实证。
- Intuitive 称 dV5 利用率比 Xi 高约 11%（二手 [MedTech Dive](https://www.medtechdive.com/news/Intuitive-Q4-general-surgery-acute-care-da-Vinci-robot-2026-outlook/809847/)），但这是装机利用率，不是单台时长或周转的对照研究，且不能归因到自动化功能。
- Childers 的数字是 2014 财年加州口径，未查到 2024–2026 年的更新估计；按通胀调整后的现值未计算。
- Dexter 1999 论文的原文未打开，数字来自搜索摘要与斯坦福摘要页，作者归属是按文献库条目推定。
