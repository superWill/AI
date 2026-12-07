---
ticker: TEM
name: Tempus AI
sector: Healthcare / Diagnostics + Data
layer: N/A
position_type: none            # 不持有
status: passed                 # value-investor 判「不懂，过」
last_updated: 2026-12-01
data_source: 2026-11-17 value-investor 判决（Q3'26 8-K 业绩稿 EX-99.1 一手直读；电话会为 MarketBeat 二手转述；10-Q 全文未读；现价 yfinance 11/16 收盘）
---

# Tempus AI (TEM)

> 这是一份**判决记录**，不是完整档案。起因：2026-11-17 用户看到段永平 Q3 13F 里有 2 万股 TEM（占其组合 0.01%，观察仓）后问「对标谁」「值不值得碰」。

## 一句话定位

三块拼成的公司：肿瘤基因检测（收入大头，靠医保和商保报销）、遗传病检测（2025 年初收购 Ambry）、把「临床记录 + 基因」数据授权给药企并做 AI 应用（收购了 Paige）。整体最接近的对标是 Caris Life Sciences；检测对 Foundation Medicine（罗氏）、Guardant、Natera；数据对 Flatiron（罗氏）。`[KNOWN, 凭训练记忆, MED]`

## 2026-11-17：`value-investor` 判决 —— 不懂，过（停在第 1 关）

**讲不清它靠什么赚钱。** 逐块看：

- **检测**：只披露总量。Q3 收入 $303.5M（+20%），肿瘤检测量 +32%，毛利率 62.4%。**没有**每次检测的单价、医保与商保各报多少、拒付率。`[KNOWN, HIGH, Q3 8-K]`
- **涨价来源不在公司手里**：2027 年约 $80M 的肿瘤单价提升取决于 FDA 批准的 xT 拿到的医保定价。`[KNOWN, MED, 电话会转述]`
- **数据**：收入 $108.1M（+33%）。剩余合同价值、净收入留存率本季都没披露。关联方 Pathos 一家贡献 $22.1M（约占数据收入 20%）；SB Tempus 一个季度内从 $6.3M 降到 0。`[KNOWN, HIGH, 8-K]`
- **AI（Paige）**：收入没有单独拆出。
- **医生为什么不换到 Foundation / Caris / Guardant**：说不出具体机制。

第二、三、四关没有走到。

**顺手看到的事实（不作判决依据）：**

- Ambry 收购满一年，Q3 同口径只增长 3%。`[KNOWN]`
- 还在继续收购：Personalis 的股东投票定在 11/30，管理层承认它「每做一次检测都亏钱」。`[KNOWN, MED]`
- 市值约 $11.8B，企业价值约 $12.3B，约为过去 12 个月收入的 8 倍。`[COMPUTED]`
- 前 9 个月经营现金流 −$71.6M，股权激励每季度约 $50M → owner earnings 为负。可转债约 $1.35B。`[COMPUTED / KNOWN]`

**五个永久损失来源：** 踩第 2 条（能力圈外）；第 1 条（为增长付高价）可能也踩。

**证伪条件（复核日 2027-03）：** 2027-03-01 前发布的 FY2026 10-K 同时满足 (a) 分产品披露每次检测的单价和报销率、数据业务的剩余合同价值和净收入留存率；(b) 经营现金流 − capex − 股权激励 ≥ 0。两条都满足就重审第一关。

**引文：**「Predicting the long-term economics of companies that operate in fast-changing industries is simply far beyond our perimeter.」（1999 年报，`data/brk-annual-reports/txt/1999.txt` 第 837–838 行，agent 已 Grep 核对）

**它列的「不知道」：** 10-Q 全文没读；各项检测的单价和报销结构；剩余合同价值、净收入留存率、对 Google 等大客户的依赖；Personalis 收购价；11/10–11/16 一周跌约 20% 的原因。

## 可选动作

- **不动（默认）** = 不持有，不建仓。按项目规则，「不懂，过」到此为止，不用期望值或情景把它绕过去。
- 想继续看：先补上面「不知道」里的头三项（读 10-Q），再重跑第一关。

## 参考

- [Q3 2026 8-K 业绩稿 EX-99.1](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442619/tem-ex99_1.htm)
- [Q3 业绩会转述（MarketBeat，二手）](https://www.marketbeat.com/instant-alerts/transcript-what-tempus-ai-tem-said-on-its-q3-earnings-call-2026-11-02/)
- 前向记录：`notes/2026-11-16-value-investor-agent-eval.md` 第四节

## ⭐ 2026-12-01：Personalis 并购预计今日交割 —— 判决不变，补事实

> 起因：用户看到一条「AI 医疗大并购、都在抢数据」的帖子后要求分析 TEM。按 `ticker-verdict` 流程：已有判决、不到一个季度、改判条件未触发 → **不重判**，只补 11-17 之后的事实。这一节由主会话整理，没有再派 `value-investor`。

**并购条款** `[KNOWN, MED-HIGH；S-4 / 8-K 的搜索摘要，原文未逐页读]`

- 每股 $16.25，总价约 $15 亿；Tempus 此前已持有约 12.5%。7 月 23 日宣布，11/30 股东会通过（赞成 7,931 万股、反对 787 万股），公司预计 12/01 交割。**交割完成的公告未查到。**
- 换股比例 0.2445，对应 Tempus 股价约 $66.5（16.25 ÷ 0.2445，COMPUTED）。Tempus 股价低于 $48.42 时比例封顶 0.3356。
- Tempus 可选择最多 50% 用现金支付。是否行使、最终发了多少股：未查到。全部换股时新发约 2,300–2,650 万股（COMPUTED，取决于 Tempus 自持部分是否注销），选现金则约一半加数亿美元现金。

**买进来的是什么** `[KNOWN, MED；Personalis Q3'26 数字来自二手转述，几处互相不一致]`

- Personalis Q3'26 收入 $2,560 万（去年同期 $1,450 万），其中临床检测收入只有 $440 万；临床检测量 13,157 次。
- Q3 经营亏损 $3,550 万（去年同期 $2,330 万）。净亏损有 $3,170 万的说法，未对上一手。
- 账上流动性约 $2.13 亿（单一二手来源）。
- Tempus 管理层在 11/02 电话会上承认这项检测每做一次都亏钱，交割后由 Tempus 承担。

**对照 Tempus 自己** `[KNOWN / COMPUTED]`

- Tempus Q3'26 收入 $4.115 亿（+23%，去年同期增速约 85%），调整后 EBITDA $2,560 万（去年同期 $148 万；媒体称「首次为正」不准确，去年同期已略为正）。GAAP 净亏损 $1,490 万，其中含 $4,280 万有价证券未实现收益和 $5,080 万股权激励及相关税费；剔除证券收益后净亏损约 $5,770 万（COMPUTED）。2026 全年指引：收入 $16.0–16.05 亿，调整后 EBITDA 约 $6,500 万（未上调）。
- Personalis 单季经营亏损 $3,550 万，高于 Tempus 单季调整后 EBITDA；年化约 $1.4 亿，是 Tempus 全年调整后 EBITDA 指引的两倍多。**并表后「调整后 EBITDA 转正」这一条大概率被吃掉**（INFERRED，MED；未计协同）。
- 一篇二手分析称 Tempus 过去 12 个月自由现金流约 −$1.51 亿（未核）。

**论点变化**

- 11-17 判决的两条依据都没有改善：单位经济仍未披露；owner earnings 仍为负，并且买入了一项更亏的业务。
- 增长越来越多是买来的：Ambry（2025 年初）、Paige、Personalis（memory `organic-growth-screen`）。Ambry 满一年后同口径只增长 3%。
- 「把数据做厚」是外部解读。公司公告的理由是把复发监测（MRD）检测整合进肿瘤平台。
- **裂缝**：复发监测是按病人反复收费的检测，Medicare 已覆盖三个适应症。如果它的单次检测能扭亏，这笔并购就是在低位买到了一条增长线。我没有数据判断它能否扭亏。

**11-17「不知道」清单的进展**

- Personalis 收购价：已查到（上面）。
- 11/10–11/16 一周跌约 20% 的原因：二手报道归因于 AI 板块整体下跌、并购摊薄担忧和增速放缓，没有单一原因。11/18 收盘 $63.62，9/28 的一年高点收盘 $85.08。
- 其余各项（10-Q 全文、各检测单价与报销结构、剩余合同价值、净收入留存率、大客户依赖）：仍未查。

**改判条件**：不变，仍是 2027-03-01 前的 FY2026 10-K 两条。并表后第 (b) 条（经营现金流 − capex − 股权激励 ≥ 0）更难满足。下一个读数是 2027 年 2 月的 Q4 财报，届时首次并表 Personalis。

**来源**

- [Tempus S-4/A（SEC）](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526426683/d864810ds4a.htm)
- [Tempus Q3'26 8-K 业绩稿（SEC）](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526442619/tem-ex99_1.htm)
- [Investing.com：Personalis 股东批准合并](https://www.investing.com/news/sec-filings/personalis-shareholders-approve-merger-with-tempus-ai-93CH-5057052)
- [GenomeWeb：Tempus 以 15 亿美元收购 Personalis](https://www.genomeweb.com/cancer/tempus-acquire-personalis-15b)
- [Personalis Q3'26 业绩（Business Wire 转载）](https://www.financialcontent.com/article/bizwire-2026-11-4-personalis-reports-third-quarter-results)
- 股价：yfinance 日收盘，8/25 $68.73 → 9/28 高点 $85.08 → 11/20 低点 $54.04 → 11/30 $59.87
- [Trefis：Tempus 股价变化](https://www.trefis.com/stock/tem/articles/624969/what-changed-for-tempus-ai-stock-and-what-did-not/2026-11-13)

## 2026-12-07：Personalis 交割完成 —— 判决不变（不重判：判决不到一个季度，改判条件未触发）

- 12/01 公司公告交割完成：约 **$6 亿现金 + 约 $9 亿 Tempus A 类股**（[SEC 8-K EX-99.1](https://www.sec.gov/Archives/edgar/data/0001717115/000119312526483808/d165481dex991.htm)，一手；[Tempus 新闻稿](https://www.tempus.com/news/pr/tempus-completes-acquisition-of-personalis/)）。`[KNOWN, HIGH]`
- 现金部分据报部分由 Ares 管理的基金提供的新信贷安排融资，一说为 $3.85 亿定期贷款（[Digital Health News](https://www.digitalhealthnews.com/tempus-completes-1-5b-personalis-acquisition-)，二手；金额未核）。`[KNOWN 二手, LOW-MED]`
- 粗算稀释：$9 亿 ÷ 约 $60/股 ≈ 1,500 万股，约为原股本的 8–9%（按市值约 $118 亿反推股本，未核最终股数）。`[COMPUTED, LOW]`
- **论点变化**：owner earnings 为负的公司，再用约 8–9% 的股本加新增借款买入一项「每做一次检测都亏钱」的业务。判决依据（单位经济未披露、owner earnings 为负）没有改善，第 (b) 条改判条件更难满足。下一个读数：2027-02 的 Q4 财报（首次并表）与 2027-03-01 前的 FY2026 10-K。

## 2026-12-07：业务深度调研 —— 判决不变

全文：[`reports/Tempus AI 业务拆解.md`](../reports/Tempus%20AI%20业务拆解.md)（笔记在 `research_notes/Tempus AI 业务拆解/`）。对两条改判条件的含义：
- (a) 披露：**部分补上**——FY2025 10-K 已有肿瘤平均报销约 $1,600、遗传约 $770、曾获付款比例约 55% / 50%、Medicare 占肿瘤检测量 26%；剩余合同价值 >$11 亿（含期权）、净收入留存 126%（均为 FY2025，2026 未更新；GAAP RPO 仅 $5.14 亿）。仍缺分产品单价与 2026 年口径。
- (b) owner earnings：**远离**——FY24 −$7.45 亿（含 IPO 一次性 SBC）、FY25 −$3.70 亿、9M'26 −$2.63 亿；FY2026 几乎确定不满足。
- 新增治理事实（DEF 14A 一手）：CEO 投票权 57.9%；Pathos 关联交易双向付款、可用 Pathos 优先股抵付；四名独立董事为 Pathos 投资人。
