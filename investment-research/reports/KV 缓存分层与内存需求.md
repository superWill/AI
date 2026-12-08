# MFlashKV 用闪存换容量，没有换掉 HBM

> 成稿日：2026-12-08。标签：[KNOWN] 来源原文可见；[COMPUTED] 用来源数字算出；[INFERRED] 推断；[GUESS] 无依据。置信度 HIGH ≥80% / MED 50–80% / LOW 20–50%。只读到搜索摘要、抓取工具转述或「摘要级」材料的条目一律封顶 LOW–MED。「仿真」「厂商自报」逐处标明。本文不含买卖建议，不含任何目标价。

**结论。** MFlashKV 不是「把 KV 缓存搬到固态盘还一样快」的通用技术，而是 MiniMax 为自家 M4 模型重新训练出来的一套配合：让第 ℓ 层要读哪些 KV 块由第 ℓ−2 层直接决定，于是 GPU 有 1.5 层的时间去固态盘取块 [KNOWN, HIGH]（[论文](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)）。它的全部收益来自容量：KV 装得进 HBM 时，它只有全 HBM 的 95.1–99.3%；装不进时，它比 DRAM 分层高 11–25%，比全 HBM 的最高可持续吞吐高 39% [KNOWN, HIGH，厂商自报，无人复现]。所有性能数字都是 MiniMax 在自家模型、自家负载回放、模拟的推测解码接受率上测的，GPU 型号和盘型号没有披露，权重未发布，截至 12-08 没有任何独立复现 [KNOWN, HIGH]（[GitHub API](https://api.github.com/repos/MiniMax-AI/MFlashKV/issues?state=all)、[vlsi.kr](https://www.vlsi.kr/en/minimax-m4-ssd-kv-cache-verdict-en/)）。对持有人的判断，证据支持一半：「今天这种以太网加远端固态盘的形态」带有明显的妥协成分，但「分层」本身不是妥协，NVIDIA 在 2026-03 已经把闪存 KV 层做成正式产品，而单颗加速器的 HBM 容量在 B300→Rubin 这一代是零增长 [INFERRED, MED]。对内存需求：截至 12-08，没有任何预测机构、内存厂商或可查到的卖方报告因 KV 卸载下调过 HBM 需求；NAND 一侧有厂商背书的增量说法，但 TrendForce 11-16 已把 2027 年 NAND 判为供过于求 [KNOWN, HIGH]（[TrendForce](https://www.trendforce.com/research/download/RP261116WI)）。持有人目前不持有内存股，本报告不改变任何动作。

**对上面结论最强的反驳。** 第一，持有人可能是对的：MFlashKV 相对 DRAM 分层只快 11–25%，这点优势靠的是 2026 年服务器 DDR5 每 GB 涨到与 HBM 同一量级；内存价格若按伯恩斯坦的说法在 2028 年前后正常化，加上封装内闪存或光互连内存池到位，这个具体设计会被替换 [INFERRED, MED]。第二，独立文献的主流立场与 MiniMax 相反——一篇综述的原话是「Tier for reuse across steps, never for reads within a step」（[arXiv 2609.30854](https://arxiv.org/html/2609.30854)），MFlashKV 是靠自己的稀疏注意力结构绕开这句话的，无法外推到别家模型 [INFERRED, MED]。第三，「没有人下调 HBM 需求」不等于「没有影响」：Rubin Ultra 的每卡 HBM 容量已在供给压力下被评估降配（[TrendForce 2026-08-04](https://www.trendforce.com/presscenter/news/20260804-13166.html)），KV 卸载会让这种降配的性能代价变小，两者方向一致，只是没有来源把它们连起来 [INFERRED, LOW]。

## MFlashKV 改的是模型，不是给现成模型加一块盘

**它没有「预测」。** 论文把「先预测、错了再补读」归给对照系统 Janus，自己的做法是把选择提前并固定下来：第 ℓ 层的索引器用第 ℓ−2 层进入 MoE 之前的隐状态算出 Top-k 块（k = 128，每块 16 个 token），注意力直接消费这个结果，没有第二遍选择 [KNOWN, HIGH]。原文是「prefetched and consumed selections always agree and no corrective read ever enters the critical path; preserving task quality requires adaptation」（[论文 p.13](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)）。所以不存在「预测失误」这个事件；存在的是「读盘来不及」：注意力会等，不丢块，延迟上升 [KNOWN, HIGH]（论文 p.10–12）。

**代价写在同一句话里：要改模型并继续训练。** 不训练直接把索引挪两层，RULER-32K 多键检索从 81.8% 掉到 70.2%；不训练直接做 4 倍索引池化，掉到 28.2% [KNOWN, HIGH，厂商自报]（论文 p.4、p.9）。继续训练约 4,200 亿 token 后恢复到切换前水平 [KNOWN, HIGH，厂商自报]（论文 p.27）。因此它只适用于按这种方式训练过的块稀疏注意力模型；论文没有任何稠密注意力实验，也没有声称能用于稠密模型 [INFERRED, HIGH]。稠密注意力每步要读全部历史 KV，一个 328 GB 的会话即使经 64 GB/s 的 PCIe Gen5 x16 读一遍也要约 5 秒，物理上不可行 [COMPUTED, HIGH]（数字来自 [arXiv 2609.30854](https://arxiv.org/html/2609.30854)）。

**HBM 里留什么。** 权重、运行时缓冲、活跃会话的全部压缩索引键、固定驻留的 sink 块与局部块，以及一个跨层跨请求共享的 HBM 缓存池；固态盘池存完整 KV 历史，按 4 KiB 块条带化分布在 NVMe 上，经 RDMA 访问；「Host DRAM is not a KV tier」[KNOWN, HIGH]（论文 p.11）。主 KV 每 token 每层 256 字节（FP8，键值共享一个向量），16 个 token 恰好一个 4 KiB 块；索引压缩后每 token 每层 18 字节 [KNOWN, HIGH]（论文 p.14）。第 0、1 层的 KV 留在 HBM，不走盘 [KNOWN, HIGH]（论文 p.13）。prefill 阶段也不走这条路：活跃 prefill 请求把完整 KV 放在 HBM，事后异步写回盘 [KNOWN, HIGH]（论文 p.11）。按平均 114.4K token 的请求算，每层约 7,150 个块，每个 token 每层选 128 块，约 1.8% [COMPUTED, MED；未计固定驻留的块，是本报告的推算，不是 MiniMax 的说法]。

**开源出来的只是传输层。** 仓库是让 GPU 内核直接读写 NVMe 4 KiB 块的 I/O 引擎，两个后端（NVIDIA Hopper 及更新，经 DOCA GPUNetIO 与 RoCEv2；华为 Ascend 950），另有一个独占接管 NVMe 控制器的内核模块 [KNOWN, MED，摘要级]（[仓库](https://github.com/MiniMax-AI/MFlashKV)）。论文第 5 节的前瞻索引器、第 6 节的缓存规划器和模型权重都不在仓库里，外部无法用它复现端到端数字 [INFERRED, MED]。

**它不是第一个在解码期把 KV 放到闪存上的系统。** FlexGen（2023）、InstInfer（2024）、HILOS（ASPLOS'26）、KVSwap（2025）都更早，KVSwap 的摘要里连「用内存里的紧凑元数据预测要预载哪些条目」都有 [KNOWN, MED，只读了摘要页]（[InstInfer](https://arxiv.org/abs/2409.04992)、[HILOS](https://arxiv.org/abs/2502.09921)、[KVSwap](https://arxiv.org/abs/2511.11907)）。这些是离线批处理或端侧场景。在「交互式云端服务，并声称逐 token 延迟与全 HBM 持平」这个组合上，没有查到更早的公开声明，但检索不完整，不能排除遗漏 [INFERRED, LOW–MED]。

## 每个头条数字的口径：全部厂商自测，零复现

下表每一行的「谁测的」都是 MiniMax，「独立复现」都是没有。论文的对照设计算认真（DRAM 对照是加强版，所有系统用同一个已适配模型），但 Janus 是 MiniMax 自己在 M4 上重新实现的，推测解码的接受率是模拟的（每个草稿 token 以 0.8 的概率被接受），输出 token 是回放录好的而非现场生成 [KNOWN, HIGH]（论文 p.21–22）。GPU 型号与数量、单卡 HBM 容量、盘型号与容量，论文都没有写：未查到。

| 流传的说法 | 准确数值 | 对比对象与条件 | 出处 | 独立复现 |
|---|---|---|---|---|
| 「吞吐高 39%」 | 1.39 倍（53.8K 对 38.8K tokens/s） | 中位 TPOT ≤25 ms 约束下，各系统能达标的最高吞吐；对全 HBM 与 HiCache 都是 1.39 倍，对 DRAM 版是 1.25 倍。≤20 ms 约束下是 47.6K 对 38.8K，即 1.23 倍 | 论文 p.22–23 表 3 [KNOWN, HIGH] | 无 |
| 「47,600 对 2,100」 | 47.6K 对 2.1K tokens/s | 1,152 并发会话，全 HBM 已超出容量、被逐出的历史反复重算、prefill 饱和后的崩溃点。同一负载 DRAM 版 42.9K（MFlashKV 高 11%），HiCache 38.6K（高 23%） | 论文 p.23 [KNOWN, HIGH] | 无 |
| 「中位 14.2 ms，与全 HBM 持平」 | P50 都是 14.2 ms；吞吐是全 HBM 的 99.3%（38.5K 对 38.8K） | 768 会话，KV 还装得进 HBM 的负载点。14.2 是从图 13(c) 柱上读的 | 论文 p.22 [KNOWN, MED，图上读数] | 无 |
| 「HBM 级速度」 | 同批量下为全 HBM 的 95.1–97.5% | 去掉容量因素后的同批量对比，即它比全 HBM 慢 2.5–4.9% | 论文 p.24 [KNOWN, HIGH] | 无 |
| 读盘停顿 | 768 会话 1.7%；1,152 会话 0.8%；1,536 会话 0.3%；1,920 会话 0.2% | 占解码时间的比例；同样的盘上 Janus 在 768 会话是 23.4% | 论文 p.22–23 [KNOWN, HIGH] | 无 |
| 尾延迟 | 1,152 会话 P50 / P90 / P99 = 17.1 / 19.9 / 24.7 ms；DRAM 版 19.5 / 22.8 / 28.5；768 会话 P99 为 20.6，对全 HBM 的 20.2 | 按请求统计的 TPOT 分位数 | 论文图 13 [KNOWN, MED，图上读数] | 无 |
| 缓存命中率 | 稳态 91.5%；全局池平均 93.8%；无限缓存 95.2%；预热把单请求命中率从 81.6% 提到 90.5% | 去重后未命中率随负载从不到 0.9% 升到 2.32% | 论文 p.16–18、p.24 [KNOWN, HIGH] | 无 |
| 「内存成本低 176 倍」 | 220 ÷ 1.25 = 176 | 图 1 上两个每 GB 单价相除（HBM $220，固态盘 $1.25）。论文正文没有「176×」这句话，没有给单价的来源和日期，没有做任何总成本计算 | 论文 p.1、p.3 [COMPUTED, HIGH] | 无；第三方价格重算为 24–40 倍，见冲突表 |
| 「华为上快 3 倍」 | 3 倍 | M4 跑在华为 950DT 上，对 Kimi K3.1 跑在 NVIDIA GB300 上，每用户 100 token/秒一个工作点；Kimi 的数字引自 SemiAnalysis，不是 MiniMax 自测 | [博客](https://www.minimax.io/blog/m4) [KNOWN, MED，摘要级] | 无；[vlsi.kr](https://www.vlsi.kr/en/minimax-m4-ssd-kv-cache-verdict-en/) 判为「厂商声明，待验证」 |
| 「每 token KV 降 4 倍」 | 4 倍 | 相对 MiniMax 上一代模型 | [博客](https://www.minimax.io/blog/m4) [KNOWN, MED，摘要级] | 无 |
| 质量不掉 | AIME、MMMU-Pro 相对基线 −0.49 到 +1.13 个百分点；DeepSWE 40.22 → 43.48 | 「基线」是不带前瞻、不带索引压缩的 M4 稀疏模型，不是稠密注意力；没有方差、重复次数或置信区间 | 论文 p.26–27 表 5、表 6 [KNOWN, HIGH] | 无 |

三个读法要点。其一，「47,600 对 2,100」约 23 倍，不能读成固态盘比 HBM 快 23 倍，那是全 HBM 被塞爆的失效点；公平的同负载对比是对 DRAM 版的 11% [INFERRED, HIGH]。其二，「3 倍华为」至少有三个自变量（模型、芯片、KV 方案），不能归因到 MFlashKV [INFERRED, MED]。其三，质量表回答的是「两处改动相对原稀疏模型有没有掉点」，没有回答「MSA2 相对稠密注意力损失多少」；那份对比在 M4 技术报告里，文件超过抓取上限，未读到 [INFERRED, HIGH]。MRCR-512K 在切换前后都只有约 10–11%，说明 M4 的稀疏注意力在这类任务上本来就弱，论文没有讨论 [INFERRED, MED]。

独立文献没有一篇给出「解码中途从固态盘读 KV 而延迟不变」的实测 [INFERRED, MED]。Tutti 是实机测量（2×H100，Llama3-8B），做的是前缀缓存的恢复，写入推迟到解码空隙里做；它测得现有 LMCache 的固态盘路径 GPU 空等超过总推理延迟的 70%，自己的方案把空等压到平均约 25 ms，但前缀占比极高时 DRAM 重新领先最多 20.6%，且只报平均延迟、没有 p95/p99 [KNOWN, HIGH]（[arXiv 2605.03375](https://arxiv.org/html/2605.03375)）。唯一带尾部信息的固态盘对 DRAM 实测来自一份厂商赞助评测：回访会话 TTFT 中位 DRAM 0.6 s、固态盘 0.8 s，11 次里最差值 DRAM 0.8 s、固态盘 3.2 s，样本太小只能作方向参考 [KNOWN, MED，工具转述，厂商赞助]（[StorageReview](https://www.storagereview.com/review/the-token-efficient-path-for-long-context-inference-kv-cache-offload-to-flash)）。

## 坏处：重新训练、只适用稀疏注意力、写入磨损没人算过

**论文自己承认的局限散落在正文里，没有专门一节。** 小批量时早期层会卡读（「a layer can still be waiting for KV when it is ready to compute attention」）；缓存配额压到 4K 时低于每步 294–311 个不同块的需求，步时间涨 3.8–5.6 倍；有些未命中靠加缓存消不掉，冷启动第一步读盘量约为稳态的 12 倍 [KNOWN, HIGH]（论文 p.13、p.17、p.23–24）。现有服务器的 PCIe 拓扑是瓶颈：固态盘接口的聚合峰值带宽只有 GPU 接口的四分之一，论文提的改进布局尚未实现 [KNOWN, HIGH]（论文 p.29–30）。扩展性测试的自我限定是「demonstrate stable post-admission service latency, not linear sustained throughput or guaranteed model deadlines」[KNOWN, HIGH]（论文 p.29）。「已部署在生产系统」只有一句话，没有数据 [KNOWN, HIGH]（论文 p.5）。首 token 时延（TTFT）论文没有报告：未查到。硬件门槛是 Hopper 以上 GPU 加 RoCEv2 网卡加可独占的 NVMe，或者 Ascend 950 [KNOWN, MED，摘要级]（[仓库](https://github.com/MiniMax-AI/MFlashKV)、[issue #3](https://github.com/MiniMax-AI/MFlashKV/issues/3)）。

### 写入寿命：额定每天 1–3 次全盘写，已公开的 KV 写入量落在 1.6–11 次

论文完全没有谈盘的磨损、DWPD、TBW 或更换成本，只给了格式和写入语义（低优先级队列、带 FUA）[KNOWN, HIGH]（论文 p.21）。下面先列额定值与别处公开的写入量，再给从 MiniMax 论文推出来的数。

| 项目 | 数值 | 性质 | 来源 |
|---|---|---|---|
| KIOXIA CM7-V 3.2 TB（TLC）额定 | 3 DWPD | 论文引厂商规格 [KNOWN, HIGH] | [arXiv 2608.11668](https://arxiv.org/html/2608.11668) |
| Solidigm D7-PS1030 12.8 TB（TLC）额定 | 3 DWPD | 工具转述 [KNOWN, MED] | [StorageReview](https://www.storagereview.com/review/the-token-efficient-path-for-long-context-inference-kv-cache-offload-to-flash) |
| Solidigm D7-PS1010 15.36 TB（TLC）额定 | 1 DWPD（五年口径）；另有三年口径 1.66 | 片段 [KNOWN, LOW–MED] | [Solidigm](https://www.solidigm.com/products/data-center/d7/ps1010.html) |
| Solidigm D5-P5336（QLC）额定 | 0.42–0.60 DWPD | 片段 [KNOWN, LOW–MED] | [Solidigm](https://www.solidigm.com/products/data-center/product-briefs/d5-p5336-product-brief.html) |
| 阿里百炼生产轨迹回放，8×H100、12 TB 闪存层 | 48–140 TB/天，折合 12.8 TB 池的 3.75–10.9 DWPD | **仿真**，两小时轨迹线性外推到全天；DWPD 为 [COMPUTED, HIGH] | [arXiv 2608.11668](https://arxiv.org/html/2608.11668) |
| 4×RTX PRO 6000、8×12.8 TB、LMCache 实际落盘 | 持续 1.9 GB/s，即 164 TB/天；RAID10 约 3.2 DWPD，RAID0 约 1.6 DWPD | 实测，**厂商赞助**；换算为 [COMPUTED, HIGH] | [StorageReview](https://www.storagereview.com/review/the-token-efficient-path-for-long-context-inference-kv-cache-offload-to-flash) |
| Seagate × SK hynix 估计 | 每 GPU 每天约 92 TB，反推约 69.7 KB/token | 厂商外推的上限估计 [KNOWN, LOW–MED]；反推为 [COMPUTED, HIGH] | [Seagate 白皮书](https://www.seagate.com/gb/en/resources/enabling-inference-at-massive-scale-with-hybrid-storage-for-kv-cache-offloading/) |
| MFlashKV，每 token 落盘主 KV | 256 B × 66 个卸载层 = 16,896 B ≈ 16.5 KiB | [COMPUTED, HIGH]，输入来自论文 p.13–14 | [论文](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf) |
| MFlashKV，1,920 会话点的写入速率 | 70.0 请求/秒 ×（0.65K 新输入 + 0.77K 输出）≈ 99,400 新 token/秒；× 16,896 B ≈ 1.68 GB/s ≈ 145 TB/天；摊到 32 块盘约 4.5 TB/盘/天 | [COMPUTED, MED]；假设每个新 token 的每层 KV 恰好写一次、没有跨会话去重、没有重写；论文没有给这个数 | 同上 |

MFlashKV 的 DWPD 算不出来，因为盘的容量未知。4.5 TB/盘/天这个量级，落在几 TB 的盘上是每天约 1 次全盘写，落在十几 TB 的盘上是零点几次；这句话只能当提示，不能当结论 [INFERRED, LOW]。可以确定的是三份别处的公开测算口径不同（策略筛过的落盘量、实际落盘量、生成量上限），不能相加或平均，但都指向「等于或高于企业级 TLC 的 3 DWPD 额定值」，放到 QLC（0.4–0.6 DWPD）上超额 3–27 倍 [COMPUTED, MED]。业界的应对是只把会被再读的块落盘：NVIDIA Dynamo KVBM 默认开启落盘过滤，只有访问频次 ≥ 2 的块才写盘，理由写的就是「extend SSD lifespan」[KNOWN, MED–HIGH，工具转述]（[Dynamo KVBM 指南](https://docs.nvidia.com/dynamo/v1.2.1/user-guides/kv-cache-offloading)）。LaFlash（**仿真**）的原话是「recomputation is fundamentally incompatible with NAND-based retention」，且它所有配置都先假设把数据保持期从 3 年放宽到 3 天换 10 倍耐久 [KNOWN, HIGH]（[arXiv 2611.22746](https://arxiv.org/html/2611.22746)）。「缓存可丢弃，磨坏了只是重算」这个辩护在经济上是否成立，取决于换盘成本占每 token 成本的比例，没有找到任何公开核算：未查到。

## 持有人的假设成立一半：管道确实是瓶颈，但 HBM 没有在变大

持有人的判断是「AI 发展需要把数据交换做得更快，这个方案有妥协的意味」。前半句证据充分，后半句要拆开看。

### 证据支持的一半：带宽竞赛是真的，闪存是更便宜而不是更快

单颗加速器的 HBM 带宽在 Blackwell→Rubin 这一代从 8 TB/s 涨到 19.2 TB/s，2.4 倍 [KNOWN, HIGH]（[ServeTheHome 2026-10-31](https://servethehome.com/nvidia-updates-rubin-gpu-specs-as-first-production-hardware-arrives)）。其他层与它的差距如下，全部是用来源数字相除 [COMPUTED, HIGH]：一颗 Rubin 的 HBM 带宽是一块 PCIe 6.0 企业盘（28 GB/s）的约 686 倍，是一块 PCIe 5.0 盘（14 GB/s）的约 1,371 倍，是一柜 24 块 PCIe 6.0 盘（672 GB/s）的约 28.6 倍，是一个 800G 网口（100 GB/s，未扣协议开销）的 192 倍，是一个 16 通道 MRDIMM-12800 插槽（1,638.4 GB/s）的约 11.7 倍（盘的数字见 [StorageReview](https://www.storagereview.com/review/micron-9650-pro-first-look)）。固态盘从 PCIe 5.0 到 6.0 是 2 倍，同期 HBM 是 2.4 倍，差距没有缩小 [COMPUTED, MED]。

先卡住的是网络，后才是盘。ServeTheHome 的表格给 Rubin 每颗 GPU 的横向扩展网络为 0.45 TB/s，照此算每颗 GPU 最多从外部吃进 450 GB/s，是它自己 HBM 带宽的 2.3%，而一柜盘的 672 GB/s 需要约 6.7 个 800G 口才送得出来 [COMPUTED, HIGH；单位存疑，见冲突表]。MiniMax 论文自己也承认固态盘接口的聚合峰值带宽只有 GPU 接口的四分之一 [KNOWN, HIGH]（论文 p.29–30）。VAST 也称多数卸载操作受网络而非存储限制 [KNOWN, LOW–MED，片段]（[VAST 博客](https://www.vastdata.com/blog/nvidia-dynamo-vast-scalable-optimized-inference)）。

MFlashKV 相对 DRAM 分层的优势只有 11–25%：同负载 1,152 会话是 47.6K 对 42.9K（+11%），25 ms 约束下的最高吞吐是 1.25 倍，对 HiSparse 的峰值吞吐高 25.3% [KNOWN, HIGH，厂商自报]（论文 p.5、p.22–23）。DRAM 版的瓶颈在表 3 里写的是「DRAM capacity」，不是速度。也就是说闪存赢在更大更便宜，不赢在更快 [INFERRED, HIGH]。这一条正面支持持有人「有妥协意味」的直觉：它是在快内存买不到、买不起的条件下做出来的。国产加速器的约束更硬：华为 950DT 是 144 GB、4 TB/s，容量是 Rubin 的 50%，带宽约 21%；美国对华 HBM 禁令在 2026-11-25 仍然有效，没有中国厂商能量产 HBM [KNOWN, HIGH；比值为 COMPUTED]（[Tom's Hardware 2026-11-25](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache)）。MiniMax 博客原话也是国内 HBM 资源相对有限 [KNOWN, MED]（[MiniMax 博客](https://www.minimax.cn/blog/m4)）。

### 证据不支持的一半：没有一条路线是让 HBM 装下一切

第一，单颗加速器的 HBM 容量已经停止翻倍。NVIDIA 这条线上 B200 192 GB → B300 288 GB 是 1.5 倍，B300 → Rubin 是 288 → 288，1.0 倍；Rubin 的带宽出货时还从 22 TB/s 下修到 19.2 TB/s，HGX Rubin NVL8 的容量从 2.3 TB 降到 2.0 TB [KNOWN, HIGH；倍数为 COMPUTED]（[ServeTheHome](https://servethehome.com/nvidia-updates-rubin-gpu-specs-as-first-production-hardware-arrives)）。AMD MI455X 是 432 GB [KNOWN, HIGH]（[AMD](https://www.amd.com/en/products/accelerators/instinct/mi400/mi455x.html)）。Rubin Ultra 的容量有三种互相冲突的报道，方向都在下调，见冲突表。

第二，NVIDIA 自己把闪存 KV 层做成了产品。它的分层是 G1 = GPU 的 HBM（放正在生成用的热 KV）、G2 = 主机内存、G3 = 本机固态盘、G4 = 共享存储，CMX 新增 G3.5：以太网连接、专为 KV 缓存优化的闪存层 [KNOWN, MED–HIGH，工具转述]（[NVIDIA 开发者博客 2026-03-16](https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai)）。占据最多 HBM 供给的厂商选择加一层闪存而不是等 HBM 变大 [INFERRED, HIGH]。但要注意它的用词是 CMX「extends GPU memory」，活跃 KV 仍在 HBM，块是在解码前预取回来的；NVIDIA 的公开材料不主张解码时直接从闪存读，性能声明只有无基线的「最高 5 倍」，没有具名最终客户 [KNOWN, MED–HIGH]（[NVIDIA CMX](https://www.nvidia.com/en-us/data-center/ai-storage/cmx/)）。

第三，高带宽闪存（HBF）是把分层搬近，不是取消分层。第一代目标每堆栈 512 GB、读带宽 1.6 TB/s，容量是一个 Rubin 上 HBM4 堆栈的约 14.2 倍、带宽约 0.67 倍，时延是微秒级对 HBM 的纳秒级 [KNOWN, MED，单一二手来源；倍数为 COMPUTED]（[Silicon & Systems](https://siliconandsystems.com/en/articles/hbf/)）。SanDisk 自己的定位是「complement HBM」，不在长期财务模型里 [KNOWN, HIGH]（[SanDisk 电话会](https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/)）。没有任何加速器厂商公开承诺采用：未查到。一篇**仿真**论文的结论反而是把固态盘换成更快的 HBF，平均端到端延迟升到 2–5.5 倍，因为 HBF 占掉了封装里 HBM 的位置；闪存读写延迟改善 3.75 倍，端到端延迟只动不到 1% [KNOWN, HIGH，仿真]（[arXiv 2608.11668](https://arxiv.org/html/2608.11668)）。这对「闪存够快就行」和「必须上更快的闪存」两种说法都是反证。

第四，2026 年底服务器 DDR5 每 GB 已经与 HBM 同价。按二手估算，DDR5 服务器条合约约 $15.6/GB（64 GB 条约 $1,000），现货 $29–44/GB；HBM 合约估算约 $12–20/GB [KNOWN, LOW–MED，聚合站与估算；换算为 COMPUTED]（[ITLDC](https://www.itldc.com/en/blog/server-ram-ssd-market-update-2026)、[Wccftech 2026-08-11](https://wccftech.com/nvidias-kyber-racks-to-sport-340-4tb-of-dram-with-hbm4e-priced-at-19-76-gb-and-each-rack-reportedly-priced-at-41-6-million/)）。把 KV 从 HBM 挪到主机内存在容量成本上几乎不省钱，真正省钱的只有挪到闪存这一步 [INFERRED, MED]。这同时是反向风险：这个经济性与内存涨价周期强相关，分层的长期理由要靠 24–40 倍这个结构性比值，不能靠 176 [INFERRED, MED]。

综合起来，更准确的表述是：**今天这种「以太网 + 远端固态盘 + 为此重训模型」的具体形态是妥协，分层本身不是** [INFERRED, MED]。将来被替换的是最慢那一段的介质和距离（远端固态盘 → 封装内闪存、光互连内存池、CXL 池），层数只会更多；光互连内存、CXL 池化、HBF、CMX 做的都是在 HBM 之外再造一层更大、更便宜、稍慢的内存 [INFERRED, MED]。

### 两种读法各自的证伪条件

下面的阈值和日期是本报告设定的检验点 [INFERRED]，依据的事件窗口来自来源：Rubin Ultra 目标 2027 下半年；HBF 样品按 SanDisk 口径 2027 日历年、按 Forbes 口径 2028 年初；伯恩斯坦称内存价格 2028 年前后正常化；TrendForce 称 NAND 合约价自 2Q27 起下跌。

| 读法 | 什么会证明它错 | 截止日 |
|---|---|---|
| 「是妥协，更快更大的硬件会把它消掉」 | Rubin Ultra 官方定稿的每卡 HBM 不超过 384 GB（相对 Rubin 的 288 GB 不到 1.4 倍） | 2027-12-31 |
| 同上 | HBF 仍没有任何加速器厂商公开承诺采用，或样品再度延期 | 2028-06-30 |
| 同上 | CMX 出现具名最终客户并有独立基准测试 | 2027-12-31 |
| 同上 | 至少一家美国前沿实验室公开在生产中采用稀疏注意力加闪存 KV | 2027-12-31 |
| 「是会长期存在的架构」 | Rubin Ultra 官方定稿的每卡 HBM 达到 768 GB 以上，且下一代路线图继续大幅提升（容量恢复翻倍） | 2027-12-31 |
| 同上 | M4 权重发布后仍没有第三方复现 MFlashKV 的 P99，或复现出的尾延迟明显差于论文 | 2027-06-30 |
| 同上 | 内存价格正常化后，新发表的系统把 DRAM 层而非固态盘层作为默认（MFlashKV 对 DRAM 只有 11–25% 的优势，这是它最薄的地方） | 2028-12-31 |
| 同上 | 出现公开的换盘成本核算，显示写入磨损使卸载不划算；或 CMX 到期仍无具名客户、无独立基准 | 2027-12-31 |

注意一点：HBF 成功不构成对「架构」读法的证伪，因为它本身就是闪存分层。

## 需求：没有一家机构因 KV 卸载下调 HBM，NAND 增量撞上 2027 年过剩

### 预测机构和厂商实际说了什么

**HBM。** TrendForce 2026-08-04 的口径是 2027 年 HBM 位出货同比 +50–60%，「仍不足以跟上需求增长」[KNOWN, HIGH]（[TrendForce](https://www.trendforce.com/presscenter/news/20260804-13166.html)）。美光 FQ4 2026 准备稿（一手 PDF）：已完成 2027 日历年绝大部分 HBM 位供给的协议并大幅涨价，预计行业 HBM 位出货到 2028 年增速高于常规 DRAM；同一份稿子把 KV 缓存卸载写成扩大固态盘可寻址市场的因素，没有任何关于软件降低 HBM 容量需求的内容 [KNOWN, HIGH]（[Micron](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf)）。SK 海力士 Q3 电话会：客户要的量是可供量的两倍以上，连同长约与在谈需求，DRAM 与 HBM 到 2029 年「实质上售罄」；NAND 负责人说 KV 缓存增长快到难以全放进 HBM 或 DRAM，分层架构将「create new demand for NAND」；公司自己就在卖分层软件 SALT-KV 和 CMM-Hybrid；电话会没有说分层会不会减少 HBM 需求 [KNOWN, MED，第三方文字稿]（[stockanalysis](https://stockanalysis.com/quote/krx/000660/transcripts/717350-q3-2026/)）。三星 2027 年 HBM 已签完 [KNOWN, LOW–MED，仅摘要]（[stockanalysis](https://stockanalysis.com/quote/krx/005930/transcripts/718820-q3-2026/)）。HBM 单卡容量唯一的下修信号来自供给侧：TrendForce 称 NVIDIA 自 3Q26 初起为 Rubin Ultra 评估更低容量的方案，原因是 2027 年 DRAM 短缺、12 层 HBM4e 的验证与良率、供应商握有定价权并大幅涨价，没有把软件或 KV 卸载列为原因 [KNOWN, HIGH]（[TrendForce 2026-08-04](https://www.trendforce.com/presscenter/news/20260804-13166.html)）。

**NAND。** 增量说法来自卖方和卖内存的人。SanDisk CEO：KV 缓存到本十年末约占 AI 数据中心闪存市场的三分之一；被问到每 XPU 的 NAND 容量时没有给数字 [KNOWN, HIGH，厂商自述]（[SanDisk 电话会](https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/)）。花旗（2026-01 转述）按每 GPU 16 TB 配比，推到 2027 年约 1.152 亿 TB，占全球 NAND 需求 9.3% [KNOWN, MED，二手转载]（[Tiger Brokers](https://www.itiger.com/news/1188485227)）；一份独立通讯的建模是轻度复用约 1 TB、基准约 4 TB，只有高并发长保留时才接近 16 TB [KNOWN, MED]（[456X research](https://456xresearch.substack.com/p/after-kv-cache-leaves-hbm-how-much)）。NVIDIA 官网没有公布每 GPU 或每 pod 的闪存容量 [KNOWN, HIGH]（[NVIDIA CMX](https://www.nvidia.com/en-us/data-center/ai-storage/cmx/)）。反方向的硬读数是 **TrendForce 11-16 的报告**：中国云厂商因 GPU 短缺、高库存、AI 变现乏力大幅削减 2027 年企业级固态盘订单，完全抵消北美云厂商的增量，市场转为供过于求且从 4Q26 起扩大，NAND 合约价提前一个季度、自 2Q27 起下跌；页面没有提 KV 缓存 [KNOWN, HIGH]（[TrendForce RP261116WI](https://www.trendforce.com/research/download/RP261116WI)）。国内报道的原话是「尚未查到任何一家存储公司因M4获得订单」[KNOWN, MED]（[21经济网](https://www.21jingji.com/article/20261205/herald/da8053b679c1660e71641436fa3df666.html)）。

**DRAM。** 美光：行业 DRAM 位出货 2027、2028 年约低 20% 区间且供给受限，单机容量增长率因供给紧张略低于此前预期 [KNOWN, HIGH]（[Micron](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf)）。伯恩斯坦 12-07 下调美光评级的论点是内存价格接近见顶并将在未来一年正常化，进入 2027 年常规 DRAM 的价格和量不如 HBM 有利，美光常规 DRAM 敞口大反成劣势；它保留了对 HBM 占比更高的三星和 SK 海力士的正面评级；读到的所有相关报道都没有 KV 卸载或 MiniMax 字样 [KNOWN, HIGH]（[CNBC 2026-12-07](https://www.cnbc.com/2026/12/07/micron-downgraded-by-bernstein-on-expected-dram-chip-pricing-peak-.html)、[韩国经济 TV](https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612080049)）。MFlashKV 对 DRAM 的直接含义只有论文那一句「Host DRAM is not a KV tier」：它跳过的恰恰是主机内存这一层 [KNOWN, HIGH]。

**股价归因。** 12-04 与 12-07 内存股连续下跌，查到的主流报道把原因归给 WSJ 报道的 OpenAI 营收失速、铠侠拟赴美上市、TrendForce 的 NAND 降价预期、伯恩斯坦下调美光、NVDA 延迟 10-Q 与出口限制。**没有一篇主流报道把任何内存股的涨跌归因于 MFlashKV，也没有查到任何点名 MFlashKV 的卖方报告** [KNOWN, HIGH]（[Yahoo Finance 2026-12-07](https://finance.yahoo.com/markets/article/nvidia-leads-chip-stocks-lower-micron-gets-a-downgrade-132823818.html)、[TipRanks 2026-12-04](https://www.tipranks.com/news/memory-stocks-micron-sandisk-and-sk-hynix-are-falling-in-pre-market-as-kioxia-eyes-u-s-listing-december-4)）。

### 以下是推断，不是任何来源的说法

**没有任何来源支持「卸载降低 HBM 需求」这个行业级命题。** 带数字的「KV 卸载使 HBM 需求下降 X%」的卖方或预测机构估计：未查到。能成立的只到「在 MiniMax 的架构上，单会话的 HBM 占用下降，方向可信，幅度未经独立验证」[INFERRED, MED]。

微软的生产轨迹给了一个比厂商口径更干净的论据：1.21 亿次以上模型调用的 M365 轨迹上，若把所有活跃会话的 KV 全留在 HBM，按 Llama-2-70B 的 KV 布局估算峰值需要约 501.8 TB HBM，而推理只占保留时间的 5.6%；内存预算紧到峰值十分之一时，LRU 逐出让 63% 的 Deep Research 调用要重算 [KNOWN, MED]（[arXiv 2610.22863](https://arxiv.org/abs/2610.22863)）。全留 HBM 本来就不可行，所以卸载主要替掉的是「逐出后重算」所耗的 GPU 时间和「本来就不会买的 HBM」，不是采购计划里已有的 HBM [INFERRED, MED]。MiniMax 自己的 1,152 会话数据是同一件事：全 HBM 不是慢，是崩。

供给口径决定了时间：HBM 2027 年的出货量由供给而非需求决定，需求侧的效率改进最早体现在长约到期后的续约谈判，而不是 2027 年的出货数字 [INFERRED, MED]。若美国实验室大规模采用，影响先落在每卡 HBM 容量的增长斜率，不是绝对出货量 [GUESS, LOW]。

反弹方向有数据但不是因果。OpenRouter 2026 年 10 月总量 790 万亿 token，约为 1 月的 25 倍；代理式 API key 占 76%；中位缓存命中率由 6 月的 76.1% 升到 10 月的 90% 以上；每百万 token 混合价自 1 月起闭源模型 $1.21→$0.52（降 57%）、开源模型 $0.28→$0.084（降 70%）[KNOWN, HIGH；降幅为 COMPUTED]（[OpenRouter](https://openrouter.ai/data/october-2026)）。量增 25 倍对价降约 60% 是相关，同期还有模型能力提升和代理产品普及；把它当作需求弹性的证据属于 [INFERRED, post-hoc, LOW]。没有来源把它量化成 HBM 的净效应：未查到。

定价方向也与「HBM 减量、NAND 增量」相反：这几天跌得最多的是 NAND 名字 SanDisk，伯恩斯坦保留的恰恰是 HBM 占比高的两家 [INFERRED, MED]。12-04 的下跌发生在 MFlashKV 开源之前，把这两天的跌幅说成由它引发是事后归因 [INFERRED, MED]。

采用面：这条路线在 HBM 受限的中国生态推进最快（DeepSeek 的稀疏注意力预印本、面向昇腾的开源卸载项目、阿里云团队参与的分层 KV 系统），NVIDIA TensorRT-LLM 里有一个默认关闭、卸载路径仍未实现的原型 PR [KNOWN, LOW–MED，仅摘要]（[alphaxiv 2609.19969](https://www.alphaxiv.org/abs/2609.19969)、[TensorRT-LLM PR #19502](https://github.com/NVIDIA/TensorRT-LLM/pull/19502)）。OpenAI、Anthropic、Google、Meta、Moonshot、智谱是否在生产中采用：未查到可信证据。

### 对持有人：不改变任何动作

持有人目前不持有内存股，上面没有一条读数构成动作理由。如果日后重看 MU、SNDK 或 SKHY，先重新核对这些假设 [INFERRED]：HBM 长约续签时的量与价有没有下修，以及长约里是否含量价重谈条款（未查到）；Rubin Ultra 及之后一代定稿的每卡 HBM 容量；是否有美国前沿实验室公开采用稀疏注意力加闪存 KV；TrendForce 所说 2Q27 起的 NAND 合约价下跌是否兑现，中国云厂商的企业级固态盘订单是否恢复；每 GPU 实际配了多少固态盘（花旗的 16 TB 对独立建模的 4 TB，按后者算 2027 年增量约为前者的四分之一，[COMPUTED, LOW]）；KV 写入的磨损是否转成可见的换盘需求（没有公开核算）；服务器 DDR5 与 HBM 每 GB 的价差。对 MU 另加一条：伯恩斯坦所指的常规 DRAM 敞口；对 SNDK 另加一条：HBF 样品是否在 2027 日历年送出；对 SKHY 另加一条：「到 2029 年实质售罄」是公司口径，未见独立核对。

## 来源冲突对照表

| 事项 | 说法一 | 说法二 | 说法三 | 本报告采用 |
|---|---|---|---|---|
| 发布日期 | M4 博客 12-04（[vlsi.kr](https://www.vlsi.kr/en/minimax-m4-ssd-kv-cache-verdict-en/) 转述）；另一摘要称 MiniMax 股价「周四」即 12-03 大涨，暗示 12-03（[TechTimes](https://www.techtimes.com/articles/332244/20261205/chinas-minimax-launches-m4-ai-model-cache-ssds-huawei-chips-no-outside-speed-test.htm)，仅摘要） | 仓库创建 12-05（[GitHub API](https://api.github.com/repos/MiniMax-AI/MFlashKV/issues?state=all)）；仓库 5 个 commit 全部标 12-06（[commits](https://github.com/MiniMax-AI/MFlashKV/commits/main)，摘要级） | X 上宣布开源 12-06 或 12-07（[Medium](https://medium.com/data-science-in-your-pocket/minimax-mflashkv-skip-gpu-use-ssd-for-ai-model-06664c44978f)，仅摘要）；Wccftech 12-07 引「Today we're open-sourcing」（[Wccftech](https://wccftech.com/minimax-open-sources-mflashkv-nvme-ssd-kv-cache-engine-ai-inference/)） | 这是五个不同事件的日期，不必择一：模型 12-03/04，仓库 12-05 建、12-06 提交，公开宣布 12-06/07。论文正文没有印日期。精确到日的归属未核实 [MED] |
| MSA2 覆盖几层 | 博客：68 层注意力全部采用 MSA2（[博客](https://www.minimax.io/blog/m4)，摘要级） | 论文：M4 有「four dense layers (layers 0–3)」，第 0、1 层的 KV 留在 HBM（论文 p.13） | — | 未能调和。可能是「采用 MSA2 架构」与「该层是否做稀疏选择」的口径差异；M4 技术报告未读到 [INFERRED, MED] |
| 「0.2%」是什么 | 论文里唯一的 0.2% 是 1,920 会话时读盘停顿占解码时间的比例（论文 p.23）[KNOWN, HIGH] | MiniMax 官方 X 帖标题片段：「只有约 0.2% 的……留在 HBM」，原帖打不开（HTTP 402），分母不明（[X 帖](https://x.com/MiniMax_AI/status/2129781908368441380)）[KNOWN, LOW] | 用论文数字粗算：单请求 HBM 缓存 0.27 GiB 对全量主 KV 约 1.98 GB，约 14%，未计索引 [COMPUTED, MED] | 「单请求 KV 留在 HBM 的字节比例是 0.2%」与论文数字不相容，除非分母是整个固态盘池里所有暂停会话的历史。分母：未查到 |
| 成本比 | MiniMax 图 1：$220 ÷ $1.25 = 176（论文 p.1） | 第三方价格重算：HBM3E 约 $12–12.8/GB、HBM4 约 $16、HBM4E $19.76，对企业级固态盘约 $0.50/GB，为 24–40 倍；2027 年预测 48–88 倍 [COMPUTED, MED；输入均为二手或估算，LOW–MED]（[Wccftech 2026-08-11](https://wccftech.com/nvidias-kyber-racks-to-sport-340-4tb-of-dram-with-hbm4e-priced-at-19-76-gb-and-each-rack-reportedly-priced-at-41-6-million/)、[Silicon Analysts](https://siliconanalysts.com/data/hbm-pricing)） | $220 可能是整卡价格摊到每 GB 的系统口径 [GUESS, LOW] | 写作「MiniMax 自估 176 倍；按第三方合约估算约 24–40 倍」。$220 比第三方 HBM 价高 11–18 倍，口径与来源：未查到 |
| HBF 样品时间 | SanDisk 2025-08 新闻稿：2026 下半年送首批样品，2027 年初出设备样品（[SanDisk](https://www.sandisk.com/company/newsroom/press-releases/2025/2025-08-06-sandisk-to-collaborate-with-sk-hynix-to-drive-standardization-of-high-bandwidth-flash-memory-technology)） | SanDisk 2026-10 电话会：首颗裸片 FQ1 流片，2027 日历年送样（[电话会](https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/)） | Forbes FMS 2026 报道：完整规范 2027 年初，样品 2028 年初（[Forbes](https://www.forbes.com/sites/tomcoughlin/2026/08/21/high-bandwidth-flash-advances-at-the-2026-fms-conference/)，页面 403，仅摘要） | 以最新的公司口径（2027 日历年）为准，这已比 2025 年的口径晚；2026 下半年的样品是否送出：未查到 |
| Rubin Ultra 每卡 HBM | 原始设计 1 TB、16 堆栈（[Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/nvidia-demonstrates-rubin-ultra-tray-worlds-1st-ai-gpu-with-1tb-of-hbm4e)） | 缩到 768 GB（[cryptobriefing](https://cryptobriefing.com/nvidia-rubin-ultra-hbm4e-kyber-2027/)，来源质量低）；美银 Kyber 数字折合每颗约 864 GB [COMPUTED, MED] | 384 GB、32 TB/s（[personastack](https://ainews.personastack.ai/posts/nvidia-rubin-ultra-dual-die-redesign-reticle-limit-2026)，来源质量低） | 不采用任何单一数字 [LOW]。可确认的只有 TrendForce 08-04：低容量方案在评估，最终规格未定。NVIDIA 官方最终规格：未查到 |
| SanDisk 12-07 跌幅 | −9.4% 至 $92.82（[invezz](https://invezz.com/ng/news/2026/12/07/why-are-memory-stocks-sndk-micron-sk-hynix-falling-today/)，原文 403，仅摘要） | 「跌超 11%」（[富途晨报](https://news.futunn.com/en/post/1006708859/xiao-k-morning-brief-tesla-and-spacex-terminate-merger-negotiations)，正文空白，仅摘要） | 行情挂件 $90.37 / −11.41%，时间未注明（[KuCoin 转载页](https://www.kucoin.com/news/insight/SNDK/6b12ae89e73ff40007f2e67a)） | 三口径不一，待用行情源核实 [LOW] |
| Rubin 横向扩展网络带宽的单位 | ServeTheHome 表格写 0.45 TB/s，按字节抄录，得 HBM 带宽的 2.3%、比值 42.7 倍 | 若原表实为比特口径，折合约 56 GB/s，相关比值要乘 8 | — | 按字节口径写，并保留疑问；未能对上 NVIDIA 原始规格页 |
| 预取命中率有没有公布 | vlsi.kr（12-06）：「MiniMax has published no prefetch hit rate」 | 论文报告了命中率（稳态 91.5% 等）、未命中率和读盘停顿占比 | — | 以论文为准。vlsi.kr 只依据博客、仓库和技术报告写成，可能早于论文入库 [INFERRED, MED]；它说的「未公布写入寿命」与论文一致 |
| 「提前两层预测」 | SemiAnalysis X 帖、vlsi.kr、多数媒体：提前两层预测或选出要读的块 | 论文：不是预测，是训练出来的单阶段选择，无校正读 | — | 以论文为准 [HIGH] |
| M4 每 token KV 字节 | vlsi.kr 推算 17,408 B（68 层 × 256，INT8） | 本报告推算 16,896 B（66 个卸载层 × 256，仅落盘部分） | — | 两者口径不同，不冲突；部署精度 MiniMax 未确认 |
| 仓库 issue 数 | 页面显示 2 个 open issue（摘要级） | API：全部 issue/PR 共 3 条，含已关闭的 #1 macOS Metal 后端 PR | — | 以 API 为准；没有任何复现或性能质疑类 issue |
| TrendForce 4Q26 企业级固态盘合约价 | 环比 +15–20%（[TrendForce](https://www.trendforce.com/research/download/RP261030MH)，搜索摘要） | 二手站写 +23–28%（[tech-insider](https://tech-insider.org/enterprise-ssd-prices-q4-2026-nand-supplier-race/)，仅摘要） | — | 未核实，两者并列 [LOW] |
| OpenRouter 缓存占比 | OpenRouter：中位缓存命中率 10 月 90% 以上 | 独立分析：截至 9-27 当周缓存输入占全部 token 的 79%（[blindsightai](https://blindsightai.substack.com/p/the-story-of-agentic-is-the-story)，仅摘要） | — | 分母不同，不直接冲突 |
| SK 海力士 HBM4 出货起点 | 2026-02 春节后开始向 NVIDIA 出货（[Seoul Economic Daily](https://en.sedaily.com/finance/2026/02/10/sk-hynix-to-ship-hbm4-this-month-set-to-remain-nvidias)） | Q2 大批量出货；另有 6 月底才实际出货的说法（搜索摘要） | — | 并列保留，未见海力士原文 |
| Tutti 论文内部 | 双卡实验 128K 前缀 TTFT 155.743 s 对 207.12 s | 同一节 640K 前缀「最佳 TTFT 1.2 s」 | — | 两个数量级对不上，原文如此，未见解释（[arXiv 2605.03375](https://arxiv.org/html/2605.03375)） |

## 此前回答里说错或说得不准的地方

此前在对话中给持有人的回答是在没有读论文的情况下写的。下面逐条对照笔记里的一手材料。

| 编号 | 此前的说法 | 判定 | 笔记显示的事实 |
|---|---|---|---|
| 1 | MFlashKV「提前两层预测，预测错了就卡住」 | **错（机制）**；后半句不准 | 没有预测，也没有预测失误。选择是训练出来的、一次定稿，「no corrective read ever enters the critical path」。会卡住的情形是读盘来不及：注意力等待、不丢块，读盘停顿占解码时间 0.2–1.7% [KNOWN, HIGH，厂商自报]（论文 p.10–13、p.22–23）。真正的代价是必须重训模型，这一点此前没说 |
| 2 | 「只有约 0.2% 留在 HBM」 | **未证实，且按该口径大概率错** | 论文里的 0.2% 是 1,920 会话时的读盘停顿占比。X 帖标题片段确有「约 0.2%……留在 HBM」字样但原帖没读到，分母不明 [LOW]。用论文数字算，单请求 HBM 缓存约占全量 KV 的 14%，还没算索引、固定块和前两层 [COMPUTED, MED] |
| 3 | 「MiniMax 只报了中位延迟，没报尾延迟」 | **错** | 图 13 有 TPOT P50 / P90 / P99 三栏，四个负载点、五个系统都有 [KNOWN, MED，图上读数]。没报的是 TTFT、方差与重复次数。这个错误在二手材料里也有（vlsi.kr），独立证据笔记沿用了它，论文一手核对后不成立 |
| 4 | 「基线不公平，只比了全 HBM」 | **错**；但流传的头条数字确实挑了最有利的对照 | 对照有五个系统：全 HBM、HiCache（HBM + DRAM）、加强版 DRAM、同样用固态盘的 Janus、MFlashKV，全部用同一个已适配模型 [KNOWN, HIGH]（论文 p.21–22）。真正的缺口是：没有 CXL 对照，没有「多买 GPU」一档，Janus 是 MiniMax 自己重实现的，GPU 型号未披露。「47.6K 对 2.1K」是失效点对比，这一点此前的怀疑方向是对的 |
| 5 | KV 写入约每 token 0.5 MB，47,600 tokens/s 下约 24 GB/s、每天约 2 PB | **错，高估约 14–30 倍** | 0.5 MB 是 Llama-3.1-405B 这类稠密模型 BF16 的量级（516,096 B，[arXiv 2609.30854](https://arxiv.org/html/2609.30854)），不是 M4。M4 落盘主 KV 是 16,896 B ≈ 16.5 KiB 每 token，小约 30 倍 [COMPUTED, HIGH]。写入应按新 token（新输入加输出）算：1,920 会话点约 99,400 token/秒，约 1.68 GB/s，约 145 TB/天 [COMPUTED, MED]。24 GB/s 与 2 PB/天各高估约 14 倍 |
| 6 | HBM 与固态盘的带宽差「两个数量级」 | **不准，取决于比的是什么** | 单颗 Rubin 对单块 PCIe 6.0 盘是 686 倍，对 PCIe 5.0 盘是 1,371 倍，接近三个数量级；对一柜 24 块盘是 28.6 倍；对一个 800G 网口是 192 倍 [COMPUTED, HIGH]。综述论文的口径是 PCIe Gen5 x16 比 B200 的 HBM 低 125 倍（[arXiv 2609.30854](https://arxiv.org/html/2609.30854)）。应当给出比较对象，而且先卡住的是网络 |
| 7 | 「此前的生产系统只卸载暂停的会话，MFlashKV 的新意是会话内卸载」 | **前半句基本成立，后半句错** | 已有生产系统（Dynamo KVBM、LMCache、VAST、WEKA、DeepSeek 磁盘缓存）卸载的确实是前缀和被挤出的块，在 prefill 时取回 [KNOWN, HIGH]。但解码期把 KV 放闪存在学术界 2023 年起就有（FlexGen、InstInfer、HILOS、KVSwap），论文自己的对照 Janus 和 HiSparse 也是同类 [KNOWN, MED]。MFlashKV 可能是第一个在交互式云服务上声称延迟与全 HBM 持平的 [INFERRED, LOW–MED]，其新意在于改模型来消除校正读 |
| 8 | 「HBM 容量增长的论点被削弱，增量转向 NAND」 | **没有来源支持前半句；后半句只有方向** | 没有任何预测机构、厂商或可查到的卖方报告因 KV 卸载下调 HBM。2027 年 HBM 出货由供给决定。NAND 增量有厂商背书，但 TrendForce 11-16 判 2027 年 NAND 供过于求，中国云砍单抵消北美增量。微软轨迹显示卸载替掉的主要是重算，不是计划中的 HBM |
| 9 | 「两条路线（把管子加宽，与少走管子）不冲突，容量和带宽都继续涨」 | **前半句成立，后半句不准** | 所有加宽管子的路线都是在加层，不冲突 [INFERRED, MED]。但「容量继续涨」在 NVIDIA 这条线上本代不成立：B300 → Rubin 是 288 → 288 GB，Rubin 带宽还被下修 13%，Rubin Ultra 的容量说法在下调 [KNOWN, HIGH] |
| 10 | 以「分层一旦出现就很少被撤回」作为倾向「架构」的主要理由 | **未证实**，笔记里没有任何来源支持这条经验法则 | 应当换成有证据的理由：每卡 HBM 容量本代零增长；NVIDIA 把闪存 KV 层产品化；按第三方价格的成本比 24–40 倍；HBF 本身就是分层；全留 HBM 的峰值需求在微软轨迹上是约 500 TB 量级。结论方向没变，但此前给的理由不成立 |

## Conclusion

读完一手材料后，这件事的重心从「固态盘能不能当 HBM 用」移到了「模型愿不愿意为存储层改结构」。MFlashKV 真正的新东西不在盘上，而在把存储延迟写进了训练目标：注意力层被训练成提前两层交出读取清单。这是持有人「妥协」直觉里最有分量的证据——为了绕开一根窄管子去改模型，付出约 4,200 亿 token 的继续训练，换来的只是对 DRAM 分层 11–25% 的优势——但它同时说明分层已经深到模型架构这一层，这种东西不会因为下一代盘快一倍就消失。更值得跟踪的不是 MFlashKV 本身，而是三个还没有读数的变量：Rubin Ultra 定稿的每卡 HBM 容量、M4 权重发布后有没有人复现出 P99、以及有没有美国实验室跟进稀疏注意力。

对需求的认识变化在于分母。卸载替掉的不是采购计划里的 HBM，而是「逐出后重算」烧掉的 GPU 时间和本来就买不起的那 500 TB；所以它首先是一个 GPU 利用率故事，其次才是内存故事，而且在 2027 年这两种内存的数字分别由 HBM 的供给上限和 NAND 的过剩决定，都轮不到它。

## 未查到 / 待核

- X 帖 [x.com/MiniMax_AI/status/2129781908368441380](https://x.com/MiniMax_AI/status/2129781908368441380) 全文、发帖日期、评论：打不开（socket closed、HTTP 402），未绕过。「0.2%」的分母：未查到。
- M4 技术报告 PDF（MSA2 的完整推导、对稠密注意力的质量对比）：文件超过抓取上限，未读到。
- MFlashKV 的 arXiv 版本；minimax.io 博客的发布日期与署名；Hugging Face 上的 M4 模型卡：未查到。
- 评测用的 GPU 型号与数量、单卡 HBM 容量、固态盘型号、单盘容量、接口代际：论文未写。因此 MFlashKV 的 DWPD 无法推出。
- CXL 对照、「加 GPU」对照、TTFT、评测方差与重复次数与置信区间、1M token 上下文的质量评测（表里最长到 512K）：论文没有。
- 盘磨损、TBW、写放大、更换周期、每 token 存储成本、历史 KV 的保留期与回收策略、掉电或坏盘时的恢复细节：论文没有。
- 图 1 两个单价（$220、$1.25）的来源、取价日期、计算口径：未查到。
- 任何第三方基准、复现或工程师的技术批评；Reddit、X、知乎、微信公众号上的讨论；SemiAnalysis 的 Kimi K3.1 基线原文；SemiAnalysis 就 MFlashKV 对 HBM 需求的正式文章：未查到。
- 仓库 README、DESIGN.md、issue、博客都只拿到摘要加片段引句，未逐字核对；M4 仓库 4 个 open issue 的内容没看；issue #3 对依赖的描述未对照代码核实。
- 图 13 柱上的数字（14.2 ms 及各分位数）是从页面图像读的，分辨率有限。
- 三篇独立论文（Tutti、HBF Sucks?、LaFlash）均为预印本，是否被会议接收、作者单位：未查到；三篇都没有 p99 分布。FlexGen 原文未读；InstInfer、HILOS、KVSwap 只读了摘要页。
- CMX / BlueField-4 是否按「2026 下半年」出货、具名最终客户、实际带宽与时延、独立基准、每 pod 闪存容量的一手数字：未查到。
- 字节跳动、百度、阿里云自身的 KV 分层实现细节；华为 UCM 的实测数字；Pure Storage 的实测数字：未查到。
- OpenAI、Anthropic、Google、Meta、Moonshot、智谱是否在生产中采用稀疏注意力或 KV 上固态盘：未查到可信证据。
- Rubin Ultra 的 NVIDIA 官方最终规格；SK 海力士与美光 HBM4E 的每堆栈官方数字；AMD MI500、TPU 8、Trainium4 的 HBM 配置：未查到。
- ServeTheHome 表格里 Rubin 横向扩展网络 0.45 TB/s 的单位（字节还是比特）：未能对上 NVIDIA 原始规格页。
- HBF：2026 下半年样品是否送出、哪家加速器厂商承诺采用、擦写次数与功耗与时延数字、OCP 规范原文、三星与铠侠与美光的表态：未查到。Forbes 文章 403。
- HBM、服务器 DDR5、企业级固态盘的 TrendForce 美元合约价（订阅内容）；企业级 TLC 与 QLC 分别的每 GB 价格：未查到。本文所有绝对价格都是二手或估算。capitalandcompute.net 抓取被拦。
- 2026 年 HBM 出口管制是否有正式修订、「许可例外」的确切条款、2026-12-31 这个日期的含义：未查到一手确认，《联邦公报》页面被拦。950DT 是否已在 2026 Q4 出货、950PR 是否为真 HBM：未核实。
- 带数字的「KV 卸载使 HBM 需求下降 X%」估计；HBM 长约是否含量价重谈条款；AI 推理占企业级固态盘需求增长的拆分；2027 年 NAND 充足率的具体数值；Omdia 与 Counterpoint 的 2026 年版 HBM 收入预测：未查到。
- 把写入量折成「每百万 token 的换盘成本」的公开分析：未查到。
- SanDisk 12-07 的精确跌幅（三口径不一）；MiniMax 股价 12-03 的涨幅（仅摘要）；铠侠、Pure Storage、江波龙等在 12-04 至 12-08 的归因性报道；StreetInsider 关于伯恩斯坦的文章（403）：待核。
- 三星 Q3 电话会与铠侠业绩只看到摘要；三星 IR PDF 未打开；美光问答部分只见摘要。
- 美光 FQ1 2027 财报日期 12-17 只见搜索摘要（[cryptobriefing](https://cryptobriefing.com/bernstein-downgrades-micron-price-target-760/)），待核；这是下一个能问到管理层对此看法的公开场合。
- OpenAI、Anthropic、Google 2026 年缓存定价变动未对上官方价目页；生产环境平均上下文长度的行业级时间序列：未查到。

## Sources

### 一手（论文、仓库、公司公告与电话会、官方文档、机构自己发布的预测与数据）

- MiniMax，MFlashKV 论文 PDF（35 页，全文已读）：https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf
- MiniMax，MFlashKV 仓库、commits、DESIGN.md、issue #2、#3（摘要级）：https://github.com/MiniMax-AI/MFlashKV ；https://github.com/MiniMax-AI/MFlashKV/commits/main ；https://github.com/MiniMax-AI/MFlashKV/blob/main/DESIGN.md ；https://github.com/MiniMax-AI/MFlashKV/issues/2 ；https://github.com/MiniMax-AI/MFlashKV/issues/3
- GitHub 公开 API（issue 列表）：https://api.github.com/repos/MiniMax-AI/MFlashKV/issues?state=all
- MiniMax，M4 仓库（摘要级）：https://github.com/MiniMax-AI/MiniMax-M4
- MiniMax，M4 博客（摘要级）：https://www.minimax.io/blog/m4 ；https://www.minimax.cn/blog/m4
- MiniMax 官方 X 帖（未读到全文）：https://x.com/MiniMax_AI/status/2129781908368441380
- Tutti，arXiv 2605.03375（全文，实机测量）：https://arxiv.org/html/2605.03375
- HBF Sucks?，arXiv 2608.11668（全文，仿真）：https://arxiv.org/html/2608.11668
- LaFlash，arXiv 2611.22746（全文，仿真）：https://arxiv.org/html/2611.22746
- Building py-kvcache，arXiv 2609.11744（全文）：https://arxiv.org/html/2609.11744
- The KV Cache Is the New Memory Wall，arXiv 2609.30854（综述，推导值）：https://arxiv.org/html/2609.30854
- 微软 M365 生产轨迹论文，arXiv 2610.22863：https://arxiv.org/abs/2610.22863
- InstInfer，arXiv 2409.04992；HILOS，arXiv 2502.09921；KVSwap，arXiv 2511.11907；LMCache，arXiv 2510.09665（均只读摘要页）：https://arxiv.org/abs/2409.04992 ；https://arxiv.org/abs/2502.09921 ；https://arxiv.org/abs/2511.11907 ；https://arxiv.org/abs/2510.09665
- 稀疏 KV 相关预印本（仅摘要）：https://www.alphaxiv.org/abs/2609.19969 ；https://arxiv.org/pdf/2611.22280 ；https://arxiv.org/pdf/2608.07009 ；https://arxiv.org/pdf/2609.36938 ；https://arxiv.org/pdf/2611.07542
- Mooncake，USENIX FAST'25 论文与 IETF 幻灯片（片段）：https://usenix.org/system/files/fast25-qin.pdf ；https://datatracker.ietf.org/meeting/126/materials/slides-126-iccrg-mooncake-disaggregated-architecture-for-llm-inference-00.pdf
- NVIDIA 开发者博客（CMX / 推理上下文存储，工具转述）：https://developer.nvidia.com/blog/introducing-nvidia-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai
- NVIDIA 新闻稿（BlueField-4；Spectrum-X 光电共封装）：https://nvidianews.nvidia.com/news/nvidia-bluefield-4-powers-new-class-of-ai-native-storage-infrastructure-for-the-next-frontier-of-ai ；https://nvidianews.nvidia.com/news/nvidia-spectrum-x-co-packaged-optics-networking-switches-ai-factories
- NVIDIA CMX 产品页：https://www.nvidia.com/en-us/data-center/ai-storage/cmx/
- NVIDIA Dynamo KVBM 用户指南 v1.2.1：https://docs.nvidia.com/dynamo/v1.2.1/user-guides/kv-cache-offloading
- NVIDIA 开发者博客（Blackwell Ultra）：https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era
- NVIDIA TensorRT-LLM PR #19502（仅摘要）：https://github.com/NVIDIA/TensorRT-LLM/pull/19502
- AMD MI455X 产品页、CDNA5 白皮书、MI450X 手册、EPYC 9006 文档：https://www.amd.com/en/products/accelerators/instinct/mi400/mi455x.html ；https://www.amd.com/content/dam/amd/en/documents/products/technologies/cdna/amd-cdna5-whitepaper.pdf ；https://www.amd.com/content/dam/amd/en/documents/products/accelerators/instinct/amd-instinct-mi450x-brochure.pdf ；https://www.amd.com/content/dam/amd/en/documents/epyc-business-docs/other/5-reasons-amd-epyc-9006-sp7-server-cpus-for-the-agentic-era.pdf
- 美光 FQ4 2026 准备稿（PDF）：https://s25.q4cdn.com/621799436/files/doc_financials/2026/q4/Q4-FY26-Prepared-Remarks.pdf
- SK 海力士 Q3 2026 电话会（第三方文字稿）：https://stockanalysis.com/quote/krx/000660/transcripts/717350-q3-2026/
- 三星 Q3 2026 电话会（第三方文字稿，仅摘要）与 IR PDF（未打开）：https://stockanalysis.com/quote/krx/005930/transcripts/718820-q3-2026/ ；https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_3Q_conference_eng.pdf
- 三星 HBM4E 送样新闻稿：https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples
- SanDisk FQ1 2027 电话会（第三方文字稿）与 2025-08-06 新闻稿：https://www.fool.com/earnings/call-transcripts/2026/10/30/sandisk-sndk-q1-2027-earnings-call-transcript/ ；https://www.sandisk.com/company/newsroom/press-releases/2025/2025-08-06-sandisk-to-collaborate-with-sk-hynix-to-drive-standardization-of-high-bandwidth-flash-memory-technology
- TrendForce 新闻稿与报告页：https://www.trendforce.com/presscenter/news/20260804-13166.html ；https://www.trendforce.com/presscenter/news/20260730-13158.html ；https://www.trendforce.com/research/download/RP261116WI ；https://www.trendforce.com/research/download/RP260915MC ；https://www.trendforce.com/research/download/RP261030MH ；https://www.trendforce.com/research/download/RP260728RU ；https://www.trendforce.com/research/download/RP261119XH3 ；https://www.trendforce.com/insights/ai-inference-drives-memory-demand
- OpenRouter 2026 年 10 月数据：https://openrouter.ai/data/october-2026
- DeepSeek API 文档（磁盘上下文缓存）：https://api-docs.deepseek.com/guides/kv_cache
- 厂商自测与白皮书（VAST × Lablup、WEKA、Seagate × SK hynix、Dell、IBM、Oracle、华为、Solidigm 规格页）：https://www.vastdata.com/blog/vastdata-lablup-kvcache-offload-benchmark ；https://www.vastdata.com/blog/nvidia-dynamo-vast-scalable-optimized-inference ；https://www.weka.io/blog/ai-ml/weka-sets-a-new-bar-with-75x-faster-time-to-first-token-ttft/ ；https://www.weka.io/resources/infographic/speed-your-time-to-first-token-and-save/ ；https://www.seagate.com/gb/en/resources/enabling-inference-at-massive-scale-with-hybrid-storage-for-kv-cache-offloading/ ；https://www.dell.com/en-us/blog/dell-storage-engines-accelerating-ai-inferencing-with-powerscale-and-objectscale ；https://www.dell.com/en-us/blog/dell-and-nvidia-expand-the-horizons-of-ai-inference/ ；https://www.redbooks.ibm.com/docs/MD260021/MD260021.html ；https://blogs.oracle.com/ai-and-datascience/scaling-long-context-inference-on-oci-with-wekas-augmented-memory-grid ；https://e.huawei.com/en/solutions/storage/ai-storage/ai-inference-acceleration ；https://www.solidigm.com/products/data-center/d7/ps1010.html ；https://www.solidigm.com/products/data-center/product-briefs/d5-p5336-product-brief.html
- 华为主旨演讲（2025-09）：https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech
- Marvell 新闻稿与博客：https://www.marvell.com/company/newsroom/marvell-completes-acquisition-of-celestial-ai.html ；https://www.marvell.com/blogs/marvell-photonic-fabric-recognized-ai-compute-gamechanger.html
- Intel 新闻稿（MRDIMM）：https://newsroom.intel.com/data-center/new-ultrafast-memory-boosts-intel-data-center-chips
- 美国 BIS 新闻稿与《联邦公报》规则页（后者未抓到）：https://www.bis.gov/press-release/commerce-strengthens-export-controls-restrict-chinas-capability-produce-advanced-semiconductors-military ；https://www.federalregister.gov/documents/2024/12/05/2024-28270/foreign-produced-direct-product-rule-additions-and-refinements-to-controls-for-advanced-computing
- Hacker News 搜索 API：https://hn.algolia.com/api/v1/search?query=MFlashKV&tags=story
- SemiAnalysis X 帖（仅摘要）：https://x.com/SemiAnalysis_/status/2129754315351052398 ；https://x.com/SemiAnalysis_/status/2129759692046156082

### 二手（媒体报道、转述、聚合站、评论与通讯）

- vlsi.kr（AI 辅助写作，只依据厂商材料）：https://www.vlsi.kr/en/minimax-m4-ssd-kv-cache-verdict-en/ ；https://www.vlsi.kr/en/trainium3-tpu-inference-hbm-memory-cycle-7-facts-en/ ；https://www.vlsi.kr/en/custom-memory-threshold-en/
- Wccftech：https://wccftech.com/minimax-open-sources-mflashkv-nvme-ssd-kv-cache-engine-ai-inference/ ；https://wccftech.com/nvidias-kyber-racks-to-sport-340-4tb-of-dram-with-hbm4e-priced-at-19-76-gb-and-each-rack-reportedly-priced-at-41-6-million/
- ServeTheHome：https://servethehome.com/nvidia-updates-rubin-gpu-specs-as-first-production-hardware-arrives ；https://servethehome.com/micron-hbm3e-12-high-36gb-higher-capacity-ai-accelerators-shipping ；https://www.servethehome.com/intel-to-add-support-for-gen-2-mrdimms-and-faster-ddr5-rdimms-to-xeon-6-platform/?type=Enterprise ；https://www.servethehome.com/samsung-lpddr5x-pim-at-hot-chips-2026/
- Tom's Hardware：https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-chinas-memory-industry-in-2026-cxmt-and-ymtc-are-booming-but-hbm-remains-a-headache ；https://www.tomshardware.com/pc-components/gpus/nvidia-announces-blackwell-ultra-b300-1-5x-faster-than-b200-with-288gb-hbm3e-and-15-pflops-dense-fp4 ；https://www.tomshardware.com/pc-components/gpus/nvidia-demonstrates-rubin-ultra-tray-worlds-1st-ai-gpu-with-1tb-of-hbm4e ；https://www.tomshardware.com/pc-components/gpus/sk-hynix-preps-for-nvidia-blackwell-ultra-and-amd-instinct-mi325x-with-12-hi-hbm3e ；https://tomshardware.com/tech-industry/semiconductors/huawei-unveils-ascend-roadmap-backed-by-in-house-hbm ；https://www.tomshardware.com/tech-industry/sandisk-and-sk-hynix-join-forces-to-standardize-high-bandwidth-flash-memory-a-nand-based-alternative-to-hbm-for-ai-gpus-move-could-enable-8-16x-higher-capacity-compared-to-dram ；https://www.tomshardware.com/pc-components/ssds/worlds-first-pcie-6-0-ssd-enters-mass-production-with-28gb-s-speeds-micron-9650-series-ssds-support-air-and-liquid-cooling ；https://www.tomshardware.com/news/samsung-unveils-pcie-gen5-enterprise-ssds ；https://www.tomshardware.com/uk/tech-industry/nvidia-launches-bluefield-4-stx-storage-architecture-for-agentic-ai ；https://www.tomshardware.com/pc-components/dram/hot-chips-2026-samsung-makes-lpddr5x-smart-with-logic-unit-in-memory-lpddr5x-pim-is-3-01x-faster-than-lpddr5x-in-ai-inference-with-8x-the-bandwidth
- StorageReview：https://www.storagereview.com/review/the-token-efficient-path-for-long-context-inference-kv-cache-offload-to-flash ；https://www.storagereview.com/review/micron-9650-pro-first-look ；https://www.storagereview.com/review/samsung-pm1743-ssd-review ；https://www.storagereview.com/review/solidigm-122-88tb-d5-p5336-review-high-capacity-storage-meets-operational-efficiency ；https://www.storagereview.com/news/scaleflux-kv-cache-ssd-platform-claims-7-10-dwpd-and-200-fdp-streams ；https://www.storagereview.com/news/vast-data-and-amd-claim-9x-faster-time-to-first-token-with-kv-cache-offload-on-instinct ；https://www.storagereview.com/news/nvidia-spectrum-x-ethernet-photonics-enters-full-production-with-4x-fewer-lasers-and-a-five-vendor-cpo-supply-chain ；https://www.storagereview.com/news/samsung-cxl-memory-pooling-amd-ocp-2026-cmm-d-agentic-ai
- TrendForce 新闻转述：https://www.trendforce.com/news/2026/02/12/news-samsung-delivers-first-ever-commercial-hbm4-boosting-speeds-from-11-7%E2%80%AFgbps-to-13%E2%80%AFgbps/ ；https://www.trendforce.com/news/2026/05/29/news-samsung-starts-shipping-industry-first-hbm4e-samples-three-months-after-hbm4-mass-production-performance-up-over-20/ ；https://www.trendforce.com/news/2026/03/23/news-huawei-debuts-atlas-350-on-ascend-950pr-with-in-house-hbm-touting-2-8x-h20-performance/ ；https://www.trendforce.com/news/2026/11/12/news-memory-makers-reportedly-plan-new-price-hikes-while-ai-demand-widens-enterprise-consumer-divide/ ；https://www.trendforce.com/news/2026/08/26/news-samsungs-4nm-gaia-could-mark-first-pim-commercialization-in-ai-pcs-mass-production-as-early-as-2027/ ；https://www.trendforce.com/news/?p=63155
- Silicon & Systems（HBF，单一二手来源）：https://siliconandsystems.com/en/articles/hbf/
- Forbes（两篇，其中 FMS 2026 一篇 403）：https://www.forbes.com/sites/tomcoughlin/2026/08/21/high-bandwidth-flash-advances-at-the-2026-fms-conference/ ；https://www.forbes.com/sites/tomcoughlin/2026/01/16/icmsp-could-drive-additional-100eb-of-ai-storage/
- 股价与评级报道：https://finance.yahoo.com/markets/article/nvidia-leads-chip-stocks-lower-micron-gets-a-downgrade-132823818.html ；https://www.cnbc.com/2026/12/07/micron-downgraded-by-bernstein-on-expected-dram-chip-pricing-peak-.html ；https://www.tipranks.com/news/memory-stocks-micron-sandisk-and-sk-hynix-are-falling-in-pre-market-as-kioxia-eyes-u-s-listing-december-4 ；https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612080049 ；https://www.hankyung.com/article/2026120406586 ；https://news.nate.com/view/20261207n01376 ；https://invezz.com/ng/news/2026/12/07/why-are-memory-stocks-sndk-micron-sk-hynix-falling-today/ ；https://news.futunn.com/en/post/1006708859/xiao-k-morning-brief-tesla-and-spacex-terminate-merger-negotiations ；https://www.kucoin.com/news/insight/SNDK/6b12ae89e73ff40007f2e67a ；https://www.21jingji.com/article/20261205/herald/da8053b679c1660e71641436fa3df666.html ；https://cryptobriefing.com/micron-bernstein-downgrade-goldman-upgrade/ ；https://cryptobriefing.com/bernstein-downgrades-micron-price-target-760/ ；https://finance.yahoo.com/technology/ai/articles/ai-memory-stack-investors-know-234641961.html ；https://en.sedaily.com/world/2026/12/01/kioxia-faces-earnings-risk-as-nand-prices-set-to-fall
- MFlashKV 的转述报道（多数仅片段）：https://www.techtimes.com/articles/332244/20261205/chinas-minimax-launches-m4-ai-model-cache-ssds-huawei-chips-no-outside-speed-test.htm ；https://medium.com/data-science-in-your-pocket/minimax-mflashkv-skip-gpu-use-ssd-for-ai-model-06664c44978f ；https://runtimewire.com/article/minimax-open-sources-mflashkv-to-move-model-kv-cache-from-hbm-to-ssds ；https://en.gamegpu.com/news/zhelezo/minimax-otkryla-iskhodnyj-kod-mflashkv-i-snizila-stoimost-pamyati-dlya-ii-v-176-raz ；https://agihunt.info/p/1a24e7ee2a37038d7362f0fe4be ；https://aicoder.com/news/news-20261207-minimax-mflashkv-open-source-msa2-arxiv-nvme-offload ；https://ai.info/news/minimax-open-sources-mflashkv-ssd-cache ；https://finance.biggo.com/news/a6125acc-7652-4bb9-853a-3304f5f9de9e ；https://ultimatemove.eu/en/mflashkv-ssd-kv-cache/ ；https://dev.to/max_quimby/ssd-spill-how-open-models-break-nvidias-memory-wall-51l6
- 需求与预测的转述：https://www.itiger.com/news/1188485227 ；https://456xresearch.substack.com/p/after-kv-cache-leaves-hbm-how-much ；https://404kresearch.substack.com/p/the-ai-memory-demand-landscape-the ；https://404kresearch.substack.com/p/can-high-bandwidth-flash-break-the ；https://www.theinvestor.co.kr/article/10669806 ；https://tech.yahoo.com/ai/articles/analyst-claims-nvidia-rubin-soak-113035335.html ；https://www.blocksandfiles.com/flash/2026/11/02/kioxias-ssd-revenues-explode/5306907 ；https://kr.investing.com/news/stock-market-news/article-2201550 ；https://gloom.sh/stocks/sndk/transcripts/q2-2026 ；https://www.benzinga.com/news/26/09/62095451/transcript-micron-technology-q4-2026-earnings-conference-call ；https://app.siliconanalysts.com/analysis/2024-2028-ai-gpu-shipment-and-capacity-forecasts-hbm-advanced-packaging-and-what ；https://fourweekmba.com/ai-hbm-prices-seen-up-121-as-sk-hynix-buyers-shift-to-8-hi/ ；https://finance.biggo.com/news/R2qLh54BYH_ypPqOvy4R ；https://shattered.io/hbm-memory-shortage-23-percent-dram-wafers-nears-30-percent-2027-trendforce/ ；https://tyriantrade.com/social/home/post/7ddd9a7b-7b03-45ac-875d-3c1d61334a73 ；https://counterpointresearch.com/en/insights/HBM-Demand-for-AI-Server-Compute-ASICs-to-Grow-35x-by-2028 ；https://finance.biggo.com/news/b05c3c02-a1ec-4790-b34d-9ea83df02f47 ；https://tech-insider.org/enterprise-ssd-prices-q4-2026-nand-supplier-race/ ；https://blindsightai.substack.com/p/the-story-of-agentic-is-the-story ；https://www.developersdigest.tech/blog/how-to-cut-llm-api-bill-2026 ；https://www.unite.ai/openai-cuts-api-prices-on-its-two-cheaper-gpt-5-6-tiers/ ；https://stocktwits.com/news-articles/markets/equity/sk-hynix-samsung-shares-dip-in-korea-after-deep-seek-debuts-ai-tech-that-uses-less-memory-micron-san-disk-hold-up/cZtXBNqRBGe ；https://www.bloomberg.com/news/articles/2026-03-27/ai-breakthrough-from-google-exposes-divide-in-memory-stocks ；https://github.com/XiangyuBi0519/TidalCache
- 价格与规格的聚合站和估算：https://siliconanalysts.com/data/hbm-pricing ；https://siliconanalysts.com/market-data/nand-flash-pricing ；https://axis-intelligence.com/hbm-market-statistics/ ；https://capitalandcompute.net/memory-prices/server/ ；https://www.itldc.com/en/blog/server-ram-ssd-market-update-2026 ；https://pricingrank.org/ssd-prices-tripled-2026-nand-shortage-trendforce-q4-forecast/ ；https://aiwiki.ai/wiki/tpu_ironwood ；https://cryptobriefing.com/nvidia-rubin-ultra-hbm4e-kyber-2027/ ；https://ainews.personastack.ai/posts/nvidia-rubin-ultra-dual-die-redesign-reticle-limit-2026 ；https://en.wikipedia.org/wiki/Feynman_(microarchitecture) ；https://epoch.ai/publications/huaweis-roadmap-to-2031
- 其他硬件与路线图报道：https://www.theregister.com/2026/02/13/samsung_and_micron_start_shipping/ ；https://en.sedaily.com/finance/2026/02/10/sk-hynix-to-ship-hbm4-this-month-set-to-remain-nvidias ；https://www.allaboutcircuits.com/news/jedec-officially-releases-hbm4-memory-standard ；https://www.storagenewsletter.com/2025/04/17/jedec-and-industry-leaders-collaborate-to-release-jesd270-4-hbm4-standard/ ；https://www.gsmarena.com/samsung_unveils_higher_capacity_hbm3e_memory_for_faster_ai_training_and_inference-news-61775.php ；https://www.techpowerup.com/341123/huawei-unveils-homegrown-hbm-and-ascend-950-bets-on-massive-superclusters ；https://www.techpowerup.com/343597/marvell-to-acquire-celestial-ai-for-usd-3-25-billion ；https://www.techpowerup.com/343529/tsmc-showcases-custom-c-hbm4e-n3p-logic-dies-target-double-efficiency ；https://www.phoronix.com/review/mrdimm-8800-12800-amd-epyc ；https://futurumgroup.com/insights/marvell-scales-ai-memory-to-48tb-behind-a-single-cxl-switch-at-fms-2026/ ；https://www.hpcwire.com/off-the-wire/marvell-introduces-structera-s-cxl-switch-for-rack-scale-memory-pooling-in-ai-infrastructure/ ；https://www.hpcwire.com/off-the-wire/jedec-previews-lpddr6-roadmap-expanding-lpddr-into-data-centers-and-processing-in-memory/ ；https://www.wing.vc/content/what-is-cxl ；https://techinsights.com/zh-tw/node/61957 ；https://techradar.com/pro/32-tb-ram-for-your-gpus-marvell-shows-revolutionary-photonic-fabric-memory-module-that-uses-light-to-link-up-to-16-gpus-and-slash-capex-but-nvidia-wont-stick-around-doing-nothing ；https://eastasiabrief.com/semiconductors/micron-taps-tsmc-custom-hbm4e-memory-taking-sk-hynix-495 ；https://newsletter.semianalysis.com/p/huawei-ascend-production-ramp ；https://imiel.dev/blog/china-cxmt-hbm3-memory-gap-2026-teardown
- 出口管制解读：https://www.csis.org/analysis/understanding-biden-administrations-updated-export-controls ；https://www.hklaw.com/en/insights/publications/2024/12/us-strengthens-export-controls-on-advanced-computing-items ；https://pacifictape.com/explainers/us-chip-export-controls-china-explained/ ；https://computelaw.blog/deals/export-control-compliance-advanced-ai-chips/

[RULES I BROKE]：(1) 报告写作规范要求正文不用列表、3–5 节；本文按仓库要求在末尾用了「未查到 / 待核」与「Sources」两个列表，并多出冲突表、纠错表和证伪表三节，节数超出。(2) 「两种读法的证伪条件」里的阈值与日期是本报告自行设定的 [INFERRED]，不来自任何来源。(3) 本文没有重新联网核对任何条目，全部依据四份研究笔记；笔记中标为「仅摘要」「工具转述」「摘要级」的条目已封顶 LOW–MED，但未能进一步核实。(4) 一处来源链接的网址本身含有分析师目标价数字（cryptobriefing 关于美光财报日期的那条），正文未引用该数字，链接按「保留来源」的要求保留。
