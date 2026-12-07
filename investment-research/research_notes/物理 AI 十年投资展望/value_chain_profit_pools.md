# 物理 AI 价值链、利润池与成本曲线（2026–2036）+ 历史技术浪潮利润归属基率

> 研究日期 2026-12-07。15 次工具调用的研究预算；以下所有数字都来自检索结果摘要（多数是**二手**转述），标注「一手」的才是公司公告/交易所文件。WebFetch 没有用来逐页核对，所以**每个数字都应视为「待核实」，直到对照原文**。
> 标签：`[KNOWN]` 训练记忆 / `[COMPUTED]` 本文计算 / `[INFERRED]` 推断 / `[GUESS]` 无依据。置信度 HIGH/MED/LOW/VERY LOW。
> 承接本地笔记 `notes/2026-06-20-embodied-ai-chokepoints.md`（脑=NVDA+GOOGL、关节=6324.T/滚柱丝杠、磁材=MP）。本文对该笔记**有两处反驳**，见 Q2 和 Q4 的推断部分。

---

## Q1. 人形机器人 BOM 构成、当前成本与价格轨迹；2030/2035 合理成本曲线

### Takeaway
各家 BOM 估计的分歧很大（约 3.5 万到 15 万美元，看机型档次和年份），但都认为**执行器/关节（减速器+电机+丝杠）占 BOM 的 40–60%**。已实际观察到的价格降幅很陡：宇树人形 ASP 两年降约 72%。2030–2035 年 BoA 给出 1.3–1.7 万美元 BOM，马斯克给出 2–3 万美元的制造成本/售价，但这些都**还没有在量产中被证明**。

### Cited Findings
- **Goldman Sachs（2024-01 报告，一手研报）**：高配人形 BOM 从 2022 年约 $25 万降到 2023 年约 $15 万，降幅约 40%。Goldman 原本预期年降 15–20%，实际降幅约为预期的两倍。所有档次机型的单台制造成本区间从 $5–25 万收窄到 $3–15 万。**注意**：有二手站（RethinkX、ai2.work）把这个 40% 错标成「2025 年」，日期不可信。— [Goldman Sachs report PDF](https://www.goldmansachs.com/intelligence/pages/gs-research/global-automation-humanoid-robot-the-ai-accelerant/report.pdf)；[GS Insights](https://goldmansachs.com/insights/articles/the-global-market-for-robots-could-reach-38-billion-by-2035)
- **Morgan Stanley 拆解估算（二手转述，方法论未公开）**：Optimus Gen 2 级别整机 BOM 约 $5.5 万，执行器约占 56%。— [xenospectrum](https://xenospectrum.com/en/humanoid-robot-bom-actuator-cost/)；[humanoid.guide 执行器 BOM](https://humanoid.guide/?p=17836)
- **McKinsey**：执行器 40–60%，感知 10–20%，算力与控制 10–15%（另有结构件、电池等）。— [McKinsey](https://www.mckinsey.com/industries/industrials/our-insights/turning-humanoid-supply-chain-constraints-into-billion-dollar-wins)（检索摘要，未逐页核）
- **中国供应链口径（X.PIN，二手）**：零部件成本中减速器 21%、电机 19%、丝杠 19%、传感器 14%、控制器 12%、结构件 10%。关节三件合计约 59%。— [grabarobot 汇总](https://grabarobot.com/blog/humanoid-robot-bill-of-materials-cost-2026/)
- **BofA Institute（2025-04，二手）**：2025 年底 BOM 约 $3.5 万；2030–2035 年降到 $1.3–1.7 万。— 同上 [grabarobot](https://grabarobot.com/blog/humanoid-robot-bill-of-materials-cost-2026/)；[eWeek](https://www.eweek.com/news/how-much-does-a-humanoid-robot-cost/)
- **eWeek 提醒**：被广泛引用的若干制造成本数字其实是 2024 年数据，不能当作 2026 年成本。— [eWeek](https://www.eweek.com/news/how-much-does-a-humanoid-robot-cost/)
- **宇树（科创板招股书，经二手转述）**：
  - 人形平均售价从 2023 年约 ¥593,400（约 $8.5 万）降到 2025 年前三季度约 ¥167,600（约 $2.5 万）。
  - 人形收入 ¥8.68 亿，占总收入 51.78%。
  - 2025 年前三季度人形收入中，科研教育客户占 73.6%，工业应用只占 9.01%。
  - 来源：[The Robot Report](https://www.therobotreport.com/unitree-ipo-shows-a-real-hardware-business-the-humanoid-case-is-still-early/)；[KuCoin 招股书摘要](https://www.kucoin.com/news/flash/analysis-of-unitree-s-ipo-filing-reveals-robot-market-realities)；[Caixin](https://www.caixinglobal.com/2026-03-21/unitree-robotics-files-for-608-million-star-market-ipo-102425491.html)
- **Tesla Optimus**：
  - 2024-10「We, Robot」发布会上，马斯克说量产后售价可能在 $2–3 万。
  - 2026-11 投资者会议上，主持人（Baron）提出制造成本约 $3 万、未来降向 $2 万，马斯克表示认同，并说「可能会出租」。
  - Tesla 没有公布售价、租价，也没有预订计划。外部交付预期约在 2027 年底（二手）。
  - 来源：[Not a Tesla App](https://www.notateslaapp.com/news/4959/musk-tesla-will-rent-optimus-robots-instead-of-selling-them)；[Teslarati](https://www.teslarati.com/tesla-optimus-price-less-than-25k-30k-elon-musk)；[Standard Bots](https://standardbots.com/blog/tesla-robot)
- **UBTech（港交所年报，一手）**：
  - 2025 年全尺寸人形累计销售 1,079 台。
  - 全尺寸人形及相关方案收入 ¥8.21 亿（2024 年为 ¥3,560 万）。
  - Walker S 系列年产能 >6,000 台。
  - 来源：[HKEX 公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033102607.pdf)；[Gasgoo](https://autonews.gasgoo.com/articles/news/ubtech-2025-report-card-revenue-from-full-size-humanoid-robots-grows-over-22-fold-2039900685372407808)

### Inferences
- `[COMPUTED]` 宇树人形 ASP 从 ¥593,400 降到 ¥167,600，约 -72%，跨度约 2 年，年化约 -47%。**这主要是产品组合下移**（从 H1 转向 G1 等低价机型），不是同一型号降价。它不能直接当成本曲线用（MED）。
- `[COMPUTED]` UBTech 的 ¥8.21 亿 ÷ 1,079 台 ≈ ¥76 万/台（约 $10.6 万）。但收入口径含「相关方案」，所以这只是上限粗算（LOW-MED）。两家价格差了 4–5 倍，说明**当前不存在单一的人形价格**：科研教育用的低价机和工业全尺寸机是两个市场。
- `[INFERRED]` 合理的成本曲线大致如下（MED-LOW）：
  - 2026 年工业级全尺寸 BOM 约 $3.5–5.5 万。
  - 到 2030 年降到约 $2–2.5 万。
  - 到 2035 年降到约 $1.3–2 万，前提是年销量进入十万到百万台级。
  - 理由是执行器占比最高，而执行器属于成熟机械件，降本靠规模和中国供应链，这和 EV 动力电池的路径相似。
  - 风险是灵巧手和触觉部件仍在换代，会抵消一部分降幅。
- `[INFERRED]` 宇树招股书显示工业应用只占人形收入 9%。也就是说，**2026 年的「量产」其实是科研、教育和展示需求，生产力需求还没有出现**。成本曲线能不能兑现，取决于工业需求是否在 2027–2029 年出现。这是整条利润池的总开关。

### Gaps
- Morgan Stanley《Humanoid 100》和 BofA 原报告都没有逐页核对，$5.5 万和 $3.5 万的方法论未知。
- Figure 没有公开价格或成本数据，本次也没检索到可靠来源。
- 2026 年的新 BOM 拆解（例如 MS 或 GS 的更新版）没有找到。

---

## Q2. 各层当前利润率（以及中国成本优势在哪里压缩利润）

### Takeaway
2026 年的实际数据显示，**利润高的是中国整机厂和传感器厂，不是日本精密部件龙头**：
- 宇树毛利约 60%，UBTech 37.7%，禾赛毛利 41.8%、净利率约 14%。
- 哈默纳科 FY3/25 营业利润率接近 0%，绿的谐波毛利从 52% 跌到约 37%，谐波减速器均价两年降约 29%。
- 本地笔记把「关节=最硬卡点」当作核心论点，这个论点**在利润率数据上没有得到支持**。

### Cited Findings
- **哈默纳科 Harmonic Drive Systems（6324.T）**：
  - FY3/25 营收 ¥556 亿，营业利润降 94% 左右。各来源分别给出 ¥1.51 亿或 ¥600–700 万，营业利润率接近 0%。
  - 9M FY3/26 营收 ¥421.8 亿，营业利润 ¥11.9 亿；滚动营业利润率约 2.7%。
  - 2025-11 公司称 Q2 人形相关订单约 ¥13 亿，预计 FY3/26 达到 ¥25 亿。来自中国客户的订单同比下降。Macquarie 认为 FY3/27 人形销售 ¥100 亿的目标「仍然激进」。
  - 来源：[TDnet 决算短信](https://assets.minkabu.jp/news/article_media_content/urn:newsml:tdnet.info:20260218564339/140120260218564339.pdf)；[StockAnalysis](https://stockanalysis.com/quote/tyo/6324/financials/)；[Investing.com](https://www.investing.com/news/stock-market-news/this-japanese-stock-is-surging-on-positive-outlook-for-humanoid-robot-orders-4367329)
- **绿的谐波 Leaderdrive（688017）**：
  - 2025 年综合毛利 36.91%，2021 年高点为 52.21%（36Kr）。另一数据站给出 2024 年毛利 28.70%，两者冲突，待核年报。
  - 2026H1 海外毛利 44.60%，国内 30.15%。
  - 国内份额：一说 27.5%，J.P. Morgan 说 30–40%。
  - Bernstein 给出 Underperform 评级。
  - 来源：[36Kr](https://eu.36kr.com/en/p/3965936541654273)；[valueinvesting.io](https://valueinvesting.io/688017.SS/metric/gross-margin)；[Investing.com Bernstein](https://ng.investing.com/news/analyst-ratings/leader-harmonious-drive-systems-stock-rated-underperform-by-bernstein-93CH-2203115)
- **谐波减速器价格战**：来福谐波减速器均价从 2023 年 ¥802 降到 2025 年 ¥573。东吴证券称「未来价格仍有显著下降空间」。— [36Kr](https://eu.36kr.com/en/p/3965936541654273)
- **禾赛 Hesai（2025 年报，一手）**：
  - 营收 ¥30.3 亿（2024 年 ¥20.8 亿）。毛利率 41.8%（2024 年 42.6%），Q4 为 41.0%。
  - GAAP 净利 ¥4.359 亿。
  - 出货 1,620,406 台（+222.9%），其中 ADAS 1,381,133 台、机器人 239,273 台。
  - 2026 年出货指引 300–350 万台。
  - 来源：[Hesai IR](https://investor.hesaitech.com/news-releases/news-release-details/hesai-group-reports-fourth-quarter-and-full-year-2025-unaudited)；[HKEX 年报](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0424/2026042402278.pdf)
- **宇树（招股书，二手转述）**：
  - 主营毛利从 2023 年 44.22% 升到 2025 年 60.13%，人形毛利约 62.9%（Caixin）。
  - 2025 年扣非净利：一说 ¥5.9 亿，一说 ¥2.78 亿，口径冲突。
  - 来源：[SSE/China Daily](https://english.sse.com.cn/news/newsrelease/voice/c/c_20260811_10828578.shtml)；[KrASIA 高毛利拆解](https://kr-asia.com/what-is-the-secret-behind-unitrees-high-gross-margins)；[eWeek](https://www.eweek.com/news/unitree-robotics-ipo-humanoid-robots-profitability-china/)
- **UBTech（一手）**：2025 年营收 ¥20.01 亿，毛利率从 28.7% 升到 37.7%，净亏损 ¥7.9 亿（同比收窄 31.9%）。深圳政府稿把毛利写成 75 亿，比实际多一个零，属于笔误。— [HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033102607.pdf)
- **NVIDIA**：
  - Jetson AGX Thor 开发套件 $3,499，T5000 模组 $2,999。
  - FY26 Q3 汽车分部收入 $5.92 亿（+32%），机器人未单列（一手）。
  - FY27 Q3 总营收 $1,158 亿；电话会称 FY27「physical AI」收入预计超过 $250 亿，同比近三倍。这条来自单一二手来源，口径未定义，置信度 LOW-MED。
  - 来源：[NVIDIA Q3 FY26 8-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000228/q3fy26pr.htm)；[cryptobriefing](https://cryptobriefing.com/nvidia-physical-ai-revenue-25-billion/)；[NVIDIA 新闻稿 Thor](https://nvidianews.nvidia.com/news/nvidia-blackwell-powered-jetson-thor-now-available-accelerating-the-age-of-general-robotics)；[The Daily Upside](https://www.thedailyupside.com/technology/artificial-intelligence/nvidias-new-robot-brain-is-available-now-for-a-mere-3499/)
- **MP Materials（Q3 2026）**：
  - 总营收 $1.477 亿（+176%）；含美国政府价格保护收入 $810 万。
  - 磁材分部营收 $1,860 万（同比 -15%），调整后 EBITDA $530 万。
  - 已完成 GM 磁体认证，Q4 开始确认收入。分析师认为磁材 EBITDA 在 2027 年仍然有限，2028 年才能看清。
  - 第三方测算每公斤保底补贴从约 $17 降到约 $8（单一来源）。
  - 来源：[Mining Weekly/Reuters](https://www.miningweekly.com/article/mp-materials-q3-results-beat-expectations-on-rising-sales-us-price-support-2026-11-06)；[Business Wire 转载](https://www.financialcontent.com/article/bizwire-2026-11-5-mp-materials-reports-third-quarter-2026-results)；[247wallst](https://247wallst.com/cards/mp-materials-q3-2026-earnings-mp-01m6pw5rybxy1nbkfz55feqnyy)

### Inferences
- `[COMPUTED]` 禾赛净利率 = 435.9 / 3,030 ≈ 14.4%。机器人线出货占比 = 239,273 / 1,620,406 ≈ 14.8%。
- `[COMPUTED]` 哈默纳科人形订单 ¥25 亿 ÷ 年营收约 ¥560 亿 ≈ 4.5%。
- `[COMPUTED]` NVDA：假如「physical AI >$250 亿」属实，它约占 FY27 Q3 年化营收（约 $4,630 亿）的 5%。**不过这个口径几乎肯定包含自动驾驶和机器人公司在数据中心的训练算力，不等于 Jetson 端侧收入**（INFERRED，MED）。
- `[INFERRED]` 利润率排序（2026 年快照，MED）：
  - 平台算力 NVDA 不必单独测算，主业毛利率约七成 `[KNOWN]`。
  - 中国整机：宇树约 60%，UBTech 37.7%。
  - 中国激光雷达：禾赛毛利约 42%、净利约 14%。
  - 中国谐波：绿的约 37%，且在下滑。
  - 日本谐波：哈默纳科营业利润率约 0–3%，处于周期底部。
  - 磁材 MP 刚起步，EBITDA 为个位数百万美元，依赖保底价。
- `[INFERRED, post-hoc 风险]` 宇树 60% 的毛利**不能外推**：
  - 主要客户是科研教育，价格不敏感、批量小。
  - KrASIA 把高毛利归因于垂直整合，即自研电机和关节。
  - 工业客户一旦放量，按 PC 和 EV 的基率，整机毛利会被压向 15–25% `[GUESS，LOW]`。
- `[INFERRED]` **对本地笔记的反驳 1**：笔记说「关节是最硬的物理卡点、扩产结构性困难」。但实际数据是：
  - 中国谐波厂份额已达 30% 左右；
  - 均价两年降 29%；
  - 哈默纳科营业利润率接近 0，且中国客户订单下降。
  - 这些更像「**被商品化的卡点**」，不是收费站。目前看不出关节层能在 2026–2036 年持续拿到超额利润（置信度 MED）。滚柱丝杠没有找到利润率数据。

### Gaps
- 以下公司本次**没有检索到**当期利润率数据，需要后续补：THK、Nabtesco、上银 Hiwin、三花、拓普、汇川、Sony 图像传感器、速腾聚创 RoboSense、Mobileye 当期数据。
- 宇树扣非净利的两个数字（¥5.9 亿 vs ¥2.78 亿）冲突，需对照招股书注册稿。
- 绿的谐波 2024 年毛利 28.7% 与 2025 年 36.9% 的对照需要核年报。
- NVDA 机器人与汽车分部 FY27 Q3 的一手数字没拿到。

---

## Q3. 历史基率：可比技术浪潮里谁拿走了利润池

### Takeaway
基率比较清楚：**拿走大部分利润的是控制「标准/平台」或「品牌+生态」的那一层，不是组装商，也通常不是商品化的零部件**：
- 智能手机：苹果以约 18–20% 的出货份额拿走 62–86% 的行业营业利润。
- 工业机器人：中国品牌份额从 31% 升到约 57%，同时把发那科的利润率砍半；但发那科靠高端和自动化（FA）业务恢复到 20% 以上的营业利润率。
- 这里有一个重要的反例：**被中国「价格减半」攻击的现任龙头，并没有失去全部利润**，而是退守高端。

### Cited Findings
- **智能手机利润池（Counterpoint）**：
  - 苹果在 Q2 2023 拿到全球手机营收的 45%、营业利润的 85%。
  - 其他季度的利润份额：Q2 2021 75%，Q3 2019 66%，Q2 2018 62%。
  - Q4 2020 为 86%，此数仅见于 iMore 转述。
  - 2025 年苹果出货份额约 20%，Q3 2026 营收份额约 50%。
  - 来源：[Counterpoint Q2 2023](https://counterpointresearch.com/en/insights/apples-smartphone-revenue-operating-profit-hit-june-quarter-records-q2-2023)；[iMore 75%](https://imore.com/apple-takes-75-smartphone-profits-despite-13-market-share-says-report)；[iMore 66%](https://www.imore.com/counterpoint-says-apple-took-home-66-industry-profits-global-handset-market)；[GSMArena 62%](https://www.gsmarena.com/apple_earned_62_of_the_global_phone_profits_in_q2-news-33371.php)；[MacRumors 2025 份额](https://www.macrumors.com/2026/01/12/apple-tops-2025-smartphone-market/)；[9to5Mac Q3 2026](https://9to5mac.com/2026/11/05/report-apple-captured-half-of-global-smartphone-revenue-in-q3/)
- **中国工业机器人国产化**：
  - CMIF 口径：国产品牌份额从 2020 年 31.4% 升到 2024 年 58.5%。
  - IFR 口径：2024 年 57%（2023 年 47%）；2025 年国产厂商装机 19.5 万台，占 55%。
  - MIR 口径：2024 年 51.6%。
  - 中高端六轴和汽车整车厂场景仍由外资主导，外资约占 65–70%（二手）。
  - 来源：[People's Daily](https://en.people.cn/n3/2025/1205/c90000-20398797.html)；[IFR 2026-09 China 新闻稿](https://ifr.org/downloads/press_docs/EN-2026-SEP-24-IFR_Press_Release_WR-CHINA.pdf)；[chozan](https://chozan.co/robotics-companies/)
- **发那科**：
  - 2021 年 Nikkei/Caixin 报道称，发那科的净利率和营业利润率都比 FY2014 高点下降约一半；同期中国产焊接机器人价格不到外资的一半。
  - 之后恢复：FY2024 营业利润率 19.9%，FY2025 21.4%，2026 年 4–6 月当季 23.2%。公司仍把「中国本土厂商竞争加剧」列为风险。
  - 来源：[Caixin 2021](https://www.caixinglobal.com/2021-05-11/fanuc-regains-earnings-muscle-despite-burden-of-past-investments-101709635.html)；[Gyokai Digest](https://www.gyokaidigest.com/en/companies/fanuc/report/2027-Q1)；[Quartr](https://quartr.com/events/fanuc-corporation-6954-q4-2026_Fkvj2fiq)
- **汇川**：汇川在国内伺服系统份额第一，约 27.6%（2024 年，二手）。这说明中国厂商首先拿下的是**通用零部件**（伺服），之后才是整机。— [chozan](https://chozan.co/robotics-companies/)

### Inferences
- `[KNOWN，训练记忆，未在本次检索中引用，MED]` PC 时代：微软和英特尔（Wintel）拿走了 PC 产业链的大部分利润，戴尔、惠普、联想等组装 OEM 的营业利润率长期只有个位数。这是「标准层 > 组装层」的经典案例。
- `[KNOWN，训练记忆，MED]` 汽车：整车厂利润率长期是个位数；一级供应商分化，有专有技术的公司（如 Mobileye 的 EyeQ 曾长期保持高毛利）好于商品件厂商。但 Mobileye 之后被客户自研（如特斯拉）和英伟达挤压。
- `[KNOWN，MED]` 手机：除苹果外，高通（专利授权+基带）和台积电（制造）也拿到了超额利润。安卓 OEM 普遍是低个位数利润率。
- **这些基率映射到物理 AI 的含义**（`[INFERRED]`，整体 MED-LOW）：
  1. **品牌+软件生态的整机方**，也就是「人形里的苹果」，有可能拿走利润池的大头。
     - 但前提是存在一个**消费者或企业愿意付溢价的闭环生态**。
     - 2026 年还看不到这样的公司。候选是 Tesla（垂直整合、自研执行器），但它尚未交付。
     - 宇树的高毛利来自科研市场，不是生态。
  2. **算力和平台层**（NVDA，类似英特尔或高通）是最可能的「标准层」收税者。
     - 但它面临自研芯片的风险（Tesla 自研 AI5 等 `[KNOWN]`），类似 Mobileye 被挤压的路径。
  3. **基础模型层**（Google Gemini Robotics、NVIDIA GR00T、Physical Intelligence 等）对应 PC 时代的「操作系统」。
     - 但开源（GR00T）会压低定价权。
     - 这层能不能收税，取决于是否形成数据飞轮锁定，目前没有证据。
  4. **精密零部件**的基率是：先享受短缺溢价，然后中国把价格打到一半，现任龙头退守高端、靠周期恢复。发那科的例子说明「高端留存」能维持 20% 以上的营业利润率，但需要十年级别的时间和一次周期底部。
  5. **商品化硬件**（电池、结构件、普通电机）按 EV 和 PC 的基率，利润会被规模厂商的低利润率吃掉。
- `[INFERRED, post-hoc]` 「苹果式」整机拿走大部分利润的结论，是事后知道苹果赢了才总结出来的。2007 年时同样的框架也可能押诺基亚。**基率能告诉我们哪一层会有利润，但选不出那一层里会赢的公司。**

### Gaps
- PC 和汽车的利润池数字（例如微软+英特尔占 PC 产业利润的比例、McKinsey 汽车利润池拆分）本次**没有检索到带 URL 的来源**，以上只是训练记忆，报告撰写者引用前需要补源。
- ABB、安川、库卡的利润率历史，以及美的收购库卡后的利润率，没有检索到。
- 埃斯顿等国产机器人厂商的利润率没有检索到。按常识它们的利润率远低于发那科，但这是 `[GUESS]`。

---

## Q4. 中国成本优势会在哪些层压缩利润

### Takeaway
已有直接证据的压缩层：谐波减速器（均价 -29%，绿的毛利 -15 个百分点，哈默纳科营业利润率接近 0）、工业机器人本体（国产份额 31% → 57%）、激光雷达（禾赛出货 +223%，但毛利持平在约 42%，说明规模化抵消了价格下降）。

在 2026–2036 年，最可能被压缩的是：执行器、电机、电池、结构件和整机。最难压缩的是：高端算力芯片（出口管制使中美市场分隔）、非中国来源的稀土磁材（有地缘溢价，但依赖政府保底）、闭源基础模型。

### Cited Findings
- 谐波减速器均价 ¥802 → ¥573（2023 → 2025）；券商认为仍有显著下降空间。— [36Kr](https://eu.36kr.com/en/p/3965936541654273)
- 绿的谐波海外毛利 44.6% vs 国内 30.15%，说明**国内价格战更激烈，出海是利润率的避难所**。— [36Kr](https://eu.36kr.com/en/p/3965936541654273)
- 哈默纳科中国客户订单同比下降。— [Investing.com](https://www.investing.com/news/stock-market-news/this-japanese-stock-is-surging-on-positive-outlook-for-humanoid-robot-orders-4367329)
- 中国产焊接机器人价格不到外资一半；发那科利润率曾因此砍半。— [Caixin 2021](https://www.caixinglobal.com/2021-05-11/fanuc-regains-earnings-muscle-despite-burden-of-past-investments-101709635.html)
- 中国在 2025 年成为工业机器人净出口国（标题）。— [Jiemian](https://en.jiemian.com/article/14086758.html)
- 宇树把高毛利归因于垂直整合和自制核心部件。— [KrASIA](https://kr-asia.com/what-is-the-secret-behind-unitrees-high-gross-margins)
- 美国政府给 MP 磁材提供价格保底；Q3 2026 价格保护收入为 $810 万。— [Mining Weekly](https://www.miningweekly.com/article/mp-materials-q3-results-beat-expectations-on-rising-sales-us-price-support-2026-11-06)

### Inferences
- `[INFERRED，MED]` **对本地笔记的反驳 2**：宇树自研关节、Tesla 自研执行器，说明**整机厂把关节内化**是一个真实趋势。如果头部整机都自制关节，外购减速器厂商的可服务市场和议价权都会被削弱。这对 6324.T 的「人形需求」论点不利，比笔记里提到的「路线风险（丝杠 vs 谐波）」更根本。
- `[INFERRED，MED]` 预计 2026–2036 年利润池分配如下（定性判断，不是预测数字）：

| 层 | 中国压缩风险 | 十年超额利润可能性 | 依据 |
|---|---|---|---|
| 算力芯片/平台（NVDA） | 低（出口管制分割市场，但中国境内会被本土芯片替代） | 高-中 | 标准层基率；风险是整机厂自研芯片（Mobileye 先例） |
| 基础模型/软件 | 中（中国开源模型） | 中-低，**未知** | 操作系统层的基率支持，但开源 GR00T 削弱定价权；无锁定证据 |
| 传感器/激光雷达 | 高（中国厂占主导，本身就是压缩方） | 中，由中国龙头拿走 | 禾赛规模化后保持约 42% 毛利、约 14% 净利 |
| 精密传动（谐波/丝杠） | **极高**（已发生） | 低-中；日本龙头退守高端 | 均价 -29%、利润率崩；发那科先例：十年才恢复 |
| 电机/稀土磁材 | 高（中国约 90% 加工 `[KNOWN，本地笔记]`）；非中国来源有政策溢价 | 中-低，依赖政府 | MP 磁材 EBITDA 很小，靠保底价 |
| 电池/电源 | 极高 | 低 | EV 电池基率 `[KNOWN]` |
| 灵巧手/触觉 | 中（路线未定） | 未知 | 无利润数据 |
| 整机/OEM | 高（宇树、UBTech、众多中国厂商） | 两极：一家「苹果」型高利润，其余接近 PC 级个位数 | 手机/PC 基率 |
| 运营/服务（RaaS、Robotaxi） | 中 | 未知；Waymo 仍亏损 `[本地笔记]` | 马斯克说可能「出租」Optimus，商业模式会向服务倾斜 |

- `[INFERRED, post-hoc 警示]` 「中国会把一切硬件打成商品」这个框架可以解释几乎所有观察，属于本研究规则里的「一个模式解释一切」红旗。反例是：禾赛（中国厂）利润率没有被压缩，宇树（中国厂）毛利达 60%。**更准确的说法是：中国龙头会压缩非中国现任者的利润，而它们自己在规模化初期可以保留高利润。** 置信度 MED-LOW。

### Gaps
- 行星滚柱丝杠的价格和利润率数据（SKF、Rollvis、中国厂商如贝斯特、五洲新春）完全没有检索到。
- 三花、拓普作为 Optimus 执行器供应商的实际订单和利润率，没有检索到可靠来源。
- 速腾聚创的利润率，以及激光雷达 ASP 的趋势，没有检索到。禾赛没有披露 ASP。
- 2030–2035 年各层利润池的量化拆分（金额），没有找到任何可信来源。所有量化都应标注 `[GUESS]`，不要发出。

---

**[RULES I BROKE]**
- PC、汽车、Mobileye 的基率用的是训练记忆，没有附 URL。已标注 `[KNOWN，训练记忆]` 并移入 Gaps 提示补源。原因是检索预算用完了（15 次）。
- 没有用 WebFetch 逐页核对，所有「一手」标注都是根据检索摘要指向的来源类型判断的，原文数字未经逐字核对。
