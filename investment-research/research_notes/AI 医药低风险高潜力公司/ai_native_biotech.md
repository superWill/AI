# AI 原生制药 / AI 药物发现上市公司：现状与风险（截至 2026-12-23）

> 调研日 2026-12-23。美股行情为 **2026-12-22 收盘**，港股为 12-23 午后延时价（均来自 stockanalysis，**二手，未与交易所核对**）。
> 标注：`[KNOWN]` 有来源；`[COMPUTED]` 用已引数字算出；`[INFERRED]` 推断；`[GUESS]` 无依据。置信 HIGH / MED / LOW。
> 「(摘)」= 只看到搜索摘要，没打开原文。「凭记忆未核」= 训练记忆，本次没联网核对。「本地档」= 引自本机 `research_notes/量子安全与AI医药股票/ai_pharma.md`（调研日 12-21，它引的一手链接本次未重开）。
> 本笔记只陈列事实，不给买卖意见、目标价或「值得买」判断。
> 本次没有运行任何仓库脚本，没有执行 git，没有绕过付费墙或反爬。

---

## 1. 每家：最先进资产、适应症、下一个读数；全行业有没有 AI 设计分子获批或读出阳性三期

### Takeaway
截至 2026-12-23，**没有任何 AI 发现或设计的药获批**，也没有生成式 AI 设计的分子读出三期。离获批最近的是 Takeda 的 zasocitinib（Schrödinger 与 Nimbus 用物理计算平台共同发明），三期已阳性、美国审评决定预计 2027 年第一季度；它的经济权益在 Takeda。AI 原生公司里进到三期的只有三个分子：Relay 的 zovegalisib、Generate 的 GB-0895、Insilico 的 rentosertib，决定性读数都在 2027 年底之后。

### Cited Findings

**获批与三期状态**

- 尚无 AI 发现药物获美国批准；行业报道与综述口径一致。`[KNOWN，二手，MED-HIGH]` — [MedCity News 2026-10（本地档引）](https://medcitynews.com/2026/10/iambic-ipo-techbio-ai-drug-discovery-cancer-her2-kif18a-cdk2-cdk4-iam/)；[MDPI Pharmaceuticals 综述](https://www.mdpi.com/1424-8247/19/6/916)
- zasocitinib（TAK-279，TYK2，银屑病）：FDA 2026-09-14 受理 NDA 并给优先审评，决定预计 2027 年第一季度（一篇报道写 3 月中）；EMA 也已受理；Takeda 写明尚未被任何监管机构批准。三期 LATITUDE 约 70% 患者第 16 周 sPGA 0/1。`[KNOWN，(摘)，HIGH]` — [Takeda 新闻稿](https://www.takeda.com/newsroom/newsreleases/2026/fda-priority-review-zasocitinib-psoriasis/)；[pharmaphorum](https://pharmaphorum.com/news/fda-decide-takedas-psoriasis-blockbuster-hope-q1)
- 12-23 检索未发现 zasocitinib 获批消息。`[KNOWN，检索为空，MED]`
- Insilico 自己的 Nature Medicine 论文写：AI 发现药物的二期失败水平与非 AI 药物相近，尚无一个走完三期。`[KNOWN，三手（IntuitionLabs 转引），(摘)，MED]` — [IntuitionLabs PDF](https://intuitionlabs.ai/pdfs/ai-discovered-drugs-clinical-trials-2026.pdf)

**逐家最先进资产**（阶段与日期除注明外引自本地档，本地档引的是公司新闻稿 / ClinicalTrials.gov）

| 公司 | 最先进资产 | 阶段 / 适应症 | 分子是否平台设计 | 下一个读数 |
|---|---|---|---|---|
| RLAY | zovegalisib（RLY-2608，PI3Kα） | 三期 ReDiscover-2，经治 HR+/HER2− 乳腺癌；另有血管畸形 1/2 期 | 公司称出自 Dynamo 计算平台 | 三期 2027 年中完成入组（读数日期未披露）；血管畸形顶线目标 2027 年底；一线三期 2027 年初启动 |
| GENB | GB-0895（抗 TSLP 长效抗体） | 三期 SOLAIRIA-1/-2，重度哮喘 | 公司称 AI 工程化；靶点已被 Tezspire 验证 | 主要完成日 2028-12 / 2029-01 |
| 3696.HK Insilico | rentosertib（TNIK） | 三期 GENESIS-IPF-3，特发性肺纤维化，中国 47 中心、320 人 | 靶点和分子都出自平台（凭记忆，未重读论文） | 登记完成日 2029-10-30 |
| RXRX | REC-4881（MEK1/2） | 1b/2 期 TUPELO，家族性腺瘤性息肉病 | **不是**，原为 Takeda TAK-733，平台贡献是找新适应症 | 注册性试验 2027 下半年启动；REC-1245 子宫内膜癌扩展队列数据 2027 下半年 |
| IAM | IAM1363（HER2，可入脑） | 1/2 期 | 公司称平台设计，未做独立核验 | 注册性试验计划 2027 启动 |
| ABCL | ABCL635（NK3R 抗体） | 二期顶线阳性，更年期潮热 | 抗体筛选平台，是否「生成式设计」未核 | 12 周及开放标签数据 2027 年初；后期试验 2027 启动 |
| ABSI | ABS-201（抗 PRLR 抗体） | 1/2a 期 HEADLINE，雄激素性脱发 | 生成式抗体设计（公司口径） | 完整 26 周数据 2027 年第二季度；子宫内膜异位症二期 2027 年中启动 |
| SDGR | SGR-1505（MALT1）、SGR-3515（Wee1/Myt1） | 一期；公司不再独立推进，找合作方 | 物理计算平台 | 未给日期 |
| 2228.HK 晶泰 | KQTD-126 / XTN004 | 已递美国 IND | 平台设计（公司口径） | 三个自免大分子 2027 进一期 |
| Isomorphic | 未公布任何候选物 | 无临床项目 | — | 首次人体试验目标已从 2025 年底推到 2026 年底，仍未见启动 |
| CERT、TEM | 不设计分子，无管线 | — | — | — |
| SLP | 不设计分子，已私有化 | — | — | — |

- RXRX 本次直接核对到的管线（Q3 新闻稿转载全文）：REC-4881 注册性试验计划 2027 下半年；REC-1245（RBM39）1/2 期，45 mg 每日一次进扩展队列；REC-7735（PI3Kα H1047R）1/2 期 ZINNIA 于 2026 下半年启动；REC-4539（LSD1）、REC-102（ENPP1）内部推进；**REC-617（CDK7）与 REC-3565（MALT1）不再内部推进，改找合作方**。`[KNOWN，一手经转载，HIGH]` — [finviz 转载 Q3 新闻稿](https://finviz.com/news/413647/recursion-reports-third-quarter-2026-financial-results-and-extends-cash-runway-highlights-positive-clinical-data-in-rec-4881-and-rec-1245-sanofi-development-candidate-option-and-appointment-of-fred-hassan-as-chair)
- REC-4881：停药 12 周后 85% 可评估患者息肉负担仍低于基线；REC-1245 在 ≥45 mg 疾病控制率 91.7%（11/12）。`[KNOWN，(摘)，MED]` — [RTTNews](https://www.rttnews.com/3707529/recursion-pharma-q3-net-loss-narrows-reports-positive-rec-4881-data-advances-pipeline.aspx)
- Insilico 三期启动时间两处口径不同：一份公司关联稿写 2026-07 启动（摘），本地档引的港交所公告写 2026-09-10 首例给药。两者可以同时成立（启动 ≠ 首例给药），未核。`[KNOWN，冲突，MED]` — [EurekAlert](https://www.eurekalert.org/news-releases/1140516)；[港交所公告](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0910/2026091000093.pdf)
- Insilico 其他 2026 进展（新闻标题）：12-02 ISM9528 首次人体给药；12-08 授权给 Menarini 的 MEN2312 一期初步结果在 SABCS 报告；12-16 提名 ISM6200 临床前候选物。FY2025 年报写有 10 个项目在临床。`[KNOWN，二手标题 / (摘)，MED]` — [stockanalysis 3696](https://stockanalysis.com/quote/hkg/3696/)
- 晶泰：合作方 ReviR 的 RTX-117 一期阳性（约 12-22 标题）；与 JW Holdings 签五年韩国独家合作部署自动化实验室（约 12-17）。RTX-117 权益主要在合作方。`[KNOWN，二手标题，MED]` — [stockanalysis 2228](https://stockanalysis.com/quote/hkg/2228/)
- ABSI：本地档写两处来源对子宫内膜异位症二期时间有冲突；本次检索 Q3 口径为 **2027 年中启动**，一篇评论标题写「endometriosis delay」。`[KNOWN，(摘)，MED]` — [finviz](https://finviz.com/news/421850/absci-matches-the-whisper-but-endometriosis-delay-and-rising-burn-make-decembers-hair-loss-readout-the-whole-story)

### Inferences
- `[INFERRED，HIGH]` 「全行业第一个」要分口径：物理计算来源的第一个阳性三期是 zasocitinib；生成式 AI 设计的分子还没有三期读数，最早的登记完成日是 GB-0895 的 2028-12。
- `[INFERRED，MED]` 三个三期资产里，两个打的是已验证靶点或已验证通路（TSLP、PI3Kα），只有 rentosertib 是新靶点。靶点风险和「AI 设计」是两件事。
- `[INFERRED，MED]` RXRX 走得最前的分子不是平台设计的，它成不成对「AI 设计分子能否成药」这个问题没有信息量。

### Gaps
- ReDiscover-2 三期读数日期：公司只给入组完成时间，未查到。
- rentosertib 美国或全球三期计划：未查到。
- SGR-1505 在 ASH 2026 的更新数据：未读。
- IAM1363、GB-0895 的设计方法学：只有公司自述。
- Insilico rentosertib 二期数据细节：凭记忆未核，本次未重读原文。

---

## 2. 现金、季度经营现金流出、能撑几个季度；最近融资；市值与股价

### Takeaway
按最近一季的现金消耗算，跑道最长的是 Relay（约 13–14 个季度）和账上 RMB 86.7 亿的晶泰；最短的是 Generate（约 5–8 个季度，短于它的三期读数时间）和 Absci（约 6 个季度）。经营现金流为正的只有 Certara，以及靠授权首付在 2026 上半年转正的 Insilico 和前九个月为正的 AbCellera。多数公司的季度经营现金流数字没有在新闻稿里单列，下表凡用「余额变动」或「净亏损」代替的都已注明。

### Cited Findings

**行情（美股 2026-12-22 收盘；港股 12-23 13:55 延时价）** `[KNOWN，二手，MED]`

| 代码 | 价格 | 市值 | 股本 | 52 周区间 | 来源 |
|---|---|---|---|---|---|
| RXRX | $2.96 | $18.5 亿 | 6.2337 亿 | $2.40–5.24 | [stockanalysis](https://stockanalysis.com/stocks/rxrx/) |
| GENB | $12.25 | $15.8 亿 | 1.2910 亿 | $9.40–22.67 | [stockanalysis](https://stockanalysis.com/stocks/genb/) |
| IAM | $20.35（当日 −13.6%） | $9.65 亿 | 4,740 万 | $9.60–26.46 | [stockanalysis](https://stockanalysis.com/stocks/iam/) |
| SDGR | $24.81（当日 −7.2%） | $18.6 亿 | 7,508 万 | $10.95–34.00 | [stockanalysis](https://stockanalysis.com/stocks/sdgr/) |
| ABSI | $8.45 | $14.6 亿 | 1.7275 亿 | $2.24–12.55 | [stockanalysis](https://stockanalysis.com/stocks/absi/) |
| ABCL | $11.25 | $36.7 亿 | 3.2662 亿 | $2.75–15.02 | [stockanalysis](https://stockanalysis.com/stocks/abcl/) |
| RLAY | $25.51 | $56.4 亿 | 2.2096 亿 | $7.01–25.67 | [stockanalysis](https://stockanalysis.com/stocks/rlay/) |
| CERT | $10.76 | $16.4 亿 | 1.5254 亿 | $4.45–12.61 | [stockanalysis](https://stockanalysis.com/stocks/cert/) |
| TEM | $68.27 | $124.5 亿 | 1.8240 亿 | $40.77–89.09 | [stockanalysis](https://stockanalysis.com/stocks/tem/) |
| 3696.HK | HK$30.38（前收 31.16） | HK$177.6 亿 | 5.8469 亿 | 28.92–80.90 | [stockanalysis](https://stockanalysis.com/quote/hkg/3696/) |
| 2228.HK | HK$5.23（前收 5.34） | HK$225.1 亿 | 43.0 亿 | 4.37–14.28 | [stockanalysis](https://stockanalysis.com/quote/hkg/2228/) |
| SLP | 已退市，$18.50 现金收购 | — | — | — | 见第 4 节 |

- IAM 12-22 下跌 13.6% 的原因：未查到公司公告。12-17 曾因 IND + Takeda 里程碑上涨约 30%（本地档）。
- Insilico 股本本地档（12-18）为 5.7584 亿，本次页面为 5.8469 亿，差 885 万股，原因未查到（是否配售或期权行权未核）。检索未发现配售公告。`[KNOWN，二手，LOW-MED]`
- Insilico 现价接近 52 周低点 28.92，52 周高点 80.90。`[KNOWN，二手，MED]`

**现金与跑道算式**

| 公司 | 现金（日期） | 季度现金消耗（口径） | 算式 | 公司自己的说法 |
|---|---|---|---|---|
| RXRX | $5.615 亿（9/30）；加 10 月增发备考 $7.487 亿 | Q3 经营现金流出 $7,740 万；前九个月 $2.645 亿（季均 $8,820 万） | 748.7 ÷ 77.4 ≈ **9.7 季**；748.7 ÷ 88.2 ≈ **8.5 季** | 到 2029 年；2026 现金运营费用 <$3.75 亿，2027 <$3.60 亿 |
| GENB | $4.042 亿（9/30）；10 月收 Zealand $3,000 万 → $4.342 亿 | 余额季降 $5,320 万（457.4 − 404.2，非经营现金流）；Q1 经营现金流出 $8,040 万；Q3 净亏 $8,770 万 | 434.2 ÷ 53.2 ≈ **8.2 季**；434.2 ÷ 80.4 ≈ **5.4 季** | 到 2028 上半年，并称长期需再融资 |
| IAM | $2.520 亿（9/30）；加 IPO 净额 $1.56 亿与 AbbVie $4,700 万 → 约 $4.55 亿 | 上半年经营现金流出 $2,490 万（季均 $1,245 万，被合作预收压低）；Q3 净亏 $3,851 万 | 455 ÷ 38.5 ≈ **11.8 季**（用净亏损代替） | 到 2028 年第四季度前后 |
| RLAY | $8.486 亿（9/30） | 余额季降 $6,230 万（910.9 − 848.6）；Q3 净亏 $8,170 万 | 848.6 ÷ 62.3 ≈ **13.6 季**；848.6 ÷ 81.7 ≈ **10.4 季** | 到 2029 年 |
| ABSI | $1.737 亿（9/30） | 余额季降 $2,740 万（201.1 − 173.7） | 173.7 ÷ 27.4 ≈ **6.3 季** | 到 2028 下半年（比算式长，公司口径可能含未披露的预期流入或降支，未核） |
| SDGR | $3.73 亿（9/30） | 前九个月经营现金流出 $9,650 万（季均 $3,220 万）；第三方推算 Q3 约 $4,760 万 | 373 ÷ 47.6 ≈ **7.8 季**；373 ÷ 32.2 ≈ **11.6 季** | 至少 24 个月（摘） |
| ABCL | >$7.90 亿现金及证券；含政府资金可用流动性 >$8.90 亿（9/30） | 前九个月经营现金流 **+$1,930 万**；Q3 净亏 $4,080 万 | 790 ÷ 40.8 ≈ **19 季**（用净亏损代替，保守口径） | 未给年份 |
| 3696.HK | $5.848 亿（6/30） | H1 经营现金流 **+$7,900 万**（靠授权首付） | 不适用（当期为正）；下半年未披露 | 未给 |
| 2228.HK | RMB 86.71 亿（6/30） | H1 净亏 RMB 2.249 亿（季均 1.12 亿）；经营现金流未查到 | 8,671 ÷ 112 ≈ **77 季**（用净亏损代替） | 未给 |
| CERT | $2.149 亿（9/30）；债务账面约 $2.912 亿 | Q3 经营现金流 **+$3,070 万**；前九个月持续经营 +$4,630 万 | 不适用（为正）；净债务约 $7,630 万 | — |
| TEM | 见本机 `tickers/TEM.md` | 前九个月经营现金流 −$7,160 万；可转债约 $13.5 亿 | 未算（12 月并购后现金与债务口径已变） | — |

来源与标签：
- RXRX 全部数字：`[KNOWN，一手经转载，HIGH]`；算式 `[COMPUTED]` — [finviz 转载 Q3 新闻稿](https://finviz.com/news/413647/recursion-reports-third-quarter-2026-financial-results-and-extends-cash-runway-highlights-positive-clinical-data-in-rec-4881-and-rec-1245-sanofi-development-candidate-option-and-appointment-of-fred-hassan-as-chair)
- GENB：Q3 净亏 $8,770 万、研发 $8,230 万、现金 $4.042 亿（6/30 为 $4.574 亿）、Q1 经营现金流出 $8,040 万。`[KNOWN，(摘)，MED-HIGH]` — [finviz 转载 Q3 新闻稿](https://finviz.com/news/421549/generate-biomedicines-reports-third-quarter-2026-financial-results-and-provides-business-update)；[Q1 8-K 附件](https://www.sec.gov/Archives/edgar/data/0002100782/000119312526209899/ck0002100782-ex99_1.htm)
- IAM：上半年经营现金流出 $2,490 万 `[KNOWN，(摘)，MED]` — [424B4](https://www.sec.gov/Archives/edgar/data/1997038/000119312526422865/iambic_inception_424b4.htm)；其余引本地档所引 [Q3 新闻稿](https://www.nasdaq.com/press-release/iambic-provides-business-updates-and-third-quarter-2026-financial-results-2026-11-16)。Q3 单季经营现金流：未查到。
- RLAY：`[KNOWN，(摘)，MED-HIGH]` — [finviz 转载 Q3 新闻稿](https://finviz.com/news/415858/relay-therapeutics-reports-third-quarter-2026-financial-results-and-corporate-updates)。Q3 经营现金流原值未查到。
- ABSI：`[KNOWN，(摘)，MED-HIGH]` — [Q3 8-K 附件](https://www.sec.gov/Archives/edgar/data/0001672688/000167268826000150/exhibit991-2026q310xqpr.htm)
- SDGR：$4,800 万与 $9,650 万是第三方算的，不是公司新闻稿数字。`[KNOWN，二手推算，(摘)，LOW-MED]` — [Finsee](https://finsee.ai/earnings/sdgr/2026/q3/en/)；「至少 24 个月」— [Quartr 摘要](https://quartr.com/events/schr-dinger-inc-sdgr-q3-2026_3eTj1zvg)
- ABCL：前九个月经营现金流 +$1,930 万（上年同期 −$9,660 万）。`[KNOWN，(摘)，MED]` — [10-Q](https://www.sec.gov/Archives/edgar/data/0001703057/000170305726000059/abcl-20260930.htm)。搜索摘要对这笔变动的解释（提到 2025 年 Jazz 首付）前后不通，原因未核。
- Insilico、晶泰：引本地档所引中期业绩。`[KNOWN，本地档引一手，HIGH]` — [晶泰 2026 中报](https://ir.xtalpi.com/media/5fbhkkkh/2026081900919.pdf)
- CERT：`[KNOWN，一手（8-K 附件全文已读），HIGH]` — [Q3 8-K 附件](https://www.sec.gov/Archives/edgar/data/0001827090/000182709026000034/q32026earningsreleaseex99.htm)

**最近一次融资或增发**

- RXRX：2026-10-16 完成包销增发，净额约 $1.872 亿（本地档写毛额约 $2 亿、价格 $3.25）。`[KNOWN，一手经转载，HIGH]` — 同上 finviz
- GENB：2026-02 IPO，$16、募 $4 亿。`[KNOWN，HIGH]` — [BioSpace](https://www.biospace.com/press-releases/generate-biomedicines-inc-announces-pricing-of-initial-public-offering)
- IAM：2026-10-15 IPO，$16，毛额 $1.725 亿（含超额配售），净额约 $1.56 亿。`[KNOWN，本地档引一手，HIGH]`
- RLAY：2026-05-20 定价，2,291.67 万股、$12.00，毛额约 $2.75 亿（不含超额配售 343.75 万股）；另一摘要写「$3.16 亿」，与全额行使超额配售的毛额（约 $3.16 亿 = 2,635.4 万股 × $12）吻合。`[KNOWN，(摘)，MED；吻合为 COMPUTED]` — [BioSpace](https://www.biospace.com/press-releases/relay-therapeutics-announces-pricing-of-public-offering-of-common-stock-may-20-2026)
- ABCL：Q3 完成 $2 亿普通股及预融资权证发行。`[KNOWN，本地档引一手，HIGH]`
- ABSI：此前一轮 $1 亿融资，其中 Lilly 战略投资 $4,000 万（日期未核）。12 月数据后是否增发：未查到。`[KNOWN，(摘)，LOW-MED]` — [247wallst](https://247wallst.com/cards/absci-q3-2026-earnings-absi-01m77twz9q5kwab17n8sn5ped8)
- Insilico：2025-12-30 港股 IPO，约 HK$22.77 亿。2026 年配售：未查到。`[KNOWN，二手，MED-HIGH]` — [pharmaphorum](https://pharmaphorum.com/news/insilico-ends-2025-293m-hong-kong-ipo)
- CERT：前九个月回购支出 $5,740 万（反向，回购而非增发）。`[KNOWN，一手，HIGH]`
- Isomorphic：见第 3 节。

### Inferences
- `[COMPUTED]` GENB 两种算法都落在 2028 年上半年或更早（5.4–8.2 季，从 2026 年第四季度起算到 2028 年第一至第四季度之间），三期主要完成日在 2028-12 之后。读数前需要新的钱，这一点公司自己也写了。
- `[COMPUTED]` 市值减最近现金（未扣债务）：RXRX 18.5 − 7.49 ≈ $11.0 亿；GENB 15.8 − 4.34 ≈ $11.5 亿；IAM 9.65 − 4.55 ≈ $5.1 亿；RLAY 56.4 − 8.49 ≈ $47.9 亿；ABSI 14.6 − 1.74 ≈ $12.9 亿；ABCL 36.7 − 7.9 ≈ $28.8 亿；SDGR 18.6 − 3.73 ≈ $14.9 亿。只是算术，不是估值。
- `[INFERRED，MED]` IAM 的经营现金流出远小于净亏损，是因为合作方预付款进了递延收入。预付款用完后，现金消耗会向净亏损靠拢。
- `[INFERRED，MED]` 晶泰的 77 个季度只说明账上现金相对亏损很多，不说明这些现金会留在公司里：公司在扩张自动化实验室和自有管线，资本开支未查。

### Gaps
- GENB、RLAY、IAM、ABSI 的 Q3 单季经营现金流原值：新闻稿摘要没有，10-Q 未读。
- SDGR 经营现金流：只有第三方推算。
- Insilico 2026 下半年现金与收入：港股无季报。
- 晶泰经营现金流与资本开支：未查到。
- 各家全摊薄股本：未核，上表市值都是基本股本口径。
- 所有价格未与交易所官方收盘核对。

---

## 3. 合作：大药企、已到账预付款与已确认里程碑（区分「潜在总额」和「已到账」）

### Takeaway
能核对到「累计已到账」的公司很少：Recursion 从 Sanofi 收到 $1.44 亿、从 Roche/Genentech 收到 $2.16 亿；Insilico 披露 16 笔交易标题合计 $110 亿、截至 2026-06-30 实际实现 $3.08 亿，比例约 2.8%。标题金额和到账金额差一到两个数量级是这个行业的常态。Isomorphic 在 Alphabet 的「其他业务」分部里，2026 年两轮外部融资合计 $71 亿，但各合作的到账金额基本没有披露。

### Cited Findings

| 公司 | 合作方 | 已到账 | 潜在总额（标题） | 来源与标签 |
|---|---|---|---|---|
| RXRX | Sanofi | 累计 **$1.44 亿**（含 2026-10 选择权里程碑 $1,000 万） | 未在本次读到的文本里给出 | [finviz 转载 Q3 新闻稿](https://finviz.com/news/413647/recursion-reports-third-quarter-2026-financial-results-and-extends-cash-runway-highlights-positive-clinical-data-in-rec-4881-and-rec-1245-sanofi-development-candidate-option-and-appointment-of-fred-hassan-as-chair) `[KNOWN，一手经转载，HIGH]` |
| RXRX | Roche / Genentech | 累计 **$2.16 亿**；2026 年 Genentech 行使首个已验证靶点选择权 | 同上未给 | 同上 `[KNOWN，HIGH]` |
| RXRX | Bayer、Merck KGaA | 未查到 | 未查到 | — |
| 3696.HK | 16 笔合计 | 截至 6/30 实现 **$3.08 亿** | $110 亿 | 本地档引中期材料 `[KNOWN，HIGH]` |
| 3696.HK | Lilly（2026-03） | 首付 **$1.15 亿** | 约 $27.5 亿 | [Reuters](https://www.reuters.com/business/healthcare-pharmaceuticals/eli-lilly-extends-partnership-with-insilico-medicine-ai-powered-drug-discovery-2026-03-30/) `[KNOWN，本地档引，HIGH]` |
| 3696.HK | Servier（2026-01） | 首付加近期里程碑 $3,200 万 | $8.88 亿 | 本地档 `[KNOWN，HIGH]` |
| 3696.HK | SK Biopharmaceuticals（2026-06） | 未查到 | $25 亿 | [Insilico 新闻](https://insilico.com/news/tt2t6rbzr1-insilico-medicine-caps-monumental-week-a?amp=true) `[KNOWN，(摘)，MED]` |
| 3696.HK | Menarini（MEN2312）、Hansa（2026-12） | 未查到 | 未查到 | [stockanalysis 新闻标题](https://stockanalysis.com/quote/hkg/3696/) `[KNOWN，二手，MED]` |
| GENB | Zealand（2026-10） | 首付 **$3,000 万** | 近 $12 亿，近期里程碑最多 $3,500 万 | 本地档；[finviz](https://finviz.com/news/421549/generate-biomedicines-reports-third-quarter-2026-financial-results-and-provides-business-update) `[KNOWN，HIGH]` |
| GENB | Amgen、Novartis（更早） | 凭记忆未核 | 凭记忆未核 | 一篇评论标题称合作收入因旧合作收尾而下降 — [247wallst](https://247wallst.com/cards/generate-biomedicines-q3-2026-earnings-genb-01m77v5y1ee122azf9cyymvc3e) `[KNOWN，(摘)，LOW-MED]` |
| IAM | Takeda | 里程碑 $100 万（Q3）+ **$400 万**（12-17）；首付未查到 | >$17 亿 | [GlobeNewswire](https://www.globenewswire.com/news-release/2026/12/17/3423456/0/en/iambic-achieves-second-preclinical-milestone-in-ai-driven-collaboration-with-takeda-triggering-4-million-payment.html) `[KNOWN，一手，HIGH]` |
| IAM | AbbVie | 首付 **$4,700 万**（10 月到账） | 未查到 | 本地档引 Q3 新闻稿 `[KNOWN，HIGH]` |
| IAM | 全部合作 | 前九个月开票约 $9,979 万，确认收入 $2,411 万 | — | 同上 `[KNOWN，HIGH]` |
| ABSI | Lilly | 股权投资 $4,000 万（属融资，不是合作收入） | — | (摘) `[LOW-MED]` |
| ABSI | 合作收入 | Q3 仅 $30 万 | — | [Q3 8-K](https://www.sec.gov/Archives/edgar/data/0001672688/000167268826000150/exhibit991-2026q310xqpr.htm) `[KNOWN，(摘)，HIGH]` |
| ABCL | 34 个合作方主导项目持下游权益；Vertex（2026-07） | Q3 收入 $1,060 万，主要是研究费 | 未核 | 本地档 `[KNOWN，HIGH]` |
| SDGR | Structure Therapeutics 等 | Q3 药物发现收入 $2,420 万；2026 指引 $7,500–8,500 万 | — | 本地档引 8-K `[KNOWN，HIGH]` |
| SDGR | Nimbus / zasocitinib | 未来销售里程碑相关现金分配上限 $1 亿量级，不是销售分成 | — | 本地档引 Q2 幻灯 `[KNOWN，MED-HIGH]` |
| 2228.HK | Pierre Fabre（2026-11）、JW Holdings（2026-12） | 金额未披露 | 未披露 | 本地档；stockanalysis 标题 `[KNOWN，MED]` |
| RLAY | 无大额在手合作收入；TTM 收入约 $1,035 万 | — | — | 本地档引 stockanalysis `[KNOWN，二手，LOW-MED]` |
| TEM | AstraZeneca 肿瘤合作续约五年（约 2026-11-26） | 金额未查到 | 未查到 | [stockanalysis 新闻标题](https://stockanalysis.com/stocks/tem/) `[KNOWN，二手，MED]` |

**Isomorphic Labs 在 Alphabet 报表里的位置**

- Alphabet FY2025 年报把 Isomorphic Labs 描述为「其他业务」（Other Bets）旗下公司。`[KNOWN，(摘)，MED-HIGH]` — [Alphabet 10-K 2025 PDF](https://s206.q4cdn.com/479360582/files/doc_financials/2025/q4/GOOG-10-K-2025.pdf)
- 一份二手分析称：Q3 2026 的 10-Q 没有点名 Isomorphic，无法从该文件确认它的业绩是否在「其他业务」亏损里；同一分析引 2026 年前九个月「其他业务」经营亏损 $59.46 亿。`[KNOWN，三手，(摘)，LOW-MED]` — [FourWeekMBA](https://fourweekmba.com/ai-waymo-and-isomorphic-raised-23-1b-3-9x-other-bets-loss/)
- Alphabet 没有单独披露 Isomorphic 的收入、亏损、持股比例。是否并表、少数股东权益多少：未查到（10-K 合并附注未读）。
- 融资：2025-04 募 $6 亿（Thrive 领投）；**2026-05 B 轮 $21 亿**；**2026-11-17 C 轮 $50 亿**，Greenoaks 与 Sequoia 领投，a16z 新进，GV、CapitalG、Thrive、MGX、Temasek、英国主权 AI 基金跟投。估值未披露；Bloomberg 此前报道寻求 $500 亿估值（报道，未确认）。`[KNOWN，TechCrunch 全文已读，HIGH；估值 LOW]` — [TechCrunch 2026-11-17](https://techcrunch.com/2026/11/17/isomorphic-labs-raises-5b-as-it-looks-to-take-drug-candidates-to-clinical-trials/)
- `[COMPUTED]` 2026 年两轮合计 $71 亿；加 2025 年共 $77 亿。
- 合作方：Lilly、Novartis、J&J（2026-01）。TechCrunch 文中未给金额。2024-01 与 Lilly、Novartis 的首付（$4,500 万、$3,750 万）与标题上限（约 $17 亿、$12 亿）：凭记忆未核。已到账里程碑：未查到。
- 临床：未公布任何候选物，无登记试验；一个追踪页写截至 2026-11-13 ClinicalTrials.gov 上没有 Isomorphic 的研究。首次人体试验目标 2025 年底 → 2026 年底。12-23 检索仍无启动报道。`[KNOWN，二手，(摘)，MED]` — [Presenc](https://presenc.ai/research/isomorphic-labs-funding-and-clinical-trial-status-2026)；[Reuters 2026-01-20（本地档引）](https://www.reuters.com/business/healthcare-pharmaceuticals/google-backed-ai-drug-discovery-startup-isomorphic-labs-delays-clinical-trial-2026-01-20/)
- TechCrunch 文写 Demis Hassabis 已卸任 DeepMind 负责人、转任 DeepMind 董事长，专注药物发现。单一来源，未交叉核实。`[KNOWN，二手，LOW-MED]`

### Inferences
- `[COMPUTED]` Insilico 实现比例 3.08 ÷ 110 ≈ 2.8%。
- `[INFERRED，MED]` 外部融资 $71 亿之后，Alphabet 对 Isomorphic 的持股比例被稀释，但稀释到多少没有披露。对 GOOG 持有人来说，Isomorphic 的价值在报表里看不到单列数字，只能看到它所在分部的合并亏损。
- `[INFERRED，MED]` Isomorphic 账上外部资金量超过本笔记所有上市 AI 原生公司的现金之和（RXRX 7.5 + GENB 4.3 + IAM 4.6 + RLAY 8.5 + ABSI 1.7 + ABCL 7.9 + SDGR 3.7 + Insilico 5.8 ≈ $44 亿，另加晶泰约 $12 亿），而它还没有任何临床项目。
- `[INFERRED，HIGH]` 合作收入不稳定：GENB 旧合作收尾后收入下降，RXRX 单季收入过半来自一笔 $1,000 万里程碑，Insilico 上半年盈利来自首付确认。

### Gaps
- RXRX 与 Bayer、Merck KGaA 的累计到账：未查到。
- Isomorphic 并表方式、Alphabet 持股、各合作已到账金额：未查到。
- GENB 与 Amgen、Novartis 的累计到账：未核。
- IAM 与 Takeda、Bayer 的首付：未查到。
- Insilico–SK Biopharmaceuticals 的首付：未查到。

---

## 4. 2026-02 之后的关键事件：临床成败、裁员、砍管线、并购、退市

### Takeaway
2026 年这一类里最大的结构变化有三件：Simulations Plus 在 10-06 被 Altaris 以每股 $18.50 现金私有化并退市；Isomorphic 半年内两轮外部融资 $71 亿；Generate 和 Iambic 上市。临床面没有三期读数，二期及以前的读数多数为阳性或「中期」数据，最大的负面市场反应是 Absci 12-15 的脱发中期数据（当日收盘 −33%）。

### Cited Findings

**并购、上市、退市**

- **Simulations Plus（SLP）**：2026-06-15 签约、06-16 公告，被 Altaris 关联方收购；**2026-10-06 交割**，每股 $18.50 现金，交易额约 $3.75–3.77 亿；已从 Nasdaq 退市并启动终止 SEC 报告义务；将与 Altaris 旗下 Chemical Computing Group 合并。`[KNOWN，(摘)，HIGH]` — [SLP 交割 8-K](https://www.sec.gov/Archives/edgar/data/0001023459/000102345926000092/closingpr.htm)；[finviz 转载](https://finviz.com/news/399382/simulations-plus-announces-completion-of-acquisition-by-altaris)
- SLP 退市前最后一份季报（FY26 Q3，2026-07-09）：收入 $2,190 万（+7%），净利润 $360 万；软件收入持平于 $1,260 万，服务 +20%。`[KNOWN，(摘)，MED-HIGH]` — [Business Wire](https://www.businesswire.com/news/home/20260709321948/en)
- **Generate（GENB）** 2026-02-27 上市；**Iambic（IAM）** 2026-10-15 上市。BiopharmaTrend 的上市表（更新至 2026-10-15）在 2025–2026 年只列出这两家加 Insilico，未列待上市公司。`[KNOWN，二手，MED-HIGH]` — [BiopharmaTrend](https://www.biopharmatrend.com/artificial-intelligence/recent-ipos-among-ai-driven-platforms-for-drug-discovery-and-biotech-601/)
- 10-15 之后有没有新的同类 IPO：检索未发现。`[KNOWN，检索为空，MED]`
- **Certara**：2026-05-08 剥离法规与医学写作业务（列为终止经营，前九个月终止经营亏损 $3,700 万）；临时 CFO；11-02 新任首席产品官；CEO 未变。`[KNOWN，一手，HIGH]` — [Q3 8-K 附件](https://www.sec.gov/Archives/edgar/data/0001827090/000182709026000034/q32026earningsreleaseex99.htm)
- **Tempus**：2026-12-01 完成收购 Personalis（约 $6 亿现金 + 约 $9 亿股票，见本机 `tickers/TEM.md`）；约 12-09 推出肿瘤数据产品 Arc；约 12-02 Stifel 上调评级。`[KNOWN，二手标题，MED]` — [stockanalysis TEM](https://stockanalysis.com/stocks/tem/)
- **Schrödinger**：2026-09 把两个早期项目投入合资公司 Tectora；2026-11 以 €2,200 万收购 ENPICOM。`[KNOWN，二手标题，MED]` — [stockanalysis SDGR](https://stockanalysis.com/stocks/sdgr/)
- **Exscientia**：2024-11-20 并入 Recursion，EXAI 退市，换股比 0.7729；2025-03 奥地利业务售予 Alpha Biotechnology，Recursion 留 49%。后继主体是 RXRX。`[KNOWN，本地档引一手，HIGH]` — [Recursion 新闻稿](https://ir.recursion.com/news-releases/news-release-details/recursion-and-exscientia-two-leaders-ai-drug-discovery-space)
- Exscientia 带来的资产在 2026 年的状态：REC-617（CDK7，原 GTAEXS-617）和 REC-3565（MALT1）已不再内部推进、改找合作方；REC-4539（LSD1）仍内部推进。`[KNOWN，一手经转载，HIGH；资产出自 Exscientia 一项凭记忆未核]` — finviz 转载 Q3 新闻稿
- **BenevolentAI**：2025-03-13 从阿姆斯特丹泛欧交易所退市转为私人公司；英国子公司 2025 年报称已关闭实验室、停止主动药物发现。`[KNOWN，本地档引一手，HIGH]` — [公司 EGM 公告](https://www.benevolent.com/news-and-media/press-releases-and-in-media/egm-results-announcement/)

**临床读数（2026-02 之后）**

- Absci ABS-201 中期（12-15）：300 mg 组 26 周非毳毛毛发计数安慰剂校正 +30.6 根/cm²；到达 26 周的治疗组 7 人、安慰剂 2 人。当日收盘 −33.3%；摩根大通称意外于数据聚焦第 26 周而不是原定的第 13 周。`[KNOWN，本地档 + 二手标题，MED]` — [stockanalysis ABSI](https://stockanalysis.com/stocks/absi/)
- AbCellera ABCL635 二期顶线阳性；ABCL575 一期达到终点但公司不计划继续推进。`[KNOWN，本地档引一手，HIGH]` — [Q3 新闻稿](https://investors.abcellera.com/news/news-releases/2026/AbCellera-Reports-Q3-2026-Business-Results/default.aspx)
- Relay：2026-02 获突破性疗法认定；12-14 ASH 血管畸形中期数据，其后两日股价各涨约 15%。`[KNOWN，本地档 + 二手标题，MED]` — [stockanalysis RLAY](https://stockanalysis.com/stocks/rlay/)
- Recursion：11-02 REC-4881 与 REC-1245 数据；11-18 与 FDA 对齐三期设计。`[KNOWN，HIGH]`
- Iambic：ESMO 2026 IAM1363 数据（≥960 mg 部分缓解 36%，19/53）；12-17 IAM-C1 递交 IND。`[KNOWN，本地档引一手，HIGH]`
- zasocitinib：2026-06 头对头赢 deucravacitinib（本地档引 Takeda 资本市场日材料）；09-14 NDA 受理。`[KNOWN，HIGH]`

**裁员与砍管线**

- Recursion：2026 年现金运营费用指引从 <$3.90 亿下调到 <$3.75 亿（Q2 报告）；2027 指引 <$3.60 亿。`[KNOWN，(摘) + 一手经转载，MED-HIGH]`
- Recursion 裁员约 20%：搜索摘要把它写成 2026 年，但所链 STAT 与 BioSpace 报道的网址日期是 **2025-06**。按 2025 年事件处理；2026 年是否另有裁员：未查到。`[KNOWN，(摘)，日期存疑，LOW-MED]` — [Fierce Biotech](https://www.fiercebiotech.com/biotech/recursion-lays-20-staff-wake-pipeline-cutbacks)；[STAT 2025-06-13](https://www.statnews.com/2025/06/13/recursion-biotech-job-layoffs-workforce-stocks-developing-medicine/)
- Schrödinger：2025 年停止独立临床开发并裁员，目标年节省 $7,000 万；2026 年新增裁员未查到。`[KNOWN，二手，(摘)，MED]` — [Finsee](https://finsee.ai/earnings/sdgr/2026/q3/en/)
- Certara：Q3 重组费用 $300 万、前九个月 $710 万；新闻稿未提裁员。`[KNOWN，一手，HIGH]`
- Lantern Pharma（LTRN）：持续经营重大疑虑、CEO 11-15 辞职、Nasdaq 不合规通知（本地档）。`[KNOWN，本地档引一手，HIGH]`

### Inferences
- `[INFERRED，MED]` 工具商一侧在收缩为私有资产：SLP 以约 $3.77 亿被收购，低于多数 AI 原生公司的市值。卖软件有利润，但市场给的规模很小。
- `[INFERRED，MED]` Absci 的反应说明小样本中期数据（7 对 2）在这个板块里会被重罚，即使方向为正。

### Gaps
- 2026-10-15 之后的新上市：只做了一次检索，不能排除遗漏（尤其港股 18A / 18C 章节的中国 AI 制药公司）。
- 剂泰、英飞智药、望石等是否上市：未查。
- Recursion 2026 年是否有新一轮裁员：未查到。
- IAM 12-22 下跌 13.6% 的原因：未查到。
- Valo Health、insitro、Chai、Owkin 等未上市公司的 2026 状态：未查。

---

## 5. 历史失败记录：2023–2026 年 AI 设计分子的临床失败清单；成功率综述

### Takeaway
能点名的失败案例集中在第一代公司：BenevolentAI、Exscientia、Recursion 的早期分子，以及 Schrödinger 的一个一期项目。最新的统计（Oliver Wyman，数据截至 2026-06）给出 AI 原生公司项目一期推进率 74%、二期 45%，高于行业基准的 52% 和 29%，但作者自己写明二期样本「明显有限」，且基准的时期和总体都不同。没有三期数据。

### Cited Findings

**失败、终止、降级清单**

| 时间 | 公司 | 分子 / 适应症 | 结果 | 来源与标签 |
|---|---|---|---|---|
| 2023-04-05 | BenevolentAI | BEN-2293，特应性皮炎，二期 | 两个主要终点（EASI、NRS）均未达统计显著；随后大幅裁员（一篇综述写约 30%） | [MDPI 综述](https://www.mdpi.com/1424-8247/19/6/916)；(摘) `[KNOWN，二手，MED-HIGH]` |
| 2023–2024 | Exscientia | EXS-21546（A2A 拮抗剂） | 在竞品数据显示有效性有限后停止 | MDPI 综述（未点分子名；分子名凭记忆） `[KNOWN，二手，MED]` |
| 约 2022 | Exscientia / Sumitomo | DSP-1181，强迫症 | 一期后终止 | MDPI 综述 `[KNOWN，二手，MED；年份凭记忆未核]` |
| 2024–2025 | Recursion | REC-994，脑海绵状血管畸形，二期 SYCAMORE | 一处来源写 2024-11 未达主要疗效终点；另一处写 2025-05 长期数据不支持早期趋势后停止。两处口径不一 | (摘)；MDPI 综述 `[KNOWN，二手冲突，MED]` |
| 2025-04 | Recursion | REC-2282，NF2，二/三期 POPLAR | 数据模棱两可 | (摘) `[KNOWN，二手，LOW-MED]`；随后终止：凭记忆未核 |
| 2025-05 | Recursion | REC-3964（艰难梭菌）等 | 管线清理中砍掉：凭记忆未核 | 凭记忆未核 `[LOW-MED]` |
| 2025-08 | Schrödinger | SGR-2921（CDC7），AML，一期 | 因患者死亡终止 | 本地档 `[KNOWN，HIGH]` |
| 2025 | Schrödinger | 全部自有临床前项目 | 不再独立推进临床 | [2025 年报](https://www.sec.gov/Archives/edgar/data/1490978/000149097826000030/schrodingerformars2026.pdf)（本地档引） `[KNOWN，HIGH]` |
| 2026 | Recursion | REC-617（CDK7）、REC-3565（MALT1） | 不再内部推进，找合作方 | finviz 转载 Q3 新闻稿 `[KNOWN，HIGH]` |
| 2026 | AbCellera | ABCL575（OX40L） | 一期达标但不再推进 | 本地档引 Q3 新闻稿 `[KNOWN，HIGH]` |
| 2025–2026 | Absci | ABS-101（TL1A） | 不再自己做后期 | 本地档 `[KNOWN，MED-HIGH]` |
| 2024 | Verge Genomics | VRG50635，ALS，二期 | 失败：凭记忆未核 | 凭记忆未核 `[LOW-MED]` |
| 2024 | Deep Genomics | — | 被报道战略调整并考虑出售，未点名失败分子 | MDPI 综述 `[KNOWN，二手，MED]` |
| 2025-03 | BenevolentAI | 公司层面 | 退市、关实验室、停止主动药物发现 | 见第 4 节 `[KNOWN，HIGH]` |

- 上表中「降级 / 找合作方」不等于临床失败，放在一起是因为它们同样意味着平台产出的分子没有被原公司继续投钱。

**成功率统计**

- Oliver Wyman（2026-10-28 发布，数据截至 2026-06，全文已读）：识别出 AI 原生公司的一期项目 118 个（66 个进行中）、二期 46 个（约一半进行中）；一期推进率 74%（按完成口径 81%），二期 45%（按完成口径 55%）；AI 发现分子约占临床管线 1–2%；无三期数据。`[KNOWN，二手研究，MED]` — [Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)
- 同文的对照基准是 BIO 2011–2020 年全行业数据（一期 52%、二期 29%）。文内一期 AI 数字有 74% 和 76% 两个写法，未解释。作者写明二期样本「明显有限」，并用「AI 原生公司」作为 AI 资产的代理。`[KNOWN，MED]` — 同上
- 更早的分析（Drug Discovery Today 2024，BCG 团队）：一期成功率 80–90%，二期约 40%，二期只基于 10 个已结束的分子、4 个成功。`[KNOWN，(摘)，MED]` — [BCG](https://www.bcg.com/publications/2025/how-successful-are-ai-discovered-drugs-in-clinical-trials)
- MDPI 综述：AI 辅助项目的获批概率仍在行业基线约 8–12% 之内；约 90% 进入临床的候选物到不了获批，与传统流失率大致相当。`[KNOWN，二手，MED]` — [MDPI](https://www.mdpi.com/1424-8247/19/6/916)
- 另有一处摘要提到 Cancer Treatment Reviews 的分析给出二期成功率 19.5%，与上面的 40–45% 不一致，原文未读，口径未核。`[KNOWN，(摘)，LOW]`

### Inferences
- `[INFERRED，MED]` 一期成功率高与「AI 更会设计可成药的分子」相容，也与「这些公司多选已验证靶点、且一期主要看安全性」相容。现有数据分不开这两种解释。
- `[INFERRED，MED]` 二期 45% 对 29% 的差距建立在约 23 个已有结果的项目上，且「推进」不等于「达到疗效终点」（公司可以带着模糊数据推进）。REC-2282 就是带着模糊数据的例子。
- `[INFERRED，post-hoc，MED]` 失败清单里的公司后来的走向是合并、退市或放弃自研（Exscientia、BenevolentAI、Schrödinger）。这是事后归纳，不构成对现存公司的预测。

### Gaps
- Nature Reviews Drug Discovery 上关于 AI 分子临床成功率的综述：本次没有读到原文，未查到。
- 2026 年内的二期主要终点失败案例：检索没有找到点名的案例。这可能是真的没有，也可能是检索不足。
- MDPI 综述的表 4（临床数据表）：抓取结果只覆盖前 10 万字符，表格内容未读到。
- REC-994 的确切时间线：两处二手来源冲突，一手公告未读。
- Valo Health、Insitro、Atomwise、Verge 等未上市公司的临床结果：未系统查。

---

## 6. 这一类里哪几家的失败风险相对低，依据是什么

### Takeaway
「失败风险」至少有三种，答案各不相同。**资金断裂风险**最低的是自己有正经营现金流的 Certara，以及现金相对消耗很厚的 Relay、AbCellera、晶泰。**单一临床读数风险**最低的是不靠自己管线的 Certara、Tempus 和以授权为主的 Insilico。**科学风险**方面，靶点已被验证的 GB-0895 和 zovegalisib 低于新靶点的 rentosertib，但 Generate 的钱撑不到读数。没有一家同时在三项上都低。下面只列事实对照，不作排序推荐。

### Cited Findings

以下每一项都引自前五节已标来源的数字。

| 维度 | 事实 | 涉及公司 |
|---|---|---|
| 经营现金流为正 | CERT Q3 +$3,070 万；Insilico H1 +$7,900 万；ABCL 前九个月 +$1,930 万 | CERT、3696.HK、ABCL |
| 跑道长于 10 个季度（按第 2 节算式的保守口径） | RLAY 10.4–13.6 季；ABCL 约 19 季；IAM 约 11.8 季；晶泰约 77 季 | RLAY、ABCL、IAM、2228.HK |
| 跑道短于最关键读数 | GENB：5.4–8.2 季，三期主要完成日 2028-12 | GENB |
| 跑道短于 8 个季度 | ABSI 约 6.3 季；SDGR 按第三方 Q3 推算 7.8 季 | ABSI、SDGR |
| 已有三期资产 | RLAY、GENB、Insilico | 同左 |
| 三期靶点已被上市药验证 | GB-0895（TSLP，Tezspire）；zovegalisib（PI3Kα，同通路已有获批药：凭记忆未核） | GENB、RLAY |
| 三期靶点为新靶点 | rentosertib（TNIK） | Insilico |
| 监管认定 | zovegalisib 获突破性疗法认定（2026-02） | RLAY |
| 最前资产非平台设计 | REC-4881 原为 Takeda 分子 | RXRX |
| 无自有临床管线 | CERT、TEM；SDGR 已退出独立临床 | 同左 |
| 有债务 | CERT 债务约 $2.91 亿；TEM 可转债约 $13.5 亿加并购新增贷款 | CERT、TEM |
| 2026 年已发生负面事件 | ABSI 数据日 −33%；RXRX 两个项目转为找合作方；LTRN 持续经营疑虑 | ABSI、RXRX、LTRN |
| 已退出公开市场 | SLP（私有化）、BenevolentAI（退市）、Exscientia（被并） | — |
| 无法单独投资 | Isomorphic（Alphabet「其他业务」内，无单列数字，无临床项目） | GOOG |

- Tempus 的自有风险不在临床而在现金与并购：前九个月经营现金流 −$7,160 万，owner earnings 为负，刚用约 $6 亿现金加新增借款买入亏损业务（见本机 `tickers/TEM.md`，该档判决为「不懂，过」，本笔记不改动它）。`[KNOWN，本机档案引一手，HIGH]`
- Certara 收入增长慢：2026 全年指引 +2% 到 +3%，服务收入下降 2%，软件 +11%。`[KNOWN，一手，HIGH]` — [Q3 8-K 附件](https://www.sec.gov/Archives/edgar/data/0001827090/000182709026000034/q32026earningsreleaseex99.htm)

### Inferences
- `[INFERRED，MED]` 按「公司三年内不会因为没钱而被迫稀释或关门」这一条，事实支持度最高的是 CERT（自己造血）、RLAY、ABCL（现金厚）、晶泰（现金极厚）。这只是资金面，不涉及回报。
- `[INFERRED，MED]` 按「不依赖单一临床读数」这一条：CERT、TEM 没有管线；Insilico 有 10 个临床项目且靠授权回款；RXRX 有 5 个内部项目加两个大合作。RLAY、GENB、ABSI、IAM 的价值集中在一到两个分子上。
- `[INFERRED，MED]` Relay 的资金风险低、阶段最后期，但它的市值（$56 亿）也最高，且故事已是「一家后期肿瘤药公司」，和 AI 的关系最远。风险低的那一部分恰好不是「AI 原生」带来的。
- `[INFERRED，MED]` Insilico 的上半年盈利依赖首付确认时点，下半年没有披露；股价从 52 周高点 HK$80.90 到 HK$30.38，原因未查。「已盈利」这一条的置信度应封顶 MED。
- `[INFERRED，LOW-MED]` 晶泰的低资金风险和「AI 制药成功」关系不大：收入里服务占比高，临床资产权益多在合作方，12 月新闻里还有给石墨电极厂部署模型的非医药业务。
- `[INFERRED，HIGH]` 历史基率仍然适用：进入临床的候选物约九成到不了获批，现有统计没有显示 AI 改变了后期成功率。「相对低」只是同类内部的比较，不是绝对意义上的低。

### Gaps
- 每家的稀释历史与全摊薄股本没有核，资金风险低不等于每股风险低。
- 没有按 `valuation-assumptions` 流程做任何估值，本节不含「便宜或贵」的结论。
- ReDiscover-2 的读数日期、Insilico 下半年现金、晶泰资本开支三项缺失，直接影响上表里对应公司的判断。
- 组合里没有的名字若要问「能不能买」，按项目规则应先派 `value-investor` 出判决；本笔记没有做这一步。

---

## 附：本机已有资料中已过时或需更正之处

**`research_notes/量子安全与AI医药股票/ai_pharma.md`（调研日 12-21）**

1. **SLP**：该档写「CERT、SLP 卖建模软件……2026 财务仍未核」，把 SLP 当作仍上市。实际 2026-10-06 已被 Altaris 私有化退市。
2. **Isomorphic**：该档只写「未上市、推迟首次临床」，缺 2026-05 的 $21 亿和 2026-11-17 的 $50 亿两轮融资。
3. **价格**：全部停在 12-18。12-22 收盘：RXRX $3.25 → $2.96；GENB $12.41 → $12.25；IAM $24.58 → $20.35；SDGR $24.43 → $24.81；ABSI $8.94 → $8.45；ABCL $11.71 → $11.25；RLAY $25.01 → $25.51；Insilico HK$32.38 → HK$30.38（12-23 盘中）；晶泰 HK$4.810 → HK$5.23（12-23 盘中）。
4. **Insilico 股本**：5.7584 亿 → 5.8469 亿（原因未查）。
5. **RXRX 10 月增发**：该档写「约 $2 亿」，一手口径是净额约 $1.872 亿，完成日 10-16。
6. **ABSI 子宫内膜异位症二期时间**：该档标为两处冲突；本次检索 Q3 口径为 2027 年中。
7. **CERT**：该档写「未核」；本笔记已补 Q3 一手数字。
8. **BiopharmaTrend 表里写 Tempus–Personalis「预计 Q4 末或 2027 初交割」**：已于 12-01 交割。
9. 该档缺 Insilico–SK Biopharmaceuticals（2026-06，标题 $25 亿）和 RXRX 累计到账数字（Sanofi $1.44 亿、Roche/Genentech $2.16 亿）。
10. 该档缺各家季度现金消耗与跑道算式。

**`tickers/TEM.md`（last_updated 2026-12-01，正文补到 12-07）**

1. 价格停在 11-30 的 $59.87；12-22 收盘 $68.27，市值约 $124.5 亿（二手）。
2. 缺：约 11-26 与 AstraZeneca 肿瘤合作续约五年；约 12-09 推出数据产品 Arc；约 12-02 Stifel 上调评级。金额与条款均未查到。
3. 股本：stockanalysis 显示 1.8240 亿股，是否已含 Personalis 交割新发股份未核；该档粗算稀释 8–9% 仍未对上一手。
4. 判决与改判条件不受本笔记影响，未改动该文件。
