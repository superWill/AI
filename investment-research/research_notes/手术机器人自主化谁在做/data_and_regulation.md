# 手术机器人自主化的两个卡点：训练数据，监管 / 责任 / 支付（截至 2026-12-18）

标注口径：`[KNOWN]` = 有来源可查的事实（附 URL）；`[COMPUTED]` = 我由来源数字算出；`[INFERRED]` = 我的推断；`[GUESS]` = 无依据猜测。置信度 HIGH ≥80% / MED 50–80% / LOW 20–50%。
来源层级：「一手·已读原文」= 我直接读了原始文件；「一手·经摘要」= 原始来源，但我只看到抓取工具的摘要；「二手」= 行业媒体、律所、聚合站。凡「经摘要」「二手」的数字，引用前应回原文核对。
训练记忆里有、但本次没有联网核到的内容，一律放在各节「Gaps」，不当事实用。

## 1. 数据：为什么机器人不能只看手术视频学会做手术；谁手里有可用的数据

### Takeaway
视频只含「看到了什么」，不含「手怎么动、用了多大力、结果好不好」；目前最大的公开机器人手术数据集 Open-H-Embodiment 只有约 770 小时，几乎没有力信号，没有临床结果标注，用它训练的模型在离体组织上剪切类子任务成功率只有 20–30%。带运动学的临床数据集中在机器人厂商手里（Open-H 里 65% 的时长来自 CMR Surgical 一家），医院对「用自己的录像训练出的模型」有什么权利，目前没有定论。

### Cited Findings

**三类数据各能训练什么**
- [KNOWN·HIGH] Open-H-Embodiment 论文把数据定义为「视频 + 运动学 + 语言标注」三者同步；每个子数据集都有视频配运动学，但力数据只有一个超声子数据集（TUM CAMP SonATA）提供。也就是说，目前最大的公开数据集基本不含力信号。一手·经摘要 — [arXiv 2604.21017v2](https://arxiv.org/html/2604.21017v2)
- [KNOWN·HIGH] 同一论文作者自述的局限：评测只在假体和离体组织上做，没有活体；策略无法检测或应对组织撕裂、器械故障、患者移动等意外；长任务序列误差累积；精细接触和剪切子任务表现差（剪切步骤只有 20–30%）；数据几乎全是成功示范，缺少器械状态、接触事件、失败模式的标注；在人身上用之前需要有监管监督的动物实验。一手·经摘要 — [arXiv 2604.21017v2](https://arxiv.org/html/2604.21017v2)
- [KNOWN·MED] 同一论文未说明数据是否含患者临床结果；只提到约 205 小时 Versius 数据有手术阶段、手势这类过程标注。一手·经摘要 — [arXiv 2604.21017v2](https://arxiv.org/html/2604.21017v2)
- [KNOWN·HIGH] 只用图像加语言标注做模仿学习是可行的，但需要在机器人上采集的示范：SRT-H（Johns Hopkins / Stanford，Science Robotics 2025-07-09，DOI 10.1126/scirobotics.adt5254）只用 RGB 图像配语言标注训练，在 8 个离体猪胆囊上完成「夹闭并剪断胆囊管和胆囊动脉」步骤，成功率 100%；项目页称训练用了约 18,000 条示范、30 多个猪胆囊。这些示范是在机器人上采的，不是从外科录像里来的。一手·经摘要 — [arXiv 2505.10251](https://arxiv.org/abs/2505.10251)；[JHU Hub](https://hub.jhu.edu/2025/07/09/robot-performs-first-realistic-surgery-without-human-help)；[项目页](https://h-surgical-robot-transformer.github.io)
- [KNOWN·MED] NVIDIA 自己的表述：医疗机器人「不能依赖互联网规模的数据采集或无限的真实世界试验」，模仿学习「在数据分布边缘必然遇到平台期」。一手·经摘要（厂商材料）— [NVIDIA Isaac for Healthcare](https://developer.nvidia.com/isaac-for-healthcare)
- [KNOWN·HIGH] FDA 2026-11 讨论稿把这一点写成监管风险：基于 AI/ML 的自主系统「遇到训练数据范围之外的术中情况时可能表现不可预测」；训练数据若不代表目标人群，性能可能在患者亚组间有差异；性能可能随临床环境、患者人群或设备配置变化而退化。一手·已读原文（第 10 页）— [FDA 讨论稿 PDF](https://www.fda.gov/media/196129/download)

**公开数据集规模**
- [KNOWN·HIGH] Open-H-Embodiment（v2 论文）：770 小时、119 个数据集、124,019 个片段、20 个机器人平台、33 个任务族、49 个以上机构，CC-BY-4.0，放在 Hugging Face。不同版本数字有出入：v1 论文写 780 小时，较早的数据集说明写 750 小时。一手·经摘要 — [arXiv 2604.21017v2](https://arxiv.org/html/2604.21017v2)；[v1](https://arxiv.org/html/2604.21017v1)；[Hugging Face README](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Open-H-Embodiment/blob/main/README.md)
- [KNOWN·HIGH] Open-H 按时长的构成：临床人体手术 499 小时（约 65%，主要是 CMR Surgical Versius 数据）、台架和假体 119 小时、数字仿真 84 小时、离体 65 小时、活体（动物）3 小时。一手·经摘要 — [arXiv 2604.21017v2](https://arxiv.org/html/2604.21017v2)
- [COMPUTED·HIGH] 499 + 119 + 84 + 65 + 3 = 770 小时，与总数一致；除 Versius 临床数据外，其余全部来源合计 271 小时。
- [KNOWN·HIGH] 该论文称此前的手术机器人数据集各自约 3–20 小时、且都是单一平台。一手·经摘要 — [arXiv 2604.21017v2](https://arxiv.org/html/2604.21017v2)
- [KNOWN·MED] SurgVU（Intuitive 主办的机器人手术训练课录像）：论文称 280 段视频、155 次训练课、「超过 840 小时」、60 帧/秒、720p，标注 8 个训练任务和器械标签；是受控训练环境，不是临床手术；只有视频，未见运动学。论文内部数字不自洽：同文又称约 1,800 万帧。一手·经摘要 — [arXiv 2501.09209](https://arxiv.org/abs/2501.09209)
- [COMPUTED·HIGH] 1,800 万帧 ÷ 60 帧/秒 ÷ 3600 ≈ 83 小时，与「840 小时」差一个数量级；两者必有一个有误（或帧数是抽帧后的），引用前要看实际发布文件。
- [KNOWN·MED] 2026 年的预印本（未经同行评议）：Surg-3M（感知类数据集和基础模型，arXiv 2503.19740）；SurgΣ（NUS / CUHK 等，2026-03，含 SurgVLM、Surg-R1、Cosmos-H-Surgical 等）；基本动作识别基础模型（arXiv 2603.12787）。一手·经摘要 — [arXiv 2503.19740](https://arxiv.org/html/2503.19740v2)；[arXiv 2603.16822](https://arxiv.org/html/2603.16822v1)；[arXiv 2603.12787](https://arxiv.org/abs/2603.12787)

**2025–2026 手术基础模型 / 自主手术论文的结论**
- [KNOWN·HIGH] GR00T-H（NVIDIA，在 Open-H 上后训练的视觉-语言-动作模型）：端到端完成 SutureBot 缝合任务 5/20 次（25%），对照的 ACT、GR00T-N1.6、LingBot-VA 均为 0/20；29 个子任务的离体缝合序列平均成功率 64%（n=290）；分布外三任务平均 54%（GR00T-N1.6 为 30%，ACT 为 5%）。模型卡称后训练子集为 601 小时。一手·经摘要 — [arXiv 2604.21017v2](https://arxiv.org/html/2604.21017v2)；[GR00T-H 模型卡](https://huggingface.co/nvidia/GR00T-H-N1.7)
- [KNOWN·MED] SharpSurg（arXiv 2612.09684，2026-12-06 提交，预印本）：在商用图迈（Toumai）多臂机器人上，对 3 头训练中未见过的活猪完成 25 个子任务的腹腔镜胆囊切除全流程；41 次术中异常中自主恢复 36 次，另 5 次主动请外科医生接管；活体数据占训练集不到 2%。样本只有 3 例、单一术式、未经同行评议。一手·经摘要 — [arXiv 2612.09684](https://arxiv.org/abs/2612.09684)
- [KNOWN·HIGH] SRT-H 团队自己的定位是「步骤级」演示，下一步才是扩到更多术式和完整手术。一手·经摘要 — [JHU Hub](https://hub.jhu.edu/2025/07/09/robot-performs-first-realistic-surgery-without-human-help)

**仿真与合成数据**
- [KNOWN·MED] NVIDIA Isaac for Healthcare 的构成：物理传感器仿真、预训练模型、超声和手术自动化参考工作流、合成数据工具（MAISI、Cosmos）、仿真资产库；其手术仿真模块仍是「抢先体验」，未正式发布。一手·经摘要（厂商材料）— [NVIDIA Isaac for Healthcare](https://developer.nvidia.com/isaac-for-healthcare)
- [KNOWN·HIGH] Cosmos-H-Surgical-Simulator（20 亿参数、以动作为条件的世界模型，覆盖 9 个平台）只做了开环评测，报告的是逐帧 L1 和 SSIM，没有报告任务成功率；台架场景比含组织的场景稳定；作者承认像素指标反映不了手术相关的质量。一手·经摘要 — [arXiv 2604.21017v2](https://arxiv.org/html/2604.21017v2)
- [KNOWN·MED] NVIDIA 称有策略「完全在数字孪生中训练」后部署到实体 dVRK（Johns Hopkins / Stanford 合作），但该文未给出定量的迁移结果。CMR Surgical 和 Cambridge Consultants 据称在用 Cosmos-H-Dreams 学习软组织交互。一手·经摘要（厂商材料）— [NVIDIA 博客](https://developer.nvidia.com/blog/introducing-nvidia-isaac-for-healthcare-an-ai-powered-medical-robotics-development-platform)；[arXiv 2608.24199](https://arxiv.org/pdf/2608.24199)

**谁拥有数据；厂商条款**
- [KNOWN·HIGH] 2026-12-08《美国外科医师学会杂志》观点文章（Moris、Page、Pappas，doi:10.1097/XCS.0000000000002319）：公司可能控制用手术视频和患者结果训练出的 AI 模型，而贡献数据的外科医生、患者、医院对检查或验证这些模型的权利不确定；医院即使保留了自己交出去的全部录像，换厂商后也可能失去「部分由自己经验训练出来的工具」。文章未点名任何公司。建议五条：合同写明录像可否用于训练、模型可否转让、医院如何用自己的病例评估；开发者披露训练所用术式、人群和场景；学会建共享测试集；外科医生和患者参与监督；医院能以通用格式导出数据。一手·经摘要（学会新闻稿）— [ACS 新闻稿](https://www.facs.org/media-center/press-releases/2026/who-controls-what-ai-learns-from-surgery-surgeons-call-for-shared-oversight/)
- [KNOWN·MED] Intuitive《2025 企业影响报告》称公司每天从 1,000 多例手术接收数据。一手·经摘要（公司报告）— [Intuitive 2025 Corporate Impact Report](https://www.intuitive.com/en-us/-/media/ISI/Intuitive/Pdf/2025-Intuitive-Corporate-Impact-Report.pdf)
- [KNOWN·MED] Intuitive 2025 年末装机 11,106 台；其系统累计支持超过 2,000 万例手术。二手 — [Nasdaq 转载 Q4 新闻稿](https://www.nasdaq.com/press-release/intuitive-announces-fourth-quarter-earnings-2026-01-22)；[Healthcare Dive 2026-09-23](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)
- [KNOWN·MED] da Vinci 系统数据（运动学和事件）可经视觉塔背面的以太网口以 50 Hz 记录；研究者用的记录器（dVLogger）是 Intuitive 研究团队借出的；有研究的运动学数据取自「Intuitive 维护的在线数据库」；Intuitive 的 Case Insights 用系统数据、视频和运动学做术后分析。即运动学数据的出口在厂商手里。一手·经摘要 — [PMC8266176](https://pmc.ncbi.nlm.nih.gov/articles/PMC8266176)；[Springer s00464-023-10214-7](https://link.springer.com/doi/10.1007/s00464-023-10214-7)；[Intuitive da Vinci 5 产品页](https://www.intuitive.com/en-gb/products-and-services/da-vinci/5)
- [KNOWN·LOW] 法国一所大学的手术视频伦理页称，教学视频的权利「先属于患者，其次医疗机构，最后外科医生」。仅代表法国语境下一家机构的说法。二手 — [Université Paris 手术视频站](https://videos-chirurgicales.u-paris.fr/?p=1751)

**手术视频与数据公司**
- [KNOWN·MED] Caresyntax：2024-08 完成 1.8 亿美元 C 轮扩展（股权加成长债）；软件用于 3,500 多间手术室、3 万多名手术专业人员。二手 — [MassDevice](https://www.massdevice.com/caresyntax-raises-180m-ai-surgical-software/)；[The Robot Report](https://www.therobotreport.com/caresyntax-raises-180m-for-vendor-neutral-precision-platform/)
- [KNOWN·LOW] Theator：融资额各家说法冲突——CB Insights 记 4,506 万美元 / 5 轮，另一资料页称约 6,000–7,000 万美元，BioWorld 的一条 URL 标题含「155m」（我未读正文，口径不明）。同一资料页称已分析 60 万例以上手术、2026-06 与 Oracle Health 电子病历集成，均未经一手核实。聚合站 — [CB Insights](https://www.cbinsights.com/company/theator/financials)；[yespress](https://yespress.io/theator)；[BioWorld](https://www.bioworld.com/articles/503418-theator-scoops-up-155m-to-improve-surgical-performance)
- [KNOWN·LOW] Proximie：CB Insights 记累计融资 1.2 亿美元；2026-07 与 UC San Diego Health 签约覆盖全部 44 间手术室；2026-03 被 NVIDIA 列为其手术机器人平台早期采用者。聚合站，未一手核实 — [CB Insights](https://www.cbinsights.com/company/proximie)
- [KNOWN·MED] Medtronic Touch Surgery：2026-07-21 发布 Touch Surgery Aide 手术室计算平台；该生态用于全球 1,500 多间手术室；首个应用 Instrument Exit Point 获 FDA 许可，配 Hugo 使用；Medtronic 自己注明该生态「不用于指导手术或辅助诊断治疗」。一手·经摘要（公司新闻稿）— [Medtronic 新闻稿](https://news.medtronic.com/2026-07-21-A-new-era-for-surgery-with-real-time-ai-Medtronic-to-unveil-Touch-Surgery-TM-Aide,-the-next-generation-compute-platform-for-the-operating-room-at-Society-of-Robotic-Surgery-2026)

### Inferences
- [INFERRED·HIGH] 「只看视频学不会」有三层原因，都有上面的来源支撑：（1）视频没有动作标签，策略学习需要「图像→器械位姿 / 关节指令」的配对，这只有机器人自己记录得出；（2）几乎没有力信号，而作者自己报告表现最差的恰是接触和剪切；（3）数据几乎都是成功示范，没有失败和并发症，更没有术后结果，所以模型学到的是「像外科医生那样动」，不是「什么动作让病人更好」。
- [INFERRED·MED] 数据量级的对比：Intuitive 每天收 1,000 多例数据，而最大的公开数据集总共 770 小时。按每例 1–3 小时粗算，公开数据集的总量不到 Intuitive 一天的进量。每例时长是我的假设，不是来源数字；且「收到数据」不等于「有权拿来训练自主策略」，后者取决于与医院的合同，条款未查到。
- [INFERRED·MED] 有运动学的临床数据只能由机器人厂商产生，所以数据公司（Theator、Caresyntax、Proximie 这类）手里的主要是视频和手术室流程数据，适合做阶段识别、质控、排程，不直接够训练「会动手」的策略。这是从数据模态推出的，没有找到这些公司自己披露的数据构成。
- [INFERRED·MED] Open-H 里 65% 时长来自 CMR Surgical 一家，说明「开放」数据集的临床部分依赖少数二线厂商自愿贡献；最大的持有者 Intuitive 贡献的 SurgVU 是训练课录像，不含临床手术和运动学。

### Gaps
- Intuitive 与医院的数据条款原文（谁拥有视频和运动学、厂商可否用于训练、医院能否导出）：未查到。10-K 只查到泛泛的隐私和 AI 合规风险表述（经聚合站），未读 sec.gov 原文。
- JIGSAWS 的规模：本次未联网核到。训练记忆（未核实，不可当事实引用）：JHU 与 Intuitive 2014 年发布，3 个台架任务（缝合、打结、穿针）、8 名操作者、约百余次试验，含 76 维运动学。
- Surgical Safety Technologies（OR Black Box）、Activ Surgical 的规模、融资、2025–2026 现状：未查到（Activ 只查到 2020 年旧闻）。
- 各数据公司的收入、合同里对数据再许可的权利：未查到。
- 仿真到真实的独立第三方评测（非 NVIDIA 及其合作者）：未查到。
- 发表在 Nature Medicine / npj Digital Medicine 的 2025–2026 手术基础模型论文：本次搜索只出了 arXiv 预印本，未查到期刊版本。
- 「经临床结果标注」的机器人数据集：未查到任何公开的。

## 2. 监管：FDA 怎么批一个会自己动手的机器

### Takeaway
FDA 截至 2026-07 没有批准过任何远程遥操作或完全自主的机器人器械；已上市的「自主」都是医生划定范围后机器执行的有界步骤，走 510(k) 或 De Novo，没有一例走 PMA。2026 年下半年 FDA 连出三件事——9 月的 RASD 上市前申报指南草案（明确不覆盖独立完成大部分手术的自主机器人）、11 月的自主与远程遥操作讨论稿、12 月 2–3 日的公开研讨会——但都不是有约束力的规则，官员原话是「不想把边界推得太快」。

### Cited Findings

**现行路径与已有先例**
- [KNOWN·HIGH] 系统综述（Lee 等，npj Digital Medicine 2024）：2015–2023 年 FDA 放行的 49 个手术机器人中，1 级（机器人辅助）42 个（86%），2 级（任务自主）4 个（8%），3 级（条件自主）3 个（6%），4 级和 5 级为零；510(k) 44 个（90%），De Novo 5 个（10%），PMA 为零；只有 19 个（39%）有临床测试数据；2 个向 FDA 申报了机器学习功能。一手·经摘要 — [PMC11053143](https://pmc.ncbi.nlm.nih.gov/articles/PMC11053143/)
- [KNOWN·HIGH] 同一综述点名的 2 级：Asensus Senhance（自动及眼动追踪镜头控制）、Corindus CorPath GRX（自动化导管动作）、Procept AquaBeam（治疗图建好后机器人控制水刀切除前列腺组织）、Think Surgical TMINI。3 级：Biobot Mona Lisa 2.0（生成前列腺穿刺方案并定位针导向）、Think Surgical TSolution One（生成患者个体化方案并主动备骨，医生监督）、Venus Concept ARTAS iX（图像引导采集毛囊）。一手·经摘要 — [PMC11053143](https://pmc.ncbi.nlm.nih.gov/articles/PMC11053143/)
- [KNOWN·HIGH] 该综述的监管观点：FDA 把所有手术机器人都归为 II 类；存在「对比器械蠕变」风险，即靠一连串 510(k) 小步改动把很复杂的器械带上市而没有临床证据；PMA 对 4–5 级可以加严，但会抬高小公司门槛。一手·经摘要 — [PMC11053143](https://pmc.ncbi.nlm.nih.gov/articles/PMC11053143/)
- [KNOWN·HIGH] FDA 讨论稿原文：「具有自主能力的机器人器械系统在美国市场已存在多年」（引 Lee 2024）；「截至 2026 年 7 月，尚无远程遥操作或完全自主的机器人器械系统在美国获得上市许可」。一手·已读原文（第 5–6 页）— [FDA 讨论稿 PDF](https://www.fda.gov/media/196129/download)
- [KNOWN·MED] 2026-08 FDA 以 De Novo 批准 Vitestro 的 Aletta，首个独立完成手臂静脉采血、无需人手操作的机器人。使用条件：仅成人门诊；需受过采血训练的监督者，每次由采血员启动并在场处理问题；一名采血员最多同时看 3 台；不用于献血。依据是临床数据（下针后的采血成功率与受训采血员相当或更好，报道未给具体数字）；FDA 设立了标签、性能测试、临床测试的特殊控制。批准日期报道未写明，文章日期 2026-08-21。FDA 讨论稿脚注 10 也引了这则 FDA 新闻稿。二手（AABB）+ 一手脚注 — [AABB](https://www.aabb.org/news-resources/news/article/2026/08/21/fda-authorizes-robotic-blood-draw-device)；[FDA 新闻稿（讨论稿脚注所列地址，我未打开）](https://www.fda.gov/news-events/press-announcements/fda-authorizes-first-its-kind-robotic-blood-draw-device)
- [KNOWN·MED] Johnson & Johnson Ottava 于 2026-07 获 FDA 许可；FDA 数据库有其 De Novo 决定文件 DEN250068。它是医生操控的手术系统，不是自主系统。二手 + FDA 文件地址（我未读文件正文）— [Healthcare Dive](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)；[DEN250068](https://www.accessdata.fda.gov/cdrh_docs/pdf25/DEN250068.pdf)
- [KNOWN·MED] da Vinci 5 于 2026-01-16 经 510(k) 获批部分心脏手术适应证（二尖瓣修复等）。二手 — [Intuitive 新闻稿](https://investor.intuitivesurgical.com/news-releases/news-release-details/da-vinci-5-cleared-cardiac-procedures)
- [KNOWN·MED] Perceptive 牙科机器人：没有 FDA 510(k) 许可，不在美国销售；2024 年那次「全自主」备牙是在哥伦比亚的一名患者身上做的公司内部测试，没有同行评议临床数据；当时 CEO 称离向 FDA 递交还有约五年。未查到 2026 年的监管进展。二手 — [The Register 2024-08-02](https://www.theregister.com/2024/08/02/perceptive_robot_dentist/)；[MassDevice](https://www.massdevice.com/perceptive-automated-dental-procedure-ai-robot/)
- [KNOWN·MED] XCath 的 Iris 系统 2026-09 获 FDA 突破性器械认定，用于急性缺血性卒中的远程机器人取栓。认定不等于批准。二手 — [Healthcare Dive](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)

**2026 年 FDA 的三个动作**
- [KNOWN·MED] 2026-09-25 发布指南草案《Robotically-Assisted Surgical Devices – Premarket Submissions》，案卷号 FDA-2026-N-9505，评论期到 2026-11-24；草案不供执行。RASD 定义为「遥操作、软件控制、整合机器人技术和子组件」的系统，可以带「某种程度的自主」。**不覆盖**：术前规划系统、立体定向系统、以及「独立于合格执业者完成手术重要部分的自主机器人」；据报道还排除了「某些远程遥操作的 RASD」（措辞不清）。510(k) 部分要求按对比器械给出分类法规号、产品代码和实质等同对比表；报道未提 De Novo 和 PMA，也未提 AI 或 PCCP。非临床测试覆盖遥操作、控制、运动学、可视化、全寿命可靠性、软件验证、网络安全（含渗透测试）、人因；并称活体评估对证明安全有效很重要；培训计划要覆盖外科医生和床旁助手、器械护士。二手（RAPS、NSF）— [RAPS 2026-09-29](https://www.raps.org/resource/fda-draft-guidance-addresses-considerations-for-robotically-assisted-surgical-devices.html)；[NSF](https://www.nsf.org/life-science-regulatory-news/fda-publishes-draft-guidance-and-announces-workshop-on-robotic-medical-devices)
- [KNOWN·HIGH] 2026-11 发布讨论稿《Evaluating Benefit-Risk in Robotic Medical Devices with Autonomous or Remote Teleoperation Capabilities》（封面标 November 2026；律所称 11-06 发布），案卷号 FDA-2026-N-13135，评论期到 2027-01-05，共 15 个问题。首页声明：仅供讨论，不是指南草案或终稿，不提出或实施政策变更，不表达 FDA 的监管预期，也**不涉及这些做法是否在 FDA 现有法定权限之内、是否需要新的法定权限**。一手·已读原文（第 1 页）+ 律所 — [FDA 讨论稿 PDF](https://www.fda.gov/media/196129/download)；[Knobbe Martens](https://www.knobbe.com/blog/fda-seeks-input-on-robotic-medical-devices-with-autonomous-or-remote-teleoperation-capabilities/)
- [KNOWN·HIGH] 讨论稿对「自主」的工作定义：机器人系统基于当前状态和感知、在没有使用者干预的情况下执行任务并做决策的能力；并区分「自动」（完全可预测、按确定性或概率规则执行）与「自主」（能通过规划对外部条件变化作大幅适应），讨论稿只谈后者。对「使用者」的定义：自主动作的使用者是「指示机器人执行该任务或手术的那个人」。一手·已读原文（第 4、6–7 页）— [FDA 讨论稿 PDF](https://www.fda.gov/media/196129/download)
- [KNOWN·HIGH] 讨论稿的风险框架：自主只是 FDA 权衡总体风险时的「若干风险因素之一」；「视自主功能的性质和程度，自主相关风险可能影响器械分类和所需的监管控制」；在医生控制的手术中自主完成一个离散、边界清楚的子任务，风险可能低于自主生成、选择并执行整套患者个体化手术方案而只有监督式看管的系统；自主程度高时，器械产生的错误可能在监督者能有效评估或打断之前就已发起并执行。点名的人因风险：自动化偏倚、自动化排斥、使用者可能已不具备在系统失效时手工完成手术的能力。一手·已读原文（第 8–10 页）— [FDA 讨论稿 PDF](https://www.fda.gov/media/196129/download)
- [KNOWN·HIGH] 讨论稿列的风险缓解手段：验证与确认（台架、计算机模拟、尸体研究、临床研究，覆盖最坏情况）、使用者监督（患者房间内的团队是否要受训成为能手动接管或急停的使用者）、人因、上市后监督（真实世界数据和不良事件报告）。全文没有出现「预定变更控制计划」或持续学习的专门讨论。一手·已读原文（第 16–17 页）— [FDA 讨论稿 PDF](https://www.fda.gov/media/196129/download)
- [KNOWN·MED] 2026-12-02 至 03 公开研讨会（FDA White Oak 园区加线上）。CDRH 官员 Michael Lancina：自主「只是又一个技术特征」，FDA 的获益-风险方法不变，「合理保证安全有效」的标准不因自主而变。OSICD 主任 Anton Dmitriev：FDA「不想把边界推得太快」，会审阅对指南和讨论稿的评论，关于自主的考虑「之后会有」。Berkman Sahiner：讨论稿的定义是「工作定义」。FDA 称已给 50 多个机器人系统上市许可。Intuitive 的 Thomas Claiborne 主张从现有能力出发、小步推进。DARPA 的 Jeremy Pamplin：有专家监督的场景下自主决策可能要更高的安全和审批标准；没有专家的场景下「够好」的系统可能反而是最安全的选项。Medtronic 的 Bill Peine 称有一个跨行业工作组在制定远程手术技术准则。会上有人问 FDA 会不会出自主专门指南，报道没有记下明确承诺。二手（RAPS）— [RAPS 2026-12-07](https://www.raps.org/resource/fda-robotic-medical-device-workshop-focuses-on-safety-and-promise-of-autonomous-teleoperative-capabilities.html)；[FDA 研讨会页](https://www.fda.gov/news-events/fda-meetings-conferences-and-workshops/public-workshop-evaluating-benefit-risk-robotic-medical-devices-autonomous-or-remote-teleoperation)

**PCCP 与持续学习**
- [KNOWN·MED] FDA 关于 AI 器械软件功能预定变更控制计划的最终指南于 2024-12-04 在《联邦公报》公告（案卷号 FDA-2022-D-2628）；FDA 指南页现列的是 2025-08 版本，两版差异未核到。适用于 510(k)、De Novo、PMA；范围从机器学习扩到所有 AI 器械；计划随上市申请一并审评，获批后厂商可按计划实施事先描述的修改而不必每次重新申报；带获批 PCCP 的器械标签须说明含机器学习并有获批的 PCCP。一手·经摘要 + 律所 — [Federal Register 2024-28361](https://www.govinfo.gov/content/pkg/FR-2024-12-04/html/2024-28361.htm)；[FDA 指南页](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial)；[Ropes & Gray](https://ropesgray.com/en/insights/alerts/2024/12/fda-finalizes-guidance-on-predetermined-change-control-plans-for-ai-enabled-device)；[Foley](https://www.foley.com/insights/publications/2025/01/fda-final-guidance-ai-device-software-predetermined-change-control-plan/)

**自主等级划分**
- [KNOWN·HIGH] FDA 讨论稿原文：没有单一的、公认的框架；采用最广的是 Yang 等 2017（Science Robotics，doi:10.1126/scirobotics.aam8638）的六级，从 0 级（外科医生完全控制）到 5 级（无使用者输入的完全自主手术），它按整台手术分级，颗粒度较粗。替代框架：IEC/TR 60601-4-1（2017，医用电气设备的「自主度」框架）、Haidegger 2019 的自主水平量表、Schmidgall 等 2025（Science Robotics，doi:10.1126/scirobotics.adt0187）。后三者把自主拆成四个认知功能——监测、生成、选择、执行——逐项看由人还是机器完成，更细，但多维结构使其不便用作高层分组工具。一手·已读原文（第 7–8 页）— [FDA 讨论稿 PDF](https://www.fda.gov/media/196129/download)

### Inferences
- [INFERRED·HIGH] 现有先例的共同点：人划定边界和计划，机器在边界内执行一个有界动作（水刀切前列腺、磨骨、采毛囊、扎静脉），而且对象多为刚性或位置稳定的解剖结构。没有任何先例是机器在软组织手术里自己做术中判断。Aletta 是最接近「无人手操作」的一例，但 FDA 仍要求有人监督且限定 1 人看 3 台。
- [INFERRED·MED] 监管缺口的位置很清楚：9 月草案把「独立完成手术重要部分的自主机器人」划在范围外，11 月讨论稿又声明自己不代表监管预期、连是否需要新立法都不表态。所以截至 2026-12，更高自主度的软组织手术机器人在美国**没有成文的申报预期**，只能逐案走预申报沟通。时间表：评论期到 2027-01-05，之后才可能有草案；FDA 没有给日期。
- [INFERRED·MED] 讨论稿写明「自主相关风险可能影响器械分类」。结合综述里 PMA 为零、全部 II 类的现状，可以推断：有界子任务自主大概率继续走 510(k) 或 De Novo 加特殊控制；自主生成并执行整套方案的系统存在被归入 III 类走 PMA 的可能。FDA 未明说，这是我的解读。
- [INFERRED·MED] PCCP 对「会持续学习的机器人」的含义：它允许的是**事先写明、有验证方案、有边界**的模型更新，不是在医院里边用边学的开放式学习。会动手的策略模型每次重训练后要怎样验证（多少台架、多少动物、多少临床），PCCP 指南没有针对机器人给出答案，11 月讨论稿也没有提 PCCP。所以「靠装机量滚数据、模型越用越好」这条飞轮在监管上还没有被打通。
- [INFERRED·MED] FDA 讨论稿把「使用者可能已不具备手工完成手术的能力」列为风险，意味着监管默认仍要求现场有一位能接管的合格医生——这直接限制了自主化在「省人」上的经济价值（见第 4 节）。

### Gaps
- 9 月指南草案原文：未直接读到，只有 RAPS 和 NSF 的转述；「某些远程遥操作 RASD」被排除的确切措辞未核。
- Aquablation（AquaBeam）、ARTAS、TSolution One、CorPath 各自的具体路径和编号：综述只给了总数（De Novo 5 个），没有逐一对应；未核。训练记忆（未核实）：AquaBeam 为 De Novo（2017）。
- 骨科机器人（Mako、ROSA、CORI 等）的自主等级和路径：未单独查。
- PCCP 指南 2024-12 版与 2025-08 版的差异：未查到。
- 是否已有带获批 PCCP 的手术机器人：未查到。
- FDA 研讨会的会议记录和录像、案卷里的评论意见（各厂商立场）：未读。
- FDA 的 Vitestro 新闻稿原文、具体批准日和 De Novo 编号：未打开核对。

## 3. 责任与保险：自主步骤出了事谁负责

### Takeaway
没有查到任何针对自主手术机器人的美国判例或成文规则；现有学术观点一致认为责任会从外科医生向厂商和医院分摊，但怎么分没有定论。FDA 目前的定义把「指示机器人执行任务的人」当作使用者，实际上仍把人放在责任链的起点。

### Cited Findings
- [KNOWN·MED] Brookings 论文（Pasquale 等，《当医疗机器人失效》）：严格责任下，不良事件发生时制造商、分销商、零售商即使无过失也可能担责；购买系统的医院可能承担机构责任；责任可按滑动比例分摊而非全有或全无；对「博学中间人原则」的宽泛解读（厂商向医生警示即视为尽到义务）可能妨碍追究制造商。一手·经摘要 — [Brookings](https://www.brookings.edu/articles/when-medical-robots-fail-malpractice-principles-for-an-era-of-automation/)
- [KNOWN·MED] Leiden 大学的研究（Fosch-Villaronga 等，Int J Soc Robot 2023，FDA 讨论稿也引用）：随着自主性提高，手术表现、监督和支持越来越由人类外科医生、辅助人员和机器人分担，责任归属变模糊；目前缺少覆盖整个机器人手术生态的框架。一手·经摘要 — [Springer s12369-022-00875-0](https://link.springer.com/article/10.1007/s12369-022-00875-0)；[Leiden 工作论文](https://universiteitleiden.nl/binaries/content/assets/rechtsgeleerdheid/instituut-voor-metajuridica/elaw-working-paper-series/paper-2022-009.pdf)
- [KNOWN·MED] 剑桥大学出版社一章（瑞士刑法视角）：外科医生把任务交给机器人虽然类似交给人类同事，但「信赖原则」不适用，医生对机器人的行为负责；作者建议限缩医生的注意义务。一手·经摘要 — [Cambridge Core](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C5BAA4F56C80AD1809E248A30A8DAE9C/9781009431507c4_49-72.pdf/trusting-robots.pdf)
- [KNOWN·MED] 2022 年 Frontiers in Surgery 的公众调查（iRobotSurgeon）：即使在人类完全不参与决策的自主机器人情景里，受访者仍把一部分责任归给人类外科医生。一手·经摘要 — [PMC9580336](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9580336/)
- [KNOWN·HIGH] Lee 等 2024：把决策责任放在外科医生身上，对未来更自主的系统可能不够；呼吁为每个自主等级制定执业规范。一手·经摘要 — [PMC11053143](https://pmc.ncbi.nlm.nih.gov/articles/PMC11053143/)
- [KNOWN·HIGH] FDA 讨论稿：「对自主动作而言，使用者是指示机器人器械系统执行该任务或手术的个人。」一手·已读原文（第 4 页）— [FDA 讨论稿 PDF](https://www.fda.gov/media/196129/download)
- [KNOWN·MED] 远程手术责任有专门综述（Karger，《Liability in Telesurgery》），本次只见标题未读正文。— [Karger](https://karger.com/mpp/article-split/doi/10.1159/000551387/946002/Liability-in-Telesurgery-Navigating-Legal-Ethical)

### Inferences
- [INFERRED·MED] 现状的实际分工：医生按医疗过失（是否达到注意标准）担责，厂商按产品责任（设计缺陷、制造缺陷、警示不足）担责，医院按资质审核和机构过失担责。自主步骤把「谁做的决定」从医生移到软件，于是同一事故会从过失诉讼变成产品责任诉讼，厂商的风险敞口变大。这是法理推演，不是来自某个判例。
- [INFERRED·MED] FDA 把发指令的人定义为使用者、并要求现场有人能接管，短期内的效果是厂商可以继续主张「医生在监督」来把责任留在医生一侧。这也解释了厂商为什么偏好「医生批准后执行」的条件自主，而不是无人监督的自主。
- [INFERRED·LOW] 若医生既不能有效打断机器（FDA 自己承认高自主度下可能来不及），又要为结果负责，医生和医院的理性选择是不用或少用自主功能。这会压低采用率，独立于技术是否成熟。

### Gaps
- 美国法院涉及机器人自主或半自主步骤（如 Aquablation、骨科磨骨、ARTAS）的判例：未查到。
- 联邦优先权（PMA 器械的 Riegel 规则对比 510(k) 器械）在自主功能上的适用分析：本次未联网核。训练记忆（未核实）：PMA 获批器械可排除多数州法产品责任索赔，510(k) 器械不能——若成立，路径选择会直接改变厂商责任，值得单独核实。
- 医疗过失保险公司和产品责任保险公司对自主功能的承保条款、保费：未查到。
- 厂商是否对自主功能提供赔偿承诺（类似汽车业的做法）：未查到。

## 4. 支付：谁为机器人手术付钱，省下的时间归谁

### Takeaway
美国联邦医保不为「用了机器人」另付钱，机器人成本由医院从按病种或按术式打包的支付里自己消化；所以自主化省下的手术室时间，在现行支付下首先归医院，而且只有把省下的时间填上新病例才变成钱。加州医院手术室时间成本 2014 财年约 36–37 美元 / 分钟，2022 财年据报约 57.71 美元 / 分钟。

### Cited Findings
- [KNOWN·MED] HCPCS 代码 S2900（需使用机器人手术系统的手术技术，附加于主手术代码）不被联邦医保承认，不得用于医保索赔。Medtronic 的 2026 版医保编码指南如此标注。厂商材料 — [Medtronic 编码指南](https://www.medtronic.com/content/dam/medtronic-wide/public/united-states/customer-support-services/reimbursement/reimbursement-coding-guide-medicare-general-surgery.pdf)
- [KNOWN·MED] 商保示例：Blue Cross Blue Shield of Minnesota 的政策写明，无论用 S2900 还是未列名代码，机器人辅助技术都不另行支付，也不因机器人技术支付修饰符 22。South Carolina Blues、Moda、EmblemHealth、Commonwealth Care Alliance 有同类政策（我只见到标题）。AAPC 文章称部分支付方（包括一些州医疗补助）会支付 S 代码。保险公司政策 — [BCBS MN](https://bluecrossmn.com/sites/default/files/DAM/2023-12/medicare-surgery-interventional-procedure-023-robotic-assisted-surgery.pdf)；[AAPC](https://aapc.com/codes/coding-newsletters/my-medicare-compliance-reimbursement-alert/urology-do-payor-specific-research-before-your-next-s2900-claim-121834-article)
- [KNOWN·HIGH] Childers 与 Maggard-Gibbons（JAMA Surgery 2018）：加州急性病医院 2014 财年手术室时间平均成本 36–37 美元 / 分钟，其中直接成本 20–21 美元，工资福利 13–14 美元，手术耗材约 2.50–3.50 美元；住院 37.45、门诊 36.14，差异不显著。作者自己提醒：省 3 分钟不等于省 108 美元，因为许多成本不会因为省时间而变化，实际节省可能小得多。一手·经摘要 — [JAMA Surgery](https://jamanetwork.com/journals/jamasurgery/fullarticle/2673385)；[PubMed 29490366](https://pubmed.ncbi.nlm.nih.gov/29490366/)
- [KNOWN·LOW] 2026 年的后续研究（Ashrafi、Maggard-Gibbons、Childers，JAMA Surgery，DOI 10.1001/jamasurg.2026.2355）：2022 财年全部医院平均 57.71 美元 / 分钟（标准差 24.09），比 2014 财年高 54%，年增 5.24%。这是从聚合页读到的，未对期刊原文核实。聚合站 — [CiteDrive](https://www.citedrive.com/en/discovery/costs-charges-and-revenue-of-hospital-operating-rooms-in-california/)
- [COMPUTED·MED] 57.71 ÷ 37.45 ≈ 1.54，与「高 54%」吻合；8 年复合 1.54^(1/8) − 1 ≈ 5.5%，与所称 5.24% 接近但不完全一致（可能基数或年数口径不同）。
- [KNOWN·HIGH] AAMC 2024-03 报告（《医师供需的复杂性：2021–2036 预测》）：到 2036 年美国医师缺口 13,500–86,000 人，其中外科专科 10,100–19,900 人、初级保健 20,200–40,400 人；65 岁以上人口 2021–2036 年增 34.1%。上一版（2021）的上限是 2034 年缺 124,000 人，新版下调归因于住院医师名额增加的假设。未查到更新的 AAMC 外科专科预测。一手·经摘要 — [AAMC 新闻稿](https://www.aamc.org/news/press-releases/new-aamc-report-shows-continuing-projected-physician-shortage)；[AAMC 报告 PDF](https://www.aamc.org/media/75236/download)
- [KNOWN·MED] 美国外科医师学会 2025-07 简报自行粗算：约 10,937 名外科医生将退休而无人接替（学会自己的估算，不是 AAMC 数字）。— [ACS Brief 2025-07-29](https://www.facs.org/for-medical-professionals/news-publications/news-and-articles/acs-brief/july-29-2025-issue/growing-us-surgeon-shortage-requires-action/)
- [KNOWN·LOW] 麻醉：据 Becker's 转述 HRSA，2036 年麻醉医师供给约 50,490、需求约 60,760，缺口 1 万多；另一二手来源称 HRSA 基准情景 2037 年缺约 8,450，两数冲突。HRSA 各情景下麻醉医师充足率 0.81–0.91，而麻醉护士（CRNA）充足率各情景均 ≥1.09，即医师短缺与麻醉护士过剩并存。HRSA 预测无不确定区间、按现有利用率外推。二手 — [Becker's ASC](https://www.beckersasc.com/anesthesia/anesthesiologist-shortage-could-deepen-despite-crna-surplus/)；[Becker's ASC（分州）](https://www.beckersasc.com/anesthesia/the-anesthesia-physician-shortage-by-state-by-2036)
- [KNOWN·MED] 前 FDA 办公室主任 Binita Ashar 把医院资质审核、跨州执照和**报销**并列为远程手术推广的障碍。二手 — [Healthcare Dive](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)

### Inferences
- [INFERRED·HIGH] 支付打包、不为机器人另付，意味着机器人及其自主功能的买单方是医院的资本预算和耗材预算，不是保险。自主功能要卖得动，必须在医院自己的账上算得过来：要么每间手术室每天多做病例，要么少用一名有资质的人员。
- [INFERRED·MED] 「每分钟 37–58 美元」不能直接乘以省下的分钟数当作节省。原作者已说明多数成本是固定的；手术室的人员按班次付薪，省 15 分钟不会少付工资，只有省出的时间够再排一台手术才有增量收入。所以自主化的经济价值是台阶式的，不是线性的。
- [INFERRED·MED] 外科医生的报酬按术式的相对价值单位支付，与用不用机器人、机器人做了多少步无关。只要法规仍要求主刀在场并承担责任，自主步骤不会减少医生费用支出，省下的医生时间归医生和雇用他的医院。能改变这一点的是「一名医生同时监督多台」——Aletta 的 1 人看 3 台是目前唯一获批的这种模式，而且是采血不是手术。
- [INFERRED·MED] 麻醉侧的数据提示：手术室的人员瓶颈不只在外科医生。即使机器人替代了部分外科操作，麻醉医师缺口（充足率 0.81–0.91）仍限制手术室开台数。

### Gaps
- CMS 对机器人手术的官方表述原文（医师费用表或住院预付规则里的条文）：未直接读到，结论来自厂商编码指南和商保政策。
- 新技术附加支付（NTAP）、过渡性通过支付是否曾给过任何手术机器人或自主功能：未查。
- 自主功能是否有专属的 CPT III 类代码或新代码申请：未查到。
- 手术室每分钟成本的全国性（非加州）研究：未查到。
- AAMC 2025–2026 是否出了新版预测：未查到新版。
- HRSA 麻醉预测原文：未读到，两条二手数字冲突，未裁决。

## 5. 远程手术：已有案例，监管和执照障碍

### Takeaway
全球远程机器人手术据一位从业医生估计约 5,000 例，主要在中国和印度、用本国系统；美国截至 2026 年没有任何获准用于远程手术的手术机器人，Intuitive 的远程手术软件仍在研。障碍不在带宽，而在出事后谁在现场处理、跨州执照、医院资质审核和没有支付。

### Cited Findings
- [KNOWN·MED] Vipul Patel（AdventHealth）估计全球已做约 5,000 例远程手术（个人估计，非登记数据）。印度 SS Innovations 称用 SSi Mantra 做了 185 例以上远程手术，其中心脏 25 例以上，2026-05 做了圭亚那到印度的心脏远程手术。二手 — [Healthcare Dive 2026-09-23](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)
- [KNOWN·MED] 2025-06 Patel 从佛罗里达为约 7,000 英里外安哥拉罗安达的患者做前列腺切除，在 FDA 研究用器械豁免（IDE）下进行，用的是微创机器人的图迈平台。AdventHealth 称奥兰多–罗安达之间共做了 10 例研究性手术，之后又在佛罗里达中部两个地点之间做了一例机器人前列腺切除。二手 + 医院新闻稿 — [Healthcare Dive](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)；[AdventHealth](https://www.adventhealth.com/news/historic-study-explores-whether-robotic-telesurgery-could-bring-specialized-surgical-care-closer)
- [KNOWN·MED] 图迈 2026-06 获欧盟 CE 认证，可用于泌尿、普外、胸外、妇科的远程手术。二手 — [Healthcare Dive](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)
- [KNOWN·MED] 中国的跨洲个案（均为机构新闻稿或媒体报道，不是同行评议的病例系列）：2024 年罗马–北京前列腺切除（解放军总医院团队，约 8,000 公里，5G 加光纤，一则报道称延迟 135 毫秒）；2025-07-19 斯特拉斯堡–杭州肝癌切除（浙江大学，80 岁患者）；2025 年汉堡–北京 5G 前列腺癌根治术（中山大学报道）；2025-07 香港中文大学联合上海、伦敦三地在猪模型上做的 2 万公里演示（非患者）。中国 2025 年有《5G 远程机器人肝胆胰手术专家共识》。机构新闻稿 / 二手 — [SCMP](https://scmp.com/news/china/science/article/3266069/chinese-doctor-performs-telesurgery-first-rome-beijing-procedure)；[浙江大学](https://www.zju.edu.cn/english/2025/0811/c19573a3073998/page.htm)；[中山大学](https://www.sysu.edu.cn/sysuen/info/2971/57881.htm)；[CUHK](https://www.cpr.cuhk.edu.hk/en/press/cuhk-successfully-conducts-intercontinental-telesurgery-with-self-developed-surgical-robotics-across-20000-km-in-three-cities/)
- [KNOWN·MED] XCath 在巴拿马做了据称全球首例远程机器人神经介入（约 150 英里外的卒中取栓）。ARPA-H 2026-08 向含 Siemens Healthineers、Philips 的团队授予最多 1.753 亿美元做远距离取栓机器人；ARPA-H 称过半美国人住在离能做取栓的卒中中心一小时以上的地方。二手 — [Healthcare Dive](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)
- [KNOWN·MED] Intuitive：2025-07 用 da Vinci 5 做了约 4,000 英里的跨大西洋演示，对象是组织模型不是患者；公司称远程手术软件仍在开发、属研究性质，并称「信任」将决定采用速度。未查到 FDA 对 da Vinci 5 远程手术的任何许可。二手 — [The Robot Report](https://www.therobotreport.com/intuitive-demos-4000-mile-telesurgery-with-da-vinci-5-surgical-robot/)；[Healthcare Dive](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)
- [KNOWN·MED] Sovato：2025-11 完成 B 轮；当时技术尚未经 FDA 审评；与 LivsMed 的 Stark 机器人做过圣巴巴拉–芝加哥约 2,000 英里的湿实验室可行性研究（非患者）。未查到 2026 年 FDA 许可或美国首例患者。CEO Brian Miller 在 FDA 研讨会上主张冗余、应用层和网络层双重加密、网络监测、独立验证。二手 — [HLTH](https://hlth.com/insights/news/sovato-secures-series-b-funding-to-advance-remote-robotic-surgery-platform-2025-11-05)；[MassDevice](https://www.massdevice.com/livsmed-unveils-surgical-robot-telesurgery-capabilities/)；[RAPS](https://www.raps.org/resource/fda-robotic-medical-device-workshop-focuses-on-safety-and-promise-of-autonomous-teleoperative-capabilities.html)
- [KNOWN·HIGH] FDA 讨论稿对远程遥操作的定义：使用者不在患者房间内、实时远程访问和控制；距离可以从同一机构的另一个房间到另一个国家；连接可以是有线（光纤）或无线（Wi-Fi、5G、卫星）。点名的风险：术中不良事件的处置随距离放大，极端情况可致死；出血、组织损伤、断连需要转为本地手术；远程医生拿不到现场才有的感觉（骨钻音调变化、触诊阻力、气味）；音视频延迟与运动控制延迟可能不同步；若要求本地再配一名合格专科医生待命，一台手术占两名专科医生，从公共卫生角度反而减少可及性；「最能从远程遥操作获益的地点，也可能是因缺乏现场资源而风险最大的地点」。讨论稿没有给延迟阈值数字，也没有谈执照。一手·已读原文（第 11–14 页）— [FDA 讨论稿 PDF](https://www.fda.gov/media/196129/download)
- [KNOWN·HIGH] 讨论稿指出：2025-06 机器人厂商发表了远程机器人辅助手术的网络与设施技术准则（Wang、Buehler、Farritor 等，World J Surg 2025;49:1708–1721，doi:10.1002/wjs.12653）；带联网功能的器械属于《联邦食品药品化妆品法》524B 条下的「网络器械」。一手·已读原文（第 5–6、10 页）— [FDA 讨论稿 PDF](https://www.fda.gov/media/196129/download)
- [KNOWN·MED] 执照：前 FDA 官员点名跨州执照、医院资质审核、报销为障碍；2023 年一项研究把缺乏执照互认列为跨州远程医疗的障碍。二手 + 一手·经摘要 — [Healthcare Dive](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)；[PMC10842529](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842529)

### Inferences
- [INFERRED·MED] 远程手术与自主化是同一个监管问题的两面：FDA 把两者放进同一份讨论稿，并专门写了两者叠加的风险（自主失效时远程接管有延迟、控制权在两种模式间交接不可靠）。先获批的更可能是远程——它不需要改变「人在做决定」这一点。
- [INFERRED·MED] 远程手术不解决人手问题，只解决地域分布问题：一台手术仍占一名专科医生，若还要本地待命则占两名。真正省人的只有自主。
- [INFERRED·LOW] 美国首个远程适应证更可能出在时间敏感、本地无专家的场景（卒中取栓），而不是择期腹腔镜手术：ARPA-H 的拨款、XCath 的突破性认定、FDA 讨论稿和研讨会反复举卒中为例，方向一致。这是从线索推断，FDA 没有这么说。

### Gaps
- 同行评议的远程手术病例系列（例数、并发症、延迟分布）：未查到，现有都是新闻稿和单例报道。
- 卫星链路远程手术的已发表案例：未查到具体来源。
- 中国跨省远程手术的累计例数和官方统计：未查到。
- 美国各州对远程手术的执照规则、州际医师执照契约是否覆盖：未查到具体条文。
- 佛罗里达–安哥拉 IDE 的编号和研究结果：未查到。

## 6. 欧盟与中国

### Takeaway
欧盟：带 AI 的手术机器人同时受器械法规和 AI 法案约束，AI 法案对嵌入器械的高风险 AI 的适用日期据 2026-05 的临时政治协议将从 2027-08-02 推迟到 2028-08-02（尚待正式通过）。中国：2026-01-20 国家医保局首次给手术机器人立了全国统一的收费项目框架，按「导航 / 参与执行 / 精准执行」三档定价，并单设远程手术辅助操作费——即中国已有按机器人参与程度付费的官方口径，美国没有。

### Cited Findings

**欧盟**
- [KNOWN·MED] 《数字综合方案》对 AI 法案的修改：2026-05 达成临时政治协议，嵌入附件一受监管产品（含医疗器械和体外诊断）的高风险 AI，适用日期从 2027-08-02 推到 2028-08-02；其余多数高风险系统从 2026-08-02 推到 2027-12-02。协议尚待正式批准。没有给医疗器械部门性豁免，带 AI 的器械仍须同时满足 AI 法案和器械法规；器械法规下的符合性评估程序优先，AI 要求并入其中；真实世界测试条款（第 60 条）扩展到器械内的 AI。律所 / 欧洲议会 — [欧洲议会立法进度](https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai)；[Pinsent Masons](https://www.pinsentmasons.com/en-gb/out-law/news/rules-high-risk-ai-delayed-under-eu-omnibus-deal)；[Sidley](https://www.sidley.com/en/insights/newsupdates/2025/12/eu-digital-omnibus-implications-for-medtech-companies)；[Taylor Wessing](https://www.taylorwessing.com/de/international-life-sciences-newsletter/life-sciences-legal-lens-vol-2/update-ai-enabled-medical-devices-and-ivds-confirmed-as-high-risk)
- [KNOWN·MED] 欧盟已有远程手术的 CE 认证先例：图迈 2026-06 获 CE，覆盖四个专科的远程手术；而美国同期为零。二手 — [Healthcare Dive](https://www.healthcaredive.com/news/telerobotic-surgery-is-advancing-around-the-world-will-the-us-embrace-it/831238/)

**中国**
- [KNOWN·HIGH] 2026-01-20 国家医保局发布《手术和治疗辅助操作类医疗服务价格项目立项指南（试行）》：37 项价格项目、5 项加收项、1 项扩展项；按机器人在手术中的参与程度和临床价值分「导航、参与执行、精准执行」三档；新设「远程手术辅助操作费」；一次性耗材与可复用耗材「二选一」，不得同时收耗材费和相应辅助操作费；国家医保局指导各地划托底线和封顶线，具体标准各地自定。新华社报道未说明这些项目是否纳入医保报销，也未给金额。新华社 — [新华网 2026-01-20](https://www.news.cn/tech/20260120/bb56972959ce40c2b535b04c591474cb/c.html)；[新华网 2026-01-21](https://www.news.cn/tech/20260121/59dc246be78e46e0a8360dd7fc08f773/c.html)
- [KNOWN·LOW] 地方落地：据虎嗅，湖南省医保局 2026-04-07 发文，手术机器人辅助操作费最高按主手术加收 300%，远程手术辅助操作费按 500% 加收；该文提到业内担心远程手术的高溢价诱发不必要的远程手术。未核对湖南原文。二手 — [虎嗅](https://m.huxiu.com/article/4853861.html)
- [KNOWN·LOW] 获批数量（不同机构口径不一）：中商产业研究院称 2021 年 7 款、2025 年 52 款手术机器人获批；另有行业统计称 2025 年底获批的多孔腔镜手术机器人 13 款，累计装机不足 700 台、约为美国的 1/8。二手 — [中证网 2026-04-14](https://www.cs.com.cn/ssgs/01/2026/04/14/detail_2026041410003584.html)；[界面](https://m.jiemian.com/article/13959431.html)
- [KNOWN·MED] 北京《支持创新医药高质量发展若干措施（2026 年）》提出推动手术机器人入院。二手 — [中证网](https://www.cs.com.cn/ssgs/01/2026/04/14/detail_2026041410003584.html)
- [KNOWN·MED] 在国产商用平台上做自主手术研究已出现：SharpSurg 用的是图迈（见第 1 节），属研究，不是注册获批的功能。— [arXiv 2612.09684](https://arxiv.org/abs/2612.09684)

### Inferences
- [INFERRED·MED] 中国的三档定价是目前查到的唯一一个「机器人干得越多、收费越高」的官方支付口径，方向上奖励参与程度更深的产品；但「精准执行」档是否等同自主、判定标准是什么，新华社报道没有说，不能据此认定中国已为自主功能付费。
- [INFERRED·MED] 远程手术在中国既有收费项目、又有专家共识和大量个案，在欧盟有 CE 先例，在美国三者皆无。远程手术的临床经验和数据会先在中国和印度积累。
- [INFERRED·LOW] 欧盟 AI 法案推迟一年，对带学习型自主功能的手术机器人意味着 2028-08 之前主要门槛仍是器械法规下公告机构的审评，而不是 AI 法案的额外要求。

### Gaps
- 国家药监局对手术机器人「自主功能」的审评要求、是否有专门指导原则、是否批过带自主步骤的三类证：未查到。
- 立项指南原文（国家医保局官网）、三档的判定标准、各省已落地的价格表：未读到原文。
- 手术机器人辅助操作费进入医保报销（而非仅自费收费）的省份和比例：未查到。
- 欧盟公告机构对自主手术功能的具体审评做法、有无相关 MDCG 指南：未查到。
- 欧盟《数字综合方案》是否已正式通过并公布：截至检索未确认。

