# 检测养数据：Tempus AI 的真实生意

> 截至 2026-12-07。综合 `research_notes/Tempus AI 业务拆解/` 四份笔记，没有新增检索。
> **标签约定**：沿用本仓库 `tickers/` 的用法——`[KNOWN]` = 有出处的事实（不是凭训练记忆；凭记忆的会单独写「训练记忆」）；`[COMPUTED]` = 本文计算；`[INFERRED]` = 推断；`[GUESS]` = 没有依据；`[FRAME]` = 公司叙事框架。置信度用 HIGH / MED / LOW。**一手** = SEC 文件、CMS、公司公告原文；**二手** = 电话会转录、媒体、聚合站。
> 本文不给买卖建议或目标价，也不重新出判决。

**一段话回答。** Tempus 主要靠**给癌症病人做基因检测**收钱：医生下单，Tempus 的实验室测序、出报告，再向 Medicare 和商业保险收报销款。这块（Diagnostics）约占收入 3/4，毛利率约 62%。约 1/4 的收入来自**把检测过程中积累的「测序 + 临床记录 + 影像」去标识化数据授权给药企**（Data and applications，其中主要是 Insights），毛利率约 71%。「AI」在收入里几乎看不见：纯软件收入 2025 年只占 1.6%，收购来的 Paige 收入「不重大」。它还在亏损，原因有三层。第一，检测的单次回款低，并且只有约一半的检测最终收到钱。第二，公司把增量毛利的大约 2/3 投回去扩张，股权激励每季度约 $5,000 万。第三，它在**借钱和发股买增长**，最近一笔是 12 月并表的 Personalis，这家公司每做一次复发监测（MRD）检测都亏钱。按「经营现金流 − 资本开支 − 股权激励」算，2026 年前 9 个月的 owner earnings 是 **−$2.63 亿**。真正被数字证明的只有「检测 → 数据 → 药企付费」这一段，而药企付费里约四分之一来自 CEO 自己任执行董事长的关联公司 Pathos。`[COMPUTED/INFERRED, MED-HIGH]`

## 收入的四分之三是报销驱动的检测，增长已从并购转向肿瘤检测量

公司只有**一个 GAAP 报告分部**，CODM 看的是合并净亏损；「检测 / 数据」两条线的毛利是用收入减各自成本算出来的，不是分部损益 `[KNOWN, 一手, HIGH]` ([10-Q R11](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R11.htm))。FY2025 收入 **$12.72 亿（+83%）**，其中检测 $9.55 亿、数据与应用 $3.16 亿 ([FY2025 8-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066931/tem-ex99_1.htm))。+83% 主要是 2025-02 并表 Ambry 遗传病检测带来的：检测线 +111.5%，Q4'25 剔除 Ambry 后的有机增速是 33.5%（有机增速为二手）`[KNOWN, 一手/二手, HIGH]`。

| 百万美元 | FY2024 | FY2025 | Q3'26 | 9M'26 | 9M'25 |
|---|---|---|---|---|---|
| 总收入 | 693.4 | 1,271.8 | 411.5（+23%） | 1,142.1 | 904.6 |
| 检测 Diagnostics | 451.7 | 955.4 | 303.5（+20%） | 853.9 | 688.5 |
| — 其中肿瘤（二手） | — | — | 172.6（+28%） | — | — |
| — 其中遗传病（主要是 Ambry，二手） | — | — | 111.3（+3%） | — | — |
| 数据与应用 | 241.6 | 316.4 | 108.1（+33%） | 288.2 | 216.1 |
| — Insights（数据授权） | — | — | 88.9（+29%） | 237.9（+35%） | 175.7 |
| — Trials | — | — | 9.6 | 28.5 | 28.7 |
| — Next | — | — | 9.6 | 21.6 | 11.6 |
| 检测毛利率 | 46.1% | 59.6% | 62.4% | 62.1% | 58.9% |
| 数据毛利率 | 71.5% | 72.3% | 71.5% | 71.0% | 71.7% |

来源：[FY2025 8-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066931/tem-ex99_1.htm)、[Q3'26 10-Q](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442624/tem-20260930.htm)、[10-Q R13 收入附注](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R13.htm)、[Q3'26 8-K](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442619/tem-ex99_1.htm)（一手）；肿瘤与遗传病的拆分来自 [GuruFocus 电话会摘要](https://www.gurufocus.com/news/9163848/tempus-ai-inc-tem-q3-2026-earnings-call-highlights-revenue-jumps-23-to-4115-million-as-tempus-ai-inc-tem-raises-fullyear-guidance-on-surging-oncology-and-data-demand)（二手）。肿瘤加遗传病是 $283.9M，比检测线少约 $19.6M，这部分（推测含 MRD 等）的构成未查到。`[COMPUTED, MED]`

Ambry 并表满一年后只剩 **+3%**。Q3 收入增量 $77.3M 中，肿瘤约贡献 49%，Insights 约 26%，遗传病只有约 4% `[COMPUTED, MED；肿瘤和遗传病的金额为二手]`。检测毛利率从 46% 升到 62%，有相当一部分来自并入毛利更高的 Ambry 以及 ADLT 定价，不能都算成内生效率提升 `[INFERRED, MED]`。2026 年指引是收入 **$16.0–16.05 亿**、调整后 EBITDA 约 **$6,500 万**，两者都不含 Personalis ([Q3'26 8-K](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442619/tem-ex99_1.htm))。`[KNOWN, 一手, HIGH]`

产品方面，FDA 批准过的只有两项：**xT CDx**（组织 DNA，648 个基因，2023 年 PMA，有 ADLT 定价）和 **xR IVD**（RNA，2025-09 获 510(k) 许可）。xE、xF/xF+（液体活检）、xM（不需要肿瘤组织的 MRD）、xG 和 Ambry 的 CancerNext 等，多数以实验室自建检测（LDT）形式销售 ([FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm))。FDA 的 LDT 规则已被法院撤销，这项监管风险暂时解除（10-K 原文）`[KNOWN, 一手, HIGH]`。2026-05 xT CDx 获批 tumor-only 适应症，2027 年起整个组织 DNA 检测组合可以按 ADLT 价格收费 ([Barchart 转载新闻稿](https://www.barchart.com/story/news/2198608/tempus-receives-fda-approval-for-tumor-only-xt-cdx-enabling-migration-of-its-entire-dna-solid-tumor-portfolio))。这是 2026 年对单价影响最大的单一事件 `[KNOWN, 一手, HIGH]`。

## 单次检测约 $1,600–1,740，但只有约一半检测收到了钱

**这是判决卡住的第一个问题：单次检测价格与报销结构。** FY2025 10-K 里其实有一组汇总数字，11/17 判决时没有读到。肿瘤 NGS 的平均报销 2023 年约 $1,450，2024 年约 $1,510，**2025 年约 $1,600**。遗传病 NGS（备考口径）2024 年约 $760，2025 年约 $770。2023-01 至 2024-12 做的检测里，截至 2025 年底**只有约 55% 的肿瘤检测、约 50% 的遗传病检测收到了付款**。2025 年检测量中 Medicare 占比：肿瘤 26%，遗传病 10%。商业保险付款方集中，而且多数没有和 Tempus 签网内合同 ([FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm))。`[KNOWN, 一手, HIGH]` 收入按**期望值法**估计可变对价，依据是历史回款经验，付款方的付款周期是 30–120 天 ([R13](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R13.htm))。所以利润表上的收入是「预计能收回的钱」，不是开票金额 `[KNOWN, 一手, HIGH]`。合同资产从 2025 年底的 $8.1M 升到 2026-09-30 的 **$40.5M**，增长 5 倍。已确认收入里尚未开票或收现的部分在变大，需要盯后续回款 `[INFERRED, LOW]`。

**冲突一：$1,600 还是 $1,720–1,740？** 两个数都保留。10-K 的 $1,600 是一手数字，指 2025 全年的「平均报销」。电话会上 CEO 说「current ASP sits at around $17.40… $17.20」（转录稿把小数点放错了），即 Q4'25 约 $1,740、Q1'26 约 $1,720，Q1 下降主要是低价的 MRD 拉低了平均数 ([Fool Q1 转录](https://www.fool.com/earnings/call-transcripts/2026/05/05/tempus-ai-tem-q1-2026-earnings-transcript/)、[Yahoo 摘要](https://finance.yahoo.com/sectors/healthcare/articles/tempus-ai-inc-q1-2026-002146705.html)，二手)。可能的口径差有三种。(1) 全年平均和季度末的运行值不同：2023→2025 每年涨约 $50–90，2025 年末高于全年平均说得通。(2)「报销」和「ASP」的定义不同：ASP 可能是每次检测确认的收入，报销可能只算收到钱的检测。(3) 两者的产品组合不同。笔记没有给出任何一种口径的定义，这个差异**不能被现有材料消掉** `[INFERRED, LOW-MED]`。不管哪个口径，结合约 55% 的收款率，「每做一次检测最终落袋多少现金」仍然**不知道**。

单价走势对 Tempus 不利。Q3 肿瘤收入 +28%，检测量 +32%，隐含每次检测收入同比约 **−3%** `[COMPUTED, MED；收入为二手]`。同期 Caris 收入 +27%、病例数 +21%，每例收入在上升 ([Caris 8-K](https://www.sec.gov/Archives/edgar/data/0002019410/000201941026000067/cai_ex99-1.htm))。可能的原因是 MRD 和液体活检这类低单价检测的占比在上升 `[INFERRED, MED]`。2027 年的反转靠监管，不靠经营：CFO 说 tumor-only xT 的新价格 2027-01-01 生效，带来约 **$8,000 万**的肿瘤 ASP 提升，xF 完成 FDA 流程后还会有「更大幅度」的提升 ([GuruFocus](https://www.gurufocus.com/news/9163848/tempus-ai-inc-tem-q3-2026-earnings-call-highlights-revenue-jumps-23-to-4115-million-as-tempus-ai-inc-tem-raises-fullyear-guidance-on-surging-oncology-and-data-demand)，二手)。按约 40 万次/年算，每次约 +$200，相当于 Q1 时说的「未来一两年约 $500」的一部分 `[COMPUTED, LOW]`。xT CDx 的 ADLT 初始价是 $4,500，2025-04 起改按商保支付的加权中位数定价 ([CMS ADLT 清单](https://cms.gov/files/document/advanced-diagnostic-laboratory-tests-under-medicare-clfs.pdf))，现行价格未查到。PAMA 规定 2027 年起单个检测价格年降幅不超过 15% ([CMS transmittal](https://www.cms.gov/files/document/r13884cp.pdf)，只读了搜索摘要)。`[KNOWN, 一手, MED]` MRD 仍然每单亏毛利。管理层原话是「If we were to 10x our MRD volume tomorrow, our cash burn would go up a lot」，并预计 2027 年中可能转正 ([Fool](https://www.fool.com/earnings/call-transcripts/2026/05/05/tempus-ai-tem-q1-2026-earnings-transcript/)，二手)。`[KNOWN, 二手, MED]`

## 数据业务是唯一像护城河的东西，但四分之一来自关联方

**这是判决卡住的第二个问题：剩余合同价值与留存。** 公司口径：FY2025 末「剩余合同总价值（TCV）」**超过 $11 亿**，其中约 $3 亿是客户可选的增购。TCV 的定义**假设所有期权和选择性加购都会行使，且不提前终止**。净收入留存率（NRR）**126%**，只统计 Insights 客户群。合作方覆盖 20 大药企中的 19 家 ([FY2025 8-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066931/tem-ex99_1.htm)、[10-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm))。`[KNOWN, 一手, HIGH]` 更保守的 GAAP 口径是**剩余履约义务（RPO）$5.14 亿**（2026-09-30）：44% 在 12 个月内确认，29% 在第二年，14% 在第三年，13% 在第四年及以后 ([R13](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R13.htm))。`[KNOWN, 一手, HIGH]` 12 个月内可确认的约 $226M，而数据业务的年化收入约 $432M（Q3×4）。也就是说，下一年约一半的数据收入还要靠续约和新签 `[COMPUTED, MED]`。2026 年任何一个季度都没有更新 TCV 或 NRR，只有签约额：Q2 新签约约 $2 亿，年初到 Q3 累计超过 $5.5 亿 ([Q3'26 8-K](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442619/tem-ex99_1.htm))。`[KNOWN, 一手, HIGH]`

客户集中。2025 年前三大客户贡献 $1.327 亿，占数据业务 42%、总收入 10% ([10-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm))。`[KNOWN, 一手, HIGH]` 大合同的情况如下。AstraZeneca 原合同最低 $2.2 亿、最高可到 $3.2 亿，期限到 2028 年。11-18 续签的 MSA 把 2027–2031 年的承诺定为 $2 亿，每年至少 $3,200 万，但 **AZ 可以随时无理由终止** ([8-K 2026-11-18](https://www.sec.gov/Archives/edgar/data/1717115/000119312526466240/d138111d8k.htm))。BMS 10 月直接签了 5 年 $1.375 亿，提前 12 个月通知并支付终止费即可解约 ([R27](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R27.htm))。`[KNOWN, 一手, HIGH]` 所以 TCV 里的「合同」很大一部分是**可终止的框架协议**，不是不可撤销的承诺 `[INFERRED, MED]`。

**关联方 Pathos 是最大的单一数据客户。** Q3'26 贡献 $22.1M，占数据业务 **20.4%**、占 Insights 24.8%；9M'26 贡献 $65.7M，占 Insights **27.6%** ([R26](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R26.htm))。`[COMPUTED, 一手输入, HIGH]` 剔除 Pathos 后，9M Insights 仍然增长约 **+28%**（$172.2M 对比 $134.3M）。这是对「外部药企真的在付钱」最干净的证据 `[COMPUTED, MED；假设 Pathos 收入全部记在 Insights]`。另一家关联方 SB Tempus（和软银的合资公司）一次性授权的 ¥75 亿已在 2026-03 确认完，Q3 收入从 $6.3M 降到 **0** ([Q3'26 10-Q](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442624/tem-20260930.htm))。`[KNOWN, 一手, HIGH]`

**冲突三：数据库到底多大？** 10-K 写的是超过 **860 万份**去标识化病人记录，其中超过 150 万份有配对的临床和基因数据，超过 36 万份有全转录组数据 ([10-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm))。2026-01 官网写「所有产品与服务合计超过 **4,500 万份**」([tempus.com](https://www.tempus.com/content/article/ai-enabled-data-abstraction-transforms-tempus-data/))。Q3 电话会说「约 **5,000 万**病人，其中 80% 以上不是肿瘤病人」([TradingKey 转录](https://www.tradingkey.com/news/transcripts/262264772-)，二手，有乱码)。`[KNOWN, 一手/二手, HIGH]` 最可能的解释是：860 万是整理好、可以授权的记录，4,500 万到 5,000 万还包括 ECG、遗传病检测和医院连接等来源的原始记录。来源本身没有这样说明 `[INFERRED, MED]`。对估值真正重要的是 **150 万份配对的临床加基因记录**，不是 5,000 万这个标题数字 `[INFERRED, MED]`。

## AI 在收入表上几乎不存在，Paige 收入「不重大」

**这是判决卡住的第三个问题。** 10-K 披露的 Applications（AI 软件）收入：2023 年 $550 万，2024 年 $1,240 万，2025 年 **$2,020 万，占总收入 1.6%**，比 2024 年的 1.8% 还低 ([10-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm))。`[KNOWN, 一手, HIGH]` 2026 年 10-Q 把数据业务拆成 Insights、Trials 和 Next 三条线，Q3 的 Next 是 $9.6M。它可能就是改了名的 Applications，但笔记没有证实 `[INFERRED, LOW]`。Paige 2025-08-22 交割，10-Q 只说收购后的收入「immaterial」、当期净亏损 $2.4M，此后**没有单独披露收入** ([R14](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R14.htm))。`[KNOWN, 一手, HIGH]` 在卖的 Paige 产品里，只有 Prostate Detect 获 FDA 授权用于临床。2026-01 上市的 Paige Predict 仅限研究用 ([Business Wire](https://www.businesswire.com/news/home/20260121403553/en/Tempus-Announces-the-Launch-of-Paige-Predict))。`[KNOWN, 一手, HIGH]`

**冲突四：Paige 到底花了多少钱？** Fierce Healthcare 报 **$8,125 万** ([Fierce](https://www.fiercehealthcare.com/medtech/tempus-claims-ai-pathology-developer-paige-81m-deal)，二手，收购宣布时)。10-Q 记的是 **$1.015 亿**（现金 $300 万 + 1,256,977 股 A 类股，股票作价 $9,850 万）([R14](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R14.htm)，一手)。另外 Tempus 还承担了 Paige 对 Microsoft Azure 的 **$3,950 万**超额采购承诺 ([10-Q](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442624/tem-20260930.htm))。`[KNOWN, HIGH]` 两个数字的差异最可能来自股价口径：$81.25M 扣掉 $3M 现金，隐含每股约 $62，而 10-Q 的股票作价隐含每股约 $78。即宣布时的标题金额与 GAAP 按交割日股价计量的公允价值不同。笔记没有直接证实这一点 `[COMPUTED/INFERRED, LOW]`。管理层笔记里的「每股 $80.52」和 $9,850 万 ÷ 股数算出的 $78.36 也有小差异，未核 `[COMPUTED, LOW]`。如果把 Azure 承诺也算作对价，Paige 的经济成本约 $1.4 亿 `[COMPUTED, MED]`。

## 医生为什么不换供应商：没有独立证据

**这是判决卡住的第四个问题，现有材料仍然答不了。** 纸面上的「锁定」机制有以下几项。EHR 集成：已完成 24 个以上 Epic 集成 ([Tempus 白皮书](https://media.tempus.com/Tempus_Onco_Connectivity_White_Paper_2125423a53/Tempus_Onco_Connectivity_White_Paper_2125423a53.pdf))。接入面：约 700 个数据连接，覆盖超过 55% 的美国肿瘤医生和超过 65% 的学术医疗中心 ([10-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm))。另有嵌入 EHR 的 Tempus One AI 助手、TIME 临床试验匹配（签约超过 1,400 个试验）、FDA 加 ADLT 的报销壁垒，以及并表 Personalis 之后「CGP → 治疗选择 → MRD 监测」的一站式服务。`[KNOWN, 一手, HIGH]` 反方的事实同样硬。Caris 约 60% 的病例也是电子下单，有 5,550 多名常规下单医生 ([Caris S-1/A](https://www.sec.gov/Archives/edgar/data/2019410/000110465925057593/tm2415719-16_s1a.htm))，所以 EHR 集成是**行业标配**。CGP 检测逐单下单，换供应商的成本主要是 EHR 订单集和医生习惯。检测价格由 CMS 设定，各家没有定价权 `[INFERRED, MED]`。

份额同样没有可信数字。唯一的定量线索是一篇用 ChatGPT agent 做的个人 CMS 数据分析，称 Tempus 和 Caris 合计占美国实体瘤 NGS 量的 60–65% ([OncoDaily 转载](https://oncodaily.com/voices/foundation-medicine-352091)，三手，方法未披露)。`[KNOWN, 三手, LOW]` 能确定的是增速：Tempus 肿瘤检测量 +32%，Caris 病例数 +21%，Foundation Medicine（罗氏）据称在失血。按收入算，Tempus 肿瘤检测单季约 $1.73 亿，**可能小于** Caris 单季 $2.75 亿 `[INFERRED, MED]`。量增速领先说明 Tempus 当下在拿份额，但没有任何数据说明这些份额拿到手以后会留下来 `[INFERRED, MED]`。MRD 是追赶者：Natera 单季约 31.6 万次 ([Natera 8-K](https://www.sec.gov/Archives/edgar/data/0001604821/000160482126000032/ntra-20260930xex992.htm))，Tempus 约 1.2 万次，加上 Personalis 也只有 Natera 的约 4–8%，而且两者的量可能重复计算 `[COMPUTED, MED]`。

## Owner earnings 三年都在 −$2.6 亿以下

**这是判决卡住的第五个问题。** 口径是 owner earnings = 经营现金流 − 购置固定资产 − 资本化软件 − 股权激励。

| 百万美元 | FY2024 | FY2025 | 9M'26 |
|---|---|---|---|
| 经营现金流 | −189.0 | −218.1 | −71.6 |
| 购置固定资产 | −22.1 | −21.0 | −23.7 |
| 资本化软件 | 0 | −6.2 | −12.3 |
| 自由现金流 | −211.1 | −245.3 | −107.6 |
| 股权激励（现金流量表） | 534.1 | 124.7 | 154.9 |
| **Owner earnings** | **−745.2**（含 IPO 一次性 RSU） | **−370.0** | **−262.5**（年化约 −350） |

原始数据来自 [XBRL OCF](https://data.sec.gov/api/xbrl/companyconcept/CIK0001717115/us-gaap/NetCashProvidedByUsedInOperatingActivities.json)、[XBRL SBC](https://data.sec.gov/api/xbrl/companyconcept/CIK0001717115/us-gaap/ShareBasedCompensation.json) 和 [Q3'26 10-Q](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442624/tem-20260930.htm)（一手），差额为本文计算。`[COMPUTED, HIGH]`

单季看确实在改善：2026 年 Q1、Q2、Q3 的经营现金流分别是 −73.3、−7.5、**+9.2**，Q3 调整后 EBITDA 是 +$25.6M。但 Q3 的股权激励有 $48.1M，单季 owner earnings 仍然约 **−$51M** `[COMPUTED, MED]`。两个因素让「好转」打折扣。第一，股权激励在翻倍：9M'26 是 $1.549 亿，9M'25 是 $7,941 万。第二，9M'26 的净亏损里含 **$1.089 亿**有价证券的公允价值收益，扣除后约 −$2.44 亿，并没有比 9M'25 的 −$1.91 亿收窄 ([10-Q](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442624/tem-20260930.htm))。`[COMPUTED, 一手输入, MED]` Pathos 的结算方式也会让现金低于收入：2025 Q2 单季经营现金流 +44.2，和 Pathos 2025-04 预付的 $5,000 万时间吻合 `[INFERRED, MED]`。

并表 Personalis 会让这个数更差。Personalis Q3 单季经营亏损约 $3,550 万，年化约 $1.42 亿，是 Tempus 2026 年全年 EBITDA 指引的 **2.2 倍** ([Personalis Q3 新闻稿转载](https://www.financialcontent.com/article/bizwire-2026-11-4-personalis-reports-third-quarter-results)，二手)。`[COMPUTED, LOW-MED]` 管理层只说这笔收购「initially dilutive」，2027 年指引要到 2027-02 才发布。

## 管理层：一人控股、关联方双向流钱、借钱和发股买增长

**治理事实。** Eric Lefkofsky 持有全部 B 类股（每股 30 票）和 21.4% 的 A 类股，合计 **57.9% 的投票权**，同时兼任创始人、CEO 和董事长。2025 年薪酬 **$4,150 万**，几乎全是股票 ([DEF 14A 2026](https://www.sec.gov/Archives/edgar/data/1717115/000119312526145528/d23945ddef14a.htm))。`[KNOWN, 一手, HIGH]` 董事会认定的 8 名独立董事里，**Gottlieb、Barris、Belcher、Leonsis 四人是 Pathos 的投资人**。Epstein 任 CEO 的 Ottimo Pharma 是 Tempus 的客户。数据业务负责人 Fukushima 2023-04 至 2025-05 兼任 Pathos 临时 CEO。股权激励计划带常青条款，每年自动补足到总股本的 5% (同上)。`[KNOWN, 一手, HIGH]` 外部股东在董事选举、并购和增发上都没有否决能力 `[INFERRED, HIGH]`。

**Pathos 的钱是双向流动的。** Pathos 的情况：Lefkofsky 是它的共同创办人兼执行董事长，Tempus 持有它约 15% 的认股权证（行权价 $0.0125）。合同条款如下。Pathos 在 3 年内付 Tempus **$2 亿**数据授权费，2025-04 已付首期 $5,000 万，并承担前 $6,000 万的算力费用。Tempus 反向付 Pathos **$3,500 万**（2025-07 付 $2,500 万，2026-10 付 $1,000 万）。Pathos **可以用自己的 Series D 优先股支付最多 50% 的授权费**，2026-06 和 2026-08 已各付 $880 万，合计 **$1,750 万** ([R26](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R26.htm))。`[KNOWN, 一手, HIGH]` 最坏情况下，三年 $2 亿的合同只带来约 **$6,500 万**净现金（$200M − $35M − $100M 优先股）`[COMPUTED, MED-HIGH]`。2026-10 又签了一份神经科数据订单，最高 $5,500 万，由 Pathos 转授权给 BMS。Pathos 的 CEO Huerga 以承包商身份拿 Tempus 的 RSU 和最多 17.5 万股 PSU，PSU 的里程碑包括「最低采购承诺」(同上；[8-K 2026-10-23](https://www.sec.gov/Archives/edgar/data/1717115/000119312526429533/d135568d8k.htm))。`[KNOWN, 一手, HIGH]` Pathos 的应收账款从 $643 万升到 $1,209 万 `[KNOWN, 一手, HIGH]`。这些是治理结构上的事实，不是违规指控。但批准这些交易的独立董事本身是 Pathos 的投资人，所以审计委员会的把关要打折扣 `[INFERRED, MED]`。

**资本配置是「可转债 + 担保贷款 + 发股并购」。** 并购依次是 Ambry（10-Q 记 $6.923 亿，即现金 $3.943 亿 + 484 万股；管理层笔记按 $3.75 亿现金 + 股票约 $2.98 亿记约 $6.73 亿，差额应是现金调整项，未核）、Deep 6（$1,740 万）、Paige、Center Health（$1,880 万），最后是 Personalis（约 $6 亿现金 + 约 $9 亿股票）([R14](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R14.htm)、[8-K 2026-12-01](https://www.sec.gov/Archives/edgar/data/1717115/000119312526483808/d165481d8k.htm))。`[KNOWN, 一手, HIGH]` Personalis 的股票部分按交割前后约 $55–60 的股价折算，约 1,500–1,640 万股，相当于股本的 8–9%，实际股数以 10-K 为准 `[COMPUTED, LOW]`。

**冲突二：新 Ares 贷款到底提了多少？** 两份笔记对**规模**的说法一致：定期贷款 $3.85 亿 + 循环贷款 $1.15 亿 = $5 亿，5 年期，有最低流动性和最低收入两项契约，几乎全部资产抵押。分歧在提用额。管理层笔记称直读了 [8-K 2026-11-25](https://www.sec.gov/Archives/edgar/data/1717115/000119312526478564/d51820d8k.htm) 和 12-01 的 8-K：**11-30 全额提用 $5 亿**；定期贷款利率 SOFR+5.50%（SOFR 下限 1%），循环贷款 SOFR+3.75%；另有「弹簧到期」条款，在 2030 可转债到期前 91 天提前到期。单位经济笔记的规模数据来自二手 ([Techi](https://www.techi.com/tempus-ai-personalis-cash-election-ares-loan/)、[Remio](https://www.remio.ai/post/tempus-personalis-financing-adds-500m-facility))，并指出 12-01 交割公告的 EX-99.1 没有披露金额，所以把提用额记为「未查到」。`[KNOWN, 一手 vs 二手, MED]` 本文以管理层笔记的一手直读为准，但两份笔记都是摘要式阅读，最终以 10-K 为准。两份笔记的债务合计也对不上。单位经济笔记的面值口径是 $14.49 亿再加定期贷款，约 $18.3 亿。管理层笔记的约 $17.1 亿漏掉了 **Google 可转换本票**：2025-02 重设本金 $2.388 亿，6% 复利，2030 年底到期，最多 50% 可以用股票偿还 ([R22](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R22.htm))。全部计入、Ares 全额提用时，面值口径毛债务约 **$19.5 亿**（750 + 460 + 238.8 + 500，Google 本票还在计息增长）`[COMPUTED, MED]`。2026-05 公司刚用 2032 可转债还清旧 Ares 贷款，半年后又借回一笔更大的有担保贷款 `[KNOWN, 一手, HIGH]`。

## 飞轮哪些环有证据，哪些没有

「检测 → 数据 → 药企授权和试验匹配 → AI 产品 → 更多检测」是公司的叙事 `[FRAME]`。下面只检查每一环有没有数字，不代表认可其中的因果关系。

| 环节 | 证据 | 判断 |
|---|---|---|
| 检测 → 数据 | 肿瘤检测从 2018 年约 3.1 万次增至 2025 年约 36.75 万次；超过 150 万份配对的临床加基因记录（[10-K](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm)） | **有**，HIGH |
| 数据 → 药企付费 | Insights 2025 年 +38%、9M'26 +35%；剔除 Pathos 后约 +28%；NRR 126%；签约额超过 $5.5 亿；BMS、BioNTech、第一三共、Incyte 等非关联客户 | **有，但打折**：前三大客户占 42%，Pathos 约占四分之一，主要合同可终止。MED |
| 数据 → 临床试验 | 签约超过 1,400 个试验，识别超过 4 万名病人；但 **Trials 收入 9M'26 为 $28.5M，9M'25 为 $28.7M，零增长**（[R13](https://www.sec.gov/Archives/edgar/data/1717115/000119312526442624/R13.htm)） | **规模有，变现停滞**。MED |
| 数据 → AI 产品收入 | Applications 2025 年占 1.6%，比例在下降；Paige 收入「immaterial」 | **基本没有**。HIGH |
| AI 产品 → 医生多下单 | 没有找到任何「用 Tempus One 或 David 的医生下单更多」的数据 | **没有**。HIGH |
| 药企付费 → 补贴检测价格和销售覆盖 | 没有来源 | **没有**，`[GUESS]` 级假说 |
| 监管 → 单价 | tumor-only xT 获批，2027 年约 +$8,000 万 | **有，但驱动力是 FDA 和 CMS，不是 AI 或数据**。MED-HIGH |

这个叙事能解释所有现象，却不预测任何可以证伪的数字，属于「一个模式解释一切」的红旗 `[INFERRED, post-hoc]`。被证实的只有前两环，加起来约是一门**增速约 30% 的数据授权生意，挂在一门报销驱动、单价在稀释的检测生意上**。

## 风险按「能否造成永久损失」排序

第一是**资本结构加并购整合**：毛债务约 $19.5 亿，其中 $5 亿是带最低收入契约的有担保高息贷款，年息约 $4,000 多万，按 SOFR 假设粗算 `[COMPUTED, LOW]`；被收购的 Personalis 每单亏钱；2030 可转债还有弹簧到期条款。数据业务一旦降速，再融资只能靠低价发股 `[INFERRED, MED]`。第二是**数据收入的质量**：关联方、以私募优先股结算、合同可终止，见上文。第三是**治理**，见上文。第四是**隐私诉讼**：2026-02 起在伊利诺伊有 4 起《基因信息隐私法》（GIPA）集体诉讼 ([10-Q](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442624/tem-20260930.htm))。GIPA 按每次违规计法定赔偿（训练记忆：过失每次 $2,500，故意每次 $15,000），基因检测样本量大，理论敞口可能很大。去标识化标准一旦收紧，会同时打到数据业务和检测业务 `[INFERRED, LOW-MED]`。第五是**报销**：ADLT 会按商保支付数据重新定价，PAMA 年降幅上限 15%，2027 年的具体定价未查到 `[UNKNOWN]`。Spruce Point 2025-05 的做空报告主要攻击 AI 叙事、SB Tempus 循环收入和 CEO 套现 ([Benzinga](https://www.benzinga.com/trading-ideas/movers/25/05/45648906/tempus-fugit-investors-regret-short-seller-targets-ai-darling-warns-ceo-is-cash-out-king))；随后的证券集体诉讼已在 2025-11 由牵头原告撤诉 ([Bloomberg Law](https://news.bloomberglaw.com/securities-law/tempus-investor-drops-lawsuit-levying-short-seller-accusations))。`[KNOWN, 二手, MED]`

## 对判决的含义

**条件 (a)：方向是靠近，但只到汇总层面。** 11/17 判决时没有读到 FY2025 10-K，其实 10-K 已经披露了：肿瘤和遗传病检测的平均报销（$1,600 / $770）、收款率（约 55% / 50%）、Medicare 在检测量中的占比、数据业务 TCV 超过 $11 亿、NRR 126%、前三大客户集中度。FY2026 10-K 大概率会延续这些披露 `[INFERRED, MED]`。按 (a) 的原文要求，仍缺三样：**分产品**的单次检测价格（xT / xF / MRD / Ambry 各自多少）；每次检测最终收回的现金；2026 年的 TCV 和 NRR（Q1–Q3 都没有更新）。而且 TCV 的口径本身靠不住：它假设所有期权都行使，所含合同又大多可终止，实际可比的 RPO 只有 $5.14 亿。

**条件 (b)：方向是远离，FY2026 几乎确定不满足。** 前 9 个月 owner earnings 是 −$2.625 亿。要让 FY2026 全年 ≥ 0，Q4 单季经营现金流需要约 **+$3.25 亿**（262.5 + Q4 资本开支约 12 + Q4 股权激励约 50），而 Q3 只有 +$9.2M `[COMPUTED, HIGH]`。Personalis 12 月并表、新 Ares 贷款的利息、翻倍的股权激励，只会让 2027 年更难。

所以，现有证据让「读懂单位经济」前进了一步：它比 11/17 时以为的多披露了一些汇总数字。但「这门生意能为股东产生现金」反而后退了一步。**判决维持「不懂，过」，等 2027-03-01 前的 FY2026 10-K 再按两条原样复核，不在此之前用估值或情景绕过去。**

[RULES I BROKE]：(1) 标签约定沿用仓库内 `[KNOWN]` = 有出处事实的用法，与全局规则里「训练记忆」的定义不同，已在文首声明。(2) 少数段落是段级而非句级打标签，同段内所有数字共用一个来源和置信度。(3) GIPA 法定赔偿额和 LDT 判决名凭训练记忆，已在正文标出。
