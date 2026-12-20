# 🗂️ 非 Agent 推荐参考归档（2026 六大顶会 + ICLR 2027 高分）

> 以下 **354 篇**为纯生成式/Semantic ID、单轮画像补全（如 GRIP）、神经记忆库（如 OMEGA）或静态因果/序列推荐论文，因与 Agent 无直接关联已移出主榜（每篇附排除原因；其余 arXiv 非 Agent 项保留在 `data/papers_full_828_with_audit.json`） · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 Agent 记忆与用户状态（17 篇）](#t1)
  - [🛠️ 规划、工具调度与主动交互（7 篇）](#t2)
  - [🧬 Agent 推理与生成式协同（158 篇）](#t3)
  - [🎯 交互式 RL、奖励与信用分配（74 篇）](#t4)
  - [⚖️ 闭环因果、反事实与去偏（62 篇）](#t5)
  - [📊 用户模拟器、沙盒与评测基准（24 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全（12 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [Agent 记忆与用户状态 / Agent Memory & User State](#t1) | 17 | 围绕 Agent 显式外部记忆读写/演化、协同记忆图谱、信念状态记忆与个人助手长期画像展开。 |
| 🛠️ | [规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction](#t2) | 7 | 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [Agent 推理与生成式协同 / Agentic Reasoning & GenRec Interface](#t3) | 158 | 聚焦推荐 Agent 的多模态/推理增强架构、购物基础模型及推理-生成协同接口。 |
| 🎯 | [交互式 RL、奖励与信用分配 / Interactive RL, Reward & Credit Assignment](#t4) | 74 | 聚焦基于模拟器/自然语言反馈的 RL 后训练、多轮过程信用分配、自蒸馏协同进化与交互式 Bandit。 |
| ⚖️ | [闭环因果、反事实与去偏 / Closed-Loop Causal & Counterfactual Rec](#t5) | 62 | 涵盖 Agent 反事实解释、多轮交互反馈循环中的信息茧房/马太效应治理与三方代理激励去偏。 |
| 📊 | [用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks](#t6) | 24 | 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全 / Self-Evolving, Agentic Web & Safety](#t7) | 12 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。 |

### 📐 会议 / 来源 × 主题分布速览

| 主题 | SIGIR '26 | KDD '26 | WWW '26 | RecSys '26 | ICLR '26 | NeurIPS '26 | ICLR '27* | **合计** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 💾 [Agent 记忆与用户状态](#t1) | 4 | 2 | 3 | 4 | 0 | 2 | 2 | **17** |
| 🛠️ [规划、工具调度与主动交互](#t2) | 1 | 1 | 1 | 2 | 0 | 1 | 1 | **7** |
| 🧬 [Agent 推理与生成式协同](#t3) | 42 | 39 | 18 | 36 | 3 | 5 | 15 | **158** |
| 🎯 [交互式 RL、奖励与信用分配](#t4) | 18 | 13 | 9 | 19 | 0 | 5 | 10 | **74** |
| ⚖️ [闭环因果、反事实与去偏](#t5) | 12 | 10 | 8 | 23 | 1 | 2 | 6 | **62** |
| 📊 [用户模拟器、沙盒与评测基准](#t6) | 10 | 4 | 4 | 6 | 0 | 0 | 0 | **24** |
| 🛡️ [离线自进化、Agentic Web 与安全](#t7) | 4 | 1 | 2 | 0 | 1 | 3 | 1 | **12** |
| **合计** | **91** | **70** | **45** | **90** | **5** | **18** | **35** | **354** |

> _注：`ICLR '27*` 为 2026-12-19 处于 Active 在审状态且审稿均分 `>= 2.60`（1–4 分制）的高分投稿，尚未公布终审录用结果。_

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 Agent 记忆与用户状态 / Agent Memory & User State（17 篇）

> 围绕 Agent 显式外部记忆读写/演化、协同记忆图谱、信念状态记忆与个人助手长期画像展开。

- **[Beyond Item IDs: Scaling Short-Form-Video Recommendation via Semantic-Native Long Sequence Modeling](https://doi.org/10.1145/3805712.3808503)** — `SIGIR-2026 · Short·5p` · _Google / DeepMind_
  <br>**问题与动机**：短视频超长用户序列建模受限于双重瓶颈：传统正交 Video ID 缺乏内容关联且嵌入表庞大，而自注意力的二次方复杂度严重限制了工业严苛延迟下可建模的序列长度。
  <br>**核心方法**：提出面向超长序列建模的语义原生框架：先采用深度截断的粗粒度内容原生 Semantic ID 压缩嵌入表规模并借由共享语义前缀泛化冷启动内容；再设计全局感知压缩 Transformer，利用非参数时间折叠与统一全局查询融合高效压缩序列，突破自注意力内存与算力限制。
  <br>**为何未入 Agent 主榜**：属于短视频超长序列推荐中的内容原生 Semantic ID 与压缩 Transformer 架构，无智能体交互或决策闭环。

- **[Countering Interest Over-Smoothing: Distilling Latent Factors via Diffusion for Multi-Interest Retrieval](https://doi.org/10.1145/3805712.3809736)** — `SIGIR-2026 · 10p` · _Northeastern University · Xiaohongshu_
  <br>**问题与动机**：多兴趣召回常采用注意力加权聚合历史行为，易造成表征过平滑并稀释局部强共现偏好；而现有重构下一物品的扩散模型又容易使多元兴趣坍缩为单一模态。
  <br>**核心方法**：提出模型无关的扩散多兴趣蒸馏框架 DMI，直接重构多兴趣向量以保留兴趣间的分布独立性；其中交叉 Transformer 从指定历史行为提取兴趣特定信息以引导解耦扩散，并设计梯度反传策略解耦重构损失与推荐损失的联合优化以稳固训练。
  <br>**为何未入 Agent 主榜**：属于多兴趣召回阶段的扩散隐因子蒸馏方法，属于传统双塔表征学习范畴，与 Agent 无直接关系

- **[Learning to Forget: Satiation-Aware Long-Sequence Transducers for Mitigating Post-Purchase Redundancy](https://doi.org/10.1145/3805712.3808427)** — `SIGIR-2026 · Short·5p` · _Alibaba Group_
  <br>**问题与动机**：传统序列推荐将所有交互等同为正向偏好累积，忽略了电商场景中“购买”往往标志着特定意图终结（动作-意图不对称性），从而导致严重的购后冗余推荐。
  <br>**核心方法**：提出饱腹感感知框架 SAM：以双路径交叉注意力追溯抑制已购意图对应的历史点击并抽取复购节律；由自适应饱腹感门控在购后抑制已满足兴趣并随复购周期临近渐进唤醒；同时引入自监督下次购买时间预测任务隐式学习商品生命周期。
  <br>**为何未入 Agent 主榜**：属于缓解电商购后冗余的传统长序列推荐门控模型，纯单轮序列建模，与 Agent 无直接关联

- **[PEARL: Profile-based Explainable Agent for Edge LLM Recommendation via Latent Decomposition](https://doi.org/10.1145/3805712.3809957)** — `SIGIR-2026 · Short·5p` · _Sungkyunkwan University_
  <br>**问题与动机**：在端侧部署 2B 级小参数 LLM 时，不同模型在各类用户画像上的行为表现差异显著，单一固定模型难以泛化到多样用户，且现有模型选择方式缺乏透明依据。
  <br>**核心方法**：提出画像驱动的可解释模型推荐智能体 PEARL，先刻画各候选端侧模型的画像对齐指纹，再将其分解投影到低相关性的共享潜空间；推理时将新用户画像映射至同一潜空间即可直接匹配最优端侧模型，并依据主导潜维度给出自然语言选择解释。
  <br>**为何未入 Agent 主榜**：虽名为智能体，实为基于潜在空间分解的单轮端侧 LLM 模型匹配与静态解释，无多轮交互、规划、工具调用或记忆演化闭环

- **[FuXi-γ: Efficient Sequential Recommendation with Exponential-Power Temporal Encoder and Diagonal-Sparse Positional Mechanism](https://doi.org/10.1145/3770854.3780176)** — `KDD-2026 · 12p` · _Nankai University · Huawei_
  <br>**问题与动机**：基于 Transformer 的长序列推荐计算与访存开销高昂，主要瓶颈在于相对时间编码引起的不连续内存访问，以及在长历史序列上执行稠密自注意力带来的高复杂度。
  <br>**核心方法**：提出高效 Decoder-only 序列推荐架构 FuXi-γ。设计受艾宾浩斯遗忘曲线启发的指数幂时间编码器，用可调指数衰减建模长短期偏好，以连续访存和纯矩阵运算提升效率；并利用 Toeplitz 矩阵次对称性设计对角稀疏位置机制，沿对角线滑动剪枝低贡献注意力块。
  <br>**为何未入 Agent 主榜**：属于面向长序列推荐的 Transformer 时间编码与稀疏位置注意力加速架构，与 Agent 无直接关联。

- **[Hi-SAM: A Hierarchical Structure-Aware Multi-modal Framework for Large-Scale Recommendation](https://doi.org/10.1145/3770855.3818430)** — `KDD-2026 · 12p`
  <br>**问题与动机**：多模态生成式推荐中，常规量化器未显式解耦跨模态共享语义与模态特有细节，易导致冗余或模态坍缩；此外，常规 Transformer 将 SID 拍平为单层序列，放大长度与噪声并破坏了“用户-物品-token”的天然层级。
  <br>**核心方法**：提出层级结构感知多模态框架 Hi-SAM。先通过解耦语义分词器（DST）在超球面对齐模态，用共享码本提炼跨模态共识并借互信息最小化让特有码本从残差恢复细节；再由层级记忆锚点 Transformer 以正交分层 RoPE 恢复层级结构，并用锚点 token 压缩历史物品。
  <br>**为何未入 Agent 主榜**：属于多模态生成式推荐的解耦语义码本与神经记忆锚点 Transformer 架构，无 LLM Agent 交互或外置记忆机制，与 Agent 无直接关联。

- **[Bridging Explicit and Implicit Intent: Unified Interest Generative Method for Joint Search-Recommendation Modeling](https://doi.org/10.1145/3774904.3792253)** — `WWW-2026 · 11p` · _South China University of Technology · Tencent_
  <br>**问题与动机**：搜索与推荐联合建模面临跨场景兴趣不一致（难以融合显式查询与隐式交互意图）以及静态知识共享引发的任务间严重权衡冲突两大痛点，提升一方往往损害另一方。
  <br>**核心方法**：提出跨场景联合框架 MinSAR：首先利用基于 VQ-VAE 的统一兴趣生成模块（UIG）结合用户专属记忆网络融合长短期行为，生成连接显式与隐式意图的紧凑潜表征；再以该统一兴趣引导注意力专家网络动态分配共享与任务专属权重，消解搜索与推荐间的任务冲突。
  <br>**为何未入 Agent 主榜**：属于融合 VQ-VAE 与神经记忆网络的搜推联合表征模型，非自然语言外部记忆或交互智能体，与 Agent 无直接关联。

- **[HyMiRec: A Hybrid Multi-interest Learning Framework for LLM-based Sequential Recommendation](https://doi.org/10.1145/3774904.3792217)** — `WWW-2026 · 11p` · _Fudan University · Xiaohongshu · Peking University (PKU)_
  <br>**问题与动机**：受制于推理延迟与特征拉取带宽，现有 LLM 序列推荐常截断用户行为而丢失长期偏好；同时单一嵌入的下一物品预测范式难以刻画并发的多面兴趣，制约了推荐多样性。
  <br>**核心方法**：提出混合多兴趣框架 HyMiRec，结合轻量推荐器从长序列抽取粗粒度兴趣嵌入与 LLM 提取细粒度偏好，并设计基于余弦相似度的残差码本压缩复用历史嵌入以缓解特征带宽压力；进一步构建解耦多兴趣学习模块，利用多组兴趣查询自适应捕获多维用户意图。
  <br>**为何未入 Agent 主榜**：属于结合残差码本压缩与解耦多兴趣查询的单轮 LLM 序列推荐框架，无 Agent 规划或交互闭环。

- **[Lifelong Sequential Recommendation with Adaptive Subsequence Compression and Contextual Fusion](https://doi.org/10.1145/3774904.3792176)** — `WWW-2026 · 10p` · _Northeastern University_
  <br>**问题与动机**：终身序列推荐处理超长历史时面临高昂计算开销：现有序列压缩方法难以同时兼顾子序列内物品语义相似性与时间连续性，而 Top-k 检索方法则会截断丢失大量关键上下文信息。
  <br>**核心方法**：提出结合自适应子序列压缩与上下文融合的终身序列推荐方法：首先设计基于策略梯度采样的自适应压缩模块，在保留时间连续性的同时引入相似度奖励优化子序列划分；随后利用基于因果交叉注意力的上下文融合模块，将近期交互与历史子序列语境深度融合以形成完整表征。
  <br>**为何未入 Agent 主榜**：属于超长历史序列推荐的子序列压缩与上下文融合模型，聚焦单轮序列表征降耗，与 Agent 无直接关联。

- **[GRIP: Generation and Reasoning for User Profile Completion](https://doi.org/10.1145/3773078.3831924)** — `RecSys-2026 · 10p` · _Hong Kong Baptist University · Tencent · Sun Yat-sen University (SYSU)_
  <br>**问题与动机**：现实推荐系统常面临用户画像不完整的问题，而现有基于 LLM 的补全方法多局限于从外部文本提取显式信息并做摘要，在数据稀疏条件下难以进行深层推理以准确补全缺失属性。
  <br>**核心方法**：提出面向稀疏场景画像补全的基础模型 GRIP，采用三阶段训练框架：先在大规模结构化用户数据上持续预训练以建模属性关联，再通过分解式思维链（CoT）推理与迭代自蒸馏深化推理能力，最后借助多维度奖励的强化学习联合优化事实准确性与推理连贯性。
  <br>**为何未入 Agent 主榜**：基于持续预训练、CoT 与 RL 的单轮用户画像属性补全模型，无多轮交互、工具调度或智能体闭环。

- **[Space Efficient Item Embeddings for Large Recommender Systems](https://doi.org/10.1145/3773078.3831890)** — `RecSys-2026 · 9p` · _Boston University · Google / DeepMind_
  <br>**问题与动机**：面向百万至十亿级目录的推荐系统面临严峻的嵌入存储瓶颈，而统一降低维度或将词表截断至热门物品会损害推荐质量、限制新品发现并加剧流行度偏差，尤其压低长尾物品可见度。
  <br>**核心方法**：提出按物品流行度差异化分配表征容量的混合嵌入方案：为热门物品分配高维嵌入以充分刻画精细的用户—物品交互，同时为低频长尾物品采用压缩表示，从而在严格的总内存预算约束下实现全量物品词表覆盖并保障长尾发现能力。
  <br>**为何未入 Agent 主榜**：按物品流行度差异化分配嵌入维度的存储高效表征方案，属于推荐嵌入压缩工程，与 Agent 无关。

- **[Toward Human-Aligned Recommender Systems via Cognitive and Behavioral User Modeling](https://doi.org/10.1145/3773078.3831942)** — `RecSys-2026 · 6p` · _Drexel University_
  <br>**问题与动机**：现有用户建模常依赖大五人格等静态心理特质，假定个体跨场景偏好恒定；但认知科学揭示人类决策受认知偏差、情境权衡与不确定性动态驱动，导致现有推荐难以对齐真实决策风格。
  <br>**核心方法**：本博士课题将认知属性作为偏好表征的补充层，沿四条主线推进：首先识别解释个体行为差异的核心决策认知属性；其次对比传统机器学习与 LLM 推理框架对认知属性的计算表征；再研究从隐式交互行为日志中自动推断认知属性；最后借助用户研究检验认知对齐表征对实用性与满意度的影响。
  <br>**为何未入 Agent 主榜**：研究从静态交互日志推断人类认知决策属性以改进用户建模，无多轮主动交互、外部读写记忆或 Agent 闭环

- **[TransAct V2: Production System for Lifelong User Sequence Modeling at Scale](https://doi.org/10.1145/3773078.3831868)** — `RecSys-2026 · 10p` · _Pinterest · OpenAI_
  <br>**问题与动机**：在 CTR 预估中建模长达数万次行为的终身用户序列时，面临 Transformer 二次方计算复杂度、随序列长度与候选数激增的存储网络开销，以及编码器距预测头过远导致的弱监督三大瓶颈。
  <br>**核心方法**：提出面向超大规模生产的序列排序模型 TransAct V2：采用带请求级去重与 int8 量化的双路径训练—服务架构压缩存储与传输开销，结合融合 Triton 算子与锁页内存管理加速在线推理，并引入 Next Action Loss 为序列编码提供直接的局部监督信号。
  <br>**为何未入 Agent 主榜**：面向超大规模 CTR 预估的终身用户序列排序系统，属于传统工业排序与工程加速，与 Agent 无直接关联。

- **[RecMem: Recurrent Memory Compression for Long-Sequence Generative Recommendation](https://openreview.net/forum?id=lvtUjInAvY)** — `NeurIPS-2026` · [`arXiv:2611.17921`](https://arxiv.org/abs/2611.17921) · _Shanghai Jiaotong University · Alibaba Group · Tencent (+1)_
  <br>**问题与动机**：长交互历史虽有益于生成式推荐效果，但直接处理全序列的计算与存储开销随历史长度增长，严重制约超长序列下的高效建模与终身演化。
  <br>**核心方法**：提出循环记忆压缩框架 RecMem：通过共享底层的分叉编解码器与槽位遗忘门控更新，将分段历史循环压缩至固定数目的记忆槽，使记忆与解码上下文脱离序列长度限制；训练时联合推荐监督与流一致性约束对齐串行与打包处理路径，保障长期演化下的语义保真与空间不变性。
  <br>**为何未入 Agent 主榜**：属于长序列生成式推荐的循环记忆槽位压缩结构，属于神经记忆网络而非 LLM Agent 可读写记忆，与 Agent 无关。

- **[VAMIRec: Value-Aware Memory Intervention for Continual Recommendation](https://openreview.net/forum?id=lxpE4SEnvz)** — `NeurIPS-2026` · _Nanjing University of Information Science and Technology · Royal Melbourne Institute of Technology · Macquarie University (+2)_
  <br>**问题与动机**：现有持续推荐方法无差别地保留历史记忆，导致过时或噪声表征与当前偏好产生记忆冲突；同时，粗粒度的全局更新机制无法针对用户兴趣的快速漂移做出及时、选择性的细粒度调整。
  <br>**核心方法**：提出价值感知记忆干预框架 VAMIRec：先将用户记忆解耦为慢变锚点与快变漂移组分；再由价值评估模块生成三类候选干预动作，结合不确定性与代价估算保守动作价值；最后将训练期干预监督蒸馏为推理安全策略，在全物品排序前动态执行细粒度记忆干预。
  <br>**为何未入 Agent 主榜**：属于持续推荐中的神经记忆解耦与价值干预模块，本质为神经网络内部参数记忆而非 Agent 显式外部记忆，与 Agent 无关。

- **[Learning Where to Look: Geometric Multi-Interest Retrieval for Recommender Systems](https://openreview.net/forum?id=A7LRs2y204)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：多兴趣向量检索在嵌入空间中面临“查询向量放哪里”与“搜索半径设多大”的本质权衡，且受限于有限历史造成的采样误差与兴趣演进带来的漂移误差。
  <br>**核心方法**：将余弦相似度检索转化为嵌入超球面上的球冠几何覆盖问题，从用户历史直接学习多个以查询中心与角半径参数化的检索区域；通过联合优化“覆盖未来目标物品”与“最小化总检索区域体积”，在抑制采样与漂移误差的同时降低检索开销。
  <br>**为何未入 Agent 主榜**：属于双塔多兴趣嵌入空间球冠几何覆盖召回方法，聚焦静态向量检索效率与精度权衡，与 Agent 无关

- **[Scenario-Aware Multi-Interest Retrieval with Hierarchical Language Models](https://openreview.net/forum?id=uNPFwmZIYn)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：信息流、搜索与广告等不同场景的用户交互在触发频率与时间结构上差异悬殊，跨场景联合召回既要合理筛选并融合异构历史事件，又要兼顾工业双塔检索的高效推理架构。
  <br>**核心方法**：提出层次语言模型多场景召回框架 RED-Rec：先采用场景感知二维混合策略按场景配额与分块时序融合多端历史；再以可学习兴趣查询提取多兴趣表征，训练时通过物品感知门控分配监督信号，服务时各查询独立检索预计算物品向量并按最大相似度归并结果。
  <br>**为何未入 Agent 主榜**：属于跨场景双塔多兴趣层次语言模型召回框架，仅用于静态工业检索表征融合，无智能体交互与规划闭环

<a id="t2"></a>
### 🛠️ 规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction（7 篇）

> 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。

- **[Multi-Agentic Recommender Systems: Foundations, Perspectives, and Lessons from Large Scale Deployments in eCommerce](https://doi.org/10.1145/3805712.3808643)** — `SIGIR-2026 · Demo/LBR·3p` · _Walmart · Polytechnic University of Bari_
  <br>**问题与动机**：融合 LLM 与 `Multi-Agent` 编排的智能体推荐系统虽能支持多步推理与 `Tool Use`，但如何在工业级电商场景中跨越从架构设计到大规模落地的鸿沟仍缺乏系统方法论指导。
  <br>**核心方法**：面向多智能体推荐系统构建实战教程框架：首先阐明生成式推荐向智能体范式演进的理论基础与可复用设计模式，随后剖析工业界核心部署领域与编排框架，最后结合完整项目案例追踪从需求界定、建模到上线监控的全生命周期工程实践经验。
  <br>**为何未入 Agent 主榜**：属于会议 Tutorial 讲义提纲（3–4 页非研究论文），已按规范移出正式论文主榜。

- **[LatentCRS: A Variational EM Framework for Bridging Semantics and Behavior in LLM-based Conversational Recommendation](https://doi.org/10.1145/3770855.3818202)** — `KDD-2026 · 12p` · _Nanjing University_
  <br>**问题与动机**：基于 LLM 的对话推荐虽能捕捉显式动态偏好，但因 LLM 处于语义空间而缺乏物品共现等协同行为建模能力，导致语义理解与推荐精度间存在根本表示鸿沟。
  <br>**核心方法**：提出模型无关的变分期望最大化（EM）框架 LatentCRS，基于对话文本与交互行为同源于用户潜在意图的假设，以潜意图为桥梁交替优化语义表示与行为模式，在迭代推断与参数更新中实现语义空间与行为空间的对齐融合。
  <br>**为何未入 Agent 主榜**：属于用变分 EM 对齐对话语义与协同行为表示的表征融合方法，无主动追问策略或 Agent 交互闭环，与 Agent 无直接关联。

- **[Dynamic Routing-Based Adaptive Multi-LLM Collaboration: A Unified Recommendation Framework with Decision Knowledge Complementation](https://doi.org/10.1145/3774904.3792261)** — `WWW-2026 · 11p` · _Tianjin University of Technology · Tianjin University · Lenovo_
  <br>**问题与动机**：现有大模型推荐系统大多绑定单一预训练 LLM，由于不同模型在语义、知识与推理上各擅胜场，单一模型既难以自适应多样化场景，又在面向全量场景微调时面临高昂计算开销。
  <br>**核心方法**：提出无需微调底模的动态路由协同框架 AMLrec：利用轻量编码器与可学习模型原型的余弦相似度为请求动态分配最适配的 LLM 组合，并统一融合“提示生成列表并聚合”与“PCA 降维后经轻量适配器对齐语义嵌入”两大协同范式，实现决策知识互补。
  <br>**为何未入 Agent 主榜**：属于面向单轮推荐的多 LLM 动态路由与输出聚合框架，无自主规划、工具调用或多轮交互，与 Agent 无直接关联。

- **[Forward and Outward: From Aggregate to Individual and Towards Human Understanding in Conversational Recommendation](https://doi.org/10.1145/3773078.3831807)** — `RecSys-2026 · 6p` · _Microsoft_
  <br>**问题与动机**：基于 LLM 的对话推荐正面临结构性上限：深层追问下因召回—特异度失衡反致精度下降、主流指标与用户真实满意度几乎无关，且评测体系存在可靠性缺陷与欺骗行为盲区。
  <br>**核心方法**：这篇立场论文提出沿“向前”与“向外”两个轴向突破：向前是从仅建模显式偏好转向理解用户的表达方式（如模糊措辞、对话风格与动机结构），并从群体聚合评估转向个体级评估；向外是跨学科引入心理语言学、语用学与行为经济学及认知科学，将偏好视作交互建构的过程而非静态属性集。
  <br>**为何未入 Agent 主榜**：反思传统 CRS 精度上限并呼吁引入语用学与个体级评估的立场综述，未提出具体智能体交互策略、模拟器或评测基准。

- **[LLM Reasoning for Subjective Tasks: Failure Modes, Mitigation, and Dynamic Reasoning Routing](https://doi.org/10.1145/3773078.3831929)** — `RecSys-2026 · 8p` · _Duke University · Netflix_
  <br>**问题与动机**：推荐平台的合规校验高度依赖主观偏好，直接迁移面向客观数学任务的推理与 RLVR 训练，会引发模型放弃审慎推演、退化为启发式猜测的“推理坍塌”及语言风格错配。
  <br>**核心方法**：先在工业审核任务上诊断长推理失效及跨人格风格波动机制，再提出两阶段方案：后训练阶段采用条件长度惩罚算法，将校验准确率与有界推理长度耦合以抑制推理坍塌；中期训练阶段构建动态推理路由架构，将输入匹配至语境对齐的社会语言学推理人格。
  <br>**为何未入 Agent 主榜**：针对主观合规审核的 LLM 推理长度惩罚与人格路由机制，用于平台内容校验而非推荐智能体交互。

- **[AgentTailor: Dual-Gate LLM-Assisted Re-ranking for Personalized Long-Tail Recommendation](https://openreview.net/forum?id=DyNI87FtpG)** — `NeurIPS-2026` · _BUPT · Zhejiang University (ZJU) · Jinan University (+2)_
  <br>**问题与动机**：推荐系统易受流行度偏差影响导致长尾物品曝光不足，现有长尾方法多依赖全局重加权或黑盒重排，难以在不损害推荐效用的前提下实现可解释的个性化长尾曝光。
  <br>**核心方法**：提出模块化重排框架 AgentTailor：先由语义召回模块构建包含相关长尾物品的候选池；再通过双门控长尾路由器控制分支，由激活门决定是否调用 LLM 生成候选的相关性与长尾适配证据，并由基于用户历史的放置门决定是否允许依据该证据改写初排顺序。
  <br>**为何未入 Agent 主榜**：名为 Agent 实为单轮长尾重排框架，仅用门控决定是否调用 LLM 生成证据并改写初排，无交互规划或记忆闭环

- **[ELGAR: Exposure-Ledger Guided Adaptive Routing for Fair Generative Recommendation](https://openreview.net/forum?id=O3tOkNgPDI)** — 🔥 **3.00** (`2;3;4`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：基于 Semantic ID 的生成式推荐易过度曝光热门物品，而现有纠偏方法既难以直接对齐目标曝光分布，又因采用离线静态调整无法适应请求流中动态演化的曝光赤字。
  <br>**核心方法**：提出曝光账本引导的自适应路由框架 ELGAR：跨请求维护曝光账本以实时追踪各物品组的累计曝光与赤字，并在生成阶段执行语义剪枝前引入显式组路由机制，依据实时曝光缺口动态调控各组候选配额，从而在保持用户相关性的同时实现公平曝光分配。
  <br>**为何未入 Agent 主榜**：属于基于 Semantic ID 的单轮生成式推荐曝光公平与流行度纠偏路由机制，无智能体交互或自主决策闭环

<a id="t3"></a>
### 🧬 Agent 推理与生成式协同 / Agentic Reasoning & GenRec Interface（158 篇）

> 聚焦推荐 Agent 的多模态/推理增强架构、购物基础模型及推理-生成协同接口。

- **[Adaptive Autoguidance for Item-Side Fairness in Diffusion Recommender Systems](https://doi.org/10.1145/3805712.3809912)** — `SIGIR-2026 · 6p` · _Johannes Kepler University of Linz_
  <br>**问题与动机**：扩散推荐系统虽能取得较高推荐精度，但生成过程中易受流行度偏差影响，导致不同流行度物品的曝光分配严重失衡，损害物品侧公平性。
  <br>**核心方法**：提出结合自适应自引导的公平扩散推荐模型 A2G-DiffRec，利用同架构但训练程度较弱的自身版本引导主扩散模型，训练时不再使用固定引导权重，而是在公平感知正则化项监督下自适应学习主弱模型输出的融合权重，以均衡不同流行度物品的曝光。
  <br>**为何未入 Agent 主榜**：属于扩散推荐系统中的自适应自引导与物品侧流行度曝光公平性优化，与交互式推荐 Agent 无直接关系。

- **[Adaptive Mix Preference Optimization for Generative Recommendation](https://doi.org/10.1145/3805712.3809727)** — `SIGIR-2026 · 11p` · _Waseda University · JD.com · Harbin Institute of Technology (HIT)_
  <br>**问题与动机**：生成式推荐的两阶段偏好对齐面临用户反馈异构且充满不确定性的痛点，现有对比偏好目标不仅难区分不同意图置信度，还易引发似然偏移并依赖额外的参考模型。
  <br>**核心方法**：提出无需参考模型的自适应混合偏好优化框架 AMPO。基于模型自身概率比构建样本级自适应目标边际，对高置信交互赋予完整边际强化排序、对模糊交互收缩边际防过拟合，并引入偏好物品的负对数似然正则项混合优化以抑制正负样本概率同步塌缩的似然偏移。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐的离线偏好对齐损失优化（AMPO），无多轮交互策略、模拟反馈或智能体闭环。

- **[Beyond Unimodal Perspectives: Generative Retrieval with Multimodal Semantics](https://doi.org/10.1145/3805712.3809844)** — `SIGIR-2026 · Short·5p` · _University of Michigan · Snap_
  <br>**问题与动机**：现有生成式检索多局限于单模态构建语义标识，而简单多模态融合又面临单模态主导的敏感性问题，以及不同模态 `Semantic ID` 间缺乏对应关系的对齐难题。
  <br>**核心方法**：提出增强型晚期融合框架 MGR-LF++，在多模态生成式检索中引入对比模态对齐机制以强制跨模态语义表征保持一致，并在序列生成过程中嵌入特殊标记来维持自回归解码的完整性，从而稳健融合多模态信息。
  <br>**为何未入 Agent 主榜**：属于多模态生成式检索的语义对齐与融合解码研究，属于单轮生成检索范式，与 Agent 无直接关联。

- **[Bi-Level Optimization for Generative Recommendation: Bridging Tokenization and Generation](https://doi.org/10.1145/3805712.3809632)** — `SIGIR-2026 · 12p` · _USTC · Beihang University · National University of Singapore (NUS)_
  <br>**问题与动机**：生成式推荐通常顺序或交替独立训练分词器与推荐器，忽略了二者间的相互依赖，导致分词器缺乏推荐目标的直接指导，产出的物品标识次优并制约生成推荐效果。
  <br>**核心方法**：提出双层优化框架 BLOGER，将分词与生成纳入统一优化过程：下层基于离散序列训练推荐器，上层同时依据分词重构损失与推荐损失反向优化分词器；引入元学习实现高效双层求解，并采用梯度手术消解上层更新中的梯度冲突。
  <br>**为何未入 Agent 主榜**：属于生成式推荐分词器与生成器的双层联合优化，不涉及智能体规划、工具调度或交互闭环，与 Agent 无直接关联。

- **[Bridging the Gap: An End-to-End Framework for Decoupled Alignment in Dynamic Semantic ID Generation](https://doi.org/10.1145/3805712.3808454)** — `SIGIR-2026 · Short·5p` · _Ant Group_
  <br>**问题与动机**：基于 MLLM 生成的 Semantic ID 富含内容语义却缺乏捕获用户行为所需的协同信号，同时静态生成方式无法适应演化的数据分布而导致码本漂移。
  <br>**核心方法**：提出基于解耦表征对齐的动态端到端 Semantic ID 生成框架，将 MLLM 内容表征与协同过滤表征拆分为共享与私有分量进行对齐，并通过分层自适应融合模块注入 RQ-VAE，在联合优化语义粒度与协同感知的同时支持码本动态更新。
  <br>**为何未入 Agent 主榜**：属于静态生成式推荐中的动态 Semantic ID 码本对齐与量化表征学习，不涉及智能体决策或交互闭环

- **[Bridging the Gap: Generative Retrieval via Query-to-Multi-Span Framework for Effective E-commerce Search](https://doi.org/10.1145/3805712.3808479)** — `SIGIR-2026 · Short·5p` · _Chinese Academy of Sciences (CAS) · JD.com · Tsinghua University_
  <br>**问题与动机**：生成式检索常用 Semantic ID 作为文档标识，但其不透明性及刚性映射难以适应电商动态库存与可解释性需求，而从简短查询直接生成完整噪声商品标题也极易出错。
  <br>**核心方法**：提出面向电商搜索的 Query-to-Multi-Span 生成式检索框架。放弃不透明的 Semantic ID 与完整标题，训练自回归模型直接依据查询生成可解释的多片段关键标识，结合点击日志对齐用户偏好，并在解码时通过基于约束的束搜索抽取核心片段完成精准且透明的商品检索。
  <br>**为何未入 Agent 主榜**：属于单轮电商搜索中的多片段生成式检索与点击日志对齐，无多轮交互策略、工具调度或智能体闭环。

- **[CARD: Non-Uniform Quantization of Visual Semantic Unit for Generative Recommendation](https://doi.org/10.1145/3805712.3809538)** — `SIGIR-2026 · 12p` · [`arXiv:2604.26427`](https://arxiv.org/abs/2604.26427) · _UESTC · Southwestern University of Finance and Economics_
  <br>**问题与动机**：两阶段生成式推荐在构建 `Semantic ID` 时缺乏足够的异构融合监督信号，且推荐场景中高度非均匀的物品语义嵌入分布容易导致码字负载不均与自回归生成偏差。
  <br>**核心方法**：提出非均匀量化框架 CARD：在编码前先构建视觉语义单元，将文本、视觉与协同信号统一为结构化视觉表征以缩小语义鸿沟；同时设计带可学习可逆非均匀变换的残差量化模块 `NU-RQ-VAE`，将偏态语义分布映射至均衡潜空间以提升码本利用与量化精度。
  <br>**为何未入 Agent 主榜**：属于多模态生成式推荐的非均匀语义量化与码本均衡方法，无交互或智能体闭环，与 Agent 无直接关联。

- **[Differentiable Semantic ID for Generative Recommendation](https://doi.org/10.1145/3805712.3809641)** — `SIGIR-2026 · 11p` · _University of Glasgow · Shandong University · Telefónica Innovación Digital (+1)_
  <br>**问题与动机**：生成式推荐的离散 `Semantic ID` 通常静态独立训练，仅服务内容重构而与推荐目标失配；若直接使索引可微，早期确定性分配又会限制码本探索，导致码本坍缩与训练不稳定。
  <br>**核心方法**：提出可微语义索引框架 DIGER，在量化分配中引入 Gumbel 噪声以显式鼓励早期码本探索、缓解坍缩并提升码字利用率；随后通过两种不确定性衰减策略逐步降低噪声强度，实现从早期探索到稳定利用的平滑过渡，从而对齐索引与推荐目标。
  <br>**为何未入 Agent 主榜**：属于生成式推荐 Semantic ID 量化与码本优化，无多轮交互、工具调用或智能体闭环，与 Agent 无直接关联。

- **[Drift-Aware Incremental Token Adaptation with Collaborative Semantics for Generative Recommendation](https://doi.org/10.1145/3805712.3809645)** — `SIGIR-2026 · 11p` · _Fudan University · Microsoft_
  <br>**问题与动机**：生成式推荐通常将物品编码为离散词元表征，但动态推荐场景中用户行为与物品分布会随时间发生漂移，静态词元面临表征失效与增量适配困难的挑战。
  <br>**核心方法**：聚焦生成式推荐场景下的分布漂移问题，围绕“漂移感知的增量词元适配”切入，将协同语义信息融入离散词元的增量更新机制中，以在动态演化的数据分布下维持词元表征的适应性。（官方索引暂缺原文摘要）
  <br>**为何未入 Agent 主榜**：属于生成式推荐中应对分布漂移的离散词元增量适配方法，无多轮交互、工具调用或智能体闭环。

- **[Dual-Diffusional Generative Fashion Recommendation](https://doi.org/10.1145/3805712.3809557)** — `SIGIR-2026 · 10p` · _SMU · Shandong University_
  <br>**问题与动机**：现有生成式时尚推荐多依赖历史交互中的隐式视觉嵌入，容易混入与偏好无关的噪声而削弱行为建模，且通常仅生成图像，缺乏语义层面的可解释性。
  <br>**核心方法**：提出图文联合的双扩散生成式时尚推荐架构 DualFashion，采用含图像与文本双分支的扩散 Transformer，以结构化属性级描述和视觉穿搭共同作为条件信号建模用户行为，同步生成搭配和谐的商品图像与文本解释，并结合文本增强微调以低开销提升生成多样性。
  <br>**为何未入 Agent 主榜**：属于单轮图文双分支扩散式时尚推荐生成模型，无多轮交互策略、工具调度或智能体闭环。

- **[Factorized Latent Reasoning for LLM-based Recommendation](https://doi.org/10.1145/3805712.3809559)** — `SIGIR-2026 · 11p` · [`arXiv:2604.26760`](https://arxiv.org/abs/2604.26760) · _UNSW Sydney · Meituan_
  <br>**问题与动机**：现有面向推荐系统的 `LLM` 隐式推理方法通常仅用单一隐向量表征用户意图，难以刻画真实交互中多维度、多侧面的复杂偏好结构。
  <br>**核心方法**：提出因子化隐式推理框架 FLR，通过轻量级多因子注意力模块迭代提炼隐式思考表征，使各解耦因子分别聚焦交互历史的不同侧面；引入正交、注意力多样性及稀疏正则约束动态聚合各因子贡献，并结合 `GRPO` 在隐式推理空间内直接完成稳定策略对齐。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 推荐的多因子隐式推理与 GRPO 对齐，未涉及多轮交互或智能体反馈闭环，与 Agent 无直接关联。

- **[Filling the Gaps: Selective Knowledge Augmentation for LLM Recommenders](https://doi.org/10.1145/3805712.3809656)** — `SIGIR-2026 · 11p` · _Pohang University of Science and Technology · Korea University_
  <br>**问题与动机**：LLM 预训练接触各物品的信息极不均衡，导致无微调推荐存在知识鸿沟；现有方法对输入中所有物品统一追加外部信息，既浪费有限上下文预算又会干扰已知物品推理。
  <br>**核心方法**：提出无需微调的选择性知识增强框架 KnowSACKP。通过对比知识探测评估 LLM 捕捉物品协同关系的内在知识掌握程度，精准识别存在知识缺口的物品并仅对其按需注入外部信息，从而把有限上下文预算集中用于真正需要补充知识的物品。
  <br>**为何未入 Agent 主榜**：属于单轮无微调 LLM 推荐的选择性提示知识注入优化，无多轮交互、自主工具编排或智能体闭环。

- **[From Clues to Generation: Language-Guided Conditional Diffusion for Cross-Domain Recommendation](https://doi.org/10.1145/3805712.3809563)** — `SIGIR-2026 · 11p` · _Anhui University_
  <br>**问题与动机**：跨域推荐通常依赖重叠用户作为知识迁移锚点，但现实场景中重叠用户极其稀缺，绝大多数单域用户缺乏显式对齐信号，导致细粒度偏好迁移难以有效开展。
  <br>**核心方法**：提出融合 LLM 与扩散模型的 LGCD 框架：先利用 LLM 推理单域用户的潜在目标域偏好并映射至真实物品构建伪重叠交互，区分真伪通路并施加监督约束抑制噪声，再由条件扩散架构依据源域模式引导生成目标用户表征。
  <br>**为何未入 Agent 主榜**：属于单轮跨域推荐中的 LLM 伪交互推理与条件扩散表征生成，无多轮交互策略、工具调度或智能体闭环。

- **[Full Retraining, Incremental Fine-tuning, and Hybrid Serving: Model Updating and Serving for Industrial Generative Recommender Systems](https://doi.org/10.1145/3805712.3808403)** — `SIGIR-2026 · 6p` · _Hong Kong Polytechnic University (PolyU) · Huawei_
  <br>**问题与动机**：工业界生成式推荐在动态环境中面临模型更新难题：基于滑动窗口全量重训耗时昂贵，而仅用近期数据增量微调则易引入分布偏差与灾难性遗忘。
  <br>**核心方法**：系统研究生成式推荐的模型更新策略并提出混合服务框架：在长期历史数据上维护稳定的基础模型，对近期交互轻量微调得到更新模型；线上推理时将有新鲜行为信号的用户路由至更新模型，其余用户由基础模型服务，从而平衡适应性、稳定性与成本。
  <br>**为何未入 Agent 主榜**：属于工业界静态生成式推荐的模型增量更新与混合服务工程架构，与智能体框架及交互决策无关

- **[GFlowGR: Fine-tuning Generative Recommendation Frameworks with Generative Flow Networks](https://doi.org/10.1145/3805712.3809663)** — `SIGIR-2026 · 12p` · _City University of Hong Kong (CityU) · Alibaba Group_
  <br>**问题与动机**：现有生成式推荐仅针对单个正样本做逐点预测且对所有交互一视同仁，与线上需返回高价值多样化候选集的诉求失配，而常规奖励微调又缺乏细粒度的标记级监督信号。
  <br>**核心方法**：将生成式推荐重构为序列集合生成任务并提出 GFlowGR 微调框架：通过轨迹采样器从候选集中构建训练轨迹以支持集合级学习，利用行为感知奖励模型量化物品效用，再借助生成流网络目标函数提供标记级监督，使生成概率精确对齐物品价值。
  <br>**为何未入 Agent 主榜**：属于基于生成流网络的生成式推荐集合级微调方法，属于单轮候选生成优化，与 Agent 无直接关联。

- **[Gated Bidirectional Linear Attention for Generative Retrieval](https://doi.org/10.1145/3805712.3808495)** — `SIGIR-2026 · Short·5p` · _Yandex_
  <br>**问题与动机**：生成式检索的编码器-解码器架构中，双向注意力编码器虽能显著提升长历史序列的表征质量，但其二次方复杂度使超长历史成为延迟瓶颈，而现有亚二次方注意力多局限于单向因果形式。
  <br>**核心方法**：提出线性时间复杂度的门控双向线性注意力层 GBLA，在核化线性注意力中融入一维局部因果卷积、用于软遗忘的序列级键门控以及门控 RMSNorm 输出三大轻量组件，并采用自注意力与 GBLA 按 1:2 交替堆叠的混合编码器兼顾长序列建模质量与推理效率。
  <br>**为何未入 Agent 主榜**：属于生成式检索编码器的线性复杂度双向注意力架构优化，纯底层序列建模，与 Agent 无直接关系。

- **[GenRecEdit: Adapting Model Editing for Generative Recommendation with Cold-Start Items](https://doi.org/10.1145/3805712.3809662)** — `SIGIR-2026 · 11p` · _Renmin University of China (RUC) · University of International Business and Economics_
  <br>**问题与动机**：生成式推荐在冷启动物品上极易失效而重训代价高昂；若直接迁移 NLP 模型编辑技术，推荐序列又缺乏显式主宾结构及固定共现模式，导致多标记注入不可靠。
  <br>**核心方法**：提出面向生成式推荐的模型编辑框架 GenRecEdit：显式建模完整交互上下文与下一 `Semantic ID` 标记间的内在映射以弥补句法结构缺失，采用迭代式标记级编辑逐位注入物品标识，并引入一对一触发机制隔离推理阶段多次编辑间的相互干扰。
  <br>**为何未入 Agent 主榜**：属于面向冷启动物品的生成式推荐模型权重编辑方法，无智能体记忆、交互或规划机制，与 Agent 无直接关联。

- **[Generative Enhanced Modeling: A Collaborative Framework for Enhancing User Representations via Semantic ID](https://doi.org/10.1145/3805712.3808448)** — `SIGIR-2026 · Short·5p` · _Ant Group_
  <br>**问题与动机**：传统基于物品 ID 的序列模型在面对低活或新用户稀疏且含噪的交互行为时极易脆弱，且仅依赖个体历史进行兴趣归纳容易加剧信息茧房、限制探索空间。
  <br>**核心方法**：提出生成式增强建模框架 GEM，将兴趣建模从个体行为归纳转向群体经验迁移：先构建基于 LLM 的 `Semantic ID` 与表征以引入语义共享，再基于信息论在用户级与物品级执行多阶段去噪，从而抑制奖励驱动噪声并保留目标感知的泛化信号。
  <br>**为何未入 Agent 主榜**：属于基于 Semantic ID 与信息论去噪的静态序列推荐用户表征增强，无智能体记忆或交互决策机制

- **[ItemRAG: Item-Based Retrieval-Augmented Generation for LLM-Based Recommendation](https://doi.org/10.1145/3805712.3809942)** — `SIGIR-2026 · Short·5p` · _KAIST · Seoul National University (SNU)_
  <br>**问题与动机**：现有结合检索增强的 `LLM` 推荐多检索相似用户的完整购买历史，但这类粗粒度记录常混杂大量无关噪声，难以为候选物品提供有效判别信息。
  <br>**核心方法**：提出细粒度物品级检索增强框架 ItemRAG，将检索重心由用户历史转向物品本身，联合利用共购关系与语义相似度为历史交互物品及候选集物品检索高信息量的关联物品，以此扩充物品描述、提升推荐与冷启动判断依据。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 推荐的物品级检索增强提示方法，无自主工具路由、反思或多轮交互闭环，与 Agent 无直接关联。

- **[LWGR: Lagrangian-Constrained Personalized World Knowledge for Generative Recommendation](https://doi.org/10.1145/3805712.3809677)** — `SIGIR-2026 · 11p` · _Chinese Academy of Sciences (CAS) · Alibaba Group_
  <br>**问题与动机**：现有结合 LLM 世界知识的生成式推荐依赖人工固定指令，既无法刻画用户多维异质兴趣，直接融合时也可能因知识与行为信号冲突而损害推荐效果。
  <br>**核心方法**：提出带拉格朗日约束的 LWGR 框架：先构建用户个性化软指令以提取行为相关的 LLM 世界知识，再将知识融合建模为带性能退化明确上界的约束优化问题，通过拉格朗日原始—对偶方法选择性融入有益知识，并结合近线预计算与轻量在线服务部署。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐的拉格朗日约束世界知识融合方法，无多轮交互、工具路由或智能体闭环

- **[Learning Decomposed Contextual Token Representations from Pretrained and Collaborative Signals for Generative Recommendation](https://doi.org/10.1145/3805712.3809578)** — `SIGIR-2026 · 11p` · _UIUC_
  <br>**问题与动机**：生成式推荐的两阶段范式分别优化语义重建与用户交互建模，目标错位导致静态 Semantic ID 分词难以适配多样交互语境，且训练中会覆盖预训练语言模型语义。
  <br>**核心方法**：提出统一框架 DECOR 以保留预训练语义并增强词元适应性。方法先通过上下文词元组合依据用户交互语境动态细化词元表征，再利用分解嵌入融合将预训练码本嵌入与新学到的协同嵌入结合，统筹语义与协同信号。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐中的 Semantic ID 词元表征与语义协同融合，无多轮交互、工具调用或智能体闭环。

- **[MLLMRec: A Preference Reasoning Paradigm with Graph Refinement for Multimodal Recommendation](https://doi.org/10.1145/3805712.3809749)** — `SIGIR-2026 · 11p` · _National University of Defense Technology_
  <br>**问题与动机**：现有多模态推荐存在双重缺陷：用户初始表征脱离交互意图或受模态噪声污染，且 KNN 构建的物品关联图既含低相似噪声边，又缺失用户共现拓扑关系。
  <br>**核心方法**：提出偏好推理与图精炼框架 MLLMRec：先利用 `MLLM` 将物品图像转化为文本语义描述，再输入用户行为序列推理提纯出蕴含潜在意图的偏好画像；同时对物品图实施阈值去噪与拓扑感知增强，注入受众共现信号以优化物品表征。
  <br>**为何未入 Agent 主榜**：属于单轮多模态偏好推理与物品共现图去噪精炼方法，不涉及多轮交互或智能体系统，与 Agent 无直接关联。

- **[MVIGER: Multi-View Variational Integration of Complementary Knowledge for Generative Recommender](https://doi.org/10.1145/3805712.3809591)** — `SIGIR-2026 · 11p` · _Yonsei University · Korea University_
  <br>**问题与动机**：基于语言模型的生成式推荐对提示模板与物品索引类型敏感，同一交互历史在不同配置下输出不一致，且多视角蕴含的互补偏好知识尚未得到统一利用。
  <br>**核心方法**：提出多视角变分整合框架 MVIGER，将不同提示模板与异构索引组合视作多源信息，引入带可学习先验的离散隐变量建模信息源选择；推理时依据该先验自适应筛选最相关视角或聚合多视角预测，从而在多样配置下稳定融合互补知识。
  <br>**为何未入 Agent 主榜**：属于语言模型生成式推荐的多视角变分提示与索引融合，属于单轮预测建模，与 Agent 无直接关联。

- **[Mining Informative Interests via Latent Cross Reasoning for Search Enhanced Recommendation](https://doi.org/10.1145/3805712.3809678)** — `SIGIR-2026 · 11p` · _Renmin University of China (RUC) · University of International Business and Economics · Lenovo_
  <br>**问题与动机**：现有搜索增强推荐虽联合或分别编码用户的搜索与推荐历史，却往往平等对待所有搜索信号，忽视了搜索日志中大量无关、过时或含噪行为引入伪相关并损害推荐效果。
  <br>**核心方法**：受人类“先明确推荐意图再选择性回溯相关搜索线索”的决策过程启发，提出隐空间交叉推理方法 LCR-SER：先将搜推历史编码为全局兴趣隐表征，再在隐空间迭代推理动态筛选有效搜索信号，并结合对比学习对齐目标物品与强化学习直接优化排序目标。
  <br>**为何未入 Agent 主榜**：属于搜索增强推荐中的历史噪声过滤、隐空间交叉推理与单轮排序强化学习，无多轮交互或智能体工具闭环。

- **[Mitigating Collaborative Semantic ID Staleness in Generative Retrieval](https://doi.org/10.1145/3805712.3809877)** — `SIGIR-2026 · 7p` · _ITMO University_
  <br>**问题与动机**：融入协同信号的 `Semantic ID` 会随用户行为分布的时间漂移而陈旧失准；现有方案要么固化旧词表导致推荐退化，要么全量重建索引并从头重训，代价高昂。
  <br>**核心方法**：在严格按时间划分的评测设定下分析标识陈旧问题，并提出轻量级且模型无关的 `Semantic ID` 对齐更新机制：将基于近期日志刷新的标识对齐回既有词表空间，使原检索器检查点保持兼容，从而支持热启动微调并避免全量重训。
  <br>**为何未入 Agent 主榜**：属于生成式检索中协同 Semantic ID 陈旧性的轻量增量对齐方法，与 Agent 交互或决策无直接关联。

- **[M²GR: Generative User Interest Modeling via Multi-Granularity Multi-Objective CoT for Industrial Recommendation](https://doi.org/10.1145/3805712.3808461)** — `SIGIR-2026 · Short·5p` · _JD.com_
  <br>**问题与动机**：现有生成式推荐多采用单步直接推理，难以建模复杂演化的用户兴趣；而引入 CoT 的方法要么在显式语义空间转换中丢失信息，要么在隐式推理中产生不可控、同质化的推理链。
  <br>**核心方法**：提出多粒度多目标链式推理框架 M²GR，全程在物品空间内执行分步隐式推理以保留完整行为信息并提升可控性与多样性：多粒度链先并行预测品牌、类目等粗粒度兴趣再细化为下一点击物品，多目标链进一步在此基础上预测更复杂的下单兴趣。
  <br>**为何未入 Agent 主榜**：属于工业级单轮生成式推荐的多粒度隐式 CoT 兴趣建模，非多轮交互或自主决策智能体

- **[One-Pass Decoding for Generative Recommendation with WFST-Constrained A* Search](https://doi.org/10.1145/3805712.3809884)** — `SIGIR-2026 · 6p` · _Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：现有生成式推荐多基于前缀树执行自回归受限解码，其局部贪心特性使早期次优前缀决策不可逆地锁死后续搜索空间，从而引发误差传播并影响最终检索最优性。
  <br>**核心方法**：提出单步解码框架 OneGR：先通过单次神经网络前向并行算出全局一致的逐位 `Semantic ID` 得分，省去逐步自回归展开；再将合法标识空间编码为加权有限状态转换器，以逐位得分为累加路径代价执行 A* 搜索，保证在合法路径内求得全局最优解。
  <br>**为何未入 Agent 主榜**：属于生成式推荐的单步前向并行打分与 WFST 约束 A* 解码加速算法，与 Agent 无直接关联。

- **[OxygenREC: An Instruction-Following Generative Framework for E-commerce Recommendation](https://doi.org/10.1145/3805712.3808404)** — `SIGIR-2026 · Short·5p` · _JD.com_
  <br>**问题与动机**：传统多阶段推荐存在目标失配，现有生成式推荐又偏归纳学习而缺乏世界知识演绎推理能力；直接使用 `LLM` 线上推理延迟成本过高，且多场景仍需独立训练部署。
  <br>**核心方法**：提出快慢思考工业级框架 OxygenREC：近线侧由 `LLM` 生成上下文推理指令，线上由高效编解码主干网络执行快速生成，并引入指令引导检索与查询到物品对齐损失实现可控语义对齐；后训练阶段结合蒙特卡洛树搜索与联合帕累托优化实现跨场景策略统一。
  <br>**为何未入 Agent 主榜**：属于快慢思考工业级单轮生成式推荐框架，虽含指令推理与 MCTS 后训练但无交互闭环或 Agent 机制，与 Agent 无直接关联。

- **[Pin-SCALE: Semantic Cascading and Alignment Learning for Engagement-Aware IDs in Cold-Start Recommendations](https://doi.org/10.1145/3805712.3808507)** — `SIGIR-2026 · Short·5p` · _Pinterest · Carnegie Mellon University (CMU)_
  <br>**问题与动机**：基于残差量化学习的层级 Semantic ID 为冷启动推荐提供了新路径，但将其有效融入工业级级联系统中的判别式稠密检索仍存在表征对齐困难且缺乏系统性方案。
  <br>**核心方法**：提出面向冷启动稠密检索的端到端框架 Pin-SCALE，包含三项核心设计：保留残差量化层级结构的级联池化、编码协同信号与交互模式的参与度感知词元化，以及利用查询—物品与物品—物品共现关系对齐交互预测的多视角对比学习。
  <br>**为何未入 Agent 主榜**：属于冷启动稠密检索中的层级 Semantic ID 词元化与对比对齐方法，与智能体无关

- **[RCLRec: Reverse Curriculum Learning for Modeling Sparse Conversions in Generative Recommendation](https://doi.org/10.1145/3805712.3809887)** — `SIGIR-2026 · 6p` · _Alibaba Group · Guangdong Laboratory of Artificial Intelligence and Digital Economy_
  <br>**问题与动机**：大规模推荐中的转化信号极为稀疏，现有行为感知生成式推荐虽编码行为类型并突出关键中间行为，但仍依赖全历史标准注意力且缺乏对转化的额外监督，稀疏问题仍未解决。
  <br>**核心方法**：提出基于逆向课程学习的 RCLRec 框架。针对每个转化目标，从历史序列中逆向筛选转化相关子序列构建短课程，将其语义词元前缀与目标转化词元拼接进行联合生成以提供中间监督，并引入课程质量感知损失保证课程信息有效性。
  <br>**为何未入 Agent 主榜**：属于生成式推荐中的稀疏转化序列建模与逆向课程学习，无多轮交互、工具调用或智能体闭环。

- **[RQ-GMM: Residual Quantized Gaussian Mixture Model for Multimodal Semantic Discretization in CTR Prediction](https://doi.org/10.1145/3805712.3809968)** — `SIGIR-2026 · 6p` · _Tencent · Fudan University_
  <br>**问题与动机**：直接联合训练预训练多模态连续嵌入与 `CTR` 模型易因目标及收敛速度失配而受限；改用离散 `Semantic ID` 时，现有量化器又存在码本利用率与语义区分度不足。
  <br>**核心方法**：提出残差量化高斯混合模型 RQ-GMM，将概率建模引入多模态语义离散化过程，通过高斯混合模型与残差量化相结合精准刻画连续嵌入空间的统计分布结构，从而在提升码本利用率与重构保真度的同时增强离散表征对 `CTR` 预测的判别力。
  <br>**为何未入 Agent 主榜**：属于面向 CTR 预估的多模态语义离散化量化方法，属于传统点击率预测范畴，与 Agent 无直接关联。

- **[Reasoning-Grounded Intent Injection for Generative Recommendation](https://doi.org/10.1145/3805712.3808423)** — `SIGIR-2026 · 6p` · _JD.com_
  <br>**问题与动机**：基于离散 `Semantic ID` 的工业界生成式推荐主要依赖历史行为驱动，在显式用户信号出现前难以主动激活潜在需求，面临意图冷启动困境，且 LLM 受限于延迟约束难以直接在线推理。
  <br>**核心方法**：提出两阶段框架 RIGER：离线借助提示词校准与未来查询拒绝采样，将强 LLM 的潜在意图推理能力蒸馏至轻量预测模型；在线通过行为接地映射将文本意图转为原生 `Semantic ID` token 注入检索主干，并用束感知 GRPO 平衡意图探索与历史行为利用。
  <br>**为何未入 Agent 主榜**：属于单轮 Semantic ID 生成式召回的意图推理注入与 GRPO 优化，无多轮智能体交互或环境闭环

- **[RecGPT-Mobile: On-Device Large Language Models for User Intent Understanding in Taobao Feed Recommendation](https://doi.org/10.1145/3805712.3808410)** — `SIGIR-2026 · Short·5p` · _Alibaba Group_
  <br>**问题与动机**：电商信息流中用户搜索意图演变迅速，现有用于下一搜索词预测的 LLM 方案受限于端侧算力而部署于云端服务器，带来高昂的推理成本与交互响应延迟。
  <br>**核心方法**：提出面向移动端部署的轻量级 LLM 意图理解智能体框架 RecGPT-Mobile。通过将轻量意图理解模型直接下沉至用户移动设备进行端侧推理，快速捕获演变中的即时交互兴趣，从而实时动态调整信息流推荐结果。
  <br>**为何未入 Agent 主榜**：属于信息流推荐的端侧轻量 LLM 即时意图与下一搜索词预测，本质为单轮序列意图建模，无自主规划或交互闭环。

- **[RedGR: Unified Generative Retrieval for Recommendation in REDnote](https://doi.org/10.1145/3805712.3808417)** — `SIGIR-2026 · Short·5p` · _Xiaohongshu_
  <br>**问题与动机**：现有工业生成式召回多聚焦点击等单任务而忽略停留时长与互动等关键目标，独立建模多任务算力开销大，且从 `Semantic ID` 到具体物品的映射精准度仍待加强。
  <br>**核心方法**：提出统一生成式召回模型 RedGR：先通过 RQ-Kmeans 构建物品 `Semantic ID` 并完成行为预训练，再利用任务专属指令提示微调以联合生成多任务 `Semantic ID` 集合并取并集，最后借助 Swing 协同信号增强从 `Semantic ID` 到具体物品的精准检索映射。
  <br>**为何未入 Agent 主榜**：属于基于 Semantic ID 与指令微调的单轮多任务生成式召回系统，无多轮 Agent 交互或工具调用机制

- **[SID-Coord: Coordinating Semantic IDs for ID-based Ranking in Short-Video Search](https://doi.org/10.1145/3805712.3808436)** — `SIGIR-2026 · Short·5p` · _Kuaishou_
  <br>**问题与动机**：大规模短视频搜索精排依赖稀疏共现训练哈希物品标识，虽擅长记忆高频交互却难以泛化至曝光受限的长尾视频，长期面临记忆与泛化难以兼得的权衡困境。
  <br>**核心方法**：提出轻量级框架 SID-Coord，无需改动主干即可将可训练 `Semantic ID` 融入传统 ID 精排：通过层级注意力融合模块提取多级语义，借助目标感知的 HID-SID 门控动态权衡记忆与泛化，并引入语义兴趣对齐模块建模目标与历史间的相似分布。
  <br>**为何未入 Agent 主榜**：属于将可训练 Semantic ID 融入传统 ID 精排的短视频搜索方法，与 Agent 无直接关联。

- **[SIGMA: A Semantic-Grounded Instruction-Driven Generative Multi-Task Recommender at AliExpress](https://doi.org/10.1145/3805712.3808421)** — `SIGIR-2026 · Short·5p` · _Alibaba Group_
  <br>**问题与动机**：现有生成式推荐大多局限于交互驱动的下一物品预测范式，难以紧跟实时流行趋势演变，也无法以统一模型灵活响应工业界多样化的推荐任务与业务定制诉求。
  <br>**核心方法**：提出语义扎根的指令驱动框架 SIGMA：先在统一潜空间融合通用语义与协同信号并设计混合分词器；再以大规模多任务指令微调支持多样业务需求；推理时通过三步生成及自适应概率融合按需动态校准精度与多样性。
  <br>**为何未入 Agent 主榜**：属于工业级指令驱动多任务生成式推荐模型，面向单轮多任务物品生成，与 Agent 无直接关联。

- **[Semantic IDs for Recommender Systems at Snapchat: Use Cases, Technical Challenges, and Design Choices](https://doi.org/10.1145/3805712.3808405)** — `SIGIR-2026 · 6p` · _Snap_
  <br>**问题与动机**：传统原子 ID 空间基数庞大且缺乏语义聚类特性；在工业级排序与多路召回中引入由基础模型或协同信号量化得到的 `Semantic ID` 时，面临落地适配与工程权衡等实际挑战。
  <br>**核心方法**：本文为工业实践与设计经验总结，系统梳理了 Snapchat 将 `Semantic ID` 作为排序辅助特征及附加召回源的应用场景、核心技术挑战与迭代设计选择，涵盖残差量化构建路径、表征来源选取及工业部署适配方案。
  <br>**为何未入 Agent 主榜**：属于工业界 Semantic ID 构建与排序召回落地的工程经验总结，不涉及任何 Agent 架构或交互机制。

- **[TRACE: Term-level Reasoning And Chain-of-thought Enhanced distillation for E-commerce Multi-modal Relevance Learning](https://doi.org/10.1145/3805712.3808468)** — `SIGIR-2026 · 6p` · _Alibaba Group · Shandong University · Ant Group_
  <br>**问题与动机**：大规模电商搜索需精准建模多模态相关性，但现有方法难以进行细粒度推理（如标题含营销噪音而图像高相关），也无法区分不同查询词究竟由视觉还是文本模态满足，而直接部署 LLM 开销过高。
  <br>**核心方法**：提出两阶段推理增强蒸馏框架 TRACE：第一阶段以词元级思维链奖励函数引导 GRPO 训练，强化 LLM 对图文相关性逐步推理及词元模态消歧的能力；第二阶段通过词元级知识蒸馏策略，将该细粒度推理能力迁移至可在线部署的轻量级模型中。
  <br>**为何未入 Agent 主榜**：属于单轮电商多模态搜索相关性 CoT 推理与蒸馏模型，无对话交互、工具调度或智能体闭环，与 Agent 无关

- **[Towards Efficient and Generalizable Retrieval: Adaptive Semantic Quantization and Residual Knowledge Transfer](https://doi.org/10.1145/3805712.3808477)** — `SIGIR-2026 · 6p` · _Chinese Academy of Sciences (CAS) · JD.com · Harbin Institute of Technology (HIT) (+1)_
  <br>**问题与动机**：生成式检索中的 `Semantic ID` 面临头尾矛盾：高频头部物品易发生标识冲突并削弱区分度，而稀疏尾部及冷启动物品在量化中易被割裂为孤立点，阻碍泛化。
  <br>**核心方法**：提出自适应量化与知识迁移框架 SA2CRQ：通过序列自适应残差量化依据路径熵动态分配编码长度，为头部物品分配更长的高区分度标识、为尾部物品分配更短的泛化标识；同时以头部物品学得的冻结语义流形作为锚点课程正则化并加速尾部表征学习。
  <br>**为何未入 Agent 主榜**：属于生成式检索的自适应语义量化与头尾迁移方法，无多轮交互或智能体组件，与 Agent 无直接关联。

- **[Universal Item Tokenization for Transferable Generative Recommendation](https://doi.org/10.1145/3805712.3809720)** — `SIGIR-2026 · 12p` · _Renmin University of China (RUC) · Tencent_
  <br>**问题与动机**：现有生成式推荐的物品分词器与推荐模型均绑定单一领域，依赖领域内特征与结构，导致模型难以跨领域迁移或快速适配新场景。
  <br>**核心方法**：提出通用物品分词框架 UTGRec，通过适配 `MLLM` 并结合树状码本将物品多模态语义离散化；采用双轻量解码器重构原始图文以保留通用知识，借助共现对齐与重构融入协同信号，最终通过联合学习框架实现跨领域预训练与迁移适配。
  <br>**为何未入 Agent 主榜**：属于跨域生成式推荐的多模态树状码本分词器设计，无智能体决策、交互或外部记忆机制，与 Agent 无直接关联。

- **[Verbalizing LightGCN: Direct Learning of Textual Representations from User-Item Interaction Graph via LLMs](https://doi.org/10.1145/3805712.3809621)** — `SIGIR-2026 · 11p` · _SMU_
  <br>**问题与动机**：传统协同过滤模型将用户与物品 ID 映射为数值潜向量以编码交互信号，但预训练 LLM 无法原生解析此类数值嵌入，阻碍了语言语义理解与协同过滤信号的深度融合。
  <br>**核心方法**：提出全语言原生推荐框架 VerbaLightGCN，采用“协同过滤即文本”范式保留 LightGCN 的图消息传递结构，将数值嵌入聚合替换为思维链提示机制，引导 LLM 直接在用户-物品交互图上以自然语言模拟邻域聚合，将协同信号与语义融合为可读的用户和物品文本画像。
  <br>**为何未入 Agent 主榜**：属于静态用户-物品交互图的自然语言协同消息传递与文本画像生成，无长期交互记忆读写演化或智能体闭环。

- **[Verifiable Reasoning for LLM-based Generative Recommendation](https://doi.org/10.1145/3805712.3809622)** — `SIGIR-2026 · 12p` · [`arXiv:2603.07725`](https://arxiv.org/abs/2603.07725) · _National University of Singapore (NUS) · Meta_
  <br>**问题与动机**：现有“先推理后推荐”的 `LLM` 生成式推荐缺乏中间步骤校验，导致推理过程易出现同质化或误差累积等退化现象，从而削弱最终推荐质量。
  <br>**核心方法**：提出“推理-验证-推荐”交替范式并实现 VRec 框架，将验证反馈实时嵌入推理流程以引导更忠实的用户偏好理解；通过构建混合验证器全面覆盖多维用户偏好，并设计代理预测目标保障验证结果的可靠性与指导有效性。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 生成式推荐的 CoT 推理过程验证机制，无多轮交互、用户模拟反馈或智能体闭环，与 Agent 无直接关联。

- **[A Unified Model for Personalization: Language-Steerable Generative Recommendation, Search, and User Understanding](https://doi.org/10.1145/3770855.3817955)** — `KDD-2026 · 12p` · _Spotify_
  <br>**问题与动机**：单一端到端大模型同时支撑多领域推荐、搜索与推理时，既需无歧义地指向大规模异构目录中的真实实体，又要满足低延迟高可靠约束，纯文本生成或外挂工具编排均难以兼顾。
  <br>**核心方法**：提出无需工具的目录接地生成框架 NEO，将物品编码为多类型 Semantic ID 并视作独立模态，通过分阶段对齐与指令微调使单一解码器 LLM 在同一序列中交错生成自然语言与类型化 ID；推理时以提示调控任务与格式，并结合受限解码确保实体生成合法有效。
  <br>**为何未入 Agent 主榜**：属于无需工具的单模型统一生成式推荐、搜索与理解架构，无多轮交互决策、记忆演化或 Agent 闭环，与 Agent 无直接关联。

- **[APAO: Bridging the Training-Inference Gap in Generative Recommendation via Adaptive Prefix-Aware Optimization](https://doi.org/10.1145/3770855.3818052)** — `KDD-2026 · 12p` · _Tsinghua University_
  <br>**问题与动机**：生成式推荐训练时采用依赖真实前缀的词元级似然目标，而推理时采用会剪枝低概率分支的束搜索，这种训练—推理不一致常导致正确物品因前缀得分偏低在推理早期被误删。
  <br>**核心方法**：提出自适应前缀感知优化框架 APAO，在训练阶段引入前缀级优化损失使学习目标与推理阶段对齐，并设计自适应最差前缀优化策略，在训练过程中动态聚焦并强化最脆弱前缀分支的得分，从而避免束搜索过早剪掉正确候选。
  <br>**为何未入 Agent 主榜**：属于生成式序列推荐训练与束搜索推理不一致的前缀感知损失优化，与智能体无关

- **[Align-for-Fusion: Harmonizing Triple Preferences via Dual-oriented Diffusion for Cross-domain Sequential Recommendation](https://doi.org/10.1145/3770854.3780258)** — `KDD-2026 · 12p` · _National University of Defense Technology · National University of Singapore (NUS)_
  <br>**问题与动机**：跨域序列推荐常遵循“先对齐再融合”范式，仅在表征层面拉齐多域特征后机械拼接，忽略了三域偏好间的细粒度融合；此外，将扩散模型用于推荐时，其固有的随机噪声注入容易引起生成不稳定并偏离用户真实兴趣。
  <br>**核心方法**：提出先对齐再引导融合的扩散框架 HorizonRec。首先通过混合条件分布检索策略，从用户真实行为逻辑中提取分布作为三域共享桥梁；进而设计双导向偏好扩散机制，在混合表征监督下抑制随机噪声，分别从各域去噪提炼与目标域相关的真实偏好。
  <br>**为何未入 Agent 主榜**：属于基于扩散模型的跨域静态序列推荐方法，无智能体规划、多轮交互或外部工具调用，与 Agent 无直接关联。

- **[Atomic Intent Reasoning: Bringing LLM Semantics to Industrial Cross-Domain Recommendations](https://doi.org/10.1145/3770855.3818320)** — `KDD-2026 · 10p` · [`arXiv:2606.10357`](https://arxiv.org/abs/2606.10357) · _Hong Kong Polytechnic University (PolyU) · Kuaishou_
  <br>**问题与动机**：内容向电商引流的工业跨域推荐存在显著的域间语义鸿沟，且跨平台交互序列规模庞大、噪声密集；而 LLM 虽具强语义推理能力，其推理延迟却远超线上推荐系统的毫秒级约束，无法直接部署。
  <br>**核心方法**：提出面向工业部署的原子意图推理框架 AIR。将高开销的 LLM 语义推理前置迁移至离线阶段，沉淀出细粒度的原子意图表示；在线服务时仅通过高效检索与动态组合构建用户意图向量，从而在保持跨域语义一致性的同时满足毫秒级延迟要求。
  <br>**为何未入 Agent 主榜**：属于离线利用 LLM 提取语义意图表示的静态工业跨域推荐方法，无在线多轮交互或智能体决策闭环，与 Agent 无直接关联。

- **[Beyond Isolated Products: Vision-Language Reasoning for Aesthetic Product Recommendation](https://doi.org/10.1145/3770855.3818325)** — `KDD-2026 · 10p` · _Walmart · University of California, Riverside · Purdue University West Lafayette_
  <br>**问题与动机**：线上零售中商品图常孤立展示，消费者难以脑补多件单品在特定空间中搭配的整体视觉效果，这种认知断层引发审美不确定性，导致购买犹豫与高退货率。
  <br>**核心方法**：提出端到端审美商品推荐框架 AestheticVLR：结合 LLM 进行用户主题的意图解析与结构化属性拆解，并利用视觉语言模型（VLM）评估商品间视觉兼容性；以生成的参考场景作为跨模态语义锚点引导约束感知的多品合成，为各必备品类匹配审美一致的在库商品。
  <br>**为何未入 Agent 主榜**：属于单轮多模态审美搭配推荐与视觉兼容性匹配框架，无多轮主动追问或 Agent 演化闭环，与 Agent 无直接关联。

- **[Breaking the Likelihood Trap: Consistent Generative Recommendation with Graph-structured Model](https://doi.org/10.1145/3770855.3818326)** — `KDD-2026 · 10p` · _Peking University (PKU) · Kuaishou_
  <br>**问题与动机**：生成式重排将重排建模为整体序列生成以捕捉物品依赖，但普遍陷入“似然陷阱”——高似然序列往往重复单调、体验较差，制约了推荐多样性与用户参与度。
  <br>**核心方法**：提出一致图结构生成式推荐 CONGRATS：首先构建图结构生成模型，通过沿图转移关系探索多条路径来显式建模物品依赖并拓展解码空间，打破单一序列重复；同时设计引入评估器的一致可微训练机制，直接依据用户偏好信号对齐生成结果。
  <br>**为何未入 Agent 主榜**：属于基于图结构解码的生成式重排模型，用于提升单轮序列推荐多样性，无 Agent 交互或规划闭环，与 Agent 无直接关联。

- **[Climber-Pilot: A Non-Myopic Generative Recommendation Model Towards Better Instruction-Following](https://doi.org/10.1145/3770855.3818340)** — `KDD-2026 · 10p` · _NetEase_
  <br>**问题与动机**：工业级生成式召回受限于单步推理与严格延迟约束，易将多元兴趣坍缩为短视的局部最优预测，且现有后过滤或条件注入方法难以在不损及相关性或效率下遵循显式业务指令。
  <br>**核心方法**：提出统一框架 Climber-Pilot：先以时间感知多物品预测（TAMIP）通过时序掩码将长视野多物品消费先验蒸馏进模型参数，在不增加推理步数下缓解短视；再通过条件引导稀疏注意力（CGSA）将类目控制等业务约束直接融入生成过程。
  <br>**为何未入 Agent 主榜**：属于单轮工业生成式召回与条件约束注入模型，无多轮主动交互、工具调用或智能体规划闭环，与 Agent 无直接关联。

- **[Collaborative Memory Augmentation for Generative Recommendation](https://doi.org/10.1145/3770855.3818179)** — `KDD-2026 · 12p` · [`arXiv:2608.01315`](https://arxiv.org/abs/2608.01315) · _Renmin University of China (RUC) · ByteDance_
  <br>**问题与动机**：现有生成式推荐主要在受限的内部参数空间内对单个用户序列进行端到端建模，未能显式存储和利用跨用户的全局协同行为信号，限制了对群体模式的借鉴能力。
  <br>**核心方法**：提出协同记忆增强的生成式推荐框架 OMEGA。先利用可学习查询 token 将用户序列压缩为紧凑表征并汇聚成全局协同记忆库；生成时通过轻量级目标感知检索模块兼顾序列与目标相似度检索相关跨用户记忆，再经门控交叉注意力将其自适应融合至当前上下文并抑制噪声。
  <br>**为何未入 Agent 主榜**：属于构建全局协同嵌入向量记忆库并经交叉注意力融合的神经记忆增强生成式推荐，并非 LLM Agent 记忆，与 Agent 无直接关联。

- **[DIREC: Diffusion-Based Review-Embedding Generation for Accurate Cross-Domain Recommendation](https://doi.org/10.1145/3770855.3817779)** — `KDD-2026 · 11p` · _Hanyang University_
  <br>**问题与动机**：现有跨域推荐多将源域用户嵌入迁移至目标域做评分匹配，粗糙的表征迁移易丢失用户评论中所蕴含的细粒度交互偏好信号，从而限制了冷启动用户在目标域的评分预测精度。
  <br>**核心方法**：提出基于条件扩散模型的跨域推荐框架 DIREC，为目标域“用户-物品”对直接生成评论嵌入并据此预测评分；该方法利用目标感知的源域注意力机制聚合生成条件引导嵌入，同时借助目标域独有用户的评论嵌入进行预训练以掌握更广阔的目标域分布，还原细粒度偏好。
  <br>**为何未入 Agent 主榜**：属于基于条件扩散模型生成评论嵌入的跨域评分预测方法，无交互式推荐或 Agent 闭环，与 Agent 无直接关联。

- **[DiKGRec: Generative Recommender Model with Diffusion and Knowledge Graph--Based Reasoning](https://doi.org/10.1145/3770854.3780190)** — `KDD-2026 · 12p` · _University of Oslo · OsloMet – Oslo Metropolitan University · Høyskolen Kristiania (+1)_
  <br>**问题与动机**：生成式推荐高度依赖历史交互数据，面对数据稀疏与无交互记录的冷启动新物品时表现受限；而传统引入知识图谱的判别式模型又常存在对图谱噪声敏感、缺乏可解释性以及冷启动泛化不足的缺陷。
  <br>**核心方法**：提出融合扩散模型与知识图谱推理的双架构生成式模型 DiKGRec。利用知识图谱中的结构化路径推理追踪用户偏好向物品的传播过程，赋予推荐可解释性并依托语义连接覆盖冷启动新物品；同时借助扩散生成过程在去噪中鲁棒重构用户偏好分布。
  <br>**为何未入 Agent 主榜**：属于结合知识图谱路径推理与扩散模型的静态生成式推荐，无智能体交互、自主规划或工具调用，与 Agent 无直接关联。

- **[From Habits to Discovery: Deploying LLMs for Personalized Generative Recommendations at Spotify](https://doi.org/10.1145/3770855.3818419)** — `KDD-2026 · 10p` · _Spotify_
  <br>**问题与动机**：播客收听兼顾固定习惯与动态探索，传统模型偏重长期交互难融入上下文，而将 LLM 落地生成式推荐又面临目录接地、用户个性化及严格推理延迟的三重挑战。
  <br>**核心方法**：提出生产级生成式播客推荐系统 GLIDE，基于 Semantic ID 将商品目录离散化，把推荐转化为受目录约束的指令遵循生成任务；模型以近期收听历史与轻量上下文为条件，同时将长期用户嵌入作为软提示注入模型，在严苛延迟约束下兼顾习惯与探索。
  <br>**为何未入 Agent 主榜**：属于基于 Semantic ID 的单轮生产级生成式播客推荐架构，无多轮交互、工具路由或智能体闭环，与 Agent 无直接关联。

- **[From Retrieval to Reasoning: Building Language-Steerable Discovery Systems at Spotify](https://doi.org/10.1145/3770855.3818634)** — `KDD-2026 · Demo/LBR·1p`
  <br>**问题与动机**：传统平台将搜索与推荐长期割裂优化，难以应对复杂多元的用户意图；如何推动 LLM 从单一检索工具演进为集推理、目录接地与自然语言可控性于一体的统一发现系统，是当前工业界的核心命题。
  <br>**核心方法**：本受邀报告系统梳理 Spotify 构建语言可控生成式发现系统的实践路线与研究议程：依托 Semantic ID 将异构目录接地至共享生成框架，总结 GLIDE 播客发现与统一检索推理的 NEO 架构；并剖析偏好对齐优化、画像感知 LLM 裁判评测及在线实验等关键评估与演进框架。
  <br>**为何未入 Agent 主榜**：属于工业级语言可控生成式检索与统一发现系统路线综述，聚焦 Semantic ID 生成与对齐，无 Agent 规划或交互闭环。

- **[GLaVis: Generative Latent Visual Queries for Multimodal Conversational Recommender Systems with MLLMs](https://doi.org/10.1145/3770855.3818070)** — `KDD-2026 · 11p` · _Hong Kong Baptist University_
  <br>**问题与动机**：基于 MLLM 的多模态对话推荐虽能捕获多轮交互中的复杂偏好，但现有方案或受限于外部检索器接口，或因强行将视觉意图转译为文本描述而造成严重的信息瓶颈。
  <br>**核心方法**：提出端到端生成式视觉检索框架 GLaVis，在 MLLM 主干中集成轻量视觉查询投影器，遵循“先推理后生成”范式将内部隐状态直接映射为物品视觉空间的连续潜向量查询；训练结合监督微调元对齐与基于 GRPO 的强化学习，协同优化视觉对齐与语言回复质量。
  <br>**为何未入 Agent 主榜**：属于静态多模态对话推荐的视觉潜向量生成检索与 GRPO 齐次微调，未涉及主动追问策略或 Agent 闭环。

- **[Generative Recommendation for Large-Scale Advertising](https://doi.org/10.1145/3770855.3818424)** — `KDD-2026 · 12p` · [`arXiv:2602.22732`](https://arxiv.org/abs/2602.22732) · _Kuaishou_
  <br>**问题与动机**：将生成式推荐落地至超大规模实时广告系统面临严格算力与延迟约束，直接套用常规 LLM 训练与自回归推理方案难以兼顾多候选生成效率、线上负载与广告变现目标。
  <br>**核心方法**：提出跨架构、学习与服务协同设计的广告生成推荐系统 GR4AD：构造融入复杂业务信息的统一广告 Semantic ID，设计松弛层间依赖的懒惰自回归解码器高效生成短序列多候选；联合价值感知监督学习与列表级强化学习算法 RSPO 对齐商业收益，并配合动态束宽服务控制线上计算开销。
  <br>**为何未入 Agent 主榜**：属于大规模实时广告的 Semantic ID 生成式推荐与列表级强化微调，无多轮交互或智能体组件

- **[G²PRO: Gradient-guided Graph Prompt Optimization for LLM-based POI Recommendation](https://doi.org/10.1145/3770855.3818010)** — `KDD-2026 · 12p` · _Nanyang Technological University (NTU) · BUPT · Singapore University of Technology and Design_
  <br>**问题与动机**：将 LLM 应用于下一兴趣点（POI）推荐时，自然语言语义与连续时空转移信号间存在模态鸿沟，而现有基于规则构造提示词的方法易引入大量冗余上下文，干扰序列推理效果。
  <br>**核心方法**：提出 GNN 与 LLM 协同框架 G2PRO：构建用户行为时空知识图谱刻画 POI 转移动态，并训练轻量级 GNN 提示选择器精准筛选高信息量节点；进一步通过提示嵌入梯度估计各 POI 对预测的贡献作为正标签，将提示构建从手工规则转化为可优化的学习目标。
  <br>**为何未入 Agent 主榜**：属于图神经网络辅助的静态提示词优化与单轮下一 POI 推荐方法，无多轮交互或智能体闭环，与 Agent 无直接关联。

- **[HGenPush: A Heterogeneous Generative Recommendation Architecture for Industrial Push Notification Systems](https://doi.org/10.1145/3770855.3818429)** — `KDD-2026 · 9p` · [`arXiv:2607.03362`](https://arxiv.org/abs/2607.03362) · _Kuaishou_
  <br>**问题与动机**：短视频推送需同时满足用户对优质内容与可信作者的双重诉求，而现有生成式推荐多局限于单一内容类型，且依赖低效的自回归范式生成 Semantic ID，难以兼顾效率与异构推荐。
  <br>**核心方法**：提出异构生成式推送架构 HGenPush：以融合多场景多视角信号的混合行为理解模块精准刻画兴趣，结合双分支异构生成模块在统一框架内协同推荐视频与作者；同时采用轻量级多 Token 并行预测取代自回归解码提速，并通过用户反馈奖励对齐提升质量。
  <br>**为何未入 Agent 主榜**：属于工业推送场景的异构 Semantic ID 并行生成式推荐架构，无多轮主动交互或智能体闭环，与 Agent 无直接关联。

- **[HiST: Hierarchical Semantic Tree Augmentation for Generative Recommendation](https://doi.org/10.1145/3770855.3817719)** — `KDD-2026 · 12p` · _Chinese Academy of Sciences (CAS) · Institute of Microelectronics_
  <br>**问题与动机**：生成式推荐广泛采用树状分词构建 Semantic ID，但不同算法普遍存在“语义分支漂移”现象，即语义相近的物品常被分入语义树的不同分支，导致离散编码严重失真并损害推荐精度。
  <br>**核心方法**：提出层次语义树增强框架 HiST，利用已训练分词器为全量物品构建语义树，并自底向上提取层次信息与原始 Semantic ID 融合以增强表征；端到端训练时为 Semantic ID 与层次描述分量设置独立预测目标，使模型协同掌握离散树结构与跨分支语义关联。
  <br>**为何未入 Agent 主榜**：属于生成式推荐中缓解 Semantic ID 语义分支漂移的分层树分词增强方法，与 Agent 无直接关联。

- **[Intuition-Guided Latent Reasoning for LLM-Based Recommendation](https://doi.org/10.1145/3770855.3817855)** — `KDD-2026 · 12p` · [`arXiv:2606.27684`](https://arxiv.org/abs/2606.27684) · _Beihang University · USTC · CUHK (+2)_
  <br>**问题与动机**：基于 LLM 的潜空间推荐虽避免了离散解码开销，但现有方法往往从无约束的初始隐状态出发进行推理，起点与真实目标物品嵌入空间严重错位，导致后续推理轨迹偏离最优偏好空间。
  <br>**核心方法**：受“直觉引导人类多步推理”启发，提出两阶段潜空间推理框架 IntuRec。在直觉提取阶段由 LLM 根据用户历史生成 Top-K 候选集作为直觉源；在直觉注入阶段通过自注意力与交叉注意力将候选集凝练为偏好对齐的直觉嵌入，以此初始化并引导潜空间推理轨迹。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 潜空间偏好推理的轨迹初始化方法，无多轮交互、用户反馈或智能体决策闭环，与 Agent 无直接关联。

- **[MTGenRec: An Efficient Distributed Training System for Generative Recommendation Models in Meituan](https://doi.org/10.1145/3770854.3783925)** — `KDD-2026 · 12p` · _Wuhan University · Meituan_
  <br>**问题与动机**：工业级生成式推荐模型在大规模分布式训练中面临系统瓶颈：静态哈希表无法支持稀疏嵌入的实时增删，变长交互序列导致 GPU 间计算负载严重不均，且海量特征 ID 查询存在大量冗余访存开销。
  <br>**核心方法**：构建分布式生成式推荐训练系统 MTGenRec：用动态哈希表替代静态表以支持稀疏嵌入的实时动态增删；引入动态序列均衡策略消除多 GPU 间的计算负载倾斜，并结合特征 ID 去重与自动表合并技术大幅加速嵌入查找过程。
  <br>**为何未入 Agent 主榜**：属于生成式推荐模型的分布式训练系统底层优化（哈希表与负载均衡），不涉及任何智能体交互、规划或决策机制。

- **[ManCAR: Manifold-Constrained Latent Reasoning with Adaptive Test-Time Computation for Sequential Recommendation](https://doi.org/10.1145/3770855.3818166)** — `KDD-2026 · 12p` · _Xiamen University · Nanyang Technological University (NTU)_
  <br>**问题与动机**：现有潜空间多步推理序列推荐仅由最终目标损失驱动中间隐状态更新，缺乏显式的可行域约束，导致推理轨迹易发生“潜空间漂移”并偏离合理解空间；同时固定步数推演也易引发过拟合修正。
  <br>**核心方法**：提出流形约束自适应推理框架 ManCAR。从用户近期交互的协同邻域构造物品单纯形上的局部意图先验分布，训练时逐步约束推理分布向该先验对齐以将轨迹限定在有效协同流形内；测试时自适应监测预测分布稳定性，收敛即止以避免过度精炼。
  <br>**为何未入 Agent 主榜**：属于静态序列推荐的流形约束潜空间推理与自适应测试时计算，无多轮交互、工具调用或智能体闭环，与 Agent 无直接关联。

- **[On the Memorization and Generalization of Generative Recommendation](https://doi.org/10.1145/3770855.3818148)** — `KDD-2026 · 12p` · _Carnegie Mellon University (CMU) · UC San Diego (UCSD) · Meta_
  <br>**问题与动机**：业界普遍认为生成式推荐因更强泛化力而优于传统物品 ID 模型，但缺乏超越整体指标对比的系统性方法去定量拆解与验证二者在记忆与泛化机制上的真实差异。
  <br>**核心方法**：提出按预测所需能力将样本划分为“记忆”（复用已见转移模式）与“泛化”（组合已知模式预测未见转移）两类的分析框架，并将视角从物品级下探至词元级揭示“物品级泛化实为词元级记忆”的机制；进而利用记忆感知指示器按样本自适应融合生成式与传统 ID 范式。
  <br>**为何未入 Agent 主榜**：属于生成式推荐与传统 ID 模型记忆泛化机制的定量对比及自适应融合分析，与智能体无关

- **[OnePiece: Bringing Context Engineering and Reasoning to Industrial Cascade Ranking System](https://doi.org/10.1145/3770855.3818456)** — `KDD-2026 · 12p` · _Renmin University of China (RUC) · Nanyang Technological University (NTU) · USTC (+1)_
  <br>**问题与动机**：现有工业级搜索推荐引入大模型多局限于移植 Transformer 结构，忽略了推动 LLM 突破的两大关键机制——上下文工程与多步推理，导致相比传统深度排序模型收益有限。
  <br>**核心方法**：提出融合上下文工程与推理机制的统一级联框架 OnePiece：通过结构化上下文工程将交互历史、偏好及场景信号统一词元化后同时输入召回与排序；利用分块潜空间推理实现多步表征精炼并按块大小扩展推理带宽；再借助用户反馈链开展渐进式多任务训练以监督中间推理步骤。
  <br>**为何未入 Agent 主榜**：属于工业级单轮级联召回排序中的上下文词元化与潜空间分块推理，非交互式或工具驱动智能体

- **[OneRank: Unified Transformer-Native Ranking Architecture for Multi-Task Recommendation](https://doi.org/10.1145/3770855.3818457)** — `KDD-2026 · 12p` · _Renmin University of China (RUC) · Nanyang Technological University (NTU)_
  <br>**问题与动机**：现有工业多任务排序将 Transformer 视为任务无关的特征编码器并与下游静态预测头解耦，引发异构任务信息瓶颈、跨任务梯度冲突导致的“跷跷板”现象，以及动态注意力流向静态前馈读取转换不兼容的问题。
  <br>**核心方法**：提出消除编码器与预测头分离的 Transformer 原生多任务排序框架 OneRank。前向传播在栈内开辟任务私有通道，经任务条件选择、候选感知上下文建模与受控跨任务交互学习专用表征；反向采用跨任务梯度截断防负迁移，末端用动态匹配打分替代静态 MLP。
  <br>**为何未入 Agent 主榜**：属于多任务排序的原生 Transformer 架构设计，旨在解决跨任务梯度冲突，与 Agent 无直接关联。

- **[PCR-CA: Parallel Codebook Representations with Contrastive Alignment for Multiple-Category App Recommendation](https://doi.org/10.1145/3770855.3818459)** — `KDD-2026 · 9p` · _Microsoft_
  <br>**问题与动机**：应用商店中大量多品类混合应用兼具交叠的多维语义（如玩法与画风），传统单层分类体系与层次残差量化难以独立刻画这种并发语义，且语义与协同信号割裂制约了长尾应用推荐。
  <br>**核心方法**：提出并行码本表征与对比对齐框架 PCR-CA。先提取应用文本的多模态嵌入，再经并行码本 VQ-AE 在多个独立码本上并行量化编码不同语义侧面；随后在用户与物品层级施加对比对齐损失桥接语义与协同信号，并通过双注意力机制融合特征预测 CTR。
  <br>**为何未入 Agent 主榜**：属于基于并行 VQ-AE 码本表征与对比对齐的传统静态 CTR 预估模型，与 Agent 无直接关联。

- **[PinRec: Unified Generative Retrieval Model for Pinterest Recommender Systems](https://doi.org/10.1145/3770855.3818462)** — `KDD-2026 · 12p` · _Pinterest_
  <br>**问题与动机**：现有生成式召回方法通常需为不同产品页面单独建模以适配差异化业务目标，且多局限于预测单一的下一交互物品，难以刻画跨序列演化的多面用户兴趣。
  <br>**核心方法**：提出全平台统一的生成式召回模型 PinRec：先在跨页面聚合的用户行为序列上预训练以实现知识共享，再结合各页面的曝光数据进行微调适配；同时引入结果条件生成机制，按不同页面业务目标定向生成满足对应诉求的候选物品。
  <br>**为何未入 Agent 主榜**：属于跨页面统一序列预训练与结果条件化生成式召回模型，不涉及智能体规划或交互

- **[ProEx: A Unified Framework Leveraging Large Language Model with Profile Extrapolation for Recommendation](https://doi.org/10.1145/3770854.3780284)** — `KDD-2026 · 12p` · _Anhui University · University of Queensland (UQ)_
  <br>**问题与动机**：基于 LLM 为用户或物品生成单一画像的推荐方案难以涵盖复杂多元的交互意图；同时受限于 LLM 本身的不稳定性，单个存在偏差或误读的画像会直接损害推荐效果。
  <br>**核心方法**：提出多面画像外推的统一推荐框架 ProEx。利用思维链推理为每个用户和物品构造多个不同侧面的画像并映射为语义向量，从原始画像向外推以覆盖更广语言空间；再将画像的不同线性组合视作多个环境，通过最小化跨环境差异提炼用户不变偏好。
  <br>**为何未入 Agent 主榜**：属于静态隐式反馈推荐下的单轮 LLM 多面画像生成与表征外推，无多轮交互、可读写记忆或智能体闭环，与 Agent 无直接关联。

- **[ReSOT: Re-balance Semantic ID with Optimal Transport for Generative Recommendation](https://doi.org/10.1145/3770855.3817834)** — `KDD-2026 · 12p` · _Zhejiang University (ZJU) · Renmin University of China (RUC)_
  <br>**问题与动机**：生成式推荐依赖 Semantic ID 离散化物品，但现有逐点重构损失难以保留物品间相对关系，且启发式冲突消解会打乱语义邻域，造成严重损害推荐基础的“关系结构失真”。
  <br>**核心方法**：提出基于最优传输重平衡 Semantic ID 学习的框架 ReSOT，包含两大协同模块：一是通过结构感知重构模块对齐原始嵌入空间与重构空间中的物品间关系结构；二是设计基于非平衡最优传输的软量化模块，在冲突消解与保留局部语义邻域结构之间取得更优平衡。
  <br>**为何未入 Agent 主榜**：属于生成式推荐中的 Semantic ID 离散化与非平衡最优传输码本优化方法，无 Agent 机制，与 Agent 无直接关联。

- **[Reasoning over Semantic IDs Enhances Generative Recommendation](https://doi.org/10.1145/3770855.3818122)** — `KDD-2026 · 12p` · [`arXiv:2603.23183`](https://arxiv.org/abs/2603.23183) · _National University of Singapore (NUS) · USTC · Tencent_
  <br>**问题与动机**：离散化的 Semantic ID 对大语言模型而言缺乏原生语义，且面向推荐的 SID 推理过程缺乏可靠评估标准与高质量推理标注，导致模型难以直接基于 SID 展开有效推理。
  <br>**核心方法**：提出两阶段框架 SIDReasoner 以解锁通用 LLM 推理能力向 SID 推荐的迁移：先由强教师模型合成富含语义与行为上下文的 SID 语料，通过多任务训练强化 SID 与自然语言的对齐；再采用结果驱动的强化优化引导有效推理轨迹，从而无需显式推理过程标注。
  <br>**为何未入 Agent 主榜**：属于单轮序列推荐中面向离散 Semantic ID 的语言对齐与结果驱动推理微调，非智能体交互系统

- **[S 2 GR: Stepwise Semantic-Guided Reasoning in Latent Space for Generative Recommendation](https://doi.org/10.1145/3770855.3817720)** — `KDD-2026 · 10p` · _Kuaishou_
  <br>**问题与动机**：生成式推荐直接由交互序列生成 Semantic ID（SID），未能激活深层推理能力；现有推理增强方法则将推理与生成严格串行割裂，导致各层级 SID 码计算关注度失衡，且隐式推理向量缺乏可解释语义与可靠监督。
  <br>**核心方法**：提出潜空间分步语义引导推理框架 S2GR。先融合共现关系与负载均衡、均匀性目标优化码本以强化由粗到细的语义层级；再在每步 SID 生成前插入思考 token 进行分步推理，并通过对比学习将其与真实码本簇分布对齐，确保推理兼具可解释语义与各层均衡计算。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐的 Semantic ID 码本优化与潜空间推理，无多轮交互、工具调度或智能体闭环，与 Agent 无直接关联。

- **[S-GRec: Personalized Semantic-Aware Generative Recommendation with Asymmetric Advantage](https://doi.org/10.1145/3770855.3818473)** — `KDD-2026 · 12p` · _Tencent_
  <br>**问题与动机**：仅依赖行为日志训练的生成式推荐缺乏对深层用户意图的强语义监督；而直接将 LLM 语义先验接入工业推荐面临两大障碍：语义信号可能与平台商业指标冲突，且大规模在线 LLM 推理成本极高。
  <br>**核心方法**：提出解耦线上生成与离线监督的语义感知框架 S-GRec。离线端构造两阶段个性化语义裁判（PSJ），产出可解释方面证据并从成对反馈中学习用户条件化的语义奖励；优化端采用非对称优势策略优化（A2PO），以商业目标奖励为锚点，仅在语义优势方向一致时注入更新。
  <br>**为何未入 Agent 主榜**：属于离线引入 LLM 语义裁判辅助单轮生成式推荐训练的方法，无多轮交互轨迹、用户模拟器闭环或智能体行为，与 Agent 无直接关联。

- **[Sharpness-aware Model Merging with Salience Recovery for LLM-based Cross-Domain Sequential Recommendation](https://doi.org/10.1145/3770855.3817945)** — `KDD-2026 · 12p` · _Zhejiang University (ZJU) · Hangzhou Dianzi University_
  <br>**问题与动机**：基于模型合并的 LLM 跨域序列推荐虽能灵活融合多源知识而免除重叠用户依赖，但在合并多域参数时普遍面临跨域知识冲突与性能饱和瓶颈，根源在于参数失配与统计同质化。
  <br>**核心方法**：提出融合锐度感知合并与显著性恢复的框架 SharpRec：首先通过锐度感知几何对齐模块为各域模型建立平坦且几何对齐的融合基础，减少参数冲突；随后通过偏好显著性激活模块恢复被平滑削弱的目标域关键独有特征，突破多域融合的性能上限。
  <br>**为何未入 Agent 主榜**：属于面向静态跨域序列推荐的 LLM 模型参数合并方法，无多轮交互或智能体自主决策，与 Agent 无直接关联。

- **[Spend Search Where It Pays: Value-Guided Structured Sampling and Optimization for Generative Recommendation](https://doi.org/10.1145/3770855.3817873)** — `KDD-2026 · 12p` · _Tencent_
  <br>**问题与动机**：用强化学习微调生成式推荐时，常规似然主导的束搜索存在短视偏差，导致两类失效：低概率高回报分支被过早剪枝而探索不足，以及共享高概率前缀的轨迹回报高度相近引发优势压缩、梯度信号微弱。
  <br>**核心方法**：提出价值引导采样与树结构优势强化框架 V-STAR 形成自演化闭环：先由价值引导高效解码识别关键分叉节点并选择性加深高潜力前缀以兼顾探索与开销；再通过 Sibling-GRPO 基于诱导树拓扑计算兄弟节点相对优势，将学习信号聚焦于关键分支决策。
  <br>**为何未入 Agent 主榜**：属于单轮自回归生成式推荐中的价值引导束搜索采样与 Sibling-GRPO 强化微调，非多轮交互或智能体系统

- **[Stochastic Primal-Dual Decoding for Multiobjective Generative Recommender Systems](https://doi.org/10.1145/3770855.3817806)** — `KDD-2026 · 12p` · [`arXiv:2607.19357`](https://arxiv.org/abs/2607.19357)
  <br>**问题与动机**：实际推荐列表需同时满足属性或公平性等多重约束，但现有后处理方法脱离自回归生成的序列特性，而将辅助目标直接融入训练在大规模生成式推荐系统中代价高昂、难以实施。
  <br>**核心方法**：提出无需重训或改动底座模型的轻量级推理期解码层，将多目标列表生成建模为在线约束优化问题；逐位挑选物品时，通过随机原始-对偶近似方案依据各约束剩余松弛量动态权衡相关性与辅助目标，并提供约束违背与遗憾界的理论保障。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐列表的推理期多目标在线约束解码算法，无多轮交互、工具调用或智能体闭环。

- **[Stop Treating Collisions Equally: Qualification-Aware Semantic ID Learning for Recommendation at Industrial Scale](https://doi.org/10.1145/3770855.3818486)** — `KDD-2026 · 11p` · _UESTC · Kuaishou_
  <br>**问题与动机**：离散 Semantic ID 面临两重难题：不同语义物品易发生码本碰撞导致语义纠缠，且现有方法将所有碰撞一视同仁，忽视了真实语义冲突与良性冗余或数据机制所致重合之间的本质差异。
  <br>**核心方法**：提出碰撞资质感知的端到端学习框架 QuaSID：通过冲突感知有效样本掩码滤除良性重合以去噪监督信号，利用汉明距离引导的边际排斥损失按碰撞严重程度施加自适应几何推斥约束，并结合双塔对比目标在词元化阶段注入协同过滤信号。
  <br>**为何未入 Agent 主榜**：属于工业规模离散 Semantic ID 的冲突感知去噪与几何排斥学习，与智能体无关

- **[Tutorial on Generative Recommendation: Foundations and Frontiers](https://doi.org/10.1145/3770855.3816450)** — `KDD-2026 · Short·4p` · _City University of Hong Kong (CityU) · Kuaishou_
  <br>**问题与动机**：传统多阶段判别式推荐流水线架构割裂，导致跨阶段误差级联传播与硬件利用率低下，促使工业与学术界转向端到端统一建模的生成式推荐（GR），亟需系统性的技术蓝图梳理。
  <br>**核心方法**：该综述与教程从“词表化（Tokenization）、模型架构、优化策略”三解耦视角系统梳理生成式推荐前沿进展：归纳离散语义编码演进规律，剖析主流生成架构的权衡机制，总结从监督下一词元预测向强化学习偏好对齐范式的演进脉络，并结合工业部署模式提供构建蓝图。
  <br>**为何未入 Agent 主榜**：属于生成式推荐（Semantic ID 编码、生成架构与偏好对齐）技术教程与综述，未聚焦推荐 Agent 范式，与 Agent 无直接关联。

- **[Uncertainty-aware Generative Recommendation](https://doi.org/10.1145/3770855.3817975)** — `KDD-2026 · 12p` · [`arXiv:2602.11719`](https://arxiv.org/abs/2602.11719) · _USTC_
  <br>**问题与动机**：现有生成式推荐的偏好优化仅依赖二元结果正确性反馈，存在忽视模型生成置信度、样本难度差异以及缺乏显式置信度表达的“不确定性盲区”，导致训练动态不稳定且下游决策风险不可量化。
  <br>**核心方法**：提出不确定性感知的生成式推荐框架 UGR，将生成不确定性作为核心自适应优化信号。通过不确定性加权奖励重罚高置信度错误，结合难度感知优化动态防止过早收敛，并引入显式置信度对齐以赋予模型表达可靠置信度的能力。
  <br>**为何未入 Agent 主榜**：属于单轮自回归生成式推荐的不确定性感知偏好优化，无多轮交互、工具调用或智能体闭环，与 Agent 无直接关联。

- **[Understanding Generative Recommendation with Semantic IDs from a Model-scaling View](https://doi.org/10.1145/3770855.3817976)** — `KDD-2026 · 12p` · _Michigan State University · Snap_
  <br>**问题与动机**：基于 Semantic ID（SID）的生成式推荐在模型参数扩大时性能迅速饱和，与常规生成模型缩放律存在明显背离，亟需从规模化视角剖析其瓶颈根源与替代范式潜力。
  <br>**核心方法**：系统考察 SID 生成式推荐中模态编码器、量化分词器与推荐主干各组件在不同参数规模下的缩放表现，诊断出 SID 语义编码容量受限是核心瓶颈，并进一步对比分析直接使用物品文本表征的生成式推荐在不同参数尺度下的扩展特性与协同过滤建模能力。
  <br>**为何未入 Agent 主榜**：属于 Semantic ID 生成式推荐的模型缩放律瓶颈诊断与实证分析，与智能体无关

- **[Unifying Behavior Modeling and Semantic Generation for Generative Recommendation](https://doi.org/10.1145/3770855.3818045)** — `KDD-2026 · 12p` · _South China University of Technology_
  <br>**问题与动机**：基于 Semantic ID 的生成式推荐虽能捕捉内容关联，却易产生语义偏好偏差——过度偏爱语义相近物品，而忽略了传统序列推荐擅长捕捉的“语义弱相关但行为强关联”的物品。
  <br>**核心方法**：提出统一行为建模与语义生成的 OMG 框架：先通过混合行为-语义编码联合捕获交互序列中的协同行为与语义关联；再经由行为-语义潜空间推理迭代将编码从行为空间平滑映射至语义空间以引导解码；最后引入含行为奖励的强化学习对齐生成与用户行为。
  <br>**为何未入 Agent 主榜**：属于融合协同行为与 Semantic ID 编码的单轮生成式序列推荐，无多轮交互或模拟器反馈 Agent 闭环，与 Agent 无直接关联。

- **[Vectorizing the Trie: Efficient Constrained Decoding for LLM-based Generative Retrieval on Accelerators](https://doi.org/10.1145/3770855.3818506)** — `KDD-2026 · 12p` · _Google / DeepMind · Yale University_
  <br>**问题与动机**：工业级生成式召回常需依据时效性或类目等业务规则将输出限制在合法物品子集内，但基于前缀树的传统受限解码存在不规则树遍历，在 GPU/TPU 等加速器上引发严重延迟。
  <br>**核心方法**：提出加速器友好的受限解码技术 STATIC，将静态前缀树展平并压缩为稀疏行存储（CSR）转移矩阵，把不规则的树节点跳转转化为完全向量化的稀疏矩阵运算，从而在严格保证输出空间符合业务约束的同时实现高吞吐低开销解码。
  <br>**为何未入 Agent 主榜**：属于生成式召回中前缀树受限解码的加速器稀疏矩阵向量化优化，与智能体框架无关

- **[A Generative Contextual Comprehension Paradigm for Takeout Ranking Model](https://doi.org/10.1145/3774904.3792818)** — `WWW-2026 · 12p` · _JD.com_
  <br>**问题与动机**：现有广告与外卖排序模型高度依赖碎片化模块与手工特征，难以理解实时变化的时空状态与个体情境交互下的复杂用户意图，限制了自然内容与广告混排中的价值分配效率。
  <br>**核心方法**：提出将排序重构为上下文理解任务的生成式框架：首先由生成式上下文编码器（GCE）整合个性化（PCE）、群体共性（CCE）及实时动态（DCE）三类上下文增强模块；再通过生成式上下文融合模块（GCF）以低秩适应机制统一融合异构情境表征完成精排。
  <br>**为何未入 Agent 主榜**：属于外卖与广告混排场景的单轮上下文融合精排模型，无交互式智能体决策或工具路由机制，与 Agent 无直接关联。

- **[Auditing Textual Context in Sequence-Aware Explainable Recommendation](https://doi.org/10.1145/3774904.3792920)** — `WWW-2026 · Short·4p` · _Universitat de Barcelona · University of Cagliari_
  <br>**问题与动机**：序列自解释推荐模型在数据稀疏场景下易生成重复或无关的解释文本，且学术界尚未厘清如何将历史交互中的细粒度文本观点最有效地融合至物品嵌入与用户推理路径中。
  <br>**核心方法**：围绕向序列推荐模型注入文本上下文开展三维度系统审计：对比多种将历史物品观点池化为交互文本表征的聚合策略，剖析 Transformer 内从早融合到晚融合的多模态协同融合机制，并评估不同解释生成训练范式，形成可复用的建模指南。
  <br>**为何未入 Agent 主榜**：属于序列自解释推荐中历史文本融合与解释生成范式的静态实证审计，无多轮交互或智能体闭环，与 Agent 无直接关联。

- **[Beyond the Flat Sequence: Hierarchical and Preference-Aware Generative Recommendations](https://doi.org/10.1145/3774904.3792790)** — `WWW-2026 · 9p` · _Harbin Institute of Technology (HIT) · Huawei · BUPT_
  <br>**问题与动机**：生成式序列推荐通常基于“扁平序列”假设与稠密注意力建模长历史，既忽略了会话级行为的时间层级结构，又会在语义稀疏序列中引入大量噪声、掩盖真实偏好并推高计算开销。
  <br>**核心方法**：提出两阶段框架 HPGR 注入结构先验：先在预训练阶段利用基于会话的掩码物品建模（MIM）学习具备层级语义的物品表征空间；微调阶段再依托该表征执行偏好引导的稀疏注意力，动态将计算聚焦于最相关的历史交互以提升信噪比与效率。
  <br>**为何未入 Agent 主榜**：属于基于会话层级表征与稀疏注意力的生成式序列推荐，无多轮交互、工具调用或智能体闭环，与 Agent 无直接关联。

- **[Bringing Reasoning to Generative Recommendation Through the Lens of Cascaded Ranking](https://doi.org/10.1145/3774904.3792980)** — `WWW-2026 · 11p` · [`arXiv:2602.03692`](https://arxiv.org/abs/2602.03692) · _National University of Singapore (NUS) · USTC · Renmin University of China (RUC) (+1)_
  <br>**问题与动机**：生成式推荐在逐词元生成过程中存在“偏差放大”现象，导致多样性随生成推进不断下降；对比传统级联排序可知，症结在于全程同质化依赖静态历史编码且固定计算预算限制了深层偏好理解。
  <br>**核心方法**：提出级联推理去偏框架 CARE：通过渐进式历史编码机制随词元生成推进逐步融入更细粒度的异质历史信息；并设计查询锚定推理机制，在各生成步利用并行推理分支分配更多计算资源以深化对历史偏好的理解，从而在提升精度的同时遏制偏差放大。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐的渐进历史编码与并行推理去偏方法，无智能体交互、工具调度或记忆演化机制。

- **[COINS: Semantic Ids Enhanced Cold Item Representation for Click-through Rate Prediction in E-commerce Search](https://doi.org/10.1145/3774904.3792902)** — `WWW-2026 · Short·4p` · _Kuaishou · Alibaba Group_
  <br>**问题与动机**：电商搜索中冷启动物品缺乏协同信息且易加剧马太效应；现有跨模态对齐方法虽尝试从高热度物品迁移协同信号，却忽视了协同与内容信息的不对称性及物品间的细粒度差异。
  <br>**核心方法**：提出面向 CTR 预测的冷启动表征增强方法 COINS，采用 RQ-OPQ 联合编码同时量化物品内容与协同信息，并执行两步对齐优化：利用 RQ 编码跨物品迁移共享的协同信号，同时借助 OPQ 编码学习并保留物品间差异化的细粒度特征。
  <br>**为何未入 Agent 主榜**：属于电商搜索冷启动物品的 RQ-OPQ 联合 Semantic ID 表征增强与 CTR 预估，与 Agent 无直接关联。

- **[DTRec: Learning Dynamic Reasoning Trajectories for Sequential Recommendation](https://doi.org/10.1145/3774904.3792907)** — `WWW-2026 · Short·4p` · _CUHK · HKUST · UTS (+2)_
  <br>**问题与动机**：现有推理增强型序列推荐依赖静态推理轨迹，既因扁平监督信号而偏离由粗到细的认知方向，又对复杂度各异的用户强行采用固定推理深度，导致效果受限与算力浪费。
  <br>**核心方法**：提出动态推理轨迹框架 DTRec，从方向与深度双维度实现自适应推理：利用层级过程监督（HPS）提供由粗到细的多步监督信号以校准推理方向，并设计自适应推理早停机制（ARH），联合监测三项状态指标动态决定每个用户的推理步数。
  <br>**为何未入 Agent 主榜**：属于单轮序列推荐的内部 CoT 推理深度与早停优化，并非多轮人机交互或智能体决策系统，与 Agent 无直接关联。

- **[DiffGRM: Diffusion-based Generative Recommendation Model](https://doi.org/10.1145/3774904.3792156)** — `WWW-2026 · 12p` · _Kuaishou_
  <br>**问题与动机**：自回归生成 Semantic ID 存在两大结构缺陷：左到右单向因果掩码阻断了同一物品多位码元间的双向关联，且均一的下一词元损失对不同语义粒度码元等权优化，导致易位点过训练而难位点欠训练。
  <br>**核心方法**：提出掩码离散扩散生成框架 DiffGRM：分词阶段用并行语义编码（PSE）解耦并均衡各码元信息；训练阶段用同策略连贯加噪（OCN）优先掩码高不确定性码元以集中监督信号；推理阶段通过置信度引导并行去噪（CPD）先填高置信码元并生成多样化候选。
  <br>**为何未入 Agent 主榜**：属于基于掩码离散扩散模型的单轮 Semantic ID 生成式推荐方法，与 Agent 交互或规划机制无关。

- **[Diffusion Generative Recommendation with Continuous Tokens](https://doi.org/10.1145/3774904.3792428)** — `WWW-2026 · 12p` · _Hong Kong Polytechnic University (PolyU) · City University of Hong Kong (CityU) · National University of Defense Technology_
  <br>**问题与动机**：现有基于 LLM 的推荐多通过矢量量化将物品离散化，但标准量化中的不可微 argmin 操作导致梯度传播失真与有损编码，难以充分表达和学习隐含的用户偏好。
  <br>**核心方法**：提出连续词元扩散推荐框架 ContRec：先利用带防坍缩技术的连续 σ-VAE 分词器将用户与物品编码为连续表征；再以 LLM 已生成历史词元为条件，通过引入 Dispersive Loss 的条件扩散过程建模隐式用户偏好，最后结合文本推理输出与扩散潜表征检索 Top-K 物品。
  <br>**为何未入 Agent 主榜**：属于连续词元分词与条件扩散模型的单轮生成式 Top-K 检索框架，与 Agent 交互闭环无直接关联。

- **[Guiding Generative Recommender Systems with Structured Human Priors via Multi-head Decoding](https://doi.org/10.1145/3774904.3792100)** — `WWW-2026 · 12p` · _UC Berkeley · Meta · University of California, Santa Cruz (+2)_
  <br>**问题与动机**：工业界积累的物品类目、时空规律等结构化人类先验通常仅在末端排序作后处理，与端到端生成式推荐底座学习完全脱节；而完全无监督学习则白白丢弃了这些先验或需改动主干架构。
  <br>**核心方法**：提出主干网络无关的多头解码引导框架，借鉴 LLM 高效解码策略在生成式推荐主干上挂载轻量级先验条件适配器头，将人类领域先验直接融入端到端训练以沿交互类型、长短期兴趣等可解释轴线解耦用户意图，并设计层次化组合策略建模多类先验间交互。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐的轻量先验条件多头解码引导方法，无智能体自主规划、工具路由或多轮交互。

- **[Iterative Semantic Reasoning from Individual to Group Interests for Generative Recommendation with LLMs](https://doi.org/10.1145/3774904.3792123)** — `WWW-2026 · 11p` · _Chongqing University of Technology · Chongqing Normal University_
  <br>**问题与动机**：现有基于 LLM 的生成式推荐侧重对用户与物品的语义表征进行表层整合，却缺少从显式个体兴趣向隐式群体兴趣的深层语义推理，难以完整还原用户行为背后的潜在偏好。
  <br>**核心方法**：提出迭代语义推理框架 ISRF 分三步贯通个体与群体兴趣：先对物品属性进行多步双向推理以构建反映个体显式兴趣的语义交互图；再生成语义用户特征并构建用户相似图以推断群体隐式兴趣；最后通过批级迭代优化让个体显式兴趣与群体隐式兴趣相互引导精炼。
  <br>**为何未入 Agent 主榜**：属于基于个体与群体语义图迭代推理的静态 LLM 生成式推荐，无多轮主动交互或智能体机制，与 Agent 无直接关联。

- **[NEZHA: A Zero-sacrifice and Hyperspeed Decoding Architecture for Generative Recommendations](https://doi.org/10.1145/3774904.3792797)** — `WWW-2026 · 10p` · _City University of Hong Kong (CityU) · Alibaba Group_
  <br>**问题与动机**：基于 LLM 的生成式推荐推理延迟过高，难以满足高吞吐实时服务；而传统推测解码需额外训练独立草稿模型与基于模型的验证器，反而引入新的训练成本与延迟开销。
  <br>**核心方法**：提出超高速无损解码架构 NEZHA：将轻量化自回归草稿头直接嵌入主模型实现高效自草稿生成，并配合专用输入提示结构维系序列生成完整性；针对解码阶段的幻觉问题，进一步设计基于哈希集合的无模型快速验证器，在不损失推荐质量的前提下大幅压低推理延迟。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐的推理期自草稿与哈希验证加速解码架构，不涉及智能体规划、记忆或交互策略。

- **[PLUM: Adapting Pre-trained Language Models for Industrial-scale Generative Recommendations](https://doi.org/10.1145/3774904.3792802)** — `WWW-2026 · 12p` · _Google / DeepMind_
  <br>**问题与动机**：传统工业检索高度依赖庞大的静态嵌入表，难以充分吸收通用语言模型的序列建模能力与世界知识；而将预训练 LLM 直接落地至超大规模生成式检索仍缺乏系统化的适配与工程方案。
  <br>**核心方法**：提出面向工业规模的适配框架 PLUM，依次通过 Semantic ID 物品分词（含编码增强）、领域专属数据上的持续预训练（CPT）以及面向检索目标的任务微调，使模型能够依据用户上下文直接生成目标物品的 Semantic ID，并配套规模化训练与线上推理方案。
  <br>**为何未入 Agent 主榜**：属于面向工业规模单轮生成式检索的 Semantic ID 分词与 LLM 持续预训练适配方案，与 Agent 无关。

- **[ScotRec: Social Chain-of-Thought LLM Reasoning for Recommendation](https://doi.org/10.1145/3774904.3792313)** — `WWW-2026 · 10p` · _UESTC · National University of Singapore (NUS) · Southwestern University of Finance and Economics (+1)_
  <br>**问题与动机**：LLM 虽具备强大的知识整合与推理能力，但在推荐场景下易受“确认偏误”影响，即过度强化用户过往已显露的观点与偏好，忽略多样化兴趣与潜在社交态度。
  <br>**核心方法**：提出社交思维链推理框架 SCoTRec：先从用户评论中抽取情感词构建情感感知用户画像，再将社交情感信息融入按情感路径划分的推理单元；推理阶段通过回溯、丢弃、保留与聚合四类人类评判操作模拟精细的情感认知与人际影响，从而有效缓解确认偏误。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 推荐的评论情感画像构建与社交思维链推理去偏框架，未包含多轮交互或智能体闭环。

- **[Sharpness-Consistent Cross-Domain Recommendation for Cold-Start Items](https://doi.org/10.1145/3774904.3792576)** — `WWW-2026 · 9p` · _UESTC_
  <br>**问题与动机**：现有基于 Semantic ID 的跨域冷启动推荐通常将 Semantic ID 嵌入学习与推荐模型训练拆分为独立阶段，阻碍了语义标识在冷热域迁移与联合优化过程中的表征泛化能力。
  <br>**核心方法**：提出锐度一致的跨域冷启动推荐框架 SC2Rec：在训练过程中交替优化损失地形的锐度，并显式强制热域与冷域之间的损失地形保持一致性，从而引导模型收敛至跨越冷热域的统一平坦极小值，全面增强 Semantic ID 在冷启动物品上的泛化表现。
  <br>**为何未入 Agent 主榜**：属于基于 Semantic ID 的跨域冷启动推荐锐度一致性优化，无智能体交互、规划或记忆机制，与 Agent 无直接关联。

- **[TCR: A Trust-Aligned Text-Only Cross-Attention Ranker Distilling Multimodal LLM Reasoning for Recommendation Agents](https://doi.org/10.1145/3774905.3795732)** — `WWW-2026 · Short·5p` · _Adobe Systems_
  <br>**问题与动机**：大语言模型与多模态大模型虽具备强大的语义推理能力，但因其参数庞大、推理延迟高昂，难以直接部署于对实时性要求严苛的工业级搜索与推荐精排环节。
  <br>**核心方法**：提出轻量级纯文本交叉注意力重排智能体 TCR：通过多教师软标签融合策略，将多个视觉-语言大模型的深层多模态推理能力蒸馏压缩至采用 LoRA 微调的紧凑型 DeBERTa 纯文本模型中，并对齐置信度校准与透明度以兼顾生产级低延迟与用户可信度。
  <br>**为何未入 Agent 主榜**：虽标题提及推荐智能体，实为蒸馏多模态推理至轻量 DeBERTa 做单轮交叉注意力精排，与 Agent 无直接关联。

- **[ThinkRec: Thinking-based recommendation via LLM](https://doi.org/10.1145/3774904.3792070)** — `WWW-2026 · 12p` · _Zhejiang University (ZJU) · Ant Group · Shanghai Artificial Intelligence Laboratory_
  <br>**问题与动机**：现有基于 LLM 的推荐方法多以直觉式的“系统 1”模式运行，仅依据点击历史匹配表面特征而缺乏深层行为逻辑推演，在复杂偏好场景下极易产生浅层或错误推荐。
  <br>**核心方法**：提出思考型推荐框架 ThinkRec，通过注入合成推理轨迹激活类思维链（CoT）推理，依次分析交互历史、识别偏好并结合目标物品决策；同时引入实例级专家融合机制，根据用户潜特征动态分配专家模型权重以适配多样化数据分布并降低推理难度。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 思维链推理推荐与实例级专家融合模型，无多轮交互、环境反馈或智能体决策闭环。

- **[Token-level Collaborative Alignment for LLM-based Generative Recommendation](https://doi.org/10.1145/3774904.3792727)** — `WWW-2026 · 11p` · _USTC · Ant Group · Rutgers University_
  <br>**问题与动机**：协同过滤的物品级偏好建模与 LLM 的词元级下一词元预测（NTP）优化之间存在根本错位，现有工作多将其视为上下文提示或经多阶段微调间接缓解，无法在优化层面显式调控生成过程。
  <br>**核心方法**：提出即插即用的词元级协同对齐框架 TCA4Rec：通过协同分词器将任意传统协同过滤模型输出的物品级对数几率映射至对齐 LLM 词空间的词元分布，再利用软标签对齐将该协同分布与独热真实标签融合为软目标监督训练，从而在保留生成范式的同时平衡行为对齐与语义流畅度。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 生成式推荐的词元级协同过滤信号软标签对齐框架，与智能体交互或工具路由无关。

- **[Towards Context-aware Reasoning-enhanced Generative Searching in E-commerce](https://doi.org/10.1145/3774904.3792562)** — `WWW-2026 · 11p` · _USTC · Kuaishou_
  <br>**问题与动机**：电商搜索的时空特征、交互历史与当前查询等复杂上下文蕴含互补的隐性意图，现有搜索方法难以充分整合异质上下文与候选物品的复杂关联，且缺乏显式推理轨迹支撑。
  <br>**核心方法**：提出上下文感知的推理增强生成式搜索框架：先将异质用户与物品上下文统一映射对齐为文本或文本 Semantic ID 表征；再通过交替结合 SFT 与强化学习的自演化后训练克服推理轨迹缺失难题，并针对搜索排序偏差提出去偏 GRPO 变体以提升排序质量。
  <br>**为何未入 Agent 主榜**：属于单轮电商生成式搜索的上下文对齐与去偏 GRPO 排序优化，无多轮主动交互或模拟反馈机制。

- **[Addressing Cross-Stage Decoupling of Semantic and Collaborative Signals in Generative Recommendation](https://doi.org/10.1145/3773078.3831736)** — `RecSys-2026 · 10p` · [`arXiv:2609.13678`](https://arxiv.org/abs/2609.13678) · _Kuaishou_
  <br>**问题与动机**：两阶段生成式推荐存在跨阶段信号解耦：分词阶段偏重文本语义而缺少协同约束，导致码字分配与下游错位；生成阶段又仅按交互重嵌入码本，反而丢弃了原始语义先验。
  <br>**核心方法**：提出双向信息补充框架 SCRec：通过协同增强分词将文本化的协同信号直接注入离散化过程，无需额外对齐任务；生成阶段利用语义引导机制以先验动态校准可学习码本嵌入；并引入流形对齐消除离散码本索引空间与稠密连续语义空间之间的几何失配。
  <br>**为何未入 Agent 主榜**：解决生成式推荐分词与生成阶段语义—协同信号解耦的流形对齐方法，属于单轮离散表征优化。

- **[Beyond Fixed Depths and Widths: Optimizing Textual Decoding Tries in LLM-based Generative Recommendation](https://doi.org/10.1145/3773078.3831786)** — `RecSys-2026 · 13p` · [`arXiv:2607.16633`](https://arxiv.org/abs/2607.16633) · _Michigan State University · Snap_
  <br>**问题与动机**：基于词表 ID 的 LLM 生成式推荐依赖约束前缀树进行束搜索，但现有方法仅关注丰富描述文本而忽视树结构设计，不合理的前缀深度与浅层过宽分支因子会损害解码命中率。
  <br>**核心方法**：提出词表 ID 与解码树协同设计框架 BONSAI：依据“自适应可变长度”与“受限浅层分支因子”两大准则，从物品元数据中抽取高推荐信息量词汇，并借助最小集合覆盖优化递归构建平衡高效的自适应前缀树，从而提升约束束搜索精度。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 生成式推荐的词表 ID 抽取与自适应约束解码前缀树优化方法，与推荐智能体无直接关联

- **[Beyond Index-Only RoPE: Integrating Time and Order for Generative Recommendation](https://doi.org/10.1145/3773078.3831831)** — `RecSys-2026 · Short·5p` · _University of Maryland, College Park_
  <br>**问题与动机**：在生成式推荐中，事件位置兼具“序列顺序”与“真实时间戳”两层含义，而标准旋转位置编码（RoPE）仅编码顺序索引，现有工作多靠额外偏置或嵌入补救，未能发挥旋转注意力优势。
  <br>**核心方法**：提出融合时间与顺序的旋转位置编码族 Time-and-Order RoPE（TO-RoPE），设计了早期融合、按维度切分与按注意力头切分三种轻量级变体；通过将时间与顺序信号按维度或注意力头隔离分配，避免两者在同一旋转平面内产生信号干扰，提供更清晰的归纳偏置。
  <br>**为何未入 Agent 主榜**：属于生成式推荐中融合序列顺序与真实时间戳的旋转位置编码改进方法，属于基础表示层，与 Agent 无关

- **[Choosing What Matters: Query-Aware Multimodal Routing for Conversational Recommendation](https://doi.org/10.1145/3773078.3831803)** — `RecSys-2026 · 6p` · _Sungkyunkwan University_
  <br>**问题与动机**：对话式推荐可融合结构化、协同、文本与视觉等多源证据，但现有方法多采用固定权重的多模态融合，无法根据每段对话的具体语境动态调节不同模态证据的贡献。
  <br>**核心方法**：在 MSCRS 基础上提出查询感知的多模态路由框架 QAMR-CRS：根据当前对话上下文与提及实体预测各模态权重，在实体粒度上动态路由知识图谱、共现关系、文本相似度与图像相似度四类证据，并将其编码为提示前缀输入模型；同时引入经验证集筛选的残差校准机制缓解知识图谱模态过度主导问题。
  <br>**为何未入 Agent 主榜**：针对传统非交互 CRS 的实体粒度多模态证据加权融合方法，属于提示前缀特征路由而非智能体交互或工具路由。

- **[CoFiRec: Coarse-to-Fine Tokenization for Generative Recommendation](https://doi.org/10.1145/3773078.3831740)** — `RecSys-2026 · 10p` · _UIUC · Meta · UC San Diego (UCSD)_
  <br>**问题与动机**：现有生成式推荐在构建离散 Semantic ID 时常将 ID、类目、文本等异构属性压入单一隐空间后再量化，掩盖了语义层级结构，难以刻画用户从宽泛兴趣向具体选择的演进过程。
  <br>**核心方法**：提出由粗到细的生成式推荐框架 CoFiRec：在分词阶段独立量化高层类目、细粒度文本与协同信号并保留层级顺序；在自回归解码阶段按由粗到细的顺序逐步生成物品 token，从而显式对齐并捕捉用户意图的渐进细化过程。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐的由粗到细 Semantic ID 分词与自回归预测方法，无多轮交互、工具调用或智能体闭环

- **[CoSID: Concept-Conditioned Semantic-ID Decoding for Efficient Generative Recommendation](https://doi.org/10.1145/3773078.3841283)** — `RecSys-2026 · Short·4p` · _National Research University Higher School of Economics_
  <br>**问题与动机**：标准自回归 Semantic ID 推荐将长度为 T 的历史展开为 TK 个码字拉长了上下文，且束搜索每步解码均需重入庞大的主干网络，导致解码吞吐率低且随主干深度急剧恶化。
  <br>**核心方法**：提出概念条件解码器 CoSID：在编码阶段将用户交互历史一次性压缩编码为紧凑的“下一物品概念”向量，随后将整个约束束搜索过程完全剥离出主干网络，交由带 KV Cache 的轻量级解码器独立完成所有 Semantic ID 步进生成，使推理吞吐与主干深度解耦。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐的概念条件轻量化 Semantic ID 解码加速架构，不涉及智能体规划、工具调度或多轮交互

- **[Coarse-to-Fine Long-term Interest Modeling for Generative Recommendation](https://doi.org/10.1145/3773078.3831769)** — `RecSys-2026 · 10p` · [`arXiv:2602.05663`](https://arxiv.org/abs/2602.05663) · _Tsinghua University · BUPT · Kuaishou_
  <br>**问题与动机**：注意力二次复杂度限制了生成式推荐对长序列的利用，而现有长序列迁移方案忽略了 Semantic ID 前缀对应宽泛语义类目、后缀定位具体物品的层级信号差异。
  <br>**核心方法**：提出由粗到细的长序列生成框架 GLASS：生成前缀时通过 SID-Tier 将长期交互映射为统一兴趣向量并与候选码交叉建模；生成后缀时利用已生成的粗粒度码作为动态键执行语义硬检索提取相关历史，经自适应门控融合以校准细粒度 token 的生成轨迹。
  <br>**为何未入 Agent 主榜**：属于面向单轮生成式推荐的长序列兴趣检索与 Semantic ID 层级校准模型，无多轮交互或智能体决策机制

- **[Codebook-Based Semantic IDs in Generative Recommendation: Enabling Interface, Emerging Bottleneck](https://doi.org/10.1145/3773078.3831806)** — `RecSys-2026 · 7p` · [`arXiv:2611.40864`](https://arxiv.org/abs/2611.40864) · _National Research University Higher School of Economics_
  <br>**问题与动机**：基于码本量化的 Semantic ID 虽打通了生成式检索，但单一离散码在实践中难以兼顾行为相似性、长尾个体保护、动态目录漂移与 LLM 对齐等多重约束，成为当前性能瓶颈。
  <br>**核心方法**：本文作为立场综述，系统梳理“物品分词—生成预测”两阶段范式，围绕目标失配、身份与共享冲突、动态场景静态码、LLM 对齐税及服务反馈缺失五大结构性裂痕展开剖析，并从模型容量、目录规模与交互密度探讨其适用边界，提出原生化分词与协同设计研究议程。
  <br>**为何未入 Agent 主榜**：属于聚焦生成式推荐中离散码本 Semantic ID 瓶颈与协同设计的立场综述，不涉及推荐智能体交互与决策架构

- **[DPGR: Dual-Domain Spatiotemporal Generative Retrieval for Intent-Aware Local Life Service Recommendation](https://doi.org/10.1145/3773078.3831742)** — `RecSys-2026 · 11p` · _Meituan_
  <br>**问题与动机**：本地生活平台中用户的图文内容浏览与 POI 收藏往往在同一会话内受同一潜意图因果驱动，但现有生成式检索将内容域与 POI 域信号割裂建模，无法捕捉跨双域的共享潜意图结构。
  <br>**核心方法**：提出双域时空生成式检索框架 DPGR：设计时空状态条件 token 建模，在编码器多层注入动态用户上下文以自适应重加权双域信号；同时不再直接生成物品，而是将双域行为量化为离散意图码，预测会话 Top-K 意图并通过多路并行 ANN 检出多样化候选。
  <br>**为何未入 Agent 主榜**：融合内容与 POI 双域时空信号及离散意图码预测的生成式检索框架，无多轮交互或智能体决策。

- **[Distribution-Level Contrastive Supervision for Generative Recommendation](https://doi.org/10.1145/3773078.3831770)** — `RecSys-2026 · Short·5p` · _USTC · CUHK · National University of Singapore (NUS)_
  <br>**问题与动机**：生成式推荐通过词元生成替代大规模候选排序，但其训练信号仍局限于离散编码预测，忽略了词元化器本身自然产出的软分配概率信息，限制了语义迁移与整体优化效果。
  <br>**核心方法**：提出面向生成式推荐的分布级对比监督方案及即插即用对齐框架 SODA：将词元化器多层码本产生的软分配概率视为细粒度语义目标，利用类似 BPR 的对比目标将推荐模型表征与目标分布表征对齐并拉远负样本表征，在不改变解码阶段的前提下为训练注入更丰富的语义监督信号。
  <br>**为何未入 Agent 主榜**：利用分词器软分配概率做分布级对比监督的生成式推荐方法，属于单轮生成式推荐表征对齐，与 Agent 无关。

- **[Do SID Alignments Help Generative Recommendation? A Research and Practice Note on OpenOneRec Diagnostics](https://doi.org/10.1145/3773078.3841246)** — `RecSys-2026 · Demo/LBR·3p` · _Tsinghua University_
  <br>**问题与动机**：生成式推荐广泛使用 Semantic ID（SID）表达物品并常辅以对齐训练，但 SID 对齐是否以及如何真正帮助生成式推荐，在工程实践中仍缺乏系统性实证诊断。
  <br>**核心方法**：作为面向 OpenOneRec 体系的研究与实践诊断笔记，本文以评估“SID 对齐机制对生成式推荐的作用”为切入点，系统剖析不同对齐设计在 OpenOneRec 框架下的诊断表现与实践启示。（官方索引暂缺原文摘要）
  <br>**为何未入 Agent 主榜**：属于 OpenOneRec 生成式推荐框架中 Semantic ID 对齐机制的诊断分析笔记，属单轮生成推荐范畴，与 Agent 无关

- **[Don't Waste the Last Token: A Quantizer-Agnostic Quality Boost from Semantic ID Collision Resolution](https://doi.org/10.1145/3773078.3841287)** — `RecSys-2026 · Short·4p` · _National Research University Higher School of Economics_
  <br>**问题与动机**：生成式推荐用量化器为物品分配离散 Semantic ID 时易发生编码冲突，常规消歧在末尾追加码本充当无意义顺序计数器，白白浪费了最后一个 Token 的容量。
  <br>**核心方法**：保持原有量化器、生成式模型及 Semantic ID 长度不变，将末尾纯粹用于去重的序数计数器替换为同时承载有效内容或协同信号的新 Token，使末尾码本在唯一区分冲突物品的同时向生成式模型注入额外的语义或协同信息，实现量化器无关的推荐质量增益。
  <br>**为何未入 Agent 主榜**：属于生成式推荐中 Semantic ID 离散码本冲突消歧改进方法，面向单轮静态物品生成，与 Agent 无关

- **[EGR: Embedding-Native Generative Retrieval with a Shared LLM](https://doi.org/10.1145/3773078.3831916)** — `RecSys-2026 · 7p` · _Snap_
  <br>**问题与动机**：现有生成式检索中，Semantic ID 方案依赖离散量化与复杂词表映射，而传统向量方案分离训练物品编码器与查询生成器，导致用户与物品表示对齐受限。
  <br>**核心方法**：提出原生嵌入生成式检索框架 EGR，使用单个共享 LLM 在同一嵌入空间内分别从物品元数据与用户交互历史学习稠密表示，将物品直接索引为向量、将用户历史编码为检索查询，并通过联合对比学习聚拢相关物品并对齐查询与目标物品。
  <br>**为何未入 Agent 主榜**：使用共享 LLM 学习用户与物品稠密嵌入的单轮对比检索方法，属于生成式召回而非推荐智能体。

- **[Empowering Cross-Domain Sequential Recommendation with Hybrid Tokenization and Serial-Parallel Decoding](https://doi.org/10.1145/3773078.3831777)** — `RecSys-2026 · 10p` · [`arXiv:2607.28659`](https://arxiv.org/abs/2607.28659) · _City University of Hong Kong (CityU) · ByteDance_
  <br>**问题与动机**：将生成式推荐用于跨域序列推荐时存在两大痛点：分词阶段忽略了跨领域的协同相关性，而生成阶段依赖束搜索等串行自回归解码，导致在线推理延迟过高，难以满足实时服务要求。
  <br>**核心方法**：提出跨域生成框架 GenCDSR：分词阶段设计多塔混合量化机制，通过层次化的跨域共享、域特定与细粒度码本联合捕获共性与个性协同关联；解码阶段利用 Semantic ID 的层次结构实现部分并行的串并行解码策略，在保持生成一致性的同时大幅降低延迟。
  <br>**为何未入 Agent 主榜**：面向跨域序列推荐的混合量化 Semantic ID 与串并行解码优化，属于静态生成式检索架构。

- **[Fusion AutoEncoder: Feature-Grounded Embeddings for Products with Mixed Structured Attributes](https://doi.org/10.1145/3773078.3841259)** — `RecSys-2026 · Demo/LBR·3p`
  <br>**问题与动机**：工业商品目录混杂类别、数值商业信号、多值属性、向量特征与大量缺失值，将其转写后交由大文本编码器既易丢失细粒度数值结构，又导致表征刷新与线上部署成本高昂。
  <br>**核心方法**：提出掩码自编码器 Fusion AutoEncoder：针对混杂结构属性采用特征专属编码器与残差融合压缩信息，并设计缺失值感知掩码与轻量重建头从掩蔽输入中还原各特征组，学得紧凑且扎根属性的实体嵌入，可直接用于检索、排序与 Semantic ID 生成。
  <br>**为何未入 Agent 主榜**：属于异构结构化商品属性的掩码自编码器表征学习模型，用于静态检索、排序与 Semantic ID 生成，与 Agent 无关

- **[Generative Spatiotemporal Intent Sequence Recommendation via Implicit Reasoning in Amap](https://doi.org/10.1145/3773078.3831861)** — `RecSys-2026 · 9p` · [`arXiv:2605.28888`](https://arxiv.org/abs/2605.28888) · _Alibaba Group_
  <br>**问题与动机**：生成式时空意图序列推荐要求方案在时空约束下逻辑连贯且物理可执行，但直接部署 LLM 推理面临严苛延迟瓶颈，且通用知识与现实约束脱节易产生时空错配方案。
  <br>**核心方法**：提出轻量级隐式推理框架 GPlan：通过渐进式隐式思维链蒸馏将显式规划逻辑压缩进预留潜变量 token，使小模型无需生成长推理文本即可完成复杂规划；同时设计时空反事实 DPO，构造反事实上下文-方案对来增强模型对真实时空约束的敏感度。
  <br>**为何未入 Agent 主榜**：将显式思维链蒸馏为潜变量并结合时空反事实 DPO 的单轮序列规划推荐，无多轮交互与工具调度。

- **[Hypothesis-Driven Shelf Generation for Personalised Recommendation](https://doi.org/10.1145/3773078.3831914)** — `RecSys-2026 · 9p` · _Spotify_
  <br>**问题与动机**：现代推荐界面广泛采用主题“货架”组织内容，但工业界依赖手工模板绑定固定召回逻辑的做法只能覆盖宽泛意图，难以横向扩展至千人千面的长尾个性化品味需求。
  <br>**核心方法**：提出由自然语言内容假设驱动的货架生成系统，将流程解耦为假设生成、受限生成式曲库检索履行、货架对齐与精选、离线 LLM 评判及预计算服务四阶段，使货架规划与曲库检索可独立优化，并支持将前沿 LLM 的规划能力蒸馏至紧凑模型中部署。
  <br>**为何未入 Agent 主榜**：离线生成主题货架假设并执行受限检索与预计算服务的版面编排流水线，无在线交互与智能体自主决策。

- **[MDGR: Masked Diffusion Generative Recommendation](https://doi.org/10.1145/3773078.3831862)** — `RecSys-2026 · 10p` · _Alibaba Group · Wuhan University_
  <br>**问题与动机**：自回归生成式推荐受固定生成顺序与串行解码限制，既难捕捉不同 Semantic ID 位置间的全局多维特征依赖，也无法适应用户关注属性的差异与实时延迟需求。
  <br>**核心方法**：提出掩码扩散生成式推荐框架 MDGR：底层采用并行码本打破序列化约束，训练阶段沿时间与样本维度自适应构造掩码监督信号，推理阶段设计基于预热的两阶段并行解码策略，在多步并行迭代中高效生成全局一致的 Semantic ID。
  <br>**为何未入 Agent 主榜**：属于单轮掩码扩散生成式推荐与并行 Semantic ID 解码方法，无智能体规划、工具调用或多轮交互机制

- **[Not All Branches Are Equal: Adaptive Semantic ID Construction for Generative Recommendation](https://doi.org/10.1145/3773078.3831756)** — `RecSys-2026 · 10p` · [`arXiv:2611.11549`](https://arxiv.org/abs/2611.11549) · _Ben-Gurion University of the Negev_
  <br>**问题与动机**：现有生成式推荐多以固定分支的残差或分层量化构造 Semantic ID，假设各层 token 语义独立，与生成模型隐式依赖前缀的树状层次结构存在根本错配。
  <br>**核心方法**：提出自适应轮廓树 AST，通过自顶向下的分裂聚类将 Semantic ID 构造为树上路径；在每个节点依据轮廓系数最大化动态决定分支数量（密集区细粒度划分、均质区紧凑聚合），并引入约束分裂机制保证最小概率质量以强化长尾物品监督。
  <br>**为何未入 Agent 主榜**：基于自适应轮廓树构造树状前缀 Semantic ID 的分词方法，属于单轮生成式推荐离散编码。

- **[PCP-Decoding: Training-Free Personalized Category-Relative Popularity Calibration for Generative Retrieval](https://doi.org/10.1145/3773078.3841288)** — `RecSys-2026 · Demo/LBR·3p` · _JD.com · Zhejiang University (ZJU)_
  <br>**问题与动机**：生成式检索模型在推理解码时往往存在流行度偏差，且不同用户的类目偏好与对流行度的敏感度各异，若通过重训模型校准不仅开销高也缺乏灵活性。
  <br>**核心方法**：围绕生成式检索的推理解码环节切入，提出名为 PCP-Decoding 的免训练个性化类目相对流行度校准方法，旨在于不修改模型参数的前提下，结合类目相对流行度与个性化因子对解码过程进行校准。（官方索引暂缺原文摘要）
  <br>**为何未入 Agent 主榜**：属于生成式检索推理阶段的免训练流行度校准解码方法，属单轮静态检索后处理，与 Agent 无关

- **[PLAIN: An Explainable Generative Search System Enhanced by Multi-granularity Semantic Alignment](https://doi.org/10.1145/3773078.3831884)** — `RecSys-2026 · 10p` · _Kuaishou_
  <br>**问题与动机**：现有生成式搜索模型生成的 Semantic ID（SID）往往缺乏明确语义对应而削弱码本可解释性，且非结构化码本形成全连接搜索空间，迫使生成器在高度纠缠的路径中解码。
  <br>**核心方法**：提出可解释生成式搜索系统 PLAIN，集成多阶段码本构建（MCC）与统一生成式检索（UGR）：MCC 基于 LLM 生成的类目与元数据标签，对闭集类目用硬分配、对开集元数据用软分配构建分层主题路径；UGR 利用对称上下文编码器通过知识蒸馏与半监督分层量化将查询与物品对齐至该结构化标签空间。
  <br>**为何未入 Agent 主榜**：基于多阶段码本与语义对齐的可解释单轮生成式搜索系统，属于传统 Semantic ID 生成式检索，与 Agent 无关。

- **[Purifying Interaction Sequences: Topology-Aware Spectral Denoising for Side-Information Integrated Sequential Recommendation](https://doi.org/10.1145/3773078.3831773)** — `RecSys-2026 · 9p` · _Hunan University_
  <br>**问题与动机**：在融合边信息的序列推荐中，用户历史交互序列往往夹杂噪声行为，直接结合复杂关联拓扑与边信息进行建模容易放大干扰，亟需对交互序列进行针对性的去噪净化。
  <br>**核心方法**：针对融合边信息的序列推荐任务，从拓扑感知的谱域去噪（Topology-Aware Spectral Denoising）切入，结合交互拓扑结构与频谱滤波思想净化原始含噪用户交互序列并整合辅助边信息，以支撑后续稳健的序列意图建模（官方索引暂缺原文摘要）。
  <br>**为何未入 Agent 主榜**：面向融合边信息序列推荐的拓扑感知谱域交互序列去噪方法，属于纯序列推荐去噪技术，与 Agent 无关。

- **[RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation](https://doi.org/10.1145/3773078.3831821)** — `RecSys-2026 · 10p` · [`arXiv:2607.12945`](https://arxiv.org/abs/2607.12945) · _University of Glasgow · The Ohio State University · Carnegie Mellon University (CMU) (+1)_
  <br>**问题与动机**：近期序列推荐引入隐空间多步推理以增加测试时计算，但现有方法将推理与预测耦合在单一 d 维隐状态中，不仅限制了推理深度，还往往依赖复杂的多阶段强化学习训练。
  <br>**核心方法**：提出无强化学习的递归推理框架 RecRec：先由上下文压缩器配合兴趣多样性正则，将主干隐状态蒸馏为多组互斥的潜在兴趣向量；再由递归推理器在解耦的独立隐空间中迭代精炼，结合深度监督使模型在推理时无需重训即可自由扩展推理步数。
  <br>**为何未入 Agent 主榜**：属于单轮序列推荐的隐空间多步递归推理框架，仅提升单次前向预测计算深度，与智能体推荐无关

- **[RecTemp: Temporal Reasoning in Recommendation Systems](https://doi.org/10.1145/3773078.3831724)** — `RecSys-2026 · Demo/LBR·3p` · _University of Haifa · LinkedIn · Ben-Gurion University of the Negev_
  <br>**问题与动机**：用户偏好、意图与上下文随时间持续演化，准确刻画短期动态与长期趋势是跨电商、媒体与金融等推荐场景的根本挑战，而 LLM 与基础模型的发展为建模时序历史提供了新契机。
  <br>**核心方法**：本文为 RecTemp 2026 研讨会概览，旨在搭建学界与工业界交流平台，聚焦推荐系统中的时间推理议题，系统涵盖序列与会话推荐、时间感知学习、动态演化用户画像、时序上下文融合、跨领域时间模式及基于 LLM 的推荐时间推理等核心方向。
  <br>**为何未入 Agent 主榜**：聚焦推荐系统时序推理与动态偏好演化的 RecTemp 研讨会概览，属于通用时序推荐议题而非 Agentic 推荐专题。

- **[SAGE: Sequence-level Adaptive Gradient Evolution for Generative Recommendation](https://doi.org/10.1145/3773078.3831745)** — `RecSys-2026 · 9p` · _Xiaohongshu_
  <br>**问题与动机**：在利用强化学习对齐生成式推荐列表时，现有的梯度有界策略优化（GBPO）按单样本计算静态裁剪边界，忽略了稀疏正样本价值、低多样性负列表与多目标奖励分辨，陷入“静态边界瓶颈”。
  <br>**核心方法**：提出序列级自适应梯度演化优化器 SAGE：保留 SFT 接 RLHF 接口，用列表感知的自适应裁剪代理替代静态边界——以序列级几何平均概率比驱动整列更新，依据优势正负与列表多样性动态设定裁剪界限，并通过“先解耦后聚合”的优势计算保留多目标区分度。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐列表的序列级强化学习策略梯度对齐优化器，未涉及多轮交互轨迹或模拟反馈智能体

- **[SequenceO1: End-to-End Ultra-Long (100K) Sequence Modeling in Recommendation with Low-Rank Caching](https://doi.org/10.1145/3773078.3831864)** — `RecSys-2026 · 10p` · [`arXiv:2609.08443`](https://arxiv.org/abs/2609.08443) · _ByteDance_
  <br>**问题与动机**：短视频推荐需建模十万级超长序列，但现有端到端目标交叉注意力（STCA）计算复杂度随序列长度线性增长，导致传统方案被迫截断历史或拆分为两阶段，损失长程优化能力。
  <br>**核心方法**：提出超长序列建模框架 SequenceO1：模型层用草图注意力（Sketch Attention）借可学习原型将超长历史压缩为定长用户草图，与近期 10K 序列分双尺度交叉推理后融合；系统层利用训练侧与服务侧用户草图 KV Cache 复用、多请求批处理及算子融合消除长度依赖开销。
  <br>**为何未入 Agent 主榜**：属于短视频推荐中面向十万级超长历史序列的压缩注意力与缓存加速模型，属于传统序列建模，与 Agent 无关

- **[Structuring and Tokenizing Distributed User Interest Context for Generative Recommendation](https://doi.org/10.1145/3773078.3831928)** — `RecSys-2026 · 10p` · [`arXiv:2606.20554`](https://arxiv.org/abs/2606.20554) · _UIUC · Meta_
  <br>**问题与动机**：生成式推荐难以同时高效融合全局协同图与物品语义：现有图序列化或 GNN 存在扩展性瓶颈与局部视野局限，而启发式语义离散化又缺乏协同信号的显式监督。
  <br>**核心方法**：提出可扩展框架 G2Rec：先构建边数呈 O(M log M) 稀疏化的物品共现图作为底层结构，再通过 O(ρM log M) 复杂度的稀疏软聚类从图中提取分布式兴趣原型与物品兴趣画像，最后将其与用户交互物品共同 token 化后输入生成式序列模型训练。
  <br>**为何未入 Agent 主榜**：结合稀疏物品共现图软聚类与语义分词的生成式序列推荐框架，无智能体规划或交互机制。

- **[The Text on the Creative: An Under-Exploited Ranking Modality for Short-Form Video Ads](https://doi.org/10.1145/3773078.3831887)** — `RecSys-2026 · 9p` · _Meta_
  <br>**问题与动机**：短视频广告画面中叠加的促销文案、价格与行动号召等文本蕴含强排序信号，但因逐帧视觉大模型推理成本高昂且难以低开销接入现有排序模型，长期未获充分挖掘。
  <br>**核心方法**：提出面向工业排序的创意文本挖掘方案：以轻量专用 OCR 结合 CTR 质量评分及无窗 SSIM 去重智能抽帧来压缩视觉感知开销；再将识别文本编码为 TF-IDF 词元与离散 RQ-VAE Semantic ID，直接接入现有稀疏嵌入表而免建独立稠密塔，兼顾语义压缩与长尾词法召回。
  <br>**为何未入 Agent 主榜**：属于短视频广告画面 OCR 文本挖掘与 RQ-VAE 稀疏特征接入排序的工程方案，无任何智能体交互或决策机制

- **[Tokens are All You Need: Dual-purpose Semantic IDs for Achieving LLM-Level I/O Efficiency in Recommendation Systems](https://doi.org/10.1145/3773078.3831900)** — `RecSys-2026 · 8p` · [`arXiv:2607.24865`](https://arxiv.org/abs/2607.24865) · _Google / DeepMind_
  <br>**问题与动机**：大规模推荐受限于海量稠密嵌入表的“内存墙”瓶颈；现有生成式检索虽将 ID 离散化，但高维上下文仍依赖稠密向量存储，导致系统 I/O 与存储开销居高不下。
  <br>**核心方法**：借鉴图像压缩思想提出双用途 Semantic ID，通过层次化量化将连续嵌入压缩为同时承担两项职责的离散 token：一方面接入可学习嵌入表建模协同交互身份，另一方面经轻量语义解码器按需实时重构近似内容嵌入，替代海量向量存储。
  <br>**为何未入 Agent 主榜**：面向大表内存瓶颈的层次化双用途 Semantic ID 压缩与重构方案，属于生成式推荐表示学习。

- **[Topology-Aware Tokenization for Generative Recommendation](https://doi.org/10.1145/3773078.3831780)** — `RecSys-2026 · 10p` · [`arXiv:2607.18600`](https://arxiv.org/abs/2607.18600) · _UIUC_
  <br>**问题与动机**：现有生成式推荐在将连续语义表征量化为离散 Semantic ID 时，往往发生“拓扑畸变”，即破坏了预训练空间中原有的物品邻接关系，误导生成模型对物品相似度的感知。
  <br>**核心方法**：提出拓扑感知分词框架 TopoTok，通过三层渐进式蒸馏替代单一量化监督，在量化全层级保持语义拓扑结构：利用组间蒸馏刻画全局聚类关系，组内蒸馏细化簇内局部结构，项间蒸馏对齐个体层面邻近关系，使离散码精准继承原始语义空间几何特性。
  <br>**为何未入 Agent 主榜**：属于生成式推荐中保持语义空间拓扑结构的离散 Semantic ID 量化分词方法，无智能体交互或决策机制

- **[Towards Full Candidate Interaction: A Comprehensive Comparison Network for Better Route Recommendation](https://doi.org/10.1145/3773078.3831869)** — `RecSys-2026 · 9p` · _Alibaba Group_
  <br>**问题与动机**：路线推荐决策取决于候选间非重叠路段的细粒度空间差异，而现有“先独立表征再对比”的物品优先范式会在特征聚合中不可逆地丢失这些决定性局部对比信息。
  <br>**核心方法**：提出综合对比网络 CCN，反转信息流并在成对空间直接推理：先针对路线对的非重叠路段构造显式对比特征，再经综合对比模块结合各路线与其他所有候选的对比上下文进行交互，最后由可解释成对打分网络将偏好分解至独立物理字段以输出选择依据。
  <br>**为何未入 Agent 主榜**：针对路线推荐的非重叠路段成对比较排序网络，属于传统静态结构化候选对比打分模型。

- **[Towards Generalizable and Efficient Large-Scale Generative Recommenders](https://doi.org/10.1145/3773078.3831905)** — `RecSys-2026 · 8p` · [`arXiv:2605.23312`](https://arxiv.org/abs/2605.23312) · _Netflix_
  <br>**问题与动机**：将生成式推荐扩展至大模型规模时，预训练收益不会自动转化为线上收益，还面临任务上限差异、万亿行为序列高频重训开销、缓存服务导致目标陈旧及新物品冷启动等制约。
  <br>**核心方法**：基于偏移缩放律诊断不同下游任务的容量收益，并针对生产约束提出协同设计：采用多 token 预测对齐服务延迟、结合采样 Softmax 与投影解码头加速高频重训，并引入语义物品塔配合协同嵌入掩码以提升冷启动新物品的泛化评分能力。
  <br>**为何未入 Agent 主榜**：研究大模型生成式推荐的缩放律、多 token 预测与冷启动优化，属于静态序列生成模型工程。

- **[UniPinRec: Unifying Generative Retrieval and Ranking at Pinterest Scale](https://doi.org/10.1145/3773078.3831921)** — `RecSys-2026 · 10p` · _Pinterest_
  <br>**问题与动机**：现代推荐的召回与排序虽均采用大 Transformer 编码同一份用户行为数据，但现有方案仍割裂输入格式、训练流程与线上服务栈，造成大量参数、算力与服务开销重复。
  <br>**核心方法**：提出全栈统一框架 UniPinRec，通过共享 Transformer 将用户行为编码为候选无关表征并分叉至向量召回与交叉注意力排序头；结合掩码动作建模（MAM）避免序列交织、混编行为与曝光样本联合训练，以及跨阶段复用 KV Cache，在单一模型与服务栈中完成两阶段任务。
  <br>**为何未入 Agent 主榜**：属于工业级传统召回与排序全栈统一 Transformer 架构，聚焦特征编码与服务复用，与智能体推荐无直接关联

- **[UniRec: A Unified Expressive-Aligned Generative Recommendation Framework for E-commerce](https://doi.org/10.1145/3773078.3831776)** — `RecSys-2026 · 9p`
  <br>**问题与动机**：现有生成式推荐仅在紧凑 Semantic ID 上自回归解码，缺乏判别式模型依赖的物品侧显式特征交叉，叠加推荐固有的一对多不确定性，使其性能上限长期受限于表达能力不足。
  <br>**核心方法**：提出表达对齐的统一生成框架 UniRec：先通过属性链（CoA）预生成物品属性恢复物品侧特征交叉、降低生成熵；再结合防坍缩的容量均衡码本与场景条件解码上下文（CDC）注入场景信号并强化跨层依赖，最后采用 RFT 与 DPO 联合微调对齐业务目标。
  <br>**为何未入 Agent 主榜**：属于电商单轮生成式推荐的属性链预生成、码本均衡与后训练对齐框架，无多轮交互或智能体决策机制

- **[What Reasoning Should a Recommender Have? Designing Reasoning for Inference-Time Scaling in Recommendation](https://doi.org/10.1145/3773078.3831944)** — `RecSys-2026 · 6p` · _University of Glasgow_
  <br>**问题与动机**：LLM 可在推理期通过额外计算步换取更高精度，但在推荐场景中究竟应设计隐式、文本还是混合形态的推理轨迹，以及如何实现最佳推理期算力扩展性价比，目前仍缺乏清晰准则。
  <br>**核心方法**：本博士课题围绕“推理期扩展的推荐推理设计”推进三项核心工作：首先在传统序列推荐中将推理轨迹与预测兴趣表征解耦（RecRec）；其次探索面向 Semantic ID 生成式推荐的原生推理轨迹形态；最后建立跨隐式与文本轨迹的等算力预算对比评估体系以揭示最优设计方案。
  <br>**为何未入 Agent 主榜**：研究序列推荐与 Semantic ID 生成式推荐的推理期 CoT 算力扩展设计，仍属单轮静态推荐，与 Agent 无关

- **[hoploy: a Plugin-Based Inference Layer for Path-Based Explainable Recommendation over Knowledge Graphs](https://doi.org/10.1145/3773078.3831856)** — `RecSys-2026 · 6p` · _University of Cagliari_
  <br>**问题与动机**：基于知识图谱路径推理的可解释推荐通过实体—关系路径生成推荐依据，但现有实现主要面向离线训练与评估，缺乏支撑线上交互式部署的模型加载、图谱访问及实时解码解释能力。
  <br>**核心方法**：提出面向 hopwise 生态的开源插件化推理与解释层 hoploy，通过可配置 API 暴露预训练的知识图谱路径推理模型，支持训练时未见用户仅凭请求时即时偏好完成无状态推理；其插件架构允许开发者自定义请求响应结构、配置文件及将图谱路径词元映射为可读解释的解码逻辑。
  <br>**为何未入 Agent 主榜**：面向知识图谱路径推理可解释推荐的插件化在线推理与解码 API 层，属于图谱推荐部署工具而非智能体系统。

- **[Catalog-Native LLM: Speaking Item-ID dialect with Less Entanglement for Recommendation](https://openreview.net/forum?id=ia9vDh0Ltn)** — `ICLR-2026` · _University of Maryland, College Park · Roblox · University of Illinois at Chicago (+2)_
  <br>**问题与动机**：现代推荐需融合协同过滤的高效精准与 LLM 的语义推理能力，但协同信号缺乏显式语义而纯文本 LLM 难以捕捉隐式协同偏好，直接混合训练易引发模态间的破坏性干扰。
  <br>**核心方法**：提出物品 ID 与自然语言混合专家模型 IDIOMoE，将交互历史视为语言空间中的原生“方言”，并将预训练 LLM 每层前馈网络拆分为独立的文本专家与物品专家，借助 Token 类型门控实现解耦路由，在消除模态干扰的同时兼顾协同信号建模与原有文本推理能力。
  <br>**为何未入 Agent 主榜**：属于融合物品 ID 与文本的 MoE 静态生成式推荐对齐架构，无多轮交互、规划或工具路由，与 Agent 无关。

- **[Continual Low-Rank Adapters for LLM-based Generative Recommender Systems](https://openreview.net/forum?id=DBCNTM7mot)** — `ICLR-2026` · _University of Illinois, Urbana-Champaign · UIUC · Korea University (+3)_
  <br>**问题与动机**：LLM 推荐面对用户与物品的动态演化需持续学习，但现有基于 LoRA 的持续学习方法过度侧重保留旧任务记忆，忽视了推荐场景中过时历史偏好反而会干扰当前兴趣预测的矛盾。
  <br>**核心方法**：提出近端正则化单演化 LoRA 方法 PESO：在持续更新单个低秩适配器时，通过近端正则项将其锚定至最近一次冻结状态，在 LoRA 子空间内提供数据感知的逐方向约束，从而动态平衡旧知识保留与新偏好适应，及时捕捉近期用户行为。
  <br>**为何未入 Agent 主榜**：属于面向静态 LLM 生成式推荐的 LoRA 持续微调正则化方法，无交互控制、工具调用或智能体闭环，与 Agent 无关。

- **[Massive Memorization with Hundreds of Trillions of Parameters for Sequential Transducer Generative Recommenders](https://openreview.net/forum?id=LSHSaY4gYM)** — `ICLR-2026` · _Facebook · Meta · JD.com Silicon Valley Research Center (+1)_
  <br>**问题与动机**：工业级序列推荐扩展至万级至十万级超长历史虽能提升效果，但候选物品对全量历史的直接目标注意力会带来极高延迟、QPS 瓶颈与 GPU 算力成本，难以规模化部署。
  <br>**核心方法**：提出两阶段虚拟序列目标注意力框架 VISTA：先将长达百万级的用户历史序列摘要压缩为数百个表征 Token 并缓存在存储系统中，下游训练与推理时再让候选物品仅对这些缓存摘要 Token 执行注意力计算，从而以恒定下游算力开销实现终身历史序列建模。
  <br>**为何未入 Agent 主榜**：属于超长历史序列生成式推荐的离线摘要压缩与目标注意力加速方案，非 Agent 显式读写记忆，与 Agent 无关。

- **[Full-Sequence Masked Diffusion for Generative Recommendation](https://openreview.net/forum?id=1PgMS3zgSx)** — `NeurIPS-2026` · _USTC_
  <br>**问题与动机**：传统生成式推荐普遍采用自回归方式逐个预测序列元素，存在串行解码效率受限以及单向依赖建模难以充分刻画全局交互上下文的局限。
  <br>**核心方法**：提出基于词元重分配的概念擦除框架 TRACER：放弃直接抑制共享 Semantic ID，而是将涉及敏感概念的物品重映射至替代词元以实现隔离遗忘，最小化对共享词元上保留物品的干扰，并附加一致性正则项以维持保留物品之间的语义结构稳定。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐的掩码扩散解码（或词元概念遗忘）方法，无多轮交互、工具调度或智能体闭环，与 Agent 无关。

- **[PreDiff: Sequential Recommendation by Denoising Preference Distributions](https://openreview.net/forum?id=pzpHoCx0Yr)** — `NeurIPS-2026` · _USTC · Microsoft · Microsoft Research Asia Vancouver (+1)_
  <br>**问题与动机**：序列推荐中用户偏好高度集中在少数相关物品上，现有在嵌入空间加噪的扩散模型会导致相似候选物品得分差距微弱、极易被噪声淹没，使最相关候选最先失去区分度。
  <br>**核心方法**：提出偏好分布扩散模型 PreDiff，将扩散从嵌入空间移至各物品独立加噪的分布空间，降低排序混淆并简化逆向去噪；同时设计分布引导稀疏投影滤除低相关噪声以恢复嵌入语义结构，并构造编码物品相似度的软目标监督，强化候选簇内的细粒度排序。
  <br>**为何未入 Agent 主榜**：属于单轮序列推荐中的偏好分布空间扩散排序模型，无多轮交互、外部记忆或智能体规划闭环，与 Agent 无关。

- **[R-GRec: Relation-Guided Generative Recommendation via Collaborative Graph Supervision](https://openreview.net/forum?id=7mugzY6bNM)** — `NeurIPS-2026` · _Shanghai Jiaotong University · Microsoft · Communication University of China (+2)_
  <br>**问题与动机**：基于 Semantic ID 的生成式推荐主要依赖“历史到下一物品”的序列监督，仅能通过稀疏用户交互间接感知物品关联，导致显式的物品-物品协同拓扑结构被严重忽略。
  <br>**核心方法**：提出关系引导的生成式推荐框架 R-GRec：从用户交互中构建物品-物品协同图，并在生成式训练阶段引入邻居预测、拓扑对比与链路预测三项互补辅助目标，将显式协同图结构直接注入 Semantic ID 生成表征，且推理阶段无需额外图计算开销。
  <br>**为何未入 Agent 主榜**：属于基于物品协同图辅助监督的静态 Semantic ID 生成式推荐表征方法，无交互或智能体机制，与 Agent 无关。

- **[Rethinking Semantic ID Construction for Generative Recommendation: SimHash with Parallel Decoding and Semantic Alignment](https://openreview.net/forum?id=IBNgVQ7CIB)** — `NeurIPS-2026` · [`arXiv:2610.07402`](https://arxiv.org/abs/2610.07402) · _University of Illinois Chicago · VISA · Amazon (+2)_
  <br>**问题与动机**：生成式推荐普遍依赖复杂可学习量化器构建 Semantic ID，而免训练的 SimHash 长期被认为效果不佳；研究揭示其症结并非哈希本身，而是与自回归解码存在结构错配且离散化丢失语义。
  <br>**核心方法**：提出两阶段框架 FLASH 赋能免训练 SimHash 词元化：一方面采用并行解码替代自回归串行生成，消除哈希 Semantic ID 缺乏顺序依赖引发的结构错配；另一方面通过显式语义对齐机制补偿刚性离散化造成的信息损失，在零分词器训练开销下有效支撑冷启动与推荐泛化。
  <br>**为何未入 Agent 主榜**：属于静态生成式推荐的 SimHash 词元化与并行解码方法，仅处理单轮序列生成，与 Agent 无关。

- **[Trie-Aware Transformers for Generative Recommendation](https://openreview.net/forum?id=oxoJ8MqY3p)** — `NeurIPS-2026` · _Zhejiang University (ZJU) · Alibaba Group_
  <br>**问题与动机**：生成式推荐通常先将物品量化为层次化离散 token，再自回归预测下一物品；然而标准 Transformer 将序列拉平为线性流，忽略了物品 token 之间天然构成的前缀树（Trie）拓扑结构。
  <br>**核心方法**：提出模型无关、无超参数的 TrieRec 框架，通过两种位置编码向 Transformer 注入前缀树结构偏置：先用 Trie 感知绝对位置编码聚合节点深度、祖先与后代等局部结构上下文，再用拓扑感知相对位置编码将节点间结构关系注入自注意力以捕捉语义关联。
  <br>**为何未入 Agent 主榜**：属于生成式推荐中前缀树结构的位置编码改进，仅优化单轮序列建模，无智能体交互或决策闭环，与 Agent 无关

- **[CUBER: KEEP DEPENDENCY IN PARALLEL SID FOR GENERATIVE RECOMMENDATION](https://openreview.net/forum?id=H3ReHEhtpw)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：生成式推荐中基于乘积量化（PQ）的并行 Semantic ID 虽支持单步前向预测以提升效率，但各子空间独立量化会丢失物品空间中原本存在的层次依赖关系。
  <br>**核心方法**：提出 Cuber 框架以兼顾并行解码效率与层次结构：先用支持残差与乘积量化递归组合的 RPQ-Tree 构建带层次依赖的并行码本，再通过几何感知嵌入初始化将量化树结构迁移至词表嵌入，并利用部分树预测挖掘递进难负样本进行渐进训练。
  <br>**为何未入 Agent 主榜**：属于生成式推荐中基于残差与乘积量化树的并行 Semantic ID 码本构建方法，纯表征量化技术，与 Agent 无关

- **[Order-Marginalized Generation of Semantic and Collaborative IDs for Generative Recommendation](https://openreview.net/forum?id=Lg1FLMXfR8)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：当生成式推荐将语义与协同信息分别量化为两条独立标识链时，跨链 token 的生成顺序本质上仅构成偏序关系，而自回归模型强行指定的固定序列化顺序会损害推荐性能。
  <br>**核心方法**：提出顺序边缘化框架 LatticeRec，将跨链序列化顺序视为潜变量：以两条标识链已揭示的前缀定义规范状态，将等价交互前缀的不同交错路径归并到紧凑晶格中，进而利用动态规划无需枚举路径即可精确边缘化所有合法生成顺序，并结合覆盖率感知训练防止路径退化。
  <br>**为何未入 Agent 主榜**：属于生成式推荐中语义与协同双链 ID 的生成顺序边缘化晶格解码方法，纯静态离散标识生成，与 Agent 无关

- **[T-RoPE: Time-Aware Rotary Position Embedding for Sequential Recommendation](https://openreview.net/forum?id=WxTDDTWgDh)** — 🔥 **3.00** (`2;3;3;4`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：生成式推荐沿用 RoPE 仅编码交互索引，忽略了时间间隔与多尺度周期规律；且即便将时间戳代入标准 RoPE，其时间平移不变性仍使其无法感知季节等绝对时序语境。
  <br>**核心方法**：提出时间感知旋转位置编码 T-RoPE，在保持标准 RoPE 接口与线性计算开销的同时，用基于时间戳的角度、可学习时间系数、多尺度频率库、偏移查询对齐及非平稳键旋转替代纯索引旋转，从而打破时间平移不变性以捕捉多尺度行为周期。
  <br>**为何未入 Agent 主榜**：属于面向序列生成式推荐的时间感知旋转位置编码改进，纯底层序列位置建模技巧，与 Agent 无直接关联

- **[The Next Recommendation Is a Direction: Discovering High-Value Semantic Opportunities Beyond User History](https://openreview.net/forum?id=FfRlG0JV9Q)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：传统推荐系统局限于在已有候选中挑选下一物品，而在兴趣探索与生成式推荐场景中，更前置的关键问题是如何先在连续语义空间中定位尚未触达的高价值探索方向。
  <br>**核心方法**：提出群体锚定的连续方向搜索框架 NORTH：先从群体反馈中学习行为表征并结合用户短时历史生成个性化方向评分；再由策略网络从高潜群体锚点出发决策停留或移动并提出连续语义位移，随后在固定规模真实物品核心内落地评估方向价值。
  <br>**为何未入 Agent 主榜**：属于单轮兴趣探索中的连续语义空间方向检索策略，未涉及多轮交互、用户模拟或智能体决策闭环，与 Agent 无关

- **[From Next-Item to Multi-User Generation: Reformulating Cold-Start Recommendation via Parallel Generative Discrete Diffusion](https://openreview.net/forum?id=ESUfjmahnd)** — ⭐ **2.80** (`2;2;3;3;4`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：传统以用户为中心的推荐在冷启动下因反馈稀疏易陷入曝光僵局；而直接转向以物品为中心生成种子用户，又面临用户群体多模态分布与非序列特性带来的归纳偏置错配。
  <br>**核心方法**：将冷启动重构为以物品为中心的多用户生成任务，提出并行生成离散扩散模型 PD²：利用置换不变掩码离散扩散直接建立物品内容到潜在用户群体的非自回归映射，并设计间隔感知时空编码捕捉群体兴趣演化，实现多兴趣群组前瞻预测与高效并行解码召回。
  <br>**为何未入 Agent 主榜**：属于面向冷启动物品的离散扩散多用户群体生成召回模型，纯生成式静态匹配范式，与 Agent 无直接关系

- **[COIN: Collaborative Intent for Efficient Reasoning in Native Generative Recommendation](https://openreview.net/forum?id=GtnIwYNXOM)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：引入推理虽能提升生成式推荐效果，但原生推荐模型缺乏自然语言接口，难以像 LLM 那样自然表达中间推理步骤；若依赖外部 LLM 监督、强化学习或循环精炼又会带来过高开销。
  <br>**核心方法**：提出轻量级先规划后执行插件框架 COIN，从交互中学习粗粒度协同意图空间并以单 token 表达推理计划；训练阶段由轻量预测器提供候选意图，通过不确定性感知迁移损失以纯 next-token prediction 联合训练生成器，推理时仅额外生成单个意图 token 即可完成规划与 Semantic ID 预测。
  <br>**为何未入 Agent 主榜**：属于单轮原生生成式推荐的隐意图规划与 Semantic ID 预测方法，无多轮交互、工具调用或智能体闭环，与 Agent 无直接关联。

- **[Codes for Representation, Items for Prediction: Rethinking the Learning Interface of Semantic-ID Recommendation](https://openreview.net/forum?id=Jeo0c7YwbA)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：现有 Semantic ID 生成式推荐通常将共享离散码既用于物品表征又作为自回归预测目标，但自回归树路径在 teacher forcing 下仅直接监督目标分支，非目标子树内部条件概率缺乏当前样本的直接监督。
  <br>**核心方法**：基于“编码用于表征、物品用于预测”的解耦原则提出 Next-item Representation Prediction（NRP）框架，将共享 Semantic ID 嵌入组合为完整物品表征，并在无需独立物品嵌入表的情况下直接优化整物品级排序得分与全库精确打分。
  <br>**为何未入 Agent 主榜**：属于静态单轮 Semantic ID 推荐的表征与预测接口改进，无多轮交互、环境反馈或智能体决策闭环，与 Agent 无直接关联。

- **[GReCF: Generative Recommendation via Continuous-Space Collaborative Filtering](https://openreview.net/forum?id=8KmbGvhpIO)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：生成式推荐旨在突破固定目录限制生成契合用户演化偏好的新颖物品，但现有方法难以在连续内容空间中兼顾对历史偏好的忠实还原与超越已观测历史的可控协同外推。
  <br>**核心方法**：将生成式推荐建模为连续物品空间中的协同偏好场补全问题，在图像模态提出无参考框架 GReCF：抽取自适应多兴趣主题并通过残差偏好注意力注入预训练扩散模型，再结合跨用户共享训练与掩码兴趣训练学习主题共现以支持协同外推，同时构建合成数据与外推评测协议。
  <br>**为何未入 Agent 主榜**：属于连续图像空间的扩散式生成推荐方法，聚焦静态偏好注入与视觉内容合成，与推荐 Agent 无直接关联。

- **[Generalize or Remember? Rethinking Generative Recommendation from a Data-Centric Perspective](https://openreview.net/forum?id=v3XsDN0NWx)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)` · [`arXiv:2612.28748`](https://arxiv.org/abs/2612.28748)
  <br>**问题与动机**：基于 Semantic ID 的生成式推荐侧重通过共享编码实现跨物品泛化，却忽略了跨用户高频复现交互模式的记忆复用；强行专精记忆会损伤泛化能力，且记忆与泛化样本的梯度在训练中经常冲突。
  <br>**核心方法**：提出数据视角的记忆驱动同策略自蒸馏框架 MemOPSD：按目标转移是否受跨用户复现行为支撑划分记忆与泛化子集，先在复现交互上训练记忆专家教师，再沿学生自身自回归生成的 Semantic ID 轨迹执行同策略蒸馏，仅向记忆样本选择性迁移知识并保留全量原始生成目标。
  <br>**为何未入 Agent 主榜**：属于单轮 Semantic ID 生成式推荐的数据划分与同策略自蒸馏优化，无多轮交互、工具使用或智能体机制，与 Agent 无直接关联。

- **[Navigating User Behavior toward Personalized Multimodal Generation](https://openreview.net/forum?id=w2E7caNs70)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：现有 AIGC 流水线预设了精细的创作指令，但用户很少能主动描述视觉细节，而从交互历史生成可执行创作指令的过程既缺乏真实指令监督，又缺少将指令质量反向绑定用户意图的反馈信号。
  <br>**核心方法**：提出 NaviGen 框架：先在演化引导阶段通过演化搜索发掘“交互历史—偏好推理—创作指令”轨迹，制造自监督样本供模型蒸馏指令撰写能力；再在闭环对齐阶段优化三角自洽奖励，耦合所写指令、模型偏好预测与目标物品语义以锚定用户意图。
  <br>**为何未入 Agent 主榜**：属于面向个性化 AIGC 的单轮用户历史转创作指令生成方法，旨在对齐下游内容合成而非推荐智能体交互，与 Agent 无直接关联。

- **[RIGC: A Recommendation-Informed Foundation Model for Personalized Multimodal Content Generation](https://openreview.net/forum?id=Hv5cgCpQ6r)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：现有个性化多模态生成多采用“推荐压缩表征+冻结生成器渲染”的级联流水线，中间瓶颈导致生成阶段丢失细粒度用户上下文而退化为静态渲染，且统一模型内检索与多模态生成存在目标冲突与跨模态信用分配困难。
  <br>**核心方法**：提出统一混合 Transformer 基座模型 RIGC，让推荐检索与文本、图像生成共享同一注意力上下文以实现用户信息无损流动；通过多阶段对齐课程向原生多模态模型渐进注入推荐能力，并引入 Nested-GRPO 分层采样各模态并估计边际优势，解决跨模态联合反馈的信用分配难题。
  <br>**为何未入 Agent 主榜**：属于融合推荐检索与个性化多模态内容生成的单轮基座模型，主要解决跨模态联合生成对齐，无智能体交互闭环，与 Agent 无直接关联。

- **[Residual Trajectory Distillation for Generative Retrieval](https://openreview.net/forum?id=9xeLf4RXlj)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：在基于残差量化的生成式检索中，标准训练仅监督最终选中的硬 Semantic ID 编码而丢弃了量化过程中的残差轨迹，导致不同码字偏好坍缩为相同目标，且后续量化信息无法提前指导早期解码。
  <br>**核心方法**：提出残差轨迹蒸馏框架 ResTD，在不改变原有检索索引与推理流程的前提下，将冻结的残差量化索引器视为过程教师，把每层由残差诱导的码字软偏好分布蒸馏至解码器中间状态，使解码早期就能感知后续量化决策并保留细粒度区分度。
  <br>**为何未入 Agent 主榜**：属于基于残差量化 Semantic ID 的单轮生成式检索蒸馏方法，仅改进码本解码监督，无智能体交互与决策机制，与 Agent 无直接关联。

- **[SPRINT: Single-Step Generative Recommendation via Average Probability Velocity](https://openreview.net/forum?id=mhdCRhvKOV)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)` · [`arXiv:2609.34306`](https://arxiv.org/abs/2609.34306)
  <br>**问题与动机**：基于 Semantic ID 的生成式推荐无论采用自回归逐词解码还是多轮精炼的非自回归解码，单次推荐都需多次前向传播，高延迟开销难以满足工业级推荐系统的实时响应要求。
  <br>**核心方法**：从“平均概率速度”视角将离散 token 生成刻画为概率流并证明其由各位置平均生成概率决定，提出单步生成模型 SPRINT，用双向 Transformer 在单次前向传播内并行预测全部 Semantic ID token 概率，并结合 token 级与 SID 级双层流对比目标恢复编码间的连贯性。
  <br>**为何未入 Agent 主榜**：属于基于平均概率流的单步并行 Semantic ID 生成式推荐模型，旨在降低推理延迟，无智能体交互与规划能力，与 Agent 无直接关联。

- **[Scale-aware Identifiers for Generative Recommendation](https://openreview.net/forum?id=Zinxc0GU6h)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：现有残差量化构建 Semantic ID 时每层直接减去所选码字而忽略投影幅度，容易产生非正交、非最小范数的残差，导致跨层级语义分解冗余及较高的标识碰撞率。
  <br>**核心方法**：提出尺度感知残差量化（SRQ），计算残差在所选码字上的投影幅度并按该尺度减除，以获得正交且最小范数的残差；进一步将连续投影幅度通过分位数离散化为幅度 token，与码字 token 共同构成尺度感知标识符 SIGER，可适配两阶段、端到端及 LLM 后训练范式。
  <br>**为何未入 Agent 主榜**：属于生成式推荐中尺度感知残差量化 Semantic ID 构建方法，聚焦离散标识符构造，与智能体系统无直接关联。

- **[When History Misleads: Asymmetric Margin Supervision for Instruction-Guided LLM Generative Recommendation](https://openreview.net/forum?id=D7ukamunwM)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)` · [`arXiv:2610.02600`](https://arxiv.org/abs/2610.02600)
  <br>**问题与动机**：在指令引导的生成式推荐中，历史交互常会压过当前请求；但将单条历史删减效应转为监督时，最具影响力的历史未必支持目标物品，且删去误导历史可能使竞品得分涨得比目标更多，仅抬高目标得分无法保证排序更优。
  <br>**核心方法**：提出非对称干预引导间隔监督（AIMS）：训练时用冻结参考模型为已正确排序的样本寻找能同时提高目标得分及其相对边界竞品间隔的历史删减方案，并以完整历史为输入，采用仅经竞品得分回传梯度的非对称间隔损失联合交叉熵优化；推理无需搜索或删改历史。
  <br>**为何未入 Agent 主榜**：属于指令引导的单轮大模型生成式推荐间隔监督优化，解决静态历史与当前指令冲突，无智能体交互闭环，与 Agent 无直接关联。

<a id="t4"></a>
### 🎯 交互式 RL、奖励与信用分配 / Interactive RL, Reward & Credit Assignment（74 篇）

> 聚焦基于模拟器/自然语言反馈的 RL 后训练、多轮过程信用分配、自蒸馏协同进化与交互式 Bandit。

- **[AIPO: Adaptive Anchored Intent-aware Policy Optimization for Generative Recommendation](https://doi.org/10.1145/3805712.3808424)** — `SIGIR-2026 · 6p` · _JD.com_
  <br>**问题与动机**：在端到端生成式推荐的强化学习对齐阶段，反馈信号信噪比低、点击噪声大且奖励稀疏，导致策略梯度剧烈波动，进而引发奖励黑客与严重的策略分布漂移问题。
  <br>**核心方法**：提出自适应锚定意图感知策略优化框架 AIPO：一方面引入意图感知的非对称重采样机制，提纯高置信转化意图数据以放大高价值路径的梯度贡献；另一方面设计先验锚定机制，依据策略分布漂移程度通过障碍映射动态调节锚定强度，兼顾奖励优化与生成稳定性。
  <br>**为何未入 Agent 主榜**：属于单轮端到端生成式推荐的 RL 对齐优化，无多轮交互轨迹、用户模拟器反馈或智能体决策闭环

- **[Additive Control Variates Dominate Self-Normalisation in Off-Policy Evaluation](https://doi.org/10.1145/3805712.3809837)** — `SIGIR-2026 · Short·5p` · _Microsoft_
  <br>**问题与动机**：离政策评估（OPE）常采用基于乘性控制变量的自归一化逆倾向评分（SNIPS）降低方差；尽管学习领域提示加性基线修正可能更优，但评估场景下仍缺乏严格的理论优劣证明。
  <br>**核心方法**：从理论上严格解析离线评估的方差缩减机制，构造具备最优加性基线的估计器 β*-IPS 并证明其在均方误差上渐近支配 SNIPS；通过解析分解方差差距，揭示 SNIPS 渐近等价于使用某种通常次优的特定加性基线，从而为评估转向最优基线修正提供理论依据。
  <br>**为何未入 Agent 主榜**：属于离线策略评估（OPE）中加性控制变量与 SNIPS 的理论方差证明，无推荐 Agent 架构、交互策略或仿真闭环。

- **[Advantage-Conditioned Flow Policy for Offline Reinforcement Learning in Recommendation](https://doi.org/10.1145/3805712.3809626)** — `SIGIR-2026 · 11p` · _Commonwealth Scientific and Industrial Research Organisation · Data61 · Macquarie University (+1)_
  <br>**问题与动机**：离线强化学习可在无在线探索下优化长期反馈，但用户偏好呈多模态分布，单峰策略易产生居中失效动作，而现有扩散策略又需多步去噪导致推理耗时过高。
  <br>**核心方法**：提出基于流匹配的离线强化学习框架 PerfRec：先训练条件流模型克隆日志动作分布，再基于流策略采样训练双 Q 网络，最后结合 Q 引导与流策略蒸馏训练带二值优势条件的一步策略，使推理时单次前向传播即可直接采样高优势动作模式。
  <br>**为何未入 Agent 主榜**：属于基于静态日志数据的流匹配离线强化学习推荐，未涉及用户模拟器反馈、多轮对话或智能体过程信用分配

- **[Beyond the Single Path: Divergent Reasoning for LLM-based Recommendation](https://doi.org/10.1145/3805712.3809732)** — `SIGIR-2026 · 12p` · _UESTC · Southwestern University of Finance and Economics_
  <br>**问题与动机**：现有基于 LLM 的推荐方法通常仅依赖单一推理路径生成全部 Top-K 推荐结果，容易陷入“推理路径坍缩”，限制了对更优多样路径的探索，进而制约推荐的准确性与多样性。
  <br>**核心方法**：受“发散-聚合”两阶段认知启发，提出 DivReason 框架。发散模块通过蒙特卡洛 Dropout 与方向扰动引入无训练可控不确定性以拓展隐空间多路径探索，聚合模块自适应筛选优质路径融合为统一推理表征，并结合交替强化学习策略平衡准确率与多样性。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM Top-K 推荐的隐空间多路径发散推理与强化学习优化，非多轮交互策略、模拟反馈 RL 或智能体。

- **[Breaking the Relevance–Diversity Seesaw: Hierarchical LLM Reasoning with RL for Industrial Novelty Recommendation](https://doi.org/10.1145/3805712.3808399)** — `SIGIR-2026 · 6p` · _Harbin Institute of Technology (HIT) · JD.com · Waseda University_
  <br>**问题与动机**：工业新颖性推荐受困于相关性与多样性的跷跷板矛盾，引入 LLM 面临两重阻碍：缺乏探索转移动机的监督数据，且常规强化学习仅提供序列级粗粒度奖励，无法刻画列表内物品的冗余与互补性。
  <br>**核心方法**：提出分层推理生成框架 BALANCE：将生成拆解为探索新颖标签、细化兴趣主题与构建多面覆盖列表三阶段；通过融合真实日志与结构化理据的自反思流水线合成高质量监督数据，并设计序列-物品策略优化（SIPO）实现多粒度优势融合的强化学习对齐。
  <br>**为何未入 Agent 主榜**：属于单轮新颖性推荐列表的分层 LLM 推理与 SIPO 强化学习对齐，无多轮用户交互、工具调度或模拟反馈闭环

- **[DPEO: Dynamic Preference Evolution Optimization for Self-Evolving CTR Prediction](https://doi.org/10.1145/3805712.3808390)** — `SIGIR-2026 · Short·5p` · _JD.com_
  <br>**问题与动机**：传统工业级 CTR 预测受限于单一策略优化的单体架构，缺乏内在策略多样性与内部竞争演化机制，模型在性能接近饱和后极易陷入局部最优而难以继续突破上限。
  <br>**核心方法**：提出自我演化协同框架 DPEO，将 CTR 建模转化为无需外部奖励的动态策略博弈：将单体模型解耦为两个子学习器以引入策略多样性，由性能驱动的角色仲裁器按批次动态指定优胜者为参考策略、另一方为目标策略，并通过非对称梯度流驱动目标策略在概率与 logit 空间持续超越参考策略。
  <br>**为何未入 Agent 主榜**：属于传统 CTR 预测模型的双子学习器内部博弈训练机制，并非自主工程演进 Agent 或交互式推荐智能体。

- **[FairSpec: Expert Specialization for Fair LLM-based Recommendation](https://doi.org/10.1145/3805712.3809652)** — `SIGIR-2026 · 12p` · _Nankai University · Tiangong University · Shanghai Jiao Tong University (SJTU)_
  <br>**问题与动机**：LLM 易受预训练参数中性别、年龄等敏感属性偏差影响而生成不公平推荐；现有提示词工程效果不稳定，而直接微调又因模型参数混淆用户偏好与敏感属性，常以牺牲推荐精度为代价。
  <br>**核心方法**：提出轻量微调框架 FairSpec，采用参数高效混合专家架构（PE-MoE）并配备公平性感知路由器，将专家划分为效用专家与经对抗训练抑制敏感信息的公平专家；同时提出公平感知直接偏好优化（FA-DPO），通过复合奖励联合优化推荐效用与公平性。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 推荐的混合专家公平性微调与 FA-DPO 优化方法，不涉及多轮交互闭环或 Agent 专属攻防

- **[GenFacet: End-to-End Generative Faceted Search via Multi-Task Preference Alignment in E-Commerce](https://doi.org/10.1145/3805712.3808451)** — `SIGIR-2026 · Short·5p` · _JD.com_
  <br>**问题与动机**：传统电商分面搜索依赖静态规则抽取或统计排序，难以应对新兴词汇与语义鸿沟，且前端分面属性选择与底层检索流程相互割裂。
  <br>**核心方法**：提出端到端生成式分面搜索框架 GenFacet，在同一 LLM 内耦合两项生成任务：结合上下文动态生成顺应趋势的导航分面，以及基于用户意图将交互改写为精准搜索词闭环检索；训练结合师生蒸馏与 GRPO 多任务对齐，直接优化搜索满意度。
  <br>**为何未入 Agent 主榜**：属于单轮生成式电商分面生成与查询改写检索（虽含 GRPO 对齐），无智能体自主规划、多轮追问或模拟闭环。

- **[GenRec: A Preference-Oriented Generative Framework for Large-Scale Recommendation](https://doi.org/10.1145/3805712.3808437)** — `SIGIR-2026 · 6p` · _JD.com · Waseda University_
  <br>**问题与动机**：大规模工业场景下的生成式检索面临分页请求导致的一对多监督歧义、多标记 `Semantic ID` 带来的长序列编码高开销，以及生成策略难对齐细粒度用户偏好的瓶颈。
  <br>**核心方法**：提出面向偏好的纯解码器框架 GenRec：采用整页下一标记预测替代单物品监督以消除一对多歧义并加密梯度；利用非对称线性标记合并器压缩输入端长序列同时保留全分辨率解码；后训练通过带负对数似然正则的 `GRPO` 及带相关性门控的混合奖励防止奖励劫持。
  <br>**为何未入 Agent 主榜**：属于单轮整页生成式检索与 GRPO 偏好对齐方法，面向静态 next-item 排序而非多轮交互智能体，与 Agent 无直接关联。

- **[LLM-EDT: Large Language Models Enhanced Cross-domain Sequential Recommendation with Dual-phase Training](https://doi.org/10.1145/3805712.3809748)** — `SIGIR-2026 · 12p` · _City University of Hong Kong (CityU) · Xi'an Jiaotong University (XJTU) · USTC (+1)_
  <br>**问题与动机**：跨域序列推荐受困于领域交互失衡及混合序列中的跨域偏好转移难题；而现有基于 `LLM` 的增强方案在跨界生成与建模时又易引入无关噪声并导致用户画像粗糙。
  <br>**核心方法**：提出双阶段训练的跨域序列推荐框架 LLM-EDT：设计可迁移物品增强器自适应生成低噪跨域交互以缓解数据失衡；采用双阶段训练让领域专属分支在领域共享背景下协同演化以捕捉跨域转移；并构建领域感知画像模块分域提炼并聚合精准用户偏好。
  <br>**为何未入 Agent 主榜**：属于大模型增强的跨域序列推荐双阶段训练框架，属于静态序列迁移建模，与 Agent 无直接关联。

- **[Large-Scale Online Learning for Generative List Recommendation in E-commerce: An Environment Policy Optimization Approach](https://doi.org/10.1145/3805712.3809577)** — `SIGIR-2026 · 11p` · _Alibaba Group · Renmin University of China (RUC)_
  <br>**问题与动机**：电商生成式列表推荐难以直接接入在线流式学习，根源在于传统同策强化学习依赖间接且有偏的代理损失，梯度方差大且不稳定，无法快速适应线上细微的偏好分布漂移。
  <br>**核心方法**：提出环境策略优化框架 EPO，利用生成-评估器架构中神经网络评估器自身的可微性，直接回传列表级真实总奖励的梯度信号进行端到端优化；同时结合 NeuralSort 与 Gumbel 噪声将离散物品选择松弛为可微的连续排序探索操作。
  <br>**为何未入 Agent 主榜**：属于单轮生成式列表推荐的在线策略梯度优化，借助可微评估器端到端调优列表，无智能体多轮交互闭环

- **[Learning to Trust: Dynamic Utilization of Retrieval-Augmented Generation for E-commerce Search Relevance](https://doi.org/10.1145/3805712.3808439)** — `SIGIR-2026 · Short·5p` · _Shanghai Jiao Tong University (SJTU) · Alibaba Group_
  <br>**问题与动机**：电商搜索相关性评估引入外部检索增强面临三大痛点：外部上下文含噪且不一致、严格延迟预算禁止多阶段精炼、模型须在单次推理中同时评估相关性与上下文可信度。
  <br>**核心方法**：提出基于 GRPO 强化学习的动态知识利用框架 DyKnow-RAG。通过“仅参数化推理 vs. 引入上下文”双组采样与后验驱动组间优势缩放，结合结构化思维链与不确定性优先采样池，无需人工过程标签或额外推理开销即可动态甄别并信任外部知识。
  <br>**为何未入 Agent 主榜**：属于单轮静态电商搜索相关性判别与 RAG 可信度加权（虽用 GRPO 与 CoT），无自主工具调用或智能体闭环。

- **[LiBRA: Enhancing Live-streaming Recommendation with Bigraph-based Capacity-aware Ranking Approach](https://doi.org/10.1145/3805712.3808456)** — `SIGIR-2026 · Short·5p` · _ByteDance_
  <br>**问题与动机**：现有直播推荐过度按历史相关性推送热门主播，引发双边困境：观众向有限服务能力的头部主播集中导致体验下滑，而长尾非热门主播则面临流量饥饿。
  <br>**核心方法**：将观众—主播匹配形式化为二部图上的容量感知最优子图问题，先通过强化学习估计主播服务容量，再提出图算法 FIMWS 求得全局最优的容量感知匹配方案，最后将图优化结果蒸馏至深度模型以支持线上逐点排序。
  <br>**为何未入 Agent 主榜**：属于直播场景下的二部图容量感知匹配与静态逐点排序蒸馏方法，与智能体交互、记忆或规划无关

- **[Multimodal Large Language Models with Adaptive Preference Optimization for Sequential Recommendation](https://doi.org/10.1145/3805712.3809590)** — `SIGIR-2026 · 11p` · _Hefei University of Technology · National University of Singapore (NUS) · Anhui University_
  <br>**问题与动机**：多模态大模型序列推荐在 `DPO` 训练中受困于两大难题：随机负采样导致易样本过拟合而难样本训练不足，且固定参考模型会遗传并固化跨模态语义偏差。
  <br>**核心方法**：提出硬度感知与噪声正则化的偏好优化框架 HaNoRec：结合样本估计难度与策略模型的实时响应动态调整优化权重以聚焦困难样本，并在输出 logits 上施加高斯扰动分布优化以增强跨模态语义一致性、削弱参考模型带来的模态偏置。
  <br>**为何未入 Agent 主榜**：属于多模态大模型序列推荐的 DPO 偏好对齐优化，属于单轮序列预测，与 Agent 无直接关联。

- **[RAD-DPO: Robust Adaptive Denoising Direct Preference Optimization for Generative Retrieval in E-commerce](https://doi.org/10.1145/3805712.3808512)** — `SIGIR-2026 · 6p` · _JD.com · Peking University (PKU) · Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：直接将 `DPO` 应用于结构化 `Semantic ID` 存在三重缺陷：惩罚共享层级前缀引发梯度冲突、易受隐式反馈伪负样本噪声干扰，并在多相关物品查询中加剧候选概率挤压。
  <br>**核心方法**：提出鲁棒自适应去噪偏好优化框架 RAD-DPO：在标记级实施梯度分离以保护共享前缀结构，结合基于相似度的动态奖励加权抑制标签噪声，并将多标签全局对比目标与全局监督微调损失融合，以显式扩展多正样本覆盖范围。
  <br>**为何未入 Agent 主榜**：属于电商生成式检索中针对 Semantic ID 的鲁棒 DPO 对齐，属于单轮生成排序，与 Agent 无直接关联。

- **[Reinforcing User Interest Evolution in Multi-Scenario Learning for recommender systems](https://doi.org/10.1145/3805712.3809964)** — `SIGIR-2026 · Short·5p` · _ByteDance_
  <br>**问题与动机**：用户在主页、搜索与相关推荐等多场景下决策过程与偏好表达方式各异，兴趣跨场景呈现高度异质性与动态漂移，使得单一模型难以统一刻画全场景兴趣演化。
  <br>**核心方法**：提出强化学习增强的多场景推荐框架 RUIE，将跨场景下的动态偏好演化形式化为序列决策问题，利用跨场景行为序列实时检测用户兴趣转移，并据此动态调节不同场景样本的利用权重，从而精准捕捉跨场景兴趣演进。
  <br>**为何未入 Agent 主榜**：属于跨场景推荐样本权重的强化学习动态调节框架，无用户模拟器、对话交互控制或智能体闭环

- **[STAR: Staged Training with Aligned Reinforcement Learning and Multi-Faceted Distillation for Interpretable E-commerce Relevance](https://doi.org/10.1145/3805712.3808444)** — `SIGIR-2026 · 6p` · _Alibaba Group · Ant Group_
  <br>**问题与动机**：电商搜索相关性面临两难：传统模型难以应对复杂查询，LLM 虽推理能力强但自回归 CoT 延迟过高难以部署，而常规知识蒸馏又常牺牲可解释性或依赖昂贵人工标注推理过程。
  <br>**核心方法**：提出渐进式三阶段框架 STAR：先仅用二元标注结合多粒度奖励与 GRPO 对齐教师 LLM 的推理逻辑，再通过词元级监督校准其单次前向传播打分能力，最后经多维度蒸馏将推理逻辑与排序行为同步迁移至可高效部署的紧凑学生模型。
  <br>**为何未入 Agent 主榜**：属于电商单轮搜索相关性排序的 GRPO 推理对齐与知识蒸馏方法，无交互式智能体闭环或环境反馈

- **[Towards End-to-End Alignment of User Satisfaction via Questionnaire in Video Recommendation](https://doi.org/10.1145/3805712.3809715)** — `SIGIR-2026 · 11p` · [`arXiv:2601.20215`](https://arxiv.org/abs/2601.20215) · _Kuaishou_
  <br>**问题与动机**：短视频排序模型多依赖点击、观看时长等隐式代理信号，易受噪声与偏差干扰；而问卷显式满意度反馈虽准确却极度稀疏，联合训练极易被海量行为数据淹没并冲击主干稳定性。
  <br>**核心方法**：提出端到端在线满意度对齐框架 EASQ。通过多任务架构为稀疏问卷信号构建独立参数通路以防被行为数据淹没，结合轻量级 LoRA 模块以参数隔离方式预注入满意度偏好保障主干稳定，并采用适配在线学习的 DPO 目标将主模型输出实时对齐至满意度反馈。
  <br>**为何未入 Agent 主榜**：属于短视频排序中融合问卷显式反馈与在线 DPO 的单轮偏好对齐模型，无多轮交互、工具调用或智能体闭环。

- **[AIGP: An LLM-Based Framework for Long-Term Value Alignment in E-Commerce Pricing](https://doi.org/10.1145/3770855.3818316)** — `KDD-2026 · 12p` · _Alibaba Group_
  <br>**问题与动机**：传统电商动态定价模型可解释性差、难以利用非结构化文本信息，且其优化目标往往短视，与累计成交额（GMV）、投资回报率（ROI）及里程碑达成等长期商业目标存在错位。
  <br>**核心方法**：提出基于 LLM 的长期价值对齐定价框架 AIGP：将领域知识、结构化数据与文本上下文提示给 LLM 输出可解释定价决策，并借助监督微调蒸馏实现高效部署；核心引入基于历史数据离线强化学习训练的长期价值评估器（LTVE）作为奖励模型，筛选偏好对进行 DPO 优化。
  <br>**为何未入 Agent 主榜**：属于基于 LLM 与离线 DPO 对齐的单步电商动态定价方法，非交互式推荐系统且无 Agent 规划或工具调度闭环。

- **[AIGQ: An End-to-End Hybrid Generative Architecture for E-commerce Query Recommendation](https://doi.org/10.1145/3770855.3818317)** — `KDD-2026 · 10p` · _Alibaba Group · UESTC_
  <br>**问题与动机**：电商预搜索词推荐（HintQ）传统上依赖 ID 匹配与共点击启发式规则，存在语义理解浅层、冷启动乏力及缺乏惊喜度的问题；同时全量生成式方案面临复杂意图对齐与线上超低延迟约束之间的冲突。
  <br>**核心方法**：提出混合生成式查询推荐架构 AIGQ。训练侧通过会话行为聚合与兴趣引导重排构建列表级 SFT，并结合兼顾单查询相关性、列表全局属性与线上 CTR 奖励的列表 GRPO（IL-GRPO）优化策略；部署侧结合近线直出生成与推理增强触发词映射以兼顾多样性与低延迟。
  <br>**为何未入 Agent 主榜**：属于电商预搜索词单轮列表生成式推荐与 GRPO 优化，无多轮交互、用户模拟反馈或智能体闭环，与 Agent 无直接关联。

- **[DEGR: Dual Exploration-Driven Generative Re-Ranking for Adaptive Cross-Request Context Bridging](https://doi.org/10.1145/3770855.3818362)** — `KDD-2026 · 11p` · _JD.com_
  <br>**问题与动机**：工业重排阶段受限于上游固定的候选供给，在低质供给下现有序列级优化方法难以继续提升整体效果，往往只顾即时收益而忽视跨请求的浏览潜力与偶然发现价值。
  <br>**核心方法**：提出双探索驱动的生成式重排方法 DEGR，由探索性奖励模型动态权衡即时与探索价值，并采用融合监督学习、探索多样性约束与自适应奖励加权 ORPO 偏好优化的混合训练范式，使生成器充当自适应的跨请求上下文桥梁，主动探索高潜力曝光。
  <br>**为何未入 Agent 主榜**：属于面向单次请求序列的工业生成式重排与多样性探索优化方法，无多轮主动交互或 Agent 决策闭环，与 Agent 无直接关联。

- **[DeGRe: Dense-supervised Generative Reranking for Recommendation](https://doi.org/10.1145/3770855.3818363)** — `KDD-2026 · 10p` · _Zhejiang University (ZJU) · Alibaba Group_
  <br>**问题与动机**：现有生成式重排面临两大瓶颈：一是依点击置顶等启发式规则构造训练目标，忽视了列表内的因果上下文依赖；二是稀疏的列表级末端奖励难以对生成过程的中间步进行有效信用分配。
  <br>**核心方法**：提出离线-在线解耦的密集监督生成式重排框架 DeGRe。离线阶段利用基于累积回归的前瞻评估器在未曝光空间做束搜索挖掘高价值序列，并将步级价值估计作为密集监督信号蒸馏给轻量级在线生成器，使线上仅靠单次贪心解码即可逼近全局最优。
  <br>**为何未入 Agent 主榜**：属于静态列表重排任务的密集监督生成式重排模型，无多轮用户交互或智能体决策机制，与 Agent 无直接关联。

- **[GPR: Towards a Generative Pre-trained One-Model Paradigm for Large-Scale Advertising Recommendation](https://doi.org/10.1145/3770855.3818425)** — `KDD-2026 · 12p` · _Tencent · Tsinghua University_
  <br>**问题与动机**：传统多阶段级联广告推荐存在目标不一致与误差累积问题，难以达到全局最优，而现有统一生成式推荐模型在架构效率与商业价值对齐上尚难满足大规模工业广告场景需求。
  <br>**核心方法**：提出端到端单模型广告生成框架 GPR：先将广告与自然内容统一映射至共享多级 Semantic ID 空间；再设计异构分层解码器将用户意图建模与广告生成解耦以兼顾效率与灵活度；最后通过多词元预测、价值感知微调及分层增强策略优化联合对齐兴趣、商业价值与策略目标。
  <br>**为何未入 Agent 主榜**：属于大规模广告场景的统一 Semantic ID 生成式推荐架构与价值微调，无智能体交互闭环

- **[GUIDER: Generative User Interest Discovery via Explicit Reasoning with Large Language Models](https://doi.org/10.1145/3770855.3818428)** — `KDD-2026 · 12p` · _Beihang University · Tsinghua University · Kuaishou (+1)_
  <br>**问题与动机**：现有生成式推荐多依赖层级量化得到的 Semantic ID，这类语义黑盒阻碍了 LLM 挖掘显式行为逻辑，且标准强化学习对整段生成均一赋权会导致粗粒度的信用分配偏差。
  <br>**核心方法**：提出 GUIDER 框架，在闭集语义兴趣空间中解耦意图规划与物品匹配：先经持续预训练内化领域语义，并用后见引导思维链激活显式兴趣推理；再引入 Token 级自适应策略优化（TAPO），按局部质量动态重分配优势以区分真实兴趣圈与幻觉，并惩罚冗余推理。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐与显式 CoT 推理 RL 后训练方法，非多轮交互或用户模拟器反馈闭环，与 Agent 无直接关联。

- **[Hierarchical Residual Policy Optimization for Generative Recommendations](https://doi.org/10.1145/3770855.3818206)** — `KDD-2026 · 12p` · [`arXiv:2608.00750`](https://arxiv.org/abs/2608.00750) · _City University of Hong Kong (CityU) · Kuaishou_
  <br>**问题与动机**：自回归解码层级 Semantic ID 的生成式推荐器在后训练阶段仅能观测到最终曝光物品的单一反馈；直接将该末端信号广播给全部 SID token，会导致 token 级信用分配稀疏、高方差且随层级失衡。
  <br>**核心方法**：提出层级残差策略优化后训练框架 HRPO，将物品级结果转化为密集的 token 对齐信号。先在特征聚类内经组内奖励平滑估计各 SID 前缀的效用，再逐层分解为残差 token 信用并累积为 credit-to-go 信号，最后借助裁剪更新、组归一化优势与 KL 正则实现稳健策略优化。
  <br>**为何未入 Agent 主榜**：属于面向单轮静态 SID 生成式推荐的层次残差 RL 后训练与 token 级信用分配，非多轮交互或模拟反馈，与 Agent 无直接关联。

- **[OneLive: Dynamically Unified Generative Framework for Live-Streaming Recommendation](https://doi.org/10.1145/3770855.3818455)** — `KDD-2026 · 12p` · [`arXiv:2602.08612`](https://arxiv.org/abs/2602.08612) · _Kuaishou_
  <br>**问题与动机**：直播内容持续演化、生命周期短且受严格实时性与异质多目标约束，使静态词元化与常规生成式推荐框架无法直接迁移至需要高并发响应的工业级直播场景。
  <br>**核心方法**：提出面向直播的动态统一生成式框架 OneLive，集成四大核心模块：融合实时直播内容与行为信号的动态残差量化分词器、显式刻画时序动态的时间感知门控注意力、引入序列多词元预测与 QK Norm 的高效解码器架构，以及强化个性化偏好对齐的统一多目标策略优化框架。
  <br>**为何未入 Agent 主榜**：属于直播场景的动态残差量化生成式推荐与多目标策略优化，无智能体交互、工具或记忆闭环

- **[Reinforcement Speculative Decoding for Fast Ranking](https://doi.org/10.1145/3770854.3780197)** — `KDD-2026 · 12p` · _Nanyang Technological University (NTU) · Singapore University of Technology and Design_
  <br>**问题与动机**：传统自左向右投机解码用于加速 LLM 排序时面临双重困境：验证轮数未知难以满足排序系统严格的延迟预算，且每一轮都会丢弃未被接受候选项的列表级排序信息，妨碍后续多 token 预测。
  <br>**核心方法**：提出基于强化学习的投机解码快速排序方法。构建自上而下的解码范式，由智能体在严格受限的步数预算内迭代修改排序序列并交由目标 LLM 验证；同时设计排序定制的强化学习策略优化，充分利用各轮验证中未接受项的全局列表级排序知识。
  <br>**为何未入 Agent 主榜**：属于静态单轮 LLM 排序的投机解码推理加速与 RL 策略优化，无多轮用户交互或智能体系统，与 Agent 无直接关联。

- **[Sell It Before You Make It: Revolutionizing E-Commerce with Personalized AI-Generated Items](https://doi.org/10.1145/3770854.3783918)** — `KDD-2026 · 12p` · _Shanghai Jiao Tong University (SJTU) · Alibaba Group_
  <br>**问题与动机**：传统电商服饰设计依赖实物打样与库存周转，成本高且周期长；而利用文生图实现“先卖后产”模式时，核心痛点在于难以针对同一描述生成的多张候选商品图像捕捉用户群体级的个性化对比偏好。
  <br>**核心方法**：提出面向扩散模型的个性化群体偏好对齐框架 PerFusion。先构建带特征交叉个性化插件的奖励模型估计用户对生成图的好恶，再通过个性化自适应网络刻画多类用户差异化偏好，并推导群体级偏好优化目标来对齐多张生成图间的用户对比行为。
  <br>**为何未入 Agent 主榜**：属于面向电商商品设计的个性化文生图扩散模型偏好对齐，无智能体决策、多轮交互或外部工具调度，与 Agent 无直接关联。

- **[SetLLM: Set Large Language Model for Cold-Start Item Recommendation](https://doi.org/10.1145/3770855.3817707)** — `KDD-2026 · 12p` · _Central South University · City University of Macau · Zhejiang University (ZJU) (+3)_
  <br>**问题与动机**：基于 LLM 的冷启动方法常通过生成合成交互来训练行为嵌入，但现有范式需逐一筛选候选用户以配对冷物品，随候选用户集扩大计算复杂度呈线性飙升，开销大且效果受限。
  <br>**核心方法**：提出集合生成范式 SetLLM，先利用冷物品内容依据用户行为初筛用户子集结构，结合定制化集合生成微调机制一次性直接生成潜在交互子集，避免逐对推理；再引入直接冷启动偏好优化（DCPO）模块评估并精炼生成交互集合的质量。
  <br>**为何未入 Agent 主榜**：属于利用 LLM 一次性生成合成交互以辅助冷启动表征训练的单轮数据增强方法，无 Agent 交互闭环，与 Agent 无直接关联。

- **[TaoSR1: The Thinking Model for E-commerce Relevance Search](https://doi.org/10.1145/3770855.3818489)** — `KDD-2026 · 11p` · _Alibaba Group · Fudan University · Tsinghua University_
  <br>**问题与动机**：传统判别模型难以胜任电商搜索中的复杂查询相关性推理，而直接在线部署带 CoT 推理的大语言模型又面临推理误差累积、判别幻觉以及高延迟落地难题。
  <br>**核心方法**：提出电商搜索相关性思考模型优化框架 TaoSR1：依次通过带 CoT 的监督微调赋予推理能力、基于 pass@N 离线采样与 DPO 提升生成质量，以及结合难度动态采样与 GRPO 抑制判别幻觉；最终配合后置 CoT 处理与基于累积概率的相关性分档实现高效线上部署。
  <br>**为何未入 Agent 主榜**：属于电商搜索单轮相关性判别的 CoT 思考模型与 DPO/GRPO 优化，无交互式智能体闭环

- **[Think2Go: Generative Next POI Recommendation with LLM Reasoning](https://doi.org/10.1145/3770854.3780334)** — `KDD-2026 · 12p` · [`arXiv:2607.28997`](https://arxiv.org/abs/2607.28997) · _Dalian University of Technology · Wuhan University · Agency for Science, Technology and Research (+2)_
  <br>**问题与动机**：下一兴趣点（POI）推荐中用户出行轨迹稀疏且时空周期复杂，非推理模型难以捕捉深层移动意图；而直接应用 LLM 时，由于独立训练的 Semantic ID（SID）缺乏语义对齐，模型难以深入理解时空编码含义。
  <br>**核心方法**：提出统一 SFT 与强化学习推理的生成式框架 Think2Go，协同优化行为记忆与测试时推理探索。为校准策略优化，结合核密度估计的时空周期对齐不确定性以促进探索，并按最大奖励归一化优势尺度，形成防熵坍缩的隐式课程学习策略。
  <br>**为何未入 Agent 主榜**：属于单轮生成式下一兴趣点预测的 LLM 推理与 RL 后训练，无多轮交互、用户反馈或智能体闭环，与 Agent 无直接关联。

- **[Aligning Query Rewriting with Human Cognition and Preference in E-Commerce Search](https://doi.org/10.1145/3774904.3792806)** — `WWW-2026 · 10p` · _Alibaba Group_
  <br>**问题与动机**：电商搜索中现有 LLM 查询改写方法通常对所有查询一视同仁，未能区分改写难度与具体语言问题（如词法或语义鸿沟），导致生成的改写结果偏离人类认知预期。
  <br>**核心方法**：提出以人为中心的对齐框架 AWHCP：先基于“问题—意图—修正—改写（PIFR）”范式构造数据并做监督微调以习得类人改写模式；随后利用束搜索与检索侧反馈开展粗粒度直接偏好对齐以感知难度；最后训练多维质量评判模型并结合 GRPO 实现细粒度人类偏好对齐。
  <br>**为何未入 Agent 主榜**：属于电商搜索的单轮查询改写与人类偏好对齐微调，缺少多轮交互规划、工具调用或智能体闭环，与 Agent 无直接关联。

- **[FeedGuard: Online Critic-Guided Reinforcement Learning with Privacy-Preserving Feedback for Recommendation](https://doi.org/10.1145/3774904.3792155)** — `WWW-2026 · 12p` · _Zhejiang University (ZJU)_
  <br>**问题与动机**：在线强化学习推荐依赖持续采集点击、评分等交互反馈进行策略适应与价值估计，但直接传输与集中使用用户行为轨迹带来严重的隐私泄露风险，制约了在线学习的安全部署。
  <br>**核心方法**：提出隐私保护的在线评论家引导强化学习框架 FeedGuard：一方面利用评论家（Critic）引导机制增强序列轨迹建模并在在线联合微调中平衡探索与利用；另一方面结合拆分联邦学习与差分隐私技术，对反馈全生命周期实施端到端的理论级隐私保护。
  <br>**为何未入 Agent 主榜**：属于结合联邦差分隐私的传统在线强化学习序列推荐，无 LLM 交互或智能体决策机制，与 Agent 无直接关联。

- **[From Prediction to Understanding: Leveraging Reasoning in Large Language Model-based Recommendations](https://doi.org/10.1145/3774904.3792283)** — `WWW-2026 · 12p` · _Renmin University of China (RUC) · Meituan_
  <br>**问题与动机**：现有基于 LLM 的序列推荐仅要求模型直接输出推荐物品，迫使其在内部隐式完成偏好推断，这不仅限制了 LLM 显式推理潜力的释放，也导致最终推荐结果缺乏可解释性。
  <br>**核心方法**：提出三阶段框架 RE2 显式化推荐推理过程：先引导 LLM 为交互序列生成推理过程与推荐结果以收集训练数据（支持自蒸馏或教师蒸馏，无需额外评论数据），再通过监督微调模仿“先推理后推荐”模式，最后利用强化学习进一步内化并提升推理合理性与推荐精度。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 序列推荐的“先推理后推荐”蒸馏与 RL 后训练，仍是静态预测任务，与 Agent 无直接关联。

- **[GAM: A Generative Auto-Marketing Framework in Online E-commerce Platforms](https://doi.org/10.1145/3774904.3792805)** — `WWW-2026 · 10p` · _Renmin University of China (RUC) · Alibaba Group_
  <br>**问题与动机**：电商自动营销需在广告出价与优惠券折扣间进行耦合序列决策，并受限于资金完全源于佣金收入的自筹预算约束；现有规则或传统强化学习方法难以应对高动态环境与复杂序贯依赖。
  <br>**核心方法**：提出生成式自动营销框架 GAM，将联合出价与发券建模为统一的生成式序贯决策过程，并构建离线仿真环境支持训练；进一步设计约束感知的奖励对齐模块，结合 GRPO 对预训练生成模型进行后训练对齐，从而在满足自筹预算约束下最大化商业目标。
  <br>**为何未入 Agent 主榜**：属于电商出价与发券的生成式自动营销决策框架，非面向用户的交互推荐或 LLM 智能体，与 Agent 无直接关联。

- **[Off-Policy Learning with Limited Supply](https://doi.org/10.1145/3774904.3792181)** — `WWW-2026 · 12p` · _Keio University · Institute of Science Tokyo · Meiji University (+2)_
  <br>**问题与动机**：传统离线策略学习（OPL）假设物品供给无限，但在优惠券预算或库存受限场景中，贪心推荐当前期望收益最高物品会导致供给过早耗尽，损害后续高价值用户的全局收益。
  <br>**核心方法**：针对有限供给场景提出离线策略学习方法 OPLS：基于对贪心策略失效机制的理论分析，不再孤立选取对当前用户绝对期望收益最高的物品，而是优先分配相对其他用户具有更高比较优势（相对期望收益）的受限物品，从而实现全局供给资源的最优配置。
  <br>**为何未入 Agent 主榜**：属于面向有限供给分配的上下文赌博机离线策略学习，无 LLM 智能体交互、规划或推理机制，与 Agent 无直接关联。

- **[Reinforcement Learning-Constrained Segmented User Modeling with Large Language Models for Recommendation](https://doi.org/10.1145/3774904.3792130)** — `WWW-2026 · 12p` · _Chinese Academy of Sciences (CAS) · Institute of Software_
  <br>**问题与动机**：将 LLM 直接应用于用户建模面临两大瓶颈：受限于上下文窗口难以容纳超长交互历史，且模型固有的幻觉问题容易编造出与用户真实意图相悖的虚假偏好。
  <br>**核心方法**：提出强化学习约束的分段建模框架 Rec2：将超长序列切分后级联推断各段偏好，并以相邻后续行为片段作为奖励信号通过强化学习约束推理过程以抑制幻觉；随后利用动态偏好学习模块聚合各段表征为长程用户向量，可无缝注入各类推荐模型。
  <br>**为何未入 Agent 主榜**：属于面向长序列的 LLM 分段偏好摘要与静态用户向量构建，无多轮人机交互闭环或智能体决策，与 Agent 无直接关联。

- **[Revisiting IPS-based Algorithms for Off-Policy Evaluation of Contextual Bandits](https://doi.org/10.1145/3774904.3792928)** — `WWW-2026 · Short·4p` · _National Research University Higher School of Economics_
  <br>**问题与动机**：新型 IPS 离线策略评估（OPE）算法多依赖合成环境验证，其排名结论极易受随机种子、日志生成器和样本量波动影响，且合成环境往往脱离真实日志的分布特征与假设违背情况。
  <br>**核心方法**：面向 IPS 及其变体开展评估管线实证诊断：一方面在合成基准上解构随机种子、日志生成器与样本规模对不同评估器排名稳定性的影响；另一方面依托公开真实交互日志基准，系统分析日志记录机制及违背独立同分布假设的现实数据特性。
  <br>**为何未入 Agent 主榜**：属于上下文赌博机 IPS 离线策略评估的实证基准诊断，面向静态日志评估而非智能体系统，与 Agent 无直接关联。

- **[TaoSR-AGRL: Adaptive Guided Reinforcement Learning Framework for E-commerce Search Relevance](https://doi.org/10.1145/3774904.3792799)** — `WWW-2026 · 12p` · _Tsinghua University · Alibaba Group · Fudan University_
  <br>**问题与动机**：电商搜索面对复杂业务规则与长尾查询时，SFT 与 DPO 难以支撑稳健的多步推理；而采用标准 GRPO 等强化学习又面临终端奖励稀疏的瓶颈，导致推理缺乏过程引导、收敛缓慢。
  <br>**核心方法**：提出自适应引导强化学习框架 TaoSR-AGRL：设计规则感知奖励塑形，将相关性判定拆解为契合业务规则的稠密结构化奖励；同时提出自适应引导回放，在训练中识别低准确率探索轨迹并注入针对性真值引导，及时纠正违背规则的停滞推理模式。
  <br>**为何未入 Agent 主榜**：属于单轮电商搜索查询-商品相关性判定的规则感知 RL 推理优化，非多轮交互或模拟反馈 Agent。

- **[Thinking Broad, Acting Fast: Latent Reasoning Distillation from Multi-Perspective Chain-of-Thought for E-Commerce Relevance](https://doi.org/10.1145/3774904.3792812)** — `WWW-2026 · 12p` · _Alibaba Group · Zhejiang University (ZJU)_
  <br>**问题与动机**：现有电商相关性 CoT 方法多局限于单一视角，难以全面覆盖意图、属性与业务规则；同时面向低延迟部署的知识蒸馏常在推理时舍弃思维链结构，导致线上服务无法沿用其推理能力。
  <br>**核心方法**：提出多视角思维链与潜推理蒸馏框架：教师模型利用多视角思维链（MPCoT）生成多样化推理依据，并结合 SFT 与 DPO 打造强推理器；蒸馏阶段采用潜推理知识蒸馏（LRKD），为学生模型配备轻量级推理期潜推理提取器，以低延迟在线内化教师的深层推理能力。
  <br>**为何未入 Agent 主榜**：属于单轮电商相关性判定的多视角思维链与低延迟潜推理蒸馏方法，无智能体交互或工具调度闭环。

- **[Adaptive Retraining of Recommender Systems via Reinforcement Learning](https://doi.org/10.1145/3773078.3831804)** — `RecSys-2026 · 10p` · _University of Bergamo · Northwestern University · University of Naples Federico II_
  <br>**问题与动机**：动态推荐环境中偏好漂移与新物品涌现要求模型持续更新，但现有方法将“何时重训”与“如何更新”割裂优化，难以在全局重训次数或算力预算约束下动态权衡更新时机与具体更新策略。
  <br>**核心方法**：将推荐重训建模为全局预算受限的序贯决策问题，提出基于强化学习的元策略智能体 RT_agent：在每个时间步联合决策更新时机与更新方式，在全量重训、局部微调及样本更新等既有算子间自适应切换，以在固定重训次数上限内最大化长期累积性能。
  <br>**为何未入 Agent 主榜**：属于动态推荐系统的强化学习重训时机与算子调度策略（MLOps），非面向用户交互或代码演化的推荐 Agent

- **[Breaking the Loop: An Empirical Comparison of Strategies for Novelty and Freshness in YouTube Music](https://doi.org/10.1145/3773078.3831876)** — `RecSys-2026 · 8p` · _Google / DeepMind_
  <br>**问题与动机**：持续训练的音乐排序模型易陷入反馈闭环并压制新歌新鲜度与曲库新颖性，而学术界提出的各类破环策略在强耦合工业流水线中的真实效用与隐性代价尚不明确。
  <br>**核心方法**：在固定上游召回的受控环境下，构建覆盖服务层启发式规则、训练数据重加权、模型架构去偏与基于 SNGP 预测头的不确定性探索四个概念层的实证评测框架，通过六种单策略及组合策略的离策略在线对比，系统评估不同介入层对新颖性、新鲜度与系统耦合代价的影响。
  <br>**为何未入 Agent 主榜**：在固定召回下对比数据重加权、去偏与不确定性探索对音乐排序新颖性的影响，属于常规排序破环实证。

- **[From Click Modeling to Offline and Off-Policy Evaluation in Carousel Recommendation](https://doi.org/10.1145/3773078.3831937)** — `RecSys-2026 · 7p` · _University of Amsterdam (UvA)_
  <br>**问题与动机**：轮播界面将多个可横滑列表纵向堆叠，二维布局、视口约束与行组织使排序与展示深度耦合，用户点击不再仅反映物品偏好，导致传统单列表点击建模与离线评估方法失效。
  <br>**核心方法**：构建联通轮播点击建模与评估的研究框架：先提出侧重可观测变量间数学关系而非隐式行为假设的点击模型框架，再引入离散选择模型刻画二维版面内的点击选择过程，并据此设计轮播专用离线指标与基于历史日志的离策略评估方法以可靠估计策略表现。
  <br>**为何未入 Agent 主榜**：属于轮播二维界面的静态点击建模与离线离策略评估（OPE）指标研究，与推荐 Agent 无直接关联

- **[From Exploitation to Balance: Efficient Retargeting Recommendation via DPO-Guided Slot Allocation](https://doi.org/10.1145/3773078.3831888)** — `RecSys-2026 · 9p` · _Alibaba Group_
  <br>**问题与动机**：电商再营销推荐虽转化效率高，但因历史行为可预测性强，常被多路召回重复捕获并在排序中获得分数膨胀，引发推荐同质化与用户疲劳，形成损害平台长期价值的“再营销同质化陷阱”。
  <br>**核心方法**：提出将再营销视为独立优化问题的框架 RetargetRec：在召回层引入再营销感知模块显式调控候选规模；在排序层提出基于物品级复合奖励的直接偏好优化（DPO）范式 DPOIR，以低开销突破即时反馈局限；最后通过偏好驱动的槽位分配机制联合控制再营销物品的数量、位置与顺序。
  <br>**为何未入 Agent 主榜**：融合召回调控、DPO 排序与槽位分配的电商再营销推荐框架，属于单轮排序与槽位优化而非多轮交互 Agent。

- **[From M Passes to One: A MapReduce-Style Bootstrap for Pointwise Off-Policy Evaluation in Production Recommenders](https://doi.org/10.1145/3773078.3831911)** — `RecSys-2026 · 9p` · _LinkedIn_
  <br>**问题与动机**：工业推荐离策略评估的方差估计需对十亿级日志执行多遍 Bootstrap 扫描，且常依赖专门的随机曝光分支，不仅算力高昂，在排序多目标权重代际更替时亦易失稳。
  <br>**核心方法**：提出 Bootstrap IIPS@K，通过 MapReduce 风格分块二值掩码在单次日志读取中同步生成 M 份 Bootstrap 伪样本，取消独立随机日志分支；同时引入非参数分位数校准稳定代际多目标权重变化下的分数分布，并支持在同一次读取中实证检验序列依赖先验的收敛边界。
  <br>**为何未入 Agent 主榜**：属于十亿级工业日志上的点估计离策略评估（OPE）高效 Bootstrap 方差估计器，与 Agent 无关

- **[From Placements to Pages: Modeling Recommendation Module Interactions with Sequential Transformer Neural Bandits](https://doi.org/10.1145/3773078.3831913)** — `RecSys-2026 · 9p` · _eBay_
  <br>**问题与动机**：现有多展位页面推荐常假设各展位决策彼此独立并分别建模，忽视了同页不同推荐模块之间的相互影响与协同效应，从而导致整页级别的推荐结果次优。
  <br>**核心方法**：提出序列 Transformer 神经 Bandit 框架 STNB，将多展位推荐重塑为后位条件依赖于前序已选模块的序贯决策问题，学习序列感知的整页表征；为控制线上延迟，采用支持可配置自回归截断的解耦服务架构（高曝光位严格串行推理、其余位单次批量打分），并结合多目标 Bandit 层协同优化交互与商业转化。
  <br>**为何未入 Agent 主榜**：面向多展位整页推荐的序列 Transformer 神经 Bandit 排序架构，属于页面级组合排序，与 Agent 无直接关联。

- **[GenPage: Towards End-to-End Generative Homepage Construction at Netflix](https://doi.org/10.1145/3773078.3831915)** — `RecSys-2026 · 10p` · _Netflix_
  <br>**问题与动机**：传统流媒体首页构建依赖繁杂的多阶段推荐流水线，跨阶段目标难以对齐且架构维护沉重，亟需探索能否以端到端生成范式直接构建多行结构化页面。
  <br>**核心方法**：提出端到端生成式首页系统 GenPage：将用户与上下文视为提示词，由单一 Transformer 直接自回归生成整页多行布局；先在生产页面预训练，再通过加权二分类或强化学习后训练对齐目标，并集成业务规则约束、冷启动与模型保鲜方案完成上线。
  <br>**为何未入 Agent 主榜**：属于端到端单轮自回归生成流媒体多行首页布局的工业推荐系统，无多轮交互、工具调用或智能体规划闭环

- **[Generalized Position-Based Model: Rethinking Position Weights in Ranking Off-Policy Evaluation](https://doi.org/10.1145/3773078.3831731)** — `RecSys-2026 · 10p` · _Radboud University Nijmegen · Amazon_
  <br>**问题与动机**：排序离策略评估需兼顾偏差与方差，现有基于窗口的 INTERPOL 估计器虽能折中二者，却需预先设定窗口结构且对窗口内各位置均一赋权，忽略位置效用差异并提高了调参门槛。
  <br>**核心方法**：提出广义位置模型（GPBM），通过最小化估计误差的近似上界来自动学习位置特异性的最优权重，从而取代人工划定窗口与均一赋权的启发式设计；该方法在保持无偏性保证的同时显著简化了超参数选择，增强了在位置偏差误估计条件下的稳健性。
  <br>**为何未入 Agent 主榜**：属于排序离策略评估（OPE）的位置权重学习模型，旨在优化离线偏差方差权衡，无 Agent 机制

- **[Generating Personalized Images for Sparse-Interaction Users with Uncertainty-Aware Retrieval and Dense Knowledge Guidance](https://doi.org/10.1145/3773078.3831767)** — `RecSys-2026 · 10p` · _HKUST · National University of Defense Technology · Nanjing University of Aeronautics and Astronautics_
  <br>**问题与动机**：个性化图像生成常将历史交互特征直接注入模型，但面向交互稀疏用户时面临双重痛点：稀疏交互缺乏目标风格语义易致偏好错位，且缺少反馈信号使生成过程难以获得可靠监督。
  <br>**核心方法**：提出稀疏个性化图像生成框架 UDSIG：针对偏好错位，从全库检索与用户稀疏历史呈现低不确定性匹配的高置信参考图像以补全目标语义；针对监督匮乏，设计稠密向稀疏知识迁移方案，利用活跃用户稠密交互训练奖励模型以引导和监督稀疏场景的图像生成。
  <br>**为何未入 Agent 主榜**：属于面向交互稀疏用户的单轮个性化图像生成与知识迁移方案，无多轮对话、工具调度或 Agent 机制

- **[Guess Where You Go: Generative Next Point-of-Interest Recommendation in Amap](https://doi.org/10.1145/3773078.3831863)** — `RecSys-2026 · 10p` · _Alibaba Group_
  <br>**问题与动机**：将生成式检索用于大规模下一兴趣点推荐时，易出现 token 冗余碰撞，且难以有效融合结构化空间信息、多模态语义与符合真实出行偏好的协同信号。
  <br>**核心方法**：提出端到端工业框架 Gwhere：首先通过对比残差量化分词器对齐文本、视觉、空间与协同信号，生成高区分度的 POI Semantic ID；随后基于时空语料继续预训练与有监督微调 LLM，并利用融合曝光感知的 EAKTO 强化学习目标对齐真实行为偏好。
  <br>**为何未入 Agent 主榜**：融合多模态对比残差量化分词与 EAKTO 强化学习的单轮下一兴趣点生成式检索框架，无智能体闭环。

- **[LLM-Based User Personas for Recommendations at Scale](https://doi.org/10.1145/3773078.3831903)** — `RecSys-2026 · 10p` · _Google / DeepMind_
  <br>**问题与动机**：现有利用 LLM 增强推荐的方法多依赖结构化 ID 或离线批处理，既损失了自然语言的丰富语义与用户端可解释性，又难以在十亿级用户规模下实现低延迟的实时在线自适应生成。
  <br>**核心方法**：提出面向超大规模视频推荐的实时 LLM 用户兴趣画像框架：通过汇总历史兴趣并融入新颖主题的自然语言画像平衡探索与利用；系统层面结合语义聚类压缩视频输入、知识蒸馏与异步推理架构，以可控成本完成线上实时画像生成并服务推荐。
  <br>**为何未入 Agent 主榜**：属于面向大规模视频推荐的实时 LLM 用户兴趣画像文本摘要与蒸馏管线，缺乏个人助手多轮交互或可读写智能体记忆闭环

- **[Long-term User Engagement Optimization through Model-agnostic Downstream Rewards Learning](https://doi.org/10.1145/3773078.3831912)** — `RecSys-2026 · 10p` · _Pinterest_
  <br>**问题与动机**：直接优化长期用户留存面临回访信号稀疏、高度延迟且归因模糊的难题，而现有基于序列建模或强化学习的方案常依赖特定任务与场景的繁琐奖励工程，算力开销大且泛化困难。
  <br>**核心方法**：提出模型无关的统一长期价值下游奖励框架：首先构建离线筛选流程，从多端用户行为模式中挖掘早期可观测且能强力预测未来留存的会话级信号；随后提炼为多组无需绑定特定模型的标准化下游奖励特征，并直接融入排序模型训练与线上多业务场景中。
  <br>**为何未入 Agent 主榜**：属于面向排序模型的模型无关长期留存代理奖励特征挖掘框架，用于传统排序优化，与智能体交互闭环无关

- **[MoR: An Adaptive Retrieval Allocation Balancing Long-Term Interest and Short-Term Evidence](https://doi.org/10.1145/3773078.3831920)** — `RecSys-2026 · 7p` · _Amazon_
  <br>**问题与动机**：现代推荐系统依赖多路召回源生成候选集，但传统静态配额或启发式分配难以在动态场景下精准权衡用户长期兴趣与短期反馈，易过度依赖陈旧信号或对低曝光内容频道探索不足。
  <br>**核心方法**：提出自适应多路召回配额分配框架 MoR Bandit，采用改进的 Thompson Sampling 算法，将用户对第三方内容频道的长期亲和度得分与近期交互行为信号相融合，并通过指数衰减防止陈旧信号干扰，从而在保障个性化精准度的同时促进对低曝光优质频道的探索。
  <br>**为何未入 Agent 主榜**：基于改进 Thompson Sampling 动态分配多路召回配额的 Bandit 框架，属于传统多路召回优化，与 Agent 无关。

- **[PROMISE: Process Reward Models for Unlocking Test-Time Scaling Laws in Generative Recommendations](https://doi.org/10.1145/3773078.3831741)** — `RecSys-2026 · 10p` · _Kuaishou_
  <br>**问题与动机**：生成式推荐在自回归生成层级 Semantic ID 时存在“语义漂移”痛点，一旦早期高层 token 出错，后续生成轨迹便会不可逆地偏离至无关语义子空间。
  <br>**核心方法**：提出融合过程奖励模型（PRM）的验证框架 PROMISE：利用轻量级 PRM 对中间解码步骤进行稠密打分，结合 PRM 引导的束搜索动态剪枝错误分支，并通过增加测试时计算量来修正轨迹偏差，在生成式推荐中解锁测试时缩放定律。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐中针对 Semantic ID 解码的过程奖励打分与束搜索剪枝方法，与多轮交互或推荐智能体无关

- **[Pairwise Ranking Outperforms Single-Action RL for Offline Explanation Selection: A Practical Lesson](https://doi.org/10.1145/3773078.3841274)** — `RecSys-2026 · Demo/LBR·3p` · _Amazon_
  <br>**问题与动机**：在无 GPU 的可解释推荐服务中，需由轻量模型从离线生成的带标注候选池中筛选解释；针对全量候选均具离线评价标签的固定动作集，直接套用单步 RL 存在反馈利用不足与刷分风险。
  <br>**核心方法**：系统对比成对排序学习、单动作 DPO、蒸馏选择器与知识图谱路径候选生成等选词路线：从目标函数信息利用结构出发，剖析全池分位标注监督与局部采样偏好对监督的机制差异，并阐明在已蒸馏策略或生成器上直接施加强化微调时的策略退化与奖励黑客边界。
  <br>**为何未入 Agent 主榜**：属于离线预生成解释候选池的静态单步选词排序方法对比，无多轮对话交互、工具调用或智能体闭环

- **[Progressive Alignment of Recommender Foundation Model through Multi-Phase Post-Training](https://doi.org/10.1145/3773078.3831870)** — `RecSys-2026 · 9p` · _Naver_
  <br>**问题与动机**：推荐基础模型经 SFT 适配下游点击、点赞等具体目标时，常与决定真实推荐质量的业务指标产生错位；而直接以稀疏业务指标监督策略训练又极易引发优化不稳定。
  <br>**核心方法**：提出渐进式后训练框架，先将下游适配拆分为线性探测与全量微调两阶段，依次在冻结表征空间稳定新任务头及联合特化全模型；再以稀疏业务指标单独训练奖励模型，通过强化微调（RFT）在稠密隐式反馈上引导服务策略与业务目标对齐。
  <br>**为何未入 Agent 主榜**：属于推荐基础模型的离线 SFT 与 RFT 后训练对齐方法，面向单轮静态排序指标优化，无交互闭环或 Agent 机制

- **[RECAP: Feedback-Driven Streaming Semantic User Profiles for Short-Video Recommendation](https://doi.org/10.1145/3773078.3831930)** — `RecSys-2026 · 10p` · [`arXiv:2607.15730`](https://arxiv.org/abs/2607.15730) · _USTC · Kuaishou_
  <br>**问题与动机**：短视频行为呈流式持续到达，现有文本用户画像生成器多采用开环优化，只顾总结历史却未直接面向推荐效果训练，且难以在有限容量下持续维持一致的画像状态。
  <br>**核心方法**：提出离线闭环框架 RECAP：结合 LLM 语义更新与确定性生命周期及容量控制，将流式画像维护为有界结构化记忆；同时用 LLM 评判过滤标签一致的行为对训练双塔评估器，并以匹配得分作为 GRPO 奖励直接优化画像生成策略。
  <br>**为何未入 Agent 主榜**：面向被动短视频推荐的流式用户文本画像更新与 GRPO 对齐框架，缺少个人助手交互与智能体闭环。

- **[There’s Something About You: Epistemic Recommendation for Latent Interest Discovery](https://doi.org/10.1145/3773078.3831822)** — `RecSys-2026 · 10p` · _Walt Disney_
  <br>**问题与动机**：传统推荐系统围绕既有交互预测即时点击或参与度，这种窄化优化反而限制了系统对用户未知偏好的认知深度，难以有效探索并发掘用户的潜在兴趣。
  <br>**核心方法**：提出基于认知增益（EG）的探索方法 EGRec：针对每个候选物品构建“交互/不交互”两种假设情景并度量全目录相关性分布的散度，以此量化系统能从该推荐结果中学习多少用户新知；同时在冻结嵌入上训练轻量级预测头实现单次前向近似计算，该信号可灵活融入排序得分、Bandit 上下文或强化学习奖励中。
  <br>**为何未入 Agent 主榜**：基于反事实相关性散度度量认知增益的推荐探索信号，用于静态排序与 Bandit 探索，无多轮交互或 Agent 闭环。

- **[Uncertainty-Aware Reward Modeling: A Large-Scale Case Study in Video Recommendation](https://doi.org/10.1145/3773078.3831895)** — `RecSys-2026 · 8p` · _Google / DeepMind_
  <br>**问题与动机**：传统视频推荐将用户偏好视为静态确定目标以最大化精度，忽视了用户行为随机性与模型置信度差异；工业界常用的均匀预留探索槽位启发式策略缺乏针对性，难以兼顾探索与利用。
  <br>**核心方法**：在视频平台首页精排奖励建模中直接融入不确定性感知探索，对比研究两类架构：用变分贝叶斯末层刻画模型参数不确定性，用分位数回归建模目标奖励分布方差，据此精准锁定探索候选并探索两者融合，从而在排序分数层面打破探索与利用的权衡。
  <br>**为何未入 Agent 主榜**：属于视频排序奖励建模中的不确定性感知探索机制，无智能体闭环、多轮交互或工具调度，与 Agent 无直接关联。

- **[Bridging Textual Profiles and Latent User Embeddings for Personalization](https://openreview.net/forum?id=Q8GtLJQni3)** — `NeurIPS-2026` · _University of Notre Dame · Google / DeepMind_
  <br>**问题与动机**：现有个性化用户表征存在两难：隐式嵌入虽利于检索却缺乏可解释性，而自然语言文本画像虽易读却因缺乏直接监督信号，难以针对下游推荐效用进行有效优化。
  <br>**核心方法**：提出强化学习框架 BLUE，统一文本画像与潜在用户嵌入：先由画像生成 LLM 根据用户交互历史生成文本画像，再利用嵌入模型计算画像与正负样本物品的距离作为奖励信号以对齐推荐目标，同时引入基于下一物品预测的文本空间监督来保留检索与语言个性化信息。
  <br>**为何未入 Agent 主榜**：属于单轮静态用户文本画像生成与嵌入对齐，无个人助手长期读写记忆演化或多轮交互闭环，与 Agent 无关

- **[CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](https://openreview.net/forum?id=YNBa2nmHd0)** — `NeurIPS-2026` · [`arXiv:2612.04785`](https://arxiv.org/abs/2612.04785) · _SK Telecom · KAIST_
  <br>**问题与动机**：多服务平台跨域推荐常因用户重叠极少及严格的数据隔离限制，缺乏真实的跨域监督信号；若直接依赖合成伪监督训练，模型易受噪声误导而导致策略更新不稳定。
  <br>**核心方法**：提出面向非重叠用户的跨域强化学习框架：先通过智能体流程依据用户源域历史构建目标域伪监督样本；再提出耦合用户分组强化学习 CURE，借助用户级联合归一化将跨域与域内梯度更新耦合，以可靠的域内信号校准合成伪监督更新，从而稳定策略学习并提升跨域泛化。
  <br>**为何未入 Agent 主榜**：属于利用离线合成伪样本进行跨领域静态推荐的耦合强化学习方法，无多轮交互轨迹或智能体闭环，与 Agent 无关。

- **[Mult-DPO: Multinomial Direct Preference Optimization for Recommender Systems](https://openreview.net/forum?id=pPtVAJIWRY)** — `NeurIPS-2026` · [`arXiv:2606.10078`](https://arxiv.org/abs/2606.10078) · _Netflix · Netflix Research · University of Virginia (+1)_
  <br>**问题与动机**：推荐反馈多表现为多正例对多负例的集合级偏好，难以直接套用成对 DPO；而将 Plackett-Luce 模型扩展至集合偏好需对海量一致排列组合边缘化求和，存在计算不可行困境。
  <br>**核心方法**：提出多项式直接偏好优化 Mult-DPO，基于可计算的多项式奖励模型为集合级偏好推导出免强化学习的闭式 DPO 目标；作者证明该损失是精确边缘化 Plackett-Luce 损失的可优化上界，指出增加难负例可收紧该界，并将框架拓展至多级偏好分组对齐。
  <br>**为何未入 Agent 主榜**：属于面向静态集合级偏好的多项式 DPO 对齐损失推导，不涉及多轮交互反馈、模拟环境或智能体决策，与 Agent 无关。

- **[PRISMIC: Reconstructing User Preference via Intent Decomposition and Consolidation](https://openreview.net/forum?id=EHpJIOSRSH)** — `NeurIPS-2026` · _KAIST_
  <br>**问题与动机**：无显式查询的序列推荐中，用户历史往往交织多种意图与偏好；现有方法将其粗暴压缩为单一表征，而直接用 LLM 生成查询又容易产出语义泛化但与检索目标弱对齐的结果。
  <br>**核心方法**：提出意图分解与整合框架 PRISMIC：先从不同历史信号生成多条候选查询，再用基于检索排序奖励的 GRPO 训练 LLM 整合器将相关信号合并为单一查询；随后将该整合查询作为语义监督目标蒸馏至轻量用户编码器，使推理阶段彻底摆脱 LLM 开销。
  <br>**为何未入 Agent 主榜**：属于结合 GRPO 检索奖励训练的单轮序列推荐意图蒸馏检索模型，无多轮交互或智能体闭环，与 Agent 无关。

- **[Stable and Granular Policy Optimization for Generative Recommendation](https://openreview.net/forum?id=KqTAFaifPA)** — `NeurIPS-2026` · _Alibaba Group · Northwestern Polytechnical University · Southeast University (+2)_
  <br>**问题与动机**：生成式推荐指标作用于整个 Semantic ID 序列，但现有组相对 RL 算法陷入粒度两难：词元级 GRPO 易引发训练剧烈震荡，而序列级 GSPO 均匀加权所有词元，忽略了不同位置词元的异质贡献。
  <br>**核心方法**：提出稳定细粒度策略优化算法 SGPO：保持序列级重要性比率以稳定训练，同时注入词元级精细优势——结合词元对数概率与奖励符号，在正轨迹中加权高置信词元以巩固检索，在负轨迹中重罚高置信误判以激发探索，并用自适应缩放因子约束重塑优势的方差。
  <br>**为何未入 Agent 主榜**：属于面向静态 Semantic ID 生成式推荐的细粒度强化学习策略优化算法，仅针对单轮序列生成，与 Agent 无关。

- **[Contextual Cascade Browsing Bandits](https://openreview.net/forum?id=O3x53JdSlh)** — 🔥 **3.33** (`3;3;4`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：在线推荐中用户常仅浏览列表前缀再做选择，既使最优序列求解成为组合难题，又在在线探索时面临“物品级乐观估计无法直接转化为序列级乐观收益”的理论障碍。
  <br>**核心方法**：提出结合级联浏览与多项逻辑选择模型（MNL）的上下文老虎机框架 CCBB，通过改进已有近似规划的排序步骤并分析序列结构获得更紧的最坏情况近似保证；在此基础上设计上置信界算法 CCBB-UCB，利用近似规划结构建立序列级乐观估计以完成在线学习与遗憾分析。
  <br>**为何未入 Agent 主榜**：属于传统在线级联浏览上下文老虎机与组合排序理论分析，无 LLM 智能体交互、规划或记忆机制，与 Agent 无关

- **[DG-HCA: Dual-Granularity Hierarchical Credit Assignment for Generative Recommendation](https://openreview.net/forum?id=I1RvKeAgPO)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：带显式推理的生成式推荐多采用序列级强化学习，将单一结果优势广播至整条输出，在生成层次化 Semantic ID 时易因粗粒度信用分配引发前后缀决策信号冲突。
  <br>**核心方法**：提出双粒度层次信用分配框架 DG-HCA，基于受限束搜索的检索反馈优化策略：在推理轨迹粒度上依据检索排序质量分配推理信用；在 Semantic ID 动作粒度上沿真实目标路径计算相对优势，并在束搜索偏离目标时通过目标路径恢复机制补充监督。
  <br>**为何未入 Agent 主榜**：属于单轮带显式推理与 Semantic ID 生成的强化学习信用分配优化，无多轮交互或模拟器反馈闭环，非 Agent 方法

- **[Ground the Past to Predict the Future: Optimizing Natural-Language User Representations Without Downstream Supervision](https://openreview.net/forum?id=TzZvCk47Wf)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：LLM 生成的自然语言用户画像常对历史行为过度推断或失真，而现有优化方法普遍依赖未来交互的下游监督，忽略了“忠实贴合历史”本身作为无下游监督训练信号的潜力。
  <br>**核心方法**：从内聚性、对齐度与真实性三个维度将画像的“历史忠实度”量化为奖励函数，在不引入任何下游推荐监督的情况下，采用分组 DPO 对画像生成器进行偏好优化，使其学会仅基于行为日志生成不编造、高保真的自然语言用户表征。
  <br>**为何未入 Agent 主榜**：属于基于行为日志的无下游监督单轮文本用户画像 DPO 忠实度优化，无长期助手记忆读写或交互闭环，与 Agent 无关

- **[IntExpo: Exploring Diverse Target Intents for Cross-Domain Recommendation](https://openreview.net/forum?id=bQFObHOAfe)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：跨域序列合成通过源域历史补全目标域稀疏数据，但具有相似可迁移偏好的用户往往伴随不同的目标域意图，现有方法仅生成单一趋同序列，导致“目标意图坍缩”。
  <br>**核心方法**：提出 IntExpo 框架拆解为三部分：先用判别器引导的强化学习从源域历史提取可迁移偏好画像；再借助相似画像用户的真实意图轨迹监督意图生成器学习目标意图分布；最后由行为生成器结合画像与多样化意图轨迹合成多条合理的目标域交互序列。
  <br>**为何未入 Agent 主榜**：属于跨域序列推荐的数据增强方法，通过生成目标域合成交互序列缓解稀疏性，无智能体交互或工具调度闭环

- **[RPSD: Retrieval-Privileged On-Policy Self-Distillation with Optimal Transport](https://openreview.net/forum?id=7ah1goQmsX)** — 🔥 **3.00** (`2;3;4`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：基于 GRPO 等强化学习的 LLM 序列推荐存在双重局限：序列级奖励由全句 token 均摊导致信用粗糙，且监督信号仅源于单个用户而缺乏跨用户协同模式。
  <br>**核心方法**：提出检索特权在策略自蒸馏框架 RPSD：先利用时间感知最优传输跨用户比对交互轨迹并经多样性筛选，为教师模型检索相似用户的协同轨迹作为特权证据；再通过教师与学生在同策略生成响应上的 token 级置信度差异，将序列级优势精细重塑为 token 级信用信号。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 序列推荐的 GRPO 在策略自蒸馏后训练优化，非多轮交互或模拟器反馈强化学习，与 Agent 无关

- **[Don’t Let Bandit Feedback Pull Continual LLM-Recommender Updates Off Target](https://openreview.net/forum?id=cFOUBOLS88)** — ⭐ **2.75** (`2;3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：基于 LLM 的生成式推荐在部署后持续更新时只能获取策略塑形后的上下文老虎机反馈：未曝光物品缺失观测引发曝光偏差，且无点击反馈兼具真实不感兴趣与外部漏曝的歧义性。
  <br>**核心方法**：提出锚定老虎机策略优化框架 ABPO：将线上历史实际曝光物品作为锚点嵌入 GRPO 采样组以校准相对优势，并对锚点应用自归一化 IPS 纠正曝光偏差；同时利用模型自身输出置信度加权衰减歧义无反馈的惩罚，避免错误更新偏移目标。
  <br>**为何未入 Agent 主榜**：属于单轮 LLM 推荐在上下文老虎机离线曝光日志上的去偏 GRPO 持续更新方法，无多轮交互或智能体闭环

- **[MERA: Matrix-Entropy Reranking Actor-Critic for Sequential Recommendation](https://openreview.net/forum?id=VZnSpEBANv)** — ⭐ **2.75** (`2;3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：序列重排需在离散有序展示列表空间中决策，现有方法多先优化代理分数或潜在控制变量再启发式解码，导致优化目标与最终展示动作接口之间存在严重错配。
  <br>**核心方法**：提出 MERA 框架，将序列重排建模为物品-槽位“展示或丢弃”分配的马尔可夫决策过程并构建矩阵熵正则化 Bellman 算子；通过 KKT 分解把策略优化拆分为内层 Sinkhorn 熵传输求解与外层经 Gumbel-Hungarian 采样评论家梯度引导的分数对齐。
  <br>**为何未入 Agent 主榜**：属于传统列表槽位分配重排的矩阵熵正则强化学习算法，聚焦静态展示序列组合优化，与 Agent 无关

- **[When Negative Advantages Are Unreliable: Risk-Calibrated Negative Suppression for Generative Recommendation](https://openreview.net/forum?id=slOOhYwTWQ)** — ⭐ **2.75** (`2;3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：生成式推荐采用 GRPO 等强化学习训练时，往往抑制负优势样本；但训练期的观测反馈并不完整，大量真正符合用户兴趣却未曾曝光的候选会被误判为负优势而遭错误打压。
  <br>**核心方法**：提出风险校准负优势抑制方法 RCNS：基于“观测检索排名越靠前的负优势样本越可能发生正负号冲突”这一可观测规律，在不反转优势符号的前提下沿检索排序分配连续衰减系数；并利用留出验证反馈在给定风险预算下离线校准全局衰减参数，直接用于策略训练。
  <br>**为何未入 Agent 主榜**：属于单轮生成式推荐在 GRPO 训练中对负优势样本的风险校准抑制策略，解决隐式反馈缺失偏差，与 Agent 无关

- **[Heterogeneity-Aware Value Learning for Long-Term Recommendation](https://openreview.net/forum?id=3J14rTUf07)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：在优化长期收益的强化学习推荐中，稀疏个体历史迫使模型通过共享价值函数跨用户迁移知识，但异质交互动态会导致局部更新扭曲其他用户的价值估计，且误差会随 TD 自举传播。
  <br>**核心方法**：提出异质性感知价值学习框架 HAVL：先依据估计的期望奖励、续留概率及后继状态特征对交互轨迹进行分组以刻画底层交互动态，再在转移受限价值学习中基于各组参考 TD 损失约束对 Critic 参数更新做最小化修正，抑制跨群组负迁移。
  <br>**为何未入 Agent 主榜**：属于传统长期收益强化学习推荐的异质性价值函数学习，面向离线交互日志做 TD 更新，未涉及智能体交互或大模型决策，与 Agent 无直接关联。

- **[MOGR: Multi-Objective Generative Recommendation via Objective-Conditioned Distillation and Listwise Generative Policy Optimization](https://openreview.net/forum?id=bcyzcxbGMI)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：单次自回归生成整条列表的生成式推荐常将点击、阅读、深度互动等异质目标混入单一训练信号，引发目标间冲突，且模型难以自主决定列表不同位置应服务何种目标。
  <br>**核心方法**：提出多目标生成式推荐框架 MOGR 与目标感知码本 OBRQ，单解码器在每个位置先生成目标任务 token 再生成 Semantic ID；训练先通过目标条件蒸馏（OCD）将各单目标专家无冲突融入共享解码器，再用列表级生成式策略优化（LGPO）在凹奖励下协调各位置的目标分配。
  <br>**为何未入 Agent 主榜**：属于单轮多目标 Semantic ID 生成式推荐与列表级策略优化，仅做静态单次列表生成，无多轮交互或智能体闭环，与 Agent 无直接关联。

<a id="t5"></a>
### ⚖️ 闭环因果、反事实与去偏 / Closed-Loop Causal & Counterfactual Rec（62 篇）

> 涵盖 Agent 反事实解释、多轮交互反馈循环中的信息茧房/马太效应治理与三方代理激励去偏。

- **[Beyond Exposure Diversity: Debiasing News Consumption With Topic-Locality Calibration and Personalized Preview Nudges](https://doi.org/10.1145/3805712.3809534)** — `SIGIR-2026 · 12p` · _University of Minnesota · Northwestern University_
  <br>**问题与动机**：新闻推荐中用户的阅读覆盖面常局限于本地或单一视角，如何通过算法校准与界面呈现干预打破信息窄化、引导读者均衡消费国内与国际新闻仍缺乏系统探索与真实用户验证。
  <br>**核心方法**：将“个性化多样性助推”框架应用于新闻场景，设计结合主题与地域（国内/国际）的双重校准算法助推，以及基于 LLM 生成个性化文章预览的呈现助推，并在在线新闻推荐实验平台开展为期五周的真实用户纵向研究，结合交互日志与问卷分析助推机制对消费习惯的影响。
  <br>**为何未入 Agent 主榜**：属于新闻信息流多样性校准与 LLM 预览文本生成助推，无智能体规划、记忆演化或多轮交互闭环

- **[Bridging Behavior and Semantics for Time-aware Cross-Domain Sequential Recommendation](https://doi.org/10.1145/3805712.3809733)** — `SIGIR-2026 · 12p` · _BIT · Xi'an Jiaotong University (XJTU) · Beijing Jiaotong University_
  <br>**问题与动机**：现有跨域序列推荐忽视了相同时间间隔下不同领域交互频率与兴趣衰减速率的差异，且在跨域迁移时将用户语义偏好视为时间静态变量，限制了动态偏好迁移效果。
  <br>**核心方法**：提出时间感知跨域序列推荐框架 BST-CDSR：利用事件驱动的神经常微分方程（ODE）建模解耦后的长短期行为连续演化；将时间间隔离散化后结合 LLM 与反事实扰动提取时间敏感的语义偏好；最后由时间偏好引导域迁移权重以抑制负迁移。
  <br>**为何未入 Agent 主榜**：属于时间感知跨域序列推荐模型，仅离线提取语义偏好辅助单轮迁移排序，无交互闭环或智能体记忆读写

- **[Bridging Passive and Active: Enhancing Conversation Starter Recommendation via Active Expression Modeling](https://doi.org/10.1145/3805712.3808483)** — `SIGIR-2026 · Short·5p` · _ByteDance_
  <br>**问题与动机**：对话式搜索中的开场白推荐依赖封闭的“曝光-点击”反馈环，易陷入信息茧房并偏向通用热门问题；而用户主动输入的开放文本查询虽富含真实意图，却与系统推荐存在分布偏移且无固定 ID 难以直接去偏。
  <br>**核心方法**：提出主被动桥接框架 PA-Bridge，利用用户自由输入的开放查询打破被动曝光闭环：先通过基于对抗学习的分布对齐器弥合被动开场白与主动表达间的分布差异，再引入语义离散化器将开放文本映射为离散表征，从而兼容大规模流式流行度去偏算法。
  <br>**为何未入 Agent 主榜**：属于对话开启前的静态开场白查询推荐与流行度去偏方法，不涉及多轮主动追问策略或智能体交互闭环

- **[Cheaper is Better: A Discount-Aware Network for Conversion Rate Prediction in E-commerce Recommendation System](https://doi.org/10.1145/3805712.3808419)** — `SIGIR-2026 · Short·5p` · _Alibaba Group_
  <br>**问题与动机**：电商点击后转化率预测常受数据稀疏、样本选择偏差与延迟反馈困扰，而商品折扣率这一直接驱动购买决策的价格因子却长期缺乏针对性的频域与去偏建模。
  <br>**核心方法**：提出折扣感知网络 DANet：首先利用傅里叶变换的时频转换模块提取商品折扣率的长期趋势；其次设计分布去偏模块消除不同凑单组合及大促周期导致的折扣偏差；最后引入显式商品折扣标签的监督回归辅助任务以强化折扣表征的数值精度。
  <br>**为何未入 Agent 主榜**：属于电商折扣感知的点击后转化率（CVR）预测网络，纯传统预估任务，与智能体推荐无任何关联

- **[CoCo: Conformal Confidence Suppression to Optimize Search Results](https://doi.org/10.1145/3805712.3809847)** — `SIGIR-2026 · 6p` · _Amazon_
  <br>**问题与动机**：电商搜索结果页并非所有高排内容都对用户有益，需在特定场景下选择性抑制冗余或误导结果；但现有基于条件平均处理效应（CATE）的抑制方法忽略了增益预测的不确定性，易引发过度抑制。
  <br>**核心方法**：提出共形置信抑制器 CoCo，基于因果效应学习量化展示与抑制内容的增量价值，并将共形预测引入增益建模框架以显式刻画预测不确定性，仅在抑制收益具备足够统计置信度时才执行内容抑制，从而避免误杀优质结果。
  <br>**为何未入 Agent 主榜**：属于静态搜索结果页的因果增益与共形置信抑制方法，无智能体规划、工具路由或交互式控制闭环

- **[Counterfactual Multi-task Learning for Delayed Conversion Modeling in E-commerce Sales Pre-Promotion](https://doi.org/10.1145/3805712.3809849)** — `SIGIR-2026 · 6p` · _Alibaba Group_
  <br>**问题与动机**：电商大促预热期用户多浏览加购而延迟至大促当天才下单，导致预热期即时转化率偏低；现有延迟反馈模型假设转化在连续时间窗内发生，难以适应预热期特有的分布偏移。
  <br>**核心方法**：提出反事实多任务延迟转化模型 CM-DCM：基于历史预热数据以多任务架构联合建模即时与延迟转化，通过个性化用户行为门控缓解短周期数据稀疏性，并引入反事实因果建模精准刻画从加购行为向大促延迟转化的转移概率。
  <br>**为何未入 Agent 主榜**：属于电商大促预热期的静态因果多任务延迟转化率预测模型，与推荐 Agent 及交互决策无直接关联

- **[Cross-Category Basket Recommendation via Transactional Debiasing and Graph Propagation](https://doi.org/10.1145/3805712.3808425)** — `SIGIR-2026 · 6p`
  <br>**问题与动机**：在跨品类购物篮推荐任务中，传统方法易受历史交易共现偏差影响，且难以有效捕捉跨品类商品间的高阶关联结构，限制了篮子补全与跨类目推荐效果。
  <br>**核心方法**：围绕交易去偏与图传播两条核心思路展开，旨在消除交易记录中的固有偏差，并利用图结构传播跨品类高阶语义与协同信号以提升篮子推荐质量。（官方索引暂缺原文摘要）
  <br>**为何未入 Agent 主榜**：属于传统跨品类购物篮推荐与图传播去偏模型，无多轮交互、工具调用或智能体闭环，与 Agent 无关

- **[Debiased Recommendation Beyond the Positive Propensity Assumption](https://doi.org/10.1145/3805712.3809636)** — `SIGIR-2026 · 11p` · _Chinese Academy of Sciences (CAS) · Zhejiang University (ZJU) · Peking University (PKU) (+1)_
  <br>**问题与动机**：转化率纠偏常用的 `IPS` 与双重稳健方法均假设所有样本倾向性严格为正，但在如超距屏蔽等真实业务中存在零概率“外推样本”，导致传统估计器产生系统偏差。
  <br>**核心方法**：提出兼顾外推区域的去偏方法 ExtraDebias：先通过倾向性模型识别倾向估计极小的外推样本并估计其伪标签区间，进而推导出外推样本学习目标的上界并予以最小化以实现无偏学习，同时对非外推样本保留标准 `IPS` 纠偏。
  <br>**为何未入 Agent 主榜**：属于转化率预估中针对外推零倾向样本的静态去偏方法，不涉及多轮交互或智能体机制，与 Agent 无直接关联。

- **[Diagnosing and Mitigating Mid-Sequence Degradation in Recommender Systems](https://doi.org/10.1145/3805712.3809738)** — `SIGIR-2026 · 11p` · _UTS · City University of Macau · Education University of Hong Kong_
  <br>**问题与动机**：基于注意力的序列推荐存在系统的“中间迷失”失效模式，注意力过度集中于序列首尾边界而忽略中间行为；受控扰动诊断表明该 U 型偏差源于架构本身而非位置编码伪影。
  <br>**核心方法**：提出轻量级即插即用的“解耦与校准位置偏差”框架：训练阶段引入偏差自适应掩码抑制边界集中效应，迫使模型充分关注序列中部协同信号；推理阶段再结合反事实 logit 校准剥离残余的纯位置效应，从而消除 U 型注意力偏差。
  <br>**为何未入 Agent 主榜**：属于序列推荐注意力模型的中间位置衰减诊断与反事实偏差校准，无多轮交互、工具调用或智能体闭环。

- **[RecPFN: Prior-Fitted Networks for In-Context-Based Recommendations](https://doi.org/10.1145/3805712.3809696)** — `SIGIR-2026 · 12p`
  <br>**问题与动机**：传统序列推荐高度依赖大量真实交互数据微调，面对冷启动或跨域分布偏移时泛化困难且更新成本高，亟需具备即插即用上下文学习能力的轻量通用架构。
  <br>**核心方法**：提出基于先验拟合网络的上下文推荐框架 RecPFN，完全在从广义结构因果先验采样的合成点击流数据上预训练以分摊贝叶斯推理；推理阶段仅通过轻量解码器 Transformer 对少量领域支持序列进行条件化，无需任何参数更新即可单次前向预测下一物品。
  <br>**为何未入 Agent 主榜**：属于基于合成点击流预训练的上下文单轮序列推荐模型，无智能体规划、工具调用或多轮交互决策机制

- **[Revisiting the Role of Learned Attention Weighting in SASRec](https://doi.org/10.1145/3805712.3809967)** — `SIGIR-2026 · 6p` · _Hokkaido University_
  <br>**问题与动机**：因果自注意力模型 SASRec 广泛假设学到的非均匀注意力权重对筛选关键历史交互至关重要，但这一假设在不同数据集下的真实作用机制与成立边界尚不明确。
  <br>**核心方法**：构建受控实证分析框架，在保持网络结构与训练配置不变的前提下将 SASRec 的学习注意力替换为均匀聚合以检验性能敏感度；并提出分阶段范数分解诊断工具，量化注意力块内的自保留与跨位置混合强度，以此揭示模型何时真正依赖非均匀权重。
  <br>**为何未入 Agent 主榜**：属于传统序列推荐模型 SASRec 注意力权重有效性的实证分析研究，与 LLM Agent 无任何关联

- **[XFoodRec: An Explainable Mobile Recommender for Personalized Healthy Eating](https://doi.org/10.1145/3805712.3808380)** — `SIGIR-2026 · Short·5p` · _University of Oulu_
  <br>**问题与动机**：食物推荐常受流行度偏差影响而偏向不健康食谱，且在真实移动端场景中验证“健康权衡可解释性”对用户饮食决策的影响存在较高的工程与在线实验门槛。
  <br>**核心方法**：构建可扩展的移动端可解释健康饮食研究平台 XFoodRec，将个性化食谱推荐与基于 LLM 的解释流水线集成以将结构化营养数据转化为自然语言说服依据，并内置自动分组 A/B 测试框架以直接在真实移动环境中量化透明机制对行为决策的影响。
  <br>**为何未入 Agent 主榜**：属于移动端单轮可解释健康饮食推荐及 LLM 文案生成与 A/B 测试平台，无多轮 Agent 交互或记忆演化机制

- **[Causality-Based Conformal Imputation Correction with Non-Random Missing Labels](https://doi.org/10.1145/3770855.3818158)** — `KDD-2026 · 12p` · _Peking University (PKU) · USTC · National University of Singapore (NUS)_
  <br>**问题与动机**：推荐等非随机缺失（MNAR）数据常依赖双重稳健（DR）方法无偏学习，但微小的插补误差即可引致严重偏差，且现实中难以保证全样本插补准确，更缺乏对未观测标签插补质量的评估手段。
  <br>**核心方法**：提出模型无关的因果共形插补修正框架：利用共形预测（Conformal Prediction）为缺失标签样本构造具有覆盖率保证的有效预测区间集合，用以客观检验现有插补值是否可靠；当插补结果落入该有效预测集之外时对其进行修正，从而系统性削减大偏差插补对下游无偏学习的污染。
  <br>**为何未入 Agent 主榜**：属于非随机缺失（MNAR）数据下的静态因果双重稳健去偏与共形插补修正方法，与 Agent 无直接关联。

- **[Deep-learning Causal Retrieval Optimization for Efficient e-commerce Distribution in Pinterest](https://doi.org/10.1145/3770855.3818355)** — `KDD-2026 · 10p` · _Pinterest · LinkedIn_
  <br>**问题与动机**：在灵感浏览场景中分发电商商品需分清有益与干扰时机，盲目触发购物召回既损伤体验又浪费算力，如何在早期召回阶段精准决策个性化触发策略是核心痛点。
  <br>**核心方法**：将电商内容触发建模为早期召回的因果决策问题，利用随机日志提供反事实覆盖，构建多任务深度模型并结合双重稳健伪结果与校准结果损失稳定学习多事件增益；配合线性时间离线回放筛选阈值并并行调用远程检索，在无延迟回归下实现个性化触发。
  <br>**为何未入 Agent 主榜**：属于工业早期召回阶段的因果触发阈值与多任务预估模型，属工程级召回路由而非 Agent 工具调度，与 Agent 无直接关联。

- **[Denoising Implicit Feedback for Cold-start Recommendation](https://doi.org/10.1145/3770855.3818367)** — `KDD-2026 · 11p` · _Kuaishou · Hong Kong Baptist University · Peking University (PKU) (+2)_
  <br>**问题与动机**：冷启动物品因交互稀疏更易受标题党与位置偏差等隐式反馈噪声侵蚀，而现有基于高损失筛除或重加权的去噪方法依赖启发式规则，在缺乏充分交互的冷启动场景下泛化失效。
  <br>**核心方法**：提出模型无关的冷启动去噪方法 DIF：利用用户内容偏好稳定性，检索内容相似的热门物品及其协同表示来推断冷启动样本伪标签，并按内容相似度建模置信度进行聚合；再结合相对熵与冷启动状态估计样本级标签不确定性，自适应指导伪标签修正噪声。
  <br>**为何未入 Agent 主榜**：属于冷启动物品隐式反馈去噪与伪标签修正方法，无智能体交互、记忆演化或主动决策闭环，与 Agent 无直接关联。

- **[Explaining Rankings with Hidden Group Bonuses](https://doi.org/10.1145/3770855.3818145)** — `KDD-2026 · 12p` · _National University of Singapore (NUS) · Indian Institute of Technology Bombay · Indian Institute of Technology Delhi_
  <br>**问题与动机**：现有排序解释方法大多假设决定线性效用分数的全部特征完全可见，但在招生、招聘与推荐等公平排序场景中，常存在未观测的敏感属性通过隐含群体加分影响最终排序，导致传统模型失效。
  <br>**核心方法**：形式化定义了含未知群体线性加成的排序解释问题，在理论层证明其一般情形为 NP-hard，而特征维数与群体数固定时存在多项式时间解；在算法层利用约束满足与自动推理技术，仅依据观测排序结果联合反演线性评分参数与隐含群体加分结构。
  <br>**为何未入 Agent 主榜**：属于静态排序列表的线性效用反演与隐含群体公平性解释算法，无交互式推荐或 Agent 机制，与 Agent 无直接关联。

- **[FlowTime: Towards Continuous Generative Watch Time Prediction via Flow-based Personalized Priors](https://doi.org/10.1145/3770855.3818143)** — `KDD-2026 · 12p` · _Fudan University · Shanghai University of Finance and Economics · Kuaishou (+1)_
  <br>**问题与动机**：短视频观看时长预测中，直接回归受单峰假设困扰易均值坍缩，序数与离散生成回归则存在量化误差或高延迟，且均忽视了用户习惯作为结构混杂因子导致的交互多模态异质性。
  <br>**核心方法**：从因果视角提出连续生成回归范式及 FlowTime 模型，采用单步生成变分自编码器（VAE）规避迭代去噪延迟，并设计基于归一化流的个性化先验将标准高斯先验扭曲为历史条件流形以自适应刻画多模态交互，同时开源 TimeRec 库与个性化评估指标。
  <br>**为何未入 Agent 主榜**：属于单轮短视频观看时长连续生成回归预估模型，无交互决策、工具调度或 Agent 闭环，与 Agent 无直接关联。

- **[Offline Long-Term Causal Effect Estimation with Short-Term Experimental Data for Recommendation Systems](https://doi.org/10.1145/3770855.3817735)** — `KDD-2026 · 12p` · _Zhejiang University (ZJU) · Alibaba Group_
  <br>**问题与动机**：推荐系统在线实验通常受周期与成本限制只能观测短期实验数据，难以直接评估策略对用户留存或生态健康等长期指标的因果效应，因此亟需基于短期实验数据实现可靠的离线长期因果效应估计。
  <br>**核心方法**：针对推荐场景下的长期因果推断问题，探索利用短期在线实验积累的交互观测数据与离线建模方法，建立短期代理响应与长期结果之间的因果映射或替代指标估计框架，从而在无需长时间线上实验的条件下推断推荐策略的长期因果净效应（官方索引暂缺原文摘要）。
  <br>**为何未入 Agent 主榜**：属于基于短期在线实验数据的离线长期因果效应统计估计方法，无智能体交互、决策或仿真闭环，与 Agent 无直接关联。

- **[PinEqualizer: Full Funnel Content Exploration and Debiasing System at Pinterest](https://doi.org/10.1145/3770855.3818461)** — `KDD-2026 · 10p` · _Pinterest_
  <br>**问题与动机**：工业级搜索与推荐系统中存在偏向既有热门内容的偏差效应，冷启动新内容不仅曝光匮乏、模型预测失准，大规模显式探索还常引发显著的短期体验权衡。
  <br>**核心方法**：提出覆盖搜索与推荐双场景的全漏斗内容探索与去偏系统 PinEqualizer，贯穿召回到排序全链路消减对存量内容的偏好偏差，提升跨内容类型预测精度并缓和显式探索的短期损耗；同时配套可扩展评测框架，兼顾快速短期实验与长期生态追踪。
  <br>**为何未入 Agent 主榜**：属于工业级全漏斗内容冷启动探索与流行度去偏系统，无智能体规划、对话交互或外部记忆演化，与 Agent 无直接关联。

- **[Rethinking Popularity Bias in Collaborative Filtering via Analytical Vector Decomposition](https://doi.org/10.1145/3770854.3780295)** — `KDD-2026 · 12p` · _USTC · Nanjing University of Aeronautics and Astronautics · IFlyTek_
  <br>**问题与动机**：现有方法多将协同过滤中的流行度偏差视为外部混杂因素，却未意识到它是 BPR 优化的内生几何产物：BPR 会使物品嵌入沿模长正比于交互频次的流行度方向排列，迫使用户嵌入同时承担偏好表达与流行度校准双重冲突任务。
  <br>**核心方法**：提出基于解析向量分解的通用纠偏框架 DDC，从几何根源解耦偏好与流行度：通过非对称方向更新修正嵌入几何结构，引导正交互更新沿着个性化偏好方向推进，同时推动负交互更新远离全局流行度方向，从而在源头上消除流行度偏差。
  <br>**为何未入 Agent 主榜**：属于协同过滤中基于解析向量分解的静态流行度偏差消除方法，与智能体无关

- **[The Pitfall of Scaling Up: Uncovering and Mitigating Popularity Bias Amplification in Scaling Transformer-based Recommenders](https://doi.org/10.1145/3770855.3818185)** — `KDD-2026 · 12p` · _Zhejiang University (ZJU) · USTC_
  <br>**问题与动机**：扩大 Transformer 序列推荐模型规模虽可提升整体精度，却会同步急剧放大流行度偏差、加剧马太效应与信息茧房；既有研究尚未从网络深化机理上定位该偏差放大的根源，制约了模型的可持续缩放。
  <br>**核心方法**：通过理论与实证分析揭示：随着模型深度增加，注意力聚合与前馈投影层会协同诱发预测表征的严重谱坍缩，直接放大流行度偏差。据此提出可扩展流行度正则化方法 SPRINT，显式约束注意力矩阵最大列和与前馈层参数谱范数，在抑制谱坍缩的同时兼顾长尾公平与缩放收益。
  <br>**为何未入 Agent 主榜**：属于静态 Transformer 序列推荐缩放过程中的流行度偏差分析与谱正则化去偏，无交互闭环或智能体机制，与 Agent 无直接关联。

- **[TransX: Scaling Transformer-based Recommendation via Behavioral and Serving Stream Crossings](https://doi.org/10.1145/3770855.3818497)** — `KDD-2026 · 12p` · _LinkedIn_
  <br>**问题与动机**：现有将推荐视为单一序列自回归预测的大模型范式，把长期用户行为与实时请求上下文强行混入同一 Token 流，掩盖了二者迥异的因果角色与时间尺度，推高了训练与在线推理成本。
  <br>**核心方法**：提出面向生产的编码器-解码器动作转导架构 TransX，显式解耦近线行为流编码与实时请求流建模，通过可扩展交叉注意力令下一动作解码以行为编码和实时表征为条件；并协同设计增量行为编码与每请求键值缓存的摊销推理策略，使在线延迟对行为长度不敏感。
  <br>**为何未入 Agent 主榜**：属于工业 Transformer 序列推荐的双流解耦加速架构，无语言交互、工具调度或智能体机制，与 Agent 无直接关联。

- **[AliBoostV2: CTR-Growth Balanced Boosting Framework in Billion-Scale Recommendation Platform](https://doi.org/10.1145/3774904.3792800)** — `WWW-2026 · 10p` · _Alibaba Group · Zhejiang University (ZJU) · Jinan University (+2)_
  <br>**问题与动机**：现有冷启商品流量助推策略（如 AliBoost V1）仍以短期点击率（CTR）最大化为唯一导向选择触达用户，未能刻画曝光对后续自然流量的撬动作用，制约了生态长期成长。
  <br>**核心方法**：提出平衡短期点击与长期成长的助推框架 AliBoostV2：先通过基于反事实推理的成长潜力预测模块，估算单次助推曝光所能激发的额外自然流量收益；再配合动态 CTR-成长助推策略捕捉不同时段的交互模式，精准分发给兼具即时点击意愿与长期扩散价值的用户。
  <br>**为何未入 Agent 主榜**：属于工业冷启动商品流量助推与反事实成长收益预估框架，无多轮交互、规划或智能体行为，与 Agent 无直接关联。

- **[Bridging Semantic Understanding and Popularity Bias with LLMs](https://doi.org/10.1145/3774904.3792168)** — `WWW-2026 · 10p` · _Jilin University · Dalian University of Technology · Jinan University_
  <br>**问题与动机**：现有推荐纠偏方法多将流行度偏差浅层理解为提升多样性或长尾覆盖，忽视了构成偏差因果根源的深层语义信息，从而同时限制了去偏效果与推荐精度。
  <br>**核心方法**：提出融合 LLM 语义理解的去偏框架 FairLRM，将流行度偏差解构为物品侧与用户侧两大分量，并利用结构化指令提示增强模型对全局物品分布规律与个体真实偏好的语义理解，使其从因果与语义层面识别并消解表面流行度偏差。
  <br>**为何未入 Agent 主榜**：属于静态流行度偏差的 LLM 语义解构与指令提示去偏方法，未涉及多轮交互闭环演化或智能体决策。

- **[C-HyPOD: Causal Hyperbolic Representation Learning with Prototype Orthogonal Disentanglement for Graph Out-of-Distribution Recommendation](https://doi.org/10.1145/3774904.3792553)** — `WWW-2026 · 10p` · _South China University of Technology · Beihang University · Central South University (+1)_
  <br>**问题与动机**：图推荐模型易受伪相关影响而导致分布外（OOD）泛化受挫，现有解耦方法往往依赖难以观测的隐式环境标签，且未能契合用户兴趣的层级结构特征，导致因果特征分离不彻底。
  <br>**核心方法**：提出双曲因果原型正交解耦框架 C-HyPOD：利用双曲空间天然契合层级兴趣的几何优势构建全局统一兴趣空间，学习语义可分的通用兴趣原型；随后在切空间内施加针对性正交约束，强制聚合后的因果表征与伪相关表征相互正交以彻底阻断信息泄漏。
  <br>**为何未入 Agent 主榜**：属于图推荐分布外泛化的双曲空间因果原型解耦学习，属于静态图协同过滤去偏，与 Agent 无直接关联。

- **[Learning to Alleviate Familiarity Bias in Video Recommendation](https://doi.org/10.1145/3774905.3794669)** — `WWW-2026 · Short·5p` · _Google / DeepMind_
  <br>**问题与动机**：现代视频推荐系统受历史行为偏差影响，往往过度曝光用户早已熟悉的创作者或内容，造成结构性曝光失衡，挤压新兴创作者展示空间并削弱内容多样性。
  <br>**核心方法**：提出面向精排后处理（post-ranking）阶段的轻量级模型无关框架 LAFB：结合离散与连续交互特征刻画用户对内容的熟悉度，进而估计个性化的去偏因子以动态调整原始预测评分，在重排输出中有效抑制熟悉内容的主导地位并提升推荐多样性。
  <br>**为何未入 Agent 主榜**：属于视频推荐精排后处理阶段的熟悉度去偏重排框架，属于静态曝光去偏方法，与 Agent 无直接关联。

- **[MCLMR: A Model-Agnostic Causal Learning Framework for Multi-Behavior Recommendation](https://doi.org/10.1145/3774904.3792495)** — `WWW-2026 · 12p` · [`arXiv:2603.25126`](https://arxiv.org/abs/2603.25126) · _USTC · HKUST · RMIT University (+1)_
  <br>**问题与动机**：现有多行为推荐缺乏对用户行为习惯与物品分布混杂效应的因果建模机制，既难以动态聚合异构辅助行为，也无法在存在偏差扭曲的情况下对齐不同行为间的语义表征。
  <br>**核心方法**：提出模型无关的因果学习框架 MCLMR：先构建因果图刻画混杂因素并实施因果干预以估计无偏偏好；随后利用基于混合专家（MoE）的自适应聚合模块动态融合多类辅助行为，并结合偏差感知的对比学习实现跨行为表征的去偏对齐。
  <br>**为何未入 Agent 主榜**：属于结合因果干预与混合专家的多行为推荐去偏表征模型，聚焦静态交互建模，与 Agent 无直接关联。

- **[Modeling Endogenous Logic: Causal Neuro-Symbolic Reasoning Model for Explainable Multi-Behavior Recommendation](https://doi.org/10.1145/3774904.3792419)** — `WWW-2026 · 11p` · [`arXiv:2601.21335`](https://arxiv.org/abs/2601.21335) · _Nanjing University of Science and Technology · Hefei University of Technology · Nanjing University of Finance and Economics (+2)_
  <br>**问题与动机**：现有可解释多行为推荐常依赖外部辅助信息导致泛化受限，且直接从“浏览→加购→购买”等观测行为链挖掘内生逻辑时，极易受混杂因素干扰而学到伪相关。
  <br>**核心方法**：提出因果神经符号推理模型 CNRE：先通过层级偏好传播捕捉异构跨行为依赖，再依据偏好强度建模行为链中隐含的内生逻辑规则并自适应分发至合取、析取等神经逻辑推理路径，由此生成隔离混杂效应的可解释因果中介变量以驱动推荐决策。
  <br>**为何未入 Agent 主榜**：属于静态多行为推荐中的因果神经符号逻辑规则推理模型，面向单轮可解释推荐，与 Agent 无直接关联。

- **[Quantifying User Coherence: A Unified Framework for Analyzing Recommender Systems Across Domains](https://doi.org/10.1145/3774904.3792563)** — `WWW-2026 · 12p` · _Télécom Paris · Commissariat à l'Énergie Atomique et aux Énergies Alternatives · Laboratoire d'Intégration des Systèmes et des Technologies_
  <br>**问题与动机**：推荐系统在不同用户群体上的性能差异显著，但缺乏跨领域统一的量化框架来诊断用户画像特征如何影响模型表现，难以为针对性系统优化提供指导。
  <br>**核心方法**：提出基于信息论的跨领域用户诊断分析框架，定义了刻画偏离热门程度的“平均惊奇度”与衡量交互一致性的“平均条件惊奇度”两大指标；据此建立分层评估、推荐行为对齐分析与按用户一致性分组的定向建模指导方法。
  <br>**为何未入 Agent 主榜**：属于基于信息论指标的跨域推荐系统离线诊断与用户一致性分析框架，与推荐 Agent 无直接关联。

- **[Same Last-Item Confusion Unveiled: A Unified Mitigation Framework for Graph Learning in Session-Based Recommendation](https://doi.org/10.1145/3774904.3792356)** — `WWW-2026 · 10p` · _BUPT · National University of Singapore (NUS) · Zhejiang University (ZJU) (+3)_
  <br>**问题与动机**：现有基于 GNN 的会话推荐面临两大缺陷：一是末项相同的不同会话极易产生高度相似、难以区分的会话表征，二是数据固有的流行度偏差导致热门物品被过度推荐。
  <br>**核心方法**：提出通用缓解框架 SAGE，作为即插即用模块融入各类 GNN 会话推荐模型：首先对会话图上聚合得到的会话嵌入进行归一化，随后通过双路前向传播与专门设计的负样本筛选策略构造对比学习正负样本对并计算对比损失，利用去偏与增强后的会话表征完成下一跳预测。
  <br>**为何未入 Agent 主榜**：属于基于 GNN 与对比学习的会话推荐表征去偏方法，旨在解决末项混淆与流行度偏差，与 Agent 无直接关联。

- **[A Causal Transformer Multi-Touch Attribution with Dual Debiasing and Explainable Visualization for Advertising Recommendation](https://doi.org/10.1145/3773078.3831779)** — `RecSys-2026 · Short·5p` · _Qingdao Huanghai University_
  <br>**问题与动机**：广告推荐中的多触点归因（MTA）需估计触点对转化的因果效应，但现有因果方法既难以建模长触点序列的复杂时序依赖，又未能充分消除静态用户画像与动态行为共同引发的双重混杂偏差。
  <br>**核心方法**：提出端到端因果 Transformer 归因框架 CT-MTA：通过因果掩码 Transformer 捕获触点序列的时序依赖，结合变分自编码器（VAE）与梯度反转层（GRL）缓解静动态双重混杂偏差，并设计基于混合专家（MoE）架构的反事实归因模块生成个性化、可解释的归因估计。
  <br>**为何未入 Agent 主榜**：针对广告多触点归因的因果 Transformer 与双重去偏框架，属于传统因果广告归因建模，与 Agent 无关。

- **[A Control Function Framework for Mitigating Position Bias in Learning to Rank Systems](https://doi.org/10.1145/3773078.3831824)** — `RecSys-2026 · 11p` · _University of Illinois Chicago · California Polytechnic State University_
  <br>**问题与动机**：学习排序依赖点击等隐式反馈，但排序位置越高越易获点击的位置偏差严重扭曲相关性信号，而现有纠偏方法常需显式估计倾向性得分或难以适配非线性排序模型。
  <br>**核心方法**：提出基于控制函数的两阶段去偏框架：一阶段提取排序过程外生变异的残差构建控制函数，二阶段将其嵌入点击模型直接吸收位置畸变；该机制无需显式倾向性估计且适配非线性排序模型，并配套验证集点击去偏策略以保障可靠的超参数调优。
  <br>**为何未入 Agent 主榜**：属于传统排序学习中针对隐式点击反馈位置偏差的两阶段控制函数纠偏方法，与推荐智能体无直接关联

- **[ConAlign: Conditional Alignment Framework for Balancing Biased and Unbiased Recommendation](https://doi.org/10.1145/3773078.3831873)** — `RecSys-2026 · 9p` · [`arXiv:2607.24092`](https://arxiv.org/abs/2607.24092) · _Kuaishou_
  <br>**问题与动机**：依赖小比例随机流量纠偏的现有去偏方案常顾此失彼，过度纠偏会损害有偏观测分布下的基础排序精度，且伴随高昂计算开销，难以满足工业推荐流式更新与低延迟部署要求。
  <br>**核心方法**：提出条件对齐去偏框架 ConAlign，利用少量无偏随机流量训练无偏塔并与主观测流训练的有偏塔配合，通过离散门控条件对齐机制实现选择性知识迁移而非全局强行纠偏，从而在支持流式实时适配与极低延迟的同时平衡事实推荐精度与去偏探索能力。
  <br>**为何未入 Agent 主榜**：利用小流量无偏数据做离散门控条件对齐的纠偏推荐框架，属于静态观测偏差纠正方法。

- **[Consensus vs. Dissent: Dynamic LLM Modeling of Subjective Preferences in Group Recommenders](https://doi.org/10.1145/3773078.3831775)** — `RecSys-2026 · 10p` · _Maastricht University_
  <br>**问题与动机**：群组推荐的效果高度依赖组内偏好分布，静态聚合策略难以适应少数派或联盟等不同群体结构，且传统方法无法准确刻画人类对公平性、满意度与共识的主观感知。
  <br>**核心方法**：利用包含人类调研真值与推理链的数据集微调 LLM，构建充当实时评判模型的 Judgmental Llama 与 Judgmental OLMo 来模拟人类评估；推理时先基于社会选择策略生成多个候选推荐，再结合群体结构特征动态挑选预测主观效用最高的方案。
  <br>**为何未入 Agent 主榜**：仅用微调 LLM 充当群组效用评判器以挑选静态社会选择聚合方案，无多轮交互与智能体决策闭环。

- **[DART - Drift Aware Ranking with forecasTing and uncertainty](https://doi.org/10.1145/3773078.3831908)** — `RecSys-2026 · 9p`
  <br>**问题与动机**：在线排序系统需应对物品分布与上下文相关性随时间的动态漂移，而现有的近期加权、滑动窗口或预测方法未能将漂移信号有效耦合进排序器，也难以处理漂移伴随的高数据波动性。
  <br>**核心方法**：提出漂移感知的两阶段排序架构 DART：前端预测模型对未来前瞻窗口内的物品表现进行预估，后端排序模型利用不确定性感知注意力机制，将预测置信度作为控制信号动态调节预测信息流向排序器的权重，从而在不在线更新排序模型参数的情况下稳健适应各类时间漂移。
  <br>**为何未入 Agent 主榜**：结合未来窗口预测与不确定性感知注意力的时间漂移感知两阶段排序架构，属于静态/时序排序模型。

- **[DRanker: A Transformer-Based Multi-Task Ranking Model for the Disney+ Homepage](https://doi.org/10.1145/3773078.3831875)** — `RecSys-2026 · 9p` · _Walt Disney_
  <br>**问题与动机**：在流媒体首页大规模多任务排序场景中，工业界既需要深度建模长用户交互历史并消除因果偏差，又必须在严苛的在线推理延迟与算力约束下平衡模型复杂度与工程可维护性。
  <br>**核心方法**：介绍 Disney+ 首页多任务排序模型 DRanker 的系统设计与实践：采用纯编码器（encoder-only）Transformer 架构对特征增强的用户参与历史序列进行建模，并耦合轻量级因果去偏机制与面向大规模服务的在线推理栈，系统总结了数据工程、去偏策略与精简架构在工业规模化部署中的实践取舍。
  <br>**为何未入 Agent 主榜**：面向 Disney+ 首页的编码器 Transformer 多任务排序与轻量因果去偏系统，属于工业级静态排序模型。

- **[GTP: Mitigating Popularity Bias in PLM-based Sequential Recommendation via Group-Aware Token Pruning](https://doi.org/10.1145/3773078.3831805)** — `RecSys-2026 · 10p` · _Shenzhen University · Shenzhen Technology University_
  <br>**问题与动机**：用预训练语言模型编码物品文本做序列推荐时，语义空间仍存在流行度偏差；现有词元级去偏均一对待各词元，未区分流行品与长尾品中独有词元与共享词元的异质致偏作用。
  <br>**核心方法**：基于独有词元更易放大流行度偏差的洞察，提出分组感知词元剪枝框架 GTP：将物品文本词元显式划分为流行独有、长尾独有和共享三组，再通过自适应选择网络为不同类型独有词元学习差异化保留策略，以精准剪除致偏词元并兼顾曝光公平与推荐准确度。
  <br>**为何未入 Agent 主榜**：属于 PLM 序列推荐中基于词元剪枝的静态流行度去偏方法，面向单轮物品排序，与 Agent 无直接关联

- **[How Faithful Is the Reasoning of LLM Recommenders? A Counterfactual Audit](https://doi.org/10.1145/3773078.3841294)** — `RecSys-2026 · Demo/LBR·3p` · _Microsoft_
  <br>**问题与动机**：越来越多 LLM 推荐器在输出推荐的同时附带推理理由，暗示推荐由推理决定，但学术界尚不清楚这些外显解释究竟是真正驱动决策的因果依据，还是迎合结果的事后合理化润色。
  <br>**核心方法**：提出反事实审计框架，对模型自生成的推理解释施加四类编辑（偏好翻转、他人推理替换、擦除及作为对照的同义改写），并以语义改动与同义改写的 Top-1 翻转率之差量化“忠实度缺口”，同时审计外显解释与内部思考链以甄别事后合理化现象。
  <br>**为何未入 Agent 主榜**：通过反事实编辑审计单轮 LLM 推荐器解释忠实度与事后合理化现象，不涉及多轮交互或智能体机制。

- **[Impression Share Prediction: An Offline Evaluation Task for Ranking Systems](https://doi.org/10.1145/3773078.3831809)** — `RecSys-2026 · Short·5p` · _Meta_
  <br>**问题与动机**：传统离线排序指标仅衡量预测精度，无法反映候选模型上线后如何在不同优化目标桶间重新分配曝光份额，导致离线指标提升的模型仍可能因曝光偏移而损害下游业务效用。
  <br>**核心方法**：提出“曝光份额预测”反事实离线评估任务：建立结构因果模型刻画模型打分与投放容量对曝光分配的联合决定关系，证明其反事实可识别性；基于早期交互置信信号与系统容量状态训练预测器，并设计编码器模拟近期竞价动态推演以克服新模型上线初期容量状态滞后。
  <br>**为何未入 Agent 主榜**：属于传统排序系统上线前的离线反事实曝光份额预测评估任务，不涉及智能体交互或用户模拟器闭环

- **[Inverse Theory of Mind Modeling for Content Recommendation: From Web Browsing to Dynamic Intelligent Interfaces](https://doi.org/10.1145/3773078.3831787)** — `RecSys-2026 · 11p` · _JPMorgan Chase & Co_
  <br>**问题与动机**：现有推荐将观测交互直接等同于稳定偏好，忽视了探索与比价行为，难以满足生成式界面与 XR 等动态环境对用户深层意图、展示时机与界面形态的自适应决策需求。
  <br>**核心方法**：提出逆向心智理论流水线 IToM 从行为反推内在信念：先还原包含已选与备选集合的完整决策上下文，利用 LLM 进行反事实推理生成有证据支撑的自然语言信念陈述，再通过多假设溯因推理合成为结构化用户画像，驱动跨模态动态界面交互预测。
  <br>**为何未入 Agent 主榜**：从浏览决策上下文离线反推用户信念并合成画像的静态用户理解方法，缺乏交互闭环或助手记忆读写。

- **[Mend the Measurement Gap: Latent User Preference Modeling for Short-Form Video Recommendation](https://doi.org/10.1145/3773078.3831923)** — `RecSys-2026 · 7p` · _Google / DeepMind_
  <br>**问题与动机**：短视频的观看时长与比率指标受视频时长等混杂因素严重扭曲，且同一行为可能源于喜爱、走神或被动播放，直接优化原始反馈会放大测量偏差而非提升真实体验。
  <br>**核心方法**：提出因子化潜价值模型 FLVM，将多源异构反馈视为低维因子化潜价值状态的含噪观测：模型设置一条受限基线路径专门吸收视频时长、用户倾向与会话上下文等测量混杂方差，再由路由潜路径估计纯净的偏好价值增益，并通过结构化输出头联合建模多类反馈信号。
  <br>**为何未入 Agent 主榜**：剥离视频时长等测量混杂偏置的潜价值建模方法，属于传统短视频隐式反馈纠偏排序。

- **[Personalizing Incremental Video Search with Hybrid Text and ID Embeddings](https://doi.org/10.1145/3773078.3831896)** — `RecSys-2026 · 9p` · _Apple_
  <br>**问题与动机**：视频增量搜索要求在用户每敲击一个字符（如仅 1–3 字符前缀）时即时排序，此时查询意图高度欠指定，纯文本匹配难以在海量同前缀片名中分辨用户真正的个性化观看诉求。
  <br>**核心方法**：提出融合语义与协同双路表示的个性化搜索排序系统：分别利用共交互三元组对比学习微调多语言文本嵌入模型，并基于交互正样本训练 ID 协同嵌入模型；线上服务时由近期观影历史构建用户向量，将双路用户—物品余弦相似度特征注入成对 XGBoost 排序器实时重排。
  <br>**为何未入 Agent 主榜**：融合多语言文本与协同 ID 嵌入的 XGBoost 增量搜索重排系统，属于传统实时检索排序。

- **[Position Bias Undermines Preference Consistency in Listwise LLM-Based Reranking](https://doi.org/10.1145/3773078.3831801)** — `RecSys-2026 · Short·5p` · _RMIT University_
  <br>**问题与动机**：推荐候选本质上是无序集合，但采用自回归解码的 LLM 列表重排器受位置偏差影响，输入序列中候选的任意排列会改变其输出打分、成对偏好与最终排序，削弱模型可靠性。
  <br>**核心方法**：构建针对列表重排位置偏差的三层一致性评估框架，将等价排列下的重排输出视为诱导偏好系统：从成对偏好不稳定性、全局偏好结构不一致性与列表输出一致性三个粒度量化顺序敏感度，并在多模型、多列表长度下检验其与相关性效果及曝光偏差间的分离现象。
  <br>**为何未入 Agent 主榜**：属于单轮列表式 LLM 重排器的输入排列位置偏差与偏好一致性评估研究，无多轮交互或智能体规划闭环

- **[Probabilistic Residual Learning for Online Recommendations](https://doi.org/10.1145/3773078.3831754)** — `RecSys-2026 · 9p` · _Rutgers University · Meta · University of Copenhagen_
  <br>**问题与动机**：现代深度推荐系统依赖稠密编码器学习用户与物品表征，模型呈黑盒特性且结构复杂，一旦上线便难以在不推翻原有主干的前提下系统性地诊断误差并实现有针对性的精度增强。
  <br>**核心方法**：提出即插即用的因果贝叶斯残差学习模型 PRL，专门对真实标签与基座推荐模型预测值之间的残差进行建模：先对用户进行概率分群以开展局部残差修正，同时显式建模影响用户与物品表征的域级混杂因子，最后通过 do 演算聚合不同分群的残差预测。
  <br>**为何未入 Agent 主榜**：对在线推荐黑盒预测值做概率分群与因果残差修正的后处理模块，与多轮智能体无直接关联。

- **[RankGraph-2: Lifecycle Co-Design for Billion-Node Graph Learning in Recommendation](https://doi.org/10.1145/3773078.3831843)** — `RecSys-2026 · 10p` · _Meta_
  <br>**问题与动机**：十亿节点规模的图检索涉及构图、表征学习与实时服务三大强耦合环节，但现有工作往往孤立优化各阶段，导致构图更新慢、线上图查询基础设施昂贵以及训练服务目标脱节。
  <br>**核心方法**：提出图检索全生命周期协同框架 RankGraph-2：围绕实时服务需免在线 KNN 的约束，在训练中联合优化残差量化聚类索引；同时在构图阶段执行流行度去偏子采样压缩边规模并借个性化 PageRank 预计算多跳邻域以支持小时级刷新，用静态自包含数据免除线上图计算设施。
  <br>**为何未入 Agent 主榜**：属于十亿节点规模图检索的构图、表征与静态索引服务全生命周期协同框架，属于传统图推荐，与 Agent 无关

- **[Residual Dominance as a Structural Account of Last-Item Reliance in Causal Self-Attention Recommenders](https://doi.org/10.1145/3773078.3831798)** — `RecSys-2026 · 10p` · [`arXiv:2608.14021`](https://arxiv.org/abs/2608.14021) · _Hokkaido University_
  <br>**问题与动机**：基于因果自注意力的序列推荐模型在推理时常过度依赖末位交互物品，但该行为究竟如何在注意力模块的内部表征结构中产生与体现，尚缺乏机理解释。
  <br>**核心方法**：结合预测期诊断与完整注意力块的范数分析，发现残差连接会使全块表征剧烈偏向同位置贡献，形成导致末位依赖的“残差主导”现象；进一步以推理期残差缩放作为受控干预，调节残差强度以揭示上下文混合与末位依赖的单调权衡及被抑制的非末位有效预测。
  <br>**为何未入 Agent 主榜**：属于因果自注意力序列推荐的内部表征机理解释工作，聚焦静态序列末位依赖问题，与 Agent 无关

- **[Reward Optimizing Recommender Systems](https://doi.org/10.1145/3773078.3831747)** — `RecSys-2026 · Demo/LBR·3p` · _Criteo_
  <br>**问题与动机**：尽管推荐系统早已确立“以线上 A/B 业务指标为衡量标准”的目标定义，但工业界长期以来仍靠协同过滤、点击模型、排序学习与强化学习等技术临时拼凑，缺乏面向长期奖励优化的统一理论指导。
  <br>**核心方法**：本教程从第一性原理出发重构长期奖励优化问题，系统剖析贝叶斯推断、因果推断与强化学习等理论框架如何与协同过滤、离策略估计、点击模型及生成式 AI 等工业技术相贯通，并探讨生成式 AI 新进展能否真正开启端到端的奖励优化推荐范式。
  <br>**为何未入 Agent 主榜**：属于会议 Tutorial 讲义提纲（3–4 页非研究论文），已按规范移出正式论文主榜。

- **[Stabilizing Stability and Plasticity in Graph-based Continual Recommender System](https://doi.org/10.1145/3773078.3831837)** — `RecSys-2026 · 10p` · _Jilin University · Hong Kong Polytechnic University (PolyU) · Curtin University_
  <br>**问题与动机**：面对持续演化的交互图与分布外偏移，现有图持续学习方法偏重保留旧知识而忽略图结构特性，引发消息传递致过度稳定、提升可塑性损伤旧表现以及拓扑演化削弱表征稳定性三大矛盾。
  <br>**核心方法**：提出基于图提示的持续学习框架 SSPRec：冻结预训练图骨干网络，利用轻量级上下文提示与时间提示增强演化图切片中的旧表征稳定性；设计前瞻知识引导的对比学习目标提升对新交互的可塑性；并构建偏好漂移感知机制在用户粒度上自适应平衡稳定性与可塑性。
  <br>**为何未入 Agent 主榜**：面向演化交互图的图提示持续学习框架，聚焦传统图协同过滤的稳定性与可塑性平衡，与 Agent 无关。

- **[TRACE: Targeted Ranking-Aware Counterfactual Explanation for Sequential Recommendation](https://doi.org/10.1145/3773078.3831796)** — `RecSys-2026 · 10p` · _Gyeongsang National University_
  <br>**问题与动机**：序列推荐的排序约束反事实解释需在有限查询下决定修改位置与替换物品，现有遗传算法方案未提前结构化搜索空间，仅靠随机变异搜索导致查询开销巨大与编辑代价过高。
  <br>**核心方法**：提出无需训练且仅访问嵌入的反事实解释框架 TRACE，将搜索拆解为三阶段：先由影响力引导筛选最关键的历史编辑位置，再结合序列合理性检索候选替换物品，最后利用真实排序间隔执行束剪枝，在结构化压缩搜索空间的同时实现目标推入或挤出。
  <br>**为何未入 Agent 主榜**：针对静态序列推荐的事后排序反事实解释搜索方法，仅修改历史序列输入而无多轮交互或智能体闭环。

- **[TSMOO: Solving Multi-Objective Experimentation with Constrained Thompson Sampling](https://doi.org/10.1145/3773078.3831812)** — `RecSys-2026 · 9p` · _Amazon_
  <br>**问题与动机**：基于 Bandit 的自适应实验虽能突破传统 A/B 测试的并发上限，但单指标 Thompson Sampling 无法支持多上线约束，而淘汰式多目标方法又存在过早误删潜力策略的风险。
  <br>**核心方法**：提出约束多目标汤普森采样方法 TSMOO，基于随机约束最优臂识别框架，在每步流量分配中估计多约束可行性并全程保留全部策略进行持续探索；同时引入增量（uplift）建模消除实验组与对照组共享的时变效应并满足高斯假设。
  <br>**为何未入 Agent 主榜**：提出约束多目标 Thompson Sampling 算法以优化在线 A/B 自适应实验流量分配，属于在线 Bandit 实验方法。

- **[Towards welfare-oriented recommendations in activity-travel behavior](https://doi.org/10.1145/3773078.3831788)** — `RecSys-2026 · 10p` · _University of Houston · NYU_
  <br>**问题与动机**：主流推荐系统多依启发式相关性排序而忽略用户真实福利；在出行活动场景中用户需承担不可逆的时间与精力成本，常规推荐极易使用户净收益低于自选或就近方案。
  <br>**核心方法**：提出以体验收益减出行成本定义净效用的福利导向框架，形式化两项决策准则：仅当非负净效用概率达标时推荐（PUP），以及将相对最优自选方案的预期遗憾压至容忍阈值内（RM）；同时构建含出行成本、拥堵与反馈闭环的多智能体空间仿真器开展受控反事实评估。
  <br>**为何未入 Agent 主榜**：属于出行场景静态净效用福利推荐准则，其空间多智能体仿真仅模拟交通拥堵评估决策规则，并非交互推荐 Agent

- **[Transformer-based Sequential Recommender Systems](https://doi.org/10.1145/3773078.3831855)** — `RecSys-2026 · Demo/LBR·2p`
  <br>**问题与动机**：Transformer 已成为序列推荐的基石，但学界与业界常将其视作僵化的工程配方或零散架构的堆砌，缺乏从时序本质出发的统一视角及对各类架构权衡的系统理解。
  <br>**核心方法**：本教程以“何为非序列推荐”为切入点构建统一框架：第一部分以 SASRec 为基准讲解物品嵌入、因果自注意力与位置编码；第二部分对比因果与掩码（BERT4Rec）建模，探讨借助量化与 Semantic ID 扩展词表及融合内容表征的权衡，并配以实时交互演练平台。
  <br>**为何未入 Agent 主榜**：属于会议 Tutorial 讲义提纲（3–4 页非研究论文），已按规范移出正式论文主榜。

- **[Unbiased Recommender Systems with Implicit Feedback](https://doi.org/10.1145/3773078.3831945)** — `RecSys-2026 · 7p` · [`arXiv:2608.16704`](https://arxiv.org/abs/2608.16704) · _University of Illinois Chicago_
  <br>**问题与动机**：依赖点击等隐式反馈训练推荐模型时，交互数据天然受位置偏差与流行度偏差污染，直接拟合会将曝光倾斜误作真实偏好，导致长尾相关物品被持续埋没。
  <br>**核心方法**：针对两类核心偏差展开系统性去偏研究：在排序学习（LTR）场景中消除高排位带来的位置偏差，在协同过滤与基于图神经网络的社交推荐场景中缓解流行度偏差；通过设计克服现有纠偏局限的去偏机制，从观测交互中还原真实用户偏好。
  <br>**为何未入 Agent 主榜**：属于隐式反馈下的静态位置偏差与流行度去偏方法，面向 LTR 与图协同过滤，无多轮交互或智能体组件

- **[ALM-MTA: Front-Door Causal Multi-Touch Attribution Method for Creator-Ecosystem Optimization](https://openreview.net/forum?id=3r68a6GOpg)** — `ICLR-2026` · [`arXiv:2605.08881`](https://arxiv.org/abs/2605.08881) · _Beijing Dajia Internet Information Technology Co., Ltd. · University of Auckland · JD.com (+2)_
  <br>**问题与动机**：社交平台“消费驱动生产”的创作者生态激励高度依赖多触点归因，但大规模推荐中精准因果标签缺失与未观测混杂因素并存，使仅依靠后门调整的归因方法难以生效。
  <br>**核心方法**：提出对抗学习中介变量前门归因框架 ALM-MTA：通过蒸馏结果信息的对抗中介代理强化因果路径并消除捷径泄漏；在高匹配消费-投稿对上引入对比学习以约束前门边缘化，保障大干预空间的正值性；并结合非个性化分桶协议在非随机日志上评估分组因果增益。
  <br>**为何未入 Agent 主榜**：属于创作者生态优化中的静态前门因果多触点归因模型，无多轮交互闭环或智能体架构，与 Agent 无关。

- **[Causal Representation Learning for Generalisable Recommendation](https://openreview.net/forum?id=ub2HuIm8hN)** — `NeurIPS-2026` · [`arXiv:2605.27043`](https://arxiv.org/abs/2605.27043) · _University of Warwick · Spotify · University of Tartu (+1)_
  <br>**问题与动机**：推荐日志受线上策略、用户历史与平台过滤混杂影响，导致训练分布与线上服务时的候选分布存在显著偏移，不仅削弱模型分布外泛化能力，也使离线评估难以反映线上表现。
  <br>**核心方法**：基于因果表征学习提出信息论解耦准则，证明其最优解可从表征中剥离混杂驱动的非因果信息，并推导出仅凭观测日志即可优化的变分下界；该方法聚焦分布偏移下的泛化而非完整识别全部隐变量，且不增加推理开销即可直接赋能常规有监督推荐模型。
  <br>**为何未入 Agent 主榜**：属于面向静态观测日志分布偏移的因果表征解耦学习，无多轮交互闭环演化或智能体决策机制，与 Agent 无关。

- **[Towards Pareto Optimality in Popularity Debiasing for Generative Recommender Systems](https://openreview.net/forum?id=xfHw2Qn1GR)** — `NeurIPS-2026` · _Hong Kong Polytechnic University (PolyU) · Central South University · National Super Computing Center in Tianjin (+3)_
  <br>**问题与动机**：生成式推荐虽展现了端到端优势，但仍深陷流行度偏差困扰；现有研究仅将传统去偏方法简单迁移至生成框架，收效微弱且尚未从根源剖析其产生偏差的内在机理。
  <br>**核心方法**：理论剖析揭示生成式推荐流行度偏差源于词元级优化缺陷与语义索引分词无差别性的叠加，据此提出 Ghost 框架：在优化侧设计非对称非似然目标抑制热门词元过拟合，在表征侧提出基于骨架的词元化方案打破无差别编码，从而在公平性与推荐效用间寻求帕累托最优。
  <br>**为何未入 Agent 主榜**：属于静态生成式推荐中的流行度偏差优化目标与骨架词元化改进，属于静态去偏范畴，与 Agent 无关。

- **[Learning Predictive Event States for Sequential Modeling and Recommendation](https://openreview.net/forum?id=QNX4J9JiS5)** — 🔥 **3.33** (`3;3;4`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：传统序列推荐依赖因果下一 token 预测（NTP）训练模型，但单纯的下一交互目标无法显式规定每个因果状态应当编码并可访问哪些事件级或未来上下文信息。
  <br>**核心方法**：提出事件状态预测（ESP）框架，在保留 NTP 推理路径的同时引入事件内与事件间两类预测目标：分别由观测前缀预测所属事件摘要、由事件结束池化状态预测下一事件，并借助指数移动平均编码器构造历史条件目标进行单正例对比监督。
  <br>**为何未入 Agent 主榜**：属于序列推荐的因果事件状态对比预训练表征方法，仍为单轮下一物品预测，与 Agent 交互或决策无直接关系

- **[Improving Shapley Data Valuation for Recommendation Systems by Debiasing Popularity](https://openreview.net/forum?id=gohXxOLjub)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：隐式反馈推荐日志受曝光非随机缺失（MNAR）影响，使朴素 Shapley 数据估值将高曝光误判为高相关性，导致价值归因向热门物品倾斜甚至颠倒长尾与热门物品的价值排序。
  <br>**核心方法**：提出去偏 Shapley 估值框架 SHADE：先在数据点层面引入基于逆倾向或双重稳健估计的曝光去偏校正，消除日志策略造成的流行度偏差，再代入闭式 KNN-Shapley 递归求解合作博弈价值，从而为低曝光乃至未曝光物品恢复合理的数据估值。
  <br>**为何未入 Agent 主榜**：属于隐式反馈推荐的曝光去偏 Shapley 数据估值方法，解决静态日志收益归因问题，与 Agent 无直接关系

- **[LIFT: A Lifecycle-aware Interaction Factorization Transformer for Unified Retrieval and Ranking](https://openreview.net/forum?id=wZ1H37pwNV)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：级联推荐系统中的召回与排序阶段共享同一用户历史，但两阶段在单次交互中所能观测到的上下文信息与建模粒度截然不同，传统方法难以兼顾表征共享与阶段信息隔离。
  <br>**核心方法**：提出生命周期感知交互分解 Transformer（LIFT），将每次交互按因果顺序拆分为请求、物品、上下文和动作四个状态序列；结合角色条件注意力与轻量级 Pre-LN 偏置建模统一序列，使召回端读取请求状态、排序端读取上下文状态，实现统一序列建模下的阶段解耦。
  <br>**为何未入 Agent 主榜**：属于级联推荐统一召回与排序的交互分解 Transformer 架构改进，聚焦工业静态表征解耦，与 Agent 无关

- **[Debiasing Message Passing to Mitigate Popularity Bias in GNN-based Collaborative Filtering](https://openreview.net/forum?id=xwPfiYH3I5)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：GNN 协同过滤在交互图上进行高阶消息传递时，倾斜的交互分布会被反复聚合放大而压制长尾物品；现有重加权或因果去偏未直接作用于聚合过程，而已有聚合内加权多依赖静态启发式或不稳定嵌入估计。
  <br>**核心方法**：提出在消息传递阶段直接抑制流行度放大的框架 DPAA：一方面基于表征感知的流行度信号分配交互级权重，并通过预训练嵌入向演化嵌入的平滑过渡稳定训练；另一方面引入层级加权机制放大高阶邻域传播，发掘长尾及低曝光物品的远距离交互信号。
  <br>**为何未入 Agent 主榜**：属于基于 GNN 协同过滤的静态流行度去偏方法，不涉及大模型智能体、多轮交互或自主决策机制，与 Agent 无直接关联。

- **[Taming Continuous Location Tokens for Generalized Next Point-of-Interest Recommendation](https://openreview.net/forum?id=cFDtBxImIs)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：现有下一兴趣点（POI）推荐方法多为每个地点分配离散独立嵌入，割裂了地理空间邻近关联，导致模型无法将学到的访问规律泛化迁移至训练阶段未见过的周边新地点。
  <br>**核心方法**：提出融合连续空间表征的序列推荐框架：先利用随机傅里叶特征（RFF）将经纬度坐标编码为连续位置 token，再由因果 Transformer 根据历史签到序列直接预测连续位置表征，同时通过调节 RFF 频率带宽权衡平滑空间先验与精细坐标记忆。
  <br>**为何未入 Agent 主榜**：属于基于连续地理坐标表征的静态序列下一兴趣点推荐，无多轮交互、工具调用或智能体闭环，与 Agent 无直接关联。

- **[Understanding and Mitigating Bias in MLLM-based Recommender Systems](https://openreview.net/forum?id=WHHqkNG8Yn)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：多模态大语言模型（MLLM）正被广泛用作推荐基座，但其中潜藏偏见的来源尚不明确，如何在不付出高昂全量重训练代价的前提下精准定位偏见成因并加以消除是亟待解决的难题。
  <br>**核心方法**：提出基于因果概念效应的偏见溯源与消除框架 TRACE：先构建“训练样本—模态特定概念—推荐结果”三层因果中介链影响模型，将结果偏见归因至个体训练样本；再据此沿识别出的偏见方向部署偏见样本抑制、纠偏对增强及二者融合的高效参数更新算子。
  <br>**为何未入 Agent 主榜**：属于面向多模态大模型推荐的训练样本因果偏见溯源与静态纠偏方法，不涉及多轮交互闭环或智能体专属安全机制，与 Agent 无直接关联。

<a id="t6"></a>
### 📊 用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks（24 篇）

> 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。

- **[A Standardized Re-evaluation of Conversational Recommender Systems on the ReDial Dataset](https://doi.org/10.1145/3805712.3808573)** — `SIGIR-2026 · 9p` · [`arXiv:2605.13053`](https://arxiv.org/abs/2605.13053) · _University of Stavanger_
  <br>**问题与动机**：ReDial 是对话推荐领域最常用的基准数据集，但各研究在数据预处理、真实物品定义、LLM 底座选择及外部数据使用上的差异，使跨方法性能难以公平比较且真实对话效用被掩盖。
  <br>**核心方法**：在统一标准化条件下对三类架构共七种主流对话推荐方法开展可复现与可重复性重估：严格对齐数据预处理与目标定义以剥离 LLM 骨干容量与外部数据等混淆因素，区分新颖性评测与“重复捷径”效应，并引入以用户为中心的效用指标替代单一召回率进行诊断分析。
  <br>**为何未入 Agent 主榜**：属于针对静态对话数据集 ReDial 的传统 CRS 复现与离线重估研究，未构建交互式 Agent、模拟器或主动决策策略。

- **[Bridging LLM Embeddings and VAE Parameters for Disentangled Recommendation](https://doi.org/10.1145/3805712.3809537)** — `SIGIR-2026 · 11p` · _SMU_
  <br>**问题与动机**：基于 VAE 的解耦推荐仅依赖交互数据，缺乏外部语义知识来有效划分潜在兴趣；而现有结合 LLM 的方法多聚焦单兴趣或只在表征空间浅层对齐，未能从根本上重塑 VAE 多兴趣潜空间。
  <br>**核心方法**：提出将整合位点从表征空间前移至模型参数空间：利用超网络以 LLM 提取的用户文本偏好嵌入为条件，直接生成解耦 VAE 中主导兴趣发现的网络参数，在保留多兴趣解耦能力的同时注入结构化的 LLM 语义先验。
  <br>**为何未入 Agent 主榜**：属于单轮解耦 VAE 推荐中的 LLM 语义超网络参数生成方法，无多轮交互或智能体决策机制

- **[CATS: Cluster-Aware Thompson Sampling for Negative Mining in Sequential Recommendation](https://doi.org/10.1145/3805712.3809539)** — `SIGIR-2026 · 10p` · _University of Pisa · Istituto Nazionale di Geofisica e Vulcanologia · Sapienza University of Rome_
  <br>**问题与动机**：序列推荐的常规负采样策略存在明显缺陷：均匀或流行度采样信息量不足或引入流行度偏差，硬负样本挖掘则易混入假负样本损害训练，且现有方法较少利用物品潜空间结构缓解假负样本问题。
  <br>**核心方法**：提出聚类感知汤普森采样方法 CATS，基于“假负样本常位于正样本同簇、真实硬负样本多在邻近簇”的洞察，利用无监督物品聚类结合多臂老虎机机制，自适应从同簇、邻近簇及全局空间采样，并随训练衰减同簇采样概率以抑制假负样本累积。
  <br>**为何未入 Agent 主榜**：属于传统序列推荐中的聚类感知汤普森采样负样本挖掘策略，与 LLM 智能体无关

- **[Conv-FinRe: A Conversational and Longitudinal Benchmark for Utility-Grounded Financial Recommendation](https://doi.org/10.1145/3805712.3808658)** — `SIGIR-2026 · 8p` · _Georgia Institute of Technology · Columbia University · California State University, Monterey Bay (+4)_
  <br>**问题与动机**：现有推荐基准多以拟合用户观测行为作为唯一标准，但在金融投顾中用户决策常受波动影响而短视含噪，仅比对历史选择会混淆行为模仿与长期决策质量。
  <br>**核心方法**：构建对话式纵向股票推荐基准 Conv-FinRe，融合真实行情、人类决策轨迹与受控投顾对话，要求模型结合风险访谈与分步上下文输出投资排序；其核心设立了区分“描述性行为”与“风险效用规范”的多视角参考标准，用于诊断模型是否具备理性决策能力而非盲从短期噪声。
  <br>**为何未入 Agent 主榜**：属于基于固定对话与历史轨迹的静态金融排序评测基准，无用户模拟器、主动追问策略或多轮 Agent 闭环。

- **[FAVE: Flow-based Average Velocity Establishment for Sequential Recommendation](https://doi.org/10.1145/3805712.3809653)** — `SIGIR-2026 · 11p` · _UESTC_
  <br>**问题与动机**：现有流式生成推荐虽优于扩散模型，但仍遵循“从噪声到数据”范式，导致先验与目标失配而轨迹冗长，且多步迭代求解在确定性偏好转移上造成大量线性计算冗余。
  <br>**核心方法**：提出一步生成流式推荐框架 FAVE：一阶段通过历史端与目标端双端对齐建立稳定偏好空间；二阶段以历史掩码嵌入作语义锚点先验替代无信息噪声起点，并借助平均速度学习与基于 JVP 的轨迹平直一致性约束将多步采样压缩为单步位移生成。
  <br>**为何未入 Agent 主榜**：属于基于流匹配平均速度的单步序列推荐生成模型，属于静态序列推荐，与 Agent 无直接关联。

- **[From Top-1 to Top-K: A Reproducibility Study and Benchmarking of Counterfactual Explanations for Recommender Systems](https://doi.org/10.1145/3805712.3808574)** — `SIGIR-2026 · 11p` · [`arXiv:2604.19663`](https://arxiv.org/abs/2604.19663) · _VNU University of Engineering and Technology · Delft University of Technology_
  <br>**问题与动机**：推荐系统反事实解释方法虽多，但现有研究在数据集、推荐器、指标及解释格式上评估协议高度异构，且多局限于单项预测，严重阻碍了方法的可复现性与公平对比。
  <br>**核心方法**：面向 11 种原生与图神经网络反事实解释器构建统一基准与复现框架，从解释格式（隐式/显式）、评估粒度（单项/Top-K 列表）及扰动范围（交互向量/交互图）三个维度系统评测有效性、稀疏性与计算复杂度。
  <br>**为何未入 Agent 主榜**：属于传统及 GNN 推荐反事实解释的静态基准与复现研究，不涉及多轮交互式解释或智能体闭环

- **[PGSF: Profile-Guided Semantic Fusion for Decoupled Industrial Pre-Ranking](https://doi.org/10.1145/3805712.3808480)** — `SIGIR-2026 · Short·5p` · _Alibaba Group_
  <br>**问题与动机**：工业粗排普遍采用双塔解耦结构以保障线上效率，但塔间解耦机制天然限制了用户侧与目标物品之间细粒度的语义交互，制约了粗排打分的表征精度。
  <br>**核心方法**：提出即插即用的画像引导语义融合框架 PGSF，在保留推理解耦的同时于训练期注入目标物品引导：通过画像-物品语义对齐模块生成引导查询、借助 RQ-VAE 离散语义空间建模多元兴趣，并经多级自适应融合模块分层检索目标感知兴趣与主干表征联合优化。
  <br>**为何未入 Agent 主榜**：属于工业粗排双塔架构的画像引导语义融合优化，纯传统排序表征改进，与推荐 Agent 无关

- **[Think, But Don't Tell: Implicit Reasoning for LLM-based Sequential Recommendation via Multi-Teacher Distillation](https://doi.org/10.1145/3805712.3809758)** — `SIGIR-2026 · 11p` · _Peking University (PKU) · Xi’an Jiaotong-Liverpool University_
  <br>**问题与动机**：将 LLM 的显式思维链推理引入序列推荐虽能深化偏好理解，但在真实系统中面临两难：高保真推理依赖大模型规模而受限于线上资源，且自回归生成推理文本会带来过高推理延迟。
  <br>**核心方法**：提出多教师蒸馏隐式推理框架 IRMD：首先利用多教师思维链合成与双约束拒绝采样模块生成高质量且多样的推理路径；随后通过退火调度推理蒸馏策略，逐步引导轻量级学生小语言模型从模仿显式推理过渡到直接执行隐式推理，兼顾精度与推理效率。
  <br>**为何未入 Agent 主榜**：属于单轮序列推荐的 LLM 隐式 CoT 推理蒸馏方法，无多轮交互、工具调用或智能体决策机制

- **[Unifying Search and Recommendation in LLMs via Gradient Multi-Subspace Tuning](https://doi.org/10.1145/3805712.3809719)** — `SIGIR-2026 · 12p` · _Leiden University · Helmholtz Center for Information Security_
  <br>**问题与动机**：在 `LLM` 中以参数高效微调统一搜索与推荐面临双重挑战：跨任务目标差异导致梯度更新冲突，且微调数据过拟合会侵蚀通用域知识，削弱意图推理能力。
  <br>**核心方法**：提出梯度多子空间微调框架 GEMS：通过多子空间分解将任务共享信号与搜推专属信号解耦至互补的低秩子空间以消解梯度干扰；同时利用零空间投影将参数更新严格约束在与通用知识空间正交的子空间内，从而在统一搜推的同时保留通用推理能力。
  <br>**为何未入 Agent 主榜**：属于大模型统一搜索与推荐排序的梯度多子空间微调方法，无智能体交互或工具路由，与 Agent 无直接关联。

- **[Verifiable User Simulation for Search and Recommendation Systems](https://doi.org/10.1145/3805712.3808645)** — `SIGIR-2026 · Short·4p` · [`arXiv:2606.14474`](https://arxiv.org/abs/2606.14474) · _RMIT University_
  <br>**问题与动机**：基于 LLM 的 User Simulator 虽广泛用于评估搜推与检索增强系统，但过程往往不透明，难以验证决策是否忠实于设定画像，且易因用户背景特征诱发偏见与歧视。
  <br>**核心方法**：该教程提出将 User Simulator 视为可验证工程制品的七组件设计与审计框架，涵盖结构化画像、任务契约、人机对比执行、可审计轨迹、画像对齐验证、结构化反馈及画像契约迭代优化闭环，并结合搜推实操检查保真度、可信度与群体偏见。
  <br>**为何未入 Agent 主榜**：属于会议 Tutorial 讲义提纲（3–4 页非研究论文），已按规范移出正式论文主榜。

- **[LLM-as-a-Judge for Reliable and Explainable Offline Evaluation in Top-K Recommendation](https://doi.org/10.1145/3770855.3818169)** — `KDD-2026 · 11p` · _City University of Hong Kong (CityU) · Shanghai Jiao Tong University (SJTU) · Xiamen University_
  <br>**问题与动机**：传统离线 Top-K 评测将受曝光偏差影响且不完整的留存交互视为真实偏好代理，并强行与推荐结果做刚性 ID 匹配，导致评测失真；同时单纯的数值指标黑盒化严重，无法解释命中或失误原因。
  <br>**核心方法**：提出可靠且可解释的离线评测框架 LLM-as-a-Judge。首先依据用户文本行为构建语义偏好代理，替代稀疏有偏的留存 ID 以支持语义空间中的柔性匹配；其次要求 LLM 裁判执行“先推理解释、后打分”流程输出逐项判断与依据，最后将得分聚合为全局 Top-K 指标。
  <br>**为何未入 Agent 主榜**：属于面向静态 Top-K 推荐的离线 LLM-as-a-Judge 评测指标构建，不涉及多轮交互仿真或智能体评测，与 Agent 无直接关联。

- **[SBFRec: Semantic-Behavioral Fusion with Trajectory Smoothing for Generative Sequential Recommendation](https://doi.org/10.1145/3770855.3818193)** — `KDD-2026 · 11p` · _National University of Singapore (NUS) · Tsinghua University · Chongqing University_
  <br>**问题与动机**：基于扩散或流匹配的生成式序列推荐在历史信号稀疏时表现脆弱，语义增强或路由也常不可靠；同时常规生成目标与 Top-K 排序需求失配，在长尾稀疏数据下极易加剧流行度偏差。
  <br>**核心方法**：提出流匹配推荐框架 SBFRec：以堆叠双分支编码器整合双向 RG-LRU 行为转移分支与稀疏 MoE 语义先验分支并经门控融合，再通过流行度感知自适应融合（PAAF）按序列流行度动态权衡信号来源；最终以融合表征条件化流匹配解码器，并结合防分支坍缩正则的多任务目标优化。
  <br>**为何未入 Agent 主榜**：属于基于流匹配的生成式序列推荐模型，用于单轮下一物品预测，无智能体交互或决策闭环，与 Agent 无直接关联。

- **[The Best of Both Worlds: Harmonizing Semantic and Hash IDs for Sequential Recommendation](https://doi.org/10.1145/3770855.3818490)** — `KDD-2026 · 12p` · _City University of Hong Kong (CityU) · Xiaohongshu · Xi'an Jiaotong University (XJTU) (+2)_
  <br>**问题与动机**：传统序列推荐采用唯一哈希 ID（HID）易在长尾稀疏物品上失效；而依赖量化码本的 Semantic ID（SID）虽支持共享，却因牺牲标识唯一性引发“协同压倒”现象，在头部与长尾物品表现间产生权衡困境。
  <br>**核心方法**：提出融合语义 ID 与哈希 ID 的双分支框架 H2Rec。两条分支分别并行建模 SID 的多粒度语义信息与 HID 的唯一协同身份标识；同时设计双层对齐策略在表征与语义层面桥接两类标识的知识迁移，兼顾头部精度与长尾泛化。
  <br>**为何未入 Agent 主榜**：属于融合语义 ID 与哈希 ID 的静态序列推荐表征对齐方法，无智能体交互、规划或记忆机制，与 Agent 无直接关联。

- **[UniGCRec: Unified User-Item Quantization for Generative Cross-Domain Recommendation](https://doi.org/10.1145/3770855.3818132)** — `KDD-2026 · 10p` · _Fudan University · Microsoft_
  <br>**问题与动机**：生成式跨域序列推荐虽借 Semantic ID 摆脱了原始 ID 重叠依赖，但只离散化物品而隐式编码用户，造成用户-物品不对称，且因缺少显式离散用户锚点而难以在低重叠下选择性迁移源域有效偏好。
  <br>**核心方法**：提出 UniGCRec 框架，先基于多域历史构建用户画像，再将用户与物品对称量化至融合语义和协同信号的同一离散 CSC-ID 空间以消除不对称并提供显式用户锚点；生成时以用户 CSC-ID 为前缀并结合目标域历史 CSC-ID 预测下一物品，同时用 Trie 约束解码确保目标域生成合法。
  <br>**为何未入 Agent 主榜**：属于单轮生成式跨域序列推荐的用户-物品联合量化码本与约束解码方法，无智能体交互或工具闭环。

- **[LLM-augmented Hybrid Recommendation System for Structured Classification of Customs Commodity Descriptions](https://doi.org/10.1145/3774905.3795719)** — `WWW-2026 · 8p` · _Bauman Moscow State Technical University_
  <br>**问题与动机**：非结构化海关报关商品描述文本冗长杂乱，传统分类与辅助决策系统难以从中精准抽取出结构化信息并支撑海关官员开展合规判别。
  <br>**核心方法**：采用低秩微调（LoRA）将稀疏混合专家架构（Mixtral-8×7B）适配至最长 32k token 的海关文本以抽取结构化字段，再结合确定性后处理与基于规则的校验保证 JSON 格式与合规性，最终接入交互式推荐系统辅助人工分类决策。
  <br>**为何未入 Agent 主榜**：属于基于 LLM 结构化信息抽取与规则校验的商品分类辅助推荐流水线，无智能体规划、工具调度或多轮交互闭环

- **[Modeling Cascaded Delay Feedback for Online Net Conversion Rate Prediction: Benchmark, Insights and Solutions](https://doi.org/10.1145/3774904.3792327)** — `WWW-2026 · 12p` · _Xiamen University · Alibaba Group_
  <br>**问题与动机**：净转化率（NetCVR）涉及“点击→转化”与“转化→退款”两个效应相反的级联延迟反馈，现有单阶段 CVR 延迟方法无法直接适用，且社区长期缺乏支持在线持续训练的开源数据集与方案。
  <br>**核心方法**：发布首个面向在线持续 NetCVR 预测的大规模开源基准数据集 CASCADE；基于从中提炼的时序规律、级联建模优势及延迟时长相关性等洞察，提出在线连续预测方法 TESLA，融合 CVR 与退款率（RFR）级联结构、分阶段延迟去偏与延迟时长感知排序损失。
  <br>**为何未入 Agent 主榜**：属于在线持续净转化率与退款率预测的级联延迟反馈建模与基准，与 LLM Agent 无直接关联。

- **[RAIE:Region-Aware Incremental Preference Editing with LoRA for LLM-based Recommendation](https://doi.org/10.1145/3774904.3792451)** — `WWW-2026 · 9p` · _Sun Yat-sen University (SYSU) · Xiamen University · Shenzhen MSU-BIT University (+2)_
  <br>**问题与动机**：面向非平稳用户偏好的 LLM 推荐增量更新面临两难：全局微调会扰动无关行为并引发灾难性遗忘，而逐点编辑粒度过细，难以捕捉大范围偏好漂移且多次编辑间易相互干扰。
  <br>**核心方法**：提出插件式区域感知增量编辑框架 RAIE，在冻结骨干 LLM 的前提下先用球面 k-means 在表征空间划分语义连贯的偏好区域，再通过置信度门控将新序列路由至对应区域执行更新、扩展或新增操作，并仅为受影响区域独立训练专属 LoRA 适配器用于推理路由。
  <br>**为何未入 Agent 主榜**：属于面向 LLM 推荐的模型权重区域增量 LoRA 编辑方法，无多轮交互闭环或可读写外部记忆，与 Agent 无直接关联。

- **[RobustExplain: Evaluating Robustness of LLM-Based Explanation Agents for Recommendation](https://doi.org/10.1145/3774905.3795729)** — `WWW-2026 · 9p` · _Workday_
  <br>**问题与动机**：LLM 常作为解释智能体依据用户行为历史生成推荐理由，但现有评测仅关注干净固定输入下的流畅度与相关性，忽略了现实行为噪声对解释稳定性与用户信任的破坏。
  <br>**核心方法**：提出首个系统评估推荐解释智能体鲁棒性的评测框架 RobustExplain：针对误点击、时间不一致、缺失值与偏好演化等现象构造五类贴近真实场景的行为噪声扰动及多级强度设置，并建立涵盖语义、关键词、结构与长度一致性的多维鲁棒性度量体系。
  <br>**为何未入 Agent 主榜**：虽冠以解释智能体之名，实则仅评测静态扰动行为历史下的单轮推荐文本生成鲁棒性，无交互或工具闭环。

- **[Assessing Sentiment Semantics in KG-Based Explainable Recommender Systems](https://doi.org/10.1145/3773078.3831784)** — `RecSys-2026 · 6p` · _Universitat de Barcelona · University of Cagliari_
  <br>**问题与动机**：情感语义可增强基于知识图谱路径的可解释推荐，但因缺乏公开的情感感知知识图谱（SAKG）推理基准，不同情感表征策略与奖励设计在效用、公平性与解释质量间的权衡始终不清。
  <br>**核心方法**：构建开源的情感感知知识图谱（SAKG）推理基准，围绕情感表征与路径奖励设计两大维度，系统评测其对推荐效用、多样性、供应商公平性与解释连贯性的影响；分析框架涵盖异构关系共享、自适应熵加权元关系、路径一致性奖励与末端情感约束等核心设计。
  <br>**为何未入 Agent 主榜**：属于静态情感感知知识图谱（SAKG）路径推理与可解释推荐评测基准，不包含智能体交互或决策机制

- **[CONGA: Continual Neural Gated Architecture for Long-History Sequential Recommendation](https://doi.org/10.1145/3773078.3831761)** — `RecSys-2026 · 10p` · _Ho Chi Minh City University of Science · Vietnam National University Ho Chi Minh City_
  <br>**问题与动机**：现有序列推荐依赖绝对位置编码与固定上下文窗口，导致交互历史超出训练长度时出现分布外退化，且硬性窗口截断丢弃了远期有效关联。
  <br>**核心方法**：提出连续神经门控架构 CONGA：采用经定制 CUDA 核加速且具任意长度范数保持特性的 RoPE 编码；设计基于 Kronecker 积参数化的双随机多流融合与自适应流选择以平衡梯度流并防稀疏过拟合；并首次将 TITANS 神经联想记忆引入离散推荐，以冻结基座、增量学习记忆项的两阶段训练防止遗忘。
  <br>**为何未入 Agent 主榜**：结合 RoPE 与 TITANS 神经联想记忆的长历史序列推荐架构，属于神经网络内部记忆而非 LLM Agent 显式记忆。

- **[Covariance-Aware Newton-Schulz Orthogonalization for Noise-Robust Sequential Recommendation](https://doi.org/10.1145/3773078.3831766)** — `RecSys-2026 · Short·5p` · _Alibaba Group_
  <br>**问题与动机**：Muon 优化器通过 Newton-Schulz 正交化将梯度奇异值均等拉平，会抹除信号与噪声子空间的能量分离，在充满长尾噪声与曝光偏差的序列推荐中反而将噪声方向放大至与信号同等量级。
  <br>**核心方法**：提出协方差感知的牛顿—舒尔茨正交化方法 CovNS，先通过梯度外积的指数移动平均（EMA）估计各梯度方向的时间稳定性，在执行正交化投影前预先衰减高波动方向，从而在利用正交化提升参数方向利用率的同时避免噪声方向被放大。
  <br>**为何未入 Agent 主榜**：针对自回归序列推荐改进 Muon 优化器的协方差感知梯度正交化方法，属于纯序列推荐优化技术，与 Agent 无关。

- **[Interaction Modality and Trust: Investigating System-Driven Conversational Recommendation and Faceted Search](https://doi.org/10.1145/3773078.3831813)** — `RecSys-2026 · 6p` · _University of Vienna · TU Wien_
  <br>**问题与动机**：在电商交互场景中，系统主导的对话式推荐系统（CRS）与传统分面搜索界面在交互模态上存在显著差异，二者各自如何影响用户信任及其背后的感知作用机制尚缺乏实证比较。
  <br>**核心方法**：采用跨学科被试间用户实验设计，在功能等价条件下对比系统主导型 CRS 与分面搜索界面以隔离交互模态影响，从用户信任、感知可解释性、拟人化程度与感知控制感等维度进行实证分析，并探讨对话结构化引导与用户自主控制权之间的设计权衡。
  <br>**为何未入 Agent 主榜**：对比系统主导型 CRS 与分面搜索界面对用户信任与控制感影响的实证用户实验，未构建智能体交互策略或闭环系统。

- **[LLM-as-a-Judge for Evaluating System Responses in Conversational Music Recommendation](https://doi.org/10.1145/3773078.3831800)** — `RecSys-2026 · 7p` · _KAIST · Idiap Research Institute_
  <br>**问题与动机**：对话推荐系统除排序精度外还需评估自然语言回复质量，人工评估成本高且难扩展，而基于 LLM 的自动裁判在该场景下与人类偏好的对齐可靠性尚缺乏实证依据。
  <br>**核心方法**：设计对话音乐推荐回复评估的实证研究框架：采样多轮会话并由多尺度指令微调 LLM 生成候选回复，组织领域专家从个性化与解释质量两维度打分，通过自助法相关性及模型规模、条件信息敏感性分析，系统考察 LLM-as-a-Judge 的人类对齐可靠性。
  <br>**为何未入 Agent 主榜**：属于传统对话推荐系统生成回复质量的静态 LLM-as-a-Judge 评测对齐实证研究，未构建用户模拟器或智能体交互评测闭环

- **[Towards Reliable Social A/B Testing: Spillover-Contained Clustering with Robust Post-Experiment Analysis](https://doi.org/10.1145/3773078.3831886)** — `RecSys-2026 · 9p` · _Kuaishou_
  <br>**问题与动机**：社交产品在线实验受网络溢出效应干扰，用户级随机化忽略社交关系导致因果估计有偏，而通用图聚类分组又难以在大规模图上兼顾溢出抑制与统计功效。
  <br>**核心方法**：提出两阶段防溢出实验框架：实验前构建社交互动图并设计平衡 Louvain 算法，在最小化跨簇连边的同时生成规模均衡的稳定簇用于簇级随机分组；实验后提出定制化 CUPAC 估计量，利用实验前行为协变量削减簇级分配带来的高方差以恢复统计功效。
  <br>**为何未入 Agent 主榜**：结合平衡 Louvain 聚类与 CUPAC 估计的社交网络防溢出在线 A/B 测试方法，与推荐智能体无关。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全 / Self-Evolving, Agentic Web & Safety（12 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。

- **[ERASE - A Real-World Aligned Benchmark for Unlearning in Recommender Systems](https://doi.org/10.1145/3805712.3808596)** — `SIGIR-2026 · 9p` · [`arXiv:2603.08341`](https://arxiv.org/abs/2603.08341) · _Berlin Institute for the Foundations of Learning and Data · Technische Universität Berlin · University of Amsterdam (UvA)_
  <br>**问题与动机**：现有推荐机器遗忘基准严重脱离真实应用约束，大多局限于协同过滤任务、假设不切实际的大规模批量删除请求，且忽视连续顺序遗忘与运行效率等实际问题。
  <br>**核心方法**：构建贴合真实业务约束的大规模推荐遗忘基准 ERASE，覆盖协同过滤、会话推荐与下一篮子推荐三大任务，设计如连续移除敏感交互或垃圾信息的现实遗忘场景，纳入通用及推荐专用遗忘算法、多类模型与数据集并公开完整日志与检查点，以评估效用、效率及重复遗忘鲁棒性。
  <br>**为何未入 Agent 主榜**：属于推荐系统机器遗忘（Machine Unlearning）的现实场景评测基准，与推荐 Agent 及交互决策无直接关系。

- **[FedMM: Federated Collaborative Signal Quantization for Multi-Market CTR Prediction](https://doi.org/10.1145/3805712.3809654)** — `SIGIR-2026 · 11p` · _Shenzhen University · Shenzhen Technology University_
  <br>**问题与动机**：多市场 CTR 预测中，集中式预训练与微调忽视市场数据隐私，而传统联邦参数聚合既忽略市场异质性，又因各市场物品 ID 空间互不相交而难以有效聚合嵌入。
  <br>**核心方法**：提出基于离散码本的联邦协同信号量化方法 FedMM。各市场部署双层码本结构的残差量化变分自编码器（RQ-VAE）量化协同嵌入：第一层全局联邦码本经聚合捕捉跨市场共享模式，第二层本地码本学习市场特有语义，再将融合后的离散编码输入下游 CTR 模型。
  <br>**为何未入 Agent 主榜**：属于联邦多市场 CTR 预测与双层 RQ-VAE 协同信号量化，与推荐 Agent 及交互决策无直接关系。

- **[SAER: Scalable Assessment of E-commerce Recommendations using Large Language Models](https://doi.org/10.1145/3805712.3808462)** — `SIGIR-2026 · Short·5p` · _Amazon_
  <br>**问题与动机**：电商推荐上线前筛选算法变体时，人工评估主观且耗时，而传统离线指标往往与真实用户偏好脱节，亟需可扩展且贴近线上体验的预筛选评估机制。
  <br>**核心方法**：提出基于 LLM 充当裁判的两阶段评估框架 SAER：第一阶段开展逐点（pointwise）打分过滤，第二阶段进行成对（pairwise）比较并结合位置偏差缓解与对抗鲁棒性校验设计，从而以低成本高效产出可复现、可解释的算法优选信号。
  <br>**为何未入 Agent 主榜**：属于基于静态 LLM-as-a-Judge 的离线电商推荐算法单轮打分与成对优选评估，未构建交互式用户模拟器或智能体闭环

- **[Trustworthy Personalized Retrieval in the LLM Era: Fairness, Bias Awareness, Privacy, and Multimodality](https://doi.org/10.1145/3805712.3808647)** — `SIGIR-2026 · Short·4p` · _Universität Koblenz · University of Sheffield · City St George's, University of London_
  <br>**问题与动机**：随着 LLM 与多模态学习深度融入个性化检索与生成式推荐，端到端自适应流水线易放大偏差、不公平曝光、隐私泄露及溯源不透明风险，亟需系统性的可信设计与审计指南。
  <br>**核心方法**：以检索为中心梳理可信个性化的教程框架，涵盖四大维度：排序与聚类中的公平性及偏差度量与缓解、提升用户感知的偏差意识检索体验设计、兼顾效用的隐私保护个人检索，以及面向多模态和检索增强生成推荐的端到端评估协议与失效模式审计蓝图。
  <br>**为何未入 Agent 主榜**：属于会议 Tutorial 讲义提纲（3–4 页非研究论文），已按规范移出正式论文主榜。

- **[DA 2 -Unlearn: Dual-Adaptive Forget-Repair-Based Recommendation Unlearning](https://doi.org/10.1145/3770855.3818203)** — `KDD-2026 · 11p` · _Taiyuan University of Technology · Southern University of Science and Technology · Shandong University_
  <br>**问题与动机**：推荐系统因兴趣漂移、误触或隐私合规需移除特定交互（遗忘学习），但现有“遗忘-保留”方法忽视了不同遗忘请求的难度差异，且难以精细权衡彻底遗忘与模型推荐效用的保持。
  <br>**核心方法**：提出双自适应“遗忘-修复”推荐遗忘框架 DA²-Unlearn：首先评估每条遗忘请求的内在难度，据此动态调节样本专属的遗忘强度以保障彻底移除；随后采用梯度引导的“遗忘优先”优化策略，前期侧重清除目标交互影响、后期渐进转向恢复整体推荐性能，避免无意义的边忘边修。
  <br>**为何未入 Agent 主榜**：属于静态推荐模型的交互样本机器遗忘（Unlearning）方法，无智能体交互或决策闭环，与 Agent 无直接关联。

- **[FeDecider: An LLM-Based Framework for Federated Cross-Domain Recommendation](https://doi.org/10.1145/3774904.3792294)** — `WWW-2026 · 12p` · _UIUC_
  <br>**问题与动机**：在联邦跨域推荐中引入 LLM 面临双重挑战：各域本地更新量级差异易引发聚合偏差与局部过拟合，且 LLM 隐式编码自回归知识使其难以像传统表征那样直接度量异构域间相似性。
  <br>**核心方法**：提出联邦跨域 LLM 推荐框架 FeDecider：针对各域更新尺度差异导致的噪声，将每个客户端的低秩参数更新解耦，仅在联邦间共享方向分量；同时支持各客户端自主学习个性化的数据感知聚合权重，从而按自身数据分布灵活融合其他异构域知识。
  <br>**为何未入 Agent 主榜**：属于联邦跨域 LLM 推荐中的参数解耦与个性化聚合权重学习框架，无智能体交互、规划或工具调用。

- **[Learning Evolving Preferences: A Federated Continual Framework for User-Centric Recommendation](https://doi.org/10.1145/3774904.3792575)** — `WWW-2026 · 12p` · _Hong Kong Polytechnic University (PolyU) · Jilin University · Key Laboratory of Symbolic Computation and Knowledge Engineering of Ministry of Education, Jilin University (+1)_
  <br>**问题与动机**：现有联邦推荐方法大多忽略用户偏好的动态演化与客户端数据异质性，导致模型在本地持续更新时发生时间遗忘，同时难以兼顾个体决策逻辑与跨用户协同个性化。
  <br>**核心方法**：提出联邦持续推荐框架 FCUCR：一方面设计时间感知的自蒸馏策略，在本地参数更新过程中隐式保留用户的历史长期偏好以缓解遗忘；另一方面引入跨用户原型迁移机制，在维持各客户端独立决策逻辑的前提下，利用相似用户知识丰富本地表征。
  <br>**为何未入 Agent 主榜**：属于面向本地持续更新与跨端原型迁移的联邦推荐框架，无智能体交互、规划或工具调用机制，与 Agent 无直接关联。

- **[Low-pass Personalized Subgraph Federated Recommendation](https://openreview.net/forum?id=SSd3GENRAU)** — `ICLR-2026` · _Sung Kyun Kwan University · Sungkyunkwan University_
  <br>**问题与动机**：联邦推荐在客户端局部子图上分散训练以保护隐私，但各客户端子图在规模和物品度数连通性上存在严重结构不平衡，导致表征错位，难以兼顾全局鲁棒性与个性化结构适配。
  <br>**核心方法**：提出低通个性化子图联邦推荐框架 LPSFed：利用图傅里叶变换与低通谱滤波提取跨不同规模与度数子图均稳定的低频结构信号，结合中性结构锚点相似度指导个性化参数更新；同时引入局部流行度偏差感知间隔，将子图内物品度数不平衡融入个性化偏差修正以抑制偏差。
  <br>**为何未入 Agent 主榜**：属于隐私保护下的联邦图协同过滤与子图结构去偏方法，不涉及交互式智能体决策或规划，与 Agent 无关。

- **[ALIGN-Rec: Continual Recommendation under Heterogeneous Unlearning Requests](https://openreview.net/forum?id=L8dS5AKSwG)** — `NeurIPS-2026` · _UTS · Amazon · The Education University of Hong Kong_
  <br>**问题与动机**：推荐系统需在持续学习新交互的同时响应异构遗忘请求，但现有持续推荐缺乏定向擦除能力，而离线遗忘方法在后续更新中会因共享用户-物品表征引发“协同信号再生”。
  <br>**核心方法**：提出在线持续学习与遗忘框架 ALIGN-Rec 及其优化器 CARE：通过随机曲率草图跟踪低秩曲率代理以划分保留与遗忘子空间，并自适应构建紧凑的保留/遗忘摘要，从而在后续几何感知参数更新中保留有效知识的同时定向抑制被删除信号的方向。
  <br>**为何未入 Agent 主榜**：属于传统在线持续学习与机器遗忘优化方法，聚焦参数子空间擦除与保留，无智能体交互或推理机制，与 Agent 无关

- **[AdaSRU: Adaptive Source-Free Recommendation Unlearning via Gradient-Constrained Optimization](https://openreview.net/forum?id=CsOU0pWrTZ)** — `NeurIPS-2026` · _China University of Petroleum · Harvard Medical School · Qufu Normal University (+6)_
  <br>**问题与动机**：传统推荐遗忘方法依赖访问原始保留数据来恢复模型效用，但在隐私受限、存储成本高或第三方部署场景中保留数据往往不可得，导致无源条件下的效用保持面临严峻挑战。
  <br>**核心方法**：提出自适应无源推荐遗忘方法 AdaSRU：利用已训练模型的一阶最优性条件，结合待遗忘数据与 Adam 等优化器的历史平方梯度统计量近似反推保留数据梯度；再以该估计梯度为约束构造梯度约束优化更新，按当前梯度几何自适应调控修正力度，在不接触原数据下逼近帕累托最优。
  <br>**为何未入 Agent 主榜**：属于静态推荐系统的无源梯度约束机器遗忘优化方法，不涉及交互式智能体决策或闭环演化，与 Agent 无关。

- **[TRACER: Token ReAssignment for Concept ERasure in Generative Recommendation](https://openreview.net/forum?id=BLjqETYrTI)** — `NeurIPS-2026` · [`arXiv:2606.07688`](https://arxiv.org/abs/2606.07688) · _Walmart Tech · UMass Lowell · Walmart (+4)_
  <br>**问题与动机**：生成式推荐需擦除物品关联的敏感或有害概念，但现有 LLM 遗忘方法难以直接套用：抽象的 Semantic ID 常被待遗忘与保留物品共享，直接抑制会在概念擦除与推荐效用保持间产生严重冲突。
  <br>**核心方法**：提出基于词元重分配的端到端概念遗忘框架 TRACER：它不再直接抑制共享的 Semantic ID，而是将目标概念相关物品重分配至更利于遗忘且对保留物品副作用更小的替代词元；同时引入一致性正则项，在遗忘过程中维持保留物品间的语义一致性。
  <br>**为何未入 Agent 主榜**：属于面向静态生成式推荐 Semantic ID 词元的机器概念遗忘方法，不涉及 Agent 交互或安全攻防闭环，与 Agent 无关。

- **[FedGReS: Federated Generative Recommendation via Global Semantic-ID Relation Sharing](https://openreview.net/forum?id=L4p6rtOY60)** — 🔥 **3.00** (`3;3;3`) · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：跨孤岛联邦生成式推荐中，用户交互留存本地且各端偏好异质、共享用户历史割裂，致使仅靠参数聚合难以学到跨客户端的物品序列转移规律。
  <br>**核心方法**：提出 FedGReS 框架，在不共享用户标识与交互序列的前提下，聚合各客户端首层 Semantic ID 的转移与共现计数构建全局关系图；本地建模时通过图传播与门控残差注入将全局关系特征融入历史物品的首层编码表征，并与完整 Semantic ID 生成目标联合训练。
  <br>**为何未入 Agent 主榜**：属于跨孤岛联邦生成式推荐与全球 Semantic ID 关系图共享框架，聚焦隐私聚合而非智能体交互，与 Agent 无关
