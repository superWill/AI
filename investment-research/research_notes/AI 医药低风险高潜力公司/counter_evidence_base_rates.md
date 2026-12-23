# 「AI 会让医药生物大爆发」的反面证据与基率（截至 2026-12-23）

> 标注约定：[KNOWN] 训练记忆事实 / [COMPUTED] 自己算的 / [INFERRED] 推断 / [GUESS] 无依据；HIGH ≥80% · MED 50–80% · LOW 20–50%。
> 「(摘)」= 只看到搜索摘要、没打开原文；没有「(摘)」的带链接条目 = 打开过原文。「凭记忆未核」= 本次没有联网核对，一律放在各节 Gaps 里，不算已引用事实。
> 来源手数：一手 = 公司公告/监管文件/报告原文；二手 = 媒体或咨询公司转述；三手 = 转述的转述。
> 利益冲突声明：撰写本笔记的模型来自 Anthropic。第 7 节涉及 Anthropic 及其竞争对手（OpenAI、Google DeepMind/Isomorphic、NVIDIA）的言论，Anthropic 自己是「AI 加速医药」叙事的直接受益方，读者应把本笔记对这些言论的处理当作有利益关系的一方写的。
> 本笔记只陈列事实，不含买卖建议或目标价。

---

## 1. 基率：新药各阶段成功率，AI 分子与行业平均的比较，样本量

### Takeaway
AI 分子在一期的通过率确实高于行业基准（约 74–88% 对 52%），但二期（约 40–45%）的优势建立在已出结果的十到二十几个分子上，三期和获批的样本量是零。「AI 把成功率翻倍」目前是把一期、二期的小样本外推到从未被检验的三期。

### Cited Findings
- 行业基准：BIO / Informa / QLS 报告（2011–2020，9,704 个项目）给出一期到获批的总成功率 7.9%，低于上一版（2006–2015）的 9.6%；二期是最大关卡，只有 28.9% 进入下一阶段。[KNOWN+搜索确认] HIGH，一手报告、(摘) — [BIO 报告页](https://www.bio.org/clinical-development-success-rates-and-contributing-factors-2011-2020)
- 同一报告：用生物标志物筛选患者的项目成功率 15.9%，其余 7.6%；血液病 23.9%，心血管 4.8%，泌尿 3.6%；非肿瘤罕见病 17.0%。[KNOWN+搜索确认] HIGH，(摘) — [BIO 报告页](https://www.bio.org/clinical-development-success-rates-and-contributing-factors-2011-2020)
- 行业一期成功率基准 52%、二期 29%（Oliver Wyman 引 BIO 同一报告）。HIGH，二手 — [Oliver Wyman 2026-10-28](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)
- 2024 年 Drug Discovery Today 综述（Jayatunga 等，BCG 团队）：24 个 AI 发现的分子完成一期，21 个成功（约 80–90%）；10 个完成二期，4 个成功（约 40%）。作者自己写明二期样本有限、与历史行业平均相当。[KNOWN+搜索确认] HIGH，(摘) — [BCG 文章页](https://www.bcg.com/publications/2025/how-successful-are-ai-discovered-drugs-in-clinical-trials)
- 2026 年的一篇综述引用原作者的提醒：AI 发现的药在二期的失败水平与非 AI 药相近。MED，二手、(摘) — [PMC12908618](https://pmc.ncbi.nlm.nih.gov/articles/PMC12908618)
- 最新更新（Oliver Wyman，数据截至 2026-06，Citeline 数据库，追溯到 2016）：一期共 118 个项目，其中 66 个仍在进行；二期共 46 个，约一半仍在进行。按「进入下一阶段」算，一期 74%、二期 45%；按「完成该阶段」算，81% 和 55%。HIGH（数字是原文），二手 — [Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)
- 同一篇原文内部不一致：正文说一期 74%，但与行业比较时写的是 76%。原文自己写「二期结果的样本量明显有限」「仍处于初期」。HIGH — [Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)
- 同一篇的口径问题：它没有定义「AI 发现」，而是用「AI 原生生物科技公司」的管线当代理变量；没有报告任何三期结果、获批或具名失败。HIGH — [Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)
- AI 发现的分子只占临床管线的约 1–2%。MED，二手 — [Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)
- 正方最强证据（如实列出）：一期优势在两份独立口径的分析里都出现（2024 年 21/24，2026 年 74–81%），方向一致，样本从 24 个扩大到 118 个后没有消失。MED — [BCG](https://www.bcg.com/publications/2025/how-successful-are-ai-discovered-drugs-in-clinical-trials)；[Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)

### Inferences
- [COMPUTED] HIGH：Oliver Wyman 的二期 46 个项目里约一半未出结果，已出结果的约 23 个；45% 对应大约 10 个成功。这个量级下，45% 与行业 29% 的差距在统计上不稳。
- [COMPUTED] MED：BIO 四段相乘 52.0% × 28.9% × 57.8% × 90.6% ≈ 7.9%（后两段数字凭记忆，乘积与报告总数吻合）。如果把一期换成 74–80%、二期换成 40–45%，三期和申报段保持行业水平，得到约 17%。也就是说「成功率从 8% 翻到 16%」这类说法（见第 7 节）隐含的假设是：三期成功率不比行业差。这一段目前没有任何 AI 分子的数据。
- [INFERRED] MED：一期主要检验安全性和药代，AI 在分子性质优化上的优势落在这里是合理的；二期检验的是靶点生物学对不对，这正是原作者说「与非 AI 药相近」的地方。一期优势不能直接换算成获批数量。
- [INFERRED] MED：两份分析都有选择偏差的可能——「AI 原生公司」自己决定哪些分子进临床、哪些悄悄停掉；Oliver Wyman 没有列具名失败。

### Gaps
- Jayatunga 等没有发布正式的后续更新（未查到）；2026 年的数字来自不同机构、不同口径，不能直接接在 2024 年数字后面当时间序列。
- BIO 报告的三期（约 57.8%）与申报段（约 90.6%）成功率：凭记忆未核。
- 没有找到按「AI 找靶点 / AI 设计分子 / AI 只做筛选」分层的成功率。
- 没有找到 AI 分子的三期成功率（样本为零或接近零）。

---

## 2. 截至 2026-12，有没有 AI 药获 FDA 批准或读出阳性三期？定义争议

### Takeaway
没有查到任何公认的「AI 设计」药获 FDA 批准。最接近的是武田的 zasocitinib（三期阳性、FDA 决定日在 2027 年一季度），但发现它的公司自己的研发负责人说「AI 设计」这个叫法不准确；靶点和分子都由 AI 给出的 rentosertib 在 2026-09 才给三期第一例患者用药。

### Cited Findings
- Zasocitinib（TAK-279，TYK2 抑制剂，银屑病）：FDA 于 2026-09-14 受理新药申请并给予优先审评，目标决定日在 2027 年一季度；武田原文称该药尚未获任何监管机构批准。HIGH，一手、(摘) — [武田新闻稿](https://www.takeda.com/newsroom/newsreleases/2026/fda-priority-review-zasocitinib-psoriasis/)；[Business Wire](https://www.businesswire.com/news/home/20260914748441/en)
- 更具体的日期：一家行业媒体写的是 2027 年 3 月中旬。MED，二手、(摘) — [pharmaphorum](https://pharmaphorum.com/news/fda-decide-takedas-psoriasis-blockbuster-hope-q1)
- 定义争议的一手引语：Nimbus 研发总裁 Peter Tummino 说「对一个 2020 年就确定的分子，我不会用这个词」「我确实认为有一些夸大」。实际用的是基于物理的自由能微扰计算（评估了 1.3 万多个化合物）加机器学习预测吸收代谢性质；他还说 Nimbus 并没有「因为 AI 解决了问题就放弃计算化学」。HIGH — [PharmaVoice 2026-09-25](https://www.pharmavoice.com/news/nimbus-takeda-zasocitinib-ai-drug-discovery/831289/)
- 同一篇：计算方法帮助在三个月内得到最终化合物，研究人员估计传统实验做同样数量的化合物要五年以上；武田 2022 年以 40 亿美元首付加最高 20 亿美元里程碑买下；三期头对头试验中胜过百时美施贵宝的 Sotyktu（文章未给数字）。HIGH — [PharmaVoice](https://www.pharmavoice.com/news/nimbus-takeda-zasocitinib-ai-drug-discovery/831289/)
- Rentosertib（英矽智能，特发性肺纤维化，靶点由 AI 选出、分子由 AI 设计）：2026-09 宣布三期试验 GENESIS-IPF-3 第一例患者给药；此前二期 a 的肺功能改善被一家来源称为探索性信号而非确证疗效。MED，二手博客类来源、(摘) — [IntuitionLabs](https://intuitionlabs.ai/articles/ai-discovered-drugs-clinical-trials-2026)
- 一家 2026 年中的追踪称没有完全由 AI 设计的药获 FDA 批准；另一家指出 FDA 的批准记录并不按「发现过程是否用了 AI」分类，所以「第一个」取决于做统计的人怎么定义。MED，二手、(摘) — [IntuitionLabs](https://intuitionlabs.ai/articles/ai-drug-discovery-fda-approvals)
- 一篇 2026-11 的报道写：截至 2026 年没有 AI 设计的药实现全面临床应用。LOW-MED，二手 — [Free Press Journal](https://www.freepressjournal.in/world/ai-to-end-cancer-alzheimers-heart-disease-big-techs-promise-meets-pharma-scepticism)
- Isomorphic Labs（DeepMind 分拆）：Hassabis 2026-01-20 在达沃斯说预计 2026 年底前开始第一批临床试验；他前一年说的是 2025 年底。路透把这描述为推迟（文中没有他的直接引语，是记者转述）。HIGH，二手 — [路透，经 Investing.com](https://www.investing.com/news/stock-market-news/googlebacked-ai-drug-discovery-startup-isomorphic-labs-delays-clinical-trial-timeline-4456134)
- 截至本次搜索，没有找到 Isomorphic 已给第一例患者用药的公告（搜索结果只到 2025 年中的预告）。MED（未找到不等于没发生）、(摘) — [Clinical Trials Arena](https://www.clinicaltrialsarena.com/news/isomorphic-labs-prepares-trials-ai-designed-drugs/)
- 失败与退场样本：Recursion 2025-05 砍掉 REC-994（脑海绵状血管畸形，二期达到安全性终点但未显示有意义的临床获益）、REC-2282，并搁置 REC-3964；剩下的六个项目没有一个在后期试验。MED，二手、(摘) — [Fierce Biotech](https://www.fiercebiotech.com/biotech/several-months-after-exscientia-merge-ai-outfit-recursion-reworks-pipeline)；[Pharmaceutical Technology](https://www.pharmaceutical-technology.com/news/recursion-axes-drug-programmes/)
- BenevolentAI：2024-12 宣布战略重组并评估退市，A 类股最后交易日为 2025-03-12，通过并入 Osaka Holdings 从阿姆斯特丹泛欧交易所退市。HIGH，一手公告、(摘) — [Business Wire](https://www.businesswire.com/news/home/20250312584164/en)

### Inferences
- [INFERRED] HIGH：「第一个 AI 药」至少有三种口径，答案各不相同。（1）AI 找靶点 + AI 设计分子：rentosertib，三期刚开始，最早读出在数年之后。（2）计算化学辅助优化分子：zasocitinib，可能在 2027 年一季度成为营销上的「第一个」，但它依赖的主要是物理模拟，分子定型于 2020 年，早于生成式模型。（3）AI 只做筛选或老药新用：定义再放宽，早已有先例，但不支持「AI 带来新生产力」的说法。
- [INFERRED] MED：如果 zasocitinib 在 2027 年一季度获批，媒体标题很可能写「首个 AI 设计药获批」。按发现者本人的说法，这个标题是夸大的；它证明的是计算化学有用，这件事行业已经做了二十多年。
- [INFERRED] MED：Isomorphic 的时间表已推迟一次（2025 年底 → 2026 年底），而它是「AI 设计药」叙事里资源最强的一家。

### Gaps
- 2026-09 之后 zasocitinib 审评有没有新进展：未查到。
- Isomorphic 在 2026-12 是否已启动临床：未查到确认或否认的公告。
- Rentosertib 二期 a 的具体数字（发表于 Nature Medicine，2025）：凭记忆未核，不写入。
- Exscientia 自己的临床终止项目清单：未查到。
- 没有找到截至 2026-12 的「AI 药二期失败」完整名单。

---

## 3. AI 解决的是哪一段：临床前占多少，临床能缩短多少，Eroom 定律

### Takeaway
成本和时间的大头在临床，AI 目前有可核对证据的加速集中在临床前；临床段的「节省」数字几乎全是厂商声明、问卷或模型估算。德勤 2026 年的结论是 AI 尚未在规模上降低研发成本，单个资产成本反而涨了 20%。

### Cited Findings
- 德勤 2026 年报告（前 20 大药企）：从发现到上市的平均成本 2025 年升 20% 至 26.71 亿美元（含失败项目成本）；20 家里 17 家研发支出增加，后期管线却缩小 4.6%。HIGH，一手报告、(摘) — [德勤 PDF](https://www.deloitte.com/content/dam/assets-shared/docs/industries/life-sciences-health-care/2026/measuring-the-return-from-pharmaceutical-innovation.pdf)
- 同一报告：后期管线内部收益率 7.0%，为 2014 年以来最高、连续第三年上升；但剔除 GLP-1/GIP 类药物后只有 2.9%（2024 年为 3.8%）。HIGH、(摘) — [德勤英国新闻稿](https://www.deloitte.com/uk/en/about/press-room/weight-loss-drugs-boom-drives-pharma-r-and-d-returns)；[Drug Discovery Trends](https://www.drugdiscoverytrends.com/deloitte-report-showed-pharma-returns-rising-to-7-glp-1s-did-most-of-the-work/)
- 同一报告：AI 尚未在规模上削减开发成本，药企按职能逐个做试点期间可能还在增加成本。MED，(摘) — [德勤 PDF](https://www.deloitte.com/content/dam/assets-shared/docs/industries/life-sciences-health-care/2026/measuring-the-return-from-pharmaceutical-innovation.pdf)
- 从首次人体给药到获批平均 7.8 年，约 90% 失败。MED，二手 — [Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)
- AI 投入规模：2024 年 120 亿美元，2025 年 430 亿美元，2026 年上半年 460 亿美元（原文口径为「AI 投资」，未在此核对定义）。MED，二手 — [Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)
- Eroom 定律：一篇咨询公司文章称「每十亿美元研发支出获批的新药数自 1950 年代以来每九年减半，这一趋势持续到 2024 年」，同时认为可能出现拐点（是展望，不是测量）。LOW-MED，二手、(摘) — [Capgemini](https://www.capgemini.com/be-en/insights/expert-perspectives/unlocking-system-wide-productivity-gains-in-rd/)
- 临床段加速的可查数字，按证据强度从高到低：
  - 塔夫茨药物开发研究中心（2026-08）：模型估算一个 AI 代理可让后期肿瘤药开发缩短约 10 周、直接运营成本最多省 560 万美元。这是针对单一厂商（Medable）产品的模型估算，不是已完成试验的实测。MED，二手、(摘) — [Axios 2026-08-12](https://axios.com/2026/08/12/ai-clinical-trials-cost-savings)
  - 麦肯锡：试点分析称每个资产平均压缩约 6 个月，入组提升 10–20%，生成式 AI 通过选点和决策支持可加速 12 个月以上（发布年份未核）。LOW-MED，咨询公司自述、(摘) — [McKinsey](https://mckinsey.com/industries/life-sciences/our-insights/unlocking-peak-operational-performance-in-clinical-development-with-artificial-intelligence)
  - Medidata 2026-05 问卷：使用 AI 超过 18 个月的受访者中 72.9% 自报试验周期缩短。自报问卷，不是测量。LOW、(摘) — [Applied Clinical Trials](https://appliedclinicaltrialsonline.com/view/medidata-report-ai-adopters-clinical-trial-timelines)
  - ConcertAI 2026-02：声称平台可把总周期缩短 10–20 个月。厂商声明，无公开方法。LOW、(摘) — [HLTH](https://hlth.com/insights/news/concertai-launches-agentic-ai-to-accelerate-clinical-trials-2026-02-03)
  - 诺和诺德用 Claude 把临床研究文档从 10 周以上缩到 10 分钟。公司与供应商联合宣传口径，供应商是 Anthropic（本笔记作者模型的开发方）。LOW-MED、(摘) — [R&D World](https://www.rdworldonline.com/anthropic-unveils-claude-for-life-sciences-which-reportedly-outperforms-humans-at-lab-protocol-tasks-and-slashes-pharma-documentation-time/)
- 正方最强证据：zasocitinib 的先导优化三个月完成，对比估计的五年以上。HIGH（引语为原文），但「五年」是当事人估计的反事实 — [PharmaVoice](https://www.pharmavoice.com/news/nimbus-takeda-zasocitinib-ai-drug-discovery/831289/)

### Inferences
- [COMPUTED] MED：塔夫茨估算的 10 周，相对 7.8 年（约 406 周）的临床到获批周期是约 2.5%；560 万美元相对 26.71 亿美元的单资产成本是约 0.2%。这是目前查到的最独立的临床段数字。
- [INFERRED] MED：文档从 10 周到 10 分钟是真的效率提升，但文档撰写不在试验的关键路径上——患者入组速度、随访时长、终点事件累积由生物学和统计学决定，不由写作速度决定。
- [INFERRED] MED：德勤的两组数字放在一起是反方的核心论据：行业在 AI 投入暴增的同一年，单资产成本上升 20%、剔除一类药后回报率下降。至少到 2025 年，AI 没有出现在行业总量数字里。
- [INFERRED, post-hoc] LOW：有人会说成本上升正是因为 AI 投入前置、回报滞后。这个解释事前不可证伪，记为容纳而非预测。

### Gaps
- 临床前与临床各占研发成本、时间的比例：本次未查到可引用的最新来源。凭记忆未核：DiMasi 等 2016 年估算每个获批药的资本化成本约 25.6 亿美元，其中临床前约 11 亿（约四成，因为资本化把早期支出的时间成本放大），按现金支出算临床前约三成；行业协会成员调查里，人体试验前的研究约占年度研发支出的六分之一，一到三期合计约一半。这些数字需要核对后才能用。
- Eroom 定律的原始论文（Scannell 等，2012）与 2020 年有人提出「2010 年后趋势反转」的论文：凭记忆未核；本次没有找到 2025–2026 年的定量更新。
- 麦肯锡文章的发布年份未核。
- 没有找到任何对已完成试验做的、独立的、回顾性的「AI 省了几个月」测量。

---

## 4. 历史类比：基因组学泡沫、组合化学、高通量筛选

### Takeaway
2000 年基因组学泡沫的模式是：技术是真的，融资窗口大开，卖数据的公司被迫转型做药，股价先于成果崩塌。本次搜索能确认的是泡沫期的融资规模和崩塌幅度；十年后各公司的结局大多只能凭记忆，需要补核。

### Cited Findings
- 2000 年生物科技行业通过股票发行融资约 320 亿美元。MED，二手（Nature 系期刊分析）、(摘) — [Nature Biotechnology](https://www.nature.com/articles/nbt0401_301)
- Celera 在 2000 年 3 月市盈率超过 1,000，市值接近 200 亿美元。MED，二手、(摘) — [PMC1371035](https://pmc.ncbi.nlm.nih.gov/articles/PMC1371035)
- 泡沫在 2000 年 3 月初破裂，克林顿与布莱尔关于基因组数据公开的联合声明后跌势加速。MED、(摘) — [Nature](https://www.nature.com/articles/35016228.pdf)
- Incyte 股价从前一年 11 月的 19.11 美元跌到 2002 年底的 5.24 美元；它原本卖基因组数据库，后来宣布转做自己的药。MED，二手、(摘) — [CNN Money 2002-11-13](https://money.cnn.com/2002/11/13/commentary/bottomline/lashinsky/index.htm)
- 2003 年的报道标题即「基因组革命的光环褪成药物发现的苦工」；Human Genome Sciences 和 Millennium 被视为较早从卖数据转向做药的幸存者。MED、(摘) — [The Daily Record 2003-01-24](https://thedailyrecord.com/2003/01/24/glamour-of-genomics-revolution-fades-into-grind-of-drug-discovery/)
- 2010 年 MIT Technology Review 以「人类基因组计划的兴衰」为题回顾十年后的医学产出。MED（只确认标题与存在）、(摘) — [MIT Technology Review 2010-03-17](https://www.technologyreview.com/2010/03/17/27866/the-rise-and-fall-of-the-human-genome-project/)

### Inferences
- [INFERRED] MED：与今天的相似点有三处。一是「卖数据/卖平台」的公司最终被逼去做药（今天的 AI 药企也从平台授权转向自有管线，Recursion 砍管线即一例）。二是技术确实成了行业基础设施，但价值没有留在首批上市公司手里。三是融资窗口与股价见顶早于临床结果若干年。
- [INFERRED] LOW：不同点是今天的 AI 工具由现金充裕的大公司（谷歌、礼来、英伟达）出资，而不是靠二级市场融资的小公司，融资断流的传导路径不同。
- [INFERRED, post-hoc] LOW：历史类比能容纳「AI 药也会让早期投资者亏钱」，但不能预测它；每一轮也都有幸存者。

### Gaps
- 以下全部凭记忆未核，不能当已引用事实用：
  - Human Genome Sciences 于 2012 年被葛兰素史克以每股约 14 美元、总额约 30 多亿美元收购，远低于 2000 年高点；其首个获批药（治疗红斑狼疮的 Benlysta）在 2011 年，即泡沫后约 11 年。
  - Millennium 于 2008 年被武田以约 88 亿美元收购，价值主要来自外购的骨髓瘤药 Velcade，不是基因组平台。
  - Celera 于 2011 年被 Quest Diagnostics 以每股约 8 美元收购，对比 2000 年高点两百多美元。
  - Incyte 存活，首个获批药 Jakafi 在 2011 年。
  - 组合化学与高通量筛选：1990 年代承诺用海量化合物库提高产出；常被引用的说法是组合化学库直接贡献的获批新分子极少（常举索拉非尼为例），而同期新药获批数在 2000 年代走低；相关上市公司（如 Pharmacopeia、ArQule、Affymax 等）多数被低价收购或转型。
- 没有找到一份把这三轮技术浪潮的「承诺 vs 十年后产出 vs 股价」并排量化的来源。

---

## 5. 行业结构性风险（2026 年）

### Takeaway
2026 年的实际情况比「生物科技融资很差」的印象复杂：指数和 IPO 在上半年大幅回暖，风险集中在政策的不确定延续（最惠国协议三年后怎么办、国会换届）、FDA 管理层反复更替、中国资产占大药企引进交易的一半左右，以及 2026–2032 年约 5,000 亿美元销售额面临专利到期。

### Cited Findings
**药价与关税**
- 最惠国定价协议：辉瑞 2025-09-30 第一个签，换取 232 条款关税豁免；收到 2025-07 定价信的 17 家药企到 2026-04 底全部签完；2026-08-31 白宫又宣布与 9 家中型药企（含 Alcon、安斯泰来、百济神州、梯瓦）签约。HIGH，一手、(摘) — [白宫情况说明 2026-08](https://www.whitehouse.gov/fact-sheets/2026/08/fact-sheet-president-donald-j-trump-announces-deal-with-nine-additional-pharmaceutical-manufacturers-to-lower-drug-prices-for-americans/)；[Fierce Pharma](https://www.fiercepharma.com/pharma/white-house-unveils-next-round-mfn-pricing-deals-9-midsized-drugmakers)
- 关税：2026-04-02 总统依据 232 条款对专利药及其原料加征关税，最高 100%，对附件所列 17 家大药企自 2026-07-31 生效；签了最惠国和回流协议的公司享受 0% 关税至 2029-01-20。HIGH，一手、(摘) — [白宫情况说明 2026-04](https://whitehouse.gov/fact-sheets/2026/04/fact-sheet-president-donald-j-trump-bolsters-national-security-and-strengthens-u-s-supply-chains-by-imposing-tariffs-on-patented-pharmaceutical-products)
- 2026-12 的行业评论：这些协议在国会控制权变化下面临新的审视，2027 年最惠国政策走向不明；法律分析指出三年期满后怎么办仍是未决问题。MED，二手、(摘) — [Pharmaceutical Executive 2026-12](https://www.pharmexec.com/view/deals-made-questions-unanswered)；[Health Affairs Forefront](https://www.healthaffairs.org/content/forefront/trump-administration-s-deals-pharma-policy-progress-political-theater)
- 《通胀削减法案》谈判：第三轮 2026-01-27 选出 15 个药，首次包含 B 部分（医生给药）药物，并首次对一个已谈过的药重新谈判；2026-11 公布其中 13 个药的 2028 年价格（Xeljanz 和 Xolair 因仿制药/生物类似药上市而退出）；第二轮价格 2027-01-01 生效。HIGH，一手+二手、(摘) — [CMS 新闻稿](https://www.cms.gov/newsroom/press-releases/cms-announces-selection-drugs-third-cycle-medicare-drug-price-negotiation-program-including-first)；[AJMC 2026-11-24](https://www.ajmc.com/view/cms-sets-negotiated-prices-for-13-more-medicare-drugs-for-2028)；[KFF](https://www.kff.org/medicare/issue-brief/key-facts-about-medicare-drug-price-negotiation/)

**FDA 人事与审批节奏**
- 局长 Makary 和代理药品审评中心主任 Høeg 在 2026-05 中旬双双离任，此后又有一连串人事变动；2026 年末一篇报道称局长职位再次悬而未决。MED-HIGH，二手、(摘) — [Pharmaceutical Executive 2026-05-18](https://www.pharmexec.com/view/fda-leadership-overhaul-commissioner-makary-departure-report)；[Skadden 2026-06](https://www.skadden.com/insights/publications/2026/06/insights-june-2026/fda-leadership-upheaval)；[BioPharma Dive](https://www.biopharmadive.com/news/biotech-charts-fda-leadership-changes-pd1-vegf-stocks/876410/)
- 反方的反证（审批并没有垮）：2026 年上半年新药获批 26 个，高于 2025 年同期的 19 个；但新药申请被拒 8 个（上年同期 6 个），总决定数 79 个（上年同期 85 个）。2025 全年获批 53 个，几乎全部按期。MED，媒体自己的统计、(摘) — [BioSpace](https://biospace.com/fda/despite-chaos-and-churn-fda-decisions-hold-mostly-steady-in-h1-2026)；[The FDA Group](https://insider.thefdagroup.com/p/fda-drug-reviews-held-steady-in-2025)
- 相互矛盾的数据：RBC 的分析称错过法定审评期限的比例升到 11%，此前平均 4%（所指季度的年份在摘要里不清楚）；Jefferies 则称 FDA 仍按期行动。LOW-MED，三手、(摘) — [Becker's](https://www.beckershospitalreview.com/pharmacy/fda-drug-delays-rise-in-q3-5-things-to-know)（原文返回 403，未打开）

**融资环境**
- 摩根大通 2026 年 10 月报告：XBI 年初至今涨 29.6%（同期纳斯达克 14.7%、标普 10.9%）；但三季度下跌不到 1%，全年涨幅主要来自上半年。HIGH（转述准确），二手 — [BioSpace 2026-10-26](https://biospace.com/business/biotech-ipos-raise-7-5b-as-sectors-performance-rally-flattens)
- IPO：前三季度 22 宗、合计 75 亿美元（摩根大通口径）；BioSpace 自己统计到 10-26 至少 31 家；2025 全年只有 8 宗。HIGH，二手 — [BioSpace](https://biospace.com/business/biotech-ipos-raise-7-5b-as-sectors-performance-rally-flattens)
- 来源冲突：BioSpace 称 Parabilis 夏季的 6.7 亿美元是史上最大生物科技 IPO；另一条搜索摘要称 Kailera 4 月的 6.25 亿美元打破 Moderna 2018 年纪录、且不到两个月就被超过。两者时间顺序可以自洽，但本次未逐一核对。MED — [BioSpace](https://biospace.com/business/biotech-ipos-raise-7-5b-as-sectors-performance-rally-flattens)；[BioSpace 上半年](https://biospace.com/business/biotech-ipos-surge-in-h1-2026-shattering-records-and-doubling-last-years-total)(摘)
- 一家基金的说法：并购是这轮复苏的主要资金来源。LOW-MED，发言者是生物科技基金，有持仓利益、(摘) — [RTW](https://www.rtwfunds.com/thought-leadership/biotech-recovery-2026/)

**中国授权出海**
- 首付不低于 5,000 万美元的全球大药企授权交易中，中国来源资产占比：2023 年 18%，2025 年 39%，2026 年截至 9 月 51%。MED，搜索摘要未逐条对应到具体原文、(摘) — 候选来源 [Contrary Research](https://research.contrary.com/cutting-edges/2026/big-pharma-licensing-growing-share-drug-candidates-china)；[路透分析，经 Yahoo](https://finance.yahoo.com/news/analysis-china-biotech-licensing-boom-092338804.html)
- Jefferies：2025 年行业授权支出约三分之一用于中国来源的药。MED，三手、(摘) — [Fierce Pharma](https://www.fiercepharma.com/biotech/china-biotechs-reshaping-us-biopharma-outlicensing-deals-rise-11-jefferies-report)
- 中国跨境授权交易数从 2022 年 42 宗升到 2025 年 93 宗（Evaluate 口径）；平均首付从 2025 年 1.23 亿美元升到 2026 年初 1.67 亿美元。MED、(摘) — [路透分析，经 Yahoo](https://finance.yahoo.com/news/analysis-china-biotech-licensing-boom-092338804.html)；[Fierce Pharma](https://www.fiercepharma.com/biotech/analyst-china-no-longer-bargain-basement-biotech-acquisitions)
- 彭博数据（经转述）：到一季度，中国公司占全球 10 亿美元以上授权交易的 55%。LOW-MED，三手、(摘) — [eMarketer](https://www.emarketer.com/content/pharma-giants-press-china-deals-us-edge-narrows)
- 口径警告：51%、55%、三分之一、28%（另一分析对 2024 年的估计）用的分母各不相同（宗数、首付、总额、门槛以上交易），不能互相替换。HIGH。

**专利悬崖**
- Evaluate 口径：2026–2032 年全球有超过 5,000 亿美元处方药销售额面临仿制竞争；单年峰值在 2031 年，约 1,580 亿美元；2028 年单年约 990 亿美元。MED，二手、(摘) — [PharmaVoice](https://www.pharmavoice.com/news/pharma-patent-cliff-merck-abbvie-dealmaking/832438/)
- 另两个口径：2026–2030 年超过 3,000 亿美元；2028–2032 年约 4,400 亿美元。MED — [DelveInsight](https://www.delveinsight.com/blog/companies-exposed-to-patent-cliff)(摘)；[Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html)
- Keytruda 2025 年销售额 316.8 亿美元，占默沙东全年销售额的 48.7%；美国专利到期时间各来源不一（2028-12 或延至 2029-11）。MED，单一二手来源、(摘) — [DelveInsight](https://www.delveinsight.com/blog/companies-exposed-to-patent-cliff)

### Inferences
- [INFERRED] MED：专利悬崖和中国资产是同一件事的两面。大药企需要补收入缺口，补法是买现成的临床阶段资产，而这类资产现在一半左右来自中国。这笔钱流向中国生物科技和并购标的，不流向「AI 发现平台」。
- [INFERRED] MED：2026 年融资环境的风险形态不是「没钱」，而是「上半年已经涨过一轮、IPO 窗口大开」。历史上 IPO 数量激增本身是供给信号（对照第 4 节 2000 年的 320 亿美元融资）。
- [INFERRED] MED：最惠国协议把关税豁免和定价让步绑在一起，有效期与本届政府任期绑定（至 2029-01-20）。对任何十年期的药物回报测算，这是一个有明确日期的悬崖。
- [INFERRED] LOW：FDA 在人事动荡下获批数没降，但拒绝数上升；对依赖单一产品的小公司，这比平均数更重要。样本太小（8 对 6），不能下结论。

### Gaps
- XBI 截至 2026-12 的年内表现：未查到，最新数字停在 10 月的摩根大通报告。
- 2026 年增发、风险投资、反向并购的金额：未查到。
- 2026 全年新药获批数、全年错过审评期限的比例：未查到。
- RBC 的 11% 对应哪个季度：摘要不清，原文打不开。
- 《通胀削减法案》里小分子 9 年、生物药 13 年的差别待遇有没有修改：本次未查。
- 「中国占 51%」的原始出处未逐条核对。

---

## 6. 「卖铲子更安全」的反证

### Takeaway
工具公司在 2023 年经历过一次与药企研发景气无关的自身库存周期（赛默飞相关业务一年跌 26%），2026 年的增长指引只有低到中个位数；算力卖方没有披露生命科学收入，能找到的唯一数字是一个 10 亿美元的预期，占英伟达年收入不到 0.5%。「AI 减少湿实验需求」目前没有查到实证，只有监管方向。

### Cited Findings
- 去库存周期：赛默飞的生命科学解决方案部门全年销售额从 2022 年 135 亿美元降到 99 亿美元（−26%）；赛多利斯生物工艺部门销售额同比降 19.5%；丹纳赫当时预计生物工艺基础业务核心收入下降 10%。MED-HIGH，二手、(摘) — [BioProcess International](https://bioprocessintl.com/upstream-downstream-processing/normalization-drags-on-but-bioprocess-vendors-expect-recovery-in-2024)
- 赛多利斯 2024 年年报：把下滑归因于疫情后客户去库存「持续时间远超预期」、客户投资意愿弱、中国需求疲软。MED、(摘) — [Pharma Manufacturing](https://www.pharmamanufacturing.com/industry-news/news/55268670/sartorius-says-2024-was-challenging-for-life-science-industry-but-weakness-in-demand-is-ending)
- 2026 年的增长水平：赛默飞全年有机增长指引 3–4%，一季度有机增长 1%；丹纳赫全年核心收入指引 3–6%，二季度收入同比约 +6%。MED、(摘) — [Motley Fool 电话会记录](https://www.fool.com/earnings/call-transcripts/2026/04/23/thermo-fisher-tmo-q1-2026-earnings-transcript/)；[GenomeWeb](https://www.genomeweb.com/node/652416)；[GenomeWeb](https://www.genomeweb.com/node/655806)
- 学术和政府端：赛默飞的指引假设学术与政府需求与 2025 年相近，管理层说美国国立卫生研究院经费改善只算额外利好；丹纳赫 2025 年末耗材收入因学术和早期生物科技资金压力下降。MED、(摘) — [GenomeWeb](https://www.genomeweb.com/node/648701)；[Motley Fool](https://www.fool.com/earnings/call-transcripts/2026/01/28/danaher-dhr-q4-2025-earnings-call-transcript/)
- 正方证据（复苏是真的）：丹纳赫 2026 年一季度设备订单同比增长超过 30%，是近两年来第一个订单正增长的季度。MED，二手、(摘) — [Lab Manager](https://www.labmanager.com/what-danaher-s-q1-2026-earnings-mean-for-lab-managers-bioprocessing-turns-a-corner-new-diagnostics-tools-arrive-and-ai-takes-center-stage-35279)
- 监管方向：FDA 的最终规则将在 2027-02-04 生效，把法规里的「动物试验」措辞换成「非临床研究」等更宽的说法；FDA 明确这不禁止也不取消动物试验。路线图把 AI 毒性模型、器官芯片、细胞实验列为替代手段。HIGH，一手+二手、(摘) — [RAPS 2026-09-21](https://www.raps.org/resource/fda-to-remove-animal-testing-terminology-from-its-regulations.html)；[FDA](https://www.fda.gov/news-events/press-announcements/fda-achieves-year-1-goals-reducing-animal-testing-drug-development)
- 算力卖方：英伟达 2026 财年收入 2,159 亿美元，同比 +65%，没有单列医疗或生命科学收入。HIGH，一手、(摘) — [英伟达财报新闻稿](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026)
- 能找到的唯一数字：一位卖方分析师在摩根大通医疗大会上提到，预期英伟达医疗业务到 2026 财年达到约 10 亿美元年化经常性收入。这是预期，不是实际披露。LOW-MED，三手、(摘) — [Benzinga](https://benzinga.com/z/42974082)
- 礼来的「AI 工厂」规模：1,016 块英伟达 Blackwell Ultra GPU，2026-02-26 启用，四个月装完，被称为生物制药行业最强。HIGH，一手（英伟达博客）、(摘) — [NVIDIA 博客](https://blogs.nvidia.com/blog/2026/02/26/lilly-ai-factory-live/)

### Inferences
- [COMPUTED] HIGH：10 亿美元 ÷ 2,159 亿美元 ≈ 0.46%。即使这个预期完全兑现，医疗对英伟达也是不到百分之一的收入。买算力公司来押「AI 医药」，敞口几乎全是别的东西。
- [INFERRED] MED：行业里「最强」的药企 AI 集群只有约一千块 GPU，对比超大规模云厂商以十万、百万块计的采购，量级差两到三个数量级。生命科学对算力需求的边际贡献可以忽略。
- [INFERRED] MED：2023 年的去库存说明工具公司的收入有自己的周期（库存、中国、学术经费、小公司融资），与「药企研发是否景气」不同步。铲子并不免疫于矿主的资金状况。
- [INFERRED] LOW：如果 AI 真的提高了「每次实验的信息量」，逻辑上有两个方向相反的效应：单个项目需要的湿实验减少（利空耗材和动物实验外包），或者进入实验验证的候选增多（利多）。目前没有数据判断哪个占优。FDA 的规则修改把前一个方向的监管障碍拿掉了，但生效在 2027 年，影响尚不可测。

### Gaps
- AI 是否已经减少湿实验或动物实验外包的需求：未查到任何实证数据，也未查到 Charles River 等外包公司 2026 年对此的表态。
- Illumina、Repligen 的收入与股价变化：未查到（搜索未覆盖）。
- 工具公司 2021 年高点到 2023–2024 年低点的股价跌幅：未查。
- 英伟达医疗收入的实际值：公司未披露，未查到。
- 云厂商（亚马逊、微软、谷歌）来自生命科学的收入占比：未查到。

---

## 7. 谁在预测「AI 生物医药爆发」，各自的商业利益

### Takeaway
没有查到任何一位主要高管给出「2027 年爆发」这个具体年份；公开说法是「五到十年」「不到十年」。发言者几乎全部是卖模型、卖算力或自己有药物研发子公司的人；被引用的药企方反对声音来自 Vertex 的执行主席，他称这些时间表是「彻头彻尾的胡扯」。

> 再次声明：本节涉及 Anthropic，本笔记作者模型由 Anthropic 开发。Anthropic 既卖面向生命科学的产品，又在做自己的药物研发，是这一叙事的直接受益方。

### Cited Findings
| 发言者 | 说了什么 | 时间表 | 商业利益 | 置信与来源 |
|---|---|---|---|---|
| Dario Amodei（Anthropic 首席执行官） | 「癌症、阿尔茨海默病、心脏病、精神疾病——我认为不到十年这些都会成为过去」；另有「五到十年治愈大多数疾病」的转述 | 5–10 年 | 卖模型给药企；公司估值依赖「AI 改变科学」的叙事；自己在做药 | MED，二手 — [Free Press Journal 2026-11](https://www.freepressjournal.in/world/ai-to-end-cancer-alzheimers-heart-disease-big-techs-promise-meets-pharma-scepticism)；[Business Today 2026-08-17](https://www.businesstoday.in/technology/artificial-intelligence/story/anthropic-ceo-dario-amodei-predicts-ai-could-eliminate-most-human-illnesses-in-next-5-to-10-years-549513-2026-08-17)(摘) |
| Anthropic 高管（Claude Science 发布时） | AI 平台可把药物获批周期从约 12 年缩到 7–8 年，行业成功率可能从约 8% 翻到 16% | 未给年份 | 同上；这是产品发布会上的说法 | MED，二手、(摘) — [MedCity News 2026-06](https://medcitynews.com/2026/06/anthropic-pharma-healthcare/)；[MIT Technology Review 2026-06-30](https://www.technologyreview.com/2026/06/30/1139987/claude-science-is-anthropics-newest-flagship-product/amp/) |
| Anthropic（公司） | 若候选药继续成立，预计最早 2028 年末有药进入人体试验 | 2028 年末进一期 | 同上 | MED，一手页面存在但本次只看摘要、(摘) — [Anthropic](https://www.anthropic.com/news/early-progress-drug-development) |
| Demis Hassabis（谷歌 DeepMind 负责人、Isomorphic Labs 创始人兼首席执行官） | AI 可把药物发现从约十年缩到几周；未来十年内可能「终结疾病」 | 约 10 年 | Isomorphic 是药物研发公司，2025 年首次外部融资 6 亿美元，与诺华、礼来有合作；谷歌卖云和模型 | MED，二手转述、非直接引语 — [Free Press Journal](https://www.freepressjournal.in/world/ai-to-end-cancer-alzheimers-heart-disease-big-techs-promise-meets-pharma-scepticism)；[Fortune 2025-07](https://fortune.com/2025/07/06/deepmind-isomorphic-labs-cure-all-diseases-ai-now-first-human-trials/)(摘) |
| Sam Altman（OpenAI） | 多次把治愈癌症作为推进通用人工智能的理由 | 本次未找到具体年份 | 卖模型；与诺和诺德、礼来、Moderna、赛诺菲有合作（据一则报道） | LOW-MED，二手、(摘) — [AI Weekly](https://aiweekly.co/alerts/cancer-scientists-push-back-on-ai-ceos-cure-timeline-pitch) |
| 黄仁勋（英伟达） | AI「最深远的影响将在生命科学」；与礼来共建联合创新实验室 | 未给年份 | 卖 GPU 和 BioNeMo 平台 | MED，一手（公司博客）、(摘) — [NVIDIA 博客](https://blogs.nvidia.com/blog/jpmorgan-healthcare-nvidia-lilly/) |
| Kimberly Powell（英伟达医疗副总裁） | 「生物学和药物发现正迎来它们的 Transformer 时刻」 | 未给年份 | 同上 | MED、(摘) — [NVIDIA 新闻稿](https://nvidianews.nvidia.com/news/nvidia-bionemo-platform-adopted-by-life-sciences-leaders-to-accelerate-ai-driven-drug-discovery) |
| Oliver Wyman（咨询公司） | AI 项目把早期成功率提高 40% 以上、二期提高 55% 以上 | — | 卖 AI 转型咨询给药企 | HIGH（原文）— [Oliver Wyman](https://www.oliverwyman.com/our-expertise/perspectives/health/2026/oct/biopharma-ai-drug-development-challenges.html) |

- 反方引语：Vertex 执行主席 Jeff Leiden 称这些预测是「complete BS」，并说 Vertex 让约 50 家 AI 公司在 1 万个化合物上做过评估，没有一家独立给出可行的药。MED，二手，原始场合未核 — [Free Press Journal](https://www.freepressjournal.in/world/ai-to-end-cancer-alzheimers-heart-disease-big-techs-promise-meets-pharma-scepticism)
- 反方的利益也要标：Leiden 是药企高管，承认外部 AI 公司有效会削弱自家研发组织的议价地位；Nimbus 的 Tummino 说「有夸大」时，他的公司已经把药卖给了武田。[INFERRED] MED。
- 癌症研究者对 Hassabis、Amodei、Altman 的治愈时间表提出反对。LOW-MED，二手、(摘) — [AI Weekly](https://aiweekly.co/alerts/cancer-scientists-push-back-on-ai-ceos-cure-timeline-pitch)；[Inc.](https://www.inc.com/lucia-auerbach/anthropic-ceo-cancer-will-be-relic-10-years-researchers-missing-factor/91436749)
- 来源冲突：一篇报道把 Hassabis 称为「前」DeepMind 首席执行官，其他报道仍称现任。未核实，按现任处理存疑。LOW、(摘)。

### Inferences
- [INFERRED] HIGH：「2027 年爆发」不是这些高管的原话。公开时间表是五到十年；Anthropic 自己的药最早 2028 年末才进一期，按 7.8 年的临床到获批周期和约 8–17% 的成功率（第 1 节），即使一切顺利也是 2030 年代中期的事。把这些话读成「2027 年见分晓」是听者的转译。
- [COMPUTED] MED：2027 年能看到的硬事件有限——zasocitinib 的 FDA 决定（一季度，定义有争议）、Isomorphic 是否进临床、rentosertib 三期入组进度。没有任何「靶点和分子都由 AI 给出」的药能在 2027 年读出三期。
- [INFERRED] MED：表中每一位正方发言者的收入都随「药企多买 AI」而增加，而不随「药获批」增加。卖方在药失败时不承担损失，这是与药企、与投资者利益不一致的地方。
- [INFERRED] MED：「8% 翻到 16%」与第 1 节用一期、二期小样本外推的结果（约 17%）几乎相同，说明这个数字很可能就是那样外推出来的，隐含假设是三期不变差。

### Gaps
- a16z 在 2026 年对 AI 生物医药的公开预测：未查到。
- 任何高管明确说「2027 年」的原话：未查到。
- Altman 关于药物研发的具体时间表：未查到。
- Amodei 2026 年两处引语的原始场合（采访或演讲）未核，目前只有二手媒体。
- OpenAI 与四家药企合作的一手公告未核。
- Leiden 引语的原始场合与完整上下文未核。
