# 用 Elad Gil 自己的话检验 17 家上市公司

> 成稿日 2026-12-18。行情为 2026-12-17 收盘（Fanuc、Unitree、Insilico 为 12-18 盘中延时价）。
> 依据：`research_notes/Elad Gil 领域上市公司调研/` 下五份笔记，加文章摘要 `notes/2026-12-18-elad-gil-ai-10x-2027.md`。本报告没有新增检索。
> 这是研究，不是建议。没有目标价，没有买卖意见。**没有做估值假设表，所以全文不下「便宜 / 贵」的结论**，只把增速和倍数并排摆出来。

**结论：文章点名的赢家都没上市，五个领域里能买到的 17 家上市公司是「被 AI 改造的老生意」，不是文章讲的那个故事本身。按 Elad Gil 自己那句「线性公司拿到指数型估值，现在大量发生」逐家检验：收入线接近指数形态的只有两家——Palantir（收入同比 +96%，连续六季加速）和 Unitree（Q3 +70%，但已从全年 +335% 降下来）——它们也正是倍数最高的两家（企业价值约为收入的 63 倍、市销率约 126 倍），而且各有裂缝（Palantir 合同总额只增 6%、剩余履约义务环比持平；Unitree 扣非利润同比 −17%，行业 69% 的人形机器人卖给了科研、表演和政府数据采集）。其余十五家要么是线性的（有机增速在个位数到二十几），要么是周期或一次性的（Virtu 的交易收入、Insilico 的授权首付、另两家 AI 制药下降中的合作款）；其中 CrowdStrike、Palo Alto、Arm 三家的企业价值是收入的 31–41 倍，形式上正是那句话描述的组合——这只是把两列数字并排，是否合理要先做假设表。披露出来的 AI 收入很小：CrowdStrike 和 Palo Alto 的 AI 安全产品都不到年经常性收入的 2%，SailPoint 约 9%（口径未找到），ServiceNow 的 AI 合同额目标约为订阅收入的 11%（不是收入，且含买来的部分），其余公司没有数字；Salesforce 和 Accenture 在 2026 年停掉了此前主动披露的 AI 指标。真正在报表上出现几十到几百个点增速的是读者已经暴露的那一侧：Broadcom 的 AI 半导体 +245%、Vertiv 有机 +55%、GE Vernova 订单有机 +96%。「芯片会变得可互换」目前一半是事实、一半是预言：框架层的迁移成本确实在降，定制芯片的美元份额确实在升，但「AI 几天写出一个内核」没有找到任何生产案例，Nvidia 的毛利率也还没有显示被替代的痕迹——它是一条要按季度读数的裂缝，不是已经发生的断裂。**

## 先说清楚谁在说话

**作者。** Elad Gil 是早期投资人，持有的是未上市的 AI 公司；文章只点名未上市公司，其中多家是他投过或参与创办的（哪几家没有逐一核对）`[INFERRED, MED]`。「AI 在加速、今天的收入以后看很小、指数型公司配得上指数型估值」正是他最需要市场相信的话。全文唯一一句逆着他自己利益的话，是线性公司拿到指数型估值「现在也在大量发生」，但他没有点名。本报告就是替他点名的尝试。

**读者。** 组合 AI 敞口约 55%，高于自设的 50% 上限，持有 NVDA / GOOG / META / AMZN / TSLA / BRK-B。文章大部分内容与持仓利益一致，容易被读成「超限也没关系」；只有「芯片可互换」一条与持仓利益相反。

**写报告的一方。** 本报告由 Anthropic 的模型撰写。Anthropic 和 OpenAI 在笔记里同时以合作方和竞争者的身份出现：CrowdStrike 的 Falcon Guardian 在与 Anthropic 的 Claude CoWork 集成，而 Anthropic 发布 Claude Code Security 当天网络安全股下跌；Anthropic 是 ServiceNow 治理联盟的创始成员，同时自己开了企业部署公司，与 Accenture 抢同一类活；OpenAI 与 Synopsys 分成做芯片设计模型；Novo Nordisk、BMS、Generate 与 Anthropic 有研发合作；内核基准论文里正确率最高的是 Anthropic 的模型。凡涉及这两家的段落，请自行打折。

**标注口径。** `[KNOWN]` = 笔记里带来源链接的事实，后面注「一手」（公司新闻稿、8-K、论文原文，含转载）或「二手」（媒体、聚合站、转录摘要）；来自训练记忆、本次未重核的，单独写「记忆，未核」。`[COMPUTED]` = 用已引数字算出。`[INFERRED]` = 推断。`[GUESS]` = 无依据。置信度 HIGH ≥80% / MED 50–80% / LOW 20–50%。

## 十七家并排：两家像指数，十五家是线性

估值列全部来自同一家聚合站 stockanalysis，**二手、单一来源、未与公司文件或第二来源交叉核对**；远期市盈率用的是哪一年的一致预期，站方没有说明。链接见各主题小节。

| 公司 | 主题 | 最新增速 | 走势 | 有机还是买来 | 披露的 AI 收入及占比 | 估值事实（12-17 收盘，二手） |
|---|---|---|---|---|---|---|
| CRWD | 网络安全 | 收入 +28%；年经常性收入（ARR）+27% | **加速**：ARR 增速五个季度从 20% 升到 27%；净新增 ARR +58%，但 Q4 指引隐含降到约 +37% | 目前有机（推断，公司不拆）；$439 亿全股票收购 Zscaler 待交割 | Falcon Guardian ARR 超 $1 亿，约 1.6% | 市值 $2,423 亿；EV/销售 41.4；远期 PE 156（TIKR 另给约 176，两数不一致） |
| PANW | 网络安全 + 智能体治理 | 收入 +39%；新一代安全 ARR +66% | **持平**：剔除并购约 +28%，全年指引 +26%–27% | 主要买来（CyberArk 约 $250 亿、Chronosphere $33.5 亿） | Prisma AIRS ARR 约 $1.7 亿，约 1.7%（二手，原文未能打开） | 市值 $3,826 亿；EV/销售 30.7；远期 PE 106 |
| SAIL | 智能体治理 | 收入 +17%；ARR +25% | **减速**：30% → 25%，年末指引隐含约 24% | 基本有机（Entro $1.23 亿） | 「AI 驱动 ARR」超 $1.2 亿，约 9%；**定义未找到** | 市值 $148 亿；EV/销售 11.9；远期 PE 66 |
| NOW | 企业围绕智能体重做 | 订阅收入 +21% | **持平到略降**：前瞻指标 cRPO 22.5% → 20.5%，Q4 指引 18.5% | 2026 年转为混合：前九个月收购付现 $91.7 亿（Armis 等） | AI 合同额年底目标 $17 亿，约为订阅收入指引的 10.8%；是合同额不是收入，含收购来的 Moveworks | 市值 $821 亿；EV/销售 5.4；远期 PE 17.5；一年 −49% |
| PLTR | 企业围绕智能体重做 | 收入 +96% | **加速**（48% → 96%）；但合同总额 +6%、剩余履约义务环比 0% | 有机 | 不拆；代理指标美国商业收入 $9.84 亿，+148% | 市值 $4,694 亿；EV/销售 63.0；远期 PE 84.5 |
| ACN | 企业围绕智能体重做 | 本币 +5% | **持平**：3%–7% 间波动 | 混合：FY27 指引 +3%–6% 里约 2.5 点是买来的，有机 0.5%–3.5% | 2025-12 起停止披露（最后一次：AI 新签 $22 亿、AI 收入约 $11 亿） | 市值 $1,264 亿；EV/销售 1.8；远期 PE 14.6；一年 −21% |
| RXRX | AI 制药 | 前九个月收入 $3,270 万，同比约 −16% | 不适用（收入是合作里程碑，起伏大） | 管线部分来自与 Exscientia 的合并（记忆，未核） | 全部收入都是药企合作款；无产品销售 | 市值 $18.9 亿；按备考现金算企业价值约 $12.2 亿 |
| GENB | AI 制药 | Q3 合作收入 $422 万，同比约 −56% | 下降（对 Novartis、Amgen 的履约接近完成） | 有机 | 同上 | 市值 $17.5 亿；企业价值约 $14.2 亿；较 IPO 价 −15% |
| Insilico 3696.HK | AI 制药 | 上半年收入 $1.063 亿，+287% | 跳升，靠授权首付；管理层自己说能否持续「时间会回答」 | 有机 | 同上；软件收入仅 $270 万 | 市值 HK$189.7 亿；企业价值约 $18.6 亿（现金为 6 月底数） |
| SNPS | 芯片设计 | Q4 收入 +15.8%；有机 EDA +14%（管理层口径） | **可比口径加速**：有机 EDA +8% → +14%；IP 由降转 +28.5% | 含 Ansys（FY26 贡献 $30.3 亿）；有机拆分只有管理层口径 | **无**；只有「100 多个在谈项目」 | 市值 $904 亿；EV/销售 10.0；远期 PE 24.7 |
| CDNS | 芯片设计 | Q3 收入 +22% | **Q2 见高点后回落**：+24% → +22% → Q4 指引隐含约 +19% | 含收购：九个月并购付现 $21.4 亿；有机增速公司不给 | **无**；「超过 100 个活跃合作」 | 市值 $884 亿；EV/销售 14.6；远期 PE 34.2 |
| ARM | 更多公司自己设计芯片 | 收入 +27%；授权 +50%；版税 +8% | **分叉**：版税减速（21% → 11% → 8%）；授权跳升靠大单时点，年化合同价值只 +12% | 有机；正在自己做芯片 | 无设计周期类披露；数据中心版税翻倍 | 市值 $2,061 亿；EV/销售 37.2；远期 PE 74.9 |
| Fanuc 6954.T | 机器人 | 销售 +14.9%；其中机器人 +7.2% | 合并加速，**机器人线性**；订单 +49% 来自数控系统（+130%） | 笔记未提及收购 | 无；物理 AI 是展品和测试 | 市值 ¥5.36 万亿；EV/销售 4.9；远期 PE 22.8（12-18 盘中） |
| Unitree 688836.SH | 机器人 | Q3 收入 +70%；前三季度 +56% | **高位减速**（2025 年 +335%），Q3 比上半年快；扣非利润 −17% | 笔记未提及收购 | 整机销售就是主业；工厂替代人工的付费部署数未找到 | 市值 ¥2,971 亿；市销率 126；PE 488（12-18 盘中） |
| ADSK | 实体工程软件 | 收入 +16.6%（固定汇率 +14%） | **减速**：19.4% 见顶，Q4 指引隐含 13%–14% | 指引含收购 MaintainX（价格未找到） | 无 AI 收入；按量计费约占 17%（含旧有企业协议，二手） | 市值 $455 亿；EV/销售 6.0；远期 PE 16.0 |
| PCOR | 实体工程软件 | 收入 +18.7%；有机 +17.1% | **小幅加速**；Q4 指引扣收购后约 +15% | 混合：DroneDeploy $8.45 亿、Datagrid | 无 AI 收入；约 700 家客户建了数千个智能体（2026-02 口径） | 市值 $110 亿；EV/销售 7.7；远期 PE 33.0 |
| VIRT | AI 交易 | 调整后净交易收入 +50.7% | **周期**，随成交量和波动率走；环比 −5% | 笔记未提及收购 | 无任何归因于 AI 的披露 | 市值 $83.5 亿；PE 7.9；远期 PE 7.3 |

把最后一列和第三、四列并排读，可以分成三组 `[INFERRED, MED]`。第一组是增速像指数、倍数也最高的：PLTR 和 Unitree。第二组是增速线性（CRWD 收入 +28%、PANW 有机约 +28%、ARM 收入 +27% 而年化合同价值 +12%）、企业价值却在收入的 30 倍以上的：CRWD、PANW、ARM。第三组是增速线性、倍数也低的：NOW、ACN、ADSK、Fanuc、VIRT，其中 NOW 和 ACN 过去一年分别跌了 49% 和 21%。这只是分类，不是判断：第二组是不是「线性公司拿到指数型估值」，取决于增速能维持多少年、利润率最后到哪里、股权激励算不算成本，这些都要先列假设表才能回答，本报告没有做。

## 网络安全与智能体治理：增长是真的，AI 产品只占不到 2%

文章说 2027 年攻击加速、防御方收入增长、可能出现第一家大的 AI 原生安全公司，并把智能体治理列为安全里的新门类。笔记选了 CRWD、PANW、SAIL；Okta 因增速 12% 且没有智能体收入数字被淘汰，Zscaler 已签约被 CRWD 收购。

**CRWD 是这一组里唯一有干净加速证据的。** ARR 同比增速从 2026 财年 Q2 的 20% 连续五个季度升到 27%，净新增 ARR 同比 +58%，全年净新增 ARR 增速指引三次上调到 45% `[KNOWN，一手经转载]`（[Pulse 2.0 转载新闻稿](https://pulse2.com/crowdstrike-reports-record-arr-and-cash-flow-as-falcon-platform-adoption-accelerates/)、[Panabee](https://www.panabee.com/news/crowdstrike-earnings-q3-2027)）。但 27% 的年增速离「10 倍加速」差一个量级，而且指引隐含 Q4 净新增 ARR 增速回落到约 +37% `[COMPUTED]`。更大的驱动是 Falcon Flex 这种预付额度的打包定价（ARR $27.9 亿，+100%），这是商业模式变化，不是 AI 需求的直接证据 `[INFERRED, MED]`。自由现金流 $4.74 亿里有 $3.72 亿是用股票付的工资，扣掉后约 $1 亿，占收入约 6.5% `[COMPUTED]`。

**PANW 的 66% 是买出来的。** 剔除 CyberArk 和 Chronosphere，新一代安全 ARR 的有机增速最后一次披露是 28%，全年指引收敛到 +26%–27%（[PANW Q2 FY26 新闻稿](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-reports-fiscal-second-quarter-2026-financial-results)、[finviz 转载 Q1 FY27 新闻稿](https://finviz.com/news/424847/palo-alto-networks-reports-fiscal-first-quarter-2027-financial-results)）。收入 +39% 的同一个季度，GAAP 营业利润从 $3.09 亿降到 $0.96 亿，摊薄股本同比多 18% `[KNOWN，一手经转载；占比为 COMPUTED]`。股价从 11-17 的 $309.29 到 12-17 的 $465.99，一个月约 +51% `[COMPUTED]`，这段涨幅发生在文章发表之前。

**SAIL 在减速，只有一小块在快跑。** 总 ARR 增速 30% → 25%；「AI 驱动 ARR」超 $1.2 亿、单季新增约 $5,000 万，是三家里占比最高的（约 9%），但口径定义没找到，若含原有套件升级就不是净新需求（[startwithidentity](https://startwithidentity.com/blog/2026-12-08-sailpoint-q3-fiscal-2027-arr-rose-25-percent-to-1-30-billion-as-saas-arr-grew-37-percent/)，二手）。控股股东 Thoma Bravo 在财报当日卖出约 $6.36 亿股票，卖后仍持约 79%（[24/7 Wall St](https://247wallst.com/investing/2026/12/11/thoma-bravo-cashed-out-636-million-of-sailpoint-stock-on-earnings-day/)，二手，单一来源）。

**证据支不支持文章。** 支持「防御方收入在增长」；不支持「这三家就是文章说的赢家」。四条反方证据值得并排：一，2026-02-20 Anthropic 发布 Claude Code Security、2026-03-27 关于一款测试中模型的报道，两次直接砸了这个板块的股价（[Bloomberg](https://www.bloomberg.com/news/articles/2026-02-20/cyber-stocks-slide-as-anthropic-unveils-claude-code-security)、[Bloomberg](https://www.bloomberg.com/news/articles/2026-03-27/cyber-stocks-sink-on-report-anthropic-model-poses-security-risks)，二手）；二，「三十年不安全代码的安全债」是找漏洞和修代码，实验室的产品正对着这一段，而 CRWD、PANW 做的是运行时检测、网络和身份 `[INFERRED, MED]`；三，「攻击同比 +89%」这类统计全部出自卖防御的公司（[CrowdStrike 威胁报告新闻稿](https://crowdstrike.com/en-us/press-releases/2026-crowdstrike-global-threat-report)），独立第三方数据没有找到；四，智能体安全的能力三家都主要是买来的，CRWD 用约 38 倍 ARR 的股票去买约 11 倍 ARR 的 Zscaler，每股指标增厚是算术结果，不是经营改善 `[COMPUTED]`。

## 企业围绕智能体重做：前瞻指标没有一家在加速

文章说企业流程要围绕智能体重排，受益的是「买下传统公司再用 AI 改造的」和「帮企业做转型的」。第一类在上市公司里基本没有可研究的标的（找到一家 2026-05 上市的 AIAI Holdings，没有拿到任何财务数字）。笔记选了 NOW、PLTR、ACN。

| 公司 | 当期增速 | 前瞻指标 | 读法 |
|---|---|---|---|
| NOW | 订阅收入 +21%（[Q3 新闻稿](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx)，一手） | cRPO +22.5% → +21% → +20.5% → Q4 指引 +18.5%（含 Armis） | 剔除收购后持平到略降 `[INFERRED, MED]` |
| PLTR | 收入 +96%（仓库档案，一手） | 合同总额 +6%；剩余履约义务环比 0% | 收入线加速，订单类指标单季急刹 |
| ACN | 本币 +5%（[AOL 转载电话会](https://www.aol.com/articles/accenture-acn-q1-2027-earnings-185808000.html)，二手） | 新签在 $193 亿–$222 亿之间横走 | 线性偏下；有机指引 0.5%–3.5% `[COMPUTED]` |

**NOW 的报表在 2026 年换了形状。** GAAP 营业利润率从 17% 掉到 9.5%，非 GAAP 只掉 1 个点；前九个月收购付现 $91.7 亿，商誉从 $36 亿增到 $100 亿，新增约 $60 亿债务，Q3 回购为零 `[KNOWN，一手]`。AI 合同额目标从年初 $10 亿上调到 $17 亿，但口径已并入收购来的 Moveworks；管理层自己说 AI 从 2027 年起才更明显地体现在总收入上，等于承认 2026 年的 21% 主要还不是 AI 带来的 `[INFERRED, MED]`。

**ACN 明说 AI 提效有一部分收不回来。** CEO 原话是指引里已包含「the AI productivity that we'll be providing our clients where we don't get it back」；超过 65% 的新签是固定总价；一块收入略高于 $10 亿的业务被 AI 「不成比例地」冲击；15 个月里人数从 77.9 万增到 81.5 万（同一来源，二手）。它是这个主题的卖铲人，也是被这个主题压价的一方 `[INFERRED, MED]`。

**证据支不支持文章。** 方向上支持「重做正在发生」，数字上还没有证明「上市公司从中拿到了指数增长」。三处反方证据已落进 2026 年的数字：Salesforce 最新一季不再给 Agentforce 的 ARR，剔除 Informatica 后收入约 +8% `[COMPUTED, MED]`（[Salesforce 新闻稿](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)，一手）；ACN 在 2025-12 宣布不再披露 AI 新签和 AI 收入；Anthropic 与 OpenAI 在 2026-05 各自设立部署公司，有报道称到 11 月底合计约 800 名驻场工程师（[FourWeekMBA 转述 Barron's](https://fourweekmba.com/ai-openai-and-anthropic-have-800-embedded-engineers-barrons/)，二手转三手）。支持方的证据是 NOW 续约率 98% 和大客户数 +23%，但续约率不反映续约时座席是增是减。

## AI 垂直整合制药：证据支持的是「在位者有喘息空间」那半句

文章说十年后最大的药企会是 AI 垂直整合型的，同时承认监管会拖慢进程。笔记选了 RXRX、GENB、Insilico。三家今天的收入全部是药企付的合作款，没有一分钱产品销售；**截至 2026-12 没有任何 AI 发现的药获批**（[MedCity News](https://medcitynews.com/2026/10/iambic-ipo-techbio-ai-drug-discovery-cancer-her2-kif18a-cdk2-cdk4-iam/)，二手）。

| 公司 | 走得最前的分子 | 是不是 AI 设计 | 决定性读数 | 钱够到什么时候 |
|---|---|---|---|---|
| RXRX | REC-4881，1b/2 期；3 期 2027 下半年才启动 | **不是**，原为 Takeda 的 TAK-733，平台贡献是找新适应症（记忆，HIGH） | 未定 | 公司称「进入 2029 年」；2026 年从股市净拿约 $2.73 亿，约等于前九个月经营流出 $2.65 亿 `[COMPUTED]` |
| GENB | GB-0895，两个 3 期，各 786 人 | 公司称「engineered with AI」，方法未说明；靶点已被现有药物验证 | 2028-12 / 2029-01（ClinicalTrials.gov，一手） | **2028 上半年**，早于读数 |
| Insilico | rentosertib，3 期，仅中国，320 人 | **是**，靶点和分子都出自平台（记忆，HIGH） | 2029（登记主要完成日 2029-10-30） | 上半年经营现金流 +$7,900 万，取决于授权首付 |

来源：[RXRX Q3 新闻稿（finviz 转载）](https://finviz.com/news/413647/recursion-reports-third-quarter-2026-financial-results-and-extends-cash-runway-highlights-positive-clinical-data-in-rec-4881-and-rec-1245-sanofi-development-candidate-option-and-appointment-of-fred-hassan-as-chair)、[GENB Q3 新闻稿（finviz 转载）](https://finviz.com/news/421549/generate-biomedicines-reports-third-quarter-2026-financial-results-and-provides-business-update)、[Insilico 中期业绩会逐字稿](https://ir.insilico.com/media/cglbjdmw/2026-insilico-interim-earnings-call-transcript-clean-ver2.pdf)，均一手。

**「成功率更高」只在 1 期站得住。** 两份统计都显示 AI 公司的分子 1 期晋级率约 74%–90%，高于行业的 40%–65%。2 期互相打架：2024 年 BCG 的统计是 10 个完成、4 个成功，与行业相当（[BCG](https://www.bcg.com/publications/2024/how-successful-are-ai-discovered-drugs-in-clinical-trials)，记忆 HIGH）；2026-10 Oliver Wyman 说 45%–55% 对基准 29%，但 46 个项目里约一半还没结束，口径是「AI 公司的项目」而非逐个核实 AI 贡献（[Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)）。3 期和获批的样本是零到个位数。两家咨询公司都向药企卖 AI 转型服务。**不能据此说疗效成功率已被证明更高** `[INFERRED, MED]`。

**标题金额和实收差一到两个数量级。** Insilico 自己披露 16 笔交易标题合计 $110 亿，截至 6 月底实际实现 $3.08 亿，约 2.8%；GENB 约 3.8%，RXRX 的 Roche 合作约 1.8% `[COMPUTED]`。

**好处目前流向大药企。** Lilly 既是 Insilico 最大的买家（首付 $1.15 亿），又在自建超算、向小公司开放自家模型（[NVIDIA 新闻稿](https://nvidianews.nvidia.com/news/nvidia-and-lilly-announce-co-innovation-lab-to-reinvent-drug-discovery-in-the-age-of-ai)，一手）。Insilico 的 CEO 在业绩会上承认前沿模型实验室「正在吃 AI 制药公司的午饭」。「计算设计的药做到 3 期阳性」的最强单例 zasocitinib 用的是物理模拟而非学习模型，FDA 目标日在 2027 Q1（[HCPLive](https://www.hcplive.com/view/fda-priority-review-granted-zasocitinib-moderate-severe-psoriasis)，二手），主要经济利益归了开发方而不是计算平台方（记忆，MED，未核）。文章标题说 2027 年 10 倍加速；在这三家身上，2027 年没有任何 3 期读数 `[INFERRED, MED]`。

## 芯片设计加速：订单在升，agent 收入一个数字都没有

文章说设计一个内核从一年缩到几天、软硬件协同设计会更普遍。笔记选了 SNPS、CDNS、ARM，理由是三家的收费单位挂在「设计项目的数量和复杂度」上；没选 AVGO、MRVL，理由是它们赚的是替客户把芯片做出来的钱，设计越容易这一层越可能被客户绕开 `[INFERRED, MED]`。

**SNPS** 可比口径在加速：有机 EDA 增速 +8% → +14%（管理层口径，二手），Design IP 从同比下滑转为 Q4 +28.5%，积压订单一个季度多了约 $31 亿到约 $140 亿，主要靠亚马逊一份超 $10 亿、FY28 才开始产生版税的 IP 协议（[Q4 FY26 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)，一手；[TradingKey 转录](https://www.tradingkey.com/news/transcripts/262341212-)，二手）。8-K 里没有出现任何 agent 产品的收入。**CDNS** 全年增速指引三次上调到 21%，但前九个月为并购付了 $21.4 亿，商誉从 $27.5 亿涨到 $49.3 亿，公司不给有机增速；非 GAAP 营业利润率从 47.6% 降到 44.1%，积压订单三个季度只从 $78 亿走到 $82 亿（[Q3 8-K 附件](https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000116/cdns10262026ex9901.htm)，一手）。**ARM** 授权收入 +50% 是「更多公司开始设计芯片」最直接的读数，但公司自己归因于大单时点，年化合同价值只 +12%；版税 +8% 低于预期；它同时在做自己的芯片，与一部分授权客户变成竞争关系（[Arm Newsroom](https://newsroom.arm.com/news/arm-q2-fye27-results)，一手；[Neoteo](https://www.neoteo.com/en/arms-q2-fy2027-revenue-rose-27-as-gaap-income-fell)，二手）。

**证据支不支持文章。** 「更多公司设计芯片」有订单数据支持；「设计快 10 倍」只有卖方和客户自报的数字（验证效率 20 倍、RTL 验证循环快 40 倍），基线各不相同，没有独立测量（[Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers)，二手）。两条主张对 EDA 的方向相反：前者增加工具用量，后者可能压缩单项目的工具时长，净效果取决于一个没人披露的数（单位设计项目消耗的许可证时长）。「用了 agent 的客户需要更多许可证」是卖许可证的人说的。可观察的代理指标是 SNPS 有机 EDA 增速和 CDNS 核心 EDA 增速（现在分别约 +14% 和 +18%）在 agent 正式发布后一年内是否掉头。

## 机器人、实体工程软件、AI 交易：钱流向设备，不流向软件

这三个小主题的共同结构是技术前沿在私营公司手里（机器人基础模型公司、建筑软件新公司、Jane Street），上市标的是最接近的替身 `[INFERRED, MED]`。

**机器人。** Fanuc 订单同比 +49%，但来自数控系统（+130%），机器人订单只 +12.6%、销售 +7.2%，对华机器人销售 −14.3%；公司自己说需求由「AI 数据中心、半导体、人形机器人零部件」的机加工推动，并承认部分订单是因交期拉长而提前下的（[Fanuc 决算说明资料](https://www.fanuc.co.jp/en/ir/announce/pdf/2026/reference202609_e.pdf)、[问答摘要](https://www.fanuc.co.jp/en/ir/announce/pdf/2026/qasummary202609_e.pdf)，一手）。AI 资本开支对 Fanuc 的传导是「机床加工需求」，不是「机器人变聪明」，这条敞口与读者已有的半导体周期敞口同向 `[INFERRED, MED]`。机器人基础模型在客户产线上的付费部署，一例也没找到。Unitree 是唯一一张收入在翻倍的机器人报表（[界面新闻](https://m.jiemian.com/article/15257598.html)、[钛媒体](https://www.tmtpost.com/7923637.html)，二手，招股书和三季报原文未读），但 IDC 称 2026 上半年全球人形出货里科研教育、表演展示、政府数据采集合计占 69%；公司被美国国防部列入「中国军事企业」名单；现市值约为 18 个月前最后一轮私募估值的 23 倍 `[COMPUTED]`；境外个人投资者能否买到未核实。

**实体工程软件。** ADSK 在减速，当前剩余履约义务只 +10%、总剩余履约义务只 +3%，弱于收入的 +17%（[finviz 转载新闻稿](https://finviz.com/news/427039/autodesk-inc-announces-fiscal-2027-third-quarter-results)，一手经转载）；它在从按席位收费转向「席位加按量」，表态是「每台自动化机器都需要一个具名用户席位」（[AEC Magazine](https://aecmag.com/ai/autodesk-beyond-the-seat-the-meter/)，二手）。PCOR 有机增速 15.8% → 17.1%，是软件里唯一小幅加速的，但 Q4 指引扣收购后约 +15%，股权激励占收入 15.5%，约等于当季自由现金流的 85% `[COMPUTED]`（[finviz 转载新闻稿](https://finviz.com/news/414777/procore-announces-third-quarter-2026-financial-results)）。两家都没有披露 AI 收入或客户测得的工期改善。文章说「用 AI 把数据中心建得更快」，在上市公司里能看到数字的是电力和散热设备，增速远高于规划软件的 15%–19% `[INFERRED, MED]`（见「对现有档案的新信息」）。

**AI 交易。** Virtu 前九个月调整后净交易收入 +44%，新闻稿不提 AI，管理层的解释是成交量和波动率高于历史均值、新增约 $9 亿交易资本、扩到新市场，并说技术支出「不是新的加速」（[finviz 转载新闻稿](https://finviz.com/news/416631/virtu-announces-third-quarter-2026-results)，一手经转载；[earningswhispers 转录](https://www.earningswhispers.com/transcript/VIRT/Q32026)，二手）。文章的原话是最会用 AI 的可能是现有的大交易公司、最终拼算力。这条在私营的 Jane Street 身上有迹象：2026-04 承诺采购约 $60 亿算力（[The Next Web](https://thenextweb.com/news/jane-street-coreweave-6-billion-cloud-1-billion-equity-ai)，二手），约为 Virtu 全部投入资本 $34 亿的 1.8 倍 `[COMPUTED]`。如果规模带来规模成立，Virtu 更可能是被挤压的一方 `[INFERRED, MED]`。它与半导体周期的相关性低于其他几家，但它不是 AI 敞口。Man Group 在字面上更贴「AI 对冲基金」，本轮没有研究。

## 「芯片可互换」是不是英伟达护城河的裂缝

**判断：是一条真实但尚未扩大的裂缝，置信度 LOW–MED。** 文章这一条对应两层。框架层（PyTorch 能不能直接跑在别的芯片上）在 2026 年确实前进了一大步，而且是亚马逊、Google 和 Meta 这些自己有芯片要推的公司做的，不是 AI 自动写出来的。内核层（跑得够不够快）才是文章说的「几天而不是一年」，公开证据不支持它已经发生。

| 类别 | 内容 | 来源与质量 |
|---|---|---|
| 已知 | 定制芯片在美元上跑得比 Nvidia 快：Broadcom AI 半导体 $223 亿，同比 +245%；Nvidia 总营收 $1,158 亿，同比 +103%，数据中心 $1,076 亿 | [Broadcom 8-K](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm) 一手；[老虎证券电话会纪要](https://www.itiger.com/news/1137495589) 二手 |
| 已知 | Broadcom AI 半导体 ÷ Nvidia 数据中心 ≈ 20.7%，一年前约 12.6% | `[COMPUTED]`；一年前 Nvidia 的 $512 亿来自记忆，未核；口径含双方网络产品，未算 Marvell、AMD 等 |
| 已知 | 按出货量，定制芯片约占 2026 年 AI 服务器 27.8%，GPU 69.7% | [TrendForce](https://www.trendforce.com/news/2026/03/20/news-csps-accelerate-asic-push-in-2h26-challenging-nvidia-as-mediatek-guc-alchip-benefit/) 二手 |
| 已知 | PyTorch 原生后端覆盖 Trainium（2026-10-20 公开测试）和 TPU（论文）；首版不支持动态形状，约 22,000 个上游测试被跳过 | [mindpattern 简报](https://mindpattern.ai/s/2026-10-20-pytorch-now-runs-on-trainium-and-tpus-without-a-rewrite-and-that-loosens-cuda-s-grip) 二手转述，PyTorch 博客和论文原文未读 |
| 已知 | 在一款非 Nvidia 加速器上，AI 写的内核最好只到硬件上限的 10.7%，对线上手写内核是 0.99 倍和 0.85 倍，「没有任何 agent 追平线上内核」 | [arXiv 2607.14541](https://arxiv.org/html/2607.14541v1) 一手 |
| 已知 | Nvidia 毛利率 Q3 为 74.9%，Q4 指引 71%–72%；Broadcom 同期 73% → 约 71%，两家归因相同（内存成本） | 老虎证券纪要、[GuruFocus](https://www.gurufocus.com/news/9249090)，二手 |
| 已知 | 超大规模云厂商占 Nvidia 数据中心收入约 56% | `[COMPUTED]`，输入为二手 |
| 只是声称 | 「几天做出一个内核」 | 文章本身，无证据；笔记未找到支持案例 |
| 只是声称 | TorchTPU「性能有行业竞争力」 | [arXiv 2610.24161](https://arxiv.org/abs/2610.24161) 摘要，无基准数字 |
| 只是声称 | 「Q4 是毛利率底部」；Vera Rubin 每瓦 token 数是上一代 10 倍 | Nvidia 代理 CEO，二手 |
| 只是声称 | Deepgram 在 Trainium 上每美元多处理约 60% 音频；迁移 vLLM 约 2–6 周 | 二手，后者为厂商相关博客，质量低 |
| 只是声称 | 2027 年定制芯片出货量超过 GPU | [BigGo 转述 DIGITIMES](https://finance.biggo.com/news/fc88455b-8899-4a8f-b01b-70715901c3b4)，二手转二手；[Omdia](https://omdia.tech.informa.com/blogs/2026/aug/2028-the-year-of-the-custom-asic-transition) 给的是 2028 年 |

三点读法。第一，出货量份额和收入份额差很大，因为定制芯片单价低得多；「2027 年出货量超过 GPU」和「Nvidia 仍拿七八成收入」可以同时成立。第二，毛利率现在既不能证实也不能证伪：Nvidia 和 Broadcom 的毛利率同时下行、幅度相近、归因相同，说明这一轮是成本侧的事，要看内存成本稳定之后 Nvidia 回不回得去 `[INFERRED, MED]`。第三，Nvidia 现在讲的差异化是「计算、网络、系统、算法、软件一起设计」加每年一代，网络单季超过 $210 亿；被分析师直接问到定制芯片时，代理 CEO 没有正面回答。叙事重心从软件生态移到整机柜和网络，与文章的方向一致，但这是从措辞推出来的，电话会全文没读完，没有找到关于 CUDA 的原话 `[INFERRED, LOW]`。

| 方向 | 可观察量 | 现在的读数 | 什么时候能看 |
|---|---|---|---|
| 证实 | Broadcom AI 半导体 ÷ Nvidia 数据中心继续上升 | 约 21%（一年前约 13%） | 2027-02 下旬到 3 月初，两家下一季财报 |
| 证实 | Nvidia Q1 FY28 毛利率指引低于 72%，而 Broadcom 毛利率同期企稳 | Q4 指引 71%–72%，FY28 口径 72%–73% | 同上（这条已在仓库 NVDA 档案里） |
| 证实 | Nvidia 超大规模客户占比连续下降而总量不降 | 约 56% | 每季 |
| 证实 | TorchNeuron 被跳过的测试数大幅下降、支持动态形状、正式发布 | 约 22,000 个，公开测试 | 公开仓库 |
| 证实 | 前沿实验室以自己的名义说某个生产训练负载几周内迁到非 Nvidia 芯片，并给性能对比 | 未找到 | 不定 |
| 证实 | 内核基准上无人工介入的 agent 稳定超过线上手写内核 | 0.99 倍，小样本 | 2027 年论文 |
| 证伪 | Nvidia 毛利率按指引回到 72%–73%，数据中心收入继续环比增长 | — | FY28 各季 |
| 证伪 | Broadcom FY27 AI 收入目标 $1,250 亿没有兑现，或定制芯片项目延期 | 目标为二手，未对 8-K 核 | FY27 各季 |
| 证伪 | 一年后两个 PyTorch 后端仍停在测试版 | — | 2027-10 |
| 证伪 | 2027 年的内核基准论文结论仍是「追不上线上内核」 | — | 2027 年 |

还有一条推断值得记：如果「可互换」为真，受损的不只是 Nvidia 的软件锁定，也包括每一家定制芯片的锁定，价值会流向每 token 成本最低的一方和不挑芯片的收费口（EDA、晶圆代工）`[INFERRED, LOW]`。这是笔记的推断，不是文章说的。

## 对现有档案的新信息

以下各项是笔记查到、而仓库档案尚未记录的内容，供 2026-12-21 周复盘使用。除注明外均为二手或经转载的一手，未读原始文件。

| 档案（最后更新） | 新信息 | 对档案的含义 |
|---|---|---|
| NOW（06-24） | 股价 $95.9 → $79.14；**「净现金」不再成立**（现金加投资 $69.6 亿对债务 $84.2 亿，聚合站口径）；Armis（约 $77.5 亿现金）与 Veza 完成；Q3 回购为零；GAAP 营业利润率 9.5%；AI 合同额目标 $15 亿 → $17 亿且并入 Moveworks；续约率 97% → 98%；cRPO +20.5%，Q4 指引 +18.5%（[Q3 新闻稿](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx)，一手） | 档案红线是「cRPO 低于 18%」：按报表口径没破；若 Armis 贡献约 175 个基点，内生约 +16.75%，可能已破 `[COMPUTED, LOW-MED]`，但那 175 个基点的方向未核实。**首要引信「活跃座席增速」Q2、Q3 都没找到。** Q2、Q3 财报都没有回写 |
| PLTR（11-11） | 只有价格和日程：$168.82 → $194.80；期间低点 $143.49（11-20）；两家卖方 12-01 首次覆盖；Q4 财报日聚合站列 2027-02-01（公司未确认） | 没有新经营数据；证伪条件表全部待 Q4 |
| SNPS（06-19） | 有机 EDA +14%；Design IP Q4 +28.5%；积压约 $140 亿；亚马逊超 $10 亿 IP 协议（FY28 起才有版税）；与 OpenAI 的分成合作（无金额）；FY27 指引收入 $111–112 亿；债务停在约 $100 亿，Q4 没还债、做了 $10 亿加速回购；自由现金流里约 $4 亿是提前收款（[8-K](https://www.sec.gov/Archives/edgar/data/0000883241/000119312526491035/d165275dex991.htm)，一手） | 档案里「自由现金流被去杠杆占用几年」与 Q4 事实不符；中国收入占比仍是 FY24 的旧数 |
| CDNS（06-19） | 九个月并购付现 $21.4 亿，商誉近乎翻倍；非 GAAP 营业利润率 44.1%（上年 47.6%）；积压 $82 亿；股价约 $388 → $322.16（[8-K](https://www.sec.gov/Archives/edgar/data/0000813672/000081367226000116/cdns10262026ex9901.htm)，一手） | 档案里「全有机增长、无大并购」**已过时** |
| ARM（06-21） | 股价约 $396 → $192.60，市值约 $4,170 亿 → $2,061 亿；版税 +8% 低于预期；授权 +50% 但年化合同价值 +12%；自有芯片有了订单和交付时点（Q4 FYE27 首批），两个财年合计最多 $20 亿（[Arm Newsroom](https://newsroom.arm.com/news/arm-q2-fye27-results)，一手） | 「只收税」变成「也下场」；自由现金流、股权激励、RPO 仍没取到 |
| AVGO（05-07） | Q4 FY26 营收 $354.4 亿（+97%），AI 半导体 $223 亿（+245%）；FY26 自由现金流 $452.8 亿、股权激励 $83.3 亿；总债务 $572.2 亿；Q1 FY27 指引营收约 $387 亿、AI 半导体 $260 亿（[8-K](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm)，一手）。定制加速器约占 AI 收入 75%、FY27 AI 目标 $1,250 亿、毛利率 73% → 约 71% 只有二手 | 档案缺两个季度；它是 Nvidia 护城河问题里分子那一侧的读数 |
| VRT（07-01） | Q3 净销售约 $43.1 亿，+61%（有机 +55%）；有机订单同比超 +100%；**管理层表示今后不再披露订单数据**（[finviz 转载新闻稿](https://finviz.com/news/409734/vertiv-reports-strong-third-quarter-2026-with-net-sales-growth-of-61-organic-orders-growth-over-100-and-diluted-eps-growth-of-91-adjusted-diluted-eps-growth-of-78-raises-full-year-2026-guidance-across-all-key-metrics)） | 档案破论点信号 3（订单出货比掉头）的读数被关掉了；全年指引两个口径未核；现价未刷新 |
| GEV（05-07） | Q3 订单 $293 亿（有机 +96%）；燃机「积压加预留」116 → 122 GW，**单季只增 6 GW，上半年每季是两位数**；管理层预计 2027 年订单增长但不及 2026 上半年节奏；拟约 $90 亿收购 Trench Group（[GE Vernova 新闻稿](https://www.gevernova.com/news/ge-vernova-reports-strong-third-quarter-2026-financial-performance)、[Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)） | 档案缺 Q2、Q3；订单二阶导放缓是和 VRT 同类的信号；有机筛子要看 Trench |
| ETN（05-07） | Q3 销售 $89 亿（+28%）；数据中心收入约 +65%；电气板块积压 +46%；全年调整后每股收益指引 $13.70–13.80；拟 €8.1 亿收购 COL Group（[finviz 转载新闻稿](https://finviz.com/news/414001/eaton-reports-record-third-quarter-2026-results-with-strong-organic-growth-accelerating-record-orders-and-backlog-raises-organic-growth-guidance)） | 档案缺 Q2、Q3 |
| SYM（12-07） | 2026-10-29 与 Walmart 签扩大协议，预计在 FY2027 Q1 给积压增加近 $70 亿；Q1 FY27 指引收入 $8.05–8.25 亿（[MarketBeat 摘要](https://marketbeat.com/instant-alerts/transcript-symbotic-q4-earnings-call-highlights-2026-11-23)） | 新增积压仍来自 Walmart，集中度没变 |
| TSLA（12-07） | 一条二手说法：Optimus 周产量从 Q2 的「几十台」升到 8 月的「几百台」，内部目标 2026 年底超 1,000 台/周；手部仍需人工装配；外部交付仍是 2027 年底（[The Next Web 转述 The Information](https://thenextweb.com/news/tesla-optimus-production-hands-suppliers)，单一来源链，LOW） | 与档案「据报只生产了几百台」口径不同，需要对一下；12 月没有新信息 |
| NVO（07-17） | 2026-04 与 OpenAI 签全企业合作；2026-08 与 AWS；2026-09-16 与 Anthropic，用 Claude 做药物发现（[Euronews](https://euronews.com/health/2026/09/16/danish-pharma-giant-novo-to-use-anthropics-claude-to-advance-ai-drug-discovery)，二手） | 档案停在 7 月，三笔都没记；金额和条款未披露 |
| LLY（12-15） | 档案只有一句未复核的旧记录。新增：LillyPod 超算 2026-02 投入运行（1,016 块 GPU）；2026-01-12 与 NVIDIA 设联合实验室，五年最多 $10 亿；TuneLab 向小公司开放模型；2026-01-08 与 Chai 合作；2026-03 给 Insilico 首付 $1.15 亿（最高 $27.5 亿）；2026-12-01 与 Biolojic 合作（[NVIDIA 博客](https://blogs.nvidia.com/blog/2026/02/26/lilly-ai-factory-live/)、[Business Wire](https://www.businesswire.com/news/home/20260108131261/en/Chai-Discovery-Announces-Collaboration-with-Eli-Lilly-and-Company-to-Accelerate-Biologics-Discovery) 一手；[BioPharma Dive](https://www.biopharmadive.com/news/eli-lilly-insilico-ai-medicine-drug-discovery/816088/) 二手） | 在位者不需要拥有任何一家 AI 制药公司就能拿到产出；与 Isomorphic 合作的 2026 年进展未找到 |

另外三条顺带的：TWST 的 FY27 指引假设 AI 药物发现贡献 $1 亿收入，买方正是本报告里这类靠融资活着的公司；NET、IBKR、ISRG、TEM、MRVL、ALAB 本轮没有重新研究。

## 没找到的，以及靠二手和记忆的地方

**通用限制。** 五份笔记的研究者都没有读到文章原文，主题描述来自任务说明；仓库里的那份是摘要，不是全文，所以作者对各条是否有限定（比如「可互换」是否只指推理）无法判断。文中「万个智能体攻数学难题」等几件事摘要已标未核实。所有 12-17 / 12-18 的价格和倍数来自同一家聚合站，未交叉核对；笔记查过的公司（网络安全三家、AI 制药三家）都没有找到全摊薄股本，其余公司没有查。多个公司 IR 页返回 403，相应数字来自转载页或搜索摘要；一份笔记说明网页内容经抓取工具的小模型转述，数字有转抄风险。没有一家读了 10-Q、年报或招股书全文。五份笔记都没有派 `value-investor`，也都没有做估值假设表。

| 主题 | 未找到 / 未研究 | 二手、单一来源或记忆（未核） |
|---|---|---|
| 网络安全与治理 | 三家的净收入留存率具体数、客户集中度；CRWD 加权股本及同比、拆股公告（股本 10.3 亿股与年初量级不符，推断拆过股，未核实）；CRWD 2024 年宕机补偿到期对「加速」成色的影响；PANW FY26 Q4 和 FY27 Q1 的有机增速、回购、身份业务 ARR；SAIL「AI 驱动 ARR」定义、股权激励、加权股本、Q2 实际 ARR；Okta 智能体收入；CRWD 其他 AI 产品 ARR；独立第三方的攻击量统计；续约降价的数字证据；2026 年三家自身的安全事件（没检索到不等于没有）；Zscaler 交易的反垄断分析和股东表决日；实验室安全产品收入；三家官方下次财报日；Koi、Applied Compute、Onum 的价格。**SentinelOne、Rubrik 没有检索，淘汰它们没有数据支撑，只是调用预算不够，不能写成研究后排除** | Prisma AIRS $1.7 亿与 XSIAM $8 亿（Zacks 转述，原文打不开）；PANW cRPO $94 亿（同上）；Fiddler / Dreadnode 价格（媒体转述媒体）；Thoma Bravo 持股 79%（单一来源）；国土安全部警告（未见原始通告）；Protect AI 收购的时间和价格（记忆）；CRWD 2024-07 宕机约 850 万台设备（记忆）；Zacks 一句未指明是哪笔收购的「FY29 贡献 $10 亿」——笔记明确说不要引用 |
| 企业智能体 | **NOW 活跃座席增速（最重要的缺口）**；NOW 净留存率、Pro Plus 加价、座席与用量的占比、Q2 利润率和现金流、Q3 电话会英文全文、assist 或 token 绝对量；Moveworks 和 Veza 的收入贡献、Veza 价格、Armis 当前 ARR；ACN 股权激励、股数、按结果付费占比、历年收购支出和有机增速、单项目收入和利用率、与两家实验室合作的条款；PLTR 是否有新计价方式；三家的付费智能体客户数；第三方智能体使用份额；客户自建导致的流失；三家财报日都没有公司公告佐证，ACN 日期未找到。**MSFT 没有调研**（按先验判断排除）；AIAI Holdings 没有财务数字；其他服务商（Globant、EPAM、IBM 咨询、印度外包商）没有系统搜索 | NOW 2025 年各季增速、ACN FY25 各季增速、Moveworks 约 $28.5 亿、ACN 历史倍数（均记忆）；Armis 对增速 125 / 175 / 200 个基点的方向（搜索摘要写成「减少」，未核实）；NOW 管理层说法出自付费墙摘要；ACN Q3 FY26 营业利润率摘要自相矛盾，未采用；Fortune 写的 NOW 市值 $1,385 亿与现值冲突，未采用；Workday「AI ARR 超 $7.5 亿」只见一家二手；约 800 名驻场工程师是二手转三手；CRM 的 Q4 cRPO 指引来自搜索摘要 |
| AI 制药 | AbCellera、Certara、Simulations Plus 的 2026 年数字（**按记忆中的商业模式排除，未核**）；Iambic 现价和市值；Isomorphic、Chai、Bluenote 的上市计划；Isomorphic 2026 年是否已给药；单项目全成本；rentosertib 美国 2 期状态和全球 3 期计划；zasocitinib 头对头试验结果（未查）；GB-0895 的设计方法（S-1 未读）；任何 AI 分子 3 期成功率统计；「AI 缩短临床前时间」的独立对照研究；RXRX Q1 全部损益和 Q2 费用明细、Bayer 合作现状；GENB 经营现金流、超额配售是否行使、有无中期分析；Insilico 研发费用单列、各合作方收入占比、2026 年是否配售；大药企内部 AI 设计分子的数量；OpenAI、Anthropic 与药企合作的金额；三家确切财报日 | Nature Reviews Drug Discovery 2026 一文只有 Axios 的二手转述，原文、样本量、作者都没查到；rentosertib 论文关于 2 期失败率的话是二手转述；Takeda 买 zasocitinib 的 $40 亿首付、Roche $1.5 亿和 Sanofi $1 亿首付、Insilico 发行价 HK$24.05、REC-1245 / REC-7735 的 AI 设计细节、Schrödinger 已不持有主要经济权益（均记忆）；Insilico 资产负债表明细来自搜索摘要（港交所 PDF 未能解析）；聚合站的 Insilico 滚动净亏损与上半年盈利对不上，疑为口径问题，未核；Absci 当日跌幅各家报道从 25% 到 51% 不等；RXRX Q2 收入有 $730 万和 $770 万两个数 |
| 芯片设计与协同 | **文章原文**；ARM 的自由现金流、股权激励、RPO、现金、授权份数；Nvidia 电话会关于 CUDA 的原话、软件单独收入，一手 10-Q（延迟提交）；流片数量；SNPS FY26 中国收入占比、与 OpenAI 的分成比例、亚马逊协议版税率、Q1 FY27 财报日；CDNS 有机增速、收购明细、agent 定价；任何一家的许可证席位数；AI 实验室是否自研签核级工具；实验室关于迁移成本的一手表态；**任何「用 AI 写内核把训练负载几周内迁出 CUDA」的有记录案例**；Meta、微软、OpenAI 自研芯片的软件栈现状；按收入口径的 2027 年定制芯片份额预测。Alchip、GUC、ALAB 的下半年数字是未检索，不是没找到 | Broadcom 的 75% 占比和 $1,250 亿目标（二手）；Nvidia 一年前数据中心收入约 $512 亿、Nvidia 2025-12 入股 Synopsys $20 亿（记忆）；SNPS 有机 EDA 增速只有管理层口径，投资者日目标未对原文核；两个 PyTorch 后端的描述是转述；质疑内核提速的论文只见标题；Ricursive 融资数字是中文转述；Nvidia 收入份额估计来自低知名度博客且互相不一致；ARM 版税一致预期两个数不一致；CDNS 财报日 2027-02-16 无公司公告；SNPS 6 月债务约 $135 亿为旧档案口径，待核 |
| 机器人、工程软件、交易 | ABB 机器人部门出售是否交割；**Flow Traders、Man Group、Trimble、PTC、Siemens 未核数字**（后三家按记忆中的业务结构淘汰）；Fanuc 积压绝对额、分部门利润率、股权激励、在华份额的第三方数据；机器人基础模型在客户产线的付费部署；Unitree 均价、分用途销量、前五大客户、Q3 毛利率、现金流、存货、确切年报日，以及境外个人能否买；ADSK 净留存率、席位数、AI 付费客户数、MaintainX 价格、下次财报日；PCOR 的 AI 档位收入、数据中心客户占比、可转债条款、下次财报日；Virtu 电话会全文、股权激励、回购；任何上市交易公司量化披露「AI 提高了交易利润」；VRT 积压绝对额；VRT / GEV / ETN 现价和估值没有刷新；SYM 下次财报日 | Unitree 全部数字是媒体转述招股书和三季报；IFR 数字取自搜索摘要；Jane Street 的收入和利润是博客转述，2025 年净交易收入两个口径相差一倍，未能核对；ADSK 按量收入约 17% 来自搜索摘要；Procore 按施工额定价、ADSK 早先加速部分来自销售模式改变（均记忆）；Nemetschek 各家报道互相矛盾，未采用；Optimus 产量是单一来源链；VRT / GEV / ETN 的 Q3 数字来自搜索摘要，未读原始新闻稿 |

## 可选动作

**默认分支：不动。** 这份报告没有改变任何一个机械触发器的读数，也没有给出任何一家「该买」的依据：十七家里没有一家同时满足「贴合主题」和「数字上已经证明」，其中多家的驱动与读者已有的 AI 资本开支敞口同向（笔记点名的有 Fanuc 的订单、Procore 的数据中心需求、Unitree 的热度），唯一低相关的 Virtu 又不是 AI 敞口。不动的后果有两条：一是组合 AI 敞口仍在约 55%，高于 50% 上限，这件事由仓位纪律处理，本报告不涉及；二是如果连档案也不更新，周复盘会拿着过时的红线读数——NOW 的「净现金」、CDNS 的「全有机」、VRT 的订单信号、GEV 的燃机节奏、NVO 的三笔合作都已经变了。

除此之外可以做的只有研究动作 `[INFERRED]`。其一，把上面的十七家并排表带进 12-21 周复盘，对现有持仓逐个问同一句话：它的增长是哪一种，市场按哪一种给的价。其二，按「对现有档案的新信息」一节回写九份过期档案，优先 NOW（红线可能已破、首要引信缺读数）和 VRT（信号被关）。其三，把 Nvidia 那六个证实量和四个证伪量并进周复盘的读数表，第一个开奖点是 2027-02 下旬到 3 月初两家的财报。其四，若对表里任何一个不在持仓的名字起了兴趣，先派 `value-investor` 出判决并落到 `tickers/`，再走 `valuation-assumptions`；本报告是事实档，替代不了这两步。

| 日期 | 事件 | 来源质量 |
|---|---|---|
| 2027-01-27 | NOW Q4：座席增速、内生 cRPO、AI 合同额是否到 $17 亿 | 二手，公司未确认 |
| 2027-01-28 / 01-29 | Virtu、Fanuc 财报 | 二手 |
| 2027-02-01 | PLTR Q4：档案证伪条件表开奖 | 二手，公司未确认 |
| 2027-02-03 | ARM：版税增速、自有芯片首批交付 | 二手 |
| 2027-02-16 | CDNS：核心 EDA 增速 | 二手，无公司公告，待核实 |
| 2027-02 下旬至 3 月初 | Nvidia 与 Broadcom：比值、毛利率指引 | 按往年节奏推断 |
| 2027 Q1 | zasocitinib 的 FDA 目标日 | 二手 |

## Conclusion

Elad Gil 那句话原本是一句泛泛的警告，把它套到具体公司上之后，变成了一张可以每季度更新的表：增速一列、倍数一列，再加一列「AI 收入到底披露了多少」。这张表目前的样子是，叙事最响的地方披露最少——两家公司在 2026 年停报了 AI 指标，EDA 两家一个 agent 收入数字都没有，而报表上真正几十到几百个点的增速出现在芯片、电力和散热设备这些读者早已重仓的方向上。换句话说，这篇文章对一个已经超限的组合没有提供新的去处，它提供的是一个检查现有持仓的问法。

对 Nvidia 而言，值得记住的不是「护城河有没有裂缝」，而是裂缝会先在哪里显形：不在内核基准论文里，而在两个比值和一个毛利率上。文章给不出证据的那一半（AI 几天写出内核）恰恰是决定这条裂缝会不会变宽的那一半，所以它应当留在待观察一栏，置信度 LOW，直到上面那张表里有读数变色。

`[RULES I BROKE]`：（1）全局规则要求每条论断都带标签，本报告在表格里用「来源与质量」列和文首口径说明代替了逐格标签，只在计算、推断和记忆处逐条打标。（2）`report-writer.md` 要求叙述体、不用列表，本报告按任务的专门要求改用短节加表格。（3）「市场按哪一种给的估值」一问只做了增速与倍数的并排分类，没有做假设表，因此没有回答「是否合理」。（4）笔记里若干历史数字来自训练记忆未重核，已在「没找到的」一节集中列出。
