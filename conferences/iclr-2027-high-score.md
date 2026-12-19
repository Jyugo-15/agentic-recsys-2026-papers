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
  <br>**问题与动机**：多兴趣向量检索在嵌入空间中面临“查询向量放哪里”与“搜索半径设多大”的本质权衡，且受限于有限历史造成的采样误差与兴趣演进带来的漂移误差。
  <br>**核心方法**：将余弦相似度检索转化为嵌入超球面上的球冠几何覆盖问题，从用户历史直接学习多个以查询中心与角半径参数化的检索区域；通过联合优化“覆盖未来目标物品”与“最小化总检索区域体积”，在抑制采样与漂移误差的同时降低检索开销。

- **[Scenario-Aware Multi-Interest Retrieval with Hierarchical Language Models](https://openreview.net/forum?id=uNPFwmZIYn)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：信息流、搜索与广告等不同场景的用户交互在触发频率与时间结构上差异悬殊，跨场景联合召回既要合理筛选并融合异构历史事件，又要兼顾工业双塔检索的高效推理架构。
  <br>**核心方法**：提出层次语言模型多场景召回框架 RED-Rec：先采用场景感知二维混合策略按场景配额与分块时序融合多端历史；再以可学习兴趣查询提取多兴趣表征，训练时通过物品感知门控分配监督信号，服务时各查询独立检索预计算物品向量并按最大相似度归并结果。

- **[How Can Recommendation Feedback Evolve Agent Memory?](https://openreview.net/forum?id=3aOcfmRo96)** — ⭐ **2.67** (`2;2;4`) · `🤖 Core-Agent` · [`arXiv:2609.37544`](https://arxiv.org/abs/2609.37544)
  <br>**问题与动机**：内容生成智能体收到的推荐结果反馈普遍存在延迟、噪声以及策略混杂问题，且单次生成常依赖多条记忆协同，导致现有方法难以将结果准确归因于记忆优劣。
  <br>**核心方法**：提出受延迟推荐反馈驱动的外部记忆演化框架 TIDE，并定义记忆演化增益指标：将记忆库视作容量受限的经验种群，通过时序与语义信用分配估计上下文适应度，再依生成时的引用路径执行责任归因，进而驱动记忆的强化、交叉、变异与淘汰更新。

- **[Know Me To Recommend Me: Personalized Recommendation from Long-Term Human-MLLM Assistant Interactions](https://openreview.net/forum?id=agK22lRpG8)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent`
  <br>**问题与动机**：日常人机多模态交互中用户偏好往往稀疏、隐式且随时间演化，现有 MLLM 助手难以从超长多模态交互历史中有效挖掘此类线索并将其转化为精准的物品推荐查询。
  <br>**核心方法**：提出日常人机 MLLM 交互推荐任务 LIP-Rec 并构建基准 PersonaRec，涵盖跨领域多人物画像及长程日常多模态交互序列以评测隐式与演化偏好的检索能力；同时提出基线方法 Yo'Rec，针对性提升开源 MLLM 从长交互中还原偏好并构造检索查询的能力。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（1 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[ELGAR: Exposure-Ledger Guided Adaptive Routing for Fair Generative Recommendation](https://openreview.net/forum?id=O3tOkNgPDI)** — 🔥 **3.00** (`2;3;4`) · `📎 Adjacent`
  <br>**问题与动机**：基于 Semantic ID 的生成式推荐易过度曝光热门物品，而现有纠偏方法既难以直接对齐目标曝光分布，又因采用离线静态调整无法适应请求流中动态演化的曝光赤字。
  <br>**核心方法**：提出曝光账本引导的自适应路由框架 ELGAR：跨请求维护曝光账本以实时追踪各物品组的累计曝光与赤字，并在生成阶段执行语义剪枝前引入显式组路由机制，依据实时曝光缺口动态调控各组候选配额，从而在保持用户相关性的同时实现公平曝光分配。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（15 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[CUBER: KEEP DEPENDENCY IN PARALLEL SID FOR GENERATIVE RECOMMENDATION](https://openreview.net/forum?id=H3ReHEhtpw)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：生成式推荐中基于乘积量化（PQ）的并行 Semantic ID 虽支持单步前向预测以提升效率，但各子空间独立量化会丢失物品空间中原本存在的层次依赖关系。
  <br>**核心方法**：提出 Cuber 框架以兼顾并行解码效率与层次结构：先用支持残差与乘积量化递归组合的 RPQ-Tree 构建带层次依赖的并行码本，再通过几何感知嵌入初始化将量化树结构迁移至词表嵌入，并利用部分树预测挖掘递进难负样本进行渐进训练。

- **[Order-Marginalized Generation of Semantic and Collaborative IDs for Generative Recommendation](https://openreview.net/forum?id=Lg1FLMXfR8)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：当生成式推荐将语义与协同信息分别量化为两条独立标识链时，跨链 token 的生成顺序本质上仅构成偏序关系，而自回归模型强行指定的固定序列化顺序会损害推荐性能。
  <br>**核心方法**：提出顺序边缘化框架 LatticeRec，将跨链序列化顺序视为潜变量：以两条标识链已揭示的前缀定义规范状态，将等价交互前缀的不同交错路径归并到紧凑晶格中，进而利用动态规划无需枚举路径即可精确边缘化所有合法生成顺序，并结合覆盖率感知训练防止路径退化。

- **[T-RoPE: Time-Aware Rotary Position Embedding for Sequential Recommendation](https://openreview.net/forum?id=WxTDDTWgDh)** — 🔥 **3.00** (`2;3;3;4`) · `📎 Adjacent`
  <br>**问题与动机**：生成式推荐沿用 RoPE 仅编码交互索引，忽略了时间间隔与多尺度周期规律；且即便将时间戳代入标准 RoPE，其时间平移不变性仍使其无法感知季节等绝对时序语境。
  <br>**核心方法**：提出时间感知旋转位置编码 T-RoPE，在保持标准 RoPE 接口与线性计算开销的同时，用基于时间戳的角度、可学习时间系数、多尺度频率库、偏移查询对齐及非平稳键旋转替代纯索引旋转，从而打破时间平移不变性以捕捉多尺度行为周期。

- **[The Next Recommendation Is a Direction: Discovering High-Value Semantic Opportunities Beyond User History](https://openreview.net/forum?id=FfRlG0JV9Q)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：传统推荐系统局限于在已有候选中挑选下一物品，而在兴趣探索与生成式推荐场景中，更前置的关键问题是如何先在连续语义空间中定位尚未触达的高价值探索方向。
  <br>**核心方法**：提出群体锚定的连续方向搜索框架 NORTH：先从群体反馈中学习行为表征并结合用户短时历史生成个性化方向评分；再由策略网络从高潜群体锚点出发决策停留或移动并提出连续语义位移，随后在固定规模真实物品核心内落地评估方向价值。

- **[From Next-Item to Multi-User Generation: Reformulating Cold-Start Recommendation via Parallel Generative Discrete Diffusion](https://openreview.net/forum?id=ESUfjmahnd)** — ⭐ **2.80** (`2;2;3;3;4`) · `📎 Adjacent`
  <br>**问题与动机**：传统以用户为中心的推荐在冷启动下因反馈稀疏易陷入曝光僵局；而直接转向以物品为中心生成种子用户，又面临用户群体多模态分布与非序列特性带来的归纳偏置错配。
  <br>**核心方法**：将冷启动重构为以物品为中心的多用户生成任务，提出并行生成离散扩散模型 PD²：利用置换不变掩码离散扩散直接建立物品内容到潜在用户群体的非自回归映射，并设计间隔感知时空编码捕捉群体兴趣演化，实现多兴趣群组前瞻预测与高效并行解码召回。

- **[COIN: Collaborative Intent for Efficient Reasoning in Native Generative Recommendation](https://openreview.net/forum?id=GtnIwYNXOM)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：引入推理虽能提升生成式推荐效果，但原生推荐模型缺乏自然语言接口，难以像 LLM 那样自然表达中间推理步骤；若依赖外部 LLM 监督、强化学习或循环精炼又会带来过高开销。
  <br>**核心方法**：提出轻量级先规划后执行插件框架 COIN，从交互中学习粗粒度协同意图空间并以单 token 表达推理计划；训练阶段由轻量预测器提供候选意图，通过不确定性感知迁移损失以纯 next-token prediction 联合训练生成器，推理时仅额外生成单个意图 token 即可完成规划与 Semantic ID 预测。

- **[Codes for Representation, Items for Prediction: Rethinking the Learning Interface of Semantic-ID Recommendation](https://openreview.net/forum?id=Jeo0c7YwbA)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：现有 Semantic ID 生成式推荐通常将共享离散码既用于物品表征又作为自回归预测目标，但自回归树路径在 teacher forcing 下仅直接监督目标分支，非目标子树内部条件概率缺乏当前样本的直接监督。
  <br>**核心方法**：基于“编码用于表征、物品用于预测”的解耦原则提出 Next-item Representation Prediction（NRP）框架，将共享 Semantic ID 嵌入组合为完整物品表征，并在无需独立物品嵌入表的情况下直接优化整物品级排序得分与全库精确打分。

- **[GReCF: Generative Recommendation via Continuous-Space Collaborative Filtering](https://openreview.net/forum?id=8KmbGvhpIO)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：生成式推荐旨在突破固定目录限制生成契合用户演化偏好的新颖物品，但现有方法难以在连续内容空间中兼顾对历史偏好的忠实还原与超越已观测历史的可控协同外推。
  <br>**核心方法**：将生成式推荐建模为连续物品空间中的协同偏好场补全问题，在图像模态提出无参考框架 GReCF：抽取自适应多兴趣主题并通过残差偏好注意力注入预训练扩散模型，再结合跨用户共享训练与掩码兴趣训练学习主题共现以支持协同外推，同时构建合成数据与外推评测协议。

- **[Generalize or Remember? Rethinking Generative Recommendation from a Data-Centric Perspective](https://openreview.net/forum?id=v3XsDN0NWx)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · [`arXiv:2612.28748`](https://arxiv.org/abs/2612.28748)
  <br>**问题与动机**：基于 Semantic ID 的生成式推荐侧重通过共享编码实现跨物品泛化，却忽略了跨用户高频复现交互模式的记忆复用；强行专精记忆会损伤泛化能力，且记忆与泛化样本的梯度在训练中经常冲突。
  <br>**核心方法**：提出数据视角的记忆驱动同策略自蒸馏框架 MemOPSD：按目标转移是否受跨用户复现行为支撑划分记忆与泛化子集，先在复现交互上训练记忆专家教师，再沿学生自身自回归生成的 Semantic ID 轨迹执行同策略蒸馏，仅向记忆样本选择性迁移知识并保留全量原始生成目标。

- **[Navigating User Behavior toward Personalized Multimodal Generation](https://openreview.net/forum?id=w2E7caNs70)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：现有 AIGC 流水线预设了精细的创作指令，但用户很少能主动描述视觉细节，而从交互历史生成可执行创作指令的过程既缺乏真实指令监督，又缺少将指令质量反向绑定用户意图的反馈信号。
  <br>**核心方法**：提出 NaviGen 框架：先在演化引导阶段通过演化搜索发掘“交互历史—偏好推理—创作指令”轨迹，制造自监督样本供模型蒸馏指令撰写能力；再在闭环对齐阶段优化三角自洽奖励，耦合所写指令、模型偏好预测与目标物品语义以锚定用户意图。

- **[RIGC: A Recommendation-Informed Foundation Model for Personalized Multimodal Content Generation](https://openreview.net/forum?id=Hv5cgCpQ6r)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：现有个性化多模态生成多采用“推荐压缩表征+冻结生成器渲染”的级联流水线，中间瓶颈导致生成阶段丢失细粒度用户上下文而退化为静态渲染，且统一模型内检索与多模态生成存在目标冲突与跨模态信用分配困难。
  <br>**核心方法**：提出统一混合 Transformer 基座模型 RIGC，让推荐检索与文本、图像生成共享同一注意力上下文以实现用户信息无损流动；通过多阶段对齐课程向原生多模态模型渐进注入推荐能力，并引入 Nested-GRPO 分层采样各模态并估计边际优势，解决跨模态联合反馈的信用分配难题。

- **[Residual Trajectory Distillation for Generative Retrieval](https://openreview.net/forum?id=9xeLf4RXlj)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：在基于残差量化的生成式检索中，标准训练仅监督最终选中的硬 Semantic ID 编码而丢弃了量化过程中的残差轨迹，导致不同码字偏好坍缩为相同目标，且后续量化信息无法提前指导早期解码。
  <br>**核心方法**：提出残差轨迹蒸馏框架 ResTD，在不改变原有检索索引与推理流程的前提下，将冻结的残差量化索引器视为过程教师，把每层由残差诱导的码字软偏好分布蒸馏至解码器中间状态，使解码早期就能感知后续量化决策并保留细粒度区分度。

- **[SPRINT: Single-Step Generative Recommendation via Average Probability Velocity](https://openreview.net/forum?id=mhdCRhvKOV)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · [`arXiv:2609.34306`](https://arxiv.org/abs/2609.34306)
  <br>**问题与动机**：基于 Semantic ID 的生成式推荐无论采用自回归逐词解码还是多轮精炼的非自回归解码，单次推荐都需多次前向传播，高延迟开销难以满足工业级推荐系统的实时响应要求。
  <br>**核心方法**：从“平均概率速度”视角将离散 token 生成刻画为概率流并证明其由各位置平均生成概率决定，提出单步生成模型 SPRINT，用双向 Transformer 在单次前向传播内并行预测全部 Semantic ID token 概率，并结合 token 级与 SID 级双层流对比目标恢复编码间的连贯性。

- **[Scale-aware Identifiers for Generative Recommendation](https://openreview.net/forum?id=Zinxc0GU6h)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：现有残差量化构建 Semantic ID 时每层直接减去所选码字而忽略投影幅度，容易产生非正交、非最小范数的残差，导致跨层级语义分解冗余及较高的标识碰撞率。
  <br>**核心方法**：提出尺度感知残差量化（SRQ），计算残差在所选码字上的投影幅度并按该尺度减除，以获得正交且最小范数的残差；进一步将连续投影幅度通过分位数离散化为幅度 token，与码字 token 共同构成尺度感知标识符 SIGER，可适配两阶段、端到端及 LLM 后训练范式。

- **[When History Misleads: Asymmetric Margin Supervision for Instruction-Guided LLM Generative Recommendation](https://openreview.net/forum?id=D7ukamunwM)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent` · [`arXiv:2610.02600`](https://arxiv.org/abs/2610.02600)
  <br>**问题与动机**：在指令引导的生成式推荐中，历史交互常会压过当前请求；但将单条历史删减效应转为监督时，最具影响力的历史未必支持目标物品，且删去误导历史可能使竞品得分涨得比目标更多，仅抬高目标得分无法保证排序更优。
  <br>**核心方法**：提出非对称干预引导间隔监督（AIMS）：训练时用冻结参考模型为已正确排序的样本寻找能同时提高目标得分及其相对边界竞品间隔的历史删减方案，并以完整历史为输入，采用仅经竞品得分回传梯度的非对称间隔损失联合交叉熵优化；推理无需搜索或删改历史。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（10 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[Contextual Cascade Browsing Bandits](https://openreview.net/forum?id=O3x53JdSlh)** — 🔥 **3.33** (`3;3;4`) · `📎 Adjacent`
  <br>**问题与动机**：在线推荐中用户常仅浏览列表前缀再做选择，既使最优序列求解成为组合难题，又在在线探索时面临“物品级乐观估计无法直接转化为序列级乐观收益”的理论障碍。
  <br>**核心方法**：提出结合级联浏览与多项逻辑选择模型（MNL）的上下文老虎机框架 CCBB，通过改进已有近似规划的排序步骤并分析序列结构获得更紧的最坏情况近似保证；在此基础上设计上置信界算法 CCBB-UCB，利用近似规划结构建立序列级乐观估计以完成在线学习与遗憾分析。

- **[DG-HCA: Dual-Granularity Hierarchical Credit Assignment for Generative Recommendation](https://openreview.net/forum?id=I1RvKeAgPO)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：带显式推理的生成式推荐多采用序列级强化学习，将单一结果优势广播至整条输出，在生成层次化 Semantic ID 时易因粗粒度信用分配引发前后缀决策信号冲突。
  <br>**核心方法**：提出双粒度层次信用分配框架 DG-HCA，基于受限束搜索的检索反馈优化策略：在推理轨迹粒度上依据检索排序质量分配推理信用；在 Semantic ID 动作粒度上沿真实目标路径计算相对优势，并在束搜索偏离目标时通过目标路径恢复机制补充监督。

- **[Ground the Past to Predict the Future: Optimizing Natural-Language User Representations Without Downstream Supervision](https://openreview.net/forum?id=TzZvCk47Wf)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：LLM 生成的自然语言用户画像常对历史行为过度推断或失真，而现有优化方法普遍依赖未来交互的下游监督，忽略了“忠实贴合历史”本身作为无下游监督训练信号的潜力。
  <br>**核心方法**：从内聚性、对齐度与真实性三个维度将画像的“历史忠实度”量化为奖励函数，在不引入任何下游推荐监督的情况下，采用分组 DPO 对画像生成器进行偏好优化，使其学会仅基于行为日志生成不编造、高保真的自然语言用户表征。

- **[IntExpo: Exploring Diverse Target Intents for Cross-Domain Recommendation](https://openreview.net/forum?id=bQFObHOAfe)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：跨域序列合成通过源域历史补全目标域稀疏数据，但具有相似可迁移偏好的用户往往伴随不同的目标域意图，现有方法仅生成单一趋同序列，导致“目标意图坍缩”。
  <br>**核心方法**：提出 IntExpo 框架拆解为三部分：先用判别器引导的强化学习从源域历史提取可迁移偏好画像；再借助相似画像用户的真实意图轨迹监督意图生成器学习目标意图分布；最后由行为生成器结合画像与多样化意图轨迹合成多条合理的目标域交互序列。

- **[RPSD: Retrieval-Privileged On-Policy Self-Distillation with Optimal Transport](https://openreview.net/forum?id=7ah1goQmsX)** — 🔥 **3.00** (`2;3;4`) · `📎 Adjacent`
  <br>**问题与动机**：基于 GRPO 等强化学习的 LLM 序列推荐存在双重局限：序列级奖励由全句 token 均摊导致信用粗糙，且监督信号仅源于单个用户而缺乏跨用户协同模式。
  <br>**核心方法**：提出检索特权在策略自蒸馏框架 RPSD：先利用时间感知最优传输跨用户比对交互轨迹并经多样性筛选，为教师模型检索相似用户的协同轨迹作为特权证据；再通过教师与学生在同策略生成响应上的 token 级置信度差异，将序列级优势精细重塑为 token 级信用信号。

- **[Don’t Let Bandit Feedback Pull Continual LLM-Recommender Updates Off Target](https://openreview.net/forum?id=cFOUBOLS88)** — ⭐ **2.75** (`2;3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：基于 LLM 的生成式推荐在部署后持续更新时只能获取策略塑形后的上下文老虎机反馈：未曝光物品缺失观测引发曝光偏差，且无点击反馈兼具真实不感兴趣与外部漏曝的歧义性。
  <br>**核心方法**：提出锚定老虎机策略优化框架 ABPO：将线上历史实际曝光物品作为锚点嵌入 GRPO 采样组以校准相对优势，并对锚点应用自归一化 IPS 纠正曝光偏差；同时利用模型自身输出置信度加权衰减歧义无反馈的惩罚，避免错误更新偏移目标。

- **[MERA: Matrix-Entropy Reranking Actor-Critic for Sequential Recommendation](https://openreview.net/forum?id=VZnSpEBANv)** — ⭐ **2.75** (`2;3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：序列重排需在离散有序展示列表空间中决策，现有方法多先优化代理分数或潜在控制变量再启发式解码，导致优化目标与最终展示动作接口之间存在严重错配。
  <br>**核心方法**：提出 MERA 框架，将序列重排建模为物品-槽位“展示或丢弃”分配的马尔可夫决策过程并构建矩阵熵正则化 Bellman 算子；通过 KKT 分解把策略优化拆分为内层 Sinkhorn 熵传输求解与外层经 Gumbel-Hungarian 采样评论家梯度引导的分数对齐。

- **[When Negative Advantages Are Unreliable: Risk-Calibrated Negative Suppression for Generative Recommendation](https://openreview.net/forum?id=slOOhYwTWQ)** — ⭐ **2.75** (`2;3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：生成式推荐采用 GRPO 等强化学习训练时，往往抑制负优势样本；但训练期的观测反馈并不完整，大量真正符合用户兴趣却未曾曝光的候选会被误判为负优势而遭错误打压。
  <br>**核心方法**：提出风险校准负优势抑制方法 RCNS：基于“观测检索排名越靠前的负优势样本越可能发生正负号冲突”这一可观测规律，在不反转优势符号的前提下沿检索排序分配连续衰减系数；并利用留出验证反馈在给定风险预算下离线校准全局衰减参数，直接用于策略训练。

- **[Heterogeneity-Aware Value Learning for Long-Term Recommendation](https://openreview.net/forum?id=3J14rTUf07)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：在优化长期收益的强化学习推荐中，稀疏个体历史迫使模型通过共享价值函数跨用户迁移知识，但异质交互动态会导致局部更新扭曲其他用户的价值估计，且误差会随 TD 自举传播。
  <br>**核心方法**：提出异质性感知价值学习框架 HAVL：先依据估计的期望奖励、续留概率及后继状态特征对交互轨迹进行分组以刻画底层交互动态，再在转移受限价值学习中基于各组参考 TD 损失约束对 Critic 参数更新做最小化修正，抑制跨群组负迁移。

- **[MOGR: Multi-Objective Generative Recommendation via Objective-Conditioned Distillation and Listwise Generative Policy Optimization](https://openreview.net/forum?id=bcyzcxbGMI)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：单次自回归生成整条列表的生成式推荐常将点击、阅读、深度互动等异质目标混入单一训练信号，引发目标间冲突，且模型难以自主决定列表不同位置应服务何种目标。
  <br>**核心方法**：提出多目标生成式推荐框架 MOGR 与目标感知码本 OBRQ，单解码器在每个位置先生成目标任务 token 再生成 Semantic ID；训练先通过目标条件蒸馏（OCD）将各单目标专家无冲突融入共享解码器，再用列表级生成式策略优化（LGPO）在凹奖励下协调各位置的目标分配。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（6 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[Learning Predictive Event States for Sequential Modeling and Recommendation](https://openreview.net/forum?id=QNX4J9JiS5)** — 🔥 **3.33** (`3;3;4`) · `📎 Adjacent`
  <br>**问题与动机**：传统序列推荐依赖因果下一 token 预测（NTP）训练模型，但单纯的下一交互目标无法显式规定每个因果状态应当编码并可访问哪些事件级或未来上下文信息。
  <br>**核心方法**：提出事件状态预测（ESP）框架，在保留 NTP 推理路径的同时引入事件内与事件间两类预测目标：分别由观测前缀预测所属事件摘要、由事件结束池化状态预测下一事件，并借助指数移动平均编码器构造历史条件目标进行单正例对比监督。

- **[Improving Shapley Data Valuation for Recommendation Systems by Debiasing Popularity](https://openreview.net/forum?id=gohXxOLjub)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：隐式反馈推荐日志受曝光非随机缺失（MNAR）影响，使朴素 Shapley 数据估值将高曝光误判为高相关性，导致价值归因向热门物品倾斜甚至颠倒长尾与热门物品的价值排序。
  <br>**核心方法**：提出去偏 Shapley 估值框架 SHADE：先在数据点层面引入基于逆倾向或双重稳健估计的曝光去偏校正，消除日志策略造成的流行度偏差，再代入闭式 KNN-Shapley 递归求解合作博弈价值，从而为低曝光乃至未曝光物品恢复合理的数据估值。

- **[LIFT: A Lifecycle-aware Interaction Factorization Transformer for Unified Retrieval and Ranking](https://openreview.net/forum?id=wZ1H37pwNV)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：级联推荐系统中的召回与排序阶段共享同一用户历史，但两阶段在单次交互中所能观测到的上下文信息与建模粒度截然不同，传统方法难以兼顾表征共享与阶段信息隔离。
  <br>**核心方法**：提出生命周期感知交互分解 Transformer（LIFT），将每次交互按因果顺序拆分为请求、物品、上下文和动作四个状态序列；结合角色条件注意力与轻量级 Pre-LN 偏置建模统一序列，使召回端读取请求状态、排序端读取上下文状态，实现统一序列建模下的阶段解耦。

- **[Debiasing Message Passing to Mitigate Popularity Bias in GNN-based Collaborative Filtering](https://openreview.net/forum?id=xwPfiYH3I5)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：GNN 协同过滤在交互图上进行高阶消息传递时，倾斜的交互分布会被反复聚合放大而压制长尾物品；现有重加权或因果去偏未直接作用于聚合过程，而已有聚合内加权多依赖静态启发式或不稳定嵌入估计。
  <br>**核心方法**：提出在消息传递阶段直接抑制流行度放大的框架 DPAA：一方面基于表征感知的流行度信号分配交互级权重，并通过预训练嵌入向演化嵌入的平滑过渡稳定训练；另一方面引入层级加权机制放大高阶邻域传播，发掘长尾及低曝光物品的远距离交互信号。

- **[Taming Continuous Location Tokens for Generalized Next Point-of-Interest Recommendation](https://openreview.net/forum?id=cFDtBxImIs)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：现有下一兴趣点（POI）推荐方法多为每个地点分配离散独立嵌入，割裂了地理空间邻近关联，导致模型无法将学到的访问规律泛化迁移至训练阶段未见过的周边新地点。
  <br>**核心方法**：提出融合连续空间表征的序列推荐框架：先利用随机傅里叶特征（RFF）将经纬度坐标编码为连续位置 token，再由因果 Transformer 根据历史签到序列直接预测连续位置表征，同时通过调节 RFF 频率带宽权衡平滑空间先验与精细坐标记忆。

- **[Understanding and Mitigating Bias in MLLM-based Recommender Systems](https://openreview.net/forum?id=WHHqkNG8Yn)** — ⭐ **2.67** (`2;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：多模态大语言模型（MLLM）正被广泛用作推荐基座，但其中潜藏偏见的来源尚不明确，如何在不付出高昂全量重训练代价的前提下精准定位偏见成因并加以消除是亟待解决的难题。
  <br>**核心方法**：提出基于因果概念效应的偏见溯源与消除框架 TRACE：先构建“训练样本—模态特定概念—推荐结果”三层因果中介链影响模型，将结果偏见归因至个体训练样本；再据此沿识别出的偏见方向部署偏见样本抑制、纠偏对增强及二者融合的高效参数更新算子。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（4 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[UserArena: Benchmarking Interactive User Simulation for Long-Horizon Shopping Agents](https://openreview.net/forum?id=E3oxNn1S47)** — 🔥 **3.33** (`3;3;4`) · `🤖 Core-Agent` · [`arXiv:2610.30932`](https://arxiv.org/abs/2610.30932)
  <br>**问题与动机**：购物智能体的策略开发与评估依赖能刻画长程交互环境与用户动态反馈的用户模拟器，但现有基准缺乏长程细粒度真实用户轨迹，且难以支持轨迹级评估与线上效果一致性验证。
  <br>**核心方法**：构造真实电商交互基准 UserArena，配套环境与从输出合法性、局部决策到序列行为、个性化及结果效用的五级评测体系；同时提出在策略轨迹蒸馏方法 OPTD，利用轨迹级意图在学生生成的交互轨迹上提供稠密教师信号以提升长程 User Simulator 保真度。

- **[SimPersona: Learning Discrete Buyer Personas from Raw Clickstreams for Grounded E-commerce Agents](https://openreview.net/forum?id=e7DIU2hXBJ)** — 🔥 **3.00** (`2;3;4`) · `🤖 Core-Agent`
  <br>**问题与动机**：基于 LLM 的电商网页智能体易坍缩为单一“平均买家”策略，而现有基于手工提示词的画像既脆弱又难以扩展，无法真实反映不同商户下买家群体的异质分布特性。
  <br>**核心方法**：提出 SimPersona 框架，利用行为感知的 VQ-VAE 从原始点击流日志中学习离散买家类型空间及商户级经验码本分布，并将各买家类型映射为紧凑画像 token 用于微调浏览轨迹上的购物智能体；推理时仅需单次前向编码或按码本分布采样即可赋予智能体差异化买家行为。

- **[MosaicRec: Diagnosing Specification Grounding and Set Construction in Recommendation Agents](https://openreview.net/forum?id=kWfyqJ8dkd)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent`
  <br>**问题与动机**：推荐智能体需结合用户历史、目录和外部工具构造同时满足多约束的推荐集合，而仅看端到端成功率无法区分其约束解析是否正确、集合构造是否合规，还是仅靠后续容错掩盖了前序错误。
  <br>**核心方法**：提出两阶段解耦评测基准 MosaicRec，将检索后流程拆分为规范落地与集合构造，针对单义可执行显式请求配对求解器认证的可行规范；通过交叉组合预测/标准规范与模型/精确构造器、反例搜索安全校验及缓存对照执行，实现逐阶段诊断与跨阶段交互分析。

- **[RPCBench: A Benchmark for Proactive Premise Critique in LLM-based Recommendation](https://openreview.net/forum?id=FlVspU2igD)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent` · [`arXiv:2609.00918`](https://arxiv.org/abs/2609.00918)
  <br>**问题与动机**：现有 LLM 推荐评测多聚焦排序、生成或偏好满足，而既有错误检测基准又缺乏推荐场景的上下文与候选证据支撑，难以检验交互式推荐助手识别并处理有缺陷用户请求的能力。
  <br>**核心方法**：构建面向上下文证据的推荐前提批判评测基准 RPCBench，覆盖五个推荐领域及十类前提错误，每条样本配对可见推荐上下文与受损查询；并设计细粒度评测框架，从主动检测、错误定位、检后处理策略与证据忠实度四个维度综合评估模型能力。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（1 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[FedGReS: Federated Generative Recommendation via Global Semantic-ID Relation Sharing](https://openreview.net/forum?id=L4p6rtOY60)** — 🔥 **3.00** (`3;3;3`) · `📎 Adjacent`
  <br>**问题与动机**：跨孤岛联邦生成式推荐中，用户交互留存本地且各端偏好异质、共享用户历史割裂，致使仅靠参数聚合难以学到跨客户端的物品序列转移规律。
  <br>**核心方法**：提出 FedGReS 框架，在不共享用户标识与交互序列的前提下，聚合各客户端首层 Semantic ID 的转移与共现计数构建全局关系图；本地建模时通过图传播与门控残差注入将全局关系特征融入历史物品的首层编码表征，并与完整 Semantic ID 生成目标联合训练。
