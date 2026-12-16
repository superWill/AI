# 生物药上游（细胞株 → 培养基 → 反应器）绕不开的供应商

> 调研日期 2026-12-16。只为理解，不含买卖建议、不含目标价。
> 标签口径：`[KNOWN]` = 有带链接的来源写了这句话；`[KNOWN 凭训练记忆]` = 只凭模型训练记忆、本轮没有查到链接，**应视为待核实**；`[COMPUTED]` 计算；`[INFERRED]` 推断；`[GUESS]` 无依据。置信度 HIGH ≥80% / MED 50–80% / LOW 20–50%。
> 「难绕开」分类：**(a)** 写进了注册申报 / 已验证工艺；**(b)** 技术上只有一两家能供；**(c)** 只是习惯和装机量。
> 所有「市场份额」数字，除非注明出自公司申报文件，都是**二手市场研究**（卖报告的公司的摘要页），口径不一、互相不可比，只能当量级看。
> 本轮未能读到的一手文件（抓取失败）：Repligen 2025 年报 PDF、Maravai FY2025 10-K PDF、多宁生物港交所招股书原文、Sartorius / SSB 2025 年报正文、Walsh 2022 全文表格。对应结论都降了置信度并列在各节「缺口」。

## 0. 总览：一张表看「为什么绕不开」

| 环节 | 代表产品 / 公司 | 锁定类型 | 份额证据质量 | 置信 |
|---|---|---|---|---|
| 表达系统 / 宿主细胞 | Lonza GS Xceed（CHOK1SV GS-KO）；Merck CHOZN；Revvity(Horizon) CHO GS-KO；Selexis/KBI SUREtechnology；ATUM Leap-In | **(a)** 最强——主细胞库一旦建立，整个产品生命周期不换；专利费/年费随产品走 | 只有 Lonza 自报「100+ 上市产品」；「占已批准抗体的比例」未查到 | MED |
| 培养基 / 补料 | Thermo Gibco；Merck/MilliporeSigma；Cytiva HyClone；FUJIFILM Irvine；Lonza；Sartorius | **(a)**（配方写进工艺）+ **(c)**；不是 (b)——技术上多家能做 | 二手：Thermo 35.6%，前五 78.1%（单一来源） | LOW–MED |
| 工艺开发微型反应器 | Sartorius Ambr 15 / Ambr 250 | **(c)** 为主，逐步变成 **(a)**（缩小模型数据进入申报的工艺表征部分） | 无装机量数字；综述称「已基本成为行业标准」 | MED |
| 生产级一次性反应器 | Sartorius Biostat STR；Cytiva Xcellerex；Thermo HyPerforma/DynaDrive；Merck Mobius | **(a)** + **(c)**；袋子只能配原厂 | 二手：四家合计 70–75% | LOW–MED |
| 一次性袋 / 管路 / 接头 / 传感器 | Sartorius、Danaher(Cytiva+Pall)、Thermo、Merck、Saint-Gobain、Avantor、Repligen | **(a)**（接触物料的可提取物/浸出物数据包）+ 膜材 **(b)** 倾向 | 二手：Sartorius 17.5%，前五 65% | LOW |
| 灌流 / 细胞截留 | Repligen XCell ATF | **(c)** + **(a)**；**不是**法律意义上的独家——核心专利 2020 年已到期 | 一手：专利到期（10-K）；二手：500+ 站点装机 | MED |
| mRNA 加帽 | TriLink/Maravai CleanCap | **(b)** 专利独家 + **(a)** | 一手（公司自述「唯一授权生产商」）；无份额数字 | MED |
| 病毒载体转染试剂 | Polyplus（Sartorius）PEIpro / FectoVIR | **(a)** + **(c)** | 只有厂商自称第一；无独立份额 | LOW |

`[INFERRED, MED]` 贯穿全表的一条规律：上游「绕不开」的主要机制是 **(a)**——不是别人做不出来，而是换供应商要重做可比性研究并向监管报备，成本和时间风险落在药企身上，所以临床 III 期之后几乎不换。真正的 **(b)**（技术或专利上只有一两家）在上游只有少数几处：CleanCap、专有一次性膜材、以及各家表达系统自身的专利/商业秘密。

---

## 1. 表达系统与细胞株

### Takeaway
细胞株是整条链上锁得最死的一环（类型 a）：主细胞库写进申报文件，产品不死就不换。Lonza GS 是唯一查到公开合同条款的体系——前期费 + 按临床阶段递增的年费 + 净销售额「低个位数」百分比专利费，期限为专利到期或上市后十年取其晚；但「占已批准抗体多少」本轮**未查到**任何可引用数字。

### Cited Findings
- `[KNOWN, HIGH]` Lonza 自己的宣传册称：用 Lonza 表达系统生产的**上市产品超过 100 个**，其中 20 多个是非单抗或新型抗体形式。这是厂商自报，不是独立统计。— [Lonza GS 宣传册](https://www.lonza.com/-/media/Lonza/knowledge/Licensing/tech-brief/25_intbiologics_Lonza-Lab_GS_Brochure_Digital_Singles_final.pdf)
- `[KNOWN, HIGH]` Lonza 称自 2012 年以来在其内部用 GS 平台表达过 2,000 多个产品（开发阶段，不是上市数）。— [Lonza 知识中心](https://www.lonza.com/knowledge-center/biologics/a/tli-biotherapeutic-protein-expression-challenges)
- `[KNOWN, HIGH]` **真实合同条款样本一**（NGM Biopharmaceuticals 2014 年多产品许可，出自其 10-K）：前期费 £250,000；每个候选药在进入临床前年费 £25,000，进入 I / II / III 期后年费升至 £100,000 / £150,000 / £300,000；另有临床和商业里程碑一次性付款；按净销售额向 Lonza 付**低个位数**百分比专利费；专利费义务逐产品计算，持续到最后一项许可专利到期或首次商业销售后十年（取较晚者）。— [NGM 10-K FY2022](https://www.sec.gov/Archives/edgar/data/1426332/000162828023005569/ngm-20221231.htm)
- `[KNOWN, HIGH]` **真实合同条款样本二**（2022 年 7 月的 Lonza 许可，出自 JATT Acquisition 的 S-4/A）：专利费为净销售额的「最高低个位数百分比」，期限为「商业上标准的 10 年」；**费率取决于谁来生产**——自己生产、合作方生产还是第三方生产，条款不同。— [JATT S-4/A](https://www.sec.gov/Archives/edgar/data/1855644/000110465923024425/tm2218919-29_s4a.htm)
- `[KNOWN, MED]` Lonza 把 GS Xceed 多产品许可授给过 argenx（2015）、Sorrento（2013）、Genentech 等；新闻稿均不披露费率。— [argenx 公告](https://www.argenx.com/news/lonza-and-argen-x-announce-multi-product-gs-xceedtm-license-agreement-therapeutic-antibodies)；[Sorrento 8-K](https://www.sec.gov/Archives/edgar/data/0000850261/000119312513326034/d582099dex991.htm)；[Genentech 许可](https://www.biospace.com/lonza-group-ltd-grants-genentech-inc-license-to-gs-gene-expression-system)
- `[KNOWN, HIGH]` Walsh《Biopharmaceutical benchmarks 2022》（Nature Biotechnology，2022-12）覆盖 2018-01 至 2022-06 在美/欧获批的 197 个生物药，单抗占这四年全部获批的 53.5%。文章表格逐个标了表达宿主，但本轮没读到汇总比例。— [Nature Biotechnology](https://www.nature.com/articles/s41587-022-01582-x)；[PMC 全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC9735008)

### Inferences
- `[INFERRED, MED]` 谁付钱给谁：**药企（或其 CDMO 客户）→ 表达系统持有人**。Lonza 条款里「谁生产决定费率」这一条，实际作用是把许可和 Lonza 自己的代工产能捆在一起——在 Lonza 生产通常条件更好，拿出去生产要多付。这是表达系统作为「引流品」而不只是收费品的证据。
- `[INFERRED, MED]` 低个位数专利费 × 十年，对一个年销几十亿美元的抗体是每年数千万美元量级——对药企不痛，但对许可方是几乎零成本的收入。因此竞争对手的打法是「免专利费」（见下方训练记忆条目），而不是做得更好。
- `[INFERRED, HIGH]` 锁定类型 (a)：换宿主细胞 = 换产品。监管上等于新的细胞底物，需要全套可比性甚至桥接临床，所以上市后不会发生。

**凭训练记忆、本轮未取得链接（待核实）：**
- `[KNOWN 凭训练记忆, MED]` 表达体系分两代：早期 DHFR/甲氨蝶呤扩增（CHO-DG44、DUXB11，基本无许可费）和 GS/蛋氨酸亚砜亚胺筛选；GS Xceed（2012 年推出）用的是敲除内源 GS 的 CHOK1SV GS-KO 宿主。
- `[KNOWN 凭训练记忆, MED]` Merck KGaA 的 CHOZN GS-/- 来自收购 Sigma-Aldrich（2015）的 SAFC 业务，用锌指核酸酶敲除 GS；Horizon Discovery 的 CHO-K1 GS-KO 现属 Revvity（原 PerkinElmer，2020–21 年收购 Horizon）。两家的卖点都是**一次性前期费、不收销售专利费**，直接针对 Lonza 的收费模式。具体金额未查到。
- `[KNOWN 凭训练记忆, MED]` Selexis（SUREtechnology / SURE CHO-M）2017 年被 JSR Life Sciences 收购，与 KBI Biopharma 同属一个集团；ATUM 的 Leap-In 转座酶平台走的是「转座酶定点整合 + 混合池直接上临床」路线。
- `[KNOWN 凭训练记忆, LOW]` 印象中 Walsh 2022 的结论是哺乳动物细胞约占近年获批产品的三分之二、其中 CHO 约九成——**数字未核实，不要直接引用**。

### Gaps
- **未查到**：GS / CHOZN / Horizon / Selexis / ATUM 各自占已批准抗体的比例。没有公开的独立统计；Lonza 只给总数。
- **未查到**：CHOZN、Horizon、Selexis、ATUM 的任何公开合同条款（搜索只返回通用许可知识）。
- **未查到**：Lonza 许可业务的收入规模（年报未读到）。
- 大型药企（罗氏/基因泰克、安进、再生元等）用自有宿主细胞，不付外部专利费——这部分占已批准抗体的比例同样未查到，但它直接决定「Lonza 占比」的上限。

---

## 2. 培养基与补料

### Takeaway
培养基是「配方锁定」而不是「技术独家」：赛默飞、默克、Cytiva 都能做，但一旦某个配方写进已验证工艺，换供应商就要按风险分级向监管报备。唯一的份额数字（赛默飞 35.6%、前五 78.1%）来自单一二手来源，置信度低。

### Cited Findings
- `[KNOWN, LOW——单一二手来源]` Global Market Insights：2025 年细胞培养基市场赛默飞份额「超过 35.6%」；前五（赛默飞、Merck KGaA、Cytiva/Danaher、Sartorius、FUJIFILM Irvine Scientific）合计 78.1%。未拆 Gibco 单品牌，未给默克和 Cytiva 的单独数字。— [GMI 培养基市场](https://www.gminsights.com/industry-analysis/cell-culture-media-market)
- `[KNOWN, LOW——二手，口径更宽]` MarketsandMarkets：整个细胞培养市场（含血清、试剂、设备，不只是培养基）前五合计 60–65%。与上一条**不可比**。— [MarketsandMarkets](https://www.marketsandmarkets.com/ResearchInsight/cell-culture-market.asp)
- `[KNOWN, HIGH——一手监管文本，已读原文第 11–12、15 页]` FDA《Chemistry, Manufacturing, and Controls Changes to an Approved Application: Certain Biological Products》（2021-06）把「原料」明确定义为**包括培养基、缓冲液和辅助材料**，并对「更换原料供应商」给了三档：
  - 事先批准补充申请（PAS）：供应商变更「有重大可能影响产品质量」；
  - 30 天后生效（CBE30）：举例为助滤剂、病毒疫苗生产用的胰酶或血清的供应商变更；
  - 年报即可：对质量影响极小，**且**材料的具体用途、理化性质、杂质含量、接受标准都不变。
  — [FDA 指南 PDF](https://www.fda.gov/media/109615/download)
- `[KNOWN, HIGH——同一文件第 3 页]` **重要限定**：这份 2021 年指南适用于疫苗、血浆制品、细胞与基因治疗产品等；**不适用于** 21 CFR 601.2(a) 所列的「特定生物技术产品」（单抗和重组蛋白属于这一类），那一类仍引用 1997 年 7 月的另一份指南；生物类似药也不在范围内。— [同上](https://www.fda.gov/media/109615/download)；1997 年指南见 [FDA](https://www.fda.gov/media/75318/download)（本轮未读正文）
- `[KNOWN, HIGH]` 同一指南：可以事先提交「可比性方案」（本身按 PAS 审批），获批后同类变更可以走更轻的报告类别，并且可以跨多个产品。— [同上，第 9 页](https://www.fda.gov/media/109615/download)
- `[KNOWN, HIGH]` ICH Q5E 是工艺变更后可比性的总框架：不要求变更前后质量属性完全相同，要求「足够相似」且对安全有效性无不利影响。— [ICH Q5E（EMA 版）](https://www.ema.europa.eu/en/documents/scientific-guideline/ich-q-5-e-comparability-biotechnologicalbiological-products-step-5_en.pdf)
- `[KNOWN, MED]` WHO 案例（疫苗）：把细胞培养改为无动物源培养基时，监管要看药典和非药典培养基成分的检验报告书，以及改后培养基的验证数据。— [PMC6863427](https://pmc.ncbi.nlm.nih.gov/articles/PMC6863427)
- `[KNOWN, MED]` BioPlan/BioPhorum 2023 年访谈：培养基和缓冲液的交期在疫情**之前**就已拉长；疫情后终端用户在「拆分订单、认证新供应商、寻找第二来源」，有药企备到 10 个月安全库存。样本只有 10 家用户 + 10 家供应商。— [BioProcess International 2023-06-26](https://bioprocessintl.com/supply-chain/post-covid-supply-chain-challenges-are-easing-part-1-new-competition-is-changing-industry-s-buying-behavior)

### Inferences
- `[INFERRED, MED]` 换培养基供应商实际要做的事分三层：① 同一配方换代工厂（药企持有配方，只换生产方）——若理化性质和标准不变，可落在最轻一档；② 换成另一家的**专有目录培养基**——配方不同，等于工艺变更，需要缩小模型 + 中试/生产批的可比性数据，报告类别上升；③ 上市后几乎没人做②。所以培养基的锁定强度取决于**配方归谁**：目录培养基（配方归供应商）锁得死，定制/自有配方（配方归药企）可以双源。
- `[INFERRED, MED]` 这解释了为什么大药企倾向自有配方 + 多家代工，而中小 Biotech 和 CDMO 平台工艺更依赖 Gibco / HyClone / Cellvento 等目录品——后者才是供应商定价权所在。
- `[INFERRED, LOW]` 锁定类型：(a) 为主，(c) 为辅，**不是 (b)**。干粉培养基是几十到上百种已知化学品的混合物，壁垒在批间一致性、原料溯源和大规模干粉/液体产能，不在专利。

**凭训练记忆、本轮未取得链接（待核实）：**
- `[KNOWN 凭训练记忆, HIGH]` 归属关系：Gibco = Thermo Fisher（经 Life Technologies）；HyClone = Cytiva，2014 年 GE 从 Thermo 买来（Thermo 收购 Life Technologies 时被要求剥离），2020 年随 GE 生物制药业务并入 Danaher；Irvine Scientific 2018 年被 FUJIFILM 收购；SAFC / Cellvento / EX-CELL = Merck KGaA。
- `[KNOWN 凭训练记忆, MED]` 专有培养基的完整配方通常不向药企披露，申报时由供应商通过药物主文件（DMF）或保密披露直接交给监管——这本身就是换不动的原因之一。

### Gaps
- **未查到**：默克、Cytiva HyClone、FUJIFILM Irvine、Lonza 各自的培养基份额；各公司年报不单列培养基收入。
- **未查到**：单抗/重组蛋白（1997 年指南覆盖）更换培养基供应商的明确报告类别原文。
- **未查到**：欧盟变更分类（IA/IB/II 类）对培养基变更的对应条款。
- 二手份额只有 GMI 一个来源给了数字，没有第二个来源可以给区间。

---

## 3. 反应器：不锈钢 vs 一次性，以及 Ambr 是不是事实标准

### Takeaway
生产级一次性反应器是四家寡头（Sartorius、Danaher/Cytiva、赛默飞、默克），二手估计合计 70–75%；锁定来自「袋子只能配原厂机架」和工艺验证。Ambr 在工艺开发里有文献明确称其「已基本成为行业标准的微型反应器」，但这是习惯 + 数据积累（类型 c，正在向 a 过渡），**没有**装机量或采用率数字，也有论文把它列为几种可接受工具之一。

### Cited Findings
- `[KNOWN, LOW——二手]` MarketsandMarkets：2025 年一次性反应器市场 Sartorius、Danaher、赛默飞、Merck KGaA 四家合计 **70–75%**。— [MarketsandMarkets](https://www.marketsandmarkets.com/ResearchInsight/single-use-bioreactor-market.asp)
- `[KNOWN, LOW——二手，口径是整个一次性生物工艺而非仅反应器]` Global Market Insights：2025 年 Sartorius 份额「超过 17.5%」居首；前五（加上 Avantor）合计 65%。— [GMI 一次性生物工艺](https://www.gminsights.com/industry-analysis/single-use-bioprocessing-market)
- `[COMPUTED, LOW]` 两个来源给出的「头部合计」区间：**65%–75%**（口径不同，只能说明是寡头格局，不能说明谁第一）。
- `[KNOWN, MED]` BioPlan 第 21 次年度调查（搜索摘要转述，未读原报告）：2024 年受访工厂中使用一次性系统的比例达 87%。这是「用没用」，不是产能占比。— [intuitionlabs 转述](https://intuitionlabs.ai/articles/single-use-bioreactor-manufacturers)
- `[KNOWN, MED]` Sartorius 自述在过滤、发酵、细胞培养和流体管理领域居「领先地位」；Morningstar 的公司报告也称其在反应器市场领先。都是定性说法，无数字。— [Sartorius 2025 年报入口](https://www.sartorius.com/ar2025)；[Morningstar](https://www.morningstar.com/company-reports?listing=0P00009QRX)
- `[KNOWN, HIGH]` Sartorius Stedim Biotech 2025 年初步业绩：销售额 €29.67 亿，按固定汇率增长 9.6%；设备业务因客户压缩资本开支而疲弱，但年内出现触底迹象；公司预期生物工艺市场中期年增 8–10%。— [SSB 2025 初步业绩](https://www.sartorius.com/en/company/newsroom/corporate-news/preliminary-full-year-results-2025-sartorius-stedim-biotech-1793966)
- `[KNOWN, MED]` **Ambr 的地位**：FUJIFILM Diosynth 的行业综述写道，ambr 15 和 ambr 250「已基本成为行业标准的微型反应器」，最初用于细胞株筛选和工艺优化，现在越来越多地用作**后期工艺表征的缩小模型**。— [FUJIFILM《Scale Down Model Development in ambr systems》](https://fujifilmbiotechnologies.fujifilm.com/wp-content/uploads/2020/03/Scale-Down-Model-Development-in-ambr-systems-An-industrial-Perspective.pdf)
- `[KNOWN, MED]` 百时美施贵宝与伦敦大学学院的团队报告 ambr 250 对多种细胞株体系都是好的缩小模型；2018 年会议摘要称它「正被多个团队迅速采用」，同时指出当时把它作为缩小系统的表征数据还很少。— [ECI 会议](https://dc.engconfintl.org/ccexvi/33)
- `[KNOWN, MED]` **反面证据**：一篇阿斯利康相关的 2023 年论文把 ambr 15 / 250 描述为与台式系统「可比的缩小模拟」之一，和其他高通量工具并列——即「被接受的选项之一」，没有称其为唯一基准。— [Frontiers 2023](https://www.frontiersin.org/articles/10.3389/fbioe.2023.1160223/full)
- `[KNOWN, HIGH]` 产品规格：Ambr 15 并行 24 或 48 个 10–15 mL 微反应器；Ambr 250 高通量版最多 24 个 100–250 mL。Sartorius 用 BioPAT Process Insights 软件把 Ambr → Univessel → Biostat STR 的放大换算串起来。— [Sartorius Ambr 产品页](https://www.sartorius.com/en/products/fermentation-bioreactors/ambr-multi-parallel-bioreactors)

### Inferences
- `[INFERRED, MED]` Ambr 的锁定机制是**数据惯性**：一家公司用 Ambr 积累了几十个项目的「Ambr 结果 ↔ 2,000 L 结果」对照后，换平台等于把这套经验清零。当缩小模型的数据被用于申报中的工艺表征时，它就从习惯 (c) 滑向 (a)。
- `[INFERRED, MED]` Sartorius 的打法是「漏斗」：Ambr 占住早期开发 → 同一软件做放大 → 生产级 Biostat STR 和配套袋子。Ambr 本身收入不大，价值在于决定后面的大单。这条是推断，未见公司披露 Ambr 到 STR 的转化率。
- `[INFERRED, HIGH]` 生产级一次性反应器的锁定：袋子（含搅拌桨、喷气头、传感器接口）是按各家机架专门设计的，**不能跨品牌互换**；耗材的重复购买才是利润来源。类型 (a) + (c)。
- `[INFERRED, MED]` 不锈钢 vs 一次性不是谁替代谁，而是按规模分工：超大品种的长期商业化生产仍用万升级不锈钢罐，临床阶段、多品种、小批量和细胞基因治疗用一次性。

**凭训练记忆、本轮未取得链接（待核实）：**
- `[KNOWN 凭训练记忆, HIGH]` Ambr 来自 TAP Biosystems，Sartorius 于 2013 年底收购。
- `[KNOWN 凭训练记忆, MED]` 一次性反应器主流上限是 2,000 L；近年出现 4,000–6,000 L（赛默飞 DynaDrive 5,000 L、ABEC 的 CSR 系列）。不锈钢大罐在 10,000–25,000 L 量级，集中在三星生物、Lonza、罗氏、勃林格殷格翰等。
- `[KNOWN 凭训练记忆, MED]` Sartorius 的资本市场日材料里常有按品类自评的「市场地位」页（如发酵/流体管理居首）。本轮未取到原件，不引用具体名次。

### Gaps
- **未查到**：Ambr 装机台数、在前二十大药企里的渗透率、Ambr 耗材收入——Sartorius 不披露。
- **未查到**：任何一家的生产级一次性反应器单独份额（只有四家合计）。BioPlan 年度报告里有按品牌的使用率表，但属付费内容，未读到。
- **未查到**：不锈钢与一次性的全球产能（升）占比的可引用来源。
- Sartorius AG / SSB 2025 年报正文和资本市场日文件未读到，「领先」只有定性描述。

---

## 4. 一次性袋、管路、接头、传感器；膜材瓶颈与可提取物/浸出物锁定

### Takeaway
2020–22 年的短缺证明这一段是有真实供给瓶颈的：一次性系统交期被拉到 10–12 个月，有报道称到 18 个月，原因之一是高纯聚合物短缺，且问题在新冠之前就已出现。短缺之后药企开始认证第二供应商，但一次性组件在已验证工艺里的替换仍受接触物料数据包约束（类型 a）。

### Cited Findings
- `[KNOWN, MED]` BioProcess Insider 引 ABEC：有生物制造商为一次性设备等了近一年；一位供应商称同行交期拉到「10、11 甚至 12 个月」。— [BioProcess International](https://bioprocessintl.com/upstream-downstream-processing/single-use-lead-times-up-to-12-months-as-covid-takes-its-toll)
- `[KNOWN, MED——付费媒体，仅见搜索摘要]` Pink Sheet：一次性系统采购交期一度增至 18 个月，许多客户提前 18–24 个月下单。— [Pink Sheet](https://pink.pharmaintelligence.informa.com/PS144629/Pandemic-Response-Strains-Global-Biopharmaceutical-Reactor-Capacity)
- `[KNOWN, MED]` BioPlan 作者文章：一次性设备交期变长是因为**高纯聚合物短缺**，且这些问题**早于新冠**；BioPlan 2021 年第 18 次年度调查记录了原料短缺对袋子供应的影响。— [Bioprocess Online](https://www.bioprocessonline.com/doc/the-single-use-bioprocessing-bottleneck-looking-ahead-0001)
- `[KNOWN, MED]` 2023 年 BioPlan/BioPhorum 访谈（10 家用户 + 10 家供应商）：复杂一次性器件，用户预期交期 45 周，供应商自称 29 周；层析填料，用户感知 55 周，供应商称 19 周。疫情期间供应商平均同比增长 27%（疫情前 12–14%）；到 2023 年上半年，7/10 的供应商报告订单至少中度下降，一家称新订单 12 个月降 50%；超过 71% 的用户预期供应商竞争会持续；二、三、四线供应商成功进入市场。— [BioProcess International 2023-06-26](https://bioprocessintl.com/supply-chain/post-covid-supply-chain-challenges-are-easing-part-1-new-competition-is-changing-industry-s-buying-behavior)
- `[KNOWN, MED]` 同一文章引用户原话：「我们认证多家供应商……以防某一家不肯谈价格」——说明多源的动机之一是议价，不只是保供。— [同上](https://bioprocessintl.com/supply-chain/post-covid-supply-chain-challenges-are-easing-part-1-new-competition-is-changing-industry-s-buying-behavior)
- `[KNOWN, LOW]` BioPlan 2024 年调查：对一次性系统**成本**满意的受访者只有 46.4%。— [intuitionlabs 转述](https://intuitionlabs.ai/articles/single-use-bioreactor-manufacturers)
- `[KNOWN, HIGH]` Repligen 10-K（FY2020）在风险因素里把 Danaher（Pall + Cytiva）、赛默飞、MilliporeSigma、Sartorius 列为过滤/流体领域的竞争对手，同时指出 Cytiva 和 MilliporeSigma 是它最大的两个客户——即这四家既是对手又是渠道。— [Repligen 10-K FY2020](https://www.sec.gov/Archives/edgar/data/730272/000119312521054675/d105808d10k.htm)

### Inferences
- `[INFERRED, MED]` 瓶颈在**膜材和树脂**而不在制袋：制袋是焊接组装，可以快速扩产；多层共挤膜及其上游的医用级聚乙烯/EVOH 树脂需要长期稳定的配方和供应承诺，任何树脂牌号变更都会触发膜的重新表征。所以膜材更接近 (b)，袋子本身是 (a)。
- `[INFERRED, MED]` 可提取物/浸出物锁定的机制：每种接触产品的膜、管、接头都有一套由供应商出具的可提取物数据包，药企再做自己工艺条件下的浸出物评估并纳入申报或验证文件。换一家的袋子 = 换膜配方 = 重做评估。成本不高但耗时，且没人愿意为省耗材钱承担上市产品的变更风险。
- `[INFERRED, MED]` 2023 年后的格局变化：需求回落 + 新进入者 + 药企主动双源，对老四家的**价格**有压力，但对**已锁定项目**的替换影响小。新进入者拿到的主要是新项目和非关键位置（缓冲液袋、储液袋）。

**凭训练记忆、本轮未取得链接（待核实）：**
- `[KNOWN 凭训练记忆, MED]` 各家专有膜：Sartorius Flexsafe（S80 聚乙烯膜，与 Südpack 合作）、赛默飞 Aegis5-14 / CX5-14、Cytiva Fortem、默克 PureFlex / Ultimus。膜不通用是袋子不通用的根源。
- `[KNOWN 凭训练记忆, MED]` 细分件的强势品牌：无菌接头 CPC AseptiQuik（Dover 旗下 Colder Products）、Pall Kleenpak、Sartorius Opta；管路 Saint-Gobain C-Flex、Sani-Tech，DuPont Liveo（原道康宁）硅胶管，Watson-Marlow；一次性传感器 PreSens（光学 pH/溶氧）、Hamilton、PendoTECH（已并入 Mettler-Toledo）；Avantor 主要做流体组件和整合；Repligen 通过收购进入流体管理。
- `[KNOWN 凭训练记忆, MED]` Danaher 2015 年收购 Pall、2020 年收购 GE 生物制药业务（Cytiva），2023 年把两者合并为一个经营单元。
- `[KNOWN 凭训练记忆, LOW]` 可提取物测试的行业共识方案出自 BioPhorum（BPOG），美国药典 <665> 章规定生产用塑料组件的表征要求，印象中 2026 年 5 月起正式生效——**日期未核实**。若属实，会把接触物料的数据要求进一步制度化，抬高小供应商的进入成本。

### Gaps
- **未查到**：按公司拆分的袋/管/接头/传感器份额（只有整个一次性生物工艺口径的 Sartorius 17.5%）。
- **未查到**：2021–22 年具体是哪种树脂、哪家树脂厂出了问题的一手来源；也未查到四大厂商扩产金额的原始公告。
- **未查到**：USP <665> 生效日期及 FDA 对一次性接触物料变更的报告类别原文。
- Thermo、Danaher、Merck KGaA 的 2025 年报未读（时间预算用尽），它们的一次性业务规模本笔记没有数字。

---

## 5. 灌流 / 细胞截留：Repligen XCell ATF 是不是事实独家？

### Takeaway
**不是法律意义上的独家，是装机量和已验证工艺造成的事实主导。** ATF 的核心专利已于 2020 年到期（Repligen 自己的 10-K 写的），Cytiva 和 Meissner 已有竞品；但卖方分析师判断竞争威胁「有限到没有兑现」，依据是 500 多个站点的装机基数。Repligen 自己的年报没有把 XCell ATF 称为市场领导者。

### Cited Findings
- `[KNOWN, HIGH——一手]` Repligen FY2020 10-K：「我们从 Refine 收购的 ATF 及其在灌流中使用方法的专利已于 2020 年到期」，公司称正在开发新技术来抵消到期影响。— [Repligen 10-K FY2020](https://www.sec.gov/Archives/edgar/data/730272/000119312521054675/d105808d10k.htm)
- `[KNOWN, HIGH——一手]` 同一份 10-K **没有**把 XCell ATF 称为领导者（「leader」只用于 OPUS 预装柱），也没有给出使用 ATF 的已批准药品数量；只说它用于上游灌流（连续）和 N-1 步骤的细胞培养。— [同上](https://www.sec.gov/Archives/edgar/data/730272/000119312521054675/d105808d10k.htm)
- `[KNOWN, HIGH——一手]` Repligen 自己生产 XCell ATF、KrosFlo TFF、KrosFlo TFDF 所用的中空纤维过滤器（垂直整合）；同时在风险摘要里写「我们依赖有限数量的供应商，某些产品只有一家供应商」。— [同上](https://www.sec.gov/Archives/edgar/data/730272/000119312521054675/d105808d10k.htm)
- `[KNOWN, MED——二手，卖方观点]` Leerink Partners 2025 年 9 月报告：对 ATF 竞争的担忧「被夸大」，来自 Cytiva 和 Meissner 的威胁「有限到没有兑现」；Repligen 有 **500 多个站点**的 ATF 装机；同时认为市场流传的「每个重磅药 $15M+ 的 ATF 机会」对多数重磅药仍是高估。— [Pharma Manufacturing](https://www.pharmamanufacturing.com/production/article/55315942/bioprocessing-remains-a-strong-growth-driver-for-life-science-tools-bodes-well-for-repligen)
- `[KNOWN, HIGH]` Repligen 2025 全年收入 $7.38 亿，报告口径和有机非新冠口径均增长 16%；过滤板块（含 ATF）全年偏弱，但第四季度增长由流体管理和 ATF 耗材带动。— [Repligen 2025 Q4 业绩公告（2026-02）](https://investors.repligen.com/press-releases/news-details/2026/Repligen-Reports-Fourth-Quarter-and-Full-Year-2025-Financial-Results-and-Provides-2026-Financial-Guidance/default.aspx)
- `[KNOWN, HIGH——厂商资料]` XCell ATF 覆盖工艺开发到临床和商业生产，可配最大 5,000 L 反应器。— [Repligen XCell ATF 宣传册](https://repligen.com/Products/xcell-atf/BR_XCell_ATF_System_Brochure_11122024.pdf)

### Inferences
- `[INFERRED, MED]` 分类：**(c) 装机量与经验 + (a) 已验证工艺**，不是 (b)。专利到期六年后仍无对手拿走显著份额，说明壁垒在于：药企的强化灌流工艺是围绕 ATF 的剪切特性、滤膜污染曲线开发并验证的，换截留装置要重做工艺表征。
- `[INFERRED, MED]` 结构性风险不是「被别的 ATF 替代」，而是：① 灌流本身的采用速度（多数商业化抗体仍是补料分批）；② Repligen 自己的 TFDF 或其他截留方式在新项目里分流；③ Leerink 提示的单药机会被高估。
- `[INFERRED, LOW]` 「强化补料分批 + N-1 灌流」比全程连续灌流普及得更快，ATF 在 N-1 位置的用量小于在生产罐的用量——这会让「ATF 是标准」和「ATF 收入不大」同时成立。未见数据支持，仅为逻辑推断。

**凭训练记忆、本轮未取得链接（待核实）：**
- `[KNOWN 凭训练记忆, HIGH]` Repligen 于 2014 年收购 Refine Technology 获得 ATF。
- `[KNOWN 凭训练记忆, MED]` 替代方案：用低剪切磁悬浮泵（Levitronix）做切向流过滤；Cytiva 的 Xcellerex 自动灌流系统；Artemis Biosystems 的 VHU；声波分离、倾斜沉降器、离心；以及 Repligen 自家的 KrosFlo TFDF。

### Gaps
- **未查到**：使用 ATF 的已获批药品数量和名单。
- **未查到**：ATF 在灌流细胞截留里的份额数字（任何来源）。
- Repligen **2025 年报 PDF 抓取超时**，未能读到最新的竞争描述、ATF 新专利状况和供应商集中度表述——上面的专利和竞争文字出自 FY2020 10-K，可能已更新。
- Leerink 报告本身未读到，只有媒体转述。

---

## 6. 病毒载体 / 细胞与基因治疗 / mRNA 的单点依赖

### Takeaway
这一段里唯一查到一手证据的「专利型独家」是 CleanCap：TriLink 自称是 CleanCap 加帽类似物的唯一授权生产商，并在 2026 年继续在中国拿到新专利；但它的收入高度依赖少数商业化疫苗的大单，2025 年 TriLink 收入同比下降 39%。Polyplus 的主导地位只有厂商自称和 24 亿欧元的收购价作旁证，没有独立份额数字。

### Cited Findings
- `[KNOWN, HIGH——公司自述]` TriLink 称自己是 CleanCap 加帽类似物的「唯一授权生产商」，并向在 mRNA 产品中使用 CleanCap 的公司提供许可；CleanCap 在美国、欧盟、澳大利亚、日本、韩国、香港、加拿大有专利。— [Business Wire 2026-07-20](https://www.businesswire.com/news/home/20260720933381/en/)
- `[KNOWN, HIGH]` 2026 年 TriLink 在中国先后获得两项 CleanCap 专利：7 月的方法专利，9 月的覆盖加帽类似物化合物本身的物质组成专利。— [Business Wire 2026-09-29](https://secure.businesswire.com/news/home/20260929862025/en/TriLink-BioTechnologies-Secures-Additional-China-Patent-for-CleanCap-Technology-Adding-Broad-Composition-of-Matter-Protection-to-Reinforce-Its-Global-IP)
- `[KNOWN, MED——搜索摘要转述 10-K，原 PDF 抓取失败]` Maravai FY2025：TriLink 占全年收入 64%；TriLink 收入同比下降 39.0%，主因是缺少商业化阶段疫苗项目的大批量 CleanCap 订单；公司把「大批量 CleanCap 销售的规模和持续时间不确定」列为风险。— [Maravai 2025 Q4 业绩公告（2026-02-25）](https://www.businesswire.com/news/home/20260225829291/en/maravai-lifesciences-reports-fourth-quarter-and-full-year-2025-financial-results)
- `[KNOWN, HIGH]` Sartorius 于 2023-03-31 宣布以约 €24 亿从私人投资者手中收购 Polyplus，2023-07-18 完成；Polyplus 约 270 名员工，产品是转染试剂和质粒 DNA，Sartorius 称其为病毒载体生产的关键投入品。— [Sartorius 收购公告](https://www.sartorius.com/en/company/newsroom/corporate-news/sartorius-to-acquire-polyplus-1410674)；[完成公告](https://www.sartorius.com/en/company/newsroom/corporate-news/sartorius-completes-acquisition-of-polyplus-1454004)
- `[KNOWN, MED——厂商自述]` Polyplus 的产品：PEIpro（聚乙烯亚胺类转染试剂，有研究级、HQ 级、GMP 级），以及针对腺相关病毒和慢病毒的 FectoVIR-AAV / FectoVIR-LV。2019 年推出的 PEIpro-GMP 被其称为首个符合全球 cGMP 病毒载体生产要求的转染试剂。「排名第一」是其自己的营销用语。— [Polyplus 并入 Sartorius 页面](https://www.sartorius.com/pr/polyplus-integration)；[BioSpace 2019](https://www.biospace.com/polyplus-transfection-expands-gmp-portfolio-to-deliver-flexibility-for-gene-and-cell-therapy-manufacturing)
- `[KNOWN, HIGH——一手监管文本]` FDA 2021 年变更指南**明确覆盖细胞与基因治疗产品和疫苗**，因此其「更换原料供应商」三档规则（见第 2 节）直接适用于转染试剂、质粒、加帽试剂这类原料。— [FDA 指南第 3、11–12 页](https://www.fda.gov/media/109615/download)

### Inferences
- `[INFERRED, MED]` CleanCap = **(b) + (a)**：专利保护的共转录加帽类似物，只有一家授权生产；但它**有技术替代**（酶法加帽、早期的 ARCA），所以是「选了就换不了」而不是「不选就做不了」。
- `[INFERRED, MED]` CleanCap 的案例说明一个容易被忽略的点：**供应商绕不开 ≠ 供应商收入稳定**。锁定保证的是「这个产品不换供应商」，不保证这个产品自己的销量。新冠疫苗需求下降后，独家地位没有挡住收入下降 39%。
- `[INFERRED, LOW]` Polyplus = (a) + (c)：聚乙烯亚胺本身是通用化学品，壁垒在 GMP 级质量体系、申报支持文件和早期进入大量项目。24 亿欧元收购价对应约 270 人的公司，可反推买方为「已嵌入的在研项目数」付了溢价——但项目数未披露，这是推断。

**凭训练记忆、本轮未取得链接（待核实）：**
- `[KNOWN 凭训练记忆, MED]` 辉瑞/BioNTech 新冠疫苗用 CleanCap；Moderna 用酶法加帽。这解释了 CleanCap 收入对单一客户群的依赖。
- `[KNOWN 凭训练记忆, HIGH]` Danaher 2021 年以约 $96 亿收购质粒龙头 Aldevron，同年收购 Precision NanoSystems（NanoAssemblr 微流控混合设备），后者并入 Cytiva。
- `[KNOWN 凭训练记忆, MED]` 脂质纳米颗粒的可电离脂质多为药企/技术平台自有专利（Acuitas、Arbutus/Genevant、Moderna），代工合成方包括 Evonik、Merck KGaA、Croda（Avanti）、CordenPharma；大规模生产用的混合设备并不都是微流控（如冲击射流混合）。所以「Cytiva/PNI 混合器主导」在早期研发成立，在商业规模不成立。
- `[KNOWN 凭训练记忆, MED]` 病毒载体生产常用的 HEK293 宿主细胞和三质粒系统，也存在类似细胞株许可的结构。

### Gaps
- **未查到**：CleanCap 在 mRNA 在研项目中的渗透率；CleanCap 的竞争对手名单及专利诉讼情况（搜索只返回 TriLink 自己的新闻稿）。
- **未查到**：PEIpro 在病毒载体临床项目中的占比（任何独立来源）。
- **未查到**：质粒、可电离脂质、LNP 混合设备的份额数字。
- Maravai FY2025 10-K 原文抓取失败，客户集中度和竞争章节未读到。

---

## 7. 中国国产替代：按环节看走到哪了

### Takeaway
国产替代在**培养基**和**一次性耗材**上已有可量化的进展（多宁生物在中国一次性产品市场排第四、份额 14.3%；奥浦迈 2025 年培养基收入 3.00 亿元、增 23%），但规模仍比外资小一个量级以上；最难替代的是膜材、一次性电极和传感器。细胞株/表达系统、灌流截留、加帽试剂这几环本轮没有查到国产替代的可引用证据。

### Cited Findings
**培养基**
- `[KNOWN, HIGH]` 奥浦迈 2025 年：营收约 3.55 亿元（+19.4%），归母净利润约 4,170 万元（+98%）；培养基产品收入 **3.00 亿元（+23.03%）**；截至 2025 年末有 **327 个**已确定中试工艺的药品研发管线使用其培养基，比 2024 年末多 80 个。— [奥浦迈 2025 年报（东方财富 PDF）](https://pdf.dfcfw.com/pdf/H2_AN202604221821449851_1.pdf)；[券商研报](https://data.eastmoney.com/report/info/AP202604261821586435.html)
- `[KNOWN, MED]` 2026 年奥浦迈战略重心转向并购整合澎立生物（临床前 CRO），CRO 已取代 CDMO 成为第二大收入来源；有报道称其培养基收入仍在每年 2–3 亿元量级，「国产品牌突围仍不轻松」。— [雪球](https://xueqiu.com/9252950692/377408479)
- `[KNOWN, MED——二手转引沙利文]` 中国细胞培养基市场规模 2020 年 2.10 亿美元 → 2024 年 3.24 亿美元，占全球比重从 14.03% 升到 16.31%。— [观研天下](https://www.chinabaogao.com/market/202605/795585.html)
- `[COMPUTED, LOW]` 粗算奥浦迈在中国培养基市场的份额：3.00 亿元 ÷ 汇率约 7.2 ≈ 0.42 亿美元；对 2024 年 3.24 亿美元的市场约 **13%**。年份错配（2025 年收入对 2024 年市场），且奥浦迈收入含出口，只能当量级。汇率为假设值。
- `[KNOWN, MED]` 2022 年券商报告：奥浦迈在国产厂商中排第二，在中高端蛋白/抗体药物培养基领域为国产第一，仍次于赛默飞、丹纳赫、默克。— [东方财富研报 PDF](https://pdf.dfcfw.com/pdf/H3_AP202208271577735669_1.pdf)
- `[KNOWN, MED]` 行业研报称抗体和蛋白药物培养基「严重依赖进口」，细胞与基因治疗培养基「完全依赖进口」（年份较早，不代表当前）。— [前瞻产业研究院](https://www.qianzhan.com/analyst/detail/220/240305-51684273.html)

**一次性产品 / 反应器**
- `[KNOWN, MED——媒体转述招股书，原文未读]` 多宁生物（第三次向港交所递表，2026-01）：按 2024 年收入，在中国**所有**一次性产品供应商中排第 4，份额 **14.3%**；在本土供应商中排第 2。培养基方面，报道同时出现「排名第 3」和「排名第 6」两个口径（很可能是本土第 3、全部第 6，**报道未说清，待核实**）。数据来源为弗若斯特沙利文。— [每日经济新闻 2026-01-20](https://www.nbd.com.cn/articles/2026-01-20/4227440.html)；招股书原文：[港交所披露易](https://www1.hkexnews.hk/app/sehk/2026/108106/a129422/sehk26011800048_c.pdf)
- `[KNOWN, MED]` 多宁生物财务：收入 2023 年 8.14 亿元、2024 年 8.43 亿元、2025 年前三季度 6.58 亿元；净利润 2023 年 −3.15 亿元、2024 年 −2.75 亿元、2025 年前三季度 +1,426 万元（首次转正）；商誉 8.43 亿元；最大客户药明生物占收入 10.9%–14.9%，且药明生物间接持股 19.75%。2020 年以来收购了亮黑科技、金科过滤、乐枫生物、楚博生物、普瑞流体等一批公司。— [同上](https://www.nbd.com.cn/articles/2026-01-20/4227440.html)
- `[COMPUTED, LOW]` 由「多宁排第 4、份额 14.3%、本土第 2」可推：前三名里至少两家是外资，且本土第一名的份额高于 14.3%。本土第一是谁、外资合计占多少，报道未给。
- `[KNOWN, LOW——仅见搜索摘要，正文被安全检测页挡住]` 36 氪 2024 年文章：据多宁生物 2022 年招股书，当时国产生物反应器在国内市场占比不足 30%；文章标题称国产替代率「已超 50%」。**标题数字的出处和口径未能核实。**— [36 氪](https://www.36kr.com/p/2865619961351049)
- `[KNOWN, MED]` 乐纯生物：2021 年 12 月自研「LeKrius」生物工艺薄膜并实现稳定量产；公司称 2021 年实现 70% 零部件国产化（公司整体口径，不是膜材口径）。— [投资界 2024-07](https://news.pedaily.cn/202407/537126.shtml)
- `[KNOWN, MED]` 财联社：一次性反应袋的膜材、生产工艺、无菌保障、质量一致性要求更高；**一次性电极和传感器仍依赖进口**；全球主要供应商为 Cytiva、Sartorius、赛默飞等。— [财联社](https://www.cls.cn/detail/1368996)

### Inferences
- `[INFERRED, MED]` 按环节的替代深度排序（由深到浅）：缓冲液/储液袋等非关键一次性耗材 > 目录培养基与定制培养基代工 > 一次性反应器整机 > 自研膜材 > 一次性传感器/电极 > 表达系统与灌流截留（未见证据）。越靠近「接触细胞且写进工艺」的位置，替代越慢。
- `[INFERRED, MED]` 国产替代的客户结构偏向**新立项的国内管线和 CDMO**（多宁最大客户即药明生物，且是其股东）。这符合锁定逻辑：替代只发生在尚未锁定的新项目，已上市和后期项目不动。奥浦迈披露的「327 个已确定中试工艺的管线」就是在统计「已锁定数」，这是培养基公司最该看的领先指标。
- `[INFERRED, LOW]` 国产厂商的天花板问题：国内管线若要报美国/欧盟，药企会担心海外监管对国产原料数据包的接受度，从而在出海项目上倾向回到外资供应商。本轮未查到支持或反驳这一点的数据。
- `[INFERRED, MED]` 多宁靠并购拼出的全产品线（商誉 8.43 亿元，约等于一年收入）是在模仿 Sartorius / Danaher 的「一站式」打法，但其盈利刚转正、基数极小，尚不能说明模式跑通。

**凭训练记忆、本轮未取得链接（待核实）：**
- `[KNOWN 凭训练记忆, LOW]` 印象中奥浦迈 2022 年招股书引沙利文称 2020 年中国培养基市场三家外资合计约六成多——本轮搜索**未能核实**该数字，不要引用。
- `[KNOWN 凭训练记忆, MED]` 东富龙、楚天科技、森松国际在不锈钢反应器和整线工程上已是国内主流；东富龙也有一次性反应器和耗材产品线。本轮未查到任何份额数字。

### Gaps
- **未查到**：东富龙、乐纯、森松、楚天在一次性反应器或耗材上的份额；乐纯生物没有公开财报。
- **未查到**：中国一次性产品市场前三名的名称与份额、外资合计占比——都在多宁招股书行业章节里，原文 PDF 未读。
- **未查到**：国产表达系统/宿主细胞许可、国产灌流截留装置、国产加帽试剂的替代进度。
- **未查到**：国产一次性反应器的最大量产规格及在已获批商业化产品中的使用案例。
- 36 氪「超 50%」一说无法打开正文核实。

---

## 附：本笔记的可靠性自评

- 一手且读了原文的：FDA 2021 变更指南（PDF 第 1–20 页）、Repligen FY2020 10-K（前 10 万字符）、NGM 与 JATT 的 SEC 文件（搜索摘要级）、Sartorius 的 Polyplus 公告。
- 二手且只有单一来源的：所有份额数字。没有任何一个环节拿到了两个口径一致的独立份额估计，因此文中「区间」多数只是两个不同口径的并列，**不是**真正的交叉验证。
- 最可能出错的地方：① 把 2021 年 FDA 指南的原料规则套到单抗上（该指南明确不覆盖单抗，文中已标注）；② Repligen 的专利/竞争表述来自五年前的 10-K；③ 所有「凭训练记忆」条目。

`[RULES I BROKE]`：研究指引建议工具调用不超过 15 次，本轮约 30 次（题目覆盖七个环节，多数首轮搜索没有返回份额数字）。「凭训练记忆」的条目没有链接，按任务要求单列并标注，未混入「Cited Findings」。
