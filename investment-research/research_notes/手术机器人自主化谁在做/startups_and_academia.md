# 自主手术 / 手术物理 AI：初创公司、学术团队与 a16z 原文（截至 2026-12-18）

> 标注约定：[KNOWN] = 来源里写明的事实；[COMPUTED] = 我算的；[INFERRED] = 我推的；[GUESS] = 无依据。
> 置信度：HIGH ≥80% · MED 50–80% · LOW 20–50%。
> 来源层级：「一手」= 公司 / 机构 / 监管方 / 论文原文；「二手」= 媒体或聚合站转述。
> **「摘要级」= 我只看到搜索引擎给的摘要，没有打开原页**，这类条目置信度一律封顶 MED。
> 本笔记不含买卖建议。

---

## 问题一：a16z 原文——Eva Steinman / Daisy Wolf 关于 2027 年「Physical AI 进入医疗一线」

### Takeaway
原文其实是三件东西，而用户记得的那几句（缝合省 15–20 分钟、训练数据要临床验证、顶尖医生能力到偏远医院）**不在两篇书面文章里，出自 12/16 的播客，说话人是 Eva Steinman，我没拿到逐字稿，只有二手转述**。a16z 在这个方向能确认的投资只有一家：Aleph Surgical（领投 750 万美元 pre-seed）。

### Cited Findings

**A. 书面长文《Infinite Hands: Healthcare's Robotics Moment》**
- [KNOWN·一手·HIGH] 发布日期 2026-12-03，作者 Eva Steinman、Daisy Wolf、Oliver Hsu。— [a16z](https://a16z.com/infinite-hands-healthcares-robotics-moment/)（另有镜像 [a16z.news](https://www.a16z.news/p/infinite-hands-healthcares-robotics)，未打开）
- [KNOWN·一手·MED-HIGH，经抓取工具转述，短引文为原文] 核心说法：
  - 「healthcare still has a physical bottleneck」；愿景叫「infinite hands」。
  - 现状：美国约六分之一的膝关节置换有机器人参与（「about one in six US knee replacements」）；FDA 已授权第一台机器人抽血设备，一名采血员可看三台。
  - 资金：2025 年机器人与物理 AI 初创融资约 280 亿美元，人形机器人超过 60 亿美元；医疗机器人只占约 7%，不到人形的三分之一（文章引 PitchBook）。
  - 两条护城河：FDA 审批（耗时数年）和数据（要真实手术视频，要医院和外科医生合作）。
  - 数据观点：「surgical video captures only part of the story」「you can't tell from surgical video alone whether or not a procedure went well」；主张把术前计划、与器械运动同步的标注视频、长期患者结局三者连起来。
  - 「监督式自主」分两条路：**纵向**（把一种手术做深）与**横向**（跨多种手术反复出现的、有边界的重复任务）。横向的例子就是缝合：「Suturing is a good example」——许多手术以关闭切口结束。
  - 先后顺序：无创（抽血、超声）→ 微创（活检）→ 更有创的手术。手术内部的早期纵向候选是腹部、骨科、血管。
  - 远期：「a robot will be able to do some procedures end to end, with a surgeon supervising multiple at once」；机器人公司可能自己变成医疗服务提供方。
  - 可及性：「Specialists could help deliver care at rural community hospitals far beyond the reach of their own hands」。
  - **文中没有「15–20 分钟」这个数字，没有「telesurgery」这个词。**
  - 点名的公司：Think Surgical、Vital Robotics、Faction（机器人超声）、Aleph Surgical（「自主缝合血管的研究预览」）、Intuitive da Vinci、Protege（链接其「footage-is-not-supervision」研究）、Physical Intelligence（openpi 预训练模型）。**文章没有标注其中哪家是 a16z 被投公司。**

**B. Big Ideas 2027 书面条目**
- [KNOWN·一手·HIGH] 《Big Ideas 2027: Part 1》发布于 2026-12-16，Steinman 与 Wolf 的条目标题是「The physical AI revolution」，共约 11 句。— [a16z](https://a16z.com/newsletter/big-ideas-2027-part-1/)
- [KNOWN·一手·MED-HIGH，经抓取工具逐句转述] 内容：手术只是「one visible example」；预计 2027 年「physical AI to spread across the many hands-on tasks」；列举的任务是做超声、抽血、术后扶病人下床、协助外科医生，以及幕后的发药核对、运送耗材和样本、器械消毒；原因是通用机器人模型加更便宜的硬件；结尾是招募创业者。
- [KNOWN·一手·MED-HIGH] **该条目不含**：缝合 / 关腹、「15 to 20 minutes」、训练数据临床验证、偏远医院、MRI。— 同上链接

**C. 播客（用户记得的那几句的真正出处）**
- [KNOWN·二手·MED] 一集 a16z 播客，12/16 录制或发布，标题在不同站点写作「The Big Ideas Shaping 2027」或「Where 11 a16z Investors See the Biggest Opportunities in AI」。其中有一章「How can medical robots expand access to clinical care?」，说话人是 Eva Steinman。可见片段里她说要「democratize access so you don't have to wait three months」，让病人「operated on as if it was the best surgeon trained by the best hospital」。完整逐字稿要登录，我没有读到。— [Audioscrape 转录页](https://www.audioscrape.com/podcast/a16z-podcast/episode/the-big-ideas-shaping-2027-18800)
- [KNOWN·二手（转述的转述）·MED] KuCoin 快讯（2026-12-17，署 MetaEra，自称在总结这集播客）记的 Steinman 说法：
  - 机器人接手术末缝合，「saving just 15 to 20 minutes per procedure」，会在整个医疗体系里产生多米诺效应。
  - 「You can't train a robot solely by watching a video of a knee surgery」；还要病人背景、医生标注、结局追踪（例如六个月后走路是否正常）；训练数据需要「extremely high standard of clinical rigor」。
  - 让「the best surgeons from the nation's top academic medical centers」的能力到达原本没有这种能力的 rural hospitals。
  - 现在医院里的机器人大多不是完全自主，需要人在旁边或远程操作。
  - 纵向机器人远期做整台手术，起步是 MRI 和超声检查；机器人超声可以让一名技师看三个检查室。
  — [KuCoin](https://www.kucoin.com/news/flash/a16z-predicts-2027-ai-breakthroughs-in-physical-world-integration)
- [KNOWN·二手·MED] 另一条转述（X 帖子的转载，2026-12-17）写的是「post-op suturing」「remote hospitals」，没有直接引语，也没说 15–20 分钟是讲者的数字还是转述者的。— [AGI Hunt](https://agihunt.info/en/p/1a28292164c620dc8c47ba019c9)

**D. a16z 在这个方向投了谁**
- [KNOWN·二手·MED-HIGH] Aleph Surgical（也写作 Aleph Surgery）：2026-09-30 宣布 750 万美元 pre-seed，a16z 领投；跟投方各家报道列的不全相同，出现过 BoxGroup、Valkyrie Ventures、Reveille VC、Constellation、FDVC、Discipulus Ventures、Maniac Ventures、YC、Bill Gates。— [RoboHorizon](https://robohorizon.com/en-us/news/2026/09/aleph-surgery-raises-75m-from-a16z-to-build-an-ai-powered-surgeon/)；[Dealroom](https://dealroom.co/news/158061-aleph-surgical-raises-7-5m-to-build-fully-autonomous-surgery-robots/)；[WOWTALE](https://en.wowtale.net/2026/10/01/235322/)（后两条摘要级）
- [KNOWN·一手·HIGH] a16z 招聘板把 Aleph 列为被投公司，描述是「Aleph is developing autonomous surgical robots, combining embodied AI models with purpose-built hardware」，并挂着创始外科医生等 5 个职位。— [jobs.a16z.com](https://jobs.a16z.com/company/aleph)

### Inferences
- [INFERRED·HIGH] 用户转述的内容是把播客口述和两篇书面稿揉在一起了。**引用时应写「Steinman 在播客里说」，不能写成 Big Ideas 条目的原文。**
- [INFERRED·MED] 「15–20 分钟」是讲者口头举的例子，书面稿里没有，也没见任何出处或测量依据。把它当作量级示意可以，当作测量值不行。
- [INFERRED·MED] KuCoin 转述里的「MRI」可疑：书面长文里无创起点是抽血和超声，没有 MRI。可能是转述或翻译误差。
- [INFERRED·MED] a16z 的框架（横向任务先行、缝合是样板）和它唯一确认的被投公司 Aleph（一上来就做自主、通用、自研硬件）其实方向不同：框架讲的是渐进，Aleph 走的是一步到位。

### Gaps
- 播客逐字稿：未查到可公开阅读的完整版本。15–20 分钟、偏远医院等句子的**准确英文原话未核实**。Audioscrape 页面对该章节的时间戳，两次抓取给出 13:14–15:45 与 15:45–18:16 两个版本，未解决。
- a16z 除 Aleph 以外在手术或临床机器人上的投资：**未查到**。长文点名的 Think Surgical、Vital Robotics、Faction 是否为 a16z 被投，文中未说明，我也没有核实。
- a16z 有「Investing in Eka Robotics」「Investing in Mind Robotics」两个公告页，搜索只返回了导航文字，是否与医疗有关**未查到**。
- Protege 是否为 a16z 被投：我的训练记忆是 a16z 投过（[KNOWN·训练记忆·MED]），本次未联网核实，无 URL。
- Aleph 的 a16z 一手公告（a16z 或公司官网的融资稿）我没有打开，领投一事靠二手加招聘板旁证。

---

## 问题二：学术里程碑，以及 2026 年有没有活体动物或人体的新结果

### Takeaway
公开发表的「机器人自己在活体动物上完成手术步骤」仍然停在 2022 年的 STAR（活猪肠吻合）。2025 年的 SRT-H 是离体猪组织。2026 年我只找到三样接近的东西：一篇预印本里两段活体猪的定性演示、一家衍生公司新闻稿里一句未发表的「活体动物上完成胆囊切除关键部分」、以及一篇《Nature》上的人形机器人活体手术——但那是遥操作，不是自主。**人体上的自主软组织手术步骤：未查到。**

### Cited Findings
- [KNOWN·一手·HIGH] STAR（Smart Tissue Autonomous Robot，Axel Krieger 团队）2022 年在活猪上完成自主腹腔镜肠吻合，约翰斯·霍普金斯称其为首例活体动物上的自主机器人手术。— [JHU Hub 2022-01-26](https://hub.jhu.edu/2022/01/26/star-robot-performs-intestinal-surgery)
- [KNOWN·一手·HIGH] SRT-H（2025-07-09 发布，论文刊于 Science Robotics）：语言条件的分层模仿学习，在 8 个离体猪胆囊上完成胆囊切除的夹闭与切断阶段，成功率 100%，过程中能自我纠错；训练数据是约翰斯·霍普金斯医生在猪尸体组织上的操作视频。团队说下一步是更多术式与完整手术。— [JHU Hub 2025-07-09](https://hub.jhu.edu/2025/07/09/robot-performs-first-realistic-surgery-without-human-help)；[Science Robotics](https://www.science.org/doi/10.1126/scirobotics.adt5254)
- [KNOWN·二手·MED，摘要级] SRT-H 的训练数据量有两种说法：约 17 小时视频、34 个胆囊；或约 18,000 次演示、30 多个胆囊。两者可能是同一数据集的不同口径。配套数据集 ImitateCholec（Scientific Data，2026-01 发表）写的是 18,000 多次演示、34 例离体猪胆囊切除，只覆盖夹闭与切断阶段。— [Nature Scientific Data](https://www.nature.com/articles/s41597-025-06526-z)
- [KNOWN·二手·MED] SRT-H 有斯坦福合作者，另有公司 Optosurgical 参与。— [The Batch](https://www.deeplearning.ai/the-batch/doctors-at-stanford-johns-hopkins-and-optosurgical-operate-on-animal-organs-without-human-intervention)
- [KNOWN·二手·MED] 离体模型缺的东西：呼吸运动、出血、灌注；Krieger 在 2025 年访谈里说活猪手术是团队下一步。— [Science Friday](https://www.sciencefriday.com/segments/robot-gallbladder-surgery/)（摘要级）
- [KNOWN·一手·MED，摘要级] SutureBot：da Vinci 研究套件上的自主缝合基准，含取针、穿刺组织、打结，1,890 次缝合演示；来源称端到端缝合在实体硬件上尚未被完整演示过。— [NSF PAR](https://par.nsf.gov/biblio/10671850)
- [KNOWN·一手·MED，摘要级] 伯克利方向的 STITCH 2.0（arXiv 2510.25768）：用扩展卡尔曼滤波估针位并管理缝线的增强缝合。— [arXiv](https://arxiv.org/pdf/2510.25768)
- [KNOWN·一手·MED，摘要级] **2026 年最接近活体的自主结果**：MoE-ACT（arXiv 2601.21971，2026-01）在离体猪肠上成功率 80%，论文附了两段在活体猪手术中运行该策略的定性示例——不是定量研究。— [arXiv](https://arxiv.org/html/2601.21971v1)
- [KNOWN·二手·MED] Inner Logic（Krieger 参与创办的公司，见问题三）2026-07-22 的融资稿里写其研究者的系统「completed key portions of gallbladder removal in a live animal without surgeon intervention」。稿件没说是哪套系统、哪些步骤、何时、是否发表。— [TechStartups 2026-07-22](https://techstartups.com/2026/07/22/inner-logic-raises-11-5m-seed-to-build-ai-infrastructure-for-autonomous-surgery/)
- [KNOWN·二手·MED，摘要级] UCSD 2026-07-08 在《Nature》报告：两台遥操作人形机器人（昵称 Surgie，各高 5 英尺、重 60 磅）在活体动物模型上完成两例胆囊切除，用时 55 分钟和 30 分钟。**机器人只是复现远程医生的动作，不做决策，不是自主。**研究者说离临床还有数年。— [eWeek](https://www.eweek.com/news/humanoid-robots-preclinical-surgery-ucsd/)；[ACS Brief 2026-07-21](https://www.facs.org/for-medical-professionals/news-publications/news-and-articles/acs-brief/july-21-2026-issue/fellows-participate-in-first-teleoperated-humanoid-robot-surgery/)
- [KNOWN·二手·MED，摘要级] Krieger 2026 年秋在宾大 GRASP 讲「Autonomous Robotic Surgery: From Teleoperation to Learning Systems」，摘要说感知和可形变组织操作仍是未解难题，没提活体结果。— [GRASP](https://www.grasp.upenn.edu/events/fall-2026-grasp-on-robotics-axel-krieger/)
- [KNOWN·二手·MED，摘要级] 其他 2026 年相关预印本（均未见活体定量结果）：Surgical WAM（arXiv 2608.11204，世界-动作模型）、开放手术中沿缝合线跟随的多策略评估（arXiv 2605.28736）、DASH（把 da Vinci 器械接到串联臂和人形机器人上的适配器，arXiv 2610.05792）。— [arXiv 2608.11204](https://arxiv.org/pdf/2608.11204)；[arXiv 2605.28736](https://arxiv.org/pdf/2605.28736)；[arXiv 2610.05792](https://arxiv.org/pdf/2610.05792)

### Inferences
- [INFERRED·MED-HIGH] 从 2022 到 2026 年底，「活体 + 自主 + 同行评议」这三个条件同时满足的软组织结果没有新增。模型换代很快（规则加感知的 STAR → 模仿学习的 SRT-H → 手术基础模型），但验证层级没有跟着上移。
- [INFERRED·MED] Inner Logic 新闻稿那句话如果属实，就是 SRT-H 之后的活体进展；但它出现在融资稿里、没有论文，按单来源未证实处理，置信度 LOW-MED。
- [INFERRED·MED] 缝合是学术界最密集的基准任务（SutureBot、STITCH、NVIDIA GR00T-H 都拿它当考题），但到 2026 年仍是台架和离体组织上的成绩。a16z 把缝合当成「横向任务先行」的样板，和学术界的实际验证层级之间隔着活体和人体两级。

### Gaps
- 2026 年同行评议的活体自主手术论文（胆囊、吻合、缝合）：**未查到**。可能存在而没被索引。
- 人体上的自主软组织手术步骤（任何国家）：**未查到**。
- 斯坦福 / JHU 2024 年的 Surgical Robot Transformer（在 da Vinci 上用模仿学习做打结、取针、组织操作）：这是我的训练记忆（[KNOWN·训练记忆·MED-HIGH]），本次没有取到 URL。
- 中国团队的自主手术研究与远程手术：本次没有检索，属于空白。
- UCSD 的《Nature》论文原文我没打开，细节来自媒体。

---

## 问题三：初创公司逐家

### Takeaway
名单里真正在卖、又带一点自动化的只有少数几家：Moon Surgical（自动持镜）、Vitestro（自主抽血，2026-08 获 FDA 授权）、Neocis（牙科导航）。专做「全自主手术」的新公司（Aleph、Andromeda、Horizon、ForSight、Perceptive）都还在研究预览或早期人体可行性阶段，没有一家拿到美国 FDA 对自主手术步骤的许可。Vicarious Surgical 已于 2026-07 表决清算。**各家收入：全部未查到。**

### Cited Findings

**一览表**（自主等级是我按公开描述归的类，[INFERRED·MED]）

| 公司 | 做什么 | 自主程度 | 临床 / 监管 | 融资（多为二手） | 收入 |
|---|---|---|---|---|---|
| Moon Surgical | 腹腔镜助手臂，自动持镜 | 单任务自动（镜头跟随器械） | FDA 已许可，在售 | 累计约 0.9 亿美元（2023 年口径） | 未查到 |
| Andromeda Surgical | 泌尿内镜（前列腺钬激光剜除） | 医生在环，自主功能待发布 | 40 多例人体；加拿大、新西兰获批；FDA 未查到 | 累计约 0.3 亿美元 | 未查到 |
| Aleph Surgical | 通用自主手术，自研硬件 | 目标全自主；现为实验室演示 | 无临床 | 750 万美元 | 无 |
| Inner Logic | 给器械厂做仿真验证平台 | 不做机器人 | 不适用 | 1,150 万美元 | 未查到 |
| Horizon Surgical | 白内障 | 10 例中 5 例为监督式自主 | 首次人体；未报 FDA | 约 0.3 亿美元 | 无 |
| ForSight Robotics | 白内障 | 「全程机器人辅助」，自主程度未说明 | 2026-04 首例人体；可行性试验招募中 | 累计 1.95 亿美元 | 无 |
| Perceptive | 牙科备牙 | 公司称全自动 | 2024 年 1 例人体；无 FDA | 约 0.3 亿美元 | 无 |
| Vitestro | 抽血 | 自主，一人看三台 | 2026-08 FDA De Novo | B 轮 0.7 亿美元 | 未查到 |
| Remedy Robotics | 远程取栓 | 远程操作 | 2025-10 首批远程人体；未获批 | B 轮 0.62 亿美元，累计约 0.97 亿 | 无 |
| XCath | 远程取栓 | 远程操作 | 首例远程卒中病例；FDA 突破性认定；未获批 | 累计 0.92 亿美元 | 无 |
| Sentante | 血管介入，远程卒中 | 远程操作 | 2026-05 CE；2026-08 欧洲商业部署；FDA 突破性认定 | 未查到 | 未查到 |
| Sovato | 远程手术网络平台 | 不涉及自主 | 未过 FDA；2027 年初启动首批项目 | 累计 0.41 亿美元 | 未查到 |
| MMI | 显微外科（吻合细小血管、淋巴管） | 遥操作 | FDA De Novo（2024-04） | 2026-10 D 轮 1.25 亿美元 | 未查到 |
| CMR Surgical | 软组织多孔机器人 Versius | 遥操作 | FDA 已许可（胆囊切除） | 2025-04 超过 2 亿美元（股加债） | 未查到 |
| Distalmotion | 软组织机器人 Dexter | 遥操作 | FDA 多项 510(k) | 2025-11 G 轮 1.5 亿；2026-10 债 0.7 亿 | 未查到 |
| Virtual Incision | 微型机器人 MIRA | 遥操作 | FDA 结肠切除（2024）、子宫切除（2026-08） | C 轮 0.46 亿（2021）；之后未查到 | 未查到 |
| EndoQuest | 经自然腔道内镜机器人 | 遥操作 | 关键试验 50 例入组完成；未获批 | D-2 轮（2025-07），总额说法冲突 | 无 |
| Levita Magnetics | 磁力辅助 | 遥操作 | 2026 年新进展未查到 | C 轮 0.26 亿（2022） | 未查到 |
| Vicarious Surgical | 单孔机器人 | — | 2026-07 表决关停清算 | — | — |
| Neocis | 种植牙导航 Yomi | 触觉引导，非自主 | FDA 已许可，在售 | 累计约 1.79 亿美元 | 未查到 |
| Proximie | 手术室视频与数据平台 | 不做机器人 | 在售 | 累计 1.2–1.36 亿美元（口径冲突） | 未查到 |

**逐家明细**

*专做自主的新公司*
- **Aleph Surgical** [KNOWN·二手·MED-HIGH]：创始人 Dylan McGuire 与 Ryan McGuire 兄弟，据 Discipulus Ventures 的说法两人都出自 Palantir——**不是从 Intuitive、Google 或 Physical Intelligence 出来的**。技术：互联网规模预训练的具身基础模型、分层规划、自研硬件 Mark 0。2026-03-09 的研究预览是实验室里的血管吻合演示；融资时的视频显示 v1 系统在练习缝合，报道没说用的是什么组织，也没有成功率数字。阶段自述为研究。— [jobs.a16z.com](https://jobs.a16z.com/company/aleph)；[RoboHorizon](https://robohorizon.com/en-us/news/2026/09/aleph-surgery-raises-75m-from-a16z-to-build-an-ai-powered-surgeon/)
- **Andromeda Surgical** [KNOWN·二手·MED]：YC S23；创始人 Nick Damiano（此前创办 Zenflow）与 Kartik Tiwari（此前在 Starsky Robotics 做无人卡车）。2024-12 在智利完成首例机器人辅助前列腺钬激光剜除，用平板操作。2026 年 7 月底至 8 月初宣布 1,500 万美元 A 轮（一处写 1,510 万），Standard Capital 领投，累计约 3,000 万美元；投资方还有 YC、Vox Capital、Lingotto Innovation、Alumni Ventures、WestWave、Phaze Ventures 等。已用于 3 个国家 40 多名患者；公司自报剜除最快 30 分钟，对比文献平均约 90 分钟。已获加拿大与新西兰上市许可，称首批商业装机在两个月内；计划一年内发布更多自主功能。有评论认为其自主宣传超出已演示的能力。— [SV Post 2026-07-30](https://svpost.com/articles/andromeda-surgical-15m-series-a/)；[MassDevice](https://www.massdevice.com/andromeda-surgical-first-robot-assisted-prostate-procedures/)；[Max Robotics](https://www.max-robotics.com/en/companies/andromeda-surgical)（后两条摘要级）
- **Inner Logic**（原名 Semaphor / Semaphor Surgical）[KNOWN·二手·MED-HIGH]：巴尔的摩，约翰斯·霍普金斯衍生。创始人 Tito Porras（离开神经外科住院医培训创业，任 CEO）、Mathias Unberath（CTO）、Axel Krieger（首席机器人官）。2026-07-22 宣布 1,150 万美元种子轮，General Catalyst 与 Bison Ventures 共同领投。**它不造手术机器人**，做的是让器械厂在数千个虚拟病人上测试产品的仿真平台。客户与收入未披露。— [TechStartups](https://techstartups.com/2026/07/22/inner-logic-raises-11-5m-seed-to-build-ai-infrastructure-for-autonomous-surgery/)
- **Horizon Surgical Systems**（眼科，UCLA 衍生）[KNOWN·二手·MED，摘要级]：2025-10 宣布 Polaris 系统完成 10 例白内障手术、无不良事件；据二手报道 5 例由医生控制、5 例为监督式自主模式。地点说法冲突（萨尔瓦多的 Quesada 诊所，或洛杉矶地区）。有一项 30 人的早期可行性研究在招募。未向 FDA 提交；公司官网称未经 FDA 评估。融资：仅见 2024-10 的 3,000 万美元 A 轮，2026 年新融资未查到。— [MassDevice](https://www.massdevice.com/horizon-first-robotic-assisted-cataract-surgery/)；[MedTech Dive](https://www.medtechdive.com/news/in-eye-surgery-ucla-spinoff-aims-to-create-a-new-robotics-category/876484/)；[试验登记镜像](https://ctv.veeva.com/study/an-early-feasibility-prospective-single-arm-study-of-the-polaris-system)
- **ForSight Robotics**（以色列，眼科）[KNOWN·二手·MED，摘要级]：2025-06 完成 1.25 亿美元 B 轮，Eclipse 领投，Fred Moll、Adani Group 等参与，累计 1.95 亿美元。平台由 ORYOM 改名 JASPER。2026-04 宣布在马尼拉 Asian Eye Institute 完成首例人体「全程机器人辅助」白内障手术（「世界首例」是公司自称）。可行性试验 NCT07468409 招募中，预计 2027-04 完成。— [Business Wire 2025-06-24](https://www.businesswire.com/news/home/20250624465565/en/ForSight-Robotics-Secures-$125M-in-Series-B-Funding-Addressing-Global-Surgeon-Shortage-and-Exploding-Demand-for-Ophthalmic-Surgery)；[Glance 2026-04-15](https://glance.eyesoneyecare.com/stories/2026-04-15/forsight-robotics-performs-fih-robot-based-cataract-surgery/)；[ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT07468409)
- **Perceptive**（波士顿，牙科）[KNOWN·二手·MED，摘要级]：2024-07 宣布在哥伦比亚对一名人类患者完成全自动备牙；已融约 3,000 万美元，投资方含 Pacific Dental Services、YC、Ed Zuckerberg；无 FDA 许可，CEO 当时说距提交约五年。**2025–2026 年的新进展未查到。**— [Business Wire 2024-07-30](https://www.businesswire.com/news/home/20240730980575/en)；[IEEE Spectrum](https://spectrum.ieee.org/robot-dentist)；[STAT](https://www.statnews.com/2024/07/30/dental-ai-robotics-startup-perceptive-ed-zuckerberg/)

*已在卖辅助或单任务自动化的*
- **Moon Surgical**（巴黎 / 旧金山）[KNOWN·一手转载·MED-HIGH]：Maestro 是站在床边的助手臂，ScoPilot 让腹腔镜自动跟随选定的器械尖端。2026-06-09 发布软件 2.7 版，自称「multi-model intelligent platform」：自动摆位、增强版 ScoPilot、自动生成手术报告与编码（第一款第三方 AI 应用），开机时间缩短 40%。ScoPilot 的更新靠 FDA 已许可的预定变更控制计划推送。数据集「over 3,000 procedures」。— [Sofinnova 转载的新闻稿](https://sofinnovapartners.com/news/moon-surgical-expands-maestro-platform-into-multi-model-physical-ai)
- Moon Surgical 融资 [KNOWN·二手·MED，摘要级]：5,550 万美元一轮由 Sofinnova Partners 与 NVIDIA 的 NVentures 领投，累计约 9,000 万美元（2023 年口径）；2026 年新融资未查到。2026-07-22 与 Karl Storz 宣布商业合作。— [Fierce Biotech](https://www.fiercebiotech.com/medtech/waxing-moon-surgical-tech-maker-pulls-55m-and-robotics-maven-moll-its-orbit)；[MassDevice](https://www.massdevice.com/moon-surgical-karl-storz-collab-surgical-robotics/)
- **Vitestro**（荷兰，自主抽血）[KNOWN·一手·HIGH]：FDA 于 2026-08-19 经 De Novo 授权 Aletta，称首款此类机器人抽血设备；一名采血员最多看三台。— [FDA](https://fda.gov/news-events/press-announcements/fda-authorizes-first-its-kind-robotic-blood-draw-device)
- Vitestro 其他 [KNOWN·二手·MED，摘要级]：欧洲试验首针成功率 94.5%；B 轮 7,000 万美元（收官月份有 3 月与 5 月两种说法）；美国商用前还要做多中心试验。— [MedTech Dive](https://medtechdive.com/news/vitestro-secures-fda-nod-for-robotic-blood-draw-device/828358)；[MassDevice](https://massdevice.com/fda-authorizes-first-of-its-kind-robotic-blood-draw-device-vitestro-aletta/)
- **Neocis** [KNOWN·二手·LOW-MED，摘要级]：聚合站显示累计约 1.79 亿美元，最近一轮为 E-II；NVIDIA 风投参与过一笔 2,000 万美元（日期未核实，疑为 2024 年）；2025 年发布 Yomi S。未见把 Yomi 称为自主的来源。— [CB Insights](https://www.cbinsights.com/company/neocis)；[Dentistry Today](https://www.dentistrytoday.com/dental-robotics-leader-neocis-secures-20m-in-funding/)

*遥操作平台（自主不是当前卖点）*
- **MMI（Medical Microinstruments）** [KNOWN·二手·MED，摘要级]：Symani 2024-04-05 获 FDA De Novo；2025-12 解剖器械获许可；2026 年推出首款机器人显微缝线；2026-10 完成 1.25 亿美元 D 轮；一份资料称全球约 50 台、约 3,500 例。另有一项用显微外科治疗阿尔茨海默病的 REMIND 研究获 FDA 批准扩大入组。— [MedTech Dive](https://www.medtechdive.com/news/mmi-raises-125m-to-scale-up-in-robotic-microsurgery/832607/)；[MedCity News](https://medcitynews.com/2026/11/mmi-raises-125m-to-expand-robotic-microsurgery-and-explore-new-treatments/)
- **CMR Surgical** [KNOWN·二手·MED，摘要级]：2025-04 融资超过 2 亿美元（股权加债务），主要用于美国；Versius 2024 年获 FDA 许可用于成人胆囊切除；FDA 数据库有一份 Versius Plus 的 510(k) 文件 K261252，落款 2026-10-21，许可范围我没读到。CMR 称自己贡献了 NVIDIA Open-H 数据集里的大部分手术数据。— [Fierce Biotech](https://www.fiercebiotech.com/medtech/cmr-surgical-nets-200m-support-versius-robots-us-launch)；[FDA K261252](https://www.accessdata.fda.gov/cdrh_docs/pdf26/K261252.pdf)；[MassDevice](https://www.massdevice.com/cmr-surgical-nvidia-next-gen-training/)
- **Distalmotion** [KNOWN·二手·MED，摘要级]：2025-11 G 轮 1.5 亿美元；2026-01 获强生创新战略投资；2026-06 妇科多项适应证 510(k)；2026-08 腹壁疝；2026-10 最高 7,000 万美元债务融资，主攻日间手术中心。CB Insights 口径累计约 3.9 亿美元。— [MassDevice 债务融资](https://www.massdevice.com/distalmotion-secures-70m-loan-facility-for-asc-robotics-push/)；[MassDevice 妇科](https://www.massdevice.com/distalmotion-fda-expanded-gynecology-indications-dexter/)；[BioWorld 强生](https://www.bioworld.com/articles/727832-distalmotion-secures-investment-from-j-and-j-for-dexter)
- **Virtual Incision** [KNOWN·二手·MED，摘要级]：MIRA 2024-02 经 De Novo 获准用于结肠切除；2026-08-25 获 510(k) 用于良性子宫切除（FDA 文件 K260817）；最近一笔有据可查的融资是 2021-11 的 4,600 万美元 C 轮，2026 年新融资未查到。— [FDA K260817](https://www.accessdata.fda.gov/cdrh_docs/pdf26/K260817.pdf)；[The Robot Report](https://www.therobotreport.com/virtual-incision-raises-46m-miniature-surgical-robot/)
- **EndoQuest Robotics** [KNOWN·二手·MED，摘要级]：PARADIGM 关键试验 2026-01 获 FDA 批准完成入组，2026-07 宣布入组完成（6 名研究者做了 50 例机器人内镜黏膜下剥离）；之后提 De Novo；未获批。D-2 轮（2025-07）由 Crescent Enterprises 与 Fred Moll 共同领投。累计融资有 1.564 亿与 2.32 亿美元两个说法。— [Business Wire 2026-01-15](https://www.businesswire.com/news/home/20260115033912/en)；[MassDevice](https://www.massdevice.com/endoquest-robotics-completes-enrollment-in-surgical-robot-trial/)
- **Levita Magnetics** [KNOWN·二手·MED，摘要级]：2022-08 C 轮 2,600 万美元；Preqin 另列 2024-03 一笔约 2,011 万美元（未经一手确认）；2026 年消息未查到。— [The Robot Report](https://www.therobotreport.com/levita-magnetics-raises-26m-for-magnetic-assisted-robotic-surgery-platform/)
- **Vicarious Surgical** [KNOWN·二手·MED-HIGH，摘要级]：2026-03 因市值低于 1,500 万美元标准被纽交所启动退市，转场外交易；2026-07-21 报道称投资人表决立即关停并清算资产，器械厂商已签保密协议查看资料。— [Business Wire 2026-03-03](https://www.businesswire.com/news/home/20260303313673/en/Vicarious-Surgical-Receives-Delisting-Notice-From-NYSE)；[MassDevice](https://www.massdevice.com/robotics-developer-vicarious-surgical-shuts-down-to-liquidate-assets/)

*血管介入与远程取栓*
- **Remedy Robotics** [KNOWN·二手·MED-HIGH，摘要级]：2026-11-16 宣布 6,200 万美元 B 轮（澳媒记为 9,200 万澳元），DCVC 领投，新投资方有 UC Investments、Skip Capital、Hostplus；此前种子与 A 轮共 3,500 万美元。2025-10 在多伦多 Unity Health 与 Vitor Mendes Pereira 医生完成公司所称世界首批完全远程的神经介入手术。资金用于与加州大学合作的关键试验；N1 系统尚未在任何地方获批常规使用。— [HIT Consultant](https://hitconsultant.net/2026/11/16/remedy-robotics-raises-62-million-series-b-dcvc-endovascular-stroke-robotics/)；[MedTech Dive](https://www.medtechdive.com/news/remedy-robotics-raises-62m-capstans-mitral-replacement-robot-progresses/875061/)；[IEEE Spectrum](https://spectrum.ieee.org/telesurgery-stroke)
- **XCath** [KNOWN·一手新闻稿·MED，摘要级]：2026-03 完成 3,000 万美元 C 轮，Crescent Enterprises 与董事长 Fred Moll 共同领投，累计 9,200 万美元；完成首例远程机器人卒中病例（「Operation Robo Angel」）；Iris 系统获 FDA 突破性器械认定（BioWorld 2026-09 报道，日期待核）；未在任何国家获批。— [Business Wire 2026-03-12](https://www.businesswire.com/news/home/20260312760700/en/XCath-Secures-$30-Million-Series-C-to-Improve-Global-Outcomes-in-Neurovascular-Care)；[MassDevice](https://www.massdevice.com/xcath-first-telerobotic-stroke-procedure-iris/)
- **Sentante**（立陶宛）[KNOWN·二手·MED，摘要级]：2025-09 获 FDA 突破性器械认定；2026-02 进入 FDA 的全生命周期咨询项目；2026-05 获 CE；2026-08-25 宣布 CE 版平台开始商业部署，先做血管外科与介入放射；做过跨大西洋的灌注尸体模型远程取栓和一项 24 例远程手术的活体动物研究。融资未查到。— [Endovascular Today](https://evtoday.com/news/sentante-enters-fda-tap-program-for-remote-stroke-system)；[MassDevice](https://www.massdevice.com/sentante-brings-endovascular-physical-ai-to-surgical-robot/)

*平台与数据层*
- **Sovato** [KNOWN·一手新闻稿·MED-HIGH，摘要级]：2025-11 完成 2,600 万美元 B 轮，累计 4,100 万美元；Beringea 领投，Intuitive 作为新投资方加入，另有 Teladoc Health 等。平台不绑定具体机器人。2026-04 Intuitive 前首席数字官 Brian Miller 出任 CEO。计划 2027 年初与医院启动首批远程手术项目；尚未经 FDA 审查。PitchBook 写累计 5,400 万美元，与其他来源冲突。— [Business Wire 2025-11-04](https://www.businesswire.com/news/home/20251104481375/en/Sovato-Closes-Series-B-to-Advance-the-Worlds-First-and-Only-Remote-Robotic-Surgery-Procedure-Platform)；[MassDevice](https://www.massdevice.com/intuitive-evp-brian-miller-joins-sovato-ceo/)
- **Proximie** [KNOWN·二手·MED，摘要级]：2022-06 C 轮 8,000 万美元；累计 1.2 亿（CB Insights）或 1.36 亿美元（Caplight）；2026-03 推出「Data as a Product」把手术室数据商业化；2026-04 宣布与 NVIDIA 合作，基于其基础模型做智能手术室。2026 年股权融资未查到。— [Business Wire 2026-04-20](https://www.businesswire.com/news/home/20260420010687/en/)；[Caplight](https://www.caplight.com/company/proximie)

*大厂参照（非初创）*
- **Intuitive** [KNOWN·一手·MED-HIGH，摘要级]：2026-07 在机器人外科学会年会上提出五层路线——数据、洞察、术中引导、增强灵巧、监督式自主；称监督式自主是长期愿景，保留医生的责任与控制；演示了桑尼维尔到亚特兰大的远程手术（称仍在开发）。分析师口径：约 1,500 台 da Vinci 5 在场，生态年手术量超过 300 万例。**自动缝合功能与时间表：未查到。**— [Intuitive 投资者关系](https://investor.intuitivesurgical.com/news-releases/news-release-details/intuitive-shares-vision-ai-enabled-future-healthcare)；[Zacks](https://www.zacks.com/stock/news/2989424/can-ai-keep-isrg-ahead-of-rising-robotic-surgery-competition)
- **Medtronic / 强生** [KNOWN·一二手·MED，摘要级]：Medtronic 的 Hugo 2025-12 获 FDA 泌尿适应证许可，2026-02 完成美国首例；2026-07 发布基于 NVIDIA 工具的手术室计算平台 Touch Surgery Aide，首个实时应用是器械出视野提醒。强生 Ottava 2026-07 获 FDA De Novo（普外科），11 月签下首份商业合同。两者都没有自主手术功能的报道。— [Medtronic 2026-07-21](https://news.medtronic.com/2026-07-21-A-new-era-for-surgery-with-real-time-AI-Medtronic-to-unveil-Touch-Surgery-TM-Aide,-the-next-generation-compute-platform-for-the-operating-room-at-Society-of-Robotic-Surgery-2026)；[MedTech Dive](https://www.medtechdive.com/news/top-surgical-robotics-news-in-the-second-half-of-2026/876506/)

*其他 2026 年冒出来的小额融资（聚合站，LOW）*
- [KNOWN·二手·LOW，摘要级] Rosota 2026-07 种子约 100–110 万美元（「AI 原生手术机器人」）；Puncture Robotic 2026-04 B 轮约 1,450 万美元。细节未核实。— [NewMarketPitch](https://newmarketpitch.com/blogs/news/surgical-robotics-funding-news)

### Inferences
- [INFERRED·MED-HIGH] 钱和监管进展集中在「遥操作平台」和「远程」两类上（MMI 1.25 亿、Distalmotion 1.5 亿加 0.7 亿、CMR 2 亿多、Remedy 0.62 亿），而标着「自主」的公司单笔都在 0.3 亿美元以下，例外是眼科的 ForSight（1.25 亿）。a16z 文章说医疗机器人只拿到机器人融资的约 7%，这里看到的是：这 7% 里投给自主的又只是一小部分。
- [INFERRED·MED] 「从 Intuitive、Google、Physical Intelligence 出来专做手术基础模型的团队」这个设想，本次没有找到对应的公司。找到的新团队出身是 Palantir（Aleph）、自动驾驶卡车（Andromeda 的 CTO）、约翰斯·霍普金斯实验室（Inner Logic）。Intuitive 的人流向了远程手术平台 Sovato（CEO）。
- [INFERRED·MED] 眼科和牙科是自主走得最远的两个专科（Horizon 的 5 例监督式自主、Perceptive 的 1 例全自动），共同点是解剖结构刚性或半刚性、术前成像能精确对应术中。这和 a16z 文章说骨科因为骨头是刚性的所以适合早做是同一个理由。软组织里的缝合反而是最难的那一类。
- [INFERRED·MED] Vicarious Surgical 的清算是一个反例样本：上市融到钱的新构型机器人，在拿到许可前耗尽资金。离商业化的距离主要由监管路径和资金续航决定，不由演示效果决定。

### Gaps
- **收入**：表中所有公司的收入数字都未查到。「在售」不等于有披露的收入。
- 装机量：除 MMI（约 50 台，单一来源）外均未查到。Moon Surgical 的装机与医院数未查到。
- Andromeda 的商业装机是否如期在 2026 年秋落地、美国 FDA 路径：未查到。
- Horizon「5 例监督式自主」来自二手报道，没看到公司一手稿；具体是哪几个步骤由机器人执行：未查到。
- Perceptive、Levita、Neocis 的 2026 年进展：未查到。
- Levita 的 MARS 系统已获 FDA 许可、Neocis 的 Yomi 2016 年起获 FDA 许可、Moon Surgical 的 Maestro 2022–2023 年获 510(k)：这三条是我的训练记忆（[KNOWN·训练记忆·MED]），本次未取到 URL。
- 表里很多条目是摘要级，融资额一律按二手看待；聚合站之间的累计融资常有冲突（EndoQuest、Proximie、Sovato、Virtual Incision 的 C 轮金额）。
- Crunchbase / PitchBook 的完整档案在付费墙后，没有绕。
- 中国、韩国、日本的同类公司不在本次范围内，没有检索。

---

## 问题四：通用机器人基础模型公司有没有明确进入手术或医院

### Takeaway
明确进场的只有 NVIDIA，而且它卖的是工具和数据集，不是手术机器人：2026 年 GTC 发布了开放手术数据集 Open-H 和手术版基础模型 GR00T-H。Physical Intelligence、Figure、Skild、Google DeepMind 进入手术或医院的公开动作：**未查到**。

### Cited Findings
- [KNOWN·一手·MED-HIGH，摘要级] NVIDIA 在 2026 年 GTC 发布 Open-H-Embodiment：35 家合作方、776 小时手术视频、11 种机器人构型、4 类手术适应证。— [NVIDIA 博客](https://blogs.nvidia.com/blog/gtc-2026-news/)
- [KNOWN·一手（厂商自述）·MED，摘要级] GR00T-H：基于 Isaac GR00T 的视觉-语言-动作模型（一处写 30 亿参数），用约 600 小时 Open-H 数据训练，NVIDIA 称它在 SutureBot 基准上自主完成一次完整的端到端缝合。同时发布 Cosmos-H 手术仿真世界模型。**没有找到独立复现或第三方基准结果。**— [NVIDIA Healthcare 的 X 帖](https://x.com/NVIDIAHealth/status/2034038372495167495)；[2 Minute Medicine](https://www.2minutemedicine.com/nvidia-gtc-2026-unveils-isaac-gr00t-foundation-model-for-surgical-robotics/)
- [KNOWN·二手·MED，摘要级] NVIDIA 2026-07 开源医疗机器人仿真框架（Isaac for Healthcare 下），可并行 8,192 个环境，称把手术强化学习训练从 5 小时以上降到 2 分钟以内。— [NewsLantern 2026-07-23](https://newslantern.com/news/8626/2026-07-23/nvidia-open-sources-medical-robot-simulator-that-cuts-surgical-ai)
- [KNOWN·一二手·MED，摘要级] 采用 NVIDIA 医疗机器人技术的公司：CMR Surgical（称贡献了 Open-H 的大部分手术数据）、Moon Surgical、Rob Surgical、Medtronic（Touch Surgery Aide）、Proximie、EndoQuest。NVentures 还是 Moon Surgical 的领投方之一。— [MassDevice / CMR](https://www.massdevice.com/cmr-surgical-nvidia-next-gen-training/)；[Yahoo / EndoQuest](https://tech.yahoo.com/computing/articles/endoquest-taps-nvidia-endoluminal-robot-130045940.html)
- [KNOWN·一手·MED，摘要级] NVIDIA 的一份投资者新闻稿把 CMR Surgical、Medtronic、Figure、Skild AI 并列为在其技术上构建物理 AI 的公司。这是同一个技术生态的名单，不是 Figure 或 Skild 的手术合作。— [NVIDIA 投资者关系](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-and-Global-Robotics-Leaders-Take-Physical-AI-to-the-Real-World/default.aspx)
- [KNOWN·一手·MED-HIGH] Physical Intelligence 的进场方式是间接的：a16z 的长文把它的开源预训练模型 openpi 列为手术机器人团队可以复用的底座。— [a16z](https://a16z.com/infinite-hands-healthcares-robotics-moment/)
- [KNOWN·一手·MED，摘要级] Google DeepMind 2026-07-30 发布 Gemini Robotics 2 系列（全身控制、灵巧操作、多机协作），演示是工业和家务任务，没有医疗。— [DeepMind](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/)
- [KNOWN·二手·MED，摘要级] 人形机器人进手术室的线索来自医院和高校而不是这几家模型公司：UCSD 的遥操作人形胆囊切除（见问题二）；三星首尔医院牵头韩国 ARPA-H 项目，开发人形手术助手并计划 2026-09 公开展示。— [Financial News 2026-09-09](https://en.fnnews.com/news/202609091006355229)

### Inferences
- [INFERRED·MED-HIGH] 通用模型公司对手术的态度是「提供底座，不碰器械」。原因在监管：做成医疗器械要走 FDA，这不是通用模型公司的商业模式。NVIDIA 的位置和它在别处一样——卖训练和仿真用的算力与工具，让器械厂去承担临床和监管。
- [INFERRED·MED] 数据的归属值得注意：CMR 自称贡献了 Open-H 的大部分数据，即一家遥操作平台公司把数据放进了开放数据集。这和 a16z 文章「手术数据是护城河」的说法方向相反，至少说明并非所有持有数据的公司都把它当独占资产。
- [INFERRED·LOW-MED] GR00T-H 在 SutureBot 上「完成一次端到端缝合」是台架基准上的单任务演示，成功率、试验次数我都没看到。按厂商自述、无外部锚处理。

### Gaps
- Physical Intelligence、Figure、Skild 与任何手术机器人公司或医院的正式合作、试点或产品：**未查到**。
- Google DeepMind / Google Research 在手术机器人上的 2026 年工作：**未查到**。
- GR00T-H 的论文、成功率和独立评测：未查到，模型版本名在不同来源间也不一致（出现过 GR00T-H-N1.7）。
- 人形机器人公司在医院里做非手术杂务（运送、消毒等）的部署情况：本次没有专门检索。

---

## 问题五：「先从简单繁重的工作积累经验」这条路线，谁最接近

### Takeaway
最贴合这条路线的是 Moon Surgical：先卖一个已获 FDA 许可的持镜助手，靠已获许可的变更控制计划往已装机的设备上推送更新，并且公开说在用 3,000 多例手术的数据持续训练。Andromeda 是同一思路的早期版本。Intuitive 讲的是同一个阶梯但规模大几个数量级。a16z 自己投的 Aleph 走的是相反的路：先做自主，没有在售产品。

### Cited Findings
- [KNOWN·一手转载·MED-HIGH] Moon Surgical：ScoPilot 的增强「enabled by Moon Surgical's FDA-cleared Predetermined Change Control Plan」，训练数据来自「over 3,000 procedures」里新观察到的器械和临床配置；2.7 版把自动化扩展到术前摆位和术后文书；并上架了第一款第三方 AI 应用，把自己定位成「a platform for deploying AI solutions in the operating room」。— [Sofinnova 转载的新闻稿](https://sofinnovapartners.com/news/moon-surgical-expands-maestro-platform-into-multi-model-physical-ai)
- [KNOWN·二手·MED] Andromeda Surgical：CEO 的表述是先「helping surgeons treat more patients at a consistently higher standard」，系统目前是医生在环，计划一年内发布更多自主功能，并扩展到更多术式。— [SV Post](https://svpost.com/articles/andromeda-surgical-15m-series-a/)
- [KNOWN·一手·MED-HIGH，摘要级] Intuitive 的五层阶梯：数据 → 洞察 → 术中引导 → 增强灵巧 → 监督式自主；力反馈被说成是迈向「automated instrument control」的核心。— [Intuitive 投资者关系](https://investor.intuitivesurgical.com/news-releases/news-release-details/intuitive-shares-vision-ai-enabled-future-healthcare)
- [KNOWN·二手·MED，摘要级] Horizon Surgical：同一套 Polaris 系统既能由医生控制，也能跑监督式自主模式，首批 10 例各占一半。— [MedTech Dive](https://www.medtechdive.com/news/in-eye-surgery-ucla-spinoff-aims-to-create-a-new-robotics-category/876484/)
- [KNOWN·一手·HIGH] Vitestro：从最简单的无创任务切入并已获 FDA 授权，一人监督三台——这正是 a16z 长文排在第一位的切入点。— [FDA](https://fda.gov/news-events/press-announcements/fda-authorizes-first-its-kind-robotic-blood-draw-device)
- [KNOWN·一手·MED-HIGH] a16z 长文对这条路线的原话框架：横向路径是自动化「repetitive, bounded tasks」，缝合是例子；并描述了部署越多、数据越多、与医院关系越深的复利循环。— [a16z](https://a16z.com/infinite-hands-healthcares-robotics-moment/)
- [KNOWN·一手·HIGH] 反例 Aleph Surgical：自述阶段是研究，目标是能学任何手术的自主机器人，硬件自研，目前只有实验室演示。— [jobs.a16z.com](https://jobs.a16z.com/company/aleph)

### Inferences
按「已经在卖辅助功能」「有往已装机设备上推更新的监管通道」「公开说在用临床数据训练」「自主功能已在人体上用过」四条打分（[INFERRED·MED]，是我的归类，不是任何来源的排名）：

| 公司 | 在卖辅助功能 | 有更新通道 | 公开用临床数据训练 | 自主已上人体 | 判断 |
|---|---|---|---|---|---|
| Moon Surgical | 是 | 是（已许可的变更控制计划） | 是（3,000+ 例） | 是，但只是持镜 | 最贴合 |
| Intuitive | 是 | 未查到 | 是（规模最大） | 未查到 | 同一阶梯，体量不同 |
| Andromeda | 即将（加拿大、新西兰） | 未查到 | 未查到 | 未查到 | 思路相同，早一个阶段 |
| Horizon | 否 | 否 | 未查到 | 是（5 例监督式自主） | 自主先行，尚无产品 |
| Vitestro | 即将（美国还要试验） | 未查到 | 未查到 | 是（抽血） | 无创单任务，不通向手术 |
| MMI / CMR / Distalmotion | 是 | 未查到 | CMR 贡献了开放数据 | 否 | 有装机和数据，没讲自主 |
| Aleph | 否 | 否 | 否 | 否 | 相反路线 |

- [INFERRED·MED] 这条路线里最稀缺的不是模型，而是「在手术室里已经有一台获许可的设备，并且有合法通道更新它」。在本次查到的初创公司里，只有 Moon Surgical 公开具备这两样。
- [INFERRED·MED] 但 Moon Surgical 自动化的是持镜、摆位、写报告，没有一样是接触组织的动作。从持镜到缝合之间还隔着一级完全不同的风险和监管门槛；它的数据（镜头视频加助手臂位姿）是否足以训练缝合，没有公开证据。**「最贴合路线」不等于「离自主缝合最近」。**
- [INFERRED·MED] 没有任何一家公司在卖「机器人自动关腹 / 缝合」这个功能。a16z 把缝合当成横向切入点，目前在商业上是一个空位：学术界在台架上做，Aleph 在实验室里演示，装机的公司都没有把它列为产品功能。
- [INFERRED·LOW-MED] 数据量上，Intuitive 的年 300 万例对比 Moon 的累计 3,000 例，差三个数量级 [COMPUTED：3,000,000 ÷ 3,000 = 1,000 倍]。如果数据规模决定自主的进度，初创公司在这条路线上天然落后；初创公司的机会更可能在大厂没有装机的专科（眼科、泌尿内镜、牙科、血管介入）。

### Gaps
- 各家设备是否真的记录了能用于训练自主策略的数据（器械运动学、力、同步视频），以及医院合同是否允许这样用：未查到。
- Moon Surgical 的装机量、收入、ScoPilot 的实际使用率：未查到。
- 是否有公司已向 FDA 提交过软组织手术中「机器人自主执行接触组织的步骤」的申请：未查到。
- Intuitive 是否有类似的变更控制计划用于 AI 功能：未查到。
- 「每台手术省 15–20 分钟」的任何测量数据（关腹或缝合实际耗时、机器人能否更快）：未查到，这个数字目前只有播客里的口头说法。
