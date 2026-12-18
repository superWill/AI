# 芯片设计加速与软硬件协同设计：受益上市公司 + Nvidia 软件护城河核查

> 调研日 2026-12-18。标注口径：**一手** = 公司新闻稿 / 8-K / 论文原文；**二手** = 媒体、转录稿网站、数据聚合站；**[COMPUTED]** = 本文用一手数字自算；**[KNOWN]** = 2026-02 之前的训练记忆，未在本次重新核对；**[INFERRED]** = 推断。
> 先说三件没做到的事：
> 1. **Elad Gil 2026-12-18 原文没搜到**。文中引用的两句话（"chips will be more interchangeable…engineer a kernel in days instead of a year"）取自任务说明，未对原文核对。
> 2. Arm 的自由现金流、股权激励、RPO、授权份数（Q2 FYE27）**没取到**：新闻稿页只指向股东信，股东信本次未读到。
> 3. Nvidia Q3 FY27 电话会全文没读完（一个源超时，另一个只读了前 44%），**CUDA 相关的原话没找到**。
> 仓库已有档案的日期：SNPS 2026-06-19、CDNS 2026-06-19、ARM 2026-06-21、AVGO 2026-05-07、ALAB 2026-05-07、MRVL 2026-12-02、NVDA 2026-12-15。下文只写这些日期之后的新东西。

## A1. 选哪三家，为什么不选其余五家

### Takeaway
选 **SNPS、CDNS、ARM**：三家的收费单位都直接挂在"设计项目的数量和复杂度"上（工具订阅、IP 授权、按片版税），而不是挂在某一颗芯片的出货量上。AVGO / MRVL / Alchip / GUC 赚的是"替客户把芯片做出来"的钱，如果设计真的变容易，这一层恰恰是可能被客户绕开的一层。

### Cited Findings
- 文章的机制是两条：设计变快、更多公司自己设计芯片。SNPS Q4 FY26 电话会上管理层列出的变现路径正对这两条：核心 EDA 工具用量、agent 订阅、Autopilot 平台订阅、GPT Synopsys 按服务收费（二手，转录稿）— [TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)
- ARM Q2 FYE27 授权及其他收入 $7.73 亿，同比 +50%；版税 $6.70 亿，同比 +8%（一手新闻页 + 二手汇总）。授权是"有人新开设计"的读数，版税是"芯片卖出去"的读数 — [Arm Newsroom](https://newsroom.arm.com/news/arm-q2-fye27-results)
- AVGO（未入选，但数字是新的，仓库档案停在 2026-05-07）：Q4 FY26 营收 $354.42 亿，同比 +97%；AI 半导体 $223 亿，同比 +245%；FY26 营收 $1,065.31 亿，+67%；FY26 自由现金流 $452.81 亿；FY26 股权激励 $83.28 亿；总债务 $572.23 亿、现金 $286.24 亿；Q1 FY27 指引营收约 $387 亿、AI 半导体 $260 亿（一手，8-K）— [Broadcom 8-K 附件](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm)
- AVGO：定制加速器（XPU）同比 +270%，约占 AI 收入 75%；FY27 AI 收入目标从 $1,150 亿上调到 $1,250 亿；Q4 毛利率 73%，Q1 指引约 71%（二手，电话会摘要，未对 8-K 核）— [StockAnalysis](https://stockanalysis.com/news/avgo-q4-fy2026-earnings-beat/)；[SDxCentral](https://www.sdxcentral.com/news/broadcom-posts-record-q4-revenue-driven-by-booming-ai-chip-and-software-demand/)
- Counterpoint 预计 Broadcom 2027 年在 AI 服务器计算 ASIC 设计伙伴里占 60% 份额，全球该类 ASIC 出货 2027 年是 2024 年的三倍（二手）— [Counterpoint](https://counterpointresearch.com/de/insights/AI-Server-Compute-ASIC-Shipments-to-Triple-by-2027)
- TrendForce 2026-03-20：云厂商 2026 下半年加速 ASIC，点名 MediaTek、GUC、Alchip 受益（二手）— [TrendForce](https://www.trendforce.com/news/2026/03/20/news-csps-accelerate-asic-push-in-2h26-challenging-nvidia-as-mediatek-guc-alchip-benefit/)

### Inferences
- **不选 AVGO**：它是"定制芯片这件事"最大的上市载体，但它受益于定制芯片的**出货量**，不受益于设计**变快**。设计越容易，云厂商越有能力自己对接晶圆厂（COT 模式），AVGO 的设计服务溢价是被挤压的一方。`[INFERRED, MED]`
- **不选 MRVL**：机制同 AVGO，且仓库 12-02 刚更新过，本次没有新增。
- **不选 Alchip / GUC**：按项目收一次性设计费（NRE）+ 量产抽成，模式上最贴"更多设计"，但体量小、客户集中度高，本次没有取到两家的一手财务数字，不够写成事实档案。仓库 memory 里对 Alchip 的 COT 判断（年增量仅约 $0.4–1.2 亿）也指向同一个问题。`[INFERRED, LOW-MED]`
- **不选 ALAB**：卖的是机柜内互联芯片，受益于"加速器种类变多"，与设计速度无关；本次没有取到 2026-05 之后的数字。
- **选 ARM 有保留**：它正在自己做芯片（AGI CPU），等于和授权客户竞争，见 A4。

### Gaps
- Alchip、GUC、ALAB 2026 下半年的财务数字：未检索，不是"没找到"。
- AVGO 的 XPU 占比 75% 和 FY27 $1,250 亿目标只有二手来源。

---

## A2. Synopsys (SNPS)

### Takeaway
6 月以来最大的变化有三个：EDA 有机增速从 +8% 升到 +14%、Design IP 从同比下滑转为 Q4 +29%、积压订单一个季度多了 $31 亿到约 $140 亿（主要靠亚马逊一份超 $10 亿的 IP 协议）。AI agent 产品仍然**没有披露任何收入数字**，只有"100 多个在谈项目"。债务没有再降，停在约 $100 亿。

### Cited Findings

**怎么从"更多芯片设计"里赚钱**
- 两个分部：Design Automation（EDA 工具 + Ansys 仿真，Q4 占 80.0%）与 Design IP（占 20.0%）（一手）— [Synopsys Q4 FY26 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)
- 新增一种收费方式：与亚马逊签多年协议（超 $10 亿），亚马逊成为"应用优化 IP（AOIP）"的首个大客户；管理层说 FY27 不会有 AOIP 版税，FY28 起才有（二手，转录稿）— [TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)
- 9 月 30 日投资者日同日宣布与 OpenAI 签多年协议，共同开发跑在 Synopsys 工具上的芯片设计模型 GPT-Synopsys，含联合商业化和收入分成；**公告没有任何金额或分成比例**；模型由 OpenAI 托管（二手）— [Futurum](https://futurumgroup.com/insights/synopsys-investor-day-2026-turns-eda-into-a-royalty-and-ai-model-revenue-share-business/)；[HPCwire](https://www.hpcwire.com/aiwire/2026/10/02/synopsys-and-openai-partner-to-develop-specialized-ai-model-for-chip-design/)
- 投资者日目标：AOIP 仅靠已签合同到 2030 年达 $10 亿收入；Design IP 长期增速下限从"十几"提到 17%；公司整体到 FY30 中十几的收入增速（二手，未对公司原文核）— [Futurum](https://futurumgroup.com/insights/synopsys-investor-day-2026-turns-eda-into-a-royalty-and-ai-model-revenue-share-business/)

**最近三个季度（财年截至 10 月 31 日）**

| 项目 | Q2 FY26（4 月） | Q3 FY26（7 月） | Q4 FY26（10 月） |
|---|---|---|---|
| 营收 | $22.76 亿（仓库档案） | $24.77 亿 | $26.12 亿 |
| 同比 | +42%（含 Ansys 并表） | +42.4% `[COMPUTED]`（上年 $17.40 亿） | +15.8% `[COMPUTED]`（上年 $22.55 亿） |
| Design Automation | $18.22 亿 | $20.03 亿（上年 $13.12 亿） | $20.89 亿（上年 $18.48 亿，+13.1% `[COMPUTED]`） |
| Design IP | $4.54 亿（同比下滑） | $4.74 亿（上年 $4.28 亿，+10.8% `[COMPUTED]`） | $5.23 亿（上年 $4.07 亿，+28.5% `[COMPUTED]`） |
| GAAP 营业利润率 | 未取 | 14.4% | 13.3% |
| 非 GAAP 营业利润率 | 39.5% | 41.6% | 43.6% |
| 非 GAAP EPS | $3.35 | $3.91 | $4.42 |
| 股权激励 | 未取 | $2.32 亿 | $2.33 亿 |
| 总债务 | 约 $135 亿（6 月档案口径，待核） | $100.37 亿 `[COMPUTED]` | $100.29 亿 `[COMPUTED]` |

- Q3、Q4 两列为一手 — [Q3 FY26 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526368620/d157153dex991.htm)；[Q4 FY26 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)
- FY26 全年：营收 $97.74 亿，同比约 +39%（上年 $70.54 亿）；其中 Ansys 贡献 $30.30 亿；GAAP 营业利润率 10.5%，非 GAAP 41.8%；GAAP 摊薄 EPS $4.11（上年 $8.07），非 GAAP $15.43；经营现金流 $32.94 亿，自由现金流 $30.36 亿；股权激励 $9.454 亿；重组费用 $3.856 亿；现金及短期投资 $35.99 亿（一手）— [Q4 FY26 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)
- FY26 融资活动里有一笔 $20.00 亿的定向增发普通股、$11.50 亿回购、$1.50 亿远期合约（一手）— [同上](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)。这笔 $20 亿对应 2025-12 Nvidia 入股 `[KNOWN，未重核]`。
- 积压订单约 $140 亿，创纪录，环比增加超过 $30 亿（一手新闻稿）；管理层说增量主要来自 AOIP 协议（含亚马逊）和 EDA；一年内到期的部分占"四成出头"；部分 AOIP 承诺是框架协议，**不计入**该口径（二手，转录稿）— [8-K 附件](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)；[TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)
- FY26 自由现金流比指引高约 $4 亿，CFO 归因于几笔大客户付款从 FY27 提前到 Q4（二手）— [Benzinga 转录](https://www.benzinga.com/content/63980656/synopsys-q4-2026-earnings-call-transcript)
- 指引（一手）：Q1 FY27 营收 $28.25–28.75 亿（中值同比约 +18%），非 GAAP EPS $5.24–5.30；FY27 营收 $111.0–112.0 亿，非 GAAP EPS $19.04–19.12，经营现金流约 $36 亿，自由现金流约 $31 亿，资本开支约 $5 亿，非 GAAP 营业利润率中值约 44.0%，重组费用 $0.5–1.0 亿；指引假设出口管制和实体清单不再变化 — [8-K 附件](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)
- 管理层没有上调 FY27（与投资者日一致），理由是"财年刚开始"（二手）— [MarketBeat 摘要](https://marketbeat.com/instant-alerts/transcript-synopsys-q4-earnings-call-highlights-2026-12-08)

**AI 改变设计效率的证据：分开"管理层说"和"披露的数字"**
- 披露的数字：**没有**。8-K 新闻稿里没有出现 AgentEngineer 或 Synopsys.ai 的字样，更没有收入（一手）— [8-K 附件](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)
- 管理层说：100 多个进行中的 agent 工程合作项目，点名 Intel、MediaTek、NVIDIA、Renesas；Renesas 报告验证效率最高提升 20 倍；用了 agent 的客户"需要更多许可证"；"AI 生成 RTL 会替代 EDA"的说法"绝对不是事实"；目前 agent 用在前端设计、RTL 优化、验证，没有到从规格到签核的全流程（二手，转录稿）— [TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)
- 第三方盘点（Tom's Hardware 2026-09-30）：AgentEngineer 七个 agent 计划 2026 年底正式发布，当时 50 多个合作项目；AMD 评估调试流程，Synopsys 称周期缩短 25%–40%，AMD 除背书外没有给出分析；Fujitsu RTL 生成效率 +10%–30%；**没有任何一家的 agent 被确认已正式发布，也没有独立测量**（二手）— [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers)
- 硬件验证（ZeBu）：FY26 创纪录，Q4 新增 12 家客户、全年近 40 家；下一代 Artemis 2027 上半年推出（二手，管理层说）— [TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)
- 流片数量：**not found**。

**Ansys、债务、IP、中国**
- Ansys Q4 增长约 17%，高于管理层预期；$4 亿成本协同提前一年、在 FY27 达到年化；首个联合产品（多物理融合）FY27 开始贡献收入（二手，管理层说）— [TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)
- 有机 EDA：Q4 +14%，FY26 约 +11%（二手，管理层口径）— [同上](https://www.tradingkey.com/news/transcripts/262341212-)
- 债务：7 月底 $100.37 亿，10 月底 $100.29 亿，一个季度基本没还；同期完成 $10 亿加速回购，并重申把最多 50% 的自由现金流还给股东（一手数字 + 二手说法）— [Q3 8-K](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526368620/d157153dex991.htm)；[Q4 8-K](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)；[Benzinga 转录](https://www.benzinga.com/content/63980656/synopsys-q4-2026-earnings-call-transcript)
- Design IP：Q4 调整后营业利润率 33.4%，全年 25.7%；全年收入只增 6.1%（一手 + `[COMPUTED]`）；Q4 的强项是 PCIe、内存接口、MIPI、die-to-die（二手）— [8-K 附件](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)；[TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)
- 中国：新闻稿没有给中国收入；管理层称 FY27 指引"务实"，考虑了监管变化的可能，尚未看到客户行为变化（二手）— [TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)

**估值事实（2026-12-17 收盘，二手，数据聚合站）**
- 股价 $474.32；市值 $903.7 亿；企业价值 $975.9 亿；EV/销售 9.99；市值/自由现金流 29.77；远期市盈率 24.70；GAAP 滚动市盈率 115.41；股本 1.9053 亿股 — [StockAnalysis](https://stockanalysis.com/stocks/snps/statistics/)

**下次财报**：Q1 FY27 日期 **not found**（公司尚未公告；上一次是提前约一个月公告）— [Morningstar/PR Newswire](https://www.morningstar.com/news/pr-newswire/20261105sf90474/synopsys-announces-earnings-release-date-for-fourth-quarter-and-fiscal-year-2026)

### Inferences
- 增速走势：表面同比从 +42% 掉到 +16%，是 Ansys 并表满一年后的基数效应，不是减速。可比口径下是**加速**：有机 EDA +8%（Q2）→ +14%（Q4）；Design IP 同比下滑（Q2）→ +10.8%（Q3）→ +28.5%（Q4）。FY27 指引中值 +14.1% `[COMPUTED]`。`[INFERRED, MED]`——有机增速只有管理层口径，没有一手拆分。
- 自由现金流要打两个折：$30.36 亿里约 $4 亿是提前收款；再扣 $9.45 亿股权激励，剩约 $16.9 亿 `[COMPUTED]`，对应市值约 53 倍 `[COMPUTED]`。聚合站的 29.77 倍没有做这两项调整。
- GAAP 与非 GAAP 营业利润率差 30 个百分点（13.3% 对 43.6%），差额是并购摊销、股权激励和重组费用。非 GAAP 口径下"每年都有的重组费用"（FY26 $3.86 亿，FY27 又指引 $0.5–1.0 亿）不该被当成一次性。`[INFERRED, MED]`
- 净债务约 $64.3 亿 `[COMPUTED]`。仓库档案写的"FCF 被去杠杆占用几年"与 Q4 的事实不符：Q4 没还债，钱用在了回购上。
- 积压订单的质量要打问号：一个季度多 $31 亿，主体是一份 FY28 才开始产生版税的协议，且一年内到期部分只占四成出头。`[INFERRED, MED]`

### Gaps
- 中国收入占比（FY26）：not found。仓库档案的 ~16% 是 FY24 数字。
- Q1 FY26 营收：未直接取到；用全年减三个季度得约 $24.09 亿 `[COMPUTED]`。
- 10-K 尚未读；员工数、许可证席位数：not found。
- GPT-Synopsys 的分成比例、亚马逊协议的版税率：公告未披露。

---

## A3. Cadence (CDNS)

### Takeaway
营收增速从 2025 年 Q4 的 +6% 回到 2026 年 Q2–Q3 的 +22%–24%，全年指引三次上调到 +21%。但这里面有收购：前九个月为并购付了 $21.4 亿现金，商誉从 $27.5 亿涨到 $49.3 亿，**公司没有给有机增速**。同时非 GAAP 营业利润率从 47.6% 降到 44.1%，积压订单三个季度只从 $78 亿走到 $82 亿。

### Cited Findings

**怎么赚钱**
- Q3 2026 收入构成：核心 EDA 69%、半导体 IP 15%、系统设计与分析 16%；地区：美洲 43%、中国 16%（上年同期 18%）、其他亚洲 19%、欧非中东 15%、日本 7%（一手）— [Cadence Q3 2026 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000116/cdns10262026ex9901.htm)

**最近四个季度**

| 项目 | Q4 2025 | Q1 2026 | Q2 2026 | Q3 2026 |
|---|---|---|---|---|
| 营收 | $14.4 亿 | $14.74 亿 | $15.84 亿 | $16.33 亿 |
| 同比 | 约 +6.2% | +19% | +24.2% | +22% |
| 季末积压订单 | $78 亿 | $80 亿（仓库档案） | $81 亿 | $82 亿 |
| 未来 12 个月可确认 | 未取 | 未取 | $42 亿 | $42 亿 |
| 非 GAAP 营业利润率 | 未取 | 44.7% | 未取 | 44.1%（上年 47.6%） |
| GAAP 营业利润率 | 未取 | 未取 | 未取 | 26.2%（上年 31.8%） |
| 非 GAAP EPS | 未取 | 未取 | $2.11 | $2.11（上年 $1.93） |

- Q3 一手 — [Q3 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000116/cdns10262026ex9901.htm)；Q2（二手，与 8-K 一致）— [Zacks](https://www.zacks.com/stock/news/2964610/cadence-q2-earnings-top-on-upbeat-ai-trends-strong-backlog-posted)；[Q2 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000089/cdns07272026ex9901.htm)；Q1 一手 — [Business Wire](https://www.businesswire.com/news/home/20260426710019/en/Cadence-Reports-First-Quarter-2026-Financial-Results)；Q4 2025（二手）— [Seeking Alpha](https://seekingalpha.com/news/4580331-cadence-forecasts-17-percent-2026-revenue-growth-outlines-6_125b-6_225b-outlook-as-hexagon)
- Q2 分项：系统设计与分析 +37%、核心 EDA +18%、IP 超过 +40%（二手）— [Zacks](https://www.zacks.com/stock/news/2964610/cadence-q2-earnings-top-on-upbeat-ai-trends-strong-backlog-posted)
- 前九个月（一手）：经营现金流 $14.14 亿（上年 $11.75 亿）；资本开支 $1.63 亿；股权激励 $4.30 亿（上年 $3.42 亿），其中 Q3 $1.45 亿；并购净付现 $21.43 亿（上年 $2.51 亿）；商誉 $27.49 亿 → $49.27 亿；回购 $8.00 亿，董事会新增 $25 亿授权；9 月底现金 $14.52 亿，债务合计约 $26.3 亿 `[COMPUTED]` — [Q3 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000116/cdns10262026ex9901.htm)
- 指引（一手）：FY2026 营收 $63.87–64.17 亿（中值增速 21%），非 GAAP 营业利润率 44.2%–45.2%，非 GAAP EPS $8.37–8.43；Q4 非 GAAP 营业利润率 44%–45%，非 GAAP EPS $2.19–2.25 — [同上](https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000116/cdns10262026ex9901.htm)
- 年初指引是 $61.25–62.25 亿（约 +17%），7 月上调到 $62.6–63.4 亿；Hexagon 设计与工程业务预计 2026 年贡献约 $1.6 亿收入、摊薄 EPS 约 $0.28（二手）— [Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/cadence-design-systems-q1-earnings-231348182.html)；[Zacks](https://www.zacks.com/stock/news/2964610/cadence-q2-earnings-top-on-upbeat-ai-trends-strong-backlog-posted)

**AI 改变设计效率的证据**
- 披露的数字（一手新闻稿，但属于公司自述）：推出 Maestro（面向芯片和系统设计的专用模型组合），初步结果"质量最高提升 30%、token 效率 5 倍"；AI Super Agents"超过 100 个活跃客户合作"。**没有 agent 收入** — [Q3 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000116/cdns10262026ex9901.htm)
- 客户侧数字（二手）：MediaTek 把 ChipStack 放进量产数字验证流程，验证覆盖率好 50%–70%，工程投入减少 1.4–2 倍；RTL 生成 agent 相对纯基础模型代码，面积平均小 24%、功耗低 18% — [Futurum](https://futurumgroup.com/insights/cadence-q3-fy-2026-ai-agents-expand-design-workflow-adoption/)
- Futurum 同文指出：经常性收入同比 +18%，但 agent 的贡献没有单列，和工具需求、设计活动混在一起（二手）— [Futurum](https://futurumgroup.com/insights/cadence-q3-fy-2026-ai-agents-expand-design-workflow-adoption/)
- Nvidia 使用 ChipStack（2026-06）：五周的 RTL 验证循环缩到一天以内，称快 40 倍以上，**测量方法未说明**；Altera：验证工作量"某些环节"约 10 倍；ChipStack 自 2026-02-10 起早期试用（二手）— [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers)
- 流片数量：**not found**。

**估值事实（2026-12-17 收盘，二手）**
- 股价 $322.16；市值 $883.9 亿；企业价值 $896.6 亿；EV/销售 14.62；市值/自由现金流 50.12；滚动自由现金流 $17.6 亿；远期市盈率 34.19；滚动市盈率 64.05；股本 2.7438 亿股 — [StockAnalysis](https://stockanalysis.com/stocks/cdns/statistics/)
- 对照：仓库 6-19 档案记的是约 $388、市值约 $1,068 亿。

**下次财报**：第三方日历写 2027-02-16 盘后，**没有公司公告佐证**（二手，待核实）— [Arincen](https://en.arincen.com/instruments/CDNS/earnings)

### Inferences
- 增速走势：+6% → +19% → +24% → +22%；Q4 2026 指引隐含营收约 $17.11 亿、同比约 +18.8% `[COMPUTED]`（全年中值减前三季，对比 $14.4 亿）。即 Q2 见高点后回落。Q4 2025 的 +6% 是低基数，抬高了 2026 Q4 之前的同比。`[INFERRED, MED]`
- 仓库档案里"全有机增长、无大并购"的描述**已经过时**：九个月并购付现 $21.4 亿，商誉近乎翻倍。有机增速公司不给，本文也不估。
- 积压订单同比增速远低于营收增速（三个季度 +5% `[COMPUTED]`，营收 +22%），未来 12 个月可确认金额 Q2 到 Q3 持平在 $42 亿。可能的解释有两个，本次分不清：硬件和 IP 这类当期确认的收入占比上升；或者新签多年期合同没有跟上。`[INFERRED, LOW]`
- 九个月自由现金流 $12.51 亿 `[COMPUTED]`，扣股权激励 $4.30 亿后约 $8.21 亿 `[COMPUTED]`；股权激励占九个月营收约 9.2% `[COMPUTED]`。
- 利润率下行 3.5 个百分点与 Hexagon 并表方向一致，但没有一手拆分。`[INFERRED, MED]`

### Gaps
- 有机增速、收购明细（除 Hexagon 外还买了什么）：新闻稿未列。
- Q3 单季经营现金流、全年现金流指引：新闻稿未给。
- agent 产品定价和收入：not found。

---

## A4. Arm Holdings (ARM)

### Takeaway
授权收入 +50% 是"更多公司开始设计芯片"的最直接读数，但版税只 +8%，低于市场预期，原因是内存涨价压了手机出货。股价从 6 月档案的约 $396 跌到 $192.60。它同时在做自己的芯片（AGI CPU），这使它从"只收税"变成"也下场"。

### Cited Findings

**怎么赚钱**
- 两条线：授权及其他（客户开始设计时付）与版税（芯片出货时按片付）。Q2 FYE27 伙伴出货超过 100 亿颗 Arm 芯片，同比多 15 亿颗（一手新闻页）— [Arm Newsroom](https://newsroom.arm.com/news/arm-q2-fye27-results)
- 第三条线是自有芯片：管理层对 FYE27+FYE28 合计最多 $20 亿 AGI CPU 收入的信心"过去 90 天有所增强"，已拿到多家客户延续到 2027 年的订单，首批商业交付在 Q4 FYE27，Oracle 计划 2027 年提供实例（一手新闻页，管理层说）— [Arm Newsroom](https://newsroom.arm.com/news/arm-q2-fye27-results)

**最近的季度（财年截至 3 月）**

| 项目 | Q4 FYE26（3 月） | Q2 FYE27（9 月） |
|---|---|---|
| 营收 | $14.9 亿（仓库档案） | $14.4 亿，同比 +27% |
| 授权及其他 | 同比 +29%（仓库档案） | $7.73 亿，同比 +50% |
| 版税 | $6.71 亿，同比 +11%（仓库档案） | $6.70 亿，同比 +8% |
| GAAP 营业利润 | 未取 | $2.01 亿（约 14% `[COMPUTED]`） |
| 非 GAAP 营业利润 | 未取 | $6.38 亿（约 44% `[COMPUTED]`） |
| 非 GAAP EPS | 未取 | $0.52，同比 +33% |

- Q2 FYE27 一手 — [Arm Newsroom](https://newsroom.arm.com/news/arm-q2-fye27-results)；版税 +8%、GAAP 净利润 $1.30 亿同比 −45%、年化合同价值 $17.9 亿同比 +12% 为二手 — [Neoteo](https://www.neoteo.com/en/arms-q2-fy2027-revenue-rose-27-as-gaap-income-fell)
- 版税低于预期：LSEG 口径预期 $7.208 亿，另一来源写 $7.12 亿，两个数字不一致，但都说没达到；授权高于预期 $6.251 亿（二手，来源互相矛盾）— [Benzinga](https://www.benzinga.com/node/62891276)；[fourweekmba](https://fourweekmba.com/ai-arm-data-center-royalties-double-licensing-up-50-to-773m/)
- 版税拆分：数据中心版税同比翻倍；边缘 AI 版税大致持平，原因是内存涨价压制手机出货；物理 AI 版税 +50%（一手新闻页 + 二手）— [Arm Newsroom](https://newsroom.arm.com/news/arm-q2-fye27-results)；[Neoteo](https://www.neoteo.com/en/arms-q2-fy2027-revenue-rose-27-as-gaap-income-fell)
- Arm 自己对授权 +50% 的解释是"多笔高价值授权协议在时间和规模上的波动"加积压订单贡献（二手转述公司口径）— [Neoteo](https://www.neoteo.com/en/arms-q2-fy2027-revenue-rose-27-as-gaap-income-fell)
- 顶级云厂商里 Arm 服务器占比：2024 年 15%，2025 年超过 50%，预计 2026 年底超过 60%（一手新闻页，公司口径）— [Arm Newsroom](https://newsroom.arm.com/news/arm-q2-fye27-results)
- Q3 FYE27 指引：营收 $15.4 亿 ± $0.5 亿，非 GAAP EPS $0.56 ± $0.04，非 GAAP 营业费用约 $8.25 亿（二手，两个来源中值一致）— [Earnings Whispers](https://www.earningswhispers.com/epsdetails/ARM/202609)；[Neoteo](https://www.neoteo.com/en/arms-q2-fy2027-revenue-rose-27-as-gaap-income-fell)

**AI 改变设计效率的证据**：Arm 没有披露设计周期类数字。**not found**。

**估值事实（2026-12-17 收盘，二手）**
- 股价 $192.60；市值 $2,060.8 亿；企业价值 $2,029.6 亿；EV/销售 37.15；市值/自由现金流 170.03；滚动营收 $54.6 亿；滚动自由现金流 $12.1 亿；远期市盈率 74.85；滚动市盈率 219.25；股本 10.7 亿股 — [StockAnalysis](https://stockanalysis.com/stocks/arm/statistics/)
- 对照：仓库 6-21 档案记的是约 $396、市值约 $4,170 亿。

**下次财报**：2027-02-03 盘后（二手，数据聚合站，未见公司公告）— [StockAnalysis](https://stockanalysis.com/stocks/arm/statistics/)

### Inferences
- 版税增速在减速：+21%（FY26 全年）→ +11%（Q4 FYE26）→ +8%（Q2 FYE27）。授权在加速：+25% → +29% → +50%。Arm 自己把授权的跳升归因于大单时点，年化合同价值只 +12%——**+12% 比 +50% 更接近真实的授权增速**。`[INFERRED, MED]`
- GAAP 与非 GAAP 营业利润差 $4.37 亿 `[COMPUTED]`，占营收约 30%。差额的构成（股权激励是多少）本次没取到，不下结论。
- 对"更多公司自己设计芯片"这个主题，Arm 的受益是真实的（云厂商自研 CPU 全在 Arm 上），但 AGI CPU 让它和这些客户里的一部分变成竞争关系。这是 6 月档案之后才变得具体的事（当时还只是平台宣布，现在有订单和交付时点）。`[INFERRED, MED]`

### Gaps
- 自由现金流、股权激励、RPO、现金、授权份数（Total Access / Flexible Access / CSS）：**没取到**，股东信未读。
- Q1 FYE27 分项、Q3 FYE26 营收基数：未取；指引隐含的同比增速因此没算。

---

## A5. 反方论点：设计快 10 倍，是不是意味着少买工具

### Takeaway
目前**没有任何一个来源显示 EDA 席位在减少**，也没有显示在增加——这个数字没人披露。"用了 agent 的客户需要更多许可证"是卖方管理层的话。能看到的间接事实方向相反的各有一条：两家订单和有机增速在升（利好）；中国厂商已经开始按 token 而不是按许可证收费，AI 实验室直接和 EDA 厂商签收入分成（定价权在被重新谈）。

### Cited Findings
- Synopsys CEO：采用 agent 流程的客户"需要更多许可证"；前沿模型仍然需要 EDA 做实现和签核（二手，管理层说）— [TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)
- Tom's Hardware 盘点里**没有席位减少的证据**；同时指出速度数字都是厂商或客户自报，基线各不相同，"自主等级"是"营销脚手架"（二手）— [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers)
- 中国华大九天（Empyrean）据董事长对《南华早报》说，agent 化 EDA 正从传统许可证转向按 token 消耗计价；Cadence、Synopsys、Siemens 没有报道定价变化（二手转二手）— [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers)
- 新进入者：Ricursive Intelligence、Normal Computing、Cognichip、ChipAgents 等在用 agent 做设计流程的局部（二手）— [Semiconductor Engineering](https://semiengineering.com/ais-role-in-chip-design-widens-drawing-in-new-startups)
- ChipAgents 的定位是**叠在**客户已有的 Synopsys / Cadence / Siemens 工具之上，不替换；同一份资料指出风险是巨头以很低的边际成本捆绑同类功能（二手，创业公司画像）— [Sacra](https://sacra.com/c/chipagents)
- Ricursive 由 Google AlphaChip 团队创办，2026-01 完成 $3 亿 A 轮、投后 $40 亿（二手，中文转述，待核实）— [虎嗅](https://www.huxiu.com/article/4900536.html)
- OpenAI 的做法是合作而不是自建：GPT-Synopsys 跑在 Synopsys 工具上，双方收入分成，模型由 OpenAI 托管（二手）— [HPCwire](https://www.hpcwire.com/aiwire/2026/10/02/synopsys-and-openai-partner-to-develop-specialized-ai-model-for-chip-design/)

### Inferences
- "AI 实验室能不能自己做 EDA"：2026 年的事实是最有能力做的那家（OpenAI）选了分成合作，最有名的创业公司选了叠加而不是替换。签核工具和晶圆厂工艺库认证这一层没有看到任何绕开的案例。`[INFERRED, MED]`——没看到不等于不存在，本次只搜了公开报道。
- 但"合作"本身是定价权转移的迹象：GPT-Synopsys 的模型由 OpenAI 托管，推理收入先落在 OpenAI 那边，再分给 Synopsys；比例未披露。如果设计流程的价值从"工具运行"移到"模型决策"，EDA 厂商拿到的是分成而不是全价。`[INFERRED, LOW]`
- 通缩与否取决于一个没人披露的数：单位设计项目消耗的许可证时长。agent 并行跑更多仿真会增加用量（管理层的说法），设计周期缩短会减少用量。两个方向都成立，净效果未知。可观察的代理指标：SNPS 的有机 EDA 增速和 CDNS 的核心 EDA 增速（现在分别是 +14% 和 +18%）若在 agent 正式发布后一年内掉头，就是通缩的证据。
- 发言者利益：上面所有"效率提升 N 倍"的数字都来自卖工具的人或它的客户背书；"需要更多许可证"来自卖许可证的人。

### Gaps
- 任何一家的席位数、单客户合同价值变化：not found。
- 是否有 AI 实验室在内部自研签核级工具：not found。

---

## B1. 2026 年"换芯片变容易"的证据：正反两面

### Takeaway
**框架层的可移植性在 2026 年确实前进了一大步**（PyTorch 原生跑在 Trainium 和 TPU 上，10 月公开测试）。**内核层"几天写一个"的说法没有找到任何生产案例**：最好的公开测试里，AI 写的内核只达到硬件理论上限的 10.7%，没有一个模型超过工程师手写的线上版本；唯一有名字的迁移案例用了"数月"。

### Cited Findings

**支持"变容易"**
- TorchNeuron：亚马逊与 Meta 的 PyTorch 团队开源（Apache 2.0），2026-10-20 进入公开测试；把 Trainium 注册成 PyTorch 原生设备，模型用一行 `.to('neuron')` 迁移；支持 eager 模式、torch.compile、Trainium2/3（二手转述，原始出处为 PyTorch 官方博客）— [mindpattern 简报](https://mindpattern.ai/s/2026-10-20-pytorch-now-runs-on-trainium-and-tpus-without-a-rewrite-and-that-loosens-cuda-s-grip)；[PyTorch Blog](https://pytorch.org/blog/introducing-torchneuron-native-pytorch-backend-for-aws-trainium/)（原文本次未直接读）
- TorchTPU：Google 与 Meta 联合，50 多位作者，称未修改的 PyTorch 模型可直接跑在 TPU 上、性能"有行业竞争力"；**摘要没有给任何基准数字**（二手转述论文摘要）— [arXiv 2610.24161](https://arxiv.org/abs/2610.24161)（原文本次未直接读）
- ZML v2（2026-03-24）：一套代码把大模型编译到 NVIDIA、AMD、Google TPU、AWS Trainium（二手）— [NYU Shanghai RITS](https://rits.shanghai.nyu.edu/ai/zml-a-zig-based-inference-engine-bringing-llms-to-amd-gpus/)
- 阿里巴巴 ATREX 团队论文（一手，arXiv 2607.14541）：在一款**非 NVIDIA 加速器**（脱敏名 XPU-A）上，用线上推理流量抽样出的 30 个算子、440 种形状测六个编码 agent。正确率 46.2%（GLM-5.1）到 92.0%（Opus 4.7）；对 torch.compile 的中位加速 Opus 4.7 为 2.29 倍、GPT-5.5 为 3.06 倍；加上他们自己的优化 agent 后，三个算子上比线上内核快 1.06–1.31 倍（小样本、单次运行）— [arXiv 2607.14541](https://arxiv.org/html/2607.14541v1)
- AMD 侧：vLLM 一个合并请求在 MI325X 上把单用户 P50 交互速度从 216.85 提到 503.53 tokens/s，并发 8 时吞吐 1.35 倍；适用范围很窄（二手转述 GitHub PR）— [mindpattern 简报](https://mindpattern.ai/s/2026-10-20-pytorch-now-runs-on-trainium-and-tpus-without-a-rewrite-and-that-loosens-cuda-s-grip)
- Deepgram 称 Trainium 每美元处理的音频秒数比其 GPU 基线多约 60%（二手，未链接原始出处）— [mindpattern 简报](https://mindpattern.ai/s/2026-10-20-pytorch-now-runs-on-trainium-and-tpus-without-a-rewrite-and-that-loosens-cuda-s-grip)

**反对"变容易"**
- 同一篇阿里论文：最好的候选只达到参考硬件上限的 10.7%；对线上内核，Opus 4.7 是 0.99 倍、GPT-5.5 是 0.85 倍，原文"没有任何 agent 追平线上内核"；正确率会高估能力（有模型 84.8% 的通过里大量是退回 PyTorch 实现）— [arXiv 2607.14541](https://arxiv.org/html/2607.14541v1)
- IJCAI 2026 综述：专门微调的 KernelCoder 在 KernelBench 第一级的 fast1 指标上只有 17%（一手，学术）— [IJCAI 2026](https://ijcai.org/proceedings/2026/895)
- 2026 年出现了专门质疑这类结果的论文，标题即"LLM 生成的内核真的比 PyTorch 快吗"（一手，本次只见标题未读正文）— [arXiv 2607.16241](https://arxiv.org/pdf/2607.16241)
- TorchNeuron 首版不支持动态形状，约 22,000 个上游 PyTorch 测试被跳过（部分算子没有原生实现）（二手转述）— [mindpattern 简报](https://mindpattern.ai/s/2026-10-20-pytorch-now-runs-on-trainium-and-tpus-without-a-rewrite-and-that-loosens-cuda-s-grip)
- Deepgram 那次迁移是与 AWS 生成式 AI 创新中心的"数月合作"（二手）— [同上](https://mindpattern.ai/s/2026-10-20-pytorch-now-runs-on-trainium-and-tpus-without-a-rewrite-and-that-loosens-cuda-s-grip)
- 行业博客的估计：把 vLLM 生产部署迁到 Trainium 或 TPU 约 2–6 周；自定义 CUDA 内核在 Trainium 上没有对应物，必须重写，没有转译器（二手，厂商相关博客，质量低，仅作方向参考）— [Spheron](https://www.spheron.network/blog/hyperscaler-custom-ai-chips-2026-trainium-tpu-maia-mtia-vs-nvidia-gpu/)；[vucense](https://vucense.com/tech-reviews/compute-chips/amazon-trainium-ai-chip-adoption-sovereign-silicon/)

### Inferences
- 要分两层看。**框架层**（PyTorch 能不能直接跑）：2026 年有实质进展，且是芯片厂商和 Meta 一起做的，不是 AI 自动写的。**内核层**（跑得够不够快）：AI 写的内核在最好情况下接近人写的，没有超过，且离硬件上限很远。文章说的"几天而不是一年做出一个内核"对应的是内核层，公开证据不支持它已经发生。`[INFERRED, MED]`
- 阿里那篇论文同时是正反两面的证据，而且它的场景（国产非 NVIDIA 加速器 + 出口管制下的被迫迁移）正是"换芯片"需求最强的地方。那里的结论是"能写对、追平、差一点"，不是"轻松超过"。
- 推进可移植性的人是谁：亚马逊、Google、Meta——都是自己有芯片要推的一方。这解释了动机，不否定事实。

### Gaps
- Anthropic、OpenAI、Meta、Microsoft 关于迁移成本和时间的**一手表态**：not found（搜到的全是二手博客转述）。
- 任何"用 AI 写内核把训练负载在几周内迁出 CUDA"的有记录案例：**not found**。
- Meta MTIA、Microsoft Maia、OpenAI/Broadcom 芯片的软件栈现状：本次未取到可靠来源。
- TorchTPU 论文和 PyTorch 官方博客原文未直接读，上面是转述。

---

## B2. 定制芯片与通用 GPU 的支出份额

### Takeaway
按**收入**算，Nvidia 2026 年仍占约 75%–84%（各家估计不一，多为二手博客）；按**出货量**算，定制芯片已占 AI 服务器约 28%，有机构预测 2027 年出货量超过 GPU。最硬的数字来自两家公司自己的财报：同一个季度里 Broadcom 的 AI 半导体收入相当于 Nvidia 数据中心收入的约 21%，一年前约 13%。

### Cited Findings
- Broadcom Q4 FY26（截至 2026-11-01）AI 半导体收入 $223 亿，同比 +245%（一手）— [Broadcom 8-K 附件](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm)
- Nvidia Q3 FY27 数据中心收入 $1,076 亿，总营收 $1,158 亿，同比 +103%；超大规模云厂商收入 $601 亿，环比 +23%；网络收入超过 $210 亿（二手，电话会报道）— [老虎证券电话会纪要](https://www.itiger.com/news/1137495589)；[StreetInsider 新闻稿转载](https://www.streetinsider.com/dr/news.php?gfv=1&id=27363954)
- TrendForce：2026 年 ASIC 服务器占 AI 服务器出货 27.8%，GPU 69.7%；到 2030 年 ASIC 接近 40%（二手）— [TrendForce](https://www.trendforce.com/news/2026/03/20/news-csps-accelerate-asic-push-in-2h26-challenging-nvidia-as-mediatek-guc-alchip-benefit/)
- MarketsandMarkets 汇总：2026 年定制 ASIC 出货增速 44.6%，通用 GPU 16.1%（二手）— [MarketsandMarkets](https://www.marketsandmarkets.com/Market-Reports/custom-ai-asic-market-130951669.html)
- DIGITIMES 预测：2027 年 ASIC 占高端云 AI 加速器**出货量** 60.7%，首次超过 GPU；Nvidia 出货份额从今年 48.8% 降到 33.1%（二手转二手）— [BigGo Finance](https://finance.biggo.com/news/fc88455b-8899-4a8f-b01b-70715901c3b4)
- Omdia 的时间点更晚：定制 ASIC 出货量 2028 年超过 GPU（1,050 万对 1,010 万颗）（二手）— [Omdia](https://omdia.tech.informa.com/blogs/2026/aug/2028-the-year-of-the-custom-asic-transition)
- 收入份额估计：一个跟踪站给 Nvidia 2026 年约 75%–81%、定制芯片约 12%–18%；另一个给 Nvidia 2024 年 87%、2025 年 85%、2026 年 83%–84%（二手，低知名度博客，互相不一致）— [alatirok](https://alatirok.com/ai-chip-market-share-2026/)；[tensorcore](https://tensorcore.si/ai-gpu-statistics/)
- Broadcom 把 FY27 AI 收入目标上调到 $1,250 亿（二手）— [SDxCentral](https://www.sdxcentral.com/news/broadcom-posts-record-q4-revenue-driven-by-booming-ai-chip-and-software-demand/)

### Inferences
- 自算比值：Broadcom AI 半导体 $223 亿 ÷ Nvidia 数据中心 $1,076 亿 ≈ 20.7% `[COMPUTED]`。一年前：Broadcom 约 $64.6 亿（由 +245% 倒推 `[COMPUTED]`）÷ Nvidia 数据中心约 $512 亿（Q3 FY26，`[KNOWN，未重核]`）≈ 12.6% `[COMPUTED]`。两家财季几乎重合（都在 10 月底、11 月初结束）。这个比值一年涨了约 8 个百分点。口径瑕疵：Broadcom 的数含 AI 网络芯片，Nvidia 的数含网络和整机柜；且没算 Marvell、MediaTek、Alchip、AMD。
- 出货量份额和收入份额差很大，是因为定制芯片单价低得多。"出货量 2027 年超过 GPU"和"Nvidia 仍拿七八成收入"可以同时成立，不矛盾。
- 没找到主流券商一致的 2027 年**收入**份额预测。

### Gaps
- 2027 年按收入口径的 ASIC 份额：**not found**（只有出货量口径）。
- TrendForce 2027 年数字：not found。
- 各云厂商自研芯片的内部采购额：不披露。

---

## B3. Nvidia 自己怎么讲差异化，以及毛利率

### Takeaway
Nvidia 现在讲的差异化是"计算、网络、系统、算法、软件一起设计"和每年一代的性价比提升，网络单季超过 $210 亿。被分析师直接问到定制芯片时，代理 CEO 没有正面回答。毛利率 Q3 仍是 74.9%，Q4 指引 71%–72%，公司把原因归到内存成本和新品爬坡，不是降价。

### Cited Findings
- Kress（代理 CEO）："在计算、网络、系统、算法和软件上的极致协同设计能力无人能及"；"网络继续扩张，第三季度收入超过 $210 亿"（二手，电话会纪要）— [老虎证券电话会纪要](https://www.itiger.com/news/1137495589)
- UBS 分析师 Timothy Arcuri 提问称"前沿模型公司正更激进地转向 ASIC，并把算力效率当成新的 KPI"；Kress 没有直接回应 ASIC，关于定价说"我认为我们的定价是经过充分考虑的，但那是以后的事"，没有给长期毛利率区间（二手）— [同上](https://www.itiger.com/news/1137495589)
- Kress 称每年在每瓦和每美元性能上有"阶跃式提升"，Vera Rubin 在 MLPerf Endpoints 上每瓦 token 数是 GB300 的 10 倍（二手，管理层说）— [同上](https://www.itiger.com/news/1137495589)
- 毛利率：Q2 FY27 为 75.0%；Q3 GAAP 74.8% / 非 GAAP 74.9%，高于指引，归因产品组合；Q4 指引 71%–72%，Kress 称"预计第四季度是毛利率底部"；FY28 为 72%–73%（二手）— [同上](https://www.itiger.com/news/1137495589)；[finviz 新闻稿转载](https://finviz.com/news/424319/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)
- 另有报道把 Q4 毛利率压力归因于内存成本上升和新品爬坡（二手）— [xenospectrum](https://xenospectrum.com/en/nvidia-fy2027-q3-data-center-growth/)
- Broadcom 同期毛利率也在降：Q4 73%，Q1 指引约 71%，报道归因于 AI 收入占比上升且含更多内存（二手）— [GuruFocus](https://www.gurufocus.com/news/9249090)

### Inferences
- 超大规模云厂商占 Nvidia 数据中心收入约 56% `[COMPUTED]`（$601 亿 ÷ $1,076 亿），与仓库 NVDA 档案一致。最大的客户群就是自研芯片最认真的那群人。
- Nvidia 的叙事重心已经从"CUDA"移到"整机柜 + 网络 + 年度节奏"。这本身和文章的说法方向一致：如果软件层的锁定在变弱，守得住的是系统层。但这是从措辞推出来的，电话会里有没有专门谈 CUDA，本次没读到。`[INFERRED, LOW]`
- 毛利率目前**不能**用来证明或证伪文章的说法：Nvidia 和 Broadcom 的毛利率同时下行、幅度相近、归因相同（内存），说明这一轮是成本侧的事。要看的是内存成本稳定之后毛利率回不回得去。`[INFERRED, MED]`

### Gaps
- Nvidia 电话会关于 CUDA / 软件护城河的原话：**not found**（全文未读完）。
- Nvidia 10-Q 延迟提交（见仓库 NVDA 档案），一手季报本次没有。
- Nvidia 软件单独收入：not found。

---

## B4. 结论：已知的、只是声称的、看什么能证实或证伪

### Takeaway
"芯片可互换"在 2026 年底是**一半事实、一半预言**：框架层的迁移成本确实在降、定制芯片的美元份额确实在升；但"AI 几天写出一个内核"没有公开的生产案例，Nvidia 的毛利率和增速也还没有显示出被替代的痕迹。对已持有 NVDA 的人，这是一条要定期读数的裂缝，不是已经发生的断裂。

### Cited Findings

**已知（有一手或多源一致的数字）**
- 定制芯片在美元上跑得比 Nvidia 快：Broadcom AI 半导体同比 +245%，Nvidia 总营收同比 +103% — [Broadcom 8-K](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm)；[老虎证券纪要](https://www.itiger.com/news/1137495589)
- PyTorch 原生后端已覆盖 Trainium（公开测试）和 TPU（论文）— [mindpattern 简报](https://mindpattern.ai/s/2026-10-20-pytorch-now-runs-on-trainium-and-tpus-without-a-rewrite-and-that-loosens-cuda-s-grip)
- AI agent 在非 NVIDIA 芯片上写的内核，最好能追平人写的线上版本（0.99 倍），达到硬件上限的 10.7% — [arXiv 2607.14541](https://arxiv.org/html/2607.14541v1)
- Nvidia 毛利率仍在 74.9%，下季指引 71%–72% — [老虎证券纪要](https://www.itiger.com/news/1137495589)
- EDA 两家订单和增速在升：SNPS 积压约 $140 亿，CDNS 全年增速指引 21% — [SNPS 8-K](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)；[CDNS 8-K](https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000116/cdns10262026ex9901.htm)

**只是声称（卖方或利益相关方自述，没有独立测量）**
- 验证效率 20 倍（Renesas / Synopsys）、RTL 验证循环快 40 倍（Nvidia / Cadence）— [TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)；[Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers)
- "用 agent 的客户需要更多许可证"（Synopsys CEO）— [TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)
- TorchTPU "性能有行业竞争力"（无基准数字）— [arXiv 2610.24161](https://arxiv.org/abs/2610.24161)
- "Q4 是毛利率底部"（Nvidia 代理 CEO）— [老虎证券纪要](https://www.itiger.com/news/1137495589)
- 文章本身的"几天做出一个内核"：未找到原文，也未找到支持它的案例。

### Inferences

**能证实文章说法的可观察量**（每条都能在财报或公开仓库里查到）
1. Broadcom AI 半导体收入 ÷ Nvidia 数据中心收入：现在约 21%，一年前约 13%。按 Broadcom Q1 FY27 指引 $260 亿和 Nvidia Q4 指引总营收 $1,300 亿看，下一季这个比值还会不会升，2027-02 下旬到 3 月初可知。
2. Nvidia Q1 FY28 毛利率指引低于 72%（仓库 NVDA 档案已有这条），且同期 Broadcom 毛利率企稳——说明压力不再是共同的内存成本，而是 Nvidia 自己的定价。
3. TorchNeuron 被跳过的上游测试数（现在约 22,000）大幅下降、支持动态形状并正式发布。
4. 有前沿实验室用自己的名义说"某个生产训练负载在几周内迁到了非 Nvidia 芯片"，并给出性能对比。
5. 内核基准上，无人工介入的 agent 稳定超过线上手写内核（阿里论文口径下 >1.0 倍且不是三个算子的小样本）。
6. Nvidia 超大规模客户收入占比（现在约 56%）连续下降而总量不降——说明大客户在分流。

**能证伪文章说法的可观察量**
1. Nvidia 毛利率按指引回到 72%–73% 且数据中心收入继续环比增长。
2. Broadcom 上调后的 FY27 AI 目标 $1,250 亿没有兑现，或定制芯片项目延期。
3. 一年后 TorchNeuron / TorchTPU 仍停在测试版，被跳过的测试没有明显减少。
4. 2027 年的内核基准论文结论仍是"追不上线上内核"。

**对 A 部分三家公司的含义**
- 文章两条主张对 EDA 的方向相反："更多公司设计芯片"利好工具和 IP 用量；"设计快 10 倍"可能压缩单项目的工具时长。目前订单数据支持前者占上风，后者没有数据。
- 如果"芯片可互换"为真，受损的不只是 Nvidia 的软件锁定，也包括每一家定制芯片的锁定——价值会流向每 token 成本最低的一方和不挑芯片的收费口（EDA、晶圆代工）。这是推断，不是文章说的。`[INFERRED, LOW]`

**发言者利益**：Elad Gil 是 AI 创业公司的投资人，"硬件可互换、设计加速"对芯片创业公司和 AI 设计工具创业公司的融资叙事有利；读者持有 NVDA 和半导体链，文章这一条与读者持仓利益**相反**。两边都不构成判断真假的依据，只说明各自会倾向于信什么。

### Gaps
- Elad Gil 原文：not found。他的原话是否有上下文限定（比如只指推理、只指某类芯片），无法判断。
- 本文没有给任何一家公司做估值判断，只列了估值事实；若要判断贵贱，需先按仓库的 valuation-assumptions 流程列假设表。
- 所有 2026-12-17 的价格和倍数来自同一个数据聚合站，未与第二个来源交叉核对。

---

`[RULES I BROKE]`：(1) 调研指引建议不超过 15 次工具调用，实际约 35 次，原因是要覆盖三家公司的多个季度加 B 部分四个子题。(2) 个别 `[KNOWN]` 数字（Nvidia 一年前数据中心收入约 $512 亿、Nvidia 2025-12 入股 Synopsys $20 亿）来自训练记忆，未在本次重核，已在文中标注。(3) 读取 sec.gov 的 8-K 附件用的是默认抓取工具，没有伪造 User-Agent，也没有运行 scripts/ 下任何脚本或任何 git 命令。
