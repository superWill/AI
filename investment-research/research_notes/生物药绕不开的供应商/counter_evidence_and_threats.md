# 反方笔记：生物药"绕不开的供应商"——锁定在哪里比说的弱、什么会侵蚀它（截至 2026-12-16）

> **读法与来源分级（请先看）**
> - 标签：`[KNOWN]` = 有来源明说；`[COMPUTED]` = 我算的；`[INFERRED]` = 推断；`[GUESS]` = 无依据。置信：HIGH ≥80% / MED 50–80% / LOW 20–50%。
> - **"一手·已读原文"** = 本次会话里我逐页读过 PDF 或网页正文。**"搜索摘要·未开原文"** = 只看到搜索工具对该页的摘要，没有打开原文核对，置信封顶 MED，数字用前要复核。
> - 凭训练记忆、本次没有找到来源的内容，一律放在各节"Gaps"里并标 `[KNOWN 凭训练记忆]`，不混入"Cited Findings"。
> - "搜过没找到" ≠ "不存在"，每处都分开写。
> - 只谈理解，不含买卖建议、不含目标价。
> - 没拿到的一手：ICH Q5E 原文、FDA 1997 年 7 月"特定生物技术产品变更"指南、FDA 的 Q12 实施草案现状、各公司 2025 年报原文（除 Repligen 10-K 前半部分）、BioPhorum 指南全文、多宁生物招股书"行业概览"原表。hhs.gov 的 PDF 镜像返回 403，改用 fda.gov 与 database.ich.org 的同一文件。

## 1. 监管：批准后换原料/填料/滤器/一次性组件/培养基/分析仪器供应商，FDA、EMA、ICH 到底要求什么？趋势是不是在放松？

### Takeaway
"换供应商要重新报批、所以换不动"是过度概括：FDA 文本里，**只换供应商、材质和工艺参数不变**的填料/滤器变更是 CBE-30（提交后 30 天可放行），低风险原料换供应商进年报即可；真正要事先批准（PAS）的是**换材质、增删或替换单元操作、不锈钢换一次性**。2019–2026 年的方向是放松（ICH Q12、FDA 2021 两份指南、欧盟 2025/2026 新变更框架），但放松的是"同类替换"，不是"换技术路线"。

### Cited Findings

**FDA《Chemistry, Manufacturing, and Controls Changes to an Approved Application: Certain Biological Products》（2021-06 定稿）——一手·已读原文**
- `[KNOWN][HIGH]` **适用范围不含单抗和重组蛋白**：指南第 III 节列明适用疫苗、血浆制品、细胞与基因治疗等；明确排除"21 CFR 601.2(a) 所述特定生物制品"和 351(k) 生物类似药（第 3 页）。也就是说，这份文件里的表格对单抗只能作类比，不是直接适用。— [FDA 2021-06 指南 PDF](https://www.fda.gov/media/109615/download)
- `[KNOWN][HIGH]` 附录原文（第 21 页，纯化工艺变更）："Change in the filter or resin supplier with no change in the resin material, operating or performance parameters." → **CBE30**。— [同上](https://www.fda.gov/media/109615/download)
- `[KNOWN][HIGH]` 附录原文（第 22 页）："New or revised purification process (e.g., change in the resin or filter material, loading scale, column size, or elution rate of a chromatographic column)." → **PAS**。— [同上](https://www.fda.gov/media/109615/download)
- `[KNOWN][HIGH]` 附录（第 19、21 页）：增删或替换单元操作 → PAS；培养条件或**培养基成分超出已批准参数** → PAS；**不锈钢换一次性反应器或反之** → PAS。— [同上](https://www.fda.gov/media/109615/download)
- `[KNOWN][HIGH]` 第 V.B 节"原料供应商变更"三档原文：对质量有重大潜在影响的原料（灭活、偶联用 PEG/beads 等；血浆分级用的磷酸盐、tris、乙醇）换供应商 → PAS；助滤原料（硅藻土、活性炭）、病毒疫苗用胰酶或血清换供应商 → CBE30；"minimal potential to affect product quality"且用途、理化性质、杂质、接受标准不变的原料换供应商 → **年报**（第 11–12 页）。该指南术语表把培养基、缓冲液、辅助材料都算作"raw material"（第 15 页）。— [同上](https://www.fda.gov/media/109615/download)
- `[KNOWN][HIGH]` 生物来源原料（动物/人/植物）来源变更 → PAS（第 23 页）。— [同上](https://www.fda.gov/media/109615/download)
- `[KNOWN][HIGH]` 分析方法：替换或修改已批准分析程序并导致分析技术/方法学、接受标准或方法性能变化 → PAS；不改变技术、接受标准和性能的小改动 → 年报；按已批准方案替换关键试剂（阳性对照、捕获抗体）→ 年报，无方案 → PAS（第 27 页）。**文本按"方法"管，没有按"仪器品牌"管。**— [同上](https://www.fda.gov/media/109615/download)
- `[KNOWN][HIGH]` 可比性方案（Comparability Protocol）：先以 PAS 批准方案，之后具体变更可用更低报告类别；可覆盖多个 BLA（"trans-BLA"），目的之一是"more effective planning of the product supply chain"（第 9 页）。— [同上](https://www.fda.gov/media/109615/download)
- `[KNOWN][HIGH]` FDA 自述修订方向：相对 1997 年版"reclassifying the risks associated with specific changes"，"In some instances, these updated recommendations will result in a less burdensome approach"，并称意在"minimize the risks for product shortages"（第 2 页）。— [同上](https://www.fda.gov/media/109615/download)

**FDA《CMC Postapproval Manufacturing Changes for Specified Biological Products To Be Documented in Annual Reports》（2021-12）——一手·已读原文（全文 8 页）**
- `[KNOWN][HIGH]` 适用对象正是单抗（体内用）、重组 DNA 治疗蛋白、治疗性质粒、≤40 氨基酸合成肽（第 1 页）。— [FDA 2021-12 指南 PDF](https://www.fda.gov/media/106935/download)
- `[KNOWN][HIGH]` 脚注 7 原文："CMC information in an application that is not considered an established condition may be changed postapproval without the submission of a supplement or documentation in an annual report."（第 2 页）——申报资料里没被列为"既定条件"的信息，改了连年报都不用报。— [同上](https://www.fda.gov/media/106935/download)
- `[KNOWN][HIGH]` 出台理由原文："The number of CMC manufacturing supplements for BLAs has increased over the last several years"，FDA 评估后认为其中一部分属于最低风险（第 3 页）。— [同上](https://www.fda.gov/media/106935/download)
- `[KNOWN][HIGH]` 附录列入年报的例子包括：保持基本方法学且接受标准不变的分析程序变更（4.3，如 HPLC 流速或样品前处理）；用更有区分力的鉴别试验替换非特异试验（4.4，SDS-PAGE 换肽图）；非无菌原液储存容器密封系统变更且浸出物风险不增（5.1）；增加相同的复制工艺链（3.3）；不换设备的批量变化含层析柱上样量（3.2）。— [同上](https://www.fda.gov/media/106935/download)
- `[KNOWN][HIGH]` **反证**：这份附录**没有**把"填料/滤器/培养基供应商变更"列入年报；对单抗这类变更的报告类别仍要回到 1997 年 7 月指南（本次未读到原文）。— [同上](https://www.fda.gov/media/106935/download)

**FDA 一次性材料问答指南（2022-07 底发布）——二手（RAPS 报道，已读报道正文）**
- `[KNOWN][MED]` RAPS 转述的 BLA 例子：不锈钢换一次性反应器 → PAS；增删替换单元操作 → PAS；"changing the filter or resin supplier, without changing the resin materials" → CBE-30；增加或更换同尺寸同材质设备且不改工艺参数 → 年报；可比性方案可用于降低报告类别。报道称该指南列举了"换供应商"作为一次性材料变更类型，但未逐项给类别。— [RAPS 2022-08-01](https://www.raps.org/resource/fda-clarifies-reporting-post-approval-changes-for.html)

**ICH Q12（Step 4，2019-11；FDA 2021-05 采纳）——一手·已读原文第 8–20 页**
- `[KNOWN][HIGH]` 3.2.1："ECs are legally binding information considered necessary to assure product quality. As a consequence, any change to ECs necessitates a submission to the regulatory authority." 3.2.2："Supportive information is not considered to be ECs"。— [ICH Q12 PDF](https://database.ich.org/sites/default/files/Q12_Guideline_Step4_2019_1119.pdf)
- `[KNOWN][HIGH]` 3.2.3.1：ECs 的多少取决于企业的工艺理解；"performance-based approach"下 ECs 可主要落在工艺**输出**而非输入（工艺参数、物料属性）。图 1 决策树：不是 EC → "Not Reported"。— [同上](https://database.ich.org/sites/default/files/Q12_Guideline_Step4_2019_1119.pdf)
- `[KNOWN][HIGH]` 4.1：PACMP 给出"a lower reporting category and/or shortened review period"；4.5：可做"broader protocols"——同一变更跨多个产品（举例：多个产品共用的胶塞变更）、跨多个产品与多个场地（举例：分析方法跨场地变更）。— [同上](https://database.ich.org/sites/default/files/Q12_Guideline_Step4_2019_1119.pdf)
- `[KNOWN][HIGH]` **反证（Q12 自己设的限制）**：4.2："A CMC change that would require supportive efficacy, safety (clinical or non-clinical), or human PK/PD data … is not suitable for inclusion in a PACMP"；3.2.2："Unless otherwise specified by regulatory requirement identifying ECs for a given product is not mandatory"，且各地区法律框架可自行规定——即 Q12 是可选工具，不是自动放松。— [同上](https://database.ich.org/sites/default/files/Q12_Guideline_Step4_2019_1119.pdf)
- `[KNOWN][HIGH]` 6.2 把供应商写进变更管理链条（"MAHs, R&D organisations, manufacturers, Contract Manufacturing Organisations, suppliers"），并举例 CMO 可以提出工艺改进、据此修订 ECs。— [同上](https://database.ich.org/sites/default/files/Q12_Guideline_Step4_2019_1119.pdf)

**EMA / 欧盟——搜索摘要·未开原文**
- `[KNOWN][MED]` 修订后的《变更条例》2025-01 生效；欧委会最终版《变更指南》适用于 **2026-01-15 起**提交 EMA 的变更申请；配套工具包括 PACMP 和产品生命周期管理文件（PLCM）；EMA 称目的是"streamline lifecycle management"。— [EMA 新闻稿](https://ema.europa.eu/en/news/new-variations-guidelines-streamline-lifecycle-management-medicines)；[EMA 修订框架适用指引](https://www.ema.europa.eu/bg/guidance-application-revised-variations-framework)

**FDA 的 Q12 实施——搜索摘要·未开原文**
- `[KNOWN][MED]` FDA 另有一份《ICH Q12: Implementation Considerations for FDA-Regulated Products》**草案**；截至本次检索我没有查到它已定稿的证据（状态待核实）。— [FDA 草案 PDF](https://fda.gov/media/148947/download)

### Inferences
- `[INFERRED][HIGH]` 监管文本画的线是"**同材质同参数换供应商**（CBE-30 或更低）"对"**换材质/换单元操作**（PAS）"。所以"绕不开"的真实范围比口号窄：对**同类可替代品**（另一家的琼脂糖基 Protein A 填料、同聚合物家族的管路/袋膜、成分等同的培养基）监管门槛是中等的；对**换技术路线**（填料换膜、批次换连续、不锈钢换一次性）门槛才高。
- `[INFERRED][MED]` 监管门槛之外真正的切换成本在企业内部：可比性研究、工艺验证批、稳定性、病毒清除再验证、全球几十个辖区逐一报批。FDA 的 CBE-30 不等于全球 30 天——这部分我没有拿到量化数据（见 Gaps）。
- `[INFERRED][MED]` 趋势是放松，但**放松对在位者是双刃**：Q12 的"性能型 ECs"和 PACMP 跨产品方案让大药企把"换第二供应商"做成一次性批准、多产品复用的例行程序；同时 2021-12 指南脚注 7 意味着新申报时把供应商品牌写成"支持性信息"而非 EC，就从源头上降低了以后换的成本。对已上市老产品，申报资料多年前写死，受益有限。
- `[INFERRED][MED]` 分析仪器的锁定在法规文本里最弱：FDA 管的是分析"技术/方法学"和"方法性能"，同一方法学内换仪器品牌走方法转移/再验证，不必然触发补充申请。仪器的黏性主要来自数据系统、SOP、人员培训和 21 CFR Part 11 合规的软件验证——这是经营惯性，不是监管禁令。

### Gaps
- **没读到**：ICH Q5E 原文。`[KNOWN 凭训练记忆][MED]` Q5E（2004）要求变更前后产品"高度相似（highly similar）"而非完全相同，按分析—非临床—临床逐级升级的可比性研究；本次仅有一份供应商白皮书的转述作旁证（[Gore 白皮书](https://www.gore.com/system/files/2024-09/gore-PCD-comparability-whitepaper-US.pdf)，搜索摘要）。
- **没读到**：FDA 1997-07《Changes to an Approved Application for Specified Biotechnology and Specified Synthetic Biological Products》——单抗换填料/滤器供应商的正式类别以它为准。2021-12 指南只说它的附录是对 1997 版例子的"modified versions"。
- **没查到**：2023–2026 年 FDA 是否发布过专门**收紧**原料/一次性组件变更的指南。搜索未返回任何此类文件；这是"搜过没找到"，不能据此断言不存在。
- **没查到**：EMA 2026 新《变更指南》里填料、滤器、一次性组件具体归 IA/IB/II 哪一类的条目原文。
- **没查到**：一次典型"换 Protein A 填料供应商"在全球各辖区的总耗时和成本的公开量化数据。
- `[KNOWN 凭训练记忆][MED]` Q12 的 ECs 概念在欧盟和日本的法律框架下落地受限（ICH 采纳时两地都声明与现行法规不完全兼容）；欧盟 2025/2026 框架是否已消除这一障碍，本次未核实。

## 2. 2021–22 年短缺之后买方做了什么：双供应、供应商资质政策、BioPhorum 标准化——是否降低了切换成本？

### Takeaway
行业层面确有成文的"可互换性"方法论（BioPhorum 2025-09 最佳实践指南、2026-03 专栏），并把"先判定可互换"明确为双供应的前提；但它**没有量化数据**，且**把储液袋、运输袋、内包材等关键组件排除在范围之外**。大药企各自的双供应政策，公开资料很少——我搜了，没找到 Amgen、Roche/Genentech 的具体文件。

### Cited Findings
- `[KNOWN][HIGH]` BioPhorum 专栏（2026-03-12，已读正文）：疫情后供应中断的教训是"The lack of clear guidance and standardized criteria for evaluating single-use components (SUCs) has created challenges"。变更分四类：identical / like-for-like / functional equivalent / functional modification；"Strictly speaking, interchangeable SUCs fall into the two middle categories"。— [BioProcess Online 2026-03-12](https://www.bioprocessonline.com/doc/sus-interchangeability-assessment-and-qualification-best-practices-0001)
- `[KNOWN][HIGH]` 同文："Qualifying an item to be interchangeable with an incumbent item is a prerequisite for dual sourcing"；双供应另需供应商审计、商务/法律协议、物料编码、采购系统设置。— [同上](https://www.bioprocessonline.com/doc/sus-interchangeability-assessment-and-qualification-best-practices-0001)
- `[KNOWN][HIGH]` 同文举例：材质变更在"同一聚合物家族内"（如一种铂金硫化硅胶管换另一种）可算 like-for-like，但文章自己承认这没有考虑添加剂或催化剂差异；所有材质变更仍须按终端用户程序做可提取物/浸出物风险评估。— [同上](https://www.bioprocessonline.com/doc/sus-interchangeability-assessment-and-qualification-best-practices-0001)
- `[KNOWN][HIGH]` **反证**：同文范围限于原液生产用一次性系统；"primary packaging, storage bio-containers, and transport bags"等关键组件**不在范围内**。全文无任何定量数据（采用率、节省的时间或成本均无）。— [同上](https://www.bioprocessonline.com/doc/sus-interchangeability-assessment-and-qualification-best-practices-0001)
- `[KNOWN][MED]` BioPhorum 指南电子书（2025-09-11）据称还覆盖"可变物料清单（vBoM）"和"通用型 SUC"两种供应韧性做法。搜索摘要·未开原文。— [BioProcess Online 2025-09-11](https://www.bioprocessonline.com/doc/biophorum-interchangeability-assessment-and-qualification-best-practice-guide-0001)
- `[KNOWN][MED]` BioPhorum（原 BPOG）标准化可提取物试验方案 2014 年首发、2020 年更新；目的是让终端用户能估算浸出物种类与数量。搜索摘要·未开原文。— [ISPE](https://ispe.org/node/172457)；[Pharmaceutical Technology 2022-10](https://www.pharmtech.com/view/analyzing-extractables-and-leachables-in-single-use-systems)
- `[KNOWN][MED]` **反证**：USP 与 BioPhorum 方案在酸、碱条件推荐溶剂上略有差异，有客户两套都做——标准并未完全统一。搜索摘要·未开原文。— [Pharmaceutical Technology 2022-11](https://www.pharmtech.com/view/considerations-for-e-l-analysis-in-single-use-systems)
- `[KNOWN][LOW]` 据搜索摘要，BioPhorum 建议把 Protein A 以更通用的"Protein A matrix"方式注册，以便日后从填料切到膜形式。**出处归属不确定**（摘要指向一家供应商的产品页），需复核。— [Sartorius 产品页](https://www.sartorius.com/en/products/process-chromatography/chromatography-consumables/chromatography-membranes/sartobind-rapid-a)
- `[KNOWN][MED]` Samsung Biologics：2025-10 发布 ExellenS 制造框架，称其设计支持"dual-sourcing and multi-plant production"；2026-04 采购负责人文章谈"diversified sourcing"。搜索摘要·未开原文。**注意**：前者说的很可能是客户在其多个工厂间的双来源生产，不是 Samsung 对上游耗材的双供应，口径待核。— [Samsung Biologics 2025-10-10](https://samsungbiologics.com/media/company-news/samsung-biologics-introduces-optimized-manufacturing-framework-exellens)；[Samsung Biologics 2026-04-08](https://samsungbiologics.com/media/company-news/ensuring-supply-chain-resilience-in-a-changing-biopharma-landscape)
- `[KNOWN][MED]` 行业媒体 2026-07 称 onshoring 与 dual-sourcing 是药企降低供应链风险的两条主线；Samsung Biologics 人士建议"项目一开始就嵌入冗余供应选项"。搜索摘要·未开原文。— [ContractPharma](https://www.contractpharma.com/?p=90615)；[GeneOnline](https://www.geneonline.com/strategic-outsourcing-how-cdmo-partnerships-are-tipping-the-scales-from-cost-efficiency-to-supply-chain-resilience/)

### Inferences
- `[INFERRED][MED]` 标准化降低的是**新项目**的切换成本（立项时就按"可互换"写物料清单和申报资料），对存量已验证工艺帮助有限。锁定的侵蚀因此是按产品世代滚动的，以 5–10 年计，不是一两年。
- `[INFERRED][MED]` BioPhorum 的做法最伤的是**组件层**（管路、接头、滤囊、通用袋）的定价权；填料、除病毒滤器、培养基这些"功能性耗材"不在同一套框架里，标准化程度低得多。
- `[INFERRED][LOW]` 供应商自己也在按 BioPhorum 模板出"可互换性资料包"（专栏鼓励这么做），说明买方联盟已有议价效果；但没有价格数据能证明。

### Gaps
- **搜过没找到**：Amgen、Roche/Genentech、Lonza 关于原料/一次性组件双供应的公开政策或数字（比如"关键物料双供应覆盖率"）。不等于不存在——这类信息通常只在供应商大会、BioPhorum 会员材料里。
- **搜过没找到**：2021–22 短缺后，有多大比例的商业化工艺完成了第二供应商验证的统计。
- **没读到**：BioPhorum 指南全文及其表 2、表 3 属性模板。

## 3. 替代案例：已上市生物药或大型 CDMO 换过填料/滤器/培养基/一次性供应商吗？生物类似药选便宜货？中国国产替代的分品类份额？

### Takeaway
**公开的、点名的"已上市生物药换 Protein A 填料供应商"案例，我搜了没找到**——这本身是给"锁定论"加分的一条（也可能只是企业不披露）。能找到的替代证据集中在中国：国产厂商收入和商业化项目数在涨，一次性产品份额有可比的两个时点（5.1%→14.3%），但**分品类逐年国产化率的权威表我没拿到**，层析填料仍是国产化最弱的环节。

### Cited Findings

**欧美：换供应商的公开案例**
- `[KNOWN][MED]` 检索"商业化单抗换 Protein A 填料/第二来源/批准后变更案例"只返回供应商材料和建模：Purolite（Ecolab）网络研讨会对成熟商业工艺换用小粒径高载量填料做的是**过程模拟**（称生产率约 +30%），不是监管案例；Thermo Fisher 的 MabCaptureC 是替代来源的营销资料。搜索摘要·未开原文。— [Ecolab/Purolite 白皮书](https://www.biospectrumasia.com/pdf/Ecolab_ProteinA_PostWebinar_Whitepaper.pdf)；[Thermo Fisher 海报](https://documents.thermofisher.com/TFS-Assets/BPD/posters/upgrade-monoclonal-antibody-purification-poster.pdf)
- `[KNOWN][HIGH]` Repligen FY2025 10-K（一手·已读前 10 万字符）：Repligen 生产 Protein A 配体 NGL-Impact A 并**独家供给 Purolite**，长期供货协议 2022-10 延长至 **2032 年**；"These life sciences companies in turn sell their chromatography resins to end users"。——Protein A 配体这一层存在 Cytiva 之外的第二条成规模供应链。— [Repligen 10-K FY2025](https://www.sec.gov/Archives/edgar/data/730272/000119312526076528/rgen-20251231.htm)
- `[KNOWN][MED]` 供应商白皮书自己承认障碍："a lack of comparability data as well as hesitancy to implement small scale studies"拖慢新捕获技术的采用。搜索摘要·未开原文。— [Gore 白皮书](https://www.gore.com/system/files/2024-09/gore-PCD-comparability-whitepaper-US.pdf)

**中国：国产厂商的可核数字（均为券商研报或媒体转述年报，搜索摘要·未开原文，二手）**
- `[KNOWN][MED]` 纳微科技 2025 年：营收 9.25 亿元（+18.18%），色谱填料业务 5.52 亿元（+22.57%）；截至 2025 年末，超过 60 个抗体（含 ADC）项目处于临床三期或申报阶段，**超过 15 个抗体和 2 个重组白蛋白药物转为商业化生产使用**；来自生物医药战略客户的销售额 2.91 亿元，占填料业务约 53%；恒瑞一款 ADC 获批并由其供应层析介质。研报称"国产替代带来的商业化变更提速"，但未点名任何具体的填料替换。— [机构调研纪要](https://www.fxbaogao.com/detail/5364754)；[研报 A](https://pdf.dfcfw.com/pdf/H3_AP202604221821450215_1.pdf)；[研报 B](https://pdf.dfcfw.com/pdf/H3_AP202604161821260079_1.pdf)（未逐份核对哪个数字出自哪份）
- `[KNOWN][MED]` 同一批资料：纳微 2025 年用于抗体（含 ADC）、重组蛋白、疫苗、血液制品四类大分子项目的层析介质收入约 2.23 亿元，**与上年基本持平**，其中抗体类增近 13%。— [同上](https://pdf.dfcfw.com/pdf/H3_AP202604221821450215_1.pdf)
- `[KNOWN][MED]` 奥浦迈 2025 年：营收 3.55 亿元（+19.4%）；产品（培养基）板块收入 +23.03%；截至 2025 年末 **327 个**已确定中试工艺的管线使用其培养基，较上年末 +80；媒体转述称公司"国产市场份额领先，但国产替代仍面临困难"（技术门槛高、法规严）。— [东方财富研报页](https://data.eastmoney.com/report/info/AP202605071822011656.html)；[雪球转载](https://xueqiu.com/9252950692/377408479)；[财联社/科创板日报](https://www.cls.cn/detail/2298514)
- `[KNOWN][MED]` 多宁生物（港交所递表文件，引弗若斯特沙利文）：按一次性产品收入计，在中国全部供应商中排第四、本土第二，份额 **2021 年 5.1% → 2024 年 14.3%**；细胞培养基 2024 年在全部供应商中排第六、本土第三；**药明生物集团是其最大客户**。— [证券时报](https://www.stcn.com/article/detail/838176.html)；[每日经济新闻 2026-01-20](https://www.nbd.com.cn/articles/2026-01-20/4227440.html)；[港交所文件](https://www1.hkexnews.hk/app/sehk/2026/108106/a129422/sehk26011800048_c.pdf)
- `[KNOWN][LOW]` 生物反应器：多宁 2022 年招股书口径"国产占比不足 30%"；36氪 2024 年文章标题称"国产替代率已超 50%"。两者年份、口径、是否含不锈钢均不一致，**不可直接相减**。— [投资界 2024-07](https://news.pedaily.cn/202407/537126.shtml)；[36氪](https://www.36kr.com/p/2865619961351049)
- `[KNOWN][LOW]` 层析填料：一份 2025 年资料称"色谱填料等关键耗材国产化率极低"，并给出 GE Healthcare 35%、Tosoh 8%、Bio-Rad 7%。**年份和口径未注明，且仍用"GE Healthcare"旧名，疑为多年前的全球数据**。— [药融云报告页](https://consult.pharnexcloud.com/report/detail/99729.html)
- `[KNOWN][MED]` 培养基市场规模：有报告估计中国细胞培养基 2024 年 43.2 亿元、2025 年预计 49.1 亿元，无血清约占 70%；高端仍由赛默飞 Gibco、Cytiva/HyClone、默克主导。— [智研咨询](https://www.chyxx.com/industry/1260475.html)

**政策驱动（中国侧）**
- `[KNOWN][HIGH]` 2025-02-04 中国商务部把 Illumina 列入不可靠实体清单；2025-03-04 禁止其向中国出口基因测序仪；2025-11-05 宣布、11-10 起解除出口禁令，但 Illumina **仍在清单上**，中国客户购买其仪器仍需政府批准（已读 MedTech Dive 正文）。— [MedTech Dive](https://www.medtechdive.com/news/Illumina-China-export-ban-lifted/804880/)；[人民网英文版 2025-03-04](https://en.people.cn/n3/2025/0304/c90000-20284320.html)；[Illumina 声明](https://www.illumina.com/company/news-center/feature-articles/illumina-s-response-to-unreliable-entities-list-.html)
- `[KNOWN][HIGH]` Illumina 2025 年 Q3：中国收入 5,200 万美元，公司总收入 10.8 亿美元；**中国仪器业务同比 −54%**。— [MedTech Dive](https://www.medtechdive.com/news/Illumina-China-export-ban-lifted/804880/)
- `[COMPUTED][HIGH]` 5,200 万 ÷ 10.8 亿 ≈ 4.8%（Illumina Q3'25 中国占比）；另有报道称中国约占其销售 7%（时点更早）。— [BioPharma Dive](https://www.biopharmadive.com/news/Illumina-China-tariffs-unreliable-entity-list/739314/)

### Inferences
- `[INFERRED][MED]` 中国的替代是**从新项目和临床阶段项目往后推**：奥浦迈"327 个中试定型管线"、纳微"60+ 三期/申报项目"是未来 3–7 年的商业化份额前导指标；"15+ 个抗体转商业化"说明已批准产品里国产填料不再是零。但纳微大分子介质收入同比持平，说明量还小、或价格在降——替代速度别高估。
- `[INFERRED][MED]` Illumina 案例给了一个可量化的模板：**一纸行政令，一个季度内仪器收入腰斩**。对在华占比高的美系生命科学工具商，这种政治型断供比技术替代更快、更不可预测。它同时证明"绕不开"是有条件的——买方有国产备胎（华大智造）时，监管方才敢下手。
- `[INFERRED][LOW]` 生物类似药和中国出海药企是最有动机选低价耗材的群体，但我没有拿到任何"某生物类似药用了某低价填料并获 FDA/EMA 批准"的点名证据。

### Gaps
- **搜过没找到**：任何点名的"已上市原研生物药批准后更换 Protein A 填料/除病毒滤器/培养基供应商"公开案例（FDA 审评文件、公司公告、会议报告均未检索到）。**不等于不存在**：这类变更走 CBE-30 或年报，本来就不公开。
- **搜过没找到**：分品类、逐年的中国国产化率权威表（一次性袋/培养基/层析填料/过滤器/除病毒滤器 × 2021–2025）。多宁招股书"行业概览"章节应该有，原文未读。
- **没读到**：纳微、奥浦迈、东富龙、楚天 2025 年年报原文；以上数字全是二手转述。
- `[KNOWN 凭训练记忆][MED]` 中国政策驱动还包括：政府采购对"本国产品"给予价格评审优惠的制度安排、生物制造/"卡脖子"专项、以及集采压低药价后药企对成本更敏感。本次未检索到一手文件，日期和比例不在此写。
- **搜过没找到**：药明生物自研或自有品牌培养基/填料/一次性袋的规模数据。

## 4. 绕过在位者的技术路线：连续/强化工艺、膜或纤维层析、非层析捕获、无细胞表达、模态迁移、重组内毒素试剂、类器官与计算方法、测序价格战

### Takeaway
能"绕过"的技术大多已经存在，但**商业化落地慢于宣传**：Protein A 膜至今没有公开的商业化 GMP 部署报道；连续工艺在商业化单抗里仍少见。真正已经在改规则的是**药典和监管层面的替代**（USP <86> 重组内毒素试剂 2025-05 生效、FDA 2025-04 动物试验路线图）和**测序仪竞争**（Roche 2026 年入场）。而且在位者往往自己就是替代技术的卖家。

### Cited Findings

**膜/纤维层析替代 Protein A 填料**
- `[KNOWN][MED]` 供应商口径：制造规模下 3.2 L 甚至 0.8 L 的 Protein A 膜可处理需要 32.0 L 填料的同一批次；Sartobind Rapid A 称可用至 200 个循环；一篇 2026-09 文章称 1,000 L 规模**模型推算**下生产率高 19–20 倍、单批成本最多降 91%。均为供应商或模型数据，非工厂实测。搜索摘要·未开原文。— [Sartorius](https://www.sartorius.com/en/products/process-chromatography/chromatography-consumables/membrane-chromatography/sartobind-rapid-a)；[BioProcess Online 2026-09](https://www.bioprocessonline.com/doc/process-intensification-of-protein-a-affinity-step-for-monoclonal-antibody-purification-using-membrane-and-multi-column-chromatography-0001)；[PMC 综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC10608304)
- `[KNOWN][MED]` Cytiva 自己有 Protein A 纤维产品 Fibro PrismA，一项对比研究称其对单臂副产物的分辨率优于自家填料 MabSelect PrismA——**在位者自己卖替代品**。搜索摘要·未开原文。— [Membranes (MDPI)](https://www.mdpi.com/2077-0375/16/7/222)
- `[KNOWN][HIGH]` **反证**（KU Leuven 学者专栏，2026-06-05，已读正文）：亲和膜"from academic promise toward industrial reality"，但全文**没有报告任何 GMP 或商业化部署案例**；障碍包括配体密度低且不均、反复酸碱再生导致性能下降、名义上相同化学的膜载量差异大；Protein A 本身分子大、贵、膜上表面密度受限。— [BioProcess Online 2026-06-05](https://www.bioprocessonline.com/doc/affinity-membranes-are-moving-closer-to-commercial-reality-0001)
- `[KNOWN][HIGH]` 监管侧反证：按 FDA 2021-06 附录，"change in the resin or filter material"与"substitution of unit operation"均为 PAS（见第 1 节）——已上市产品从填料改膜是高门槛变更。— [FDA 2021-06 指南](https://www.fda.gov/media/109615/download)

**连续/强化工艺**
- `[KNOWN][MED]` BioProcess International 2026-03 电子书：后期临床或商业规模的采用"remains slow"，仅在部分单元操作成功；BioPlan 调查称灌流在商业化单抗生产中"still rare"；39% 的决策者表示 2026 年打算投资连续下游；端到端连续单抗原液生产已在**中试规模**演示。搜索摘要·未开原文。— [BPI 电子书](https://eu-assets.contentstack.com/v3/assets/blt0a48a1f3edca9eb0/blt20d479499929a88d/69b9cf80f51752cd782090f7/24-3-eBook-ContinuousProcessing.pdf)；[Pharma Manufacturing](https://www.pharmamanufacturing.com/production/automation-control/article/55400054/continuous-upstream-bioprocessing-makes-headway-in-biomanufacturing)
- `[KNOWN][LOW]` Enzene 自称 2025 年达到单抗生产成本低于 40 美元/克的目标（公司自述，未独立验证）；Transcenta 把连续工艺技术授权给 EirGenix 和药明生物；2026-12-08 有专栏题为"为什么连续生物工艺并不适合每一种生物药"。搜索摘要·未开原文。— [GEN](https://www.genengnews.com/topics/bioprocessing/fully-continuous-bioprocessing-drops-mab-costs/)；[BioProcess Online 2026-12-08](https://www.bioprocessonline.com/doc/why-continuous-bioprocessing-isn-t-right-for-every-biologic-0001)
- `[KNOWN][LOW]` 多柱周期逆流层析（PCC）使捕获与灌流收获同步；媒体与供应商资料称强化可降成本、厂房最多小 51%。搜索摘要·未开原文。— [BPI](https://www.bioprocessintl.com/continuous-bioprocessing/continuous-bioprocessing-yields-major-gains-in-biopharmaceutical-manufacturing)

**重组内毒素试剂替代鲎试剂（LAL）**
- `[KNOWN][MED]` USP 第 <86> 章 2024-07 批准、**2025-05 正式生效**，允许用非动物来源试剂（重组因子 C 与重组级联试剂）做内毒素检测，定位为 <85> 的替代方法；USP 同时说明现用 LAL 的厂家可继续使用。搜索摘要·未开原文。— [USP 2024-07-26](https://usp.org/node/299366)；[USP 提前采用公告](https://usp.org/node/427981)
- `[KNOWN][MED]` **反证**：bioMérieux 文章称大多数内毒素检测仍用传统方法；供应商立场声明称"regulatory evolution does not immediately equate to industry-wide adoption"。搜索摘要·未开原文。— [bioMérieux](https://www.biomerieux.com/corp/en/blog/pharmaceutical-qc/new-chapter-Quality-Control-how-USP-Chapter-86-transform-approaches-endotoxin-testing.html)；[Associates of Cape Cod 增刊 2025](https://www.acciusa.com/pdfs/supplements/Endotoxin%20Detection%20Part%20XIII/APR_EndotoxinSupplement_2025.pdf)
- `[KNOWN][LOW]` 一则领英帖称 Lonza、bioMérieux、Charles River、FUJIFILM Wako 都在卖重组试剂（来源弱，未核）。— [LinkedIn](https://pk.linkedin.com/in/-mahmoodalikhan)

**类器官/计算方法替代动物试验**
- `[KNOWN][HIGH]` FDA 2025-04-10 宣布逐步取消单抗及其他药物的动物试验要求并发布路线图，从单抗起步；FDA 称典型单抗非临床项目可能用到 100 只以上非人灵长类。此后 FDA 发布了减少单抗非人灵长类试验的指南草案，并于 2026-04 宣布"达成第一年目标"。搜索摘要·未开原文（fda.gov 新闻稿）。— [FDA 2025-04 新闻稿](https://www.fda.gov/news-events/press-announcements/fda-announces-plan-phase-out-animal-testing-requirement-monoclonal-antibodies-and-other-drugs)；[FDA 指南草案新闻稿](https://www.fda.gov/news-events/press-announcements/fda-releases-draft-guidance-reducing-testing-non-human-primates-monoclonal-antibodies)；[FDA 第一年目标](https://www.fda.gov/news-events/press-announcements/fda-achieves-year-1-goals-reducing-animal-testing-drug-development)
- `[KNOWN][MED]` Charles River 的研究模型与服务（RMS）板块占其 2024 年约 40 亿美元收入的 20.5%；其 10-K 写明"Eliminating the use of animals in research may have material adverse effects on our business"；公司同时在布局替代方法（AMAP 项目）。二手报道转述 10-K，搜索摘要·未开原文。— [The Capitol Forum](https://thecapitolforum.com/?p=3958)；[Charles River](https://www.criver.com/eureka/monoclonal-antibodies-animal-testing-vs-alternatives)

**模态迁移：体内 CAR-T**
- `[KNOWN][MED]` 2025-03 至 2026-04，礼来、艾伯维、阿斯利康、BMS、吉利德/Kite 共做了七笔体内 CAR-T 交易，多数在任何患者数据发表之前：阿斯利康–EsoBiotec（首付 4.25 亿美元 + 里程碑 5.75 亿）、艾伯维–Capstan（最高 21 亿美元）、Kite–Interius（3.5 亿美元）、Kite–Pregene（首付 1.2 亿 + 里程碑最高 15 亿）、BMS–Orbital（15 亿）、礼来–Kelonia（含里程碑约 70 亿）。搜索摘要·未开原文。— [Contrary Research](https://research.contrary.com/cutting-edges/2026/big-pharma-buying-vivo-car-t-platforms-before-clinical)；[Fierce Biotech（Capstan）](https://www.fiercebiotech.com/biotech/abbvie-reels-capstan-21b-buyout-charting-course-vivo-car-t-market)；[Fierce Biotech（Interius）](https://www.fiercebiotech.com/biotech/gileads-kite-sails-vivo-car-t-space-350m-interius-buyout)；[Fierce Biotech（Kelonia）](https://www.fiercebiotech.com/biotech/frenzied-feeding-playing-defense-and-disruption-lillys-kelonia-acquisition-and-future-vivo)
- `[KNOWN][MED]` **反证**：同批报道称体外 CAR-T 市场仍在稳步上升；阿斯利康体内项目有一例患者治疗后 19 天心脏骤停死亡的报道——安全性未定。— [Contrary Research](https://research.contrary.com/cutting-edges/2026/big-pharma-buying-vivo-car-t-platforms-before-clinical)

**测序价格竞争**
- `[KNOWN][MED]` Roche 2026 年推出基于 SBX 的 Axelios 1，美国标价 75 万美元；分析师预期是"渐进抢份额而非快速颠覆"。Ultima UG 100 主打 100 美元基因组；Element AVITI 在中通量学术实验室卖得好。搜索摘要·未开原文。— [MedTech Dive](https://www.medtechdive.com/news/roche-takes-on-illumina-with-new-ngs-system/824146/)；[Citeline](https://insights.citeline.com/medtech-insight/business/strategy/illuminas-market-dominance-faces-new-test-as-roche-plans-2026-sequencer-launch-M4QJJAOJHNAOZH2ALL23U7DWGI)；[Labiotech](https://labiotech.eu/in-depth/next-generation-dna-sequencing-market)
- `[KNOWN][LOW]` Illumina 份额：2022 年 Axios 称约 80%；2026 年的数字**互相矛盾**——有的说 60–66%，有的说约 72%，都出自低质量聚合站，没有一手口径。— [Axios 2022](https://www.axios.com/2022/09/29/competition-dna-sequencing-illumina)；矛盾来源：[聚合站 A](https://belcourt.vercel.app/ILMN/business-model)；[聚合站 B](https://businessmodelcanvastemplate.com/blogs/competitors/illumina-competitive-landscape)

### Inferences
- `[INFERRED][MED]` 这些技术对在位者的威胁要按"**谁在卖替代品**"拆：膜层析（Cytiva Fibro、Sartorius Sartobind、Gore）、重组内毒素试剂（Lonza、Charles River 等）、连续工艺设备（Sartorius、Cytiva、Repligen 的 ATF）——大多是在位者自己在卖。所以技术迁移更可能改变**产品组合和单价**，不太会把在位者整个替掉。真正由外来者推动的是测序（Ultima、Element、Roche 对 Illumina）和体内 CAR-T（绕过整条体外细胞处理耗材链）。
- `[INFERRED][MED]` 强化/连续工艺的净效应是**每克抗体的耗材用量下降**（填料体积、培养基体积、厂房规模）。即使供应商不变，同样的药品产量对应的耗材收入会被压缩；供应商靠提价（高载量填料卖更贵）部分对冲。量化数据我没有。
- `[INFERRED][LOW]` 动物试验替代是最明确的"监管主动拆掉需求"的案例，对非人灵长类供应商和安评 CRO 是结构性利空；对生物工艺耗材无直接影响。

### Gaps
- **没搜**（工具调用预算用尽）：沉淀/非层析捕获、无细胞表达的商业化进展；AI 设计分子导致向多肽、寡核苷酸、小分子迁移的量化证据。这三项本笔记无任何来源，不能下结论。
- **搜过没找到**：FDA 批准的"全连续"单抗商业化工艺清单。
- **搜过没找到**：Gore、Purilogics（已被 Donaldson 收购——`[KNOWN 凭训练记忆][MED]`）Protein A 膜的商业化采用数据。
- **搜过没找到**：重组内毒素试剂占内毒素检测总量的比例。
- `[KNOWN 凭训练记忆][MED]` 欧洲药典早于 USP 收录重组因子 C（Ph. Eur. 2.6.32，2021 年生效）；礼来是最早在商业化产品放行中使用 rFC 的大药企之一。本次未检索核实。

## 5. 客户议价力：前 10–20 大药企和大型 CDMO 占供应商收入多少？有没有压价、返利、带价格上限的长约？CDMO 纵向一体化？

### Takeaway
我没有拿到"前 10/20 大客户占比"的任何一手数字——Repligen 只披露"无单一客户 ≥10%"。能证实的是**客户集中度足以让一两家客户的订单变化在季度层面可见**（Danaher 2025 年 Q3 点名"两家大客户"），以及 2022–2025 年的去库存说明客户能把采购推迟数个季度。压价、返利、价格上限条款的公开证据：搜了，没找到。

### Cited Findings
- `[KNOWN][HIGH]` Repligen FY2025 10-K（一手·已读前半）："There was no revenue from customers that represented 10% or more of the Company's total revenue"（2025、2024、2023 三年）；风险因素："we have historically depended on a limited number of customers for a high percentage of our revenues"。— [Repligen 10-K FY2025](https://www.sec.gov/Archives/edgar/data/730272/000119312526076528/rgen-20251231.htm)
- `[KNOWN][HIGH]` 同一 10-K："Our current and future competitors, including certain of our customers, may at any time develop additional products"；"these customers may place fewer orders with us or cease placing orders with us"；点名的竞争对手为 Danaher (Cytiva)、Thermo Fisher、MilliporeSigma、Sartorius；"Competition may result in price reduction, reduced gross margins and loss of market share"。— [同上](https://www.sec.gov/Archives/edgar/data/730272/000119312526076528/rgen-20251231.htm)
- `[KNOWN][HIGH]` 同一 10-K：2025 年收入按客户所在地 北美 49% / 欧洲 34% / 亚太及其他 17%；风险因素摘要提到关税、进出口限制、贸易政策变化可能显著影响成本。— [同上](https://www.sec.gov/Archives/edgar/data/730272/000119312526076528/rgen-20251231.htm)
- `[KNOWN][MED]` Repligen 2025 年总收入 7.38 亿美元，同比 +16%（有机 +14%）。搜索摘要·未开原文。— [Repligen 2025 年报](https://s205.q4cdn.com/906585988/files/doc_financials/2025/ar/Repligen-2025-Annual-Report.pdf)
- `[KNOWN][MED]` Danaher 2025 年 Q3 电话会：生命科学板块耗材下滑，原因是"lower demand from two major customers"和持续的资金约束；生物工艺耗材需求稳健，板块高个位数增长，由大药企和 CDMO 的商业化品种支撑；管理层提到最惠国药价政策是药企制造投资决策的考量因素。搜索摘要·未开原文。— [Danaher Q3 2025 电话会纪要](https://www.aol.com/finance/danaher-dhr-q3-2025-earnings-001935738.html)
- `[KNOWN][MED]` Sartorius：标普 2025-04 把 Sartorius AG 评级下调至 BBB−，理由含生物制药去库存与复苏缓慢；耗材约占销售 75%；2025 年 Q3 管理层称去库存"largely completed"，但客户对设备投资仍犹豫。搜索摘要·未开原文。— [Investing.com（评级）](https://ng.investing.com/news/stock-market-news/sartorius-ag-rating-downgraded-by-sp-global-ratings-amid-market-volatility-93CH-1883290)；[SSB Q3 2025 电话会纪要](https://ng.investing.com/news/transcripts/earnings-call-transcript-sartorius-stedim-biotech-q3-2025-shows-75-sales-growth-93CH-2149428)；[Sartorius 九个月业绩](https://www.sartorius.com/en/company/newsroom/corporate-news/2025-nine-month-results-sartorius-stedim-biotech-1753994)
- `[KNOWN][MED]` 中国侧客户集中的实例：多宁生物的最大客户是药明生物集团。搜索摘要·未开原文。— [证券时报](https://www.stcn.com/article/detail/838176.html)；纳微 2025 年战略客户占填料收入约 53%。— [研报](https://pdf.dfcfw.com/pdf/H3_AP202604161821260079_1.pdf)
- `[KNOWN][LOW]` 药明生物的一次性硬件来源是混合的：一处工厂的 14 台 2,000 L 一次性反应器由 Thermo Fisher 供货，发言人称还有其他供应商；公司自称蛋白生产成本降 70%（公司口径，年份较早）。搜索摘要·未开原文。— [BioPharma-Reporter 2017](https://www.biopharma-reporter.com/Article/2017/12/06/World-s-largest-single-use-plant-begins-cGMP-production)

### Inferences
- `[INFERRED][MED]` "无客户 ≥10%"不等于议价力分散：生物药产能高度集中在十几家大药企和四五家大 CDMO 手里，一家供应商对"前 20"的合计敞口很可能过半，但我没有数字能证明，只能说 Danaher"两家大客户"的表述与此一致。
- `[INFERRED][MED]` 2022–2025 的去库存是一次真实的压力测试：客户可以连续多个季度削减采购而不停产，说明"耗材=刚性经常性收入"在量上并不刚性，只是在份额上黏。它拖累到评级下调（Sartorius）的程度。
- `[INFERRED][LOW]` 供应商的客户同时是竞争对手（Repligen 自陈）是一种被低估的客户力量：Cytiva/默克既买 Repligen 的配体又能自研，供货合同到期就是重新议价点。Repligen–Purolite 合约到 2032 年是可跟踪的日期。

### Gaps
- **搜过没找到**：Danaher、Thermo Fisher、Sartorius Stedim、Merck KGaA 生命科学板块的前 10/20 大客户收入占比。10-K 规则只要求披露 ≥10% 的单一客户，行业惯例是不披露。
- **搜过没找到**：批量返利、带价格上限的长期供货协议、年度降价条款的公开证据。不等于不存在——这类条款属商业机密，几乎不会出现在公开文件里。
- **没读到**：Repligen 10-K 后半部分（约 12.7 万字符未读，可能含更多客户与竞争表述）；Danaher、Thermo Fisher、Sartorius Stedim 2025 年报风险因素原文。
- **搜过没找到**：Lonza、Samsung Biologics、药明生物自产培养基/填料/一次性耗材（纵向一体化）的规模证据。`[KNOWN 凭训练记忆][MED]` Thermo Fisher（Patheon）和默克（MilliporeSigma 的 CDMO 业务）是"工具商自带 CDMO"的反向一体化；富士胶片同时拥有 Irvine Scientific 培养基和 Diosynth CDMO。本次未检索核实。

## 6. 需求侧风险（针对整个工具箱）：融资周期、NIH/学术预算、美国药价政策、关税、中国的出口管制与"不可靠实体"

### Takeaway
2025–2026 年需求侧的坏消息是真实但**不均匀**的：学术/政府端和小型 biotech 端受损最重（Illumina 中国仪器 −54%、多家公司称 2026 年资金约束仍在），商业化生物药耗材端反而稳。药价政策已经落到具体数字（Enbrel −67%、Stelara −66%，2026-01-01 生效），但最惠国协议同时绑着数千亿美元的在美建厂承诺，对设备/耗材供应商短期是利多。中国 2026-10 的技术出口目录是新变量。

### Cited Findings

**学术/政府与融资**
- `[KNOWN][MED]` 2026 年初各公司口径：Danaher Q4'25 称学术与政府需求"remain muted"但环比稳定；Bruker 仍把美国学术与政府资金列为 2026 年逆风；Illumina 与 PacBio 预期资金约束 2026 年持续；Thermo Fisher CEO 称学术与政府客户对资金前景"felt more confident"，寄望 NIH 预算持平。搜索摘要·未开原文。— [Danaher Q4 2025 电话会](https://www.fool.com/earnings/call-transcripts/2026/01/28/danaher-dhr-q4-2025-earnings-call-transcript/)；[Bruker Q4 2025 电话会](https://www.aol.com/articles/bruker-brkr-q4-2025-earnings-162124078.html)；[GenomeWeb](https://www.genomeweb.com/node/655596)
- `[KNOWN][MED]` Revvity：全球学术与政府市场约占其生命科学板块销售 25%。搜索摘要·未开原文。— [360Dx](https://www.360dx.com/node/113981)
- `[KNOWN][MED]` 生命科学工具与诊断的私募融资在 2026 年上半年下降，GenomeWeb 归因于 AI 对风投资金的竞争和联邦科研经费的不确定性。搜索摘要·未开原文。— [GenomeWeb](https://www.genomeweb.com/node/649421)
- `[KNOWN][MED]` **反向证据**：Danaher 给出 2026 年生物工艺高个位数核心增长指引，称药企研发支出在恢复、biotech 需求稳定；摩根士丹利、William Blair 认为 2026 年需求企稳并改善。搜索摘要·未开原文。— [Danaher Q4 2025 电话会](https://www.fool.com/earnings/call-transcripts/2026/01/28/danaher-dhr-q4-2025-earnings-call-transcript/)；[Investing.com（大摩）](https://ng.investing.com/news/stock-market-news/ms-sees-life-science-tools-outlook-steading-danaher-top-pick-2235103)

**美国药价政策**
- `[KNOWN][HIGH]` IRA 首轮谈判价 2026-01-01 生效：Enbrel 30 天用量 2,355 美元，较 2023 年标价 7,106 美元 **−67%**；Stelara 4,695 美元，较 13,836 美元 **−66%**；首批十个药降幅区间 38%（Imbruvica）至 79%（Januvia）。搜索摘要·未开原文（CMS 情况说明书在结果中）。— [CMS 情况说明书](https://cms.gov/files/document/fact-sheet-negotiated-prices-initial-price-applicability-year-2026.pdf)；[Healio](https://www.healio.com/news/rheumatology/20241025/enbrel-stelara-to-be-discounted-nearly-70-through-medicare-price-negotiations)
- `[KNOWN][MED]` CMS 2025-11 宣布首批十个药中有三个因仿制药或生物类似药上市，2027 年不再适用政府定价，其中 Stelara 是唯一的生物药；2028 年周期入选的 15 个药里有 7 个是生物药。搜索摘要·未开原文。— [DLA Piper 2026-03](https://www.dlapiper.com/en-us/insights/publications/2026/03/evaluating-biologic-drug-costs)
- `[KNOWN][MED]` 最惠国（MFN）：2026-08-31 又有九家药企加入，累计 26 家，新一批配套 196 亿美元在美制造投资与原料药储备捐赠；2026-04 行政令把关税减免与药企是否签 MFN 定价及本土生产挂钩；单笔协议有到 2030 年在美投资 500 亿美元的；一份 2025 年统计列出的承诺合计 2,828 亿美元。搜索摘要·未开原文。— [Pharmaceutical Commerce 2026-08-31](https://www.pharmaceuticalcommerce.com/view/mfn-program-nine-drugmakers-manufacturing-investment)；[Sidley 2026-04](https://www.sidley.com/en/insights/newsupdates/2026/04/most-favored-nation-drug-pricing-policy-executive-actions-manufacturer-agreements)；[BioProcess Online 2026-02-18](https://www.bioprocessonline.com/doc/u-s-pharma-tariffs-and-mfn-in-manufacturing-and-procurement-impact-0001)；[CSIS](https://www.csis.org/analysis/securing-future-us-biopharmaceutical-industry-most-favored-nation-paradox)

**中国的反制与管制**
- `[KNOWN][HIGH]` Illumina 不可靠实体清单全过程与 Q3'25 数字见第 3 节。— [MedTech Dive](https://www.medtechdive.com/news/Illumina-China-export-ban-lifted/804880/)
- `[KNOWN][MED]` 2026-10 中国商务部与科技部拟在技术出口目录中新增 40 项 AI、生物医药、光伏技术；自 2026-10-16 起相关技术出口（含许可和未完成的转让）需事前登记，目录征求意见至 2026-11-15；生物医药部分据称涵盖细胞与基因治疗、siRNA；商务部称不针对特定国家或实体。律所解读，搜索摘要·未开原文。— [Greenberg Traurig 2026-10](https://www.gtlaw.com/en/insights/2026/10/chinas-proposed-biopharma-and-ai-technology-export-controls-pre-export-registration-already-applies)；[Morgan Lewis 2026-10](https://www.morganlewis.com/zh-cn/pubs/2026/10/china-proposes-biotech-export-restrictions-implications-for-licensees-and-acquirers)；[Bloomberg Government](https://news.bgov.com/international-trade/china-looks-to-tighten-biotech-exports-allows-licensing-deals)
- `[KNOWN][MED]` 美国侧：商务部 2025-01-15 临时最终规则限制向中国出口高参数流式细胞仪和部分液质联用设备。搜索摘要·未开原文。— [FDD 简报](https://www.fdd.org/analysis/2025/01/21/new-u-s-export-controls-seek-to-prevent-china-from-weaponizing-biotech/)
- `[KNOWN][LOW]` CSET 文章称中国每年进口近 1,000 亿美元实验室设备。**数字偏大，口径不明，待核**。— [CSET](https://cset.georgetown.edu/article/us-export-controls-leave-chinese-researchers-struggling-to-buy-scientific-instruments/)

### Inferences
- `[INFERRED][MED]` 需求风险要按终端拆三层，答案相反：①商业化生物药耗材——跟处方量走，药价砍 2/3 不减用药量（Medicare 降价甚至可能增量），短期最稳；②药企资本开支/设备——MFN 换建厂承诺，2026–2030 是利多，但这是**政治交易驱动的一次性建设潮**，不是周期性需求；③学术/小 biotech 的仪器与试剂——NIH 与融资双杀，最弱。把"生命科学工具"当一个整体谈需求，会得出错误结论。
- `[INFERRED][MED]` 药价政策对耗材供应商的真实传导是**二阶的、滞后的**：药企利润池缩小 → 对制造成本更敏感 → 更有动力推双供应、强化工艺、压价。这正好作用在第 1–2 节说的"监管已放松同类替换"上。时间尺度是数年。
- `[INFERRED][MED]` Stelara 因生物类似药上市而退出谈判名单，提示另一条侵蚀路径：生物类似药商（成本驱动）取代原研药商（质量冗余驱动）成为耗材买家，买家结构变化本身就削弱供应商定价权。
- `[INFERRED][LOW]` 中国 2026-10 目录管的是**技术出口**（许可、转让），直接打击的是跨境 BD 交易，不是美系耗材在华销售；但它与不可靠实体清单合起来说明中国已把生物技术工具当作对等反制的筹码，美系工具商在华收入的政治折价应长期存在。

### Gaps
- **搜过没找到**：NIH 2025、2026 财年实际拨款与间接费用上限政策的最终结果及其对工具商收入的量化影响（只拿到各公司定性表述）。
- **搜过没找到**：针对生物工艺设备与耗材的美国关税（含 232 条款药品调查）的税率和豁免细节。
- **搜过没找到**：MFN 建厂承诺转化为设备、一次性耗材、CDMO 订单的任何量化数据——政策与行业媒体只报承诺总额。
- **搜过没找到**：Thermo Fisher、Danaher 2026 年中国收入及带量采购对其的影响；中国对美系生命科学工具的反倾销调查。
- **搜过没找到**：2026 年 Illumina 是否已被移出不可靠实体清单。最新一手状态止于 2025-11-10（禁令解除、仍在清单）。
- **没搜**：IPAY 2027 入选药品名单及其中生物药。

## 7. 历史核对：曾被称为"绕不开"、后来失去地位的工具/供应商——是什么打破了锁定

### Takeaway
能核实的三个案例里，打破锁定的都**不是客户换了同类供应商**，而是①技术代际更替（Affymetrix 芯片被测序取代）、②政治与新进入者同时出现（Illumina）、③母公司发现这门生意不值当初的价（Lonza 胶囊，属于资本配置失误而非锁定被破）。GE 生命科学和 PerkinElmer 本次没搜到材料，且严格说它们是易主/分拆，不是失去地位。

### Cited Findings
- `[KNOWN][MED]` Affymetrix：首个产品 HIV 基因分型 GeneChip 1994 年推出，1996 年上市；2016-01-08 Thermo Fisher 宣布以每股 14 美元现金、约 13 亿美元收购，2016-03-31 完成；被收购时年收入略高于 3 亿美元，此前两个财年净亏损。搜索摘要·未开原文。— [Thermo Fisher 公告](https://www.thermofisher.com/us/en/home/global/company-information/thermo-fisher-to-acquire-affymetrix.html)；[optics.org](https://optics.org/news/7/1/9)
- `[KNOWN][LOW]` 衰落原因只有评论性来源：2016 年一篇行业博客称 Affymetrix"never seemed to grok that sequencing was taking over their markets"。无硬数据。— [Omics! Omics! 2016-01-11](https://omicsomics.blogspot.com/2016/01/affymetrix-assimilated.html?m=1)
- `[KNOWN][MED]` Illumina：份额从约 80%（2022，Axios）下滑，2026 年口径矛盾（60–66% 对 72%）；2025 年收入 43.4 亿美元对 2024 年 43.7 亿美元基本持平（低质量来源，待核）；Roche 2026 年以 75 万美元标价入场。搜索摘要·未开原文。— [Axios 2022](https://www.axios.com/2022/09/29/competition-dna-sequencing-illumina)；[MedTech Dive](https://www.medtechdive.com/news/roche-takes-on-illumina-with-new-ngs-system/824146/)；[GEN](https://www.genengnews.com/topics/omics/illumina-and-the-state-of-the-genomics-market/)
- `[KNOWN][HIGH]` Illumina 在中国：2025-02 列入清单 → 2025-03 出口禁令 → 2025 年 Q3 中国仪器 −54% → 2025-11-10 禁令解除但仍在清单（见第 3 节）。— [MedTech Dive](https://www.medtechdive.com/news/Illumina-China-export-ban-lifted/804880/)
- `[KNOWN][MED]` Lonza 胶囊：2017 年以 55 亿美元现金（含再融资约 20 亿美元债务）从 KKR 买下 Capsugel；2026-03 签约把胶囊与健康原料业务卖给 Lone Star，企业价值 23 亿瑞郎，预付现金 17 亿瑞郎，保留 40% 少数股权且无管理控制权；2025 年报计提约 13 亿瑞郎减值；交易已完成，Lonza 成为纯 CDMO。搜索摘要·未开原文。**各媒体美元口径不一**（标题分别写 21.1 亿、22 亿、27 亿、30 亿美元），取决于算预付还是企业价值、用哪天汇率。— [Lonza 2025 年报](https://www.lonza.com/annualreport/2025/pages/capsules-health-ingredients)；[CHEManager 2026-03-10](https://chemanager-online.com/en/news/lonza-divests-capsules-health-ingredients-business)；[Pharma Manufacturing](https://www.pharmamanufacturing.com/industry-news/news/55422543/lonza-completes-27b-sale-of-majority-stake-in-capsules-health-ingredients-business)；[Manufacturing Chemist](https://manufacturingchemist.com/lonza-completes-2-11bn-capsugel-divestment-lone-star-cdmo)
- `[COMPUTED][MED]` Capsugel：买入约 55 亿美元，九年后按企业价值约 23 亿瑞郎卖出多数股权——口径不完全可比（Lonza 期间并入了其他健康原料资产，且保留 40%），但方向明确是大幅减值。

### Inferences
- `[INFERRED][MED]` 历史上的锁定是**被绕过去的，不是被正面攻破的**。同类替代（另一家的芯片、另一家的空心胶囊）很少成功；成功的是让整个品类变得不必要的东西（测序之于芯片）或者政治强制（中国之于 Illumina）。对应到生物工艺：最该盯的不是"国产 Protein A 填料抢了多少份额"，而是"抗体这个模态在新药管线里的占比"和"每克抗体耗材用量"。
- `[INFERRED][MED]` Illumina 是最贴近的类比，且同时触发了三种机制：新进入者降价（Ultima、Element）、有分销和注册能力的巨头入场（Roche）、政治断供（中国）。它的仪器装机量和工作流黏性并没有阻止份额下滑，但下滑是以年计的渐进过程——"绕不开"失效的典型形态是**慢性失血**，不是突然断裂。
- `[INFERRED, post-hoc][LOW]` Lonza 胶囊算不上"锁定被破"：空心胶囊的客户黏性一直在，问题是增长和回报撑不起收购价。把它放进这张清单，更多是提醒"黏性 ≠ 好价格买入的好生意"。这是事后解释，不是该框架事前能预测的。

### Gaps
- **搜过没返回结果**：GE Healthcare 生命科学业务出售给 Danaher 及其反垄断剥离、PerkinElmer 的拆分。`[KNOWN 凭训练记忆][MED]` GE 生物制药业务 2020 年以约 214 亿美元卖给 Danaher 并更名 Cytiva，为过反垄断审查向 Sartorius 剥离了部分业务（约 7.5 亿美元）；PerkinElmer 2023 年把分析与企业服务业务卖给 New Mountain Capital（最高约 24.5 亿美元），余下部分更名 Revvity。**这两例是易主和分拆，不是失去市场地位**——GE 卖是因为母公司缺钱，Cytiva 在 Danaher 手里地位没降。用它们论证"锁定会破"站不住。
- **搜过没找到**：Affymetrix 峰值份额、芯片市场萎缩的硬数据。
- **没搜到一手**：Illumina 10-K 关于单 G 测序价格下降轨迹与竞争的自述；Illumina 2025 年收入的一手数字。
- **没搜**：生物工艺领域内部的失位案例（例如早期一次性袋膜材供应商、Pall 被 Danaher 收购前后的滤器份额变化）。
