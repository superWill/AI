# 2026-12-03 会话总结

> 流水总结，不是周复盘。四大触发器和领先读数今天**没有重新读数**；周复盘（上次 11-24）已逾期。
> 依据、数字、来源在各自的 `tickers/`、`portfolios/`、`notes/` 文件里，这里只记结论和指针。权重均为推算值，不是账户读数。

## 一、持仓与纪律

| 事项 | 结论 | 文件 / 提交 |
|---|---|---|
| **NVDA 加仓（持有人口述）** | 约 $160、用约八成现金，「博黄仁勋回归后的反弹」。推算 NVDA 约 31%、现金约 6%、AI 主题约 65%，四条硬线同时被破。持有人裁定「不做任何改变」（分支 C） | [`portfolios/2026-12-03-nvda-add-rule-breach.md`](../portfolios/2026-12-03-nvda-add-rule-breach.md) · `2422762` |
| NVDA 事件 | 12/02 司法部传票（报道称证人身份）；12/03 盘前约 $148.5（−1.3% 到 −2.1%，二手），黄仁勋参议院银行委员会公开听证；卢特尼克 12/17 公开作证 | [`tickers/NVDA.md`](../tickers/NVDA.md) · `444b87f` |
| **NVDA 10-Q** | **12/04 截止，截至本记录未见申报。** 判据不变：未按期或 NT 10-Q → 治理判红；确认 SEC 问询 → 第 4 级讨论 | 同上 |
| 「更应该买一点 BRK」 | 与规则不一致：BRK-B 约 23%，已在 20% 上限之上；缺的是现金，不是 BRK | portfolios 文件第六节 |
| **BRK-B** | 巴菲特 12/01 去世。交接早已完成，论点与退出条件不变；12/02 收约 $576 | [`tickers/BRK-B.md`](../tickers/BRK-B.md) · `7b96ee1` |
| rule-lab 纸面账户 | v1、v2 均 100.00 U，零成交。三天回放：v1 唯一一笔（R06 MU 多单 +0.079 U）发生在账户启动前约 4 小时，零成交是对的 | 只读，未提交 |

## 二、行为：复盘习惯

- 持有人自述：「我确实少了复盘和记录的习惯」「那都是我让你做的，我自己没有做」「记到电脑里了，没记到我的脑子里」。
- 分工：持有人每晚亲手写三行、默写四个数；我做数据和规则核对，回答先说和四个数相关的结论，写短。
- 每晚记录页「每晚三分钟」（私有，claude.ai artifact `VzuccA13ofwfs5NFP1zDXr`）。首条：想买 ANT，理由自评「说不清」，未成交；四个数默写 1/4（写的是 5 / 30 / 30 / 5，规则是 12 / 20 / 50 / 5，错的三个都比规则严）。
- 持有人要求记住的原则：**「正确的应该是站在未来推算今天」**（已存 memory）。
- @bitfish「意愿是唯一的分水岭」帖：一半对（说和做之间有差距），另一半是幸存者偏差加不可证伪；对投资方向相反——更想要、更频繁交易，收益更差；NVDA 这笔来自太想要，不是不够想要。

## 三、估值、指数、历史回报

- **ANT 从 2036 年倒推**：现价全摊薄约 $2 万亿；要 10% 年化，2036 年需收入约 $1.27 万亿（23 倍、年增约 37%）。三档情景 −17% / −2% / +7% 年化。判决「不懂，过」不变。[`notes/2026-11-15-ai-frontends-valuation-anthropic-s1.md`](2026-11-15-ai-frontends-valuation-anthropic-s1.md) 补记 · `2314695`
- **指数**：ANT 预计纳入纳指 100（12/11 公布、约 12/18 生效，被动买入估计 $46–127 亿，二手）；标普 500 最早约 2027 年底。SPCX 已在纳指 100，标普最早 2027-06。标普纳入的被动买盘约为流通市值的 15–20%（凭记忆），指数效应近年已减弱。
- **年化回报（含股息，至 12/02）**：

| 期限 | QQQ | BRK-B | SPY |
|---|---|---|---|
| 1 年 | 7.6% | 13.7% | 9.6% |
| 5 年 | 12.0% | 15.6% | 11.5% |
| 10 年 | 19.9% | 13.7% | 14.7% |
| 25 年 | 12.7% | 10.6% | 9.7% |
| 最大回撤 | −83% | −54% | −55% |

  QQQ 从 2000-03 高点回本用了 14.9 年；同期每月定投最深 −51%，2009-07 后不再亏损。

## 四、后量子密码事件

- 详细记录：[`notes/2026-12-03-pqc-joint-statement.md`](2026-12-03-pqc-joint-statement.md)（`bef4bca` `59e9c2d` `8092d43`）。
- **结论：是两件互相隔离的事。** A：Anthropic 格密码论文（公开、理论、不威胁在用密钥）。B：AI 公司（复数）向政府披露的发现，细节未公开；Cloudflare CEO 称「完全不同的两件事」。B 是什么，未知；线索偏向 256 位椭圆曲线的经典攻击，低置信。
- 我的错：前两次把 A 和 B 写成一条因果链；给「加密货币不涉及」标了 HIGH。已更正。
- 「比破解 RSA-2048 更糟」可能指什么：椭圆曲线被削弱（用得更广、可回溯解密、不好补）；一类方法同时打到 RSA 和椭圆曲线；或是「AI 能按需产出密码分析」这种能力本身。也可能是说重了，那条帖子他自己删了。
- 券商是否不安全：不是。股票所有权记在账本上，密码学保护的是通信；动态验证码和密码哈希不在范围内。自托管加密货币不同，私钥就是所有权。
- 12/03 后续：比特币约 $52,400（CoinDesk，美东 7 点），一天跌一成多；以太坊约 $1,500–1,575。Ledger 一位高管称这是后量子行业制造恐慌。
- **持有人对外发布用的复盘图**（中英各一张，起因 / 经过 / 影响 / 应对 / 已知未知）：[`assets/2026-12-03/recap-zh.png`](assets/2026-12-03/recap-zh.png) · [`recap-en.png`](assets/2026-12-03/recap-en.png)，生成脚本 `build.py` 同目录。

## 五、马斯克「太空 AI 算力」

- 原话出自 **2026-02** 的访谈，不是新消息：五年内每年发射的太空算力超过地球累计总量，「每年几百吉瓦」；超过每年一太瓦「就得去月球」。转发帖里「燃料成为瓶颈」一句在原始报道中未找到。
- 粗算（每吨卫星 100 千瓦、星舰每次 100 吨）`[COMPUTED, MED-LOW]`：一太瓦 ≈ 每年 1,000 万吨上天 ≈ 10 万次发射（每天约 270 次）；甲烷约 1 亿吨/年（全球天然气产量约 3%），液氧约 3.6 亿吨/年。访谈中「100 吉瓦约需 1 万次发射」与此一致。
- 燃料资源够，卡的是液化厂、空分厂和发射场配套的建设速度；在那之前芯片、散热、发射频率先卡住。
- 燃料是不是周期股：天然气生产商是；工业气体公司（长期照付不议合同）不太是。「太空算力带动燃料股」量级上站不住。
- 比较落地的数字：SpaceX 卫星工厂目标 2027 年底达到每年 1 吉瓦；SPCX 财报给的是 2027 年新增约 10 吉瓦（地面）。

## 六、待办与日历

- [ ] **12/04**：NVDA 10-Q 出来后按财报读数口径核：法律程序附注（传票）、担保脚注、两家应收大户；再派 `probability-analyst` 重算三档。同日美国 11 月非农。
- [ ] 周复盘（逾期）：需要持有人提供账户里 NVDA、现金、BRK-B 的真实占比，以及 NVDA 买入日期、股数、成交价。
- [ ] 12/07 LLY 投资者日；12/8–9 FOMC；12/11 ANT 纳指 100 公布；12/15 ANT 锁定期；12/17 卢特尼克作证；12/18 指数生效；12/21 MRVL–Lumentum 反垄断等待期满。
- [ ] 后量子：等事件 B 的技术细节；约 12 月中联邦承包商合规规则（日期未核）。
- [ ] 每晚记录页：下一晚会问「还想买 ANT 吗」。

## 来源

各条来源见对应文件。本文件新增的二手来源：
- [Yahoo Finance：Nasdaq futures, Nvidia scandal, rate hike bets](https://finance.yahoo.com/markets/stocks/articles/u-stock-futures-fall-nvidia-005906420.html)
- [TradingKey：US Pre-Market，黄仁勋参议院作证](https://www.tradingkey.com/analysis/stocks/us-stocks/262333276-us-pre-market-trump-jensen-huang-nvidia-ai-chips-xau-wti-oil-gold-btc-eth-adp-tradingkey)
- [CoinDesk：Bitcoin price](https://www.coindesk.com/price/bitcoin)
- [CoinDesk：Is Bitcoin's math at risk](https://www.coindesk.com/tech/2026/12/03/u-s-says-ai-discoveries-affect-cryptography-in-use-is-bitcoin-s-math-at-risk)
- [Slashdot：Musk 太空算力预测（2026-02）](https://tech.slashdot.org/story/26/02/05/1949245)
- [Tom's Hardware：Musk on space AI compute](https://www.tomshardware.com/tech-industry/artificial-intelligence/spacex-ceo-elon-musk-says-ai-compute-in-space-will-be-the-lowest-cost-option-in-5-years-but-nvidias-jensen-huang-says-its-a-dream)
- [Tom's Hardware：SpaceX Gigasat factory](https://www.tomshardware.com/tech-industry/big-tech/spacex-unveils-11-million-square-foot-gigasat-factory-a-new-manufacturing-facility-for-space-based-data-centers-aims-for-1-gw-year-of-space-ai-compute-by-late-2027-from-its-satellites)
