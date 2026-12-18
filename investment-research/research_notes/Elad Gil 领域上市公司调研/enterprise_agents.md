# 「为智能体时代重做公司」主题下的上市公司：ServiceNow (NOW)、Palantir (PLTR)、Accenture (ACN)

> 调研日 2026-12-18。行情为 2026-12-17 收盘。
> 标注：**一手** = 公司新闻稿 / IR 页；**二手** = 电话会转录、媒体、数据聚合站；**记忆** = 2026-02 以前的训练知识，本次未重新抓取。置信度：HIGH ≥80% / MED 50–80% / LOW 20–50%。
> 抓取限制：网页内容经抓取工具的小模型转述，数字有转抄风险；Business Wire、Morningstar、Benzinga、Quartz 的页面返回 403，未绕过。SEC 文件未下载。未运行仓库内任何脚本。
> 利益披露：① Anthropic 和 OpenAI 既是这三家公司的模型供应商或合作方，也是直接竞争者（两家在 2026-05 都设立了自己的企业部署公司，见第 5 节）。② 本笔记由 Anthropic 的模型撰写，涉及 Anthropic 的部分请读者自行打折。③ Elad Gil 是未上市 AI 公司的投资人，文章只点名未上市公司；本笔记没有读到文章原文，主题描述来自任务说明。
> 本笔记只列事实，不给目标价，不给买卖意见，也没有做估值结论（仓库规定估值结论须先列假设表，本笔记没有做这一步）。

---

## 0. 选了哪三家，为什么没选其余的

### Takeaway
选 NOW（流程重做的软件平台）、PLTR（唯一一条增速在加速的曲线，且自己派工程师进客户做落地）、ACN（最大的「帮企业做变革管理」的上市服务商）。按文章自己的「指数还是线性」检验，只有 PLTR 的收入曲线在加速；NOW 剔除收购后大致持平；ACN 剔除收购后的增长指引只有 0.5%–3.5%。**上市公司里没有一家同时满足「贴合主题」和「数字上已经证明」**，PLTR 最接近，但它的档案（2026-11-11）已记录订单类领先指标单季急刹。`[INFERRED, MED]`

### Cited Findings（未入选者，附本次查到的数字）
- **Salesforce (CRM)：最贴合「座席被智能体替代」的反方论点，所以放在反方证据里用，不作为主题受益者。** Q3 FY27（截至 2026-10-31，12-02 发布）收入 $11.6B，+13%，其中 Informatica 贡献 $470M；cRPO $33.6B，+14%；GAAP 营业利润率 22.8%，非 GAAP 36.4%；自由现金流 $1.5B，同比 −33%；完成 $25B 加速回购，股本减少 14%。**新闻稿没有给 Agentforce 的 ARR、成交数或付费客户数**，只给用量（Agentic Work Units 当季 72 亿、累计 152 亿）。Q4 收入指引 +8%–10%。一手 — [Salesforce FY27 Q3 新闻稿](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)
  - 剔除 Informatica 后的收入增速约 +8%（(11.6−0.47) ÷ (11.6÷1.13)，输入是四舍五入值，误差约 ±1 个百分点）`[COMPUTED, MED]`
  - 上一次给 ARR 是一年前：Agentforce 加 Data 360 合计 ARR 近 $1.4B，+114%。一手 — [Salesforce FY26 Q3 新闻稿](https://www.salesforce.com/news/press-releases/2025/12/03/fy26-q3-earnings/)
  - 财报后盘后跌约 11%。二手 — [PPC Land](https://ppc.land/salesforce-shares-drop-11-after-hours-despite-record-11-6bn-quarter/)
  - 管理层预计 Q4 cRPO 固定汇率增长约 10%，含 Informatica 进入同比基数带来的约 4 个点影响。二手 — [Benzinga 电话会转录](https://www.benzinga.com/content/63817612/salesforce-q3-2027-earnings-call-transcript)（页面本次未能打开，数字来自搜索摘要）
- **Workday (WDAY)：增速在下降。** Q3 FY27 订阅收入 $2.532B，+12.8%；订阅积压总额 $27.548B，+6.1%；12 个月积压 $9.216B，+12.3%；Q4 订阅收入指引 +10%，管理层口头给 FY28 约 +11%。一手 — [Workday IR](https://investor.workday.com/news-and-events/press-releases/news-details/2026/Workday-Announces-Fiscal-2027-Third-Quarter-Financial-Results/default.aspx)。CEO 称 AI 产品当季带来近 $150M 新 ACV，是一年前的三倍多，其中过半来自自研产品和 Flex Credits（管理层口径，二手）— [Constellation Research](https://www.constellationr.com/insights/news/workday-q3-better-expected-sees-ai-agent-uptake)；「AI ARR 超 $750M」只见于一家二手来源，未核 — [Futurum](https://futurumgroup.com/?p=99237)
- **UiPath (PATH)：规模小、增速没有因智能体而变。** Q3 FY27 ARR $1.998B，+12%；净新增 ARR $60M（一年前 $59M）；净留存 108%（一年前 107%）；收入 $461M，+12%。二手，多家转述一致 — [TNW](https://thenextweb.com/news/uipath-q3-fy27-arr-2-billion-results)、[Quartr](https://quartr.com/events/uipath-inc-path-q3-2027_332pAca5)
- **Microsoft (MSFT)：本次没有调研。** 理由是先验判断：智能体收入混在 Azure 与 Microsoft 365 里，拆不出来，主题纯度最低 `[INFERRED, MED]`。没有查任何 2026 年的数字。
- **上市的 AI 并购整合公司：找到一家，AIAI Holdings（NASDAQ: AIAI），2026-05-14 上市。** 它收购经营性企业再叠加 AI；AI 技术从创始人控制的公司 M42 授权而来，每年按收入的 3% 付服务费；上市首日收 $15.09。二手，未对照 SEC 文件 — [搜索结果汇总，含 Dealroom 与 Yahoo](https://app.dealroom.co/companies/aiai_holdings)。未入选：历史不足一年、关联方收费结构、本次没有拿到任何财务数字。文章点名的那类公司（Thrive Holdings、Beacon Software 等）都未上市 — [AIMultiple](https://aimultiple.com/ai-rollups)

### Inferences
- 三家入选者对应文章里三种角色：流程平台（NOW）、带工程师上门的平台（PLTR）、纯服务（ACN）。文章说的第一类受益者（买传统企业再用 AI 重做）在上市公司里基本没有可研究的标的。`[INFERRED, MED]`
- CRM 是否入选是判断题：它的智能体叙事最响，但最新一季停止披露智能体 ARR，剔除收购后只有个位数增长。停止披露一个之前主动披露的指标，本身是信息。`[INFERRED, MED]`

### Gaps
- MSFT 的 Copilot / 智能体数字：未查。
- AIAI Holdings 的收入、利润、持有资产：未查。
- 没有系统搜索其他上市的 AI 服务商（如 Globant、EPAM、IBM 咨询、印度 IT 外包商）。

---

## 1. 卖什么、智能体怎么收费、2026 年定价有没有变

### Takeaway
NOW 是座席加用量的混合制，管理层说客户暂时没有要求按结果付费；ACN 超过 65% 的新签是固定总价（含按结果付费），并且明说指引里已计入「给了客户、自己收不回来」的 AI 提效；PLTR 的定价方式本次没有新信息。

### Cited Findings
**NOW**
- 管理层称客户对现行混合模式（座席加用量）满意，尚未看到对按结果定价的需求；称混合模式可支撑单用户收入最多提高到 5 倍；CEO McDermott 称模式正更多转向用量。**管理层说法，二手** — [statementdog 电话会摘要（付费墙，仅见摘要）](https://statementdog.com/analysis/NOW/earnings_calls/320712)
- McDermott 说公司在「activating a hybrid business model」。二手 — [Constellation Research](https://www.constellationr.com/insights/news/servicenow-q3-mixed-strong-control-tower-demand)
- 产品口径在 2026 年变了：Q2 新闻稿不再单列 Now Assist，改称「ServiceNow AI」，把 Now Assist、收购来的 Moveworks、AI Experience 合在一起（Otto）；Q3 把 AI Control Tower 改名为 Super Intelligence Control Tower。一手 — [NOW Q2 2026 新闻稿](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Second-Quarter-2026-Financial-Results/default.aspx)、[NOW Q3 2026 新闻稿](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx)
- 仓库档案（写于 2026-06-24）已记录：AI 捆进座席加价 60%、用量封顶超额另计、非座席 ACV 占新增一半以上。本次没有找到这三项的更新值。

**ACN**
- CFO Angie Park：「Fixed price, which includes outcome-based work, continues to be over 65% of bookings.」Q1 合同盈利水平「relatively stable」，市场竞争「very highly competitive」。二手（电话会转录）— [AOL 转载的 Q1 FY27 电话会](https://www.aol.com/articles/accenture-acn-q1-2027-earnings-185808000.html)
- CEO Julie Sweet：FY27 指引已包含「the AI productivity that we'll be providing our clients where we don't get it back」。同上来源。
- Sweet：开发工作中 AI 智能体「50% to 60% productivity improvements」（早期结果，管理层说法）。同上来源。

**PLTR**
- 仓库档案（2026-11-11）已覆盖商业模式；本次没有查到 2026-11-11 之后的定价变化。

### Inferences
- ACN 的话等于承认 AI 对服务单价是通缩的：同样的活，收的钱变少，靠接更多的活补。固定总价占比高意味着提效的好处在合同期内归 ACN，续签时归客户。Sweet 说每年约有 25%–33% 的合同到期重签。`[INFERRED, MED]`
- NOW 把收购来的 Moveworks 并进「AI ACV」口径，所以 AI ACV 的增长里有买来的部分，比例不知道。`[INFERRED, HIGH 口径变化本身；占比未知]`

### Gaps
- NOW 的 Pro Plus 加价幅度、assist 包价格、座席与用量的收入占比：未找到 2026 下半年数字。
- ACN 按结果付费（区别于普通固定总价）的占比：未披露。
- PLTR 是否有按智能体或按用量的新计价：未找到。

---

## 2. 最近两三个季度的财务数字

### Takeaway
NOW：收入增速二十出头，但 GAAP 营业利润率从 17% 掉到 9.5%，资产负债表从净现金变成净负债（买了 Armis）。ACN：本币增长 3%–7%，利润率和现金流稳，回购在做。PLTR：没有新财报，最新是 Q3'26，见仓库档案。

### Cited Findings
**NOW（一手，除非另注）** — [Q3 2026 新闻稿](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx)、[Q2 2026 新闻稿](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Second-Quarter-2026-Financial-Results/default.aspx)

| 项目 | Q2'26 | Q3'26 | Q3'25 |
|---|---:|---:|---:|
| 订阅收入 | $3,877M，+24.5%（固定汇率 +23%） | $3,988M，+21%（+20.5%） | $3,299M |
| 总收入 | 未取得 | $4,106M，+20.5% | $3,407M |
| cRPO | $13.20B，+21%（+21.5%） | $13.65B，+20.5%（+21%） | — |
| RPO | 未取得 | $29.7B，+22%（+22.5%） | — |
| GAAP 营业利润率 | 未取得 | **9.5%**（$385M） | 17%（$572M） |
| 非 GAAP 营业利润率 | 未取得 | 32.5%（$1,338M） | 33.5% |
| 订阅毛利率（GAAP / 非 GAAP） | 未取得 | 73.5% / 80% | 80% / 83% |
| 自由现金流 | 未取得 | $822M（20%） | $592M（17.5%） |
| 股权激励费用 | 未取得 | $633M | $492M |
| 摊薄加权股数 | 未取得 | 10.43 亿 | 10.48 亿 |
| 回购 | — | **$0** | $584M |

- 股权激励占收入：Q3'26 15.4%（633÷4,106），Q3'25 14.4%（492÷3,407）`[COMPUTED, HIGH]`
- 前九个月：自由现金流 $3,121M（26.5%）；回购 $2,225M；收购支出（扣除取得现金）**$9,167M**（去年同期 $215M）。
- 资产负债表 2026-09-30 对 2025-12-31：现金及等价物 $2,393M（原 $3,726M）；短期债务 $2,086M（原 0）；长期债务 $5,438M（原 $1,491M）；商誉 $10,012M（原 $3,578M）。
- 指引：Q4 订阅收入 $4,245–4,255M，+22.5%–23%（固定汇率 +21.5%）；Q4 cRPO **+18.5%**；全年订阅收入 $15,780–15,790M；全年 GAAP 营业利润率 10%，非 GAAP 31.5%；全年自由现金流率 36%（上调 1 个点）。
- 续约率 98%；公司总人数略降，带指标的销售与 AI 研发人数两位数增长，运营与支持人数明显下降；管理层称内部用 AI 已省出超过 $1B。**管理层说法，二手** — [statementdog 摘要](https://statementdog.com/analysis/NOW/earnings_calls/320712)
- 管理层对 Q4 cRPO 减速的解释：大项目提前确认、交付模式改变（部分服务记为专业服务）、本地部署占比上升；称交付服务的会计处理使订阅收入 Q3 少约 25 个基点、Q4 少约 50 个基点。二手 — 同上
- Q3 非 GAAP 每股收益 $1.00，市场预期 $1.02。二手 — [Constellation Research](https://www.constellationr.com/insights/news/servicenow-q3-mixed-strong-control-tower-demand)
- 净留存率：公司不披露，未找到。

**ACN（财年截至 8 月；Q1 FY27 截至 2026-11-30，2026-12-17 发布）**

| 项目 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 |
|---|---:|---:|---:|---:|
| 收入 | $18.0B | $18.7B | $18.7B | $19.44B |
| 增速（美元 / 本币） | — / +4% | +6% / +3% | +6% / +7% | +4% / +5% |
| 新签 | $22.1B（本币 +1%） | $19.3B（本币 −3%） | $22.2B（美元 +4%） | $21.5B（+2% / +4%） |
| GAAP 营业利润率 | 13.8% | 见下 | 15.3% | 17.2% |
| 自由现金流 | 未取得 | 约 $3.6B | $2.85B | $783M |

- Q1 FY27 细项（二手，电话会转录）：咨询收入 $9.8B（本币 +5%），托管服务 $9.6B（+4%）；新签中咨询 $10.8B、托管 $10.7B，签约收入比都是 1.1；单笔过 $1 亿的客户新签 32 个；毛利率 33.1% 持平；每股收益 $4.06，较调整后去年同期 +3%；回购 880 万股共 $1.8B，均价 $206；每股股息 $1.71；现金 $7.4B（8 月底 $12.8B）；应收账款周转天数 54 天（上季 50、去年 51）。— [AOL 转载的 Q1 FY27 电话会](https://www.aol.com/articles/accenture-acn-q1-2027-earnings-185808000.html)；收入与新签的头条数字另见 [Business Wire 新闻稿（搜索摘要，页面 403）](https://www.businesswire.com/news/home/20261217903480/en/Accenture-Reports-First-Quarter-Fiscal-2027-Results)
- Q2 FY26：一手 — [SEC 8-K 附件（搜索摘要）](https://www.sec.gov/Archives/edgar/data/1467373/000146737326000013/q2fy26earnings8-kexhibit.htm)
- Q3 FY26：新签中咨询 +13% 到 $10.3B，托管服务 −15% 到 $9.1B；全年本币增长指引下调到 3%–4%。一手 — [Accenture 新闻稿](https://newsroom.accenture.com/news/2026/accenture-reports-third-quarter-fiscal-2026-results)、二手 — [S&P Global](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/06/accenture-postq-weaker-bookings-and-cautious-outlook-remain-in-focus)。**Q3 营业利润率的搜索摘要自相矛盾（一处写 GAAP 17.0%、调整后 15.9%，一处写 GAAP 下降 30 个基点），未核原文，不采用。**
- FY26 全年：收入 $74.18B（美元 +6%，本币 +5%）；新签 $84.54B；Q4 单笔过 $1 亿的新签 37 个。二手 — [Pulse 2.0](https://pulse2.com/accenture-reports-q4-revenue-of-18-7-billion-and-fy2026-revenue-of-74-2-billion/?noamp=mobile)、[Constellation Research](https://www.constellationr.com/insights/news/accentures-q4-results-indicate-enterprise-ai-broadening)。四个季度新签相加 20.94+22.1+19.3+22.2 = 84.54，与全年数一致 `[COMPUTED, HIGH]`
- FY27 指引（Q1 后）：本币收入 +3%–6%，**其中收购贡献约 2.5 个点**；汇率影响约 −2%；营业利润率 15.9%–16.1%；每股收益 $14.11–14.53（仅因汇率下调，剔除汇率仍是 $14.39–14.81）；自由现金流 $11.0–11.8B；回购 $5.5B。Q2 FY27 收入 $17.85–18.5B，本币 +2%–6%，CFO 说 Q2 利润率可能同比收缩。二手 — [AOL 转录](https://www.aol.com/articles/accenture-acn-q1-2027-earnings-185808000.html)
- 股权激励占收入：未找到。

**PLTR**
- 2026-11-11 之后没有新财报。Q3'26（收入 $2.313B，+96%；调整后营业利润率 62%；股权激励占收入 13.8%；股数同比 +1.1%；FY26 收入指引 $8.530–8.534B）已在仓库档案 `tickers/PLTR.md`，此处不重复。

### Inferences
- NOW 的 GAAP 营业利润率一年掉 7.5 个点，而非 GAAP 只掉 1 个点，差额来自收购无形资产摊销、收购相关费用和更高的股权激励。非 GAAP 口径把这三项都剔掉了。`[INFERRED, MED；新闻稿列了剔除项，各项金额未取得]`
- NOW 的非 GAAP 订阅毛利率一年从 83% 降到 80%。可能的原因有 AI 推理成本、公有云托管、收购业务的毛利结构，本次分不开。PLTR 档案里记了同方向的现象（云托管成本进入营业成本）。`[INFERRED, LOW]`
- NOW 第三季没有回购，同时新增约 $6B 债务：现金用去买 Armis 了。仓库档案里「净现金」一条已经过期（见第 8 节）。`[INFERRED, HIGH]`
- ACN FY27 剔除收购后的本币增长指引是 **0.5%–3.5%**（3%–6% 减 2.5）。`[COMPUTED, HIGH 算术；输入为二手转录]`

### Gaps
- NOW Q2'26 的利润率、现金流、股权激励：未取得。Q3 电话会完整英文转录：未取得（Fortune 页面无内容，statementdog 付费墙）。
- ACN 的股权激励、期末股数序列、FY26 10-K 员工数：未取得。
- 一处冲突：Fortune 的公司页写 NOW 2026-09-30 市值 $138.5B，而 12-17 市值是 $82.1B。前者口径和日期存疑，未采用。— [Fortune](https://fortune.com/company/servicenow/earnings/q3-2026/)

---

## 3. 过去 6–8 个季度的增速：加速、持平还是减速

### Takeaway
PLTR 加速（但订单类指标已在 Q3 刹车）；NOW 报表数字看着是 21%–24% 的平台，剔除收购后是持平到略降，前瞻指标 cRPO 连续走低；ACN 在 3%–7% 之间波动，没有趋势。文章说的「指数曲线」在这三家里只出现在 PLTR 的收入线上。

### Cited Findings
**NOW 订阅收入同比**

| 季度 | 报表增速 | 固定汇率 | 来源 |
|---|---:|---:|---|
| Q1'25 | +19% | +20% | 记忆，MED |
| Q2'25 | +22.5% | +21.5% | 记忆，MED |
| Q3'25 | +21.5% | +20.5% | 记忆，MED；基数 $3,299M 为一手 |
| Q4'25 | +21% | +19.5% | 记忆，MED |
| Q1'26 | 约 +22% | 未取得 | `[COMPUTED]`：前九个月 $11,536M − Q2 − Q3 = $3,671M；去年同期 $3,005M 为记忆 |
| Q2'26 | +24.5% | +23% | 一手 |
| Q3'26 | +21% | +20.5% | 一手 |
| Q4'26 指引 | +22.5%–23% | +21.5% | 一手 |

- cRPO 同比：Q1'26 +22.5%（仓库档案）→ Q2 +21%（固定汇率 +21.5%）→ Q3 +20.5%（+21%）→ Q4 指引 +18.5%。一手 — NOW Q2、Q3 新闻稿（链接同上）
- 2026 年的数字里有收购：Veza 于 2026-03 完成；Armis 于 2026-04-19 完成，约 $7.75B 现金。一手 — [NOW 完成 Armis 收购公告](https://investor.servicenow.com/news/news-details/2026/ServiceNow-completes-Armis-acquisition-closing-the-gap-between-asset-visibility-and-cyber-risk/default.aspx)
- Armis 对全年订阅收入增速的影响约 125 个基点、对 Q4 cRPO 增速约 175 个基点、对自由现金流率约 200 个基点。二手 — [Quartr](https://quartr.com/events/servicenow-inc-now-q3-2026_3gnKPsN5)。**搜索摘要把方向写成「reduce」，对收入增速而言更可能是「贡献」，方向未核实。**

**ACN 收入本币同比**

| 季度 | 本币增速 | 来源 |
|---|---:|---|
| Q1–Q4 FY25 | +8% / +8.5% / +7% / +7% | 记忆，MED |
| Q1 FY26 | +5% | 二手 — [Yahoo](https://finance.yahoo.com/news/accenture-q1-fy26-revenue-increases-110227442.html) |
| Q2 FY26 | +4% | 一手（8-K 摘要） |
| Q3 FY26 | +3% | 一手（新闻稿摘要） |
| Q4 FY26 | +7% | 二手 |
| Q1 FY27 | +5% | 一手（新闻稿摘要） |
| Q2 FY27 指引 | +2%–6% | 二手（转录） |

**PLTR 收入同比**（仓库档案，一手 EX-99.1）：Q2'25 约 48% → 63% → 70% → 85% → 93% → Q3'26 96%；Q4 指引 +88%。同一份档案记录 Q3'26 的总合同额同比 +6%、剩余履约义务环比 0%、美国商业剩余合同额环比 +4%。

### Inferences
- NOW：如果 Armis 贡献约 1.25 个点，再扣掉 Moveworks 和 Veza（贡献未知），2026 年固定汇率的内生增速低于 19.75%，对比 2025 年的约 20%–21%。结论是持平到略降，不是加速。`[INFERRED, MED；依赖 Armis 数字的方向假设]`
- NOW 的 Q4 cRPO 指引 +18.5% 已含 Armis。若 Armis 贡献 175 个基点，内生约 +16.75%。仓库档案写的红线是「cRPO 低于 18%」。按报表口径没破，按内生口径可能已破，取决于那 175 个基点的方向。`[COMPUTED, LOW-MED]`
- ACN：FY25 的 7%–8% 降到 FY26 的 3%–7%，FY27 指引中点 4.5% 里有 2.5 个点是买来的。这是线性偏下，不是指数。`[INFERRED, HIGH]`
- 三家里没有一家的**前瞻**指标（cRPO、新签、合同额）在加速。`[INFERRED, MED]`

### Gaps
- NOW 2025 年各季增速与 ACN FY25 各季增速来自记忆，未重新核对。
- Moveworks、Veza 各自贡献的收入：未披露或未找到。

---

## 4. 智能体收入的硬证据：报表数字与管理层说法分开

### Takeaway
三家都没有在财务报表里单列智能体收入。NOW 给的是 ACV 目标和倍数；ACN 在 2025-12 主动停止披露 AI 新签和 AI 收入；PLTR 从不拆 AIP。能核对的只有总量数字。

### Cited Findings
**NOW**
- 新闻稿里的数字（一手，但属公司自定义指标，未经审计）：2026 年底 AI ACV 目标 **$1.7B**（年初 $1B，5 月上调到 $1.5B，10 月再上调）；智能体 AI 在生产环境中的用量年初至今同比超过 13 倍；ACV 超 $500 万的客户 680 家，约 +23%；当季净新增 ACV 超 $500 万的交易 19 笔，+135% 以上。— [Q3 2026 新闻稿](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx)
- Q2 新闻稿：ServiceNow AI 的 ACV 在 Q2 越过 $1B。一手 — [Q2 2026 新闻稿](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Second-Quarter-2026-Financial-Results/default.aspx)
- 管理层在电话会上说的（二手）：AI 净新增 ACV 同比 +65%；Control Tower 净新增 ACV 同比 6 倍以上；超 $100 万的 AI 交易同比 4.5 倍；EmployeeWorks 三个季度内到 $100M ACV；ACV 超 $2,000 万的客户 31 家；预计 AI 的势头从 2027 年起更明显地体现在总收入上。— [statementdog 摘要](https://statementdog.com/analysis/NOW/earnings_calls/320712)、[Quartr](https://quartr.com/events/servicenow-inc-now-q3-2026_3gnKPsN5)
- AI ACV 轨迹：2025 年底 $600M → Q1'26 $750M（仓库档案）→ Q2'26 超 $1B → 年底目标 $1.7B。

**ACN**
- Q1 FY26（2025-12）：高级 AI 新签 $2.2B，高级 AI 收入约 $1.1B；公司同时宣布「This will be the last quarter in which we share these specific metrics」。二手 — [AOL 转载的 Q1 FY26 电话会](https://www.aol.com/finance/accenture-acn-q1-2026-earnings-143236398.html)
- Q1 FY27：没有披露 AI 新签或 AI 收入。Sweet 把单笔过 $1 亿的新签数（32 个）称作「our proxy for reinventions」；称过 $5,000 万的交易「primarily AI and data」；AI 与数据专业人员超过 13 万人。管理层说法，二手 — [AOL 转录](https://www.aol.com/articles/accenture-acn-q1-2027-earnings-185808000.html)
- AI 与数据专业人员在 2025-09 约 7.7 万人。二手 — [Yahoo](https://finance.yahoo.com/news/accenture-cutting-staff-cant-retrain-063900475.html)

**PLTR**
- 没有单列 AIP 或智能体收入。能用的代理指标是美国商业收入（Q3'26 $984M，+148%，一手），见仓库档案。

### Inferences
- NOW 的 $1.7B AI ACV 目标约为全年订阅收入指引 $15.785B 的 10.8%。`[COMPUTED, HIGH]` ACV 不是收入，且口径含收购来的 Moveworks。
- NOW 自己说 AI 从 2027 年起才更明显地体现在总收入上，等于承认 2026 年的 21% 增长主要还不是 AI 带来的。`[INFERRED, MED]`
- ACN 的 13 万 AI 人员是重新分类加培训加招聘的结果，不是收入证据。一年内从 7.7 万到 13 万（+69%），而公司总收入只增长约 5%。`[INFERRED, MED]`
- 两家公司（CRM、ACN）在 2026 年都停掉了之前主动披露的 AI 指标。`[KNOWN，见上；解读 INFERRED, MED]`

### Gaps
- 付费智能体客户数：NOW、ACN、PLTR 都未找到。
- NOW 的 assist 或 token 消耗绝对量：未找到，只有「13 倍」这个比率。
- 第三方的智能体使用份额数据：未找到。

---

## 5. 反方论点的证据：座席减少、AI 实验室直销、客户自建

### Takeaway
反方论点在 2026 年的数字里有三处落地：NOW 自己的非销售岗位在减、CRM 剔除收购后只有个位数增长并停报智能体 ARR、ACN 有一块约 $10 亿的业务被 AI 直接冲击。支持方的证据是 NOW 续约率 98% 和大客户数增长。AI 实验室直接做企业部署已经是事实，不再是假设。

### Cited Findings
**支持反方**
- Anthropic 与 OpenAI 在 2026-05 各自设立部署公司；Barron's 报道到 11 月底两家合计约 800 名驻场工程师。Anthropic 的是与 Blackstone、Hellman & Friedman、Goldman Sachs 合办；OpenAI Deployment Company 收购了应用 AI 咨询公司 Tomoro（约 150 人）。二手转三手 — [FourWeekMBA 转述 Barron's](https://fourweekmba.com/ai-openai-and-anthropic-have-800-embedded-engineers-barrons/)、[TechCrunch 2026-07-30](https://techcrunch.com/2026/07/30/forward-deployed-engineers-are-the-ai-industrys-latest-talent-obsession/)
- Chamath Palihapitiya 称咨询公司直接部署这些实验室的模型是「letting the fox into the henhouse」，点名 PwC 和 Accenture。观点，二手 — 同上搜索结果
- Salesforce 在 Q3 FY27 新闻稿里公布了「headless」平台接入定价，并点名 Claude、Copilot、ChatGPT 这些外部智能体可以接入。一手 — [Salesforce FY27 Q3 新闻稿](https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/)
- NOW 自身：总人数略降，运营与支持人数明显下降（管理层说法，二手）— [statementdog 摘要](https://statementdog.com/analysis/NOW/earnings_calls/320712)
- ACN：Sweet 说 Trust and Safety 业务（收入略高于 $1B）「being kind of disproportionately impacted by AI」。二手 — [AOL 转录](https://www.aol.com/articles/accenture-acn-q1-2027-earnings-185808000.html)
- Susquehanna 对 ACN 持谨慎看法，理由是 AI 可能冲击系统集成与应用开发，这两项占 ACN 收入近一半。观点，二手 — [Webull](https://www.webull.com/news/15672916112983040)
- 一家做 IT 服务台的未上市公司 Serval 以 $30 亿估值融资 $1.5 亿，对标 ServiceNow（只见标题）。二手 — [Fortune](https://fortune.com/company/servicenow/earnings/q3-2026/)

**反驳反方**
- NOW 续约率 98%（仓库档案里 Q1 是 97%）；ACV 超 $500 万客户 +23%。出处见第 2、4 节。
- NOW 与两家实验室都有合作：扩大与 OpenAI 的合作（ChatGPT 插件、Codex 集成等）；Anthropic 是 Control Tower Alliance 创始成员，同列的还有 AWS、Cisco、Nvidia、Okta。二手 — [Constellation Research](https://www.constellationr.com/insights/news/servicenow-q3-mixed-strong-control-tower-demand)
- ACN 与 Anthropic、OpenAI 都有合作关系，把驻场工程师叫作「reinvention deployed engineers」。二手 — 搜索结果，见 [Constellation Research 关于驻场工程师的文章](https://www.constellationr.com/insights/news/forward-deployed-engineers-promise-peril-ai-deployments)
- ACN：Sweet 说 AI 是 IT 预算之外的「net new category」；网络安全业务 FY26 收入约 $12B，增速「very strong double digits」。管理层说法，二手 — [Constellation Research](https://www.constellationr.com/insights/news/accentures-q4-results-indicate-enterprise-ai-broadening)、[AOL 转录](https://www.aol.com/articles/accenture-acn-q1-2027-earnings-185808000.html)
- McDermott 称企业 CEO 发现自己拼凑的 AI（「vibe slop」）带来更大风险，以此解释为什么需要治理层。管理层说法，二手 — Constellation Research（同上）

### Inferences
- NOW 的处境是双向的：它减的正是它的客户也会减的那类岗位，而这类岗位是座席的来源。98% 的续约率说明到 2026-09 为止客户没有走，但续约率不反映续约时座席数是增是减。`[INFERRED, MED]`
- 「合作」和「竞争」是同一组公司：Anthropic 进了 NOW 的联盟，同时自己开了部署公司。实验室拥有模型和越来越多的落地工程师，软件商拥有流程数据和权限体系。谁拿走利润，2026 年的数字还分不出来。`[INFERRED, MED]`
- 文章预测的「大汇合」（代码、安全、知识工作的厂商相撞）在这三家身上能看到动作：NOW 花约 $7.75B 买进安全（Armis），ACN 花约 $3B 买进工控安全，两家都在往安全走。`[INFERRED, MED]`

### Gaps
- NOW 的活跃座席增速（仓库档案定的首要引信，6 月为 +25%）：**Q2、Q3 都未找到**。这是本笔记最重要的缺口。
- 客户自建替代 NOW 或 ACN 的案例与流失数字：未找到。
- ACN 与 Anthropic、OpenAI 合作的具体条款：未找到；Q1 FY27 电话会没有点名任何一家实验室。

---

## 6. 服务公司：AI 让单个项目收入和人数升还是降（ACN）

### Takeaway
ACN 的人数在增，人均收入小幅上升，没有出现「收入增长而人数下降」的智能体式杠杆。新签在 $19B–$22B 之间横着走。

### Cited Findings
- 员工数：2025-08 底 77.9 万（此前一季 79.1 万；当季裁 11,419 人，遣散费用约 $6.15 亿，属 $8.65 亿重组计划）。二手 — [People Matters](https://www.peoplematters.in/amp/news/strategic-hr/accenture-lays-off-11419-in-three-months-spends-dollar615m-on-severance-reports-46722)、[Yahoo](https://finance.yahoo.com/news/accenture-cutting-staff-cant-retrain-063900475.html)
- 员工数：2026-11 超过 81.5 万。二手 — [AOL 转录](https://www.aol.com/articles/accenture-acn-q1-2027-earnings-185808000.html)；数据站列 81.4 万、人均收入 $91,987 — [stockanalysis](https://stockanalysis.com/stocks/acn/statistics/)
- 人均收入按滚动四个季度约 +3%（管理层说法，二手）。— AOL 转录
- 招聘：公司预计 FY27 在每个市场都招人，速度慢于 FY26，继续招应届生，「focused on changing what our entry-level workers do」。二手 — [Constellation Research](https://www.constellationr.com/insights/news/accentures-q4-results-indicate-enterprise-ai-broadening)
- 新签序列见第 2 节；托管服务新签在 Q3 FY26 同比 −15%，S&P Global 归因于几笔大合同推迟。

### Inferences
- 15 个月里人数从 77.9 万到 81.5 万，约 +4.6%，其中一部分是收购带进来的（Q1 FY27 单季收购支出 $4.6B）。`[COMPUTED, MED]`
- 文章描述的是「可以随时开关的虚拟智能体部门」。ACN 的数字显示它仍在用更多的人做更多的活，AI 提效的一部分让给了客户（第 1 节）。它是这个主题的卖铲人，也是被这个主题压价的一方。`[INFERRED, MED]`

### Gaps
- 单个项目的平均收入、利用率、离职率：Q1 FY27 电话会没有讲，未找到。
- AI 新签：2025-12 之后不再披露。

---

## 7. 内生增长还是买来的：2024 年以来的收购

### Takeaway
PLTR 是三家里唯一纯内生的。NOW 在 2026 年前九个月花了约 $9.2B 现金做收购，是此前年份的几十倍。ACN 把收购当常规手段，FY27 计划约 $8B，贡献指引增长的一半左右。

### Cited Findings
- **NOW**：Armis，约 $7.75B 现金，手头现金加举债，2026-04-19 完成；Veza，2026-03 完成，价格未找到。一手 — [NOW 公告](https://investor.servicenow.com/news/news-details/2026/ServiceNow-completes-Armis-acquisition-closing-the-gap-between-asset-visibility-and-cyber-risk/default.aspx)。前九个月收购现金支出 $9,167M，商誉从 $3.6B 增到 $10.0B。一手 — Q3 新闻稿
- NOW 的 Moveworks：约 $2.85B（现金加股票），2025-03 宣布，2025-12 完成。记忆，MED，本次搜索未能确认。
- **ACN**：Q1 FY27 收购支出 $4.6B，其中约 $3B 是 9 月完成的网络与工控安全交易（三笔工控安全收购并入 Dragos 名下），其余分散在另外 7 笔（Avicado、Alfahealth、McCoy、Robiquity、Sagacity、Industries eXcellence Group、Mjølner Informatics）；另取得大众旗下 IAV 的 70% 股权；季后又买了 Indigo Canada Technologies 和 Global Security Experts。FY27 计划收购约 $8B，贡献增长约 2.5 个点。二手 — [AOL 转录](https://www.aol.com/articles/accenture-acn-q1-2027-earnings-185808000.html)
- **PLTR**：Q3'26 的 10-Q 没有收购披露（仓库档案，一手）。
- **CRM**（对照）：Informatica 当季贡献收入 $470M，全年贡献增长略高于 3 个点。一手 — Salesforce 新闻稿

### Inferences
- 按仓库里的「有机增长筛子」：PLTR 通过；ACN 明显是内生加并购混合，且并购占指引增长的 40%–80%（2.5 ÷ 6 到 2.5 ÷ 3）；NOW 在 2026 年从接近纯内生变成了混合。`[COMPUTED 比例；INFERRED, MED 定性]`
- NOW 用举债和停回购去买安全业务，与文章说的「厂商汇合、很多会倒下」方向一致：它在用资产负债表换位置。买得值不值，本次没有证据。`[INFERRED, LOW-MED]`

### Gaps
- Veza 的价格；Armis 当前的 ARR 与增速；ACN FY24–FY26 各年的收购支出和内生增速：未找到。

---

## 8. 估值事实（2026-12-17 收盘，二手数据站）

### Takeaway
三家的倍数差一个数量级：PLTR 的企业价值是过去十二个月收入的 63 倍，NOW 是 5.4 倍，ACN 是 1.8 倍。NOW 和 ACN 过去一年分别跌 49% 和 21%。

### Cited Findings

| | NOW | ACN | PLTR |
|---|---:|---:|---:|
| 股价 | $79.14 | $213.98 | $194.80 |
| 市值 | $82.14B | $126.41B | $469.37B |
| 企业价值 | $83.59B | $133.52B | $459.03B |
| 企业价值 ÷ 收入（过去十二个月） | 5.42 | 1.78 | 62.98 |
| 市值 ÷ 自由现金流 | 17.29 | 11.60 | 115.78 |
| 预期市盈率 | 17.50 | 14.56 | 84.50 |
| 过去十二个月市盈率 | 56.93 | 15.21 | 137.23 |
| 股数 | 10.4 亿 | 5.907 亿 | 24.1 亿 |
| 52 周涨跌 | −49.34% | −21.34% | +3.76% |
| 现金 / 债务 | $6.96B / $8.42B | $7.39B / $14.51B | 见档案 |

来源（二手，2026-12-17）：[NOW](https://stockanalysis.com/stocks/now/statistics/)、[ACN](https://stockanalysis.com/stocks/acn/statistics/)、[PLTR](https://stockanalysis.com/stocks/pltr/statistics/)。预期市盈率依赖数据站采用的分析师一致预期，口径未核。

- PLTR 在 2026-11-20 盘中低点 $143.49，历史高点 $212.94；12-01 Bernstein 与 Stifel 首次覆盖。二手 — [Trefis 2026-12-09](https://www.trefis.com/stock/pltr/articles/632413/what-s-going-to-happen-with-palantir-stock-soon/2026-12-09)、[Trefis 2026-12-02](https://www.trefis.com/stock/pltr/articles/630662/why-did-palantir-stock-jump/2026-12-02)

**相对仓库档案的变化**
- `tickers/NOW.md` 写于 **2026-06-24**（Q1'26 财报后）。此后的新事实：股价 $95.9 → $79.14（−17.5%）`[COMPUTED]`；市值 $99B → $82.1B；预期市盈率 19.1 → 17.5；**「净现金」不再成立**（数据站口径现金加投资 $6.96B 对债务 $8.42B）；AI ACV 目标 $1.5B → $1.7B，且口径并入 Moveworks；续约率 97% → 98%；cRPO 增速 +22.5% → +20.5%，Q4 指引 +18.5%；GAAP 营业利润率 13.3% → 9.5%（Q3 单季）；Armis 与 Veza 完成；Q3 回购为零。档案里的 Q2 验证窗口（2026-07-22）和 Q3 财报都没有回写。档案定的首要引信「活跃座席增速」本次没有找到更新值。
- `tickers/PLTR.md` 最后更新于 **2026-11-11**（Q3'26 财报对账）。此后的新事实只有价格和日程：$168.82 → $194.80（+15.4%）`[COMPUTED]`；市值 $406.7B → $469.4B；期间低点 $143.49（11-20）；两家卖方首次覆盖；Q4 财报日数据站列 2027-02-01。没有新的经营数据，档案里的证伪条件表全部待 Q4 开奖。

### Inferences
- NOW 按全年指引推算：总收入约 $16.2B（前九个月 $11,863M 加 Q4 订阅指引 $4,250M 加专业服务约 $120M），自由现金流率 36% 即约 $5.8B，市值约为其 14 倍；股权激励按 Q3 年化约 $2.5B，扣除后约 $3.3B，市值约为其 25 倍。`[COMPUTED, MED；Q4 专业服务与全年股权激励是估算]` 这两个数只是换算，不是估值结论。
- 市场给 ACN 的倍数（预期市盈率约 14.6）低于它过去多年的水平，和「AI 压低服务单价」的担心一致；给 PLTR 的倍数要求它的加速持续多年。两种定价不能同时用「主题受益」来解释。`[INFERRED, MED；ACN 历史倍数为记忆]`

### Gaps
- 没有做假设表、多口径区间和敏感度，因此没有任何「便宜或贵」的结论。
- 一致预期的来源和日期：数据站未注明。

---

## 9. 下次财报日期

### Takeaway
PLTR 和 NOW 都在 2027 年 1 月底到 2 月初；ACN 的日期未公布。

### Cited Findings
- NOW：2027-01-27 盘后（Q4'26）。二手，公司未确认 — [stockanalysis](https://stockanalysis.com/stocks/now/statistics/)
- PLTR：2027-02-01 盘后（Q4'26）。二手，公司未确认，另一来源只说「2 月」— [stockanalysis](https://stockanalysis.com/stocks/pltr/statistics/)
- ACN：Q2 FY27 财报日未找到。去年同期（Q2 FY26）是 2026-03-19 — [Accenture 新闻稿](https://newsroom.accenture.com/news/2026/accenture-reports-second-quarter-fiscal-2026-results)
- ACN 另一个时间点：Sweet 说网络安全预算的走向要等 1 月客户定完预算后才知道。二手 — AOL 转录

### Inferences
- ACN 下一次大概在 2027 年 3 月中下旬。`[INFERRED, MED]`
- 到时该核的数：NOW 的座席增速与内生 cRPO、AI ACV 是否到 $1.7B；PLTR 档案里的证伪条件表；ACN 的内生增速、新签、合同盈利水平是否仍「稳定」。`[INFERRED]`

### Gaps
- 三家的日期都没有公司公告佐证。

---

`[RULES I BROKE]`：① 工具调用约 32 次，超过研究指引的 15 次上限，原因是多个一手页面返回 403，需要换源。② 2025 年的 NOW 与 ACN 季度增速、Moveworks 价格、Armis 收购时的 ARR 使用了训练记忆，已逐条标「记忆」。③ 没有派 `value-investor` 出判决，也没有走估值假设表——本任务只要事实档案，未出任何估值或买卖结论。
