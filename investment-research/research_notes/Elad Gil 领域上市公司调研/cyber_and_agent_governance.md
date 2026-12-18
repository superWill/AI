# Elad Gil「网络安全」与「智能体治理」主题：上市公司事实档案（CRWD / PANW / SAIL）

> 调研日：2026-12-18。全部 2026-02 之后的数字来自当日网络检索，逐条带链接。
> 来源标记：**[一手]** = 公司新闻稿 / 10-Q 原文（多数经 finviz、Pulse 2.0 等转载页读到，原 IR 页 ir.crowdstrike.com 返回 403，未能直接打开）；**[二手]** = 媒体 / 聚合站；**[计算]** = 本笔记用已引数字算出；**[推断]** = 推理，不是事实。
> 本笔记不含目标价，不含买卖意见。未做估值假设表，所以只列估值事实，不下「贵 / 便宜」结论。
> 没查到的写「未找到」。

## 一、选哪三家，为什么淘汰其余

### Takeaway
选 CrowdStrike（CRWD）、Palo Alto Networks（PANW）、SailPoint（SAIL）。前两家是「攻击变多 → 防御收入变多」的最大上市载体，且都披露了智能体安全产品的 ARR 数字；SAIL 是唯一一家把「AI 驱动 ARR」单独报数的身份治理公司，最贴近文章 (b) 的「企业内部智能体护栏」。Okta 增速 12%，按文章自己的「指数还是线性」检验属于线性；Zscaler 已签约被 CRWD 收购，不再是独立标的。

### Cited Findings
- CRWD 2026-11-23 宣布全股票收购 Zscaler，对价约 439 亿美元，每股 Zscaler 换 1.135 股 CRWD，预计 CRWD 2028 财年下半年完成 [一手，经转载] — [Pulse 2.0](https://pulse2.com/crowdstrike-reports-record-arr-and-cash-flow-as-falcon-platform-adoption-accelerates/)；[guptadeepak.com 摘 8-K](https://guptadeepak.com/earnings/crowdstrike-q3-fy2027/)
- Zscaler 2027 财年 Q1（截至 2026-10-31）：收入 9.493 亿美元，同比 +20%；ARR 38.8 亿美元，+21%；因被收购取消电话会、撤回指引 [一手，经转载] — [finviz 转载新闻稿](https://finviz.com/news/425987/zscaler-announces-first-quarter-fiscal-year-2027-financial-results)
- Okta 2027 财年 Q3（截至 2026-10-31）：收入 8.34 亿美元，+12%；cRPO 26.71 亿美元，+15%；Q4 指引 cRPO +12%~13%、收入 +10%~11%；全年收入指引 +11% [一手，经转载] — [finviz 转载新闻稿](https://finviz.com/news/428822/okta-announces-third-quarter-fiscal-year-2027-financial-results)
- Okta 新闻稿没有给任何智能体产品的收入数字；管理层称 AI 客户数季内翻倍以上，同时称智能体产品对整体业绩贡献仍小 [二手] — [Zacks](https://www.zacks.com/stock/news/3038736/okta-q3-earnings-beat-estimates-strong-enterprise-demand-lifts-sales)
- Okta 的优点是事实：GAAP 营业利润率 12%，自由现金流率 27%，股权激励 1.11 亿美元（占收入 13.3% [计算]），九个月回购 4.32 亿美元，可转债已清零 [一手，经转载] — [finviz 转载新闻稿](https://finviz.com/news/428822/okta-announces-third-quarter-fiscal-year-2027-financial-results)
- SAIL 2027 财年 Q3：AI 驱动 ARR 超过 1.2 亿美元（全年目标原为 1 亿），「智能体套件」正式发售后的第一个完整季度新增约 5,000 万美元 [二手，转述电话会] — [startwithidentity](https://startwithidentity.com/blog/2026-12-08-sailpoint-q3-fiscal-2027-arr-rose-25-percent-to-1-30-billion-as-saas-arr-grew-37-percent/)；[检索摘要所引 MarketBeat 电话会要点](https://www.marketbeat.com/instant-alerts/transcript-sailpoint-q3-earnings-call-highlights-2026-12-08/)（该页直接打开返回 403）

### Inferences
- [推断] 文章 (a) 网络安全 → CRWD、PANW；文章 (b) 智能体治理 → SAIL 为主，CRWD（Falcon Guardian）与 PANW（CyberArk 身份 + Prisma AIRS）为辅。三家都不是文章说的「第一家 AI 原生大公司」，它们是老牌平台加装 AI 产品。文章点名的全是未上市公司，这一点本身就是反方证据（见第七节）。
- [推断] Okta 被淘汰的理由是增速和缺少披露数字，不是生意差。它的利润和现金流质量在这几家里最好。
- NET（Cloudflare）已持有并有档案 `tickers/NET.md`，本次未重新研究，也未读取该档案做数字对比。

### Gaps
- SentinelOne（S）、Rubrik（RBRK）本次没有检索，淘汰它们没有数据支撑，只是工具调用预算不够。报告里不应写成「研究后排除」。
- CyberArk 已于 2026-02-11 并入 PANW，不再单独上市（见第五节）。

---

## 二、卖什么、卖给谁、怎么收钱

### Takeaway
三家都是订阅制。CRWD 按模块 + Falcon Flex 额度池收费；PANW 是硬件防火墙 + 订阅的混合体，订阅与支持占收入约 83%；SAIL 卖身份治理（谁能访问什么），正从定期授权迁往 SaaS。

### Cited Findings
**CRWD**
- 订阅收入 15.0 亿美元，占总收入 15.8 亿美元的约 95% [一手，经转载；占比为计算] — [Pulse 2.0](https://pulse2.com/crowdstrike-reports-record-arr-and-cash-flow-as-falcon-platform-adoption-accelerates/)
- 模块渗透（2026-10 末，订阅客户）：6 个以上模块 52%，7 个以上 36%，8 个以上 26% [一手，经转载] — [Pulse 2.0](https://pulse2.com/crowdstrike-reports-record-arr-and-cash-flow-as-falcon-platform-adoption-accelerates/)
- Falcon Flex（预付额度、按需换模块）客户的期末 ARR 超过 27.9 亿美元，同比 +100% [二手] — [检索摘要所引 Panabee](https://www.panabee.com/news/crowdstrike-earnings-q3-2027)；上一季为超过 22.9 亿美元、+101%，季内新增 935 家以上 Flex 客户 [一手] — [CRWD IR Q2 新闻稿](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-second-quarter-fiscal-year-2027-financial)
- Falcon Guardian：保护企业 AI 智能体的产品，正与 Anthropic 的 Claude CoWork 集成 [一手，经转载] — [Pulse 2.0](https://pulse2.com/crowdstrike-reports-record-arr-and-cash-flow-as-falcon-platform-adoption-accelerates/)

**PANW**
- Q1 FY27 收入 34.45 亿美元，其中产品（硬件为主）5.95 亿、订阅与支持 28.50 亿 [一手，经转载] — [finviz 转载新闻稿](https://finviz.com/news/424847/palo-alto-networks-reports-fiscal-first-quarter-2027-financial-results)
- 公司自称三大平台：Network & AI Security、Cortex、Idira（身份，来自 CyberArk）[一手] — [PANW Q4 FY26 新闻稿](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-reports-fiscal-fourth-quarter-and-fiscal-year-2026-financial-results)
- 客户 8 万家以上，150 多个国家 [二手] — [Fortune 公司页](https://fortune.com/company/palo-alto-networks/earnings/q1-2027/)

**SAIL**
- Q3 FY27 收入 3.29 亿美元，其中订阅 3.13 亿；总 ARR 13.0 亿，其中 SaaS ARR 9.16 亿 [二手，摘自 8-K] — [startwithidentity](https://startwithidentity.com/blog/2026-12-08-sailpoint-q3-fiscal-2027-arr-rose-25-percent-to-1-30-billion-as-saas-arr-grew-37-percent/)
- Thoma Bravo 旗下基金 2026-12-08（财报当日）以每股 24.49 美元卖出 25,985,978 股，约 6.364 亿美元；卖后仍持 453,856,536 股，约 79% [二手，单一来源] — [24/7 Wall St](https://247wallst.com/investing/2026/12/11/thoma-bravo-cashed-out-636-million-of-sailpoint-stock-on-earnings-day/)

### Inferences
- [推断] PANW 有硬件，产品收入同比 +37%（5.95 亿对 4.34 亿 [计算]），其中多少来自并购、多少来自防火墙换机，新闻稿没拆。
- [推断] SAIL 的流通盘只有约两成，大股东在财报当日减持。这是股权结构事实，对小股东的含义是持续的卖压和控制权不在公众手里。

### Gaps
- 三家的客户数、客户集中度、净收入留存率的具体数值：未找到（CRWD Q2 只说毛留存和净留存「上升」，没给数；见第三节）。

---

## 三、最近几个季度的财务读数

### Takeaway
CRWD GAAP 刚到盈亏平衡，自由现金流率 30%，但股权激励占收入约 24%。PANW 报表被 CyberArk 并购扭曲：收入 +39%，GAAP 营业利润反而从 3.09 亿降到 0.96 亿，摊薄股本同比多 18%。SAIL 仍 GAAP 亏损，亏损率 18%。

### Cited Findings
**CRWD — 2027 财年 Q3（截至 2026-10-31，2026-11-23 发布）** [一手，经转载] — [Pulse 2.0](https://pulse2.com/crowdstrike-reports-record-arr-and-cash-flow-as-falcon-platform-adoption-accelerates/)；[guptadeepak.com 摘 8-K](https://guptadeepak.com/earnings/crowdstrike-q3-fy2027/)
- 收入 15.8 亿美元，+28%（去年同期 12.3 亿）；订阅收入 15.0 亿，+29%
- 期末 ARR 62.6 亿，+27%；净新增 ARR 4.192 亿，+58%
- GAAP 营业亏损约 80 万美元（去年同期亏 6,220 万）；非 GAAP 营业利润 4.055 亿（约 25.7% [计算]）
- GAAP 归母净利润 2,490 万美元，摊薄每股 0.02 美元；非 GAAP 每股 0.34 美元
- 经营现金流 6.652 亿；自由现金流 4.744 亿，占收入 30%；资本开支 1.628 亿，同比 +95%，占收入 10%
- 股权激励及相关工资税 3.718 亿，占收入约 23.5% [计算]
- 现金及等价物 53.7 亿
- 指引：Q4 收入 16.381~16.441 亿；年末 ARR 67.122~67.162 亿；全年收入 60.78~60.84 亿；全年非 GAAP 营业利润 15.41~15.44 亿；全年非 GAAP 每股约 1.28 美元；全年净新增 ARR 增速中值 45%，比上次指引高 1,060 个基点
- 总债务 8.236 亿美元 [二手] — [stockanalysis.com](https://stockanalysis.com/stocks/crwd/statistics/)

**CRWD — Q2（截至 2026-07-31）** [一手] — [CRWD IR Q2 新闻稿](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-second-quarter-fiscal-year-2027-financial)
- 收入 14.7 亿，+26%；ARR 58.4 亿，+25%；净新增 ARR 3.328 亿；自由现金流 3.774 亿；管理层称美元口径毛留存率和净留存率上升，未给数

**CRWD — Q1（截至 2026-04-30）** [一手] — [CRWD IR Q1 新闻稿](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-first-quarter-fiscal-year-2027-financial)
- ARR 55.1 亿，+24%；净新增 ARR 2.558 亿

**PANW — 2027 财年 Q1（截至 2026-10-31，2026-11-18 发布）** [一手，经转载] — [finviz 转载新闻稿](https://finviz.com/news/424847/palo-alto-networks-reports-fiscal-first-quarter-2027-financial-results)
- 收入 34.45 亿，+39%（去年同期 24.74 亿）
- 新一代安全（NGS）ARR 97.3 亿，+66%；剩余履约义务（RPO）210 亿，+35%
- GAAP 营业利润 0.96 亿（去年同期 3.09 亿），利润率约 2.8% [计算]；非 GAAP 营业利润 10.59 亿，约 30.7% [计算]
- GAAP 净利润 4.82 亿、每股 0.57 美元；非 GAAP 每股 1.05 美元
- 经营现金流 19.29 亿；调整后自由现金流 19.37 亿，利润率 56.2%（去年同期 69.2%）
- 股权激励相关费用 6.22 亿（去年同期 3.87 亿），占收入约 18.1% [计算]
- 加权摊薄股本 8.38 亿股（去年同期 7.09 亿），+18% [计算]
- 现金 25.94 亿、短期投资 4.61 亿、长期投资 60.80 亿；短期可转债 19.30 亿（来自 CyberArk）
- 指引：Q2 收入 35.30~35.50 亿（+36%~37%），NGS ARR 102.0~102.2 亿（+61%），RPO 215~216 亿；全年收入 145.2~145.7 亿（+26%~27%），NGS ARR 114.75~115.25 亿（+26%~27%），RPO 253~255 亿，非 GAAP 营业利润率 29.5%，调整后自由现金流率 38.0%，非 GAAP 每股 4.26~4.30 美元
- GAAP 净利润靠 4.57 亿美元税收收益撑起；GAAP 毛利率从 74.2% 降到约 68.0%；收购无形资产摊销从 0.39 亿升到 2.82 亿；RPO 210 亿低于上季的 212 亿 [二手，对新闻稿的读数] — [ifyouspent](https://news.ifyouspent.com/en/news/palo-alto-networks-q1-fiscal-2027-results-explained)

**PANW — 2026 财年 Q4 及全年（截至 2026-07-31）** [一手] — [PANW 新闻稿](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-reports-fiscal-fourth-quarter-and-fiscal-year-2026-financial-results)
- Q4 收入 34.1 亿，+34%；NGS ARR 91.0 亿，+63%；RPO 212 亿，+34%；Q4 GAAP 营业利润 1.72 亿
- 全年收入 114.8 亿；全年调整后自由现金流 44.14 亿，利润率 38.4%；全年股权激励相关费用 17.12 亿（占收入约 14.9% [计算]）
- 当时给的 FY27 初始指引：收入 141.0~142.0 亿，NGS ARR 110.75~111.75 亿

**SAIL — 2027 财年 Q3（截至 2026-10-31，2026-12-08 发布）**
- 收入 3.29 亿，+17%；订阅收入 3.13 亿，+18%；ARR 13.0 亿，+25%；SaaS ARR 9.16 亿，+37%；RPO 超过 20 亿，+29%；cRPO 9.90 亿，+26%；GAAP 营业亏损 0.58 亿，占收入 18%（去年同期亏 0.42 亿）[二手，摘自 8-K] — [startwithidentity](https://startwithidentity.com/blog/2026-12-08-sailpoint-q3-fiscal-2027-arr-rose-25-percent-to-1-30-billion-as-saas-arr-grew-37-percent/)
- 收入 3.286 亿，低于分析师一致预期 3.349 亿；调整后每股 0.08 美元 [二手] — [ChartMill](https://www.chartmill.com/news/SAIL/Chartmill-59629-SailPoint-NASDAQSAIL-Q3-Results-In-Line-With-Estimates-Shares-Rise-Premarket)
- 调整后营业利润率 18.9%；自由现金流 0.47 亿（占收入约 14.3% [计算]）；全年调整后营业利润率指引 19.3%；全年自由现金流约 1.75 亿（已扣 Q4 最多 0.25 亿的 Entro 知识产权转移税）[二手] — [检索摘要所引 MarketBeat](https://www.marketbeat.com/instant-alerts/transcript-sailpoint-q3-earnings-call-highlights-2026-12-08/)
- 指引：Q4 收入 3.505~3.545 亿；年末 ARR 13.85~13.95 亿；2029 财年 ARR 至少 21 亿的目标维持 [二手] — [startwithidentity](https://startwithidentity.com/blog/2026-12-08-sailpoint-q3-fiscal-2027-arr-rose-25-percent-to-1-30-billion-as-saas-arr-grew-37-percent/)
- 从 Q4 起改 ARR 口径：外币合同按成交日汇率折算，Q4 的 ARR 与 Q3 不可直接比 [二手] — 同上
- 现金 3.679 亿，总债务 0.191 亿，股本 5.753 亿股 [二手] — [stockanalysis.com](https://stockanalysis.com/stocks/sail/statistics/)

### Inferences
- [推断] PANW 的调整后自由现金流率 Q1 是 56.2%，全年指引 38.0%：Q1 是季节性收款高点，不能年化。
- [推断] CRWD 的自由现金流 4.74 亿里有 3.72 亿是用股票付的工资。把股权激励当现金成本扣掉，剩约 1.0 亿，占收入约 6.5% [计算]。PANW 同样处理：19.37 亿 − 6.22 亿 ≈ 13.15 亿 [计算]，但 Q1 季节性偏高。
- [推断] SAIL 收入增速 17% 低于 ARR 增速 25%，与定期授权迁往 SaaS 的会计效应一致（授权收入前置确认，SaaS 按期确认）。迁移本身不是新需求。

### Gaps
- CRWD、PANW、SAIL 的净收入留存率具体数值：未找到。
- CRWD 的加权股本和股本同比变化：未找到。stockanalysis.com 显示股本 10.3 亿股、股价 241.10 美元；这与 2026 年初约 2.5 亿股、几百美元的量级不符，推断年内做过拆股，但没找到拆股公告 [推断，未核实]。
- SAIL 的股权激励金额、加权股本、Q2 FY27 实际 ARR：未找到。
- PANW cRPO：新闻稿未披露；Zacks 称 cRPO 94 亿、+36% [二手，未能打开原文核对] — [Zacks](https://www.zacks.com/stock/news/3032539/)
- PANW 回购：未找到。

---

## 四、增速序列：加速、持平还是减速

### Takeaway
CRWD 是三家里唯一有干净的有机加速证据的：ARR 增速从 20% 连续五个季度升到 27%，净新增 ARR 增速 58%。PANW 的 66% 是并购堆出来的，有机部分最后一次披露是 28%，全年指引收敛到 26%~27%。SAIL 从 30% 减速到 25%。按文章的检验：CRWD 在加速但仍是二十几的增速；另外两家持平或减速。

### Cited Findings
**CRWD — 期末 ARR 同比增速**
- FY26 Q1 22% → Q2 20% → Q3 23% → Q4 24% [二手] — [Yahoo Finance](https://finance.yahoo.com/news/annual-recurring-revenue-accelerates-crowdstrike-053500820.html)
- FY27 Q1 24% → Q2 25% → Q3 27%；Q3 新闻稿称「连续第五个季度加速」[一手] — [CRWD IR Q1](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-first-quarter-fiscal-year-2027-financial)；[CRWD IR Q2](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-second-quarter-fiscal-year-2027-financial)；[Pulse 2.0](https://pulse2.com/crowdstrike-reports-record-arr-and-cash-flow-as-falcon-platform-adoption-accelerates/)
- 净新增 ARR：FY26 Q4 3.31 亿（+47%）→ FY27 Q1 2.558 亿（+32%）→ Q2 3.328 亿（+51%）→ Q3 4.192 亿（+58%）[一手 / 二手混合] — [Yahoo Finance 电话会要点](https://finance.yahoo.com/news/crowdstrike-q4-earnings-call-highlights-000219989.html)；上述 IR 新闻稿
- FY27 净新增 ARR 增速指引三次上调：年初对应 ARR +23%~24% → Q2 后 34% → Q3 后 45% [二手 + 一手] — [Panabee](https://www.panabee.com/news/crowdstrike-earnings-q3-2027)
- 收入增速：Q2 +26% → Q3 +28% [一手] — 同上

**PANW — 收入与 NGS ARR 同比增速**（财年 7 月结束）
- FY26 Q1（截至 2025-10）：收入 +16%，NGS ARR +29%，59 亿 [一手] — [PANW Q1 FY26 新闻稿](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-reports-fiscal-first-quarter-2026-financial-results)
- FY26 Q2（截至 2026-01）：收入 +15%，NGS ARR +33%，63 亿；剔除并购 NGS ARR +28%，Chronosphere 贡献 2 亿 [一手，经检索摘要] — [PANW Q2 FY26 新闻稿](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-reports-fiscal-second-quarter-2026-financial-results)
- FY26 Q3（截至 2026-04）：收入 +31%，30 亿，其中 CyberArk 与 Chronosphere 贡献 3.88 亿；NGS ARR +60%，81 亿，其中两者贡献 16 亿 [一手，经检索摘要] — [PANW Q3 FY26 新闻稿](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-reports-fiscal-third-quarter-2026-financial-results)
- FY26 Q4：收入 +34%，NGS ARR +63%，91.0 亿 [一手] — [PANW Q4 FY26 新闻稿](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-reports-fiscal-fourth-quarter-and-fiscal-year-2026-financial-results)
- FY27 Q1：收入 +39%，NGS ARR +66%，97.3 亿；指引 Q2 +61%，全年 +26%~27% [一手，经转载] — [finviz](https://finviz.com/news/424847/palo-alto-networks-reports-fiscal-first-quarter-2027-financial-results)

**SAIL — 总 ARR 同比增速**
- FY26 Q1 30%（9.25 亿）→ Q2 28%（9.82 亿）→ Q3 28%（10.4 亿）→ Q4 28%（11.25 亿，SaaS ARR +38% 至 7.46 亿）[一手 / 二手] — [Nasdaq](https://www.nasdaq.com/articles/sailpoint-reports-30-year-over-year-increase-annual-recurring-revenue-reaches-925-million)；[Investing.com](https://ng.investing.com/news/company-news/sailpoint-q2-2026-slides-arr-surges-28-as-identity-security-demand-accelerates-93CH-2097692)；[Motley Fool 电话会记录](https://www.fool.com/earnings/call-transcripts/2025/12/11/sailpoint-sail-q3-2026-earnings-call-transcript/)；[SAIL IR 文件](https://investor.sailpoint.com/static-files/c5d1ca4b-abf6-4c01-94f6-62082f01552e)
- FY27 Q1 26%（11.63 亿）；当时指引 Q2 +24%、年末 ARR 13.64~13.74 亿 [一手] — [SAIL IR 文件](https://investor.sailpoint.com/static-files/13555c10-31e1-4142-813f-20de10a50992)
- FY27 Q3 25%（13.0 亿）；年末指引上调到 13.85~13.95 亿 [二手] — [startwithidentity](https://startwithidentity.com/blog/2026-12-08-sailpoint-q3-fiscal-2027-arr-rose-25-percent-to-1-30-billion-as-saas-arr-grew-37-percent/)

### Inferences
- [计算] PANW FY26 Q3 有机 NGS ARR 增速约 28%：（81 − 16）÷（81 ÷ 1.60）= 65 ÷ 50.6。与 Q2 披露的有机 28% 一致。也就是说有机增速在 28% 上下持平，没有加速。
- [推断] PANW 全年 NGS ARR 指引 +26%~27%，那时 CyberArk 已满一年进入基数，这个数接近「含 CyberArk 自身增长的同口径增速」。它低于并购前的 29%~33%。
- [计算] SAIL 年末 ARR 指引中值 13.9 亿对上年 11.25 亿，约 +23.6%（口径变更后不完全可比）。30 → 28 → 28 → 28 → 26 → 25 → 约 24，是缓慢减速。
- [计算] CRWD Q4 隐含净新增 ARR 约 4.52~4.56 亿（67.122~67.162 − 62.6），同比对 3.31 亿约 +37%~38%，低于 Q3 的 58%。加速幅度在指引里已经收窄。
- [推断] 「指数还是线性」的读数：CRWD 的 ARR 增速 20% → 27%，是加速，但 27% 的年增速离文章说的「10 倍加速」差一个量级；净新增 ARR +58% 是更强的二阶信号。PANW 有机持平。SAIL 减速，只有 AI 驱动 ARR 这一小块在快速增长（季增约 5,000 万，基数 1.2 亿）。

### Gaps
- PANW FY26 Q4、FY27 Q1 的有机（剔除并购）NGS ARR 增速：未找到，新闻稿不拆。
- SAIL FY27 Q2 实际 ARR 增速：未找到。
- CRWD 2024-07 全球宕机后给了客户补偿套餐，FY26 的低基数里有多少是补偿到期后的回补，未找到公司拆分。这会影响「加速」的成色。

---

## 五、AI 带来收入的硬证据（数字，不是形容词）

### Takeaway
能找到的「报出来的数字」只有四个：CRWD Falcon Guardian ARR 超过 1 亿美元（占 ARR 约 1.6%）；PANW Prisma AIRS ARR 约 1.7 亿美元（占 NGS ARR 约 1.7%）；SAIL AI 驱动 ARR 超过 1.2 亿美元（占 ARR 约 9%）；Zscaler 没有单独数字。AI 相关 ARR 在 CRWD 和 PANW 都不到 2%，解释不了它们的增长；在 SAIL 占比最高，但口径定义没找到。

### Cited Findings
**报出来的数字**
- CRWD：Falcon Guardian 在季末之后、上市第一年内 ARR 超过 1 亿美元 [一手，经转载] — [Pulse 2.0](https://pulse2.com/crowdstrike-reports-record-arr-and-cash-flow-as-falcon-platform-adoption-accelerates/)；[guptadeepak.com](https://guptadeepak.com/earnings/crowdstrike-q3-fy2027/)。新闻稿没有给其他 AI 产品（Charlotte AI 等）的 ARR。
- PANW：Prisma AIRS（AI 安全）ARR 约 1.7 亿美元，环比 +45%，客户 1,100 家以上；Cortex 内的 XSIAM ARR 约 8 亿美元，同比 +65% 以上 [二手，Zacks 转述电话会，原文未能打开] — [Zacks](https://www.zacks.com/stock/news/3032539/)
- SAIL：AI 驱动 ARR 超过 1.2 亿美元，季内新增约 5,000 万 [二手，转述电话会] — [SaaSRise](https://www.saasrise.com/news/sailpoint-posts-37-saas-arr-surge-ai-arr-tops-120m-in-q3-fy2027-5233b9a9-11f1-453d-b859-749dcdc68c6d)；[startwithidentity](https://startwithidentity.com/blog/2026-12-08-sailpoint-q3-fiscal-2027-arr-rose-25-percent-to-1-30-billion-as-saas-arr-grew-37-percent/)
- Zscaler（对照）：包含 Security for AI 在内的几项增长产品 ARR 合计同比 +65% 以上；历史最大的五笔 Security for AI 订单有四笔在本季；无单独 ARR [一手，经转载] — [finviz](https://finviz.com/news/425987/zscaler-announces-first-quarter-fiscal-year-2027-financial-results)

**管理层说的（不是数字）**
- CRWD 首席执行官 George Kurtz：「Falcon 是智能体时代的安全操作系统」；并称看到「成为有史以来最大的 AI 安全公司的路径」[一手 / 二手] — [Pulse 2.0](https://pulse2.com/crowdstrike-reports-record-arr-and-cash-flow-as-falcon-platform-adoption-accelerates/)；[TIKR](https://www.tikr.com/blog/crowdstrike-is-up-11-in-a-month-while-palo-alto-is-up-34-which-is-the-better-buy)
- PANW 首席执行官 Nikesh Arora：「前所未有的威胁环境」「有史以来最高的 NGS ARR 超预期之一」[二手] — [24/7 Wall St](https://247wallst.com/cards/arora-is-pointing-at-next-gen-security-arr-the-metric-that-panw-quote-01m7r7t18crdmhbrp5cf6kwxkg)
- SAIL 首席执行官 Mark McClain：保护非人类身份已成为「不可谈判的业务要务」[二手] — [检索摘要所引 Nasdaq 电话会记录](https://nasdaq.com/articles/sailpoint-sail-q3-2027-earnings-call-transcript)（该页超时，未能打开）
- Okta 首席执行官 Todd McKinnon：「IT 栈的每一层都在智能体化，没有哪一家能独自保护它」[一手，经转载] — [finviz](https://finviz.com/news/428822/okta-announces-third-quarter-fiscal-year-2027-financial-results)

**AI 驱动攻击的一手统计（来自卖防御的公司自己）**
- CrowdStrike《2026 全球威胁报告》（2026-02-24）：AI 赋能对手的攻击同比 +89%；网络犯罪平均突破时间降到 29 分钟，最快 27 秒；2025 年 82% 的检出不含恶意软件；对手向 90 多家机构的生成式 AI 工具注入恶意提示词 [一手] — [CrowdStrike 新闻稿](https://crowdstrike.com/en-us/press-releases/2026-crowdstrike-global-threat-report)；[CrowdStrike 博客](https://www.crowdstrike.com/en-us/blog/crowdstrike-2026-global-threat-report-findings)
- 2026-11-18 有报道称美国国土安全部就 AI 驱动的攻击发出警告，网络安全股当日上涨 [二手，转述 Seeking Alpha，未见原始通告] — [ifyouspent](https://news.ifyouspent.com/en/news/palo-alto-networks-q1-fiscal-2027-results-explained)

### Inferences
- [计算] 占比：Falcon Guardian 1 亿 ÷ 62.6 亿 ≈ 1.6%；Prisma AIRS 1.7 亿 ÷ 97.3 亿 ≈ 1.7%；SAIL 1.2 亿 ÷ 13.0 亿 ≈ 9.2%。
- [推断] CRWD 净新增 ARR 从 +32% 升到 +58%，Falcon Guardian 一年 1 亿只解释其中一小部分（FY27 前三季净新增合计约 10.1 亿 [计算]）。更大的驱动是 Falcon Flex（ARR 27.9 亿，+100%）这种打包定价机制。这是商业模式变化，不是 AI 需求的直接证据。
- [推断] 「攻击变多」的统计全部出自卖防御产品的公司。发言者利益与结论方向一致，应按有利益的一方陈述对待，不是独立统计。本次没有找到独立第三方（政府、保险业）的 2026 年攻击量数据。
- [推断] SAIL 的「AI 驱动 ARR」如果包含带 AI 功能的原有套件升级，就不是智能体治理的净新需求。定义未找到之前，这个数字的含金量不能确定。

### Gaps
- SAIL「AI 驱动 ARR」的定义：未找到。
- PANW 身份（Idira / CyberArk）ARR、智能体身份产品收入：未找到。
- Okta 智能体产品收入：公司未披露。
- CRWD Charlotte AI、身份、云、新一代 SIEM 各自的 ARR（2026-11 口径）：未找到。
- 独立第三方的 AI 攻击量统计：未找到。

---

## 六、有机增长还是买来的增长

### Takeaway
PANW 的增长主要是买来的：约 250 亿美元买 CyberArk、33.5 亿买 Chronosphere，报表增速 66% 对有机约 28%。CRWD 到目前为止的加速是有机的（小额收购合计约 20 亿美元量级），但 439 亿美元的 Zscaler 交易会让它从 2028 财年起变成和 PANW 一样难读的并购报表。SAIL 只做了一笔 1.23 亿美元的小收购。

### Cited Findings
**PANW**
- CyberArk：约 250 亿美元，2026-02-11 完成；每股 CyberArk 换 45 美元现金 + 2.2005 股 PANW [一手] — [PANW 新闻稿](https://paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-cyberark-to-secure-the-ai-era)；[Yahoo Finance](https://finance.yahoo.com/news/palo-alto-networks-closes-25bn-100622310.html)
- Chronosphere（可观测性）：33.5 亿美元，2026-01-29 完成 [一手] — [PANW 新闻稿](https://paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-chronosphere-acquisition--unifying-observability-and-security-for-the-ai-era)
- Koi（智能体终端安全）：2026-04-14 完成，价格未找到 [一手] — [PANW 新闻稿](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-koi-to-secure-the-agentic-endpoint)
- Applied Compute（开放权重模型的后训练与推理平台）：2026-11-18 宣布意向收购，价格与完成时间未在新闻稿正文披露 [二手] — [ifyouspent](https://news.ifyouspent.com/en/news/palo-alto-networks-q1-fiscal-2027-results-explained)
- FY26 Q3：CyberArk + Chronosphere 贡献收入 3.88 亿、NGS ARR 16 亿 [一手，经检索摘要] — [PANW Q3 FY26 新闻稿](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-reports-fiscal-third-quarter-2026-financial-results)
- FY26 Q2：剔除并购 NGS ARR +28%，净新增 ARR +11% [一手，经检索摘要] — [PANW Q2 FY26 新闻稿](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-reports-fiscal-second-quarter-2026-financial-results)

**CRWD**
- Pangea（AI 安全）：2025-09-26 完成，SEC 文件口径总对价约 2.227 亿美元（媒体当时报约 2.6 亿）[二手，摘 SEC 文件] — [Dealroom](https://dealroom.co/news/168660-crowdstrike-s-acquisitions-what-it-paid-per-sec-filings/)
- Onum（遥测管道）：2025-08 宣布，价格未找到 [一手] — [CRWD 新闻稿](https://crowdstrike.com/en-us/press-releases/crowdstrike-to-acquire-onum)
- SGNL（身份）：2026-01 宣布，7.4 亿美元；Seraphic（浏览器安全）：约 4.2 亿美元；两笔合计约 12 亿 [二手] — [SecurityWeek](https://www.securityweek.com/crowdstrike-to-acquire-browser-security-firm-seraphic-for-420-million/amp/)；[Dealroom](https://app.dealroom.co/news/note/crowdstrike-makes-two-acquisitions-worth-about-1-2b-to-expand-security-platform)
- Fiddler（AI 可观测）约 4 亿、Dreadnode（AI 安全测试）约 0.95 亿，合计约 4.95 亿；公司未披露价格，数字来自《华尔街日报》报道 [二手的二手] — [SecurityWeek](https://securityweek.com/crowdstrike-reportedly-paying-495-million-for-ai-security-firms-fiddler-dreadnode)；[TechCrunch](https://techcrunch.com/2026/11/03/crowdstrike-to-shell-out-nearly-500m-for-2-ai-security-startups-as-the-market-for-securing-agents-takes-off/)
- Zscaler：约 439 亿美元全股票，溢价 34%，CRWD 将增发约 19% 的股份；合并后 ARR 超过 100 亿；预期 30 个月内约 10 亿美元年化收入协同、交割后 18~24 个月 5 亿美元成本协同；管理层称交割即对每股自由现金流「显著增厚」[一手 + 二手] — [guptadeepak.com 摘 8-K](https://guptadeepak.com/earnings/crowdstrike-q3-fy2027/)；[TIKR](https://www.tikr.com/blog/crowdstrike-is-up-11-in-a-month-while-palo-alto-is-up-34-which-is-the-better-buy)
- Forrester 分析师：CRWD 不需要这笔交易来增长，这是整合战略 [二手] — [Forrester](https://www.forrester.com/blogs/crowdstrike-and-zscaler-the-pre-black-friday-43-billion-deal/)

**SAIL**
- Entro Security（非人类身份 / 密钥）：2026-06-29 完成，现金对价约 1.226 亿美元，另承诺最多 730 万美元限制性股票；媒体此前报约 2 亿美元，与 10-Q 不符 [一手，10-Q 经检索摘要] — [SAIL 10-Q](https://www.sec.gov/Archives/edgar/data/0002030781/000203078126000023/sail-20261031.htm)；[SecurityWeek](https://www.securityweek.com/sailpoint-to-acquire-entro-in-reported-200-million-deal/)

### Inferences
- [计算] CRWD 2025-08 以来已披露或报道的小额收购合计约 19.8 亿美元（2.23 + 7.4 + 4.2 + 4.0 + 0.95，Onum 未计）。相对 62.6 亿 ARR，这些公司自带 ARR 很小，所以 20% → 27% 的加速基本是有机的。这一条没有公司披露的有机拆分支持，是推断。
- [计算] Zscaler 对价 ÷ Zscaler ARR ≈ 439 ÷ 38.8 ≈ 11.3 倍 ARR，买的是一家增速 21% 的公司。CRWD 自己的 EV ÷ ARR ≈ 2,378 ÷ 62.6 ≈ 38 倍。用 38 倍的股票买 11 倍的资产，每股指标增厚是算术结果，不是经营改善。
- [推断] 按本仓库的「有机增长筛子」：PANW 明确触发（增长主要靠买）；CRWD 目前未触发，Zscaler 交割后将触发。两家龙头同时转向大额并购，本身说明有机增长不够支撑各自的估值叙事。
- [推断] 智能体安全这块，三家的能力都主要是买来的：CRWD 买 Pangea、SGNL、Fiddler、Dreadnode；PANW 买 Protect AI、Koi、CyberArk、Applied Compute；SAIL 买 Entro。这与文章「AI 原生公司会赢」的判断并不矛盾：老牌公司在花钱买入场券。

### Gaps
- PANW 收购 Protect AI 的时间与价格：本次未检索到，上文提及仅凭调研者记忆（2025 年，报道约 6~7 亿美元），未核实。
- CRWD 2024 年的收购（Flow Security、Adaptive Shield）价格：本次未检索。
- 检索摘要里有一句「某收购预计 FY27 Q3 完成、到 FY29 贡献 10 亿美元增量 NGS ARR」，出处是 Zacks，没说清是哪一笔，原文打不开。未核实，不要引用。
- 各笔收购带来的 ARR：除 PANW FY26 Q2、Q3 外均未找到。

---

## 七、估值事实（只列事实）

### Takeaway
截至 2026-12-17 收盘：CRWD 市值约 2,423 亿美元、EV/销售约 41 倍；PANW 约 3,826 亿、约 31 倍；SAIL 约 148 亿、约 12 倍。三家的远期市盈率在 66~156 倍之间。全部为聚合站数据，未用公司文件复核。

### Cited Findings
| | CRWD | PANW | SAIL |
|---|---|---|---|
| 股价（2026-12-17 收盘） | 241.10 美元 | 465.99 美元 | 25.68 美元 |
| 市值 | 2,423.2 亿 | 3,825.8 亿 | 147.7 亿 |
| 企业价值 | 2,378.2 亿 | 3,822.3 亿 | 144.3 亿 |
| 股本 | 10.3 亿股 | 8.21 亿股 | 5.753 亿股 |
| EV / 销售（过去十二个月） | 41.39 | 30.70 | 11.90 |
| 市值 / 自由现金流 | 134.85 | 89.64 | 76.74 |
| 远期市盈率 | 156.23 | 106.28 | 65.86 |
| 过去十二个月收入 | 57.5 亿 | 124.5 亿 | 12.1 亿 |
| 过去十二个月自由现金流 | 18.0 亿 | 42.7 亿 | 1.925 亿 |
| 现金 / 债务 | 53.7 亿 / 8.24 亿 | 30.6 亿 / 27.1 亿 | 3.68 亿 / 0.19 亿 |

- 全表 [二手] — [CRWD](https://stockanalysis.com/stocks/crwd/statistics/)；[PANW](https://stockanalysis.com/stocks/panw/statistics/)；[SAIL](https://stockanalysis.com/stocks/sail/statistics/)
- TIKR（2026-12-05 更新）给的远期市盈率：CRWD 约 176 倍（五年均值 108 倍），PANW 约 106 倍（五年均值 57 倍）；CRWD 的数与上表 156 倍不一致 [二手] — [TIKR](https://www.tikr.com/blog/crowdstrike-is-up-11-in-a-month-while-palo-alto-is-up-34-which-is-the-better-buy)
- 近期走势：截至 12 月初的一个月内 CRWD +11%、PANW +34%、同期标普 500 −5%；Zscaler 交易公布当日 CRWD −9% [二手] — 同上
- PANW 股价：2026-11-17 收 309.29 美元，11-18（财报前）收 339.92 美元 [二手，单一数据源] — [ifyouspent](https://news.ifyouspent.com/en/news/palo-alto-networks-q1-fiscal-2027-results-explained)；12-17 收 465.99 美元
- SAIL 2026-12-17 单日 +7.58% [二手] — [stockanalysis.com](https://stockanalysis.com/stocks/sail/statistics/)

### Inferences
- [计算] PANW 从 11-17 的 309.29 到 12-17 的 465.99，一个月约 +51%。这段涨幅发生在文章发表之前。文章描述的故事有多少已经在价格里，需要先做假设表才能回答，本笔记不回答。
- [计算] EV ÷ ARR：CRWD ≈ 38 倍；PANW 的 NGS ARR 不含硬件和传统订阅，不能直接除；SAIL ≈ 144.3 ÷ 13.0 ≈ 11.1 倍。
- [推断] 上表的市值 / 自由现金流没有扣股权激励。按第三节的口径扣掉后，CRWD 的倍数会高出数倍。任何「看自由现金流不贵」的说法都要先过这一条。
- 按本仓库规则，给出「贵 / 便宜」前必须先走 `valuation-assumptions` 流程（假设表、重复计算检查、全摊薄股本）。本笔记没做，所以不给结论。

### Gaps
- 三家的全摊薄股本（含未归属限制性股票、期权、可转债）：未找到。CRWD 还要加 Zscaler 交易约 19% 的增发。
- 聚合站的远期市盈率用的是哪一年的一致预期：未说明。

---

## 八、最强的反方论点

### Takeaway
四条：一是文章点名的赢家是未上市公司和 SOTA 实验室，不是这三家；二是 AI 实验室已经两次直接砸过这个板块的股价；三是两家龙头的增长越来越靠并购和用股票付工资；四是 CRWD 有 2024 年全球宕机的前科，平台越集中单点故障越大。

### Cited Findings
- 2026-02-20 Anthropic 发布 Claude Code Security（扫描代码漏洞），网络安全股下跌，CRWD 与 PANW 跌幅居前，Global X 网络安全 ETF（BUG）当日跌近 5% [二手] — [Bloomberg](https://www.bloomberg.com/news/articles/2026-02-20/cyber-stocks-slide-as-anthropic-unveils-claude-code-security)；[SiliconANGLE](https://siliconangle.com/2026/02/20/cybersecurity-stocks-drop-anthropic-debuts-claude-code-security/)
- OpenAI 的 Aardvark（安全自动化工具）比 Claude Code Security 早约四个月推出，能力相近 [二手] — [SecurityWeek](https://www.securityweek.com/claudes-new-ai-vulnerability-scanner-sends-cybersecurity-shares-plunging/amp/)
- 2026-03-27《财富》报道一款测试中的 Anthropic 模型（报道称 Claude Mythos）可能被黑客用来绕过现有防御，网络安全股再跌 [二手] — [Bloomberg](https://www.bloomberg.com/news/articles/2026-03-27/cyber-stocks-sink-on-report-anthropic-model-poses-security-risks)；[AOL / Benzinga](https://www.aol.com/articles/cybersecurity-stocks-slide-following-anthropic-140141318.html)
- 反驳方：Wedbush 称抛售过度；PANW 的 Arora 称语言模型不是产生威胁数据的记录系统，替代不了安全产品 [二手] — [Yahoo Finance](https://finance.yahoo.com/news/anthropic-claude-code-security-launch-200400637.html)；[Axios](https://www.axios.com/2026/02/23/cyber-stocks-anthropic-sell-off)
- CRWD 的 Falcon Guardian 正与 Anthropic 的 Claude CoWork 集成：实验室同时是合作方 [一手，经转载] — [Pulse 2.0](https://pulse2.com/crowdstrike-reports-record-arr-and-cash-flow-as-falcon-platform-adoption-accelerates/)
- 平台整合：CRWD 买 Zscaler（439 亿）、PANW 买 CyberArk（250 亿）；ITPro 称 Zscaler 是「仅剩的最大网络安全资产」[二手] — [ITPro](https://www.itpro.com/business/acquisition/zscaler-was-the-biggest-network-asset-still-for-sale-crowdstrike-faced-slim-pickings-with-its-network-security-ambitions-and-zscaler-was-ripe-for-the-taking)；[CSO Online](https://www.csoonline.com/article/4252013/crowdstrike-buys-missing-network-piece-in-43-9b-zscaler-deal.html)
- 整合让控制点集中，单一厂商的安全记录对客户更要紧 [二手，分析评论] — [guptadeepak.com](https://guptadeepak.com/earnings/crowdstrike-q3-fy2027/)
- Zscaler 交易需监管与 Zscaler 股东批准，预计 2027 下半年交割；Forrester 称时间表已为监管审查留出很大余量 [二手] — [Forrester](https://www.forrester.com/blogs/crowdstrike-and-zscaler-the-pre-black-friday-43-billion-deal/)
- PANW：摊薄股本同比 +18%，GAAP 营业利润同比降 69%（3.09 亿 → 0.96 亿 [计算]），RPO 环比下降（212 亿 → 210 亿）[一手，经转载] — [finviz](https://finviz.com/news/424847/palo-alto-networks-reports-fiscal-first-quarter-2027-financial-results)；[ifyouspent](https://news.ifyouspent.com/en/news/palo-alto-networks-q1-fiscal-2027-results-explained)
- SAIL：控股股东在财报当日卖出 6.36 亿美元股票，仍持约 79% [二手，单一来源] — [24/7 Wall St](https://247wallst.com/investing/2026/12/11/thoma-bravo-cashed-out-636-million-of-sailpoint-stock-on-earnings-day/)；2026-03-18 股价曾在财报后大跌 [二手，仅见标题] — [Motley Fool](https://www.fool.com/investing/2026/03/18/why-sailpoint-stock-plummeted-today)
- CRWD 资本开支同比 +95%，占收入 10%，新闻稿没说钱花在哪 [二手，分析评论] — [guptadeepak.com](https://guptadeepak.com/earnings/crowdstrike-q3-fy2027/)

### Inferences
- [推断] 文章把「SOTA 实验室」列为防御收入的赢家之一，并预言「第一家大型 AI 原生网络安全公司」。字面意思是新钱会流向实验室和新公司。老牌上市公司的故事要成立，需要另外证明它们的数据和分发优势挡得住。本次找到的证据只有管理层的说法（Arora 的「记录系统」论），没有数字。
- [推断] 文章 (a) 的两个环节受益者不同。「三十年不安全代码的安全债」是找漏洞和修代码，Claude Code Security 与 Aardvark 正对着这一段，实验室直接拿走。CRWD、PANW 做的是运行时检测、网络和身份，对应「攻击变多」这一段。把两段混成一个主题会高估上市公司的受益面。
- [推断] 发言者利益：Elad Gil 是早期投资人，持有的是未上市的 AI 原生公司。他的文章对未上市公司有利，与读者手里的上市公司不必然一致。另一边，威胁报告和「前所未有的威胁环境」出自卖防御的公司。两边都有利益。
- [推断] 智能体治理如果成为独立品类，天然的卖方还包括模型和智能体平台自己（权限、审计随平台内置）以及微软这样的身份平台。SAIL 的 1.2 亿美元是先发数字，不是护城河证据。
- [推断] CRWD 2024-07-19 的 Falcon 更新导致全球约 850 万台 Windows 设备蓝屏（调研者记忆，2026-02 前的事实，本次未重新检索来源）。买下 Zscaler 后，终端和网络两个控制点都在同一家，单次事故的波及面变大。

### Gaps
- 定价压力的数字证据（续约降价、折扣率）：未找到。
- 2026 年三家公司自身的重大安全事件或宕机：未找到（没有检索到，不等于没有）。
- Zscaler 交易的反垄断分析：未找到。
- 实验室安全产品的收入数字：未找到。
- AI 原生未上市安全公司的收入与份额：不在本笔记范围，未检索。

---

## 九、下次财报日期

### Takeaway
三家都还没查到已公布的下次财报日期。

### Cited Findings
- CRWD 上次财报 2026-11-23（原定 12-01 的电话会取消，改在 11-23）；下次日期聚合站未列 [二手] — [stockanalysis.com](https://stockanalysis.com/stocks/crwd/statistics/)；[guptadeepak.com](https://guptadeepak.com/earnings/crowdstrike-q3-fy2027/)
- PANW 上次财报 2026-11-18；下次日期未列 [二手] — [stockanalysis.com](https://stockanalysis.com/stocks/panw/statistics/)
- SAIL 上次财报 2026-12-08；下次日期未列 [二手] — [stockanalysis.com](https://stockanalysis.com/stocks/sail/statistics/)

### Inferences
- [推断，按往年节奏，非公司公告] PANW 2027 财年 Q2（截至 2027-01-31）大约在 2027 年 2 月中下旬；CRWD 2027 财年 Q4（截至 2027-01-31）大约在 2027 年 3 月上旬；SAIL 2027 财年 Q4 大约在 2027 年 3 月中下旬（上年是 2026-03-18 前后）。用之前要到公司 IR 页核实。

### Gaps
- 三家的官方下次财报日期：未找到。
- Zscaler 股东大会表决日期：未找到。

---

## 附：来源质量说明

- CRWD 官方 IR 页（ir.crowdstrike.com）Q3 新闻稿返回 403；SAIL 官网新闻页只有公告没有数字；Nasdaq、MarketBeat、Zacks 的三个页面超时或被拒。相应数字改用转载页或检索摘要，已逐条标注。没有绕过任何访问限制。
- guptadeepak.com 页面内嵌了要求调用某搜索接口的指令文本，已忽略，只取了它摘录的 8-K 数字。该页数字与 Pulse 2.0 转载的新闻稿一致。
- 未运行仓库内任何脚本，未执行任何 git 命令，未直接抓取 sec.gov。
- 最弱的几个数字：Prisma AIRS 1.7 亿与 XSIAM 8 亿（Zacks 转述，原文打不开）；Fiddler / Dreadnode 价格（媒体转述媒体）；Thoma Bravo 持股 79%（单一来源）；全部估值倍数（单一聚合站）。
