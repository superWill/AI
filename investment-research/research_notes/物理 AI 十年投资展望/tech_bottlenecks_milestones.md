# 物理 AI 的技术卡点与 2027/2030/2035 可证伪里程碑

写于 2026-12-07。约 23 次搜索/抓取。来源标注：**P** = 一手（公司博客、论文、监管文件），**S** = 二手（媒体、聚合站），**S2** = 二手转述的二手。2026-02 之后的事实都附 URL。世界模型部分复用本机笔记 `notes/2026-11-04-world-models-physical-sim-landscape.md`（该笔记自带来源），引用时标为「本机 11-04 笔记」。

---

## Q1. 2026 年末的最高水平：模型、世界模型、真实部署

### Takeaway
2026 年证明了两件事：**通用 VLA 策略能在固定工位上自主运行几个小时**（PI π*0.6 / π0.7），**单车自动驾驶在限定区域内已达到商业规模**（Waymo 每周约 50 万单）。但没有一家公司公布过人形机器人在工厂里的**干预率、平均故障间隔时间（MTBF）或有效运行率**，所有能力声明都来自厂商自评。世界模型在物理一致性和长时记忆上仍然没解决，2026 年行业的做法是把状态交回经典引擎。

### Cited Findings
**机器人基础模型 / VLA**
- **Google DeepMind Gemini Robotics 2（2026-07-30，P）**：用一个策略控制腿、躯干、手臂和手指的全身运动；能驱动 Apptronik Apollo 2 上 22 自由度的 SharpaWave 手；推出 ER 2 推理模型（已上 AI Studio）、VLA 模型和 On-Device 2（只对早期合作方开放）；发布 ASIMOV-Agentic 安全基准。没有独立评测。— [DeepMind](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/)；「On-Device 2 用不到 200 条示范就能适配新的双臂机器人」来自 S — [iThome](https://www.ithome.com.tw/news/177784)
- **Gemini Robotics 2.5 + Apollo 2 在奔驰（S）**：Kecskemét 和 Sindelfingen 两个工厂的概念验证中，零件分拣成功率 96%；奔驰 CTO 称比原流程快 20–30%。**人工干预率和遥操作占比未披露。** — [Unite.AI](https://unite.ai/apollo-2-humanoids-hit-96-in-mercedes-benz-sorting-proof-of-concept)；[CIO.de](https://www.cio.de/article/4248506/mercedes-benz-testet-robotik-ki-von-google-in-der-fertigung.html)
- **Physical Intelligence π*0.6 / Recap（arXiv 2511.14759，P）**：用自主经验做强化学习，咖啡任务连续运行 13 小时，在陌生家庭里叠衣服 2 小时以上不中断，装箱用于工厂的真实包装线；在最难的任务上吞吐量提高一倍以上，失败率降低一半或更多。博客写的「5:30am–11:30pm」与论文的 13 小时对不上，未能解决。— [arXiv](https://arxiv.org/abs/2511.14759)；[PI blog](https://pi.website/blog/pistar06)
- **π0.7（2026-04-16，arXiv 2604.15483，P）**：可引导的通用模型，主打组合泛化；一个通用模型在叠衣、做咖啡、装箱上追平 π*0.6 的专用强化学习模型；能把叠 T 恤迁移到从没做过叠衣任务的机器人本体上。The Decoder（S）的质疑：这是真泛化还是对相似训练数据的召回？而且模型不会事先规划任务。PI API beta 于 2026-10-13 上线（内容未核）。— [PI](https://pi.website/pi07)；[The Decoder](https://the-decoder.com/physical-intelligence-shows-robot-model-with-llm-like-generalization-flaws-included/)
- **Nvidia GR00T**：CES 2026 正式发布 GR00T 1.6（S）；N1.7 在预训练中加入 2 万小时 EgoScale 人类视频（P）；GR00T 2 用一个扩散 transformer 同时预测未来视频和动作（P 研究页）。— [HF blog N1.7](https://huggingface.co/blog/nvidia/gr00t-n1-7)；[GR00T 2](https://research.nvidia.com/labs/gear/gr00t-2)
- **Figure**：F.02 在 BMW 部署 11 个月，每天 10 小时班、周一到周五，累计运行 1,250 小时，上料 9 万多件，参与生产 3 万多辆 X3；**Figure 没有公布达成绩效目标的情况**（S）。F.03 于 2026-06-30 进入 Spartanburg 的 Hall 52 做排序上料，由 Helix 02 控制，**没有公布任何指标**（P）。— [Figure](https://figure.ai/news/f-03-at-bmw)；[HRT](https://humanoidroboticstechnology.com/industry-news/figure-humanoid-robots-contributed-to-the-production-of-30000-cars-at-bmw/)
- **Tesla Q3'26（2026-10，S）**：Optimus 在 Fremont「早期生产」，Musk 说爬坡会「慢且不均」，但仍然声称 2027 年底达到每周 2 万台；无监督 Robotaxi 累计行驶近 200 万英里，单季增长 8 倍；9 月 3 日起 Cybercab 在 Austin 载客；客户私家车最早约 2027Q2 接入车队。— [TechCrunch](https://techcrunch.com/2026/10/21/tesla-stars-optimus-robot-production-in-california-as-profit-falls-43/)
- **Skild AI（S，均为公司口径）**：2026-09 宣布年化收入（ARR）约 1 亿美元；首次部署后 10 个月确认收入 5,000 万美元；60 多家客户、数百台机器人；约 90% 收入来自操作类应用。— [AI Magazine](https://aimagazine.com/news/skild-ai-omni-bodied-robot-brain-passes-us-100m-arr)；[RoboticsAndAutomationNews](https://roboticsandautomationnews.com/2026/09/18/skild-ai-reaches-100-million-in-annual-recurring-revenue-after-10-months/104958/)
- **Agility Digit**：在 GXO Flowery Branch 搬运超过 10 万个料箱（2025-11 首发），各项目累计运行 6.5 万多小时；2027 年初扩展到 GXO 另外两个仓库；GXO CEO 在 2026-08 说人形机器人的投资回报「还差几年」（S）。没有任何有效运行率（uptime）数据。— [The Robot Report](https://www.therobotreport.com/agility-gxo-logistics-plan-expanded-deployment-digit-humanoid/)；[Agility](https://www.agilityrobotics.com/content/digit-moves-over-100k-totes)
- **中国出货（S）**：2026 H1 全球人形机器人出货，SAG 统计约 1.91 万台（同比 +272%），Counterpoint 统计超过 2.2 万台；中国厂商占比超过 97%；AgiBot 8,400–9,700 台排第一，Unitree 5,900–7,000 台排第二；工业和商用占比超过 70%（一年前约 50%）；SAG 预计 2026 全年约 6 万台，Counterpoint 预计超过 5 万台。Unitree 的出货偏科研、教育和表演。— [Counterpoint](https://counterpointresearch.com/en/insights/global-humanoid-robot-shipments-soar-nearly-300-percent-yoy-in-h1-2026)；[TechNode](https://technode.com/2026/08/11/chinese-makers-accounted-for-more-than-97-of-global-humanoid-robot-shipments-in-h1-2026/)

**世界模型 / 仿真（本机 11-04 笔记，原始来源见该文件）**
- Genie 4（2026-10-27）：官方承认长会话中物体恒存性会漂移，一致性约 2 分钟；Cosmos 3 / Isaac Lab 3.0 / Newton 已发布；World Labs R2S2R 只声称迁移后排序保持，没有给成功率；AMI Labs 没有产品。
- 物理一致性：WorldBench 结论是「所有测试的 SOTA 视频世界模型都缺乏真实交互所需的物理一致性」；Physics-IQ Verified 发现原基准 57.6% 的样本需要修正，修正后排名变动明显（Kendall τ=0.46）。
- 仿真到真实（sim-to-real）：全领域只找到一个干净的绝对数字，即零样本条件下 Franka 机械臂平均成功率 35%。
- AMI Labs：CEO LeBrun 不承诺产品时间（[TechCrunch 2026-07-16](https://techcrunch.com/2026/07/16/why-ami-labs-alexandre-lebrun-wont-call-his-ai-agi-or-superintelligence/)，S）；「约一年拿出第一批可用于产品的东西」是单一来源的二手转述（[Built In](https://builtin.com/articles/ami-labs-yann-lecun)）。

**灵巧操作 / 接触物理（预印本，均为自报）**
- 触觉数据稀缺被视为主要卡点。T-Rex 用 100 小时触觉同步遥操作数据，在 12 个任务上平均成功率提高 30%；DECO 在双臂任务上平均 72.25%；ReTac-ACT 在 NIST 孔轴装配基准上，3mm 间隙成功率 90%，0.1mm 间隙 80%。多数基准只在仿真里跑，**不存在跨实验室的标准化真实世界成功率**。— [arXiv 2606.17055](https://arxiv.org/pdf/2606.17055)；[arXiv 2602.05513](https://arxiv.org/html/2602.05513v2)；[arXiv 2603.09565](https://arxiv.org/html/2603.09565v1)；[IEEE Spectrum](https://spectrum.ieee.org/tactile-data-robots)
- Brooks 2026 评分卡（P）：「广泛部署的灵巧手大约 40 年没有实质进步」；「家用机器人在杂乱环境中上下台阶」的实验室演示到 2026 年仍未实现。— [Brooks](https://rodneybrooks.com/predictions-scorecard-2026-january-01/)

### Inferences
- [INFERRED, MED-HIGH] 2026 年能力的前沿是**单工位、几小时、结构化环境**。π*0.6 的 13 小时和奔驰的 96% 都是这一类。离「长时序、开放环境、多任务连续切换」还有一到两个数量级。
- [INFERRED, MED] 96% 的单步成功率听起来很高，但不能直接拿去和产线比。产线节拍通常要求每次操作 99.9% 以上的成功率；96% 意味着每 25 次操作就要人介入一次。**我没有找到可以对照的行业标准数字，99.9% 是 [GUESS]。**
- [INFERRED, HIGH] 所有人形机器人工厂试点都不披露干预率。这本身就是信号：数字好看的话厂商早就公布了。这一判断属于 post-hoc：如果数字好、只是保密，也会观察到同样的沉默。
- [INFERRED, MED] 中国出货量大，但结构偏科研、教育和表演；「工业和商用 >70%」的口径没有拆分出真正上岗干活的比例。

### Gaps
- Figure F.03、Optimus、Apollo、Digit：都没有 MTBF、干预率或有效运行率。
- Tesla Optimus 实际做的工作和数量：未披露。
- Tesla FSD 的「每次干预间隔里程」：没有官方数据，社区追踪数据未核实。
- Genie 4 的帧率和分辨率：未公布。

---

## Q2. 数据：规模、来源与 scaling 证据

### Takeaway
机器人数据在 2025–2026 年从「万小时」级跳到了「几十万小时」级（GEN-1 约 50 万小时真实数据；GR00T 2 约 40 万小时人类第一视角视频）。厂商自报了幂律或对数线性的 scaling，但**没有独立复现**，而且 scaling 的度量是「下一步动作误差」或「任务进度」，不是部署可靠性。按信息量粗算，机器人数据仍比 LLM 预训练数据小 3–4 个数量级。

### Cited Findings
- Generalist GEN-0（2025-11，P）：27 万小时真实操作轨迹，每周新增超过 1 万小时；称预训练数据量与下一步动作误差之间呈幂律 L(D)=(D_c/D)^α。指数约 -0.5 只见于二手来源，未在一手核实。— [Generalist](https://generalistai.com/blog/gen-0)；[Humanoids Daily](https://www.humanoidsdaily.com/news/generalist-ai-unveils-gen-0-claims-scaling-laws-for-robotics-backed-by-270-000-hours-of-real-world-data)
- GEN-1 用约 50 万小时真实数据训练（S）。— [The Robot Report](https://www.therobotreport.com/generalist-introduces-gen-1-general-purpose-model-for-physical-ai/)
- Nvidia GR00T 2 的数据配比（S，来自 The Neuron / Unite.AI，不是 Nvidia 官方页）：402,730 小时第一视角人类视频、10,184 小时手持夹爪示范、23,500 小时机器人遥操作，人类视频约占 92%。100K 小时子集以 CC BY 4.0 开源。消融实验（S，Seeed 摘要）：人类视频用量从 0% 增到 100%，真机任务进度从 50% 升到 70%。— [The Neuron](https://www.theneuron.ai/robotics-insider/nvidia-gr00t-2-human-video-robot-learning/)；[Seeed](https://wiki.seeedstudio.com/robotics/paper_reading_gr00t_2/)；[Nvidia GR00T 2](https://research.nvidia.com/labs/gear/gr00t-2)
- EgoScale（arXiv 2602.16710，P）：用 20,854 小时第一视角人类视频预训练，人类数据量与性能呈对数线性 scaling。— [arXiv](https://arxiv.org/html/2602.16710)
- PI Recap：用自主经验（强化学习）训练，吞吐量翻倍以上（P，见 Q1）。这是「部署产生数据」飞轮的最早证据。
- 仿真数据：Lightwheel 在吉利工厂用 100 条仿真轨迹配 1 条真实轨迹；Skild 在 Isaac Lab 里预训练（均为自报，见本机 11-04 笔记）。
- [KNOWN, HIGH] LLM 对照：Llama 3 预训练约 15T token（Meta 2024 论文，训练知识）。

### Inferences
- [COMPUTED, LOW-MED] 量级换算：50 万小时 × 3,600 秒 × 约 10 Hz 的动作步 ≈ 1.8×10^10 个「步」，约为 15T token 的 0.1%。单步的信息密度与 token 不同，这个比较只能说明量级差距，不能精确换算。
- [INFERRED, MED] 2026 年的主路线已经从「纯遥操作」转向「人类视频 + 少量遥操作 + 部署中的强化学习」。人类视频解决「看到什么」，但力和触觉信息缺失。这正是灵巧操作和接触物理仍然最慢的原因：缺少可扩展的触觉数据源（触觉数据集只有 100 小时级）。
- [INFERRED, MED] scaling 曲线衡量的是离线损失或任务进度，**没有一家把它和长时可靠性（MTBF）挂钩**。「scaling 能把 96% 推到 99.9%」是未经证实的外推。

### Gaps
- 没有独立第三方复现机器人 scaling law。
- Tesla 的数据规模（车队视频、Optimus 遥操作和人类视频）只有口头说法，没有数字。
- 中国数据工厂（AgiBot World 等）的 2026 年规模没有检索到。

---

## Q3. 可靠性与安全：Robotaxi 的数字与人形机器人试点的有效运行率

### Takeaway
自动驾驶是唯一有**独立第三方安全数据**的物理 AI 领域。Waymo 的伤人碰撞率比人类驾驶低约 80%（IIHS 独立研究：-81%），而且已经规模化（约 4,000 辆，每周 50 万单），但仍依赖远程协助，约每 40 辆车配 1 名在岗远程协助员。Tesla 的无监督车队仍是几十辆量级，按二手口径计算的碰撞率比人类差。人形机器人试点**没有任何公开的有效运行率或干预率**。

### Cited Findings
- **Waymo 自报（P，2026-09 更新）**：截至 2026-06 完全无人驾驶超过 2.7 亿英里；伤人碰撞减少 82%（少 841 起）；严重受伤及以上碰撞减少 95%（少 55 起，样本小，百分比波动大）。— [Waymo](https://waymo.com/blog/shorts/safetydata-september26/)；[Waymo impact](https://waymo.com/safety/impact)
- **IIHS 独立研究（2026-07，P）**：约 5,000 万英里无人驾驶里程，对比人类 2,220 亿英里；单车事故 -85%，伤人碰撞 -81%；分城市看，旧金山 -35%，凤凰城 -76%。IIHS 指出人类驾驶的碰撞约一半未报告。— [IIHS](https://iihs.org/news/detail/waymos-driverless-cars-crash-less-often-than-people)；[Axios](https://www.axios.com/2026/07/23/waymo-robotaxis-av-crash-study)
- **Waymo 规模（S）**：2026-03 每周 50 万单付费出行，覆盖 10 个城市；2026-09 约 4,000 辆，覆盖 15 个城市。NHTSA 数据显示 2025-12 有 3,067 辆第五代车，两种口径不完全一致。— [TechCrunch 03](https://techcrunch.com/2026/03/27/waymo-skyrocketing-ridership-in-one-chart/)；[TechCrunch 09](https://techcrunch.com/2026/09/24/waymo-is-scaling-fast-heres-what-the-fleet-data-shows/)
- **Waymo 远程协助（P/S）**：2026-02-17 时全球任一时刻约 70 名远程协助员在岗（约一半在菲律宾），车队约 3,000 辆，约 43 辆车配 1 人（按公开数字计算）。Waymo 称协助员「给建议，不控制车辆」。参议员 Markey 2026-03-31 发报告批评透明度不足。— [Markey 报告](https://www.markey.senate.gov/news/press-releases/markey-investigation-into-autonomous-vehicle-companies-use-of-remote-assistance-operators-reveals-serious-safety-gaps-lack-of-transparency)；[Waymo blog](https://waymo.com/blog/shorts/advice-not-control-the-role-of-remote-assistance/)
- **Brooks（P）**：所有 robotaxi 都依赖远程人工协助，所以「不算真正的 L4」；2025-12-20 旧金山停电时大量 Waymo 车辆停在不亮的信号灯前等待远程确认。— [Brooks](https://rodneybrooks.com/predictions-scorecard-2026-january-01/)
- **Tesla robotaxi（S，偏批评立场的媒体）**：截至 2026-06 共报告 18 起自动驾驶系统事故（Waymo 约 697 起，但里程大得多）；Electrek 估算约每 5.7 万英里一起，而 NHTSA 的人类基线是每约 50 万英里一起警方记录的碰撞。这个估算的里程是推测值，口径有争议。约 31 辆在役车中只有 14 辆无监督运行；至少两起事故发生在遥操作远程驾驶期间。— [Electrek](https://electrek.co/2026/06/16/tesla-robotaxi-clean-crash-record-barely-running/)；[TechCrunch 2026-05-15](https://www.techcrunch.com/2026/05/15/tesla-reveals-two-robotaxi-crashes-involving-teleoperators/)；[CBS](https://www.cbsnews.com/news/tesla-robotaxi-austin-14-crashes-nhtsa)。注意与 Q3'26 财报「无监督累计近 200 万英里」（Q1 所引 TechCrunch）在规模上存在张力：二手车队数据截至 6 月，财报数据截至 9 月，可能是此后扩张了，未核。
- **人形机器人**：F.02 在 BMW「硬件故障极少」（Figure 自述），没有任何数字；Digit 累计 6.5 万小时，但没有有效运行率；奔驰的干预率未披露（见 Q1）。
- **安全基准**：DeepMind ASIMOV-Agentic（自报 ER 2 是「最安全」的机器人模型）。Brooks 认为步行人形机器人的危险大致随体重的三次方增长，不改机械设计的话，到 2036 年都不适合在人身边工作（P）。

### Inferences
- [INFERRED, HIGH] 自动驾驶提供了物理 AI 唯一可外推的路径样本：从首次无人运营（2020 凤凰城，[KNOWN]）到每周 50 万单大约用了 6 年，而且仍然离不开远程协助。人形机器人如果走同一条路，**2027–2030 应该是「限定工位、远程协助比例逐步下降」的阶段**，而不是进入家庭。
- [INFERRED, MED] 远程协助员与车辆的比例（目前约 1:43）是最好的「真实自主度」代理指标。人形机器人的对应指标「每 N 台配 1 名远程或现场看护」目前没有任何公司公布。
- [INFERRED, MED] Tesla 的数据质量（事故叙述被涂黑、里程不公开）使它的安全水平**不可判定**，不是「已证伪」。

### Gaps
- Waymo 每英里的远程协助请求率、Tesla 无监督车队 2026-12 的规模：未找到。
- 任何人形机器人的 MTBF 或有效运行率：没有公开数据。

---

## Q4. 专家时间线与历史命中率

### Takeaway
命中率最好的是悲观派 Brooks：他自评「略偏乐观」，在 EV 渗透率、灵巧手和家用机器人上都判对了慢；robotaxi 他判慢了，Waymo 比他预测的早约 8 年，但他坚持「有人在环」的限定。Musk 的自动驾驶时间表按时兑现率大约 9–20%。Jensen 的「ChatGPT 时刻」口径一直在漂移。Levine 给的家务机器人中位数是 2030，属于乐观端，但他强调重要的是「飞轮启动」的日期。LeCun 不给日期。

### Cited Findings
- **Brooks（P，2026-01-01）**：新提出 2026–2035 的五条预测，其中**可部署的灵巧度到 2036 年仍远落后于人手**；步行人形机器人在不改机械设计的情况下对人仍然不安全；美国自动驾驶的成败由 Waymo 和 Zoox 决定，关键指标是人工干预率。旧预测：「无人出租车 NET 2021」→ Waymo 提前约 8 年（但有人在环）；「EV 占美国销量 30% NET 2027」→ 远未达到（2025 Q3 为 10.5%）；「末端 10 码配送」→ 这个十年不再预期。他自评「整体略偏乐观」。「32 条中 14 条准确」来自 dev.to 二手统计，未核实。— [Brooks](https://rodneybrooks.com/predictions-scorecard-2026-january-01/)；[dev.to](https://dev.to/thesythesis/the-overestimate-33f7)（S）
- **Musk（S）**：2015 年说「三年内实现自动驾驶」；2019 年说「2020 年有运营中的 robotaxi」；2016 年说 2017 年底完成横穿美国的自动驾驶，均未兑现。一项审计统计他的时间型预测约五分之一按时兑现；MuskOmeter 跟踪 94 条，按时率约 9%，自动驾驶是最差的一类；2023 年他自称「喊 FSD 的孩子」。最新一条：2027 年底 Optimus 每周 2 万台。— [CleanTechnica 2026-06-14](https://cleantechnica.com/2026/06/14/elon-musks-missed-full-self-driving-targets-are-even-wilder-than-i-remembered/)；[Reuters factbox via AOL](https://www.aol.com/news/factbox-elon-musks-unfulfilled-tesla-204116016.html)；[GadgetReview](https://www.gadgetreview.com/?p=427908)
- **Jensen Huang（S）**：CES 2025 说机器人的 ChatGPT 时刻「就在眼前」；CES 2026 新闻稿说「已经到来」，主题演讲里却说「几乎到了」，Fortune 专门指出了这个差别。— [Fortune 2026-01-06](https://fortune.com/2026/01/06/nvidia-jensen-huang-chatgpt-moment-for-robotics/)；[Axios](https://www.axios.com/2026/01/05/nvidia-ces-2026-jensen-huang-speech-ai)
- **Sergey Levine（S，播客）**：完全自主做家务的中位数是 2030 年；他更关心「飞轮启动」的日期，认为「可能很快」。— [Dwarkesh](https://www.dwarkesh.com/p/sergey-levine)
- **LeCun（S）**：「我们还没有家用机器人，连 L5 自动驾驶都没有」；拒绝给机器人和消费产品的时间线；路线是先研究，再做工业世界模型，最后做机器人。— [Dealroom](https://dealroom.co/news/168959-yann-lecun-silicon-valley-is-completely-hypnotized-by-llms-while-asia-ra/)；[StartupHub](https://www.startuphub.ai/ai-news/ai-research/2026/yann-lecun-says-flying-trimarans-will-beat-llms.md)

### Inferences
- [INFERRED, MED-HIGH] 历史上「慢派」在硬件、安全、监管相关的项目上（EV、灵巧手、配送机器人）判得更准；「快派」唯一明显判对的是 LLM 这类纯软件能力。物理 AI 的瓶颈在硬件 × 可靠性 × 安全的交叉处，所以**基准情景应该向 Brooks 一侧倾斜，但不能完全照搬**：Waymo 证明了他在 robotaxi 上判慢了约 8 年。
- [INFERRED, MED] 用 Musk 历史按时率（约 10–20%）给「2027 年底每周 2 万台 Optimus」做先验，这个目标按时实现的概率是 LOW（<20%）。它是参考类推断，不是对 Tesla 当前能力的判断。

### Gaps
- Brooks 2026 新预测的原文在页面后半段（10 万字符之后）未抓取，可能还有更具体的数字门槛。
- Levine 和 PI 在 2026 年是否更新过时间线：未找到。

---

## Q5. 2027 / 2030 / 2035 可证伪里程碑（悲观 / 基准 / 乐观）

### Takeaway
最有用的指标不是「发布了什么模型」，而是**可审计的运营数字**：远程协助或干预比例、MTBF、单台有效作业小时、付费部署台数、无人运营城市数。下表每一项都给出了阈值和日期，可以直接拿来证伪。概率是我的判断（[INFERRED]，不是任何来源的数据）。

### Cited Findings（锚点，均已在上文出现）
- 起点读数（2026 年末）：Waymo 约 4,000 辆、每周 50 万单、15 个城市、约 43 车配 1 名远程协助员；Tesla 无监督车队几十辆，累计近 200 万英里；人形机器人 2026 全年出货约 5–6 万台（SAG / Counterpoint）；单台最长公开自主运行 13 小时（π*0.6）；工厂单步成功率 96%（奔驰概念验证）；最大机器人数据集约 50 万小时（GEN-1）；人形机器人干预率和有效运行率**没有一家公开**。

### Inferences：里程碑表 [INFERRED；概率为主观估计]

**A. 自动驾驶**
| 年份 | 悲观 | 基准 | 乐观 |
|---|---|---|---|
| 2027 | Waymo 每周 <100 万单；Tesla 无监督仍限于 Austin 等 ≤2 城、<200 辆；出现一次导致暂停运营的重大事故 | Waymo 每周 100–200 万单、20+ 城市、开放高速和机场；Tesla 无监督 3–5 城、数百辆，仍不公布里程 | Waymo 每周 >250 万单；Tesla 客户私家车按期（2027Q2）接入车队并公开里程和事故数据 |
| 2030 | 远程协助比例仍约 1:40，单位经济未转正，最多 2 家运营商规模化 | 每 100–200 辆车配 1 名远程协助员；美国 robotaxi 占网约车里程 5–10%；第二家（Zoox 或 Tesla）有独立第三方安全数据 | 远程协助 1:500+；占网约车里程 >20%；L4 私家车在高速上合法「脱手脱眼」 |
| 2035 | 仍是限定区域服务，城市数 <50 | 美国主要都市区普遍可用，独立研究显示严重伤害减少 >80% | 私家车 L4 成为新车标配选项 |

- 证伪「快派」的硬信号：**2027 年底前 Tesla 仍未公开无监督里程和事故数据**；Waymo 远程协助比例两年没有改善。

**B. 人形 / 通用操作机器人**
| 年份 | 悲观 | 基准 | 乐观 |
|---|---|---|---|
| 2027 | 全球出货 <8 万台，且多为科研和表演；没有任何厂商公开 MTBF 或干预率；GXO、BMW 类试点不扩展 | 出货 10–15 万台；至少 1 家厂商公开单工位干预率（如每 100 次操作 <1 次）；Optimus 实际产量远低于每周 2 万台（我估计 <1 万台/年，[GUESS]） | 有厂商在 ≥3 家客户处公开 >95% 的有效运行率和每班不到 1 次人工干预；Optimus 达到每周数千台 |
| 2030 | 人形机器人仍主要用于搬运和上下料，单台 ROI 未转正；灵巧手没有部署级突破（Brooks 路径） | 某一垂直场景（仓储、汽车上下料）部署 >10 万台、ROI 为正；1 人看护 10+ 台；家用机器人只做半结构化单任务（叠衣、收纳） | Levine 的 2030 中位数兑现：在陌生家庭里自主完成多类家务，连续一周不需要人工干预 |
| 2035 | 灵巧度仍远逊于人手（Brooks 预测兑现），家用渗透率 <1% | 工业和物流装机达到百万台量级；家用机器人在高收入家庭渗透率 1–5% | 家庭普及率 >10%（Brooks 称「10% 家庭到 2030」不可信，所以这一档只放在 2035 乐观情景） |

**C. 模型、数据与仿真（领先指标，比部署早 1–3 年）**
| 年份 | 悲观 | 基准 | 乐观 |
|---|---|---|---|
| 2027 | 世界模型一致性仍 <5 分钟；仿真到真实的零样本绝对成功率仍 <50%；scaling law 无独立复现 | 出现第一个跨实验室的真实世界操作基准（类似 RoboArena 但有前沿实验室提交）；单台连续自主运行 >24 小时 | 零样本仿真到真实成功率 >70%；百万小时级数据集；触觉数据集达到万小时级 |
| 2030 | 长时记忆仍靠经典引擎持有状态；性能在约 1M 小时数据处出现平台期 | 世界模型被 OEM 用作安全论证中可接受的验证工具（Wayve GAIA 路线）；scaling 延续，但每个数量级的增益递减 | 一个通用模型在 ≥10 种机器人本体上零样本部署、成功率 >90% |
| 2035 | 接触物理和柔性物体仍需针对每个任务调参 | 仿真为主、真实数据为辅成为行业标准做法 | 「物理 GPT-4 时刻」：开放家庭任务的长时序成功率接近人类 |

**可直接盯的 8 个可证伪读数（按先后）**
1. Tesla 是否在 2027Q2 让客户私家车接入 robotaxi，并公开里程和事故数据（日期点：2027-06-30）。
2. Waymo 每周付费单量能否在 2027 年底达到 100 万单（基准下限）。
3. 首家人形机器人厂商公开单站干预率或 MTBF（2027 年底前；没有出现就倾向悲观档）。
4. GXO 的 Digit 扩展在 2027 年是否如期进入第二、第三个仓库，以及 GXO 何时宣布 ROI 转正（CEO 2026-08 说「还差几年」）。
5. Optimus 2027 年实际产量对比每周 2 万台的目标。
6. Physical AI 公司首份 S-1（Skild、PI、Figure、Applied Intuition 之一）里经审计的收入和毛利。
7. 2026 全年人形机器人出货（约 5–6 万台预测）及 2027 年的工业占比实数。
8. 世界模型或仿真到真实领域出现前沿实验室参与的共享真实世界基准。

**粗概率** [GUESS / INFERRED, LOW-MED]：在 2030 年这个时点，悲观 30% / 基准 50% / 乐观 20%；自动驾驶比人形机器人整体超前一档。理由是自动驾驶已经有规模化运营和独立安全数据，人形机器人还停留在零公开可靠性数据的阶段。

### Gaps
- 产线可接受成功率（99.9%）没有找到一手行业标准，是 [GUESS]。
- 人形机器人单台成本曲线、电池续航数字：本轮没有检索（不在本任务的范围内，但会影响 2030 年的 ROI 判断）。
- 中国厂商的工业部署实际作业数据：没有找到。

---

[RULES I BROKE]：全局规则要求每条声明都打标签，本文件的 Cited Findings 用 P/S 来源标注代替了 [KNOWN] 等标签，只在推断和计算处显式打了标签。原因是 researcher 模板要求「事实 — 来源」格式，逐条加标签会重复。
