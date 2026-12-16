# 生物药研发实验室 / 分析 / 质控环节：绕不开的供应商（截至 2026-12-16）

> 读法说明
> - 标签：`[KNOWN]` = 有引用来源明说；`[KNOWN 凭训练记忆]` = 来自模型训练记忆（截止约 2026 年中以前，**本轮未联网复核**）；`[COMPUTED]` 计算；`[INFERRED]` 推断；`[GUESS]` 无依据。后跟置信度 HIGH / MED / LOW。
> - 「(摘)」= 该事实取自搜索引擎返回的摘要，**原页面我没有打开逐字核对**，置信度已相应下调。
> - 「为什么绕不开」三分类：**(a)** 监管/药典要求或引用，或已写进注册申报的已验证方法；**(b)** 技术上只有一两家能供；**(c)** 只是习惯、装机量、软件/数据锁定。
> - 市场研究公司的份额数字一律是**二手估算**，口径互不一致，只能当方向看。
> - 没能打开的一手源：Charles River 2025 10-K（ir.criver.com 返回 403）、Maravai 10-K 全文后 80%、Mettler 投资者日 PDF、Bio-Techne FY2026 10-K、Thermo/Danaher/Agilent/Bruker/Illumina/Revvity/Sartorius/Corning 年报。凡涉及这些公司的份额，本笔记**没有**一手数字。
> - 只为理解，不含买卖建议和目标价。

---

## 1. 表征仪器：质谱、液相、色谱数据系统、毛细管电泳、BLI/SPR、冷冻电镜、流式、测序、单细胞、抗体发现平台

### Takeaway
真正「硬锁」的只有一处：**色谱数据系统 Waters Empower**（数据完整性 + 已验证方法 + 历史数据库，属 (a)+(c) 叠加）；其余大多是 (b) 技术领先（Thermo Orbitrap、Thermo 冷冻电镜、Illumina 短读长）或 (c) 装机量与习惯（Biacore、BD 流式、10x）。**本轮没有找到任何一家的一手份额数字**，能找到的最硬证据是 Waters 自报的「约 80% 新药申报数据经 Empower 提交」。

### Cited Findings

**色谱数据系统（CDS）——Waters Empower**
- Waters 自称：约 80% 的新药申报（FDA、EMA、NMPA）来自使用 Empower 的公司；脚注口径为 FDA 2023–2025、EMA/NMPA 2023–2024，来源是「Waters 内部分析」。`[KNOWN·MED]`(摘；厂商自报，未经独立核实；且度量的是「申报公司用了 Empower」，不是「QC 实验室份额」) — [Waters 2026-04 新闻稿（Barchart 转载）](https://www.barchart.com/story/news/36044983/waters-boosts-lab-productivity-and-sample-throughput-with-launch-of-its-charged-aerosol-detector-designed-for-empower-software)；[Waters Empower 产品页](https://www.waters.com/empower)
- 第三方对比文章把 CDS 归为三家主力：Waters Empower、Agilent OpenLab、Thermo Chromeleon，并复述同一个 80%。`[KNOWN·LOW]`(摘；该文是内容营销性质) — [IntuitionLabs 对比](https://intuitionlabs.ai/pdfs/empower-vs-openlab-vs-chromeleon.pdf)
- Waters 持续把别家/自家检测器（电雾式检测器、多角度光散射）接进 Empower，卖点就是「QC 合规简化」。`[KNOWN·MED]`(摘) — [Finviz 转载 Waters 新闻稿](https://finviz.com/news/47630/waters-integrates-multi-angle-light-scattering-detectors-with-empower-software-for-improved-biologics-quality-control-and-simplified-regulatory-compliance)
- 为什么锁得死：21 CFR Part 11 / EU GMP Annex 11 要求电子记录有审计追踪、权限、电子签名；换 CDS 意味着计算机化系统重新验证、方法（积分参数、自定义计算、报告模板）重建、历史原始数据要么迁移要么保留旧系统只读多年。`[KNOWN 凭训练记忆·HIGH]`
- 分类：**(a)+(c)**。法规并不指定 Empower，但「已验证状态 + 数据保留义务」使更换成本极高。`[INFERRED·HIGH]`

**液相色谱（HPLC/UPLC）**
- 能查到的只有排名、没有百分比：MarketsandMarkets（2020 年代初的版本）排 Waters 第一、Agilent 第二、Shimadzu 第三；另一家把 Waters、Agilent、Thermo、Shimadzu、Danaher 列为前五。`[KNOWN·LOW]`(摘；二手，年份旧) — [MarketsandMarkets HPLC](https://www.marketsandmarkets.com/ResearchInsight/hplc-market.asp)；[Mordor HPLC 公司](https://www.mordorintelligence.com/industry-reports/high-performance-liquid-chromatography-market/companies)
- 中国市场：一份券商研报称外资（Agilent、岛津、Thermo 等）仍占国内色谱仪 8 成以上。`[KNOWN·LOW]`(摘；二手研报) — [东方财富研报 PDF](https://pdf.dfcfw.com/pdf/H3_AP202604051821026358_1.pdf)
- 硬件本身可替换性高于软件：ICH Q2(R2)/Q14（2023-11 定稿）与 USP <621> 允许在规定范围内调整色谱条件，跨厂商转移方法需要做方法转移/桥接，但不是不可能；真正的黏性来自 CDS 和色谱柱（柱子型号常被写进注册方法）。`[KNOWN 凭训练记忆·MED]`
- 分类：仪器 **(c)**；写进方法的色谱柱 **(a)**。`[INFERRED·MED]`

**高分辨质谱**
- 未查到可靠的公司级份额。MarketsandMarkets 把 Thermo、Agilent、Waters 称为「主要参与者」，Shimadzu、Bruker 为第二梯队；其环境质谱细分给 Agilent、Thermo 各 20–25%，Waters、Danaher 各 15–20%，Bruker 5–10%——这是**细分市场**，不能外推到生物药表征。`[KNOWN·LOW]`(摘；二手) — [MarketsandMarkets 质谱](https://www.marketsandmarkets.com/ResearchInsight/mass-spectrometry-market.asp)；[环境质谱细分](https://www.marketsandmarkets.com/ResearchInsight/environmental-mass-spectrometry-companies.asp)
- LC-MS 占质谱市场约 57.5%（2025，同一家估算）。`[KNOWN·LOW]`(摘)
- Orbitrap 分析器是 Thermo 专有（Exploris、Astral、Tribrid）；生物药里的肽图、完整分子量、多属性方法（MAM）、宿主蛋白鉴定大量在 Orbitrap 上开发。竞争者：Sciex ZenoTOF、Waters Xevo/BioAccord、Agilent 65xx Q-TOF、Bruker timsTOF。`[KNOWN 凭训练记忆·HIGH]`
- 关键区别：质谱在生物药里**主要用于表征和可比性研究，放行检验用得少**；放行仍以液相-紫外、毛细管电泳、ELISA 为主，所以质谱的黏性是 (b)+(c) 而非 (a)。`[KNOWN 凭训练记忆·MED]`
- 分类：Orbitrap **(b)** 偏弱（有功能等价的飞行时间路线）+ **(c)**。`[INFERRED·MED]`

**毛细管电泳（CE-SDS、icIEF）**
- Sciex（Danaher）PA 800 Plus 定位为研发、QC、放行的单毛细管系统，带 Part 11 功能；BioPhase 8800 为 8 通道并行。`[KNOWN·MED]`(摘；厂商资料) — [Sciex CE-SDS 介绍](https://sciex.com/applications/pharma-and-biopharma/ce-sds-fundamentals-for-protein-purity-analysis-in-biopharma)
- Bio-Techne（ProteinSimple）Maurice 同时做 CE-SDS 和成像等电聚焦，厂商白皮书称与 USP <129> 单抗方法等效。`[KNOWN·MED]`(摘；厂商资料) — [Bio-Techne Maurice 白皮书](https://resources.bio-techne.com/bio-techne-assets/docs/literature/WP_Maurice_CE-SDS.pdf)
- 份额：**未查到**任何独立数字。业内通行说法是 PA 800 Plus 是放行用 CE-SDS 的事实标准、ProteinSimple（iCE3 → Maurice）是成像等电聚焦的事实标准。`[KNOWN 凭训练记忆·MED]`
- 分类：**(a)**（电荷异质性/纯度方法连同仪器平台写进申报）+ **(b)**（成像等电聚焦长期近乎单一来源）。`[INFERRED·MED]`

**BLI / SPR（分子相互作用）**
- 未查到厂商级份额。市场研究只说 SPR 是无标记检测中最大的技术分支。`[KNOWN·LOW]`(摘) — [MarketsandMarkets 无标记检测](https://www.marketsandmarkets.com/Market-Reports/label-free-detection-market-32435593.html)
- Sartorius 状告 Gator Bio 侵犯 BLI 专利：美国国际贸易委员会最终认定「无违规」，Sartorius 未上诉；2026-02 北加州联邦法院驳回追加的侵权主张，余案搁置。`[KNOWN·MED]`(摘；来源是 Gator Bio 自己 2026-08-26 的新闻稿，另有行业媒体报道 ITC 结案) — [Gator Bio 新闻稿](https://www.prweb.com/releases/gator-bio-wins-key-us-patent-rulings-in-its-dispute-with-sartorius-302859183.html)；[Life Sciences IP Review](https://www.lifesciencesipreview.com/biotechnology/itc-concludes-row-over-biotech-lab-equipment-between-us-and-german-rivals)
- Cytiva（Danaher）Biacore 是 SPR 的参照平台，动力学数据在申报资料中最常见；Sartorius 2020 年从 Danaher 手里买下 ForteBio（Octet）。替代者：Carterra LSA（高通量表位分箱）、Bruker Sierra、Nicoya、Gator Bio。`[KNOWN 凭训练记忆·HIGH]`
- 分类：**(c)** 为主；Octet 的 BLI 专利护城河在美国已被 ITC 裁决削弱 → 不是 (b)。`[INFERRED·MED]`

**冷冻电镜**
- 一份市场研究称 Thermo Fisher 2025 年份额「超过 65%」，前五家（Thermo、JEOL、Hitachi High-Tech、Gatan/AMETEK、Zeiss）合计 95%；市场规模估算 2025 年 15 亿美元，另一家说 2026 年 20 亿美元，差距大。`[KNOWN·LOW]`(摘；二手；搜索摘要未注明 65% 出自下列哪一家) — [Meticulous Research](https://www.meticulousresearch.com/product/cryo-electron-microscopy-cryo-em-market-7276)；[Grand View Research](https://www.grandviewresearch.com/industry-analysis/cryo-electron-microscopy-market-report)
- Thermo 2025-04 发布 Krios 5；JEOL CryoARM 是高端唯一实质对手。`[KNOWN·MED]`(摘) — 同上
- 冷冻电镜是**发现/结构生物学工具，不进 QC**，没有药典或方法验证约束。`[KNOWN 凭训练记忆·HIGH]`
- 分类：**(b)**。`[INFERRED·HIGH]`

**流式细胞术**
- **结构变化（2026-02）**：BD 的生物科学与诊断业务于 2026-02-09 通过反向莫里斯信托并入 Waters，BD 股东持合并后公司约 39.2%，BD 获现金 40 亿美元；原 BD Biosciences 现名 Waters Biosciences。所以「BD 流式」现在是 **Waters** 的。`[KNOWN·HIGH]` — [Chromatography Online 2026-02-10](https://www.chromatographyonline.com/view/waters-completes-combination-with-bd-biosciences-and-diagnostic-solutions-businesses)；[R&D World](https://www.rdworldonline.com/waters-closes-deal-for-bd-biosciences-diagnostics-assets-reorganizes-into-four-divisions/)；[BD 公告](https://www.bd.com/en-sea/about-bd/news-and-media/news/2026/bd-waters-biosciences-diagnostics-deal)
- 份额：未查到收入口径。CiteAb（按论文引用，不是销售额）称 BD 多年明显领先，Beckman Coulter、Thermo 进入前三，Thermo 引用份额约 4%；Cytek Aurora 进入前 20 产品。MarketsandMarkets 称前四家合计 60–70%。`[KNOWN·LOW]`(摘) — [CiteAb 流式仪器](https://blog.citeab.com/flow-cytometry-market-instrument-suppliers-to-watch/)；[MarketsandMarkets 流式](https://www.marketsandmarkets.com/ResearchInsight/flow-cytometry-market.asp)
- 分类：**(c)**（装机量、抗体-荧光素配色方案、FlowJo 软件也属原 BD）；细胞治疗放行里的流式方法一旦验证则变 **(a)**。`[INFERRED·MED]`

**测序**
- 中国 2025-02-04 把 Illumina 列入不可靠实体清单，2025-03-04 起禁止其测序仪进口；Illumina 自述该禁令 2025-11-10 解除，但公司仍在清单上，仪器采购需政府批准。中国约占 Illumina 销售额 7%（2025 年初报道）。`[KNOWN·MED]`(摘) — [Illumina 声明](https://www.illumina.com/company/news-center/feature-articles/illumina-s-response-to-unreliable-entities-list-.html)；[MedTech Dive](https://www.medtechdive.com/news/Illumina-China-sequencer-import-ban/741773/)
- 美方反向动作（2026-10）：美国国土安全部把 MGI Tech 和 BGI 实体列入《维吾尔强迫劳动预防法》实体清单，覆盖其测序仪、试剂进口；MGI 约 8% 收入来自美洲。`[KNOWN·MED]`(摘；单一媒体) — [Asia Times 2026-10](https://asiatimes.com/2026/10/pre-apec-us-ban-on-chinese-genomic-giant-widens-biotech-decoupling/)
- Illumina 全球短读长份额：**未查到**本轮可引用的数字。常见说法是装机/数据量约 80%。`[KNOWN 凭训练记忆·MED]`
- 生物药中的用途：细胞库遗传稳定性、外源病毒检测（ICH Q5A(R2)，2023-11 定稿，明确接受二代测序替代部分体内试验）。这让测序开始带上 (a) 属性，但指南不指定厂商。`[KNOWN 凭训练记忆·MED]`
- 分类：Illumina **(b)** 偏弱 + **(c)**；PacBio / Oxford Nanopore 在长读长各自 **(b)**。`[INFERRED·MED]`

**单细胞**
- MarketsandMarkets：10x Genomics 是测序前环节的领导者，前五家合计 70–75%；另一网站给 10x 约 47%，但未定义口径。`[KNOWN·LOW]`(摘；二手，口径不明) — [MarketsandMarkets 单细胞](https://www.marketsandmarkets.com/ResearchInsight/single-cell-sequencing-market.asp)
- 10x 2026 年二季度收入同比 −12.23%。`[KNOWN·LOW]`(摘；聚合站 CSIMarket，未对财报核实) — [CSIMarket](https://csimarket.com/stocks/TXG-Competitors)
- 分类：**(c)**；纯研究工具，无监管锁定。对手 Parse、Scale Bio、BD Rhapsody（现属 Waters）、华大/新格元等。`[KNOWN 凭训练记忆·MED]`

**抗体发现平台**
- Bruker 2023 年收购 PhenomeX（原 Berkeley Lights + IsoPlexis）；旧资料称 PhenomeX 合计装机 400 多台（含 IsoPlexis 仪器，日期不明）。2025-04 推出小型机 Beacon Discovery。`[KNOWN·MED]`(摘) — [Bruker 新闻稿](https://www.businesswire.com/news/home/20250424150192/en/Bruker-to-Launch-Beacon-Discovery%E2%84%A2-at-AACR-2025-Expanding-Access-to-Live-Single-Cell-Functional-Analysis)
- AbCellera、OmniAb、Twist Biopharma 的合作方数量与份额：**未查到**（搜索无结果）。
- 抗体发现路线很多（杂交瘤、噬菌体/酵母展示、转基因鼠如 OmniAb / 百奥赛图 RenMab / 和铂 Harbour Mice、单 B 细胞、AI 设计），没有任何一家是必经之路。`[KNOWN 凭训练记忆·HIGH]`
- 分类：**都不算绕不开**；若硬要归类是 (c)。转基因鼠平台带专利许可费/里程碑，属合同锁定而非技术锁定。`[INFERRED·MED]`

### Inferences
- 表征仪器里对「供应商议价权」贡献最大的是**软件和已验证方法**，不是硬件性能。Empower 是唯一一个可以说「大多数 QC 实验室实际上换不掉」的产品。`[INFERRED·MED]`
- Waters 并入 BD 生物科学后，同时握有 QC 液相 + CDS + 流式 + 单细胞（Rhapsody），是 2026 年该领域最大的版图变化。`[INFERRED·HIGH]`
- 发现阶段工具（冷冻电镜、单细胞、抗体平台）份额可以很高但**没有监管黏性**，客户预算一收缩就砍，10x 的收入下滑是旁证。`[INFERRED·MED]`

### Gaps
- 质谱、液相、流式、BLI/SPR、CE 的**公司级收入份额**：没有一手披露，付费报告看不到。
- Empower 在 QC 实验室的装机占比（非「申报公司」口径）：未查到。
- Thermo 10-K、Danaher 10-K、Agilent、Bruker、Sartorius 年报对各产品线的市场地位表述：本轮未打开。
- AbCellera / OmniAb / Twist 2026 年合作数据：未查到。
- Illumina 2026 年在华实际出货恢复程度：未查到。

---

## 2. 放行与安全性检测：内毒素、无菌/快速微生物、支原体、宿主细胞蛋白、残留 DNA、颗粒、容器密封、病毒清除与细胞库检定

### Takeaway
这一段是 **(a) 类最集中**的地方：检测项目本身是药典强制的，但药典**规定方法、不指定厂商**；供应商的锁定来自「试剂/试剂盒写进已批准的质量标准后，换供应商要做桥接验证并可能报变更」。Cygnus（Maravai）的宿主蛋白试剂盒和 Charles River 的 Endosafe 是两个最接近事实标准的例子，但**两者的份额我都没找到一手或可靠二手数字**。

### Cited Findings

**内毒素（鲎试剂与重组替代）**
- USP <86>「使用重组试剂的细菌内毒素检查」：2024-07 微生物专家委员会批准，2024-11 提前发布，**2025-05 正式生效**；同时覆盖重组级联试剂（rCR）和重组 C 因子（rFC）。USP 明确现用鲎试剂（<85>）者可继续使用。`[KNOWN·HIGH]` — [USP 2024-11 公告](https://usp.org/node/427981)；[USP 2024-07 公告](https://usp.org/node/299366)
- Charles River 自述 <86> 不取代也不改变 <85> 的鲎试剂选项，并借此推 Endosafe Trillium（rCR，2024-01 上市）。`[KNOWN·MED]`(厂商来源) — [Charles River 评述](https://www.criver.com/insights/road-regulatory-approval-recombinant-cascade-reagents-usp-approves-chapter-86)
- FDA 2026 年更新了《热原与内毒素检测问答》，支持在质控中用非动物方法替代家兔热原试验等动物方法。`[KNOWN·MED]`(经 WebFetch 小模型转述 FDA 页面) — [FDA 新方法学页面](https://www.fda.gov/science-research/science-and-research-special-topics/new-approach-methodologies-nams)
- 份额：只有一条陈旧二手——MarketsandMarkets 称 2019 年热原检测市场 Charles River 第一、Lonza 第二。鲎试剂法占热原/内毒素检测市场 61–66%（两家机构估算不一）。`[KNOWN·LOW]`(摘；二手) — [MarketsandMarkets 热原检测](https://www.marketsandmarkets.com/ResearchInsight/pyrogen-testing-market.asp)
- 供应商格局：鲎试剂在美国是 FDA 许可的生物制品，持证厂家只有少数几家（Charles River、Lonza、Associates of Cape Cod、Fujifilm Wako）；Charles River 的 Endosafe 卡盒 + 读数仪是「剃刀-刀片」模式。重组路线：Lonza PyroGene（rFC，最早）、bioMérieux ENDONEXT（rFC）、Associates of Cape Cod PyroSmart NextGen（rCR）、Fujifilm Wako PYROSTAR Neo（rCR）、Charles River Trillium（rCR）。欧洲药典 2.6.32（rFC）2021 年起生效。`[KNOWN 凭训练记忆·MED]`
- 分类：检测本身 **(a)**（USP <85>/<86>、欧洲药典 2.6.14/2.6.32）；鲎试剂供应商因 FDA 许可门槛属 **(b)** 偏寡头；Endosafe 卡盒平台 **(c)**。<86> 生效后重组试剂不再需要按「替代方法」逐品种做完整验证，**降低了**换出鲎试剂的门槛，但已获批产品换试剂仍需可比性数据。`[INFERRED·MED]`

**无菌与快速微生物方法**
- USP <72>（基于呼吸的方法）2025-08-01 生效，bioMérieux 称其 BacT/ALERT 是该章的参照方法之一；USP <73>（ATP 生物发光，对应 Charles River 的 Celsis）同为 2025-08 生效；USP <74>（固相细胞计数）在途。这些章节主要面向短有效期产品（细胞与基因治疗）。`[KNOWN·MED]`(摘；主要来源是厂商博客) — [bioMérieux](https://www.biomerieux.com/us/en/education/resource-hub/pharma-quality-control/scientific-library/Embrace-the-Future-of-Microbial-Detection-in-Cell-and-Gene-Therapy-with-USP-72.html)；[Eurofins 2025 秋季通讯](https://www.eurofins.com/biopharma-services/media/pharma-newsletters/eurofins-biopharma-services-newsletter-42-fall-2025/adoption-of-new-rapid-microbiological-methods)
- 这些新章节在被品种各论引用前不是强制的；USP <71> 仍是药典无菌检查的基准，替代方法需按 <1223> 验证。`[KNOWN·MED]`(摘) — [PharmTech 2026-01](https://www.pharmtech.com/view/rapid-sterility-test-considerations)
- Rapid Micro Biosystems（Growth Direct）的份额、装机量：**未查到**。
- 分类：无菌检查 **(a)**；BacT/ALERT、Celsis 被药典章节写成参照技术后，接近「被药典点名的技术路线」，各自近似单一来源 → **(a)+(b)**，但仅限快速方法这一小块。传统 14 天培养法的培养基和隔离器供应商多，可替换。`[INFERRED·MED]`

**支原体**
- Eurofins 通讯称核酸扩增法已被各主要监管区接受为药典支原体方法的替代。`[KNOWN·MED]`(摘) — [Eurofins 通讯](https://www.eurofins.com/biopharma-services/media/pharma-newsletters/eurofins-biopharma-services-newsletter-42-fall-2025/adoption-of-new-rapid-microbiological-methods)
- 试剂盒：Thermo MycoSEQ、Roche MycoTOOL、Sartorius Microsart 是三大商品化核酸法；药典依据 USP <63>、欧洲药典 2.6.7。份额与 2.6.7 修订状态：**未查到**。`[KNOWN 凭训练记忆·MED]`
- 分类：检测 **(a)**；供应商至少三家 → 对单一厂商是 **(c)**，一旦某试剂盒写进放行方法即 (a)。`[INFERRED·MED]`

**宿主细胞蛋白（HCP）——Cygnus / Maravai 是不是事实标准？**
- Maravai FY2025 10-K：Cygnus 分部占全年收入 36%；自述「在检测宿主细胞蛋白的分析方法上获全球认可」；竞争对手只写「杂质检测试剂盒供应商和定制方法开发公司」，**不点名、不给份额**。风险因素里披露过试剂盒「可能的稳定性漂移」。`[KNOWN·MED]`(经 WebFetch 小模型读取第三方镜像的前 10 万字符，未读完全文) — [Maravai 10-K 镜像（Boardroom Alpha）](https://www.boardroomalpha.com/sec/mrvi-10-k-2026-02-26-0001823239-26-000011)
- Maravai 官网称 Cygnus 是「生物工艺杂质检测与分析的领导者」，并称 29 个获批 CAR-T 细胞与基因疗法 29 个都依赖 Cygnus 检测方案。`[KNOWN·LOW]`(摘；厂商营销口径，未核实计数方法) — [Maravai 品牌页](https://www.maravai.com/brands/)
- 2026 年三季度 Cygnus 收入同比 +7.5%，由宿主蛋白和 ELISA 试剂盒需求带动。`[KNOWN·MED]`(摘) — [Maravai 三季报（Finviz 转载）](https://finviz.com/news/415795/maravai-lifesciences-reports-third-quarter-2026-financial-results)
- Cygnus 试剂盒覆盖 25 种以上表达系统。`[KNOWN·LOW]`(摘；Biocompare 厂商专题) — [Biocompare](https://www.biocompare.com/617410-Cygnus-Technologies-Advancing-Biopharmaceutical-Development-Through-Gold-Standard-Analytical-Solutions/)
- USP <1132>（2015 年发布）把 ELISA 描述为最常用的定量方法，区分平台方法（公司自有细胞株）与工艺特异方法；编号 1000 以上的章节是指导性质，**不可强制执行**。`[KNOWN·MED]`(摘) — [USP 宿主蛋白页](https://usp.org/node/58546)；[Bioprocess Online 专栏 2023-08](https://www.bioprocessonline.com/doc/usp-unpacks-the-evolving-hcp-identification-and-quantitation-story-behind-0001)
- USP <1132.1>（质谱法测宿主蛋白）2023-03 在药典论坛征求意见，检索到的 USP 页面仍标「尚未正式」，是否已定稿**未查到**。`[KNOWN·LOW]`(摘；页面日期不明) — [USP 宿主蛋白页](https://usp.org/node/58546)
- 「Cygnus 占已上市生物药百分之几」：**未查到**任何带出处的数字。
- 行业惯例：早期临床用通用商品试剂盒（CHO 第三代等，Cygnus 最常见），监管机构期望到三期/上市时证明覆盖率足够，必要时换成平台或工艺特异方法——大药企多有自研平台方法，中小公司和细胞基因治疗公司多一路用 Cygnus。`[KNOWN 凭训练记忆·MED]`
- 分类：宿主蛋白残留检测 **(a)**（ICH Q6B 要求、USP <1132> 指导）；Cygnus 本身是 **(c) 起步、写进申报后变 (a)**。它是「通用试剂盒」这一格里的事实标准，但**不是唯一来源**（大药企自研、国内有湖州申科等）。`[INFERRED·MED]`

**残留 DNA**
- 本轮未检索到专门来源。Thermo resDNASEQ（定量 PCR）是最常见的商品化试剂盒，配合其提取试剂和 7500 Fast / QuantStudio 仪器；依据为 USP <509>、WHO/FDA 对残留 DNA 的限量建议。份额：**未查到**。`[KNOWN 凭训练记忆·MED]`
- 分类：检测 **(a)**；Thermo 试剂盒 **(c)→(a)**，有 Roche、Qiagen、国内申科等替代。`[INFERRED·LOW]`

**颗粒分析、容器密封完整性**
- 本轮未检索。不溶性微粒：USP <787>/<788>/<1788>，光阻法仪器以 Beckman Coulter（Danaher）HIAC 为老牌标准；流式成像有 Yokogawa FlowCam、Bio-Techne MFI、Halo Labs Aura（Halo Labs 2025 年被 Waters 收购）。容器密封：USP <1207>，确定性方法厂商有 PTI（真空衰减）、Lighthouse Instruments（顶空激光）、WILCO 等。份额：**未查到**。`[KNOWN 凭训练记忆·MED；Waters 收购 Halo Labs 一条 LOW]`
- 分类：检测 **(a)**；厂商 **(c)**，每种物理原理下一两家专精厂。`[INFERRED·LOW]`

**病毒清除与细胞库检定服务**
- 未查到公司份额。市场规模：病毒清除服务 2026 年约 11 亿美元（Mordor）；更宽的生物安全检测服务 2025 年约 42 亿美元（Grand View）。Future Market Insights 明说不给排名。`[KNOWN·LOW]`(摘；二手) — [Mordor](https://www.mordorintelligence.com/industry-reports/viral-clearance-services-market)；[Grand View](https://www.grandviewresearch.com/press-release/global-biological-safety-testing-services-market)；[FMI](https://www.futuremarketinsights.com/competitive-analysis/viral-clearance-market)
- Merck KGaA 的 BioReliance 自述在美、英、新加坡累计做过 17,300 多项病毒清除研究。`[KNOWN·MED]`(摘；厂商自述) — [BioReliance 页面](https://www.sigmaaldrich.com/services/testing)
- 2026 年动态：SGS 格拉斯哥设施更名 SGS Biosafety Laboratory（7 月）；Charles River 科隆扩建病毒清除区（3 月）；药明生物苏州获第四张 EMA GMP 证书（6 月）。`[KNOWN·LOW]`(摘；经 FMI 二手转述) — [FMI](https://www.futuremarketinsights.com/competitive-analysis/viral-clearance-market)
- Charles River 2026 年行使选择权收购 PathoQuest 余下股权（二代测序做病毒安全，替代动物体内法）。`[KNOWN·MED]`(摘) — [GEN](https://www.genengnews.com/topics/translational-medicine/charles-river-laboratories-acquires-pathoquest-and-k-f-cambodia/)
- Charles River 2025 年四季度对 Biologics Solutions 报告单元等计提 2.11 亿美元无形资产减值。`[KNOWN·MED]`(摘) — [Charles River 2025 年报新闻稿](https://ir.criver.com/news-releases/news-release-details/charles-river-laboratories-announces-fourth-quarter-and-full-14/)
- 法规依据：ICH Q5A(R2)、Q5B、Q5D；检测必须在 GMP/GLP 合规实验室做，能做全套（体外/体内外源因子、逆转录酶、电镜、清除验证）的机构全球只有数家。`[KNOWN 凭训练记忆·HIGH]`
- 分类：检测 **(a)**；供应商是寡头而非垄断 → **(b) 偏弱**。减值说明这不是定价权很强的生意。`[INFERRED·MED]`

### Inferences
- 药典近两年的方向（<86> 重组内毒素、<72>/<73> 快速无菌、Q5A(R2) 接受测序、FDA 热原问答）是**给替代方法正名**，即在边际上削弱旧的单一来源（鲎试剂、动物体内病毒试验），同时把新路线的少数供应商（bioMérieux、Charles River Celsis）写进药典。锁定没有消失，只是换了对象。`[INFERRED·MED]`
- Cygnus 的「事实标准」地位有真实内核（多数早期项目用它），但 Maravai 10-K 不敢写份额数字、也不点名对手，营销口径的「29/29」只覆盖细胞与基因治疗这一小类。把它说成「所有生物药都绕不开」是过度外推。`[INFERRED·MED]`
- 检测服务（病毒清除、细胞库）是 (a) 类需求但供给方不止一家，2025 年 Charles River 相关业务减值提示供过于求或需求下滑。`[INFERRED·LOW]`

### Gaps
- Endosafe / Lonza / Associates of Cape Cod 的内毒素试剂份额：无一手数字；Charles River 10-K 打不开（403）。
- Cygnus 在已获批生物药（单抗、重组蛋白）中的使用比例：未查到。
- USP <1132.1> 是否已正式生效：未查到。
- 欧洲药典 2.6.7 支原体修订、家兔热原试验删除的生效日期：未查到（记忆中欧洲药典委员会 2021 年决定约五年内删除家兔热原试验，`[KNOWN 凭训练记忆·LOW]`）。
- Rapid Micro Biosystems 装机量、残留 DNA 试剂盒份额、颗粒与密封性仪器份额：未查到。
- 生物安全检测服务各家份额：未查到。

---

## 3. 临床前模型与服务：实验鼠、非人灵长类、GLP 毒理 CRO，以及新方法学能否降低依赖

### Takeaway
非人灵长类是这一段唯一**物理上稀缺**的环节（(b)），而且监管正在主动拆它：FDA 2025-04 路线图 → 2025-12 单抗指南草案（减少或取消 6 个月灵长类毒理）→ 2026-04 一周年报告 → 2026-09 直接最终规则。Charles River 的应对是两头下注：2026-01 花约 5.1 亿美元买下柬埔寨猴场把供应内部化，同时设新方法学顾问委员会。实验鼠和 GLP 毒理是 (a) 需求 + 寡头供给。

### Cited Findings

**FDA 减少动物试验的时间线**
- 2025-04-10：FDA 发布《减少临床前安全性研究中动物试验的路线图》，从单抗开始，再扩展到其他生物分子、新化学实体。`[KNOWN·HIGH]` — [FDA 新闻稿](https://www.fda.gov/news-events/press-announcements/fda-announces-plan-phase-out-animal-testing-requirement-monoclonal-antibodies-and-other-drugs)；[FDA 新方法学页面](https://www.fda.gov/science-research/science-and-research-special-topics/new-approach-methodologies-nams)
- 2025-07-07：FDA-NIH 联合研讨会。`[KNOWN·HIGH]` — 同上 FDA 页面
- 2025-12-02：指南草案《单克隆抗体：精简的非临床安全性研究》，建议对部分单抗用替代数据和证据权重评估「取消或减少长期灵长类毒理研究」。此前非肿瘤适应症单抗常规做 6 个月灵长类毒理。`[KNOWN·HIGH]`(日期取自搜索摘要，内容取自 FDA 页面转述) — [FDA 新方法学页面](https://www.fda.gov/science-research/science-and-research-special-topics/new-approach-methodologies-nams)
- 2026 年：肿瘤药《生物制品与偶联药物精简非临床安全性研究》指南草案；《药物开发中使用新方法学的一般考虑》指南草案（给出验证框架）。`[KNOWN·HIGH]` — 同上
- 2026-04-20：FDA 发布一周年进展报告，标题为「FDA 实现减少药物开发动物试验的第一年目标」。`[KNOWN·HIGH]` — [一周年报告 PDF](https://www.fda.gov/media/191986/download)；同上 FDA 页面
- 2026-09：非临床试验术语「直接最终规则」+ 配套拟议规则，把法规用语改为可包含新方法学；FDA 明说该规则「不要求特定方法，也不改变证据标准」。`[KNOWN·HIGH]` — 同上 FDA 页面
- FDA 现代化法案 2.0 于 2022-12 签署，取消了法条里「必须做动物试验」的措辞。`[KNOWN 凭训练记忆·HIGH]`
- FDA 现代化法案 3.0：参议院版 S.355 经一致同意通过（报道日期 12-16，年份摘要未写，推断为 2025）；众议院版 H.R. 2821 于 2026-07-20/21 通过并送交参议院。两院通过的是不同文本，**未查到已签署成法的证据**。法案要求 FDA 在生效后 12 个月内更新法规。`[KNOWN·MED]`(摘) — [众议员 Buchanan 办公室 2026-07-21](https://buchanan.house.gov/2026/07/21/house-passes-fda-modernization-act-3-0-building-on-landmark-reforms-led-by-congressman-buchanan/)；[LegiScan H.R. 2821](https://legiscan.com/US/bill/HB2821/2025)；[Drug Discovery & Development](https://www.drugdiscoverytrends.com/senate-clears-fda-modernization-act-3-0-aiming-to-align-fda-regulations-with-nonclinical-testing-reforms/)

**非人灵长类供应**
- Charles River 2026-01-12 宣布收购 K.F. (Cambodia) Ltd. 资产，约 5.1 亿美元（3.35 亿预付 + 1.75 亿递延）；K.F. 过去两年供应了其安全性评价业务全球采购灵长类的「略高于 30%」；加上持股 90% 的毛里求斯供应商 Noveprim，公司预期今后大部分年度需求由内部供给。预计增厚 2026 年非公认会计准则每股收益约 0.25 美元、2027 年约 0.60 美元。`[KNOWN·MED]`(摘；多家媒体一致) — [Fierce Biotech](https://www.fiercebiotech.com/cro/charles-river-inks-510m-deal-bring-primate-supply-house)；[Charles River 业务更新新闻稿](https://ir.criver.com/news-releases/news-release-details/charles-river-laboratories-provides-business-updates)；[GEN](https://www.genengnews.com/topics/translational-medicine/charles-river-laboratories-acquires-pathoquest-and-k-f-cambodia/)
- 是否已交割：公告称预计 2026 年一季度初完成；一份财报会摘要说已完成，但我没找到正式交割公告。`[KNOWN·LOW]`(摘；来源冲突)
- Charles River 2026 年一季度：安全性评价分部收入 5.969 亿美元，同比 +0.7%；非公认会计准则营业利润率由 23.9% 降至 21.0%，原因是「大动物采购和研究启动相关的直接成本上升」。`[KNOWN·MED]`(摘) — [Charles River 2026 一季报新闻稿](https://ir.criver.com/news-releases/news-release-details/charles-river-laboratories-announces-first-quarter-2026-results)
- Charles River 2025 年全年收入 40.2 亿美元。`[KNOWN·MED]`(摘) — [2025 年报新闻稿](https://ir.criver.com/news-releases/news-release-details/charles-river-laboratories-announces-fourth-quarter-and-full-14/)
- 在激进股东 Elliott 推动下做战略评估：2025-11 宣布剥离约占收入 7% 的「表现不佳或非核心」业务、年化降本约 7,000 万美元；2025-10 批准 10 亿美元回购；2025-10 成立新方法学科学顾问委员会。候任首席执行官称减少动物试验是「演进而非革命」。`[KNOWN·MED]`(摘) — [Fierce Biotech](https://www.fiercebiotech.com/research/charles-river-coo-says-animal-testing-evolution-and-not-revolution-company-digs-new)
- 美国每年进口约 3 万只灵长类以满足需求；柬埔寨走私案的后续影响加剧短缺。`[KNOWN·LOW]`(摘；报道年份偏旧) — [Yahoo/STAT 转载](https://news.yahoo.com/cambodian-monkey-smuggling-ring-could-114037758.html)
- 美国国家科学院 2023 年报告：灵长类短缺恶化、政府应对不足，威胁生物医学研究；同时认为投资器官芯片可降低总需求。`[KNOWN·MED]`(摘) — [Fortune 2023-05](https://fortune.com/2023/05/04/research-monkey-shortage-medical-biomedical-testing/)；[NCBI 书架](https://ncbi.nlm.nih.gov/books/n/nap26857/pz95-1)
- **中国 2026 年猴价再度飙升**：2026-06-16 中检院一笔 40 只食蟹猴采购折合约 17.8 万元/只，比 3 月的约 13.1 万元高约 36%；部分报价达 20 万元。食蟹猴约 4 年才到可用年龄，供给短期无弹性。驱动是中国创新药研发激增。`[KNOWN·MED]`(摘；多家媒体引用同一批招标数据) — [南华早报](https://www.scmp.com/business/companies/article/3366870/china-needs-monkeys-lab-animal-shortage-could-hinder-biotech-growth)；[The Next Web](https://thenextweb.com/news/china-lab-monkey-prices-biotech-boom-rival-us)
- 背景：中国自 2020 年初起禁止野生动物（含实验猴）出口，此前中国是美国最大来源；2022-11 美国司法部起诉柬埔寨官员与供应商走私野生猴冒充繁育猴，Inotiv（Envigo）、Charles River 的柬埔寨进口受阻；被告柬埔寨官员 2024 年被判无罪。`[KNOWN 凭训练记忆·MED]`
- 分类：**(b)**（生物学供给约束 + 来源国集中于柬埔寨、毛里求斯、越南、中国）+ **(a)**（ICH S6(R1) 要求在药理学相关种属做毒理，多数单抗的相关种属只有灵长类）。`[INFERRED·HIGH]`

**实验鼠**
- Charles River 研究模型与服务分部 2025 年四季度收入 2.063 亿美元，同比 +1.0%。`[KNOWN·MED]`(摘) — [2025 年报新闻稿](https://ir.criver.com/news-releases/news-release-details/charles-river-laboratories-announces-fourth-quarter-and-full-14/)
- 份额：**未查到**。格局是 Charles River（商业化最大）、Jackson Laboratory（非营利，基因工程小鼠和免疫缺陷 NSG 的源头）、Inotiv（2021 年并入 Envigo）、Taconic（私有）、Janvier（欧洲）；中国有维通利华（Charles River 子公司）、集萃药康、百奥赛图、南模生物。`[KNOWN 凭训练记忆·MED]`
- 分类：常规品系 **(c)**（遗传背景连续性——换供应商会引入亚系差异，长期研究不愿换）；特定专利/商标品系（NSG、人源化模型）**(b)**。GLP 毒理要求动物来源可追溯、健康监测合格，但不指定厂商。`[INFERRED·MED]`

**GLP 毒理 CRO**
- 未查到份额。Charles River 安全性评价分部一季度收入 5.969 亿美元（年化约 24 亿美元）是能查到的唯一规模锚。`[COMPUTED·LOW]`(5.969×4，忽略季节性) — [一季报新闻稿](https://ir.criver.com/news-releases/news-release-details/charles-river-laboratories-announces-first-quarter-2026-results)
- 主要玩家：Charles River、Labcorp（原 Covance）、药明康德、Inotiv、昭衍新药、康龙化成、Altasciences。`[KNOWN 凭训练记忆·HIGH]`
- 分类：GLP 毒理本身 **(a)**（21 CFR Part 58；申报临床必须有）；对单一 CRO 是寡头 **(b) 偏弱** + 历史对照数据库带来的 **(c)**。`[INFERRED·MED]`

### Inferences
- 新方法学对依赖度的影响是**结构性但缓慢**：FDA 的实际落地点是「缩短/取消单抗的长期灵长类研究」，不是取消毒理。短期内每个项目用猴数下降，但中国研发量激增把全球猴价又推高——**监管减需求、中国加需求**，两股力相反。`[INFERRED·MED]`
- Charles River 在 FDA 路线图发布 9 个月后仍花 5 亿美元买猴场，说明它自己判断未来数年灵长类仍是瓶颈资产；这与它对外讲的「拥抱新方法学」并不矛盾，但两个叙事不能同时全信。`[INFERRED·MED]`
- 2026-09 的直接最终规则只改术语不改证据标准，属于「许可」而非「强制」；真正决定替代速度的是审评员在具体项目上接不接受证据权重论证，这一点目前只有 FDA 自述的进展，没有独立统计。`[INFERRED·MED]`

### Gaps
- Charles River 10-K 对灵长类来源国比例、司法部调查现状、新方法学收入占比的原文：打不开（403）。
- K.F. 柬埔寨收购是否已交割：来源冲突。
- FDA 现代化法案 3.0 是否已成法：未查到。
- 2025–2026 年美国灵长类进口量和美国市场价格：未查到近期数据。
- FDA 单抗指南草案是否已定稿、试点项目实际纳入多少品种：未查到。
- 实验鼠、GLP 毒理的份额：未查到。
- Labcorp、药明康德毒理业务 2026 年数据：未检索。

---

## 4. 日常耗材与强品牌：移液器、细胞培养耗材、纯水、天平、科研抗体与蛋白、PCR、免疫分析平台

### Takeaway
这一段几乎全是 **(c)**：品牌、手感、目录号写进实验方案、采购框架协议。能找到的最硬数字是 Morningstar 称 Mettler 占实验室天平「50% 以上」，和 CiteAb 的抗体引用份额（Abcam 约 20%、CST 约 19%、Thermo 约 12%，2023 年）。带 (a) 属性的例外：用于放行检测的关键试剂（一旦写进方法）、GMP 级细胞因子（进入细胞治疗生产工艺）、以及受 USP <41> 约束的称量。

### Cited Findings

**天平与移液器**
- Morningstar：Mettler-Toledo 在称重仪器市场领先，控制实验室天平市场 50% 以上。`[KNOWN·MED]`(摘；第三方分析师口径，依据未披露) — [Morningstar](https://www.morningstar.com.au/investments/security/mil/1MTD)
- Mettler 2026-11-09 投资者日材料：实验室业务约占销售额 56%（管理层对 2025 年的估计）。`[KNOWN·MED]`(摘；PDF 未打开) — [Mettler 2026 投资者日](https://s202.q4cdn.com/258391627/files/doc_presentations/2026/Nov/09/METTLER-TOLEDO-2026-Investor-Meeting.pdf)
- Mettler 2026 年一季度移液器因学术和生物技术客户需求疲软而下滑。`[KNOWN·MED]`(摘) — [Lab Manager](https://www.labmanager.com/mettler-toledo-q1-2026-bioprocessing-powers-lab-segment-new-automation-tools-launch-and-service-business-hits-its-stride-35364)
- 移液器份额：**未查到**。市场研究列名（无份额）：Thermo、Mettler（Rainin）、Eppendorf、Sartorius、Corning、Integra、Greiner、Hamilton、Gilson。Eppendorf 官网自称全球市场领导者。`[KNOWN·LOW]`(摘) — [GII 报告目录](https://www.giiresearch.com/report/qyr1866841-pipettes-pipettors-global-market-share-ranking.html)；[Eppendorf 历史页](https://www.eppendorf.com/de-en/company-careers/about-us/history/)
- 称量受 USP <41>/<1251> 约束（最小称样量、重复性），校准服务是 Mettler 的经常性收入；Rainin 的 LTS 吸头接口是专有的，绑定吸头耗材。`[KNOWN 凭训练记忆·MED]`
- 分类：天平 **(c)** + 轻度 **(a)**（药典对性能有要求，不指定品牌）；移液器/吸头 **(c)**。`[INFERRED·MED]`

**细胞培养耗材、实验室纯水**
- Corning、Thermo（Nunc）、Greiner 的份额，Merck Milli-Q 的份额：**未查到**（搜索无结果）。
- Milli-Q 是实验室超纯水的代名词，耗材（纯化柱、终端滤器）是剃刀-刀片模式；对手有 Sartorius arium、Veolia ELGA、Thermo Barnstead。细胞培养瓶/板表面处理差异会影响贴壁细胞表现，工艺开发期选定后不愿换。`[KNOWN 凭训练记忆·MED]`
- 分类：**(c)**。`[INFERRED·MED]`

**科研抗体与蛋白**
- CiteAb（按论文引用）2023 年：Abcam 约 20%、Cell Signaling Technology 约 19%、Thermo（Invitrogen）约 12%；2022 年 Abcam 约 21%，MilliporeSigma 在前五。二抗：Thermo 约 40%、Jackson ImmunoResearch 约 13%、Abcam 约 12%。`[KNOWN·MED]`(摘；引用份额是销售份额的代理变量) — [CiteAb 供应商份额](https://blog.citeab.com/?p=10519)；[CiteAb 增长分析](https://blog.citeab.com/?p=9605)
- CiteAb 2025-10 百强被引抗体：Cell Signaling、Abcam（Danaher）、Thermo 三家供应了其中三分之二以上，Cell Signaling 占 31 个；BioLegend（Revvity）进入前五供应商。`[KNOWN·MED]`(摘) — [CiteAb 2025 百强](https://blog.citeab.com/top-100-cited-antibodies-life-science-research-tools-2025-update/)；[CiteAb BioLegend](https://blog.citeab.com/biolegends-growth-into-the-top-five-antibody-suppliers/)
- **Bio-Techne 将被 Merck KGaA 收购**：每股 73 美元现金，企业价值约 113 亿美元（协议已签，是否完成未查到）。Bio-Techne 2026 财年（截至 2026-06-30）收入约 12 亿美元、持平；蛋白科学分部 8.746 亿美元（+1%），诊断与空间生物学分部 3.364 亿美元（−3%）。`[KNOWN·MED]`(摘；出自 Bio-Techne 四季报新闻稿的搜索摘要) — [Bio-Techne 2026 财年四季报](https://investors.bio-techne.com/press-releases/detail/537/bio-techne-releases-fourth-quarter-fiscal-2026-results)
- Danaher 2023 年底完成收购 Abcam；Bio-Techne 的 R&D Systems 是重组细胞因子的老牌标准并供 GMP 级蛋白；GMP 级细胞因子对手有 Miltenyi、Thermo（PeproTech，2021 年收购）、国内的义翘神州、百普赛斯、近岸蛋白。`[KNOWN 凭训练记忆·HIGH]`
- 分类：科研抗体 **(c)**（克隆号写进方法，可重复性驱动复购）；用于放行效价/鉴别试验的关键试剂、进入细胞治疗工艺的 GMP 细胞因子 **(a)**（换供应商要做可比性并可能报变更）。`[INFERRED·MED]`

**PCR / 定量 PCR**
- 本轮未检索到份额。Thermo（Applied Biosystems QuantStudio、TaqMan）、Roche（LightCycler）、Bio-Rad（CFX；数字 PCR 的 QX 系列长期领先，对手 Qiagen QIAcuity）。`[KNOWN 凭训练记忆·MED]`
- 分类：**(c)**；当 Thermo 的 resDNASEQ / MycoSEQ 试剂盒把仪器型号写进验证方法时，仪器随试剂盒一起变 **(a)**。`[INFERRED·LOW]`

**免疫分析平台**
- Bio-Techne 财报会：仪器收入增长十几个百分点（mid-teens），Simple Western Leo 在大药企中获得采用。`[KNOWN·LOW]`(摘；该逐字稿标题期间与日期不一致) — [Motley Fool 逐字稿](https://www.fool.com/earnings/call-transcripts/2026/05/06/bio-techne-tech-q4-2025-earnings-transcript/)
- Meso Scale Discovery（私有，电化学发光）是药代、免疫原性（抗药抗体）生物分析的事实标准平台；Bio-Techne Ella（微流控自动 ELISA）、Revvity（AlphaLISA、HTRF）、Gyros Protein Technologies（Gyrolab）、Quanterix（Simoa）是其他主要平台。份额：**未查到**。`[KNOWN 凭训练记忆·MED]`
- 分类：MSD **(c)→(a)**——生物分析方法按 ICH M10 验证后跨临床阶段沿用，换平台需交叉验证；板和读数仪均为专有 → 带 **(b)** 味道。`[INFERRED·MED]`

### Inferences
- 耗材类的「绕不开」是**习惯和目录号惯性**，不是监管。预算紧时最先被国产/低价品替代的就是这一层（吸头、培养板、普通抗体）。Mettler 一季度移液器下滑是需求弹性的旁证。`[INFERRED·MED]`
- 若 Merck KGaA 完成收购 Bio-Techne，它将同时拥有 Milli-Q、BioReliance 检测服务、R&D Systems 蛋白/抗体、ProteinSimple（Maurice、Ella、Simple Western）——在 CE 放行平台和 GMP 细胞因子两处 (a) 类节点上都有位置。`[INFERRED·MED]`
- Danaher（Abcam + Cytiva Biacore + Sciex + Beckman + Molecular Devices + IDT）和 Thermo（Invitrogen + Orbitrap + 冷冻电镜 + Applied Biosystems + Nunc + PeproTech）是覆盖面最广的两家，但覆盖面广 ≠ 每一格都不可替代。`[INFERRED·MED]`

### Gaps
- Eppendorf（私有）年报数字、移液器份额：未查到。
- Corning 生命科学、Greiner 细胞培养耗材份额：未查到。
- Milli-Q 份额：未查到。
- 定量 PCR、数字 PCR、免疫分析平台份额：未查到。
- Bio-Techne 被收购的签约日期、审批进度、是否完成：未查到细节。
- Bio-Techne、Thermo、Revvity 10-K 中的中国收入占比：未查到。

---

## 5. 每一类的更换受什么约束：方法验证（ICH Q2/Q14）、药典章节、21 CFR Part 11

### Takeaway
约束强度大致排序：**CDS（Part 11 + 数据保留）> 已写进申报的放行方法及其关键试剂（ICH Q2(R2)/Q14 + 上市后变更）> 药典规定的检测项目（规定方法不指定厂商）> 发现阶段工具（无约束）**。药典近两年新增的章节多数是在**放宽**替代方法的准入。

### Cited Findings

| 类别 | 主要约束 | 约束来源 | 分类 | 依据 |
|---|---|---|---|---|
| 色谱数据系统 | 计算机化系统验证、审计追踪、数据保留 | 21 CFR Part 11、EU Annex 11 | (a)+(c) | Waters 自报 80% [来源](https://www.barchart.com/story/news/36044983/waters-boosts-lab-productivity-and-sample-throughput-with-launch-of-its-charged-aerosol-detector-designed-for-empower-software)；法规内容 `[KNOWN 凭训练记忆·HIGH]` |
| 液相/色谱柱 | 方法转移、系统适用性 | ICH Q2(R2)/Q14、USP <621> | 仪器 (c)，色谱柱 (a) | `[KNOWN 凭训练记忆·MED]` |
| CE-SDS / icIEF | 平台写进方法 | USP <129>（单抗）、ICH Q6B | (a)+(b) | 厂商称与 <129> 等效 [Bio-Techne](https://resources.bio-techne.com/bio-techne-assets/docs/literature/WP_Maurice_CE-SDS.pdf) `[KNOWN·MED]` |
| 质谱 | 表征为主，多不在放行 | ICH Q6B（表征要求） | (b)+(c) | `[KNOWN 凭训练记忆·MED]` |
| BLI / SPR | 效价/结合方法若用于放行则需验证 | ICH Q2(R2) | (c) | `[KNOWN 凭训练记忆·MED]` |
| 内毒素 | 药典强制项目 | USP <85>、<86>（2025-05 生效） | (a) | [USP](https://usp.org/node/427981) `[KNOWN·HIGH]` |
| 无菌 / 快速微生物 | 药典强制；替代法需验证 | USP <71>、<72>/<73>（2025-08）、<1223> | (a) | [PharmTech](https://www.pharmtech.com/view/rapid-sterility-test-considerations) `[KNOWN·MED]` |
| 支原体 | 药典强制 | USP <63>、欧洲药典 2.6.7 | (a) | `[KNOWN 凭训练记忆·MED]` |
| 宿主蛋白 | 指导性章节，不可强制；试剂盒覆盖率需论证 | USP <1132>、ICH Q6B | (c)→(a) | [Bioprocess Online](https://www.bioprocessonline.com/doc/usp-unpacks-the-evolving-hcp-identification-and-quantitation-story-behind-0001) `[KNOWN·MED]` |
| 残留 DNA | 限量要求 | USP <509> | (c)→(a) | `[KNOWN 凭训练记忆·MED]` |
| 颗粒 / 密封性 | 药典强制 | USP <787>/<788>、<1207> | (a) 项目，(c) 厂商 | `[KNOWN 凭训练记忆·MED]` |
| 病毒安全 / 细胞库 | 申报必需 | ICH Q5A(R2)、Q5D | (a) | `[KNOWN 凭训练记忆·HIGH]` |
| GLP 毒理 / 灵长类 | 申报必需；种属相关性 | 21 CFR Part 58、ICH S6(R1)；FDA 2025–2026 新指南在放宽 | (a)+(b) | [FDA](https://www.fda.gov/science-research/science-and-research-special-topics/new-approach-methodologies-nams) `[KNOWN·HIGH]` |
| 生物分析免疫平台 | 方法验证后跨阶段沿用 | ICH M10 | (c)→(a) | `[KNOWN 凭训练记忆·MED]` |
| 天平 | 性能要求 | USP <41> | (c)+轻 (a) | `[KNOWN 凭训练记忆·MED]` |
| 仪器确认（通用） | 安装/运行/性能确认 | USP <1058> | 抬高一切更换成本 | `[KNOWN 凭训练记忆·MED]` |
| 冷冻电镜、单细胞、测序（研究用）、抗体发现 | 无 | — | (b) 或 (c) | `[KNOWN 凭训练记忆·HIGH]` |

- USP 编号 1000 以上的章节属指导与最佳实践，不可强制执行。`[KNOWN·MED]`(摘) — [Bioprocess Online 专栏](https://www.bioprocessonline.com/doc/usp-unpacks-the-evolving-hcp-identification-and-quantitation-story-behind-0001)
- USP <72>/<73> 在被各论引用前不是强制。`[KNOWN·MED]`(摘) — [PharmTech](https://www.pharmtech.com/view/rapid-sterility-test-considerations)
- FDA 2026-09 直接最终规则「不要求特定方法，也不改变证据标准」。`[KNOWN·HIGH]` — [FDA](https://www.fda.gov/science-research/science-and-research-special-topics/new-approach-methodologies-nams)

### Inferences
- 药典和 ICH **从不点名厂商**；所谓「监管要求用某家」几乎总是「该厂产品被写进了某个已批准的方法」。锁定是**逐品种、逐方法**形成的，对新项目并不存在——新项目在方法开发期可以自由选型。`[INFERRED·HIGH]`
- ICH Q14 的「已建立条件」和基于风险的变更管理，理论上降低上市后换仪器/试剂的申报负担；实际企业仍倾向不动已验证方法。`[INFERRED·MED]`
- 因此护城河的真实形态是：**存量产品的方法锁定（强、长达产品生命周期）+ 新项目的惯性选型（弱、可被价格和地缘政治打破）**。`[INFERRED·MED]`

### Gaps
- 没有找到任何量化「换 CDS / 换 HCP 试剂盒 / 换内毒素试剂实际要花多少钱多少月」的公开来源。
- 上市后分析方法变更在 FDA / EMA / NMPA 的实际报告类别（补充申请 vs 年报）按具体变更而定，本轮未逐项核对。

---

## 6. 中国及其他低成本替代，中美限制的影响

### Takeaway
国产替代在**低端仪器、耗材、科研试剂、实验动物**已成规模，在**高端质谱、QC 用液相+CDS、放行级关键试剂**仍以进口为主（政府采购质谱按金额国产仅约 16%）。中美限制是**双向**的：中国 2025 年拿 Illumina 开刀，美国 2026-10 把华大/华大智造列入强迫劳动实体清单；《生物安全法案》已于 2025-12-18 成法但不点名公司，名单应由管理和预算办公室在 2026-12-18 前公布——**截至今天（12-16）未查到已发布**。

### Cited Findings

**中国仪器国产化现状**
- 2025 年政府采购质谱中标 1,454 套、34.72 亿元；其中国产 406 套、5.55 亿元，进口 1,020 套、28.63 亿元——国产数量占约 28%、金额占约 16%。`[KNOWN·LOW]`(摘；单篇行业分析，未对政府采购网核实) — [发现工厂报告](https://faxiangongchang.com/reports/china-mass-spectrometry-instruments-2026)
- 另一研报口径：2025 年国内政府采购质谱外资金额占比 82%。`[KNOWN·LOW]`(摘；与上一条口径不同但方向一致) — [同花顺转载 2026-12-08](https://news.10jqka.com.cn/20261208/c682642348.shtml)
- `[COMPUTED·LOW]` 5.55 ÷ 34.72 ≈ 16.0%；406 ÷ 1,454 ≈ 27.9%（与原文一致；国产 + 进口套数合计 1,426，与 1,454 差 28 套，原文未解释）。
- 2025 年中国质谱出口 8.32 亿元，进口是出口的 12.5 倍（海关税号 902781 口径）。`[KNOWN·LOW]`(摘；单篇分析) — 同上发现工厂报告
- 外资仍占国内色谱仪 8 成以上；泵、自动进样器、色谱柱、检测器等核心部件也需国产化。`[KNOWN·LOW]`(摘) — [东方财富研报](https://pdf.dfcfw.com/pdf/H3_AP202604051821026358_1.pdf)
- 外资本地化应对：Waters 推出「国产化整体解决方案」专页。`[KNOWN·MED]`(摘；仅见页面标题) — [Waters 中国](https://www.waters.com/nextgen/cn/zh/c/announcement/made-in-china.html)
- 2026-09 市场监管总局质谱技术创新中心报道研制出低成本小型线形离子阱液质系统；另有首个专属临床液质系统获批。`[KNOWN·MED]`(摘) — [人民网 2026-09-18](https://finance.people.com.cn/n1/2026/0918/c1004-40800854.html)；[科技日报](https://www.stdaily.com/web/gdxw/2026-09/16/content_582291.html)
- 研报列出的国产整机上市公司：禾信仪器、皖仪科技、钢研纳克、聚光科技等；这些公司在**生物药 QC** 场景的渗透数据：**未查到**。`[KNOWN·LOW]`(摘)

**各环节国产/低价替代者（多数未联网复核）**
- 内毒素：厦门鲎试剂、湛江安度斯、湛江博康等供应鲎试剂（中国药典通则 1143）；中国鲎 2021 年列为国家二级保护动物，推动重组试剂。`[KNOWN 凭训练记忆·MED]`
- 宿主蛋白 / 残留 DNA 试剂盒：湖州申科。`[KNOWN 凭训练记忆·MED]`
- 科研蛋白/抗体：义翘神州、百普赛斯、近岸蛋白、菲鹏。`[KNOWN 凭训练记忆·HIGH]`
- 耗材：洁特生物、耐思（NEST）、大龙兴创（移液器）。`[KNOWN 凭训练记忆·MED]`
- 测序/单细胞：华大智造（DNBSEQ）、新格元。`[KNOWN 凭训练记忆·HIGH]`
- BLI：Gator Bio（美国公司，创始团队出自 ForteBio；在美国专利争议中胜出，见第 1 节）。`[KNOWN·MED]` — [Gator Bio 新闻稿](https://www.prweb.com/releases/gator-bio-wins-key-us-patent-rulings-in-its-dispute-with-sartorius-302859183.html)
- 实验动物与模型：维通利华（Charles River 子公司）、集萃药康、百奥赛图、南模生物；灵长类与毒理：昭衍新药、药明康德、康龙化成。`[KNOWN 凭训练记忆·HIGH]`
- 中国猴价 2026 年飙升（17.8 万元/只）说明这一环**在中国国内也稀缺**，不存在「低价中国替代」。`[KNOWN·MED]` — [南华早报](https://www.scmp.com/business/companies/article/3366870/china-needs-monkeys-lab-animal-shortage-could-hinder-biotech-growth)

**中美限制**
- 中国 → 美国公司：Illumina 2025-02-04 入不可靠实体清单，2025-03-04 起禁止测序仪进口，2025-11-10 解除禁令但仍在清单、采购需审批。`[KNOWN·MED]`(摘) — [Illumina 声明](https://www.illumina.com/company/news-center/feature-articles/illumina-s-response-to-unreliable-entities-list-.html)；[财新](https://www.caixinglobal.com/2025-03-05/china-bans-illuminas-gene-sequencers-amid-escalating-trade-sanctions-102294581.html)
- 美国 → 中国公司：2026-10 华大智造与华大实体入《维吾尔强迫劳动预防法》实体清单，其测序仪、试剂不得进口美国。`[KNOWN·MED]`(摘；单一媒体) — [Asia Times](https://asiatimes.com/2026/10/pre-apec-us-ban-on-chinese-genomic-giant-widens-biotech-decoupling/)
- 《生物安全法案》：2025-12-18 作为 2026 财年国防授权法第 851 条成法；**成法版本不点名具体公司**；「受关注生物技术公司」名单由管理和预算办公室基于国防部 1260H 清单加自行认定产生，须在成法一年内（2026-12-18 前）公布；之后 180 天内出实施指南；禁令并非立即生效。`[KNOWN·HIGH]` — [Ropes & Gray](https://www.ropesgray.com/en/insights/alerts/2026/01/biosecure-act-enacted)；[Baker McKenzie](https://www.bakermckenzie.com/en/insight/publications/2026/01/united-states-the-biosecure-act-becomes-law)；[Arnold & Porter](https://www.arnoldporter.com/en/perspectives/advisories/2025/12/the-biosecure-act-becomes-law-in-the-united-states)
- 名单是否已发布：**未查到**。Holland & Knight 2026-11-19 一篇文章标题为「药明走出五角大楼名单」，暗示药明系已不在（或被移出）1260H 清单——**我只看到标题，未读正文**。`[KNOWN·LOW]`(仅标题) — [Holland & Knight 2026-11-19](https://www.hklaw.com/en/insights/publications/2026/11/the-double-helix-bind-wuxi-walks-off-pentagon-list)
- 美国出口管制：2025-01 商务部工业与安全局曾出台规则，把高参数流式细胞仪和部分质谱设备列入对华出口许可范围。本轮未联网复核现状。`[KNOWN 凭训练记忆·MED]`
- 关税：Maravai 10-K 风险因素提到关税及报复措施（公司整体，非专指中国）；Bio-Techne 称中国四季度低两位数增长，部分来自关税前提前采购。`[KNOWN·LOW]`(摘) — [Maravai 10-K 镜像](https://www.boardroomalpha.com/sec/mrvi-10-k-2026-02-26-0001823239-26-000011)；[Motley Fool 逐字稿](https://www.fool.com/earnings/call-transcripts/2026/05/06/bio-techne-tech-q4-2025-earnings-transcript/)

### Inferences
- 国产替代的渗透顺序与本笔记的 (a)/(b)/(c) 分类吻合：**(c) 类最先被替（耗材、科研试剂、中低端仪器），(a) 类最后（已写进进口药或出海品种申报的方法）**。中国药企若要向 FDA/EMA 申报，往往保留 Empower、Cygnus、进口鲎试剂等「审评员熟悉」的选择——这是 (c) 伪装成 (a) 的典型。`[INFERRED·MED]`
- 质谱「数量 28%、金额 16%」的落差说明国产集中在低价机型；生物药表征需要的高分辨质谱基本仍是进口。`[INFERRED·MED]`
- 双向限制的净效果是**市场分割**而非一方胜出：Illumina 在中国、华大智造在美国各自受限；对跨国药企而言是双供应链成本，对本笔记列出的西方供应商而言是中国收入的持续折价风险。`[INFERRED·MED]`
- 《生物安全法案》对**服务类**（药明的毒理、检测、病毒清除）的影响大于对仪器试剂类；但名单未出，一切是推断。`[INFERRED·LOW]`

### Gaps
- 管理和预算办公室的名单是否已在 2026-12-18 前发布、含哪些公司：未查到（截止日在本笔记完成后两天）。
- 药明系是否已被移出 1260H 清单：仅见标题，未核实。
- 美国 2025-01 对流式和质谱的出口管制现行状态：未复核。
- 中国对进口科学仪器的政府采购「本国产品」价格扣除政策的现行细则：未检索。
- 国产仪器/试剂在生物药 **GMP QC** 场景的实际渗透率：未查到任何数据。
- 各西方供应商（Thermo、Danaher、Waters、Agilent、Mettler、Bio-Techne、Sartorius）2026 年中国收入占比：未查到。
- 印度、韩国等其他低成本来源：未检索。

---

## 附：一页速查（按「绕不开」程度粗排）

| 强度 | 类别 / 产品 | 公司 | 分类 | 最好的份额证据 | 置信 |
|---|---|---|---|---|---|
| 强 | Empower 色谱数据系统 | Waters | (a)+(c) | 厂商自报约 80% 新药申报 | MED |
| 强 | 非人灵长类 + 相关 GLP 毒理 | Charles River、Labcorp、药明、昭衍 | (a)+(b) | 无份额；K.F. 一家即占 CRL 采购 30%+ | MED |
| 强 | 内毒素检测（项目强制） | Charles River、Lonza、ACC、Fujifilm Wako、bioMérieux | (a)，供应寡头 | 2019 年 CRL 第一、Lonza 第二（二手、旧） | LOW |
| 较强 | 放行用 CE-SDS / icIEF | Sciex（Danaher）、Bio-Techne（待并入 Merck KGaA） | (a)+(b) | 未查到 | MED |
| 较强 | 通用宿主蛋白试剂盒 | Cygnus（Maravai） | (c)→(a) | 无数字；仅营销口径「29/29 细胞基因疗法」 | LOW–MED |
| 较强 | 快速无菌 | bioMérieux BacT/ALERT、Charles River Celsis | (a)+(b)，小众 | 未查到 | MED |
| 较强 | 病毒清除 / 细胞库检定 | Merck BioReliance、Charles River、Eurofins、药明、SGS | (a)，寡头 | 未查到 | MED |
| 中 | 生物分析电化学发光平台 | Meso Scale（私有） | (c)→(a) | 未查到 | MED |
| 中 | 高分辨质谱 | Thermo（Orbitrap）等 | (b)+(c) | 未查到 | MED |
| 中 | 冷冻电镜 | Thermo | (b) | 二手「>65%」 | LOW |
| 中 | 短读长测序 | Illumina | (b)+(c) | 未查到（记忆约 80%） | MED |
| 中 | 实验室天平 | Mettler-Toledo | (c) | Morningstar「>50%」 | MED |
| 弱 | SPR / BLI | Cytiva Biacore、Sartorius Octet | (c) | 未查到 | MED |
| 弱 | 流式 | Waters（原 BD）、Beckman、Cytek | (c) | 仅引用排名 | LOW |
| 弱 | 科研抗体 | Abcam（Danaher）、CST、Thermo | (c) | CiteAb 引用份额约 20/19/12%（2023） | MED |
| 弱 | 单细胞、抗体发现平台 | 10x、Bruker、AbCellera、OmniAb | (c) | 二手、口径不明 | LOW |
| 弱 | 移液器、培养耗材、纯水 | Eppendorf、Rainin、Corning、Milli-Q | (c) | 未查到 | LOW |

`[RULES I BROKE]`：研究指引建议工具调用不超过 15 次，本轮约 36 次（范围过宽）；仍有大量份额数字未能用一手源落实，已逐条标「未查到」或「凭训练记忆」。部分事实只取自搜索摘要而未打开原页，已标「(摘)」并下调置信度。
