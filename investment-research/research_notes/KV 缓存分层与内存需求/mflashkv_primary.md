# MFlashKV（MiniMax）一手源核查笔记

> 核查日：2026-12-08。标签：[KNOWN]=一手源原文可见；[COMPUTED]=我用原文数字算的；[INFERRED]=推断；[GUESS]=无依据。置信度 HIGH/MED/LOW。
>
> **来源可得性（先读这一段）**
> - **论文 PDF 全文已读（35 页，逐页看的页面图像）**：`docs/MFlashKV-MiniMax.pdf`，下称「论文」。凡标「论文 p.N」的英文引句是我从页面上直接抄的。图 13 柱状图上的小数字是从图上读的，分辨率有限，单列标 MED。
>   链接：https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf
> - **仓库 README / DESIGN.md / issues / commits**：只拿到抓取工具的**转述摘要**加少量原句，不是逐字全文。凡来自这里的标「摘要级」。
> - **minimax.io/blog/m4**：能打开，但同样是摘要加原句引用，标「摘要级」。
> - **X 帖 https://x.com/MiniMax_AI/status/2129781908368441380**：打不开（第一次 socket closed，第二次 HTTP 402）。**全文未见**，没有绕过。
> - **M4 技术报告 PDF**（`MiniMax-AI/MiniMax-M4/docs/MiniMax_M4_Technical_Report.pdf`）：文件超过抓取工具 10 MB 上限，**未读到**。MSA2 的完整推导在这份报告里，本笔记对 MSA2 的描述全部来自 MFlashKV 论文的转述部分。
> - 没有运行本地仓库任何脚本。

---

## 1. 发布日期、作者、许可证、仓库、有没有 arXiv

### Takeaway
MFlashKV 是 2026-12-06 出现在 GitHub 的 MIT 许可仓库，附一份 35 页的仓库内 PDF 论文；未查到 arXiv 版本。开源的代码是 GPU 直接读写 NVMe 4 KiB 块的传输层，不是论文里的整套系统。

### Cited Findings
- [KNOWN, HIGH] 论文标题："MFlashKV: LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving"。作者 19 人，首位 Weiqi Xu，末位 Junjie Yan；单位为 "MiniMax, Peking University, University of Chinese Academy of Sciences"。页脚 "© 2026 MiniMax. All rights reserved"。论文正文**没有印日期**。— [论文 p.1](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)
- [KNOWN, MED，摘要级] 仓库 `main` 分支共 5 个 commit，全部归在 "Commits on Dec 6, 2026" 下：first init、Restore MIT license and README badges、Add MFlashKV paper and README badge、Add visible paper link to README、update ascend v2。— [commits](https://github.com/MiniMax-AI/MFlashKV/commits/main)
- [KNOWN, MED，摘要级] 许可证 MIT；抓取时 1.5k stars、129 forks、2 个 open issue。— [仓库首页](https://github.com/MiniMax-AI/MFlashKV)
- [KNOWN, MED，摘要级] README 对自己的描述："MFlashKV lets accelerator kernels read and write 4 KiB blocks on an NVMe SSD." 两个后端：NVIDIA CUDA（RoCEv2 RC 队列对，经 DOCA GPUNetIO，要求 Hopper 或更新、DOCA 3.4）和 Ascend 950 AIV（UDMA 队列）。另有内核模块 `mflashkv_target.ko` 独占接管选中的 NVMe 控制器。— [README](https://github.com/MiniMax-AI/MFlashKV)
- [KNOWN, MED，摘要级] DESIGN.md 只讲 IoLink 传输设计（IoBatch、submit_batches / finish_batches、两个后端），没有缓存规划器或模型部分。— [DESIGN.md](https://github.com/MiniMax-AI/MFlashKV/blob/main/DESIGN.md)
- [KNOWN, MED，摘要级] M4 仓库 README："we introduce MiniMax Sparse Attention 2 (MSA2) alongside MFlashKV, enabling runtime KV caches to be offloaded directly to SSDs without compromising latency."；"We will release the weights soon."；M4 为 2.74T 总参数、每 token 激活 66B、1M 上下文。— [MiniMax-M4 仓库](https://github.com/MiniMax-AI/MiniMax-M4)
- [KNOWN, HIGH] 论文参考文献把 MSA2 列为 "Xunhao Lai, Vito Zhang, Yufeng Yang, et al. MiniMax sparse attention 2: Hardware-efficient long-context modeling at frontier scale. Technical report, 2026a."（无 arXiv 号）；第一代 MSA 是 "arXiv preprint arXiv:2606.13392"。— [论文 p.32](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)

### Inferences
- [INFERRED, MED] 开源仓库 = 论文第 7 节的 GPU 驱动 I/O 引擎（issue/finish 两个内核）。论文第 5 节的前瞻索引器、第 6 节的缓存规划器、以及模型权重，在仓库里没有看到。外部无法用这个仓库复现论文的端到端数字。依据：README 与 DESIGN.md 摘要只谈块读写；M4 权重未发布。
- [INFERRED, MED] 发布日 = 2026-12-06（按 commit 日期），不是论文自述日期。

### Gaps
- arXiv 版本：未查到（两次搜索无结果）。
- minimax.io 博客的发布日期和署名：页面上没有。
- X 帖全文与发帖日期：未查到（页面打不开）。
- Hugging Face 上的 M4 模型卡：未查到；博客页脚只链到组织主页，权重尚未发布。

---

## 2. 机制：HBM 里留什么、SSD 上放什么、预取怎么做、MSA2 是什么、能不能用于稠密注意力

### Takeaway
这不是「预测」两层之后要读什么，而是**重新训练模型**，让第 ℓ 层的块选择直接由第 ℓ−2 层的隐状态算出，注意力直接消费这个选择，没有第二遍校正。因此它只适用于按这个方式训练过的块稀疏注意力模型；论文没有声称能用于标准稠密注意力。

### Cited Findings
- [KNOWN, HIGH] HBM 里留的东西（原文）："On each serving GPU, HBM holds model weights, runtime buffers, active sessions' full compressed index keys, pinned sink and local KV blocks, and one global HBM cache pool shared across all offloaded layers and requests." — [论文 p.11 §4.1](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)
- [KNOWN, HIGH] SSD 上放的东西："The disaggregated SSD pool stores complete KV histories striped in 4 KiB blocks across NVMe SSDs on serving and storage nodes, accessed uniformly over RDMA"；"Host DRAM is not a KV tier"。— 论文 p.11
- [KNOWN, HIGH] 前瞻选择："we train layer ℓ's indexer to explicitly determine its KV read set from the pre-MoE state of layer ℓ − 2. As the selected Top-k block IDs become a native single-stage index, MFlashKV eliminates target-layer re-indexing and prediction-induced corrective reads"。— 论文 p.4
- [KNOWN, HIGH] "Attention consumes I_ℓ without a second selection pass, so prefetched and consumed selections always agree and no corrective read ever enters the critical path; preserving task quality requires adaptation"。— 论文 p.13 §5.1
- [KNOWN, HIGH] 时间窗是 1.5 层："eliminating target-layer re-indexing and corrective reads while opening a 1.5-layer window"；预算公式 A_ℓ = T^MoE_{ℓ−2} + T^layer_{ℓ−1}。超时不丢块，只是等："attention waits on a readiness dependency, so a late read delays execution without ever dropping selected blocks."— 论文 p.10–12
- [KNOWN, HIGH] 稀疏注意力的形态：块级 Top-k 选择。"scores each 16-token candidate block ... to return the set I_ℓ of Top-k block IDs (k = 128)"；索引分支 16 个查询头、一个 128 维共享键头。— 论文 p.13
- [KNOWN, HIGH] 索引压缩：Softmax Pool 把每 4 个相邻索引键合成 1 个，并用 FP4 存。"Across a 16-token block, this shrinks index storage from 4,096 B in FP16 to 288 B, a 14.2× overall reduction"；折合 "18 B per token and layer"。压缩后的索引常驻 HBM。— 论文 p.14 §5.3
- [KNOWN, HIGH] 主 KV 格式：键值共享一个 256 维向量，FP8。"a 16-token block occupies 16 × 256 = 4,096 bytes ... one missing block is one aligned 4 KiB SSD read and one HBM slot"。— 论文 p.14 §5.4
- [KNOWN, HIGH] 哪些层不走 SSD："Layers 0 and 1 have no source two layers earlier; they index from their own inputs and keep their KV in HBM. Layers 2–5 draw their lookahead state from MiniMax-M4's four dense layers (layers 0–3)"。M4 共 68 层。— 论文 p.13、p.7
- [KNOWN, HIGH] 缓存规划器：每 GPU 一个精确 LRU 池，跨层跨请求共享；用 prefill 末尾最多 512 个 token 的选择来预热。预热效果："lifts the per-request hit rate from 81.6% to 90.5% and cuts decode-time SSD reads by 25%, trading them for a 512 MiB GPU-to-GPU RDMA transfer per request"。— 论文 p.17–18
- [KNOWN, HIGH] prefill 阶段不走这条路径：活跃 prefill 请求把完整 KV 放 HBM（"active prefill requests fit their full KV in HBM"），事后异步写回 SSD。— 论文 p.11
- [KNOWN, HIGH] 论文自己的定位限定在稀疏注意力：摘要第一句 "Sparse attention makes long-context LLM inference tractable"；相关工作写稠密 KV 系统的前提是 "read sets are known before execution. Sparse attention breaks this assumption"。— 论文 p.1、p.30
- [KNOWN, MED，摘要级] 博客原句："All 68 attention layers of M4 adopt our newly proposed sparse attention mechanism, MSA2 (MiniMax Sparse Attention 2)."；"During actual decoding, we offload the vast majority of the KV cache to SSDs, keeping only hot blocks and indices in HBM."；"per-token KV cache requirements are reduced by 4× compared with the previous version"。— [minimax.io/blog/m4](https://www.minimax.io/blog/m4)

### Inferences
- [INFERRED, HIGH] 「predicts two layers ahead」是不准确的转述。论文把「预测再校正」归给对照系统 Janus，MFlashKV 的卖点恰恰是不预测：早选的结果就是最终结果，代价是要改模型并继续训练。
- [INFERRED, HIGH] 不能直接套到标准稠密注意力 transformer 上：稠密注意力每步要读全部历史 KV，没有 Top-k 读集可言；而且即使是别家的稀疏模型，不做训练适配直接挪两层会掉精度（见第 5 节，RULER-32K 多键检索 81.8% → 70.2%）。论文没有任何稠密模型实验。
- [INFERRED, MED] 博客说「68 层全部采用 MSA2」，论文说 M4 有 "four dense layers (layers 0–3)"，两处表述不一致。可能是「采用 MSA2 架构」与「该层是否做稀疏选择」的口径差异，未能核实（M4 技术报告没读到）。

### Gaps
- **「约 0.2%」这个数字：在 MFlashKV 论文里没有以「留在 HBM 的比例」出现。** 论文里出现的 0.2% 只有一处，是 1,920 会话时的读停顿占比（"KV read stalls fall from 0.8% of decode rank time at 1,152 sessions to 0.3% at 1,536 and 0.2% at 1,920"，p.23）。博客摘要里也没有 0.2%。它可能来自 X 帖或 M4 技术报告，两者都没读到。**0.2% 的分母是什么：未查到。**
- [COMPUTED, MED] 用论文数字粗算，HBM 常驻部分远高于 0.2%：114K token 的请求，全量主 KV ≈ 114,000 × 256 B × 68 层 ≈ 1.98 GB；HBM 里 16K-token 缓存是 "0.27 GiB per request"（p.9），占比约 14%，还没算索引。所以 0.2% 不可能是「单请求 KV 留在 HBM 的字节比例」这个口径，除非分母是整个 SSD 池里所有暂停会话的历史。这是我的推算，不是 MiniMax 的说法。
- MSA2 的完整结构、训练目标、相对 MSA 一代的改动：只见 MFlashKV 论文的转述，原报告未读到。

---

## 3. 基准设置

### Takeaway
论文给了拓扑（3 个 prefill 实例 + 1 个 16 路数据并行的 decode 实例、4 个节点上 32 块 SSD、RoCEv2）和负载（429 条 DeepSWE 会话回放），但**没有写 GPU 型号、GPU 数量、单卡 HBM 容量、SSD 型号**。对照组有全 HBM、DRAM 两种、以及同样用 SSD 的 Janus；没有 CXL，没有「多买 GPU」这一档。

### Cited Findings
- [KNOWN, HIGH] 部署："three prefill instances pipeline MiniMax-M4, and one decode instance spans 16 data-parallel attention ranks with expert-parallel MoE. A five-layer draft model proposes seven tokens per step. All systems use the same 90% of GPU HBM for weights and KV. History resides on 32 SSDs across four nodes, accessed at queue depth 1,024 with round-robin arbitration." — [论文 p.21 §8.1](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)
- [KNOWN, HIGH] SSD 只有泛称："a disaggregated pool of 32 low-latency NVMe SSDs across four nodes over RoCEv2"。— 论文 p.7
- [KNOWN, HIGH] 负载（即所谓回放）："We replay 429 DeepSWE sessions (51,225 requests) in closed loop with ten replicas of each: a session issues its next turn after the recorded think time, and the server emits the recorded output tokens. On average, a request's 114.4K-token prompt consists of 113.8K tokens of session history plus 0.65K new input tokens, and the request generates 0.77K output tokens." — 论文 p.21
- [KNOWN, HIGH] 推测解码的接受率是**模拟的**："Speculative acceptance is simulated identically for all systems: each draft token is accepted with probability 0.8 until the first rejection, 4.16 tokens per decode step on average." — 论文 p.21
- [KNOWN, HIGH] 输出 token 是回放录好的（"the server emits the recorded output tokens"），不是现场生成后评分。— 论文 p.21
- [KNOWN, HIGH] 对照组（表 2）：All-HBM；HiCache（HBM + DRAM，SGLang 的分层缓存）；HiSparse（Host DRAM，实际以「MFlashKV (DRAM)」形式跑）；Janus（SSD）；MFlashKV（SSD）。— 论文 p.22
- [KNOWN, HIGH] DRAM 对照是加强版："it replaces the SSD pool with a 1.4 TB pinned host-memory store on each decode node ... It is thus a stronger DRAM baseline than HiSparse itself"。— 论文 p.21
- [KNOWN, HIGH] 所有对照用同一个已适配的模型："All baselines use the same adapted model as MFlashKV"。— 论文 p.22
- [KNOWN, HIGH] HBM 池容量只以 token 表示："the histories resident on each decode rank (about 7.7M tokens) exceed its 5.45M-token HBM pool, which holds about 48 requests of mean length (114K tokens)"。— 论文 p.23
- [KNOWN, HIGH] 会话规模背景："In our DeepSWE traces, a median session occupies 5.48 GB ... a two-node serving unit hosts 1,700–4,000 such sessions, requiring 9.4–21.9 TB, or 2.4–5.5× its 4 TB of DRAM."— 论文 p.6
- [KNOWN, MED，摘要级] 仓库支持的硬件是 NVIDIA Hopper 及更新、Ascend 950。— [README](https://github.com/MiniMax-AI/MFlashKV)

### Inferences
- [INFERRED, LOW] 论文评测用的可能是 NVIDIA 平台（文中用 "GPU"、"GPUDirect RDMA"、RoCEv2 这些词），但论文没有明说，不能当事实。
- [COMPUTED, MED] 单 rank HBM 的 KV 池大小：5.45M token × 256 B × 66 个卸载层 ≈ 92 GB（若按 68 层算 ≈ 95 GB）。这与图 1 上「All-HBM ~100GB」的标注量级一致，但论文没有直接给 GB 数，也不清楚一个 rank 对应几张卡。

### Gaps
- GPU 型号与数量、单卡 HBM 容量：未查到（论文未写）。
- SSD 型号、单盘容量、接口代际（PCIe Gen4/5）：未查到（论文未写）。
- CXL 对照、「加 GPU」对照：论文没有。
- 「M4 replay」这个叫法：论文里没有这个词，对应的是 DeepSWE 会话回放。

---

## 4. 结果原文

### Takeaway
流传的几个数字在论文里都能对上，但含义要收窄：「+39%」是在中位延迟 ≤25 ms 的约束下、对全 HBM 的最高可持续吞吐之比；「47,600 对 2,100」是全 HBM 在超出容量后崩溃的那个点，同一点上 DRAM 对照是 42,900。「176 倍」不是论文里的句子，是图 1 两个单价相除。

### Cited Findings
- [KNOWN, HIGH] 表 3（中位 TPOT 约束下的最高吞吐，K tokens/s）：All-HBM 38.8 / 38.8；HiCache 38.5 / 38.6；MFlashKV (DRAM) 42.9 / 42.9；Janus – / –；MFlashKV 47.6 / 53.8（≤20 ms / ≤25 ms）。瓶颈一栏：HBM capacity、Step time、DRAM capacity、Read stalls、MFlashKV 为 "–"。表注："MFlashKV is bounded only by the largest load we ran." — [论文 p.23](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)
- [KNOWN, HIGH] 「+39%」的出处："at a 25 ms median TPOT, MFlashKV achieves 1.25×, 1.39×, and 1.39× the highest qualifying throughput of MFlashKV (DRAM), HiCache, and all-HBM, respectively, while Janus meets the target at no load." — 论文 p.22
- [KNOWN, HIGH] 768 会话："At 768 sessions, MFlashKV reaches 99.3% of all-HBM throughput (38.5K versus 38.8K tokens/s). MFlashKV (DRAM) delivers comparable throughput at 37.0K tokens/s. Lookahead leaves MFlashKV waiting on reads for only 1.7% of decode time. Janus, on the same SSDs, waits for 23.4%"；"MFlashKV therefore delivers 1.71× its throughput at 48.9% lower median TPOT."— 论文 p.22
- [KNOWN, MED，图上读数] 768 会话的 14.2 ms：图 13(c) 上 MFlashKV (SSD) 与 All-HBM 的 TPOT P50 都标 14.2。正文没有单独写这个数。— 论文 p.22 图 13
- [KNOWN, HIGH] 1,152 会话："All-HBM collapses: evicted histories must be recomputed on their next turn, prefill saturates, and throughput falls to 2.1K tokens/s. HiCache instead restores evicted histories from host DRAM ... so its throughput stays at 38.6K tokens/s."；"MFlashKV ... its median TPOT rises by only 20.3% (to 17.1 ms), lifting output throughput by 23.6% to 47.6K tokens/s with just a 0.8% read stall."；"At the same load, MFlashKV (DRAM) delivers 42.9K tokens/s"。— 论文 p.23
- [KNOWN, HIGH] 更高并发："From 1,152 to 1,920 concurrent sessions, MFlashKV's mean decode batch size grows to 78.8 requests per rank, and its output throughput rises by 13% to 53.8K tokens/s. Throughput increases by only 4% from 1,536 to 1,920 sessions"。— 论文 p.23
- [KNOWN, HIGH] 同批量对比（去掉容量因素）："At equal batch, MFlashKV reaches 95.1–97.5% of all-HBM throughput."— 论文 p.24
- [KNOWN, HIGH] 对 HiSparse："MFlashKV delivers 25.3% higher peak end-to-end throughput."— 论文 p.5
- [KNOWN, HIGH] **尾延迟有报告**：图 13 有 TPOT P50 / P90 / P99 三栏，"TPOT percentiles are computed across requests"。
  - [KNOWN, MED，图上读数] 768 会话 P90：HBM 16.5、MFlashKV 16.7、DRAM 17.6、Janus 32.2、HiCache 17.1；P99：20.2、20.6、21.8、39.3、21.0。
  - [KNOWN, MED，图上读数] 1,152 会话 MFlashKV：P50 17.1、P90 19.9、P99 24.7；DRAM：19.5 / 22.8 / 28.5；Janus：35.5 / 41.3 / 50.7；HiCache：23.3 / 27.3 / 33.8。
  - [KNOWN, MED，图上读数] 1,536 / 1,920 会话 MFlashKV：P50 21.2 / 23.1，P90 24.7 / 26.6，P99 30.4 / 32.8；Janus：P50 41.1 / 45.9，P99 60.3 / 64.9。
- [KNOWN, HIGH] 命中率与未命中率有报告：稳态命中率 91.5%；全局池平均 93.8%，无限缓存 95.2%（图 10）；去重后未命中率 "rises from under 0.9% to 2.32%"，每 rank 每步读盘 "from 5.9 to 205.9 MB"（图 14b）；冷启动第一步 "reads about 12× as much as a steady-state step"。— 论文 p.16–18、p.24
- [KNOWN, HIGH] 存储侧延迟（表 1，µs，4 KiB 读）：本地 fio QD1 P50 32.3 / P99 37.1；远端单读 65.6 / 82.4；远端 64 块批量 137.0 / 155.7；远端串行 16 块 802.1 / 825.6。— 论文 p.7
- [KNOWN, HIGH] 扩展性测试的自我限定："Across 5.22 million measured calls, there are no I/O or data-validation errors and no service times above 5 ms."；"the concurrency results demonstrate stable post-admission service latency, not linear sustained throughput or guaranteed model deadlines."— 论文 p.29
- [KNOWN, HIGH] 成本数字只出现在图 1 与一句正文：图 1 标 GPU HBM "$220/GB"、Host DRAM "$10–34/GB"、Local SSDs 与 Disaggregated SSD Pool "$1.25/GB"；正文 "DRAM's cost (~22× more expensive than SSDs)"。— 论文 p.1、p.3
- [COMPUTED, HIGH] 「176 倍」= 220 ÷ 1.25 = 176。论文正文**没有** "176×" 这个说法，也没有给这两个单价的来源或日期。
- [KNOWN, MED，摘要级] 「3 倍」来自博客，比较对象不是 MFlashKV 本身：M4 在华为 950DT 上的吞吐对 Kimi K3.1 在 NVIDIA GB300 上（100 TPS），Kimi 数据 "cited from SemiAnalysis"；原句片段 "even though the 950DT has only 50% of the GB300's HBM capacity and 13% of its compute."— [minimax.io/blog/m4](https://www.minimax.io/blog/m4)

### Inferences
- [INFERRED, HIGH] 「47,600 对 2,100」（约 23 倍）不能当作「SSD 比 HBM 快 23 倍」。那是全 HBM 被塞爆后反复重算历史的失效点。同一负载下公平的对比是对 DRAM 对照（42.9K，+11%）和 HiCache（38.6K，+23%）。
- [INFERRED, HIGH] 「176 倍更低内存成本」只是每 GB 单价之比，不是系统总成本之比。它没有计入：RDMA 网卡、存储节点、SSD 写入磨损、仍然必须留在 HBM 的权重与索引与热缓存。论文没有做任何 TCO 计算。
- [INFERRED, MED] 「3 倍华为」是跨模型、跨硬件、对方数据取自第三方的比较，自变量至少三个（模型、芯片、KV 方案），不能归因到 MFlashKV。
- [INFERRED, MED] SSD 在 KV 能放进 HBM 时并不更快（768 会话 99.3%，同批量 95.1–97.5%）；它的收益全部来自容量，即能同时挂住更多暂停的会话。

### Gaps
- 首 token 时延（TTFT）：论文没有报告。prefill 侧的延迟只在动机部分讨论了索引器占比。
- 两个单价（$220、$1.25）的来源与取价日期：未查到。
- 博客里那张 `figures/M4.png` 的具体数字：没读到。
- X 帖里是否有额外数字：未查到。

---

## 5. 模型质量证据

### Takeaway
论文报告了检索和长上下文基准，而且明确承认：不重新训练就挪层或压索引会明显掉点；继续训练后恢复到切换前水平。但所有对照都是 M4 自家的稀疏变体之间比，**没有与稠密注意力的对比**。

### Cited Findings
- [KNOWN, HIGH] 不训练直接挪两层："directly substituting the pre-MoE state from two layers earlier without training adaptation reduces RULER-32K multi-key retrieval accuracy from 81.8% to 70.2%."— [论文 p.4](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)
- [KNOWN, HIGH] 不训练直接做 4× 平均池化："lowers RULER-32K multi-key retrieval accuracy from 81.8% to 28.2%"。— 论文 p.9
- [KNOWN, HIGH] 表 4（未适配的早期 32K 检查点，RULER-32K EM%）：Baseline MK 81.8 / QA-1 69.0 / QA-2 50.8 / VT 99.1 / CWE 63.3，SWE 24.75；「2-M Lookahead + Softmax Pool」（即 MFlashKV 的选择设计，未训练）MK 32.8 / QA-1 56.0 / QA-2 45.4 / VT 88.6 / CWE 48.5，SWE 24.54。— 论文 p.26
- [KNOWN, HIGH] 表 5（训练中途切换后的恢复，Pre-switch / Initial / Recovered）：RULER-32K MK 100.0 / 100.0 / 100.0；RULER-128K MK 98.0 / 97.6 / 99.8；RULER-256K avg 79.5 / 76.8 / 79.9；RULER-512K avg 78.5 / 70.2 / 78.2；LongBio-512K 71.7 / 64.6 / 72.1；MRCR-512K 10.5 / 11.0 / 10.8。— 论文 p.26
- [KNOWN, HIGH] 恢复所需训练量："recover from their initial post-switch dip within ~420B tokens to match or exceed pre-switch accuracy, while MRCR-512K remains stable throughout."— 论文 p.27
- [KNOWN, HIGH] 表 6（SFT 之后，Baseline / Lookahead Only / MFlashKV）：AIME 87.39 / 91.32 / 88.52；MMMU-Pro 73.86 / 74.23 / 73.37；DeepSWE 40.22 / 40.22 / 43.48。— 论文 p.27
- [KNOWN, HIGH] 结论句："MFlashKV staying within −0.49 to +1.13 percentage points on AIME and MMMU-Pro"；DeepSWE 上 "exceeding both Baseline and Lookahead by 3.26 percentage points"。— 论文 p.27
- [KNOWN, HIGH] 在 M4 上，免训练预测的漏选率远高于 Janus 自报："Although Janus reports recall above 96% on its models ... it misses 12.4%, 16.0%, and 18.0% of the blocks the layer actually selects ... and in the worst layers it misses about half (47–54%)."— 论文 p.10

### Inferences
- [INFERRED, HIGH] 表里的「Baseline」是「不带前瞻、不带索引压缩的 M4 稀疏注意力」，不是稠密注意力。所以这些数字回答的是「MFlashKV 的两处改动相对原稀疏模型有没有掉点」，没有回答「MSA2 相对稠密注意力损失多少」。
- [INFERRED, MED] RULER-512K avg 恢复值 78.2 低于切换前 78.5，MMMU-Pro 73.37 低于基线 73.86，都是零点几个百分点的小负差。论文没有给置信区间或多次运行的方差，所以表 6 里 DeepSWE 的 +3.26 也无法判断是否显著。
- [INFERRED, MED] MRCR-512K 只有约 10–11%，切换前后都很低。这说明 M4 的稀疏注意力在这类多轮共指任务上本来就弱，与 MFlashKV 无关，但论文没有讨论这一点。

### Gaps
- MSA2 对稠密注意力的质量对比：MFlashKV 论文里没有；论文称 "full architectural derivations and training ablations are detailed in MSA2"，那份报告没读到。
- 评测的方差、重复次数、置信区间：未查到。
- 1M token 上下文的质量评测：表里最长到 512K。

---

## 6. SSD 写入量与寿命

### Takeaway
论文完全没有谈盘的磨损、DWPD、TBW 或更换成本。它只给了格式（每 token 每层 256 字节）和写入语义（低优先级队列、带 FUA）。我按论文数字推算的写入量不小，但盘的容量未知，无法换算 DWPD。

### Cited Findings
- [KNOWN, HIGH] 每 token 每层主 KV = 256 字节（FP8 共享键值），16 token 一块 = 4,096 字节。— [论文 p.14](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)
- [KNOWN, HIGH] 写入路径："After a layer completes, its finished 16-token blocks are written to SSDs through the same submit chain as a read ... Writes use low-priority queues separate from critical-path reads, with bounded outstanding writes, so they never compete for the fetch window; the incomplete tail block stays pinned in HBM. Each write is issued with FUA (force unit access) and completes only after a valid NVMe completion."— 论文 p.21
- [KNOWN, HIGH] 读侧流量：128 请求/rank 时每 rank 每步读 205.9 MB，"about 760 blocks per offloaded layer, or 24 reads per SSD per layer across 32 drives"。— 论文 p.27
- [KNOWN, HIGH] 对照系统的拷贝量（不是 MFlashKV）：HiCache "copying 29.9 TB (about 3.1 GB/s per rank) over the 600 s window"。— 论文 p.23
- [KNOWN, MED，摘要级] README 的安全警告：写示例直接覆盖所选块、绕过文件系统，可能损坏分区表，只应在专用 SSD 上跑。— [README](https://github.com/MiniMax-AI/MFlashKV)

### Inferences
- [COMPUTED, HIGH] 每 token 的落盘主 KV ≈ 256 B × 66 个卸载层 = 16,896 B ≈ 16.5 KiB（第 0、1 层留在 HBM）。
- [COMPUTED, MED] 写入速率粗算（1,920 会话点）：70.0 请求/秒 ×（0.65K 新输入 + 0.77K 输出）≈ 99,400 新 token/秒；× 16,896 B ≈ 1.68 GB/s；≈ 145 TB/天；摊到 32 块盘 ≈ 4.5 TB/盘/天。假设：每个新 token 的每层 KV 恰好写一次、没有跨会话前缀去重、没有重写。论文没有给这个数，这是我的推算。
- [INFERRED, LOW] 若盘是几 TB 级的企业盘，这个量级对应的 DWPD 在 1 上下，属于需要认真核算的范围；但盘容量未知，这句话只能当提示，不能当结论。

### Gaps
- 盘磨损、DWPD、TBW、写放大、更换周期、每 token 存储成本：论文没有任何一句。未查到。
- 历史 KV 的保留期与回收策略（暂停会话的 KV 留多久、何时删）：未查到。
- 掉电或坏盘时的数据恢复：论文只说 CPU 负责 "initialization, registration, and recovery"，没有细节。

---

## 7. MiniMax 自述的局限、仓库 issue、第三方复现

### Takeaway
论文没有专门的「局限」一节，局限散落在正文里；发布两天内没有任何第三方复现，仓库 issue 只有两个功能请求，未见维护者回复。

### Cited Findings
- [KNOWN, HIGH] 小批量时早期层会卡读："introducing only minor read stalls at small batches that vanish as batch size grows"；"As a result, a layer can still be waiting for KV when it is ready to compute attention."— [论文 p.13、p.23](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)
- [KNOWN, HIGH] 缓存配额过小会崩："At 4K, the quota falls below the 294–311 distinct blocks selected per step, and step time grows 3.8–5.6×."— 论文 p.24
- [KNOWN, HIGH] 有些未命中靠加缓存消不掉："even an infinite cache bottoms out at 91.5% in L5–L8 due to first-touch misses that only preloading can remove"。— 论文 p.17
- [KNOWN, HIGH] 现有服务器的 PCIe 拓扑是瓶颈，论文提的是一个**尚未实现**的布局："the SSD interfaces offer one quarter of the aggregate peak bandwidth of the GPU interfaces"；"We propose routing storage lanes from the PCIe switch on each paired NIC to the drive bays"。— 论文 p.29–30
- [KNOWN, HIGH] 适用前提："For workloads that can sustain this parallelism and tolerate SSD read latency, we keep the active working set in HBM and the remaining data on SSDs."— 论文 p.29
- [KNOWN, HIGH] 生产部署的说法没有数据支撑："MFlashKV has been deployed in a production LLM system running on a large-scale cluster. We evaluate it on a multi-node cluster testbed by replaying recorded agentic sessions."— 论文 p.5
- [KNOWN, MED，摘要级] 博客的总体自评："Objectively, we identified many areas for significant improvement during development, and a substantial gap remains compared with the very best overseas models."— [minimax.io/blog/m4](https://www.minimax.io/blog/m4)
- [KNOWN, MED，摘要级] Issue #3（2026-12-07）"Add a DRAM-only backend for GPU-driven KV cache offloading without RDMA NICs"：指出当前 CUDA 实现依赖 NVMe SSD 和支持 RoCEv2 的网卡（DOCA GPUNetIO），问论文里的 DRAM 后端会不会开源。有 1 条评论，一位用户表示愿意在单卡笔记本 GPU 上测。页面上没有维护者回复。— [issue #3](https://github.com/MiniMax-AI/MFlashKV/issues/3)
- [KNOWN, MED，摘要级] Issue #2（2026-12-06）"[ROCm]: Add support for AMD GPUs"：请求用 ROCm-XIO 支持 AMD GPU，正文 "Details to follow."，无评论，无维护者回复。— [issue #2](https://github.com/MiniMax-AI/MFlashKV/issues/2)
- [KNOWN, MED，摘要级] M4 仓库另有 4 个 open issue，内容没看。— [MiniMax-M4 仓库](https://github.com/MiniMax-AI/MiniMax-M4)

### Inferences
- [INFERRED, HIGH] 截至 2026-12-08 没有独立复现，而且短期内不可能有端到端复现：权重未发布，模型侧的前瞻索引器和缓存规划器不在仓库里，硬件门槛是 Hopper 以上 GPU + RoCEv2 网卡 + 可独占的 NVMe，或者 Ascend 950。
- [INFERRED, MED] 所有性能数字都是厂商自测、自家模型、自家负载回放、模拟的推测接受率。论文的对照组设计算认真（DRAM 对照是加强版、所有系统用同一个模型），但 Janus 是 MiniMax 自己在 M4 上重新实现的，其表现（768 会话读停顿 23.4%）与 Janus 原论文自报的 96% 以上召回不在同一模型上，无法交叉验证。
- [INFERRED, MED] 已发表的媒体报道（wccftech、tldr、Medium 等，均为二手）转述的数字与论文一致，但多数把「HBM 级速度」当无条件结论，漏掉了「需重新训练模型」「仅稀疏注意力」「GPU 型号未披露」这三条。这些报道我只用来定位仓库，未采信其内容。

### Gaps
- 已关闭的 issue、Discussions 区、PR：未查到（页面只显示 2 个 open issue）。
- M4 仓库 4 个 issue 的内容：没看。
- 任何第三方基准或复现数字：未查到。
- X 帖下的评论与官方补充说明：未查到（页面打不开）。

---

[RULES I BROKE]: 无。说明两点：（1）图 13 的柱上数字是从页面图像读的，已单列为 MED；（2）README、DESIGN.md、博客、issue 都只拿到摘要加片段引句，已逐条标「摘要级」，不是逐字全文。
