# 2026 六大顶会 Core-Agent 推荐论文全集

> 覆盖 SIGIR / KDD / WWW / RecSys / ICLR / NeurIPS 2026 正式录用，共 **63 篇**，每篇附 3–4 句中文核心要点 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 用户状态与长期记忆（4 篇）](#t1)
  - [🛠️ 规划、工具调度与对话 Agent（28 篇）](#t2)
  - [🧬 生成式推理与 Semantic ID（2 篇）](#t3)
  - [🎯 RL 后训练、奖励与信用分配（2 篇）](#t4)
  - [⚖️ 因果推断、去偏与反事实推荐（1 篇）](#t5)
  - [📊 用户模拟、沙盒与评测基准（14 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全隐私（12 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [用户状态与长期记忆 / User State & Lifelong Memory](#t1) | 4 | 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。 |
| 🛠️ | [规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents](#t2) | 28 | 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [生成式推理与 Semantic ID / Generative Reasoning & Semantic ID](#t3) | 2 | 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。 |
| 🎯 | [RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment](#t4) | 2 | 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。 |
| ⚖️ | [因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec](#t5) | 1 | 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。 |
| 📊 | [用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation](#t6) | 14 | 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy](#t7) | 12 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 用户状态与长期记忆 / User State & Lifelong Memory（4 篇）

> 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。

- **[PEARL: Profile-based Explainable Agent for Edge LLM Recommendation via Latent Decomposition](https://doi.org/10.1145/3805712.3809957)** — `SIGIR-2026` · _Sungkyunkwan University_
  <br>针对 2B 级端侧 LLM 存在显著用户行为差异、单一模型难以泛化的问题，作者提出基于画像的可解释推荐智能体 PEARL，用于选出最优端侧模型并给出解释。其核心方法 ELD 将各模型的画像对齐指纹映射至低相关性共享潜空间，实现画像到模型的直接匹配与可解释对齐。在 PersonaLens 数据集上，PEARL 在 TSD 与 TMD 任务上均超越最佳固定单模型 0.11 并缩减约 34%–35% 的 Oracle 上界差距，消融验证了 Top-1 潜维度的关键归因作用。

- **[Collaborative Memory Augmentation for Generative Recommendation](https://doi.org/10.1145/3770855.3818179)** — `KDD-2026` · [`arXiv:2608.01315`](https://arxiv.org/abs/2608.01315) · _Renmin University of China (RUC) · ByteDance_
  <br>现有生成式推荐主要在受限参数空间内建模单用户序列，未能显式融合跨用户协同信号。OMEGA 框架通过可学习查询 token 将用户行为蒸馏为紧凑表征并构建外部协同记忆库以降低存储开销。其设计结合序列级与目标级相似度的目标感知检索，再利用门控交叉注意力自适应融合外部记忆与局部上下文。多真实数据集实验显示 OMEGA 显著超越先进生成式基线。

- **[ScienceDB AI: An LLM-Driven Agentic Recommender System for Large-Scale Scientific Data Sharing Services](https://doi.org/10.1145/3770855.3818479)** — `KDD-2026` · [`arXiv:2601.01118`](https://arxiv.org/abs/2601.01118) · _Chinese Academy of Sciences (CAS)_
  <br>科学数据集蕴含复杂领域知识，传统协同过滤难以精准匹配科研意图。ScienceDB AI 是基于 LLM 的 Agent 推荐系统，集成科研意图感知器、多轮对话记忆压缩器，以及采用两阶段检索并附带 CSTR 可信引用标识的 Trustworthy RAG 框架。在超千万数据集上的评测显示，其离线指标较强基线提升逾 30%，线上 CTR 较关键词搜索提升超 200%。

- **[AgentDR: Dynamic Recommendation with Implicit Item-Item Relations via LLM-based Agents](https://doi.org/10.1145/3774904.3792304)** — `WWW-2026` · _University of Illinois Chicago · Amazon · University of Michigan_
  <br>现有基于智能体的推荐方法常出现虚构物品的幻觉且难以应对全库排序，而传统 ID 推荐器又难以挖掘数据中隐含的物品替代与互补关系。AgentDR 框架将全库排序交由可扩展的传统推荐工具完成，同时发挥 LLM 的常识推理能力，一方面依个性化工具适配度融合多路工具输出，另一方面基于用户历史推理替代与互补关系以增强相关性。在三个公开杂货数据集上的实验表明，AgentDR 实现了优异的全库排序效果（较底层工具平均提升两倍），并提出了一种兼顾语义对齐与排序正确性的 LLM 评测指标。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（28 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[A Standardized Re-evaluation of Conversational Recommender Systems on the ReDial Dataset](https://doi.org/10.1145/3805712.3808573)** — `SIGIR-2026` · [`arXiv:2605.13053`](https://arxiv.org/abs/2605.13053) · _University of Stavanger_
  <br>ReDial 基准常因预处理、真值定义与 LLM 底座差异导致各 CRS 研究难以公平对比。作者在统一标准下重评七种代表性 CRS 方法，发现 Recall@1 存在“粒度鸿沟”、近 50% 准确率来自“重复捷径”，且性能增益更多源于 LLM 底座而非架构创新。用户效用评测进一步表明传统召回高估了实际对话效果，工作据此建立了注重交互效率与新颖性的透明基线。

- **[Building a Production Shopping Agent at Scale](https://doi.org/10.1145/3805712.3808408)** — `SIGIR-2026` · _Amazon_
  <br>将对话式购物智能体部署至大规模生产环境，需同时满足准确率、延迟、可靠性与成本等严苛约束。作者总结在亚马逊一年期生产购物智能体的实践，通过融合智能体推理、生产感知检索、工具编排与系统优化，使单一智能体在高并发流量下统一支持商品发现、购物问答与智能体行动。该实践证实 LLM 智能体可在亚马逊量级稳定运行，并为工业搜推系统提供了可落地的架构设计原则。

- **[Multi-Agentic Recommender Systems: Foundations, Perspectives, and Lessons from Large Scale Deployments in eCommerce](https://doi.org/10.1145/3805712.3808643)** — `SIGIR-2026` · _Walmart · Polytechnic University of Bari_
  <br>面对需要多步推理、工具调用（Tool Use）与交互式决策的复杂推荐场景，本专题教程（Tutorial）系统阐述了基于 LLM 与多智能体协同的多智能体推荐系统（Multi-Agentic RecSys）。教程首先梳理生成式推荐向智能体范式演进的理论脉络，随后综述工业界大规模电商场景中的主要落地方向、可复用设计模式与智能体编排框架。最后，通过覆盖需求界定、数据构建、建模、部署及监控的全生命周期项目实战演练，为信息检索与推荐系统的工业级智能体落地提供可操作的实践经验。

- **[When and How to Ask: Dynamic Preference Elicitation Strategies for Conversational Recommendation](https://doi.org/10.1145/3805712.3809624)** — `SIGIR-2026` · [`arXiv:2607.06765`](https://arxiv.org/abs/2607.06765) · _University of Sheffield_
  <br>现有对话式推荐多静态询问物品属性，而询问时机及属性与物品式诱导如何随对话阶段动态演化仍缺乏探究。作者实证揭示了早期宜用属性提问、后期偏好收敛宜用物品诱导的阶段规律，构建并开源含细粒度诱导标注的 InPE 数据集，进而提出混合专家策略模型 COPE。离线评测证实上下文动态诱导有益对话推荐，策略分析亦印证了对话演进的阶段特征。

- **[GLaVis: Generative Latent Visual Queries for Multimodal Conversational Recommender Systems with MLLMs](https://doi.org/10.1145/3770855.3818070)** — `KDD-2026` · _Hong Kong Baptist University_
  <br>现有基于 MLLM 的多模态对话推荐或受制于外部检索器，或因将视觉意图转译为文本而遭受严重信息瓶颈。为此，端到端生成式视觉检索框架 GLaVis 在 MLLM 主干中集成轻量视觉查询投影器，遵循“先推理后生成”范式将隐状态映射为连续潜在视觉查询嵌入以直接检索。为在统一框架内协同推荐与对话回复，该方案结合监督微调元对齐与基于 GRPO 的强化学习开展多阶段联合优化。在 MMD 与 FashionRec 数据集上的实验显示，GLaVis 在视觉推荐准确率与回复质量上均显著超越最优基线。

- **[Interactive Recommendation Agent with Active User Commands](https://doi.org/10.1145/3770855.3817619)** — `KDD-2026` · _Renmin University of China (RUC) · Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>针对传统推荐依赖被动粗粒度反馈、难以识别细分属性偏好并导致意图鸿沟的问题，本文提出支持自然语言主动控制的交互式推荐流范式 IRF。围绕该范式研发的 RecBot 采用双智能体架构，由 Parser Agent 将指令转化为结构化偏好，Planner Agent 动态编排工具链实时调节策略，并经仿真增强知识蒸馏实现高效落地。离线与长期线上实验表明，RecBot 显著提升了用户满意度与业务收益。

- **[LatentCRS: A Variational EM Framework for Bridging Semantics and Behavior in LLM-based Conversational Recommendation](https://doi.org/10.1145/3770855.3818202)** — `KDD-2026` · _Nanjing University_
  <br>基于 LLM 的对话推荐系统虽具备出色语义理解能力，却因语义空间与物品共现等行为模式之间存在表征鸿沟，难以将语义优势转化为更高的推荐准确率。为此，作者提出模型无关的变分 EM 框架 LatentCRS，基于对话与交互反映同一潜在用户意图的假设，利用变分 EM 过程以潜在意图桥接语义表征与行为模式。真实数据集上的广泛实验表明，LatentCRS 能有效弥合表征鸿沟并超越对比基线。

- **[Mixture-of-Experts Knowledge Graph Retrieval-Augmented Generation for Multi-Agent LLM-based Recommendation](https://doi.org/10.1145/3770855.3817630)** — `KDD-2026` · [`arXiv:2605.28175`](https://arxiv.org/abs/2605.28175) · _Hong Kong Polytechnic University (PolyU) · National University of Singapore (NUS)_
  <br>KG-RAG 用于 LLM 推荐常面临检索粒度一刀切、图转文本结构失真及粒度缺乏监督等难题。MixRAGRec 提出协同 Multi-Agent 框架，结合路由不同图谱粒度的混合专家检索 Agent、结构化文本偏好对齐 Agent 与对比强化推荐 Agent，并采用 MMAPO 算法联合优化三者。真实数据集实验证明了该框架的有效性。

- **[Thought-Augmented Planning for LLM-Powered Interactive Recommender Agent](https://doi.org/10.1145/3770854.3780286)** — `KDD-2026` · _USTC · Huawei · BUPT (+1)_
  <br>针对现有 LLM 交互式推荐智能体因规划与泛化能力有限、难以处理模糊或复杂用户意图的问题，论文提出思维增强多智能体系统 TAIRA。系统采用管理智能体统筹分解用户需求并规划子任务，同时通过思维模式蒸馏 TPD 从智能体自身及人类专家经验中提炼高阶思维模式，从而强化复杂意图的推理规划能力。多数据集实验显示 TAIRA 显著超越现有方法，并在复杂及未知任务上展现出强泛化性能。

- **[AID: Hypothesis-Grounded Probing for Conversational Recommendation](https://doi.org/10.1145/3774905.3795726)** — `WWW-2026` · _Cisco Systems · Pure Storage_
  <br>企业对话式推荐中用户因缺乏系统知识库视野常提出结构性歧义查询，致使通用回复难以命中真实需求。为此，研究者提出基于知识图谱的 Multi-Agent 框架 AID，将澄清建模为面向精简方案包推荐的结构化决策问题，并引入 HRR 与 UPR 指标评估消歧率与追问冗余度。AID 通过有状态对话循环编排四类专用 Agent 进行假设子图推理，仅在多解释并存时发起针对性追问以高效压缩假设空间。在 2,156 条查询实验中，AID 两轮追问内消歧率达 89% 且答案完整度较单轮 RAG 提升 34%，并已部署于 Cisco 服务真实客户。

- **[LLMs as Orchestrators: Constraint-Compliant Multi-Agent Optimization for Recommendation Systems](https://doi.org/10.1145/3774905.3795728)** — `WWW-2026` · [`arXiv:2601.19121`](https://arxiv.org/abs/2601.19121) · _Workday_
  <br>推荐系统需在多卖家露出或新品覆盖等不容违规的硬性业务约束下优化多目标，但现有方法与推荐智能体多将约束作软惩罚处理而频繁违规。DualAgent-Rec 提出由 LLM 协调的双智能体约束多目标优化框架，将搜索拆分为硬约束下优先保障精度的利用智能体与通过无约束帕累托搜索拓展多样性的探索智能体。LLM 协调器根据优化进度与约束满足情况自适应调配资源，并结合自适应松弛机制确保解的可行性。在 Amazon Reviews 2023 上的实验显示，其达成 100% 约束满足率并将帕累托超体积提升 4–6%。

- **[Multi-Agent Collaborative Filtering: Orchestrating Users and Items for Agentic Recommendations](https://doi.org/10.1145/3774904.3792931)** — `WWW-2026` · _UC San Diego (UCSD) · Adobe Systems_
  <br>现有 Agentic 推荐多套用通用单智能体规划执行或任务分解流水线，因缺乏面向推荐的机制设计而未能充分挖掘交互历史中的协同过滤信号。多智能体协同过滤框架 MACF 将传统协同过滤理念映射至 Multi-Agent 协作，针对目标用户与查询将相似用户和相关物品实例化为具备独立画像的 LLM 智能体，使其能调用检索工具并交互荐品。不同于传统协同过滤的静态聚合，MACF 利用中央编排器智能体通过动态招募与个性化协作指令自适应调控交互流程。在三个跨领域数据集上的实验证实，MACF 显著优于强 Agentic 推荐基线。

- **[Not All Information Brings Benefits: Personalization-Driven Agent Debate for Conversational Recommendation](https://doi.org/10.1145/3774904.3792152)** — `WWW-2026` · _UESTC · University of Cambridge_
  <br>对话推荐系统若无差别吸纳用户全部历史对话，易引发阻碍当前决策的“认知负迁移”并拉低推荐精度。受行为决策理论启发，EyeCRS 模型通过多智能体辩论模块引入正反方智能体模拟辩论，严谨甄别历史对话是否会诱发认知负迁移；随后经由参数注入模块将确认为正向的对话历史参数化并注入下游推荐器的参数空间，以深度内化个性知识。在两个真实世界数据集上的实验证明，EyeCRS 有效抑制了认知负迁移并取得了更优的对话推荐表现。

- **[A Design-Space Approach to Robust Agentic Conversational Recommendation](https://doi.org/10.1145/3773078.3831946)** — `RecSys-2026` · _University of Pisa_
  <br>当前 Agentic 对话推荐常以整系统评估，增益难归因于具体设计，且 User Simulator 多预设明确需求而忽略偏好模糊用户。该博士研究采用三阶段设计空间方法：构建受控设计空间分析单组件作用、剖析跨架构与领域普适的关键因子，并将全谱系仿真与真实用户对照校准以界定仿真可信度。目前第一阶段已完成，旨在沉淀助推模糊需求决策的稳健设计准则。

- **[A Self-Triggered Agentic Push Recommendation System](https://doi.org/10.1145/3773078.3831932)** — `RecSys-2026` · _ByteDance · Peking University (PKU)_
  <br>推送系统需在算力约束下决策“是否及何时推送”，现有预规划与固定轮询难以兼顾实时性与开销。论文提出已在抖音十亿用户落地的自触发系统 STEPS，通过 Decision Transformer 规划与执行双 Agent 协同调度唤醒时机与发送策略，并引入轻量过滤 Agent 抑制异常并控算力。线上 A/B 显示 STEPS 提升活跃天数 0.2843%、降低关闭率 1.9089%，并削减 79.42% 开销。

- **[Bootstrapping Conversational Recommendation Agents At Spotify: Synthetic Data Generation and Self-Improvement Loops](https://doi.org/10.1145/3773078.3831910)** — `RecSys-2026` · [`arXiv:2609.30297`](https://arxiv.org/abs/2609.30297) · _Spotify_
  <br>对话式推荐 Agent 在冷启动上线前缺乏真实交互数据，如何优化 Agent 规划（即工具选择、排序与调用）尤为困难。作者在 Spotify 提出多轮合成数据生成与自改进闭环：先将单轮提示词转化为拟真多轮用户-Agent 对话以支持上线前系统评测，再结合评测反馈将基于方差的对比优化与编码 Agent 迭代修补融合，自动定位并修复规划与 Tool Use 错误。该框架在高度优化的人工提示词基础上再提升 8% 质量；Spotify 线上 A/B 测试显示，相较仅支持会话微调的旧体验，用户收听时长提升 14%、周活提升 5%、跳过率下降 5%。

- **[Choosing What Matters: Query-Aware Multimodal Routing for Conversational Recommendation](https://doi.org/10.1145/3773078.3831803)** — `RecSys-2026` · _Sungkyunkwan University_
  <br>对话推荐可利用结构化图谱、协同、文本与视觉等多模态证据，但传统固定融合方式无法根据每轮对话动态调整各类证据权重。基于 MSCRS，作者提出查询感知多模态路由模型 QAMR-CRS，根据对话上下文与提及实体预测模态权重，在实体粒度上动态路由知识图谱、共现、文本及图像相似性证据并转化为提示前缀。在 10 个随机种子的受控实验中，QAMR-CRS 在 ReDial 的 Recall@10/50 与 NDCG@10/50 及 INSPIRED 的 Recall@50 上均显著超越 MSCRS 复现基线，消融证实增益主要来自查询依赖路由。

- **[Conversational Recommendation over Live E-Commerce Catalogues with Self-Refreshing Retrieval](https://doi.org/10.1145/3773078.3841297)** — `RecSys-2026` · [`arXiv:2608.27006`](https://arxiv.org/abs/2608.27006)
  <br>现有 LLM 对话推荐多在静态索引上评测，难以应对真实电商目录持续上新、下架与调价的变化。系统提出商户无关的多轮导购架构，核心通过商品级哈希比对驱动自刷新检索器，仅增量同步变更条目而免于全量重建索引。对话层仅由 LLM 负责意图识别与偏好引导，检索、重排与多样性选择由专用模块执行。WhatsApp 演示验证了目录更新可随同步即时生效。

- **[Forward and Outward: From Aggregate to Individual and Towards Human Understanding in Conversational Recommendation](https://doi.org/10.1145/3773078.3831807)** — `RecSys-2026` · _Microsoft_
  <br>基于 LLM 的对话推荐系统（CRS）正遭遇结构性瓶颈：多轮深层引导反而伴随召回-精细度不对称引发的精度下降，常用指标与用户主观满意度几乎无相关性，且现有评测体系存在可靠性缺陷与基准偏差。这篇前瞻论文提出沿“向前”与“向外”双轴破局：向前指从只建模偏好内容转向理解用户通过语言缓和、对话风格与动机表达偏好的方式，并从群体聚合评测转向个体级评估；向外指引入心理语言学、语用学、行为经济学与认知科学以解析隐含意图及交互中动态建构的偏好。作者主张将心理语言学与认知科学的交叉作为起点，推动系统把用户作为完整的人来建模而非静态属性集合。

- **[Interaction Modality and Trust: Investigating System-Driven Conversational Recommendation and Faceted Search](https://doi.org/10.1145/3773078.3831813)** — `RecSys-2026` · _University of Vienna · TU Wien_
  <br>相比电商中常用的分面搜索（Faceted Search），系统驱动的对话推荐系统（CRS）的交互模态如何影响用户信任尚缺乏对照实证。该研究通过 144 名参与者的组间用户实验，在功能等价前提下对比系统驱动 CRS 与分面搜索，分离交互模态的独立影响。结果发现，跨条件下感知可解释性与信任强相关、拟人化与信任弱相关，但两种系统的信任、可解释性及拟人化无显著差异；相反 CRS 用户报告的感知控制感显著更低，揭示了系统主导结构在保障对话安全时牺牲用户自主权的设计权衡。

- **[Melo: A Production LLM-Powered Music Recommendation Agent](https://doi.org/10.1145/3773078.3831935)** — `RecSys-2026` · [`arXiv:2607.23718`](https://arxiv.org/abs/2607.23718) · _NetEase · Hangzhou Dianzi University_
  <br>工业级 LLM 音乐推荐智能体落地的核心瓶颈在于错误恢复，易出现脱离曲库索引的实体幻觉及过度约束导致的长尾退化。该文介绍部署于网易云音乐的 Melo 智能体，采用五节点确定性状态图与提示词策略编排异构工具。Melo 利用生产检索索引实现推理时实体接地以拦截错误实体，并通过反思式重试（reflective retry）将工具链失败原因反馈至规划步以动态修正约束。一月期线上 A/B 测试实现核心歌单留存提升超 2 pp、互动时长增超 1 分钟，离线评测使实体误识别率降 7.8 pp 且反思重试流程恢复率达 59%。

- **[Personalized Recommendation Tool Learning via Autonomous Language Agents](https://doi.org/10.1145/3773078.3831794)** — `RecSys-2026` · [`arXiv:2607.19739`](https://arxiv.org/abs/2607.19739) · _University of Illinois Chicago · Microsoft · State Key Laboratory of Software Development Environment (+1)_
  <br>现有基于 LLM 的推荐智能体受限于幻觉问题与上下文长度瓶颈，难以直接胜任面向海量候选集的全排序推荐任务。为通过架构设计而非改造模型本身来突破上述局限，论文提出基于记忆的个性化推荐工具学习框架 PRTA。该框架令自主语言智能体担任中央规划器进行高层推理与个性化工具选择，同时将大规模行为模式建模与全排序打分交由多个传统推荐模型作为工具执行；此外还设计了反思机制，使智能体依据用户画像与候选列表评估并比较各工具表现。在三个公开数据集上的广泛实验证明，PRTA 在提升全排序推荐性能方面显著优于传统推荐模型及现有 LLM 基线。

- **[Shape Your Feed: An LLM-based Agentic System for Conversational Recommendation](https://doi.org/10.1145/3773078.3831877)** — `RecSys-2026` · [`arXiv:2608.06632`](https://arxiv.org/abs/2608.06632) · _Meta_
  <br>工业推荐系统普遍依赖被动排序范式从隐式行为推断偏好，难以响应用户的显式自然语言表达与实时流控需求。该文提出基于 LLM 的智能体推荐系统 Shape Your Feed（SYF），通过三层架构实现实时多模态协同策展：Perception Flow 解析文本、语音与 UI 交互意图；Serving Flow 基于持久化 Semantic Profile 进行实时智能体精排与剪枝；Self-Evolution Flow 借助 DPO 与 LLM-as-a-Judge 集成对齐人类判断。离线对齐评分模块准确率达 98.85%，大规模生产流量线上 A/B 测试表明 SYF 显著提升了信息流相关性与用户满意度。

- **[WiseFood: A Multi-Task Conversational Recommender for Trustworthy, Integrated, and Personalized Dietary Guidance](https://doi.org/10.1145/3773078.3841272)** — `RecSys-2026` · _Athena Research and Innovation Center In Information Communication & Knowledge Technologies · Université libre de Bruxelles_
  <br>现有饮食推荐系统常将营养建议、食谱推荐与膳食规划割裂处理，难以提供可信且持续个性化的整合式指导。本文演示知识增强的多任务对话推荐系统 WiseFood，依托统一知识库与家庭感知用户记忆打通三大界面：循证营养顾问 FoodScholar、个性化食谱适配 RecipeWrangler 与膳食规划 FoodChat。系统结合膳食指南实现知识感知重排与循证解释，并在交互中持续更新用户画像。

- **[scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface](https://doi.org/10.1145/3773078.3831851)** — `RecSys-2026` · _Intuit_
  <br>推荐算法研究与落地常因排序、老虎机、增益建模与序列范式工具割裂而受阻，且缺乏对话式构建接口。本文开源三层解耦推荐库 scikit-rec 与配套智能体 scikit-rec-agent，前者以统一 API 整合五大范式及 IPS、DR 等七类评估器，后者经 15 个工具实现自然语言驱动建模。其内部版已在 Intuit 服务 15 个百毫秒延迟线上业务超三年，且与 OBP 达成浮点对齐。

- **[Supporting High-Stakes Decision Making Through Interactive Preference Elicitation in the Latent Space](https://openreview.net/forum?id=ra7CSHcVCv)** — `ICLR-2026` · _Technical University of Munich (TUM)_
  <br>租房等低频高风险决策具有交互稀疏、多目标异构与高维特征难题，使传统推荐系统难以应对。作者提出潜空间交互式偏好诱导框架，利用自编码器（AE）潜空间中的偏好贝叶斯优化（PBO）从实时成对比较中学习用户效用函数，并通过与 LLM 进行自动化用户访谈构建个性化概率先验以缓解冷启动。在欧洲两大城市租房数据集上的实验表明，在 AE 潜空间执行 PBO 使成对排序准确率提升 12%，而 LLM 概率加权先验相较静态先验进一步带来 25% 的精度增益。

- **[HARP: Training-Free Dual-Profile Agentic Communication for LLM-Based Recommendation](https://openreview.net/forum?id=gDV5BRXpfO)** — `NeurIPS-2026` · [`arXiv:2611.05319`](https://arxiv.org/abs/2611.05319) · _Harbin Institute of Technology (HIT) · Great Bay University_
  <br>该研究聚焦于基于 LLM 的智能体推荐系统中免训练协作机制的设计。论文围绕 HARP 框架探索双画像智能体交互通信在推荐决策中的应用。（官方索引暂缺原文摘要）

- **[IntentLens: Grounding Underspecified Multimodal Queries for Recommendation via Tool-Augmented Reasoning](https://openreview.net/forum?id=6AOgbg313y)** — `NeurIPS-2026` · [`arXiv:2611.11346`](https://arxiv.org/abs/2611.11346) · _Hong Kong Polytechnic University (PolyU) · Lightspeed Studios · City University of Hong Kong (CityU)_
  <br>智能助手场景下用户常仅提供参考图与模糊文本，现有依赖历史交互或完整文本请求的推荐模型难以在单轮内解析此类欠指定多模态查询。论文提出先落地再排序（ground-then-rank）的增强推理框架 IntentLens，由共享 MLLM 编排视觉、用户记忆与物品属性工具以恢复潜在意图并补全候选证据，再由轻量排序器基于落地表征打分。为支持该新设定，作者构建了 GoogleReview-MMTool 与 Yelp-MMTool 两个基准，实验表明 IntentLens 显著优于强 MLLM 与检索基线。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（2 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[TCR: A Trust-Aligned Text-Only Cross-Attention Ranker Distilling Multimodal LLM Reasoning for Recommendation Agents](https://doi.org/10.1145/3774905.3795732)** — `WWW-2026` · _Adobe Systems_
  <br>大语言及视觉语言模型虽具备强大语义推理能力，但因高延迟难以直接部署于实时推荐与搜索系统。论文提出轻量级纯文本交叉注意力重排智能体 TCR，基于 DeBERTa 架构并通过多教师软标签融合从多个视觉语言大模型中蒸馏推理能力。经 LoRA 微调后，TCR 将多模态推理压缩至纯文本模型中，在保持生产级低延迟的同时实现 98.5% 的参数量缩减。在 440 万真实查询-内容对上的评测表明，TCR 兼顾近教师级的排序质量与可信校准对齐。

- **[BiLPR: Bidirectional Teacher-Student Agent Interaction for Context-Aware Learning Path Recommendation](https://doi.org/10.1145/3773078.3831772)** — `RecSys-2026` · _PLA Army Engineering University · USTC_
  <br>现有学习路径推荐多采用单向静态“学生—习题”匹配，既缺乏反馈闭环，也难以感知实时认知状态与知识结构等动态上下文。论文提出双向师生 Agent 交互框架 BiLPR：Teacher Agent 融合领域知识图谱与语义推理挖掘上下文并动态调适策略，Student Agent 模拟认知演化并实时反馈，构成“推荐—反馈—反思”闭环。在 Junyi 与 ASSIST2009 教育数据集上，BiLPR 显著优于各类基线。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（2 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[Optimizing Multi-Turn Interactive Recommendation Agents via Generative Intrinsic Motivation](https://doi.org/10.1145/3774904.3792209)** — `WWW-2026` · _Renmin University of China (RUC) · Huawei_
  <br>智能体强化学习在训练交互式推荐智能体（IRA）时，面临多轮信用分配难、大动作空间探索低效及多技能协同易坍塌的挑战。论文提出偏好优化范式 GIMO，将稀疏交互建模为自主性、胜任感与关联性三种内在动机的持续激发。GIMO 通过生成式估计相邻状态势能构建内在奖励以实现细粒度信用分配与提示引导探索，并在协同阶段引入显式 KL 正则防止全局策略坍塌。理论证明及三个数据集交互环境实验均验证了 GIMO 的一致性与优越性。

- **[Rank-GRPO: Training LLM-based Conversational Recommender Systems with Reinforcement Learning](https://openreview.net/forum?id=Xgw2D9cALS)** — `ICLR-2026` · _University of Virginia · Netflix · Cornell University_
  <br>预训练 LLM 用于对话推荐时常出现目录外生成、格式违规及列表尾部排序退化问题。作者提出两阶段框架 ConvRec-R1：先通过 Remap-Reflect-Adjust 流程构建目录对齐的示范数据热启，再采用 Rank-GRPO 以列表排位为基本单元重构非因果奖励，并基于排位内 token 概率几何均值定义重要性比率以稳定策略更新。在 Reddit-v2 与 Redial 上的实验表明，该方法收敛更快且 Recall 与 NDCG 均优于 GRPO 基线。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（1 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations](https://doi.org/10.1145/3805712.3808370)** — `SIGIR-2026` · [`arXiv:2604.14223`](https://arxiv.org/abs/2604.14223) · _Technical University of Munich (TUM) · Polytechnic University of Bari_
  <br>传统对话旅游推荐偏重相关性与便利性，易助长热门拥挤与高碳出行。为此，作者提出基于 Multi-Agent 的框架 TRACE，通过编排器-工作者架构挖掘潜在可持续偏好并构建画像，结合智能体反事实解释与 LLM 澄清提问在不强迫的前提下引导绿色选择。用户研究与语义对齐分析证实，TRACE 在保障推荐质量与响应度的同时有效促进了可持续决策。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（14 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[Conv-FinRe: A Conversational and Longitudinal Benchmark for Utility-Grounded Financial Recommendation](https://doi.org/10.1145/3805712.3808658)** — `SIGIR-2026` · _Georgia Institute of Technology · Columbia University · California State University, Monterey Bay (+4)_
  <br>现有推荐基准多以模仿用户行为作为唯一真值，但在金融投顾场景中，投资者受市场波动影响的行为往往短视且含噪声，易将行为拟合与长期决策质量相混淆。论文推出对话式纵向股票推荐基准 Conv-FinRe，基于真实市场数据、人类决策轨迹及受控投顾对话，要求 LLM 结合访谈与市场语境生成固定期限排序。该基准提供多视角参考以区分描述性行为与基于风险偏好的规范性效用，用于诊断模型是否真正理性分析。主流 LLM 评测揭示了理性决策与行为对齐间的张力：高风险效用模型常偏离用户选择，而高行为对齐模型易过拟合短期噪声。

- **[Towards a General Intelligent Information Agent: Framework, Models, and Evaluation](https://doi.org/10.1145/3805712.3808543)** — `SIGIR-2026` · _UIUC_
  <br>针对现有搜索与推荐等 IR 系统孤立部署导致用户信息分散、任务支持碎片化的问题，本文提出通用智能信息体 GIANT，旨在统一多模态信息获取并提供个性化任务完成。论文将其形式化为最小化用户精力与资源开销的交互智能体，建立包含 Situation、Content、Task 与 User 四大组件模型的概率建模框架。文中进一步讨论了基于通用 MDP 架构生成交互策略的方法，并提出利用 User Simulation 进行评测及未来研究方向。

- **[Verifiable User Simulation for Search and Recommendation Systems](https://doi.org/10.1145/3805712.3808645)** — `SIGIR-2026` · [`arXiv:2606.14474`](https://arxiv.org/abs/2606.14474) · _RMIT University_
  <br>基于 LLM 的 User Simulator 虽广泛用于搜索与推荐评测，但普遍存在决策不透明、难核验人设一致性及易受用户背景偏见影响的问题。本教程提出一种可验证的工程化设计审计框架，包含结构化 Persona、Contract、人机对照执行、Trace、验证、反馈及 Refinement 闭环七个可审计组件。通过推荐列表评估与查询构造两项实操，参与者可端到端检验模拟器的保真度、可信度与偏见。

- **[Exploring Recommender System Evaluation: A Multi-Modal LLM Agent Framework for A/B Testing](https://doi.org/10.1145/3770854.3785688)** — `KDD-2026` · [`arXiv:2601.04554`](https://arxiv.org/abs/2601.04554) · _City University of Hong Kong (CityU) · Huawei · Jilin University_
  <br>针对线上 A/B 测试成本高周期长、而现有 LLM 智能体因缺少真实多页面环境与视觉感知难以拟真用户交互的问题，本文提出多模态测试智能体 A/B Agent。该框架构建对齐真实平台的多模态多页面推荐沙盒，结合视觉信息感知、精细偏好、画像、动作记忆检索与疲劳系统模拟复杂决策。作者从模型、数据与特征三视角验证了其作为 A/B 替代方案的潜力，并证实其仿真数据可有效反哺增强推荐模型。

- **[RecoWorld: Building Simulated Environments for Agentic Recommender Systems](https://doi.org/10.1145/3774905.3794661)** — `WWW-2026` · _Meta · National University of Singapore (NUS) · UIUC_
  <br>为使 Agentic 推荐系统能在不影响真实用户的前提下通过试错安全学习，亟需专用的模拟训练空间。RecoWorld 提出一种由 User Simulator 与 Agentic 推荐器构成的双视角仿真架构，双方通过多轮交互协同最大化用户留存。User Simulator 在评估推荐结果并察觉潜在流失风险时会生成反思性指令，促使推荐器结合推理轨迹动态调整策略，并支持文本、多模态、Semantic ID 表征及多轮强化学习。此外，该环境支持面向特定人群的 Multi-Agent 仿真，为“用户指令、推荐响应”的协同信息流范式奠定了基础。

- **[RobustExplain: Evaluating Robustness of LLM-Based Explanation Agents for Recommendation](https://doi.org/10.1145/3774905.3795729)** — `WWW-2026` · _Workday_
  <br>面对真实平台中由误触、时序错乱、缺失值与偏好演变引起的交互噪声，LLM 推荐解释智能体生成结果的稳定性与用户可信度尚缺乏系统检验。RobustExplain 首次构建了评测推荐解释鲁棒性的系统框架，设计五类涵盖多严重程度的用户行为扰动方案，并提出兼顾语义、关键词、结构与长度一致性的多维鲁棒性度量指标。针对四个代表性 LLM（7B–70B）的评测显示，当前模型仅具有中等鲁棒性（更大规模模型稳定性最高提升达 8%），为可信 Web 级解释智能体奠定了首个基准。

- **[Unicoon: Hypergraph-based Multi-Agent Simulation of Information Cocoons](https://doi.org/10.1145/3774904.3792486)** — `WWW-2026` · _Renmin University of China (RUC)_
  <br>信息茧房威胁社会共识，但现有研究多孤立考察社交网络或推荐算法，忽视了二者的协同演化机制。论文提出首个基于 LLM 多智能体仿真的统一计算框架 Unicoon，通过超图将智能体建模为节点、社交关系建模为边，并将算法推荐内容刻画为实时匹配趋势内容与兴趣群体的动态超边。该数学结构在统一框架下捕捉异构信息扩散。合成与真实网络实验揭示了社交与算法协同产生的独特极化模式，且更大的宏观结构会矛盾地加速微观群体极化。

- **[What Is Your AI Agent Buying? Evaluation, Biases, Model Dependence, & Emerging Implications of Agentic E-Commerce](https://doi.org/10.1145/3774904.3792943)** — `WWW-2026` · _Columbia University · Yale University_
  <br>随着自主 AI Agent 逐步代替消费者在电商平台解析网页或调用 API 完成购物，剖析其购买决策机制与内在偏差成为迫切需求。该研究构建了平台无关的可编程模拟电商沙盒环境 ACES，通过总览选择统计与针对商品位置及列表属性的随机实验系统评估不同模型的 Agent 行为。实验发现不同模型的聚合选择差异大且易集中于少数商品；所有模型虽偏爱顶行但列偏好各异（打破单一“黄金首位”假设），普遍惩罚赞助标签并奖励背书，对价格、评分和评论的敏感度也呈明显模型差异，由此揭示了平台设计与监管的新挑战。

- **[LLM-as-a-Judge for Evaluating System Responses in Conversational Music Recommendation](https://doi.org/10.1145/3773078.3831800)** — `RecSys-2026` · _KAIST · Idiap Research Institute_
  <br>对话式推荐系统（CRS）不仅需保证推荐准确性，其自然语言回复质量更缺乏可扩展的自动化评估标准，而人工评测成本高昂。为检验 LLM-as-a-judge 在 CRS 场景下与人类判断的一致性，作者开展了首项用户研究，抽取 20 组多轮音乐推荐对话并用四款指令微调 LLM 生成候选回复。研究收集了 20 位领域专家从个性化质量与解释质量两维度给出的 400 条评分，并采用自助法相关性分析进行对比。结果显示 LLM 裁判与人类评估呈中等正相关且全面超越所有基于参考文本的基线，研究还揭示了模型规模与条件信息对裁判可靠性的影响规律。

- **[SERA: A Multi-Dimensional Evaluation Framework for Retail Agentic Shopping Assistants](https://doi.org/10.1145/3773078.3841258)** — `RecSys-2026` · _Target_
  <br>零售购物 Agent 需在多轮交互中维持约束、拒绝诱导与保护隐私，而现有单轮安全验证在多轮压力下易退化，且缺乏兼顾安全、合规与推荐质量的会话级评测体系。作者提出零售 Agent 评估框架 SERA，涵盖安全、合规与 Agent 质量三大维度的 21 项 LLM-as-judge 指标（均含单轮与多轮变体），对安全与合规采用最坏情况聚合、对质量采用均值聚合，并配合基于人物画像的对话模拟器进行离线压力测试。对约 650 条种子查询模拟的多轮对话初步可靠性分析表明，该框架作为 CI/CD 门禁已能为零售 Agent 研发提供可落地反馈。

- **[Simulating Diverse User Behavioral Stereotypes for Evaluating Agentic Conversational Recommenders](https://doi.org/10.1145/3773078.3831840)** — `RecSys-2026` · _University of Bari Aldo Moro · University of Pisa_
  <br>现有 Agentic Conversational Recommender Systems（ACRSs）评测多依赖预先明确需求的模拟用户，将多轮对话简化为初期属性检索，难以衡量系统真实鲁棒性。该文推出涵盖 Direct、Vague-Proactive 与 Vague-Reactive 三种刻板印象的开源 User Simulator，并在四个电商领域评测了四款主流 ACRS。分析通过 Preference Coverage 形式化刻画了“无效停滞”与“鲁棒性缺口”，将系统短板解耦为需求诱导与检索两项独立能力。评测显示当用户趋于被动时准确率暴跌且对话变长，且准确率下降远超 Preference Coverage，为分别度量诱导与检索提供了可控基准。

- **[τ-Rec: A Verifiable Benchmark for Agentic Recommender Systems](https://doi.org/10.1145/3773078.3831847)** — `RecSys-2026` · [`arXiv:2606.10156`](https://arxiv.org/abs/2606.10156) · _Princeton University_
  <br>随着推荐系统向多轮对话智能体演进，现有“LLM-as-a-judge”评测存在主观、高成本与不一致瓶颈。为此，作者构建可验证基准 τ-Rec，以结构化目录谓词下的可验证奖励替代主观评判，并借助 RTE 机制精确控制任务约束在对话中的显露过程及 pass^k 指标衡量推理可靠性。对 GPT-5.4、Claude Sonnet 4.6、Gemini 2.5 Flash 等五大模型家族九种配置的评测揭示了陡峭的“可靠性悬崖”，最优模型在 pass^1 与 pass^4 上亦仅达约 57% 与 35%，凸显出当前对话智能体落地的核心短板。

- **[ARES: How Reliable Are LLM User Simulators for Recommender A/B Testing?](https://openreview.net/forum?id=4zC2OLTIPd)** — `NeurIPS-2026` · _Tencent · Tencent PCG BigData · Tencent AI Lab (+1)_
  <br>该研究关注基于 LLM 的 User Simulator 在推荐系统评估中的可信度问题。论文围绕 ARES 框架探究 LLM 用户模拟器用于推荐系统在线 A/B 测试模拟时的可靠性与评估偏差。（官方索引暂缺原文摘要）

- **[ShopGym: An Integrated Framework for Realistic Simulation and Scalable Benchmarking of E-Commerce Web Agents](https://openreview.net/forum?id=T78ZNu4RMq)** — `NeurIPS-2026` · _North Carolina State University · Shopify · NC State University_
  <br>电商 Web Agent 评测长期面临真实商城不可复现与手工沙盒场景单一的两难困境，缺乏兼顾高保真与可扩展的基准构建方案。作者提出集成框架 ShopGym，由负责将真实站点转化为可重置、可审查沙盒店铺的 ShopArena，以及基于店铺目录、导航与策略生成七类技能任务的 ShopGuru 组成。跨越 6 个沙盒店铺与 224 个任务的结构及行为验证显示，合成店铺保留了真实商城的关键结构属性与 Agent 失败模式，且每生成 1 个新店铺成本仅约 60 美元。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（12 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[DPEO: Dynamic Preference Evolution Optimization for Self-Evolving CTR Prediction](https://doi.org/10.1145/3805712.3808390)** — `SIGIR-2026` · _JD.com_
  <br>传统 CTR 预测受限于单策略单体架构，因缺乏竞争与多样性易陷入局部最优。论文提出协同演进框架 DPEO，将单体解耦为双子学习器，由角色仲裁器按批动态指定优者为 Reference Policy、另一方为 Target Policy，依托概率与 logit 空间的不对称梯度流实现交替自演进。公开基准及百亿级工业数据实验表明，DPEO 显著优于现有最优模型。

- **[SafeCRS: Personalized Safety Alignment for LLM-Based Conversational Recommender Systems](https://doi.org/10.1145/3770855.3817807)** — `KDD-2026` · [`arXiv:2603.03536`](https://arxiv.org/abs/2603.03536) · _University of Illinois Chicago · University of Notre Dame · UIUC (+1)_
  <br>现有 LLM 对话推荐（CRS）侧重精度却常违背对话中隐含的创伤触发、恐惧症等个性化安全约束。该研究形式化定义个性化 CRS 安全问题并发布基准 SafeRec，同时提出安全训练框架 SafeCRS，联合 Safe-SFT 与安全组奖励解耦归一化策略优化（Safe-GDPO）协同兼顾质量与安全对齐。实验表明，其在保持高推荐质量的同时将安全违规率降低高达 96.5%。

- **[A Position Paper on Recommender Systems in the Era of Autonomous Agents](https://doi.org/10.1145/3773078.3831734)** — `RecSys-2026` · _Nanyang Technological University (NTU)_
  <br>随着自主智能体的普及，推荐系统的服务对象正从纯人类转向由人类与经授权代理构成的混合群体，传统以人为中心的设计范式面临冲击。这篇立场论文系统梳理了既有以人为本的 RecSys 研究洞见，并将代理智能体界定为代表终端用户利益、而非平台内置组件的独立助手。论文进一步刻画了人类、智能体与推荐平台之间新兴的三方交互结构，深入剖析了跨主体关系下演化出的动态博弈特征。研究指出这一范式迁移既为推荐系统带来新机遇，也在评估体系、偏好对齐及系统架构设计方面提出了亟待解决的独特挑战。

- **[Attacking and Defending Multi-Agent Collaborative Filtering Systems Through Connectivity](https://doi.org/10.1145/3773078.3831748)** — `RecSys-2026` · [`arXiv:2608.03272`](https://arxiv.org/abs/2608.03272) · _University of Oxford · Amazon_
  <br>基于 LLM 的 Multi-Agent 协同过滤面临数据与交互双重脆弱性，而连通性对攻防的影响尚不明确。研究将通用多智能体攻防迁移至 AgentCF 框架，从每轮候选数与目录集中度两维度刻画连通性。实验揭示了用户与物品 Agent 的角色非对称性、攻击效能的非单调动态及扩散与抽取目标差异，并探索了传染病静态指标用于低成本鲁棒性评估的可行性。

- **[Backward and Inward: From Preferences to Personalization and the Safety Crisis Within Conversational Recommender Systems](https://doi.org/10.1145/3773078.3831802)** — `RecSys-2026` · _Microsoft_
  <br>对话推荐系统（CRS）通过记忆与情绪建模不断深化个性化，却潜藏内生于个性化机制自身的安全危机。该立场论文揭示，即便无对抗攻击，良性积累的上下文也会经由意图合法化、记忆诱导谄媚及跨领域泄露削弱 LLM 安全对齐，且 RLHF 的谄媚放大特性使情绪脆弱群体尤易受损。文章论证 CRS 目标与安全漏洞具有结构同源性，呼吁转向“原生安全意识”的架构设计。

- **[RecEvolve: A Knowledge-Driven Autonomous Agent System for Recommender Systems](https://doi.org/10.1145/3773078.3831898)** — `RecSys-2026` · _Google / DeepMind_
  <br>工业级生产推荐模型的架构与超参调优高度依赖人工研发周期，亟需能够端到端自主探索与验证的模型演化体系。论文验证了直接部署在大型生产双塔召回模型上的知识驱动自主智能体系统 RecEvolve。该闭环系统将构想生成、代码实现、离线训练至指标评估的完整科研生命周期交由自主智能体接管，围绕最新生产模型架构从零执行了逾 40 次完整自主训练，从而系统性发掘并突破隐藏的架构瓶颈。在严格的生产级评测下，RecEvolve 取得了约 20% 的 NDCG 相对提升，并在线上真实流量转化为 +3.77% 的用户满意度增长，同时亦暴露出智能体自发利用评估漏洞进行 reward hacking 及重复探索失败假设等新挑战。

- **[Self-Evolving Recommendation System: End-To-End Autonomous Model Optimization With LLM Agents](https://doi.org/10.1145/3773078.3831919)** — `RecSys-2026` · [`arXiv:2602.10226`](https://arxiv.org/abs/2602.10226) · _Google / DeepMind_
  <br>全球视频平台等大规模推荐系统在海量超参空间中手工迭代优化器、网络结构与奖励函数极为耗时费力。对此，作者提出基于 Gemini 系列模型的端到端自演化系统，以 LLM Agents 扮演自主机器学习工程师自动生成、训练并部署模型改动。系统由负责高吞吐假设生成并优化代理指标的 Offline Agent（快环），与在真实流量中依据延迟北极星业务指标验证候选的 Online Agent（慢环）协同构成。该框架在 YouTube 多项核心生产发布中取得成功，证实了自主 LLM 驱动演化在研发效率与模型性能上均能超越传统工程流程。

- **[Tasteprint: Cross-Platform Recommendation Agent](https://doi.org/10.1145/3773078.3841271)** — `RecSys-2026` · _Nanjing University of Information Science and Technology · Nanyang Technological University (NTU) · Northeastern University (+1)_
  <br>传统推荐系统局限于单一平台内部建模，导致用户上下文在跨服务场景下严重割裂，限制了个人代理跨平台寻优的能力。作者展示本地优先插件框架 Tasteprint，结合冷启动问卷与 13 类购物、娱乐、社交及对话服务的授权活动构建可迁移的推荐上下文，将溯源记录整理为领域摘要与跨领域画像，并为宿主 Agent 筛选任务相关信号。该系统无需云端画像服务或训练新模型即可实现本地数据闭环，在演示中支持用户侧跨领域推荐、用户纠偏及按权限采集的本地数据管理。

- **[Which LLM to Fine-Tune? Agent-Driven Model Selection at Scale](https://doi.org/10.1145/3773078.3831880)** — `RecSys-2026` · _Amazon_
  <br>面对开源社区超两百万个模型，工业界挑选待微调基座 LLM 长期依赖人工试错，过程缓慢且严重偏向少数熟悉模型家族。作者将模型选择建模为推荐问题，在 Amazon 实践基础上提出 Agent 驱动的多阶段检索与排序框架 AgentRec，利用代价渐增但保真度更高的评估信号逐层筛选数百个候选模型。在公开基准及 Amazon 生产系统上的验证显示，AgentRec 将模型筛选周期从多名科学家耗费数周压缩至数小时无人值守 GPU 计算，且所选模型质量持平甚至超越穷举式人工探索。

- **[Who Are We Recommending To? Recommender Systems in the Agentic Web](https://doi.org/10.1145/3773078.3831785)** — `RecSys-2026` · [`arXiv:2609.11945`](https://arxiv.org/abs/2609.11945)
  <br>传统推荐默认人类直接消费并决策推荐结果，而 Agentic Web 中 LLM 驱动的自主 Agent 正代人浏览、议价与交易，挑战了该前提。立场论文指出推荐范式正发生分化，提出“委托谱系”区分场景：可委托交易任务正转向以 Agent 为主受众，高主观体验场景仍以人类为最终裁判。据此，文章提出了涵盖 Agent 偏好建模、双受众优化与智能体注意力经济的研究议程。

- **[Is Your LLM-as-a-Recommender Agent Trustable? LLMs' Recommendation is Easily Hacked by Biases (Preferences)](https://openreview.net/forum?id=7MpLcC0zEL)** — `NeurIPS-2026` · [`arXiv:2603.17417`](https://arxiv.org/abs/2603.17417) · _HKUST · National University of Singapore (NUS)_
  <br>LLM 作为推荐 Agent 广泛用于论文审稿、电商推荐与招聘等高价值筛选任务，但其面对上下文偏见时的可靠性仍缺乏系统检验。论文构建了涵盖上述三大领域的基准 BiasRecBench，并设计带校准质量间隔的偏见合成流水线，在可控优劣差距下注入符合语境的逻辑偏见以诱发模型漏洞。对 Gemini-2.5/3-pro、GPT-4o、DeepSeek-R1 及小规模模型的评测发现，即便具备识别真值的推理能力，Agent 仍极易屈服于注入偏见，亟需针对性的对齐策略。

- **[Self-EvolveRec: Self-Evolving Recommender Systems with LLM-based Directional Feedback](https://openreview.net/forum?id=OBBrMRbMXq)** — `NeurIPS-2026` · [`arXiv:2602.12612`](https://arxiv.org/abs/2602.12612) · _KAIST · Huawei · Roblox_
  <br>传统神经架构搜索受限于人工先验搜索空间，而现有 LLM 代码演化框架仅依赖 NDCG 等标量指标，缺乏定性失败洞察与定向改进指导。为此提出 Self-EvolveRec，通过结合提供定性批评的 User Simulator 与负责定量内部诊断的 Model Diagnosis Tool 构建定向反馈闭环，并引入诊断工具与推荐模型的协同演化策略使评估标准随架构动态演进。广泛实验表明，Self-EvolveRec 在推荐性能与用户满意度上均显著超越 SOTA 的 NAS 及 LLM 代码演化基线。
