# ICLR 2027 高分在审推荐与 Agent 论文清单（Active & >= 2.60）

> ⚠️ **双盲在审（非正式录用）** ｜ 1–4 分制仅保留 `>= 2.60` 高分稿件，共 **41 篇**（`🤖 Core-Agent` **6 篇** + `📎 Adjacent` **35 篇**），组内按审稿均分降序 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 用户状态与长期记忆（4 篇）](#t1)
  - [🛠️ 规划、工具调度与对话 Agent（1 篇）](#t2)
  - [🧬 生成式推理与 Semantic ID（15 篇）](#t3)
  - [🎯 RL 后训练、奖励与信用分配（10 篇）](#t4)
  - [⚖️ 因果推断、去偏与反事实推荐（6 篇）](#t5)
  - [📊 用户模拟、沙盒与评测基准（4 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全隐私（1 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [用户状态与长期记忆 / User State & Lifelong Memory](#t1) | 4 | 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。 |
| 🛠️ | [规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents](#t2) | 1 | 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [生成式推理与 Semantic ID / Generative Reasoning & Semantic ID](#t3) | 15 | 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。 |
| 🎯 | [RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment](#t4) | 10 | 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。 |
| ⚖️ | [因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec](#t5) | 6 | 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。 |
| 📊 | [用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation](#t6) | 4 | 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy](#t7) | 1 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 用户状态与长期记忆 / User State & Lifelong Memory（4 篇）

> 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。

- **[Learning Where to Look: Geometric Multi-Interest Retrieval for Recommender Systems](https://openreview.net/forum?id=A7LRs2y204)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>现有向量近邻检索推荐面临如何确定查询向量位置与搜索范围的核心难题，且易受有限历史造成的采样误差与兴趣演化导致的漂移误差影响。论文将余弦相似度检索形式化为嵌入超球面上的球冠几何覆盖问题，理论证明多区域检索能显著降低多元兴趣用户的检索开销，并提出直接从用户历史学习多个由查询中心与角半径参数化的检索区域以覆盖未来目标物品同时最小化总检索面积。五项离线数据集与线上实验均表明，该方法在保持紧凑检索区域与相近服务延迟的同时取得了更优的召回质量与互动增益。

- **[Scenario-Aware Multi-Interest Retrieval with Hierarchical Language Models](https://openreview.net/forum?id=uNPFwmZIYn)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>信息流、搜索与广告交互在频率与时序结构上差异显著，联合召回面临异构信号筛选与双塔效率兼顾难题。论文提出分层语言模型框架 RED-Rec，先通过融合分场景配额与分块时序排序的二维混合策略整合历史序列，再以可学习兴趣查询抽取多组用户表征。训练时经物品感知门控分配查询监督，服务时各查询独立检索预计算物品嵌入并按最大相似度融合，实现跨场景建模与双塔高效检索的统一。实验表明该模型在公开与工业数据集（尤其广告场景）显著提效，一周线上 A/B 测试带来广告主价值 +0.8864% 与广告消耗 +0.3401% 的收益。

- **[How Can Recommendation Feedback Evolve Agent Memory?](https://openreview.net/forum?id=3aOcfmRo96)** — ⭐ **2.67** (`2;2;4`) · `🤖 Core-Agent` · [`arXiv:2609.37544`](https://arxiv.org/abs/2609.37544)
  <br>内容生成 Agent 接收的推荐系统点击、转化等反馈具有延迟、噪声、策略混杂及多记忆协同归因难等特点，使基于即时反馈或语义检索的传统记忆更新失效。论文提出受延迟推荐反馈驱动的外部记忆演化框架 TIDE 及度量指标 MEG，将记忆视为容量受限的经验种群，先以时间与语义信用分配评估上下文适应度，再依生成引用分配责任信用，进而执行强化、交叉、变异与淘汰操作。在电商营销生成 Agent 上，TIDE 离线回放实现 +7.75 百分点 MEG 增益，线上 A/B 显著提升 UCTR 与激活率，并在延迟标签基准取得最优误差与 MEG。

- **[Know Me To Recommend Me: Personalized Recommendation from Long-Term Human-MLLM Assistant Interactions](https://openreview.net/forum?id=agK22lRpG8)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent`
  <br>个人 MLLM 助手需从漫长日常交互中稀疏、隐晦且演化的多模态线索里发掘用户偏好以完成推荐，但现有前沿 MLLM 在长历史偏好还原与检索查询转化上表现欠佳。论文提出探索日常人机助手交互推荐的新范式 LIP-Rec，并构建大规模基准 PersonaRec，涵盖三大领域 21 个子域的 200 个画像、超 3 万人工精修候选物品及每人长达 83.5K 的日常多模态交互序列；同时提出轻量基线方法 Yo'Rec 以增强开源 MLLM 的长历史偏好提取与检索能力。实证结果表明，Yo'Rec 有效提升了开源 MLLM 在 PersonaRec 上的推荐效果。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（1 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[ELGAR: Exposure-Ledger Guided Adaptive Routing for Fair Generative Recommendation](https://openreview.net/forum?id=O3tOkNgPDI)** — 🔥 **3.00** (`2;3;4`) · `📎 Adjacent`
  <br>基于 Semantic ID (SID) 的生成式推荐器常过度曝光热门物品，而现有公平性方法存在分词或生成改进与目标曝光分布不对齐、离线校正无法适应跨请求动态曝光缺口的局限。论文提出曝光账本引导的自适应路由框架 ELGAR，将语义剪枝前的显式分组路由与跨请求追踪累计曝光的 Exposure Ledger 相结合。该机制在不同 SID 骨干模型上既能保持用户相关性，又能实现面向演化曝光缺口的自适应组级分配。在四个数据集与三个骨干模型上的实验表明，ELGAR 在维持推荐精度的同时显著提升了物品侧曝光公平性。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（15 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[CUBER: KEEP DEPENDENCY IN PARALLEL SID FOR GENERATIVE RECOMMENDATION](https://openreview.net/forum?id=H3ReHEhtpw)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>基于乘积量化（PQ）的生成式推荐虽能通过独立子空间量化实现 Semantic ID (SID) 的并行构建与单次前向预测，却丧失了对物品空间层次依赖关系的显式刻画。论文提出 Cuber，在保留并行预测效率的同时将层次结构融入 SID 构建。该框架整合了支持残差与乘积量化递归组合的统一构建方案 RPQ-Tree、将量化结构关系迁移至码本嵌入的几何感知初始化策略，以及利用部分树预测挖掘递进式难负样本的渐进训练机制。广泛实验表明，Cuber 在 Recall 和 NDCG 上分别取得了 24.1% 和 23.1% 的性能提升。

- **[Order-Marginalized Generation of Semantic and Collaborative IDs for Generative Recommendation](https://openreview.net/forum?id=Lg1FLMXfR8)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>生成式推荐同时引入语义与协同两套离散标识符链时，跨链生成顺序仅构成偏序关系，而现有方法强行规定单一交错序列化顺序往往会损伤推荐性能。论文提出顺序边缘化框架 LatticeRec，将跨标识符序列化视为隐变量，并以两套标识符已揭示前缀所确定的规范状态表示部分生成结果，从而将所有合法交错组织为紧凑格结构。该设计无需显式枚举路径即可通过动态规划实现精确顺序边缘化，并结合覆盖率感知训练避免监督集中于少数路径。在三个基准上的实验验证了 LatticeRec 及其核心组件的有效性。

- **[T-RoPE: Time-Aware Rotary Position Embedding for Sequential Recommendation](https://openreview.net/forum?id=WxTDDTWgDh)** — 🔥 **3.00** (`2;3;3;4`) · `📎 Adjacent`
  <br>直接沿用文本 Transformer 的 RoPE 仅编码交互索引而忽略时间间隔、多尺度周期与日历相位，且论文证明即便直接输入时间戳，标准 RoPE 仍因时间平移不变性无法区分季节上下文。论文提出时间感知旋转位置编码 T-RoPE，保留 RoPE 接口的同时以时间戳角度、可学习时间系数、多尺度频率库、偏移查询对齐及非平稳键旋转打破平移不变性，并给出线性复杂度的前向与反向算法。在五项公开基准及超 60 亿交互的工业电商数据上，T-RoPE 全面领先强基线（工业骨干提升 13%–82%），Shop 应用线上 A/B 实现转化率 +0.33% 与订单量 +0.63%。

- **[The Next Recommendation Is a Direction: Discovering High-Value Semantic Opportunities Beyond User History](https://openreview.net/forum?id=FfRlG0JV9Q)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>传统推荐直接决策下一个具体物品，但在兴趣探索与生成式推荐中更前置的问题在于如何依据短历史定位内容空间中未观测但潜藏高价值反馈的连续语义方向。论文提出群体锚定框架 NORTH，借助跨内容群体行为规律迁移已观测反馈信息以学习行为表征，并结合用户历史将群体机会转化为个性化方向评分，进而从高潜力群体锚点出发决策搜索位移并在固定规模真实物品核上落地评估。在 KuaiRec-Full 与 KuaiRec-FO 的四项评估设定中，NORTH 均超越纯群体选择及对比的 OPEN 生成器。

- **[From Next-Item to Multi-User Generation: Reformulating Cold-Start Recommendation via Parallel Generative Discrete Diffusion](https://openreview.net/forum?id=ESUfjmahnd)** — ⭐ **2.80** (`2;2;3;3;4`) · `📎 Adjacent`
  <br>传统以用户为中心的“下一物品”推荐范式在冷启动场景中因交互稀疏导致表征不可靠与初始曝光匮乏，难以打破被动曝光死锁。论文将冷启动推荐重构为以物品为中心的多用户生成任务，提出并行生成式离散扩散模型 PD²，利用置换不变的掩码离散扩散直接构建从物品内容到潜在用户空间的映射，摆脱自回归约束与模态分布失配，并结合区间感知时空编码刻画群体兴趣演化以实现多群体前瞻预测与并行检索。在两项公开真实数据集与大规模线上 A/B 测试中，PD² 均显著超越现有方法，冷启动场景优势尤为突出。

- **[COIN: Collaborative Intent for Efficient Reasoning in Native Generative Recommendation](https://openreview.net/forum?id=GtnIwYNXOM)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>在原生生成式推荐中引入推理能以中间假设指导预测，但因缺乏自然语言接口，直接迁移 LLM 推理并不直观。COIN 提出先规划后执行框架，将协同意图建模为交互中学习的粗粒度协同区域并用单 Token 表达，训练时由轻量预测器配合模糊度感知迁移优化 Next-Token Prediction，无需强化学习或 LLM 监督。推理时仅多生成一个意图 Token 即可兼容多种骨干与 Semantic ID 分词器，在四个数据集上以极低开销稳定提升排序性能。

- **[Codes for Representation, Items for Prediction: Rethinking the Learning Interface of Semantic-ID Recommendation](https://openreview.net/forum?id=Jeo0c7YwbA)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>Semantic ID (SID) 生成式推荐常将离散码本同时作为表征与自回归预测目标，但同等骨干下直接预测物品往往更优，说明表征共享与预测分解可解耦。分析揭示 Teacher Forcing 下自回归 SID 仅直接监督目标路径分支 logits，非目标子树缺乏内部条件概率的直接监督。据此提出的 Next-item Representation Prediction (NRP) 将共享 SID 嵌入组合为完整物品表征并直接优化物品级得分，无需独立物品嵌入表。在三个公开数据集上，NRP 在常规与直推式冷启动推荐中均表现优异。

- **[GReCF: Generative Recommendation via Continuous-Space Collaborative Filtering](https://openreview.net/forum?id=8KmbGvhpIO)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>为突破固定物品库限制以生成契合用户演化偏好的新颖内容，GReCF 将生成式推荐建模为连续物品空间中的协同偏好场补全问题。该无参考图像生成模型以自适应多兴趣主题表征用户，通过残差偏好注意力将条件注入预训练扩散模型，并结合跨用户共享与掩码兴趣训练支持历史外推。作者还构建了含百万正交互的合成数据集 CIGR 与外推评测协议，在三个数据集上验证了 GReCF 在排序、个性化、画质及冷启动外推上的出色表现。

- **[Generalize or Remember? Rethinking Generative Recommendation from a Data-Centric Perspective](https://openreview.net/forum?id=v3XsDN0NWx)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · [`arXiv:2612.28748`](https://arxiv.org/abs/2612.28748)
  <br>Semantic ID 生成式推荐侧重跨物品泛化，但复现跨用户高频转移的记忆知识同样关键，且记忆与泛化样本的梯度常发生冲突。MemOPSD 按转移是否受跨用户复现支持划分记忆与泛化子集，训练专精记忆的教师模型并仅向记忆样本选择性蒸馏，同时保留全量原始目标。针对离线蒸馏前缀与推理状态不匹配，MemOPSD 沿着学生生成的 SID 轨迹执行 On-Policy 自蒸馏，在三个基准与四个骨干上稳定提升了整体与记忆推荐效果。

- **[Navigating User Behavior toward Personalized Multimodal Generation](https://openreview.net/forum?id=w2E7caNs70)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>个性化多模态生成需将隐含交互历史转化为可执行视觉创作指令，但理想指令不可观测且缺乏对齐用户意图的反馈信号。NaviGen 先通过演化引导归纳阶段以进化搜索挖掘历史到指令的推理轨迹并蒸馏偏好写作能力，再通过闭环对齐阶段优化耦合书写指令、模型偏好预测与目标语义的三角自洽奖励。跨领域实验表明，NaviGen 显著提升了生成指令的具体性、相关性与可生成性，并改善了个性化图像和视频生成效果。

- **[RIGC: A Recommendation-Informed Foundation Model for Personalized Multimodal Content Generation](https://openreview.net/forum?id=Hv5cgCpQ6r)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>传统个性化多模态内容生成采用推荐压缩后接冻结生成器的级联架构，存在用户表征有损与跨模态信用分配纠缠的瓶颈。RIGC 在单一 Mixture-of-Transformers 骨干中统一推荐检索、文本生成与图像合成，借助共享注意力上下文无损传递用户行为信息，并配合工业多模态数据集与多阶段课程注入推荐能力。针对跨模态奖励耦合，Nested-GRPO 分模态采样分层 Rollout 并按边际优势分配信用，在公开与工业基准上同时超越专用推荐及级联、统一生成基线。

- **[Residual Trajectory Distillation for Generative Retrieval](https://openreview.net/forum?id=9xeLf4RXlj)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>在基于残差量化 (RQ) 构造 Semantic ID 的生成式检索中，标准训练仅监督硬编码而丢弃残差轨迹，导致不同编码偏好坍缩且后续量化信息未被利用。ResTD 将冻结的 RQ 索引器作为过程教师，把残差诱导的码字偏好蒸馏至 SID 解码状态，在不改动索引与推理流程的前提下使早期解码态提前感知后续量化决策。在多语言电商检索与表征探针验证中，ResTD 持续优于强基线与纯码本软目标控制组，且易于扩展至生成式推荐任务。

- **[SPRINT: Single-Step Generative Recommendation via Average Probability Velocity](https://openreview.net/forum?id=mhdCRhvKOV)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · [`arXiv:2609.34306`](https://arxiv.org/abs/2609.34306)
  <br>现有 Semantic ID 生成式推荐需多步前向推理，难以满足低延迟场景。SPRINT 从平均概率速度视角出发，证明其由各 Token 平均生成概率唯一决定，从而采用双向 Transformer 单步前向并行预测所有位置概率。为弥补独立预测损失的序列连贯性，模型引入 Token 级与 SID 级双层流对比目标联合对齐物品整体。在 8 个数据集上，SPRINT 相比最快精度与效率基线分别提速 8.39–10.04 倍及 1.66–2.23 倍，且平均精度领先 7.77%。

- **[Scale-aware Identifiers for Generative Recommendation](https://openreview.net/forum?id=Zinxc0GU6h)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>传统残差量化 (RQ) 直接减除码字而忽略投影幅度，易产生非正交冗余残差。为此提出的尺度感知残差量化 (SRQ) 按投影尺度缩放码字以获得正交最小范数残差，并将幅度离散为分位数 Token 与码字联合组成 SIGER 标识符。SIGER 兼容两阶段、统一训练及 LLM 后训练，将 SID 碰撞率从 5.26% 最低降至 0.04%。实验表明 SIGER 在多种基线上显著提升效果，其中两阶段基线 Recall@5 与 NDCG@5 最高分别提升 9.6% 和 9.9%。

- **[When History Misleads: Asymmetric Margin Supervision for Instruction-Guided LLM Generative Recommendation](https://openreview.net/forum?id=D7ukamunwM)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · [`arXiv:2610.02600`](https://arxiv.org/abs/2610.02600)
  <br>指令引导的 LLM 生成式推荐需平衡当前请求与历史偏好，冲突时误导性历史会覆盖指令，但直接删减历史做监督易受目标得分虚高却不敌竞品的问题困扰。AIMS 借助冻结参考模型对正确排序样本搜寻能同时提升目标得分及近阈值竞品间隔的历史删除干预，并以该请求特定间隔为目标，通过保留完整历史的交叉熵与仅向竞品回传梯度的非对称间隔损失联合训练。该方法推理无需修改或搜索历史，在工业与两个公开基准的六个 LLM 骨干上均提升了 Recall 与 NDCG。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（10 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[Contextual Cascade Browsing Bandits](https://openreview.net/forum?id=O3x53JdSlh)** — 🔥 **3.33** (`3;3;4`) · `📎 Adjacent`
  <br>在线推荐中用户通常仅浏览列表前缀后即做出选择，即便已知浏览与选择参数，求解最优推荐序列仍是困难的组合规划问题。论文提出 Contextual Cascade Browsing Bandits (CCBB) 框架结合 MNL 模型联合建模顺序浏览与终端选择，并通过改进规划排序步骤及结构分析获得更强的最坏情况近似保证。在此基础上提出的在线算法 CCBB-UCB 利用近似规划结构克服了物品级乐观估计无法保证序列乐观性的难题。理论分析证明 CCBB-UCB 可达到 ~O(d√T) 的近似缩放遗憾界，匹配 contextual MNL bandits 的近极小极大最优界。

- **[DG-HCA: Dual-Granularity Hierarchical Credit Assignment for Generative Recommendation](https://openreview.net/forum?id=I1RvKeAgPO)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>带显式推理的生成式推荐多采用序列级强化学习广播单一结果优势，但对于层次化 Semantic ID (SID)，粗粒度监督易引发正确前缀受抑或错误后缀受奖的信用冲突。论文提出双粒度层次信用分配框架 DG-HCA，基于受限束搜索检索反馈进行策略优化：在轨迹粒度通过 Ranking-Driven Reasoning Credit 依检索质量评估推理链，在动作粒度通过 Target-Path SID Credit 与 Target-Path Recovery 沿真实路径分配相对信用并在偏离时提供恢复监督。在三个公开 Amazon 数据集上，DG-HCA 均取得最优 NDCG@10，消融实验证实了各设计模块的有效性。

- **[Ground the Past to Predict the Future: Optimizing Natural-Language User Representations Without Downstream Supervision](https://openreview.net/forum?id=TzZvCk47Wf)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>LLM 生成的自然语言用户画像常出现过度推断或失实问题，而现有优化方法普遍依赖未来交互的下游监督，尚未验证对过去行为的忠实度本身能否有效预测未来。论文将忠实度（groundedness）量化为内聚性、对齐性与真实性三维度奖励，并采用 groupwise DPO 在完全无下游监督条件下训练画像生成器。在含专有工业数据在内的三个行为日志数据集及多项个性化搜索与推荐任务上，忠实度优化画像显著优于基础模型，在 16 项设定中 13 项位列前二且可媲美或互补于下游有监督方法。

- **[IntExpo: Exploring Diverse Target Intents for Cross-Domain Recommendation](https://openreview.net/forum?id=bQFObHOAfe)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>现有跨域序列合成（CDSS）方法常为相似可迁移偏好的用户生成高度趋同的目标域序列，忽略了相同偏好可能衍生多样目标意图的特性，导致目标意图坍缩。论文提出 IntExpo 框架，由可迁移偏好画像器、意图生成器与行为生成器组成：先采用判别器引导的强化学习提取源域可迁移偏好，再借鉴相似画像用户的观测轨迹学习条件意图分布，最终依据画像与多样意图轨迹合成多条目标域行为序列。在四个跨域迁移设定上的实验表明，IntExpo 在同等合成预算下优于强基线，有效提升了行为多样性并缓解意图坍缩。

- **[RPSD: Retrieval-Privileged On-Policy Self-Distillation with Optimal Transport](https://openreview.net/forum?id=7ah1goQmsX)** — 🔥 **3.00** (`2;3;4`) · `📎 Adjacent`
  <br>基于 GRPO 等强化学习的序列生成式推荐存在序列优势由全体 token 均摊的信用分配盲区，以及单用户信号忽略相似用户协同模式的监督盲区。论文提出检索特权同策略自蒸馏框架 RPSD：先由具备特权信息的教师模型重评估学生同策略响应，利用二者 token 级置信度差异将序列优势转化为细粒度 token 信用；同时通过时间感知最优传输（OT）联合考量物品相似度与时序结构跨用户匹配轨迹，并经多样性筛选为教师注入跨用户协同证据。多真实数据集实验表明，RPSD 取得了最优的序列推荐性能。

- **[Don’t Let Bandit Feedback Pull Continual LLM-Recommender Updates Off Target](https://openreview.net/forum?id=cFOUBOLS88)** — ⭐ **2.75** (`2;3;3;3`) · `📎 Adjacent`
  <br>LLM 生成式推荐在部署后持续更新时，日志仅提供旧策略曝光塑造的老虎机反馈，存在曝光偏差以及“正反馈可靠但无响应语义模糊”的非对称信号困境。论文提出锚定老虎机策略优化框架 ABPO，将旧策略实际曝光的推荐作为锚点插入 GRPO rollout 组内，并对两类反馈施加自归一化 IPS 校正策略失配，同时利用模型自身输出 token 的置信度（self-certainty）缓和模糊无响应的惩罚力度。在 Amazon Reviews 与 MovieLens 五个域及线上 A/B 测试中，ABPO 显著缓解了曝光偏差并在多轮生产更新中持续提升 CTR 与推荐精度。

- **[MERA: Matrix-Entropy Reranking Actor-Critic for Sequential Recommendation](https://openreview.net/forum?id=VZnSpEBANv)** — ⭐ **2.75** (`2;3;3;3`) · `📎 Adjacent`
  <br>序列重排需在给定候选与展示位中决策离散有序列表，现有方法多优化代理分数或潜变量后再解码，导致优化目标与动作空间存在接口失配。论文提出矩阵熵重排演员-评论家算法 MERA，将重排建模为以展示或丢弃分配为动作的马尔可夫决策过程，建立矩阵熵正则化 Bellman 算子并经 KKT 分解导出可行求解结构。MERA 以 O(KN) 复杂度参数化分配计划，内层采用 Sinkhorn 缩放求解熵传输，外层借助 Gumbel 扰动与匈牙利舍入采样指导投影得分对齐。在双数据集与三类仿真器上，MERA 最高提升 14.43% 平均会话总奖励且保持工业级低推理延迟。

- **[When Negative Advantages Are Unreliable: Risk-Calibrated Negative Suppression for Generative Recommendation](https://openreview.net/forum?id=slOOhYwTWQ)** — ⭐ **2.75** (`2;3;3;3`) · `📎 Adjacent`
  <br>生成式推荐采用 GRPO 等强化学习算法时，由于训练反馈不完整，部分潜在匹配项因缺少观测反馈而被赋予负优势遭到误抑（三域实测中 5.2%–13.1% 的负优势样本在后续验证反馈下转为正优势）。论文发现观测检索排名靠前的负优势样本更易出现符号冲突，据此提出风险校准负样本抑制方法 RCNS，利用该排序线索在保留优势符号的前提下对负更新施以连续衰减，并在验证集上依经验风险预算校准固定域级衰减参数。离线实验显示 RCNS 在同风险预算下提升了对冲突更新的覆盖率，并在三域中将 GRPO 的 HR@5 提升 5.0%–19.7%。

- **[Heterogeneity-Aware Value Learning for Long-Term Recommendation](https://openreview.net/forum?id=3J14rTUf07)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>推荐系统采用 RL 与时序差分学习优化长期留存时，稀疏历史虽需跨用户共享价值函数，但异构交互动态会导致个体更新扭曲他人价值估计并沿 TD 目标传播误差。HAVL 通过异构感知经验分组估计奖励、延续概率与后继特征划分一致结构组别，再借助迁移受限价值学习在组级参考 TD 损失约束下微调 Critic 更新，并给出了误差与损失界保证。在真实数据集四个 RL 骨干及生产系统在线评测中，HAVL 均实现累计奖励的稳定提升。

- **[MOGR: Multi-Objective Generative Recommendation via Objective-Conditioned Distillation and Listwise Generative Policy Optimization](https://openreview.net/forum?id=bcyzcxbGMI)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>单次自回归生成排序列表的生成式推荐常将阅读、点击等行为合并为单一信号，从而引发多目标冲突。MOGR 在解码器中为每个列表位置先生成声明目标的任务 Token 再生成 Semantic ID，配合目标感知码本 OBRQ，利用目标条件蒸馏 (OCD) 分目标保留监督信号，并结合列表级生成策略优化 (LGPO) 学习各位置最优目标分配。在 Kwai26 上 MOGR 三目标 Recall@512 均领先，最低相对提升超 MD-CBS 4.3%；线上 A/B 测试相比级联基线实现 0.524% Min-Gain。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（6 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[Learning Predictive Event States for Sequential Modeling and Recommendation](https://openreview.net/forum?id=QNX4J9JiS5)** — 🔥 **3.33** (`3;3;4`) · `📎 Adjacent`
  <br>基于 next-token prediction (NTP) 的因果序列推荐模型仅预测下一交互，未能明确规定每个因果状态应当保留哪些事件级信息。论文提出 Event State Prediction (ESP)，在 NTP 基础上于连续交互组上增设两项预测关系：事件内预测令前缀状态预测所属事件上下文摘要，事件间预测令事件完成时的池化状态提前预测下一事件。二者均采用指数移动平均编码器提供的历史条件目标与单正例对比匹配，同时保持原有 NTP 推理路径不变。在四个数据集上的实验表明，ESP 提升了 NDCG@10 与 NDCG@20，并增强了状态对未来与事件级信息的表征能力。

- **[Improving Shapley Data Valuation for Recommendation Systems by Debiasing Popularity](https://openreview.net/forum?id=gohXxOLjub)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>隐式反馈推荐系统的曝光具有非随机缺失（MNAR）特性，导致传统朴素 Shapley 数据估值会将信用从低曝光物品转移至高曝光物品，甚至颠倒价值排序。论文形式化揭示了这一偏差机理，并提出去偏 Shapley 估值方法 SHADE：先利用去偏与双重稳健估计修正单点数据价值，再结合闭式 KNN-Shapley 递归求解合作博弈。在合成 MNAR 基准与真实数据集上的实验表明，SHADE 显著缓解了长尾低估并大幅恢复真值排序水平，还能为未曝光物品赋权以支持数据增强与采集决策。

- **[LIFT: A Lifecycle-aware Interaction Factorization Transformer for Unified Retrieval and Ranking](https://openreview.net/forum?id=wZ1H37pwNV)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>级联推荐系统的召回与排序阶段虽共享用户历史，但处于交互生命周期的不同时点且可获取信息存在差异，现有方法难以统一建模与阶段隔离。论文提出生命周期感知交互分解变换器 LIFT，将每次交互拆解为有序的 Request、Item、Context 与 Action 状态并建模为因果序列，令召回与排序分别读取 Request 与 Context 状态。模型通过 Role-Conditioned Attention 与轻量级 Pre-LN Bias 在共享历史建模的同时保留阶段特异性信息。在 ML-20M 与 Taobao 上，LIFT 取得联合模型最高 Joint Score，较最强基线分别提升 4.9% 与 3.6%。

- **[Debiasing Message Passing to Mitigate Popularity Bias in GNN-based Collaborative Filtering](https://openreview.net/forum?id=xwPfiYH3I5)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>基于 GNN 的协同过滤因高阶邻域消息传递会放大热门物品影响并压制长尾，传统重加权或因果去偏因未直接干预聚合过程而收效有限。DPAA 将自适应表征感知交互权重与逐层权重融入消息传递：先依据表征流行度信号加权交互并平滑过渡预训练与演化嵌入，再放大高阶邻域权重以挖掘低曝光长尾关联。在真实与半合成数据集上的实验表明，DPAA 的流行度去偏效果全面超越现有 GNN 协同过滤基线。

- **[Taming Continuous Location Tokens for Generalized Next Point-of-Interest Recommendation](https://openreview.net/forum?id=cFDtBxImIs)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>现有下一兴趣点 (POI) 推荐多为每个地点分配离散嵌入，忽视空间邻近关系从而限制了对未见地点的知识迁移。该框架将基于随机傅里叶特征 (RFF) 的连续经纬度编码器与因果 Transformer 结合，从历史签到序列中直接预测连续位置表征。在多城市签到数据集 Massive-STEPS 及全国房地产购物数据集上的分析揭示了 RFF 频率带宽对平滑空间先验与精确坐标记忆的权衡：适当降低带宽可使六城平均未见 POI Recall@100 从 36.4% 升至 42.9%，而过高或过低频率均不利于泛化。

- **[Understanding and Mitigating Bias in MLLM-based Recommender Systems](https://openreview.net/forum?id=WHHqkNG8Yn)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>多模态大语言模型推荐系统 (MLLM-RS) 面临严重的偏见隐患，但如何在不依赖高昂重训练的条件下溯源并消除偏见尚缺乏研究。TRACE 先通过因果中介链式影响将推荐结果的偏见效应从结果层经模态特定概念层归因至单个训练样本，再据此设计三类高效缓解算子：抑制偏见样本的移除算子、强化纠偏对中真实偏好的修正算子及平衡二者的组合算子。在三个数据集与两个 MLLM 骨干上的实验表明，TRACE 在公平性与推荐准确性间取得了更优平衡。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（4 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[UserArena: Benchmarking Interactive User Simulation for Long-Horizon Shopping Agents](https://openreview.net/forum?id=E3oxNn1S47)** — 🔥 **3.33** (`3;3;4`) · `🤖 Core-Agent` · [`arXiv:2610.30932`](https://arxiv.org/abs/2610.30932)
  <br>面向长程购物代理的策略研发与评测缺乏高保真交互环境、长程真实用户轨迹以及与线上 A/B 结果对齐的离线验证基准。论文构建了真实电商交互基准 UserArena，包含 11,010 名用户的 64,729 条会话轨迹（覆盖 566,102 个物品与 13 类动作），支持五级粒度评测与基于受控线上 A/B 实验的离线验证。同时提出 On-Policy Trajectory Distillation (OPTD)，利用轨迹级意图在学生 rollout 上提供稠密教师目标以提升仿真保真度。实验表明，OPTD 取得了最高整体仿真保真度并最贴近真实线上 A/B 策略效果。

- **[SimPersona: Learning Discrete Buyer Personas from Raw Clickstreams for Grounded E-commerce Agents](https://openreview.net/forum?id=e7DIU2hXBJ)** — 🔥 **3.00** (`2;3;4`) · `🤖 Core-Agent`
  <br>现有 LLM 网页购物代理常坍缩为单一平均买家策略，而手工提示词画像脆弱难扩展，无法反映真实买家的异质分布。论文提出 SimPersona 框架，利用行为感知 VQ-VAE 从原始点击流中学习离散买家类型与商户特定群体分布，将各类型映射为紧凑的 persona token 用于代理在真实浏览 trace 上的微调。推理时仅需编码器单次前向传播即可分配画像 token 或按商户经验码本分布采样群体，无需重训或店铺特定提示。在 42 个留出真实店铺 837 万买家上的评测显示，其转化率与真实买家一致性达 78% 并超越更大参数基线。

- **[MosaicRec: Diagnosing Specification Grounding and Set Construction in Recommendation Agents](https://openreview.net/forum?id=kWfyqJ8dkd)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent`
  <br>推荐 Agent 需整合多源证据构建满足复杂约束的物品集，但端到端指标难以定位各阶段瓶颈。MosaicRec 将检索后流程解耦为 Specification Grounding 与 Set Construction，基于 Goodreads 和 Amazon 构建含求解器认证规范与反例安全检查的评测集，交叉对比模型与精确构造器。评测发现 Gemma 4 31B 的约束构建大幅领先 Qwen3-32B，且 GPT-5.6-sol 在中间规范不安全时仍能靠原上下文恢复结果。

- **[RPCBench: A Benchmark for Proactive Premise Critique in LLM-based Recommendation](https://openreview.net/forum?id=FlVspU2igD)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent` · [`arXiv:2609.00918`](https://arxiv.org/abs/2609.00918)
  <br>交互式 LLM 推荐助手应能识别用户请求中的错误前提，而现有基准大多忽视了结合推荐证据的前提质疑能力。RPCBench 覆盖五个推荐域与十类前提错误，为损坏查询配对可见推荐上下文，并从主动检测、错误定位、后续处理策略与证据忠实度四维评估。对 11 个 LLM 的评测发现主动检测是核心瓶颈且欠定前提最难，同时关键信息密度优于冗余证据，过长推理反而导致过度思考惩罚。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（1 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[FedGReS: Federated Generative Recommendation via Global Semantic-ID Relation Sharing](https://openreview.net/forum?id=L4p6rtOY60)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>在跨孤岛联邦学习场景下，生成式推荐面临客户端专属用户偏好差异及共享用户交互序列碎片化导致的序列模式学习困难。论文提出联邦生成式推荐框架 FedGReS，在不交换用户标识符与交互序列的前提下，利用跨客户端汇总的一级 Semantic ID (SID) 转移与共现计数构建全局关系图作为参数聚合的补充。该图通过图传播与门控残差注入将跨客户端共享关系证据融入历史物品一级 SID 表征，并与生成模型共同在完整 SID 生成目标下联合训练。在三个 Amazon Reviews 2023 数据集全 12 项指标设定中，FedGReS 均获最高平均性能，相对最强基线提升达 6.98%。
