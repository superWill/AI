# 「物理世界的 AI 比数字/认知 AI 潜力更大」：经济账的正反两面（截至 2026-12-15）

> 写法说明
> - 每条事实后标注类型：**官方统计** / **研究**（同行评议或工作论文）/ **公司口径** / **第三方预测** / **估算**（第三方或媒体的非披露数字）。预测一律不当事实写。
> - `[COMPUTED]` = 本笔记自己算的；`[INFERRED]` = 推断；`[KNOWN]` = 训练记忆、本轮没有拿到 URL（只出现在「推断」和「缺口」里）。
> - 「搜索摘要」= 数字来自搜索结果摘要，没有打开原文逐字核对。本轮打开核对过原文的只有：BLS OEWS 2025-05 新闻稿 PDF（本机解析）、IFR 2026-04 密度新闻稿、Fortune 2026-10-16、Contrary Research 2026。其余全部是搜索摘要级，引用前应再核。
> - 不重复已有笔记（`research_notes/物理 AI 十年投资展望/` 三份、`research_notes/AI 应用方向全景 2026/physical_ai_devices.md`）里的出货、车队、预测表、利润率快照；这里只引用其结论并标「见前笔记」。
> - 本轮约 55 次工具调用；失败的抓取：McKinsey 报告页（超时）、Axios 卡车文（403）、AOL 转载（404）。

---

## 问题一：按劳动报酬算，体力/物理工作和认知/办公室工作各有多大（全球、美国、中国）

### Takeaway
在美国，按工资总额算，认知和办公室类职业约占 52%，蓝领体力类约占 18%，加上体力型服务（餐饮、保洁、护理辅助、安保）合计约 31%：**美国的工资池里认知工作明显大于体力工作，和「物理 AI 奖池更大」的直觉相反**。全球按就业人数算则反过来（农业加工业约占一半），但那一半人的工资低，全球按报酬的拆分本轮没有找到。McKinsey 估计按现有技术，智能体能做美国 44% 的工时，机器人只能做 13%。

### Cited Findings

**美国：BLS 职业就业与工资统计（OEWS，2025 年 5 月，官方统计，本机解析 PDF 核对过）**
- 全部职业：就业 155,495,730 人，年均工资 $69,770。— [BLS OEWS 新闻稿 2026-05-15](https://www.bls.gov/news.release/archives/ocwage_05152026.pdf)
- 22 个职业大类的就业和年均工资（同一来源）：

| 职业大类 | 就业（万人） | 年均工资 | 工资总额（亿美元）`[COMPUTED]` | 占全部工资 `[COMPUTED]` |
|---|---|---|---|---|
| 管理 | 1,113 | $145,260 | 16,170 | 14.9% |
| 商业与金融运营 | 1,054 | $95,230 | 10,030 | 9.2% |
| 计算机与数学 | 526 | $120,080 | 6,320 | 5.8% |
| 建筑与工程（设计类） | 262 | $106,830 | 2,800 | 2.6% |
| 生命、物理与社会科学 | 147 | $94,600 | 1,390 | 1.3% |
| 法律 | 131 | $139,510 | 1,820 | 1.7% |
| 艺术、设计、媒体 | 205 | $79,790 | 1,630 | 1.5% |
| 销售 | 1,342 | $54,960 | 7,380 | 6.8% |
| 办公室与行政支持 | 1,775 | $51,560 | 9,150 | 8.4% |
| 教育 | 910 | $67,540 | 6,150 | 5.7% |
| 医疗执业与技术 | 982 | $108,700 | 10,680 | 9.8% |
| 社区与社会服务 | 267 | $63,410 | 1,690 | 1.6% |
| 医疗辅助 | 790 | $40,800 | 3,220 | 3.0% |
| 安保 | 378 | $60,720 | 2,290 | 2.1% |
| 餐饮 | 1,368 | $37,150 | 5,080 | 4.7% |
| 保洁与场地维护 | 455 | $40,880 | 1,860 | 1.7% |
| 个人护理与服务 | 326 | $41,070 | 1,340 | 1.2% |
| 农林渔 | 44 | $41,510 | 180 | 0.2% |
| 建筑施工与采掘 | 643 | $65,360 | 4,200 | 3.9% |
| 安装、维护与修理 | 609 | $63,320 | 3,850 | 3.6% |
| 生产 | 857 | $51,600 | 4,420 | 4.1% |
| 运输与物料搬运 | 1,368 | $49,850 | 6,820 | 6.3% |

- 几个具体职业的工资池（同一来源，工资总额为 `[COMPUTED]` = 就业 × 年均工资）：
  - 体力侧：重型卡车司机 206 万人 × $59,710 ≈ 1,231 亿美元；手工搬运工 295 万人 × $42,260 ≈ 1,247 亿；理货与拣货 283 万人 × $39,540 ≈ 1,120 亿；轻型卡车司机 98 万人 ≈ 480 亿；叉车等工业车辆操作 77 万人 ≈ 375 亿；装配工 141 万人 ≈ 656 亿；建筑小工 110 万人 ≈ 571 亿；保洁 221 万人 ≈ 856 亿；快餐与柜台 385 万人 ≈ 1,239 亿；居家护理 431 万人 ≈ 1,555 亿；出租车司机（仅雇员）4.1 万人 ≈ 20 亿。
  - 认知侧：总经理与运营经理 350 万人 × $134,940 ≈ 4,727 亿；软件开发 169 万人 × $148,100 ≈ 2,500 亿；会计与审计 145 万人 ≈ 1,373 亿；客服代表 260 万人 ≈ 1,209 亿；普通办公室文员 246 万人 ≈ 1,144 亿；行政秘书 171 万人 ≈ 842 亿；记账文员 137 万人 ≈ 736 亿。
  - 介于两者之间：注册护士 338 万人 × $101,420 ≈ 3,428 亿。

**美国：任务层面的可自动化程度**
- McKinsey Global Institute《Agents, robots, and us》（2025-11，第三方估算，搜索摘要，报告页抓取失败）：按现有技术，理论上可自动化美国 57% 的工时，其中智能体（非体力工作）约 44%，机器人（体力工作）约 13%；非体力工作约占美国工时的三分之二，报告图表里「需要身体能力的活动」占 35%；报告称这是技术潜力，不是失业预测。— [McKinsey MGI](https://www.mckinsey.com/mgi/our-research/agents-robots-and-us-skill-partnerships-in-the-age-of-ai)、[报告 PDF](https://www.mckinsey.com/~/media/mckinsey/mckinsey%20global%20institute/our%20research/agents%20robots%20and%20us%20skill%20partnerships%20in%20the%20age%20of%20ai/agents-robots-and-us-skill-partnerships-in-the-age-of-ai-vf-final1.pdf)、[Fortune 2025-11-25](https://fortune.com/2025/11/25/why-ai-wont-take-your-job-partnership-agents-robots-mckinsey/)
- 同一报告的二手转述：最容易被自动化的活动约占美国工资总额的 40%；到 2030 年潜在经济价值约 2.9 万亿美元（美国）。两个数字的精确定义没有在原文核到。— [Robotics & Automation News 2025-11-26](https://roboticsandautomationnews.com/2025/11/26/mckinsey-warns-ai-and-robots-could-automate-40-percent-of-us-jobs-by-2030/97003/)
- Goldman Sachs（2023，第三方估算，二手转述）：生成式 AI 可能替代约四分之一的现有工作；办公室与行政支持约 46% 的任务暴露，建筑施工与采掘约 6%；全球约 3 亿个全职岗位暴露。— [Yahoo Finance](https://finance.yahoo.com/news/goldman-sachs-says-ai-automation-190424288.html)、[Fox Business](https://foxbusiness.com/technology/two-thirds-us-jobs-exposed-ai-driven-automation-goldman-sachs)
- Penn Wharton Budget Model（2025-09，研究）：办公室与行政支持职业 75.5% 的任务暴露于 AI 自动化（搜索摘要）。— [PWBM](https://budgetmodel.wharton.upenn.edu/issues/2025/9/8/projected-impact-of-generative-ai-on-future-productivity-growth)
- Anthropic 劳动力市场影响说明（2026-03，公司研究）：理论可覆盖范围在计算机与数学职业为 94% 的任务，办公室与行政为 90%；计算机与数学任务占 Claude.ai 对话的 35%（2026-02 数据）。— [Anthropic Economic Index 2026-03](https://anthropic.com/research/economic-index-march-2026-report)、[Labor market impacts](https://www.anthropic.com/research/labor-market-impacts)
- 实际使用远低于暴露度：圣路易斯联储实时人口调查，2026 Q2 有 39.2% 的在职成年人过去一周在工作中用过生成式 AI，但被辅助的工时只占 6.3%（官方调查统计）。— [FRED 系列](https://fred.stlouisfed.org/series/RPSGENAIASSISTWRKHRSALL)、[FRED Blog 2026-08](https://fredblog.stlouisfed.org/2026/08/does-generative-ai-save-time-at-work/)
- Bick、Blandin、Deming、Schumacher（NBER w35677，2026，工作论文）：80% 的职业和 40% 的任务里至少五分之一的人在用生成式 AI，但多数情形采用率低于 50%；暴露度评分只能解释采用差异的一部分。— [NBER](https://www.nber.org/papers/w35677)、[St. Louis Fed 摘要](https://www.frbsf.org/research-and-insights/publications/system-research-st-louis-fed/2026/07/what-work-does-generative-ai-do/)

**全球**
- ILO 模型估计（官方统计，搜索摘要）：2024 年全球就业约 35.6 亿人，服务业 50.4%，农业 26.1%，工业 23.6%。— [Our World in Data（ILO 数据）](https://ourworldindata.org/grapher/industry-share-of-total-emplyoment)、[FAO 2025-07](https://www.fao.org/statistics/highlights-archive/highlights-detail/employment-indicators-2000-2023-%28july-2025-update%29/en)
- ILO（官方统计）：全球劳动收入份额 2025 年为 GDP 的 52.6%，2015 年为 53.0%。— [ILOSTAT](https://ilostat.ilo.org/topics/labour-income/)、[ILO 新闻稿](https://www.ilo.org/resource/news/global-labour-income-share-declines-putting-upward-pressure-inequality-sdg)
- ILO 工作论文 140（2025，研究）：全球约四分之一的就业处在对生成式 AI 有某种暴露的职业里；最高暴露档占全球就业 3.3%（女性 4.7%，男性 2.4%）；高收入国家 34%，低收入国家 11%。— [ILO WP140](https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure)
- 世界服务业增加值占 GDP 约 56%（2024，聚合站转述世界银行，估算级）。— [TheGlobalEconomy](https://www.theglobaleconomy.com/China/Share_of_services/)
- 美国私人服务生产行业增加值占 GDP：2025 Q3 为 73.0%（官方统计，BEA 经 FRED）。— [FRED VAPGDPSPI](https://fred.stlouisfed.org/series/VAPGDPSPI)

**中国**
- 国家统计局 2025 年统计公报（官方统计）：第一产业增加值占 GDP 6.7%，第二产业 35.6%，第三产业 57.7%。— [NBS 公报](https://www.stats.gov.cn/english/PressRelease/202602/t20260228_1962661.html)
- 就业结构（2024，Statista 转述，估算级）：第一产业 22.2%，第二产业约 29%，第三产业 48.8%。— [Statista](https://statista.com/statistics/251380/number-of-employed-persons-in-china)
- 《2025 年农民工监测调查报告》（官方统计，2026-04-30）：农民工总量 30,115 万人；月均收入 5,075 元（+2.3%，十年最低增速）；制造业 5,126 元，建筑业 5,880 元；过半从事第三产业；建筑业农民工 2021–2025 累计减少约 1,402 万人，同期制造业增加约 565 万人（后两项为媒体据报告计算）。— [国家统计局](https://www.stats.gov.cn/sj/zxfb/202604/t20260430_1963472.html)、[中新网](https://www.chinanews.com.cn/cj/2026/04-30/10613526.shtml)、[36Kr](https://www.36kr.com/p/3797618054437891)

### Inferences
- `[COMPUTED]` 美国 OEWS 工资总额 ≈ 1.555 亿人 × $69,770 ≈ 10.85 万亿美元。按职业大类归并：
  - **蓝领体力**（农林渔、施工采掘、安装维修、生产、运输搬运）：就业 3,519 万人，占 22.6%；工资约 1.95 万亿美元，占 **17.9%**。
  - **体力型服务**（餐饮、保洁、个人护理、医疗辅助、安保）：就业 3,316 万人，占 21.3%；工资约 1.38 万亿美元，占 **12.7%**。
  - **认知与办公室**（管理、商业金融、计算机、工程设计、科学、法律、艺术媒体、销售、办公室行政）：就业 6,555 万人，占 42.2%；工资约 5.67 万亿美元，占 **52.3%**。
  - **混合型**（教育、医疗执业、社区服务）：就业 2,159 万人，占 13.9%；工资约 1.85 万亿美元，占 **17.1%**。
  - 归并口径是本笔记自定的：销售里有大量站柜台的体力成分，医疗执业里护士的工作一半是体力，管理者里有工地和车间主管。把销售整体移到体力侧，体力合计也只到约 37%，结论方向不变。
- `[COMPUTED]` 同样按就业人数算，体力两类合计 43.9%，按工资算只有 30.7%：**体力工作人多钱少**。美国体力岗位的人均工资大约是认知岗位的 55–60%（蓝领 $55,300 对认知 $86,500）。
- `[COMPUTED]` McKinsey 口径下，机器人现在技术上能做的工时（13%）÷ 体力活动工时（35%）≈ 37%；智能体能做的（44%）÷ 非体力工时（约 65%）≈ 68%。**可及的奖池和可做到的比例，数字 AI 两项都更大**。
- `[COMPUTED]` 单个职业看，美国最大的几个「机器人可及」工资池都在 1,000–1,500 亿美元量级（重卡司机、搬运工、理货拣货、快餐、居家护理），单个认知职业池更大（总经理 4,700 亿、软件开发 2,500 亿）。Robotaxi 对应的出租车雇员工资池只有约 20 亿美元，因为网约车司机是自雇，不在 OEWS 里：Robotaxi 的可及市场要用出行支出算，不能用司机工资算。
- `[INFERRED]` 「服务业占 GDP 七成以上」不等于「认知工作占七成以上」。服务业里含运输、零售、餐饮、医疗护理、保洁，这些是物理工作。用行业口径会高估数字 AI 的奖池，用职业口径（上表）才对。反过来，制造业里也有大量工程师和管理者。
- `[INFERRED]` 全球口径对物理 AI 更有利，但有折扣：全球约一半就业在农业和工业，可是这些人集中在低工资国家，机器人的回本取决于被替代的工资。ILO 的暴露度数字（高收入国家 34%，低收入国家 11%）说明数字 AI 在穷国的可及面也小。全球按报酬拆分没有数据，不能下结论。
- `[COMPUTED，粗]` 中国农民工工资池：30,115 万人 × 5,075 元 × 12 个月 ≈ 18.3 万亿元（约 2.5 万亿美元）。按 12 个月算是上限，实际外出务工月数更少。这个池子里过半已在第三产业。中国制造业农民工月薪 5,126 元约合每小时 3–4 美元 `[COMPUTED，按每月约 200 工时粗算，GUESS 级]`，是美国生产工人时薪（$24.81）的七分之一左右：**同一台机器人在中国要便宜七倍才有同样的回本期**。
- `[INFERRED]` 采用率是另一层折扣，两边都要打：数字 AI 暴露度高但实际只辅助了 6.3% 的工时；物理 AI 的 13% 是技术潜力，实际部署更低。奖池大小不等于兑现速度。

### Gaps
- 全球按职业或按任务类型的劳动报酬拆分：没有找到。只有就业人数的行业拆分和总的劳动收入份额。
- 中国分职业或分行业的工资总额：没有找到官方汇总；2025 年分产业就业人数的官方数字没有找到，用的是 2024 年的二手数字。
- McKinsey 报告的原文数字（44%/13%、40% 工资、2.9 万亿美元的定义）没有逐字核对，报告页抓取超时。
- Goldman 2023 年报告原文没有拿到；2026 年是否更新过分职业暴露表，没有找到。
- 世界银行服务业占比的一手数字和高收入国家分组数字：没有拿到。
- OEWS 不含自雇者和大部分农业工人，也不含福利。美国国民账户口径的雇员报酬更高 `[KNOWN，未取数]`，但没有职业拆分。

---

## 问题二：2030 和 2035 年物理 AI 市场的最高和最低可信预测，以及它们假设的台数和价格

### Takeaway
人形机器人 2035 年的年出货预测在 260 万台（Omdia）到 1,000 万台（美银）之间，金额约 380 亿到 2,000 亿美元以上，均价都假设降到约 2 万美元（见前笔记）。本轮新增的是运输：自动驾驶卡车 2035 年全球 5,600 亿到 6,160 亿美元（Goldman、McKinsey），比同机构的人形机器人预测大 4 倍左右；仓储自动化是个位数增速的成熟市场。最高端的数字（ARK 的 26 万亿和 34 万亿美元、Musk 的 10 万亿美元）量纲是「潜在市场」或企业价值，不能和收入预测放在一张表里比。

### Cited Findings

**前笔记已有，不重复**：人形机器人各家预测表及反推的增速和均价、Goldman Robotaxi 预测、IFR 工业机器人 2029 年预测、无人机口径差异。见 `research_notes/物理 AI 十年投资展望/market_size_and_2026_data.md` 问题二、三。

**人形机器人：本轮补充**
- Morgan Stanley（第三方预测，搜索摘要）：全球人形机器人市场从 2025 年约 30 亿美元增长到 2030 年 280 亿美元；2050 年在役量中国 3.023 亿台、美国 7,770 万台（美国原为 6,300 万台）。中国 2026 年出货预测一年内从 1.4 万台调到 2.8 万台再到 5 万台，2030 年从 26.2 万台调到 44.6 万台（只计外销）。— [SCMP](https://www.scmp.com/tech/article/3358210/morgan-stanley-raises-china-humanoid-robot-shipment-forecast-50000-units)、[TNW 2026-06-24](https://thenextweb.com/news/china-humanoid-robot-forecast-morgan-stanley-50000)、[Morgan Stanley](https://www.morganstanley.com/insights/articles/humanoid-robot-market-5-trillion-by-2050)
- ARK Big Ideas 2026（第三方预测，二手转述）：通用人形机器人「市场潜力」26 万亿美元，工业和家庭各一半；若 80% 的美国家庭有人形机器人，美国 GDP 增加约 6 万亿美元；Robotaxi 到本十年末约 34 万亿美元企业价值、成本约 $0.25/英里；自动驾驶物流接近 5,000 亿美元收入机会；2030 年实际 GDP 增速可达 7.3%。ARK 自己的文章称人形机器人比 Robotaxi 复杂 20 万倍。— [ARK Big Ideas 2026](https://ark-invest.com/big-ideas-2026/)、[ARK 文章](https://www.ark-invest.com/articles/analyst-research/robotaxis-to-humanoids-embodied-ai-represents-an-order-of-magnitude-leap)、[华尔街见闻](https://wallstreetcn.com/articles/3767728)、[Business Observer 2026-05-22](https://www.businessobserverfl.com/news/2026/may/22/robotaxis-rockets-living-forever-ark-big-ideas-report/)
- IDTechEx（2026-05，第三方预测）：人形机器人价格到 2030 年下降 68%；高利用率下回本期约 6 个月，平均利用率下约 15 个月；有利条件下 2030 年前后运营成本低于 $5/小时。IDTechEx 自己提醒回本期短不等于保证盈利。— [IDTechEx](https://www.idtechex.com/es/research-article/humanoid-robots-show-roi-but-success-depends-on-effective-output/34724)、[TechTimes 2026-05-20](https://www.techtimes.com/articles/316906/20260520/idtechex-humanoid-robot-price-falls-68-2030-six-month-payback-possible-now.htm)
- Tesla 管理层（公司口径）：Musk 在 2026 年股东大会上说长期看 Optimus 大概占 Tesla 收入的 80%，Robotaxi 约 15%，并称这是「粗略猜测」；另称 Optimus 长期销售额可达 10 万亿美元；规划产能 100 万台/年。对照：2025-01 他说当年造 1 万台 Optimus，2026-01 承认没有 Optimus 在 Tesla 做有用的工作。— [Not a Tesla App](https://notateslaapp.com/news/5129/musk-optimus-will-be-80-of-teslas-future-revenue)、[Motley Fool 2026-07-28](https://fool.com/investing/2026/07/28/elon-musk-says-optimus-could-be-the-biggest-produc)、[Electrek 2026-01-28](https://electrek.co/2026/01/28/musk-admits-no-optimus-robots-are-doing-useful-work-at-tesla-after-claiming-otherwise/)
- Nvidia 管理层（公司口径）：黄仁勋称「每家工业公司都会变成机器人公司」；CES 2026 称物理 AI 的「ChatGPT 时刻」；GTC 上称 AI 基础设施需求到 2027 年可达 1 万亿美元。本轮搜索没有找到 50 万亿或 100 万亿美元说法的原始出处。— [Yahoo Finance](https://finance.yahoo.com/sectors/technology/articles/every-industrial-company-become-robotics-203111417.html)、[Axios 2026-01-05](https://www.axios.com/2026/01/05/nvidia-ces-2026-jensen-huang-speech-ai)

**自动驾驶卡车（搜索摘要，各数字出自下列来源之一，未逐篇核对归属）**
- Goldman Sachs（第三方预测）：自动驾驶卡车全成本 2025 年约 $8.56/英里，2035 年降到约 $2.03；同期人驾成本从 $2.55 升到 $2.84；美国自动驾驶卡车市场 2030 年 160 亿美元，2035 年 1,050 亿美元；全球 2035 年 5,600 亿美元。
- Kearney 与 MIT Mobility Initiative（第三方预测）：2026 年无人卡车约 $4/英里，传统卡车约 $2.50；美国约 2028 年在 $2.60 附近打平，车队增长慢则推到 2032 年；2035 年约 $2；欧洲约 2030 年，中东约 2032 年。
- McKinsey（第三方预测）：2035 年自动驾驶重卡市场约 6,160 亿美元（中国、美国约 1,780 亿、欧洲约 1,120 亿）；每英里总拥有成本可降 42%，1,500 英里以上线路受益最大。
- ATRI（行业统计）：2025 年美国卡车平均运营成本 $2.336/英里，创纪录。
- Aurora 委托 Steer Group 的研究（公司委托）：每英里运营成本降 15–25%，每年为消费者节省 90 亿美元。
- 来源：[CCJ：2028 年打平](https://www.ccjdigital.com/equipment-controls/autonomous/article/16425093/autonomous-trucking-cost-parity-projected-for-2028)、[FreightWaves：Kearney/MIT](https://www.freightwaves.com/news/kearney-mit-driverless-truck-cost-parity-2028)、[Axios 2026-05-06](https://axios.com/2026/05/06/autonomous-trucks-av-freight)、[McKinsey](https://www.mckinsey.com/industries/automotive-and-assembly/our-insights/will-autonomy-usher-in-the-future-of-truck-freight-transportation)、[FreightWaves：Aurora 报告](https://www.freightwaves.com/news/self-driving-trucks-9-billion-savings-aurora-report)

**仓储与内部物流自动化（第三方预测，口径不同，搜索摘要）**
- IoT Analytics：内部物流 2025 年 960 亿美元，2030 年 1,330 亿美元，年增 6.7%。— [IT Brief](https://itbrief.com.au/story/intralogistics-market-set-to-hit-usd-133bn-by-2030)
- LogisticsIQ：仓储自动化 2030 年 550 亿美元，2024–2030 年增 15%。— [SupplyChainBrain](https://www.supplychainbrain.com/articles/40417-market-for-warehouse-automation-expected-to-grow-to-55b-by-2030)
- Roland Berger：到 2030 年年增 7–10%。— [Roland Berger](https://www.rolandberger.com/en/insights/publications/article/material-handling-and-warehouse-automation-outlook)
- Interact Analysis：上调近期预测，小幅下调 2028–2030 年预测。— [SDC Exec](https://www.sdcexec.com/blogs/article/22957955/interact-analysis-warehouse-automation-market-outlook-expect-longterm-growth-despite-shortterm-volatility)

### Inferences
- `[COMPUTED]` 按同一家机构比：Goldman 2035 年人形机器人约 1,380 亿美元（前笔记），自动驾驶卡车全球 5,600 亿，Robotaxi 全球约 4,150 亿（前笔记）。**卖方自己的数字里，物理 AI 的大头是运输（合计约 9,750 亿美元），人形机器人只占约八分之一**。「物理 AI = 人形机器人」的叙事和预测数字不符。
- `[COMPUTED]` 2030 年的预测区间：人形机器人从 65 亿美元（ABI，前笔记）到 280 亿美元（Morgan Stanley），相差约 4 倍；美国自动驾驶卡车 160 亿美元（Goldman）。2035 年：人形 380 亿到 2,000 亿以上（Bain 汇总，前笔记），卡车 5,600–6,160 亿，Robotaxi 4,150 亿（Goldman）到 ARK 的十万亿级。最低可信端合计大约 1 万亿美元一年，最高端没有上限。
- `[INFERRED]` Goldman 的卡车成本曲线（十年降 76%）和 Kearney 的（九年降 49%）起点差一倍（$8.56 对 $4），终点却都是 $2 左右。终点像是从「必须比人驾便宜」倒推出来的，不是从成本拆解正推的 `[INFERRED，LOW-MED]`。
- `[INFERRED]` 2025–2026 年的修订方向：人形机器人全部上调（Goldman 2035 年 ×4.7，Morgan Stanley 中国一年两调，见前笔记）；仓储自动化远期小幅下调；ARK 的 Robotaxi 数字继续上调。对照实际：Waymo 的每周乘次 3 月到 11 月持平，Aurora 下调全年收入指引并晚六周（见前笔记）。**上调的都是还没有部署数据的品类，有部署数据的品类在下调或持平** `[INFERRED，MED]`。
- `[INFERRED]` 要和数字 AI 比奖池，需要同口径的数字 AI 预测。本轮没有收集数字 AI 的 2030/2035 年卖方预测（不在本任务范围），所以这一节只能说明物理 AI 预测自身的区间和假设，不能直接得出「谁更大」。

### Gaps
- Citi、BCG 的机器人或 Robotaxi 预测：本轮搜索没有命中，未找到。
- McKinsey 的无人机配送预测、无人机 2030/2035 年卖方预测：未找到。
- Goldman 卡车预测的原始报告、Kearney/MIT 报告原文：未打开；上面各数字的归属来自搜索摘要，可能有错配。
- Morgan Stanley「全球 2025 年 30 亿、2030 年 280 亿美元」的原始出处没有确认。
- ARK 原始 PDF 没有打开；26 万亿美元的时间点和定义不清楚。
- Nvidia 50 万亿或 100 万亿美元说法：仍未找到原始出处（前笔记同样没找到）。
- 工业机器人市场的美元规模：未找到（IFR 只给台数）。

---

## 问题三：工业机器人的历史记录说明了什么（采用速度和生产率增益）

### Takeaway
工业机器人是物理自动化唯一有 60 年记录的样本，记录说的是「有用但慢」：1993–2007 年 17 国数据显示机器人每年给劳动生产率增速贡献约 0.36 个百分点；到 2025 年全球在役 500 万台，全球制造业平均每万名员工约 150 台，即每 100 名制造业工人 1.5 台。就业效应取决于看哪一层：采用机器人的企业扩招，地区和行业层面就业和工资下降。

### Cited Findings

**存量与密度（IFR）**
- 2025 年全球安装 603,307 台，在役存量约 500 万台（+9%）；IFR 预测 2029 年安装 80.6 万台（官方行业统计，见前笔记）。— [IFR 新闻稿](https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally)
- 《World Robotics 2025》密度数据（2024 年数据，2026-04-08 发布，IFR 原文已核对）：全球制造业平均每万名员工 132 台；韩国 1,220（2019 年以来年均 +7%）、新加坡 818（年均 +13%）、德国 449（年均 +5%）、日本 446（年均 +5%）、瑞典 377、美国 307（第 8）、中国 166（同比 +17%，全球第 22，因国家统计局更新了劳动力数据而重排）；西欧 267，欧盟 231，北美 204，亚洲 131；中国在役存量约 200 万台，约为日本的 4.5 倍。— [IFR 2026-04-08](https://ifr.org/ifr-press-releases/news/robot-density-surges-in-europe-asia-and-americas)
- 《World Robotics 2026》密度数据（搜索摘要称 2026-11 发布，二手，未对 IFR 原文核对）：全球平均 152 台，创纪录；韩国 1,066、新加坡 873、德国 469、美国 323（第 8）、中国 193（第 19）。排名变化部分来自劳动力数据修订。两版数字不能混用：韩国从 1,220 变成 1,066 是口径修订，不是机器人减少。— [Robotics 24/7](https://www.robotics247.com/article/ifr-robot-density-in-manufacturing-reaches-a-new-peak)、[Australian Manufacturing](https://www.australianmanufacturing.com.au/manufacturing-robot-density-reaches-record-high-ifr-report-finds/)

**生产率和就业效应（研究）**
- Graetz 与 Michaels《Robots at Work》（Review of Economics and Statistics，2018；17 国、1993–2007 年、行业面板）：机器人使用增加给年劳动生产率增速贡献约 0.36 个百分点（LSE 版本摘要写 0.37），约占同期生产率增长的六分之一；提高全要素生产率、压低产出价格；没有显著减少总就业，但降低了低技能工人的就业份额。— [LSE 存档](https://eprints.lse.ac.uk/87218/)、[CEP 讨论稿摘要](https://cep.lse.ac.uk/pubs/download/cp447.pdf)
- Acemoglu 与 Restrepo《Robots and Jobs》（NBER w23285 工作论文版；美国通勤区、1990–2007）：每千名工人多 1 台机器人，就业人口比下降约 0.18–0.34 个百分点，工资下降 0.25–0.5%。— [NBER](https://www.nber.org/papers/w23285.pdf)、[VoxEU](https://cepr.org/voxeu/columns/robots-and-jobs-evidence-us)
- Acemoglu、Lelarge、Restrepo（法国企业层面，「Competing with Robots」）：采用机器人的企业总就业增长更快，但竞争对手受损，市场层面效应为负。— [工作论文](https://www.bu.edu/econ/files/2020/01/competing_with_robots_nber.pdf)
- Koch、Manuylov、Smolka（西班牙企业层面）：机器人对生产率有正的因果效应，并与出口互补。— [VoxEU：Robots and firms](https://cepr.org/voxeu/columns/robots-and-firms)
- Dauth 等（德国）：对总就业没有影响，但就业构成从制造业转向商业服务业（搜索摘要转述）。— [Acemoglu、Koster、Ozgen 2025-12 文献综述部分](https://shapingwork.mit.edu/wp-content/uploads/2026/03/Acemoglu-et-al-December-2025.pdf)
- Acemoglu、Koster、Ozgen（荷兰，2025-12 工作论文）：多数企业层面研究发现采用机器人的企业生产率增长更快且扩大就业；行业层面研究更常发现就业和工资的负效应。— [MIT Shaping the Future of Work](https://shapingwork.mit.edu/wp-content/uploads/2026/03/Acemoglu-et-al-December-2025.pdf)

### Inferences
- `[COMPUTED]` 全球制造业平均 152 台/万人 = 每 100 名工人 1.5 台。密度最高的韩国是每 100 人约 10.7 台（新口径）。美国每 100 人 3.2 台，中国 1.9 台。
- `[COMPUTED]` 500 万台在役机器人对比全球工业就业约 8.4 亿人（35.6 亿 × 23.6%，工业含建筑和采矿）：每 168 名工业就业者 1 台。
- `[COMPUTED]` 两版 IFR 报告之间全球平均密度从 132 升到 152，+15%，但含口径修订，不能当作一年的真实增速。各国自报的年均增速是 5–13%（2019 年以来），中国一年 +17%。按 5–13% 的年增速，密度翻一倍需要 6–14 年。
- `[INFERRED，MED-HIGH]` 对「物理 AI 潜力更大」的含义有两面：
  - **反面**：最成熟的物理自动化品类，在任务最结构化、回本最容易算的制造业里，用了几十年才到每 100 人 1.5 台，年出货增速是个位数到 11%。Graetz–Michaels 的 0.36 个百分点是真实的增益，但量级是「一项通用技术里中等的一档」，不是经济结构的重写。
  - **正面**：这段历史的约束正是「每个工位都要工程师编程和集成」。如果基础模型把集成成本降下来，历史基率就不再适用。但这是要证明的假设，目前只有厂商自报的证据（见前笔记技术部分），没有采用曲线上的证据：IFR 自己对 2029 年的预测仍是年增约 7.5%。
- `[INFERRED]` 就业研究里企业层面为正、行业和地区层面为负的差异，说明机器人的收益主要以「采用者抢份额」的方式实现。对投资者的含义是：收益落在采用得早的使用方和它的客户身上（产出价格下降），不一定落在机器人制造商身上。这和问题五的利润归属问题是同一件事。
- `[INFERRED]` 研究样本都截止在 2007–2015 年前后，测的是专用的工业机械臂。它们对通用机器人的预测力有限，只能说明「上一代物理自动化」的速度和量级。

### Gaps
- 工业机器人从首次商用到各存量里程碑（100 万、200 万、300 万台）的年份：`[KNOWN]` 第一台工业机器人 Unimate 于 1961 年在通用汽车投用，但本轮没有拿到带 URL 的存量历史序列。Our World in Data 有 IFR 密度序列（[链接](https://ourworldindata.org/grapher/industrial-robots-in-operation-per-1000-employees)），没有打开取数。
- IFR 早期密度数字（`[KNOWN]`：2015 年全球约 66 台、2016 年约 74 台、2020 年约 126 台、2023 年约 162 台，出自历年 IFR 新闻稿）本轮没有逐条取 URL 核对，而且与 2024 年的 132 因中国劳动力口径修订不可比。
- Acemoglu–Restrepo 正式发表版（JPE 2020）的点估计（`[KNOWN]` 约 0.2 个百分点和 0.42%）没有在本轮核到 URL，上面用的是工作论文的区间。
- 2015 年以后、覆盖协作机器人和移动机器人的生产率研究：没有找到有代表性的。
- IFR《World Robotics 2026》密度新闻稿原文：没有打开。

---

## 问题四：按今天披露的成本，哪些物理任务里机器已经比人便宜，其余还差多远

### Takeaway
已经比人便宜的只有封闭、重复的场景（仓库、矿山、按节省收费的农业，见前笔记）。开放场景里：Robotaxi 的运营成本估算已接近人驾网约车，但消费者价格仍高出约四成，公司层面亏损；无人卡车 2026 年每英里约 $4，对人驾 $2.5；人形机器人按 Agility 自己的申报文件约 $40/小时（单班），对人工约 $30/小时，JPMorgan 估计还要两台才顶一个人。

### Cited Findings

**人形机器人：每小时成本**
- Agility 下一代机器人（S-4 申报文件，经 Fortune 转述；公司文件）：五年约 40 万美元；一班 2,000 小时约 $40/小时，两班约 $20/小时；作者用的全成本人工基准是 $30/小时，机器人每年运行超过约 2,700 小时才比人便宜。Agility 2025 年净销售额 178 万美元，经营亏损 1.402 亿美元；Digit 在 9 个客户现场累计运行超过 6.5 万小时；有来自单一客户的 3 亿美元里程碑条件订单。— [Fortune 2026-10-16](https://fortune.com/2026/10/16/when-will-physical-ai-robots-pay-off/)（原文已核对；作者是风投从业者，披露了利益关系）
- 同文引用的其他估算：Roland Berger 约 $2/小时，只含能源、软件、网络和定期维护，不含购置或租赁，并且要机器人运行 60–70% 的时间才胜过美国仓库平均工资；JPMorgan $10–12/小时，并估计目前约两台人形机器人才抵一名工人的产出；早期工业部署超过 $35/小时；一台 9 万美元的工业机器人按五年、每年 2,000 小时摊销约 $9/小时，总成本接近 $12/小时，每年只跑 1,000 小时则硬件成本翻倍。— [Fortune 2026-10-16](https://fortune.com/2026/10/16/when-will-physical-ai-robots-pay-off/)
- 另一申报文件口径（二手）：按一班 40 小时约 $51/小时。Agility Digit 在 Schaeffler 的二手说法是 $10–25/小时，对入门员工约 $20/小时。— [GCN](https://gcn.com/?p=23444)、[IIoT World](https://iiot-world.com/artificial-intelligence-ml/robotics/humanoid-robots-non-automotive-2026/)
- IDTechEx（2026-05，第三方估算）：见问题二。— [IDTechEx](https://www.idtechex.com/es/research-article/humanoid-robots-show-roi-but-success-depends-on-effective-output/34724)
- 人工对照（官方统计）：美国手工搬运工平均时薪 $20.32，理货拣货 $19.01，生产类职业 $24.81，装配工 $22.43（不含福利）。— [BLS OEWS](https://www.bls.gov/news.release/archives/ocwage_05152026.pdf)
- 前笔记已有：GXO CEO 2026-08 称人形机器人投资回报「还差几年」；通用机器人连续运行约 2 小时，生产需要 8–12 小时（McKinsey）；没有任何厂商公布干预率或平均故障间隔；BOM 约 3.5–5.5 万美元（工业全尺寸），宇树均价两年降 72%（主要是产品组合下移）。

**Robotaxi：每英里**
- 消费者价格（估算，Obi 数据，经 Contrary Research，原文已核对）：2026 年 3–4 月湾区每英里均价 Waymo $9.58，Uber $6.88，Lyft $6.41。— [Contrary Research](https://research.contrary.com/cutting-edges/2026/robotaxis-reached-commercial-scale-expanding-fast)
- 运营成本（估算，均非公司披露，来源质量低到中）：Sacra 估 Waymo 约 $1.40/英里、Tesla 约 $0.81/英里；一篇未注明出处的文章称 Waymo 从 2023 年约 $3.50 降到 2026 年初约 $0.85，Uber 和 Lyft 混合成本 $1.20–1.80。— [Sacra](https://sacra.com/research/waymo-at-355m-year/)、[dev.to](https://dev.to/skilaai/3000-cars-500000-rides-a-week-zero-drivers-waymo-just-hit-a-number-that-should-terrify-uber-1lom)
- 车辆成本（估算与公司口径混合，搜索摘要）：Zeekr 造的 Ojai 底车约 3.8 万美元，Jaguar I-PACE 约 7.5 万美元；第六代传感与计算硬件一说低于 2 万美元，一说约 2.5 万美元；加 102.5% 关税后底车到岸约 7.8 万美元，连硬件约 10.3 万美元（Forbes 口径的推算）；整车总成本估计 5–7.5 万美元不等，Waymo 没有确认；Waymo 已进口 3,200 多辆。Baidu RT6 单价「低于 3 万美元」（CEO 在电话会上的说法）。Tesla Cybercab 预期 2–2.5 万美元（非 Tesla 正式数字）。— [TNW](https://thenextweb.com/news/waymo-ojai-robotaxi-geely-sixth-generation-fleet-cost)、[CleanTechnica 2026-08-12](https://cleantechnica.com/2026/08/12/waymo-imports-3200-zeekr-robotaxis-despite-super-high-tariffs/)、[Sherwood](https://sherwood.news/tech/what-googles-new-waymo-van-means-for-telsa/)
- ARK 的目标成本 $0.25/英里是预测，不是实测（见问题二）。
- 前笔记已有：Waymo 约每 43 辆车配 1 名在岗远程协助员；小马智行自报广州、深圳单车打平（每车日均 23 单）；Uber CEO 承认自动驾驶订单利润低于人驾订单；Alphabet Other Bets 前九个月经营亏损 59.46 亿美元；IIHS 独立研究伤人碰撞 −81%。

**无人卡车：每英里**
- Kearney/MIT：2026 年无人约 $4，人驾约 $2.50；Goldman：2025 年无人约 $8.56，人驾 $2.55；ATRI：2025 年实际平均 $2.336（来源见问题二）。
- 人工对照（官方统计）：美国重型卡车司机 206 万人，平均时薪 $28.71。— [BLS OEWS](https://www.bls.gov/news.release/archives/ocwage_05152026.pdf)
- 前笔记已有：Aurora 季度收入 300 万美元对净亏损 2.34 亿美元，20 多辆无人卡车；Kodiak 披露持续经营不确定性。

**已经为正的场景（前笔记已有，只列标题）**
- Symbotic 首个全年 GAAP 盈利；Amazon 内部文件称每件商品省约 30 美分；Komatsu 1,000 台无人矿卡；Deere See & Spray 按节省收费。

**物理世界特有的约束（本轮新增或前笔记已有）**
- 数据：最大机器人数据集约 50 万小时，粗算约为大语言模型预训练数据量的 0.1%；触觉数据集只有百小时级（前笔记）。
- 认证与责任：美国没有联邦自动驾驶立法，靠豁免，每家每年 2,500 辆上限；Waymo 2026 年四次召回并被加州限制上高速（前笔记）。
- 关税：Waymo 的中国造底车面临 102.5% 关税。— [CleanTechnica](https://cleantechnica.com/2026/08/12/waymo-imports-3200-zeekr-robotaxis-despite-super-high-tariffs/)
- 制造爬坡：Tesla 称 Optimus 爬坡会「慢且不均」；Aurora 生产晚六周（前笔记）。

### Inferences
- `[COMPUTED]` Agility 口径：40 万美元 ÷ 5 年 ÷ $30 = 每年 2,667 小时才打平，即每周约 51 小时，一班半。叠加 JPMorgan 的「两台顶一人」，有效成本翻倍，需要每年约 5,333 小时，即全年 8,760 小时的 61%：要几乎三班连轴且不出故障。**按公司自己的数字，2026 年的人形机器人在美国仓库里还没有比人便宜**。
- `[COMPUTED]` 同一台机器人放到中国，对照制造业农民工约每小时 3–4 美元（问题一的粗算），即使按 $12/小时的乐观估算也贵 3–4 倍。中国的人形机器人放量（前笔记：六成以上用于娱乐、科研、数据采集）不是劳动替代在驱动，这个算术解释了为什么。
- `[COMPUTED]` Robotaxi：Waymo 的消费者价格比 Uber 高 39%（9.58 ÷ 6.88）。乘客愿意付溢价，所以收入端没问题；问题在成本端没有披露。若 Sacra 的 $1.40/英里成立，单看运营是赚钱的，亏损来自研发、扩张和空驶，但这是第三方估算，置信度 LOW-MED。
- `[COMPUTED]` 无人卡车：Kearney 口径今天贵 60%（4 ÷ 2.5），Goldman 口径贵 2.4 倍以上。两家都预测约 2028–2035 年打平。司机工资只是每英里成本的一部分：$28.71/小时按平均时速 50 英里粗算约 $0.57/英里 `[COMPUTED，时速为假设]`，约占 ATRI 成本的四分之一，再加福利。所以即使司机成本归零，节省上限也就三成多，前提是无人系统自己的成本不高于此。McKinsey 的 42% 降幅要靠车辆全天运行提高利用率才能达到 `[INFERRED]`。
- `[INFERRED]` 距离排序（近到远）：仓库固定自动化、矿山、精准农业（已为正）→ 限定城市的 Robotaxi（单车打平，公司亏损，差在规模和监管）→ 干线无人卡车（贵 0.6–2.4 倍，预测 2028–2032 打平）→ 工厂和仓库里的人形机器人（美国贵约 0.3–1.7 倍，中国贵数倍，且没有可靠性数据）→ 家庭（没有可算的数字）。
- `[INFERRED]` 物理 AI 的成本曲线有一个数字 AI 没有的下限：折旧、能源、维护、保险按台、按英里计，不随用量趋近于零。数字 AI 的单位成本每年降一个数量级（见问题五），机器人硬件按前笔记的估计每年降 15–20%（Goldman 原预期）到一次性的 40%。

### Gaps
- Waymo、Tesla、Zoox 的每英里运营成本：公司都没有披露，全部是第三方估算。
- 人形机器人的维护成本、有效运行率、电池更换周期：没有公开数字。
- 远程协助或遥操作成本在每英里或每小时成本里占多少：未找到。
- 无人矿卡、See & Spray 的独立回本数据：前笔记未找到，本轮没有再查。
- William Blair「低于 10 美元时薪」的人形机器人财务模型：只看到标题（[链接](https://www.williamblair.com/Insights/the-sub-10-dollar-hourly-wage-financial-modeling-for-the-humanoid-workforce)），没有打开。
- 建筑、医疗护理、零售场景的机器人单位成本对比：没有找到可用数字。

---

## 问题五：硬件密集的浪潮里经济利润落在哪一层；数字 AI 可能拿走更多价值的理由，以及反驳

### Takeaway
历史基率是标准层和品牌生态层拿利润，组装商和被商品化的零部件拿不到（前笔记）；工业机器人的研究又显示收益以降价的形式流向使用方和消费者。数字 AI 一边的硬证据是收入：两家模型公司的年化收入合计已在 1,300–1,500 亿美元量级，物理 AI 的新品类（人形机器人、Robotaxi、无人卡车）合计是几十亿美元。反驳也有硬证据：同等能力的推理价格每年降约 13 倍，而数字 AI 这一轮真正定价权最强的环节是物理的（燃气轮机排到 2031 年，存储占数据中心预算三成）。

### Cited Findings

**数字 AI 一侧：收入、价格、采用**
- Anthropic 年化收入约 810 亿美元（截至 2026-10-31，申报口径，二手转述）；此前 Bloomberg 口径超过 650 亿美元（2026-08）。OpenAI 的数字冲突：Axios 称 2026-09 接近 700 亿美元，另一来源转述 WSJ 称 11 月底约 500 亿美元、连续两个月持平。两家统计口径不同（Anthropic 经云伙伴的收入入账方式不同）。（公司口径加估算）— [Axios 2026-09-29](https://axios.com/2026/09/29/scoop-openais-annual-recurring-revenue-nears-70b)、[Axios 2026-08-17](https://axios.com/2026/08/17/anthropic-revenue-run-rate-ipo-openai)、[FourWeekMBA](https://fourweekmba.com/ai-openai-vs-anthropic-run-rates-in-2026-50b-vs-81b-charted/)
- 推理价格（研究）：Epoch AI 估计 2023 年以来达到给定能力水平的成本每季度降约 47%，即每年约 13 倍；早先分析的区间是每年 9–900 倍；五个主要基准平均起来，降速从每年约 75 倍放缓到两年后的每年约 4.7 倍。— [Epoch AI：inference price trends](https://epoch.ai/data-insights/ai-inference-price-trends)、[Epoch AI：The plunging price of thought](https://epoch.ai/publications/the-plunging-price-of-thought)
- Gundlach 等（arXiv 2511.23455，研究）：剔除硬件降价后，算法效率每年提升约 3 倍；但运行前沿模型的成本因模型更大、推理量更多而上升。2026-03 的一篇经济学论文发现只有经济档和中档的 token 价格降得比摩尔定律快，前沿档不是。— [arXiv 2511.23455](https://arxiv.org/abs/2511.23455)、[arXiv 2603.28576](https://arxiv.org/pdf/2603.28576)
- a16z「LLMflation」（估算）：同等能力的推理成本每年降约 10 倍。— [a16z](https://a16z.com/llmflation-llm-inference-cost/)
- 实际采用：见问题一（39.2% 的在职者使用，6.3% 的工时被辅助）。

**物理 AI 一侧的收入（前笔记已有，只列量级）**
- 人形机器人行业 2026 年收入约 16 亿美元（SAG）；Waymo 年化收入估 3.55 亿美元（Sacra，2026-02）；小马智行季度收入 4,460 万美元；Aurora 全年指引约 900 万美元；Symbotic 财年收入约 28 亿美元；Skild 年化约 1 亿美元（公司口径）；Nvidia 称 FY27「physical AI」收入超过 250 亿美元（单一二手来源，口径未定义）。

**利润归属的历史基率（前笔记已有）**
- 苹果以约两成出货份额拿走 62–86% 的手机行业营业利润；发那科被中国厂商压价后利润率砍半，之后恢复到 20% 以上；哈默纳科营业利润率接近 0；谐波减速器均价两年降 29%；宇树毛利约 60% 但客户以科研教育为主。见 `value_chain_profit_pools.md`。
- Graetz 与 Michaels：机器人压低了产出价格（见问题三），即一部分收益流向下游客户。— [LSE 存档](https://eprints.lse.ac.uk/87218/)

**反驳的反驳：数字 AI 的瓶颈是物理的**
- GE Vernova 燃气发电设备积压 2026 Q2 为 116 GW（上季 100 GW），交付排期到 2031 年；全球燃气轮机年产能约 60–70 GW；Goldman 估计美国数据中心用电需求从 2025 年 31 GW 升到 2027 年约 66 GW（公司口径加第三方预测，二手）。— [Crypto Briefing](https://cryptobriefing.com/gas-turbine-shortage-ai-constraint/)
- Wood Mackenzie：燃气轮机价格到明年底约 $600/千瓦，比 2019 年高 195%（第三方预测）。— [Bloomberg 2026-04-01](https://www.bloomberg.com/news/articles/2026-04-01/gas-turbine-prices-surge-crimping-efforts-to-power-data-centers)
- Deloitte：2026 年存储芯片价格处于前所未有的水平；超大规模云厂商 2026 年约 30% 的数据中心投资花在存储上，2027 年约 36%（第三方估算）。— [Deloitte](https://www.deloitte.com/us/en/insights/industry/technology/why-memory-chip-crunch-is-greater-than-expected.html)
- 大型变压器交付期以年计；部分积压可能因买方多头下单而虚高；有分析称美国规划中的数据中心项目多达一半已推迟或取消（二手）。— [TNW](https://thenextweb.com/news/us-power-companies-scramble-data-centre-equipment)

### Inferences

**数字/认知 AI 拿走更多价值或更早到来的理由**
- `[COMPUTED]` 收入差距：两家模型公司年化收入合计约 1,300–1,500 亿美元（取决于 OpenAI 用哪个数），物理 AI 新品类（人形机器人 16 亿 + Robotaxi 全球数亿到十几亿 + 无人卡车千万级）合计约 20–40 亿美元。**今天的收入差约 30–70 倍**。把 Symbotic 和工业机器人这类成熟自动化算进来差距会缩小，但那是上一代技术。
- `[INFERRED，HIGH]` 分发成本：数字 AI 的边际交付成本是推理，全球同日可用；物理 AI 每增加一个单位都要制造、运输、安装、维护、过监管。Waymo 从首次无人运营到每周 50 万单用了约 6 年（前笔记）；Anthropic 从 2026-04 的约 300 亿美元年化到 10 月的约 810 亿美元用了半年（搜索摘要）。
- `[INFERRED，MED-HIGH]` 奖池：美国工资里认知类占一半以上，体力类约三成（问题一）；McKinsey 口径下智能体可做的工时是机器人的 3.4 倍。发达经济体里，钱在认知工作上。
- `[INFERRED，MED]` 迭代速度：软件模型几个月一代，硬件平台几年一代，安全认证按年计。前笔记的专家记录显示「慢派」在硬件和监管相关的预测上更准。
- `[INFERRED，MED]` 利润率结构：软件和模型层的毛利天然高于整机。但要注意，模型公司目前是否盈利本轮没有取证，「高毛利」对它们是 `[GUESS]`。

**反过来的理由（物理 AI 一侧）**
- `[INFERRED，MED-HIGH]` 价格坍塌：同等能力的 token 每年降约 13 倍。数字 AI 创造的价值大部分可能以降价形式流给用户，就像 Graetz–Michaels 里机器人压低产出价格一样。收入增长靠的是用量增长跑赢降价，以及前沿档不降价。这个反驳对「谁创造的价值大」无效，对「谁留得住利润」有效。
- `[INFERRED，MED]` 稀缺和定价权：这一轮 AI 里利润最确定的环节是物理的：算力芯片、存储、电力设备。燃气轮机涨价 195%、排产到 2031 年是硬的定价权证据。但这是「为数字 AI 供货的物理瓶颈」，不是「机器人和自动驾驶」。它支持「物理稀缺有定价权」，不直接支持「物理 AI 应用潜力更大」。两件事经常被混在一起讲。
- `[INFERRED，MED]` 护城河：物理部署形成的车队、数据、监管许可和客户现场更难复制；数字模型之间的切换成本低。反例：前笔记显示「关节是卡点」的论点在利润率数据上不成立，物理环节被商品化的速度也很快（谐波减速器两年降 29%）。
- `[INFERRED，LOW-MED]` 全球口径：全球一半就业在农业和工业。如果机器人成本降到低工资国家也能回本，奖池在人数上更大。按问题四的算术，这要成本再降一个数量级。
- `[INFERRED，LOW-MED]` 认知工作的采用也慢：暴露度 44% 对实际辅助工时 6.3%。数字 AI 的「更早到来」是相对的。

**利润落在哪一层（综合前笔记的基率）**
- `[INFERRED，MED]` 硬件浪潮的基率排序：标准或平台层（芯片、操作系统）> 有品牌和生态的整机 > 有稀缺产能的上游（短期）> 运营方 > 组装商和被商品化的零部件；相当一部分收益不留在产业链里，以降价流向客户。
- `[INFERRED，MED]` 映射到今天：两边目前最确定的利润都在同一层：算力和它的物理供应链。数字 AI 的应用层和物理 AI 的整机及运营层都还没有证明能留住利润（模型公司的盈利未取证；Waymo、Aurora、Agility、Figure 都在亏损）。所以「物理还是数字」对利润归属的区分度，可能小于「哪一层」的区分度。这个判断有「一个模式解释一切」的嫌疑，置信度封顶 MED。
- `[INFERRED, post-hoc]` 「数字 AI 收入领先 30–70 倍」是事后观察。2023 年时同样的框架预测不出 Anthropic 的收入曲线；它说明现状，不保证 2035 年的排序。

**对原命题的判断（给撰写者参考，不是结论）**
- `[INFERRED，MED]` 命题拆成四个可检验的子命题后，证据的方向不一样：
  1. 奖池更大（按报酬）：美国不成立，全球未知。
  2. 到来更早：不成立，数字 AI 的收入和采用都领先。
  3. 创造的总价值更大（长期）：不可判定，取决于机器人成本曲线和可靠性，目前没有数据。
  4. 留得住的利润更多：有部分支持（物理稀缺有定价权，数字价格坍塌），但受益的物理环节目前是 AI 基础设施，不是机器人。
- 能让判断向命题一侧移动的证据：任何人形机器人厂商公布干预率或运行率；无人卡车每英里成本的公司披露低于 $2.5；IFR 的安装增速从个位数跳到 20% 以上；Robotaxi 运营商公司层面盈利。能让判断远离命题的证据：数字 AI 被辅助工时的占比从 6.3% 快速上升；模型公司披露经审计的正利润；人形机器人出货结构到 2027 年仍以科研和娱乐为主。

### Gaps
- OpenAI、Anthropic 的毛利率和净利润：本轮没有取证；Anthropic 的申报文件没有打开。年化收入数字互相冲突，且都是二手。
- 数字 AI 的 2030/2035 年卖方市场预测：不在本轮范围，没有收集，所以无法和问题二做同口径对比。
- PC、汽车产业利润池的带 URL 数字：前笔记就是缺口，本轮仍没有补。
- 软件公司和硬件公司利润率的系统对比（例如标普行业口径）：没有取数，上面只做了定性判断。
- 存储厂商数据中心业务毛利「八成以上」的说法只见于低质量来源（[KuCoin 博客](https://www.kucoin.com/blog/ai-infrastructure-demand-exceeds-supply-stock-pullback)），不采信。
- 物理 AI 各层 2030–2035 年利润池的量化拆分：没有任何可信来源（前笔记同样）。
- Epoch 的数字是否有 2026 年下半年的更新：没有确认。

---

`[RULES I BROKE]`
- 全局规则要求每条声明打 `[KNOWN]` 等标签。「Cited Findings」里用「类型标注 + 链接」代替了逐条标签，只在计算、推断和训练记忆处显式打标。原因：研究模板要求「事实 — 来源」格式。
- 研究指引建议约 15 次工具调用，本轮约 55 次。原因：六个子课题、多次抓取失败后重试。
- 多数数字停在搜索摘要级，没有打开原文核对（已在文首和各条注明）。卡车预测一节的数字归属可能有错配。
- 问题四里卡车司机每英里成本用了「时速 50 英里」的假设，中国时薪用了「每月 200 工时」的假设，都是无来源的粗算，已标注。
