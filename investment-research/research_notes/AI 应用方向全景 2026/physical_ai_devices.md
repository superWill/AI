# 物理世界与设备里的 AI：2026 年 12 月现状快照

> 写法说明
> - 截至 2026-12-15。只写现状，不写十年预测。前一份报告（`reports/物理 AI 十年投资展望.md` 及其笔记）已有的数字不重复，只在需要对照时点一句「前笔记已有」。
> - 来源标签：**一手** = 公司公告、财报、监管文件、研究机构原文；**二手** = 媒体或律所转述；**三手** = 聚合站、追踪站、博客；**估算** = 第三方机构估计（IDC、Counterpoint、SAG、Sacra 等）。
> - `[COMPUTED]` = 本笔记自己算的；`[INFERRED]` = 推断。找不到的一律写「未找到」，不估。
> - 本次全部用网页搜索和抓取，约 60 次调用。多数财报数字来自搜索摘要或二手转述，没有逐一打开一手文件核对，凡是这样的都标了二手。
> - 「规模商用」与「试点和演示」在每节里分开写。

---

## 问题一：Robotaxi 与自动驾驶的最新运营数字，以及 2026 年的监管变化

### Takeaway
规模商用的只有 Waymo（每周 50 万次以上付费乘车，约 4,000–4,500 辆，美国 15 城）和中国三家；Waymo 的每周乘次从 3 月到 11 月没有公布过新高，年底 100 万次的目标没有任何达成的证据，11 月还被加州 DMV 限制上高速。Tesla 无人监管车队扩到 6 个城市、累计约 300 万英里，但车队规模仍不公开；Zoox 8 月起在拉斯维加斯收费。美国没有通过联邦立法，NHTSA 用豁免和逐条修订 FMVSS 填空；欧盟对 Tesla 辅助驾驶的全欧表决一再推迟，12-15 会议的结果未找到。

### Cited Findings

**Waymo（规模商用）**
- 每周付费乘车：Alphabet CEO 在 2026 Q1 电话会说「超过 50 万次」；Q2、Q3 电话会没有给新数字；11-17 发言人仍说「每周超过 50 万次」。联席 CEO 2 月说的年底 100 万次是目标，不是结果。（三手，转述一手原话）— [FutureSearch 事实表](https://futuresearch.ai/fact-sheets/waymo/)
- 里程：每周无人驾驶里程 600 万英里（Waymo 对 Gizmodo，11-24）；累计超过 3 亿英里（Pichai，10-28）。（三手转述）— [FutureSearch](https://futuresearch.ai/fact-sheets/waymo/)
- 城市：15 个美国城市（Pichai，10-28）。对所有人开放的新增城市：迈阿密、奥兰多（4-15），休斯顿（8-20），圣安东尼奥、圣迭戈、坦帕（10-14）；拉斯维加斯 9-14 加入，丹佛和拉斯维加斯仍是候补名单制。（三手）— [FutureSearch](https://futuresearch.ai/fact-sheets/waymo/)
- 车队：约 4,000 辆，约 80% 在加州和德州；德州 9-24 登记 1,102 辆，三周增 49%；Ojai（Zeekr 改装，第六代系统）约占德州车队三分之一；MoffettNathanson 预计年底进口 5,100 辆 Ojai（估算）。（二手，数据来自州登记和追踪站）— [TechCrunch 2026-09-24](https://techcrunch.com/2026/09/24/waymo-is-scaling-fast-heres-what-the-fleet-data-shows/)
- 11-20 的两份召回文件覆盖 4,488 辆；德州登记 1,345 辆（TechCrunch 11-22）；Hyundai CEO 称 Ioniq 5 于 2026-12 开始交付 Waymo。（三手转述）— [FutureSearch](https://futuresearch.ai/fact-sheets/waymo/)
- 高速与监管：5 月因事故暂停高速行驶，6 月召回 3,871 辆；10–11 月有 11 辆车驶入封闭高速车道；加州 DMV 11-11 以「对公共安全的迫切危害」为由限制其无人驾驶高速运营（11-17 公开）；Waymo 随后在全美暂停商业无人高速载客，截至 11-25 未恢复；11-23 起因风暴暂停湾区服务。（三手，转述 Reuters、AP）— [FutureSearch](https://futuresearch.ai/fact-sheets/waymo/)
- 2026 年召回与调查：26E026（5-1，3,791 辆，积水）；26E035（6-13，3,871 辆，高速施工区）；26E086、26E087（11-20，4,488 辆）；NHTSA RQ26-006（11-6，校车召回补救是否充分，2,895 辆）；PE26-001（1-23 圣莫尼卡撞到儿童，轻伤，NTSB 也在查）。没有同意令或罚款。（三手）— [FutureSearch](https://futuresearch.ai/fact-sheets/waymo/)
- 海外：伦敦 4 月开始自动驾驶测试，截至 11-25 没有拿到许可、没有商业载客；东京首批公众乘客目标推到 2027；马德里目标 2027，多伦多 2028。（三手）— [FutureSearch](https://futuresearch.ai/fact-sheets/waymo/)
- 融资：2-2 融资 160 亿美元，投后估值 1,260 亿美元；10-8 首次举债，50 亿美元定期贷款。（二手）— [Fortune 2026-10-30](https://fortune.com/2026/10/30/waymo-126-billion-alphabet-372-million-2-05-billion-google)
- 财务：Alphabet 不单列 Waymo。Other Bets 收入 Q1 4.11 亿、Q2 3.82 亿、Q3 3.72 亿美元；经营亏损 Q1 21 亿、Q2 18 亿、Q3 20.5 亿美元；前九个月亏损 59.46 亿美元，上年同期 38.98 亿。（二手，转述财报）— [Fortune](https://fortune.com/2026/10/30/waymo-126-billion-alphabet-372-million-2-05-billion-google)、[FutureSearch](https://futuresearch.ai/fact-sheets/waymo/)
- 收入估算：Sacra 估 2026-02 年化收入 3.55 亿美元，称 Waymo「贡献利润为正」；另一估算 2025 年乘车收入约 2.7 亿美元、每单约 18 美元。都不是公司披露。（估算）— [Sacra](https://sacra.com/research/waymo)

**Tesla Robotaxi（小规模商用，规模不透明）**
- Tesla 安全报告页（数据期 2026-01-22 至 10-18）：累计自动驾驶约 310 万英里；分城市为奥斯汀 2,118,015、达拉斯 608,130、休斯顿 225,964、奥兰多 61,053、坦帕 53,117、迈阿密 46,262 英里。自报零受伤、零气囊弹出、零行人或骑行者碰撞。旧金山湾区仍需安全驾驶员，不计入。「即将开通」：拉斯维加斯、杰克逊维尔、凤凰城、圣安东尼奥，没有日期。（二手，转述 Tesla 页面）— [Not a Tesla App 2026-10-21](https://notateslaapp.com/news/4860/tesla-names-next-robotaxi-cities-shares-miles-driven-safety-data)
- 里程数字冲突：Q3 股东信口径是「无人监管累计近 200 万英里，单季增长 8 倍」，安全报告页是 310 万「自动驾驶」英里，CleanTechnica 写 330 万。口径可能不同（是否含有安全员的里程），未核对一手。— [FourWeekMBA](https://fourweekmba.com/ai-teslas-robotaxi-miles-grew-8x-in-a-quarter-to-nearly-2m/)、[CleanTechnica](https://cleantechnica.com/2026/10/21/tesla-reports-a-great-3rd-quarter-robotaxi-fsd-finally-taking-off/)
- Q3 电话会：Robotaxi「在六个城市完全自主运行」；Cybercab 9-3 起在奥斯汀载客，奥斯汀可能有约 300 辆 Cybercab 在商业载客；达拉斯 11 月上 Cybercab；客户私家车约 2027 Q2 才能接入车队；Musk 称 Robotaxi 约 2027 Q2 才对财务有可见影响。（二手）— [Not a Tesla App 财报回顾](https://notateslaapp.com/news/4867/tesla-q3-2026-earnings-call-recap-everything-you-need-to-know)
- 车队规模：Tesla 不披露。9 月 Tesla 在德州登记了 45 辆 Cybercab；一个追踪站估计德州和佛州合计不到 300 辆；Tesla 自称 Cybercab 年产能超过 12.5 万辆但不给产量。（二手）— [TechRadar](https://techradar.com/vehicle-tech/hybrid-electric-vehicles/tesla-cybercab-finally-hits-the-roads-after-two-year-wait-but-im-not-convinced-its-driverless-cars-will-catch-waymo-whatever-the-robotaxi-data-says)
- NHTSA 9-3 对一款没有刹车踏板、油门、方向盘和后视镜的 robotaxi 开启审计询问 AQ26002（正文未点名，脚注指向 Cybercab）；另在审查 Robotaxi 在学区超速的说法。（二手）— [Foley 2026-12](https://www.foley.com/insights/publications/2026/12/autonomous-vehicles-and-advanced-driver-assistance-systems-nhtsa-safety-regulation/)、[Not a Tesla App](https://notateslaapp.com/news/4860/tesla-names-next-robotaxi-cities-shares-miles-driven-safety-data)
- FSD（有人监管，属 L2）：付费客户超过 170 万，过半是订阅；北美 Q3 交付中超过 75% 在交车时签了付费 FSD 订阅。（二手）— [Not a Tesla App](https://notateslaapp.com/news/4867/tesla-q3-2026-earnings-call-recap-everything-you-need-to-know)

**Zoox（刚开始收费）**
- NHTSA 7-31 给出首个商业 robotaxi 豁免：2026-07-31 至 2028-07-31，每年最多 2,500 辆，免除 8 项 FMVSS。（二手）— [TechCrunch 2026-07-30](https://techcrunch.com/2026/07/30/zoox-clears-final-federal-hurdle-to-launch-paid-robotaxi-service/)、[Foley](https://www.foley.com/insights/publications/2026/12/autonomous-vehicles-and-advanced-driver-assistance-systems-nhtsa-safety-regulation/)
- 拉斯维加斯 8-10 起收费。（二手）— [Las Vegas Sun 2026-08-06](https://lasvegassun.com/news/2026/aug/06/free-rides-no-more-zoox-robotaxi-service-to-begin/)
- 旧金山仍免费，收费需加州 DMV 部署许可和 CPUC 许可，搜索到的来源里没有获批记录。（二手）— [Built In](https://builtin.com/articles/what-is-zoox)

**中国运营商（只作全球对照；小马、文远 Q3 数字前笔记已有）**
- 百度萝卜快跑：2026 Q2 全无人订单约 100 万次，Q1 为 320 万次；管理层称「因监管考虑，部分国内城市做了运营调整」；截至 6 月累计超过 2,300 万次；迪拜 7 月起全无人商业运营。（二手，电话会文字稿转载）— [Webull 转载 Q2 电话会](https://www.webull.com/news/15426688205497344)
- 背景：3-31 武汉大面积宕机，报道称多达约 100 辆车停在路上、至少 3 起事故；有报道称当局暂停发放新的自动驾驶牌照，口径各家不一。（二手）— [TechNode 2026-04-02](https://technode.com/2026/04/02/apollo-go-robotaxi-glitch-in-chinas-wuhan-triggers-major-traffic-delays-raises-safety-concerns/)、[CarExpert](https://www.carexpert.com.au/car-news/china-suspends-robotaxi-permits-after-mass-outage)
- 小马智行第七代车的单车经济：广州每车日均 23 单、日净收入 299 元；深圳截至 2-28 的一个月日均 338 元、23 单；成本口径含车辆和套件折旧、充电、维护、远程运营、保险、人工、停车和网络。（一手，公司博客）— [Pony.ai](https://blog.pony.ai/pony-ai-achieves-gen-7-robotaxi-unit-economics-breakeven-in-shenzhen-strengthening-path-to-scalable-commercialization/)

**平台方 Uber**
- CEO 称年底平台上约 700 辆完全无人车，2027 年超过 2,000 辆；承认目前 AV 订单的利润低于有人驾驶订单。AV 订单量或年化数字未找到。（二手）— [Stocktwits](https://stocktwits.com/news-articles/markets/equity/uber-ceo-targets-700-fully-driverless-vehicles-by-year-end-over-2000-by-2027/cNGLXAwR93K)、[Crypto Briefing](https://cryptobriefing.com/uber-q3-2026-earnings-driverless-vehicles/)

**卡车（试点到早期商用）**
- Aurora Q3 2026：收入 300 万美元（上年同期 100 万）；净亏损 2.34 亿美元；全年收入指引下调到约 900 万美元；Q4 现金消耗约 2.5 亿美元；20 多辆无人卡车已造好并入队，目标 2027 年底超过 1,000 辆，生产比计划晚约六周；10 家无人驾驶客户；无人驾驶里程「25 万英里以上」是 Q2 口径，Q3 数字未找到。（一手股东信 + 二手）— [SEC 8-K 股东信](https://www.sec.gov/Archives/edgar/data/0001828108/000182810826000092/aurora26q3shareholderlet.htm)、[FreightWaves](https://www.freightwaves.com/news/aurora-q3-2026-earnings)、[Quartr](https://quartr.com/events/aurora-innovation-inc-aur-q3-2026_ofyLz9il)
- Kodiak AI Q3 2026：收入约 297 万美元；Q2 末 35 辆无人卡车；季末现金 1.136 亿美元，当季自由现金流 −3,800 万美元，披露了持续经营的重大不确定性；目标 2027 年底 200 辆。（二手，聚合摘要）— [Quartr](https://quartr.com/events/kodiak-ai-inc-kdk-q3-2026_F4wegrkK)
- Waabi、Bot Auto：未找到 2026 年数字。

**美国联邦监管**
- 立法：SELF DRIVE Act（H.R. 7390）已过委员会，未上全院表决，也没有并入地面交通再授权法案；内容包括要求 NHTSA 在 2027-09-30 前出台安全论证（safety case）标准，并优先于州和地方的禁令。众议院通过的 BUILD America 250 Act 首次包含自动驾驶商用卡车的联邦框架。（二手，律所）— [Holland & Knight 2026-06](https://www.hklaw.com/en/insights/publications/2026/06/house-passes-autonomous-vehicles-framework)、[Covington 2026-06](https://www.cov.com/en/news-and-insights/insights/2026/06/federal-vehicle-safety-at-midyear-regulatory-relief-legislative-momentum-and-the-road-to-the-broader-av-deployment)
- NHTSA 2026 年动作：3-16 提议免除无人工控制车辆的除霜和雨刮要求；5-26 原样延长碰撞报告令（SGO），永久化规则未出；6-26 撤回 AV STEP 自愿监督框架提案；7-31 发布 Part 555 临时豁免的暂行最终规则（立即生效，被安全团体和工会质疑未经公告评议），同日发出首个商业 robotaxi 豁免，并就商业部署豁免的暂行指南征求意见；10-23 提议修订 FMVSS 108 灯光要求并设青色 ADS 标识灯。（二手，律所）— [Foley 2026-12](https://www.foley.com/insights/publications/2026/12/autonomous-vehicles-and-advanced-driver-assistance-systems-nhtsa-safety-regulation/)
- FMCSA 10 月给 Aurora 五年豁免，可用驾驶室警示灯代替人工摆放的三角警示牌。（二手）— [FreightWaves](https://www.freightwaves.com/news/aurora-q3-2026-earnings)

**欧盟对 Tesla 辅助驾驶的审批**
- 荷兰 RDW 4-10 批准 FSD（Supervised），属 L2，驾驶员负全责，只在荷兰有效；RDW 称欧洲版软件与美国版「差别很大」。（二手）— [Electrek 2026-04-10](https://electrek.co/2026/04/10/tesla-fsd-supervised-approved-netherlands-rdw-europe/)、[heise](https://heise.de/-11253269)
- 各国逐一承认：斯洛文尼亚是第六个欧盟成员国；Tesla 在 Q3 电话会上说已有 9 个欧洲国家批准。（二手）— [TNW](https://thenextweb.com/news/slovenia-tesla-fsd-approval-eu-vote)、[Not a Tesla App](https://notateslaapp.com/news/4867/tesla-q3-2026-earnings-call-recap-everything-you-need-to-know)
- 全欧表决：10-6 的 TCMV 会议没有表决；12-1 改到 12-15；议程草案把它列为「可能表决」，留 30 分钟；通过需要 27 国中至少 15 国且覆盖 65% 人口；10 月产品在欧洲改名为「Tesla Assisted Driving」。如果欧委会否决，荷兰的临时批准六个月后失效。（二手）— [Electrek 2026-11-25](https://electrek.co/2026/11/25/eu-delays-tesla-fsd-vote-december-15-tcmv/)、[electrive 2026-11-26](https://www.electrive.com/2026/11/26/eu-postpones-discussion-on-tesla-assisted-driving/)、[electrive 2026-10-12](https://electrive.com/2026/10/12/from-full-self-driving-supervised-to-tesla-assisted-driving-with-a-new-name-aims-to-secure-eu-approval)
- 欧洲交通安全委员会（ETSC）公开反对。（一手，倡导组织）— [ETSC](https://etsc.eu/tesla-approval-pushes-europe-towards-a-road-safety-cliff-edge/)

### Inferences
- `[COMPUTED]` Waymo 每周 50 万单 ÷ 约 4,000–4,488 辆 ≈ 每车每周 111–125 单，约每天 16–18 单。每周 600 万英里 ÷ 50 万单 ≈ 每单 12 英里（含空驶）。小马自报每车每天 23 单，两者量级相同。
- `[INFERRED]` Waymo 车队从 3 月约 3,000 辆增到 11 月约 4,500 辆，每周乘次的公开口径却一直是「50 万以上」。两种读法：公司没有更新数字，或者单车利用率下降（新城市爬坡、高速停运）。现有来源分不清。
- `[INFERRED]` Tesla 的 310 万英里约等于 Waymo 现在半周的里程。Tesla 的无人运营是真实的，但规模差两个数量级，而且没有独立安全数据。
- `[INFERRED]` 美国的监管现状是「没有法，只有豁免」：每家每年 2,500 辆的豁免上限对 Zoox 这类无方向盘车型是硬约束；Waymo 用改装的合规车辆，不受这个上限约束。
- `[INFERRED]` 百度 Q2 订单从 320 万掉到约 100 万，说明规模化的风险不只在技术，一次宕机就能触发监管收紧。中国「车队最大」的叙事需要打折看。

### Gaps
- Waymo 12 月的每周乘次、是否恢复高速、伦敦是否开通：未找到。
- 欧盟 TCMV 12-15 会议的表决结果：未找到（会议就在今天，报道可能还没出）。
- Tesla Robotaxi 的官方车队数量、付费订单数、远程操作员比例：未披露。
- Zoox 的车队规模和订单量、旧金山收费时间：未找到。
- 百度 Q3 订单数和车队规模：未找到。Uber 平台上的 AV 订单量：未找到（电话会 PDF 无法解析）。
- SELF DRIVE Act 的最新状态没有对照 Congress.gov 核实。

---

## 问题二：2026 年人形机器人实际出货和部署了多少，谁在做，做什么付费工作，哪些是真的

### Takeaway
能数清的出货几乎全是中国厂商：Counterpoint 统计前三季度超过 3.8 万台，Q3 的增量主要来自面向顾客的「服务导览」场景，制造和仓储仍停留在概念验证。美国公司里只有 Figure 给过一个产量数字（4 月底超过 350 台 Figure 03，去向是内部研发和商业用例开发），Tesla、1X、Agility、Apptronik 都没有可核实的客户交付量；遥操作在家用和演示里仍然普遍，没有一家公布干预率。

### Cited Findings

**出货量（第三方估算）**
- Counterpoint Q3 2026：全球出货超过 16,000 台，前三季度累计超过 38,000 台；份额为 AgiBot 28.8%、Unitree 26.1%、UBTECH 19.8%、Booster Robotics 5.3%、Galbot 5.0%，前五合计 85%。增量主要来自服务和导览部署（公园、门店、公共场所）；智能制造和仓储物流靠概念验证增长，「更明显的增长预计在 2027 年上半年」。原文没有非中国厂商的数据，也没有给「人形机器人」和「出货」的定义。（估算，机构原文）— [Counterpoint](https://counterpointresearch.com/en/insights/global-humanoid-robot-shipments-top-16000-units-in-q3-2026-as-service)
- 同一报告：AgiBot 在长隆主题乐园的部署预计年底扩到约 1,000 台；UBTECH 的 Walker S 2026 年出货指引为 5,000 台。（估算）— [Counterpoint](https://counterpointresearch.com/en/insights/global-humanoid-robot-shipments-top-16000-units-in-q3-2026-as-service)
- IDC 对 2026 上半年的估计是近 25,000 台，AgiBot 约占 35%；Counterpoint 同期为 22,000 台、43.1%。两家排名一致，数量不一致。（估算，二手转述）— [Humanoids Daily](https://www.humanoidsdaily.com/news/counterpoint-q3-2026-humanoid-shipments-agibot-ubtech)
- Unitree 2026 年目标出货约 20,000 台。（二手）— [SCMP](https://www.scmp.com/tech/big-tech/article/3343825/kung-fu-somersaults-and-scale-unitree-eyes-20000-robot-output-2026-after-gala)
- UBTECH 家用机型 U1 预售订单 13,600 台，计划 2026 年交付；交付情况未找到。（二手）— [36Kr](https://eu.36kr.com/en/p/3982638611535750)

**美国公司**
- Figure（4-29 公司公告）：BotQ 已「交付超过 350 台」Figure 03，产速从每天 1 台升到每小时 1 台；下线一次通过率超过 80%；机器人分配给内部研发、数据采集、家务研究和「商业用例开发」；没有客户交付数，没有点名客户，没有提遥操作。（一手）— [Figure](https://www.figure.ai/news/ramping-figure-03-production)
- 「7-23 Figure 03 突破 1,000 台」只见于聚合站，有的写「已部署」，有的写「已生产」，没有找到 Figure 一手出处。（三手，未核实）— [Karmactive](https://www.karmactive.com/humanoid-robots-cross-thousand-milestone-2026/)
- Tesla Optimus：Q3 开始在 Fremont「早期生产」，没有产量；Musk 称今年的产速「根本没法预测」，达到每周 2 万台至少还要一年；对外交付约在 2027 年底，先给工业客户；Musk 否认了 12 月开始接受订单的报道。（二手）— [Not a Tesla App](https://www.notateslaapp.com/news/4866/tesla-optimus-delivery-late-2027-hands-ai-problems)
- 1X NEO：4-30 宣布 Hayward 工厂投产，先供内部研发和内部家庭测试；早期版 2 万美元，另有每月 499 美元的订阅；初期需要遥操作，用户预约后由远程操作员通过 VR 看到家里并控制机器人。（一手新闻稿 + 二手）— [GlobeNewswire](https://www.globenewswire.com/news-release/2026/04/30/3285118/0/en/1X-Opens-NEO-Factory.html)、[heise](https://heise.de/-11287205)
- 截至 2026 年 7 月中，没有独立来源证实任何一台 NEO 送到付费客户手里；1X 没有公布每台机器人的遥操作占比。（三手，单一来源）— [AI2Work](https://ai2.work/blog/1x-neo-ships-into-homes-with-a-human-teleoperator-still-inside)
- Agility：GXO 计划 2027 年初把 Digit 扩到另外两个美国仓库，AGCO 计划 2027 年在堪萨斯工厂试点；公司称有超过 3 亿美元的多年期 Digit 5 承诺订单；6 月宣布通过合并上市。（二手）— [Las Vegas Sun 2026-06-24](https://lasvegassun.com/news/2026/jun/24/agility-robotics-to-go-public-through-25-billion-m/)
- Agility 的 2025 年收入有两个说法：搜索摘要称经审计收入约 178 万美元，The Robot Report 的标题写 1,800 万美元。两者冲突，没有打开招股文件核对。— [The Robot Report](https://www.therobotreport.com/agility-robotics-reports-18m-revenue-ahead-of-humanoid-spac/)
- Apptronik：2 月完成 5.2 亿美元 A 轮扩展，A 轮合计超过 9.35 亿美元；资金用于提高 Apollo 产量和扩大商业及试点部署；没有部署台数。（一手新闻稿转载）— [The Robot Report](https://www.therobotreport.com/apptronik-brings-in-another-520m-to-ramp-up-apollo-production/)

**真实与演示**
- Nucleus 披露某次工厂演示约 60% 自主、40% 遥操作，没有说明算法。IROS '26 上一台调酒人形机器人看起来自主，换个机位能看到遥操作。（三手）— [humanoid.guide](https://humanoid.guide/robotics-summit-report-flags-humanoid-teleoperation-limits/)
- Musk 在 2026 年初承认 Tesla 的机器人「还没有做有用的工作」，主要在采集训练数据；全球真正自主做生产性工作的人形机器人估计在「几百到几千台」。（二手，后一个数字没有方法说明）— [TechRepublic](https://www.techrepublic.com/article/news-humanoid-robots-2027-real-world-deployment/)
- 行业评估：各主要平台都演示过自主搬运、料箱拣选和简单装配，但没有一个达到汽车产线节拍。（三手，厂商博客）— [EVS](https://www.evsint.com/?p=8944)
- Sacra：人形机器人行业的收入仍然很少，各家主要宣传的是意向书和试点。（估算）— [Sacra](https://sacra.com/research/figure-vs-apptronik-vs-agility-robotics/)
- BMW、GXO、奔驰试点的运行小时和成功率，前笔记已有，这里不重复。

### Inferences
- `[COMPUTED]` 按 Counterpoint Q3 份额乘以 16,000 台（下限）：AgiBot 约 4,600 台，Unitree 约 4,200 台，UBTECH 约 3,200 台，Booster 约 850 台，Galbot 约 800 台。UBTECH 的份额从上半年 4.4% 升到 19.8%，是 Q3 最大的结构变化。
- `[COMPUTED]` 前三季度 3.8 万台，要达到 Counterpoint 的全年预测（超过 5 万台），Q4 需要至少 1.2 万台，低于 Q3，所以全年预测大概率达成。
- `[INFERRED]` 2026 年的「付费工作」分三层：（1）导览、迎宾、表演，量最大，买方买的是吸引客流，不是劳动；（2）工厂和仓库的单工位试点，几十到几百台，买方多为战略合作方；（3）家庭，没有可核实的交付。出货量增长不能当作劳动替代的证据，这个判断与前笔记一致，Q3 数据进一步支持。
- `[INFERRED]` Figure 的「交付 350 台」按原文是交给内部团队和用例开发，不是卖给客户。把它读成客户部署是误读。

### Gaps
- Tesla Optimus 产量、1X 客户交付量、Agility 和 Apptronik 在客户现场的台数：未找到或未披露。
- 任何一家的干预率、遥操作占比、有效运行率：未披露。
- Unitree 的 Q3 财报、UBTECH 11 月的订单和交付：未找到。
- 中国出货里「服务导览」的确切占比（Q3 报告只说是主要增量）：未找到。

---

## 问题三：AI 眼镜与 AI 设备 2026 年的销量和份额

### Takeaway
AI 眼镜是 2026 年唯一成规模的新品类：一个季度出货 300 万副以上，Meta 占七到九成（各家口径不同），但同比增速已从年初的三位数降到 Q3 的约 20%。「AI 手机」和「AI PC」的占比在升，原因是高端机型标配，而整体出货在跌——内存涨价让 2026 年手机出货创纪录下滑、Q3 PC 出货同比跌约两成。专用 AI 硬件（OpenAI 的设备、Apple 眼镜）都推到了 2027 年。

### Cited Findings

**AI 眼镜：出货与份额（第三方估算，口径不同不能直接比）**
- Smart Analytics Global，Q3 2026：AI 智能眼镜出货超过 300 万副，同比 +20%；Meta 约 82%（Q2 为 76%），Rokid 约 4%，Qwen 约 3%；AI 眼镜约占头戴设备（含 AR、VR）的 88%；VR 头显同比 −80%；AR 眼镜 +58%，RayNeo 26%、VITURE 23%、XREAL 19%；眼镜收入同比 +16%，超过 10 亿美元。（估算，二手转述）— [Android Headlines 2026-12](https://www.androidheadlines.com/2026/12/ai-smart-glasses-q3-2026-shipments-meta-share.html)
- IDC，Q2 2026：XR 头显加眼镜出货同比 +35.3%（Q1 为 +130.2%）；音频眼镜（无显示，含 Ray-Ban Meta）占 70.3%，显示眼镜 14.3%，头显 15.4%；厂商份额 Meta 68.7%、RayNeo 3.6%、Alibaba 2.6%、XREAL 2.5%、Xiaomi 2.3%；IDC 预测出货量 2026 年 +26.3%，2027 年 +40.5%。（估算，机构原文）— [IDC 2026-09-16](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/)
- Counterpoint：Q3 2026 全球智能眼镜出货环比 +5%、同比 +48%；上半年 AI 眼镜出货同比 +263%，Meta 占无显示 AI 眼镜的 94%。（估算）— [Counterpoint Q3 追踪页](https://counterpointresearch.com/cn/reports/global-smart-glasses-country-shipments-q3-2026tracker-q2-2026)、[UC Today](https://uctoday.com/in-brief/meta-extends-its-lead-as-ai-smart-glasses-growth-slows-in-q3-2026)

**EssilorLuxottica 与 Meta（公司口径）**
- EssilorLuxottica 2025 年卖出超过 700 万副 Ray-Ban 和 Oakley Meta 眼镜，是 2024 年的三倍多。（二手，转述公司）— [UploadVR](https://uploadvr.com/meta-essilorluxottica-sold-7-million-smart-glasses-in-2025/)
- EssilorLuxottica Q3 2026：集团收入约 74.9 亿欧元，固定汇率 +7.2%；可穿戴收入约 4.86 亿欧元，约占 6.5%，固定汇率 +20%；前九个月可穿戴收入 12.61 亿欧元；不拆分 AI 眼镜和 Nuance Audio 助听眼镜；没有给销量。（二手）— [Mixed News](https://mixed-news.com/en/essilorluxottica-q3-2026-wearables-revenue-up-20-percent/)、[FashionUnited](https://fashionunited.com/news/business/dtc-and-wearables-propel-essilorluxottica-to-7-49-billion-euros-in-q3/2026102175293)
- Reuters：智能眼镜销售 Q3 增长 20%，上一季接近 100%；可穿戴年产能 1,000 万副的建设会早于 2026 年底完成；第二代 Ray-Ban Meta 定价 379 美元，上一代 299 美元。（二手）— [AOL 转载 Reuters](https://www.aol.com/articles/essilorluxottica-sales-boosted-meta-ai-180222988.html)
- Meta Reality Labs Q3 2026：经营亏损 41.3 亿美元（上年同期 44.3 亿）。（二手，转述财报）— [Shacknews](https://www.shacknews.com/article/151102/facebook-meta-reality-labs-losses-q3-2026)
- Reality Labs Q3 收入约 4.43 亿美元、同比 −6%，Quest 下滑被 AI 眼镜部分抵消；Meta 预计 2026 年 Reality Labs 亏损 180–190 亿美元，明年收窄到约 150 亿。（二手，单一日文来源，未与财报核对）— [MoguraVR](https://www.moguravr.com/meta-reality-labs-q3-2026-results/)
- Meta Ray-Ban Display（带显示）：发售后第一个季度约 1.5 万副（IDC）；供应链口径称 Meta 的阶段目标是两年累计 50 万副；国际发售因缺货暂停。（估算和二手）— [Yahoo Finance](https://finance.yahoo.com/news/meta-pauses-global-launch-ray-104608512.html)、[UC Today](https://www.uctoday.com/immersive-workplace-xr-tech/meta-smart-glasses-sales-surge-third-party-apps/)

**新进入者**
- Samsung 和 Google 的「Intelligent Eyewear」12-10 在韩国和美国开售：无显示，Snapdragon AR1 Gen 1，运行 Android XR 和 Gemini，兼容 Galaxy、Pixel 和 iPhone；Warby Parker 款 395 美元起，Gentle Monster 款 449–489 美元；第二批预订要到 2027 年 3 月中才发货。（二手，价格为单一来源）— [SamMobile](https://sammobile.com/news/samsung-intelligent-eyewear-smart-glasses-available-launch-price)、[TalkAndroid](https://www.talkandroid.com/534903-samsung-intelligent-eyewear-smart-glasses-preorder-price/)
- Apple：Bloomberg 报道首款智能眼镜（无显示）计划在 WWDC 2027 发布、2027 年底发货。（二手，转述 Gurman）— [MacRumors](https://www.macrumors.com/2026/06/22/apple-glasses-late-2027-report/)
- OpenAI：12-11 报道称不会按原计划在 2026 年公布设备，要到 2027 年；此前法庭文件称 2027 年 2 月底前不会发货。（二手）— [Fortune 2026-12-11](https://fortune.com/2026/12/11/openai-will-not-reveal-hardware-device-in-2026-as-planned-ceo-sam-altman-says-leaks-could-start-to-happen/)、[MacRumors](https://www.macrumors.com/2026/02/10/openais-jony-ive-designed-device-delayed-to-2027/)

**AI 手机**
- Counterpoint：具备生成式 AI 能力的手机 2026 年占全球出货 45%（2025 年 36%，2027 年预测 52%），Apple 和 Samsung 领先。（估算，机构原文）— [Counterpoint](https://counterpointresearch.com/en/insights/genai-smartphone-share-to-rise-to-45-percent-of-global-shipments-in-2026)
- Counterpoint 11 月展望：全球手机出货从 2025 年 12.55 亿部降到 2026 年 10.80 亿部，2027 年再降到 10.18 亿部；Q2 出货同比 −11%，是 2013 年以来最低；移动 LPDDR 价格 Q2 相对 2025 Q4 约涨到三倍，原因是内存产能转向 AI 服务器。（估算）— [Counterpoint](https://counterpointresearch.com/de/insights/2026-smartphone-shipments-to-post-worst-annual-decline-on-record-as-memory-crisis-and-geopolitical-shocks-converge)、[TechRepublic](https://www.techrepublic.com/article/news-ai-memory-smartphone-market-2026/)

**AI PC**
- Q3 2026 全球 PC 出货：IDC 初步数据 6,270 万台、同比 −20.1%；Counterpoint 5,700 万台、−21%。（估算）— [FourWeekMBA 转述 IDC](https://fourweekmba.com/ai-idc-q3-pc-shipments-fall-20-1-as-ai-build-out-lifts-prices/)、[Counterpoint](https://counterpointresearch.com/de/insights/global-pc-shipments-plunge-21-percent-in-q3-2026)
- Omdia：Q3 美国 PC 出货 −13.6%，其中具备 AI 能力的机器占 56.0%，首次过半。（估算，机构原文）— [Omdia](https://omdia.tech.informa.com/pr/2026/dec/us-pc-shipments-forecast-to-fall-below-60-million-units-in-2027-following-a-13point6percent-decline-in-3q26)
- Counterpoint 预测 2026 年「AI-Advanced PC」出货 +52%，约占全球 59%。这是全年预测，不是 Q3 实际。（估算）— [Counterpoint](https://counterpointresearch.com/en/reports/ai-advanced-pcs-to-surpass-half-of-global-shipments-in-2026)

### Inferences
- `[COMPUTED]` SAG 口径下 Meta Q3 约 300 万 × 82% ≈ 246 万副，年化接近 1,000 万副，与 EssilorLuxottica 的 1,000 万副产能目标对得上。
- `[COMPUTED]` EssilorLuxottica 前九个月可穿戴收入 12.61 亿欧元，Q3 为 4.86 亿，占前九个月的 39%，季度收入仍在环比上升；但同比增速从约 100% 降到 20%。
- `[INFERRED]` 增速下降有两种解释：一是 2025 年 Q3 基数高（新品发布季），二是需求在约 1,000 万副年化的水平上放缓。现有数据分不清，Q4 假日季和 Samsung/Google 进场后的 Meta 份额是下一个读数。
- `[INFERRED]` 「AI 手机占 45%」「AI PC 占 56–59%」是硬件规格定义出来的占比，不代表用户为 AI 功能付费或换机。同期手机和 PC 总出货在下跌，下跌的原因恰恰是 AI 服务器抢走了内存。AI 对消费电子的净影响在 2026 年是负的。
- `[INFERRED]` Reality Labs 一个季度亏约 41 亿美元，收入约 4.4 亿美元；眼镜的硬件销售由 EssilorLuxottica 入账为主。眼镜这条线对 EssilorLuxottica 是增量收入，对 Meta 仍是大额净投入。

### Gaps
- Meta 眼镜 2026 年的官方销量、Ray-Ban Display 的全年销量：未找到。
- IDC 和 Counterpoint 的 Q3 2026 Meta 份额：未找到（只有 SAG）。
- AI 别针、挂件类设备（Friend、Limitless、Amazon Bee 等）的销量：未找到。
- 智能戒指、手表等可穿戴里 AI 功能的付费数据：未检索。
- 全球 Q3 AI PC 占比的实际值、Copilot+ PC 的单独数据：未找到。

---

## 问题四：防务与政府 AI——主要厂商的合同规模和收入增速；无人机

### Takeaway
已经兑现成收入的是软件：Palantir Q3 美国政府收入 9.53 亿美元、同比 +96%。硬件新势力的收入在翻倍但仍亏损，Anduril 2026 年预计收入约 43 亿美元、亏损约 10 亿美元（二手）。大额数字多数是合同上限或预算申请：陆军对 Anduril 的 200 亿美元、对 Palantir 的 100 亿美元都是十年期上限；五角大楼约 540 亿美元的自主作战申请，众议院拨款法案只给了 10 亿美元。

### Cited Findings

**Palantir（规模商用，一手财报经二手转述）**
- Q3 2026：美国政府收入 9.53 亿美元，同比 +96%、环比 +18%；含国际的政府收入 11.46 亿美元，同比 +81%，首次单季超过 10 亿；美国商业收入 9.84 亿美元（+148%）首次超过美国政府收入；总收入同比 +96%，全年指引上调到 +91%。（二手）— [SiliconANGLE 2026-11-02](https://siliconangle.com/2026/11/02/palantir-beats-q3-forecasts-as-us-commercial-revenue-overtakes-government-for-first-time/)、[Futurum](https://futurumgroup.com/insights/palantir-q3-fy-2026-earnings-us-commercial-revenue-overtakes-government-for-first-time/)
- 陆军授予生产 8 套 TITAN 系统的主合同（金额未找到）；Maven 用户超过 10 万，各军种可用。（二手）— [Futurum](https://futurumgroup.com/insights/palantir-q3-fy-2026-earnings-us-commercial-revenue-overtakes-government-for-first-time/)
- 陆军企业服务协议（2025-07-31）：十年、上限 100 亿美元，把 75 份合同并成一份；上限不是承诺金额。（一手 + 二手）— [Army.mil](https://www.army.mil/article/287506/)、[The Register](https://www.theregister.com/2025/08/01/palantir_us_army_contract/)
- Maven Smart System：2024 年 5 月起为 4.8 亿美元五年期合同，2025 年 5 月上限提高 7.95 亿美元到约 13 亿美元；2026 年 3 月副部长备忘录推动其成为正式列编项目（program of record），是否已完成列编，来源说法不一。（二手）— [DefenseScoop](https://defensescoop.com/2025/05/23/dod-palantir-maven-smart-system-contract-increase/)、[Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/pentagon-formalizes-palantirs-maven-ai-as-a-core-military-system-with-multi-year-funding-platforms-investment-grows-to-usd13-billion-from-usd480-million-in-2024)

**Anduril（收入翻倍，仍亏损；私营公司，数字均为二手或估算）**
- 5-13 完成 50 亿美元 H 轮，投后估值 610 亿美元，十一个月翻倍。（二手）— [TechCrunch 2026-05-13](https://techcrunch.com/2026/05/13/anduril-raises-5b-doubles-valuation-to-61b/)
- 收入：2024 年约 10 亿、2025 年约 22 亿、2026 年预计 43 亿美元；2026 年预计亏损约 10 亿美元（转述 The Information）。（二手和估算）— [Contrary Research](https://research.contrary.com/report/anduril-doubles-revenue-to-4-3-billion)、[Sacra](https://sacra.com/research/anduril)
- 2026 年 3 月陆军签十年期企业协议，上限最高 200 亿美元，合并了 120 多项采购；这是上限不是保证支出。（二手）— [TNW](https://thenextweb.com/news/anduril-5bn-raise-61bn-valuation)
- 6-17 空军把协同作战飞机（CCA）第一批的生产合同同时授予 Anduril（FQ-44A）和 General Atomics（FQ-42A），比计划早四个月；第一批规模空军设想为 100–150 架；合同金额未找到；首架量产型 7 月下线。（二手）— [Defense News 2026-06-18](https://defensenews.com/industry/techwatch/2026/06/18/us-air-force-awards-first-cca-production-contracts-to-general-atomics-anduril)、[Military Times 2026-07-28](https://www.militarytimes.com/industry/techwatch/2026/07/28/first-anduril-yfq-44a-rolls-off-production-line-for-us-cca-program/?query-11-page=5)

**Shield AI**
- 2026 年 3 月 G 轮 15 亿美元加 5 亿美元优先股，投后估值 127 亿美元；公司预计 2026 年收入增长超过 80%，即至少 5.4 亿美元（不含拟收购的 Aechelon）；拿到空军 CCA 任务自主软件的生产合同。（二手）— [Fortune 2026-03-26](https://fortune.com/2026/03/26/shield-ai-revenue-series-g-funding-12-billion-valuation/)
- 「H 轮 10 亿美元、估值 288 亿美元」只见于一个来源，另一个追踪站 11-23 仍显示 G 轮估值，未能交叉核实。— [Benzinga](https://www.benzinga.com/node/63014426)

**小型无人机采购与预算**
- Drone Dominance 计划：总额约 11 亿美元，目标到 2027 年采购 30 万架以上国产小型攻击无人机；第一阶段邀请 25 家厂商，约 1.5 亿美元、3 万架、单价约 5,000 美元，目标降到 2,000 美元。（一手 + 二手）— [Army.mil](https://www.army.mil/article/289322/war_department_asks_industry_to_make_more_than_300k_drones_quickly_cheaply)、[DefenseScoop 2026-02-03](https://defensescoop.com/2026/02/03/drone-dominance-program-hegseth-military-uas-vendors/)
- 截至 6 月，已向 10 家厂商订购 2 万架并开始收货。（二手）— [Breaking Defense 2026-06](https://breakingdefense.com/2026/06/under-drone-dominance-push-pentagon-begins-receiving-small-drones/)
- 2027 财年预算：国防自主作战小组（DAWG）申请约 540 亿美元（当年实际拿到 2.259 亿美元），其中 392 亿美元来自强制性支出申请；众议院拨款法案摘要只给 DAWG 10 亿美元。（一手摘要 + 二手）— [众议院拨款委员会摘要](https://appropriations.house.gov/sites/evo-subsites/republicans-appropriations.house.gov/files/evo-media-document/fy27-defense-bill-full-committee-summary.pdf)、[Aviation Week](https://aviationweek.com/defense/budget-policy-operations/debrief-pentagons-little-known-dawg-fetches-546b-spending-plan)
- 12 月：五角大楼 CTO 的优先项目依赖一个停滞的 3,500 亿美元和解法案，里面有 536 亿美元给 DAWG、460 亿美元给主权 AI 基础设施。（二手）— [Breaking Defense 2026-12](https://breakingdefense.com/2026/12/without-fy27-funding-for-ai-infrastructure-and-autonomy-pentagon-cto-says-he-will-be-bummed/)

**民用无人机**
- FCC 2025-12-22 把所有外国制造的无人机和关键部件列入 Covered List，新机型无法获得在美销售和进口所需的认证，已有设备不受影响；DJI 已向第九巡回法院起诉；之后 FCC 对 Blue UAS 等开了例外。（二手）— [PetaPixel](https://petapixel.com/2025/12/23/us-government-bans-new-dji-and-other-foreign-made-drones/)、[DroneLife 2026-02-24](https://dronelife.com/2026/02/24/dji-lawsuit-fcc-covered-list/)
- DJI 称此举可能让它 2026 年在美国少卖 15 亿美元。（二手，公司说法）— [AgFunder News](https://agfundernews.com/dji-fcc-action-could-wipe-out-1-5bn-in-us-drone-sales-in-2026-with-staggering-real-world-consequences)
- 无人机配送：Walmart 5-29 宣布累计 100 万次无人机配送，覆盖 4 个州 66 家门店，其中 40% 发生在 2027 财年第一季度。（一手）— [Walmart](https://corporate.walmart.com/news/2026/05/29/walmart-celebrates-1-million-drone-deliveries-marking-a-major-milestone-in-customer-convenience)
- 11-6 Walmart 与 Zipline 签多年协议，新增 300 个配送点，项目累计超过 200 万次配送；与 Wing 计划一年内新增 150 家门店，到 2027 年超过 270 个点。（二手）— [Supermarket News](https://www.supermarketnews.com/grocery-technology/walmart-zipline-reach-agreement-to-add-300-drone-delivery-sites)、[Axios 2026-01-11](https://www.axios.com/2026/01/11/walmart-drone-delivery-wing-los-angeles-miami)

### Inferences
- `[COMPUTED]` Anduril 的 610 亿美元估值 ÷ 2026 年预计收入 43 亿美元 ≈ 14 倍收入，而且是亏损状态。43 亿是公司预测，不是已报告的结果。
- `[COMPUTED]` Drone Dominance 第一阶段 3 万架 × 5,000 美元 = 1.5 亿美元；即使 30 万架全部按 2,000–5,000 美元买完，也只有 6–15 亿美元。小型无人机在金额上是小市场，大钱在 CCA 和企业软件协议。
- `[INFERRED]` 防务 AI 里要分三种数字：已确认的收入（Palantir 一个季度近 10 亿美元）、合同上限（100 亿、200 亿美元，十年期）、预算申请（540 亿美元，国会只给了 10 亿美元）。把后两种当收入读会高估一到两个数量级。
- `[INFERRED]` 无人机配送有了真实的量（Walmart 一个季度约 40 万次），但没有任何一方公布单次配送的成本或利润。

### Gaps
- Palantir TITAN 合同金额、Anduril CCA 生产合同金额：未找到。
- Maven 是否已正式列编：来源不一致，未核实。
- Drone Dominance 第二阶段及以后的授标：未找到。
- Saronic、Helsing、Skydio 的 2026 年收入和融资：未找到。
- 2027 财年国防授权法和拨款的最终数字：截至 12 月未定。
- DJI 的 2026 年收入：未找到。

---

## 问题五：哪些物理 AI 应用今天的单位经济是正的

### Takeaway
已经赚钱或有明确回本证据的，都是环境受控、任务单一的场景：仓库自动化（Symbotic 首次全年 GAAP 盈利，Amazon 内部自用）、矿山无人运输（Komatsu 超过 1,000 台超大型无人矿卡）、按节省付费的精准农业，以及防务软件。Robotaxi 只有城市层面的单车打平（小马自报，百度称在一个低票价城市做到过），公司层面全部亏损；无人卡车、人形机器人、AI 专用设备还谈不上单位经济。

### Cited Findings

**有盈利或回本证据（规模商用）**
- Symbotic 2026 财年：收入约 28 亿美元（+25%），GAAP 净利润 1.33 亿美元，是第一个全年 GAAP 盈利的年度；Q4 收入 7.78 亿美元、净利润 5,500 万美元、调整后 EBITDA 1.14 亿美元；年末在手订单 223 亿美元（上年 225 亿），扩大后的 Walmart 协议预计再加约 70 亿美元；多数订单在十年以上的远期。（一手 8-K + 二手）— [SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001837240/000183724026000047/q4268-k_ex991.htm)、[Quartr](https://quartr.com/events/symbotic-inc-sym-q4-2026_FGHcXXrF)
- Amazon：部署超过 100 万台机器人、300 多个站点；DeepFleet 模型把机器人行驶效率提高约 10%（公司估计）。这是 2025 年年中的数字，2026 年更新未找到。（一手）— [About Amazon](https://www.aboutamazon.com/news/operations/amazon-million-robots-ai-foundation-model)
- Amazon 内部文件（纽约时报报道）：计划到 2027 年底把 Shreveport 的设计复制到约 40 个设施；自动化预计 2025–2027 年节省 126 亿美元；每件商品的拣选、包装和发货约省 30 美分。（二手，转述泄露文件）— [eMarketer](https://www.emarketer.com/content/amazon-robot-automation-replacing-500000-jobs)
- 矿山：Komatsu 2026 年 4 月成为第一家投运 1,000 台超大型无人矿卡的厂商（2025 年 5 月为 875 台）。（一手）— [Komatsu](https://www.komatsu.com/en-us/newsroom/2026/komatsu-becomes-first-oem-to-commission-1000-ultra-class-autonomous-haul-trucks)
- Caterpillar 2024 年底约 690 台无人矿卡，长期目标超过 2,000 台；全球在运行的无人矿卡约 4,000 台，一半以上在中国。（二手，统计口径不一）— [Mining Technology](https://www.mining-technology.com/analyst-comment/china-global-leader-autonomous-surface-mining-trucks/)
- 农业：John Deere 的 See & Spray 在 2025 年生长季覆盖超过 500 万英亩，非残留除草剂用量平均减少近 50%（公司数据）；2026 年新增不限量年度许可和「节省保证」，按英亩收费且只在产生可测节省时收费。2026 年的覆盖面积未找到。（一手）— [Deere](https://www.deere.com/en/news/all-news/see-spray-technology-across-5-million-acres/)
- Palantir 的政府业务收入见问题四。

**城市或单车层面打平，公司层面亏损**
- 小马智行：广州、深圳第七代车城市层面单位经济打平（数字见问题一）。（一手，公司口径）— [Pony.ai](https://blog.pony.ai/pony-ai-achieves-gen-7-robotaxi-unit-economics-breakeven-in-shenzhen-strengthening-path-to-scalable-commercialization/)
- 百度：管理层称萝卜快跑「过去在一个出租车票价较低的市场实现过单位经济打平」。（二手，电话会）— [Webull](https://www.webull.com/news/15426688205497344)
- Waymo：Sacra 称贡献利润为正；Alphabet 的 Other Bets 前九个月经营亏损 59.46 亿美元，分析估计 Waymo 占该分部亏损的 60–75%（针对 2025 年的估计）。（估算）— [Sacra](https://sacra.com/research/waymo)、[Fortune](https://fortune.com/2026/10/30/waymo-126-billion-alphabet-372-million-2-05-billion-google)
- Uber CEO 承认 AV 订单目前的利润低于有人驾驶订单。（二手）— [Crypto Briefing](https://cryptobriefing.com/uber-q3-2026-earnings-driverless-vehicles/)

**还没有单位经济可谈（试点和早期）**
- 无人卡车：Aurora 季度收入 300 万美元对净亏损 2.34 亿美元；Kodiak 季度收入约 297 万美元，披露了持续经营不确定性。（来源见问题一）
- 人形机器人：GXO CEO 8 月说投资回报「还差几年」（前笔记已有）；行业收入很少（Sacra，见问题二）。
- AI 眼镜：EssilorLuxottica 有增量收入，Meta Reality Labs 单季亏 41.3 亿美元。（来源见问题三）
- 防务硬件：Anduril 2026 年预计亏损约 10 亿美元。（来源见问题四）

### Inferences
- `[INFERRED]` 盈利的共同点有三个：环境封闭或半封闭（仓库、矿坑、农田）、任务重复、买方自己能算出节省（Amazon 自用、矿企、按节省付费的农户）。开放道路和家庭两个场景都还不满足。
- `[INFERRED]` 「单位经济为正」有三个层次，不能混用：（1）单车或单机在一个城市覆盖运营成本和折旧（小马自报）；（2）贡献利润为正但不含研发和总部（Waymo，第三方估计）；（3）公司 GAAP 盈利（Symbotic）。Robotaxi 目前最多做到第一、二层。
- `[COMPUTED]` 小马深圳每车日净收入 338 元 × 365 ≈ 12.3 万元/年，约 1.7 万美元。这是覆盖成本之后的余额还是收入口径，原文写的是「net revenue」并称达到打平，口径需要读原文确认。
- `[INFERRED]` Symbotic 的在手订单一年没有增长（223 亿对 225 亿美元），收入增长来自消化存量订单。它是盈利的，但客户高度集中在 Walmart。

### Gaps
- Waymo 的单车或单城利润：公司未披露，只有第三方估计。
- Amazon 2026 年的机器人数量和实际节省金额：未找到。
- 无人矿卡的投资回收期、See & Spray 的农户回本数据：未找到独立数据。
- 无人机配送的单次成本：未披露。
- IFR 工业机器人数据前笔记已有，本次没有更新。

---

## 补充：其他已有真实部署的物理领域（天气、芯片设计、电网）

### Takeaway
AI 天气预报已经进入业务运行，是这几项里最成熟的；芯片设计里有量产记录的是上一代优化工具（Synopsys DSO.ai 超过 100 次量产流片），2026 年发布的「智能体工程师」还在客户试用；电网侧的 AI 只用在并网申请审核这类文书流程，没有公布效果，运营方明确不追求自主调度。

### Cited Findings
- 天气：ECMWF 的 AIFS 确定性版本 2025 年 2 月投入业务运行，集合版 AIFS ENS 2025 年 6 月投入；NOAA 上线了一组业务化的 AI 全球预报模型，估计 AI 版全球模式只用物理模式 0.3% 的算力；NOAA 表示仍在改进 AI 模型的飓风预报和集合离散度。（一手，WMO 转述 NOAA）— [WMO](https://wmo.int/node/38120)、[ECMWF 2026 春季通讯](https://www.ecmwf.int/sites/default/files/elibrary/042026/81725-newsletter-no-187-spring-2026.pdf)
- 天气：美国国家飓风中心与 Google DeepMind 合作的 AI 飓风模型在 2025 年飓风季试验性使用；有报道称 DeepMind 和 ECMWF 的 AI 模型路径误差低于飓风中心的官方预报。（一手 NWS + 二手）— [NWS](https://www.weather.gov/news/261102-AI-Hurricane-Forecasting)、[Local10 2026-06-23](https://www.local10.com/weather/hurricane/2026/06/23/ai-weather-models-changing-the-hurricane-forecast-game/)
- 芯片设计：Synopsys 的 DSO.ai 已超过 100 次量产流片；2026 年 9 月发布 AgentEngineer 长时程智能体，计划年底全面上市，客户引言没有点名也没有数字；Cadence 称 ChipStack AI Super Agent 达到「L5 自主」，下半年早期试用；厂商自报从规格到验证过的 RTL 提速 2 倍、个别 5 倍，没有独立验证。（二手）— [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers)、[Futurum](https://futurumgroup.com/insights/synopsys-cadence-and-siemens-take-agentic-chip-design-autonomous-at-dac/)
- 电网：PJM 与 Google 的 Tapestry 合作，用 HyperQ 工具处理并网申请数据；Reuters 报道称现在说能缩短多少并网时间还太早；PJM 高管表示「我们谈的不是电网的自主运行」。（一手 PJM + 二手）— [PJM Inside Lines](https://insidelines.pjm.com/first-gridadvance-summit-explores-applying-ai-to-the-rto/)、[Yahoo 转载 Reuters](https://www.yahoo.com/news/google-deploys-ai-speed-connections-090627600.html)

### Inferences
- `[INFERRED]` 天气预报是「AI 替代数值计算」里唯一已经成为公共机构日常业务的例子，但买方是政府气象机构，直接的商业收入池小。
- `[INFERRED]` 芯片设计智能体的现状与人形机器人类似：厂商自报、没有点名的量产客户。下一个可验证的读数是 Synopsys 是否如期全面上市并点名一个量产客户。

### Gaps
- EDA 厂商来自 AI 智能体的收入：未找到。
- 电网 AI 的量化效果、GridCARE 等初创公司的结果：未找到。
- 2026 年飓风季 AI 模型的官方验证结果：未找到一手报告。
- Google WeatherNext 在 2026 年 8 月开源的说法只见于一个博客，未核实，没有列入事实。
