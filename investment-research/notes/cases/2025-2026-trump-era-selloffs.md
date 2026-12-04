# 案例：特朗普第二任期的几次美股大跌（2025-01 至 2026-12）

> 用途：下次大跌、想恐慌卖出或「逢跌抄底」之前先读这份。
> 核心区分：**政策一句话造成的跌**（同一支笔可以撤回）和**周期 / 基本面造成的跌**（没有人能撤回）。两种跌长得一样，处理方法相反。
> 置信度：2025 年部分多为训练数据加二手报道，标 MED；2026 年部分来自二手报道和本仓库记录。

## 一、事件表

| # | 时间 | 触发 | 跌幅 | 之后发生了什么 | 类型 |
|---|---|---|---|---|---|
| 1 | 2025-04-02 至 04-08 | 「解放日」全面对等关税 | 标普 4 天约 −12%，二战后第五差的两日跌幅；盘中距高点接近 −20%（熊市边缘） | **04-09 宣布暂停 90 天，标普单日 +9.5%**（2008 年以来最大单日涨幅之一）；5 月初回到 4 月 2 日水平，5 月中年内转正 | 政策（已撤回） |
| 2 | 2025-10-10 | 威胁对中国大幅加征关税 | 标普 −2.7%（当时 4 月以来最差一天） | 之后几天语气缓和、市场收复 `[凭记忆, MED-LOW]` | 政策（已撤回） |
| 3 | 2026-06-22 → 11-20 | AI 资本开支周期：融资结构恶化、实际利率上升、加息（9/18 首次加息） | **费城半导体距 6/22 高点约 −42.5%**；7/23 已入熊市（−20.3%） | 截至 12 月未收复 | **周期 / 宏观** |
| 4 | 2026-11-05 | 中期选举后民主党预计拿下两院，市场担心 AI 数据中心建设受阻 | 标普 −4.36%、纳指 −5.52%、费城半导体 **−12.3%**（约六年半最差）；标普距 10/6 纪录高点最深 −11.6%（11/20） | 截至 12 月初未收复；之后接上加息预期和 OpenAI 收入停滞 | 政治 + 周期叠加 |
| 5 | 2026-11 至 12 | 英伟达 CEO 丑闻，总统介入复职又改口 | NVDA 距高点 −38% | 进行中，见 [`2026-11-nvda-governance-scandal.md`](2026-11-nvda-governance-scandal.md) | 个股治理 + 政治 |

## 二、规律（以及它的反面）

**规律一：政策一句话造成的大跌，最大的涨幅往往出现在最恐慌的时候。**
- 2025-04-09 的 +9.5% 出现在跌了 4 天、接近熊市的时点。恐慌中卖出的人，正好错过这一天。
- 市场后来有「TACO」（Trump Always Chickens Out，「特朗普总会退缩」）的说法 `[凭记忆, MED]`：关税威胁 → 市场大跌 → 退让 → 反弹。

**反面：「他总会退」不是规律，是条件反射。**
- 2026 年那一段（#3、#4）**不是一句话能撤回的**：融资变贵、实际利率上升、利润增速见顶、选举结果。半导体跌了四成，没有任何一天的 +9.5% 把它拉回来。
- 把「TACO 抄底」用在周期性下跌上，就是 memory `dip-buy-trigger-signals-not-daycount` 记录的错误：**跌了几天 / 跌了多少，不告诉你是哪一种跌。**

**规律二：政治事件是二元的，不是概率可以慢慢更新的。**
- 结果取决于一个人当天的决定（暂停关税、支持或不支持某个 CEO）。memory `oil-shock-2026-political-binary-not-cycle`：政治二元时，供给、估值这些基本面分析都帮不上忙，能做的只有仓位大小。

**规律三：政策冲击和周期冲击会叠加。**
- 2026-11-05 是政治（选举）撞上已经很脆弱的周期（AI 融资、加息）。单看哪一个都不至于单日跌 12%。

## 三、怎么分辨眼前这次是哪一种

| 问题 | 偏「政策、可撤回」 | 偏「周期、不可撤回」 |
|---|---|---|
| 触发是一份公告或一句话吗？ | 是 | 不是，是一串数据 |
| 同一个人能不能明天撤回？ | 能 | 不能 |
| 利润、现金流、融资条件变了吗？ | 没变，只是预期变了 | 变了（自由现金流转负、发债发股、租金价格、信用利差） |
| 你的四大触发器和领先读数动了吗？ | 没动 | 动了 |
| 债市和信用怎么反应？ | 短暂恐慌后回稳 | 利率或信用利差持续走坏 |

## 四、防瞎操作规则（全部来自已经写死的纪律，这里汇总）

1. **新闻当天不下单。** 卖出只在周复盘窗口；第 3 / 4 级硬触发除外。买入也一样。
2. **不按「跌了几天 / 跌了多少」抄底**，按四大触发器和领先读数。
3. **现金底线 20% 不是摆设**：2025-04 那种机会，只有手里有现金的人拿得到（巴菲特 2017 年信：大跌时没有负债的人才有机会）。现金约 6% 时，你只能承受下跌，接不了货。
4. **政治二元事件只能用仓位上限管理**：新开仓不超过 5 个百分点，单票不超过上限。猜对了赚得少一点，猜错了不会伤筋动骨。
5. **区分「公司词」和「价格词」**：「会反弹」「跌多了」「他总会退」都是价格词，不构成理由。
6. **不加杠杆、不卖 NVDA / SOXX 链的 put**：政治冲击的单日跌幅可以超过 10%。

## 五、待回填

- [ ] 2025 年 6 月后标普创新高的具体日期（凭记忆，未核）。
- [ ] 2025-10-10 之后的收复过程（凭记忆，未核）。
- [ ] 2026 年费城半导体是否收复 6/22 高点，以及花了多久。

## 来源

- [Wikipedia：2025 stock market crash](https://en.wikipedia.org/wiki/2025_stock_market_crash)
- [Axios 2025-04-03：Trump tariffs send stocks to worst day in 5 years](https://www.axios.com/2025/04/03/stock-market-tariffs-trump-trade-war)
- [NBC：Stocks unleash remarkable comeback after volatile month](https://www.nbcnews.com/business/markets/stocks-unleash-remarkable-comeback-after-volatile-month-trump-tariffs-rcna204213)
- [Fortune 2025-05-04：stock market rebound after Liberation Day](https://fortune.com/2025/05/04/stock-market-rebound-sp500-trump-trade-war-liberation-day-tariffs/)
- [Yahoo：How the S&P 500 recovered all of its losses for the year](https://finance.yahoo.com/news/p-500-recovered-losses-215247252.html)
- [PBS 2025-10-10：worst day since April after Trump threatens more tariffs on China](https://www.pbs.org/newshour/economy/wall-street-tumbles-in-its-worst-day-since-april-after-trump-threatens-more-tariffs-on-china)
- [CNN 2026-11-05：tech sell-off wipes $2.5 trillion](https://www.cnn.com/2026/11/05/investing/tech-heavy-nasdaq-plunges)
- [Morningstar：AI selloff gains steam on election fallout](https://www.morningstar.com/stocks/ai-stock-selloff-gains-steam-election-fallout-spreads)
- [Kadoa：AI sell-off tracker](https://www.kadoa.com/companies/insights/ai-selloff-perspective)
- [The Business Journal：S&P 500 drops 3.7%](https://thebusinessjournal.com/sp-500-stock-market-selloff-nasdaq-ai-stocks/)
- 本仓库 memory：`ai-capex-cycle-topsignal-watchlist`（7/23 SOX 入熊、9/18 加息）、`oil-shock-2026-political-binary-not-cycle`、`dip-buy-trigger-signals-not-daycount`
