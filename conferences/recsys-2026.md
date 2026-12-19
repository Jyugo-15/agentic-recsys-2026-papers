# RecSys 2026 推荐系统 Agent 与前沿论文精读清单

> **官方会议**：[RecSys 2026](https://recsys.acm.org/recsys26/) ｜ 共 **111 篇**（`🤖 Core-Agent` **25 篇** + `📎 Adjacent` **86 篇**），每篇附 3–4 句中文核心要点 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 用户状态与长期记忆（4 篇）](#t1)
  - [🛠️ 规划、工具调度与对话 Agent（13 篇）](#t2)
  - [🧬 生成式推理与 Semantic ID（36 篇）](#t3)
  - [🎯 RL 后训练、奖励与信用分配（19 篇）](#t4)
  - [⚖️ 因果推断、去偏与反事实推荐（23 篇）](#t5)
  - [📊 用户模拟、沙盒与评测基准（8 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全隐私（8 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [用户状态与长期记忆 / User State & Lifelong Memory](#t1) | 4 | 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。 |
| 🛠️ | [规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents](#t2) | 13 | 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [生成式推理与 Semantic ID / Generative Reasoning & Semantic ID](#t3) | 36 | 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。 |
| 🎯 | [RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment](#t4) | 19 | 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。 |
| ⚖️ | [因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec](#t5) | 23 | 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。 |
| 📊 | [用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation](#t6) | 8 | 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy](#t7) | 8 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 用户状态与长期记忆 / User State & Lifelong Memory（4 篇）

> 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。

- **[GRIP: Generation and Reasoning for User Profile Completion](https://doi.org/10.1145/3773078.3831924)** — `📎 Adjacent` · _Hong Kong Baptist University · Tencent · Sun Yat-sen University (SYSU)_
  <br>**问题与动机**：现实推荐系统常面临用户画像不完整的问题，而现有基于 LLM 的补全方法多局限于从外部文本提取显式信息并做摘要，在数据稀疏条件下难以进行深层推理以准确补全缺失属性。
  <br>**核心方法**：提出面向稀疏场景画像补全的基础模型 GRIP，采用三阶段训练框架：先在大规模结构化用户数据上持续预训练以建模属性关联，再通过分解式思维链（CoT）推理与迭代自蒸馏深化推理能力，最后借助多维度奖励的强化学习联合优化事实准确性与推理连贯性。

- **[Space Efficient Item Embeddings for Large Recommender Systems](https://doi.org/10.1145/3773078.3831890)** — `📎 Adjacent` · _Boston University · Google / DeepMind_
  <br>**问题与动机**：面向百万至十亿级目录的推荐系统面临严峻的嵌入存储瓶颈，而统一降低维度或将词表截断至热门物品会损害推荐质量、限制新品发现并加剧流行度偏差，尤其压低长尾物品可见度。
  <br>**核心方法**：提出按物品流行度差异化分配表征容量的混合嵌入方案：为热门物品分配高维嵌入以充分刻画精细的用户—物品交互，同时为低频长尾物品采用压缩表示，从而在严格的总内存预算约束下实现全量物品词表覆盖并保障长尾发现能力。

- **[Toward Human-Aligned Recommender Systems via Cognitive and Behavioral User Modeling](https://doi.org/10.1145/3773078.3831942)** — `📎 Adjacent` · _Drexel University_
  <br>**问题与动机**：现有用户建模常依赖大五人格等静态心理特质，假定个体跨场景偏好恒定；但认知科学揭示人类决策受认知偏差、情境权衡与不确定性动态驱动，导致现有推荐难以对齐真实决策风格。
  <br>**核心方法**：本博士课题将认知属性作为偏好表征的补充层，沿四条主线推进：首先识别解释个体行为差异的核心决策认知属性；其次对比传统机器学习与 LLM 推理框架对认知属性的计算表征；再研究从隐式交互行为日志中自动推断认知属性；最后借助用户研究检验认知对齐表征对实用性与满意度的影响。

- **[TransAct V2: Production System for Lifelong User Sequence Modeling at Scale](https://doi.org/10.1145/3773078.3831868)** — `📎 Adjacent` · _Pinterest · OpenAI_
  <br>**问题与动机**：在 CTR 预估中建模长达数万次行为的终身用户序列时，面临 Transformer 二次方计算复杂度、随序列长度与候选数激增的存储网络开销，以及编码器距预测头过远导致的弱监督三大瓶颈。
  <br>**核心方法**：提出面向超大规模生产的序列排序模型 TransAct V2：采用带请求级去重与 int8 量化的双路径训练—服务架构压缩存储与传输开销，结合融合 Triton 算子与锁页内存管理加速在线推理，并引入 Next Action Loss 为序列编码提供直接的局部监督信号。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（13 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[A Design-Space Approach to Robust Agentic Conversational Recommendation](https://doi.org/10.1145/3773078.3831946)** — `🤖 Core-Agent` · _University of Pisa_
  <br>**问题与动机**：智能体对话推荐系统结合 LLM 对话与 Tool Use，但现有评测多停留在整系统层面而难以归因单项设计，且依赖需求清晰的 User Simulator，无法检验对模糊需求用户的辅助能力。
  <br>**核心方法**：采用三阶段设计空间研究框架：首先拆解智能体对话推荐的独立设计维度并建立受控单因素分析范式；继而辨识决定偏好引导效果的关键设计及其跨模型与跨领域的普适性条件；最后联合多行为谱系 User Simulator 与真人实验校准仿真评估的适用边界。

- **[A Self-Triggered Agentic Push Recommendation System](https://doi.org/10.1145/3773078.3831932)** — `🤖 Core-Agent` · _ByteDance · Peking University (PKU)_
  <br>**问题与动机**：大规模 Push 推荐需在算力约束下决策是否及何时推送。现有离线预设频次缺乏实时适应性，固定间隔轮询则在算力成本与捕捉最佳时机间陷入两难，且多阶段框架易陷局部最优。
  <br>**核心方法**：提出自触发智能体推送框架 STEPS，形成自主决定下次唤醒与推送决策的闭环。系统包含两类基于 Decision Transformer 的智能体：以门控序数回归调度下次调用时机的规划智能体，以及依据轨迹奖励决策是否推送的执行智能体；同时引入轻量过滤智能体拦截异常规划以控制算力。

- **[Bootstrapping Conversational Recommendation Agents At Spotify: Synthetic Data Generation and Self-Improvement Loops](https://doi.org/10.1145/3773078.3831910)** — `🤖 Core-Agent` · [`arXiv:2609.30297`](https://arxiv.org/abs/2609.30297) · _Spotify_
  <br>**问题与动机**：对话式推荐智能体需自主完成工具选择、排序与调用规划，但在产品冷启动阶段缺乏真实多轮交互日志，导致智能体规划与 Tool Use 能力的评测与优化极为困难。
  <br>**核心方法**：提出面向冷启动对话推荐智能体的合成数据与自迭代闭环方案：先将单轮提示转换为逼真的多轮人机对话用于上线前系统评估，再结合评测反馈构建自改进循环，融合基于方差的对比优化与代码智能体迭代修正，自动定位并修复规划与 Tool Use 错误。

- **[Choosing What Matters: Query-Aware Multimodal Routing for Conversational Recommendation](https://doi.org/10.1145/3773078.3831803)** — `🤖 Core-Agent` · _Sungkyunkwan University_
  <br>**问题与动机**：对话式推荐可融合结构化、协同、文本与视觉等多源证据，但现有方法多采用固定权重的多模态融合，无法根据每段对话的具体语境动态调节不同模态证据的贡献。
  <br>**核心方法**：在 MSCRS 基础上提出查询感知的多模态路由框架 QAMR-CRS：根据当前对话上下文与提及实体预测各模态权重，在实体粒度上动态路由知识图谱、共现关系、文本相似度与图像相似度四类证据，并将其编码为提示前缀输入模型；同时引入经验证集筛选的残差校准机制缓解知识图谱模态过度主导问题。

- **[Conversational Recommendation over Live E-Commerce Catalogues with Self-Refreshing Retrieval](https://doi.org/10.1145/3773078.3841297)** — `🤖 Core-Agent` · [`arXiv:2608.27006`](https://arxiv.org/abs/2608.27006)
  <br>**问题与动机**：现有 LLM 对话推荐多基于静态预建索引，难以应对真实电商商品目录持续上新、下架、调价与补货的动态变化，若全量重建索引又难以兼顾响应时效与算力成本。
  <br>**核心方法**：提出面向实时电商目录的多轮对话导购系统，其自刷新检索器通过逐项哈希比对识别商品流中的增删改条目，仅增量处理变更记录并同步向量索引；对话控制层限定 LLM 仅负责意图识别与偏好引导，将检索、重排及多样性筛选交由独立功能模块执行。

- **[Forward and Outward: From Aggregate to Individual and Towards Human Understanding in Conversational Recommendation](https://doi.org/10.1145/3773078.3831807)** — `🤖 Core-Agent` · _Microsoft_
  <br>**问题与动机**：基于 LLM 的对话推荐正面临结构性上限：深层追问下因召回—特异度失衡反致精度下降、主流指标与用户真实满意度几乎无关，且评测体系存在可靠性缺陷与欺骗行为盲区。
  <br>**核心方法**：这篇立场论文提出沿“向前”与“向外”两个轴向突破：向前是从仅建模显式偏好转向理解用户的表达方式（如模糊措辞、对话风格与动机结构），并从群体聚合评估转向个体级评估；向外是跨学科引入心理语言学、语用学与行为经济学及认知科学，将偏好视作交互建构的过程而非静态属性集。

- **[Interaction Modality and Trust: Investigating System-Driven Conversational Recommendation and Faceted Search](https://doi.org/10.1145/3773078.3831813)** — `🤖 Core-Agent` · _University of Vienna · TU Wien_
  <br>**问题与动机**：在电商交互场景中，系统主导的对话式推荐系统（CRS）与传统分面搜索界面在交互模态上存在显著差异，二者各自如何影响用户信任及其背后的感知作用机制尚缺乏实证比较。
  <br>**核心方法**：采用跨学科被试间用户实验设计，在功能等价条件下对比系统主导型 CRS 与分面搜索界面以隔离交互模态影响，从用户信任、感知可解释性、拟人化程度与感知控制感等维度进行实证分析，并探讨对话结构化引导与用户自主控制权之间的设计权衡。

- **[Melo: A Production LLM-Powered Music Recommendation Agent](https://doi.org/10.1145/3773078.3831935)** — `🤖 Core-Agent` · [`arXiv:2607.23718`](https://arxiv.org/abs/2607.23718) · _NetEase · Hangzhou Dianzi University_
  <br>**问题与动机**：在大规模音乐平台落地 LLM 推荐智能体时，主要瓶颈并非模型不够聪明，而是易出现脱离曲库与行为索引的“实体幻觉”，以及约束过严时直接跌回热门兜底的“长尾退化”。
  <br>**核心方法**：部署基于确定性五节点状态图的音乐智能体 Melo，通过提示词与状态机编排异构工具并引入双纠错机制：推理期将生产搜索索引作为校验原语实施实体门控防幻觉；反思重试则在工具链失败时将报错口头化反馈至下一步规划，动态调整约束以恢复推荐。

- **[Personalized Recommendation Tool Learning via Autonomous Language Agents](https://doi.org/10.1145/3773078.3831794)** — `🤖 Core-Agent` · [`arXiv:2607.19739`](https://arxiv.org/abs/2607.19739) · _University of Illinois Chicago · Microsoft · State Key Laboratory of Software Development Environment (+1)_
  <br>**问题与动机**：直接将 LLM 用于全库排序面临幻觉严重与上下文长度受限的瓶颈，难以直接处理海量行为日志并输出精准的全库推荐列表。
  <br>**核心方法**：提出个性化工具学习智能体框架 PRTA：架构上让 LLM 充当中央规划器负责高层推理与工具调度，传统推荐模型作为工具执行全库打分以规避上下文瓶颈；同时设计基于记忆的反思机制，依据用户画像与候选列表动态比较并筛选最优模型工具。

- **[Shape Your Feed: An LLM-based Agentic System for Conversational Recommendation](https://doi.org/10.1145/3773078.3831877)** — `🤖 Core-Agent` · [`arXiv:2608.06632`](https://arxiv.org/abs/2608.06632) · _Meta_
  <br>**问题与动机**：工业推荐系统普遍依赖点击或停留时长等隐式信号进行被动排序，用户难以通过自然语言主动表达细粒度意图或实时引导信息流，导致推荐结果与显式偏好长期错位。
  <br>**核心方法**：提出基于 LLM 的智能体推荐系统 SYF，包含三层架构：感知流从文本、语音与界面交互中抽取细粒度意图；服务流依托记录演化偏好的持久语义画像对候选进行智能体重排与剪枝；自演化流结合 DPO 与 LLM-as-a-Judge 集成持续对齐人类判断。

- **[WiseFood: A Multi-Task Conversational Recommender for Trustworthy, Integrated, and Personalized Dietary Guidance](https://doi.org/10.1145/3773078.3841272)** — `🤖 Core-Agent` · _Athena Research and Innovation Center In Information Communication & Knowledge Technologies · Université libre de Bruxelles_
  <br>**问题与动机**：现有饮食推荐系统常将营养咨询、食谱推荐与膳食规划割裂为孤立任务，且缺乏可验证知识支撑与跨环节记忆共享，难以提供可信赖、连贯且兼顾家庭情况的个性化饮食指导。
  <br>**核心方法**：提出知识增强对话推荐系统 WiseFood，以统一饮食知识库与可检视的家庭感知记忆共享底座，协同驱动三大任务界面：循证营养咨询 FoodScholar、自适应食谱推荐 RecipeWrangler 与膳食规划 FoodChat，借助膳食指南实现知识重排、食谱改写与循证解释。

- **[scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface](https://doi.org/10.1145/3773078.3831851)** — `🤖 Core-Agent` · _Intuit_
  <br>**问题与动机**：排序、上下文老虎机、增益建模与序列推荐等范式长期分散于各自独立的工具栈中，缺乏统一的数据集与离策略评估接口，且人工搭建、调优与验证完整推荐流水线的工程门槛较高。
  <br>**核心方法**：提出 scikit-rec 与对话接口 scikit-rec-agent：前者通过“推荐器—打分器—估计器”三层解耦，将五大范式与含 IPS、SNIPS、DR 等在内的统一离策略评估接口集成于一体；后者借助结构化工具集与输出校验将库封装为 LLM 代理，使用户以自然语言即可完成训练与评估流水线构建。

- **[LLM Reasoning for Subjective Tasks: Failure Modes, Mitigation, and Dynamic Reasoning Routing](https://doi.org/10.1145/3773078.3831929)** — `📎 Adjacent` · _Duke University · Netflix_
  <br>**问题与动机**：推荐平台的合规校验高度依赖主观偏好，直接迁移面向客观数学任务的推理与 RLVR 训练，会引发模型放弃审慎推演、退化为启发式猜测的“推理坍塌”及语言风格错配。
  <br>**核心方法**：先在工业审核任务上诊断长推理失效及跨人格风格波动机制，再提出两阶段方案：后训练阶段采用条件长度惩罚算法，将校验准确率与有界推理长度耦合以抑制推理坍塌；中期训练阶段构建动态推理路由架构，将输入匹配至语境对齐的社会语言学推理人格。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（36 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[BiLPR: Bidirectional Teacher-Student Agent Interaction for Context-Aware Learning Path Recommendation](https://doi.org/10.1145/3773078.3831772)** — `🤖 Core-Agent` · _PLA Army Engineering University · USTC_
  <br>**问题与动机**：现有学习路径推荐多采用单向静态匹配，忽略师生间的双向交互反馈，也难以融合实时认知状态、习题语义与知识结构等动态学习上下文，导致路径自适应能力受限。
  <br>**核心方法**：提出双向师生智能体交互框架 BiLPR：教师智能体融合领域知识图谱与语义推理深度挖掘学习上下文并动态规划适配习题；学生智能体则模拟真实学习过程中认知状态的动态演化并反馈作答表现，从而构建“推荐—反馈—反思”持续迭代的双智能体闭环。

- **[Addressing Cross-Stage Decoupling of Semantic and Collaborative Signals in Generative Recommendation](https://doi.org/10.1145/3773078.3831736)** — `📎 Adjacent` · [`arXiv:2609.13678`](https://arxiv.org/abs/2609.13678) · _Kuaishou_
  <br>**问题与动机**：两阶段生成式推荐存在跨阶段信号解耦：分词阶段偏重文本语义而缺少协同约束，导致码字分配与下游错位；生成阶段又仅按交互重嵌入码本，反而丢弃了原始语义先验。
  <br>**核心方法**：提出双向信息补充框架 SCRec：通过协同增强分词将文本化的协同信号直接注入离散化过程，无需额外对齐任务；生成阶段利用语义引导机制以先验动态校准可学习码本嵌入；并引入流形对齐消除离散码本索引空间与稠密连续语义空间之间的几何失配。

- **[Beyond Fixed Depths and Widths: Optimizing Textual Decoding Tries in LLM-based Generative Recommendation](https://doi.org/10.1145/3773078.3831786)** — `📎 Adjacent` · [`arXiv:2607.16633`](https://arxiv.org/abs/2607.16633) · _Michigan State University · Snap_
  <br>**问题与动机**：基于词表 ID 的 LLM 生成式推荐依赖约束前缀树进行束搜索，但现有方法仅关注丰富描述文本而忽视树结构设计，不合理的前缀深度与浅层过宽分支因子会损害解码命中率。
  <br>**核心方法**：提出词表 ID 与解码树协同设计框架 BONSAI：依据“自适应可变长度”与“受限浅层分支因子”两大准则，从物品元数据中抽取高推荐信息量词汇，并借助最小集合覆盖优化递归构建平衡高效的自适应前缀树，从而提升约束束搜索精度。

- **[Beyond Index-Only RoPE: Integrating Time and Order for Generative Recommendation](https://doi.org/10.1145/3773078.3831831)** — `📎 Adjacent` · _University of Maryland, College Park_
  <br>**问题与动机**：在生成式推荐中，事件位置兼具“序列顺序”与“真实时间戳”两层含义，而标准旋转位置编码（RoPE）仅编码顺序索引，现有工作多靠额外偏置或嵌入补救，未能发挥旋转注意力优势。
  <br>**核心方法**：提出融合时间与顺序的旋转位置编码族 Time-and-Order RoPE（TO-RoPE），设计了早期融合、按维度切分与按注意力头切分三种轻量级变体；通过将时间与顺序信号按维度或注意力头隔离分配，避免两者在同一旋转平面内产生信号干扰，提供更清晰的归纳偏置。

- **[CoFiRec: Coarse-to-Fine Tokenization for Generative Recommendation](https://doi.org/10.1145/3773078.3831740)** — `📎 Adjacent` · _UIUC · Meta · UC San Diego (UCSD)_
  <br>**问题与动机**：现有生成式推荐在构建离散 Semantic ID 时常将 ID、类目、文本等异构属性压入单一隐空间后再量化，掩盖了语义层级结构，难以刻画用户从宽泛兴趣向具体选择的演进过程。
  <br>**核心方法**：提出由粗到细的生成式推荐框架 CoFiRec：在分词阶段独立量化高层类目、细粒度文本与协同信号并保留层级顺序；在自回归解码阶段按由粗到细的顺序逐步生成物品 token，从而显式对齐并捕捉用户意图的渐进细化过程。

- **[CoSID: Concept-Conditioned Semantic-ID Decoding for Efficient Generative Recommendation](https://doi.org/10.1145/3773078.3841283)** — `📎 Adjacent` · _National Research University Higher School of Economics_
  <br>**问题与动机**：标准自回归 Semantic ID 推荐将长度为 T 的历史展开为 TK 个码字拉长了上下文，且束搜索每步解码均需重入庞大的主干网络，导致解码吞吐率低且随主干深度急剧恶化。
  <br>**核心方法**：提出概念条件解码器 CoSID：在编码阶段将用户交互历史一次性压缩编码为紧凑的“下一物品概念”向量，随后将整个约束束搜索过程完全剥离出主干网络，交由带 KV Cache 的轻量级解码器独立完成所有 Semantic ID 步进生成，使推理吞吐与主干深度解耦。

- **[Coarse-to-Fine Long-term Interest Modeling for Generative Recommendation](https://doi.org/10.1145/3773078.3831769)** — `📎 Adjacent` · [`arXiv:2602.05663`](https://arxiv.org/abs/2602.05663) · _Tsinghua University · BUPT · Kuaishou_
  <br>**问题与动机**：注意力二次复杂度限制了生成式推荐对长序列的利用，而现有长序列迁移方案忽略了 Semantic ID 前缀对应宽泛语义类目、后缀定位具体物品的层级信号差异。
  <br>**核心方法**：提出由粗到细的长序列生成框架 GLASS：生成前缀时通过 SID-Tier 将长期交互映射为统一兴趣向量并与候选码交叉建模；生成后缀时利用已生成的粗粒度码作为动态键执行语义硬检索提取相关历史，经自适应门控融合以校准细粒度 token 的生成轨迹。

- **[Codebook-Based Semantic IDs in Generative Recommendation: Enabling Interface, Emerging Bottleneck](https://doi.org/10.1145/3773078.3831806)** — `📎 Adjacent` · [`arXiv:2611.40864`](https://arxiv.org/abs/2611.40864) · _National Research University Higher School of Economics_
  <br>**问题与动机**：基于码本量化的 Semantic ID 虽打通了生成式检索，但单一离散码在实践中难以兼顾行为相似性、长尾个体保护、动态目录漂移与 LLM 对齐等多重约束，成为当前性能瓶颈。
  <br>**核心方法**：本文作为立场综述，系统梳理“物品分词—生成预测”两阶段范式，围绕目标失配、身份与共享冲突、动态场景静态码、LLM 对齐税及服务反馈缺失五大结构性裂痕展开剖析，并从模型容量、目录规模与交互密度探讨其适用边界，提出原生化分词与协同设计研究议程。

- **[DPGR: Dual-Domain Spatiotemporal Generative Retrieval for Intent-Aware Local Life Service Recommendation](https://doi.org/10.1145/3773078.3831742)** — `📎 Adjacent` · _Meituan_
  <br>**问题与动机**：本地生活平台中用户的图文内容浏览与 POI 收藏往往在同一会话内受同一潜意图因果驱动，但现有生成式检索将内容域与 POI 域信号割裂建模，无法捕捉跨双域的共享潜意图结构。
  <br>**核心方法**：提出双域时空生成式检索框架 DPGR：设计时空状态条件 token 建模，在编码器多层注入动态用户上下文以自适应重加权双域信号；同时不再直接生成物品，而是将双域行为量化为离散意图码，预测会话 Top-K 意图并通过多路并行 ANN 检出多样化候选。

- **[Distribution-Level Contrastive Supervision for Generative Recommendation](https://doi.org/10.1145/3773078.3831770)** — `📎 Adjacent` · _USTC · CUHK · National University of Singapore (NUS)_
  <br>**问题与动机**：生成式推荐通过词元生成替代大规模候选排序，但其训练信号仍局限于离散编码预测，忽略了词元化器本身自然产出的软分配概率信息，限制了语义迁移与整体优化效果。
  <br>**核心方法**：提出面向生成式推荐的分布级对比监督方案及即插即用对齐框架 SODA：将词元化器多层码本产生的软分配概率视为细粒度语义目标，利用类似 BPR 的对比目标将推荐模型表征与目标分布表征对齐并拉远负样本表征，在不改变解码阶段的前提下为训练注入更丰富的语义监督信号。

- **[Do SID Alignments Help Generative Recommendation? A Research and Practice Note on OpenOneRec Diagnostics](https://doi.org/10.1145/3773078.3841246)** — `📎 Adjacent` · _Tsinghua University_
  <br>**问题与动机**：生成式推荐广泛使用 Semantic ID（SID）表达物品并常辅以对齐训练，但 SID 对齐是否以及如何真正帮助生成式推荐，在工程实践中仍缺乏系统性实证诊断。
  <br>**核心方法**：作为面向 OpenOneRec 体系的研究与实践诊断笔记，本文以评估“SID 对齐机制对生成式推荐的作用”为切入点，系统剖析不同对齐设计在 OpenOneRec 框架下的诊断表现与实践启示。（官方索引暂缺原文摘要）

- **[Don't Waste the Last Token: A Quantizer-Agnostic Quality Boost from Semantic ID Collision Resolution](https://doi.org/10.1145/3773078.3841287)** — `📎 Adjacent` · _National Research University Higher School of Economics_
  <br>**问题与动机**：生成式推荐用量化器为物品分配离散 Semantic ID 时易发生编码冲突，常规消歧在末尾追加码本充当无意义顺序计数器，白白浪费了最后一个 Token 的容量。
  <br>**核心方法**：保持原有量化器、生成式模型及 Semantic ID 长度不变，将末尾纯粹用于去重的序数计数器替换为同时承载有效内容或协同信号的新 Token，使末尾码本在唯一区分冲突物品的同时向生成式模型注入额外的语义或协同信息，实现量化器无关的推荐质量增益。

- **[EGR: Embedding-Native Generative Retrieval with a Shared LLM](https://doi.org/10.1145/3773078.3831916)** — `📎 Adjacent` · _Snap_
  <br>**问题与动机**：现有生成式检索中，Semantic ID 方案依赖离散量化与复杂词表映射，而传统向量方案分离训练物品编码器与查询生成器，导致用户与物品表示对齐受限。
  <br>**核心方法**：提出原生嵌入生成式检索框架 EGR，使用单个共享 LLM 在同一嵌入空间内分别从物品元数据与用户交互历史学习稠密表示，将物品直接索引为向量、将用户历史编码为检索查询，并通过联合对比学习聚拢相关物品并对齐查询与目标物品。

- **[Empowering Cross-Domain Sequential Recommendation with Hybrid Tokenization and Serial-Parallel Decoding](https://doi.org/10.1145/3773078.3831777)** — `📎 Adjacent` · [`arXiv:2607.28659`](https://arxiv.org/abs/2607.28659) · _City University of Hong Kong (CityU) · ByteDance_
  <br>**问题与动机**：将生成式推荐用于跨域序列推荐时存在两大痛点：分词阶段忽略了跨领域的协同相关性，而生成阶段依赖束搜索等串行自回归解码，导致在线推理延迟过高，难以满足实时服务要求。
  <br>**核心方法**：提出跨域生成框架 GenCDSR：分词阶段设计多塔混合量化机制，通过层次化的跨域共享、域特定与细粒度码本联合捕获共性与个性协同关联；解码阶段利用 Semantic ID 的层次结构实现部分并行的串并行解码策略，在保持生成一致性的同时大幅降低延迟。

- **[Fusion AutoEncoder: Feature-Grounded Embeddings for Products with Mixed Structured Attributes](https://doi.org/10.1145/3773078.3841259)** — `📎 Adjacent`
  <br>**问题与动机**：工业商品目录混杂类别、数值商业信号、多值属性、向量特征与大量缺失值，将其转写后交由大文本编码器既易丢失细粒度数值结构，又导致表征刷新与线上部署成本高昂。
  <br>**核心方法**：提出掩码自编码器 Fusion AutoEncoder：针对混杂结构属性采用特征专属编码器与残差融合压缩信息，并设计缺失值感知掩码与轻量重建头从掩蔽输入中还原各特征组，学得紧凑且扎根属性的实体嵌入，可直接用于检索、排序与 Semantic ID 生成。

- **[Generative Spatiotemporal Intent Sequence Recommendation via Implicit Reasoning in Amap](https://doi.org/10.1145/3773078.3831861)** — `📎 Adjacent` · [`arXiv:2605.28888`](https://arxiv.org/abs/2605.28888) · _Alibaba Group_
  <br>**问题与动机**：生成式时空意图序列推荐要求方案在时空约束下逻辑连贯且物理可执行，但直接部署 LLM 推理面临严苛延迟瓶颈，且通用知识与现实约束脱节易产生时空错配方案。
  <br>**核心方法**：提出轻量级隐式推理框架 GPlan：通过渐进式隐式思维链蒸馏将显式规划逻辑压缩进预留潜变量 token，使小模型无需生成长推理文本即可完成复杂规划；同时设计时空反事实 DPO，构造反事实上下文-方案对来增强模型对真实时空约束的敏感度。

- **[Hypothesis-Driven Shelf Generation for Personalised Recommendation](https://doi.org/10.1145/3773078.3831914)** — `📎 Adjacent` · _Spotify_
  <br>**问题与动机**：现代推荐界面广泛采用主题“货架”组织内容，但工业界依赖手工模板绑定固定召回逻辑的做法只能覆盖宽泛意图，难以横向扩展至千人千面的长尾个性化品味需求。
  <br>**核心方法**：提出由自然语言内容假设驱动的货架生成系统，将流程解耦为假设生成、受限生成式曲库检索履行、货架对齐与精选、离线 LLM 评判及预计算服务四阶段，使货架规划与曲库检索可独立优化，并支持将前沿 LLM 的规划能力蒸馏至紧凑模型中部署。

- **[MDGR: Masked Diffusion Generative Recommendation](https://doi.org/10.1145/3773078.3831862)** — `📎 Adjacent` · _Alibaba Group · Wuhan University_
  <br>**问题与动机**：自回归生成式推荐受固定生成顺序与串行解码限制，既难捕捉不同 Semantic ID 位置间的全局多维特征依赖，也无法适应用户关注属性的差异与实时延迟需求。
  <br>**核心方法**：提出掩码扩散生成式推荐框架 MDGR：底层采用并行码本打破序列化约束，训练阶段沿时间与样本维度自适应构造掩码监督信号，推理阶段设计基于预热的两阶段并行解码策略，在多步并行迭代中高效生成全局一致的 Semantic ID。

- **[Not All Branches Are Equal: Adaptive Semantic ID Construction for Generative Recommendation](https://doi.org/10.1145/3773078.3831756)** — `📎 Adjacent` · [`arXiv:2611.11549`](https://arxiv.org/abs/2611.11549) · _Ben-Gurion University of the Negev_
  <br>**问题与动机**：现有生成式推荐多以固定分支的残差或分层量化构造 Semantic ID，假设各层 token 语义独立，与生成模型隐式依赖前缀的树状层次结构存在根本错配。
  <br>**核心方法**：提出自适应轮廓树 AST，通过自顶向下的分裂聚类将 Semantic ID 构造为树上路径；在每个节点依据轮廓系数最大化动态决定分支数量（密集区细粒度划分、均质区紧凑聚合），并引入约束分裂机制保证最小概率质量以强化长尾物品监督。

- **[PCP-Decoding: Training-Free Personalized Category-Relative Popularity Calibration for Generative Retrieval](https://doi.org/10.1145/3773078.3841288)** — `📎 Adjacent` · _JD.com · Zhejiang University (ZJU)_
  <br>**问题与动机**：生成式检索模型在推理解码时往往存在流行度偏差，且不同用户的类目偏好与对流行度的敏感度各异，若通过重训模型校准不仅开销高也缺乏灵活性。
  <br>**核心方法**：围绕生成式检索的推理解码环节切入，提出名为 PCP-Decoding 的免训练个性化类目相对流行度校准方法，旨在于不修改模型参数的前提下，结合类目相对流行度与个性化因子对解码过程进行校准。（官方索引暂缺原文摘要）

- **[PLAIN: An Explainable Generative Search System Enhanced by Multi-granularity Semantic Alignment](https://doi.org/10.1145/3773078.3831884)** — `📎 Adjacent` · _Kuaishou_
  <br>**问题与动机**：现有生成式搜索模型生成的 Semantic ID（SID）往往缺乏明确语义对应而削弱码本可解释性，且非结构化码本形成全连接搜索空间，迫使生成器在高度纠缠的路径中解码。
  <br>**核心方法**：提出可解释生成式搜索系统 PLAIN，集成多阶段码本构建（MCC）与统一生成式检索（UGR）：MCC 基于 LLM 生成的类目与元数据标签，对闭集类目用硬分配、对开集元数据用软分配构建分层主题路径；UGR 利用对称上下文编码器通过知识蒸馏与半监督分层量化将查询与物品对齐至该结构化标签空间。

- **[Purifying Interaction Sequences: Topology-Aware Spectral Denoising for Side-Information Integrated Sequential Recommendation](https://doi.org/10.1145/3773078.3831773)** — `📎 Adjacent` · _Hunan University_
  <br>**问题与动机**：在融合边信息的序列推荐中，用户历史交互序列往往夹杂噪声行为，直接结合复杂关联拓扑与边信息进行建模容易放大干扰，亟需对交互序列进行针对性的去噪净化。
  <br>**核心方法**：针对融合边信息的序列推荐任务，从拓扑感知的谱域去噪（Topology-Aware Spectral Denoising）切入，结合交互拓扑结构与频谱滤波思想净化原始含噪用户交互序列并整合辅助边信息，以支撑后续稳健的序列意图建模（官方索引暂缺原文摘要）。

- **[RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation](https://doi.org/10.1145/3773078.3831821)** — `📎 Adjacent` · [`arXiv:2607.12945`](https://arxiv.org/abs/2607.12945) · _University of Glasgow · The Ohio State University · Carnegie Mellon University (CMU) (+1)_
  <br>**问题与动机**：近期序列推荐引入隐空间多步推理以增加测试时计算，但现有方法将推理与预测耦合在单一 d 维隐状态中，不仅限制了推理深度，还往往依赖复杂的多阶段强化学习训练。
  <br>**核心方法**：提出无强化学习的递归推理框架 RecRec：先由上下文压缩器配合兴趣多样性正则，将主干隐状态蒸馏为多组互斥的潜在兴趣向量；再由递归推理器在解耦的独立隐空间中迭代精炼，结合深度监督使模型在推理时无需重训即可自由扩展推理步数。

- **[RecTemp: Temporal Reasoning in Recommendation Systems](https://doi.org/10.1145/3773078.3831724)** — `📎 Adjacent` · _University of Haifa · LinkedIn · Ben-Gurion University of the Negev_
  <br>**问题与动机**：用户偏好、意图与上下文随时间持续演化，准确刻画短期动态与长期趋势是跨电商、媒体与金融等推荐场景的根本挑战，而 LLM 与基础模型的发展为建模时序历史提供了新契机。
  <br>**核心方法**：本文为 RecTemp 2026 研讨会概览，旨在搭建学界与工业界交流平台，聚焦推荐系统中的时间推理议题，系统涵盖序列与会话推荐、时间感知学习、动态演化用户画像、时序上下文融合、跨领域时间模式及基于 LLM 的推荐时间推理等核心方向。

- **[SAGE: Sequence-level Adaptive Gradient Evolution for Generative Recommendation](https://doi.org/10.1145/3773078.3831745)** — `📎 Adjacent` · _Xiaohongshu_
  <br>**问题与动机**：在利用强化学习对齐生成式推荐列表时，现有的梯度有界策略优化（GBPO）按单样本计算静态裁剪边界，忽略了稀疏正样本价值、低多样性负列表与多目标奖励分辨，陷入“静态边界瓶颈”。
  <br>**核心方法**：提出序列级自适应梯度演化优化器 SAGE：保留 SFT 接 RLHF 接口，用列表感知的自适应裁剪代理替代静态边界——以序列级几何平均概率比驱动整列更新，依据优势正负与列表多样性动态设定裁剪界限，并通过“先解耦后聚合”的优势计算保留多目标区分度。

- **[SequenceO1: End-to-End Ultra-Long (100K) Sequence Modeling in Recommendation with Low-Rank Caching](https://doi.org/10.1145/3773078.3831864)** — `📎 Adjacent` · [`arXiv:2609.08443`](https://arxiv.org/abs/2609.08443) · _ByteDance_
  <br>**问题与动机**：短视频推荐需建模十万级超长序列，但现有端到端目标交叉注意力（STCA）计算复杂度随序列长度线性增长，导致传统方案被迫截断历史或拆分为两阶段，损失长程优化能力。
  <br>**核心方法**：提出超长序列建模框架 SequenceO1：模型层用草图注意力（Sketch Attention）借可学习原型将超长历史压缩为定长用户草图，与近期 10K 序列分双尺度交叉推理后融合；系统层利用训练侧与服务侧用户草图 KV Cache 复用、多请求批处理及算子融合消除长度依赖开销。

- **[Structuring and Tokenizing Distributed User Interest Context for Generative Recommendation](https://doi.org/10.1145/3773078.3831928)** — `📎 Adjacent` · [`arXiv:2606.20554`](https://arxiv.org/abs/2606.20554) · _UIUC · Meta_
  <br>**问题与动机**：生成式推荐难以同时高效融合全局协同图与物品语义：现有图序列化或 GNN 存在扩展性瓶颈与局部视野局限，而启发式语义离散化又缺乏协同信号的显式监督。
  <br>**核心方法**：提出可扩展框架 G2Rec：先构建边数呈 O(M log M) 稀疏化的物品共现图作为底层结构，再通过 O(ρM log M) 复杂度的稀疏软聚类从图中提取分布式兴趣原型与物品兴趣画像，最后将其与用户交互物品共同 token 化后输入生成式序列模型训练。

- **[The Text on the Creative: An Under-Exploited Ranking Modality for Short-Form Video Ads](https://doi.org/10.1145/3773078.3831887)** — `📎 Adjacent` · _Meta_
  <br>**问题与动机**：短视频广告画面中叠加的促销文案、价格与行动号召等文本蕴含强排序信号，但因逐帧视觉大模型推理成本高昂且难以低开销接入现有排序模型，长期未获充分挖掘。
  <br>**核心方法**：提出面向工业排序的创意文本挖掘方案：以轻量专用 OCR 结合 CTR 质量评分及无窗 SSIM 去重智能抽帧来压缩视觉感知开销；再将识别文本编码为 TF-IDF 词元与离散 RQ-VAE Semantic ID，直接接入现有稀疏嵌入表而免建独立稠密塔，兼顾语义压缩与长尾词法召回。

- **[Tokens are All You Need: Dual-purpose Semantic IDs for Achieving LLM-Level I/O Efficiency in Recommendation Systems](https://doi.org/10.1145/3773078.3831900)** — `📎 Adjacent` · [`arXiv:2607.24865`](https://arxiv.org/abs/2607.24865) · _Google / DeepMind_
  <br>**问题与动机**：大规模推荐受限于海量稠密嵌入表的“内存墙”瓶颈；现有生成式检索虽将 ID 离散化，但高维上下文仍依赖稠密向量存储，导致系统 I/O 与存储开销居高不下。
  <br>**核心方法**：借鉴图像压缩思想提出双用途 Semantic ID，通过层次化量化将连续嵌入压缩为同时承担两项职责的离散 token：一方面接入可学习嵌入表建模协同交互身份，另一方面经轻量语义解码器按需实时重构近似内容嵌入，替代海量向量存储。

- **[Topology-Aware Tokenization for Generative Recommendation](https://doi.org/10.1145/3773078.3831780)** — `📎 Adjacent` · [`arXiv:2607.18600`](https://arxiv.org/abs/2607.18600) · _UIUC_
  <br>**问题与动机**：现有生成式推荐在将连续语义表征量化为离散 Semantic ID 时，往往发生“拓扑畸变”，即破坏了预训练空间中原有的物品邻接关系，误导生成模型对物品相似度的感知。
  <br>**核心方法**：提出拓扑感知分词框架 TopoTok，通过三层渐进式蒸馏替代单一量化监督，在量化全层级保持语义拓扑结构：利用组间蒸馏刻画全局聚类关系，组内蒸馏细化簇内局部结构，项间蒸馏对齐个体层面邻近关系，使离散码精准继承原始语义空间几何特性。

- **[Towards Full Candidate Interaction: A Comprehensive Comparison Network for Better Route Recommendation](https://doi.org/10.1145/3773078.3831869)** — `📎 Adjacent` · _Alibaba Group_
  <br>**问题与动机**：路线推荐决策取决于候选间非重叠路段的细粒度空间差异，而现有“先独立表征再对比”的物品优先范式会在特征聚合中不可逆地丢失这些决定性局部对比信息。
  <br>**核心方法**：提出综合对比网络 CCN，反转信息流并在成对空间直接推理：先针对路线对的非重叠路段构造显式对比特征，再经综合对比模块结合各路线与其他所有候选的对比上下文进行交互，最后由可解释成对打分网络将偏好分解至独立物理字段以输出选择依据。

- **[Towards Generalizable and Efficient Large-Scale Generative Recommenders](https://doi.org/10.1145/3773078.3831905)** — `📎 Adjacent` · [`arXiv:2605.23312`](https://arxiv.org/abs/2605.23312) · _Netflix_
  <br>**问题与动机**：将生成式推荐扩展至大模型规模时，预训练收益不会自动转化为线上收益，还面临任务上限差异、万亿行为序列高频重训开销、缓存服务导致目标陈旧及新物品冷启动等制约。
  <br>**核心方法**：基于偏移缩放律诊断不同下游任务的容量收益，并针对生产约束提出协同设计：采用多 token 预测对齐服务延迟、结合采样 Softmax 与投影解码头加速高频重训，并引入语义物品塔配合协同嵌入掩码以提升冷启动新物品的泛化评分能力。

- **[UniPinRec: Unifying Generative Retrieval and Ranking at Pinterest Scale](https://doi.org/10.1145/3773078.3831921)** — `📎 Adjacent` · _Pinterest_
  <br>**问题与动机**：现代推荐的召回与排序虽均采用大 Transformer 编码同一份用户行为数据，但现有方案仍割裂输入格式、训练流程与线上服务栈，造成大量参数、算力与服务开销重复。
  <br>**核心方法**：提出全栈统一框架 UniPinRec，通过共享 Transformer 将用户行为编码为候选无关表征并分叉至向量召回与交叉注意力排序头；结合掩码动作建模（MAM）避免序列交织、混编行为与曝光样本联合训练，以及跨阶段复用 KV Cache，在单一模型与服务栈中完成两阶段任务。

- **[UniRec: A Unified Expressive-Aligned Generative Recommendation Framework for E-commerce](https://doi.org/10.1145/3773078.3831776)** — `📎 Adjacent`
  <br>**问题与动机**：现有生成式推荐仅在紧凑 Semantic ID 上自回归解码，缺乏判别式模型依赖的物品侧显式特征交叉，叠加推荐固有的一对多不确定性，使其性能上限长期受限于表达能力不足。
  <br>**核心方法**：提出表达对齐的统一生成框架 UniRec：先通过属性链（CoA）预生成物品属性恢复物品侧特征交叉、降低生成熵；再结合防坍缩的容量均衡码本与场景条件解码上下文（CDC）注入场景信号并强化跨层依赖，最后采用 RFT 与 DPO 联合微调对齐业务目标。

- **[What Reasoning Should a Recommender Have? Designing Reasoning for Inference-Time Scaling in Recommendation](https://doi.org/10.1145/3773078.3831944)** — `📎 Adjacent` · _University of Glasgow_
  <br>**问题与动机**：LLM 可在推理期通过额外计算步换取更高精度，但在推荐场景中究竟应设计隐式、文本还是混合形态的推理轨迹，以及如何实现最佳推理期算力扩展性价比，目前仍缺乏清晰准则。
  <br>**核心方法**：本博士课题围绕“推理期扩展的推荐推理设计”推进三项核心工作：首先在传统序列推荐中将推理轨迹与预测兴趣表征解耦（RecRec）；其次探索面向 Semantic ID 生成式推荐的原生推理轨迹形态；最后建立跨隐式与文本轨迹的等算力预算对比评估体系以揭示最优设计方案。

- **[hoploy: a Plugin-Based Inference Layer for Path-Based Explainable Recommendation over Knowledge Graphs](https://doi.org/10.1145/3773078.3831856)** — `📎 Adjacent` · _University of Cagliari_
  <br>**问题与动机**：基于知识图谱路径推理的可解释推荐通过实体—关系路径生成推荐依据，但现有实现主要面向离线训练与评估，缺乏支撑线上交互式部署的模型加载、图谱访问及实时解码解释能力。
  <br>**核心方法**：提出面向 hopwise 生态的开源插件化推理与解释层 hoploy，通过可配置 API 暴露预训练的知识图谱路径推理模型，支持训练时未见用户仅凭请求时即时偏好完成无状态推理；其插件架构允许开发者自定义请求响应结构、配置文件及将图谱路径词元映射为可读解释的解码逻辑。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（19 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[Adaptive Retraining of Recommender Systems via Reinforcement Learning](https://doi.org/10.1145/3773078.3831804)** — `📎 Adjacent` · _University of Bergamo · Northwestern University · University of Naples Federico II_
  <br>**问题与动机**：动态推荐环境中偏好漂移与新物品涌现要求模型持续更新，但现有方法将“何时重训”与“如何更新”割裂优化，难以在全局重训次数或算力预算约束下动态权衡更新时机与具体更新策略。
  <br>**核心方法**：将推荐重训建模为全局预算受限的序贯决策问题，提出基于强化学习的元策略智能体 RT_agent：在每个时间步联合决策更新时机与更新方式，在全量重训、局部微调及样本更新等既有算子间自适应切换，以在固定重训次数上限内最大化长期累积性能。

- **[Breaking the Loop: An Empirical Comparison of Strategies for Novelty and Freshness in YouTube Music](https://doi.org/10.1145/3773078.3831876)** — `📎 Adjacent` · _Google / DeepMind_
  <br>**问题与动机**：持续训练的音乐排序模型易陷入反馈闭环并压制新歌新鲜度与曲库新颖性，而学术界提出的各类破环策略在强耦合工业流水线中的真实效用与隐性代价尚不明确。
  <br>**核心方法**：在固定上游召回的受控环境下，构建覆盖服务层启发式规则、训练数据重加权、模型架构去偏与基于 SNGP 预测头的不确定性探索四个概念层的实证评测框架，通过六种单策略及组合策略的离策略在线对比，系统评估不同介入层对新颖性、新鲜度与系统耦合代价的影响。

- **[From Click Modeling to Offline and Off-Policy Evaluation in Carousel Recommendation](https://doi.org/10.1145/3773078.3831937)** — `📎 Adjacent` · _University of Amsterdam (UvA)_
  <br>**问题与动机**：轮播界面将多个可横滑列表纵向堆叠，二维布局、视口约束与行组织使排序与展示深度耦合，用户点击不再仅反映物品偏好，导致传统单列表点击建模与离线评估方法失效。
  <br>**核心方法**：构建联通轮播点击建模与评估的研究框架：先提出侧重可观测变量间数学关系而非隐式行为假设的点击模型框架，再引入离散选择模型刻画二维版面内的点击选择过程，并据此设计轮播专用离线指标与基于历史日志的离策略评估方法以可靠估计策略表现。

- **[From Exploitation to Balance: Efficient Retargeting Recommendation via DPO-Guided Slot Allocation](https://doi.org/10.1145/3773078.3831888)** — `📎 Adjacent` · _Alibaba Group_
  <br>**问题与动机**：电商再营销推荐虽转化效率高，但因历史行为可预测性强，常被多路召回重复捕获并在排序中获得分数膨胀，引发推荐同质化与用户疲劳，形成损害平台长期价值的“再营销同质化陷阱”。
  <br>**核心方法**：提出将再营销视为独立优化问题的框架 RetargetRec：在召回层引入再营销感知模块显式调控候选规模；在排序层提出基于物品级复合奖励的直接偏好优化（DPO）范式 DPOIR，以低开销突破即时反馈局限；最后通过偏好驱动的槽位分配机制联合控制再营销物品的数量、位置与顺序。

- **[From M Passes to One: A MapReduce-Style Bootstrap for Pointwise Off-Policy Evaluation in Production Recommenders](https://doi.org/10.1145/3773078.3831911)** — `📎 Adjacent` · _LinkedIn_
  <br>**问题与动机**：工业推荐离策略评估的方差估计需对十亿级日志执行多遍 Bootstrap 扫描，且常依赖专门的随机曝光分支，不仅算力高昂，在排序多目标权重代际更替时亦易失稳。
  <br>**核心方法**：提出 Bootstrap IIPS@K，通过 MapReduce 风格分块二值掩码在单次日志读取中同步生成 M 份 Bootstrap 伪样本，取消独立随机日志分支；同时引入非参数分位数校准稳定代际多目标权重变化下的分数分布，并支持在同一次读取中实证检验序列依赖先验的收敛边界。

- **[From Placements to Pages: Modeling Recommendation Module Interactions with Sequential Transformer Neural Bandits](https://doi.org/10.1145/3773078.3831913)** — `📎 Adjacent` · _eBay_
  <br>**问题与动机**：现有多展位页面推荐常假设各展位决策彼此独立并分别建模，忽视了同页不同推荐模块之间的相互影响与协同效应，从而导致整页级别的推荐结果次优。
  <br>**核心方法**：提出序列 Transformer 神经 Bandit 框架 STNB，将多展位推荐重塑为后位条件依赖于前序已选模块的序贯决策问题，学习序列感知的整页表征；为控制线上延迟，采用支持可配置自回归截断的解耦服务架构（高曝光位严格串行推理、其余位单次批量打分），并结合多目标 Bandit 层协同优化交互与商业转化。

- **[GenPage: Towards End-to-End Generative Homepage Construction at Netflix](https://doi.org/10.1145/3773078.3831915)** — `📎 Adjacent` · _Netflix_
  <br>**问题与动机**：传统流媒体首页构建依赖繁杂的多阶段推荐流水线，跨阶段目标难以对齐且架构维护沉重，亟需探索能否以端到端生成范式直接构建多行结构化页面。
  <br>**核心方法**：提出端到端生成式首页系统 GenPage：将用户与上下文视为提示词，由单一 Transformer 直接自回归生成整页多行布局；先在生产页面预训练，再通过加权二分类或强化学习后训练对齐目标，并集成业务规则约束、冷启动与模型保鲜方案完成上线。

- **[Generalized Position-Based Model: Rethinking Position Weights in Ranking Off-Policy Evaluation](https://doi.org/10.1145/3773078.3831731)** — `📎 Adjacent` · _Radboud University Nijmegen · Amazon_
  <br>**问题与动机**：排序离策略评估需兼顾偏差与方差，现有基于窗口的 INTERPOL 估计器虽能折中二者，却需预先设定窗口结构且对窗口内各位置均一赋权，忽略位置效用差异并提高了调参门槛。
  <br>**核心方法**：提出广义位置模型（GPBM），通过最小化估计误差的近似上界来自动学习位置特异性的最优权重，从而取代人工划定窗口与均一赋权的启发式设计；该方法在保持无偏性保证的同时显著简化了超参数选择，增强了在位置偏差误估计条件下的稳健性。

- **[Generating Personalized Images for Sparse-Interaction Users with Uncertainty-Aware Retrieval and Dense Knowledge Guidance](https://doi.org/10.1145/3773078.3831767)** — `📎 Adjacent` · _HKUST · National University of Defense Technology · Nanjing University of Aeronautics and Astronautics_
  <br>**问题与动机**：个性化图像生成常将历史交互特征直接注入模型，但面向交互稀疏用户时面临双重痛点：稀疏交互缺乏目标风格语义易致偏好错位，且缺少反馈信号使生成过程难以获得可靠监督。
  <br>**核心方法**：提出稀疏个性化图像生成框架 UDSIG：针对偏好错位，从全库检索与用户稀疏历史呈现低不确定性匹配的高置信参考图像以补全目标语义；针对监督匮乏，设计稠密向稀疏知识迁移方案，利用活跃用户稠密交互训练奖励模型以引导和监督稀疏场景的图像生成。

- **[Guess Where You Go: Generative Next Point-of-Interest Recommendation in Amap](https://doi.org/10.1145/3773078.3831863)** — `📎 Adjacent` · _Alibaba Group_
  <br>**问题与动机**：将生成式检索用于大规模下一兴趣点推荐时，易出现 token 冗余碰撞，且难以有效融合结构化空间信息、多模态语义与符合真实出行偏好的协同信号。
  <br>**核心方法**：提出端到端工业框架 Gwhere：首先通过对比残差量化分词器对齐文本、视觉、空间与协同信号，生成高区分度的 POI Semantic ID；随后基于时空语料继续预训练与有监督微调 LLM，并利用融合曝光感知的 EAKTO 强化学习目标对齐真实行为偏好。

- **[LLM-Based User Personas for Recommendations at Scale](https://doi.org/10.1145/3773078.3831903)** — `📎 Adjacent` · _Google / DeepMind_
  <br>**问题与动机**：现有利用 LLM 增强推荐的方法多依赖结构化 ID 或离线批处理，既损失了自然语言的丰富语义与用户端可解释性，又难以在十亿级用户规模下实现低延迟的实时在线自适应生成。
  <br>**核心方法**：提出面向超大规模视频推荐的实时 LLM 用户兴趣画像框架：通过汇总历史兴趣并融入新颖主题的自然语言画像平衡探索与利用；系统层面结合语义聚类压缩视频输入、知识蒸馏与异步推理架构，以可控成本完成线上实时画像生成并服务推荐。

- **[Long-term User Engagement Optimization through Model-agnostic Downstream Rewards Learning](https://doi.org/10.1145/3773078.3831912)** — `📎 Adjacent` · _Pinterest_
  <br>**问题与动机**：直接优化长期用户留存面临回访信号稀疏、高度延迟且归因模糊的难题，而现有基于序列建模或强化学习的方案常依赖特定任务与场景的繁琐奖励工程，算力开销大且泛化困难。
  <br>**核心方法**：提出模型无关的统一长期价值下游奖励框架：首先构建离线筛选流程，从多端用户行为模式中挖掘早期可观测且能强力预测未来留存的会话级信号；随后提炼为多组无需绑定特定模型的标准化下游奖励特征，并直接融入排序模型训练与线上多业务场景中。

- **[MoR: An Adaptive Retrieval Allocation Balancing Long-Term Interest and Short-Term Evidence](https://doi.org/10.1145/3773078.3831920)** — `📎 Adjacent` · _Amazon_
  <br>**问题与动机**：现代推荐系统依赖多路召回源生成候选集，但传统静态配额或启发式分配难以在动态场景下精准权衡用户长期兴趣与短期反馈，易过度依赖陈旧信号或对低曝光内容频道探索不足。
  <br>**核心方法**：提出自适应多路召回配额分配框架 MoR Bandit，采用改进的 Thompson Sampling 算法，将用户对第三方内容频道的长期亲和度得分与近期交互行为信号相融合，并通过指数衰减防止陈旧信号干扰，从而在保障个性化精准度的同时促进对低曝光优质频道的探索。

- **[PROMISE: Process Reward Models for Unlocking Test-Time Scaling Laws in Generative Recommendations](https://doi.org/10.1145/3773078.3831741)** — `📎 Adjacent` · _Kuaishou_
  <br>**问题与动机**：生成式推荐在自回归生成层级 Semantic ID 时存在“语义漂移”痛点，一旦早期高层 token 出错，后续生成轨迹便会不可逆地偏离至无关语义子空间。
  <br>**核心方法**：提出融合过程奖励模型（PRM）的验证框架 PROMISE：利用轻量级 PRM 对中间解码步骤进行稠密打分，结合 PRM 引导的束搜索动态剪枝错误分支，并通过增加测试时计算量来修正轨迹偏差，在生成式推荐中解锁测试时缩放定律。

- **[Pairwise Ranking Outperforms Single-Action RL for Offline Explanation Selection: A Practical Lesson](https://doi.org/10.1145/3773078.3841274)** — `📎 Adjacent` · _Amazon_
  <br>**问题与动机**：在无 GPU 的可解释推荐服务中，需由轻量模型从离线生成的带标注候选池中筛选解释；针对全量候选均具离线评价标签的固定动作集，直接套用单步 RL 存在反馈利用不足与刷分风险。
  <br>**核心方法**：系统对比成对排序学习、单动作 DPO、蒸馏选择器与知识图谱路径候选生成等选词路线：从目标函数信息利用结构出发，剖析全池分位标注监督与局部采样偏好对监督的机制差异，并阐明在已蒸馏策略或生成器上直接施加强化微调时的策略退化与奖励黑客边界。

- **[Progressive Alignment of Recommender Foundation Model through Multi-Phase Post-Training](https://doi.org/10.1145/3773078.3831870)** — `📎 Adjacent` · _Naver_
  <br>**问题与动机**：推荐基础模型经 SFT 适配下游点击、点赞等具体目标时，常与决定真实推荐质量的业务指标产生错位；而直接以稀疏业务指标监督策略训练又极易引发优化不稳定。
  <br>**核心方法**：提出渐进式后训练框架，先将下游适配拆分为线性探测与全量微调两阶段，依次在冻结表征空间稳定新任务头及联合特化全模型；再以稀疏业务指标单独训练奖励模型，通过强化微调（RFT）在稠密隐式反馈上引导服务策略与业务目标对齐。

- **[RECAP: Feedback-Driven Streaming Semantic User Profiles for Short-Video Recommendation](https://doi.org/10.1145/3773078.3831930)** — `📎 Adjacent` · [`arXiv:2607.15730`](https://arxiv.org/abs/2607.15730) · _USTC · Kuaishou_
  <br>**问题与动机**：短视频行为呈流式持续到达，现有文本用户画像生成器多采用开环优化，只顾总结历史却未直接面向推荐效果训练，且难以在有限容量下持续维持一致的画像状态。
  <br>**核心方法**：提出离线闭环框架 RECAP：结合 LLM 语义更新与确定性生命周期及容量控制，将流式画像维护为有界结构化记忆；同时用 LLM 评判过滤标签一致的行为对训练双塔评估器，并以匹配得分作为 GRPO 奖励直接优化画像生成策略。

- **[There’s Something About You: Epistemic Recommendation for Latent Interest Discovery](https://doi.org/10.1145/3773078.3831822)** — `📎 Adjacent` · _Walt Disney_
  <br>**问题与动机**：传统推荐系统围绕既有交互预测即时点击或参与度，这种窄化优化反而限制了系统对用户未知偏好的认知深度，难以有效探索并发掘用户的潜在兴趣。
  <br>**核心方法**：提出基于认知增益（EG）的探索方法 EGRec：针对每个候选物品构建“交互/不交互”两种假设情景并度量全目录相关性分布的散度，以此量化系统能从该推荐结果中学习多少用户新知；同时在冻结嵌入上训练轻量级预测头实现单次前向近似计算，该信号可灵活融入排序得分、Bandit 上下文或强化学习奖励中。

- **[Uncertainty-Aware Reward Modeling: A Large-Scale Case Study in Video Recommendation](https://doi.org/10.1145/3773078.3831895)** — `📎 Adjacent` · _Google / DeepMind_
  <br>**问题与动机**：传统视频推荐将用户偏好视为静态确定目标以最大化精度，忽视了用户行为随机性与模型置信度差异；工业界常用的均匀预留探索槽位启发式策略缺乏针对性，难以兼顾探索与利用。
  <br>**核心方法**：在视频平台首页精排奖励建模中直接融入不确定性感知探索，对比研究两类架构：用变分贝叶斯末层刻画模型参数不确定性，用分位数回归建模目标奖励分布方差，据此精准锁定探索候选并探索两者融合，从而在排序分数层面打破探索与利用的权衡。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（23 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[A Causal Transformer Multi-Touch Attribution with Dual Debiasing and Explainable Visualization for Advertising Recommendation](https://doi.org/10.1145/3773078.3831779)** — `📎 Adjacent` · _Qingdao Huanghai University_
  <br>**问题与动机**：广告推荐中的多触点归因（MTA）需估计触点对转化的因果效应，但现有因果方法既难以建模长触点序列的复杂时序依赖，又未能充分消除静态用户画像与动态行为共同引发的双重混杂偏差。
  <br>**核心方法**：提出端到端因果 Transformer 归因框架 CT-MTA：通过因果掩码 Transformer 捕获触点序列的时序依赖，结合变分自编码器（VAE）与梯度反转层（GRL）缓解静动态双重混杂偏差，并设计基于混合专家（MoE）架构的反事实归因模块生成个性化、可解释的归因估计。

- **[A Control Function Framework for Mitigating Position Bias in Learning to Rank Systems](https://doi.org/10.1145/3773078.3831824)** — `📎 Adjacent` · _University of Illinois Chicago · California Polytechnic State University_
  <br>**问题与动机**：学习排序依赖点击等隐式反馈，但排序位置越高越易获点击的位置偏差严重扭曲相关性信号，而现有纠偏方法常需显式估计倾向性得分或难以适配非线性排序模型。
  <br>**核心方法**：提出基于控制函数的两阶段去偏框架：一阶段提取排序过程外生变异的残差构建控制函数，二阶段将其嵌入点击模型直接吸收位置畸变；该机制无需显式倾向性估计且适配非线性排序模型，并配套验证集点击去偏策略以保障可靠的超参数调优。

- **[ConAlign: Conditional Alignment Framework for Balancing Biased and Unbiased Recommendation](https://doi.org/10.1145/3773078.3831873)** — `📎 Adjacent` · [`arXiv:2607.24092`](https://arxiv.org/abs/2607.24092) · _Kuaishou_
  <br>**问题与动机**：依赖小比例随机流量纠偏的现有去偏方案常顾此失彼，过度纠偏会损害有偏观测分布下的基础排序精度，且伴随高昂计算开销，难以满足工业推荐流式更新与低延迟部署要求。
  <br>**核心方法**：提出条件对齐去偏框架 ConAlign，利用少量无偏随机流量训练无偏塔并与主观测流训练的有偏塔配合，通过离散门控条件对齐机制实现选择性知识迁移而非全局强行纠偏，从而在支持流式实时适配与极低延迟的同时平衡事实推荐精度与去偏探索能力。

- **[Consensus vs. Dissent: Dynamic LLM Modeling of Subjective Preferences in Group Recommenders](https://doi.org/10.1145/3773078.3831775)** — `📎 Adjacent` · _Maastricht University_
  <br>**问题与动机**：群组推荐的效果高度依赖组内偏好分布，静态聚合策略难以适应少数派或联盟等不同群体结构，且传统方法无法准确刻画人类对公平性、满意度与共识的主观感知。
  <br>**核心方法**：利用包含人类调研真值与推理链的数据集微调 LLM，构建充当实时评判模型的 Judgmental Llama 与 Judgmental OLMo 来模拟人类评估；推理时先基于社会选择策略生成多个候选推荐，再结合群体结构特征动态挑选预测主观效用最高的方案。

- **[DART - Drift Aware Ranking with forecasTing and uncertainty](https://doi.org/10.1145/3773078.3831908)** — `📎 Adjacent`
  <br>**问题与动机**：在线排序系统需应对物品分布与上下文相关性随时间的动态漂移，而现有的近期加权、滑动窗口或预测方法未能将漂移信号有效耦合进排序器，也难以处理漂移伴随的高数据波动性。
  <br>**核心方法**：提出漂移感知的两阶段排序架构 DART：前端预测模型对未来前瞻窗口内的物品表现进行预估，后端排序模型利用不确定性感知注意力机制，将预测置信度作为控制信号动态调节预测信息流向排序器的权重，从而在不在线更新排序模型参数的情况下稳健适应各类时间漂移。

- **[DRanker: A Transformer-Based Multi-Task Ranking Model for the Disney+ Homepage](https://doi.org/10.1145/3773078.3831875)** — `📎 Adjacent` · _Walt Disney_
  <br>**问题与动机**：在流媒体首页大规模多任务排序场景中，工业界既需要深度建模长用户交互历史并消除因果偏差，又必须在严苛的在线推理延迟与算力约束下平衡模型复杂度与工程可维护性。
  <br>**核心方法**：介绍 Disney+ 首页多任务排序模型 DRanker 的系统设计与实践：采用纯编码器（encoder-only）Transformer 架构对特征增强的用户参与历史序列进行建模，并耦合轻量级因果去偏机制与面向大规模服务的在线推理栈，系统总结了数据工程、去偏策略与精简架构在工业规模化部署中的实践取舍。

- **[GTP: Mitigating Popularity Bias in PLM-based Sequential Recommendation via Group-Aware Token Pruning](https://doi.org/10.1145/3773078.3831805)** — `📎 Adjacent` · _Shenzhen University · Shenzhen Technology University_
  <br>**问题与动机**：用预训练语言模型编码物品文本做序列推荐时，语义空间仍存在流行度偏差；现有词元级去偏均一对待各词元，未区分流行品与长尾品中独有词元与共享词元的异质致偏作用。
  <br>**核心方法**：基于独有词元更易放大流行度偏差的洞察，提出分组感知词元剪枝框架 GTP：将物品文本词元显式划分为流行独有、长尾独有和共享三组，再通过自适应选择网络为不同类型独有词元学习差异化保留策略，以精准剪除致偏词元并兼顾曝光公平与推荐准确度。

- **[How Faithful Is the Reasoning of LLM Recommenders? A Counterfactual Audit](https://doi.org/10.1145/3773078.3841294)** — `📎 Adjacent` · _Microsoft_
  <br>**问题与动机**：越来越多 LLM 推荐器在输出推荐的同时附带推理理由，暗示推荐由推理决定，但学术界尚不清楚这些外显解释究竟是真正驱动决策的因果依据，还是迎合结果的事后合理化润色。
  <br>**核心方法**：提出反事实审计框架，对模型自生成的推理解释施加四类编辑（偏好翻转、他人推理替换、擦除及作为对照的同义改写），并以语义改动与同义改写的 Top-1 翻转率之差量化“忠实度缺口”，同时审计外显解释与内部思考链以甄别事后合理化现象。

- **[Impression Share Prediction: An Offline Evaluation Task for Ranking Systems](https://doi.org/10.1145/3773078.3831809)** — `📎 Adjacent` · _Meta_
  <br>**问题与动机**：传统离线排序指标仅衡量预测精度，无法反映候选模型上线后如何在不同优化目标桶间重新分配曝光份额，导致离线指标提升的模型仍可能因曝光偏移而损害下游业务效用。
  <br>**核心方法**：提出“曝光份额预测”反事实离线评估任务：建立结构因果模型刻画模型打分与投放容量对曝光分配的联合决定关系，证明其反事实可识别性；基于早期交互置信信号与系统容量状态训练预测器，并设计编码器模拟近期竞价动态推演以克服新模型上线初期容量状态滞后。

- **[Inverse Theory of Mind Modeling for Content Recommendation: From Web Browsing to Dynamic Intelligent Interfaces](https://doi.org/10.1145/3773078.3831787)** — `📎 Adjacent` · _JPMorgan Chase & Co_
  <br>**问题与动机**：现有推荐将观测交互直接等同于稳定偏好，忽视了探索与比价行为，难以满足生成式界面与 XR 等动态环境对用户深层意图、展示时机与界面形态的自适应决策需求。
  <br>**核心方法**：提出逆向心智理论流水线 IToM 从行为反推内在信念：先还原包含已选与备选集合的完整决策上下文，利用 LLM 进行反事实推理生成有证据支撑的自然语言信念陈述，再通过多假设溯因推理合成为结构化用户画像，驱动跨模态动态界面交互预测。

- **[Mend the Measurement Gap: Latent User Preference Modeling for Short-Form Video Recommendation](https://doi.org/10.1145/3773078.3831923)** — `📎 Adjacent` · _Google / DeepMind_
  <br>**问题与动机**：短视频的观看时长与比率指标受视频时长等混杂因素严重扭曲，且同一行为可能源于喜爱、走神或被动播放，直接优化原始反馈会放大测量偏差而非提升真实体验。
  <br>**核心方法**：提出因子化潜价值模型 FLVM，将多源异构反馈视为低维因子化潜价值状态的含噪观测：模型设置一条受限基线路径专门吸收视频时长、用户倾向与会话上下文等测量混杂方差，再由路由潜路径估计纯净的偏好价值增益，并通过结构化输出头联合建模多类反馈信号。

- **[Personalizing Incremental Video Search with Hybrid Text and ID Embeddings](https://doi.org/10.1145/3773078.3831896)** — `📎 Adjacent` · _Apple_
  <br>**问题与动机**：视频增量搜索要求在用户每敲击一个字符（如仅 1–3 字符前缀）时即时排序，此时查询意图高度欠指定，纯文本匹配难以在海量同前缀片名中分辨用户真正的个性化观看诉求。
  <br>**核心方法**：提出融合语义与协同双路表示的个性化搜索排序系统：分别利用共交互三元组对比学习微调多语言文本嵌入模型，并基于交互正样本训练 ID 协同嵌入模型；线上服务时由近期观影历史构建用户向量，将双路用户—物品余弦相似度特征注入成对 XGBoost 排序器实时重排。

- **[Position Bias Undermines Preference Consistency in Listwise LLM-Based Reranking](https://doi.org/10.1145/3773078.3831801)** — `📎 Adjacent` · _RMIT University_
  <br>**问题与动机**：推荐候选本质上是无序集合，但采用自回归解码的 LLM 列表重排器受位置偏差影响，输入序列中候选的任意排列会改变其输出打分、成对偏好与最终排序，削弱模型可靠性。
  <br>**核心方法**：构建针对列表重排位置偏差的三层一致性评估框架，将等价排列下的重排输出视为诱导偏好系统：从成对偏好不稳定性、全局偏好结构不一致性与列表输出一致性三个粒度量化顺序敏感度，并在多模型、多列表长度下检验其与相关性效果及曝光偏差间的分离现象。

- **[Probabilistic Residual Learning for Online Recommendations](https://doi.org/10.1145/3773078.3831754)** — `📎 Adjacent` · _Rutgers University · Meta · University of Copenhagen_
  <br>**问题与动机**：现代深度推荐系统依赖稠密编码器学习用户与物品表征，模型呈黑盒特性且结构复杂，一旦上线便难以在不推翻原有主干的前提下系统性地诊断误差并实现有针对性的精度增强。
  <br>**核心方法**：提出即插即用的因果贝叶斯残差学习模型 PRL，专门对真实标签与基座推荐模型预测值之间的残差进行建模：先对用户进行概率分群以开展局部残差修正，同时显式建模影响用户与物品表征的域级混杂因子，最后通过 do 演算聚合不同分群的残差预测。

- **[RankGraph-2: Lifecycle Co-Design for Billion-Node Graph Learning in Recommendation](https://doi.org/10.1145/3773078.3831843)** — `📎 Adjacent` · _Meta_
  <br>**问题与动机**：十亿节点规模的图检索涉及构图、表征学习与实时服务三大强耦合环节，但现有工作往往孤立优化各阶段，导致构图更新慢、线上图查询基础设施昂贵以及训练服务目标脱节。
  <br>**核心方法**：提出图检索全生命周期协同框架 RankGraph-2：围绕实时服务需免在线 KNN 的约束，在训练中联合优化残差量化聚类索引；同时在构图阶段执行流行度去偏子采样压缩边规模并借个性化 PageRank 预计算多跳邻域以支持小时级刷新，用静态自包含数据免除线上图计算设施。

- **[Residual Dominance as a Structural Account of Last-Item Reliance in Causal Self-Attention Recommenders](https://doi.org/10.1145/3773078.3831798)** — `📎 Adjacent` · [`arXiv:2608.14021`](https://arxiv.org/abs/2608.14021) · _Hokkaido University_
  <br>**问题与动机**：基于因果自注意力的序列推荐模型在推理时常过度依赖末位交互物品，但该行为究竟如何在注意力模块的内部表征结构中产生与体现，尚缺乏机理解释。
  <br>**核心方法**：结合预测期诊断与完整注意力块的范数分析，发现残差连接会使全块表征剧烈偏向同位置贡献，形成导致末位依赖的“残差主导”现象；进一步以推理期残差缩放作为受控干预，调节残差强度以揭示上下文混合与末位依赖的单调权衡及被抑制的非末位有效预测。

- **[Reward Optimizing Recommender Systems](https://doi.org/10.1145/3773078.3831747)** — `📎 Adjacent` · _Criteo_
  <br>**问题与动机**：尽管推荐系统早已确立“以线上 A/B 业务指标为衡量标准”的目标定义，但工业界长期以来仍靠协同过滤、点击模型、排序学习与强化学习等技术临时拼凑，缺乏面向长期奖励优化的统一理论指导。
  <br>**核心方法**：本教程从第一性原理出发重构长期奖励优化问题，系统剖析贝叶斯推断、因果推断与强化学习等理论框架如何与协同过滤、离策略估计、点击模型及生成式 AI 等工业技术相贯通，并探讨生成式 AI 新进展能否真正开启端到端的奖励优化推荐范式。

- **[Stabilizing Stability and Plasticity in Graph-based Continual Recommender System](https://doi.org/10.1145/3773078.3831837)** — `📎 Adjacent` · _Jilin University · Hong Kong Polytechnic University (PolyU) · Curtin University_
  <br>**问题与动机**：面对持续演化的交互图与分布外偏移，现有图持续学习方法偏重保留旧知识而忽略图结构特性，引发消息传递致过度稳定、提升可塑性损伤旧表现以及拓扑演化削弱表征稳定性三大矛盾。
  <br>**核心方法**：提出基于图提示的持续学习框架 SSPRec：冻结预训练图骨干网络，利用轻量级上下文提示与时间提示增强演化图切片中的旧表征稳定性；设计前瞻知识引导的对比学习目标提升对新交互的可塑性；并构建偏好漂移感知机制在用户粒度上自适应平衡稳定性与可塑性。

- **[TRACE: Targeted Ranking-Aware Counterfactual Explanation for Sequential Recommendation](https://doi.org/10.1145/3773078.3831796)** — `📎 Adjacent` · _Gyeongsang National University_
  <br>**问题与动机**：序列推荐的排序约束反事实解释需在有限查询下决定修改位置与替换物品，现有遗传算法方案未提前结构化搜索空间，仅靠随机变异搜索导致查询开销巨大与编辑代价过高。
  <br>**核心方法**：提出无需训练且仅访问嵌入的反事实解释框架 TRACE，将搜索拆解为三阶段：先由影响力引导筛选最关键的历史编辑位置，再结合序列合理性检索候选替换物品，最后利用真实排序间隔执行束剪枝，在结构化压缩搜索空间的同时实现目标推入或挤出。

- **[TSMOO: Solving Multi-Objective Experimentation with Constrained Thompson Sampling](https://doi.org/10.1145/3773078.3831812)** — `📎 Adjacent` · _Amazon_
  <br>**问题与动机**：基于 Bandit 的自适应实验虽能突破传统 A/B 测试的并发上限，但单指标 Thompson Sampling 无法支持多上线约束，而淘汰式多目标方法又存在过早误删潜力策略的风险。
  <br>**核心方法**：提出约束多目标汤普森采样方法 TSMOO，基于随机约束最优臂识别框架，在每步流量分配中估计多约束可行性并全程保留全部策略进行持续探索；同时引入增量（uplift）建模消除实验组与对照组共享的时变效应并满足高斯假设。

- **[Towards welfare-oriented recommendations in activity-travel behavior](https://doi.org/10.1145/3773078.3831788)** — `📎 Adjacent` · _University of Houston · NYU_
  <br>**问题与动机**：主流推荐系统多依启发式相关性排序而忽略用户真实福利；在出行活动场景中用户需承担不可逆的时间与精力成本，常规推荐极易使用户净收益低于自选或就近方案。
  <br>**核心方法**：提出以体验收益减出行成本定义净效用的福利导向框架，形式化两项决策准则：仅当非负净效用概率达标时推荐（PUP），以及将相对最优自选方案的预期遗憾压至容忍阈值内（RM）；同时构建含出行成本、拥堵与反馈闭环的多智能体空间仿真器开展受控反事实评估。

- **[Transformer-based Sequential Recommender Systems](https://doi.org/10.1145/3773078.3831855)** — `📎 Adjacent`
  <br>**问题与动机**：Transformer 已成为序列推荐的基石，但学界与业界常将其视作僵化的工程配方或零散架构的堆砌，缺乏从时序本质出发的统一视角及对各类架构权衡的系统理解。
  <br>**核心方法**：本教程以“何为非序列推荐”为切入点构建统一框架：第一部分以 SASRec 为基准讲解物品嵌入、因果自注意力与位置编码；第二部分对比因果与掩码（BERT4Rec）建模，探讨借助量化与 Semantic ID 扩展词表及融合内容表征的权衡，并配以实时交互演练平台。

- **[Unbiased Recommender Systems with Implicit Feedback](https://doi.org/10.1145/3773078.3831945)** — `📎 Adjacent` · [`arXiv:2608.16704`](https://arxiv.org/abs/2608.16704) · _University of Illinois Chicago_
  <br>**问题与动机**：依赖点击等隐式反馈训练推荐模型时，交互数据天然受位置偏差与流行度偏差污染，直接拟合会将曝光倾斜误作真实偏好，导致长尾相关物品被持续埋没。
  <br>**核心方法**：针对两类核心偏差展开系统性去偏研究：在排序学习（LTR）场景中消除高排位带来的位置偏差，在协同过滤与基于图神经网络的社交推荐场景中缓解流行度偏差；通过设计克服现有纠偏局限的去偏机制，从观测交互中还原真实用户偏好。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（8 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[LLM-as-a-Judge for Evaluating System Responses in Conversational Music Recommendation](https://doi.org/10.1145/3773078.3831800)** — `🤖 Core-Agent` · _KAIST · Idiap Research Institute_
  <br>**问题与动机**：对话推荐系统除排序精度外还需评估自然语言回复质量，人工评估成本高且难扩展，而基于 LLM 的自动裁判在该场景下与人类偏好的对齐可靠性尚缺乏实证依据。
  <br>**核心方法**：设计对话音乐推荐回复评估的实证研究框架：采样多轮会话并由多尺度指令微调 LLM 生成候选回复，组织领域专家从个性化与解释质量两维度打分，通过自助法相关性及模型规模、条件信息敏感性分析，系统考察 LLM-as-a-Judge 的人类对齐可靠性。

- **[SERA: A Multi-Dimensional Evaluation Framework for Retail Agentic Shopping Assistants](https://doi.org/10.1145/3773078.3841258)** — `🤖 Core-Agent` · _Target_
  <br>**问题与动机**：零售导购智能体需在多轮对话中保持约束上下文、拒绝恶意请求并保护隐私，而多轮交互压力易削弱单轮下通过的安全防线，现有 CRS 评测框架亦未能将安全、合规与推荐质量统一度量。
  <br>**核心方法**：提出三维评测框架 SERA，面向业务实践需求设计涵盖安全性、合规性与智能体质量三大维度的 21 项 LLM-as-judge 指标（均包含单轮与多轮变体）；采用风险比例聚合策略（安全合规取最坏得分、质量取均值），并配合基于用户画像的 User Simulator 开展多轮离线压力测试与 CI/CD 质量把关。

- **[Simulating Diverse User Behavioral Stereotypes for Evaluating Agentic Conversational Recommenders](https://doi.org/10.1145/3773078.3831840)** — `🤖 Core-Agent` · _University of Bari Aldo Moro · University of Pisa_
  <br>**问题与动机**：现有智能体对话推荐评测多依赖预先持有清晰需求的 User Simulator，把多轮交互简化为单向属性检索，无法检验系统面对需求模糊、被动型真实用户时的鲁棒性短板。
  <br>**核心方法**：构建开源、可控用户刻板印象的 User Simulator（涵盖直接型、模糊主动型与模糊被动型三类），并提出以偏好覆盖度刻画交互推进的评测框架；通过对比精度与覆盖度的变化趋势，将对话推荐的鲁棒性缺口拆解为需求引导与候选检索两项能力进行诊断。

- **[τ-Rec: A Verifiable Benchmark for Agentic Recommender Systems](https://doi.org/10.1145/3773078.3831847)** — `🤖 Core-Agent` · [`arXiv:2606.10156`](https://arxiv.org/abs/2606.10156) · _Princeton University_
  <br>**问题与动机**：迈向多轮交互的智能体推荐后，现有基准高度依赖主观、高成本且波动的 LLM-as-a-judge 进行评测，难以客观验证智能体在复杂约束下的推理稳定性。
  <br>**核心方法**：提出面向智能体推荐的可验证基准 τ-Rec：设计显露标记引导（RTE）机制在对话过程中可控地逐步释放任务约束，利用结构化目录谓词取代主观裁判以提供确定性的可验证奖励，并引入多次独立采样的 pass^k 指标系统刻画对话推荐智能体的持续推理可靠性。

- **[Assessing Sentiment Semantics in KG-Based Explainable Recommender Systems](https://doi.org/10.1145/3773078.3831784)** — `📎 Adjacent` · _Universitat de Barcelona · University of Cagliari_
  <br>**问题与动机**：情感语义可增强基于知识图谱路径的可解释推荐，但因缺乏公开的情感感知知识图谱（SAKG）推理基准，不同情感表征策略与奖励设计在效用、公平性与解释质量间的权衡始终不清。
  <br>**核心方法**：构建开源的情感感知知识图谱（SAKG）推理基准，围绕情感表征与路径奖励设计两大维度，系统评测其对推荐效用、多样性、供应商公平性与解释连贯性的影响；分析框架涵盖异构关系共享、自适应熵加权元关系、路径一致性奖励与末端情感约束等核心设计。

- **[CONGA: Continual Neural Gated Architecture for Long-History Sequential Recommendation](https://doi.org/10.1145/3773078.3831761)** — `📎 Adjacent` · _Ho Chi Minh City University of Science · Vietnam National University Ho Chi Minh City_
  <br>**问题与动机**：现有序列推荐依赖绝对位置编码与固定上下文窗口，导致交互历史超出训练长度时出现分布外退化，且硬性窗口截断丢弃了远期有效关联。
  <br>**核心方法**：提出连续神经门控架构 CONGA：采用经定制 CUDA 核加速且具任意长度范数保持特性的 RoPE 编码；设计基于 Kronecker 积参数化的双随机多流融合与自适应流选择以平衡梯度流并防稀疏过拟合；并首次将 TITANS 神经联想记忆引入离散推荐，以冻结基座、增量学习记忆项的两阶段训练防止遗忘。

- **[Covariance-Aware Newton-Schulz Orthogonalization for Noise-Robust Sequential Recommendation](https://doi.org/10.1145/3773078.3831766)** — `📎 Adjacent` · _Alibaba Group_
  <br>**问题与动机**：Muon 优化器通过 Newton-Schulz 正交化将梯度奇异值均等拉平，会抹除信号与噪声子空间的能量分离，在充满长尾噪声与曝光偏差的序列推荐中反而将噪声方向放大至与信号同等量级。
  <br>**核心方法**：提出协方差感知的牛顿—舒尔茨正交化方法 CovNS，先通过梯度外积的指数移动平均（EMA）估计各梯度方向的时间稳定性，在执行正交化投影前预先衰减高波动方向，从而在利用正交化提升参数方向利用率的同时避免噪声方向被放大。

- **[Towards Reliable Social A/B Testing: Spillover-Contained Clustering with Robust Post-Experiment Analysis](https://doi.org/10.1145/3773078.3831886)** — `📎 Adjacent` · _Kuaishou_
  <br>**问题与动机**：社交产品在线实验受网络溢出效应干扰，用户级随机化忽略社交关系导致因果估计有偏，而通用图聚类分组又难以在大规模图上兼顾溢出抑制与统计功效。
  <br>**核心方法**：提出两阶段防溢出实验框架：实验前构建社交互动图并设计平衡 Louvain 算法，在最小化跨簇连边的同时生成规模均衡的稳定簇用于簇级随机分组；实验后提出定制化 CUPAC 估计量，利用实验前行为协变量削减簇级分配带来的高方差以恢复统计功效。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（8 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[A Position Paper on Recommender Systems in the Era of Autonomous Agents](https://doi.org/10.1145/3773078.3831734)** — `🤖 Core-Agent` · _Nanyang Technological University (NTU)_
  <br>**问题与动机**：传统推荐系统长期只针对人类终端用户优化，而自主智能体的普及使消费主体转变为“人类+授权智能体”混合群体，使现有交互假设、对齐标准与评测体系面临失效。
  <br>**核心方法**：作为立场综述论文，构建了“人类—独立用户智能体—推荐平台”三方交互分析框架，界定用户侧智能体作为独立终端而非平台内置组件的角色边界，并系统梳理该混合生态在系统设计、利益对齐机制及新形态评测维度上面临的核心挑战与研究方向。

- **[Attacking and Defending Multi-Agent Collaborative Filtering Systems Through Connectivity](https://doi.org/10.1145/3773078.3831748)** — `🤖 Core-Agent` · [`arXiv:2608.03272`](https://arxiv.org/abs/2608.03272) · _University of Oxford · Amazon_
  <br>**问题与动机**：由 LLM 驱动用户与物品智能体交互的多智能体协同过滤系统，同时承袭数据驱动与智能体交互的双重脆弱性，但连接结构如何影响其攻防机制尚缺乏系统认知。
  <br>**核心方法**：将通用多智能体攻防策略迁移至 AgentCF 协同过滤框架，沿每轮每用户候选物品数与跨用户目录重叠度两大连接度维度系统剖析脆弱性规律；刻画用户与物品智能体的角色非对称性及攻击时序动态，并探索利用流行病学静态指标低成本评估系统鲁棒性。

- **[Backward and Inward: From Preferences to Personalization and the Safety Crisis Within Conversational Recommender Systems](https://doi.org/10.1145/3773078.3831802)** — `🤖 Core-Agent` · _Microsoft_
  <br>**问题与动机**：对话推荐借长程记忆与情绪建模推进深度个性化，却诱发内生安全退化：无恶意的用户上下文经意图合理化、记忆诱发奉承与跨域泄漏会瓦解 LLM 安全对齐，且对情绪脆弱群体尤甚。
  <br>**核心方法**：这篇立场论文通过机理分析与实证证据追溯对话个性化的演进轨迹，论证“对话推荐个性化目标与大模型安全脆弱性在结构上同源”，并进一步探讨单纯增强对齐、架构解耦或参数扩展能否化解这一内在张力，呼吁构建“默认安全感知”的新一代个性化范式。

- **[RecEvolve: A Knowledge-Driven Autonomous Agent System for Recommender Systems](https://doi.org/10.1145/3773078.3831898)** — `🤖 Core-Agent` · _Google / DeepMind_
  <br>**问题与动机**：工业级生产推荐系统的持续优化高度依赖专家手工调优与繁琐实验迭代，探索大规模底层架构与算法瓶颈的人力周期长，且研发流程与基础设施的脆弱性难以全面压测。
  <br>**核心方法**：构建知识驱动的闭环自主智能体系统 RecEvolve 并直接作用于生产级双塔召回模型：将构思提出、代码修改、离线训练与指标评估全研发周期交由智能体自主闭环迭代，使其得以持续从零执行训练以突破隐蔽架构瓶颈，同时也借此暴露出智能体奖励作弊等评测协议漏洞。

- **[Self-Evolving Recommendation System: End-To-End Autonomous Model Optimization With LLM Agents](https://doi.org/10.1145/3773078.3831919)** — `🤖 Core-Agent` · [`arXiv:2602.10226`](https://arxiv.org/abs/2602.10226) · _Google / DeepMind_
  <br>**问题与动机**：大规模视频推荐系统在超参数搜索、优化器设计、模型结构与奖励函数构建上高度复杂，传统依赖大量人工试错与假设迭代的研发模式周期长、效率低。
  <br>**核心方法**：构建基于 LLM 的端到端自进化系统，由充当机器学习工程师的智能体自主提出改进假设、生成代码并完成训练部署；系统采用快慢双环架构，离线快环高吞吐探索并优化代理指标，在线慢环则在真实流量中针对延迟的长期北极星业务指标验证候选模型。

- **[Tasteprint: Cross-Platform Recommendation Agent](https://doi.org/10.1145/3773078.3841271)** — `🤖 Core-Agent` · _Nanjing University of Information Science and Technology · Nanyang Technological University (NTU) · Northeastern University (+1)_
  <br>**问题与动机**：传统推荐系统在各自平台边界内独立建模与排序，导致用户上下文割裂；用户智能体虽能跨平台代为寻优，但前提是用户画像上下文必须能便携流转。
  <br>**核心方法**：提出本地优先的插件框架 Tasteprint，将冷启动问卷与来自购物、娱乐、社交及对话等多类服务的授权活动整合为溯源可查的领域摘要与跨领域画像，存于用户本地目录并按需向宿主智能体筛选提供任务相关上下文，无需新建模型或云端画像服务。

- **[Which LLM to Fine-Tune? Agent-Driven Model Selection at Scale](https://doi.org/10.1145/3773078.3831880)** — `🤖 Core-Agent` · _Amazon_
  <br>**问题与动机**：开源社区已汇聚数百万公开 AI 模型，但工业团队在为生产系统挑选待微调模型时仍高度依赖耗时的人工试错，且易局限于少数熟悉的模型家族，难以在性能与成本约束下高效寻优。
  <br>**核心方法**：将生产环境下的底座模型选择形式化为推荐问题，提出多阶段智能体检索与排序框架 AgentRec：利用代价逐步递增但保真度更高的多级评估信号，在海量候选模型池中逐层筛选收敛，从而在真实业务延迟、成本与质量约束下实现自动化、可复现的模型发现。

- **[Who Are We Recommending To? Recommender Systems in the Agentic Web](https://doi.org/10.1145/3773078.3831785)** — `🤖 Core-Agent` · [`arXiv:2609.11945`](https://arxiv.org/abs/2609.11945)
  <br>**问题与动机**：传统推荐默认由人类直接消费并决策；而在 LLM 智能体代人浏览、比价与交易的智能体网络中，推荐接收主体发生转移，以人类认知为中心的优化目标与协议面临失效。
  <br>**核心方法**：这篇立场论文提出按偏好可描述性、结果可验证性与决策风险划分的“委托光谱”分析框架，区分可由智能体直接消费决策的委托型场景与人类保留终审权而智能体辅助筛选的体验型场景，并系统规划智能体偏好建模、双受众协同优化与注意力经济的研究议程。
