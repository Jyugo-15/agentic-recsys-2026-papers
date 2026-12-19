# 🌟 2026–2027 全部顶会合体总览（六大顶会 + ICLR 2027 高分）

> 一页汇总 **SIGIR / KDD / WWW / RecSys / ICLR / NeurIPS 2026** 正式录用（368 篇）与 **ICLR 2027 Active 高分 `>=2.60`**（41 篇），共 **409 篇**（`🤖 Core-Agent` **69 篇** + `📎 Adjacent` **340 篇**），每篇附 3–4 句中文要点 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 用户状态与长期记忆（22 篇）](#t1)
  - [🛠️ 规划、工具调度与对话 Agent（32 篇）](#t2)
  - [🧬 生成式推理与 Semantic ID（157 篇）](#t3)
  - [🎯 RL 后训练、奖励与信用分配（75 篇）](#t4)
  - [⚖️ 因果推断、去偏与反事实推荐（63 篇）](#t5)
  - [📊 用户模拟、沙盒与评测基准（36 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全隐私（24 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [用户状态与长期记忆 / User State & Lifelong Memory](#t1) | 22 | 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。 |
| 🛠️ | [规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents](#t2) | 32 | 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [生成式推理与 Semantic ID / Generative Reasoning & Semantic ID](#t3) | 157 | 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。 |
| 🎯 | [RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment](#t4) | 75 | 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。 |
| ⚖️ | [因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec](#t5) | 63 | 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。 |
| 📊 | [用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation](#t6) | 36 | 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy](#t7) | 24 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。 |

### 📐 会议 × 主题分布速览

| 主题 | SIGIR '26 | KDD '26 | WWW '26 | RecSys '26 | ICLR '26 | NeurIPS '26 | ICLR '27* | **合计** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 💾 [用户状态与长期记忆](#t1) | 4 | 4 | 4 | 4 | 0 | 2 | 4 | **22** |
| 🛠️ [规划、工具调度与对话 Agent](#t2) | 4 | 5 | 5 | 13 | 1 | 3 | 1 | **32** |
| 🧬 [生成式推理与 Semantic ID](#t3) | 42 | 38 | 18 | 36 | 3 | 5 | 15 | **157** |
| 🎯 [RL 后训练、奖励与信用分配](#t4) | 17 | 13 | 10 | 19 | 1 | 5 | 10 | **75** |
| ⚖️ [因果推断、去偏与反事实推荐](#t5) | 13 | 10 | 8 | 23 | 1 | 2 | 6 | **63** |
| 📊 [用户模拟、沙盒与评测基准](#t6) | 10 | 5 | 7 | 8 | 0 | 2 | 4 | **36** |
| 🛡️ [离线自进化、Agentic Web 与安全隐私](#t7) | 5 | 2 | 2 | 8 | 1 | 5 | 1 | **24** |
| **合计** | **95** | **77** | **54** | **111** | **7** | **24** | **41** | **409** |

> _注：`ICLR '27*` 为 2026-12-19 处于 Active 在审状态且审稿均分 `>= 2.60`（1–4 分制）的高分投稿，尚未公布终审录用结果。_

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 用户状态与长期记忆 / User State & Lifelong Memory（22 篇：🤖 6 + 📎 16）

> 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。

- **[PEARL: Profile-based Explainable Agent for Edge LLM Recommendation via Latent Decomposition](https://doi.org/10.1145/3805712.3809957)** — `🤖 Core-Agent` · `SIGIR-2026` · _Sungkyunkwan University_
  <br>针对 2B 级端侧 LLM 存在显著用户行为差异、单一模型难以泛化的问题，作者提出基于画像的可解释推荐智能体 PEARL，用于选出最优端侧模型并给出解释。其核心方法 ELD 将各模型的画像对齐指纹映射至低相关性共享潜空间，实现画像到模型的直接匹配与可解释对齐。在 PersonaLens 数据集上，PEARL 在 TSD 与 TMD 任务上均超越最佳固定单模型 0.11 并缩减约 34%–35% 的 Oracle 上界差距，消融验证了 Top-1 潜维度的关键归因作用。

- **[Collaborative Memory Augmentation for Generative Recommendation](https://doi.org/10.1145/3770855.3818179)** — `🤖 Core-Agent` · `KDD-2026` · [`arXiv:2608.01315`](https://arxiv.org/abs/2608.01315) · _Renmin University of China (RUC) · ByteDance_
  <br>现有生成式推荐主要在受限参数空间内建模单用户序列，未能显式融合跨用户协同信号。OMEGA 框架通过可学习查询 token 将用户行为蒸馏为紧凑表征并构建外部协同记忆库以降低存储开销。其设计结合序列级与目标级相似度的目标感知检索，再利用门控交叉注意力自适应融合外部记忆与局部上下文。多真实数据集实验显示 OMEGA 显著超越先进生成式基线。

- **[ScienceDB AI: An LLM-Driven Agentic Recommender System for Large-Scale Scientific Data Sharing Services](https://doi.org/10.1145/3770855.3818479)** — `🤖 Core-Agent` · `KDD-2026` · [`arXiv:2601.01118`](https://arxiv.org/abs/2601.01118) · _Chinese Academy of Sciences (CAS)_
  <br>科学数据集蕴含复杂领域知识，传统协同过滤难以精准匹配科研意图。ScienceDB AI 是基于 LLM 的 Agent 推荐系统，集成科研意图感知器、多轮对话记忆压缩器，以及采用两阶段检索并附带 CSTR 可信引用标识的 Trustworthy RAG 框架。在超千万数据集上的评测显示，其离线指标较强基线提升逾 30%，线上 CTR 较关键词搜索提升超 200%。

- **[AgentDR: Dynamic Recommendation with Implicit Item-Item Relations via LLM-based Agents](https://doi.org/10.1145/3774904.3792304)** — `🤖 Core-Agent` · `WWW-2026` · _University of Illinois Chicago · Amazon · University of Michigan_
  <br>现有基于智能体的推荐方法常出现虚构物品的幻觉且难以应对全库排序，而传统 ID 推荐器又难以挖掘数据中隐含的物品替代与互补关系。AgentDR 框架将全库排序交由可扩展的传统推荐工具完成，同时发挥 LLM 的常识推理能力，一方面依个性化工具适配度融合多路工具输出，另一方面基于用户历史推理替代与互补关系以增强相关性。在三个公开杂货数据集上的实验表明，AgentDR 实现了优异的全库排序效果（较底层工具平均提升两倍），并提出了一种兼顾语义对齐与排序正确性的 LLM 评测指标。

- **[How Can Recommendation Feedback Evolve Agent Memory?](https://openreview.net/forum?id=3aOcfmRo96)** — ⭐ **2.67** (`2;2;4`) · `🤖 Core-Agent` · `ICLR-2027 (Under Review)` · [`arXiv:2609.37544`](https://arxiv.org/abs/2609.37544)
  <br>内容生成 Agent 接收的推荐系统点击、转化等反馈具有延迟、噪声、策略混杂及多记忆协同归因难等特点，使基于即时反馈或语义检索的传统记忆更新失效。论文提出受延迟推荐反馈驱动的外部记忆演化框架 TIDE 及度量指标 MEG，将记忆视为容量受限的经验种群，先以时间与语义信用分配评估上下文适应度，再依生成引用分配责任信用，进而执行强化、交叉、变异与淘汰操作。在电商营销生成 Agent 上，TIDE 离线回放实现 +7.75 百分点 MEG 增益，线上 A/B 显著提升 UCTR 与激活率，并在延迟标签基准取得最优误差与 MEG。

- **[Know Me To Recommend Me: Personalized Recommendation from Long-Term Human-MLLM Assistant Interactions](https://openreview.net/forum?id=agK22lRpG8)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent` · `ICLR-2027 (Under Review)`
  <br>个人 MLLM 助手需从漫长日常交互中稀疏、隐晦且演化的多模态线索里发掘用户偏好以完成推荐，但现有前沿 MLLM 在长历史偏好还原与检索查询转化上表现欠佳。论文提出探索日常人机助手交互推荐的新范式 LIP-Rec，并构建大规模基准 PersonaRec，涵盖三大领域 21 个子域的 200 个画像、超 3 万人工精修候选物品及每人长达 83.5K 的日常多模态交互序列；同时提出轻量基线方法 Yo'Rec 以增强开源 MLLM 的长历史偏好提取与检索能力。实证结果表明，Yo'Rec 有效提升了开源 MLLM 在 PersonaRec 上的推荐效果。

- **[Beyond Item IDs: Scaling Short-Form-Video Recommendation via Semantic-Native Long Sequence Modeling](https://doi.org/10.1145/3805712.3808503)** — `📎 Adjacent` · `SIGIR-2026` · _Google / DeepMind_
  <br>短视频超长序列建模受限于原子 ID 语义稀疏与词表过大，以及自注意力二次复杂度。作者提出十亿级生产框架，先以深度截断的粗粒度 Semantic ID 缩减嵌入表并借助共享前缀泛化冷启动，再通过带非参数时间折叠与全局查询整合的压缩 Transformer 浓缩序列。离线评测峰值显存降一个数量级，线上 A/B 测试在可控成本下显著提升了满意交互与内容消费。

- **[Countering Interest Over-Smoothing: Distilling Latent Factors via Diffusion for Multi-Interest Retrieval](https://doi.org/10.1145/3805712.3809736)** — `📎 Adjacent` · `SIGIR-2026` · _Northeastern University · Xiaohongshu_
  <br>传统多兴趣召回模型多依赖注意力加权聚合历史行为，容易引发兴趣表征过平滑并稀释局部显著模式。为此，作者提出模型无关的扩散蒸馏框架 DMI，与重构单一目标物品的既往扩散方法不同，DMI 直接重构兴趣向量本身以保持各兴趣间的分布独立性。框架引入跨注意力 Transformer（cross-transformer）实现受引导的解耦扩散，并通过梯度反传解耦策略分离重构损失与推荐损失以稳定训练。DMI 在 Amazon Books 上实现平均指标相对提升 11.2% 与多样性提升 11.8%，且已大规模部署服务数亿日活用户。

- **[Learning to Forget: Satiation-Aware Long-Sequence Transducers for Mitigating Post-Purchase Redundancy](https://doi.org/10.1145/3805712.3808427)** — `📎 Adjacent` · `SIGIR-2026` · _Alibaba Group_
  <br>序列推荐模型常将所有交互视作正向偏好累积，忽略了电商购买往往意味着特定意图终止（“兴趣退出”）这一行为—意图不对称现象，导致严重的购后冗余推荐。为此，作者提出饱和度感知机制 SAM：利用双路交叉注意力追溯抑制已满足意图的历史点击并从长期购买中提取补货节律，同时借助自适应饱和门控单元（ASGU）生成时敏软掩码以在购后抑制兴趣并在复购周期临近时逐步唤醒。此外，SAM 还设计了自监督的距下次购买时间（TTNP）辅助任务以无标注学习商品生命周期。工业数据集离线实验与在线 A/B 测试表明，SAM 将购后重复推荐率（PPRR）大幅降低了 60% 以上。

- **[FuXi-γ: Efficient Sequential Recommendation with Exponential-Power Temporal Encoder and Diagonal-Sparse Positional Mechanism](https://doi.org/10.1145/3770854.3780176)** — `📎 Adjacent` · `KDD-2026` · _Nankai University · Huawei_
  <br>Transformer 序列推荐在长序列下受困于时间编码访存不连续与稠密注意力高开销。FuXi-γ 基于仅解码器结构，设计受遗忘曲线启发的指数幂时间编码器，以连续访存和纯矩阵运算建模长短期兴趣，并依托 Toeplitz 矩阵对称性构建对角稀疏位置机制剪枝低贡献注意力。四个数据集实验表明其效果达 SOTA，且训练与推理分别加速达 4.74 倍和 6.18 倍。

- **[Hi-SAM: A Hierarchical Structure-Aware Multi-modal Framework for Large-Scale Recommendation](https://doi.org/10.1145/3770855.3818430)** — `📎 Adjacent` · `KDD-2026`
  <br>多模态语义 ID 推荐存在模态信息解耦不足与扁平 Transformer 忽略序列层级且放大噪声的缺陷。Hi-SAM 设计基于超球面对齐与互信息最小化的解耦分词器 DST 区分共识与模态细节，并提出结合层级 RoPE 与锚点 token 压缩历史物品的 HMAT 架构。该框架在冷启动等实验超越 SOTA，部署大型社交平台后实现核心业务指标 6.55% 的增长。

- **[Bridging Explicit and Implicit Intent: Unified Interest Generative Method for Joint Search-Recommendation Modeling](https://doi.org/10.1145/3774904.3792253)** — `📎 Adjacent` · `WWW-2026` · _South China University of Technology · Tencent_
  <br>联合搜索与推荐（S&R）模型面临跨场景显隐意图不一致，以及静态共享导致的 S&R 性能权衡冲突两大难题。论文提出 MinSAR 框架，其 Unified Interest Generation (UIG) 模块利用 VQ-VAE 融合用户记忆网络中的长期偏好与短期动态上下文，生成跨场景统一潜表征。此外，Interest-Guided Attention Expert Network 以统一兴趣为引导动态分配共享知识与任务专家权重。在 KuaiSAR 与 Amazon Kindle Store 上对比 13 个基线，MinSAR 达 SOTA 并消除了任务冲突。

- **[HyMiRec: A Hybrid Multi-interest Learning Framework for LLM-based Sequential Recommendation](https://doi.org/10.1145/3774904.3792217)** — `📎 Adjacent` · `WWW-2026` · _Fudan University · Xiaohongshu · Peking University (PKU)_
  <br>受推理延迟与特征读取带宽限制，现有基于 LLM 的序列推荐常截断行为序列导致远期信号丢失，且单嵌入预测难以刻画用户多元兴趣。混合多兴趣框架 HyMiRec 协同轻量推荐器与 LLM 分别提取长序列粗粒度兴趣和精粒度兴趣，并引入基于余弦相似度的残差码本高效压缩与复用历史嵌入以降低带宽开销。同时，解耦多兴趣学习模块借助多组查询自适应捕获用户不同维度的意图。在基准数据集、工业数据集及真实线上 A/B 测试中，HyMiRec 均稳定优于现有最优方法。

- **[Lifelong Sequential Recommendation with Adaptive Subsequence Compression and Contextual Fusion](https://doi.org/10.1145/3774904.3792176)** — `📎 Adjacent` · `WWW-2026` · _Northeastern University_
  <br>终身序列推荐受限于超长历史的高计算开销，现有序列压缩方法难兼顾子序列内物品相似性与时间连续性，而 Top-k 检索方法又因截取过短而丢失大量有效上下文。论文提出自适应子序列压缩与上下文融合方法，先设计基于策略梯度采样的自适应压缩模块，在保留时间连续性的同时引入奖励函数强化子序列内物品相似度。随后构建基于因果交叉注意力的上下文融合模块，将近期交互与其子序列上下文整合以形成完整表征。在三个公开长序列数据集上的实验证明，该方法在预测精度与计算效率上均超越强基线。

- **[GRIP: Generation and Reasoning for User Profile Completion](https://doi.org/10.1145/3773078.3831924)** — `📎 Adjacent` · `RecSys-2026` · _Hong Kong Baptist University · Tencent · Sun Yat-sen University (SYSU)_
  <br>真实推荐场景中用户年龄与兴趣标签等画像常大量缺失，而现有基于 LLM 的方法多依赖外部信息浅层抽取，在稀疏数据下难以准确推理补全。为此作者提出面向稀疏画像推理的基础模型 GRIP，构建三阶段统一训练框架：先在大规模结构化用户数据上持续预训练以建模属性相关性，再结合分解式思维链与迭代自蒸馏进行深度推理，最后通过多维奖励强化学习联合优化事实准确性与推理连贯性。真实基准评测与线上业务部署均表明，GRIP 在缺失属性补全上显著优于现有 LLM 方法，并为下游推荐带来可观业务收益。

- **[Space Efficient Item Embeddings for Large Recommender Systems](https://doi.org/10.1145/3773078.3831890)** — `📎 Adjacent` · `RecSys-2026` · _Boston University · Google / DeepMind_
  <br>在百万至十亿级物品目录中，存储大规模物品嵌入面临严峻内存瓶颈，而简单降维或截断词表会加剧流行度偏差并损害长尾物品曝光。作者提出一种按物品流行度分配表征容量的混合嵌入方案：对热门物品采用高维嵌入以刻画精细用户-物品交互，对长尾低频物品则使用压缩表征，从而在严格内存预算下实现全词表覆盖。在公开数据集和大型专有数据集上的实验表明，在同等内存占用下，该方法显著提升了推荐质量（尤其是长尾物品效果），并在保持整体精度的同时改善覆盖率。

- **[Toward Human-Aligned Recommender Systems via Cognitive and Behavioral User Modeling](https://doi.org/10.1145/3773078.3831942)** — `📎 Adjacent` · `RecSys-2026` · _Drexel University_
  <br>现有用户建模多依赖静态人格特质，忽略了人类受认知偏差、上下文权衡与不确定性影响的动态决策本质。该博士研究引入认知科学理论，围绕四项方向推进：识别解释行为差异的关键认知属性、结合经典模型与 LLM 推理进行表征、探索从 RetailRocket 数据反推认知属性，并通过人类研究检验感知对齐与满意度提升。整体旨在突破静态偏好假设，构建认知对齐的以人为本推荐系统。

- **[TransAct V2: Production System for Lifelong User Sequence Modeling at Scale](https://doi.org/10.1145/3773078.3831868)** — `📎 Adjacent` · `RecSys-2026` · _Pinterest · OpenAI_
  <br>在 CTR 预测中建模万级用户行为序列面临 Transformer 二次方计算复杂度、随序列与候选数膨胀的存储通信开销及监督信号微弱等难题。为此，作者推出服务 Pinterest 超 6.3 亿用户的生产排序模型 TransAct V2，通过带请求级去重与 int8 量化的双路径架构将日志成本降至 1%，利用融合 Triton 核与锁页内存管理实现 250 倍 p99 延迟优化。此外，模型引入 Next Action Loss 为序列编码提供直接监督，线上部署显著提升了用户互动与推荐多样性，相关推理优化已开源。

- **[RecMem: Recurrent Memory Compression for Long-Sequence Generative Recommendation](https://openreview.net/forum?id=lvtUjInAvY)** — `📎 Adjacent` · `NeurIPS-2026` · [`arXiv:2611.17921`](https://arxiv.org/abs/2611.17921) · _Shanghai Jiaotong University · Alibaba Group · Tencent (+1)_
  <br>生成式推荐依赖长交互历史，但直接建模的开销随序列长度急剧增长。作者提出循环记忆压缩框架 RecMem，利用共享底层的双分叉编解码器与槽位遗忘门控将历史片段压缩至固定槽位，并通过流一致性训练对齐顺序与打包处理预测，推导出长度无关的状态误差界。在 MerRec 上，RecMem 仅用 16 槽位与 216 token 便保留了 HSTU-1200 97.0% 的 Recall@200，且优于 PHSTU 等基线。

- **[VAMIRec: Value-Aware Memory Intervention for Continual Recommendation](https://openreview.net/forum?id=lxpE4SEnvz)** — `📎 Adjacent` · `NeurIPS-2026` · _Nanjing University of Information Science and Technology · Royal Melbourne Institute of Technology · Macquarie University (+2)_
  <br>现有持续推荐方法通过重放、蒸馏或正则化无差别保留历史记忆，易因过时表征引发记忆冲突，且全局粗粒度机制难以响应用户兴趣的快速突变。作者提出价值感知记忆干预框架 VAMIRec，将继承记忆拆分为慢锚定与快漂移双分量，借助价值感知动作评估模块计入不确定性与干预成本以估算保守动作价值，再将训练期动作监督蒸馏为推理安全的策略，在全物品排序前执行选择性记忆干预。在三个真实数据集上的广泛实验证明，VAMIRec 的性能持续超越现有 SOTA 基线。

- **[Learning Where to Look: Geometric Multi-Interest Retrieval for Recommender Systems](https://openreview.net/forum?id=A7LRs2y204)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>现有向量近邻检索推荐面临如何确定查询向量位置与搜索范围的核心难题，且易受有限历史造成的采样误差与兴趣演化导致的漂移误差影响。论文将余弦相似度检索形式化为嵌入超球面上的球冠几何覆盖问题，理论证明多区域检索能显著降低多元兴趣用户的检索开销，并提出直接从用户历史学习多个由查询中心与角半径参数化的检索区域以覆盖未来目标物品同时最小化总检索面积。五项离线数据集与线上实验均表明，该方法在保持紧凑检索区域与相近服务延迟的同时取得了更优的召回质量与互动增益。

- **[Scenario-Aware Multi-Interest Retrieval with Hierarchical Language Models](https://openreview.net/forum?id=uNPFwmZIYn)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>信息流、搜索与广告交互在频率与时序结构上差异显著，联合召回面临异构信号筛选与双塔效率兼顾难题。论文提出分层语言模型框架 RED-Rec，先通过融合分场景配额与分块时序排序的二维混合策略整合历史序列，再以可学习兴趣查询抽取多组用户表征。训练时经物品感知门控分配查询监督，服务时各查询独立检索预计算物品嵌入并按最大相似度融合，实现跨场景建模与双塔高效检索的统一。实验表明该模型在公开与工业数据集（尤其广告场景）显著提效，一周线上 A/B 测试带来广告主价值 +0.8864% 与广告消耗 +0.3401% 的收益。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（32 篇：🤖 28 + 📎 4）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[A Standardized Re-evaluation of Conversational Recommender Systems on the ReDial Dataset](https://doi.org/10.1145/3805712.3808573)** — `🤖 Core-Agent` · `SIGIR-2026` · [`arXiv:2605.13053`](https://arxiv.org/abs/2605.13053) · _University of Stavanger_
  <br>ReDial 基准常因预处理、真值定义与 LLM 底座差异导致各 CRS 研究难以公平对比。作者在统一标准下重评七种代表性 CRS 方法，发现 Recall@1 存在“粒度鸿沟”、近 50% 准确率来自“重复捷径”，且性能增益更多源于 LLM 底座而非架构创新。用户效用评测进一步表明传统召回高估了实际对话效果，工作据此建立了注重交互效率与新颖性的透明基线。

- **[Building a Production Shopping Agent at Scale](https://doi.org/10.1145/3805712.3808408)** — `🤖 Core-Agent` · `SIGIR-2026` · _Amazon_
  <br>将对话式购物智能体部署至大规模生产环境，需同时满足准确率、延迟、可靠性与成本等严苛约束。作者总结在亚马逊一年期生产购物智能体的实践，通过融合智能体推理、生产感知检索、工具编排与系统优化，使单一智能体在高并发流量下统一支持商品发现、购物问答与智能体行动。该实践证实 LLM 智能体可在亚马逊量级稳定运行，并为工业搜推系统提供了可落地的架构设计原则。

- **[Multi-Agentic Recommender Systems: Foundations, Perspectives, and Lessons from Large Scale Deployments in eCommerce](https://doi.org/10.1145/3805712.3808643)** — `🤖 Core-Agent` · `SIGIR-2026` · _Walmart · Polytechnic University of Bari_
  <br>面对需要多步推理、工具调用（Tool Use）与交互式决策的复杂推荐场景，本专题教程（Tutorial）系统阐述了基于 LLM 与多智能体协同的多智能体推荐系统（Multi-Agentic RecSys）。教程首先梳理生成式推荐向智能体范式演进的理论脉络，随后综述工业界大规模电商场景中的主要落地方向、可复用设计模式与智能体编排框架。最后，通过覆盖需求界定、数据构建、建模、部署及监控的全生命周期项目实战演练，为信息检索与推荐系统的工业级智能体落地提供可操作的实践经验。

- **[When and How to Ask: Dynamic Preference Elicitation Strategies for Conversational Recommendation](https://doi.org/10.1145/3805712.3809624)** — `🤖 Core-Agent` · `SIGIR-2026` · [`arXiv:2607.06765`](https://arxiv.org/abs/2607.06765) · _University of Sheffield_
  <br>现有对话式推荐多静态询问物品属性，而询问时机及属性与物品式诱导如何随对话阶段动态演化仍缺乏探究。作者实证揭示了早期宜用属性提问、后期偏好收敛宜用物品诱导的阶段规律，构建并开源含细粒度诱导标注的 InPE 数据集，进而提出混合专家策略模型 COPE。离线评测证实上下文动态诱导有益对话推荐，策略分析亦印证了对话演进的阶段特征。

- **[GLaVis: Generative Latent Visual Queries for Multimodal Conversational Recommender Systems with MLLMs](https://doi.org/10.1145/3770855.3818070)** — `🤖 Core-Agent` · `KDD-2026` · _Hong Kong Baptist University_
  <br>现有基于 MLLM 的多模态对话推荐或受制于外部检索器，或因将视觉意图转译为文本而遭受严重信息瓶颈。为此，端到端生成式视觉检索框架 GLaVis 在 MLLM 主干中集成轻量视觉查询投影器，遵循“先推理后生成”范式将隐状态映射为连续潜在视觉查询嵌入以直接检索。为在统一框架内协同推荐与对话回复，该方案结合监督微调元对齐与基于 GRPO 的强化学习开展多阶段联合优化。在 MMD 与 FashionRec 数据集上的实验显示，GLaVis 在视觉推荐准确率与回复质量上均显著超越最优基线。

- **[Interactive Recommendation Agent with Active User Commands](https://doi.org/10.1145/3770855.3817619)** — `🤖 Core-Agent` · `KDD-2026` · _Renmin University of China (RUC) · Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>针对传统推荐依赖被动粗粒度反馈、难以识别细分属性偏好并导致意图鸿沟的问题，本文提出支持自然语言主动控制的交互式推荐流范式 IRF。围绕该范式研发的 RecBot 采用双智能体架构，由 Parser Agent 将指令转化为结构化偏好，Planner Agent 动态编排工具链实时调节策略，并经仿真增强知识蒸馏实现高效落地。离线与长期线上实验表明，RecBot 显著提升了用户满意度与业务收益。

- **[LatentCRS: A Variational EM Framework for Bridging Semantics and Behavior in LLM-based Conversational Recommendation](https://doi.org/10.1145/3770855.3818202)** — `🤖 Core-Agent` · `KDD-2026` · _Nanjing University_
  <br>基于 LLM 的对话推荐系统虽具备出色语义理解能力，却因语义空间与物品共现等行为模式之间存在表征鸿沟，难以将语义优势转化为更高的推荐准确率。为此，作者提出模型无关的变分 EM 框架 LatentCRS，基于对话与交互反映同一潜在用户意图的假设，利用变分 EM 过程以潜在意图桥接语义表征与行为模式。真实数据集上的广泛实验表明，LatentCRS 能有效弥合表征鸿沟并超越对比基线。

- **[Mixture-of-Experts Knowledge Graph Retrieval-Augmented Generation for Multi-Agent LLM-based Recommendation](https://doi.org/10.1145/3770855.3817630)** — `🤖 Core-Agent` · `KDD-2026` · [`arXiv:2605.28175`](https://arxiv.org/abs/2605.28175) · _Hong Kong Polytechnic University (PolyU) · National University of Singapore (NUS)_
  <br>KG-RAG 用于 LLM 推荐常面临检索粒度一刀切、图转文本结构失真及粒度缺乏监督等难题。MixRAGRec 提出协同 Multi-Agent 框架，结合路由不同图谱粒度的混合专家检索 Agent、结构化文本偏好对齐 Agent 与对比强化推荐 Agent，并采用 MMAPO 算法联合优化三者。真实数据集实验证明了该框架的有效性。

- **[Thought-Augmented Planning for LLM-Powered Interactive Recommender Agent](https://doi.org/10.1145/3770854.3780286)** — `🤖 Core-Agent` · `KDD-2026` · _USTC · Huawei · BUPT (+1)_
  <br>针对现有 LLM 交互式推荐智能体因规划与泛化能力有限、难以处理模糊或复杂用户意图的问题，论文提出思维增强多智能体系统 TAIRA。系统采用管理智能体统筹分解用户需求并规划子任务，同时通过思维模式蒸馏 TPD 从智能体自身及人类专家经验中提炼高阶思维模式，从而强化复杂意图的推理规划能力。多数据集实验显示 TAIRA 显著超越现有方法，并在复杂及未知任务上展现出强泛化性能。

- **[AID: Hypothesis-Grounded Probing for Conversational Recommendation](https://doi.org/10.1145/3774905.3795726)** — `🤖 Core-Agent` · `WWW-2026` · _Cisco Systems · Pure Storage_
  <br>企业对话式推荐中用户因缺乏系统知识库视野常提出结构性歧义查询，致使通用回复难以命中真实需求。为此，研究者提出基于知识图谱的 Multi-Agent 框架 AID，将澄清建模为面向精简方案包推荐的结构化决策问题，并引入 HRR 与 UPR 指标评估消歧率与追问冗余度。AID 通过有状态对话循环编排四类专用 Agent 进行假设子图推理，仅在多解释并存时发起针对性追问以高效压缩假设空间。在 2,156 条查询实验中，AID 两轮追问内消歧率达 89% 且答案完整度较单轮 RAG 提升 34%，并已部署于 Cisco 服务真实客户。

- **[LLMs as Orchestrators: Constraint-Compliant Multi-Agent Optimization for Recommendation Systems](https://doi.org/10.1145/3774905.3795728)** — `🤖 Core-Agent` · `WWW-2026` · [`arXiv:2601.19121`](https://arxiv.org/abs/2601.19121) · _Workday_
  <br>推荐系统需在多卖家露出或新品覆盖等不容违规的硬性业务约束下优化多目标，但现有方法与推荐智能体多将约束作软惩罚处理而频繁违规。DualAgent-Rec 提出由 LLM 协调的双智能体约束多目标优化框架，将搜索拆分为硬约束下优先保障精度的利用智能体与通过无约束帕累托搜索拓展多样性的探索智能体。LLM 协调器根据优化进度与约束满足情况自适应调配资源，并结合自适应松弛机制确保解的可行性。在 Amazon Reviews 2023 上的实验显示，其达成 100% 约束满足率并将帕累托超体积提升 4–6%。

- **[Multi-Agent Collaborative Filtering: Orchestrating Users and Items for Agentic Recommendations](https://doi.org/10.1145/3774904.3792931)** — `🤖 Core-Agent` · `WWW-2026` · _UC San Diego (UCSD) · Adobe Systems_
  <br>现有 Agentic 推荐多套用通用单智能体规划执行或任务分解流水线，因缺乏面向推荐的机制设计而未能充分挖掘交互历史中的协同过滤信号。多智能体协同过滤框架 MACF 将传统协同过滤理念映射至 Multi-Agent 协作，针对目标用户与查询将相似用户和相关物品实例化为具备独立画像的 LLM 智能体，使其能调用检索工具并交互荐品。不同于传统协同过滤的静态聚合，MACF 利用中央编排器智能体通过动态招募与个性化协作指令自适应调控交互流程。在三个跨领域数据集上的实验证实，MACF 显著优于强 Agentic 推荐基线。

- **[Not All Information Brings Benefits: Personalization-Driven Agent Debate for Conversational Recommendation](https://doi.org/10.1145/3774904.3792152)** — `🤖 Core-Agent` · `WWW-2026` · _UESTC · University of Cambridge_
  <br>对话推荐系统若无差别吸纳用户全部历史对话，易引发阻碍当前决策的“认知负迁移”并拉低推荐精度。受行为决策理论启发，EyeCRS 模型通过多智能体辩论模块引入正反方智能体模拟辩论，严谨甄别历史对话是否会诱发认知负迁移；随后经由参数注入模块将确认为正向的对话历史参数化并注入下游推荐器的参数空间，以深度内化个性知识。在两个真实世界数据集上的实验证明，EyeCRS 有效抑制了认知负迁移并取得了更优的对话推荐表现。

- **[A Design-Space Approach to Robust Agentic Conversational Recommendation](https://doi.org/10.1145/3773078.3831946)** — `🤖 Core-Agent` · `RecSys-2026` · _University of Pisa_
  <br>当前 Agentic 对话推荐常以整系统评估，增益难归因于具体设计，且 User Simulator 多预设明确需求而忽略偏好模糊用户。该博士研究采用三阶段设计空间方法：构建受控设计空间分析单组件作用、剖析跨架构与领域普适的关键因子，并将全谱系仿真与真实用户对照校准以界定仿真可信度。目前第一阶段已完成，旨在沉淀助推模糊需求决策的稳健设计准则。

- **[A Self-Triggered Agentic Push Recommendation System](https://doi.org/10.1145/3773078.3831932)** — `🤖 Core-Agent` · `RecSys-2026` · _ByteDance · Peking University (PKU)_
  <br>推送系统需在算力约束下决策“是否及何时推送”，现有预规划与固定轮询难以兼顾实时性与开销。论文提出已在抖音十亿用户落地的自触发系统 STEPS，通过 Decision Transformer 规划与执行双 Agent 协同调度唤醒时机与发送策略，并引入轻量过滤 Agent 抑制异常并控算力。线上 A/B 显示 STEPS 提升活跃天数 0.2843%、降低关闭率 1.9089%，并削减 79.42% 开销。

- **[Bootstrapping Conversational Recommendation Agents At Spotify: Synthetic Data Generation and Self-Improvement Loops](https://doi.org/10.1145/3773078.3831910)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2609.30297`](https://arxiv.org/abs/2609.30297) · _Spotify_
  <br>对话式推荐 Agent 在冷启动上线前缺乏真实交互数据，如何优化 Agent 规划（即工具选择、排序与调用）尤为困难。作者在 Spotify 提出多轮合成数据生成与自改进闭环：先将单轮提示词转化为拟真多轮用户-Agent 对话以支持上线前系统评测，再结合评测反馈将基于方差的对比优化与编码 Agent 迭代修补融合，自动定位并修复规划与 Tool Use 错误。该框架在高度优化的人工提示词基础上再提升 8% 质量；Spotify 线上 A/B 测试显示，相较仅支持会话微调的旧体验，用户收听时长提升 14%、周活提升 5%、跳过率下降 5%。

- **[Choosing What Matters: Query-Aware Multimodal Routing for Conversational Recommendation](https://doi.org/10.1145/3773078.3831803)** — `🤖 Core-Agent` · `RecSys-2026` · _Sungkyunkwan University_
  <br>对话推荐可利用结构化图谱、协同、文本与视觉等多模态证据，但传统固定融合方式无法根据每轮对话动态调整各类证据权重。基于 MSCRS，作者提出查询感知多模态路由模型 QAMR-CRS，根据对话上下文与提及实体预测模态权重，在实体粒度上动态路由知识图谱、共现、文本及图像相似性证据并转化为提示前缀。在 10 个随机种子的受控实验中，QAMR-CRS 在 ReDial 的 Recall@10/50 与 NDCG@10/50 及 INSPIRED 的 Recall@50 上均显著超越 MSCRS 复现基线，消融证实增益主要来自查询依赖路由。

- **[Conversational Recommendation over Live E-Commerce Catalogues with Self-Refreshing Retrieval](https://doi.org/10.1145/3773078.3841297)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2608.27006`](https://arxiv.org/abs/2608.27006)
  <br>现有 LLM 对话推荐多在静态索引上评测，难以应对真实电商目录持续上新、下架与调价的变化。系统提出商户无关的多轮导购架构，核心通过商品级哈希比对驱动自刷新检索器，仅增量同步变更条目而免于全量重建索引。对话层仅由 LLM 负责意图识别与偏好引导，检索、重排与多样性选择由专用模块执行。WhatsApp 演示验证了目录更新可随同步即时生效。

- **[Forward and Outward: From Aggregate to Individual and Towards Human Understanding in Conversational Recommendation](https://doi.org/10.1145/3773078.3831807)** — `🤖 Core-Agent` · `RecSys-2026` · _Microsoft_
  <br>基于 LLM 的对话推荐系统（CRS）正遭遇结构性瓶颈：多轮深层引导反而伴随召回-精细度不对称引发的精度下降，常用指标与用户主观满意度几乎无相关性，且现有评测体系存在可靠性缺陷与基准偏差。这篇前瞻论文提出沿“向前”与“向外”双轴破局：向前指从只建模偏好内容转向理解用户通过语言缓和、对话风格与动机表达偏好的方式，并从群体聚合评测转向个体级评估；向外指引入心理语言学、语用学、行为经济学与认知科学以解析隐含意图及交互中动态建构的偏好。作者主张将心理语言学与认知科学的交叉作为起点，推动系统把用户作为完整的人来建模而非静态属性集合。

- **[Interaction Modality and Trust: Investigating System-Driven Conversational Recommendation and Faceted Search](https://doi.org/10.1145/3773078.3831813)** — `🤖 Core-Agent` · `RecSys-2026` · _University of Vienna · TU Wien_
  <br>相比电商中常用的分面搜索（Faceted Search），系统驱动的对话推荐系统（CRS）的交互模态如何影响用户信任尚缺乏对照实证。该研究通过 144 名参与者的组间用户实验，在功能等价前提下对比系统驱动 CRS 与分面搜索，分离交互模态的独立影响。结果发现，跨条件下感知可解释性与信任强相关、拟人化与信任弱相关，但两种系统的信任、可解释性及拟人化无显著差异；相反 CRS 用户报告的感知控制感显著更低，揭示了系统主导结构在保障对话安全时牺牲用户自主权的设计权衡。

- **[Melo: A Production LLM-Powered Music Recommendation Agent](https://doi.org/10.1145/3773078.3831935)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2607.23718`](https://arxiv.org/abs/2607.23718) · _NetEase · Hangzhou Dianzi University_
  <br>工业级 LLM 音乐推荐智能体落地的核心瓶颈在于错误恢复，易出现脱离曲库索引的实体幻觉及过度约束导致的长尾退化。该文介绍部署于网易云音乐的 Melo 智能体，采用五节点确定性状态图与提示词策略编排异构工具。Melo 利用生产检索索引实现推理时实体接地以拦截错误实体，并通过反思式重试（reflective retry）将工具链失败原因反馈至规划步以动态修正约束。一月期线上 A/B 测试实现核心歌单留存提升超 2 pp、互动时长增超 1 分钟，离线评测使实体误识别率降 7.8 pp 且反思重试流程恢复率达 59%。

- **[Personalized Recommendation Tool Learning via Autonomous Language Agents](https://doi.org/10.1145/3773078.3831794)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2607.19739`](https://arxiv.org/abs/2607.19739) · _University of Illinois Chicago · Microsoft · State Key Laboratory of Software Development Environment (+1)_
  <br>现有基于 LLM 的推荐智能体受限于幻觉问题与上下文长度瓶颈，难以直接胜任面向海量候选集的全排序推荐任务。为通过架构设计而非改造模型本身来突破上述局限，论文提出基于记忆的个性化推荐工具学习框架 PRTA。该框架令自主语言智能体担任中央规划器进行高层推理与个性化工具选择，同时将大规模行为模式建模与全排序打分交由多个传统推荐模型作为工具执行；此外还设计了反思机制，使智能体依据用户画像与候选列表评估并比较各工具表现。在三个公开数据集上的广泛实验证明，PRTA 在提升全排序推荐性能方面显著优于传统推荐模型及现有 LLM 基线。

- **[Shape Your Feed: An LLM-based Agentic System for Conversational Recommendation](https://doi.org/10.1145/3773078.3831877)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2608.06632`](https://arxiv.org/abs/2608.06632) · _Meta_
  <br>工业推荐系统普遍依赖被动排序范式从隐式行为推断偏好，难以响应用户的显式自然语言表达与实时流控需求。该文提出基于 LLM 的智能体推荐系统 Shape Your Feed（SYF），通过三层架构实现实时多模态协同策展：Perception Flow 解析文本、语音与 UI 交互意图；Serving Flow 基于持久化 Semantic Profile 进行实时智能体精排与剪枝；Self-Evolution Flow 借助 DPO 与 LLM-as-a-Judge 集成对齐人类判断。离线对齐评分模块准确率达 98.85%，大规模生产流量线上 A/B 测试表明 SYF 显著提升了信息流相关性与用户满意度。

- **[WiseFood: A Multi-Task Conversational Recommender for Trustworthy, Integrated, and Personalized Dietary Guidance](https://doi.org/10.1145/3773078.3841272)** — `🤖 Core-Agent` · `RecSys-2026` · _Athena Research and Innovation Center In Information Communication & Knowledge Technologies · Université libre de Bruxelles_
  <br>现有饮食推荐系统常将营养建议、食谱推荐与膳食规划割裂处理，难以提供可信且持续个性化的整合式指导。本文演示知识增强的多任务对话推荐系统 WiseFood，依托统一知识库与家庭感知用户记忆打通三大界面：循证营养顾问 FoodScholar、个性化食谱适配 RecipeWrangler 与膳食规划 FoodChat。系统结合膳食指南实现知识感知重排与循证解释，并在交互中持续更新用户画像。

- **[scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface](https://doi.org/10.1145/3773078.3831851)** — `🤖 Core-Agent` · `RecSys-2026` · _Intuit_
  <br>推荐算法研究与落地常因排序、老虎机、增益建模与序列范式工具割裂而受阻，且缺乏对话式构建接口。本文开源三层解耦推荐库 scikit-rec 与配套智能体 scikit-rec-agent，前者以统一 API 整合五大范式及 IPS、DR 等七类评估器，后者经 15 个工具实现自然语言驱动建模。其内部版已在 Intuit 服务 15 个百毫秒延迟线上业务超三年，且与 OBP 达成浮点对齐。

- **[Supporting High-Stakes Decision Making Through Interactive Preference Elicitation in the Latent Space](https://openreview.net/forum?id=ra7CSHcVCv)** — `🤖 Core-Agent` · `ICLR-2026` · _Technical University of Munich (TUM)_
  <br>租房等低频高风险决策具有交互稀疏、多目标异构与高维特征难题，使传统推荐系统难以应对。作者提出潜空间交互式偏好诱导框架，利用自编码器（AE）潜空间中的偏好贝叶斯优化（PBO）从实时成对比较中学习用户效用函数，并通过与 LLM 进行自动化用户访谈构建个性化概率先验以缓解冷启动。在欧洲两大城市租房数据集上的实验表明，在 AE 潜空间执行 PBO 使成对排序准确率提升 12%，而 LLM 概率加权先验相较静态先验进一步带来 25% 的精度增益。

- **[HARP: Training-Free Dual-Profile Agentic Communication for LLM-Based Recommendation](https://openreview.net/forum?id=gDV5BRXpfO)** — `🤖 Core-Agent` · `NeurIPS-2026` · [`arXiv:2611.05319`](https://arxiv.org/abs/2611.05319) · _Harbin Institute of Technology (HIT) · Great Bay University_
  <br>该研究聚焦于基于 LLM 的智能体推荐系统中免训练协作机制的设计。论文围绕 HARP 框架探索双画像智能体交互通信在推荐决策中的应用。（官方索引暂缺原文摘要）

- **[IntentLens: Grounding Underspecified Multimodal Queries for Recommendation via Tool-Augmented Reasoning](https://openreview.net/forum?id=6AOgbg313y)** — `🤖 Core-Agent` · `NeurIPS-2026` · [`arXiv:2611.11346`](https://arxiv.org/abs/2611.11346) · _Hong Kong Polytechnic University (PolyU) · Lightspeed Studios · City University of Hong Kong (CityU)_
  <br>智能助手场景下用户常仅提供参考图与模糊文本，现有依赖历史交互或完整文本请求的推荐模型难以在单轮内解析此类欠指定多模态查询。论文提出先落地再排序（ground-then-rank）的增强推理框架 IntentLens，由共享 MLLM 编排视觉、用户记忆与物品属性工具以恢复潜在意图并补全候选证据，再由轻量排序器基于落地表征打分。为支持该新设定，作者构建了 GoogleReview-MMTool 与 Yelp-MMTool 两个基准，实验表明 IntentLens 显著优于强 MLLM 与检索基线。

- **[Dynamic Routing-Based Adaptive Multi-LLM Collaboration: A Unified Recommendation Framework with Decision Knowledge Complementation](https://doi.org/10.1145/3774904.3792261)** — `📎 Adjacent` · `WWW-2026` · _Tianjin University of Technology · Tianjin University · Lenovo_
  <br>现有 LLM 驱动的推荐系统过度依赖单一预训练模型，因不同 LLM 在语义、知识与推理上各有所长而难以适应多样化场景。论文提出基于动态路由的自适应多 LLM 协同框架 AMLrec，统一了 LLM as Recommender 与 LLM + Recommender 两大范式。该框架利用轻量编码器嵌入与可学习 LLM 原型的余弦相似度动态路由最适模型，在两类范式下分别通过结构化提示聚合列表或经 PCA 降维与轻量适配器对齐表征，全程无需微调 LLM。真实数据集实验证明 AMLrec 在各项指标上均稳定优于单 LLM 基线。

- **[LLM Reasoning for Subjective Tasks: Failure Modes, Mitigation, and Dynamic Reasoning Routing](https://doi.org/10.1145/3773078.3831929)** — `📎 Adjacent` · `RecSys-2026` · _Duke University · Netflix_
  <br>在缺乏二元客观标准的推荐质量与安全主观审核中，基于客观数学任务的 RLVR 训练范式常失效，甚至引发模型放弃推理转而启发式猜测的“推理坍塌”现象。作者在生产推荐平台的四项真实审核任务上评估了闭源与开源模型，提出一种条件长度惩罚后训练算法，将审核准确率与有界推理长度耦合，从而遏制推理坍塌并恢复性能。针对 1500 个合成人设导致准确率波动近 0.38 macro-F1 的现象，论文进一步提出上下文对齐人设的动态推理路由中训练架构以消除推理风格失配。实证结果证实刚性数学推理链会损害主观审核表现，而所提算法与动态路由架构兼顾了当下算法修补与长期对齐蓝图。

- **[AgentTailor: Dual-Gate LLM-Assisted Re-ranking for Personalized Long-Tail Recommendation](https://openreview.net/forum?id=DyNI87FtpG)** — `📎 Adjacent` · `NeurIPS-2026` · _BUPT · Zhejiang University (ZJU) · Jinan University (+2)_
  <br>推荐系统长期受流行度偏差困扰，现有长尾方法多依赖全局重加权或不透明排序模型，难以在不损害推荐效用的前提下实现个性化长尾曝光。论文提出模块化 LLM 辅助框架 AgentTailor，先由语义召回模块构建语义对齐候选池，再通过双门控尾压路由分支执行循证重排。其中激活门决策是否调用 LLM 评估物品相关性与长尾适配证据，放置门则依据历史行为决定是否允许证据修改第一阶段排序，避免 LLM 自由生成排序。在 MovieLens-1M 与 BookCrossing 上的受控重排实验表明，AgentTailor 提升了长尾表现并保持了有竞争力的整体性能。

- **[ELGAR: Exposure-Ledger Guided Adaptive Routing for Fair Generative Recommendation](https://openreview.net/forum?id=O3tOkNgPDI)** — 🔥 **3.00** (`2;3;4`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>基于 Semantic ID (SID) 的生成式推荐器常过度曝光热门物品，而现有公平性方法存在分词或生成改进与目标曝光分布不对齐、离线校正无法适应跨请求动态曝光缺口的局限。论文提出曝光账本引导的自适应路由框架 ELGAR，将语义剪枝前的显式分组路由与跨请求追踪累计曝光的 Exposure Ledger 相结合。该机制在不同 SID 骨干模型上既能保持用户相关性，又能实现面向演化曝光缺口的自适应组级分配。在四个数据集与三个骨干模型上的实验表明，ELGAR 在维持推荐精度的同时显著提升了物品侧曝光公平性。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（157 篇：🤖 2 + 📎 155）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[TCR: A Trust-Aligned Text-Only Cross-Attention Ranker Distilling Multimodal LLM Reasoning for Recommendation Agents](https://doi.org/10.1145/3774905.3795732)** — `🤖 Core-Agent` · `WWW-2026` · _Adobe Systems_
  <br>大语言及视觉语言模型虽具备强大语义推理能力，但因高延迟难以直接部署于实时推荐与搜索系统。论文提出轻量级纯文本交叉注意力重排智能体 TCR，基于 DeBERTa 架构并通过多教师软标签融合从多个视觉语言大模型中蒸馏推理能力。经 LoRA 微调后，TCR 将多模态推理压缩至纯文本模型中，在保持生产级低延迟的同时实现 98.5% 的参数量缩减。在 440 万真实查询-内容对上的评测表明，TCR 兼顾近教师级的排序质量与可信校准对齐。

- **[BiLPR: Bidirectional Teacher-Student Agent Interaction for Context-Aware Learning Path Recommendation](https://doi.org/10.1145/3773078.3831772)** — `🤖 Core-Agent` · `RecSys-2026` · _PLA Army Engineering University · USTC_
  <br>现有学习路径推荐多采用单向静态“学生—习题”匹配，既缺乏反馈闭环，也难以感知实时认知状态与知识结构等动态上下文。论文提出双向师生 Agent 交互框架 BiLPR：Teacher Agent 融合领域知识图谱与语义推理挖掘上下文并动态调适策略，Student Agent 模拟认知演化并实时反馈，构成“推荐—反馈—反思”闭环。在 Junyi 与 ASSIST2009 教育数据集上，BiLPR 显著优于各类基线。

- **[Adaptive Autoguidance for Item-Side Fairness in Diffusion Recommender Systems](https://doi.org/10.1145/3805712.3809912)** — `📎 Adjacent` · `SIGIR-2026` · _Johannes Kepler University of Linz_
  <br>扩散推荐系统精度虽高但易受流行度偏差影响，导致物品曝光不均。论文提出自适应自引导模型 A2G-DiffRec，利用欠充分训练的弱化版自身来引导主模型，并在公平性正则化监督下于训练期自适应学习主弱模型输出权重，以平衡高低热度物品的曝光机会。三个公开数据集上的实验表明，A2G-DiffRec 仅以微小的精度折损为代价，显著改善了物品侧公平性。

- **[Adaptive Mix Preference Optimization for Generative Recommendation](https://doi.org/10.1145/3805712.3809727)** — `📎 Adjacent` · `SIGIR-2026` · _Waseda University · JD.com · Harbin Institute of Technology (HIT)_
  <br>生成式推荐的偏好对齐面临反馈异质不确定难题，且对比目标易引发正负样本概率同降的似然坍塌并依赖参考模型。论文提出自适应混合偏好优化 AMPO，借模型自身概率比动态调整样本置信边际，并在正样本引入负对数似然正则以防止似然坍塌及省去参考模型。该方案提速达 2.5 倍并省 35% 显存，在公开基准、工业数据及线上 A/B 测试中均显著提升点击率与转化率。

- **[Beyond Unimodal Perspectives: Generative Retrieval with Multimodal Semantics](https://doi.org/10.1145/3805712.3809844)** — `📎 Adjacent` · `SIGIR-2026` · _University of Michigan · Snap_
  <br>现有生成式检索（GR）多孤立使用单一模态，忽视了真实物品的多模态特性，而朴素早期或晚期融合又面临模态敏感性与跨模态 Semantic ID 对齐难题。针对多模态生成式检索（MGR）挑战，作者在系统分析融合缺陷后提出增强型晚期融合框架 MGR-LF++。该框架通过对比模态对齐强制实现跨模态语义一致性，并引入特殊 token 保持自回归生成序列的完整性。大量实验表明，MGR-LF++ 相比单模态及朴素多模态基线取得了超过 20% 的性能提升。

- **[Bi-Level Optimization for Generative Recommendation: Bridging Tokenization and Generation](https://doi.org/10.1145/3805712.3809632)** — `📎 Adjacent` · `SIGIR-2026` · _USTC · Beihang University · National University of Singapore (NUS)_
  <br>生成式推荐中的分词器优化与推荐器训练常被独立或交替执行，导致分词器缺乏推荐目标的直接指导，生成次优物品标识符并损害推荐效果。作者提出双层优化框架 BLOGER，将分词与推荐建模为统一双层优化过程，下层基于离散序列训练推荐器，上层结合分词与推荐损失更新分词器。方法采用元学习高效求解双层优化，并引入梯度手术（gradient surgery）缓解上层更新中的梯度冲突。多数据集实验显示，BLOGER 在几乎不增加额外计算开销下持续优于主流基线。

- **[Bridging the Gap: An End-to-End Framework for Decoupled Alignment in Dynamic Semantic ID Generation](https://doi.org/10.1145/3805712.3808454)** — `📎 Adjacent` · `SIGIR-2026` · _Ant Group_
  <br>针对 MLLM 生成的 Semantic ID 缺乏协同信号且静态码本易随数据分布演化产生漂移的问题，论文提出基于解耦表征对齐的动态端到端 Semantic ID 生成框架。该方法对齐 MLLM 内容特征与 CF 嵌入中的共享及私有成分，并通过分层自适应融合模块将其注入 RQ-VAE 进行联合优化，兼顾语义粒度、协同感知与动态码本更新。离线评测及支付宝 Tab3 短视频线上 A/B 测试均验证了其优越性，目前已全量上线服务全部用户。

- **[Bridging the Gap: Generative Retrieval via Query-to-Multi-Span Framework for Effective E-commerce Search](https://doi.org/10.1145/3805712.3808479)** — `📎 Adjacent` · `SIGIR-2026` · _Chinese Academy of Sciences (CAS) · JD.com · Tsinghua University_
  <br>生成式检索依赖的不透明 Semantic ID 难适应电商动态库存与可解释性要求，而从短查询直接生成噪声标题亦具挑战。论文提出 Query-to-Multi-Span 生成式检索框架，从查询生成可解释的多片段标识，结合点击日志对齐偏好，并采用约束束搜索锁定关键片段完成召回。离线评测显示其检索性能优越，线上 A/B 测试证实其在生产环境中带来显著转化增益。

- **[CARD: Non-Uniform Quantization of Visual Semantic Unit for Generative Recommendation](https://doi.org/10.1145/3805712.3809538)** — `📎 Adjacent` · `SIGIR-2026` · [`arXiv:2604.26427`](https://arxiv.org/abs/2604.26427) · _UESTC · Southwestern University of Finance and Economics_
  <br>现有两阶段生成式推荐面临异构模态融合监督不足，以及语义嵌入非均匀分布引发码字失衡与生成偏差两大挑战。论文提出 CARD 框架，首先在编码前将文本、视觉与协同信号统一构造为结构化视觉语义单元，以缩减模态鸿沟并降低对监督信号的依赖。其次，针对分布偏斜设计可插拔的 NU-RQ-VAE，通过可学习且可逆的非均匀变换将语义分布映射至均衡潜空间。多数据集实验表明，CARD 全面超越基线方法，且该非均匀变换模块在不同量化方案下均显著提升码本利用率与鲁棒性。

- **[Differentiable Semantic ID for Generative Recommendation](https://doi.org/10.1145/3805712.3809641)** — `📎 Adjacent` · `SIGIR-2026` · _University of Glasgow · Shandong University · Telefónica Innovación Digital (+1)_
  <br>生成式推荐通常基于内容重建静态学习 Semantic ID（SID），导致索引目标与推荐预测目标失配，而直接令索引可微又会因早期确定性分配引发码本坍缩与优化失衡。为此，作者提出可微语义标识框架 DIGER，利用 Gumbel 噪声显式促进编码早期探索以缓解码本坍缩。同时引入两种不确定性衰减策略逐步降低噪声，实现从前期探索向稳定利用已学 SID 的平滑过渡。多个公开数据集上的实验验证了对齐索引与推荐目标的有效性及持续性能增益。

- **[Drift-Aware Incremental Token Adaptation with Collaborative Semantics for Generative Recommendation](https://doi.org/10.1145/3805712.3809645)** — `📎 Adjacent` · `SIGIR-2026` · _Fudan University · Microsoft_
  <br>该研究聚焦于生成式推荐场景，重点探讨分布漂移感知的增量 Token 适配问题。研究方向围绕在动态演进环境中结合协同语义对生成式推荐的离散 Token 表征进行增量式更新与适应。（官方索引暂缺原文摘要）

- **[Dual-Diffusional Generative Fashion Recommendation](https://doi.org/10.1145/3805712.3809557)** — `📎 Adjacent` · `SIGIR-2026` · _SMU · Shandong University_
  <br>现有生成式时尚推荐多依赖含噪隐式视觉嵌入，且仅生成图像而缺乏可解释性。论文提出双扩散架构 DualFashion，利用图文双分支扩散 Transformer 以结构化属性标题与视觉穿搭为条件同步生成商品图与文本描述，并结合文本增强微调以低成本提升多样性。在 iFashion 与 Polyvore-U 上的实验表明，其在行为建模、可解释性与效率上均优于最优基线。

- **[Factorized Latent Reasoning for LLM-based Recommendation](https://doi.org/10.1145/3805712.3809559)** — `📎 Adjacent` · `SIGIR-2026` · [`arXiv:2604.26760`](https://arxiv.org/abs/2604.26760) · _UNSW Sydney · Meituan_
  <br>现有面向 LLM 推荐的隐式推理方法通常仅用单一隐向量表征用户意图，难以捕捉用户多维度的复合偏好特征。论文提出分解式隐式推理框架 FLR，利用轻量级多因子注意力模块迭代精炼隐式思维表征，使各因子分别关注交互历史中的不同偏好侧面。通过设计正交性、注意力多样性与稀疏性正则化及动态聚合机制，并结合基于 GRPO 的强化学习直接在隐式推理空间完成稳定对齐。多基准实验表明，FLR 不仅持续超越强基线，还提升了模型的鲁棒性与可解释性。

- **[Filling the Gaps: Selective Knowledge Augmentation for LLM Recommenders](https://doi.org/10.1145/3805712.3809656)** — `📎 Adjacent` · `SIGIR-2026` · _Pohang University of Science and Technology · Korea University_
  <br>免微调 LLM 推荐器因预训练曝光不均存在知识鸿沟，而全量追加外部信息的均匀增强方案既浪费上下文预算又干扰推理。论文提出免微调框架 KnowSACKP，通过对比知识探测评估 LLM 捕捉协同关系的能力以估测内部知识，仅对急需补充的物品做选择性增强。四个真实数据集上的实验表明，KnowSACKP 无需微调即可同时提升推荐准确率与上下文效率。

- **[From Clues to Generation: Language-Guided Conditional Diffusion for Cross-Domain Recommendation](https://doi.org/10.1145/3805712.3809563)** — `📎 Adjacent` · `SIGIR-2026` · _Anhui University_
  <br>跨域推荐常依赖重叠用户迁移知识，但多数用户仅具单域交互，缺乏对齐信号使偏好迁移困难。论文提出融合 LLM 与扩散模型的 LGCD 框架，先利用 LLM 推理潜在目标偏好并映射至真实物品以构建伪重叠数据，同时区分真伪交互路径并加约束以去噪；再通过条件扩散架构依据源域模式精准生成目标用户表征。实验表明，LGCD 在跨域序列推荐中显著优于现有最优方法。

- **[Full Retraining, Incremental Fine-tuning, and Hybrid Serving: Model Updating and Serving for Industrial Generative Recommender Systems](https://doi.org/10.1145/3805712.3808403)** — `📎 Adjacent` · `SIGIR-2026` · _Hong Kong Polytechnic University (PolyU) · Huawei_
  <br>工业界生成式推荐系统在动态环境中面临模型更新难题：滑窗全量重训成本高昂，而增量微调易引入分布偏差与灾难性遗忘。为此，该研究系统探讨了模型更新策略，并提出混合服务（hybrid serving）框架：在长期数据上维护稳定的基座模型，同时基于近期交互轻量微调出更新模型。在线推理时，系统将带有新鲜行为信号的活跃用户路由至更新模型，其余用户仍由基座模型服务。在公开与大规模工业数据集上的对比显示，更新策略效果强依赖于更新人群与服务人群间的分布偏移，而混合服务在适配性、稳定性与成本间取得了良好平衡。

- **[GFlowGR: Fine-tuning Generative Recommendation Frameworks with Generative Flow Networks](https://doi.org/10.1145/3805712.3809663)** — `📎 Adjacent` · `SIGIR-2026` · _City University of Hong Kong (CityU) · Alibaba Group_
  <br>现有生成式推荐（GR）训练范式偏重单点真值预测且平等对待所有交互，忽视了生成多样高价值候选集的需求及效用差异，而常规奖励微调缺乏 token 级监督。论文将 GR 重构为序列集合生成问题，提出基于 GFlowNet 的微调框架 GFlowGR，结合轨迹采样器与行为感知奖励模型实现集合级、价值感知的优化。同时利用 GFlowNet 目标提供精细的 token 级监督，使生成概率对齐物品效用。该方案在多数据集上表现优异，且自 2025 年中在淘宝搜索广告上线以来带来 0.4% 的年收入相对提升。

- **[Gated Bidirectional Linear Attention for Generative Retrieval](https://doi.org/10.1145/3805712.3808495)** — `📎 Adjacent` · `SIGIR-2026` · _Yandex_
  <br>生成式检索处理超长历史时，编码器双向注意力的二次复杂度造成延迟瓶颈，且现有亚二次方法多为因果型。论文提出门控双向线性注意力 GBLA，为线性注意力引入局部 Conv1D 混合、序列级键门控遗忘与门控 RMSNorm，并与自注意力按 1:2 交错构建混合编码器。该设计在 Yandex Music 与 Amazon 基准保持原有质量，在 H100 达 32768 长度时实现最高 8.2 倍单层加速。

- **[GenRecEdit: Adapting Model Editing for Generative Recommendation with Cold-Start Items](https://doi.org/10.1145/3805712.3809662)** — `📎 Adjacent` · `SIGIR-2026` · _Renmin University of China (RUC) · University of International Business and Economics_
  <br>现有生成式推荐在冷启动物品上精度近乎归零，重训不仅反馈稀疏、算力昂贵且更新滞后；若直接借鉴 NLP 模型编辑，又因推荐序列缺乏主宾句法结构与固定词共现模式而难以注入。论文提出面向生成式推荐的模型编辑框架 GenRecEdit，通过显式建模全序列上下文与下一 Semantic ID（SID）生成的内在关联来弥补结构缺失。同时采用迭代式 token 级编辑注入物品编码块，并引入 One-One 触发机制隔离推理阶段多个编辑间的相互干扰。多数据集实验表明，该框架仅用重训约 9.5% 的时间即可大幅提升冷启动性能并完好保留原有推荐质量。

- **[Generative Enhanced Modeling: A Collaborative Framework for Enhancing User Representations via Semantic ID](https://doi.org/10.1145/3805712.3808448)** — `📎 Adjacent` · `SIGIR-2026` · _Ant Group_
  <br>传统物品级序列模型受限于行为稀疏与噪声，对新用户及低活用户尤为脆弱，且仅依赖个体历史容易加剧信息茧房。为此，作者提出生成增强建模框架 GEM，基于 LLM 构建 Semantic ID 与嵌入表征，将兴趣建模范式从个体行为归纳转向群体经验迁移。依托信息论基础，GEM 在用户级与物品级实施多阶段去噪，在抑制奖励驱动噪声的同时保留目标感知信号。GEM 已部署于支付宝（Alipay）Tab3 视频流，不仅带来显著的离线 GAUC 增益，更在线上 A/B 测试中取得观看时长 +0.9% 及曝光多样性提升的效果。

- **[ItemRAG: Item-Based Retrieval-Augmented Generation for LLM-Based Recommendation](https://doi.org/10.1145/3805712.3809942)** — `📎 Adjacent` · `SIGIR-2026` · _KAIST · Seoul National University (SNU)_
  <br>现有基于 RAG 的 LLM 推荐通常检索相似用户的购买历史，但这类粗粒度信息往往包含大量噪声或弱相关交互，难以对候选物品提供有效判别依据。为此，论文提出细粒度物品级检索增强框架 ItemRAG，将检索重心从用户历史转向用户历史物品与候选物品本身。通过联合利用共购信息与语义相似度，ItemRAG 优先检索更具推荐信息量的关联物品以增强物品描述，并有效惠及冷启动物品。大量实验验证，ItemRAG 在标准推荐与冷启动推荐设置下均稳定优于现有 RAG 方法。

- **[LWGR: Lagrangian-Constrained Personalized World Knowledge for Generative Recommendation](https://doi.org/10.1145/3805712.3809677)** — `📎 Adjacent` · `SIGIR-2026` · _Chinese Academy of Sciences (CAS) · Alibaba Group_
  <br>针对 LLM 生成式推荐依赖固定指令难以刻画异质兴趣、且无约束知识融合易冲突行为信号的问题，论文提出拉格朗日约束框架 LWGR。该方法构建个性化软指令以提取行为相关世界知识，并将知识融合建模为带性能退化约束的优化问题，通过拉格朗日原对偶求解实现选择性融入，同时给出多规模训练与近线预计算部署方案。实验表明 LWGR 超越 8 个基线最高 11.23%，并在大型广告平台带来 1.35% 收入提升。

- **[Learning Decomposed Contextual Token Representations from Pretrained and Collaborative Signals for Generative Recommendation](https://doi.org/10.1145/3805712.3809578)** — `📎 Adjacent` · `SIGIR-2026` · _UIUC_
  <br>两阶段生成式推荐存在分词语义重构与交互建模目标不一致的问题，导致静态分词僵化且预训练语义易被覆盖。作者提出 DECOR 框架以兼顾预训练语义与表征适应性，通过上下文 token 组合依据用户交互细化嵌入，并利用分解嵌入融合整合预训练码本与协同嵌入。在三个真实数据集上的实验表明，DECOR 的推荐性能持续优于现有最优基线。

- **[MLLMRec: A Preference Reasoning Paradigm with Graph Refinement for Multimodal Recommendation](https://doi.org/10.1145/3805712.3809749)** — `📎 Adjacent` · `SIGIR-2026` · _National University of Defense Technology_
  <br>现有多模态推荐存在用户表征易受噪声污染或脱离历史行为，以及 KNN 物品图存在低相似噪声边且缺失受众共现关系的缺陷。作者提出带图精炼的偏好推理范式 MLLMRec，先利用 MLLM 将物品图像转化为高质量文本描述以弥合模态鸿沟，再将用户行为序列输入 MLLM 推理出提纯的潜在意图画像。同时，设计阈值控制去噪与拓扑感知增强策略精炼物品图结构。三个公开数据集上的实验显示，MLLMRec 取得最优性能，相比最佳基线平均提升达 21.48%。

- **[MVIGER: Multi-View Variational Integration of Complementary Knowledge for Generative Recommender](https://doi.org/10.1145/3805712.3809591)** — `📎 Adjacent` · `SIGIR-2026` · _Yonsei University · Korea University_
  <br>在基于语言模型的生成式推荐中，即便面对同一用户交互历史，不同的提示模板与异构物品索引类型也会导致生成结果不一致，且各视图蕴含互补偏好知识。为整合这种互补性并保障输出稳定，论文提出统一变分框架 MVIGER，将信息源的选择建模为带有可学习先验的离散隐变量。推理阶段，该先验支持模型自适应选取最相关信息源或聚合多源预测，以适配不同模板与索引组合。三个真实数据集的实验表明，MVIGER 通过有效融合互补知识显著超越现有生成式推荐基线。

- **[Mining Informative Interests via Latent Cross Reasoning for Search Enhanced Recommendation](https://doi.org/10.1145/3805712.3809678)** — `📎 Adjacent` · `SIGIR-2026` · _Renmin University of China (RUC) · University of International Business and Economics · Lenovo_
  <br>现有搜索增强推荐常平等编码所有搜索记录，忽略了大量无关或过时搜索带来的伪相关噪声。受人类决策启发，论文提出潜空间交叉推理方法 LCR-SER，先将搜推历史编码为全局兴趣，再于潜空间迭代推理动态筛选高价值搜索线索，并结合对比学习对齐目标物品与强化学习直优排序指标。公开数据集实验表明，LCR-SER 持续优于强基线，验证了潜空间推理的有效性。

- **[Mitigating Collaborative Semantic ID Staleness in Generative Retrieval](https://doi.org/10.1145/3805712.3809877)** — `📎 Adjacent` · `SIGIR-2026` · _ITMO University_
  <br>融合交互信号的 Semantic ID（SID）会随时间漂移而陈旧，导致协同语义脱离近期日志，而现有方案多假定词表固定或直接全量重建并重训检索器，计算代价高昂。论文在严格时序评测下系统分析了 SID 陈旧问题，提出轻量且模型无关的 SID 对齐更新方法。该方法将基于近期日志刷新的 SID 对齐至既有 SID 词表，使模型权重保持兼容并支持热启动微调，无需全量重建与重训。三个公开基准的实验表明，该方案在 Recall@K 与 nDCG@K 上稳定超越陈旧微调并将算力消耗降低约 8 至 9 倍。

- **[M²GR: Generative User Interest Modeling via Multi-Granularity Multi-Objective CoT for Industrial Recommendation](https://doi.org/10.1145/3805712.3808461)** — `📎 Adjacent` · `SIGIR-2026` · _JD.com_
  <br>针对现有单步生成式推荐难以刻画复杂动态兴趣、而已有 CoT 推理存在语义转换信息损失或隐式链条同质化的问题，本文提出工业级多粒度多目标思维链方法 M²GR。其多粒度链先并行预测品牌类目等粗粒度兴趣再细化到具体点击物品，多目标链则在此基础上递推预测下单兴趣；全程在物品空间开展隐式分步推理，完整保留行为信息并增强可控性与多样性。离线实验与线上 A/B 测试验证了 M²GR 的优越性及其工业可插拔部署能力。

- **[One-Pass Decoding for Generative Recommendation with WFST-Constrained A* Search](https://doi.org/10.1145/3805712.3809884)** — `📎 Adjacent` · `SIGIR-2026` · _Chinese Academy of Sciences (CAS)_
  <br>现有基于前缀树（trie）约束的生成式推荐采用自回归局部贪心解码，早期次优前缀会不可逆地限制后续搜索空间，引发误差传播与次优检索。论文提出单次前向解码框架 OneGR，在单次神经网络前向传播中全局一致地计算各位置 Semantic ID（SID）得分，消除迭代假设扩展与重复推理开销。针对合法 SID 的极度稀疏性，方法将合法 SID 空间编码为确定性加权有限状态转换器（WFST），并以单次得分作为加性路径代价执行 A* 搜索，从而保证全局最优 SID 预测。多基准实验表明，OneGR 持续超越强基线模型。

- **[OxygenREC: An Instruction-Following Generative Framework for E-commerce Recommendation](https://doi.org/10.1145/3805712.3808404)** — `📎 Adjacent` · `SIGIR-2026` · _JD.com_
  <br>传统推荐存在多阶段目标失配，现有生成式模型缺乏世界知识演绎推理能力，而线上直接部署 LLM 成本过高且多场景需分别训练。论文提出工业级快慢思考框架 OxygenREC，由近线 LLM 生成上下文推理指令并由高效编码器-解码器在线快速生成，通过指令引导检索（IGR）与 Q2I 损失实现可控语义对齐。后训练结合 MCTS 候选搜索与 Joint Pareto Optimization（JPO）实现跨场景策略对齐。在线部署在核心电商场景中持续提升了 GMV 与订单量。

- **[Pin-SCALE: Semantic Cascading and Alignment Learning for Engagement-Aware IDs in Cold-Start Recommendations](https://doi.org/10.1145/3805712.3808507)** — `📎 Adjacent` · `SIGIR-2026` · _Pinterest · Carnegie Mellon University (CMU)_
  <br>针对 Semantic ID 虽利好冷启动但难以有效融入级联判别式稠密检索系统的问题，本文提出端到端框架 Pin-SCALE。该框架通过保留残差量化层级的级联池化、融合协同互动模式的参与度感知分词，以及结合查询-物品与物品共现的多视图对比学习，使 SID 表征精准对齐用户互动预测。在 Pinterest 多场景测试并上线服务日均数十亿请求后，Pin-SCALE 取得新增 repins +3.67% 与全站 DAU +0.05% 的显著增长。

- **[RCLRec: Reverse Curriculum Learning for Modeling Sparse Conversions in Generative Recommendation](https://doi.org/10.1145/3805712.3809887)** — `📎 Adjacent` · `SIGIR-2026` · _Alibaba Group · Guangdong Laboratory of Artificial Intelligence and Digital Economy_
  <br>推荐中转化信号高度稀疏，现有行为感知生成式推荐仍依赖全历史注意力且缺乏额外转化监督。论文提出逆向课程学习框架 RCLRec，为转化目标逆序抽取相关历史子序列构造短课程作为解码前缀联合生成，并引入课程质量感知损失聚焦用户关键决策。离线实验与线上 A/B 测试均证明其优势，在线上部署中取得广告收入 +2.09%、订单 +1.86% 的显著收益。

- **[RQ-GMM: Residual Quantized Gaussian Mixture Model for Multimodal Semantic Discretization in CTR Prediction](https://doi.org/10.1145/3805712.3809968)** — `📎 Adjacent` · `SIGIR-2026` · _Tencent · Fudan University_
  <br>在 CTR 预测中直接联合训练预训练多模态连续嵌入易因目标失配与收敛速度不一导致次优结果，而传统离散化方法受限于码本利用率、重建精度与语义区分度不足。作者提出残差量化高斯混合模型 RQ-GMM，将概率建模引入多模态语义离散化以更好刻画嵌入空间的统计结构。通过结合高斯混合模型与残差量化，RQ-GMM 显著提升了码本利用率与重建精度。公开数据集与服务数亿用户的超大规模短视频平台线上 A/B 测试表明，RQ-GMM 带来 1.502% 的 Advertiser Value 提升并已全量部署。

- **[Reasoning-Grounded Intent Injection for Generative Recommendation](https://doi.org/10.1145/3805712.3808423)** — `📎 Adjacent` · `SIGIR-2026` · _JD.com_
  <br>基于 Semantic ID（SID）的工业生成式推荐依赖显式历史行为，难以主动激活用户潜在需求。为此，RIGER 离线通过提示校准与未来查询过滤流水线，将 LLM 意图推理蒸馏至轻量预测模型；在线通过行为锚定映射将预测意图转为 SID 原生 token 注入召回骨干，并结合带 KL 正则的 beam-aware GRPO 优化分层意图对齐奖励。离线与电商展示广告线上实验显示，RIGER 在微幅影响历史召回下大幅提升了意图对齐密度与多样性，并带来点击 +1.6% 与广告消耗 +1.3% 的收益。

- **[RecGPT-Mobile: On-Device Large Language Models for User Intent Understanding in Taobao Feed Recommendation](https://doi.org/10.1145/3805712.3808410)** — `📎 Adjacent` · `SIGIR-2026` · _Alibaba Group_
  <br>在用户意图快速演变的移动电商场景中，云端 LLM 推理往往带来高昂成本。论文提出面向淘宝信息流推荐的框架 RecGPT-Mobile，设计轻量级 LLM 意图理解智能体并直接部署于移动设备端，从而更快捕捉动态兴趣并实时调控推荐结果。大量离线分析与线上实验表明，该方法显著提升了推荐准确率，探索出生产级推荐端侧部署 LLM 的可行路径。

- **[RedGR: Unified Generative Retrieval for Recommendation in REDnote](https://doi.org/10.1145/3805712.3808417)** — `📎 Adjacent` · `SIGIR-2026` · _Xiaohongshu_
  <br>现有基于 Semantic ID（SID）的生成式召回多局限于单一点击任务，难以兼顾停留时长与互动等指标，且 SID 到具体物品的映射精度仍有不足。为此，小红书提出统一多任务生成式召回模型 RedGR：先利用 RQ-Kmeans 构建物品 SID 并在大规模行为数据上预训练，再通过任务专属指令微调联合生成多任务 SID 候选并取并集。同时，RedGR 引入 Swing 算法将显式协同信号融入 SID 至物品的映射阶段以保障召回质量。该模型已全量部署于小红书首页信息流服务数亿日活用户，线上 A/B 测试实现浏览时长 +0.178%、人均互动 +0.734% 与信息流活跃用户 +0.076% 的收益。

- **[SID-Coord: Coordinating Semantic IDs for ID-based Ranking in Short-Video Search](https://doi.org/10.1145/3805712.3808436)** — `📎 Adjacent` · `SIGIR-2026` · _Kuaishou_
  <br>大规模短视频搜索精排模型高度依赖稀疏哈希 ID（HID）的共现记忆，难以泛化至曝光稀缺的长尾物品，长期受困于记忆与泛化的权衡难题。对此，作者提出轻量级框架 SID-Coord，无需修改主干即可将离散可训练的 Semantic ID（SID）直接融入现有 ID 精排系统以协同记忆与泛化能力。该框架包含层次化 SID 注意力融合模块、自适应平衡两者的目标感知 HID-SID 门控机制，以及建模目标与历史语义分布的 SID 驱动兴趣对齐模块。真实生产环境线上 A/B 测试取得显著收益，搜索长播率提升 0.664%，搜索播放时长增加 0.369%。

- **[SIGMA: A Semantic-Grounded Instruction-Driven Generative Multi-Task Recommender at AliExpress](https://doi.org/10.1145/3805712.3808421)** — `📎 Adjacent` · `SIGIR-2026` · _Alibaba Group_
  <br>现有生成式推荐多局限于交互驱动的下一物品预测，难以追踪实时趋势演变并满足真实电商中多样化的业务任务与约束需求。论文提出在速卖通（AliExpress）部署的语义锚定指令驱动多任务生成推荐框架 SIGMA，先在统一潜空间融合通用语义与协同信号，并设计混合物品分词器兼顾精度与效率。随后构建大规模多任务指令微调数据集赋予指令遵循能力，并结合自适应概率融合的三步生成流程按任务需求校准准确度与多样性。离线实验与线上 A/B 测试均验证了 SIGMA 在多种真实任务中的有效性。

- **[Semantic IDs for Recommender Systems at Snapchat: Use Cases, Technical Challenges, and Design Choices](https://doi.org/10.1145/3805712.3808405)** — `📎 Adjacent` · `SIGIR-2026` · _Snap_
  <br>传统原子 ID 词表庞大且缺乏语义聚类能力，而如何将残差量化生成的 Semantic ID（SID）有效落地到工业精排与多路召回系统仍面临诸多工程挑战。论文系统总结了 Snapchat 将 SID 作为精排辅助特征及召回源的实践经验，剖析了实际落地遇到的技术难点、对照实验及迭代设计选择。通过将基础模型或协同信号表征量化为紧凑有序编码，SID 在更小基数下诱导了 ID 空间的语义聚类。离线基准测试与线上 A/B 实验均验证其收益，多个 SID 变体已成功上线生产模型。

- **[TRACE: Term-level Reasoning And Chain-of-thought Enhanced distillation for E-commerce Multi-modal Relevance Learning](https://doi.org/10.1145/3805712.3808468)** — `📎 Adjacent` · `SIGIR-2026` · _Alibaba Group · Shandong University · Ant Group_
  <br>电商搜索中的多模态相关性建模常因营销化标题与图像语义冲突而难以进行细粒度推理，而直接在线部署 LLM 计算开销过大。为此，作者提出两阶段框架 TRACE：首先利用词元级（term-level）CoT 奖励函数引导 GRPO，增强 LLM 对视觉与文本模态分别满足哪些查询词的逐步推理能力。随后，通过词元级知识蒸馏将该细粒度推理能力迁移至轻量级可部署模型中。离线评测及 1688.com 在线 A/B 测试表明，TRACE 显著提升了相关性判断效果，并带来 GMV +1.04%、LTV +0.906% 与 UV_L2O +0.523% 的业务收益。

- **[Towards Efficient and Generalizable Retrieval: Adaptive Semantic Quantization and Residual Knowledge Transfer](https://doi.org/10.1145/3805712.3808477)** — `📎 Adjacent` · `SIGIR-2026` · _Chinese Academy of Sciences (CAS) · JD.com · Harbin Institute of Technology (HIT) (+1)_
  <br>基于 Semantic ID 的生成式检索在工业应用中面临头部与尾部物品的权衡困境：数据丰富的头部物品易发生 ID 碰撞，而稀疏冷启动长尾物品易因语义碎片化导致泛化受阻。对此，作者提出 SA2CRQ 框架，通过序列自适应残差量化（SARQ）依据路径熵动态分配码长，为头部物品分配更长且具区分度的 ID、为尾部物品分配更短且易泛化的 ID。同时，锚定课程残差量化（ACRQ）利用头部物品学得的冻结语义流形正则化并加速尾部物品表征学习。工业搜索系统与多公开数据集实验证明，SA2CRQ 在冷启动检索场景下取得了持续改进。

- **[Universal Item Tokenization for Transferable Generative Recommendation](https://doi.org/10.1145/3805712.3809720)** — `📎 Adjacent` · `SIGIR-2026` · _Renmin University of China (RUC) · Tencent_
  <br>现有生成式推荐的物品分词器与推荐器通常局限于单一领域，难以有效迁移或适配至新领域。论文提出通用物品分词框架 UTGRec，通过适配 MLLM 与树状码本将多模态内容离散化为通用表征。在多域学习中，方法利用双轻量解码器重建文本与图像以捕获通用知识，并通过共现对齐与重建融入协同信号，继而联合预训练与跨域适配推荐器。四个公开数据集的实验表明，UTGRec 显著优于传统及现有生成式推荐基线。

- **[Verbalizing LightGCN: Direct Learning of Textual Representations from User-Item Interaction Graph via LLMs](https://doi.org/10.1145/3805712.3809621)** — `📎 Adjacent` · `SIGIR-2026` · _SMU_
  <br>传统协同过滤将 ID 映射为潜空间数值向量，但预训练 LLM 难以原生解读此类嵌入。论文提出 VerbaLightGCN，采用 CF-as-text 范式，沿用 LightGCN 消息传递并以 Chain-of-Thought 提示取代数值计算，直接用自然语言从交互图联合语义生成用户与物品画像。实验表明其优于零样本 LLM 与传统 CF 基线，生成画像有效融合了语义与协同信号。

- **[Verifiable Reasoning for LLM-based Generative Recommendation](https://doi.org/10.1145/3805712.3809622)** — `📎 Adjacent` · `SIGIR-2026` · [`arXiv:2603.07725`](https://arxiv.org/abs/2603.07725) · _National University of Singapore (NUS) · Meta_
  <br>现有基于 LLM 推理的生成式推荐多遵循“先推理后推荐”范式，由于缺乏中间过程校验，推理链条易出现同质化或误差累积导致的推理退化。论文提出“推理-验证-推荐”交错范式及实现模型 VRec，通过过程级验证提供可靠反馈以引导模型忠实理解用户偏好。依据可靠性与多维性原则，VRec 采用多维度混合验证器评估不同维度的偏好推理，并结合代理预测目标保证验证反馈的准确性。四个真实数据集的实验表明，VRec 在不牺牲效率的前提下大幅提升了推荐效果与可扩展性。

- **[A Unified Model for Personalization: Language-Steerable Generative Recommendation, Search, and User Understanding](https://doi.org/10.1145/3770855.3817955)** — `📎 Adjacent` · `KDD-2026` · _Spotify_
  <br>在异构大目录上部署兼具检索、推荐与推理的端到端 LLM 面临实体无歧义索引与工具编排复杂等瓶颈。作者提出无工具统一生成框架 NEO，将 Semantic ID 视作独立模态与自然语言交错建模，经分阶段模态对齐与指令微调结合受限解码，实现以语言指令操控任务、目标实体及输出格式。在超千万级跨媒体目录的离线实验中，NEO 在推荐、搜索和用户理解上均优于专用基线并呈现正向跨任务迁移。

- **[APAO: Bridging the Training-Inference Gap in Generative Recommendation via Adaptive Prefix-Aware Optimization](https://doi.org/10.1145/3770855.3818052)** — `📎 Adjacent` · `KDD-2026` · _Tsinghua University_
  <br>针对生成式推荐训练依赖真实 token 似然、而推理采用束搜索剪枝导致正确物品因早期前缀得分低被过早舍弃的训练-推理不一致问题，本文提出自适应前缀感知优化框架 APAO。APAO 引入前缀级优化损失以对齐推理目标，并设计自适应最差前缀优化策略在训练中动态强化脆弱前缀，提升正确候选在束搜索中的留存率。理论分析及多种生成式主干模型上的实验验证了 APAO 的有效性与稳定增益。

- **[Align-for-Fusion: Harmonizing Triple Preferences via Dual-oriented Diffusion for Cross-domain Sequential Recommendation](https://doi.org/10.1145/3770854.3780258)** — `📎 Adjacent` · `KDD-2026` · _National University of Defense Technology · National University of Singapore (NUS)_
  <br>现有跨域序列推荐（CDSR）多机械拼接对齐表征而忽视细粒度多域融合，且扩散推荐易受随机噪声干扰。HorizonRec 提出“为融合而对齐”框架，通过混合条件分布检索提取跨三域真实行为分布作为桥梁。随后利用双导向偏好扩散在混合表征监督下抑制噪声，引导提取各域目标相关兴趣。在两平台四个 CDSR 数据集上的实验验证了其优越性与鲁棒性。

- **[Atomic Intent Reasoning: Bringing LLM Semantics to Industrial Cross-Domain Recommendations](https://doi.org/10.1145/3770855.3818320)** — `📎 Adjacent` · `KDD-2026` · [`arXiv:2606.10357`](https://arxiv.org/abs/2606.10357) · _Hong Kong Polytechnic University (PolyU) · Kuaishou_
  <br>内容到电商的跨域推荐面临显著语义鸿沟与海量含噪行为序列，而 LLM 高延迟阻碍了线上直接部署。工业框架 AIR 将 LLM 推理迁移至离线阶段，在线上通过高效检索与组合动态构建用户意图表征，在保证语义一致性的同时实现约 400 倍推理加速。公开数据集评测达 SOTA，且快手电商大规模线上 A/B 测试取得 GMV 增长 +3.446% 等显著业务收益。

- **[Beyond Isolated Products: Vision-Language Reasoning for Aesthetic Product Recommendation](https://doi.org/10.1145/3770855.3818325)** — `📎 Adjacent` · `KDD-2026` · _Walmart · University of California, Riverside · Purdue University West Lafayette_
  <br>数字零售中用户难以凭孤立商品图预判空间整体搭配效果，由此产生的审美不确定性易导致购买犹豫与高退货率。作者提出端到端审美推荐框架 AestheticVLR，融合 LLM 的意图属性推理与 VLM 的视觉兼容评估，利用生成的参考场景作语义锚点指导跨品类结构化语义分解与约束感知综合。该系统能自动为各必要品类优选 3 至 4 款协调库存商品，打通从审美主题到购买的无缝转化体验。

- **[Breaking the Likelihood Trap: Consistent Generative Recommendation with Graph-structured Model](https://doi.org/10.1145/3770855.3818326)** — `📎 Adjacent` · `KDD-2026` · _Peking University (PKU) · Kuaishou_
  <br>生成式重排虽能建模序列整体依赖，却常陷入“似然陷阱”，导致高概率生成序列内容重复、被感知为低质内容。作者提出基于图结构模型的一致生成式推荐框架 CONGRATS，通过多路径图转移扩展解码空间兼顾多样性与转移依赖，并引入结合评估器的可微一致训练以直接对齐用户偏好。离线实验与日活超 3 亿的快手线上评测证实，CONGRATS 显著提升了推荐质量与多样性。

- **[Climber-Pilot: A Non-Myopic Generative Recommendation Model Towards Better Instruction-Following](https://doi.org/10.1145/3770855.3818340)** — `📎 Adjacent` · `KDD-2026` · _NetEase_
  <br>工业生成式召回因单步推理与延迟限制易陷入短视的局部最优预测，且难以高效遵循显式业务指令。作者提出统一框架 Climber-Pilot，利用 TAMIP 的时间感知掩码将多物品长程前瞻蒸馏进参数以消除短视并维持单步推理，同时通过 CGSA 稀疏注意力将类目控制与策略约束直接嵌入生成过程且不增推理步数。网易云音乐的离线实验与在线 A/B 测试表明，其稳定优于 SOTA 基线并提升核心业务指标 4.24%。

- **[DIREC: Diffusion-Based Review-Embedding Generation for Accurate Cross-Domain Recommendation](https://doi.org/10.1145/3770855.3817779)** — `📎 Adjacent` · `KDD-2026` · _Hanyang University_
  <br>现有跨域推荐多依赖用户表征迁移与嵌入匹配，忽略了文本评论中蕴含的细粒度用户—物品偏好信号。作者提出基于条件扩散模型的 DIREC，针对目标域用户—物品对直接生成评论嵌入并预测评分，通过目标感知源注意力构建引导条件，并借助目标域独占用户的评论预训练来捕获更广分布。三个跨域场景实验证实，DIREC 全面优于九个基线方法，MAE 最高降低 14.2%。

- **[DiKGRec: Generative Recommender Model with Diffusion and Knowledge Graph--Based Reasoning](https://doi.org/10.1145/3770854.3780190)** — `📎 Adjacent` · `KDD-2026` · _University of Oslo · OsloMet – Oslo Metropolitan University · Høyskolen Kristiania (+1)_
  <br>交互数据稀疏制约生成式推荐发展，而融合知识图谱（KG）的判别式模型易受噪声敏感、缺乏可解释性与冷启动乏力困扰。DiKGRec 设计整合扩散模型与 KG 推理的双架构生成模型，模拟用户偏好沿图谱传播至物品的过程，依托语义连接赋予模型可解释性与冷启动推理能力。三个基准数据集的评测表明其性能卓越，在 Recall@20 上平均超越 SOTA 方法 10% 以上。

- **[From Habits to Discovery: Deploying LLMs for Personalized Generative Recommendations at Spotify](https://doi.org/10.1145/3770855.3818419)** — `📎 Adjacent` · `KDD-2026` · _Spotify_
  <br>播客推荐需兼顾习惯收听与动态探索，但在生产环境部署 LLM 面临目录对齐、个性化与严格延迟约束。Spotify 提出生产级生成式推荐模型 GLIDE，依托 Semantic ID 将推荐转化为离散目录上的指令遵循任务，结合近期收听历史与上下文条件生成，并将长期用户嵌入作为软提示注入。数百万用户的线上 A/B 测试表明，GLIDE 在满足成本与延迟约束下使非习惯性播客播放提升达 5.4%、新节目发现提升达 14.3%。

- **[From Retrieval to Reasoning: Building Language-Steerable Discovery Systems at Spotify](https://doi.org/10.1145/3770855.3818634)** — `📎 Adjacent` · `KDD-2026`
  <br>传统发现平台长期割裂优化搜索与推荐，难以实现跨任务统一推理与自然语言交互。本报告总结了 Spotify 基于 Semantic ID 将检索、推荐、解释与用户理解统一于生成式框架的实践，剖析了生产级播客发现及语言可操控框架 NEO 的关键设计。针对生成推荐多解对齐与评估挑战，报告分享了基于行为信号学习、偏好感知优化与档案感知 LLM-as-a-judge 的线上经验与未来研究议程。

- **[Generative Recommendation for Large-Scale Advertising](https://doi.org/10.1145/3770855.3818424)** — `📎 Adjacent` · `KDD-2026` · [`arXiv:2602.22732`](https://arxiv.org/abs/2602.22732) · _Kuaishou_
  <br>针对常规 LLM 生成式推荐难以满足大型广告系统实时高吞吐与商业价值对齐需求的问题，本文提出全栈协同设计的广告生成式框架 GR4AD。该系统通过 UA-SID 编码复杂商业语义，采用惰性自回归解码器 LazyAR 降低推理开销，结合 VSL 与列表级强化学习 RSPO 优化价值回报，并依托动态束搜索适配线上负载。GR4AD 已全量部署于超 4 亿用户的快手广告系统，线上 A/B 测试取得高达 4.2% 的广告收入提升。

- **[G²PRO: Gradient-guided Graph Prompt Optimization for LLM-based POI Recommendation](https://doi.org/10.1145/3770855.3818010)** — `📎 Adjacent` · `KDD-2026` · _Nanyang Technological University (NTU) · BUPT · Singapore University of Technology and Design_
  <br>LLM 应用于下一个 POI 推荐时面临文本语义与连续时空信号的模态鸿沟，现有规则提示易引入冗余上下文。作者提出协同框架 G²PRO，构建用户行为时空知识图谱并训练轻量 GNN 提示选择器筛选关键节点，同时设计梯度引导的正提示标注策略，利用嵌入梯度量化 POI 贡献使提示构造可优化学习。四个真实数据集上的实验与消融研究表明，G²PRO 一致优于传统与 LLM 类 SOTA 基线。

- **[HGenPush: A Heterogeneous Generative Recommendation Architecture for Industrial Push Notification Systems](https://doi.org/10.1145/3770855.3818429)** — `📎 Adjacent` · `KDD-2026` · [`arXiv:2607.03362`](https://arxiv.org/abs/2607.03362) · _Kuaishou_
  <br>现有生成式推荐多局限于单一内容类型且依赖低效自回归解码，难以在推送场景兼顾优质内容与信赖作者推荐。作者提出端到端异构架构 HGenPush，融合多场景多视角行为理解与视频—作者双分支异构生成模块，以轻量多 token 并行预测替代自回归解码，并通过用户反馈奖励对齐消费偏好。该架构已在快手推送系统上线部署，实现了日活用户（DAU）0.181% 的显著提升。

- **[HiST: Hierarchical Semantic Tree Augmentation for Generative Recommendation](https://doi.org/10.1145/3770855.3817719)** — `📎 Adjacent` · `KDD-2026` · _Chinese Academy of Sciences (CAS) · Institute of Microelectronics_
  <br>生成式推荐中的词元化算法普遍存在“语义分支漂移”现象，语义相近的物品常落入语义树的不同分支，造成 Semantic ID 信息丢失并损害推荐精度。为此，HiST 框架利用已训练的词元化器构建全量物品语义树，自底向上提取层级信息并与原始 Semantic ID 融合以增强表征能力。端到端训练期间，HiST 为 Semantic ID 与层级描述组件分别设计预测目标，协同学习离散结构与语义关联。多数据集实验证实，HiST 能显著提升推荐效果，并可无缝集成多种现有词元化方法带来稳定增益。

- **[Intuition-Guided Latent Reasoning for LLM-Based Recommendation](https://doi.org/10.1145/3770855.3817855)** — `📎 Adjacent` · `KDD-2026` · [`arXiv:2606.27684`](https://arxiv.org/abs/2606.27684) · _Beihang University · USTC · CUHK (+2)_
  <br>现有 LLM 潜空间推理推荐多从无约束起点推演，隐藏状态与目标物品嵌入失配易致推理轨迹偏离。受认知直觉启发，IntuRec 提出两阶段锚定框架：提取阶段先基于用户历史生成 Top-K 候选作为直觉源，注入阶段经自注意力与交叉注意力将其转化为偏好对齐的直觉嵌入以初始化推理起点。多真实数据集实验验证 IntuRec 持续超越现有 SOTA 基线。

- **[MGFRec: Towards Reinforced Reasoning Recommendation with Multiple Groundings and Feedback](https://doi.org/10.1145/3770854.3780206)** — `📎 Adjacent` · `KDD-2026` · _USTC · Hefei University of Technology · Kuaishou_
  <br>现有基于 LLM 的推理推荐仅在语言空间推演而脱离真实物品空间，易过度解读用户兴趣并偏离实际物品。MGFRec 提出在推理阶段实施多轮 Grounding，引导 LLM 持续理解并对齐真实物品空间。该框架进一步引入 User Agent 在每轮 Grounding 提供反馈，协助模型精准识别并适配用户兴趣。三个 Amazon 评论数据集上的综合实验验证了多轮 Grounding 与反馈机制的有效性。

- **[MTGenRec: An Efficient Distributed Training System for Generative Recommendation Models in Meituan](https://doi.org/10.1145/3770854.3783925)** — `📎 Adjacent` · `KDD-2026` · _Wuhan University · Meituan_
  <br>工业生成式推荐（GRM）训练受限于静态表支持不足与稀疏计算低效。美团分布式系统 MTGenRec 以动态哈希表支持稀疏嵌入实时增删，结合动态序列负载均衡消除 GPU 算力倾斜，并用特征 ID 去重与自动表合并加速查表。其在百卡扩展下提升吞吐 1.6–2.4 倍，日均服务数亿请求，外卖平台录得订单量 +1.22% 与 PV_CTR +1.31% 提升。

- **[ManCAR: Manifold-Constrained Latent Reasoning with Adaptive Test-Time Computation for Sequential Recommendation](https://doi.org/10.1145/3770855.3818166)** — `📎 Adjacent` · `KDD-2026` · _Xiamen University · Nanyang Technological University (NTU)_
  <br>序列推荐潜在多步推理缺乏可行性约束，易发生轨迹偏离有效区域的“潜空间漂移”。ManCAR 将推理视作协同流形导航，基于近期行为协同邻域构建局部意图先验并在训练中逐步对齐潜预测分布，以约束轨迹位于合法流形内。测试时推理随预测分布稳定而自适应中止以防过拟合，并给出变分理论支撑。实验显示其持续领先基线，NDCG@10 最高相对提升达 46.88%。

- **[On the Memorization and Generalization of Generative Recommendation](https://doi.org/10.1145/3770855.3818148)** — `📎 Adjacent` · `KDD-2026` · _Carnegie Mellon University (CMU) · UC San Diego (UCSD) · Meta_
  <br>针对生成式推荐（GR）是否真正因强泛化超越物品 ID 模型缺乏系统验证的问题，本文将样本划分为记忆型与泛化型，揭示 GR 擅长泛化样本而 ID 模型精于记忆样本。通过下沉至 token 视角分析，研究发现 GR 表面的物品级泛化往往源于 token 级记忆，进而提出记忆感知指示器按样本自适应融合两种范式。实验证实了二者互补性，自适应集成有效提升了整体推荐性能。

- **[OnePiece: Bringing Context Engineering and Reasoning to Industrial Cascade Ranking System](https://doi.org/10.1145/3770855.3818456)** — `📎 Adjacent` · `KDD-2026` · _Renmin University of China (RUC) · Nanyang Technological University (NTU) · USTC (+1)_
  <br>针对工业搜推系统仅移植 Transformer 架构收益有限、未能发挥上下文工程与多步推理威力的问题，论文提出统一级联召回与排序的纯 Transformer 框架 OnePiece。该框架引入结构化上下文工程以统一编织历史、偏好与场景信号，设计块级隐式推理以按块大小扩展多步表征优化带宽，并借由用户反馈链实施渐进式多任务监督训练。OnePiece 在 Shopee 主搜上线后实现人均 GMV 提升 1.80% 及广告收入增长 3.33%。

- **[OneRank: Unified Transformer-Native Ranking Architecture for Multi-Task Recommendation](https://doi.org/10.1145/3770855.3818457)** — `📎 Adjacent` · `KDD-2026` · _Renmin University of China (RUC) · Nanyang Technological University (NTU)_
  <br>现有工业多任务排序解耦编码器与预测头，易引发信息瓶颈、梯度冲突及数据流不兼容。OneRank 提出 Transformer 原生多任务框架，前向通过任务条件选择与受控交互自底向上建模，反向采用跨任务梯度分离阻断负迁移，并以动态匹配评分替代静态 MLP。大规模工业数据集的离线与线上实验表明，该框架在保持计算效率的同时显著超越 SOTA 基线。

- **[PCR-CA: Parallel Codebook Representations with Contrastive Alignment for Multiple-Category App Recommendation](https://doi.org/10.1145/3770855.3818459)** — `📎 Adjacent` · `KDD-2026` · _Microsoft_
  <br>多类别应用语义重叠使传统体系与分层量化难以兼顾，PCR-CA 先提取应用多模态嵌入，再通过并行码本 VQ-AE 独立编码玩法、画风等多元语义。其结合双层级对比对齐损失及双注意力融合机制桥接 ID 与语义特征，显著改善长尾表征。实验获总 AUC +0.76% 与长尾 +2.15% 提升，线上获 CTR +10.52% 与 CVR +16.30% 增益并已部署微软商店。

- **[PinRec: Unified Generative Retrieval Model for Pinterest Recommender Systems](https://doi.org/10.1145/3770855.3818462)** — `📎 Adjacent` · `KDD-2026` · _Pinterest_
  <br>针对现有生成式召回需为各业务场景分立建模、且局限于单一步预测难以对齐多元业务目标的问题，本文提出面向 Pinterest 全场景的统一生成式召回模型 PinRec。该模型先基于跨场景聚合的用户行为序列进行预训练，再分场景利用曝光数据微调，并引入结果条件生成机制以精准靶向各场景特定互动目标。实验与规模化部署表明 PinRec 兼顾效果、多样性与效率，在搜索场景实现 saves 指标 +4% 的显著提升。

- **[ProEx: A Unified Framework Leveraging Large Language Model with Profile Extrapolation for Recommendation](https://doi.org/10.1145/3770854.3780284)** — `📎 Adjacent` · `KDD-2026` · _Anhui University · University of Queensland (UQ)_
  <br>基于 LLM 构建单一用户或物品画像难以覆盖复杂意图，且易因模型输出不稳导致偏差并损伤推荐表现。ProEx 框架利用思维链推理外推生成多面画像，映射至语义空间后构建表征画像线性组合的“环境”，并通过最小化跨环境差异揭示用户偏好的内在不变性。将其接入三类判别式与三类生成式模型并在三数据集验证，均显著增强了基座推荐效果。

- **[ReSOT: Re-balance Semantic ID with Optimal Transport for Generative Recommendation](https://doi.org/10.1145/3770855.3817834)** — `📎 Adjacent` · `KDD-2026` · _Zhejiang University (ZJU) · Renmin University of China (RUC)_
  <br>生成式推荐中现有 Semantic ID 量化多依赖点式重建与启发式冲突消解，易破坏语义邻域并导致关系结构失真。作者提出统一框架 ReSOT，利用结构感知重建模块对齐嵌入空间中的物品间相对关系，并结合非平衡最优传输软量化在冲突缓解与语义邻域保持间取得更优权衡。真实数据集上的广泛实验验证，该分词方案能以语义一致且冲突可控的方式有效保留物品关系结构。

- **[Reasoning over Semantic IDs Enhances Generative Recommendation](https://doi.org/10.1145/3770855.3818122)** — `📎 Adjacent` · `KDD-2026` · [`arXiv:2603.23183`](https://arxiv.org/abs/2603.23183) · _National University of Singapore (NUS) · USTC · Tencent_
  <br>针对基于 Semantic ID（SID）的生成式推荐因物品 token 缺乏原生语义且缺乏高质量推理标注、导致难以激发 LLM 推理的问题，本文提出两阶段框架 SIDReasoner。该框架先依托强教师合成的多任务语料强化 SID-语言对齐以激活可迁移推理能力，再采用结果驱动的强化学习自动优化推理轨迹，无需显式推理过程标注。三个真实数据集实验证实其显著提升了推荐准确度、可解释性及跨域泛化表现。

- **[S 2 GR: Stepwise Semantic-Guided Reasoning in Latent Space for Generative Recommendation](https://doi.org/10.1145/3770855.3817720)** — `📎 Adjacent` · `KDD-2026` · _Kuaishou_
  <br>现有生成式推荐多直接生成 Semantic ID（SID），且推理与生成分离，易致层级码本计算失衡与推理路径缺乏可解释监督。S2GR 先融合共现关系、负载均衡与均匀性目标优化码本，强化由粗到细的语义层次；再于每步生成前插入表征粗粒度语义的思考 token，通过码本簇分布对比学习实现跨层均衡聚焦。离线实验及大型短视频平台线上 A/B 测试均验证了 S2GR 的显著效果。

- **[S-GRec: Personalized Semantic-Aware Generative Recommendation with Asymmetric Advantage](https://doi.org/10.1145/3770855.3818473)** — `📎 Adjacent` · `KDD-2026` · _Tencent_
  <br>生成式推荐依赖行为日志易受弱监督局限，而直接引入 LLM 先验面临商业目标冲突与推理高耗障碍。S-GRec 解耦线上轻量生成器与离线 LLM 语义评判，先由两阶段个性化评判器产出可解释维度语义奖励，再通过非对称优势策略优化（A2PO）以商业目标为锚并按一致性条件注入语义优势。生产系统实验在免除实时 LLM 推理下实现 CTR 显著增长与 GMV 提升 1.19%。

- **[Sharpness-aware Model Merging with Salience Recovery for LLM-based Cross-Domain Sequential Recommendation](https://doi.org/10.1145/3770855.3817945)** — `📎 Adjacent` · `KDD-2026` · _Zhejiang University (ZJU) · Hangzhou Dianzi University_
  <br>基于模型合并的 LLM 跨域序列推荐虽扩展性强，却受参数未对齐与统计同质化影响，面临跨域知识冲突与多域性能饱和瓶颈。作者提出 SharpRec 框架，通过锐度感知几何对齐模块构建低干扰参数融合基础，并结合偏好显著性激活模块恢复关键的目标域特有表征。在双域及多域数据集上的广泛实验表明，SharpRec 持续超越现有 SOTA 基线并有效抬升融合模型性能上限。

- **[Spend Search Where It Pays: Value-Guided Structured Sampling and Optimization for Generative Recommendation](https://doi.org/10.1145/3770855.3817873)** — `📎 Adjacent` · `KDD-2026` · _Tencent_
  <br>针对生成式推荐 RL 微调中似然主导解码偏向局部高概率前缀、导致高回报分支探索不足与优势压缩的痛点，论文提出树结构强化框架 V-STAR。该框架先由 VED 识别决策节点并定向加深高潜力前缀以高效探索，再提出 Sibling-GRPO 利用树拓扑计算兄弟相对优势，将优化信号聚焦于关键分支。离线与线上数据集实验证明，V-STAR 在严格延迟限制下在推荐精度与候选多样性上均全面超越现有基线。

- **[Stochastic Primal-Dual Decoding for Multiobjective Generative Recommender Systems](https://doi.org/10.1145/3770855.3817806)** — `📎 Adjacent` · `KDD-2026` · [`arXiv:2607.19357`](https://arxiv.org/abs/2607.19357)
  <br>工业多目标推荐列表常需在相关性外满足属性或公平性等约束，但现有后处理方法忽视了生成式推荐的序列特性，而训练期嵌入辅助目标在大规模系统中又难以落地。该研究提出一种无需修改或重训底模的轻量级推理期解码层，将自回归序列生成建模为在线约束优化问题，依据各目标的剩余松弛量动态调节权衡。其通过随机原始-对偶近似方案在解码时平衡相关性与辅助目标，并给出约束违背与遗憾度理论保证。离线评测及大规模真实在线 A/B 测试表明，该方案在零用户满意度损失下实现了辅助目标 +1.8% 的提升。

- **[Stop Treating Collisions Equally: Qualification-Aware Semantic ID Learning for Recommendation at Industrial Scale](https://doi.org/10.1145/3770855.3818486)** — `📎 Adjacent` · `KDD-2026` · _UESTC · Kuaishou_
  <br>针对 Semantic ID 学习易发生产生语义纠缠的码本碰撞、且现有方法未区分有害冲突与良性冗余的问题，论文提出端到端框架 QuaSID。QuaSID 结合按汉明重叠严重度缩放的边际排斥约束、过滤良性重叠噪声的冲突感知有效对掩码，以及注入协同信号的双塔对比目标，实现选择性碰撞治理。公开基准上其 Top-K 排序提升 5.9%，快手电商 5% 流量测试实现 GMV-S2 +2.38% 及冷启成单量最高 +6.42%。

- **[Tutorial on Generative Recommendation: Foundations and Frontiers](https://doi.org/10.1145/3770855.3816450)** — `📎 Adjacent` · `KDD-2026` · _City University of Hong Kong (CityU) · Kuaishou_
  <br>传统多阶段判别式推荐流水线架构割裂，易引发跨阶段误差传播并限制硬件利用率。本教程围绕分词化、模型架构与优化策略三解耦视角系统综述了生成式推荐进展，梳理了离散表征演进、主流架构权衡以及从监督下一词元预测向强化学习优化的范式转变。文章进一步结合工业部署实践探讨了开放挑战，为研发端到端下一代生成式推荐系统提供了基础参考与行动蓝图。

- **[Uncertainty-aware Generative Recommendation](https://doi.org/10.1145/3770855.3817975)** — `📎 Adjacent` · `KDD-2026` · [`arXiv:2602.11719`](https://arxiv.org/abs/2602.11719) · _USTC_
  <br>现有生成式推荐偏好优化多依赖二元结果正误，存在忽视生成置信度、样本难度及缺乏显式置信表达的“不确定性盲区”。UGR 框架将不确定性作为自适应优化核心，协同不确定性加权奖励惩罚自信错误、难度感知优化防过早收敛，以及显式置信度对齐三项机制。实验表明 UGR 不仅大幅提升推荐效果并稳固训练动态，还赋能可靠的风险感知下游应用。

- **[Understanding Generative Recommendation with Semantic IDs from a Model-scaling View](https://doi.org/10.1145/3770855.3817976)** — `📎 Adjacent` · `KDD-2026` · _Michigan State University · Snap_
  <br>针对基于 Semantic ID 的生成式推荐在扩大编码器、分词器或主干时易遇性能饱和的问题，本文从缩放视角指出 SID 语义容量受限是核心瓶颈，并重访直接使用文本表征的 Text-based GR 范式。跨 44M 至 14B 参数的实验表明，Text-based GR 缩放特性显著更优，性能最高超越 SID 范式上限 20%。研究同时打破偏见，证明 LLM 捕获协同过滤交互的能力随参数规模扩大而持续提升。

- **[Unifying Behavior Modeling and Semantic Generation for Generative Recommendation](https://doi.org/10.1145/3770855.3818045)** — `📎 Adjacent` · `KDD-2026` · _South China University of Technology_
  <br>现有基于 Semantic ID 的生成式推荐存在语义偏好偏差，易忽略语义关联弱但行为协同性强的物品。作者提出 OMG 框架，利用混合行为—语义编码同时提取协同与语义特征，借助行为—语义潜空间推理将行为表征渐进转换至语义空间以指导解码，并采用行为奖励强化的生成策略进一步对齐用户行为。基准数据集实验证明，OMG 稳定超越了现有主流基线方法。

- **[Vectorizing the Trie: Efficient Constrained Decoding for LLM-based Generative Retrieval on Accelerators](https://doi.org/10.1145/3770855.3818506)** — `📎 Adjacent` · `KDD-2026` · _Google / DeepMind · Yale University_
  <br>针对生成式召回在按业务规则限制输出集合时、传统 Trie 受限解码在 TPU/GPU 上延迟过高的问题，本文提出向量化受限解码技术 STATIC。该方法将前缀树展平为静态压缩稀疏行（CSR）矩阵，从而把不规则树遍历彻底转化为适配硬件加速器的向量化稀疏矩阵运算。在服务数十亿用户的视频平台部署中，STATIC 每步仅增 0.033ms 延迟，较 CPU Trie 提速 948 倍，并显著改善了公开基准上的冷启动表现。

- **[A Generative Contextual Comprehension Paradigm for Takeout Ranking Model](https://doi.org/10.1145/3774904.3792818)** — `📎 Adjacent` · `WWW-2026` · _JD.com_
  <br>外卖等本地生活服务的精排模型常依赖碎片化模块与手工特征，难以解析受动态时空和个体上下文影响的复杂用户意图。论文将排序重构为上下文理解任务，提出包含 Generative Contextual Encoder (GCE) 与 Generative Contextual Fusion (GCF) 的统一框架。GCE 通过个性化、群体和动态三类上下文增强器提取多维信号，再由 GCF 经低秩适配融合。在大规模外卖广告平台的实验与部署证明其显著提升了 CTR 与平台收入。

- **[Auditing Textual Context in Sequence-Aware Explainable Recommendation](https://doi.org/10.1145/3774904.3792920)** — `📎 Adjacent` · `WWW-2026` · _Universitat de Barcelona · University of Cagliari_
  <br>自解释序列推荐在数据稀疏时易生成重复或无关的解释，但如何将历史交互中的丰富文本信息有效注入物品表征以支撑推理路径尚缺乏系统探索。论文对序列感知可解释推荐中的文本上下文注入方案开展全面审计，系统比较了多种细粒度属性观点文本聚合策略、Transformer 内早期至晚期多模态融合机制以及不同解释生成训练范式。在三个真实数据集上的实验揭示了有效利用文本信息的最佳实践步骤，可同步提升推荐精度与解释质量。

- **[Beyond the Flat Sequence: Hierarchical and Preference-Aware Generative Recommendations](https://doi.org/10.1145/3774904.3792790)** — `📎 Adjacent` · `WWW-2026` · _Harbin Institute of Technology (HIT) · Huawei · BUPT_
  <br>以 HSTU 为代表的生成式推荐模型采用“平坦序列”假设，忽略了行为的会话层级结构，且稠密注意力在稀疏历史中易引入噪声并造成计算低效。为此，论文提出两阶段框架 HPGR，先在预训练阶段通过基于会话的 Masked Item Modeling (MIM) 学习层级语义表征。微调阶段再借此实施 Preference-Guided Sparse Attention，动态聚焦最相关历史以提升信噪比与效率。在 APPGallery 工业数据集及线上 A/B 测试中，HPGR 显著超越 HSTU 与 MTGR 等基线。

- **[Bringing Reasoning to Generative Recommendation Through the Lens of Cascaded Ranking](https://doi.org/10.1145/3774904.3792980)** — `📎 Adjacent` · `WWW-2026` · [`arXiv:2602.03692`](https://arxiv.org/abs/2602.03692) · _National University of Singapore (NUS) · USTC · Renmin University of China (RUC) (+1)_
  <br>生成式推荐在逐步解码过程中存在严重的“偏差放大”问题，根源在于对编码历史的同质化依赖以及固定计算预算限制了对用户偏好的深度理解。受多阶段级联排序启发，CARE 框架通过渐进式历史编码机制在生成各步动态融入更细粒度的历史信息，并设计查询锚定推理机制借助并行推理步投入更多算力以深挖历史偏好。在三种生成式推荐骨干与四个数据集上的实验表明，CARE 在推荐准确性、多样性、计算效率及模型可扩展性方面均展现出显著优势。

- **[COINS: Semantic Ids Enhanced Cold Item Representation for Click-through Rate Prediction in E-commerce Search](https://doi.org/10.1145/3774904.3792902)** — `📎 Adjacent` · `WWW-2026` · _Kuaishou · Alibaba Group_
  <br>现代搜推平台中冷启动物品协同信号缺失会加剧马太效应并损伤多样性，现有对齐方法往往忽略了内容与协同信息间的不对称性及物品间的细粒度差异。为此，COINS 提出基于 Semantic ID 融合对齐的冷启动表征增强方案，利用 RQ-OPQ 编码同步量化物品内容与协同信息，再执行两步对齐：通过 RQ 编码跨物品迁移共享协同信号，同时依托 OPQ 编码刻画个体差异化信息。大规模工业数据集离线实验与严格线上 A/B 测试均证实，COINS 在电商搜索 CTR 预估上取得了统计显著的增益。

- **[DTRec: Learning Dynamic Reasoning Trajectories for Sequential Recommendation](https://doi.org/10.1145/3774904.3792907)** — `📎 Adjacent` · `WWW-2026` · _CUHK · HKUST · UTS (+2)_
  <br>现有推理增强序列推荐受限于静态推理轨迹，平坦监督信号使推理方向偏离人类分层认知，固定步数又导致计算冗余。为此，论文提出动态推理框架 DTRec，从方向与深度双维度进行优化。该框架通过 Hierarchical Process Supervision (HPS) 提供由粗到细的层级监督信号，并由 Adaptive Reasoning Halting (ARH) 联合监测三项指标动态中止推理。在三个真实数据集上，DTRec 最高提升性能 24.5% 并节省高达 41.6% 的计算成本。

- **[DiffGRM: Diffusion-based Generative Recommendation Model](https://doi.org/10.1145/3774904.3792156)** — `📎 Adjacent` · `WWW-2026` · _Kuaishou_
  <br>自回归生成式推荐在预测多位 Semantic ID 时存在两大结构瓶颈：左至右因果掩码阻断了项内数字的双向关联，且均匀的下一词元损失对不同语义粒度数字施以均等权重。DiffGRM 以离散掩码扩散模型取代自回归解码器，实现了双向上下文感知与任意顺序并行生成。其核心涵盖用于均衡解耦数字信息的并行语义编码（PSE）、聚焦高价值不确定信号的一致加噪训练（OCN），以及优先填充高置信数字并产出多样化 Top-K 候选的并行去噪推理（CPD）。多数据集实验表明，DiffGRM 相比强基线将 NDCG@10 提升了 6.9%–15.5%。

- **[Diffusion Generative Recommendation with Continuous Tokens](https://doi.org/10.1145/3774904.3792428)** — `📎 Adjacent` · `WWW-2026` · _Hong Kong Polytechnic University (PolyU) · City University of Hong Kong (CityU) · National University of Defense Technology_
  <br>现有基于 LLM 的推荐系统多采用向量量化词元化器将物品离散化，但标准量化中不可微的 argmin 操作常引发梯度传播失准与信息有损学习。ContRec 框架通过引入连续词元突破离散限制，核心由防坍缩连续变分自编码器 σ-VAE Tokenizer 与利用 Dispersive Loss 对隐式偏好行条件下一词元扩散建模的 Dispersive Diffusion 模块构成。推理时，ContRec 联合 LLM 的文本推理输出与扩散模型生成的潜在表征完成 Top-K 检索。在四个数据集上的大量实验证明，ContRec 持续优于传统模型及现有最优 LLM 推荐方法。

- **[Guiding Generative Recommender Systems with Structured Human Priors via Multi-head Decoding](https://doi.org/10.1145/3774904.3792100)** — `📎 Adjacent` · `WWW-2026` · _UC Berkeley · Meta · University of California, Santa Cruz (+2)_
  <br>物品分类体系与时间模式等结构化人类先验对提升推荐多样性与新颖性等非精度目标至关重要，但现有方案多将其置于后置排序而与主模型脱节，或在无监督意图学习中舍弃先验。该研究提出骨干网络无关的框架，受高效 LLM 解码启发引入轻量级先验条件适配器头，将人类先验直接融入生成式推荐的端到端训练中。模型借助多头解码沿交互类型与长短期兴趣等可解释维度解耦意图，并通过层级组合策略刻画跨先验复杂交互。三大规模数据集实验证实，该方法同步提升精度与非精度指标，并增强了对长上下文及大参数规模的利用率。

- **[Iterative Semantic Reasoning from Individual to Group Interests for Generative Recommendation with LLMs](https://doi.org/10.1145/3774904.3792123)** — `📎 Adjacent` · `WWW-2026` · _Chongqing University of Technology · Chongqing Normal University_
  <br>现有基于 LLM 的生成式推荐多侧重语义表征融合，而未能依据行为理论完成从显式个体兴趣到隐式群体兴趣的推理。论文提出迭代语义推理框架 ISRF，先对物品属性开展多步双向推理以构建刻画显式兴趣的语义交互图。接着基于语义物品特征构建相似性用户图以推断群体隐式兴趣，并通过迭代批优化使个体与群体兴趣相互引导增强。在 Sports、Beauty 和 Toys 数据集上的实验证实 ISRF 超越 SOTA 基线。

- **[NEZHA: A Zero-sacrifice and Hyperspeed Decoding Architecture for Generative Recommendations](https://doi.org/10.1145/3774904.3792797)** — `📎 Adjacent` · `WWW-2026` · _City University of Hong Kong (CityU) · Alibaba Group_
  <br>基于 LLM 的生成式推荐因推理延迟过高难以满足高吞吐实时服务，而传统推测解码依赖独立草稿模型与模型验证器，反而引入额外训练与延迟负担。NEZHA 将轻量级自回归草稿头直接嵌入主模型实现高效自草稿，并配合特定输入提示结构保持序列生成完整性。同时，针对严重影响推荐效果的幻觉问题，NEZHA 设计了基于哈希集合的高效无模型验证器。公开数据集验证了其性能无损加速效果，且该架构自 2025 年 10 月起已在淘宝部署服务数亿日活用户，带来 1.2% 的业务提升与十亿级广告收入增长。

- **[PLUM: Adapting Pre-trained Language Models for Industrial-scale Generative Recommendations](https://doi.org/10.1145/3774904.3792802)** — `📎 Adjacent` · `WWW-2026` · _Google / DeepMind_
  <br>针对如何将预训练 LLM 的序列建模能力与世界知识适配至工业级推荐系统的挑战，该研究提出 PLUM 框架。PLUM 涵盖基于 Semantic ID 的物品词元化、领域数据继续预训练（CPT）及面向生成式检索的任务微调，直接依据用户上下文生成推荐物品的 Semantic ID。研究还系统总结了模型缩放规律、CPT 实践经验及多项 Semantic ID 增强技术。大规模内部视频数据集实验表明，PLUM 相比基于大嵌入表的高度优化生产模型检索提升显著，并已结合对应训练与推理方案在 YouTube 上线服务数十亿用户。

- **[ScotRec: Social Chain-of-Thought LLM Reasoning for Recommendation](https://doi.org/10.1145/3774904.3792313)** — `📎 Adjacent` · `WWW-2026` · _UESTC · National University of Singapore (NUS) · Southwestern University of Finance and Economics (+1)_
  <br>尽管 LLM 具备强知识整合与推理能力，但其固有的确认偏差（倾向强化用户既有观点而忽视多元信念）制约了推荐表现。社会化思维链推理框架 SCoTRec 首先从用户评论中抽取情感词构建情感感知用户画像，继而将社会化情感信息注入按情感路径分类的推理单元。推理过程中，模型采用回溯、舍弃、保留与聚合四类人类评估操作模拟细腻的情感认知与人际影响，有效缓解确认偏差。在四个基准数据集上的实验证实，SCoTRec 能显著减轻确认偏差并全面提升推荐效果。

- **[Sharpness-Consistent Cross-Domain Recommendation for Cold-Start Items](https://doi.org/10.1145/3774904.3792576)** — `📎 Adjacent` · `WWW-2026` · _UESTC_
  <br>冷启动场景因交互稀疏制约推荐效果，而现有基于 Semantic ID 与跨域迁移的方法将 Semantic ID 学习与推荐训练割裂为独立阶段，限制了泛化能力。论文提出锐度一致性跨域推荐框架 SC2 Rec，在冷启动场景下交替优化损失地形的锐度，并强制热域与冷域间的损失地形保持一致。该机制引导模型收敛至统一且更平坦的极小值以增强泛化。工业数据集实验验证了 SC2 Rec 的有效性，作者并开源了高质量基准数据集。

- **[ThinkRec: Thinking-based recommendation via LLM](https://doi.org/10.1145/3774904.3792070)** — `📎 Adjacent` · `WWW-2026` · _Zhejiang University (ZJU) · Ant Group · Shanghai Artificial Intelligence Laboratory_
  <br>现有基于 LLM 的推荐（LLM4Rec）多停留于依赖点击历史表层特征的“系统 1”直觉匹配，缺乏深层行为逻辑推理导致结果易出错。为此，ThinkRec 框架通过注入合成推理轨迹激活类似 CoT 的思考机制，引导模型深入剖析交互历史与用户偏好以作出理性推荐决策。针对推荐数据分布高度多样带来的推理难度，该框架进一步设计了实例级专家融合机制，依据用户潜在特征动态分配专家权重以适配个性化推理路径。在多个真实网页用户行为数据集上的实验证明，ThinkRec 在推荐精度与可解释性上均显著超越基线。

- **[Token-level Collaborative Alignment for LLM-based Generative Recommendation](https://doi.org/10.1145/3774904.3792727)** — `📎 Adjacent` · `WWW-2026` · _USTC · Ant Group · Rutgers University_
  <br>现有基于 LLM 的生成式推荐难以有效吸收协同过滤信号，核心症结在于协同过滤的物品级偏好与 LLM 词元级下一词元预测（NTP）间存在优化目标错位。即插即用框架 TCA4Rec 在优化层面建立显式接口：通过 Collaborative Tokenizer 将物品级协同过滤 logits 投影至 LLM 词元空间分布，并利用 Soft Label Alignment 将协同分布融入独热监督以优化软 NTP 目标。该设计在保持语义生成流畅度的同时实现了可控的行为对齐，且兼容任意协同过滤与解码器架构 LLM 推荐模型。广泛实验表明 TCA4Rec 跨多种基座均能带来一致提升。

- **[Towards Context-aware Reasoning-enhanced Generative Searching in E-commerce](https://doi.org/10.1145/3774904.3792562)** — `📎 Adjacent` · `WWW-2026` · _USTC · Kuaishou_
  <br>电商搜索推荐中，时空特征、历史交互与当前查询等复杂上下文蕴含互补于显式查询词的隐式偏好，但现有方法难以充分整合多源上下文并捕捉其与候选物品的深层关联。该研究提出上下文感知的推理增强生成式搜索框架，将异构用户与物品上下文统一对齐为文本或文本 Semantic ID。针对显式推理轨迹缺失，其设计了交替融合 SFT 与强化学习的自进化后训练范式以持续增强推理力，并提出针对搜索场景偏差的去偏 GRPO 变体优化排序。真实电商搜索日志实验表明，该框架大幅超越强基线模型。

- **[Addressing Cross-Stage Decoupling of Semantic and Collaborative Signals in Generative Recommendation](https://doi.org/10.1145/3773078.3831736)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2609.13678`](https://arxiv.org/abs/2609.13678) · _Kuaishou_
  <br>现有生成式推荐的两阶段流程存在跨阶段信息解耦问题：分词阶段偏重文本语义而缺少协同交互对齐，生成阶段基于交互重嵌码本索引时又易丢失原始语义先验。为此，该文提出通用框架 SCRec 进行双向信息补充：首先设计协同增强分词机制，无需额外对齐任务即可将文本化协同信号显式注入语义分词；其次引入语义引导生成，在生成阶段动态融合语义先验与可学习码本嵌入；最后通过流形对齐消弭离散码本索引空间与稠密连续语义空间间的几何失配。大量实验验证 SCRec 以极低的额外训练与推理成本显著提升了生成式推荐的准确性、鲁棒性与泛化性。

- **[Beyond Fixed Depths and Widths: Optimizing Textual Decoding Tries in LLM-based Generative Recommendation](https://doi.org/10.1145/3773078.3831786)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2607.16633`](https://arxiv.org/abs/2607.16633) · _Michigan State University · Snap_
  <br>基于文本词项 ID 的 LLM 生成式推荐依赖解码前缀树上的受限束搜索，但现有研究普遍忽略了前缀树自身结构设计对搜索成功率的制约。为此，论文从解码前缀树优化视角提出联合设计词项 ID 与树结构的框架 BONSAI。通过理论与实证分析，作者总结出可变自适应 ID 长度与浅层受限分支因子两大理想特性，并抽取具推荐信息量的元数据词汇结合最小集合覆盖算法递归构建满足该特性的前缀树。实验表明 BONSAI 较现有最优基线取得最高 21.6% 的相对提升，且所提结构原则可泛化增强其他词项 ID 生成方法的性能。

- **[Beyond Index-Only RoPE: Integrating Time and Order for Generative Recommendation](https://doi.org/10.1145/3773078.3831831)** — `📎 Adjacent` · `RecSys-2026` · _University of Maryland, College Park_
  <br>生成式推荐中的位置蕴含序列顺序与实际挂钟时间双重语义，但标准 RoPE 仅捕获序号，而现有方法多依赖额外嵌入或相对注意力偏置来注入时间信号。为在旋转位置编码中同时保留二者优势，作者提出时间与顺序融合的旋转编码家族 TO-RoPE，并探索了早期融合、按维度拆分及按注意力头拆分三种轻量级变体。其核心洞见在于早期融合易导致时间与顺序信号在同一旋转平面内相互干扰，而拆分分配策略能提供更清晰的归纳偏置。在公开与专有工业数据集上的实验表明，TO-RoPE 持续优于绝对位置编码、相对偏置及单一信号源 RoPE 基线。

- **[CoFiRec: Coarse-to-Fine Tokenization for Generative Recommendation](https://doi.org/10.1145/3773078.3831740)** — `📎 Adjacent` · `RecSys-2026` · _UIUC · Meta · UC San Diego (UCSD)_
  <br>现有生成式推荐通常将异构物品属性压缩为单一潜表示后再量化为离散 token，掩盖了语义层级结构并难以刻画用户从宽泛到具体的偏好演化。为此，论文提出由粗到细的生成式推荐框架 CoFiRec，将物品信息显式划分为高层类目、细粒度文本与协同信号等多级语义。其核心 CoFiRec Tokenizer 在保留层级顺序下独立量化各级语义，并引导自回归解码由粗到细逐级生成物品 token 以匹配用户意图精化过程。在多个公开基准与骨干模型上的实验表明 CoFiRec 持续优于现有基线，理论分析亦证明层级结构化分词能降低生成物品与真实目标间的期望差异。

- **[CoSID: Concept-Conditioned Semantic-ID Decoding for Efficient Generative Recommendation](https://doi.org/10.1145/3773078.3841283)** — `📎 Adjacent` · `RecSys-2026` · _National Research University Higher School of Economics_
  <br>标准自回归 Semantic ID 接口（SID-AR）不仅将 T 个历史物品膨胀为 TK 个 token，更在束搜索解码每一步重复穿越完整骨干网络，导致推理吞吐受限。对此，论文提出概念条件化的高效解码框架 CoSID，将解码解耦为历史编码与轻量级生成两阶段。CoSID 仅单次运行骨干网络将交互历史编码为紧凑的下一物品概念表征，随后把整个基于前缀树约束的束搜索过程完全下放给带 KV 缓存的轻量级解码器执行，使解码耗时几乎与骨干深度无关。在全球时间划分下的四个数据集实验显示，CoSID 在匹配或超越基线精度与目录覆盖率的同时，于束宽 100 和 1000 时分别实现了高达 6.2 倍与 7.3 倍的吞吐提升。

- **[Coarse-to-Fine Long-term Interest Modeling for Generative Recommendation](https://doi.org/10.1145/3773078.3831769)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2602.05663`](https://arxiv.org/abs/2602.05663) · _Tsinghua University · BUPT · Kuaishou_
  <br>受限于注意力机制的二次复杂度，现有生成式推荐多局限于短序列，且将 SIM 迁入生成式场景时忽视了 SID 前缀定粗类目、后缀定具体物品的层级差异。为此，论文提出面向长期兴趣建模的粗到细生成框架 GLASS，针对 SID 前后缀差异化注入长周期用户信号。生成 SID 前缀时，SID-Tier 模块将长期交互映射为统一兴趣向量并融合候选语义码交叉特征；生成后缀时，语义硬搜索以已生成粗粒度 SID 为动态键检索相关历史，再经自适应门控融合校准细粒度轨迹。在 TAOBAO-MM 与 KuaiRec 上的实验及短视频平台两周线上 A/B 测试均证实 GLASS 显著提升了推荐质量。

- **[Codebook-Based Semantic IDs in Generative Recommendation: Enabling Interface, Emerging Bottleneck](https://doi.org/10.1145/3773078.3831806)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2611.40864`](https://arxiv.org/abs/2611.40864) · _National Research University Higher School of Economics_
  <br>基于码本的 Semantic ID（SID）虽使生成式推荐得以实现目录级低基数生成，却也使物品表征稳定性与对齐问题成为当前制约该范式发展的核心瓶颈。本文系统审视了“RQ-VAE 或 K-means 量化分词+生成器解码”这一经典两阶段范式，指出单一 SID 尚难同步满足行为相似性保持、长尾保护、目录漂移适应及与 LLM 对齐等多重需求。作者将现有文献矛盾归纳为目标失配、身份与共享张力、动态场景静态码、LLM 对齐税及服务反馈缺失五大裂痕，并论证了 SID 效用的状态依赖性。文章最后提出面向推荐原生的分词、自适应身份、显式对齐协议与服务协同设计等未来研究议程。

- **[DPGR: Dual-Domain Spatiotemporal Generative Retrieval for Intent-Aware Local Life Service Recommendation](https://doi.org/10.1145/3773078.3831742)** — `📎 Adjacent` · `RecSys-2026` · _Meituan_
  <br>本地生活服务推荐（LLSR）同一会话内的内容浏览与 POI 交互源自同一潜在意图，但现有生成式检索方法常独立建模两域信号。该文提出双域时空生成式检索框架 DPGR，通过时空状态条件 token 建模在编码器多层注入动态上下文以自适应重加权偏好。DPGR 对双域行为量化学习离散意图码并预测 top-K 意图，随后经并行 ANN 独立召回候选以在不增延迟下提升覆盖。大众点评线上 A/B 测试显著提升内容访问（+1.486%）与观看时长（+1.015%），并带动 POI 点击（+0.527%）与收藏（+5.209%）增长。

- **[Distribution-Level Contrastive Supervision for Generative Recommendation](https://doi.org/10.1145/3773078.3831770)** — `📎 Adjacent` · `RecSys-2026` · _USTC · CUHK · National University of Singapore (NUS)_
  <br>现有生成式推荐主要依赖离散编码预测作为训练信号，忽略了分词器（tokenizer）天然产出的软分配概率信息，限制了语义迁移与整体优化。作者提出分布级监督方案及即插即用对齐框架 SODA，将多层码本概率视为软语义目标，在不改变解码阶段的前提下，采用 BPR 风格的对比目标将推荐模型表征与目标侧分布表征对齐并拉开负样本距离。在多个真实基准上的实验表明，SODA 能够以细粒度语义监督持续增强多种生成式推荐架构的性能。

- **[Do SID Alignments Help Generative Recommendation? A Research and Practice Note on OpenOneRec Diagnostics](https://doi.org/10.1145/3773078.3841246)** — `📎 Adjacent` · `RecSys-2026` · _Tsinghua University_
  <br>该研究围绕生成式推荐中 Semantic ID（SID）对齐的有效性问题展开实证与诊断分析。文章以 OpenOneRec 为诊断对象，探讨并总结 SID 对齐机制在生成式推荐研究与工程实践中的实际作用。（官方索引暂缺原文摘要）

- **[Don't Waste the Last Token: A Quantizer-Agnostic Quality Boost from Semantic ID Collision Resolution](https://doi.org/10.1145/3773078.3841287)** — `📎 Adjacent` · `RecSys-2026` · _National Research University Higher School of Economics_
  <br>生成式推荐将物品映射为离散 Semantic ID 时，RQ-VAE 等算法易产生编码冲突，而传统在末位追加递增序号的消歧法浪费了码本容量。该文保持量化器、模型与 ID 长度不变，将末尾消歧 token 替换为兼具唯一标识与内容或协同信息的有效信号。跨多数据集实验表明，仅凭该量化器无关的冲突消歧策略，即可低成本获得最高达 +12.7% 的 NDCG@10 推荐增益。

- **[EGR: Embedding-Native Generative Retrieval with a Shared LLM](https://doi.org/10.1145/3773078.3831916)** — `📎 Adjacent` · `RecSys-2026` · _Snap_
  <br>大规模推荐与广告中的生成式检索常受限于 Semantic ID 量化与可变词表接地难题，或因物品编码器与查询生成器分离训练而削弱用户-物品对齐。该文提出 Embedding-Native 生成式检索框架 EGR，利用单一共享 LLM 在同一嵌入空间内从元数据学习物品表征、从交互历史学习用户查询表征。物品直接索引为稠密向量，并通过联合对比训练聚合相关物品、对齐查询与目标物品。EGR 在 Amazon Reviews 上超越现有基线，在 Snap DPA 上展现出良好扩展性与冷启动及多模态增益，线上部署实现 +2.91% 转化率提升。

- **[Empowering Cross-Domain Sequential Recommendation with Hybrid Tokenization and Serial-Parallel Decoding](https://doi.org/10.1145/3773078.3831777)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2607.28659`](https://arxiv.org/abs/2607.28659) · _City University of Hong Kong (CityU) · ByteDance_
  <br>现有跨领域序列推荐（CDSR）引入生成式推荐范式后，常面临分词阶段忽视跨域协同相关性以及生成阶段依赖束搜索导致推理延迟过高两大瓶颈。该文提出高效生成框架 GenCDSR，在分词阶段设计跨域混合分词机制，通过多塔架构结合层次共享-专有码本及细粒度码本同时捕捉跨域共性与域内差异。在解码阶段利用层次 Semantic ID（SID）结构开发跨域串并行解码策略，在保持生成一致性的同时实现部分并行加速。在三个公开数据集上的实验表明，GenCDSR 相比 SOTA 基线平均准确率提升 1.5%，同时推理延迟大幅降低 85.1%。

- **[Fusion AutoEncoder: Feature-Grounded Embeddings for Products with Mixed Structured Attributes](https://doi.org/10.1145/3773078.3841259)** — `📎 Adjacent` · `RecSys-2026`
  <br>工业商品库混杂类别、数值、多值属性与缺失字段，导致表征难复用且大文本编码器刷新成本高。论文提出掩码自编码架构 Fusion AutoEncoder，通过特征专属编码器、残差融合、缺失感知掩码与轻量重构头恢复完整特征，生成紧凑且属性扎根的表征。在酒店预订与 Amazon Appliances 评测中，该表征在低部署开销下显著优于结构化文本嵌入，提升了近邻保真度与双塔排序效果。

- **[Generative Spatiotemporal Intent Sequence Recommendation via Implicit Reasoning in Amap](https://doi.org/10.1145/3773078.3831861)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2605.28888`](https://arxiv.org/abs/2605.28888) · _Alibaba Group_
  <br>面向真实时空依赖场景的 Generative Spatiotemporal Intent Sequence Recommendation（GSISR）要求生成逻辑连贯且物理可执行的意图序列，但 LLM 直接上线存在推理延迟高与时空上下文失配问题。为此，该文在高德地图提出轻量生成框架 GPlan，通过 Progressive Implicit CoT Distillation 将显式思维链推理压缩至预留潜变量 token，在低延迟约束下让小模型继承复杂规划逻辑。同时设计 Spatiotemporal Counterfactual DPO，利用反事实上下文-规划对提升时空敏感度并减少不可行方案。离线实验与线上 A/B 测试表明 GPlan 显著改善了序列连贯性与上下文响应能力，代码与匿名数据集已开源。

- **[Hypothesis-Driven Shelf Generation for Personalised Recommendation](https://doi.org/10.1145/3773078.3831914)** — `📎 Adjacent` · `RecSys-2026` · _Spotify_
  <br>现代推荐系统常以货架（shelves）形式组织主题内容，但生产环境普遍依赖人工模板搭配专用检索逻辑，难以规模化覆盖用户的长尾个性化品味。该文为 Spotify Home 提出内容假设驱动的货架生成系统，以描述个性化货架内容的自然语言假设替代固定模板，并拆解为假设生成、曲库履约、货架对齐与离线服务四阶段流水线。该解耦架构支持独立优化规划与检索，支持基于受限生成式检索实体匹配、LLM-as-a-Judge 离线评估及将前沿 LLM 行为蒸馏至轻量模型。离线分析与随机曝光早期线上评估显示，该方法显著扩展了个性化货架供给，在部分场景下取得与强现有货架相当且随内容类型变化的互动表现。

- **[MDGR: Masked Diffusion Generative Recommendation](https://doi.org/10.1145/3773078.3831862)** — `📎 Adjacent` · `RecSys-2026` · _Alibaba Group · Wuhan University_
  <br>传统基于 Semantic ID 自回归解码的生成式推荐受限于局部单向依赖建模、固定解码顺序假设及低效的串行推理瓶颈。对此，论文提出掩码扩散生成式推荐框架 MDGR，从词表、离线训练与在线推理三方面重构流程。MDGR 采用并行 codebook 奠定扩散生成结构基础，在训练阶段沿时间与样本维度自适应构建掩码监督信号，并在推理阶段设计基于预热的两阶段并行解码策略以加速 SID 生成。在多个公开与工业级数据集上 MDGR 击败了 13 个主流基线，且在阿里巴巴在线广告平台部署后实现了 1.20% 的收入提升。

- **[Not All Branches Are Equal: Adaptive Semantic ID Construction for Generative Recommendation](https://doi.org/10.1145/3773078.3831756)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2611.11549`](https://arxiv.org/abs/2611.11549) · _Ben-Gurion University of the Negev_
  <br>现有生成式推荐多通过残差或层次向量量化构建 Semantic ID，默认各层 token 语义独立，与模型实际学习的条件前缀树状层次结构存在失配。为此，该文提出自顶向下的分裂聚类方法 Adaptive Silhouette Tree（AST），将 Semantic ID 构建为树结构路径。与固定分支数不同，AST 在每个节点通过最大化轮廓系数动态决定分支数，从而在稠密区域细分、在均质区域紧凑聚合，并引入带最小概率质量约束的变体以强化长尾物品监督。在五个不同规模与领域的 Amazon Review 数据集上，AST 显著优于强基线，验证了对齐内在层次结构可提升推荐效果。

- **[PCP-Decoding: Training-Free Personalized Category-Relative Popularity Calibration for Generative Retrieval](https://doi.org/10.1145/3773078.3841288)** — `📎 Adjacent` · `RecSys-2026` · _JD.com · Zhejiang University (ZJU)_
  <br>该研究聚焦生成式检索中的流行度偏差校准问题，探索名为 PCP-Decoding 的免训练个性化类目相对流行度校准方法。其核心研究方向是在无需额外训练的前提下，结合个性化与类目相对维度对生成式检索的流行度进行校准。（官方索引暂缺原文摘要）

- **[PLAIN: An Explainable Generative Search System Enhanced by Multi-granularity Semantic Alignment](https://doi.org/10.1145/3773078.3831884)** — `📎 Adjacent` · `RecSys-2026` · _Kuaishou_
  <br>现有工业生成式搜索（GS）生成的 Semantic ID 缺乏明确语义对应导致码本可解释性差，且非结构化码本构成全连接搜索空间使解码路径高度纠缠。为此作者提出 PLAIN，集成多阶段码本构建（MCC）与统一生成式检索（UGR）：MCC 利用 LLM 生成的分类体系与元数据，分别以硬分配与软分配构建可解释的层级主题路径；UGR 通过对称上下文编码器（SCE）结合知识蒸馏与半监督层级量化将查询和物品对齐至结构化标签空间。大规模实验与快手线上搜索系统 A/B 测试验证，PLAIN 显著提升了用户互动与内容消费指标。

- **[Purifying Interaction Sequences: Topology-Aware Spectral Denoising for Side-Information Integrated Sequential Recommendation](https://doi.org/10.1145/3773078.3831773)** — `📎 Adjacent` · `RecSys-2026` · _Hunan University_
  <br>该论文聚焦融合辅助信息的序列推荐任务，探讨如何净化用户交互序列中的噪声干扰。其核心研究方向为拓扑感知的谱域去噪方法，旨在提升序列交互与辅助信息融合建模的鲁棒性。（官方索引暂缺原文摘要）

- **[RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation](https://doi.org/10.1145/3773078.3831821)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2607.12945`](https://arxiv.org/abs/2607.12945) · _University of Glasgow · The Ohio State University · Carnegie Mellon University (CMU) (+1)_
  <br>现有基于推理时计算扩展的序列推荐方法将推理与预测耦合在单一 d 维状态中，限制了推理深度且常依赖复杂的多阶段强化学习流程。为此，论文提出无需强化学习的递归推理框架 RecRec，通过上下文压缩器与递归推理器两阶段有监督训练实现推理与预测的解耦。上下文压缩器借助兴趣多样性正则化将骨干隐藏状态蒸馏为一组表征不同行为维度的潜兴趣向量，递归推理器则在独立中间潜空间中利用深度监督对多向量兴趣进行多步迭代精炼，从而支持推理阶段无需重训即可自由调节推理深度。在四个真实数据集上，RecRec 不仅击败了主流推理增强方法，还在其中三个数据集上展现出超越训练深度的持续推理外推增益。

- **[RecTemp: Temporal Reasoning in Recommendation Systems](https://doi.org/10.1145/3773078.3831724)** — `📎 Adjacent` · `RecSys-2026` · _University of Haifa · LinkedIn · Ben-Gurion University of the Negev_
  <br>用户偏好、意图、行为与上下文随时间持续演化，精准捕捉长短期动态并开展时序推理是推荐系统跨电商、媒体、出行与金融等场景的基础挑战。RecTemp 2026 研讨会顺应 LLM 与基础模型融入序列历史与时变特征的趋势，搭建了专注推荐系统时序信息建模、分析与利用的学术工业交流平台。研讨会重点涵盖序列与会话推荐、时间感知学习、动态用户画像、时序上下文融合、跨领域时序模式及 LLM 推荐系统的时序推理等前沿议题。

- **[SAGE: Sequence-level Adaptive Gradient Evolution for Generative Recommendation](https://doi.org/10.1145/3773078.3831745)** — `📎 Adjacent` · `RecSys-2026` · _Xiaohongshu_
  <br>生成式推荐采用 GBPO 进行强化学习对齐时，其基于单样本的静态裁剪边界无法感知稀有正样本价值、低多样性负列表及多目标奖励分辨率，形成静态边界瓶颈。对此，作者提出保持 OneRec 架构与先 SFT 后 RLHF 范式的优化器 SAGE，将静态边界替换为列表感知的自适应裁剪代理目标。该机制以序列级几何平均比率控制列表更新，依据优势符号与列表多样性动态设定正负自适应边界，并通过先解耦再聚合的优势函数保留多目标区分度。仅替换优化器后，OneRec-SAGE 在保持 top-K 精度的同时，于 Amazon 数据集上将离线冷启动召回提升 89.9%–101%、多样性提升约 11%，并在 RecIF-Bench 上展现一致的超越精度收益。

- **[SequenceO1: End-to-End Ultra-Long (100K) Sequence Modeling in Recommendation with Low-Rank Caching](https://doi.org/10.1145/3773078.3831864)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2609.08443`](https://arxiv.org/abs/2609.08443) · _ByteDance_
  <br>短视频推荐需利用高达十万乃至百万级的超长用户历史，但现有端到端交叉注意力模型（STCA）计算开销随序列长度线性增长，在严苛延迟与吞吐预算下难以落地。对此，论文提出已在抖音全量部署、支持 100K 级端到端建模的框架 SequenceO1。模型层面，Sketch Attention（SA）利用可学习原型与原型级归一化将超长历史压缩为仅依赖用户的定长草图，再联合最近 10K 序列的 STCA 与草图 STCA 进行双尺度融合；系统层面，通过训练侧局部 KV 缓存复用用户草图、多请求用户级批处理及融合 FlashSA 算子大幅消除重复序列计算。软硬协同优化使 100K 级端到端建模在生产环境落地，并为迈向百万级序列提供了可扩展路径。

- **[Structuring and Tokenizing Distributed User Interest Context for Generative Recommendation](https://doi.org/10.1145/3773078.3831928)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2606.20554`](https://arxiv.org/abs/2606.20554) · _UIUC · Meta_
  <br>生成式推荐在联合建模用户行为图上下文与物品语义时面临瓶颈：图方法受限于扩展性或局部视野，而语义量化多依赖启发式规则且缺乏显式监督。该文提出可扩展框架 G2Rec，首先构建仅含 O(M log M) 条边的稀疏化物品共现图作为底层结构，再设计时间复杂度为 O(ρ M log M) 的软聚类算法提取分布式兴趣原型，最后将兴趣原型、物品兴趣画像与交互物品共同 tokenization 以训练生成式序列推荐模型。该设计无需真实兴趣标签即可全面刻画用户兴趣上下文，多业务场景线上部署及公开数据集实验均证明 G2Rec 优于现有方法。

- **[The Text on the Creative: An Under-Exploited Ranking Modality for Short-Form Video Ads](https://doi.org/10.1145/3773078.3831887)** — `📎 Adjacent` · `RecSys-2026` · _Meta_
  <br>短视频广告画面叠加的促销文案、价格与品牌文本长期被排序模型低估。论文在 Instagram 广告中规模化落地该模态：采用吞吐达 VLM 约 80 倍的专用 OCR 主干，结合 CTR 质检与无窗 SSIM 去重使抽帧预算减半，并将 TF-IDF 与 3 字节 RQ-VAE Semantic ID 接入现有稀疏表。多周 80% 流量 A/B 获 0.06–0.08% NE 增益，3 字节语义码以 500 倍小存储贡献主提升。

- **[Tokens are All You Need: Dual-purpose Semantic IDs for Achieving LLM-Level I/O Efficiency in Recommendation Systems](https://doi.org/10.1145/3773078.3831900)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2607.24865`](https://arxiv.org/abs/2607.24865) · _Google / DeepMind_
  <br>大规模推荐系统因海量稠密嵌入表而面临“内存墙”瓶颈，且现有生成式检索中离散 ID 与高维上下文仍依赖低效稠密存储。受视觉压缩启发，该文提出 Dual-purpose Semantic IDs，通过层次量化将连续嵌入压缩为兼顾两种角色的离散 token。其一作为协同身份借助可学习嵌入表建模用户-物品交互，其二通过轻量 Semantic Decoder 实现内容表征的按需重构，从而替代海量向量存储。离线评估与大型视频平台检索及排序生产环境的线上部署均验证，该方法能以 LLM 级 I/O 效率实现富内容推荐。

- **[Topology-Aware Tokenization for Generative Recommendation](https://doi.org/10.1145/3773078.3831780)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2607.18600`](https://arxiv.org/abs/2607.18600) · _UIUC_
  <br>生成式推荐在将预训练语义嵌入量化为离散物品 token 时，常严重破坏物品原有的邻域拓扑结构，从而误导模型对物品相似性的认知并限制推荐上限。为此，论文提出拓扑感知分词框架 TopoTok，在量化层级中全流程保留物品关系结构。不同于以往单一全局监督，TopoTok 设计了由粗到细的三级蒸馏方案：通过簇间蒸馏捕获全局聚类关系、簇内蒸馏细化语义簇局部结构，以及物品间蒸馏实现个体级细粒度对齐。在三个基准数据集上的实验证明 TopoTok 有效缓解了拓扑畸变并持续超越主流分词器，在 Recall@5 指标上最高取得了 9.42% 的显著提升。

- **[Towards Full Candidate Interaction: A Comprehensive Comparison Network for Better Route Recommendation](https://doi.org/10.1145/3773078.3831869)** — `📎 Adjacent` · `RecSys-2026` · _Alibaba Group_
  <br>路线推荐的本质在于对比非重叠路段的细粒度空间差异，而现有基于 item 的排序或成对方法先聚合单路线特征，导致关键差异信息不可逆丢失。该文提出 Comprehensive Comparison Network（CCN），直接基于路线对的非重叠路段构造显式对比特征并在成对空间推理。其中的 Comprehensive Comparison Block 引入全候选上下文感知成对推理，Pair Scoring Network 则将偏好分解为独立物理维度以提供字段级可解释性。CCN 已在高德地图（Amap）线上服役超两年，离线轨迹覆盖率达 85.70% 且线上较前代提升 1.2%，同时开源了涵盖 1.75 亿用户与 60 亿条路线的大规模数据集。

- **[Towards Generalizable and Efficient Large-Scale Generative Recommenders](https://doi.org/10.1145/3773078.3831905)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2605.23312`](https://arxiv.org/abs/2605.23312) · _Netflix_
  <br>将生成式推荐骨干网络从 2M 扩展至 1B 参数时，预训练收益并不会自动转化为线上效果，还受制于任务上限、重训开销、服务延迟与新物品时效性。作者先通过带偏移的 scaling-law 拟合诊断各下游任务的扩容收益差异，再提出针对性工程方案：采用 multi-token prediction 对齐服务延迟、以采样 softmax 与投影解码头加速万亿级 token 重训，并结合语义物品塔与协同嵌入掩码实现冷启动适配。在覆盖百万用户的生产影子评估中，1B 骨干模型在所有任务上的 MRR 均超越 2M 基线，其中低可预测性任务 A 相对提升达 22.5%。

- **[UniPinRec: Unifying Generative Retrieval and Ranking at Pinterest Scale](https://doi.org/10.1145/3773078.3831921)** — `📎 Adjacent` · `RecSys-2026` · _Pinterest_
  <br>现代推荐系统多将召回与精排拆分为独立模型，尽管二者均依赖大型 Transformer 编码相同用户行为，却导致参数、算力与服务成本重复开销。论文提出在 Pinterest 实现全栈统一的 UniPinRec，以单一输入格式、模型与训练阶段兼顾生成式召回（ANN 点积）与精排（交叉注意力）双任务头。其核心包含消除序列交错的 Masked Action Modeling（MAM）、联合动作与曝光列表的混合训练样本构建，以及复用召回阶段用户历史 KV 缓存的跨阶段共享机制。部署于 Pinterest 核心场景后，UniPinRec 在实现约 +1% 线上互动提升的同时，将端到端服务延迟降低 11.1% 并使 QPS 提升 63.6%。

- **[UniRec: A Unified Expressive-Aligned Generative Recommendation Framework for E-commerce](https://doi.org/10.1145/3773078.3831776)** — `📎 Adjacent` · `RecSys-2026`
  <br>传统生成式推荐在缺乏物品侧特征的紧凑 Semantic ID 上解码，因缺失显式特征交叉导致性能上限受限于判别式模型。为此，作者提出电商统一生成框架 UniRec，基于贝叶斯定理揭示特征覆盖差距后，设计 Chain-of-Attribute（CoA）机制在解码 SID 前预生成物品属性以恢复显式交叉并降低步熵。框架还引入容量受限 SID 抑制 token 坍塌、条件解码上下文（CDC）模块强化场景信号与层间条件依赖，并采用 RFT 与 DPO 联合对齐业务目标。在大规模电商平台线上 A/B 测试中，UniRec 实现 PVCTR +5.37%、订单量 +4.76% 及 GMV +5.60% 的显著提升。

- **[What Reasoning Should a Recommender Have? Designing Reasoning for Inference-Time Scaling in Recommendation](https://doi.org/10.1145/3773078.3831944)** — `📎 Adjacent` · `RecSys-2026` · _University of Glasgow_
  <br>LLM 可通过思维链在推理期以算力换精度，但推荐系统如何设计推理轨迹以兑现推理时扩展增益尚无定论。该博士论文围绕三项问题展开：为传统序列推荐设计独立于兴趣预测的推理轨迹（即已发表的 RecRec）、探索基于 Semantic ID 的生成式推荐原生推理路径，以及对比潜空间与文本轨迹在等算力下的经济性。前期 RecRec 已在四项数据集上超越现有推理增强基线。

- **[hoploy: a Plugin-Based Inference Layer for Path-Based Explainable Recommendation over Knowledge Graphs](https://doi.org/10.1145/3773078.3831856)** — `📎 Adjacent` · `RecSys-2026` · _University of Cagliari_
  <br>基于知识图谱（KG）路径推理的可解释推荐现有实现多局限于离线训练评测，缺乏面向交互式线上部署的模型加载、KG 访问与推理解释生成层。作者为 hopwise 生态开源了插件化推理与解释层 hoploy，通过可配置 API 暴露预训练路径推理模型，支持训练期未知用户仅凭请求时实时偏好进行无状态推理。其插件机制允许开发者自定义请求响应模式、配置文件及将 KG token 映射为人类可读解释的解码逻辑。论文在兴趣点（POI）与美食领域演示了 hoploy 的接入，并评估了实现工作量与服务资源开销。

- **[Catalog-Native LLM: Speaking Item-ID dialect with Less Entanglement for Recommendation](https://openreview.net/forum?id=ia9vDh0Ltn)** — `📎 Adjacent` · `ICLR-2026` · _University of Maryland, College Park · Roblox · University of Illinois at Chicago (+2)_
  <br>协同信号虽 token 高效但语义不透明，而 LLM 仅靠文本难以刻画隐式协同偏好，直接融合二者又易引发模态干扰。论文提出 IDIOMoE，将物品交互历史视为语言空间内的原生“Item-ID 方言”，并在预训练 LLM 每个模块的 FFN 中拆分为文本专家与物品专家，通过 token 类型门控减少文本与目录模态间的破坏性纠缠。在多个公开与专有数据集上的实验表明，IDIOMoE 在实现强劲推荐性能的同时有效保留了预训练模型的文本理解能力。

- **[Continual Low-Rank Adapters for LLM-based Generative Recommender Systems](https://openreview.net/forum?id=DBCNTM7mot)** — `📎 Adjacent` · `ICLR-2026` · _University of Illinois, Urbana-Champaign · UIUC · Korea University (+3)_
  <br>现有基于 LoRA 的持续学习方法侧重于保留旧任务记忆，却忽视了推荐场景中用户兴趣随时间迁移、过时偏好反而损害当前预测的特性。为此，论文提出面向 LLM 生成式推荐的持续适应方法 PESO，通过引入近端正则项将当前单一演化 LoRA 适配器锚定至最近的冻结状态，从而在适应新行为与保留历史信息间灵活权衡。理论分析证实该近端设计能在 LoRA 子空间提供数据感知的方向引导，实证评估表明 PESO 一致优于现有 LoRA 持续学习基线。

- **[Massive Memorization with Hundreds of Trillions of Parameters for Sequential Transducer Generative Recommenders](https://openreview.net/forum?id=LSHSaY4gYM)** — `📎 Adjacent` · `ICLR-2026` · _Facebook · Meta · JD.com Silicon Valley Research Center (+1)_
  <br>将用户交互序列扩展至万级乃至十万级虽能提升推荐效果，但在工业级系统中会引发严重的延迟、QPS 与 GPU 成本瓶颈。作者提出两阶段建模框架 VISTA，先将超长用户历史压缩总结为数百个虚拟 Token，再让候选物品仅对这些缓存于存储系统的总结 Token 执行目标注意力计算。该设计使模型能够扩展至百万级终身用户历史且保持下游训练与推理开销恒定，在离线与在线指标上均取得显著提升，并已部署于服务数十亿用户的工业平台。

- **[Full-Sequence Masked Diffusion for Generative Recommendation](https://openreview.net/forum?id=1PgMS3zgSx)** — `📎 Adjacent` · `NeurIPS-2026` · _USTC_
  <br>该研究聚焦于生成式推荐范式下的序列生成机制优化问题。论文围绕全序列掩码扩散模型（Full-Sequence Masked Diffusion）在生成式推荐中的建模与推理展开探索。（官方索引暂缺原文摘要）

- **[PreDiff: Sequential Recommendation by Denoising Preference Distributions](https://openreview.net/forum?id=pzpHoCx0Yr)** — `📎 Adjacent` · `NeurIPS-2026` · _USTC · Microsoft · Microsoft Research Asia Vancouver (+1)_
  <br>现有扩散序列推荐在物品嵌入空间加噪，但高相关候选物品的嵌入相近、得分差微弱，加噪后最相关候选极易率先变得不可区分。论文证明在分布空间独立加噪更利于保留排序结构与逆向去噪，据此提出 PreDiff，利用分布引导稀疏投影将偏好分布映射回嵌入空间以过滤低相关噪声，并结合软目标编码物品间相似度以实现簇内细粒度排序。在四个基准数据集上的实验显示，PreDiff 相较现有方法取得了 8% 至 17% 的相对性能提升。

- **[R-GRec: Relation-Guided Generative Recommendation via Collaborative Graph Supervision](https://openreview.net/forum?id=7mugzY6bNM)** — `📎 Adjacent` · `NeurIPS-2026` · _Shanghai Jiaotong University · Microsoft · Communication University of China (+2)_
  <br>现有基于 Semantic ID (SID) 的生成式推荐主要依赖历史到下一物品的序列监督，仅能通过稀疏序列间接捕捉物品间的协同拓扑结构。论文提出图结构监督框架 R-GRec，基于用户交互构建物品—物品协同图，并设计邻居预测、拓扑对比与链路预测三项互补辅助目标，在生成式训练阶段显式注入协同关系。在两个公开 Amazon 数据集上的实验表明，R-GRec 超越了传统、生成式及 LLM 推荐基线，且在不增加推理期图计算开销的前提下有效提升了 SID 生成质量。

- **[Rethinking Semantic ID Construction for Generative Recommendation: SimHash with Parallel Decoding and Semantic Alignment](https://openreview.net/forum?id=IBNgVQ7CIB)** — `📎 Adjacent` · `NeurIPS-2026` · [`arXiv:2610.07402`](https://arxiv.org/abs/2610.07402) · _University of Illinois Chicago · VISA · Amazon (+2)_
  <br>生成式推荐广泛采用复杂的学习型量化构建 Semantic ID，而无需训练的 SimHash 长期被认为因离散化损失而性能劣势明显。作者揭示该差距实则源于 SimHash 与自回归解码的结构失配，并提出两阶段框架 FLASH，通过并行解码与显式语义对齐充分激活免训练 SimHash 词表化方案的潜力。实验表明 FLASH 无需训练分词器即可在多个数据集达到 SOTA，在冷启动场景下泛化性更强，且语义对齐机制在多种范式间均具有普适有效性。

- **[Trie-Aware Transformers for Generative Recommendation](https://openreview.net/forum?id=oxoJ8MqY3p)** — `📎 Adjacent` · `NeurIPS-2026` · _Zhejiang University (ZJU) · Alibaba Group_
  <br>现有基于层次化物品分词的生成式推荐（GR）常将物品 token 展平为线性序列输入传统 Transformer，忽略了前缀树（trie）背后的拓扑结构。论文提出模型无关、无超参数的 TrieRec，通过两种位置编码向 Transformer 注入结构归纳偏置：trie-aware absolute positional encoding 聚合节点深度、祖先与后代等局部结构上下文，topology-aware relative positional encoding 则将成对结构关系注入自注意力以捕获拓扑语义相关性。在三个代表性 GR 骨干模型与四个真实数据集上的实验表明，TrieRec 平均取得了 8.83% 的性能提升。

- **[CUBER: KEEP DEPENDENCY IN PARALLEL SID FOR GENERATIVE RECOMMENDATION](https://openreview.net/forum?id=H3ReHEhtpw)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>基于乘积量化（PQ）的生成式推荐虽能通过独立子空间量化实现 Semantic ID (SID) 的并行构建与单次前向预测，却丧失了对物品空间层次依赖关系的显式刻画。论文提出 Cuber，在保留并行预测效率的同时将层次结构融入 SID 构建。该框架整合了支持残差与乘积量化递归组合的统一构建方案 RPQ-Tree、将量化结构关系迁移至码本嵌入的几何感知初始化策略，以及利用部分树预测挖掘递进式难负样本的渐进训练机制。广泛实验表明，Cuber 在 Recall 和 NDCG 上分别取得了 24.1% 和 23.1% 的性能提升。

- **[Order-Marginalized Generation of Semantic and Collaborative IDs for Generative Recommendation](https://openreview.net/forum?id=Lg1FLMXfR8)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>生成式推荐同时引入语义与协同两套离散标识符链时，跨链生成顺序仅构成偏序关系，而现有方法强行规定单一交错序列化顺序往往会损伤推荐性能。论文提出顺序边缘化框架 LatticeRec，将跨标识符序列化视为隐变量，并以两套标识符已揭示前缀所确定的规范状态表示部分生成结果，从而将所有合法交错组织为紧凑格结构。该设计无需显式枚举路径即可通过动态规划实现精确顺序边缘化，并结合覆盖率感知训练避免监督集中于少数路径。在三个基准上的实验验证了 LatticeRec 及其核心组件的有效性。

- **[T-RoPE: Time-Aware Rotary Position Embedding for Sequential Recommendation](https://openreview.net/forum?id=WxTDDTWgDh)** — 🔥 **3.00** (`2;3;3;4`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>直接沿用文本 Transformer 的 RoPE 仅编码交互索引而忽略时间间隔、多尺度周期与日历相位，且论文证明即便直接输入时间戳，标准 RoPE 仍因时间平移不变性无法区分季节上下文。论文提出时间感知旋转位置编码 T-RoPE，保留 RoPE 接口的同时以时间戳角度、可学习时间系数、多尺度频率库、偏移查询对齐及非平稳键旋转打破平移不变性，并给出线性复杂度的前向与反向算法。在五项公开基准及超 60 亿交互的工业电商数据上，T-RoPE 全面领先强基线（工业骨干提升 13%–82%），Shop 应用线上 A/B 实现转化率 +0.33% 与订单量 +0.63%。

- **[The Next Recommendation Is a Direction: Discovering High-Value Semantic Opportunities Beyond User History](https://openreview.net/forum?id=FfRlG0JV9Q)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>传统推荐直接决策下一个具体物品，但在兴趣探索与生成式推荐中更前置的问题在于如何依据短历史定位内容空间中未观测但潜藏高价值反馈的连续语义方向。论文提出群体锚定框架 NORTH，借助跨内容群体行为规律迁移已观测反馈信息以学习行为表征，并结合用户历史将群体机会转化为个性化方向评分，进而从高潜力群体锚点出发决策搜索位移并在固定规模真实物品核上落地评估。在 KuaiRec-Full 与 KuaiRec-FO 的四项评估设定中，NORTH 均超越纯群体选择及对比的 OPEN 生成器。

- **[From Next-Item to Multi-User Generation: Reformulating Cold-Start Recommendation via Parallel Generative Discrete Diffusion](https://openreview.net/forum?id=ESUfjmahnd)** — ⭐ **2.80** (`2;2;3;3;4`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>传统以用户为中心的“下一物品”推荐范式在冷启动场景中因交互稀疏导致表征不可靠与初始曝光匮乏，难以打破被动曝光死锁。论文将冷启动推荐重构为以物品为中心的多用户生成任务，提出并行生成式离散扩散模型 PD²，利用置换不变的掩码离散扩散直接构建从物品内容到潜在用户空间的映射，摆脱自回归约束与模态分布失配，并结合区间感知时空编码刻画群体兴趣演化以实现多群体前瞻预测与并行检索。在两项公开真实数据集与大规模线上 A/B 测试中，PD² 均显著超越现有方法，冷启动场景优势尤为突出。

- **[COIN: Collaborative Intent for Efficient Reasoning in Native Generative Recommendation](https://openreview.net/forum?id=GtnIwYNXOM)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>在原生生成式推荐中引入推理能以中间假设指导预测，但因缺乏自然语言接口，直接迁移 LLM 推理并不直观。COIN 提出先规划后执行框架，将协同意图建模为交互中学习的粗粒度协同区域并用单 Token 表达，训练时由轻量预测器配合模糊度感知迁移优化 Next-Token Prediction，无需强化学习或 LLM 监督。推理时仅多生成一个意图 Token 即可兼容多种骨干与 Semantic ID 分词器，在四个数据集上以极低开销稳定提升排序性能。

- **[Codes for Representation, Items for Prediction: Rethinking the Learning Interface of Semantic-ID Recommendation](https://openreview.net/forum?id=Jeo0c7YwbA)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>Semantic ID (SID) 生成式推荐常将离散码本同时作为表征与自回归预测目标，但同等骨干下直接预测物品往往更优，说明表征共享与预测分解可解耦。分析揭示 Teacher Forcing 下自回归 SID 仅直接监督目标路径分支 logits，非目标子树缺乏内部条件概率的直接监督。据此提出的 Next-item Representation Prediction (NRP) 将共享 SID 嵌入组合为完整物品表征并直接优化物品级得分，无需独立物品嵌入表。在三个公开数据集上，NRP 在常规与直推式冷启动推荐中均表现优异。

- **[GReCF: Generative Recommendation via Continuous-Space Collaborative Filtering](https://openreview.net/forum?id=8KmbGvhpIO)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>为突破固定物品库限制以生成契合用户演化偏好的新颖内容，GReCF 将生成式推荐建模为连续物品空间中的协同偏好场补全问题。该无参考图像生成模型以自适应多兴趣主题表征用户，通过残差偏好注意力将条件注入预训练扩散模型，并结合跨用户共享与掩码兴趣训练支持历史外推。作者还构建了含百万正交互的合成数据集 CIGR 与外推评测协议，在三个数据集上验证了 GReCF 在排序、个性化、画质及冷启动外推上的出色表现。

- **[Generalize or Remember? Rethinking Generative Recommendation from a Data-Centric Perspective](https://openreview.net/forum?id=v3XsDN0NWx)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)` · [`arXiv:2612.28748`](https://arxiv.org/abs/2612.28748)
  <br>Semantic ID 生成式推荐侧重跨物品泛化，但复现跨用户高频转移的记忆知识同样关键，且记忆与泛化样本的梯度常发生冲突。MemOPSD 按转移是否受跨用户复现支持划分记忆与泛化子集，训练专精记忆的教师模型并仅向记忆样本选择性蒸馏，同时保留全量原始目标。针对离线蒸馏前缀与推理状态不匹配，MemOPSD 沿着学生生成的 SID 轨迹执行 On-Policy 自蒸馏，在三个基准与四个骨干上稳定提升了整体与记忆推荐效果。

- **[Navigating User Behavior toward Personalized Multimodal Generation](https://openreview.net/forum?id=w2E7caNs70)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>个性化多模态生成需将隐含交互历史转化为可执行视觉创作指令，但理想指令不可观测且缺乏对齐用户意图的反馈信号。NaviGen 先通过演化引导归纳阶段以进化搜索挖掘历史到指令的推理轨迹并蒸馏偏好写作能力，再通过闭环对齐阶段优化耦合书写指令、模型偏好预测与目标语义的三角自洽奖励。跨领域实验表明，NaviGen 显著提升了生成指令的具体性、相关性与可生成性，并改善了个性化图像和视频生成效果。

- **[RIGC: A Recommendation-Informed Foundation Model for Personalized Multimodal Content Generation](https://openreview.net/forum?id=Hv5cgCpQ6r)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>传统个性化多模态内容生成采用推荐压缩后接冻结生成器的级联架构，存在用户表征有损与跨模态信用分配纠缠的瓶颈。RIGC 在单一 Mixture-of-Transformers 骨干中统一推荐检索、文本生成与图像合成，借助共享注意力上下文无损传递用户行为信息，并配合工业多模态数据集与多阶段课程注入推荐能力。针对跨模态奖励耦合，Nested-GRPO 分模态采样分层 Rollout 并按边际优势分配信用，在公开与工业基准上同时超越专用推荐及级联、统一生成基线。

- **[Residual Trajectory Distillation for Generative Retrieval](https://openreview.net/forum?id=9xeLf4RXlj)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>在基于残差量化 (RQ) 构造 Semantic ID 的生成式检索中，标准训练仅监督硬编码而丢弃残差轨迹，导致不同编码偏好坍缩且后续量化信息未被利用。ResTD 将冻结的 RQ 索引器作为过程教师，把残差诱导的码字偏好蒸馏至 SID 解码状态，在不改动索引与推理流程的前提下使早期解码态提前感知后续量化决策。在多语言电商检索与表征探针验证中，ResTD 持续优于强基线与纯码本软目标控制组，且易于扩展至生成式推荐任务。

- **[SPRINT: Single-Step Generative Recommendation via Average Probability Velocity](https://openreview.net/forum?id=mhdCRhvKOV)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)` · [`arXiv:2609.34306`](https://arxiv.org/abs/2609.34306)
  <br>现有 Semantic ID 生成式推荐需多步前向推理，难以满足低延迟场景。SPRINT 从平均概率速度视角出发，证明其由各 Token 平均生成概率唯一决定，从而采用双向 Transformer 单步前向并行预测所有位置概率。为弥补独立预测损失的序列连贯性，模型引入 Token 级与 SID 级双层流对比目标联合对齐物品整体。在 8 个数据集上，SPRINT 相比最快精度与效率基线分别提速 8.39–10.04 倍及 1.66–2.23 倍，且平均精度领先 7.77%。

- **[Scale-aware Identifiers for Generative Recommendation](https://openreview.net/forum?id=Zinxc0GU6h)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>传统残差量化 (RQ) 直接减除码字而忽略投影幅度，易产生非正交冗余残差。为此提出的尺度感知残差量化 (SRQ) 按投影尺度缩放码字以获得正交最小范数残差，并将幅度离散为分位数 Token 与码字联合组成 SIGER 标识符。SIGER 兼容两阶段、统一训练及 LLM 后训练，将 SID 碰撞率从 5.26% 最低降至 0.04%。实验表明 SIGER 在多种基线上显著提升效果，其中两阶段基线 Recall@5 与 NDCG@5 最高分别提升 9.6% 和 9.9%。

- **[When History Misleads: Asymmetric Margin Supervision for Instruction-Guided LLM Generative Recommendation](https://openreview.net/forum?id=D7ukamunwM)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)` · [`arXiv:2610.02600`](https://arxiv.org/abs/2610.02600)
  <br>指令引导的 LLM 生成式推荐需平衡当前请求与历史偏好，冲突时误导性历史会覆盖指令，但直接删减历史做监督易受目标得分虚高却不敌竞品的问题困扰。AIMS 借助冻结参考模型对正确排序样本搜寻能同时提升目标得分及近阈值竞品间隔的历史删除干预，并以该请求特定间隔为目标，通过保留完整历史的交叉熵与仅向竞品回传梯度的非对称间隔损失联合训练。该方法推理无需修改或搜索历史，在工业与两个公开基准的六个 LLM 骨干上均提升了 Recall 与 NDCG。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（75 篇：🤖 2 + 📎 73）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[Optimizing Multi-Turn Interactive Recommendation Agents via Generative Intrinsic Motivation](https://doi.org/10.1145/3774904.3792209)** — `🤖 Core-Agent` · `WWW-2026` · _Renmin University of China (RUC) · Huawei_
  <br>智能体强化学习在训练交互式推荐智能体（IRA）时，面临多轮信用分配难、大动作空间探索低效及多技能协同易坍塌的挑战。论文提出偏好优化范式 GIMO，将稀疏交互建模为自主性、胜任感与关联性三种内在动机的持续激发。GIMO 通过生成式估计相邻状态势能构建内在奖励以实现细粒度信用分配与提示引导探索，并在协同阶段引入显式 KL 正则防止全局策略坍塌。理论证明及三个数据集交互环境实验均验证了 GIMO 的一致性与优越性。

- **[Rank-GRPO: Training LLM-based Conversational Recommender Systems with Reinforcement Learning](https://openreview.net/forum?id=Xgw2D9cALS)** — `🤖 Core-Agent` · `ICLR-2026` · _University of Virginia · Netflix · Cornell University_
  <br>预训练 LLM 用于对话推荐时常出现目录外生成、格式违规及列表尾部排序退化问题。作者提出两阶段框架 ConvRec-R1：先通过 Remap-Reflect-Adjust 流程构建目录对齐的示范数据热启，再采用 Rank-GRPO 以列表排位为基本单元重构非因果奖励，并基于排位内 token 概率几何均值定义重要性比率以稳定策略更新。在 Reddit-v2 与 Redial 上的实验表明，该方法收敛更快且 Recall 与 NDCG 均优于 GRPO 基线。

- **[AIPO: Adaptive Anchored Intent-aware Policy Optimization for Generative Recommendation](https://doi.org/10.1145/3805712.3808424)** — `📎 Adjacent` · `SIGIR-2026` · _JD.com_
  <br>端到端生成式推荐（GenRec）在 RL 对齐阶段易受低信噪比点击噪声与稀疏奖励影响，引发 reward hacking 与分布漂移。为此，该工作提出 AIPO 框架，从数据提纯与先验锚定两方面协同提升优化稳定性：一方面通过意图感知非对称重采样筛选高置信转化意图，放大高价值路径的梯度贡献；另一方面利用基于分布漂移程度的障碍映射动态调节先验锚定强度，抑制策略退化。公开基准与京东工业数据集上的离线实验均验证了 AIPO 的优越性。

- **[Additive Control Variates Dominate Self-Normalisation in Off-Policy Evaluation](https://doi.org/10.1145/3805712.3809837)** — `📎 Adjacent` · `SIGIR-2026` · _Microsoft_
  <br>离线策略评估（OPE）常采用基于乘性控制变量的 SNIPS 降低方差，但加性控制变量（基线修正）在评估中的理论优越性此前尚缺证明。论文严格证明带最优加性基线的 β*-IPS 估计器在均方误差上渐近支配 SNIPS，并通过解析分解方差差距，揭示 SNIPS 渐近等价于某特定但次优的加性基线。该结论为排序与推荐系统的 OPE 从自归一化转向最优基线修正提供了理论依据。

- **[Advantage-Conditioned Flow Policy for Offline Reinforcement Learning in Recommendation](https://doi.org/10.1145/3805712.3809626)** — `📎 Adjacent` · `SIGIR-2026` · _Commonwealth Scientific and Industrial Research Organisation · Data61 · Macquarie University (+1)_
  <br>推荐系统中的离线强化学习面临用户偏好呈多模态分布的挑战，单峰策略易产生模式平均，而扩散策略往往需多步去噪。为此，作者提出基于流匹配的离线强化学习框架 PerfRec：先训练条件流模型克隆日志动作分布并据此采样训练双 Q 网络，再结合 Q 引导与蒸馏损失学习优势条件单步策略。通过二值优势条件（binary advantage conditioning）划分高/低优势动作区域，PerfRec 在推理时仅需单次前向传播即可从高优势模式采样。在 5 个基准数据集与 1 个在线仿真平台上的实验显示，PerfRec 相比强离线 RL 基线取得了稳定的性能提升。

- **[Beyond the Single Path: Divergent Reasoning for LLM-based Recommendation](https://doi.org/10.1145/3805712.3809732)** — `📎 Adjacent` · `SIGIR-2026` · _UESTC · Southwestern University of Finance and Economics_
  <br>现有 LLM 推荐常依赖单一推理路径生成 Top-K 结果，易导致推理路径坍塌并限制精度与多样性。受发散-聚合认知理论启发，论文提出 DivReason 框架，利用 Monte Carlo Dropout 与方向扰动免训练生成多元推理路径，再自适应聚合优质路径并结合交替强化学习平衡准确与多样。实验表明，DivReason 有效缓解路径坍塌并同步提升了推荐准确率与多样性。

- **[Breaking the Relevance–Diversity Seesaw: Hierarchical LLM Reasoning with RL for Industrial Novelty Recommendation](https://doi.org/10.1145/3805712.3808399)** — `📎 Adjacent` · `SIGIR-2026` · _Harbin Institute of Technology (HIT) · JD.com · Waseda University_
  <br>工业级新颖性推荐受困于相关性与多样性的跷跷板效应，而引入 LLM 面临新颖过渡监督信号稀缺及序列级 RL 奖励无法刻画物品级冗余与互补性的粒度失配问题。为此，作者提出分层推理生成框架 BALANCE，将任务拆解为生成新颖标签、细化兴趣主题与构建多维度覆盖列表三个阶段。框架利用结合真实日志的自我反思流水线合成高质量推理监督数据，并提出序列-物品策略优化（SIPO）通过粒度感知优势融合联合优化序列与物品级目标。离线实验与京东（JD.com）在线 A/B 测试表明，BALANCE 在不损失相关性的前提下显著提升了推荐的新颖性与多样性。

- **[FairSpec: Expert Specialization for Fair LLM-based Recommendation](https://doi.org/10.1145/3805712.3809652)** — `📎 Adjacent` · `SIGIR-2026` · _Nankai University · Tiangong University · Shanghai Jiao Tong University (SJTU)_
  <br>基于 LLM 的推荐模型易受预训练参数中性别、年龄等敏感属性偏见影响而产生不公平结果，且传统微调往往因参数纠缠导致公平性与推荐精度难以兼得。为此，作者提出轻量级微调框架 FairSpec，采用带公平性感知路由器的参数高效混合专家架构（PE-MoE），将专家分化为效用专家与经对抗训练以剥离敏感信息的公平性专家。同时，框架设计了公平性感知直接偏好优化（FA-DPO），通过复合奖励协同优化推荐效用与公平性指标。在 3 个公开基准与 4 种 LLM 底座上的实验及路由权重可视化证明，FairSpec 在性能与公平性权衡上取得了最优综合排名。

- **[GenFacet: End-to-End Generative Faceted Search via Multi-Task Preference Alignment in E-Commerce](https://doi.org/10.1145/3805712.3808451)** — `📎 Adjacent` · `SIGIR-2026` · _JD.com_
  <br>传统电商分面搜索依赖静态规则或统计排序，难以应对新词、语义鸿沟及分面与检索脱节问题。作者提出京东落地的端到端框架 GenFacet，在统一 LLM 中耦合上下文分面生成与意图查询改写形成检索闭环，并融合师生蒸馏与 GRPO 进行多任务偏好对齐。离线评测与线上 A/B 测试显示，GenFacet 使分面 CTR 相对提升 42.0%，用户转化率（UCVR）提升 2.0%。

- **[GenRec: A Preference-Oriented Generative Framework for Large-Scale Recommendation](https://doi.org/10.1145/3805712.3808437)** — `📎 Adjacent` · `SIGIR-2026` · _JD.com · Waseda University_
  <br>工业级生成式检索（GR）面临分页请求输出不一致、长序列多 token Semantic ID 编码昂贵及细粒度偏好难对齐三大难题。京东提出的 GenRec 采用单解码器架构，通过 Page-wise NTP 监督整页交互消除一对多歧义，并以非对称线性 Token Merger 将输入长度压缩约 2 倍。后训练提出结合 NLL 正则与相关性门控混合奖励的 GRPO-SR，以稳定对齐用户满意度并防止奖励黑客。在京东 App 为期一月的线上 A/B 测试中，GenRec 实现了 9.5% 的点击量与 8.7% 的交易量提升。

- **[LLM-EDT: Large Language Models Enhanced Cross-domain Sequential Recommendation with Dual-phase Training](https://doi.org/10.1145/3805712.3809748)** — `📎 Adjacent` · `SIGIR-2026` · _City University of Hong Kong (CityU) · Xi'an Jiaotong University (XJTU) · USTC (+1)_
  <br>跨域序贯推荐（CDSR）受困于域间交互不平衡与混合序列偏好转移困难，而现有基于 LLM 的方案仍存在引入无关交互噪声与用户画像粗略的局限。论文提出双阶段训练的 LLM 增强框架 LLM-EDT，利用可迁移物品增强器自适应生成高质量跨域行为以缓解数据不平衡并抑制噪声。同时设计双阶段训练策略在域共享背景下强化域特定分支以解决转移难题，并构建域感知画像模块汇总各域偏好生成精细用户画像。三个公开数据集上的实验充分验证了 LLM-EDT 相比现有基线的有效性。

- **[Large-Scale Online Learning for Generative List Recommendation in E-commerce: An Environment Policy Optimization Approach](https://doi.org/10.1145/3805712.3809577)** — `📎 Adjacent` · `SIGIR-2026` · _Alibaba Group · Renmin University of China (RUC)_
  <br>生成式列表推荐（GLR）在流式在线学习场景中因传统同策略强化学习稳定性差及代理损失存在梯度偏差而难以落地。为此，作者提出环境策略优化方法 EPO，利用“生成器—评估器”架构中神经网络评估器的可微性直接提供端到端梯度，从而优化真实的列表级总奖励。EPO 结合 NeuralSort 与 Gumbel 噪声将离散物品选择松弛为可微的索引与探索操作。离线与工业级在线 A/B 测试表明，EPO 在相同硬件下减少 76% 训练时间即可追平基线，并在线上实现用户点击量 +1.18% 的相对提升。

- **[Learning to Trust: Dynamic Utilization of Retrieval-Augmented Generation for E-commerce Search Relevance](https://doi.org/10.1145/3805712.3808439)** — `📎 Adjacent` · `SIGIR-2026` · _Shanghai Jiao Tong University (SJTU) · Alibaba Group_
  <br>电商搜索引入 RAG 判断相关性时，面临外部噪声大、难容多阶段延迟及需单次兼顾可信度判定的挑战。作者提出基于 GRPO 的 DyKnow-RAG 框架，通过双组 rollout 与后验组间优势缩放，结合结构化 CoT 与不确定性采样池，零额外推理开销动态利用外部知识。方案已在淘宝部署且 p99 延迟低于 400ms，离线 Macro-F1 及线上 GSB、Item Goodrate 均显著提升。

- **[LiBRA: Enhancing Live-streaming Recommendation with Bigraph-based Capacity-aware Ranking Approach](https://doi.org/10.1145/3805712.3808456)** — `📎 Adjacent` · `SIGIR-2026` · _ByteDance_
  <br>针对直播推荐过度向热门主播倾斜、导致热门主播容量过载降质与长尾主播流量饥饿的双重困境，本文提出基于二部图容量感知排序的方法 LiBRA。该框架将人播匹配建模为容量受限最优子图问题，先用强化学习估计主播服务容量，再提出可证明全局最优的图算法 FIMWS 求解匹配，并将匹配结果蒸馏至深度模型用于线上逐点排序。目前 LiBRA 已部署于 TikTok Live，线上实验实现观众观看时长提升 0.9%、非热门主播开播时长提升 2%。

- **[Multimodal Large Language Models with Adaptive Preference Optimization for Sequential Recommendation](https://doi.org/10.1145/3805712.3809590)** — `📎 Adjacent` · `SIGIR-2026` · _Hefei University of Technology · National University of Singapore (NUS) · Anhui University_
  <br>基于文本 LLM 的序贯推荐忽略了商品图等视觉信号，而 MLLM 常用的 SFT+DPO 范式仍面临随机负采样导致的样本难易失衡，以及固定参考模型引发的跨模态语义偏差问题。论文提出自适应偏好优化框架 HaNoRec，依据样本估计难度与策略模型实时响应动态调整权重，使训练聚焦于困难样本。同时在输出 logits 上引入高斯扰动分布优化，缓解参考模型遗留的模态偏差并增强图文语义一致性。三个基准数据集的实验证明，HaNoRec 显著超越现有序贯推荐与 MLLM 基线。

- **[RAD-DPO: Robust Adaptive Denoising Direct Preference Optimization for Generative Retrieval in E-commerce](https://doi.org/10.1145/3805712.3808512)** — `📎 Adjacent` · `SIGIR-2026` · _JD.com · Peking University (PKU) · Chinese Academy of Sciences (CAS)_
  <br>将 DPO 直接应用于电商生成式检索的层次化 Semantic ID（SID）面临三重阻碍：惩罚共享前缀引发梯度冲突、隐式反馈伪负样本噪声干扰，以及多标签查询中有效候选间的概率“挤压效应”。对此，论文提出鲁棒自适应去噪偏好优化框架 RAD-DPO，通过 token 级梯度分离保护前缀结构，并借助基于相似度的动态奖励加权抑制标签噪声。同时将多标签全局对比目标与全局 SFT 损失结合，显式扩展正样本覆盖空间。离线评测及京东核心搜索引擎大规模线上 A/B 测试证明，RAD-DPO 显著提升了检索精度与训练效率。

- **[Reinforcing User Interest Evolution in Multi-Scenario Learning for recommender systems](https://doi.org/10.1145/3805712.3809964)** — `📎 Adjacent` · `SIGIR-2026` · _ByteDance_
  <br>在首页、搜索与相关推荐等多场景中，用户的决策过程与偏好表达存在显著异质性，导致统一多场景建模难以精准捕捉动态兴趣。为此，作者提出强化学习增强框架 RUIE，将用户偏好的动态演化建模为序贯决策过程。RUIE 利用跨场景行为序列识别用户兴趣迁移点，并动态调整训练样本的利用权重，在多场景推荐基准实验中显著超越了现有最优方法。

- **[STAR: Staged Training with Aligned Reinforcement Learning and Multi-Faceted Distillation for Interpretable E-commerce Relevance](https://doi.org/10.1145/3805712.3808444)** — `📎 Adjacent` · `SIGIR-2026` · _Alibaba Group · Ant Group_
  <br>针对电商相关性建模中传统模型难解复杂查询、LLM 自回归 CoT 延迟高且常规蒸馏牺牲可解释性的问题，本文提出分阶段框架 STAR。STAR 先利用二值标签与 GRPO 多粒度奖励对齐教师推理，再经 token 级监督校准实现单次前向排序，最后通过多维度蒸馏把推理逻辑与排序行为迁至小模型。离线 0.6B 学生模型比肩 8B 基线，1688.com 主搜全量部署取得 GoodRate +0.93% 与 GMV +1.04% 收益。

- **[Towards End-to-End Alignment of User Satisfaction via Questionnaire in Video Recommendation](https://doi.org/10.1145/3805712.3809715)** — `📎 Adjacent` · `SIGIR-2026` · [`arXiv:2601.20215`](https://arxiv.org/abs/2601.20215) · _Kuaishou_
  <br>短视频推荐常依赖含噪隐式信号，而直接反映满意度的问卷反馈极其稀疏，极易被海量行为淹没。论文提出端到端框架 EASQ，通过多任务结构与轻量 LoRA 为稀疏问卷构建参数隔离通路以稳固主干，并借助面向在线学习的 DPO 目标实时对齐真实满意度。离线评测、线上 A/B 测试及生产部署均验证，EASQ 持续提升了多场景满意度并取得稳定业务收益。

- **[AIGP: An LLM-Based Framework for Long-Term Value Alignment in E-Commerce Pricing](https://doi.org/10.1145/3770855.3818316)** — `📎 Adjacent` · `KDD-2026` · _Alibaba Group_
  <br>电商传统动态定价存在可解释性弱、难利用非结构化信息及偏离长期商业目标等痛点。作者提出基于 LLM 的框架 AIGP，融合领域知识与多源上下文输出可解释定价决策，经 SFT 知识蒸馏保障高效部署，并利用离线强化学习训练的 LTVE 奖励模型配合 DPO 实现长期商业目标对齐。在淘工厂 14 天线上 A/B 测试中，AIGP 较生产基线显著提升 GMV 13.21%、ROI 7.59% 与里程碑达成率 8.20%。

- **[AIGQ: An End-to-End Hybrid Generative Architecture for E-commerce Query Recommendation](https://doi.org/10.1145/3770855.3818317)** — `📎 Adjacent` · `KDD-2026` · _Alibaba Group · UESTC_
  <br>淘宝搜索前查询推荐（HintQ）传统依赖 ID 匹配与启发式规则，存在语义浅层与冷启动差等短板。AIGQ 作为端到端生成式架构，提出兴趣感知列表微调 IL-SFT 与联合列表全局属性及线上 CTR 奖励的 IL-GRPO 算法，并设计融合近线直出 AIGQ-Direct 与推理增强 AIGQ-Think 的混合架构。离线与淘宝线上 A/B 实验均证实其显著提升了核心业务与参与度指标。

- **[DEGR: Dual Exploration-Driven Generative Re-Ranking for Adaptive Cross-Request Context Bridging](https://doi.org/10.1145/3770855.3818362)** — `📎 Adjacent` · `KDD-2026` · _JD.com_
  <br>受限于上游固定供给，现有重排方法在低质供给下难以为继，缺乏主动权衡即时与探索价值的跨请求上下文衔接机制。作者提出双重探索驱动的生成式重排框架 DEGR，依托探索性奖励模型引导的混合监督—强化范式，融合监督学习、探索多样性约束与自适应奖励加权 ORPO 来平衡即时与探索价值。在京东电商的离线与在线实验中，DEGR 优于 SOTA 基线，最高实现 1.22% UCTR 与 0.20% PV 提升。

- **[DeGRe: Dense-supervised Generative Reranking for Recommendation](https://doi.org/10.1145/3770855.3818363)** — `📎 Adjacent` · `KDD-2026` · _Zhejiang University (ZJU) · Alibaba Group_
  <br>生成式重排受困于启发式标签偏差及列表级稀疏奖励引发的信用分配难题。DeGRe 采用离线-在线解耦架构，离线通过基于累积回归的前瞻评估器与束搜索挖掘未曝光空间高价值序列，并将分步价值转化为密集信号蒸馏给轻量在线生成器。在线仅需单次贪心解码即可逼近全局最优。公开及工业数据集实验证实其优势，且已成功部署于淘宝闪购显著提升线上推荐表现。

- **[GPR: Towards a Generative Pre-trained One-Model Paradigm for Large-Scale Advertising Recommendation](https://doi.org/10.1145/3770855.3818425)** — `📎 Adjacent` · `KDD-2026` · _Tencent · Tsinghua University_
  <br>针对传统多阶段广告推荐目标错位与误差传播、以及现有生成式模型难落地的痛点，本文提出首个单模型端到端生成式广告框架 GPR。该框架通过统一多级 Semantic ID 对齐广告与自然内容语义，设计异质分层解码器 HHD 解耦用户意图建模与广告生成，并融合 MTP、价值感知微调及 HEPO 算法实现多阶段联合训练。目前 GPR 已全量部署于微信视频号广告系统，显著提升了 GMV 与 CTCVR 等核心商业指标。

- **[GUIDER: Generative User Interest Discovery via Explicit Reasoning with Large Language Models](https://doi.org/10.1145/3770855.3818428)** — `📎 Adjacent` · `KDD-2026` · _Beihang University · Tsinghua University · Kuaishou (+1)_
  <br>现有生成式推荐多依赖黑盒式的 Semantic ID，限制了 LLM 挖掘显式用户行为逻辑的能力。作者提出 GUIDER 框架，在闭集语义兴趣空间解耦意图规划与物品匹配，结合持续预训练与事后引导思维链激活推理，并提出 TAPO 通过 token 级优势重分配与思考惩罚抑制幻觉及冗余推理。快手平台离线评测与大规模在线 A/B 测试证实，GUIDER 提升推荐精度、人均应用时长并有效促进破茧兴趣探索。

- **[Hierarchical Residual Policy Optimization for Generative Recommendations](https://doi.org/10.1145/3770855.3818206)** — `📎 Adjacent` · `KDD-2026` · [`arXiv:2608.00750`](https://arxiv.org/abs/2608.00750) · _City University of Hong Kong (CityU) · Kuaishou_
  <br>生成式推荐后训练因仅获最终物品反馈，广播奖励至全量 SID token 易致信用分配稀疏且方差高。HRPO 借特征聚类与组奖励平滑估计 SID 前缀效用，并将其分解累积为逐层残差信用信号；随后由 RRPO 结合裁剪更新、组归一化优势与 KL 正则实现稳健微调。公开数据集与商业系统线上 A/B 测试均证实其持续提升会话效用与核心业务指标。

- **[OneLive: Dynamically Unified Generative Framework for Live-Streaming Recommendation](https://doi.org/10.1145/3770855.3818455)** — `📎 Adjacent` · `KDD-2026` · [`arXiv:2602.08612`](https://arxiv.org/abs/2602.08612) · _Kuaishou_
  <br>针对直播场景内容动态演化、生命周期短、强实时及多目标异质导致静态分词与常规生成式推荐失效的问题，论文提出动态统一生成式框架 OneLive。该框架集成融合实时内容与行为信号的动态分词器、显式刻画时序演变的时间感知门控注意力、结合 Sequential MTP 与 QK Norm 的高效解码器架构，以及统一多目标偏好对齐框架。离线实验与快手直播线上 A/B 测试均在多项核心指标上取得显著收益。

- **[Reinforcement Speculative Decoding for Fast Ranking](https://doi.org/10.1145/3770854.3780197)** — `📎 Adjacent` · `KDD-2026` · _Nanyang Technological University (NTU) · Singapore University of Technology and Design_
  <br>LLM 排序面临自回归延迟高、首 token 近似尾部退化及传统投机解码轮次难控且丢弃未采纳列表知识的难题。该文提出强化投机解码范式，构建自顶向下解码流程使 Agent 在预算约束下迭代修正排序序列，并设计排序定制 RL 策略以复用跨轮验证的全列表知识逼近目标 LLM。理论论证了其鲁棒性，IR 与推荐任务实验均验证了加速与精度优势。

- **[Sell It Before You Make It: Revolutionizing E-Commerce with Personalized AI-Generated Items](https://doi.org/10.1145/3770854.3783918)** — `📎 Adjacent` · `KDD-2026` · _Shanghai Jiao Tong University (SJTU) · Alibaba Group_
  <br>针对传统电商设计与库存成本高的问题，阿里巴巴部署 AIGI“先卖后产”系统以应对多生成图的群组级个性化偏好对齐挑战。研究提出 PerFusion 框架，先借特征交叉插件构建奖励模型估计偏好，再以个性化自适应网络和群组偏好优化目标建模多图比较行为。离线与线上实验表明，AIGI 商品较人工设计款取得 CTR 与转化率超 13% 相对提升，且退货率下降 7.9%。

- **[SetLLM: Set Large Language Model for Cold-Start Item Recommendation](https://doi.org/10.1145/3770855.3817707)** — `📎 Adjacent` · `KDD-2026` · _Central South University · City University of Macau · Zhejiang University (ZJU) (+3)_
  <br>现有基于 LLM 的冷启动交互生成方法（如 PairLLM）需对候选用户逐一过滤，导致复杂度随候选集规模线性增长且效果受限。作者提出 SetLLM 范式，利用冷启动物品内容与用户行为直接生成潜在交互子集并配套集合生成微调机制，同时设计 DCPO 模块评估并精炼生成子集的质量。在两个真实数据集上的实验表明，SetLLM 取得 SOTA 性能且计算效率较 PairLLM 提升逾 30 倍。

- **[TaoSR1: The Thinking Model for E-commerce Relevance Search](https://doi.org/10.1145/3770855.3818489)** — `📎 Adjacent` · `KDD-2026` · _Alibaba Group · Fudan University · Tsinghua University_
  <br>针对电商搜索相关性预测中 BERT 难处理复杂查询、而 LLM 直接部署又受限于 CoT 误差累积与判别幻觉的问题，本文提出三阶段思考模型框架 TaoSR1。该框架先经 CoT SFT 赋予推理能力，再结合 pass@N 采样与 DPO 提质，最后通过难度动态采样与 GRPO 缓解判别幻觉，并辅以去 CoT 后处理及累积概率分层落地线上服务。离线高难测试集与淘宝线上人工对比评测均证明其显著超越现有基线。

- **[Think2Go: Generative Next POI Recommendation with LLM Reasoning](https://doi.org/10.1145/3770854.3780334)** — `📎 Adjacent` · `KDD-2026` · [`arXiv:2607.28997`](https://arxiv.org/abs/2607.28997) · _Dalian University of Technology · Wuhan University · Agency for Science, Technology and Research (+2)_
  <br>下一 POI 推荐面临移动模式稀疏复杂及独立训练使 LLM 难以理解 Semantic ID（SID）的瓶颈。Think2Go 将 SFT 与 RL 推理统一于单架构，兼顾行为记忆与测试时计算扩展探索；同时融合核密度估计认知不确定性与奖励缩放校准优势加权，形成防熵坍缩的隐式课程学习。三项真实数据集实验证明其强泛化力及对 SID 理解的显著提升。

- **[Aligning Query Rewriting with Human Cognition and Preference in E-Commerce Search](https://doi.org/10.1145/3774904.3792806)** — `📎 Adjacent` · `WWW-2026` · _Alibaba Group_
  <br>电商搜索中现有 LLM query rewriting (QR) 方法对所有查询一视同仁，忽视改写难度与语言问题差异，导致改写结果偏离人类预期。论文提出框架 AWHCP，建立 Problem–Intention–Fix–Rewrite (PIFR) 范式及多粒度对齐流程。其先用 PIFR 数据微调，再借束搜索与系统反馈做粗粒度对齐以感知难度，最后通过 GRPO 训练多维判别模型对齐人类细粒度偏好。该系统自 2025 年 8 月部署于 1688 主搜，线上 A/B 测试带动 UV-L2O 提升 3.9%。

- **[FeedGuard: Online Critic-Guided Reinforcement Learning with Privacy-Preserving Feedback for Recommendation](https://doi.org/10.1145/3774904.3792155)** — `📎 Adjacent` · `WWW-2026` · _Zhejiang University (ZJU)_
  <br>强化学习推荐系统（RLRS）依赖实时交互反馈进行在线策略优化，但采集点击与评分等轨迹带来严重隐私泄露风险，并制约价值估计与在线适应。论文提出隐私保护的批判器引导强化学习框架 FeedGuard。其通过批判器引导增强轨迹建模并实现联合在线微调下的探索与利用权衡，同时结合 Split Federated Learning 与差分隐私保障反馈全生命周期的端到端隐私。在四个公开数据集与 VirtualTB 平台上的实验验证其可在严格隐私保证下维持优异性能。

- **[From Prediction to Understanding: Leveraging Reasoning in Large Language Model-based Recommendations](https://doi.org/10.1145/3774904.3792283)** — `📎 Adjacent` · `WWW-2026` · _Renmin University of China (RUC) · Meituan_
  <br>现有基于 LLM 的序列推荐仅输出物品 ID，迫使模型隐式推断偏好，既限制推理能力又缺乏可解释性。论文提出 RE2 框架，经由 Reasoning Collection、监督微调阶段 Pattern Imitation 及强化学习阶段 Pattern Internalization 三步，引导模型先显式输出推理再推荐。该方法支持自蒸馏与教师蒸馏且无需外部评论元数据。实验表明 RE2 显著提升了推荐精度与推理解释质量，并能缓解流行度偏差。

- **[GAM: A Generative Auto-Marketing Framework in Online E-commerce Platforms](https://doi.org/10.1145/3774904.3792805)** — `📎 Adjacent` · `WWW-2026` · _Renmin University of China (RUC) · Alibaba Group_
  <br>电商自动营销（auto-marketing）要求智能体在佣金收入自给自足约束下联合决策广告出价与优惠券折扣，传统规则或 RL 方法难以应对动态环境与复杂序列依赖。论文提出生成式自动营销框架 GAM，实现出价与折扣的联合序列决策。模型设计了灵活的约束感知奖励对齐模块，并采用 GRPO 对预训练模型进行后训练对齐以平衡目标最大化与约束满足。基于大规模真实数据构建的离线仿真环境实验证实了 GAM 的有效性。

- **[Off-Policy Learning with Limited Supply](https://doi.org/10.1145/3774904.3792181)** — `📎 Adjacent` · `WWW-2026` · _Keio University · Institute of Science Tokyo · Meiji University (+2)_
  <br>传统上下文老虎机中的 off-policy learning (OPL) 假设物品无限供给，而在优惠券发放或电商库存受限场景中，贪心选择最高回报物品会过早耗尽供给并损害整体收益。论文从理论上证明了传统贪心 OPL 在受限供给下的次优性，并提出 OPLS 方法。OPLS 转而优先为相对其他用户期望回报更高的群体分配受限物品，从而提升全局配置效率。合成与真实数据集实验均验证 OPLS 在有限供给设定下优于现有 OPL 方法。

- **[Reinforcement Learning-Constrained Segmented User Modeling with Large Language Models for Recommendation](https://doi.org/10.1145/3774904.3792130)** — `📎 Adjacent` · `WWW-2026` · _Chinese Academy of Sciences (CAS) · Institute of Software_
  <br>将 LLM 直接用于推荐系统面临上下文窗口受限难以处理长行为序列，以及固有幻觉易推断虚假偏好的双重挑战。论文提出强化学习约束的分段用户建模框架 Rec2，将长序列切分为多段以级联方式推理用户偏好。为抑制幻觉，Rec2 引入强化学习将后续行为段作为监督信号来约束和奖励当前段的偏好推断，再经动态偏好学习模块聚合为可集成至任意推荐模型的统一长期偏好表征。广泛实验证实 Rec2 能捕捉真实动态偏好并显著提升推荐效果。

- **[Revisiting IPS-based Algorithms for Off-Policy Evaluation of Contextual Bandits](https://doi.org/10.1145/3774904.3792928)** — `📎 Adjacent` · `WWW-2026` · _National Research University Higher School of Economics_
  <br>现有针对上下文老虎机的离线策略评估（OPE）新方法大多在合成环境中验证，难以反映真实数据集的数据结构与日志特性。论文重新审视 inverse propensity score (IPS) 及其变体算法，研究评估流程对实验结论的敏感性。分析表明即使在合成环境中，不同估计器的排名仍对随机种子、日志生成器和样本量高度敏感，同时作者基于 Open Bandit Dataset 剖析了现实日志中违背独立同分布（i.i.d.）假设的数据特征。

- **[TaoSR-AGRL: Adaptive Guided Reinforcement Learning Framework for E-commerce Search Relevance](https://doi.org/10.1145/3774904.3792799)** — `📎 Adjacent` · `WWW-2026` · _Tsinghua University · Alibaba Group · Fudan University_
  <br>电商搜索面对复杂业务规则与长尾查询时，基于 SFT 或 DPO 的相关性模型推理鲁棒性不足，而标准 GRPO 强化学习又因终端奖励稀疏导致收敛缓慢、多步推理引导匮乏。TaoSR-AGRL 框架提出规则感知奖励塑形，将相关性判定分解为契合业务规则的稠密结构化奖励；并结合自适应引导回放，在训练中识别低准确率轨迹并注入真实标注引导以纠正违规推理路径。大规模真实数据与淘宝搜索人工对比评测表明，该方法在相关性准确率、规则遵循度与稳定性上均优于 DPO 和 GRPO，并已部署淘宝主搜服务数亿用户。

- **[Thinking Broad, Acting Fast: Latent Reasoning Distillation from Multi-Perspective Chain-of-Thought for E-Commerce Relevance](https://doi.org/10.1145/3774904.3792812)** — `📎 Adjacent` · `WWW-2026` · _Alibaba Group · Zhejiang University (ZJU)_
  <br>用于电商搜索相关性的 CoT 增强 LLM 存在两重局限：单一视角 CoT 难以覆盖意图、属性及业务规则等多元维度，且受限于线上延迟的传统蒸馏会在推理期丢弃 CoT 推理结构。该研究让教师模型基于多视角思维链（MPCoT）结合 SFT 与 DPO 产出稳健推理器，并提出潜在推理知识蒸馏（LRKD），为学生模型配备轻量级推理期潜在推理提取器，在低延迟下内化复杂推理能力。在日均服务数千万用户的电商搜索广告平台上，该方法取得显著离线提升，并在在线 A/B 测试中带来 1.42% RPM 与 0.4% 相关性满意度的增长。

- **[Adaptive Retraining of Recommender Systems via Reinforcement Learning](https://doi.org/10.1145/3773078.3831804)** — `📎 Adjacent` · `RecSys-2026` · _University of Bergamo · Northwestern University · University of Naples Federico II_
  <br>动态环境下偏好漂移与新物品涌现导致推荐模型逐渐老化，现有研究多将“何时重训”与“如何更新”割裂求解。论文将重训形式化为预算受限的序贯决策问题，提出强化学习智能体 RT_agent，在全局次数约束下联合决策重训时机并择优调用全量重训、微调或样本更新策略。在 MovieLens 1M 与 Yelp 跨 SVD、CAFE、NeuMF 的实验表明，RT_agent 优于静态调度并逼近全量重训效果。

- **[Breaking the Loop: An Empirical Comparison of Strategies for Novelty and Freshness in YouTube Music](https://doi.org/10.1145/3773078.3831876)** — `📎 Adjacent` · `RecSys-2026` · _Google / DeepMind_
  <br>持续训练的音乐推荐排序模型易陷入历史消费主导的反馈闭环，压制新歌时效性与未听曲库新颖性。作者在 YouTube Music 首页固定上游召回，针对服务层、训练重加权、架构去偏及不确定性探索四个层面的六种干预方案及组合开展了线上 A/B 对比实验。结果揭示：持续学习闭环会抵消服务层干预效果；架构去偏可增进多样性却难促进新发现且集成成本隐蔽；而采用 SNGP 头的不确定性探索能最大化提升新歌曝光，但伴随互动与多样性权衡。

- **[From Click Modeling to Offline and Off-Policy Evaluation in Carousel Recommendation](https://doi.org/10.1145/3773078.3831937)** — `📎 Adjacent` · `RecSys-2026` · _University of Amsterdam (UvA)_
  <br>轮播（Carousel）界面通过二维堆叠的多行列表呈现内容，使用户点击受行排布、视口约束与上下文耦合影响，导致反馈归因与评估困难。该博士研究旨在打通轮播点击建模与评估链条，已提出优先刻画可观测变量数学关系的点击建模框架，并正基于离散选择模型开发专用离线指标及后续离策略评估（OPE）方法。该体系期望为轮播推荐策略提供更可靠的迭代依据。

- **[From Exploitation to Balance: Efficient Retargeting Recommendation via DPO-Guided Slot Allocation](https://doi.org/10.1145/3773078.3831888)** — `📎 Adjacent` · `RecSys-2026` · _Alibaba Group_
  <br>电商重定向推荐虽转化率高，但易因多路重复召回与排序过拟合历史信号而陷入同质化与用户疲劳陷阱。作者提出工业框架 RetargetRec：通过重定向感知召回控制规模，在排序阶段采用基于物品级奖励的 DPOIR 范式依托复合奖励偏好对优化长远目标以替代高开销强化学习，并经偏好槽位分配联合决策数量与位置。Lazada 线上 A/B 测试表明，该框架有效抑制过度曝光，同时提升交易量 2.3% 与 GMV 4.4%。

- **[From M Passes to One: A MapReduce-Style Bootstrap for Pointwise Off-Policy Evaluation in Production Recommenders](https://doi.org/10.1145/3773078.3831911)** — `📎 Adjacent` · `RecSys-2026` · _LinkedIn_
  <br>工业推荐离策略评估常需专用随机流量分支，且 M 次 Bootstrap 方差估计在十亿级日志上遍历代价高昂。论文提出 Bootstrap IIPS@K，利用分片二值掩码的 MapReduce 式因式分解将多遍采样压缩至单遍读取，结合分位数校准应对多目标重加权，直接基于生产日志评估。LinkedIn Feed 部署实现 70% 离线—线上一致性及 τ = +0.29 显著秩相关，远超 τ = -0.13 的基线。

- **[From Placements to Pages: Modeling Recommendation Module Interactions with Sequential Transformer Neural Bandits](https://doi.org/10.1145/3773078.3831913)** — `📎 Adjacent` · `RecSys-2026` · _eBay_
  <br>现有页面多展位推荐常由相互独立的 Bandit 或排序模型决策，忽略模块间的交互影响导致页面整体收益次优。作者将多展位推荐重构为序贯决策问题，提出 Sequential Transformer Neural Bandit（STNB），学习序列感知的页面表征，结合多目标 Bandit 层对齐点击互动与商业转化目标。为满足低延迟部署，STNB 采用可配置自回归截断的解耦推理架构，仅对高曝光展位执行严格序贯推理，其余展位单次批量打分。离线评测及 eBay 商品详情页大规模线上 A/B 测试表明，STNB 在保持平台整体体验的同时稳定提升推广商品收入。

- **[GenPage: Towards End-to-End Generative Homepage Construction at Netflix](https://doi.org/10.1145/3773078.3831915)** — `📎 Adjacent` · `RecSys-2026` · _Netflix_
  <br>传统多阶段串联推荐栈难以对复杂首页布局进行端到端全局生成优化。为此，论文提出面向 Netflix 首页的单一 Transformer 生成框架 GenPage，将用户与请求上下文视为提示词自回归生成整页多行结构化内容。模型采用生产页预训练结合加权二元分类（WBC）或 RL 后训练的 LLM 范式，并配套冷启动、新鲜度、业务规则强制约束与高效服务设计。线上 A/B 测试表明 GenPage 在核心互动指标显著提升的同时降低了 20% 端到端延迟，离线分析还发现丰富提示比单纯扩容更有效且 RL 后训练能自发提升页面多样性。

- **[Generalized Position-Based Model: Rethinking Position Weights in Ranking Off-Policy Evaluation](https://doi.org/10.1145/3773078.3831731)** — `📎 Adjacent` · `RecSys-2026` · _Radboud University Nijmegen · Amazon_
  <br>排序离策略估计器 INTERPOL 虽利用窗口权衡偏差与方差，但需人工预设窗口且窗内位置权重均一，限制了估计精度。为此，论文提出广义位置模型估计器 GPBM，通过最小化估计误差近似上界自适应学习位置专属权重，在保持无偏性同时大幅简化超参数选择。跨多种位置偏差误估程度、日志策略及数据规模的实验证实，GPBM 能提供更精准且鲁棒的策略估计。

- **[Generating Personalized Images for Sparse-Interaction Users with Uncertainty-Aware Retrieval and Dense Knowledge Guidance](https://doi.org/10.1145/3773078.3831767)** — `📎 Adjacent` · `RecSys-2026` · _HKUST · National University of Defense Technology · Nanjing University of Aeronautics and Astronautics_
  <br>面向稀疏交互用户的个性化图像生成面临偏好失配与监督匮乏双重瓶颈：稀疏历史难反映目标风格且缺少直接反馈。论文提出 UDSIG 框架，通过从全库检索在稀疏历史下具备低不确定性匹配的参考图像校正偏好对齐，并设计稠密向稀疏知识迁移方案，利用活跃用户数据训练的奖励模型提供可靠监督。三项公开数据集与人工评估验证了 UDSIG 在稀疏及稠密场景下的优越性与泛化力。

- **[Guess Where You Go: Generative Next Point-of-Interest Recommendation in Amap](https://doi.org/10.1145/3773078.3831863)** — `📎 Adjacent` · `RecSys-2026` · _Alibaba Group_
  <br>将生成式检索应用于工业级下一兴趣点（POI）推荐时，常因 token 分配冗余冲突及多模态与时空协同信号融合不足而难以落地。该文提出端到端工业框架 Gwhere，首先利用对比残差量化分词器对齐文本、视觉、空间与协同信号，生成具判别力的 POI Semantic ID（SID）。随后基于丰富时空语料对 LLM 进行持续预训练与有监督微调，并提出曝光感知的强化学习目标 Exposure-Aware Kahneman-Tversky Optimization（EAKTO）以对齐用户真实行为偏好。在公开与高德地图（Amap）大规模数据上均验证了模型有效性，已在高德首页高并发低延迟上线，长期线上 A/B 测试实现 P-CTR 提升 5.83%、U-CTR 提升 6.20%。

- **[LLM-Based User Personas for Recommendations at Scale](https://doi.org/10.1145/3773078.3831903)** — `📎 Adjacent` · `RecSys-2026` · _Google / DeepMind_
  <br>现有融合 LLM 的推荐方法多依赖结构化 ID 或离线批处理，难以在十亿级用户规模下兼顾丰富语义表达、实时适应性与可解释性。对此，作者提出一套面向大型商业视频平台实时生成自然语言用户兴趣画像的框架，在服务阶段直接融合历史兴趣总结与新颖主题以权衡利用与探索。为突破在线 LLM 推理算力瓶颈，系统结合知识蒸馏、异步推理以及基于语义聚类视频表征的输入压缩优化以控制成本。大规模离线评估、用户调研与线上 A/B 测试表明，该框架在显著提升观众价值的同时，成功打通了高层语义理解与工业级实时个性化推荐的桥梁。

- **[Long-term User Engagement Optimization through Model-agnostic Downstream Rewards Learning](https://doi.org/10.1145/3773078.3831912)** — `📎 Adjacent` · `RecSys-2026` · _Pinterest_
  <br>推荐系统正从短期点击转向长期留存与用户参与度优化，但回访信号稀疏、延迟且难以归因，而现有序列建模与 RL 方案工程开销大且难跨场景复用。对此，作者提出统一且模型无关的下游奖励学习框架以优化大规模系统的长期价值。首先定义下游奖励学习问题并构建离线筛选框架，识别早期可观测且能有效预测未来留存的会话级行为，进而基于多来源用户行为模式构造多种模型无关的下游奖励信号，并系统阐述了将其接入排序模型的工程化落地细节与挑战应对。线上 A/B 实验显示各项参与度与留存指标持续提升，该框架已成功部署于 Pinterest 的 Homefeed、Related Pins、Search 与 Notifications 等多个业务面。

- **[MoR: An Adaptive Retrieval Allocation Balancing Long-Term Interest and Short-Term Evidence](https://doi.org/10.1145/3773078.3831920)** — `📎 Adjacent` · `RecSys-2026` · _Amazon_
  <br>现代多路召回推荐系统需在多个候选来源间动态分配最优配额，传统静态策略难以兼顾长期兴趣与即时反馈并平衡探索。作者提出 Mixture of Retrieval（MoR）Bandit 框架，采用改进的 Thompson Sampling 算法，结合用户对第三方视频频道的长期偏好得分与近期行为信号，并引入指数衰减防止陈旧信号干扰，在强化个性化的同时鼓励探索低曝光潜力频道。在 Prime Video 的大规模 A/B 测试中，MoR 使第三方频道订阅量显著提升 4% 并改善用户互动指标，现已全球全量上线服务数亿用户。

- **[PROMISE: Process Reward Models for Unlocking Test-Time Scaling Laws in Generative Recommendations](https://doi.org/10.1145/3773078.3831741)** — `📎 Adjacent` · `RecSys-2026` · _Kuaishou_
  <br>基于层级 Semantic ID 的生成式推荐面临“语义漂移”瓶颈，即早期高层 token 的预测错误会不可逆地将生成轨迹导向无关语义子空间。受 LLM 推理中过程奖励模型启发，作者提出将密集逐步验证引入生成式推荐的框架 PROMISE。该框架利用轻量级 PRM 评估中间推理步骤质量，并通过 PRM 引导的束搜索动态剪枝错误分支，从而在推荐系统中解锁 Test-Time Scaling Laws，使小模型借由增加推理算力追平乃至超越大模型。大规模离线实验与线上 A/B 测试表明，PROMISE 有效缓解了语义漂移，在兼顾高效部署的同时显著提升了推荐精度。

- **[Pairwise Ranking Outperforms Single-Action RL for Offline Explanation Selection: A Practical Lesson](https://doi.org/10.1145/3773078.3841274)** — `📎 Adjacent` · `RecSys-2026` · _Amazon_
  <br>面向无 GPU 的离线候选池可解释推荐服务，如何利用轻量模型优选解释亟需实践指导。研究在 XRec Google Local 基准上对比了基于全池 BERTScore-F1 标注的 LambdaRank、单步 DPO 与蒸馏选择器。结果表明 LambdaRank 因利用全池候选标签而非仅采样偏好对，F1 领先 0.019–0.025，同时揭示了二次 RL 退化及端到端生成器奖励作弊风险。

- **[Progressive Alignment of Recommender Foundation Model through Multi-Phase Post-Training](https://doi.org/10.1145/3773078.3831870)** — `📎 Adjacent` · `RecSys-2026` · _Naver_
  <br>推荐基础模型经 SFT 适配点击等目标后，常与实际业务指标存在对齐偏差。论文提出三阶段后训练框架 LP-FFT-RFT，将适配解耦为线性探测与全量微调以稳定表征，再基于稀疏业务指标训练奖励模型指导强化微调，而策略本身仍依托稠密隐式反馈优化。离线与大规模线上 A/B 测试表明，该框架优于单阶段方案及直接用奖励模型排序，显著提升生产推荐质量。

- **[RECAP: Feedback-Driven Streaming Semantic User Profiles for Short-Video Recommendation](https://doi.org/10.1145/3773078.3831930)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2607.15730`](https://arxiv.org/abs/2607.15730) · _USTC · Kuaishou_
  <br>现有基于语言的推荐用户画像多采用开环优化，虽能总结历史却未针对未来推荐效果训练，在流式短视频场景下面临容量受限与反馈构造难题。为此，该文提出离线闭环框架 RECAP，结合 LLM 语义更新与确定性生命周期及容量控制，将画像维护为有界结构化记忆。同时利用 LLM judge 过滤标签一致的行为对，训练双塔评估器并以匹配得分作为 GRPO 奖励构建画像针对性语义反馈。快手短视频实验显示 RECAP 较基线提升 uAUC 0.0084、Recall@2000 约 4.9%，7 天线上 A/B 测试人均使用时长显著提升 0.139%。

- **[There’s Something About You: Epistemic Recommendation for Latent Interest Discovery](https://doi.org/10.1145/3773078.3831822)** — `📎 Adjacent` · `RecSys-2026` · _Walt Disney_
  <br>传统推荐仅围绕已有行为拟合即时点击，却忽略了系统对用户潜在兴趣认知的匮乏。作者提出探索信号 Epistemic Gain（EG）及框架 EGRec，通过模拟用户交互与否两种反事实下全目录相关性分布的散度，量化推荐结果对用户认知的增益，并在冻结嵌入上训练轻量预测头实现单次前向近似；同时构建双悔值理论框架，证明 EG 引导可在结构条件下实现与时间跨度无关的有界覆盖悔值。在 KuaiRec 与 MovieLens-1M 上，将 EG 与 Bandit 探索结合在绝大多数配置下同时领先兴趣覆盖率与准确率，且性能增益超越单纯的类别新颖性基线。

- **[Uncertainty-Aware Reward Modeling: A Large-Scale Case Study in Video Recommendation](https://doi.org/10.1145/3773078.3831895)** — `📎 Adjacent` · `RecSys-2026` · _Google / DeepMind_
  <br>传统推荐系统将用户偏好视为静态目标并依赖启发式“预留槽位”探索，忽略了人类行为随机性与模型置信度差异。该研究在 YouTube 首页排序模型中将不确定性建模融入排序分，对比了捕捉参数不确定性的 VBLL 与刻画奖励分布方差的 Quantile Regression (QR) 架构，并探讨了二者融合方案。大规模在线 A/B 测试表明，两种范式均打破了传统探索—利用权衡，显著提升了用户参与度与内容发现指标。

- **[Bridging Textual Profiles and Latent User Embeddings for Personalization](https://openreview.net/forum?id=Q8GtLJQni3)** — `📎 Adjacent` · `NeurIPS-2026` · _University of Notre Dame · Google / DeepMind_
  <br>个性化系统中，有监督隐式用户嵌入利于检索却缺乏可解释性，而文本用户画像可解释性强却因缺少直接监督难以针对下游效用优化。论文提出强化学习框架 BLUE，利用画像 LLM 基于用户历史生成文本画像，并以嵌入模型提供奖励来拉近正样本、推远负样本，同时引入基于下一物品预测的文本空间监督信号以兼顾检索与语言个性化。在 Amazon Reviews 2023 与 Google Local Reviews 上的实验表明，BLUE 提升了零样本跨域检索表现并增强了个性化问答上下文效用，但在部分域内设定下传统推荐器仍占优。

- **[CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](https://openreview.net/forum?id=YNBa2nmHd0)** — `📎 Adjacent` · `NeurIPS-2026` · [`arXiv:2612.04785`](https://arxiv.org/abs/2612.04785) · _SK Telecom · KAIST_
  <br>跨域推荐受限于用户重叠度低及严格的跨服务数据隔离约束，往往缺乏足够的跨域监督信号。作者提出面向非重叠用户场景的框架 CURE：先构建基于 Agent 的流程，利用用户源域历史生成目标域伪监督数据；再通过用户级联合归一化耦合域内与跨域梯度更新，以可靠的域内信号校准合成跨域更新。理论证明用户级耦合能在不完美伪监督下稳定策略更新，Amazon Reviews 与 MovieLens 实验及在线 A/B 测试表明，CURE 在提升域内表现的同时实现跨域 CTR 显著提升 56%。

- **[Mult-DPO: Multinomial Direct Preference Optimization for Recommender Systems](https://openreview.net/forum?id=pPtVAJIWRY)** — `📎 Adjacent` · `NeurIPS-2026` · [`arXiv:2606.10078`](https://arxiv.org/abs/2606.10078) · _Netflix · Netflix Research · University of Virginia (+1)_
  <br>标准 DPO 面向成对偏好，而推荐反馈常为集合级偏序，若直接推广至 Plackett–Luce (PL) 模型会因排列边缘化而导致计算不可行。为此作者提出 Mult-DPO，基于多项式奖励模型导出无需强化学习的闭式 DPO 目标函数，并证明其为精确边缘化 PL-DPO 损失的可计算上界。文中进一步刻画了正负样本权重比对该上界紧度的影响，并将框架拓展至支持多偏好层级的分组设定。

- **[PRISMIC: Reconstructing User Preference via Intent Decomposition and Consolidation](https://openreview.net/forum?id=EHpJIOSRSH)** — `📎 Adjacent` · `NeurIPS-2026` · _KAIST_
  <br>序列推荐缺乏显式查询且用户历史中多种意图交织，现有压缩单向量或 LLM 直接生成的查询往往过于宽泛而与检索弱对齐。论文提出 PRISMIC，先从多维历史信号生成多个候选查询，再利用基于 NDCG 检索奖励的 GRPO 训练 LLM 整合器将相关信号聚合成单一意图查询，随后将该整合查询作为语义监督信号蒸馏至轻量级用户编码器以实现推理阶段的无 LLM 高效检索。在四个真实数据集上的实验表明，PRISMIC 稳定超越强基线，消融实验也证实性能增益源于多信号意图整合与编码器蒸馏。

- **[Stable and Granular Policy Optimization for Generative Recommendation](https://openreview.net/forum?id=KqTAFaifPA)** — `📎 Adjacent` · `NeurIPS-2026` · _Alibaba Group · Northwestern Polytechnical University · Southeast University (+2)_
  <br>将组基 RL 引入生成式推荐时，token 级方法（如 GRPO）训练稳定性差，而序列级方法（如 GSPO）对 token 均匀加权又忽视了不同 token 的异质作用。为此作者提出 SGPO，在保持序列级比率以稳定优化的同时注入细粒度 token 优势，依据对数概率与奖励符号在正轨迹中强化高置信 token、在负轨迹中严厉惩罚以促探索，并利用自适应缩放因子控制重塑优势的方差。在两个公开基准与十亿级工业数据集上 SGPO 一致超越六种强 RL 基线，商业平台在线 A/B 测试实现 CTR 提升 2.36% 与广告收入增长 1.95%。

- **[Contextual Cascade Browsing Bandits](https://openreview.net/forum?id=O3x53JdSlh)** — 🔥 **3.33** (`3;3;4`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>在线推荐中用户通常仅浏览列表前缀后即做出选择，即便已知浏览与选择参数，求解最优推荐序列仍是困难的组合规划问题。论文提出 Contextual Cascade Browsing Bandits (CCBB) 框架结合 MNL 模型联合建模顺序浏览与终端选择，并通过改进规划排序步骤及结构分析获得更强的最坏情况近似保证。在此基础上提出的在线算法 CCBB-UCB 利用近似规划结构克服了物品级乐观估计无法保证序列乐观性的难题。理论分析证明 CCBB-UCB 可达到 ~O(d√T) 的近似缩放遗憾界，匹配 contextual MNL bandits 的近极小极大最优界。

- **[DG-HCA: Dual-Granularity Hierarchical Credit Assignment for Generative Recommendation](https://openreview.net/forum?id=I1RvKeAgPO)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>带显式推理的生成式推荐多采用序列级强化学习广播单一结果优势，但对于层次化 Semantic ID (SID)，粗粒度监督易引发正确前缀受抑或错误后缀受奖的信用冲突。论文提出双粒度层次信用分配框架 DG-HCA，基于受限束搜索检索反馈进行策略优化：在轨迹粒度通过 Ranking-Driven Reasoning Credit 依检索质量评估推理链，在动作粒度通过 Target-Path SID Credit 与 Target-Path Recovery 沿真实路径分配相对信用并在偏离时提供恢复监督。在三个公开 Amazon 数据集上，DG-HCA 均取得最优 NDCG@10，消融实验证实了各设计模块的有效性。

- **[Ground the Past to Predict the Future: Optimizing Natural-Language User Representations Without Downstream Supervision](https://openreview.net/forum?id=TzZvCk47Wf)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>LLM 生成的自然语言用户画像常出现过度推断或失实问题，而现有优化方法普遍依赖未来交互的下游监督，尚未验证对过去行为的忠实度本身能否有效预测未来。论文将忠实度（groundedness）量化为内聚性、对齐性与真实性三维度奖励，并采用 groupwise DPO 在完全无下游监督条件下训练画像生成器。在含专有工业数据在内的三个行为日志数据集及多项个性化搜索与推荐任务上，忠实度优化画像显著优于基础模型，在 16 项设定中 13 项位列前二且可媲美或互补于下游有监督方法。

- **[IntExpo: Exploring Diverse Target Intents for Cross-Domain Recommendation](https://openreview.net/forum?id=bQFObHOAfe)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>现有跨域序列合成（CDSS）方法常为相似可迁移偏好的用户生成高度趋同的目标域序列，忽略了相同偏好可能衍生多样目标意图的特性，导致目标意图坍缩。论文提出 IntExpo 框架，由可迁移偏好画像器、意图生成器与行为生成器组成：先采用判别器引导的强化学习提取源域可迁移偏好，再借鉴相似画像用户的观测轨迹学习条件意图分布，最终依据画像与多样意图轨迹合成多条目标域行为序列。在四个跨域迁移设定上的实验表明，IntExpo 在同等合成预算下优于强基线，有效提升了行为多样性并缓解意图坍缩。

- **[RPSD: Retrieval-Privileged On-Policy Self-Distillation with Optimal Transport](https://openreview.net/forum?id=7ah1goQmsX)** — 🔥 **3.00** (`2;3;4`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>基于 GRPO 等强化学习的序列生成式推荐存在序列优势由全体 token 均摊的信用分配盲区，以及单用户信号忽略相似用户协同模式的监督盲区。论文提出检索特权同策略自蒸馏框架 RPSD：先由具备特权信息的教师模型重评估学生同策略响应，利用二者 token 级置信度差异将序列优势转化为细粒度 token 信用；同时通过时间感知最优传输（OT）联合考量物品相似度与时序结构跨用户匹配轨迹，并经多样性筛选为教师注入跨用户协同证据。多真实数据集实验表明，RPSD 取得了最优的序列推荐性能。

- **[Don’t Let Bandit Feedback Pull Continual LLM-Recommender Updates Off Target](https://openreview.net/forum?id=cFOUBOLS88)** — ⭐ **2.75** (`2;3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>LLM 生成式推荐在部署后持续更新时，日志仅提供旧策略曝光塑造的老虎机反馈，存在曝光偏差以及“正反馈可靠但无响应语义模糊”的非对称信号困境。论文提出锚定老虎机策略优化框架 ABPO，将旧策略实际曝光的推荐作为锚点插入 GRPO rollout 组内，并对两类反馈施加自归一化 IPS 校正策略失配，同时利用模型自身输出 token 的置信度（self-certainty）缓和模糊无响应的惩罚力度。在 Amazon Reviews 与 MovieLens 五个域及线上 A/B 测试中，ABPO 显著缓解了曝光偏差并在多轮生产更新中持续提升 CTR 与推荐精度。

- **[MERA: Matrix-Entropy Reranking Actor-Critic for Sequential Recommendation](https://openreview.net/forum?id=VZnSpEBANv)** — ⭐ **2.75** (`2;3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>序列重排需在给定候选与展示位中决策离散有序列表，现有方法多优化代理分数或潜变量后再解码，导致优化目标与动作空间存在接口失配。论文提出矩阵熵重排演员-评论家算法 MERA，将重排建模为以展示或丢弃分配为动作的马尔可夫决策过程，建立矩阵熵正则化 Bellman 算子并经 KKT 分解导出可行求解结构。MERA 以 O(KN) 复杂度参数化分配计划，内层采用 Sinkhorn 缩放求解熵传输，外层借助 Gumbel 扰动与匈牙利舍入采样指导投影得分对齐。在双数据集与三类仿真器上，MERA 最高提升 14.43% 平均会话总奖励且保持工业级低推理延迟。

- **[When Negative Advantages Are Unreliable: Risk-Calibrated Negative Suppression for Generative Recommendation](https://openreview.net/forum?id=slOOhYwTWQ)** — ⭐ **2.75** (`2;3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>生成式推荐采用 GRPO 等强化学习算法时，由于训练反馈不完整，部分潜在匹配项因缺少观测反馈而被赋予负优势遭到误抑（三域实测中 5.2%–13.1% 的负优势样本在后续验证反馈下转为正优势）。论文发现观测检索排名靠前的负优势样本更易出现符号冲突，据此提出风险校准负样本抑制方法 RCNS，利用该排序线索在保留优势符号的前提下对负更新施以连续衰减，并在验证集上依经验风险预算校准固定域级衰减参数。离线实验显示 RCNS 在同风险预算下提升了对冲突更新的覆盖率，并在三域中将 GRPO 的 HR@5 提升 5.0%–19.7%。

- **[Heterogeneity-Aware Value Learning for Long-Term Recommendation](https://openreview.net/forum?id=3J14rTUf07)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>推荐系统采用 RL 与时序差分学习优化长期留存时，稀疏历史虽需跨用户共享价值函数，但异构交互动态会导致个体更新扭曲他人价值估计并沿 TD 目标传播误差。HAVL 通过异构感知经验分组估计奖励、延续概率与后继特征划分一致结构组别，再借助迁移受限价值学习在组级参考 TD 损失约束下微调 Critic 更新，并给出了误差与损失界保证。在真实数据集四个 RL 骨干及生产系统在线评测中，HAVL 均实现累计奖励的稳定提升。

- **[MOGR: Multi-Objective Generative Recommendation via Objective-Conditioned Distillation and Listwise Generative Policy Optimization](https://openreview.net/forum?id=bcyzcxbGMI)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>单次自回归生成排序列表的生成式推荐常将阅读、点击等行为合并为单一信号，从而引发多目标冲突。MOGR 在解码器中为每个列表位置先生成声明目标的任务 Token 再生成 Semantic ID，配合目标感知码本 OBRQ，利用目标条件蒸馏 (OCD) 分目标保留监督信号，并结合列表级生成策略优化 (LGPO) 学习各位置最优目标分配。在 Kwai26 上 MOGR 三目标 Recall@512 均领先，最低相对提升超 MD-CBS 4.3%；线上 A/B 测试相比级联基线实现 0.524% Min-Gain。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（63 篇：🤖 1 + 📎 62）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations](https://doi.org/10.1145/3805712.3808370)** — `🤖 Core-Agent` · `SIGIR-2026` · [`arXiv:2604.14223`](https://arxiv.org/abs/2604.14223) · _Technical University of Munich (TUM) · Polytechnic University of Bari_
  <br>传统对话旅游推荐偏重相关性与便利性，易助长热门拥挤与高碳出行。为此，作者提出基于 Multi-Agent 的框架 TRACE，通过编排器-工作者架构挖掘潜在可持续偏好并构建画像，结合智能体反事实解释与 LLM 澄清提问在不强迫的前提下引导绿色选择。用户研究与语义对齐分析证实，TRACE 在保障推荐质量与响应度的同时有效促进了可持续决策。

- **[Beyond Exposure Diversity: Debiasing News Consumption With Topic-Locality Calibration and Personalized Preview Nudges](https://doi.org/10.1145/3805712.3809534)** — `📎 Adjacent` · `SIGIR-2026` · _University of Minnesota · Northwestern University_
  <br>针对新闻推荐中用户阅读地域覆盖失衡的问题，该研究围绕“个性化多样性助推（nudge）”框架探索如何拓展读者在国内与国际新闻间的消费广度。作者设计了主题-地域双重校准（topic-locality dual calibration）算法助推机制及基于 LLM 的新闻个性化展示助推策略，并在 POPROX 平台上开展了为期 5 周、覆盖 120 名美国读者的真实用户研究。交互日志与问卷分析表明，算法校准助推能有效提升曝光与实际消费多样性，而 LLM 展示助推的效果则因人而异，其中突出新文章与已读内容关联的预览方式优于泛化主题或无个性化展示。此外，纵向实验证明持续接触校准新闻有助于引导用户逐步养成兼顾国内与国际新闻的均衡阅读习惯。

- **[Bridging Behavior and Semantics for Time-aware Cross-Domain Sequential Recommendation](https://doi.org/10.1145/3805712.3809733)** — `📎 Adjacent` · `SIGIR-2026` · _BIT · Xi'an Jiaotong University (XJTU) · Beijing Jiaotong University_
  <br>现有跨域序列推荐（CDSR）普遍忽略了不同域在相同时间间隔下交互频率与兴趣衰减速率的差异，且将语义偏好视为时间不变特征。为此，作者提出时间感知跨域序列推荐框架 BST-CDSR：其行为演化模块解耦长短期意图并采用带事件驱动更新的神经常微分方程（ODE）刻画连续时间偏好。同时，时间反事实增强语义生成器通过离散时间间隔词元与反事实扰动引导 LLM 提取时敏语义，再由时间偏好引导的域迁移模块自适应调控迁移权重以抑制负迁移。在真实数据集上的广泛实验证明，BST-CDSR 的推荐表现持续优于各类对比基线。

- **[Bridging Passive and Active: Enhancing Conversation Starter Recommendation via Active Expression Modeling](https://doi.org/10.1145/3805712.3808483)** — `📎 Adjacent` · `SIGIR-2026` · _ByteDance_
  <br>LLM 对话式搜索中的开场白（Conversation Starters）推荐受限于“曝光—点击”闭环而易陷入热门回音室，而引入用户主动输入的自由查询又面临分布偏移与开放文本无法按 ID 统计流行度的瓶颈。为此，PA-Bridge 框架利用对抗分布对齐器弥合被动开场白与主动查询间的分布差异，并设计语义离散化器以支撑流式场景下的流行度去偏。在服务数亿用户的线上 A/B 测试中，PA-Bridge 实现功能渗透率 +0.54% 与用户活跃天数 +0.04% 的显著提升。

- **[Cheaper is Better: A Discount-Aware Network for Conversion Rate Prediction in E-commerce Recommendation System](https://doi.org/10.1145/3805712.3808419)** — `📎 Adjacent` · `SIGIR-2026` · _Alibaba Group_
  <br>点击后转化率（CVR）预估长期关注数据稀疏与样本选择偏差，却忽略了商品折扣率这一影响购买决策的关键价格因素。为此，作者提出折扣感知网络 DANet，利用傅里叶时频变换模块捕捉商品长期折扣变化趋势，并借助分布去偏模块消除促销周期与组合购买引致的用户折扣率偏差。此外，DANet 引入显式折扣标签的监督回归辅助任务，以提升折扣表征的数值准确性。实验表明，DANet 在真实数据集上实现离线 AUC 提升 1.61%，并在阿里天猫 App 在线 A/B 测试中取得 pCVR +3.63% 与 GMV +2.23% 的收益。

- **[CoCo: Conformal Confidence Suppression to Optimize Search Results](https://doi.org/10.1145/3805712.3809847)** — `📎 Adjacent` · `SIGIR-2026` · _Amazon_
  <br>在搜索结果页（SRP）中展示顶部排序内容并非总能带来正向收益，而既有基于 CATE 的因果增益抑制方法忽略了预测不确定性，容易导致过度抑制。为此，作者提出保形置信抑制器（Conformal Confidence, CoCo），将不确定性量化显式融入因果增益建模中，从而在恰当上下文下审慎抑制低价值内容。在受控合成数据集及线上真实流量测试中，CoCo 均优于既有基线并在收入与利润指标上取得统计显著的提升。

- **[Counterfactual Multi-task Learning for Delayed Conversion Modeling in E-commerce Sales Pre-Promotion](https://doi.org/10.1145/3805712.3809849)** — `📎 Adjacent` · `SIGIR-2026` · _Alibaba Group_
  <br>电商大促预热期用户常通过搜索加购等待折扣，使转化集中在促销当日爆发而非连续分布，现有延迟转化建模忽略了这一独特的分布偏移。为此，作者提出反事实多任务延迟转化模型 CM-DCM，利用历史预热期数据联合建模直接转化与延迟转化。该模型设计了个性化用户行为门控模块以缓解预热期样本稀疏问题，并引入反事实因果机制刻画从加购（ATC）到延迟转化的转移概率。离线对比与大促期间在线 A/B 测试表明，CM-DCM 显著优于主流延迟 CVR 模型，并有效提升了广告收入、延迟转化 GMV 与整体 GMV。

- **[Cross-Category Basket Recommendation via Transactional Debiasing and Graph Propagation](https://doi.org/10.1145/3805712.3808425)** — `📎 Adjacent` · `SIGIR-2026`
  <br>该研究聚焦于跨品类购物篮推荐（Cross-Category Basket Recommendation）任务，旨在精准建模用户在同一篮子中跨品类搭配购买的商品关联。技术路线上主要结合交易去偏（Transactional Debiasing）与图传播（Graph Propagation）机制，以消除历史交易数据中的偏差并捕捉高阶跨品类协同信号。（官方索引暂缺原文摘要）

- **[Debiased Recommendation Beyond the Positive Propensity Assumption](https://doi.org/10.1145/3805712.3809636)** — `📎 Adjacent` · `SIGIR-2026` · _Chinese Academy of Sciences (CAS) · Zhejiang University (ZJU) · Peking University (PKU) (+1)_
  <br>现有基于倾向性得分（IPS 与 DR）的去偏 CVR 预估方法依赖严格正倾向性假设，但在外卖超距拦截等存在零倾向性“外推样本”的场景中，这类估计器在理论上会产生偏差。作者证明了零倾向性样本导致的偏差并提出 ExtraDebias 方法，先训练倾向性模型识别极小倾向性的外推样本，进而估计其伪标签区间并推导外推样本学习目标的上界。通过最小化该上界实现外推样本的去偏学习，同时在非外推样本上沿用标准 IPS 保证无偏性。四个真实离线数据集及线上 A/B 测试显示，ExtraDebias 有效降低了外推样本误差并取得最优性能。

- **[Diagnosing and Mitigating Mid-Sequence Degradation in Recommender Systems](https://doi.org/10.1145/3805712.3809738)** — `📎 Adjacent` · `SIGIR-2026` · _UTS · City University of Macau · Education University of Hong Kong_
  <br>注意力序列推荐存在系统性“中间迷失”现象，即使迁移协同信号位置，注意力仍呈 U 型聚焦首尾而忽略中部有效行为，证实其源于架构本身。论文提出即插即用的位置偏置解耦与校准框架，在训练期施用偏置自适应掩码，并在推理期通过反事实 logit 校准消除残留位置效应。多数据集实验证实其持续提升排序质量，消融实验验证了双组件的独立贡献。

- **[RecPFN: Prior-Fitted Networks for In-Context-Based Recommendations](https://doi.org/10.1145/3805712.3809696)** — `📎 Adjacent` · `SIGIR-2026`
  <br>针对跨域及冷启动场景下序列推荐对大量真实交互微调的依赖，该研究提出将上下文学习（ICL）引入序列推荐的先验拟合网络 RecPFN。该模型完全在基于广泛结构因果先验采样的合成点击流环境中预训练，从而学会对小规模支持集执行摊销贝叶斯推理。推理阶段，轻量级 decoder-only Transformer 仅需以少量目标域序列为上下文条件，即可在单次前向传播中免参数更新完成下一物品预测。在 8 个公开基准上的评测表明，RecPFN 取得了最优零样本（zero-shot）性能，且在低算力与少样本条件下可媲美有监督方法。

- **[Revisiting the Role of Learned Attention Weighting in SASRec](https://doi.org/10.1145/3805712.3809967)** — `📎 Adjacent` · `SIGIR-2026` · _Hokkaido University_
  <br>以 SASRec 为代表的因果自注意力序列推荐模型通常假定学得的非均匀注意力权重起关键作用，但其究竟何时真正影响预测性能尚不明确。为此，作者在 14 个基准数据集上对比了标准 SASRec 与将注意力权重替换为均匀聚合的受控变体，发现均匀聚合在多数数据集上竟能取得相近性能，仅在特定数据集上存在明显差异。为解释这一现象，研究提出分阶段范数分解方法以量化块内的自保留与跨位置混合程度，揭示出低混合稳健、高混合多敏感等不同机制状态。该工作为诊断序列推荐中注意力权重是否真正发挥功能性作用提供了实用工具。

- **[XFoodRec: An Explainable Mobile Recommender for Personalized Healthy Eating](https://doi.org/10.1145/3805712.3808380)** — `📎 Adjacent` · `SIGIR-2026` · _University of Oulu_
  <br>食物推荐系统常受流行度偏差影响而偏向不健康食谱，且在真实移动端开展可解释健康推荐的在线用户实验面临较高的工程门槛。为此，作者推出了可扩展的移动研究平台 XFoodRec，将个性化食谱推荐与基于 LLM 的解释流水线相结合，能够把结构化营养数据转化为富有说服力的自然语言推荐理由。平台内置自动化 A/B 测试框架以分流评估解释机制对真实饮食决策与参与度的影响，为研究者打通了离线算法验证与移动端在线行为研究之间的鸿沟。

- **[Causality-Based Conformal Imputation Correction with Non-Random Missing Labels](https://doi.org/10.1145/3770855.3818158)** — `📎 Adjacent` · `KDD-2026` · _Peking University (PKU) · USTC · National University of Singapore (NUS)_
  <br>推荐系统非随机缺失（MNAR）数据中常用的双重稳健去偏方法对插补误差高度敏感，且缺乏有效手段评估未观测样本的插补质量。作者提出模型无关的共形插补校正框架，利用共形预测为缺失标签样本构建有效预测区间，并针对性修正落在该区间之外的高偏差插补值。在三个真实数据集及一个半合成数据集上的广泛实验验证了该方法的去偏有效性。

- **[Deep-learning Causal Retrieval Optimization for Efficient e-commerce Distribution in Pinterest](https://doi.org/10.1145/3770855.3818355)** — `📎 Adjacent` · `KDD-2026` · _Pinterest · LinkedIn_
  <br>在 Pinterest 浏览场景中过度触发电商召回易干扰用户并增加算力开销，需将触发决策建模为精准的因果优化问题。团队部署了深度多任务因果触发系统，基于随机日志使用双重稳健伪结果联合校准损失估计多事件 uplift，配合线性时间离线回放选定阈值并与远程召回并行执行以避免延迟退化。线上大规模验证在维持购物会话持平下削减高达 85% 购物触发量，同时提升重要总会话 0.26% 与 Pin 收藏量 1.10%。

- **[Denoising Implicit Feedback for Cold-start Recommendation](https://doi.org/10.1145/3770855.3818367)** — `📎 Adjacent` · `KDD-2026` · _Kuaishou · Hong Kong Baptist University · Peking University (PKU) (+2)_
  <br>冷启动物品因交互稀疏更易受隐式反馈中点击诱饵与位置偏差等噪声干扰，而现有启发式去噪方法在该场景下适应性有限。作者提出模型无关去噪框架 DIF，利用内容相似热门物品的协同表征按相似度加权聚合伪标签，并基于相对熵与冷启动状态显式估计样本不确定性来自适应修正噪声标签。理论分析、真实数据集实验及在快手十亿级平台的上线部署证明，DIF 显著改善了冷启动商业指标。

- **[Explaining Rankings with Hidden Group Bonuses](https://doi.org/10.1145/3770855.3818145)** — `📎 Adjacent` · `KDD-2026` · _National University of Singapore (NUS) · Indian Institute of Technology Bombay · Indian Institute of Technology Delhi_
  <br>现有线性效用排序解释方法通常假设评分特征完全可见，难以应对公平性场景中存在未观测敏感属性及组加成的复杂排序。作者将该问题建模为联合反推线性评分参数与隐含组加成的推理任务，采用约束满足与自动推理求解，并证明一般情形为 NP-hard，而当特征维与组数为常数时存在多项式时间解法。合成与真实数据集实验证实，该方法能有效还原隐藏加成结构并忠实解释排序结果。

- **[FlowTime: Towards Continuous Generative Watch Time Prediction via Flow-based Personalized Priors](https://doi.org/10.1145/3770855.3818143)** — `📎 Adjacent` · `KDD-2026` · _Fudan University · Shanghai University of Finance and Economics · Kuaishou (+1)_
  <br>现有短视频观看时长预测方法受限于均值坍塌、量化误差或高推理延迟，且难以刻画多峰异质的用户—物品交互模式。作者从因果视角将该模式识别为混杂因子，提出连续生成回归范式与单步生成 VAE 模型 FlowTime，利用标准化流构建历史条件下的个性化先验流形以规避迭代去噪延迟。此外，团队开源了首个基准库 TimeRec，离线实验与在线 A/B 测试验证 FlowTime 显著优于 SOTA 方法。

- **[Offline Long-Term Causal Effect Estimation with Short-Term Experimental Data for Recommendation Systems](https://doi.org/10.1145/3770855.3817735)** — `📎 Adjacent` · `KDD-2026` · _Zhejiang University (ZJU) · Alibaba Group_
  <br>该研究聚焦推荐系统中的长期因果效应离线评估问题。其主要探讨如何利用短期实验数据来有效估计推荐策略的长期因果影响。（官方索引暂缺原文摘要）

- **[PinEqualizer: Full Funnel Content Exploration and Debiasing System at Pinterest](https://doi.org/10.1145/3770855.3818461)** — `📎 Adjacent` · `KDD-2026` · _Pinterest_
  <br>工业搜索与推荐系统面临严重的内容冷启动与存量偏差问题，且显式探索常伴随高昂的短期体验权衡代价。Pinterest 历时两年构建并上线了全漏斗探索去偏系统 PinEqualizer，将去偏与探索贯穿搜索及推荐多阶段链路以提升跨内容预测精度并降低短期权衡损耗，同时配套可扩展评测框架兼顾长短期效应评估。该系统的生产部署显著提升了新鲜内容探索量、整体用户参与度及内容生态健康度。

- **[Rethinking Popularity Bias in Collaborative Filtering via Analytical Vector Decomposition](https://doi.org/10.1145/3770854.3780295)** — `📎 Adjacent` · `KDD-2026` · _USTC · Nanjing University of Aeronautics and Astronautics · IFlyTek_
  <br>针对协同过滤中的流行度偏差，本文通过数学解析揭示其本质是 BPR 优化内生的几何产物：物品嵌入沿“流行度方向”按交互频次呈幅值排列，迫使用户向量陷入偏好与校准冲突。为此作者提出方向分解与校正框架 DDC，通过非对称更新在几何源头解耦偏好与流行度，引导正交互沿偏好方向更新并驱使负交互远离全局流行度方向。跨多种 BPR 架构的实验显示，DDC 将训练损失降至重调基线的 5% 以下，且兼顾卓越效果与公平性。

- **[The Pitfall of Scaling Up: Uncovering and Mitigating Popularity Bias Amplification in Scaling Transformer-based Recommenders](https://doi.org/10.1145/3770855.3818185)** — `📎 Adjacent` · `KDD-2026` · _Zhejiang University (ZJU) · USTC_
  <br>扩大 Transformer 序列推荐规模虽能提升精度，却会加剧流行度偏差与马太效应。研究揭示深层注意力聚合与前馈投影协同引发的“谱坍缩”是根源，据此提出 SPRINT，通过约束注意力矩阵最大列和与前馈层参数谱范数抑制谱坍缩。实验表明其显著提升准确率与长尾公平性，并在 0.05M 至 0.34B 参数扩展中展现更优缩放特性。

- **[TransX: Scaling Transformer-based Recommendation via Behavioral and Serving Stream Crossings](https://doi.org/10.1145/3770855.3818497)** — `📎 Adjacent` · `KDD-2026` · _LinkedIn_
  <br>将长期行为与实时请求事件混合为单一序列的自回归推荐模型会模糊因果时序特性并推高训练推理成本。作者提出面向生产的编解码架构 TransX，解耦近线行为流与实时服务事件并借交叉注意力完成动作转导，同时设计融合增量行为编码与请求级 KV 缓存的摊销服务策略使延迟独立于序列长度。在 LinkedIn 的离线与在线 A/B 测试中，TransX 取得 CTR +6.0% 与转化率 +4.4% 的提升，并降低约 80% 在线计算量。

- **[AliBoostV2: CTR-Growth Balanced Boosting Framework in Billion-Scale Recommendation Platform](https://doi.org/10.1145/3774904.3792800)** — `📎 Adjacent` · `WWW-2026` · _Alibaba Group · Zhejiang University (ZJU) · Jinan University (+2)_
  <br>十亿级推荐平台中的冷启动新品亟需助推，但包括 AliBoost (V1) 在内的传统方法局限于 CTR 优化而忽视长期生态增长。论文提出 CTR 与增长平衡的助推框架 AliBoostV2，先利用反事实推理预测每次助推带来的额外自然流量潜力。再通过动态 CTR-增长助推策略捕捉不同时段交互模式，将新品精准分发给兼具点击意愿与增长带动力的高价值用户。该框架在阿里和淘宝主站部署半年助推超十亿新品，相比 V1 使冷品 180 天点击与 GMV 提升逾 17.54%。

- **[Bridging Semantic Understanding and Popularity Bias with LLMs](https://doi.org/10.1145/3774904.3792168)** — `📎 Adjacent` · `WWW-2026` · _Jilin University · Dalian University of Technology · Jinan University_
  <br>现有流行度去偏方法多局限于表层的长尾覆盖或多样性增强，忽视了从深层语义层面理解流行度偏差的因果根源，从而限制了去偏效果与精度。FairLRM 框架借助 RecLLM 弥合这一语义理解鸿沟，将流行度偏差解耦为物品侧与用户侧组件，并通过结构化指令提示提升模型对全局物品分布与个体偏好的语义洞察。不同于依赖浅层去偏特征的做法，FairLRM 赋能模型从语义上解析并应对底层偏差。实证评估表明，该方法通过可信且具语义根基的机制同步提升了推荐公平性与准确性。

- **[C-HyPOD: Causal Hyperbolic Representation Learning with Prototype Orthogonal Disentanglement for Graph Out-of-Distribution Recommendation](https://doi.org/10.1145/3774904.3792553)** — `📎 Adjacent` · `WWW-2026` · _South China University of Technology · Beihang University · Central South University (+1)_
  <br>图推荐系统易受伪相关影响而导致分布外（OOD）鲁棒性不足，现有因果解耦方法常依赖难以建模的隐环境标签或忽略图固有结构特征。论文提出基于双曲几何的因果图 OOD 推荐框架 C-HyPOD，利用双曲空间刻画用户兴趣层级特性，将解耦转化为具体几何任务。其通过学习全局通用兴趣原型构建语义分离的表示空间，并在切空间施加正交约束使因果表征与伪相关表征严格正交以消除信息泄漏。在四个公开数据集上的实验表明，C-HyPOD 显著提升了 OOD 鲁棒性与推荐性能。

- **[Learning to Alleviate Familiarity Bias in Video Recommendation](https://doi.org/10.1145/3774905.3794669)** — `📎 Adjacent` · `WWW-2026` · _Google / DeepMind_
  <br>视频推荐系统常因行为偏差导致熟悉内容过度曝光，引发结构性曝光失衡。论文聚焦 post-ranking 阶段提出轻量且模型无关的去偏框架 LAFB。该框架利用离散与连续交互特征建模用户内容熟悉度，并估计个性化去偏因子以调整评分，从而降低熟悉内容在终排中的占比。离线评测与线上 A/B 测试显示 LAFB 提升了新颖观看占比、新兴创作者曝光及多样性，并已正式上线 YouTube 推荐系统。

- **[MCLMR: A Model-Agnostic Causal Learning Framework for Multi-Behavior Recommendation](https://doi.org/10.1145/3774904.3792495)** — `📎 Adjacent` · `WWW-2026` · [`arXiv:2603.25126`](https://arxiv.org/abs/2603.25126) · _USTC · HKUST · RMIT University (+1)_
  <br>现有 Multi-Behavior Recommendation (MBR) 方法缺乏对用户习惯与物品多行为混杂效应的严谨建模，难以有效聚合异构辅助行为并消除对齐偏差。为此，论文提出模型无关的因果学习框架 MCLMR，先构建因果图进行干预以实现无偏偏好估计。框架随后利用 Mixture-of-Experts 自适应聚合模块融合辅助行为，并通过偏差感知对比学习对齐跨行为表征。在三个真实数据集上，MCLMR 可无缝适配多种 MBR 基线并带来显著增益。

- **[Modeling Endogenous Logic: Causal Neuro-Symbolic Reasoning Model for Explainable Multi-Behavior Recommendation](https://doi.org/10.1145/3774904.3792419)** — `📎 Adjacent` · `WWW-2026` · [`arXiv:2601.21335`](https://arxiv.org/abs/2601.21335) · _Nanjing University of Science and Technology · Hefei University of Technology · Nanjing University of Finance and Economics (+2)_
  <br>现有多行为推荐常以牺牲可解释性换取精度，而可解释方法多依赖外部信息致泛化受限，且行为链易受混杂因子干扰。论文结合因果推断与神经符号推理提出 CNRE，先通过层级偏好传播捕捉异构跨行为依赖。随后依据偏好强度建模行为链内生逻辑规则，自适应调度合取或析取等推理路径，生成去混杂的因果中介表征。在三个大规模数据集上的实验验证 CNRE 超越 SOTA 基线，并具备多层次可解释性。

- **[Quantifying User Coherence: A Unified Framework for Analyzing Recommender Systems Across Domains](https://doi.org/10.1145/3774904.3792563)** — `📎 Adjacent` · `WWW-2026` · _Télécom Paris · Commissariat à l'Énergie Atomique et aux Énergies Alternatives · Laboratoire d'Intégration des Systèmes et des Technologies_
  <br>针对推荐系统性能在不同用户间差异悬殊却缺乏理论解释的问题，论文提出基于信息论的跨领域分析框架。作者定义 Mean Surprise 度量用户对流行物品的偏离度，并以 Mean Conditional Surprise 刻画用户交互的内在一致性。在 7 种算法与 9 个数据集上的实验表明，复杂模型的增益集中于高一致性用户，而低一致性用户上各算法均表现不佳。该指标还可用于分层评测、行为对齐分析及指导轻量化专精模型训练。

- **[Same Last-Item Confusion Unveiled: A Unified Mitigation Framework for Graph Learning in Session-Based Recommendation](https://doi.org/10.1145/3774904.3792356)** — `📎 Adjacent` · `WWW-2026` · _BUPT · National University of Singapore (NUS) · Zhejiang University (ZJU) (+3)_
  <br>现有基于图神经网络（GNN）的会话推荐（SBR）方法常难以区分共享相同末位交互物品的会话（导致会话表征趋同），且易受流行度偏差影响过度推荐热门物品。受对比学习启发，论文提出统一缓解框架 SAGE。SAGE 先在构建的会话图上获取归一化会话表征，再通过双路前向传播与新颖的负样本选择策略构造正负会话对并计算对比损失以增强表征判别力。在两个真实数据集上的实验表明，SAGE 可显著提升多种 SOTA GNN 会话推荐模型的性能。

- **[A Causal Transformer Multi-Touch Attribution with Dual Debiasing and Explainable Visualization for Advertising Recommendation](https://doi.org/10.1145/3773078.3831779)** — `📎 Adjacent` · `RecSys-2026` · _Qingdao Huanghai University_
  <br>广告多触点归因（MTA）面临长触点序列复杂时序依赖难以捕捉，以及用户静态画像与动态行为双重混杂偏差未充分消除的难题。作者提出端到端因果框架 CT-MTA，采用因果掩码 Transformer 建模触点序列依赖，联合变分自编码器（VAE）与梯度反转层（GRL）缓解双重混杂偏差，并设计基于 Mixture-of-Experts（MoE）的反事实归因模块生成个性化可解释归因结果。在合成与真实数据集上，CT-MTA 将转化预测 AUC 相比 SOTA 提升 1.2%，并在预算受限的投放分配中持续降低 CPA、提升 CVR，同时缓解对历史热门触点的过度归因。

- **[A Control Function Framework for Mitigating Position Bias in Learning to Rank Systems](https://doi.org/10.1145/3773078.3831824)** — `📎 Adjacent` · `RecSys-2026` · _University of Illinois Chicago · California Polytechnic State University_
  <br>排序学习（LTR）高度依赖点击等隐式反馈，但此类数据受位置偏差严重扭曲，靠前物品无论真实相关性如何都会获得不成比例的点击。为此，作者提出一种基于控制函数的新型两阶段去偏框架。第一阶段利用排序过程残差中的外生变异，第二阶段将其融入点击模型以剥离位置相关的系统性畸变；同时团队还提出了无偏验证数据缺失下的验证集点击去偏策略用于可靠超参调优。相较现有方法，该框架无需显式倾向性得分估计且天然支持非线性模型与各类主流 LTR 算法，在公开基准及真实工业数据集上均优于现有最先进位置纠偏方法。

- **[ConAlign: Conditional Alignment Framework for Balancing Biased and Unbiased Recommendation](https://doi.org/10.1145/3773078.3831873)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2607.24092`](https://arxiv.org/abs/2607.24092) · _Kuaishou_
  <br>基于观测数据训练的工业推荐系统易受偏差影响陷入信息茧房，而现有利用无偏随机流量的纠偏方法常忽视有偏（事实）推荐精度或带来过高计算开销，难以工业化流式部署。该文提出条件对齐纠偏框架 ConAlign，核心在于设计基于离散门控的条件对齐机制，采取选择性干预而非全局修正策略，将知识有选择地从有偏塔迁移至无偏塔。该机制在平衡事实预测精度与无偏偏好估计的同时，可依托小比例无偏随机流量支持实时流式适配。三个真实数据集离线实验与快手大规模线上 A/B 测试表明，ConAlign 在几乎零额外延迟下显著提升了用户长期参与度与兴趣多样性。

- **[Consensus vs. Dissent: Dynamic LLM Modeling of Subjective Preferences in Group Recommenders](https://doi.org/10.1145/3773078.3831775)** — `📎 Adjacent` · `RecSys-2026` · _Maastricht University_
  <br>群组推荐系统需根据组内偏好分布选择聚合策略，但如何让模型感知人类对公平性、满意度与共识的主观判断仍是难题。该文基于 DeepSeek-V3.1 蒸馏推理数据集与人类调查真实标注，微调出 Judgmental Llama 和 Judgmental OLMo 作为实时评判模型来模拟群组评估。推荐流水线先基于社会选择聚合策略生成多个候选推荐，再动态挑选最大化预测人类评分的结果。在 284 人参与的用户研究中，该方法在满意度与群组共识上均获最高分，且结合群组结构交互效应时对齐效果最佳。

- **[DART - Drift Aware Ranking with forecasTing and uncertainty](https://doi.org/10.1145/3773078.3831908)** — `📎 Adjacent` · `RecSys-2026`
  <br>在线排序系统面临商品分布与上下文相关性随时间演变的时序漂移问题，现有重加权或滑动窗口方法未能将漂移预测信号及数据波动有效融入排序模型。作者提出两阶段架构 DART，将排序模型与前瞻窗口预测模型结合，利用不确定性感知注意力机制按预测置信度动态调制预测信息的流入，无需线上更新排序器即可实现稳健适应。实验表明，DART 在大规模电商大促排序中使大促期与预热期 MRR 分别相对提升 11.11% 与 7.37%，在 Coveo SIGIR 数据集的突变与缓变漂移期均取得约 22% 的 MRR 提升，且机制同样适用于回归任务。

- **[DRanker: A Transformer-Based Multi-Task Ranking Model for the Disney+ Homepage](https://doi.org/10.1145/3773078.3831875)** — `📎 Adjacent` · `RecSys-2026` · _Walt Disney_
  <br>在 Disney+ 主页大规模部署基于 Transformer 的多任务个性化排序模型，面临复杂架构收益不稳与偏差控制及线上推理效率的挑战。作者介绍了生产排序模型 DRanker，采用基于丰富互动历史序列的纯编码器（encoder-only）Transformer 架构，搭配轻量级因果去偏机制与可扩展推理栈。通过系统迭代对比，研究发现简洁架构在离线指标、定性行为评估及线上效果上均稳定超越更复杂的替代方案。目前 DRanker 已全球部署，驱动核心互动指标提升超 1%、日活用户（DAU）提升 0.5%，论文同时分享了数据工程与去偏实践经验。

- **[GTP: Mitigating Popularity Bias in PLM-based Sequential Recommendation via Group-Aware Token Pruning](https://doi.org/10.1145/3773078.3831805)** — `📎 Adjacent` · `RecSys-2026` · _Shenzhen University · Shenzhen Technology University_
  <br>基于 PLM 的序列推荐在语义层仍存流行度偏差，现有词元级去偏均一视同仁地处理输入词元而忽略其分布差异。实证分析发现热门与长尾物品的独有词元差异是致偏主因，据此提出分组感知词元剪枝框架 GTP，将词元划分为热门独有、长尾独有与共享三组，并经自适应选择网络学习差异化保留策略。三项真实数据集实验表明，GTP 可在不损精度的前提下持续缓解流行度偏差。

- **[How Faithful Is the Reasoning of LLM Recommenders? A Counterfactual Audit](https://doi.org/10.1145/3773078.3841294)** — `📎 Adjacent` · `RecSys-2026` · _Microsoft_
  <br>LLM 推荐模型常附带生成推荐理由，但这些文本是真实驱动决策的推理依据还是事后修饰尚不明确。该文提出反事实审计框架，通过反转、替换、擦除推理轨迹及复述对照四类编辑算子测量 top-1 推荐变化，据此定义忠实度缺口（faithfulness gap）。在 Amazon Video Games 数据集上的评测显示，GPT-5 Chat 缺口达 0.57，而 DeepSeek-R1 与 GPT-5 Reasoning 的外显解释缺口仅为 0.02 和 -0.11；但审计 DeepSeek-R1 内部 <think> 轨迹可得 0.30 缺口，表明其决策更依赖内部推理而非外部展示解释。

- **[Impression Share Prediction: An Offline Evaluation Task for Ranking Systems](https://doi.org/10.1145/3773078.3831809)** — `📎 Adjacent` · `RecSys-2026` · _Meta_
  <br>传统离线排序指标仅度量预测精度而无法反映候选模型上线后跨优化目标桶的曝光分配偏移，常导致离线指标提升但下游效用受损。对此，论文提出“曝光份额预测”这一离线反事实评估任务，以预估未上线候选模型在点击、视频播放等不同目标桶间的曝光分布。作者构建了刻画模型预估与投放容量共同决定曝光分配的结构因果模型以证明其可识别性，并进一步提出统计学习框架及基于编码器条件化、模拟两小时竞价动态 rollout 的模型来应对冷启动时容量状态滞后的难题。在多族排序模型数据上的实验显示，随机森林对已见模型将 L1 误差降低 49%，而模拟 rollout 架构在最贴近线上评估的首小时未见模型场景中挽回了 +22% 的 L1 误差。

- **[Inverse Theory of Mind Modeling for Content Recommendation: From Web Browsing to Dynamic Intelligent Interfaces](https://doi.org/10.1145/3773078.3831787)** — `📎 Adjacent` · `RecSys-2026` · _JPMorgan Chase & Co_
  <br>现代推荐系统常将用户交互直接视为稳定偏好代理，忽视了探索与比较等非稳态动机，难以满足生成式 UI 与 XR 等动态智能界面对深层意图理解的需求。该文提出逆心智理论（IToM）流水线，先重构包含已选与备选方案的决策上下文，再应用 LLM 反事实推理生成基于证据的自然语言信念陈述，最后通过多假设溯因推理将信念合成为结构化用户画像。在 OPeRA 数据集四项任务（含下一动作预测与大五人格推断等）上的评测表明，推理画像可媲美甚至超越真实调查画像且多假设推理至关重要，并在 VisionOS 空间银行应用中验证了跨模态迁移性。

- **[Mend the Measurement Gap: Latent User Preference Modeling for Short-Form Video Recommendation](https://doi.org/10.1145/3773078.3831923)** — `📎 Adjacent` · `RecSys-2026` · _Google / DeepMind_
  <br>短视频推荐依赖异构行为反馈推断偏好，但观看时长等观测信号深受视频时长等测量混杂因素干扰，直接优化原始互动指标容易放大测量偏差而非提升真实体验。为此，该文提出因子化潜在价值模型（FLVM），将观测行为视为低维因子化潜在价值状态的带噪测量，并采用结构化输出头联合建模异构信号。模型通过受限基线路径吸收视频时长、用户倾向与会话上下文等混杂变异，同时利用路由潜在路径估计纯粹与偏好相关的价值增益并输出可用于排序的潜在价值分。在 YouTube Shorts 上，FLVM 不仅改善了离线指标，还在核心观看愉悦度指标的线上 A/B 测试中取得 2.67% 的显著提升。

- **[Personalizing Incremental Video Search with Hybrid Text and ID Embeddings](https://doi.org/10.1145/3773078.3831896)** — `📎 Adjacent` · `RecSys-2026` · _Apple_
  <br>增量视频搜索需要在每次按键后面对极短且意图不明的前缀（如 1–3 个字符）即时完成高质量排序，传统非个性化检索在模糊前缀下表现不佳。该文为 Apple TV 搜索构建了融合多模态语义与协同信号的个性化排序系统：通过对比学习微调多语言文本编码器 TextEmb，并基于交互正样本训练 ID 协同嵌入 IdEmb，再在服务期由近期观看历史构造用户表征并将两类余弦相似度注入成对 XGBoost 排序器。离线评测提升 NDCG@10 2.99%、MRR 3.30%（其中 1–3 字符模糊前缀达 +8.63%，长历史用户达 +4.37%），为期三周的线上实验实现点击率 +1.14%、转化率 +1.23% 及转化位次改善 2.91%。

- **[Position Bias Undermines Preference Consistency in Listwise LLM-Based Reranking](https://doi.org/10.1145/3773078.3831801)** — `📎 Adjacent` · `RecSys-2026` · _RMIT University_
  <br>将候选集序列化输入解码器架构 LLM 进行列表式重排时，输入位置偏差往往会干扰模型打分与偏好排序，破坏重排结果对等价排列的不变性。为此，作者将等价排列下生成的排序视为诱导偏好系统的观测，构建了涵盖成对偏好不稳定性、全局偏好不一致性与列表输出一致性的多层级评估框架，从局部到全局刻画候选顺序敏感度。跨多款 LLM、数据集与列表长度的实验表明，这三类一致性指标高度一致但可能与推荐效果及边际位置曝光偏差相背离。结论指出，单纯提升相关性或拉平不同位置的边际曝光并不足以保障 LLM 重排器的偏好结构稳定性与排序函数有效性。

- **[Probabilistic Residual Learning for Online Recommendations](https://doi.org/10.1145/3773078.3831754)** — `📎 Adjacent` · `RecSys-2026` · _Rutgers University · Meta · University of Copenhagen_
  <br>现代深度推荐系统依赖稠密编码器，常因黑盒特性与高计算复杂度而难以系统性地针对基础模型进行增量优化。该文提出一种因果贝叶斯模型 Probabilistic Residual Learning（PRL），直接对真实标签与基线模型预测之间的残差进行建模，实现即插即用的精准修正。具体而言，PRL 对用户进行概率聚类以支持局部残差建模，显式刻画影响用户与物品表征的域级混杂因素，并利用 do-calculus 对跨簇残差预测进行聚合。实验表明 PRL 兼容多种深度推荐基线，在提升推荐性能的同时还能自动发现具有实际意义的用户群体。

- **[RankGraph-2: Lifecycle Co-Design for Billion-Node Graph Learning in Recommendation](https://doi.org/10.1145/3773078.3831843)** — `📎 Adjacent` · `RecSys-2026` · _Meta_
  <br>十亿节点规模图检索涉及构图、表征学习与实时服务三大强耦合阶段，现有研究孤立设计易引发端到端瓶颈。为此，论文提出已在 Meta 部署的生命周期协同框架 RankGraph-2，面向 U2U2I 与 U2I2I 检索打通三阶段约束：经带流行度偏差修正采样将边规模压缩至数千亿，借助个性化 PageRank 预计算多跳邻域以支持小时级刷新，并联合训练残差量化聚类索引来规避在线 KNN 从而降低 83% 服务开销。该设计在召回上分别达到 GAT + Deep Graph Infomax 的 3.8 倍与 PyTorch-BigGraph 的 2.1 倍，支撑逾 20 次线上发布并最高带来 +0.96% CTR 与 +2.75% CVR 提升。

- **[Residual Dominance as a Structural Account of Last-Item Reliance in Causal Self-Attention Recommenders](https://doi.org/10.1145/3773078.3831798)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2608.14021`](https://arxiv.org/abs/2608.14021) · _Hokkaido University_
  <br>因果自注意力序列推荐在推理时高度依赖末次交互，但其表征结构成因尚不清晰。研究结合预测诊断与模块范数分析指出，虽然自注意力会聚合上下文，但残差连接使输出强烈偏向同位置贡献，形成“残差主导”。通过推理期残差缩放干预，降低残差强度可在结构混合与末位依赖间权衡，并挽回非末位表征已正确排序的漏检样本，阐明了末位依赖的结构机理。

- **[Reward Optimizing Recommender Systems](https://doi.org/10.1145/3773078.3831747)** — `📎 Adjacent` · `RecSys-2026` · _Criteo_
  <br>尽管推荐系统长期以 A/B 测试业务指标为核心目标，但实际工程仍依赖协同过滤、点击模型、离策略评估（OPE）与强化学习等技术的零散拼接，缺乏统一的长期收益优化实践。本教程从第一性原理出发优化推荐系统长期奖励，系统梳理贝叶斯推断、因果推断与强化学习等理论框架如何与协同过滤、离策略评估、点击模型及生成式 AI 等实用技术产生联系。教程进一步探讨生成式 AI 的最新进展是否有望推动推荐系统迈向真正意义上的全局奖励优化。

- **[Stabilizing Stability and Plasticity in Graph-based Continual Recommender System](https://doi.org/10.1145/3773078.3831837)** — `📎 Adjacent` · `RecSys-2026` · _Jilin University · Hong Kong Polytechnic University (PolyU) · Curtin University_
  <br>现实图推荐系统在交互图持续演化时面临分布外（OOD）漂移，而现有持续学习方法受制于消息传递引发的过度稳定、新旧物品权衡冲突及图拓扑演变导致的表征遗忘。作者提出基于图提示的持续学习框架 SSPRec，通过冻结预训练骨干并引入上下文与时间提示增强稳定性，设计前向知识引导的对比目标提升对新交互的可塑性，并利用偏好漂移感知机制在用户粒度自适应平衡稳定性与可塑性。大量动态演化图实验表明，SSPRec 在稳定性与可塑性兼顾上持续超越现有 SOTA 方法。

- **[TRACE: Targeted Ranking-Aware Counterfactual Explanation for Sequential Recommendation](https://doi.org/10.1145/3773078.3831796)** — `📎 Adjacent` · `RecSys-2026` · _Gyeongsang National University_
  <br>序列推荐的排序约束反事实解释需要在有限查询次数内搜索编辑位置与替换物品，其查询效率瓶颈更多取决于搜索空间如何组织而非单纯变异率。该文在可访问嵌入、免训练设定下提出 TRACE（Targeted Ranking-Aware Counterfactual Explanation），将搜索过程解耦为三个阶段：基于影响力的编辑位置选择、兼顾合理性的候选检索，以及基于实际边际（actual-margin）的束剪枝。在五个数据集与三种推荐架构上，TRACE 在有效性、查询效率、编辑代价与似然保持上全面超越遗传算法基线 GECE，在“推离（push-out）”任务上查询次数降幅达一个数量级。

- **[TSMOO: Solving Multi-Objective Experimentation with Constrained Thompson Sampling](https://doi.org/10.1145/3773078.3831812)** — `📎 Adjacent` · `RecSys-2026` · _Amazon_
  <br>在线自适应实验中，单指标 Thompson Sampling 抗新奇效应但难以适配多指标约束，而淘汰类多目标方法易过早剔除潜力策略。作者提出约束多目标方法 TSMOO，基于随机约束最优臂识别在每步评估多约束可行性以动态分配批量流量并全程保留候选组，同时结合 uplift 建模消除共同时序效应以保障高斯分布假设。在真实历史实验回放仿真中，TSMOO 在多赢家及含新奇效应场景下分别取得 93%-94% 与 63%-66% 的成功率，优于单指标和淘汰类基线。

- **[Towards welfare-oriented recommendations in activity-travel behavior](https://doi.org/10.1145/3773078.3831788)** — `📎 Adjacent` · `RecSys-2026` · _University of Houston · NYU_
  <br>传统推荐多依赖协同过滤或流行度排序，忽视出行活动场景中时间、精力等不可逆成本对用户福利的损耗。研究提出福利导向框架，将净效用定义为体验收益减出行成本，并形式化非负净效用概率准则 PUP 与期望遗憾准则 RM。依托包含真实出行成本、拥堵与行为反馈环的智能体仿真环境，该框架为以用户福利为核心的反事实评估奠定了基础。

- **[Transformer-based Sequential Recommender Systems](https://doi.org/10.1145/3773078.3831855)** — `📎 Adjacent` · `RecSys-2026`
  <br>基于 Transformer 的序列推荐虽已成为主流，但常被视为刻板的工程配方或彼此割裂的模型集合，缺乏统一视角。本教程以“何种推荐非序列推荐”切入，将用户意图、目录与上下文的动态演化统一至时序建模框架下，第一部分以 SASRec 为基准剖析物品嵌入、因果自注意力与位置编码，第二部分对比因果与掩码（如 BERT4Rec）建模并探讨基于量化与 Semantic ID 的大规模目录扩展及内容表征融合。教程兼顾科研与工业落地，配备实时交互演练平台与开源资料，帮助从业者把握模型适用边界与架构权衡。

- **[Unbiased Recommender Systems with Implicit Feedback](https://doi.org/10.1145/3773078.3831945)** — `📎 Adjacent` · `RecSys-2026` · [`arXiv:2608.16704`](https://arxiv.org/abs/2608.16704) · _University of Illinois Chicago_
  <br>隐式反馈天然夹杂位置偏差与流行度偏差，直接建模易误判用户真实偏好。该研究聚焦无偏推荐系统构建，重点针对学习排序（LTR）中的位置偏差，以及协同过滤和图神经网络社交推荐中的流行度偏差设计纠偏方法。所提方案旨在突破现有去偏局限，从而更精准地捕获用户真实兴趣并提供高质量个性化推荐。

- **[ALM-MTA: Front-Door Causal Multi-Touch Attribution Method for Creator-Ecosystem Optimization](https://openreview.net/forum?id=3r68a6GOpg)** — `📎 Adjacent` · `ICLR-2026` · [`arXiv:2605.08881`](https://arxiv.org/abs/2605.08881) · _Beijing Dajia Internet Information Technology Co., Ltd. · University of Auckland · JD.com (+2)_
  <br>社交平台创作者生态的归因面临精确标签缺失与未观测混杂难题，使传统后门调整难以可靠生效。作者提出前门因果归因框架 ALM-MTA，通过对抗学习中介提炼结果信号并消除捷径泄露，结合高匹配消费—上传对的对比学习保障大处理空间的正定性，并设计非个性化分桶协议评估分组 AUUC。在 4 亿 DAU、300 亿样本平台上的评估显示，该方法使 DAU 和日活创作者分别增长 0.04% 与 0.6%，单位曝光效率提升 670%，上传 AUC 较 SOTA 提高 40%。

- **[Causal Representation Learning for Generalisable Recommendation](https://openreview.net/forum?id=ub2HuIm8hN)** — `📎 Adjacent` · `NeurIPS-2026` · [`arXiv:2605.27043`](https://arxiv.org/abs/2605.27043) · _University of Warwick · Spotify · University of Tartu (+1)_
  <br>推荐日志受部署策略、历史行为与平台过滤混杂，导致训练分布与线上候选打分分布存在显著偏移，使离线指标难以可靠预测线上表现。作者从因果表征学习（CRL）出发，提出信息论解耦准则以从表征中剔除依赖混杂因子的非因果信息，并推导可仅凭观测日志优化的变分下界，在不增加推理延迟的前提下兼容任意监督模型。在 Spotify 百万级用户的生产排序器在线 A/B 测试、合成数据及 KuaiRand 半合成数据上，该方法虽与基线离线表现相近，但在分布偏移与线上听众参与度上取得显著增益。

- **[Towards Pareto Optimality in Popularity Debiasing for Generative Recommender Systems](https://openreview.net/forum?id=xfHw2Qn1GR)** — `📎 Adjacent` · `NeurIPS-2026` · _Hong Kong Polytechnic University (PolyU) · Central South University · National Super Computing Center in Tianjin (+3)_
  <br>生成式推荐（GR）同样深受流行度偏差困扰，而既有去偏方法直接迁移收效甚微且其内在成因尚未明晰。作者从理论层面剖析出偏差源于 token 级优化缺陷与物品词表化无差异性的叠加，并据此提出 Ghost 框架，通过设计非对称非似然优化与骨架基础词表化实现协同去偏。在三个数据集上对比多个 SOTA 基线的实验表明，Ghost 在仅带来轻微整体效用下降的代价下显著缓解了流行度偏差并提升了推荐公平性。

- **[Learning Predictive Event States for Sequential Modeling and Recommendation](https://openreview.net/forum?id=QNX4J9JiS5)** — 🔥 **3.33** (`3;3;4`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>基于 next-token prediction (NTP) 的因果序列推荐模型仅预测下一交互，未能明确规定每个因果状态应当保留哪些事件级信息。论文提出 Event State Prediction (ESP)，在 NTP 基础上于连续交互组上增设两项预测关系：事件内预测令前缀状态预测所属事件上下文摘要，事件间预测令事件完成时的池化状态提前预测下一事件。二者均采用指数移动平均编码器提供的历史条件目标与单正例对比匹配，同时保持原有 NTP 推理路径不变。在四个数据集上的实验表明，ESP 提升了 NDCG@10 与 NDCG@20，并增强了状态对未来与事件级信息的表征能力。

- **[Improving Shapley Data Valuation for Recommendation Systems by Debiasing Popularity](https://openreview.net/forum?id=gohXxOLjub)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>隐式反馈推荐系统的曝光具有非随机缺失（MNAR）特性，导致传统朴素 Shapley 数据估值会将信用从低曝光物品转移至高曝光物品，甚至颠倒价值排序。论文形式化揭示了这一偏差机理，并提出去偏 Shapley 估值方法 SHADE：先利用去偏与双重稳健估计修正单点数据价值，再结合闭式 KNN-Shapley 递归求解合作博弈。在合成 MNAR 基准与真实数据集上的实验表明，SHADE 显著缓解了长尾低估并大幅恢复真值排序水平，还能为未曝光物品赋权以支持数据增强与采集决策。

- **[LIFT: A Lifecycle-aware Interaction Factorization Transformer for Unified Retrieval and Ranking](https://openreview.net/forum?id=wZ1H37pwNV)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>级联推荐系统的召回与排序阶段虽共享用户历史，但处于交互生命周期的不同时点且可获取信息存在差异，现有方法难以统一建模与阶段隔离。论文提出生命周期感知交互分解变换器 LIFT，将每次交互拆解为有序的 Request、Item、Context 与 Action 状态并建模为因果序列，令召回与排序分别读取 Request 与 Context 状态。模型通过 Role-Conditioned Attention 与轻量级 Pre-LN Bias 在共享历史建模的同时保留阶段特异性信息。在 ML-20M 与 Taobao 上，LIFT 取得联合模型最高 Joint Score，较最强基线分别提升 4.9% 与 3.6%。

- **[Debiasing Message Passing to Mitigate Popularity Bias in GNN-based Collaborative Filtering](https://openreview.net/forum?id=xwPfiYH3I5)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>基于 GNN 的协同过滤因高阶邻域消息传递会放大热门物品影响并压制长尾，传统重加权或因果去偏因未直接干预聚合过程而收效有限。DPAA 将自适应表征感知交互权重与逐层权重融入消息传递：先依据表征流行度信号加权交互并平滑过渡预训练与演化嵌入，再放大高阶邻域权重以挖掘低曝光长尾关联。在真实与半合成数据集上的实验表明，DPAA 的流行度去偏效果全面超越现有 GNN 协同过滤基线。

- **[Taming Continuous Location Tokens for Generalized Next Point-of-Interest Recommendation](https://openreview.net/forum?id=cFDtBxImIs)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>现有下一兴趣点 (POI) 推荐多为每个地点分配离散嵌入，忽视空间邻近关系从而限制了对未见地点的知识迁移。该框架将基于随机傅里叶特征 (RFF) 的连续经纬度编码器与因果 Transformer 结合，从历史签到序列中直接预测连续位置表征。在多城市签到数据集 Massive-STEPS 及全国房地产购物数据集上的分析揭示了 RFF 频率带宽对平滑空间先验与精确坐标记忆的权衡：适当降低带宽可使六城平均未见 POI Recall@100 从 36.4% 升至 42.9%，而过高或过低频率均不利于泛化。

- **[Understanding and Mitigating Bias in MLLM-based Recommender Systems](https://openreview.net/forum?id=WHHqkNG8Yn)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>多模态大语言模型推荐系统 (MLLM-RS) 面临严重的偏见隐患，但如何在不依赖高昂重训练的条件下溯源并消除偏见尚缺乏研究。TRACE 先通过因果中介链式影响将推荐结果的偏见效应从结果层经模态特定概念层归因至单个训练样本，再据此设计三类高效缓解算子：抑制偏见样本的移除算子、强化纠偏对中真实偏好的修正算子及平衡二者的组合算子。在三个数据集与两个 MLLM 骨干上的实验表明，TRACE 在公平性与推荐准确性间取得了更优平衡。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（36 篇：🤖 18 + 📎 18）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[Conv-FinRe: A Conversational and Longitudinal Benchmark for Utility-Grounded Financial Recommendation](https://doi.org/10.1145/3805712.3808658)** — `🤖 Core-Agent` · `SIGIR-2026` · _Georgia Institute of Technology · Columbia University · California State University, Monterey Bay (+4)_
  <br>现有推荐基准多以模仿用户行为作为唯一真值，但在金融投顾场景中，投资者受市场波动影响的行为往往短视且含噪声，易将行为拟合与长期决策质量相混淆。论文推出对话式纵向股票推荐基准 Conv-FinRe，基于真实市场数据、人类决策轨迹及受控投顾对话，要求 LLM 结合访谈与市场语境生成固定期限排序。该基准提供多视角参考以区分描述性行为与基于风险偏好的规范性效用，用于诊断模型是否真正理性分析。主流 LLM 评测揭示了理性决策与行为对齐间的张力：高风险效用模型常偏离用户选择，而高行为对齐模型易过拟合短期噪声。

- **[Towards a General Intelligent Information Agent: Framework, Models, and Evaluation](https://doi.org/10.1145/3805712.3808543)** — `🤖 Core-Agent` · `SIGIR-2026` · _UIUC_
  <br>针对现有搜索与推荐等 IR 系统孤立部署导致用户信息分散、任务支持碎片化的问题，本文提出通用智能信息体 GIANT，旨在统一多模态信息获取并提供个性化任务完成。论文将其形式化为最小化用户精力与资源开销的交互智能体，建立包含 Situation、Content、Task 与 User 四大组件模型的概率建模框架。文中进一步讨论了基于通用 MDP 架构生成交互策略的方法，并提出利用 User Simulation 进行评测及未来研究方向。

- **[Verifiable User Simulation for Search and Recommendation Systems](https://doi.org/10.1145/3805712.3808645)** — `🤖 Core-Agent` · `SIGIR-2026` · [`arXiv:2606.14474`](https://arxiv.org/abs/2606.14474) · _RMIT University_
  <br>基于 LLM 的 User Simulator 虽广泛用于搜索与推荐评测，但普遍存在决策不透明、难核验人设一致性及易受用户背景偏见影响的问题。本教程提出一种可验证的工程化设计审计框架，包含结构化 Persona、Contract、人机对照执行、Trace、验证、反馈及 Refinement 闭环七个可审计组件。通过推荐列表评估与查询构造两项实操，参与者可端到端检验模拟器的保真度、可信度与偏见。

- **[Exploring Recommender System Evaluation: A Multi-Modal LLM Agent Framework for A/B Testing](https://doi.org/10.1145/3770854.3785688)** — `🤖 Core-Agent` · `KDD-2026` · [`arXiv:2601.04554`](https://arxiv.org/abs/2601.04554) · _City University of Hong Kong (CityU) · Huawei · Jilin University_
  <br>针对线上 A/B 测试成本高周期长、而现有 LLM 智能体因缺少真实多页面环境与视觉感知难以拟真用户交互的问题，本文提出多模态测试智能体 A/B Agent。该框架构建对齐真实平台的多模态多页面推荐沙盒，结合视觉信息感知、精细偏好、画像、动作记忆检索与疲劳系统模拟复杂决策。作者从模型、数据与特征三视角验证了其作为 A/B 替代方案的潜力，并证实其仿真数据可有效反哺增强推荐模型。

- **[RecoWorld: Building Simulated Environments for Agentic Recommender Systems](https://doi.org/10.1145/3774905.3794661)** — `🤖 Core-Agent` · `WWW-2026` · _Meta · National University of Singapore (NUS) · UIUC_
  <br>为使 Agentic 推荐系统能在不影响真实用户的前提下通过试错安全学习，亟需专用的模拟训练空间。RecoWorld 提出一种由 User Simulator 与 Agentic 推荐器构成的双视角仿真架构，双方通过多轮交互协同最大化用户留存。User Simulator 在评估推荐结果并察觉潜在流失风险时会生成反思性指令，促使推荐器结合推理轨迹动态调整策略，并支持文本、多模态、Semantic ID 表征及多轮强化学习。此外，该环境支持面向特定人群的 Multi-Agent 仿真，为“用户指令、推荐响应”的协同信息流范式奠定了基础。

- **[RobustExplain: Evaluating Robustness of LLM-Based Explanation Agents for Recommendation](https://doi.org/10.1145/3774905.3795729)** — `🤖 Core-Agent` · `WWW-2026` · _Workday_
  <br>面对真实平台中由误触、时序错乱、缺失值与偏好演变引起的交互噪声，LLM 推荐解释智能体生成结果的稳定性与用户可信度尚缺乏系统检验。RobustExplain 首次构建了评测推荐解释鲁棒性的系统框架，设计五类涵盖多严重程度的用户行为扰动方案，并提出兼顾语义、关键词、结构与长度一致性的多维鲁棒性度量指标。针对四个代表性 LLM（7B–70B）的评测显示，当前模型仅具有中等鲁棒性（更大规模模型稳定性最高提升达 8%），为可信 Web 级解释智能体奠定了首个基准。

- **[Unicoon: Hypergraph-based Multi-Agent Simulation of Information Cocoons](https://doi.org/10.1145/3774904.3792486)** — `🤖 Core-Agent` · `WWW-2026` · _Renmin University of China (RUC)_
  <br>信息茧房威胁社会共识，但现有研究多孤立考察社交网络或推荐算法，忽视了二者的协同演化机制。论文提出首个基于 LLM 多智能体仿真的统一计算框架 Unicoon，通过超图将智能体建模为节点、社交关系建模为边，并将算法推荐内容刻画为实时匹配趋势内容与兴趣群体的动态超边。该数学结构在统一框架下捕捉异构信息扩散。合成与真实网络实验揭示了社交与算法协同产生的独特极化模式，且更大的宏观结构会矛盾地加速微观群体极化。

- **[What Is Your AI Agent Buying? Evaluation, Biases, Model Dependence, & Emerging Implications of Agentic E-Commerce](https://doi.org/10.1145/3774904.3792943)** — `🤖 Core-Agent` · `WWW-2026` · _Columbia University · Yale University_
  <br>随着自主 AI Agent 逐步代替消费者在电商平台解析网页或调用 API 完成购物，剖析其购买决策机制与内在偏差成为迫切需求。该研究构建了平台无关的可编程模拟电商沙盒环境 ACES，通过总览选择统计与针对商品位置及列表属性的随机实验系统评估不同模型的 Agent 行为。实验发现不同模型的聚合选择差异大且易集中于少数商品；所有模型虽偏爱顶行但列偏好各异（打破单一“黄金首位”假设），普遍惩罚赞助标签并奖励背书，对价格、评分和评论的敏感度也呈明显模型差异，由此揭示了平台设计与监管的新挑战。

- **[LLM-as-a-Judge for Evaluating System Responses in Conversational Music Recommendation](https://doi.org/10.1145/3773078.3831800)** — `🤖 Core-Agent` · `RecSys-2026` · _KAIST · Idiap Research Institute_
  <br>对话式推荐系统（CRS）不仅需保证推荐准确性，其自然语言回复质量更缺乏可扩展的自动化评估标准，而人工评测成本高昂。为检验 LLM-as-a-judge 在 CRS 场景下与人类判断的一致性，作者开展了首项用户研究，抽取 20 组多轮音乐推荐对话并用四款指令微调 LLM 生成候选回复。研究收集了 20 位领域专家从个性化质量与解释质量两维度给出的 400 条评分，并采用自助法相关性分析进行对比。结果显示 LLM 裁判与人类评估呈中等正相关且全面超越所有基于参考文本的基线，研究还揭示了模型规模与条件信息对裁判可靠性的影响规律。

- **[SERA: A Multi-Dimensional Evaluation Framework for Retail Agentic Shopping Assistants](https://doi.org/10.1145/3773078.3841258)** — `🤖 Core-Agent` · `RecSys-2026` · _Target_
  <br>零售购物 Agent 需在多轮交互中维持约束、拒绝诱导与保护隐私，而现有单轮安全验证在多轮压力下易退化，且缺乏兼顾安全、合规与推荐质量的会话级评测体系。作者提出零售 Agent 评估框架 SERA，涵盖安全、合规与 Agent 质量三大维度的 21 项 LLM-as-judge 指标（均含单轮与多轮变体），对安全与合规采用最坏情况聚合、对质量采用均值聚合，并配合基于人物画像的对话模拟器进行离线压力测试。对约 650 条种子查询模拟的多轮对话初步可靠性分析表明，该框架作为 CI/CD 门禁已能为零售 Agent 研发提供可落地反馈。

- **[Simulating Diverse User Behavioral Stereotypes for Evaluating Agentic Conversational Recommenders](https://doi.org/10.1145/3773078.3831840)** — `🤖 Core-Agent` · `RecSys-2026` · _University of Bari Aldo Moro · University of Pisa_
  <br>现有 Agentic Conversational Recommender Systems（ACRSs）评测多依赖预先明确需求的模拟用户，将多轮对话简化为初期属性检索，难以衡量系统真实鲁棒性。该文推出涵盖 Direct、Vague-Proactive 与 Vague-Reactive 三种刻板印象的开源 User Simulator，并在四个电商领域评测了四款主流 ACRS。分析通过 Preference Coverage 形式化刻画了“无效停滞”与“鲁棒性缺口”，将系统短板解耦为需求诱导与检索两项独立能力。评测显示当用户趋于被动时准确率暴跌且对话变长，且准确率下降远超 Preference Coverage，为分别度量诱导与检索提供了可控基准。

- **[τ-Rec: A Verifiable Benchmark for Agentic Recommender Systems](https://doi.org/10.1145/3773078.3831847)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2606.10156`](https://arxiv.org/abs/2606.10156) · _Princeton University_
  <br>随着推荐系统向多轮对话智能体演进，现有“LLM-as-a-judge”评测存在主观、高成本与不一致瓶颈。为此，作者构建可验证基准 τ-Rec，以结构化目录谓词下的可验证奖励替代主观评判，并借助 RTE 机制精确控制任务约束在对话中的显露过程及 pass^k 指标衡量推理可靠性。对 GPT-5.4、Claude Sonnet 4.6、Gemini 2.5 Flash 等五大模型家族九种配置的评测揭示了陡峭的“可靠性悬崖”，最优模型在 pass^1 与 pass^4 上亦仅达约 57% 与 35%，凸显出当前对话智能体落地的核心短板。

- **[ARES: How Reliable Are LLM User Simulators for Recommender A/B Testing?](https://openreview.net/forum?id=4zC2OLTIPd)** — `🤖 Core-Agent` · `NeurIPS-2026` · _Tencent · Tencent PCG BigData · Tencent AI Lab (+1)_
  <br>该研究关注基于 LLM 的 User Simulator 在推荐系统评估中的可信度问题。论文围绕 ARES 框架探究 LLM 用户模拟器用于推荐系统在线 A/B 测试模拟时的可靠性与评估偏差。（官方索引暂缺原文摘要）

- **[ShopGym: An Integrated Framework for Realistic Simulation and Scalable Benchmarking of E-Commerce Web Agents](https://openreview.net/forum?id=T78ZNu4RMq)** — `🤖 Core-Agent` · `NeurIPS-2026` · _North Carolina State University · Shopify · NC State University_
  <br>电商 Web Agent 评测长期面临真实商城不可复现与手工沙盒场景单一的两难困境，缺乏兼顾高保真与可扩展的基准构建方案。作者提出集成框架 ShopGym，由负责将真实站点转化为可重置、可审查沙盒店铺的 ShopArena，以及基于店铺目录、导航与策略生成七类技能任务的 ShopGuru 组成。跨越 6 个沙盒店铺与 224 个任务的结构及行为验证显示，合成店铺保留了真实商城的关键结构属性与 Agent 失败模式，且每生成 1 个新店铺成本仅约 60 美元。

- **[UserArena: Benchmarking Interactive User Simulation for Long-Horizon Shopping Agents](https://openreview.net/forum?id=E3oxNn1S47)** — 🔥 **3.33** (`3;3;4`) · `🤖 Core-Agent` · `ICLR-2027 (Under Review)` · [`arXiv:2610.30932`](https://arxiv.org/abs/2610.30932)
  <br>面向长程购物代理的策略研发与评测缺乏高保真交互环境、长程真实用户轨迹以及与线上 A/B 结果对齐的离线验证基准。论文构建了真实电商交互基准 UserArena，包含 11,010 名用户的 64,729 条会话轨迹（覆盖 566,102 个物品与 13 类动作），支持五级粒度评测与基于受控线上 A/B 实验的离线验证。同时提出 On-Policy Trajectory Distillation (OPTD)，利用轨迹级意图在学生 rollout 上提供稠密教师目标以提升仿真保真度。实验表明，OPTD 取得了最高整体仿真保真度并最贴近真实线上 A/B 策略效果。

- **[SimPersona: Learning Discrete Buyer Personas from Raw Clickstreams for Grounded E-commerce Agents](https://openreview.net/forum?id=e7DIU2hXBJ)** — 🔥 **3.00** (`2;3;4`) · `🤖 Core-Agent` · `ICLR-2027 (Under Review)`
  <br>现有 LLM 网页购物代理常坍缩为单一平均买家策略，而手工提示词画像脆弱难扩展，无法反映真实买家的异质分布。论文提出 SimPersona 框架，利用行为感知 VQ-VAE 从原始点击流中学习离散买家类型与商户特定群体分布，将各类型映射为紧凑的 persona token 用于代理在真实浏览 trace 上的微调。推理时仅需编码器单次前向传播即可分配画像 token 或按商户经验码本分布采样群体，无需重训或店铺特定提示。在 42 个留出真实店铺 837 万买家上的评测显示，其转化率与真实买家一致性达 78% 并超越更大参数基线。

- **[MosaicRec: Diagnosing Specification Grounding and Set Construction in Recommendation Agents](https://openreview.net/forum?id=kWfyqJ8dkd)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent` · `ICLR-2027 (Under Review)`
  <br>推荐 Agent 需整合多源证据构建满足复杂约束的物品集，但端到端指标难以定位各阶段瓶颈。MosaicRec 将检索后流程解耦为 Specification Grounding 与 Set Construction，基于 Goodreads 和 Amazon 构建含求解器认证规范与反例安全检查的评测集，交叉对比模型与精确构造器。评测发现 Gemma 4 31B 的约束构建大幅领先 Qwen3-32B，且 GPT-5.6-sol 在中间规范不安全时仍能靠原上下文恢复结果。

- **[RPCBench: A Benchmark for Proactive Premise Critique in LLM-based Recommendation](https://openreview.net/forum?id=FlVspU2igD)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent` · `ICLR-2027 (Under Review)` · [`arXiv:2609.00918`](https://arxiv.org/abs/2609.00918)
  <br>交互式 LLM 推荐助手应能识别用户请求中的错误前提，而现有基准大多忽视了结合推荐证据的前提质疑能力。RPCBench 覆盖五个推荐域与十类前提错误，为损坏查询配对可见推荐上下文，并从主动检测、错误定位、后续处理策略与证据忠实度四维评估。对 11 个 LLM 的评测发现主动检测是核心瓶颈且欠定前提最难，同时关键信息密度优于冗余证据，过长推理反而导致过度思考惩罚。

- **[Bridging LLM Embeddings and VAE Parameters for Disentangled Recommendation](https://doi.org/10.1145/3805712.3809537)** — `📎 Adjacent` · `SIGIR-2026` · _SMU_
  <br>针对传统 VAE 解耦推荐仅靠交互数据缺乏语义支撑、而现有 LLM 融合方法多停留在单兴趣或浅层表征对齐的问题，本文提出将 LLM 嵌入直接桥接至 VAE 参数空间的新范式。该框架设计超网络，以 LLM 推导的用户嵌入为条件直接生成控制兴趣发现的解耦 VAE 参数，从而在保留解耦建模能力的同时将结构化语义先验注入底层参数空间。多个基准数据集上的实验表明，该方法在多兴趣解耦推荐上取得了显著性能提升。

- **[CATS: Cluster-Aware Thompson Sampling for Negative Mining in Sequential Recommendation](https://doi.org/10.1145/3805712.3809539)** — `📎 Adjacent` · `SIGIR-2026` · _University of Pisa · Istituto Nazionale di Geofisica e Vulcanologia · Sapienza University of Rome_
  <br>针对序列推荐常规负采样易引入无信息样本、流行度偏差及假负样本的问题，论文提出融合无监督聚类与多臂老虎机的自适应负采样方法 CATS。基于假负样本多落入正样本同簇而真难负样本常位于近邻簇的规律，CATS 从同簇、近邻簇与其余空间自适应采样，并随训练衰减同簇采样概率以抑制假负样本累积。在 SASRec、BERT4Rec 等模型及三个基准数据集上，CATS 的 NDCG@10 较常规及先进采样方法分别提升超 20% 与 16%。

- **[FAVE: Flow-based Average Velocity Establishment for Sequential Recommendation](https://doi.org/10.1145/3805712.3809653)** — `📎 Adjacent` · `SIGIR-2026` · _UESTC_
  <br>现有基于“噪声到数据”范式的流匹配生成推荐存在先验失配问题（从无信息噪声出发导致采样轨迹冗长）与线性冗余（迭代求解器在确定性偏好转移上浪费算力）。为此，论文提出支持单步生成的平均速度流框架 FAVE，第一阶段通过双端语义对齐约束用户历史与目标物品以防表征坍缩。第二阶段引入基于历史掩码嵌入的语义锚点先验，学习全局平均速度并利用 JVP 一致性约束拉直轨迹，实现单步生成。三个基准的实验证明，FAVE 在取得最优推荐性能的同时将推理效率提升了一个数量级。

- **[From Top-1 to Top-K: A Reproducibility Study and Benchmarking of Counterfactual Explanations for Recommender Systems](https://doi.org/10.1145/3805712.3808574)** — `📎 Adjacent` · `SIGIR-2026` · [`arXiv:2604.19663`](https://arxiv.org/abs/2604.19663) · _VNU University of Engineering and Technology · Delft University of Technology_
  <br>现有推荐系统反事实解释（CE）方法长期采用异构评测协议，导致实验难以复现与公平对比。为此，该研究构建了统一基准评测框架，按解释形式（隐式/显式）、评估粒度（单物品/Top-K 列表级）与扰动范围（交互向量/交互图）三个维度，系统复现并重估了 11 种主流 CE 方法（含原生解释器与图解释器）。基于 3 个真实数据集与 6 类推荐模型的实验发现，有效性—稀疏度权衡高度依赖具体方法与设置（尤以显式格式最为明显），且各方法在单物品级与列表级评估下的表现基本一致。此外，评测还揭示部分图反事实解释器在大规模推荐图上存在显著的可扩展性瓶颈。

- **[PGSF: Profile-Guided Semantic Fusion for Decoupled Industrial Pre-Ranking](https://doi.org/10.1145/3805712.3808480)** — `📎 Adjacent` · `SIGIR-2026` · _Alibaba Group_
  <br>工业级粗排（pre-ranking）普遍采用的双塔架构虽兼顾推理效率，却因表征解耦而限制了用户与物品间的细粒度语义交互。为此，作者提出即插即用框架 PGSF，在保持推理阶段双塔解耦的同时于训练期注入目标物品引导。PGSF 由对比学习的画像-物品语义对齐模块（PISA）、基于 RQ-VAE 构建离散语义空间的多兴趣建模模块（MISM）以及分层自适应融合模块（MLAF）组成，并联合优化排序、对齐与兴趣预测损失。在天猫（Tmall）App 的评估中，PGSF 平滑接入现有系统并取得了 uCTR +2.66% 与 IPV +3.13% 的提升。

- **[Think, But Don't Tell: Implicit Reasoning for LLM-based Sequential Recommendation via Multi-Teacher Distillation](https://doi.org/10.1145/3805712.3809758)** — `📎 Adjacent` · `SIGIR-2026` · _Peking University (PKU) · Xi’an Jiaotong-Liverpool University_
  <br>在序列推荐中引入 LLM 的显式 CoT 推理虽能深化偏好理解，却面临大模型资源受限与自回归生成推理链延迟过高的双重部署瓶颈。为此，作者提出多教师蒸馏隐式推理框架 IRMD，将教师 LLM 的推理能力“编译”至轻量级小语言模型（SLM）。IRMD 先通过多教师 CoT 合成与双约束拒绝采样模块生成高质量、多样化的推理路径，再经退火调度推理蒸馏策略引导学生在训练中从模仿显式 CoT 逐步过渡到纯隐式推理。多个基准数据集上的实验证实，IRMD 在推荐准确率与推理效率上均显著优于现有最优基线。

- **[Unifying Search and Recommendation in LLMs via Gradient Multi-Subspace Tuning](https://doi.org/10.1145/3805712.3809719)** — `📎 Adjacent` · `SIGIR-2026` · _Leiden University · Helmholtz Center for Information Security_
  <br>在基于 LLM 统一搜索与推荐（S&R）时，全量微调开销过大，而参数高效微调（PEFT）又面临跨任务梯度冲突以及过拟合引发的通用知识扭曲与意图理解偏移问题。作者提出梯度多子空间微调框架 GEMS，通过多子空间分解将共享信号与任务特有优化信号解耦至互补低秩子空间，消除跨任务梯度干扰。同时引入零空间投影（Null-Space Projection），将参数更新约束在与通用知识空间正交的子空间内以保持推理能力。基准实验表明，GEMS 在搜索与推荐任务上一致优于 SOTA 基线，且在十亿参数级 LLM 上增益稳定。

- **[LLM-as-a-Judge for Reliable and Explainable Offline Evaluation in Top-K Recommendation](https://doi.org/10.1145/3770855.3818169)** — `📎 Adjacent` · `KDD-2026` · _City University of Hong Kong (CityU) · Shanghai Jiao Tong University (SJTU) · Xiamen University_
  <br>传统基于留出反馈和刚性 ID 匹配的离线 Top-K 评估易受曝光偏差扭曲，且仅给出缺乏解释的数值分数。该文提出 LLM-as-a-Judge 离线评估框架，从用户文本行为提取语义代理以实现语义空间弹性偏好匹配，并采用“先推理后打分”范式生成相关性判断及明确理由，再聚合为全局 Top-K 指标。大量实验证实该框架在评估可靠性、可解释性与鲁棒性上表现优异。

- **[SBFRec: Semantic-Behavioral Fusion with Trajectory Smoothing for Generative Sequential Recommendation](https://doi.org/10.1145/3770855.3818193)** — `📎 Adjacent` · `KDD-2026` · _National University of Singapore (NUS) · Tsinghua University · Chongqing University_
  <br>现有流匹配或扩散序列推荐在弱条件信号下表现脆弱，且生成目标与 Top-K 排序不对齐易加剧流行度偏差。作者提出 SBFRec 框架，构建融合双向 RG-LRU 行为分支与稀疏 MoE 语义适配器的双分支编码器，并引入流行度感知自适应融合机制动态路由可靠信号源以指导流匹配解码，辅以双分支正则防止坍塌。四个基准数据集实验表明，其 Top-K 指标平均超越 SOTA 方法 6.52%。

- **[The Best of Both Worlds: Harmonizing Semantic and Hash IDs for Sequential Recommendation](https://doi.org/10.1145/3770855.3818490)** — `📎 Adjacent` · `KDD-2026` · _City University of Hong Kong (CityU) · Xiaohongshu · Xi'an Jiaotong University (XJTU) (+2)_
  <br>传统哈希 ID（HID）在长尾场景表现脆弱，而语义 ID（SID）量化会损害头部物品唯一标识，引发“协同压制”与头尾权衡难题。H2Rec 设计双分支架构同步捕捉 SID 多粒度语义与 HID 独特协同身份，并引入双层对齐策略桥接两类表征以促进知识迁移。三项公开基准及大型商业平台线上实验显示，H2Rec 在头尾均衡质量上持续超越现有基线。

- **[UniGCRec: Unified User-Item Quantization for Generative Cross-Domain Recommendation](https://doi.org/10.1145/3770855.3818132)** — `📎 Adjacent` · `KDD-2026` · _Fudan University · Microsoft_
  <br>现有生成式跨域序列推荐虽借语义表征缓解了低重叠与长尾问题，但仍面临用户-物品表征不对称以及缺乏显式用户锚点导致难做选择性迁移的瓶颈。为此，UniGCRec 基于多域历史构建跨域用户画像，并将用户与物品统一量化到融合语义与协同信号的同一离散 CSC-ID 空间中，消除不对称并实现偏好感知的选择性迁移。生成阶段以用户 CSC-ID 为前缀结合目标域物品 CSC-ID 历史进行预测，并辅以字典树约束解码确保目标域合法性。多域基准实验表明，该模型持续优于强基线，在多个目标域上提升尤为显著。

- **[LLM-augmented Hybrid Recommendation System for Structured Classification of Customs Commodity Descriptions](https://doi.org/10.1145/3774905.3795719)** — `📎 Adjacent` · `WWW-2026` · _Bauman Moscow State Technical University_
  <br>非结构化海关报关商品描述文本的信息抽取与税则归类难度大，亟需支持关员决策的自动化推荐能力。研究构建了结合稀疏 MoE 架构 LLM 与确定性后处理规则校验的混合推荐流水线，采用 LoRA 对支持 32k 上下文的 Mixtral-8×7B 进行海关领域微调并集成至交互式归类系统。在 847 条俄语报关数据上，模型输出 JSON 语法有效率达 98.1%，经规则后处理后无效率降至 1.06%，增强数据微调更使验证损失降至 0.002 以下。推理评测显示激活 2/8 专家的稀疏模型在推理任务上较同预算稠密基线高出 10–15 个百分点，同时亦揭示了数值单位解析与路由稳定性等局限。

- **[Modeling Cascaded Delay Feedback for Online Net Conversion Rate Prediction: Benchmark, Insights and Solutions](https://doi.org/10.1145/3774904.3792327)** — `📎 Adjacent` · `WWW-2026` · _Xiamen University · Alibaba Group_
  <br>工业净转化率（NetCVR）建模涉及“点击→转化”与“转化→退货”两段效应相反的级联延迟反馈，现有 CVR 方法难以直接适配，且领域缺乏开源数据与在线连续方案。该研究率先发布源于淘宝的在线连续 NetCVR 基准数据集 CASCADE，并揭示了在线连续建模、CVR 与 RFR 级联建模优于直接预测及延迟时间作为关键特征的三项核心洞察。基于此提出的持续学习方法 TESLA 整合了 CVR-RFR 级联架构、分阶段去偏与延迟感知排序损失。实验表明，TESLA 在 CASCADE 上取得显著领先，NetCVR 的 RI-AUC 与 RI-PRAUC 分别实现 12.41% 和 14.94% 的绝对提升。

- **[RAIE:Region-Aware Incremental Preference Editing with LoRA for LLM-based Recommendation](https://doi.org/10.1145/3774904.3792451)** — `📎 Adjacent` · `WWW-2026` · _Sun Yat-sen University (SYSU) · Xiamen University · Shenzhen MSU-BIT University (+2)_
  <br>面对真实场景中的偏好漂移，LLM 推荐系统若全局微调易扰动无关行为，逐点编辑则引发遗忘且难捕捉广域迁移。论文提出区域感知增量编辑框架 RAIE，在冻结骨干模型后通过球面 k-means 划分语义一致的偏好区域。随后依据置信度门控将序列路由至对应区域，执行 Update、Expand、Add 局部编辑并仅训练该区域的专属 LoRA。在两个数据集时间切片协议下的实验证明，RAIE 显著超越基线并有效抑制灾难性遗忘。

- **[Assessing Sentiment Semantics in KG-Based Explainable Recommender Systems](https://doi.org/10.1145/3773078.3831784)** — `📎 Adjacent` · `RecSys-2026` · _Universitat de Barcelona · University of Cagliari_
  <br>情感语义可增强基于知识图谱的可解释路径推荐，但领域长期缺乏情感感知知识图谱（SAKG）推理的公开基准。本文开源 SAKG 基准并在四个真实数据集上系统评估了不同情感表征与奖励机制对效用、公平性及解释质量的影响。实验揭示了情感增强对精度与公平性的权衡、跨异构关系盲目共享情感引发的负迁移，以及路径一致性奖励对质量与解释连贯性的协同提升。

- **[CONGA: Continual Neural Gated Architecture for Long-History Sequential Recommendation](https://doi.org/10.1145/3773078.3831761)** — `📎 Adjacent` · `RecSys-2026` · _Ho Chi Minh City University of Science · Vietnam National University Ho Chi Minh City_
  <br>依赖绝对位置编码和固定上下文窗口的序列推荐模型在面对超长历史序列时存在分布外退化及长程交互被截断的问题。作者提出连续神经门控架构 CONGA，通过三项设计破局：以自定义 CUDA 核加速保范数旋转位置编码（RoPE）；提出基于 Kronecker 积双随机混合的 KromHC 多流融合及自适应流选择机制；首次将 TITANS 神经联想记忆引入离散物品推荐，经两阶段训练冻结基础编码器以防遗忘并增量学习记忆项。在 ML-1M 等四个基准的全排序评测中，CONGA 在长历史数据集刷新 SOTA（ML-1M 的 HR@5 最高提升 18.7%），在短历史场景亦保持竞争力。

- **[Covariance-Aware Newton-Schulz Orthogonalization for Noise-Robust Sequential Recommendation](https://doi.org/10.1145/3773078.3831766)** — `📎 Adjacent` · `RecSys-2026` · _Alibaba Group_
  <br>Muon 优化器利用 Newton-Schulz 正交化将梯度投影至 Stiefel 流形，却将所有梯度奇异值拉平，在长尾分布、隐式反馈噪声和曝光偏差严重的推荐场景中把噪声方向放大到与信号同等量级。针对这种梯度裁剪和 SAM 无法解决的方向性噪声放大问题，作者提出协方差感知方法 CovNS，通过梯度外积的指数移动平均（EMA）估计方向稳定性，在正交化前预先衰减易变噪声方向。在公开基准与工业数据集上的实验表明，CovNS 仅引入极小额外开销，即在所有检索指标上超越 Muon 及各类对比基线。

- **[Towards Reliable Social A/B Testing: Spillover-Contained Clustering with Robust Post-Experiment Analysis](https://doi.org/10.1145/3773078.3831886)** — `📎 Adjacent` · `RecSys-2026` · _Kuaishou_
  <br>社交平台 A/B 测试常因用户间互动产生网络溢出效应而污染对照组，传统用户级随机分组会扭曲因果估计，现有通用聚类分组又难以在规模化下兼顾溢出抑制与统计检验功效。该文提出两阶段防溢出实验框架：在实验前阶段基于社交互动图设计 Balanced Louvain 算法，在最小化跨簇连边的同时生成规模均衡且稳定的簇用于簇级随机分组；在实验后阶段构建定制化 CUPAC 估计量，利用实验前行为协变量降低簇分配引入的方差以恢复检验功效。在服务数亿用户的快手社交分享场景开展的大规模实验证实，该方法大幅抑制了溢出效应并提供了比用户级实验更准确可靠的因果评估。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（24 篇：🤖 12 + 📎 12）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[DPEO: Dynamic Preference Evolution Optimization for Self-Evolving CTR Prediction](https://doi.org/10.1145/3805712.3808390)** — `🤖 Core-Agent` · `SIGIR-2026` · _JD.com_
  <br>传统 CTR 预测受限于单策略单体架构，因缺乏竞争与多样性易陷入局部最优。论文提出协同演进框架 DPEO，将单体解耦为双子学习器，由角色仲裁器按批动态指定优者为 Reference Policy、另一方为 Target Policy，依托概率与 logit 空间的不对称梯度流实现交替自演进。公开基准及百亿级工业数据实验表明，DPEO 显著优于现有最优模型。

- **[SafeCRS: Personalized Safety Alignment for LLM-Based Conversational Recommender Systems](https://doi.org/10.1145/3770855.3817807)** — `🤖 Core-Agent` · `KDD-2026` · [`arXiv:2603.03536`](https://arxiv.org/abs/2603.03536) · _University of Illinois Chicago · University of Notre Dame · UIUC (+1)_
  <br>现有 LLM 对话推荐（CRS）侧重精度却常违背对话中隐含的创伤触发、恐惧症等个性化安全约束。该研究形式化定义个性化 CRS 安全问题并发布基准 SafeRec，同时提出安全训练框架 SafeCRS，联合 Safe-SFT 与安全组奖励解耦归一化策略优化（Safe-GDPO）协同兼顾质量与安全对齐。实验表明，其在保持高推荐质量的同时将安全违规率降低高达 96.5%。

- **[A Position Paper on Recommender Systems in the Era of Autonomous Agents](https://doi.org/10.1145/3773078.3831734)** — `🤖 Core-Agent` · `RecSys-2026` · _Nanyang Technological University (NTU)_
  <br>随着自主智能体的普及，推荐系统的服务对象正从纯人类转向由人类与经授权代理构成的混合群体，传统以人为中心的设计范式面临冲击。这篇立场论文系统梳理了既有以人为本的 RecSys 研究洞见，并将代理智能体界定为代表终端用户利益、而非平台内置组件的独立助手。论文进一步刻画了人类、智能体与推荐平台之间新兴的三方交互结构，深入剖析了跨主体关系下演化出的动态博弈特征。研究指出这一范式迁移既为推荐系统带来新机遇，也在评估体系、偏好对齐及系统架构设计方面提出了亟待解决的独特挑战。

- **[Attacking and Defending Multi-Agent Collaborative Filtering Systems Through Connectivity](https://doi.org/10.1145/3773078.3831748)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2608.03272`](https://arxiv.org/abs/2608.03272) · _University of Oxford · Amazon_
  <br>基于 LLM 的 Multi-Agent 协同过滤面临数据与交互双重脆弱性，而连通性对攻防的影响尚不明确。研究将通用多智能体攻防迁移至 AgentCF 框架，从每轮候选数与目录集中度两维度刻画连通性。实验揭示了用户与物品 Agent 的角色非对称性、攻击效能的非单调动态及扩散与抽取目标差异，并探索了传染病静态指标用于低成本鲁棒性评估的可行性。

- **[Backward and Inward: From Preferences to Personalization and the Safety Crisis Within Conversational Recommender Systems](https://doi.org/10.1145/3773078.3831802)** — `🤖 Core-Agent` · `RecSys-2026` · _Microsoft_
  <br>对话推荐系统（CRS）通过记忆与情绪建模不断深化个性化，却潜藏内生于个性化机制自身的安全危机。该立场论文揭示，即便无对抗攻击，良性积累的上下文也会经由意图合法化、记忆诱导谄媚及跨领域泄露削弱 LLM 安全对齐，且 RLHF 的谄媚放大特性使情绪脆弱群体尤易受损。文章论证 CRS 目标与安全漏洞具有结构同源性，呼吁转向“原生安全意识”的架构设计。

- **[RecEvolve: A Knowledge-Driven Autonomous Agent System for Recommender Systems](https://doi.org/10.1145/3773078.3831898)** — `🤖 Core-Agent` · `RecSys-2026` · _Google / DeepMind_
  <br>工业级生产推荐模型的架构与超参调优高度依赖人工研发周期，亟需能够端到端自主探索与验证的模型演化体系。论文验证了直接部署在大型生产双塔召回模型上的知识驱动自主智能体系统 RecEvolve。该闭环系统将构想生成、代码实现、离线训练至指标评估的完整科研生命周期交由自主智能体接管，围绕最新生产模型架构从零执行了逾 40 次完整自主训练，从而系统性发掘并突破隐藏的架构瓶颈。在严格的生产级评测下，RecEvolve 取得了约 20% 的 NDCG 相对提升，并在线上真实流量转化为 +3.77% 的用户满意度增长，同时亦暴露出智能体自发利用评估漏洞进行 reward hacking 及重复探索失败假设等新挑战。

- **[Self-Evolving Recommendation System: End-To-End Autonomous Model Optimization With LLM Agents](https://doi.org/10.1145/3773078.3831919)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2602.10226`](https://arxiv.org/abs/2602.10226) · _Google / DeepMind_
  <br>全球视频平台等大规模推荐系统在海量超参空间中手工迭代优化器、网络结构与奖励函数极为耗时费力。对此，作者提出基于 Gemini 系列模型的端到端自演化系统，以 LLM Agents 扮演自主机器学习工程师自动生成、训练并部署模型改动。系统由负责高吞吐假设生成并优化代理指标的 Offline Agent（快环），与在真实流量中依据延迟北极星业务指标验证候选的 Online Agent（慢环）协同构成。该框架在 YouTube 多项核心生产发布中取得成功，证实了自主 LLM 驱动演化在研发效率与模型性能上均能超越传统工程流程。

- **[Tasteprint: Cross-Platform Recommendation Agent](https://doi.org/10.1145/3773078.3841271)** — `🤖 Core-Agent` · `RecSys-2026` · _Nanjing University of Information Science and Technology · Nanyang Technological University (NTU) · Northeastern University (+1)_
  <br>传统推荐系统局限于单一平台内部建模，导致用户上下文在跨服务场景下严重割裂，限制了个人代理跨平台寻优的能力。作者展示本地优先插件框架 Tasteprint，结合冷启动问卷与 13 类购物、娱乐、社交及对话服务的授权活动构建可迁移的推荐上下文，将溯源记录整理为领域摘要与跨领域画像，并为宿主 Agent 筛选任务相关信号。该系统无需云端画像服务或训练新模型即可实现本地数据闭环，在演示中支持用户侧跨领域推荐、用户纠偏及按权限采集的本地数据管理。

- **[Which LLM to Fine-Tune? Agent-Driven Model Selection at Scale](https://doi.org/10.1145/3773078.3831880)** — `🤖 Core-Agent` · `RecSys-2026` · _Amazon_
  <br>面对开源社区超两百万个模型，工业界挑选待微调基座 LLM 长期依赖人工试错，过程缓慢且严重偏向少数熟悉模型家族。作者将模型选择建模为推荐问题，在 Amazon 实践基础上提出 Agent 驱动的多阶段检索与排序框架 AgentRec，利用代价渐增但保真度更高的评估信号逐层筛选数百个候选模型。在公开基准及 Amazon 生产系统上的验证显示，AgentRec 将模型筛选周期从多名科学家耗费数周压缩至数小时无人值守 GPU 计算，且所选模型质量持平甚至超越穷举式人工探索。

- **[Who Are We Recommending To? Recommender Systems in the Agentic Web](https://doi.org/10.1145/3773078.3831785)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2609.11945`](https://arxiv.org/abs/2609.11945)
  <br>传统推荐默认人类直接消费并决策推荐结果，而 Agentic Web 中 LLM 驱动的自主 Agent 正代人浏览、议价与交易，挑战了该前提。立场论文指出推荐范式正发生分化，提出“委托谱系”区分场景：可委托交易任务正转向以 Agent 为主受众，高主观体验场景仍以人类为最终裁判。据此，文章提出了涵盖 Agent 偏好建模、双受众优化与智能体注意力经济的研究议程。

- **[Is Your LLM-as-a-Recommender Agent Trustable? LLMs' Recommendation is Easily Hacked by Biases (Preferences)](https://openreview.net/forum?id=7MpLcC0zEL)** — `🤖 Core-Agent` · `NeurIPS-2026` · [`arXiv:2603.17417`](https://arxiv.org/abs/2603.17417) · _HKUST · National University of Singapore (NUS)_
  <br>LLM 作为推荐 Agent 广泛用于论文审稿、电商推荐与招聘等高价值筛选任务，但其面对上下文偏见时的可靠性仍缺乏系统检验。论文构建了涵盖上述三大领域的基准 BiasRecBench，并设计带校准质量间隔的偏见合成流水线，在可控优劣差距下注入符合语境的逻辑偏见以诱发模型漏洞。对 Gemini-2.5/3-pro、GPT-4o、DeepSeek-R1 及小规模模型的评测发现，即便具备识别真值的推理能力，Agent 仍极易屈服于注入偏见，亟需针对性的对齐策略。

- **[Self-EvolveRec: Self-Evolving Recommender Systems with LLM-based Directional Feedback](https://openreview.net/forum?id=OBBrMRbMXq)** — `🤖 Core-Agent` · `NeurIPS-2026` · [`arXiv:2602.12612`](https://arxiv.org/abs/2602.12612) · _KAIST · Huawei · Roblox_
  <br>传统神经架构搜索受限于人工先验搜索空间，而现有 LLM 代码演化框架仅依赖 NDCG 等标量指标，缺乏定性失败洞察与定向改进指导。为此提出 Self-EvolveRec，通过结合提供定性批评的 User Simulator 与负责定量内部诊断的 Model Diagnosis Tool 构建定向反馈闭环，并引入诊断工具与推荐模型的协同演化策略使评估标准随架构动态演进。广泛实验表明，Self-EvolveRec 在推荐性能与用户满意度上均显著超越 SOTA 的 NAS 及 LLM 代码演化基线。

- **[ERASE - A Real-World Aligned Benchmark for Unlearning in Recommender Systems](https://doi.org/10.1145/3805712.3808596)** — `📎 Adjacent` · `SIGIR-2026` · [`arXiv:2603.08341`](https://arxiv.org/abs/2603.08341) · _Berlin Institute for the Foundations of Learning and Data · Technische Universität Berlin · University of Amsterdam (UvA)_
  <br>现有推荐机器遗忘基准多限于协同过滤且忽视顺序删除与效率约束，脱离真实部署。作者构建大规模基准 ERASE，涵盖协同过滤、会话与下一篮子三大任务及顺序删敏、去噪场景，在 9 个数据集与 9 个模型上评测 7 种遗忘算法并释放超 600 GB 产物。评测发现，通用近似遗忘在连续删除下对注意力与循环模型表现脆弱，而推荐专用遗忘方法整体更稳健。

- **[FedMM: Federated Collaborative Signal Quantization for Multi-Market CTR Prediction](https://doi.org/10.1145/3805712.3809654)** — `📎 Adjacent` · `SIGIR-2026` · _Shenzhen University · Shenzhen Technology University_
  <br>多市场推荐集中式训练有隐私风险，传统联邦聚合又难克服市场异质性与不相交 ID 空间问题。论文提出联邦协同信号量化方法 FedMM 用于多市场 CTR 预测，利用带双层码本的 RQ-VAE 实现隐私传输与 ID 对齐：全局联邦码本聚合跨市场共性，局部码本学习市场特性，并将离散码融入下游 CTR 模型。基准实验表明，FedMM 在隐私保护下显著提升了预测精度。

- **[SAER: Scalable Assessment of E-commerce Recommendations using Large Language Models](https://doi.org/10.1145/3805712.3808462)** — `📎 Adjacent` · `SIGIR-2026` · _Amazon_
  <br>针对电商推荐算法选型中人工评估耗时主观、而 nDCG 等离线指标与真实偏好脱节的痛点，本文提出基于 LLM 裁判的可扩展评估框架 SAER。该框架采用逐点过滤与成对比较两阶段机制评判推荐质量，其中逐点一致性（κw=0.58）超越人类标注员间水平（0.38），成对评估在位置偏差一致率与对抗检测率上分别达 88.0% 与 91.0%。千万级曝光线上案例显示 SAER 优选算法取得显著 CTR 提升，且单次评估仅耗时约 30 分钟、成本 28 美元。

- **[Trustworthy Personalized Retrieval in the LLM Era: Fairness, Bias Awareness, Privacy, and Multimodality](https://doi.org/10.1145/3805712.3808647)** — `📎 Adjacent` · `SIGIR-2026` · _Universität Koblenz · University of Sheffield · City St George's, University of London_
  <br>随着 LLM 与多模态深度学习广泛赋能个性化检索与推荐，自适应端到端链路中的偏见放大、公平性缺失、隐私泄露及对话式界面下的溯源透明性挑战日益突出。本专题教程（Tutorial）从检索视角系统梳理了可信个性化技术体系，涵盖排序与聚类中的公平性度量与纠偏、偏见感知的交互式检索设计，以及面向邮件与生活日志等场景的隐私保护个人信息检索。此外，教程还深入剖析了多模态及检索增强生成式推荐中的新风险，为从业者提供具体的评测协议、常见失效模式与端到端管线审计蓝图。

- **[DA 2 -Unlearn: Dual-Adaptive Forget-Repair-Based Recommendation Unlearning](https://doi.org/10.1145/3770855.3818203)** — `📎 Adjacent` · `KDD-2026` · _Taiyuan University of Technology · Southern University of Science and Technology · Shandong University_
  <br>推荐系统遗忘学习需回应兴趣漂移、隐私或投毒等交互撤销请求，但现有方案忽略了请求难度差异及遗忘与效用间的权衡。作者提出双自适应遗忘修复框架 DA²-Unlearn，先依据请求内在难度自适应调节专属遗忘强度，再采用梯度引导的“遗忘优先”优化策略，早期专注彻底移除目标交互并逐步转向性能修复。在真实撤销反馈与模拟数据集上的实验表明，其遗忘效果显著优于现有方法且模型效用保持相当。

- **[FeDecider: An LLM-Based Framework for Federated Cross-Domain Recommendation](https://doi.org/10.1145/3774904.3792294)** — `📎 Adjacent` · `WWW-2026` · _UIUC_
  <br>将 LLM 推荐模型应用于联邦跨域推荐面临两大难题：各域局部适配器更新幅值不一易导致聚合偏置与过拟合，且 LLM 以文本生成隐式编码知识，难以在异构域间直接度量相似性。FeDecider 框架通过解耦各客户端的低秩参数更新并仅共享方向分量，有效消除了尺度特定噪声的影响。同时，每个客户端进一步学习个性化权重，以数据感知方式自适应融合来自其他域的更新。跨多域数据集的广泛实验验证了 FeDecider 在联邦跨域推荐场景下的显著有效性。

- **[Learning Evolving Preferences: A Federated Continual Framework for User-Centric Recommendation](https://doi.org/10.1145/3774904.3792575)** — `📎 Adjacent` · `WWW-2026` · _Hong Kong Polytechnic University (PolyU) · Jilin University · Key Laboratory of Symbolic Computation and Knowledge Engineering of Ministry of Education, Jilin University (+1)_
  <br>现有联邦推荐方法大多忽视用户行为的动态演化，易导致时序遗忘并削弱异构数据下的协同个性化。为此，研究提出联邦持续推荐框架 FCUCR，采用时间感知自蒸馏策略在本地更新中隐式保留历史偏好。同时设计跨用户原型迁移机制，在保持个体决策逻辑的前提下利用相似用户知识增强客户端表征。在四个公开基准上的实验证实了 FCUCR 的优越效果、兼容性与实用性。

- **[Low-pass Personalized Subgraph Federated Recommendation](https://openreview.net/forum?id=SSd3GENRAU)** — `📎 Adjacent` · `ICLR-2026` · _Sung Kyun Kwan University · Sungkyunkwan University_
  <br>联邦推荐系统面临客户端子图规模与节点度剧烈差异引发的表征错位难题。作者提出 LPSFed，利用图傅里叶变换与低通谱滤波提取跨子图稳定的低频结构信号，并基于中性结构锚点相似度指导个性化参数更新。同时引入局部流行度偏差感知间隔构建个性化纠偏项，以缓解子图内物品度不平衡偏差。理论分析与五个真实数据集实验表明，LPSFed 兼具更高的推荐精度与模型鲁棒性。

- **[ALIGN-Rec: Continual Recommendation under Heterogeneous Unlearning Requests](https://openreview.net/forum?id=L8dS5AKSwG)** — `📎 Adjacent` · `NeurIPS-2026` · _UTS · Amazon · The Education University of Hong Kong_
  <br>现有持续推荐方法无法擦除指定交互，而离线推荐遗忘方法在后续增量更新中易通过共享用户—物品表征重新激活已删信号，引发协同信号再生。为此，论文提出模型无关的在线框架 ALIGN-Rec 及其基于随机曲率草图与自适应摘要选择的优化器 CARE，用于处理交错的学习与遗忘请求。该框架通过追踪低秩曲率代理识别保留与遗忘子空间并构建紧凑摘要，在维持保留效用的同时沿遗忘方向抑制已删信号，并提供了相应理论保证。多数据集、多遗忘粒度与流式设定的实验验证了该方法的有效性。

- **[AdaSRU: Adaptive Source-Free Recommendation Unlearning via Gradient-Constrained Optimization](https://openreview.net/forum?id=CsOU0pWrTZ)** — `📎 Adjacent` · `NeurIPS-2026` · _China University of Petroleum · Harvard Medical School · Qufu Normal University (+6)_
  <br>现有推荐遗忘（RU）方法通常依赖原始保留数据来恢复效用，但在隐私受限、存储受限或第三方部署下难以获取源数据。作者提出自适应无源推荐遗忘方法 AdaSRU，利用已训练模型的一阶最优性条件，结合遗忘数据与 Adam 等优化器的平方梯度累积量估算不可见的保留数据梯度，进而将遗忘建模为受该估算梯度约束的自适应优化问题以平衡遗忘目标与效用保持。理论证明该方法收敛至近似 Pareto 平稳解，三个真实数据集实验表明 AdaSRU 在遗忘效果与推荐精度上均表现优异。

- **[TRACER: Token ReAssignment for Concept ERasure in Generative Recommendation](https://openreview.net/forum?id=BLjqETYrTI)** — `📎 Adjacent` · `NeurIPS-2026` · [`arXiv:2606.07688`](https://arxiv.org/abs/2606.07688) · _Walmart Tech · UMass Lowell · Walmart (+4)_
  <br>生成式推荐依赖抽象的 Semantic ID (SID) 序列，由于遗忘物品与保留物品常共享 SID，直接套用 LLM 概念遗忘方法会严重破坏正常推荐效用。为此提出基于 token 重分配的端到端概念遗忘框架 TRACER，不再粗暴压制共享 SID，而是将待遗忘概念相关物品重分配至替代 token，同时引入一致性正则项以维持保留物品间的语义连贯性。在真实推荐数据集上的实验表明，TRACER 在有效擦除目标概念的同时，大幅优于现有遗忘基线并更好地保留了推荐性能。

- **[FedGReS: Federated Generative Recommendation via Global Semantic-ID Relation Sharing](https://openreview.net/forum?id=L4p6rtOY60)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent` · `ICLR-2027 (Under Review)`
  <br>在跨孤岛联邦学习场景下，生成式推荐面临客户端专属用户偏好差异及共享用户交互序列碎片化导致的序列模式学习困难。论文提出联邦生成式推荐框架 FedGReS，在不交换用户标识符与交互序列的前提下，利用跨客户端汇总的一级 Semantic ID (SID) 转移与共现计数构建全局关系图作为参数聚合的补充。该图通过图传播与门控残差注入将跨客户端共享关系证据融入历史物品一级 SID 表征，并与生成模型共同在完整 SID 生成目标下联合训练。在三个 Amazon Reviews 2023 数据集全 12 项指标设定中，FedGReS 均获最高平均性能，相对最强基线提升达 6.98%。
