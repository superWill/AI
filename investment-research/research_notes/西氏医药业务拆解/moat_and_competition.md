# 西氏医药（WST）护城河与竞争：检验「写进注册文件的包材 = 锁定，客户不换、不砍价」

> 调研日期 2026-12-16。只求理解，不含买卖建议、目标价或判决。
> 标注：`[KNOWN]` 来源原文直接写明 · `[COMPUTED]` 我据来源数字计算 · `[INFERRED]` 推断 · `[GUESS]` 无依据。置信 HIGH ≥80% / MED 50–80% / LOW 20–50%。
> 「一手」= 监管原文、SEC 文件、公司发布稿；「二手」= 电话会转录站、媒体、搜索摘要。二手转录（Fool 等）为机器辅助，措辞与说话人归属可能有误。
> 「未查到」= 搜过没找到，不等于不存在。
> 读取方式说明：FDA 三份指南与 EU Annex 1 是把官方 PDF 取回后本地转文本逐段读的（HIGH）；West 10-K 经 SEC 页面读取，由摘要模型转述，引号内文字为其回传的原句（MED-HIGH，未逐字对照原页）。

---

## 1. 监管机制：胶塞/柱塞怎样进入 NDA/BLA，上市后换供应商要走什么程序

### Takeaway
锁定是真的，但不是「绝对不能换」：FDA 明文给了换胶塞的路径——换橡胶配方/材料默认是事先批准补充申请（PAS），供应商不同但性能与工艺差异很小时可降级，且 FDA 主动推荐用「可比性方案」把 PAS 降成 CBE-30 并一次覆盖多个产品。成本主要是数据（相容性、密封完整性、加速+长期稳定性），不是申报费。

### Cited Findings

**进入申请文件的方式**
- 包材信息可直接写进申请，也可由包材厂放进 Type III DMF，再由包材厂出具授权信（LOA）让申请人引用；FDA 通常只在审评某个申请时才审 DMF。`[KNOWN, HIGH]`（一手）— [FDA《Container Closure Systems for Packaging Human Drugs and Biologics》1999-05，第 V 节](https://www.fda.gov/media/70788/download)
- 包材厂**不是必须**持有 Type III DMF（"a manufacturer of a packaging component is not required to maintain a Type III DMF"）。`[KNOWN, HIGH]` — [同上](https://www.fda.gov/media/70788/download)
- 适用性要证明四件事：保护、相容性、安全性（提取物/毒理评价）、性能；注射剂的弹性体件要做 USP 弹性体密封件测试，提取研究尽量用药品本身做溶剂。`[KNOWN, HIGH]` — [同上，第 III 节及注射剂表](https://www.fda.gov/media/70788/download)
- 包材厂改配方，必须通知买方并更新 DMF；买方再按 21 CFR 314.70 / 601.12 向自己的申请报变更。指南原话："Changes which seem innocuous may have unintended consequences"。`[KNOWN, HIGH]` — [同上](https://www.fda.gov/media/70788/download)
- DMF 有变更时，DMF 持有人必须通知每一个引用它的申请持有人（21 CFR 314.420(c)）。`[KNOWN, HIGH]` — [同上](https://www.fda.gov/media/70788/download)

**上市后变更的报告类别（NDA/ANDA）**
- 重大变更（PAS）举例：液体剂型一级包材的聚合物材料（塑料、橡胶）换成「从未在 CDER 批准的同剂型同给药途径产品里用过」的组成；无菌药任何可能影响无菌保证的变更，包括安瓿改西林瓶+胶塞、改成预灌封注射器、**增加或去掉硅化处理（胶塞或针筒）**、改容器尺寸形状。`[KNOWN, HIGH]` — [FDA《Changes to an Approved NDA or ANDA》2004-04，IX.B](https://www.fda.gov/media/71846/download)
- 中等变更（CBE-30）：指南没有另列、且不影响药品质量的包材变更。`[KNOWN, HIGH]` — [同上，IX.C.1.a](https://www.fda.gov/media/71846/download)
- 反推：橡胶组成若**已经**在 CDER 批准的同剂型同途径产品里用过，就不落在 IX.B.1 的 PAS 例子里。`[INFERRED, MED]`（据上条原文的限定语）— [同上](https://www.fda.gov/media/71846/download)

**FDA 2024 年专门针对西林瓶与胶塞的终稿指南**
- 「更换胶塞橡胶/弹性体材料」：推荐类别 **PAS**；需交新胶塞描述、组成、生产与控制、密封件适用性、密封完整性测试（CCIT）数据、验证批放行与稳定性数据（加速+长期，含药液接触胶塞的瓶位朝向）、无菌保证数据。`[KNOWN, HIGH]` — [FDA《Container Closure System and Component Changes: Glass Vials and Stoppers》2024-07，表 A](https://www.fda.gov/media/167925/download)
- 脚注 6 原文大意：提出**备选胶塞供应商**时，若新旧供应商的胶塞性能或生产工艺有差异，因质量风险升高应走 PAS；**若差异很小，可考虑更低的报告类别**。`[KNOWN, HIGH]` — [同上](https://www.fda.gov/media/167925/download)
- 「胶塞尺寸变更」「供货形态变更（未处理 / 待灭菌 RTS / 即用 RTU）」「胶塞清洗工艺」「胶塞灭菌工艺」：CBE-30。`[KNOWN, HIGH]` — [同上，表 A、E](https://www.fda.gov/media/167925/download)
- 「胶塞硅化（换新涂层）」：NDA/ANDA 为 PAS；BLA 表列为 CBE-30。`[KNOWN, MED]`（表格转文本后列对齐有风险）— [同上，表 E、F](https://www.fda.gov/media/167925/download)
- 「胶塞生产或加工场地变更（供应商不变）」：年报（AR）。`[KNOWN, HIGH]` — [同上，表 C](https://www.fda.gov/media/167925/download)
- 对比：换玻璃供应商而玻璃类型、涂层、尺寸不变，可只写进年报。`[KNOWN, HIGH]` — [同上，脚注 2](https://www.fda.gov/media/167925/download)
- FDA 明确推荐可比性方案（comparability protocol）：方案获批后，原本要 PAS 的变更可按 CBE-30 实施；可一次性用，也可在产品生命周期内重复用，还可覆盖多个申请。原文称它「很适合西林瓶和胶塞的变更，因为一个组件的变更可以用到共用该容器/密封件的多个产品上」。`[KNOWN, HIGH]` — [同上，第 6 页](https://www.fda.gov/media/167925/download)
- 这份指南的前身是 2021-03 的新冠版；FDA 把它转为常态终稿，理由是其中多数建议在公共卫生紧急状态之外也适用。`[KNOWN, HIGH]` — [同上，脚注 2](https://www.fda.gov/media/167925/download)
- 行业侧（PDA）仍在要求进一步放宽，主张某些新密封配置可用 CBE-30；FDA 幻灯片把包材变更列为 CBE 被改判 PAS 的常见原因之一。`[KNOWN, MED]`（二手，搜索摘要）— [PDA Letter](https://pda.org/pda-letter-portal/home/full-article/four-scenarios-of-regulatory-relief-from-pas-and-cbe-30-for-ccs-and-component-changes)

**公司自己怎么表述这层锁定**
- West FY2025 10-K 风险因素：合规要求「makes it difficult to change components and devices produced by one supplier with those from another supplier」；并写明若规则放松，「it is likely that the competitive pressure would increase and adversely affect our sales and profitability」。`[KNOWN, MED-HIGH]`（一手，经摘要转述）— [West FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm)
- CEO（Q4'25 电话会）：指定了 West 产品并引用其 DMF 的客户「highly unlikely」更换伙伴。`[KNOWN, MED]`（二手转录）— [Fool Q4'25 转录](https://www.fool.com/earnings/call-transcripts/2026/02/12/west-pharma-wst-q4-2025-earnings-call-transcript/)

### Inferences
- 锁定的强度分三档 `[INFERRED, MED]`：
  1. 换成**不同配方**的另一家胶塞 = PAS + 整套相容性/CCIT/稳定性，最重；
  2. 换成性能与工艺差异很小的备选供应商 = 可争取低于 PAS；
  3. 同一供应商换工厂 = 年报。
  West 的专有配方与覆膜（含从 Daikyo 独家许可的产品，见 10-K）使竞争对手更难落入第 2 档——这是「配方差异」而非「法规本身」在起作用。
- 可比性方案一旦预先获批，药厂可把「加第二供应商」做成 CBE-30 并跨多个产品复用。监管方向自 2021 年起是**降低**换胶塞的门槛，不是抬高；West 10-K 自己把「规则放松」列为风险。`[INFERRED, MED]`
- 监管锁的是「批准时写进去的那一个或几个组件」。如果原始申请里就写了两家，锁定从第一天起就不排他。`[INFERRED, MED]`（指南未禁止申请中列多个供应商；未查到有多少申请这么做）

### Gaps
- **时间与费用的权威数字未查到。** 凭记忆：PDUFA 对生产类 PAS 的审评目标约 4 个月、GDUFA 标准 PAS 约 6 个月（需检查则更长）`[KNOWN 凭训练记忆, MED，本次未取回原文]`；真正耗时的是稳定性数据（指南要求加速+长期）。市场研究摘要称合格周期 12–24 个月（[IndexBox](https://www.indexbox.io/store/european-union-elastomer-closures-market-analysis-forecast-size-trends-and-insights/)，二手、无一手佐证，LOW）。单次变更的美元成本：未查到任何可靠来源。
- **EMA 侧未取回原文。** 凭记忆，欧盟按变更分类指南处理，无菌制剂直接接触包材的定性定量组成变更一般为 Type II 或 IB `[KNOWN 凭训练记忆, LOW-MED，未核]`。
- BLA 的对应表（表 B、D、F）只抽读了胶塞行，未逐行核对。
- 预灌封注射器的柱塞（plunger）不在 2024 指南范围内（该指南只管西林瓶和胶塞）；柱塞变更是否更严，未查到专门指南。2004 指南把「增删硅化处理（胶塞或针筒）」列为 PAS，可作旁证。

---

## 2. 市场份额与新药参与率

### Takeaway
公司披露过的新获批注射剂参与率只有 2014–2016 三年的数字（74% → 75% → 90%），之后改成不带分母的「生物药及生物类似药 >90%」。口径变了，**无法判断份额在升还是降**；弹性体整体市占率没有任何一手数字。

### Cited Findings
- 新获批注射新药中「已知 West 参与」：2014 年 27 个里 20 个（74%）；2015 年 32 个里 24 个（75%）；2016 年 20 个里 18 个（90%）。分母 = 生物药 + 小分子 NME 注射剂；来源注明为 FDA 网站 + West 内部估计。`[KNOWN, HIGH]`（一手）— [West 2017-01 JPM 演示稿（8-K）](https://www.sec.gov/Archives/edgar/data/0000105770/000010577017000006/wstpresentation201701.htm)
- 同一份演示稿：前 35 大注射生物药都用 West 和 Daikyo 组件；年产约 400 亿件组件；供应前 75 大注射药企；最大客户约占销售 7%。`[KNOWN, HIGH]` — [同上](https://www.sec.gov/Archives/edgar/data/0000105770/000010577017000006/wstpresentation201701.htm)
- Q4'25 电话会（2026-02-12）：生物药（含生物类似药）「participation rate of greater than 90%」，称其为未来 HVP 收入的领先指标；被问到生物药中标率时答「consistent with what we have always seen」，没给数字。`[KNOWN, MED]`（二手转录）— [Fool](https://www.fool.com/earnings/call-transcripts/2026/02/12/west-pharma-wst-q4-2025-earnings-call-transcript/)
- Q4'24 演示稿：「High participation rate on newly approved molecules, particularly in Biologics」，无数字。`[KNOWN, HIGH]` — [West Q4'24 演示稿（8-K）](https://www.sec.gov/Archives/edgar/data/105770/000010577025000007/westq4fy24final4.htm)
- Q3'26 演示稿：「Continued strong participation rate in new drug launches」，无数字。`[KNOWN, HIGH]` — [West Q3'26 演示稿（8-K）](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)
- FY2025 10-K 正文把自己称作「a leading global manufacturer」，不给市占率；Proprietary 点名竞争对手 Datwyler 和 Aptar；合同制造点名 SMC、Phillips Medisize。`[KNOWN, MED-HIGH]` — [West FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm)
- Datwyler 自称是仅次于 West 的第二大生产商。`[KNOWN, MED]`（二手，2021 年报道）— [Philadelphia Inquirer](https://www.inquirer.com/business/health/west-pharmaeutical-covid-19-vaccines-rubber-stoppers-merck-20210417.html)
- 第三方份额数字互相矛盾，全是二手估计：弹性体胶塞全球 18.5%（[Dataintelo](https://dataintelo.com/report/global-elastomer-stoppers-market)）；生物药与疫苗高端弹性体密封件 35–40%（[博客](https://portersfiveforce.com/blogs/competitors/westpharma)）；「注射剂一级包材与给药组件 70%」（[Substack](https://highwaterinvesting.substack.com/p/west-pharmaceutical-services-wst)）。均无法对到一手来源。`[KNOWN 来源如此写, LOW]`
- 业务结构（Q3'26）：生物药 $3.793 亿，占 43%，有机 +23.2%；Pharma $2.213 亿，占 25%，有机 +21.4%；仿制药 $1.282 亿，占 15%，有机 −4.5%。`[KNOWN, HIGH]` — [West Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)
- 客户集中度：2025 年前十大客户占合并销售 47.6%；其中一家占 15.8%（$4.859 亿）。`[KNOWN, MED-HIGH]` — [West FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm)

### Inferences
- 2014–16 的分母是「全部注射新药」，2025 的说法只讲「生物药与生物类似药」。公司不再披露全口径数字，可能是全口径没那么好看，也可能只是换了表述——两者无法区分。`[INFERRED, LOW]`
- 最大客户占比从约 7%（2016 年前后）升到 15.8%（2025），与 GLP-1 放量时间吻合；客户身份 10-K 摘要未给。集中度翻倍意味着单一买方的议价地位在变强。`[COMPUTED 占比变化, HIGH；因果 INFERRED, MED]`
- 仿制药板块有机 −4.5%，而生物药与 Pharma 双双 +20% 以上：低端在丢或在主动放，高端在涨。无法区分是丢给低价对手还是自己升级搬走（Annex 1 升级会把销量从「标准件」挪到 HVP）。`[INFERRED, LOW-MED]`

### Gaps
- 2017–2025 各年的全口径参与率：**未查到**（查了 FY2017、FY2019、FY2021、FY2023、FY2025 10-K 的可读部分和 2024–2026 的季度演示稿，均无数字；未查 2018–2023 各年的 JPM / 投资者日演示稿，那里可能有）。
- 弹性体组件全球市占率的任何一手或审计数字：未查到。
- 「参与」的定义未披露：一个产品上只要用了 West 任一组件就算，还是指主密封件？是否排他？未查到。

---

## 3. 竞争对手：最新收入与增速

### Takeaway
直接对手（做弹性体）只有 Datwyler 和 Aptar；两家的医药/注射业务 2025–2026 都在两位数或接近两位数增长，且都在 GLP-1 上拿到了量。Stevanato、SCHOTT Pharma、Gerresheimer、BD 主要做玻璃/聚合物容器与注射器，更多是配套方，重叠在给药装置。

### Cited Findings

| 公司 | 可比业务 | 最新数字 | 来源与等级 |
|---|---|---|---|
| West | Proprietary Products | Q3'26 $7.288 亿，有机 +16.6%；其中 HVP 组件 $4.667 亿（+20.3% 有机）、HVP 装置 $0.991 亿（+26.4% 有机）、标准件 $1.630 亿（+3.1% 有机） | 一手，HIGH — [Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm) |
| Datwyler | Healthcare 事业部 | 2025 年 CHF 4.627 亿（上年 4.460 亿），汇率调整后 +8.1%；H1'26 CHF 2.428 亿（上年同期 2.368 亿），EBIT 率 20.9%（上年同期 16.9%） | 2025：搜索摘要引公司稿，MED — [Datwyler 2025 年报稿](https://datwyler.com/media/news/annual-results-2025/)；H1'26：一手，HIGH — [Datwyler H1'26](https://datwyler.com/media/news/half-year-results-2026/) |
| Aptar | Pharma 分部下的注射剂部门 | 注射剂销售 Q4'25 +24%，Q1'26 +20%，Q2'26 +9%；Q3'26 未给注射剂单独增速 | Q1'26：公司稿摘要，MED-HIGH — [Aptar Q1'26](https://investors.aptar.com/news/news-details/2026/Aptar-Reports-First-Quarter-2026-Results/default.aspx)；Q4'25：[Yahoo 转述](https://finance.yahoo.com/news/aptargroup-q4-earnings-call-highlights-223340259.html)，二手；Q2'26：二手，MED-LOW，未说明是报告还是核心口径；Q3'26：[Aptar Q3'26 稿](https://www.morningstar.com/news/business-wire/20261029508419/aptar-reports-third-quarter-2026-results) |
| Stevanato | 全公司（玻璃注射器/西林瓶/卡式瓶 + 工程设备） | Q3'26 收入 €3.261 亿，+8%；高价值方案 €1.494 亿，+1%，占 46%；非 GLP-1 生物药 +30% 以上；工程分部 −12%；2026 指引 €12.60–12.80 亿；称 GLP-1 量低于此前预期，2027 增速将暂时放缓 | 搜索摘要引 6-K，MED-HIGH — [Stevanato 6-K](https://www.sec.gov/Archives/edgar/data/0001849853/000119312526445320/stvn-ex99_1.htm)；[Manufacturing Chemist](https://manufacturingchemist.com/stevanato-group-q3-revenue-rises-glp-2027)（二手） |
| SCHOTT Pharma | 全公司 | FY2026（截至 9/30）收入 €10.544 亿，固定汇率 +6.2%；高价值方案占 58%（上年 57%，FY2022 为 39%）；药物容纳方案 €5.906 亿（+8.2%），给药系统 €4.652 亿（+3.8%）；FY2027 指引 +2–5%；2026 基数含一笔玻璃注射器客户和解的一次性收益 €1,500 万 | 二手转述公司稿，MED — [Yahoo](https://finance.yahoo.com/healthcare/articles/schott-pharma-revenue-tops-1bn-072058020.html)、[Investing.com 转录](https://ca.investing.com/news/stock-market-news/earnings-call-transcript-schott-pharma-tops-eur-1-billion-in-2026-revenue-93CH-5006383) |
| Gerresheimer | 全公司 | Q3'26（初步）收入约 €6.05 亿，约 +8%；调整后 EBITDA 率 17.1%（上年同期 19.0%）；9 个月利润率 15.9%（上年 19.4%）；全年指引收入 €23–23.5 亿、自由现金流 −€0.5 至 −1.0 亿 | 二手，MED；各来源 9 个月 EBITDA 数字不一致（€2.72 亿 vs €2.11 亿），未核 — [Deutsche Börse 转公司稿](https://live.deutsche-boerse.com/news/EQS-News-Gerresheimer-Reports-Revenue-Growth-and-Stable-Adjusted-EBITDA-in-the-Third-Quarter-of-2026-35b802dc-2884-4f59-86d7-2ebffe7c7e6c)、[Manufacturing Chemist](https://manufacturingchemist.com/gerresheimer-reports-stable-q3-earnings-despite-weaker-nine) |
| BD | BioPharma Systems（预灌封注射器、笔、自注射装置） | FY26 Q3（截至 6/30）$6.70 亿，报告 +6.6%，固定汇率 +5.2%；Q1 称生物药两位数增长（GLP-1 带动）、疫苗需求拖累；投 $1.1 亿在内布拉斯加建 Neopak 玻璃预灌封产线 | 搜索摘要引公司稿，MED — [BD FY26 Q3](https://investors.bd.com/news-events/press-releases/detail/967)、[BD FY26 Q1](https://investors.bd.com/news-events/press-releases/detail/936/bd-reports-first-quarter-fiscal-2026-financial-results) |
| 华兰股份（301093） | 药用胶塞 | 2025 年营收 ¥6.19 亿，+5.63%；覆膜胶塞约 ¥2.95 亿，+4.29%；常规胶塞约 ¥2.91 亿，+1.34%；自称国内药用胶塞市占率超 10%；笔式注射器用溴化丁基活塞 2025-03 通过 CDE 技术评审；2026 Q1 收入利润下滑 | 二手，MED — [证券时报](https://www.stcn.com/article/detail/3795817.html) |

**各家在哪里拿量**
- Datwyler：H1'26 称已从美国 Middletown 的 FirstLine 工厂开始给「一款领先的 GLP-1 减重药」供组件；NeoFlex 喷涂柱塞需求上升，补齐 5/10/20 ml 大容量规格；利润率改善来自高价值产品占比、产能利用率和「successful pricing initiatives」。`[KNOWN, HIGH]`（一手）— [Datwyler H1'26](https://datwyler.com/media/news/half-year-results-2026/)
- Datwyler Healthcare H1'26 有机增速约 9.5%（公司稿只给集团有机 4.6%，事业部有机数来自聚合站）。`[KNOWN 二手, LOW-MED]` — [Quartr](https://quartr.com/events/d-twyler-holding-ag-dae-h1-2026_F9TUtgGI)
- Aptar：注射剂增长「主要由 GLP-1 弹性体组件和服务带动」（Q4'25），Q1'26 加上生物药和抗血栓药；2025 年报称在「GLP-1、Annex-1、生物药」这些投了资的领域看到强劲增长；2026 年推出面向复杂注射疗法的新弹性体质量标准。`[KNOWN, MED]`（二手转述，产品名各来源写法不一：Premia / Premium Precision）— [Yahoo](https://finance.yahoo.com/news/aptargroup-q4-earnings-call-highlights-223340259.html)、[Aptar Q1'26](https://investors.aptar.com/news/news-details/2026/Aptar-Reports-First-Quarter-2026-Results/default.aspx)
- West 自己的 GLP-1 占比：Q3'26 GLP-1 弹性体占公司收入 12%，West Vantage 里的 GLP-1 占 9%，合计 21%。`[KNOWN, HIGH]` — [West Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)

### Inferences
- 规模差：West Proprietary 单季 $7.29 亿；Datwyler Healthcare 半年 CHF 2.43 亿，折单季约 CHF 1.2 亿——大约是 West 的五分之一到六分之一（未做精确汇率换算）。`[COMPUTED, MED]`
- GLP-1 这个最大的新品类里，West、Datwyler、Aptar 三家都在供弹性体组件。至少在品类层面，买方没有把量只给一家。是否同一分子、同一规格上并列，来源未说明。`[INFERRED, MED]`
- 增速对比不构成份额判断：West HVP 组件 Q3'26 有机 +20.3%，Aptar 注射剂 Q1'26 +20%，Datwyler Healthcare 约 +9.5%（二手）。基数差数倍，且 West 的数里含 Annex 1 升级带来的单价抬升。`[INFERRED, LOW]`
- Stevanato、SCHOTT、Gerresheimer、BD 的容器要配胶塞/柱塞才能用，与 West 多为配套关系；SCHOTT Pharma 的网上商城同时挂 West NovaPure 和 Datwyler OmniFlex 胶塞（[SCHOTT 商城](https://www.us.schott-pharma.com/shop/en_US/accessories/c/accessories)）。直接竞争在给药装置（自注射、穿戴式）。`[INFERRED, MED]`

### Gaps
- **Datwyler 2025 年数字有疑点**：搜索摘要称 Healthcare 下半年 EBIT 率 9.1%、上年调整后 7.6%，与 H1'26 的 20.9% / H1'25 的 16.9% 对不上，疑为摘要错误（或是集团口径、或应为 19.1%）。未核原文，勿引用该利润率。
- Aptar 注射剂部门的收入绝对额：未查到（只查到增速）。
- BD BioPharma Systems FY26 全年与 Q4 数字：未查到（搜到了全年稿的存在，未取到分部数）。
- Gerresheimer Q3'26 有机增速：未查到。搜索结果提到「调整后」上年基数、出售业务与全面再融资，背景细节未查。
- 中国供应商：只查到华兰股份一家；山东药玻等其他胶塞厂、国产覆膜胶塞对进口的替代率、是否进入欧美申报：未查到。
- 华兰股份 2026 半年报：未查到。

---

## 4. 双源、换供应商的案例；West 的质量与供应事件

### Takeaway
没有查到任何公开记录的「已上市药品换掉 West 弹性体组件」的具体案例，也没有查到针对 West 的 FDA 警告信。查到的反例都在锁定范围之外或在品类层面：两个连续血糖监测客户离开合同制造、GLP-1 品类三家并供、SmartDose 被重新议价后卖掉。

### Cited Findings

**换供应商 / 双源**
- 具名药企在已上市产品上为胶塞或柱塞合格第二供应商、或替换 West 的公开案例：**未查到**（用 Novo Nordisk / Lilly / Pfizer / Datwyler / second source / dual sourcing 等词搜了两轮）。`[搜过未见]`
- GLP-1 品类：Datwyler 从美国工厂开始给一款领先的 GLP-1 减重药供组件（H1'26）；Aptar 的注射剂增长由 GLP-1 弹性体带动；West 自称 GLP-1 弹性体占收入 12%。`[KNOWN, HIGH/MED]` — [Datwyler H1'26](https://datwyler.com/media/news/half-year-results-2026/)、[Aptar Q1'26](https://investors.aptar.com/news/news-details/2026/Aptar-Reports-First-Quarter-2026-Results/default.aspx)、[West Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)
- West CFO（Q3'26 电话会）说公司内部的技术转移是为了给客户提供「multiple sources of product」——即 West 自己用多工厂冗余来回应客户的供应安全诉求。`[KNOWN, MED]`（二手转录）— [Fool Q3'26](https://www.fool.com/earnings/call-transcripts/2026/10/29/west-wst-q3-2026-earnings-call-transcript/)
- 新 CEO（同场）：West「firmly on the very short list of preferred partners」，客户「would move market share towards their preferred partners」。`[KNOWN, MED]`（二手转录）— [同上](https://www.fool.com/earnings/call-transcripts/2026/10/29/west-wst-q3-2026-earnings-call-transcript/)
- 市场研究摘要称 CDMO 与灌装厂「越来越多地对密封件做双源」，也称合格第二供应商的成本与时间「prohibitive」。`[KNOWN 来源如此写, LOW]`（二手，无一手佐证）— [IndexBox](https://www.indexbox.io/store/european-union-elastomer-closures-market-analysis-forecast-size-trends-and-insights/)

**合同制造里客户确实走了**
- 2025-02：West 称两家连续血糖监测客户「developed next generation devices」，West「Decision to NOT participate going forward due to financial metrics」。`[KNOWN, HIGH]`（一手）— [West Q4'24 演示稿](https://www.sec.gov/Archives/edgar/data/105770/000010577025000007/westq4fy24final4.htm)
- 当日股价跌约 33–38%（各来源口径不同），2025 年调整后 EPS 指引 $6.00–6.20，低于一致预期 $7.44。`[KNOWN, MED]`（二手）— [Nasdaq/Trefis](https://www.nasdaq.com/articles/why-did-west-pharmaceutical-services-stock-drop-almost-40)
- 该合同自 2026-07 起退出；Q3'26 West Vantage 收入 $1.457 亿，有机 −6.6%，毛利率 16.5%。`[KNOWN, HIGH]` — [West Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)

**装置被重新议价**
- Q4'24 演示稿：SmartDose 穿戴式给药系统 2025 年将稀释利润率，原因是「changes in pricing and incentives」；2025 年 EPS 桥里「delivery device incentive」约 −$0.77。`[KNOWN, HIGH]` — [West Q4'24 演示稿](https://www.sec.gov/Archives/edgar/data/105770/000010577025000007/westq4fy24final4.htm)
- 2026 年 West 把 SmartDose 3.5mL 卖给 AbbVie；2026 年该产品收入 $1.00 亿（Q1–Q3 分别 $46M / $42M / $12M），2027 年对报告增速约 −290 个基点。`[KNOWN, MED]`（二手转录）— [Fool Q3'26](https://www.fool.com/earnings/call-transcripts/2026/10/29/west-wst-q3-2026-earnings-call-transcript/)

**质量、召回、供应事件（2018–2026）**
- Vial2Bag 自愿召回：FY2019 10-K 写明召回部分抵消了 2018 年 Proprietary 的销售增长，2019 年 SG&A 含召回的增量成本；金额与原因在所读段落未给。Vial2Bag 是配药转移装置，不是胶塞。`[KNOWN, MED-HIGH]` — [West FY2019 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577020000015/wst-20191231.htm)
- 针对 West 的 FDA 警告信：**未查到**（只做了一轮搜索，没有直接检索 FDA 警告信数据库；查到的唯一检查记录是 2001 年 Jersey Shore 工厂的 483）。`[搜过未见, 覆盖有限]` — [Redica 站点档案](https://documentstore.redica.com/sites/siteprofile/100320101/west-pharmaceutical-services-inc-jersey-shore-united-states-of-america)
- 2025-11 FDA 给 Catalent Indiana 的警告信提到对「胶塞供应商质量调查」的后续；胶塞供应商未具名，**不能**据此归到 West。`[KNOWN, HIGH；与 West 的关联 UNKNOWN]` — [FDA 警告信](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/catalent-indiana-llc-718189-11202025)
- 2025 年底：亚利桑那工厂因自来水主管爆裂临时停产，已恢复。`[KNOWN, MED]`（二手转录）— [Fool Q4'25](https://www.fool.com/earnings/call-transcripts/2026/02/12/west-pharma-wst-q4-2025-earnings-call-transcript/)
- Q4'25 电话会：CEO 称「demand continues to outpace our supply」，欧洲产能受限正在解决。`[KNOWN, MED]` — [同上](https://www.fool.com/earnings/call-transcripts/2026/02/12/west-pharma-wst-q4-2025-earnings-call-transcript/)
- 2026-05 网络攻击：5/4 发现入侵，5/7 认定为重大事件，数据被窃、部分系统被加密，全球系统主动下线；5/20 的 8-K/A 称所有工厂的生产、收货、发运已恢复，预计对 Q2 及全年指引无重大影响。Q3 电话会称被延后的收入已全部补回。`[KNOWN, HIGH]`（一手 8-K，经搜索摘要）— [West 8-K 2026-05-07](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000068/wst-20260507.htm)；[BleepingComputer](https://www.bleepingcomputer.com/news/security/west-pharmaceutical-says-hackers-stole-data-encrypted-systems/amp/)（二手）
- 证券集体诉讼：2025-05-05 在宾州东区联邦法院提起，集体期间 2023-02-16 至 2025-02-12；原告称公司把 HVP 的持续去库存说成暂时的新冠去库存、SmartDose 严重稀释利润率、利润率压力导致退出 CGM 合同；修订诉状 2025-10-15，被告 2025-12-18 申请驳回。指控未经证实。`[KNOWN, HIGH]` — [West FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm)、[D&O Diary](https://www.dandodiary.com/2025/05/articles/securities-litigation/pharma-supply-company-hit-with-covid-related-securities-suit/)（二手）

### Inferences
- 「没查到换掉 West 的案例」与两种情况都相容：确实极少发生；或发生了但不公开（药企不公告包材供应商，补充申请不公开）。公开信息无法区分。`[INFERRED, HIGH]`
- 2021 年 FDA 出新冠版胶塞变更指南这件事本身说明：当时有足够多的药企需要换或加胶塞/西林瓶来源，监管才专门发文；2024 年转成常态。哪些公司、换的是谁，未查到。`[INFERRED, MED]`
- 「供不应求」加上 2026 年 5 月全球系统停摆约两周，是药企推进第二来源最直接的动机；对应的行动要一到两年后才可能在份额上看得到。`[INFERRED, LOW-MED]`
- 买方的谈判手段不限于换供应商：West 在 2024 年确认过与采购量挂钩的客户激励（见第 5 节）。有激励条款说明大客户的合同是谈出来的。`[INFERRED, MED]`

### Gaps
- 具名的双源或替换案例：未查到。
- FDA 警告信数据库与 483 记录的直接检索：未做；2019–2026 逐年的 10-K 质量披露只读了 FY2019 和 FY2025。
- 2021–2022 年新冠期间 West 交期拉长的幅度、是否有客户因此断供：未查到一手数字（FY2017 10-K 提到 2016 年客户因高价值产品交期长而囤货，见第 5 节）。
- Vial2Bag 召回的金额与原因：所读段落未给。

---

## 5. 定价权证据：逐年价格贡献与销量

### Takeaway
能查到的价格贡献在 2016–2018 年约 1 个点，2024–2026 年按季度看在 2–5 个点；2019–2023 年年报只定性写「sales price increases」，没有数字。2024 年出现过「价格 +4.6 点、有机增长 −0.5%」的季度，但同期在去库存，不能当作涨价赶走销量的证据。

### Cited Findings

| 年份 | 价格贡献（Proprietary 或合并） | 同期销量 / 有机增长 | 来源与等级 |
|---|---|---|---|
| 2016 | Proprietary 剔汇率 +9.9%，其中「产品结构改善与销量」9.1 点，价格为「其余部分」→ 约 0.8 点 | 销量与结构 +9.1 点 | 一手；价格数为减法所得 `[COMPUTED, MED-HIGH]` — [FY2017 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577018000006/wst10k12312017.htm) |
| 2017 | Proprietary：价格 1.0 点；合同制造：价格 1.2 点 | Proprietary 销量 2.2 点；10-K 称客户在消化 2016 年因交期长而多买的库存 | 一手 `[KNOWN, HIGH]` — [同上](https://www.sec.gov/Archives/edgar/data/105770/000010577018000006/wst10k12312017.htm) |
| 2018 | 合同制造：价格 1.2 点；Proprietary 只定性 | 合并剔汇率 +5.6% | 一手 `[KNOWN, MED-HIGH]` — [FY2019 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577020000015/wst-20191231.htm) |
| 2019 | 未量化 | 合并剔汇率与收购 +10.0% | 同上 |
| 2020 | 未量化 | 合并 +16.3%（剔汇率与收购） | 一手 — [FY2021 10-K](https://www.sec.gov/Archives/edgar/data/105770/000162828022003342/wst-20211231.htm) |
| 2021 | 未量化（只在毛利段提到「sales price increases」） | 合并剔汇率 +29.4%；新冠相关约 $4.59 亿（2020 年约 $0.99 亿） | 同上 |
| 2022 | 未量化 | 合并报告 +2.0% | 一手 — [FY2023 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577024000015/wst-20231231.htm) |
| 2023 | 未量化（两个分部都提到涨价） | 合并有机 +1.6%；Proprietary 有机 −0.8%，新冠相关销售减少约 $3.20 亿 | 同上 `[KNOWN, MED-HIGH]` |
| 2024 | Q3：$3,420 万，4.6 点；Q4：$3,930 万，5.4 点（**其中含 $2,500 万与采购量达标挂钩的客户激励**）；全年未查到 | Q3 有机 −0.5%；Q4 有机 +3.3%；全年报告 −1.9%，有机约 −1.5% | 价格：二手转录 `[KNOWN, MED]` — [Investing.com Q3'24](https://www.investing.com/news/stock-market-news/earnings-call-west-pharmaceutical-services-outlines-q3-2024-results-93CH-3683198)、[Investing.com Q4'24](https://www.investing.com/news/transcripts/earnings-call-transcript-west-pharmaceutical-q4-2024-beats-eps-forecast-stock-drops-93CH-3868318)；全年有机为据一手数字计算 `[COMPUTED, MED-HIGH]` — [Q4'24 演示稿](https://www.sec.gov/Archives/edgar/data/105770/000010577025000007/westq4fy24final4.htm) |
| 2025 | Q1：$2,330 万，3.4 点；Q2：$1,460 万，2.1 点；Q3、Q4、全年未查到 | 全年有机 +4.3%；Proprietary 剔汇率 +4.8%；2024 年约 $4,700 万客户激励 2025 年不再重复 | 价格：二手转录 `[KNOWN, MED]` — [Investing.com Q1'25](https://www.investing.com/news/transcripts/earnings-call-transcript-west-pharmaceutical-q1-2025-earnings-beat-forecasts-93CH-4002419)、[StockAnalysis Q2'25](https://stockanalysis.com/stocks/wst/transcripts/338971-q2-2025/)；全年：一手 — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm) |
| 2026 | Q2：约 4 点（二手）；Q3：价格 $3,360 万，销量与结构 $5,830 万 | Q3 有机 +11.9%；前 9 月有机 +13.2% | Q3：一手 `[KNOWN, HIGH]` — [Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)；Q2：[Investing.com](https://m.investing.com/news/transcripts/earnings-call-transcript-west-pharmaceutical-beats-q2-2026-estimates-lifts-outlook-93CH-4809047?ampMode=1)（二手） |

- Q3'26 价格 $3,360 万 ÷ Q3'25 销售 $8.046 亿 = 4.2 个点；销量与结构 7.2 个点。`[COMPUTED, HIGH]` — [Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)
- 管理层长期假设：价格每年 2–3%；新 CEO 称 2026 年「a little ahead of it. Part of that has to do with the environment」；CFO 称靠工厂表现和成本转嫁抵消了通胀。`[KNOWN, MED]`（二手转录）— [Fool Q3'26](https://www.fool.com/earnings/call-transcripts/2026/10/29/west-wst-q3-2026-earnings-call-transcript/)
- CFO（Q4'25）：「the pricing today for the future will either be equal to what it is today or higher」。`[KNOWN, MED]`（二手转录）— [Fool Q4'25](https://www.fool.com/earnings/call-transcripts/2026/02/12/west-pharma-wst-q4-2025-earnings-call-transcript/)
- 同一份 10-K 的另一面：正文写「many of our customers look to reduce costs by sourcing from low-cost locations」，风险因素提到持续的价格压力与客户激进的成本控制；FY2021 10-K 风险因素写「we may not be able to increase the prices of our products due to competitive pressure」。`[KNOWN, MED-HIGH]` — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm)、[FY2021 10-K](https://www.sec.gov/Archives/edgar/data/105770/000162828022003342/wst-20211231.htm)
- 利润率（定价权的间接读数）：Proprietary 毛利率 2025 年 40.5%（+1.9 点），Q3'26 为 44.4%（+360 基点）；10-K 把 2025 年的提升归因于高价值组件需求、工厂吸收率和涨价。`[KNOWN, HIGH]` — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm)、[Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)
- 对手也在涨价：Datwyler Healthcare H1'26 利润改善的原因之一是「successful pricing initiatives」。`[KNOWN, HIGH]` — [Datwyler H1'26](https://datwyler.com/media/news/half-year-results-2026/)

### Inferences
- Q3'24：价格 +4.6 点而有机 −0.5%，倒推销量与结构约 −5.1 点。`[COMPUTED, MED]` 同期公司称处在全行业去库存尾声（[Q4'24 演示稿](https://www.sec.gov/Archives/edgar/data/105770/000010577025000007/westq4fy24final4.htm)），所以这是「涨价时销量下降」的**同时发生**，不是因果证据；原告方的说法（HVP 去库存是持续性的）未经证实。
- 公司口径的「价格」不是纯单价：Q4'24 的 5.4 点里有 $2,500 万是与采购量达标挂钩的客户激励，约占该季价格贡献的 64%（2,500 ÷ 3,930）。`[COMPUTED, MED]` 剔掉后 Q4'24 的价格贡献约 2 点。这类条款同时说明两件事：West 能把量的风险写进合同；大客户的合同是谈出来的。激励的具体方向与条款（是客户少买的补偿还是别的安排）只见于二手转录，未核。
- 价格贡献从 2016–18 的约 1 点升到 2024–26 的 2–5 点，与 2021 年后的通胀环境同步；管理层自己把 2026 年的超额归因于「环境」。「常态 2–3%」高于 2016–18 的实际约 1%，这个常态尚未经过一个低通胀年份的检验。`[INFERRED, MED]`
- HVP 升级（标准件 → HVP）抬高的是单件收入，但在公司的桥里算「销量与结构」，不算「价格」。所以披露的价格贡献**低估**了客户为同一个密封位置多付的钱，也意味着单件收入的抬升有相当部分来自客户主动买更高规格，而不是涨价。`[INFERRED, MED]`

### Gaps
- 2019–2023 各年及 2024、2025 全年的价格贡献点数：未查到（10-K 不量化；季度 10-Q 与电话会可能有，本次只取到 2024 Q3–Q4、2025 Q1–Q2、2026 Q2–Q3）。
- 按客户或产品线的价格数据、合同里的调价条款（是否挂通胀指数、期限）：未查到。
- 仿制药客户（Q3'26 有机 −4.5%）的下滑是价格原因还是份额原因：未查到。

---

## 6. EU GMP Annex 1：要求了什么，为什么带动升级，转了多少

### Takeaway
Annex 1 原文没有要求买「高价值件」；它要求药厂用经过验证的工艺控制一级包材的微粒、内毒素和微生物负荷，并建立全厂污染控制策略。药厂把清洗、灭菌这道工序外包给包材厂（买已洗/即用件），就变成 West 的 HVP 收入。管理层口径是多年期：约 60 亿件待升级，2026 年初完成不到 15%。

### Cited Findings

**法规原文（一手，HIGH）**
- 生效：2023-08-25（发布后一年）；第 8.123 点 2024-08-25。`[KNOWN, HIGH]` — [EudraLex 第 4 卷 Annex 1（2022-08 版）](https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf)
- 2.3：应在全厂实施污染控制策略（CCS）。`[KNOWN, HIGH]` — [同上](https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf)
- 8.2：「Primary packaging containers and components should be cleaned using validated processes to ensure that particle, endotoxin/pyrogen and bioburden contamination is appropriately controlled.」`[KNOWN, HIGH]` — [同上](https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf)
- 8.22：熔封容器（安瓿、吹灌封、≤100 ml）须 100% 做完整性测试；目视检查不算完整性测试方法。`[KNOWN, HIGH]` — [同上](https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf)
- 8.23：非熔封系统（即西林瓶+胶塞、预灌封注射器）按经科学论证的抽样方案、用验证过的方法查完整性；样本量应基于「supplier management, packaging component specifications and process knowledge」。`[KNOWN, HIGH]` — [同上](https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf)
- 8.25：密封完整性验证要考虑运输条件。8.28：轧盖前须剔除缺塞、塞子移位的瓶，要有合格的自动塞高检测。8.30：所有注射剂灌装容器须逐个检查外来污染与缺陷。`[KNOWN, HIGH]` — [同上](https://health.ec.europa.eu/system/files/2022-08/20220825_gmp-an1_en_0.pdf)

**West 自己的解释**
- West 的问答文章：合规责任在成品药生产商；药厂应评估现有包材的微粒、微生物负荷、内毒素规格，「only then can it be determined if a tighter specification is required」。`[KNOWN, MED]`（公司营销内容）— [West Annex 1 FAQ](https://www.westpharma.com/blog/2025/september/eu-gmp-annex-1-contamination-control-strategies-faqs)

**转了多少、是不是一次性的**
- 2025-02（Q4'24）：West 有 200 多个 Annex 1 项目处于不同阶段。`[KNOWN, HIGH]` — [Q4'24 演示稿](https://www.sec.gov/Archives/edgar/data/105770/000010577025000007/westq4fy24final4.htm)
- 2026-02（Q4'25 电话会）：机会约 60 亿件；已升级的「represents less than 15% of the 6,000,000,000 components」；已启动 700 多个项目；2025 年完成 65 个，年底在做 325 个；预计给 2026 年贡献约 200 个基点增长；CEO 称「a multiyear journey」，CFO 称「We have a long runway」，并说 60 亿件的口径可能因回流而变大。`[KNOWN, MED]`（二手转录）— [Fool Q4'25](https://www.fool.com/earnings/call-transcripts/2026/02/12/west-pharma-wst-q4-2025-earnings-call-transcript/)
- 2026-04（Q1'26 电话会）：重申至少 60 亿件。`[KNOWN, MED]`（二手）— [Fool Q1'26](https://www.fool.com/earnings/call-transcripts/2026/04/23/west-wst-q1-2026-earnings-call-transcript/)
- 2026-10（Q3'26）：今年新增 211 个升级项目；HVP 转换（含 Annex 1）贡献 200 多个基点的有机增长。`[KNOWN, HIGH]`（一手）— [Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)
- Q3'26 电话会：CFO 称至今大部分升级收入来自欧洲，「upgrades can be a multi-year tailwind」；CEO 称其他地区的监管机构跟进同类要求「quite logical」。Q3 未更新「已转百分比」。`[KNOWN, MED]`（二手转录）— [Fool Q3'26](https://www.fool.com/earnings/call-transcripts/2026/10/29/west-wst-q3-2026-earnings-call-transcript/)
- 产品结构：HVP 组件占公司收入 Q4'25 为 48%，Q3'26 为 53%；标准件 Q3'26 为 $1.63 亿，占 19%。标准件 Q4'25 有机 −1.7%，公司称部分原因是迁移到 HVP。`[KNOWN, HIGH]` — [Q4'25 发布稿](https://www.sec.gov/Archives/edgar/data/105770/000010577026000005/exh991q42025earningsrelease.htm)、[Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)
- 对手也把 Annex 1 列为增长来源（Aptar 2025 年报）。`[KNOWN, MED]`（搜索摘要）— [Aptar 年报](https://s24.q4cdn.com/576740213/files/doc_financials/2025/ar/2026-Annual-Report-Edgar.pdf)

### Inferences
- 为什么带动 HVP：8.2 要求清洗工艺经过验证并控制三类污染；药厂要么自己洗并验证，要么买包材厂已洗、待灭菌或即用的件并把验证责任部分转给供应商（8.23 把「供应商管理、包材规格」写成确定抽样量的依据）。后者就是 West 的 Westar / Envision / NovaPure 等高规格件。这是药厂的经济选择，不是法规点名的要求。`[INFERRED, MED-HIGH]`
- 同一配方、同一供应商内部的规格升级（未处理 → RTS/RTU）按 FDA 2024 指南是 CBE-30，不是 PAS（见第 1 节）。Annex 1 升级之所以能以每年几百个项目的速度推进，与它走的是低报告类别相符——同一条规则也说明「同配方内的变更」监管摩擦不大。`[INFERRED, MED]`（欧盟侧对应的变更类别未核）
- 「多年期」与「一次性」并不互斥：每个产品的升级是一次性的单价台阶，升完后该产品的增速回到销量增速；多年期指的是 60 亿件排队转完所需的时间。按「2026 年初 <15%」和每年贡献约 2 个点增长看，队列还很长，但公司没有给过转完的年份。`[INFERRED, MED]`
- 60 亿件相对 2017 年披露的「年产约 400 亿件」是 15% 左右的量。`[COMPUTED, LOW-MED]`（两个数字相隔九年，分母陈旧）
- 升级潮对 Datwyler、Aptar 同样开放。它抬高的是全行业高规格件的占比，不天然偏向 West；偏向 West 的部分来自存量装机——原来就用 West 标准件的产品，升级时留在同一配方内最省事。`[INFERRED, MED]`

### Gaps
- **项目数口径对不上**：Q4'25 转录的摘要同时出现「700 多个已启动、过半已完成」与「2025 年完成 65 个、年底在做 325 个」，两句不自洽，可能是累计与当年口径不同，也可能是转录/摘要错误。未核音频。
- 截至 2026 年底已转换的百分比：Q3'26 未更新，未查到。
- 每件升级带来的单价倍数：公司未披露（Q4'25 明确未给）。
- 美国 FDA 或其他地区是否有等同 Annex 1 的修订在途：未查（PIC/S 同步采用 Annex 1 是凭记忆 `[KNOWN 凭训练记忆, MED，未核]`）。
- 60 亿件里有多少在仿制药（价格敏感、可能不升或转去低价供应商）：未查到。

---

## 7. 锁定不适用的地方

### Takeaway
三块不在锁定范围内：合同制造（按客户图纸代工，客户换代即可离开）、给药装置（按项目竞标，可被重新议价）、临床阶段的组件选择（申请获批前可以换，FDA 只要求事先沟通）。此外锁定挡不住订单周期和口服替代。

### Cited Findings

**合同制造（West Vantage，Q3'26 占收入 17%）**
- 两家连续血糖监测客户推出下一代装置，West 因财务指标不达标决定不参与（原文见第 4 节）。`[KNOWN, HIGH]` — [Q4'24 演示稿](https://www.sec.gov/Archives/edgar/data/105770/000010577025000007/westq4fy24final4.htm)
- 分部经济性：2025 年合同制造毛利率 16.5%（−1.0 点），Proprietary 为 40.5%；Q3'26 West Vantage 营业利润率 10.6%，Proprietary 为 31.6%。`[KNOWN, HIGH]` — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm)、[Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)
- 10-K 对合同制造竞争的描述：对手从区域小厂到全球大型注塑商；点名 SMC、Phillips Medisize。`[KNOWN, MED-HIGH]` — [FY2017 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577018000006/wst10k12312017.htm)、[FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm)
- West Vantage 里 GLP-1 相关占公司收入 9%（Q3'26）；2025 年合同制造增长主要来自肥胖与糖尿病的自注射装置。`[KNOWN, HIGH]` — [Q3'26 演示稿](https://www.sec.gov/Archives/edgar/data/0000105770/000010577026000118/a3q26earningsdeck-final.htm)、[FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm)

**给药装置（HVP 装置，Q3'26 占收入 11%）**
- SmartDose 因「定价与激励的变化」在 2025 年稀释利润率；3.5mL 版本 2026 年卖给 AbbVie（原文见第 4 节）。`[KNOWN, HIGH]` — [Q4'24 演示稿](https://www.sec.gov/Archives/edgar/data/105770/000010577025000007/westq4fy24final4.htm)
- FY2017 10-K：医疗装置的竞争基于「reputation for quality and reliability in engineering and project management」——是工程项目竞争，不是配方锁定。`[KNOWN, MED-HIGH]` — [FY2017 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577018000006/wst10k12312017.htm)

**临床阶段 / 获批前**
- FDA 2024 指南脚注 3：申请人若需在产品获批前更换包材组件，应主动向审评部门征求意见，以减轻对审评时间的影响。即获批前可换，代价是时间。`[KNOWN, HIGH]` — [FDA 2024 指南](https://www.fda.gov/media/167925/download)
- West 的说法：靠在客户管线早期合作获得 >90% 的生物药参与率（原文见第 2 节）——等于承认竞争发生在早期选型。`[KNOWN, MED]` — [Fool Q4'25](https://www.fool.com/earnings/call-transcripts/2026/02/12/west-pharma-wst-q4-2025-earnings-call-transcript/)

**订单周期与替代**
- 2017 年：客户消化 2016 年因交期长多买的高价值产品库存，Proprietary 销量只贡献 2.2 点。`[KNOWN, HIGH]` — [FY2017 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577018000006/wst10k12312017.htm)
- 2023 年新冠相关销售减少约 $3.20 亿，Proprietary 有机 −0.8%；2024 年全年报告 −1.9%；2025-02 公司称「接近全行业去库存周期的尾声」。`[KNOWN, HIGH]` — [FY2023 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577024000015/wst-20231231.htm)、[Q4'24 演示稿](https://www.sec.gov/Archives/edgar/data/105770/000010577025000007/westq4fy24final4.htm)
- FY2025 10-K 的 GLP-1 风险因素：客户可能「opt for products delivered via alternative means, such as oral GLP-1s」。`[KNOWN, MED-HIGH]` — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/105770/000010577026000010/wst-20251231.htm)
- 同行已出现 GLP-1 订单下修：Stevanato 2026-11 称 GLP-1 量与收入低于此前预期，2027 年增速将暂时放缓；二手报道称源于单一客户削减。`[KNOWN, MED]` — [Manufacturing Chemist](https://manufacturingchemist.com/stevanato-group-q3-revenue-rises-glp-2027)

### Inferences
- 按 Q3'26 结构：HVP 组件 53% + 标准件 19% = 72% 的收入是弹性体及密封组件，落在注册文件锁定范围内；HVP 装置 11% + West Vantage 17% = 28% 不在或只部分在。`[COMPUTED, HIGH；归类 INFERRED, MED]`（装置若作为组合产品写进申请也有变更成本，但选型是项目竞标）
- 72% 里面锁定强度也不均匀：标准件与仿制药客户（仿制药 Q3'26 有机 −4.5%）更接近 10-K 所说的「去低成本地区采购」；生物药的覆膜件最强。`[INFERRED, MED]`
- 锁定按「产品 × 规格」计。一个客户在老产品上被锁，不妨碍它在新产品上选别家，也不妨碍它用新产品的订单作筹码谈老产品的价格。最大客户占 15.8% 时，这个筹码不小。`[INFERRED, MED]`
- 锁定是对称的：药厂难换 West，West 也难换掉一个占 15.8% 的客户。`[INFERRED, MED]`

### Gaps
- 2026 年获批或在研的主要注射新药里，West 与对手各拿了多少：未查到（需逐个产品查包材，公开信息通常没有）。
- 口服 GLP-1（orforglipron 等）上市后对注射剂订单的实际影响：West Q3'26 电话会未回应，未查到数字。
- HVP 装置里除 SmartDose 外各产品（自注射器、Crystal Zenith）的份额与合同条款：未查到。

---

## 附：对原命题的正反证据汇总（只列事实指向，不下结论）

| 命题 | 支持 | 反对或打折 |
|---|---|---|
| 写进注册文件 → 难换 | FDA 2024 指南：换胶塞材料默认 PAS + CCIT + 加速与长期稳定性；2004 指南：新橡胶组成、增删硅化为 PAS；West 10-K 自述「difficult to change」 | 同一指南：备选供应商差异小时可低于 PAS；可比性方案可把 PAS 降为 CBE-30 并跨产品复用；DMF 非必须；2021 年起监管方向是放宽；West 10-K 把「规则放松」列为风险 |
| 客户不换 | 未查到任何已上市产品换掉 West 弹性体件的公开案例；CEO 称引用 DMF 的客户「highly unlikely」更换 | 未查到 ≠ 没有（补充申请不公开）；GLP-1 品类 West、Datwyler、Aptar 三家并供；两家 CGM 客户离开合同制造；仿制药板块有机 −4.5% |
| 客户不砍价 | 价格贡献 2024–26 年每季 2–5 点；Proprietary 毛利率 40.5% → 44.4%；CFO 称未来价格只会持平或更高 | 2016–18 年价格只有约 1 点；Q4'24 的「价格」约 64% 是量挂钩的客户激励；SmartDose 因定价与激励变化而稀释利润率并最终出售；10-K 写客户去低成本地区采购、有持续价格压力；最大客户占 15.8% |
| 份额稳固 | 2014–16 新药参与率 74% → 90%；2025 年称生物药 >90% | 2017 年后不再披露全口径数字；口径从「全部注射新药」变成「生物药」；整体市占率无一手数据 |

`[RULES I BROKE]`：① 研究流程建议约 10–15 次工具调用，实际约 60 次（问题面太宽）。② PDUFA/GDUFA 审评时限、EMA 变更分类、PIC/S 采用 Annex 1 三处凭训练记忆写入，已就地标「未核」并放在 Gaps，没有链接。③ West 各年 10-K 是经 SEC 页面由摘要模型转述，引号内文字未逐字对照原页。
