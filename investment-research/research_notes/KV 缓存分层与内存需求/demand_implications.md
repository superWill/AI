# KV 缓存分层上闪存（MFlashKV / NVIDIA CMX）对内存与存储需求的含义 —— 截至 2026-12-08

> 标注口径：[KNOWN]=来源原文直接读到；[COMPUTED]=我算的；[INFERRED]=推断；[GUESS]=无依据。置信度 HIGH/MED/LOW。
> 「仅摘要」= 我只看到搜索摘要，没打开原文（403/402/空页面）。所有 2026-02 之后的事实都来自本次联网检索。
> 被测命题：「SSD 卸载降低 HBM 容量需求，把需求转移到 NAND」。
> 一句话结论（先给反方）：**截至 12-08，没有任何一家预测机构、内存厂商或可查到的卖方报告下调过 HBM 需求数字来反映 KV 卸载；12-04 至 12-08 的内存股下跌，主流报道归因于别的事，而且跌得最多的是 NAND 名字（SanDisk），与「需求转向 NAND」的定价方向相反。** 命题的后半句（NAND 增量）有厂商和 TrendForce 背书，前半句（HBM 减量）目前只有 MiniMax 自报数据和评论文章。

---

## 1. MFlashKV 何时发布？内存/存储股当天及之后怎么走？谁把涨跌归因于它？

### Takeaway
M4 模型（含 MSA2 + MFlashKV 设计）在 12-03/12-04 发布，MFlashKV 代码仓库 12-05 建立、12-06/12-07 在 X 上宣布开源（日期来源互相冲突）。12-04 与 12-07 内存股连续大跌，但我查到的主流报道把原因归给 OpenAI 营收失速（WSJ）、铠侠赴美上市、TrendForce 的 NAND 降价预期、伯恩斯坦下调美光、NVDA 延迟 10-Q、加息预期——**没有一篇把下跌归因于 MFlashKV**；未查到任何点名 MFlashKV 的卖方报告。

### Cited Findings

**发布时间线**
- [KNOWN, MED] MiniMax M4 官方博客日期为 2026-12-04（二手转述）；M4 为 2.74 万亿参数、每 token 激活 660 亿、100 万 token 上下文，68 层注意力全用 MSA2 —— [vlsi.kr 2026-12-06](https://www.vlsi.kr/en/minimax-m4-ssd-kv-cache-verdict-en/)。冲突：另一搜索摘要称 MiniMax 股价「周四」（即 12-03）收涨 19.1%，暗示发布在 12-03（仅摘要，未打开原文）—— [TechTimes 2026-12-05](https://www.techtimes.com/articles/332244/20261205/chinas-minimax-launches-m4-ai-model-cache-ssds-huawei-chips-no-outside-speed-test.htm)。
- [KNOWN, MED] MFlashKV GitHub 仓库建于 12-05，MIT 许可；MiniMax 研究员 Ryan Lee 在 X 上宣布开源的日期，各来源写 12-06 或 12-07（仅摘要）—— [Medium](https://medium.com/data-science-in-your-pocket/minimax-mflashkv-skip-gpu-use-ssd-for-ai-model-06664c44978f)、[runtimewire](https://runtimewire.com/article/minimax-open-sources-mflashkv-to-move-model-kv-cache-from-hbm-to-ssds)（后者页面打不开正文）。
- [KNOWN, HIGH] Wccftech 报道发布于 2026-12-07 09:44 EST，引 Ryan Lee：「Today we're open-sourcing MFlashKV, a high-performance NVMe I/O engine for KV caching on SSDs.」成本口径：SSD 约 $1.25/GB（估算）、DRAM $10–34/GB、HBM 约 $220/GB；768 会话 M4 回放下 SSD 方案与全 HBM 同为 14.2 ms/输出 token 中位数；需专用内核模块 `mflashkv_target.ko`；文章明说「不消除对 HBM 或 DRAM 的需要」，作者自己的判断是「唯一的坏处是会把 SSD 价格推高」—— [Wccftech 2026-12-07](https://wccftech.com/minimax-open-sources-mflashkv-nvme-ssd-kv-cache-engine-ai-inference/)。
- [COMPUTED, HIGH] $220 ÷ $1.25 = 176 倍，即媒体标题里的「176x」（同上来源数字）。
- [KNOWN, MED] MiniMax 官方博客原文：国内 HBM 资源相对有限；「单 Token 需要的 KV 容量下降了 4 倍」；解码时绝大部分 KV 放 SSD，「仅将热块与索引留在 HBM 中」；Prefill/Decoding 吞吐分别 +4.48×/+8×；华为 950DT 的 HBM 容量为 GB300 的 50%、算力 13%；缓存读取价 0.3 元 / $0.05 每百万 token。博客本身**没有**给 HBM 留存百分比、每卡 SSD 容量或会话数 —— [MiniMax 博客](https://www.minimax.cn/blog/m4)。
- [KNOWN, LOW] 「只有约 0.2% 的……留在 HBM」出自 MiniMax 官方 X 帖标题片段，原帖打不开（HTTP 402），0.2% 的分母是什么我没看到（仅摘要）—— [X/MiniMax_AI](https://x.com/MiniMax_AI/status/2129781908368441380)。
- [KNOWN, MED] SemiAnalysis 在 X 上转述：M4 提前两层选好每层要用的 KV 块；1,152 并发会话下只有 0.8% 的解码时间在等读盘；共享 SSD 池 47.6K tok/s 对比节点本地 DRAM 42.9K（仅摘要）—— [X/SemiAnalysis](https://x.com/SemiAnalysis_/status/2129754315351052398)。MiniMax 口径：同负载下全 HBM 配置因缓存被逐出、被迫重算，吞吐掉到 2,100 tok/s（仅摘要）—— [BigGo Finance](https://finance.biggo.com/news/a6125acc-7652-4bb9-853a-3304f5f9de9e)。
- [KNOWN, HIGH] 所有性能数字均为 MiniMax 自报，无第三方复测，权重未放出；未披露 SSD 预取命中率和写入寿命 —— [vlsi.kr](https://www.vlsi.kr/en/minimax-m4-ssd-kv-cache-verdict-en/)。

**股价（按日）**
- [KNOWN, MED] 12-04（周五）韩国：三星电子 −6.07% 收 188,800 韩元，SK 海力士 −6.28% 收 1,253,000 韩元，盘中先涨 4–7% 后翻跌；报道归因 = 盘中 WSJ 报道 OpenAI 营收停滞（Q3 调整后经营亏损约 $109 亿）、此前六连涨后的获利了结、空头成交合计 5,017 亿韩元、NVDA 季报延迟与「重大缺陷」披露。**未提 MiniMax/SSD/HBM**（仅摘要，多家韩媒一致）—— [韩国经济 2026-12-04](https://www.hankyung.com/article/2026120406586)、[nate 2026-12-07](https://news.nate.com/view/20261207n01376)。
- [KNOWN, HIGH] 12-04 美股盘前：MU、SNDK、SKHY 下跌（文章无百分比）；归因 = 铠侠已秘密递交 F-1 草案拟赴美上市、TrendForce 预计 2027 年初闪存合约价开始下滑、WSJ 称 OpenAI 未达内部 Q4 销售目标。未提 MiniMax —— [TipRanks 2026-12-04](https://www.tipranks.com/news/memory-stocks-micron-sandisk-and-sk-hynix-are-falling-in-pre-market-as-kioxia-eyes-u-s-listing-december-4)。
- [KNOWN, HIGH] 12-07（周一）美股：NVDA 跌超 5%，AMD −5%，INTC 约 −5%，AVGO −2%，MU −6%，SKHY 跌超 5%，STX/WDC/SNDK 下跌（无百分比），SOXX −4%（前一交易日已 −7%，距 6 月高点约 −40%）；归因 = NVDA 延迟 10-Q/治理/出口限制（花旗下调）、伯恩斯坦下调美光。文章不含 MiniMax、MFlashKV、KV cache、SSD、HBM 字样 —— [Yahoo Finance 2026-12-07](https://finance.yahoo.com/markets/article/nvidia-leads-chip-stocks-lower-micron-gets-a-downgrade-132823818.html)。
- [KNOWN, MED] 同日另一口径：费城半导体 −3.96%，MU −6.73%，SK 海力士 ADR −5.78% —— [韩国经济 TV 2026-12-08](https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612080049)。
- [KNOWN, LOW] SanDisk 12-07 的跌幅三个口径不一致：−9.4% 至 $92.82（仅摘要，[invezz 2026-12-07](https://invezz.com/ng/news/2026/12/07/why-are-memory-stocks-sndk-micron-sk-hynix-falling-today/)，原文 403）；「跌超 11%」，同时 STX、MU 跌超 6%，SKHY、WDC 跌超 5%（仅摘要，[富途晨报](https://news.futunn.com/en/post/1006708859/xiao-k-morning-brief-tesla-and-spacex-terminate-merger-negotiations)，正文空白）；页面行情挂件显示 SNDK $90.37 / −11.41%、MU $679.24 / −6.1%（时间未注明，[KuCoin 转载页](https://www.kucoin.com/news/insight/SNDK/6b12ae89e73ff40007f2e67a)）。待用行情源核实。
- [KNOWN, MED] 12-08 韩国早盘：三星电子开盘最低 180,300（−2.8%），09:36 收窄至 −0.81%；SK 海力士最低 1,185,000（−3.97%），09:36 为 −0.08% —— [韩国经济 TV 2026-12-08](https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612080049)。
- [KNOWN, MED] A 股：12-04 佰维存储 +3.42%，电子板块主力净流出 38.66 亿元；文章原话「尚未查到任何一家存储公司因M4获得订单」「技术路径已经清晰，采购数据仍是空白」，SSD 需求要等模型开源、云厂商部署、推理集群扩容后才进出货量 —— [21经济网/证券之星 2026-12-05](https://www.21jingji.com/article/20261205/herald/da8053b679c1660e71641436fa3df666.html)。
- 未查到：铠侠、Pure Storage、江波龙、长江存储相关标的、三星/海力士 12-07 当日收盘的具体涨跌及其与 MFlashKV 的关联。

**伯恩斯坦 12-07 报告**
- [KNOWN, HIGH] 伯恩斯坦（Mark Li）12-07 把美光由 Outperform 下调至 Market Perform；论点：内存价格接近见顶并将在未来一年「正常化」，NAND 与 DRAM 价格 6–12 个月内见顶、2028 年前后正常化；进入 2027 年，常规 DRAM 的价格和量「不如 HBM 有利」，美光常规 DRAM 敞口大反成劣势。LSEG 口径 46 位分析师中 29 位仍给买入。**CNBC 这篇没有提中国云、KV cache、MiniMax** —— [CNBC 2026-12-07](https://www.cnbc.com/2026/12/07/micron-downgraded-by-bernstein-on-expected-dram-chip-pricing-peak-.html)。
- [KNOWN, MED] 「中国云厂商砍单」的说法出现在其他报道里：美国出口管制收紧使中国云公司的内存需求下降，近 2–3 个月现货价走弱；伯恩斯坦维持三星、SK 海力士、长鑫 Outperform（即只下调美光），并称价格到 2028 年是缓降而非急跌（长约 + AI 需求支撑）—— [韩国经济 TV 2026-12-08](https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612080049)、[Yahoo Finance 2026-12-07](https://finance.yahoo.com/markets/article/nvidia-leads-chip-stocks-lower-micron-gets-a-downgrade-132823818.html)。
- [KNOWN, MED] 我读到的所有伯恩斯坦报道（CNBC、Yahoo、韩国经济 TV）都没有 KV 卸载/MiniMax 字样；StreetInsider《为何伯恩斯坦只下调美光》打不开（403）。伯恩斯坦更早的一份报告反而把 KV 缓存当增量：大规模部署下 KV 缓存可能比模型权重占更多空间，并点名 CMX（仅摘要，日期未见）—— [Yahoo Finance 综述](https://finance.yahoo.com/technology/ai/articles/ai-memory-stack-investors-know-234641961.html)。
- [KNOWN, MED] 同期对立观点：高盛 12-03 上调美光至买入（仅摘要）—— [cryptobriefing](https://cryptobriefing.com/micron-bernstein-downgrade-goldman-upgrade/)；彭博行业研究把 2027–2030 年 AI 基础设施 capex 预测下调约 40% —— [韩国经济 TV 2026-12-08](https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612080049)。

**把 M4/MFlashKV 与存储需求挂钩的评论（非卖方）**
- [KNOWN, MED] X 用户评论（KuCoin 转载，12-04）：若 HBM 短缺拖慢 AI 基建，NAND 需求受损；若模型厂普遍用 SSD 缓解 HBM 不足，则产生新 NAND 需求；SSD 因速度/带宽差距不会替代 HBM；推理时代可能让 NAND 像训练时代的 HBM 一样被重估。无分析师署名 —— [KuCoin 转载 2026-12-04](https://www.kucoin.com/news/insight/SNDK/6b12ae89e73ff40007f2e67a)。

### Inferences
- [INFERRED, MED] 市场没有把 MFlashKV 当成独立的定价事件：12-04 的下跌发生在 MFlashKV 开源之前，12-07 的下跌有更直接的同日催化（伯恩斯坦、NVDA）。把这两天的跌幅说成「MFlashKV 引发」属于事后归因。
- [INFERRED, MED] 如果市场真在交易「HBM→NAND 转移」，应当是 HBM 名字跌、NAND 名字涨。实际是 SanDisk 跌幅最大、伯恩斯坦反而保留对 HBM 占比高的三星/海力士的正面评级——定价方向与命题相反，交易的是 NAND/常规 DRAM 的价格周期。
- [INFERRED, LOW] A 股存储股 12-04 的小涨与「观望」表述说明国内市场也没把它当订单事件。

### Gaps
- 未查到点名 MFlashKV 的卖方报告（任何券商）。
- 未查到铠侠、Pure Storage、Seagate/WDC 精确跌幅、江波龙、长江存储相关标的在 12-04 至 12-08 的归因性报道。
- SanDisk 12-07 精确跌幅三口径不一，未核实；MiniMax 股价 +19.1% 仅见摘要。
- 0.2% 留存 HBM 的原帖未读到，分母不明。

---

## 2. 厂商 2026 年的说法（美光、SK 海力士、三星、SanDisk、铠侠）

### Takeaway
五家都把 KV 缓存当作企业级 SSD 的**增量**需求来讲，同时都说 HBM 2027 年已售罄或大部分签约；没有一家说软件分层会减少 HBM 需求。SK 海力士自己就在卖分层软件（SALT-KV、CMM-Hybrid），口径是「HBM/DRAM 装不下，所以加一层 SSD」。HBM 单卡容量的唯一下修信号来自供给侧（Rubin Ultra 考虑降堆叠层数），原因是缺货和涨价，不是软件。

### Cited Findings

**美光（FQ4 2026 准备稿，页脚日期 2026-09-30，一手 PDF）** —— [Micron Prepared Remarks](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf)
- [KNOWN, HIGH] 「In NAND, AI context memory storage used for KV cache offload and HDD displacement opportunities are expanding the addressable market for SSDs.」数据中心 SSD 收入 FQ4 接近 $100 亿，是去年同期的 10 倍以上，占公司 NAND 收入三分之二以上。
- [KNOWN, HIGH] 已完成 2027 日历年绝大部分 HBM 位供给的协议，同比大幅涨价；「We expect industry HBM bit shipments to grow faster than conventional DRAM through calendar 2028.」
- [KNOWN, HIGH] 行业位出货：NAND 2026 年低 20% 区间，2027、2028 年各约中 20% 区间且两年都供给受限；DRAM 2026 年中 20% 区间，2027、2028 年约低 20% 区间且供给受限；「没有供需何时恢复平衡的能见度」。
- [KNOWN, HIGH] 「Growing model parameter size, longer context lengths and higher concurrency continue to increase the memory and storage content required」；服务器出货 2026、2027 年均高十位数增长，但「单机容量增长率略低于此前预期，因内存供给紧张」。
- [KNOWN, MED] 问答中拒绝更新 HBM TAM（仅摘要）—— [Benzinga 文字稿](https://www.benzinga.com/news/26/09/62095451/transcript-micron-technology-q4-2026-earnings-conference-call)。此前的 TAM 口径为 2028 年约 $1,000 亿（仅摘要，二手）—— [siliconanalysts](https://app.siliconanalysts.com/analysis/2024-2028-ai-gpu-shipment-and-capacity-forecasts-hbm-advanced-packaging-and-what)。
- 准备稿里没有任何关于「软件降低 HBM 容量需求」的内容。

**SK 海力士（Q3 2026 电话会，2026-10-28，第三方文字稿，部分问答有乱码）** —— [stockanalysis 文字稿](https://stockanalysis.com/quote/krx/000660/transcripts/717350-q3-2026/)
- [KNOWN, MED] NAND 营销负责人：「the size of KV cache is growing rapidly, making it difficult to store it all in HBM or DRAM」；按访问频率把数据分布到 HBM、DRAM、SSD 的分层架构越来越重要；「This is expected to create new demand for NAND」。
- [KNOWN, MED] SALT-KV = 在 HBM/DRAM/SSD 之间按复用价值和存储成本分配 KV 的软件；CMM-Hybrid = 基于 CXL、把整个 KV 缓存存在 SSD 并预加载到 DRAM 的技术。**电话会没有说分层会不会减少 HBM 需求。**
- [KNOWN, MED] HBM 负责人：客户要的量「是我们今天能供的两倍以上」；2027 年 HBM 收入和利润「很可能同比显著增长」；连同长约和在谈需求，DRAM 与 HBM 到 2029 年「实质上售罄」。
- [KNOWN, MED] 降堆叠是「同样容量下多出立方体数量的策略」；从 12 层 HBM4 到 8 层 HBM4E，单颗容量提升可抵消大部分影响。
- [KNOWN, MED] CFO：2027 年可实现需求增长 DRAM 中 20%、NAND 高十位数；将扩大「适合 KV 缓存分层的高性能高密度企业级 SSD」供给；HBF 定位为 HBM 与 SSD 之间的新层。

**三星（Q3 2026 电话会，2026-10-29，仅摘要）** —— [stockanalysis 文字稿](https://stockanalysis.com/quote/krx/005930/transcripts/718820-q3-2026/)、[Samsung IR PDF](https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_3Q_conference_eng.pdf)（未打开）
- [KNOWN, LOW-MED] 2027 年 HBM 供给已按约定价格签完，客户仍在加单；HBM4 占 HBM 销售 60%；管理层称代理式 AI 让 KV 缓存增长远快于聊天机器人，拉动高性能大容量 TLC SSD 及高密度 QLC SSD；预计 2027 年手机和 PC 需求有所走弱。
- [KNOWN, LOW] 三星 Q3 企业级 SSD 收入环比 +34% 至 $192.1 亿、份额 32%，SK 海力士第二（仅摘要）—— [investing.com 韩文](https://kr.investing.com/news/stock-market-news/article-2201550)。

**SanDisk** —— [FQ1 2027 电话会文字稿，2026-10-29/30](https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/)
- [KNOWN, HIGH] CEO：「KV cache will represent approximately 1/3 of the AI data center flash market by the end of the decade」；AI 数据中心机会可接近今天整个 NAND 行业的规模；HBM 和 DRAM 服务最高性能层，闪存提供保留更大上下文所需的容量。
- [KNOWN, MED] CEO 引用「某 AI 实验室对比」：用 SSD 的系统 token 吞吐约 3 倍、能耗约低 75%（相对纯易失性内存系统）；预期推理成本下降会带来更多采用和用量。厂商自述，未见独立验证。
- [KNOWN, HIGH] CFO：2027 日历年数据中心占市场 55% 以上，位需求同比约 +40%；公司自身位增长中到高十位数，不加速节点转换；FY2027 约 50%、FY2028 约三分之二的位已签长约。
- [KNOWN, HIGH] 未给每 XPU / 每 AI 服务器的 NAND 容量数字（被问到时只给了「每 CPU 60–90 GB」这个别的口径，并说会后补）。
- [KNOWN, HIGH] HBF：首颗裸片 FQ1 流片，明年（2027 日历年）送样；不在长期财务模型里；定位「complement HBM」而非替代。SLC NAND 能否替代部分 DRAM「还早」，成本差 20–40 倍。
- [KNOWN, LOW-MED] 更早（2026-01 的 FQ2 电话会）：KV 缓存在 2027 年可能带来 75–100 EB 增量、次年可能翻倍，属初步估计且未纳入当时需求预测（仅摘要）—— [gloom.sh 文字稿](https://gloom.sh/stocks/sndk/transcripts/q2-2026)。

**铠侠（FY2026 Q2，2026-11 初，仅摘要）** —— [Blocks & Files 2026-11-02](https://www.blocksandfiles.com/flash/2026/11/02/kioxias-ssd-revenues-explode/5306907)
- [KNOWN, LOW-MED] 位增长 2026 年余下时间高十位数，2027 年加速到低 20%；称代理式 AI 带动 KV 缓存需求持续增长；NAND 供需到 2027 日历年保持偏紧；SSD 与存储收入 1.616 万亿日元，占季度销售 65%。
- [KNOWN, LOW-MED] 对立面：高盛与 TrendForce 预计 2027 年起 NAND 降价，铠侠面临盈利风险（仅摘要）—— [首尔经济 2026-12-01](https://en.sedaily.com/world/2026/12/01/kioxia-faces-earnings-risk-as-nand-prices-set-to-fall)。

**HBM 单卡容量趋势（供给侧）**
- [KNOWN, HIGH] TrendForce 2026-08-04：NVIDIA 从 2025 年到 2026 上半年一直以 12 层 HBM4e 作为 Rubin Ultra 基线；3Q26 初起评估 8 层 HBM4e、12 层 HBM4、8 层 HBM4 等低容量方案，最终规格未定；原因 = 2027 年 DRAM 短缺限制可分给 HBM 的晶圆、12 层 HBM4e 验证与良率不确定、HBM 供应商 2027 年仍握定价权并大幅涨价。新闻稿未给每卡 GB 数，也**没有把软件/KV 卸载列为原因** —— [TrendForce 2026-08-04](https://www.trendforce.com/presscenter/news/20260804-13166.html)。

### Inferences
- [INFERRED, MED] 厂商口径里 SSD 分层是「HBM 之外再加一层」，不是「替掉 HBM」。但这些都是卖内存的人说的，有利益立场；他们不会主动讲对自己高毛利产品不利的话。
- [INFERRED, MED] HBM 已签到 2027（海力士称谈到 2029），所以即使软件降低了单会话 HBM 占用，2027 年的出货量也由供给决定而非需求决定；命题即便成立，体现在数字上最早也是长约到期之后的定价/续约谈判。
- [INFERRED, LOW] Rubin Ultra 降层说明「单卡 HBM 容量」已经是个会因价格和缺货而下调的变量；KV 卸载让这种下调的性能代价变小，两者方向一致，但我没有找到任何来源把二者直接连起来。

### Gaps
- 三星、铠侠只看到摘要；三星 IR PDF 未打开。
- 没有任何厂商给出「每加速器 TB」的推理存储数字（SanDisk 被问到时没答）。
- 未查到任何厂商在 2026 年电话会/投资者日上讨论「软件降低 HBM 容量需求」。

---

## 3. 预测机构的数字（TrendForce / Omdia / Counterpoint / SemiAnalysis / 卖方）

### Takeaway
TrendForce 的 HBM 数字是供给约束口径（2027 位出货 +50–60%、仍不够），没有因 KV 卸载做任何下调。NAND 一侧，TrendForce 11 月已经把 2027 年转为供过于求、降价提前到 2Q27，理由恰好是中国云厂商砍企业级 SSD 订单——这对「需求转向 NAND」是直接的反向证据（至少在中国、至少在 2027 年）。

### Cited Findings
- [KNOWN, HIGH] TrendForce 2026-08-04：2027 年 HBM 位出货同比 +50–60%，「仍不足以跟上需求增长」—— [TrendForce](https://www.trendforce.com/presscenter/news/20260804-13166.html)。
- [KNOWN, LOW] 二手转述的 TrendForce 数字：2027 年 HBM 混合 ASP +121%（9-29 上调）或 +122% 至 $3.7/Gb；HBM 占 DRAM 位供给约 13%（2027）；HBM 占三大厂 DRAM 晶圆投入 2026 年约 23%、2027 年近 30%；一处称 2027 年 HBM 行业收入增长超 230%、越过 $2,000 亿——该 $2,000 亿数字未能对上 TrendForce 一手源（均仅摘要）—— [fourweekmba](https://fourweekmba.com/ai-hbm-prices-seen-up-121-as-sk-hynix-buyers-shift-to-8-hi/)、[BigGo](https://finance.biggo.com/news/R2qLh54BYH_ypPqOvy4R)、[shattered.io](https://shattered.io/hbm-memory-shortage-23-percent-dram-wafers-nears-30-percent-2027-trendforce/)。
- [KNOWN, LOW] TrendForce《HBM Market Bulletin》2026-11-19 摘要称 2027 年 HBM 位需求大增、供给缺口收窄，无数字（仅摘要，付费）—— [TrendForce](https://www.trendforce.com/research/download/RP261119XH3)。
- [KNOWN, LOW] 高盛口径：HBM 市场 2026 年约 $600 亿 → 2027 年 $2,000 亿 → 2028 年 $2,370 亿（仅摘要，三手）—— [tyriantrade](https://tyriantrade.com/social/home/post/7ddd9a7b-7b03-45ac-875d-3c1d61334a73)。
- [KNOWN, LOW] Counterpoint：AI 服务器 ASIC 的 HBM 位需求 2024→2028 增长约 35 倍；预计三星 2027 年 HBM 份额第一（仅摘要，报告日期未见）—— [Counterpoint](https://counterpointresearch.com/en/insights/HBM-Demand-for-AI-Server-Compute-ASICs-to-Grow-35x-by-2028)。
- [KNOWN, LOW] Omdia：HBM 供给到 2027 年实质售罄；2026 年是增速峰值不是规模峰值（仅摘要）—— [BigGo](https://finance.biggo.com/news/b05c3c02-a1ec-4790-b34d-9ea83df02f47)。Omdia 的 2026 年版 HBM 美元预测：未查到。
- [KNOWN, HIGH] TrendForce 2026-07-30：2027 年 DRAM 仍紧、NAND 充足率转正、下半年转松；同时提示代理式 AI 的突破可能显著增加高速 SSD 需求并吸收多出的供给（仅摘要读到要点）—— [TrendForce 2026-07-30](https://www.trendforce.com/presscenter/news/20260730-13158.html)。
- [KNOWN, HIGH] TrendForce 报告（图表日期 2026-11-16）：中国云厂商因 GPU 短缺、高库存、AI 变现乏力「大幅削减 2027 年企业级 SSD 订单」，完全抵消北美云厂商的增量；市场转为供过于求且从 4Q26 起扩大；NAND 合约价提前一个季度、自 2Q27 起下跌，下半年加速。页面没有提 KV cache —— [TrendForce RP261116WI](https://www.trendforce.com/research/download/RP261116WI)。
- [KNOWN, MED] TrendForce 报告（2026-09-16）要点：「Agentic AI and KV Cache Offload drive enterprise SSD growth」，目录含「China's KV Cache Offload」；页面无增速数字（付费）—— [TrendForce RP260915MC](https://www.trendforce.com/research/download/RP260915MC)。
- [KNOWN, MED] TrendForce 洞察文章（2026-07-07）：每问输出 token 以每年 5 倍以上速度增长；KV 缓存随对话长度和批大小动态增长而权重是静态占用；CMX「每机架管理约 9,600 TB」，用 64 颗 BlueField-4；文章把 SSD POD 和 CPU 内存都写成增量，**没有量化任何 HBM 减量** —— [TrendForce Insights](https://www.trendforce.com/insights/ai-inference-drives-memory-demand)。
- [KNOWN, LOW] 二手：TrendForce 预计 4Q26 企业级 SSD 合约价环比 +23–28%（仅摘要）—— [tech-insider](https://tech-insider.org/enterprise-ssd-prices-q4-2026-nand-supplier-race/)。
- [KNOWN, LOW] HBF 市场预测口径差异极大：券商估计 2027 年 $10 亿 → 2030 年 $120 亿；高盛模型 2030 年 TAM $400–1,500 亿（采用率 15–50%）；多数来源认为 2026 年收入约为零、2027 年样品级、2028–2030 才放量（均仅摘要）—— [The Investor](https://www.theinvestor.co.kr/article/10669806)、[404k research](https://404kresearch.substack.com/p/can-high-bandwidth-flash-break-the)。
- SemiAnalysis：除 X 帖外，未查到它就 MFlashKV 对 HBM 需求影响的正式文章或数字。

### Inferences
- [INFERRED, MED] 「中国云砍企业级 SSD 订单」和「中国模型厂把 KV 搬上 SSD」在 2027 年是相互抵消的两股力：前者已进 TrendForce 的数字，后者按 21 经济网的说法还没有任何订单。命题的「转向 NAND」在中国要成立，先得有 GPU/加速器扩容。
- [INFERRED, MED] HBM 的预测是供给上限口径（+50–60% 仍不够），因此需求侧的效率改进在 2027 年不改变出货量，只可能改变缺口大小和 2028 年以后的定价权。
- [COMPUTED, MED] HBF 2030 年预测的高低口径相差 3 到 12 倍以上（$120 亿 对 $400–1,500 亿），不能当事实用。

### Gaps
- Omdia、Counterpoint 的 2026 年版 HBM 收入预测（2027–2028）未查到；TrendForce 的 HBM 收入数字只有二手。
- 「AI 推理占企业级 SSD 需求增长多少」的量化拆分未查到。
- 2027 年 NAND 充足率的具体数值未查到（付费图表）。

---

## 4. NVIDIA 对上下文内存层（CMX / ICMS）的规格与对 GPU 内存的表述

### Takeaway
NVIDIA 官网没有公布每 GPU 或每 pod 的闪存容量，也没有说 CMX 会减少 GPU 内存需求——原话是「extends GPU memory」。流传的「每 GPU 16TB」来自花旗报告和分析师 Tom Coughlin 的转述，不是 NVIDIA 产品页上的数字。

### Cited Findings
- [KNOWN, HIGH] NVIDIA CMX 产品页：定位为面向长上下文、多轮、代理式推理的 pod 级上下文内存层，基于 BlueField-4 与 Spectrum-X；宣称「up to 5x higher throughput and up to 5x better power efficiency」（无基线）；页面只说提供「massive KV-cache capacity」，**无 TB/PB 数字，无 HBM 减量表述**，用词是 CMX「extends GPU memory」—— [NVIDIA CMX](https://www.nvidia.com/en-us/data-center/ai-storage/cmx/)。
- [KNOWN, MED] 花旗报告（2026-01-15 的转述）：每 GPU 配 16TB ICMS 专用 NAND（TLC SSD），每台 Vera Rubin 服务器 72 颗 GPU 合计 1,152 TB；2026 年 3 万台 → 约 3,460 万 TB，占全球 NAND 需求 2.8%；2027 年 10 万台 → 约 1.152 亿 TB，占 9.3%。架构上 ICMS 是插在本地 SSD（G3）与共享存储（G4）之间的 G3.5 层；**活跃 KV 仍留在 GPU HBM（G1）**，文中没有任何 HBM 容量变化的说法 —— [Tiger Brokers 转载 2026-01-15](https://www.itiger.com/news/1188485227)。
- [COMPUTED, HIGH] 16 TB × 72 = 1,152 TB；1,152 TB × 100,000 = 1.152 亿 TB ≈ 115 EB（与花旗数字自洽）。
- [KNOWN, MED] Tom Coughlin（Forbes，2026-01-16）：ICMSP 每 GPU 16TB，可能带来约 100 EB 额外存储；并指出它是网络存储系统，可用 SSD 和/或 HDD（仅摘要）—— [Forbes](https://www.forbes.com/sites/tomcoughlin/2026/01/16/icmsp-could-drive-additional-100eb-of-ai-storage/)。
- [KNOWN, MED] TrendForce（2026-07-07）：CMX 每机架约 9,600 TB、64 颗 BlueField-4 —— [TrendForce Insights](https://www.trendforce.com/insights/ai-inference-drives-memory-demand)。
- [COMPUTED, MED] 9,600 TB ÷ 64 = 150 TB/每颗 DPU。与花旗的「每计算机架 1,152 TB」不是同一分母（前者是存储机架容量，后者是按 GPU 数摊的配比），两者不能直接比较；一个 CMX 机架按 16TB/GPU 可覆盖约 600 颗 GPU（9,600 ÷ 16）。
- [KNOWN, LOW] 「行业估计 CMX 所需 NAND 从今年 3,500 万 TB 增至明年 1 亿 TB 以上」（仅摘要，未追到一手源）—— [Yahoo Tech](https://tech.yahoo.com/ai/articles/analyst-claims-nvidia-rubin-soak-113035335.html)。
- [KNOWN, MED] 独立通讯（非卖方，2026-09-05）的建模：每 GPU 持久化 SSD 轻度复用约 1TB、基准约 4TB，只有高并发、长保留、大 KV 占用时才接近 16TB；采购是否划算取决于「有效命中」省下的 GPU 时间是否超过 SSD 全成本（输入为作者假设，非市场报价）—— [456X research](https://456xresearch.substack.com/p/after-kv-cache-leaves-hbm-how-much)。

### Inferences
- [INFERRED, MED] 16TB/GPU 是上限式的配置假设，不是 NVIDIA 的硬规格；按独立建模的基准 4TB 算，花旗的 2027 年 NAND 增量要打到约四分之一（[COMPUTED, LOW]：115 EB × 4/16 ≈ 29 EB，前提是其余假设不变）。
- [INFERRED, MED] NVIDIA 把这一层描述为扩展而非替代 GPU 内存；它自己并不主张 CMX 让每卡 HBM 可以变少。

### Gaps
- NVIDIA 一手文档中的每 pod 闪存容量：未查到（CMX Solution Overview 未读到）。
- NVIDIA 是否就「CMX 之后 GPU 内存需求如何变化」做过量化表述：未查到。

---

## 5. 反弹问题：长上下文服务变便宜，会不会把 token 量推上去？

### Takeaway
现有数据支持「缓存越便宜、用量越大」这个方向：OpenRouter 10 月 token 量是 1 月的约 25 倍，代理流量占 76%，其中 85–97% 的提示 token 走缓存前缀，同期单价下降 57–70%。但没有来源把这直接量化成 HBM 需求的净效应。

### Cited Findings
- [KNOWN, HIGH] OpenRouter 2026 年 10 月：总量 790 万亿 token，环比 +37%，约为 1 月的 25 倍；代理式 API key 占 76%（约 600 万亿），一年前为 8%；多数供应商对代理提示 token 的缓存前缀命中 85–97%，中位缓存命中率由 6 月 76.1% 升至 10 月 90% 以上；每百万 token 混合价自 1 月起闭源模型 $1.21→$0.52、开源模型 $0.28→$0.084。页面未给平均上下文长度 —— [OpenRouter October 2026](https://openrouter.ai/data/october-2026)。
- [COMPUTED, HIGH] 价格降幅：闭源 (1.21−0.52)/1.21 ≈ 57%，开源 (0.28−0.084)/0.28 = 70%（与页面自述一致）。
- [KNOWN, LOW] 独立分析口径：截至 9-27 当周缓存输入占全部 token 的 79%（1 月为 32%）；自 1 月起 token 约 19.6 倍、支出约 4.8 倍（仅摘要；与 OpenRouter 通讯「接近 90%」口径不一致，分母不同）—— [blindsightai](https://blindsightai.substack.com/p/the-story-of-agentic-is-the-story)。
- [KNOWN, MED] 微软 M365 生产轨迹论文（arXiv，2026-10-16 提交）：1.21 亿次以上模型调用；Deep Research 中位上下文到第 30 次调用从约 1 万增至 6.8 万 token；约 80% 上下文 token 由前缀缓存提供；按 Llama-2-70B 的 KV 布局估算，若把所有活跃会话的 KV 全留在 HBM，峰值需要约 501.8 TB HBM，而推理只占保留时间的 5.6%；设一小时空闲上限可把内存上限降 3.6 倍，重算比例只从 4.07% 升到 4.53%；内存预算紧到峰值十分之一时 LRU 逐出让 63% 的 Deep Research 调用要重算 —— [arXiv 2610.22863](https://arxiv.org/abs/2610.22863)。
- [KNOWN, MED] MiniMax M4 缓存读取价 $0.05/百万 token，输入 $0.80、输出 $3.10 —— [vlsi.kr](https://www.vlsi.kr/en/minimax-m4-ssd-kv-cache-verdict-en/)、[MiniMax 博客](https://www.minimax.cn/blog/m4)。
- [COMPUTED, HIGH] M4 缓存读取价是普通输入价的 1/16（0.05 ÷ 0.80）。
- [KNOWN, LOW] 其他厂商 2026 年缓存价变动（第三方追踪，未对上官方价目页，各来源模型名和数字互有出入）：Anthropic 某些新模型缓存读取降 75% 至 $0.25/百万 token（称出自 2026-09-01 API 发布说明）；OpenAI 缓存输入折扣 90%，低价档缓存读取低至 $0.02/百万 token；一处称 Google Gemini 缓存与存储费率将于 2027-01-01 翻倍（未证实）（均仅摘要）—— [developersdigest](https://www.developersdigest.tech/blog/how-to-cut-llm-api-bill-2026)、[unite.ai](https://www.unite.ai/openai-cuts-api-prices-on-its-two-cheaper-gpt-5-6-tiers/)。
- [KNOWN, MED] SanDisk CEO（2026-10）：推理成本下降后预期采用与用量扩大 —— [Motley Fool 文字稿](https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/)。

### Inferences
- [INFERRED, MED] 微软论文的数字说明：全留 HBM 本来就不可行（峰值 500 TB 级、94% 的保留时间在空转），所以卸载主要替掉的是「逐出后重算」（GPU 算力时间）和「本来就不会买的 HBM」，而不是已经在采购计划里的 HBM。这削弱命题前半句。
- [INFERRED, LOW] 量增 25 倍对价降约 60% 是相关不是因果（同期有模型能力提升、代理产品普及）；把它当作 Jevons 弹性的证据属于 [INFERRED, post-hoc]。
- [INFERRED, LOW] MiniMax 自己的表述是省下的 HBM 用来「跑更大的模型/更多长会话」，即省下的容量被重新占用，而不是少买。

### Gaps
- 未查到任何来源明确用「Jevons」框架量化 KV 卸载对 HBM 净需求的影响。
- 生产环境平均上下文长度的行业级时间序列未查到（只有微软单家轨迹）。
- OpenAI / Anthropic / Google 2026 年缓存定价变动未对上官方价目页。

---

## 6. 稀疏注意力 / KV 卸载在其他实验室的采用情况

### Takeaway
这不是 MiniMax 独有的路线：DeepSeek 的稀疏注意力（DSA）及其 KV 压缩已有预印本、NVIDIA TensorRT-LLM 里的原型 PR、面向昇腾的开源卸载项目，阿里云团队参与了分层 KV 系统；微软、AMD 也有相关研究。但 OpenAI、Anthropic、Google、Meta、Moonshot、智谱是否在生产中采用，未查到可信证据。

### Cited Findings
- [KNOWN, LOW-MED] DeepSeek-V4.1-Flash 预印本（arXiv 编号 2609.x，约 2026-09）：常驻 HBM 的全局 KV 约 890 字节/token，约为 V4-Flash 的四分之一；放在 SSD 或主机内存的持久 KV 约为 V4-Flash 的八分之一（仅摘要；是否 DeepSeek 官方发布未确认）—— [alphaxiv 2609.19969](https://www.alphaxiv.org/abs/2609.19969)。
- [KNOWN, MED] NVIDIA TensorRT-LLM 有一个为 DeepSeek V4 注意力准备稀疏 KV 卸载的 PR，原型、默认关闭，卸载路径当时仍抛 NotImplementedError（仅摘要）—— [GitHub PR #19502](https://github.com/NVIDIA/TensorRT-LLM/pull/19502)。
- [KNOWN, LOW] 开源项目 TidalCache：面向昇腾 NPU 的 DeepSeek 稀疏注意力 KV 卸载（个人仓库，仅摘要）—— [GitHub](https://github.com/XiangyuBi0519/TidalCache)。
- [KNOWN, LOW-MED] 学术预印本一批（2026-06 至 2026-11）：XM-Sparse、HiSparse（致谢阿里云 TairKVCache 团队）、基于 SSD 的稀疏 KV 存储、FlashOffloading 等；共同模式是完整 KV 历史放主机内存或 SSD，GPU HBM 只留索引缓存和热条目（仅摘要）—— [arXiv 2611.22280](https://arxiv.org/pdf/2611.22280)、[arXiv 2608.07009](https://arxiv.org/pdf/2608.07009)、[arXiv 2609.36938](https://arxiv.org/pdf/2609.36938)、[arXiv 2611.07542](https://arxiv.org/pdf/2611.07542)。
- [KNOWN, LOW] 更早的同类市场事件：DeepSeek 推出「更省内存」的技术后，SK 海力士、三星在韩国下跌，美光、SanDisk 持稳（仅标题，原文 403，日期未见）—— [Stocktwits](https://stocktwits.com/news-articles/markets/equity/sk-hynix-samsung-shares-dip-in-korea-after-deep-seek-debuts-ai-tech-that-uses-less-memory-micron-san-disk-hold-up/cZtXBNqRBGe)；2026-03-27 彭博：Google 的一项 AI 突破「暴露内存股分化」（仅标题）—— [Bloomberg](https://www.bloomberg.com/news/articles/2026-03-27/ai-breakthrough-from-google-exposes-divide-in-memory-stocks)。
- [KNOWN, MED] SemiAnalysis 在 X 上称 AMD 与 Embedded LLM 用其 AgentX 基准研究了相关问题：vLLM 能否在代理回来做下一轮时从 SSD 重新加载历史（仅摘要）—— [X/SemiAnalysis](https://x.com/SemiAnalysis_/status/2129759692046156082)。
- [KNOWN, MED] 微软作者基于 M365 生产轨迹研究 KV 驻留与逐出策略（见第 5 节）—— [arXiv 2610.22863](https://arxiv.org/abs/2610.22863)。
- [KNOWN, MED] 通用适用性限制：MFlashKV 不能直接装进任意 vLLM/SGLang 部署就生效，需要专用盘；除 MiniMax 自己的负载外几乎无人测过（仅摘要）—— [Medium](https://medium.com/data-science-in-your-pocket/minimax-mflashkv-skip-gpu-use-ssd-for-ai-model-06664c44978f)。

### Inferences
- [INFERRED, MED] 这条路线在 HBM 受限的中国生态（DeepSeek、MiniMax、昇腾、阿里云）推进最快，动机是缺 HBM 而不是省钱；vlsi.kr 的判断同向：HBM 充裕的环境里这种设计买到的好处更少。
- [INFERRED, LOW] 美国前沿实验室是否跟进取决于模型架构（预取依赖稀疏注意力的可预测性），不是装个引擎就行；所以向全行业 HBM 需求外推需要先看到架构层的采用，目前没有证据。

### Gaps
- OpenAI、Anthropic、Google、Meta、Moonshot（Kimi）、智谱在生产中采用稀疏注意力/KV 上 SSD：未查到论文、模型卡或可信报道。
- DeepSeek 事件和 Google 事件的日期、涨跌幅和技术细节未读到正文。

---

## 7. 反面证据：认为对 HBM 影响可忽略或为正的来源

### Takeaway
反方的核心论点有四条，且都有来源：权重仍要放 HBM；热 KV 和带宽需求不变；HBM 到 2027（甚至 2029）已签完，出货由供给决定；省下的 HBM 被更大模型和更多并发重新占用。支持「HBM 需求下降」的一方，除 MiniMax 自报数据外，我没有找到带数字的来源。

### Cited Findings
- [KNOWN, HIGH] Wccftech：MFlashKV「不消除对 HBM 或 DRAM 的需要」，把长会话上下文移到 NVMe 是把稀缺 HBM 腾给模型权重 —— [Wccftech 2026-12-07](https://wccftech.com/minimax-open-sources-mflashkv-nvme-ssd-kv-cache-engine-ai-inference/)。
- [KNOWN, MED] vlsi.kr 自行估算（假设每 token 每层共享 256 维 KV、68 层）：M4 每 token KV 约 17.4 KB（INT8）至 34.8 KB（BF16），一个 100 万 token 会话 17.4–34.8 GB；上一代（4 倍）为 69.6–139.2 GB，占 950DT 144 GB HBM 的 48%–97%。结论：MFlashKV 把会话上限从 HBM 容量挪到 SSD 容量和带宽，代价是依赖预测；MiniMax 的 3 倍吞吐是不同模型、不同芯片、单一工作点的比较 —— [vlsi.kr 2026-12-06](https://www.vlsi.kr/en/minimax-m4-ssd-kv-cache-verdict-en/)。
- [KNOWN, LOW] 评论文章：卸载只帮 KV 缓存，权重仍须放在快内存；SSD 层近期替代不了最热权重和活跃 KV 所需的 HBM 带宽；把冷 KV 推到 NAND 缓解的是长上下文服务，训练仍然缺 HBM（均仅摘要，独立博客/通讯）—— [dev.to](https://dev.to/max_quimby/ssd-spill-how-open-models-break-nvidias-memory-wall-51l6)、[404k research](https://404kresearch.substack.com/p/the-ai-memory-demand-landscape-the)。
- [KNOWN, LOW] 评论：1,152 会话下的巨大差距衡量的是「避免容量失败后重算」的收益，不是 SSD 读得比 HBM 快（仅摘要）—— [ultimatemove.eu](https://ultimatemove.eu/en/mflashkv-ssd-kv-cache/)。
- [KNOWN, MED-HIGH] 供给侧事实：美光已签完 2027 日历年绝大部分 HBM 位并大幅涨价（一手）；SK 海力士称客户需求量是可供量的两倍以上、到 2029 年实质售罄；三星 2027 年 HBM 已签完；TrendForce 称 2027 年 HBM 位出货 +50–60% 仍不够 —— [Micron](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf)、[SK hynix 文字稿](https://stockanalysis.com/quote/krx/000660/transcripts/717350-q3-2026/)、[TrendForce](https://www.trendforce.com/presscenter/news/20260804-13166.html)。
- [KNOWN, HIGH] 伯恩斯坦 12-07 的看空对象是常规 DRAM 和 NAND 的价格周期，对 HBM 的表述是比常规 DRAM「更有利」，并保留对 HBM 占比更高的三星、SK 海力士的正面评级 —— [CNBC 2026-12-07](https://www.cnbc.com/2026/12/07/micron-downgraded-by-bernstein-on-expected-dram-chip-pricing-peak-.html)、[韩国经济 TV](https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612080049)。
- [KNOWN, MED] 支持命题方向的一面（定性）：21 经济网称 M4「正在把一部分HBM的活交给SSD」；vlsi.kr 称这类设计提高推理服务器成本结构中 NAND、控制器、存储互连的占比、降低 HBM 占比 —— [21经济网](https://www.21jingji.com/article/20261205/herald/da8053b679c1660e71641436fa3df666.html)、[vlsi.kr](https://www.vlsi.kr/en/minimax-m4-ssd-kv-cache-verdict-en/)。

### Inferences
- [INFERRED, MED] 对命题的综合判断：
  - 「单会话/单 token 的 HBM 占用下降」——在 MiniMax 的架构上有自报证据，方向可信，幅度未经独立验证。
  - 「行业 HBM 总需求下降」——截至 12-08 没有证据；2027 年出货由供给决定，预测机构与厂商均未下修。
  - 「需求转向 NAND」——增量方向有厂商和 TrendForce 支持，但 2027 年 NAND 总体已被 TrendForce 判为供过于求，增量不足以抵消中国云砍单和消费端走弱。
- [INFERRED, LOW] 真正能证伪反方的信号是：HBM 长约续签时的量或价下修、下一代加速器（Rubin Ultra 及之后）定稿的每卡 HBM 容量、美国前沿实验室公开采用稀疏注意力+SSD KV。这三项目前都没有读数。
- [GUESS, LOW] 若美国实验室大规模采用，影响先落在「每卡 HBM 容量的增长斜率」而不是绝对出货量。

### Gaps
- 未查到任何带数字的「KV 卸载使 HBM 需求下降 X%」的卖方或预测机构估计。
- 未查到 HBM 长约中是否含量价重谈条款的公开信息。
- 12-17 美光 FQ1 2027 财报是下一个能问到管理层对 MFlashKV 看法的公开场合（日期见 [cryptobriefing 摘要](https://cryptobriefing.com/bernstein-downgrades-micron-price-target-760/)，仅摘要）。
