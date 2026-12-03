# 2026-12-03 记录：八家公司后量子密码联合声明，以及它背后的事

> 起因：持有人 12-03 发来 Anthropic 官网截图（中文译文），要求记录并查影响。
> 来源等级：声明标题和日期核到 Anthropic 新闻页与 OpenAI 官网（一手）；国安局新闻稿和通告 PDF 抓取被拒（403），内容来自 Breaking Defense 转述（二手）；论文内容来自 Fortune 转述（二手），**没有读论文原文**。
> 利益冲突：这件事的起点是 Anthropic 的研究，本记录由 Anthropic 的模型撰写。

## 一、声明本身

| 项目 | 内容 |
|---|---|
| 日期 | 2026-12-02 |
| 签署方 | Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI、Oracle（八家） |
| 内容 | 支持美国政府的指引：各机构改用 NIST 后量子密码标准里的算法，并尽快加速迁移；八家正在帮助各机构和政府在整个互联网落实 |
| 没有的东西 | 截止日期、各家产品的迁移时间表、金额、技术方案 |
| 小出入 | 有报道称 Cloudflare 最初两条帖子把 SpaceX 列为第九家，Anthropic 和 OpenAI 的页面是八家（二手，未核） |

## 二、时间线（声明是最后一环，不是起点）

| 日期 | 事件 | 来源等级 |
|---|---|---|
| 11/16 | Anthropic 把结果先交给密码事件评审组（CIRG）部分成员 | 二手 |
| 约 11/23 起 | 「某前沿实验室破解 RSA-2048」的传言流传约一周，多指向 Anthropic | 二手 |
| 11/30（周一） | 马斯克回帖称「从几个人那里听说了」；路透报道 Anthropic 将就后量子加密发布公告。当日 NET +11.8%、PANW +10.1%、ANT +15.86% 收 $106.45 | NET 涨幅本机快照可复算（$296.79 → $331.75）；其余二手 |
| 11/30 或 12/01 夜 | Anthropic 发布四篇理论论文，称未发布的 Claude 模型参与。对象是**格密码**（ML-KEM、ML-DSA 的数学基础），**不是 RSA**。其中一篇给出一个量子算法，攻击格问题比已知方法快；Anthropic 自己说对真实密钥长度「仍然比现有方法慢得多」 | 二手；Fortune 写的是「12 月 1 日周一」，星期和日期对不上 |
| 12/01–12/02 | 国安局通告：国家安全系统的所有者、运营者、供应商「立即加速」向后量子密码迁移；未给新截止日期（原有：2027 年起新采购须符合 CNSA 2.0，2030 年前淘汰旧系统）。国安局、CISA、国家网络总监办公室另发声明：近期 AI 进展对现有密码「不构成即时且广泛的威胁」 | 二手 |
| 12/02 | 八家联合声明 | 一手 |

专家口径（二手）：Scott Aaronson 称这是密码分析的重大进展，但不是对现行加密的迫近威胁，且需要量子计算机；CIRG 称攻击规模是「星系级」，但预计会被改进；Steven Murdoch 指出若格算法被证明不安全，没有显而易见的替代品。

## 三、影响

**1. 最大的一条：被敦促迁移过去的标准，正是这批论文削弱了长期信心的那一类。** `[INFERRED, MED]`
NIST 的两个主力标准 ML-KEM、ML-DSA 都建在格上。政府和八家公司的说法是「加速迁到 NIST 标准」，论文的说法是「对结构化格的长期信心下降」。两句话同时成立的含义是：这次迁移可能不是最后一次，系统要做成可以再换算法的。这是推断，声明和通告里都没有这句话。

**2. 对现在的加密：没有即时影响。** `[KNOWN 二手, MED-HIGH]`
RSA 和椭圆曲线没有被这批论文触及；格攻击需要大规模量子计算机，且对真实参数比现有方法慢。11/30 的行情有一部分是建在「RSA 被破」这条未证实传言上的。

**3. 对 NET（观察中，见 [`tickers/NET.md`](../tickers/NET.md)）：论点的裂缝没有变。** `[INFERRED, MED]`
- 价格：11/27 收 $296.79 → 12/02 收 $329.98，三个交易日 +11.2% `[COMPUTED]`；涨幅几乎全在 11/30 一天，声明当天（12/02）是 −0.8%。
- 档案 11-11 写下的裂缝是：Cloudflare 的后量子加密默认免费开启，免费的东西怎么变成收入，Q3 的 8-K 和 10-Q 里零处提及。这份声明没有截止日期、没有金额，回答不了这个问题。
- 能回答它的只有两样：政府把迁移写成带日期的采购要求（联邦承包商规则，报道称约 12 月中出征求意见稿，未核），或者公司在 Q4 财报（约 2027-02）里单列后量子相关的合同。

**4. 对量子计算股：涨的逻辑和事实方向不一致。** `[INFERRED, MED]`
IONQ 11/27 收 $24.97 → 12/02 收 $28.79，+15.3% `[COMPUTED]`。论文说的是「有了大规模量子计算机之后，格问题比原先以为的弱一些」，它没有让量子计算机更早造出来。这是主题行情。

**5. 对 ANT：判决「不懂，过」不变。** `[INFERRED, MED]`
- 这件事展示的是能力（模型参与了前沿数学研究），不是收入。
- 它同时带来监管这一侧的变量：David Sacks 批评 Anthropic 提出的立法会波及小得多的模型，称之为监管俘获（二手）。方向不明。
- 11/30 的 +15.86% 是在传言阶段发生的。

**6. 对大市值签署方（GOOGL、MSFT、AMZN、AAPL、ORCL）：是成本项，量级不重要。** `[INFERRED, MED]`
有单一来源称 Cloudflare、Google、Microsoft 各自把完成迁移定在 2029 年，未见第二来源。

**7. 对半导体和 AI 资本开支这条主风险线：看不到传导。** `[INFERRED, MED]`
迁移主要是软件、固件和证书的更换。四大触发器读数不因此改变。

**8. 对加密货币（rule-lab 纸面账户的标的）：这批论文不涉及。** `[KNOWN, HIGH]`
比特币和以太坊的签名用的是椭圆曲线，怕的是 Shor 算法，那是早就知道的远期问题，和格无关。rule-lab 不因此改规则。

### 补记（12-03 下午）：Cloudflare CEO 的说法比公开论文走得更远，第 2、8 条的置信度下调

持有人发来 X 上的一串对话（12-03，一手，直接读的帖子）：

1. Cloudflare 官方帖发布联合声明，签署方写了九家（含 SpaceX），该帖标注「有新版本」。
2. Matthew Prince（Cloudflare CEO）转发并写：不要忽视、不要低估；「我们被通报了一些事」「是大事」「现在还不能给出全部细节」；把加密系统迁到后量子标准是紧迫的，「也许更该叫后 AI 标准」。
3. 有人问其他人什么时候能知道哪些系统受影响。Prince 答：**「假设所有用 RSA 或椭圆曲线密码的东西。」**
4. 有人问 Grok 比特币怎么样。Grok 答：比特币用 secp256k1 椭圆曲线签名，属于这个范围；官方评估是没有即时的广泛破解；具体风险仍是未来的量子计算机。
5. 再被追问，Grok 答：比特币现在没事，只有未来的量子计算机能破，目前安全。

**和本记录前文的出入**：前文按 Fortune 的转述写「RSA 和椭圆曲线没有被这批论文触及」。公开论文层面这句话仍成立；但 Prince 说的是被通报了未公开的内容，点名的恰恰是 RSA 和椭圆曲线，并用了「后 AI」这个词。

**说不通的地方（裂缝）**：RSA 和椭圆曲线怕量子计算机是 1994 年就知道的事（Shor 算法）。如果通报内容只是这个，就谈不上「大事」和「紧迫」。所以通报里有新东西，只是不知道是哪一种：
- (a) 用量子计算机破解 RSA/椭圆曲线所需的资源被大幅下调，时间表提前；
- (b) 不需要量子计算机的经典算法有了进展。

**我不知道是哪一种。** 官方三机构的口径（「不构成即时且广泛的威胁」）和 (a) 更相容，Prince 的「后 AI」措辞和 (b) 更相容。`[GUESS, LOW]`
Prince 是利益相关方：Cloudflare 卖的就是这次迁移，股价因此三天涨了一成多。Grok 的回答是在复述官方口径，它没有被通报，不是独立信息源。

**修订**：
- 第 2 条「对现在的加密没有即时影响」：从 MED-HIGH 降为 **MED**。依据只剩官方声明一条，而被通报的人措辞明显更重。
- 第 8 条「对加密货币：这批论文不涉及」：公开论文层面不变；但比特币和以太坊的签名正在 Prince 点名的范围里，未公开部分是否涉及，**未知**。原标的 `[KNOWN, HIGH]` 撤回，改为 `[KNOWN 仅就公开论文；整体 UNKNOWN]`。
- rule-lab 是纸面账户、不下真实订单，规则不因此改动。

## 四、可选动作

- **不动（默认）**：NET 继续观察，不建仓；ANT 判决不变。后果是如果后量子迁移真的变成带日期的强制采购，NET 这三天的涨幅之后还有一段，会错过。
- 想因为这条消息买 NET 或量子股：理由是价格词（「大事件，会涨」），且现金约 6%、AI 主题约 65%，四条硬线都破着，新增仓位没有资金来源。属于周复盘窗口的事。
- 不在选项里的：对 NET 卖 put（现金不足以担保）；追量子计算股。

## 五、之后看什么（带日期）

| 时间 | 看什么 | 意味着什么 |
|---|---|---|
| 约 12 月中 | 联邦承包商后量子合规规则的征求意见稿是否发布、有没有日期（日期未核） | 有日期 → 迁移从倡议变成采购 |
| 12/30 | 6 月行政令里的年底节点（各报道日期不一致，未核原文） | 同上 |
| 约 2027-02 | NET Q4 财报和 10-K 里是否出现后量子相关的收入或合同口径 | 出现 → 裂缝收窄；仍是零 → 这轮上涨是主题行情 |
| 不定 | CIRG 所说的「攻击会被改进」是否发生；NIST 是否调整参数或提前推非格算法 | 发生 → 第三节第 1 条从推断变成事实 |

## 六、深查（12-03 晚）：这是两件事，不是一件

> 本节推翻了第二节时间线的写法：前文把 Anthropic 论文、国安局通告、八家声明写成一条因果链。读了原文后，这条链不成立。
> 没读到的：国安局通告 PDF 和新闻稿原文（抓取 403；浏览器读取被中断）。通告内容来自 Valsorda、VentureBeat、The Record、Hacker News 读过原文的人的转述。

### 事件 A：Anthropic 的格论文（公开、可核对）

| 项目 | 内容 | 来源 |
|---|---|---|
| 披露 | 11/16 先交给 CIRG 部分成员；11/30 晚公开 | CIRG 评估原文 |
| 内容 | 四篇论文，主论文 283 页：针对模格问题（Module-LWE 等）的拟多项式时间**量子**算法 | GitHub 仓库 README 原文 |
| 实用性 | README 原话：结果是渐近的，对 ML-KEM、ML-DSA 的参数不实用。CIRG：即使 2^1000 次量子操作也远不够攻击最小参数 | 一手 |
| 经典攻击 | CIRG 原文：Anthropic 报告对主流格密码的经典攻击**没有**改进 | 一手 |
| RSA、椭圆曲线 | CIRG 评估和 README 都没有提到 | 一手 |
| 核实状态 | 132 条主定理有 Lean 4 形式化；CIRG 的文件叫「初步评估」，没有说已核实正确 | 一手 |

Scott Aaronson（博客原文）：密码分析的重大进展，不是迫近的危险，四条理由是要量子计算机、常数巨大、对秩指数依赖、这些系统不是单独使用的。他同时写：一年内有 AI 实验室找到可立即利用的密码攻击「按先验极有可能」；「分解在 P 内」是他听过但无法证实的传言，可能是传话走样，他自己给五五开。

### 事件 B：另一批未公开的披露（政府通告和八家声明针对的是这个）

- **国安局、CISA、国家网络总监办公室联合声明（12/02，CISA 页面原文）**：美国「SI 公司」（复数）披露了影响部分在用密码安全的发现；与这些公司磋商后评估为不构成「即时且广泛」的威胁；未点名公司、发现、算法；无截止日期。
- **国安局通告 PP-26-4956（12/02，7 页，二手）**：六项动作，无新截止日期。要求清点的算法包括 DSA、P-384/P-521 以外的椭圆曲线、EdDSA、已弃用的 DH 群、基于配对的密码；根证书核对用 RSA-3072 或 P-384，旧系统可保留 RSA-2048；接受混合密钥交换（此前国安局反对混合）；目标算法 ML-KEM-1024、ML-DSA-87。
- **Matthew Prince 的全部说法（12/02–12/03，X，多家媒体引文一致，其中「假设 RSA 或椭圆曲线」一条我直接读到了原帖）**：
  1. 「我们被通报了一些事。是大事。还不能给全部细节。」「后量子也许更该叫后 AI。」
  2. 被问「所以你们真把 RSA-2048 破解了？」答：「还有比那更糟的事情。」**此帖后被他删除。**
  3. 替换帖：最好的建议是照国安局指引迁移；「我们没有完蛋，研究者是负责任的，在任何潜在技术被公布之前我们还有时间」「但这不再是演习」。
  4. 被问哪些受影响：「假设所有用 RSA 或椭圆曲线密码的东西。」
  5. 被问 CIRG 是不是弄错了：**「完全是两件事。我们今天被通报的内容，和昨天公布的是隔离的。时机……很不巧。」**
  6. 对「狼来了」的批评：「我太同意了」「两个公告的时机不能更糟」。

### B 到底是什么：不知道。现有的线索和它们各自的毛病

| 线索 | 指向 | 毛病 |
|---|---|---|
| Filippo Valsorda（密码工程师，博客原文）读通告：点名清点 256 位曲线、却把 RSA-3072 和 P-384 当过渡方案 → 推断是**不需要量子计算机的经典攻击，对象是 256 位椭圆曲线**（P-256、X25519、Ed25519） | 经典攻击，256 位曲线 | 他自己说是匆忙写的、是字里行间的解读；Adam Back 反驳称那张椭圆曲线表是 2016 年的旧政策（P-384 以外的曲线在国安系统里早就不批准），不是新信息（二手，原文 403） |
| Prince：「比破解 RSA-2048 更糟」「假设 RSA 或椭圆曲线」「技术被公布之前还有时间」 | 存在尚未公布的攻击技术；范围是全部传统公钥密码 | 他不是密码学家，是卖迁移方案的公司的 CEO；最重的那条自己删了；「RSA 也算」与通告拿 RSA-3072 当过渡方案对不上 |
| 通告接受混合方案、要求「加速」 | 官方内部判断比公开措辞重 | 也可以只是事件 A 之后的常规提速 |
| 官方措辞「不构成即时且广泛的威胁」 | 不是马上能用的攻击 | 「即时」和「广泛」两个限定词都留了余地 |
| 「破解所需的量子资源大幅下调」 | 量子路线 | Hacker News 上有人称问过量子研究者，不是这个（匿名，弱） |
| 德国 BSI：RSA-2048 被破的传言未获证实 | RSA 没事 | 二手 |

**我的判断**：`[INFERRED, LOW-MED]` 最能同时解释通告内容和 Prince 措辞的是「对椭圆曲线离散对数有了经典算法上的进展，尚未公布，目前还不到能实际使用的程度」。之前补记里我在「量子资源下调」和「经典进展」之间没有偏向，现在偏向后者。这不是事实，是在几条都不干净的线索上做的推断，任何一条官方细节出来都可能推翻它。

### 对加密货币（修订第 8 条）

- 比特币用的 secp256k1、以太坊用的同一条曲线，都是 256 位椭圆曲线。如果 Valsorda 的读法对，它们正在受影响的那一类里。`[INFERRED, LOW-MED]`
- 公开信息里没有任何一方说比特币或以太坊的签名已被破解。
- 已知的结构性事实：公钥已经上链的地址（早期 P2PK、重复使用过的地址）直接暴露；从未花费过的哈希地址多一层保护，但花费时公钥会暴露。`[KNOWN, HIGH]`
- 行情（二手，各家时间点不同）：12/03 比特币跌约 4–5% 至约 $56,000–57,000，以太坊约 $1,568；同一天还有美联储可能加息 50 个基点的说法，两个因素分不开。
- rule-lab 是纸面账户，不改规则。

### 对各标的的修订

- **NET**：事件 B 如果属实，迁移的紧迫性是真的，比第三节写的强。但裂缝仍在：紧迫不等于收费，Cloudflare 的后量子加密是免费默认的。Prince 的发言不能当作独立证据，他是受益方。
- **ANT**：第三节第 5 条写的「展示的是能力」仍成立；事件 B 是谁的发现，未知，不能记到 Anthropic 头上。
- 其余不变。

## 来源

深查新增（一手）：
- [CISA：Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
- [CIRG：Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/)
- [Anthropic formal-math 仓库 lattices 目录](https://github.com/anthropics/formal-math/tree/main/lattices)
- [Scott Aaronson：Now It Can Be Told](https://scottaaronson.blog/?p=10405)
- [Filippo Valsorda：What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/)
- [Anthropic：Joint statement on transition to post-quantum cryptography](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
- [X 上 Prince 与 Grok 的对话串](https://x.com/grok/status/2128368445200715848)

深查新增（二手）：
- [The Record：Feds: AI firms disclosed 'recent discoveries' on cryptography](https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance)
- [VentureBeat：NSA cites AI discoveries in encryption warning](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers)
- [OfficeChai：Prince 发言汇总（含删帖与替换帖）](https://officechai.com/ai/there-are-things-worse-than-cracking-rsa-2048-dont-underestimate-us-government-guidance-to-move-to-post-quantum-cryptography-cloudflare-ceo-matthew-prince/)
- [Quantum Computing Report：Anthropic 论文技术摘要](https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/)
- [CoinDesk：研究者称比特币和以太坊不受格论文影响](https://www.coindesk.com/tech/2026/11/30/anthropic-s-claude-discovers-major-cryptography-breakthrough-but-researchers-say-bitcoin-and-ethereum-are-safe)
- [CoinDesk：比特币跌破 $57,000](https://www.coindesk.com/markets/2026/12/03/bitcoin-falls-under-usd58-000-as-50-basis-point-fed-hike-talk-resurfaces)
- [Hacker News 讨论串](https://news.ycombinator.com/item?id=50730738)
- [BeInCrypto：Adam Back 的反驳（未能读取，仅搜索摘要）](https://beincrypto.com/adam-back-nsa-advisory-bitcoin-quantum/)

一手：
- [Anthropic 新闻页（条目标题与日期）](https://www.anthropic.com/news)
- [OpenAI：Joint statement on transition to post-quantum cryptography](https://openai.com/index/joint-statement-post-quantum-cryptography/)
- 本机快照 `data/snapshots/2026-11-28.csv` 至 `2026-12-03.csv`（NET、IONQ 收盘价）

二手：
- [Fortune：After Musk's RSA rumor, Anthropic says unreleased Claude found a theoretical post-quantum attack](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [Breaking Defense：NSA urges 'immediate' shift to post-quantum encryption for National Security Systems](https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/)
- [Longbridge / Benzinga：Cloudflare Stock Moves Higher](https://longbridge.com/en/news/307248283)

未能读取（403）：
- [NSA 新闻稿](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
- [NSA 通告 PDF](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)
