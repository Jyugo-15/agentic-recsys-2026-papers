# arXiv 2026 推荐 Agent 与核心大组预印本雷达（2026.01–12.17）

> 已严格去重 Track 1/2 重复论文 ｜ 收录全部 **135 篇 `🤖 Core-Agent`** + **179 篇大组 `📎 Adjacent`**（共 **314 篇**），组内 `🤖 Core-Agent` 与 `🏛️ 大组` 优先、按日期倒序 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 用户状态与长期记忆（26 篇）](#t1)
  - [🛠️ 规划、工具调度与对话 Agent（54 篇）](#t2)
  - [🧬 生成式推理与 Semantic ID（127 篇）](#t3)
  - [🎯 RL 后训练、奖励与信用分配（32 篇）](#t4)
  - [⚖️ 因果推断、去偏与反事实推荐（12 篇）](#t5)
  - [📊 用户模拟、沙盒与评测基准（30 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全隐私（33 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [用户状态与长期记忆 / User State & Lifelong Memory](#t1) | 26 | 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。 |
| 🛠️ | [规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents](#t2) | 54 | 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [生成式推理与 Semantic ID / Generative Reasoning & Semantic ID](#t3) | 127 | 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。 |
| 🎯 | [RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment](#t4) | 32 | 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。 |
| ⚖️ | [因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec](#t5) | 12 | 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。 |
| 📊 | [用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation](#t6) | 30 | 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy](#t7) | 33 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 用户状态与长期记忆 / User State & Lifelong Memory（26 篇）

> 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。

- **[Agent Memory as Recommendation: Recommender-System Design for Long-Term Memory of LLM Agents](https://arxiv.org/abs/2610.34673)** — `🤖 Core-Agent` · 🏛️ `2026-10-26` · `arXiv:2610.34673` · _Fudan University_
  <br>**问题与动机**：长程 LLM 智能体每次请求都需从膨胀的记忆库中挑选少数条目放入有限上下文窗口；现有方法依赖高频调用 LLM 构建笔记或图谱，不仅在线开销高，且组件孤立设计使精度归因困难。
  <br>**核心方法**：将智能体记忆选择形式化为预算受限的列表推荐，以当前请求为“用户”、历史记忆为“物品”、上下文窗口为“推荐列表”；据此提出 AgentMemRec，将推荐系统的候选召回、学习排序与列表构建级联迁移至记忆筛选中，无需在写入或筛选阶段调用 LLM 即可实现高证据覆盖。

- **[AgentWebRec: Compact Evidence Fusion over the Agent Web for Personalized Recommendation](https://arxiv.org/abs/2610.01705)** — `🤖 Core-Agent` · 🏛️ `2026-10-01` · `arXiv:2610.01705` · _Beihang University · HKUST_
  <br>**问题与动机**：当推荐演进为“用户—智能体网络—平台”通路后，用户语义分散在互不透明的各个人智能体本地，仅能通过有限预算查询获取，且跨智能体反馈稀疏异构，无法直接沿用传统集中式数据聚合学习。
  <br>**核心方法**：提出轻量证据融合框架 AgentWebRec，将推荐重构为有限预算下的任务态按需取证与融合问题：决策时在本地融合平台物品语义与目标用户智能体私有记忆中的任务相关证据，仅当本地信息不足时按需向相邻用户智能体发起有界查询，在保留各记忆本地化前提下完成排序。

- **[ReMem: Rethinking Perception and Memory in Long-Context Recommendation Agents](https://arxiv.org/abs/2609.37311)** — `🤖 Core-Agent` · 🏛️ `2026-09-29` · `arXiv:2609.37311` · _Hong Kong Polytechnic University (PolyU) · Nanyang Technological University (NTU)_
  <br>**问题与动机**：主动型用户侧推荐智能体在真实网页环境中面临两大瓶颈：直接解析噪声繁杂的原始 HTML 导致物品感知脆弱，以及超长交互历史与多步轨迹超出上下文窗口引发长程推理低效。
  <br>**核心方法**：提出融合多模态感知与动态记忆的框架 ReMem：用页面截图配合 OCR 工具替代原始 HTML 解析以提取结构化证据；采用分块顺序更新策略在固定预算内线性压缩超长历史并维持自回归连贯性；并设计结合推荐信息与任务指标的 multi-memory GRPO 优化记忆更新器。

- **[AtomRec: Evolving Atomic Memory for Agentic Recommendation](https://arxiv.org/abs/2609.04882)** — `🤖 Core-Agent` · 🏛️ `2026-09-04` · `arXiv:2609.04882` · _Xiaohongshu · Xi’an Jiaotong-Liverpool University · Peking University (PKU) (+2)_
  <br>**问题与动机**：现有智能体推荐记忆机制常将用户与物品信息压缩为粗粒度文本摘要并仅以标量协同边相连，导致用户兴趣演化时难以保留细粒度偏好阶段，也无法检索出可解释的多跳协同证据。
  <br>**核心方法**：提出具备演化原子协同记忆的框架 AtomRec：将用户与物品记忆拆解为结构化原子单元并建立跨记忆语义连接，当新交互到达时动态更新相关历史字段；推荐时沿语义链路检索多跳证据路径替代孤立邻域摘要，从而以可追溯的协同信号支撑排序决策。

- **[Agents as Knowledge Integrator and Utilizer in Multimodal Recommendation](https://arxiv.org/abs/2608.29410)** — `🤖 Core-Agent` · 🏛️ `2026-08-29` · `arXiv:2608.29410` · _University of Hong Kong (HKU) · BIT · Peking University (PKU) (+2)_
  <br>**问题与动机**：现有网络多模态推荐方法通常直接将图文特征注入表征或依据模态相似度构建同构图，未结合用户交互行为对多模态内容进行联合解译，导致多模态信号与推荐目标间存在语义错位。
  <br>**核心方法**：提出双智能体协同的多模态框架 AgentMMRec：Integrator Agent 联合训练交互行为与物品多模态内容，提炼对齐推荐目标的用户偏好与物品属性存入可复用知识记忆；Utilizer Agent 在评测期冻结该记忆，将其转化为精炼的模态物品图与行为感知同构图并完成候选重排。

- **[Enhancing Group Recommendation with Memory-Augmented Reasoning in LLM Agent](https://arxiv.org/abs/2608.21939)** — `🤖 Core-Agent` · 🏛️ `2026-08-22` · `arXiv:2608.21939` · _Capital Normal University · University of Queensland (UQ)_
  <br>**问题与动机**：群组推荐的核心在于刻画偏好随时间的动态演变并解释群体共识的形成过程，而现有 LLM 方法多将交互历史视为静态文本，既忽略偏好动态性，也缺乏对复杂群体决策流程的显式推理建模。
  <br>**核心方法**：提出记忆增强推理智能体 AGR：记忆模块利用基于 token 的哈希表动态执行群体与用户记录的插入、更新、检索、遗忘及画像摘要；推理模块依次执行兴趣汇总、共识精炼、多维评估与可解释生成；训练上采用 SFT 初始化模块调用并结合 GRPO 强化两模块协同。

- **[Seeing and Reflecting: Multimodal Memory-Enhanced Agent Collaboration for Recommendation](https://arxiv.org/abs/2607.07108)** — `🤖 Core-Agent` · 🏛️ `2026-07-08` · `arXiv:2607.07108` · _Tsinghua University · USTC · Peking University (PKU) (+3)_
  <br>**问题与动机**：现有基于 LLM 的智能体推荐过度依赖纯文本输入与粗粒度记忆摘要更新，在视觉主导的商品推荐场景下容易丢失关键视觉证据，并因语义噪声积累导致偏好漂移。
  <br>**核心方法**：提出双轨记忆增强的多智能体协同框架 MMEACR：推理轨由用户与物品记忆智能体维护持久化多模态记忆，并通过属性引导的强化与反思机制精准更新；匹配轨基于原始交互叙事与商品图像构建解耦的多模态嵌入记忆保留细粒度信号，最终通过加权倒数排序融合双轨结果。

- **[Autonomous Information Seeking: A Roadmap for Agentic Recommender Systems](https://arxiv.org/abs/2607.04433)** — `🤖 Core-Agent` · 🏛️ `2026-07-05` · `arXiv:2607.04433` · _National University of Singapore (NUS) · Polytechnic University of Bari · Renmin University of China (RUC) (+1)_
  <br>**问题与动机**：随着具备推理与规划能力的 LLM 智能体融入推荐领域，既有综述尚缺乏按自主性等级统筹三大智能体推荐范式的统一框架，也未系统厘清轨迹级评测与仿真校准等新兴核心难题。
  <br>**核心方法**：作为系统性综述，构建以自主性分级为纵轴、智能体辅助、智能体即推荐器与智能体即用户模拟器三大范式为横轴的统一分类蓝图，逐层剖析画像、记忆、Tool Use、工作流与优化机制等组件，并梳理轨迹级评估、贡献归因与 User Simulator 校准等开放评测难题。

- **[RRCM: Ranking-Driven Retrieval over Collaborative and Meta Memories for LLM Recommendation](https://arxiv.org/abs/2605.07129)** — `🤖 Core-Agent` · 🏛️ `2026-05-08` · `arXiv:2605.07129` · _The University of Texas at Austin · UIUC · University of Illinois Chicago (+2)_
  <br>**问题与动机**：现有 LLM 推荐方法多依赖固定提示或静态检索规则注入协同与元数据证据，难以按样本需求自适应筛选信息；而全量拼接异构记录易引发上下文冗余与效率瓶颈，粗粒度压缩又会丢失关键细节。
  <br>**核心方法**：提出排序驱动的记忆检索推理框架 RRCM：以轻量用户历史为起点，将协同与元数据两类记忆统一表征为自然语言并通过统一接口按需调用，自主决策直接推荐、检索协同记忆、检索元记忆或交替推理；并利用基于最终排序结果的 `GRPO` 奖励直接优化记忆读取策略。

- **[AgenticRS-Architecture: System Design for Agentic Recommender Systems](https://arxiv.org/abs/2603.26085)** — `🤖 Core-Agent` · 🏛️ `2026-03-27` · `arXiv:2603.26085` · _Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：传统工业推荐系统围绕固定召回与排序流水线构建，模型设计、特征工程与部署实验各自割裂，新方法从论文解析到大规模训练验证的全生命周期仍高度依赖人工干预。
  <br>**核心方法**：提出覆盖工业推荐全生命周期的智能体系统架构 AutoModel：围绕模型、特征与资源三条轴线实例化模型训练、特征演化与性能实验三大智能体，并由共享协调与知识层串联记录决策、配置与结果；通过方法解析、代码生成到离线评测的自动化闭环，实现推荐系统局部自主且全局协同的持续演进。

- **[MemRec: Collaborative Memory-Augmented Agentic Recommender System](https://arxiv.org/abs/2601.08816)** — `🤖 Core-Agent` · 🏛️ `2026-01-13` · `arXiv:2601.08816`
  <br>**问题与动机**：现有 LLM 推荐智能体通常孤立地维护单个用户或物品的语义记忆，忽视了共现交互与群体关联等协同信号，对稀疏用户尤为不利；但直接将全局协同记忆输入推理模型又会造成严重的上下文过载、噪声干扰与高昂算力开销。
  <br>**核心方法**：提出将记忆管理与推荐推理架构解耦的协同记忆增强框架 MemRec：在后台引入专用轻量级语言模型持续维护并动态聚合协同记忆图谱，过滤冗余后提炼出高信噪比的关联上下文，再将其输入下游大参数推荐推理模型完成最终决策。

- **[GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of Adversarial Promotions in LLM-Based Recommendation](https://arxiv.org/abs/2611.22274)** — `🤖 Core-Agent` · `2026-11-17` · `arXiv:2611.22274` · _UNSW Sydney · Monash University · Macquarie University (+1)_
  <br>**问题与动机**：在以文本为核心媒介的 LLM 推荐系统中，面向商业推广的对抗性操纵更易得手且隐蔽性强，而现有的 LLM 检测器多以静态、单次且缺乏解释的黑盒方式运行，难以应对持续演变的攻击手法。
  <br>**核心方法**：提出记忆增强的智能体检测框架 GuardAgent，针对 LLM 推荐中的恶意推广攻击构建“感知—行动—反思—记忆”闭环：智能体在动态识别异常信号并执行检测后，通过反思提炼攻击规律并写入长期记忆以实现自我演化，从而自适应识别未知威胁模式并同步输出可解释的推理路径与判定结果。

- **[Memory-Aware Multi-Agent Architecture with LLM-based Orchestration for Conversational Recommendation](https://arxiv.org/abs/2611.08718)** — `🤖 Core-Agent` · `2026-11-05` · `arXiv:2611.08718`
  <br>**问题与动机**：现有对话推荐常将用户会话孤立看待，难以追踪长期意图的动态演变，且多把 LLM 当作孤立模块使用，缺乏记忆管理、检索与决策流程在系统层面的协同编排。
  <br>**核心方法**：构建以 LLM 为核心编排层的多智能体对话推荐架构，统一协调意图精炼、检索式构造与交互流转，并将长期记忆作为一等组件直接驱动路由选择与语义查询生成；同时针对重排后语义一致性提升却受限于候选曝光瓶颈的现象，提出语义一致性指标 SCS，从系统设计及评测维度补全传统排序指标的不足。

- **[When Memory Takes Gradients: Collaborative Vector Memory for Agentic Recommender Systems](https://arxiv.org/abs/2608.26895)** — `🤖 Core-Agent` · `2026-08-27` · `arXiv:2608.26895` · _Shenzhen Technology University_
  <br>**问题与动机**：现有智能体推荐依赖 LLM 逐条重写维护的文本记忆，不仅在覆盖全量交互历史时调用成本极高，而且物品间细粒度的协同相似关系在转译为自然语言句子时会严重失真。
  <br>**核心方法**：提出可微分的协同向量记忆框架 CoVeMem，利用冻结 LightGCN 提取的用户与物品状态构建向量记忆库；每次决策时，由当前候选集直接检索相关历史状态作为软词元（soft tokens）连同精简文本画像注入 LLM 上下文，并通过对比语义对齐与掩码候选列表联合训练教会模型读取向量记忆，最终以逐点判别方式输出候选评分，免除逐次交互重写记忆的开销。

- **[Mitigating Matthew Effect: Multi-Hypergraph Boosted Multi-Interest Self-Supervised Learning for Conversational Recommendation](https://arxiv.org/abs/2607.18609)** — `🤖 Core-Agent` · `2026-07-21` · `arXiv:2607.18609`
  <br>**问题与动机**：传统缓解马太效应的方法多面向静态推荐场景，难以应对对话推荐中因用户与系统动态反馈循环而随时间持续放大的热门偏置与长尾冷落问题。
  <br>**核心方法**：提出多超图增强的多兴趣自监督对话推荐框架 HiCore，构建物品、实体与词汇三个通道的超图来联合挖掘用户多层级细粒度兴趣，并结合自监督学习抑制动态对话反馈循环中的马太效应。

- **[RecGPT-V3 Technical Report](https://arxiv.org/abs/2607.15591)** — `🤖 Core-Agent` · `2026-07-17` · `arXiv:2607.15591`
  <br>**问题与动机**：大规模部署的 LLM 推荐系统面临三大瓶颈：无状态建模重复计算全量历史导致算力浪费、自然语言标签到物品映射存在信息损失，以及显式长思维链推理延迟过高。
  <br>**核心方法**：提出有状态混合模态推荐框架 RecGPT-V3：通过 Memory Hub 持续提炼演化的用户记忆替代全量历史重算；以混合模态基座联合推理文本与 Semantic ID 打通物品空间；再以潜意图推理将显式思维链压缩为可解码的紧凑潜 token 以控制推理开销。

- **[Agentic Recommender System with Hierarchical Belief-State Memory](https://arxiv.org/abs/2605.14401)** — `🤖 Core-Agent` · `2026-05-14` · `arXiv:2605.14401`
  <br>**问题与动机**：现有记忆增强 LLM 推荐智能体普遍采用扁平化记忆表示，容易将短暂交互噪声与长期稳定偏好混为一谈，且缺乏控制记忆全生命周期演化的自适应管理机制。
  <br>**核心方法**：提出分层信念状态记忆推荐框架 MARS，构建事件记忆、带强度与证据追踪的可变偏好记忆、以及自然语言画像记忆三层结构，将噪声交互渐进抽象为用户偏好估计；并由 LLM 规划器自适应调度提取、强化、削弱、整合、遗忘与重合成六类生命周期操作。

- **[AMEM4Rec: Leveraging Cross-User Similarity for Memory Evolution in Agentic LLM Recommenders](https://arxiv.org/abs/2602.08837)** — `🤖 Core-Agent` · `2026-02-09` · `arXiv:2602.08837` · _VinUniversity_
  <br>**问题与动机**：基于微调的 LLM 推荐参数效率低，基于提示词的推理受限于上下文长度与幻觉风险，且现有智能体推荐大多只关注语义知识而忽视了对隐式偏好至关重要的协同过滤信号。
  <br>**核心方法**：提出通过跨用户记忆演化端到端学习协同信号的智能体推荐框架 AMEM4Rec：将各用户历史中的抽象行为模式存入全局记忆池，在池内将新记忆与相似历史记忆关联并持续迭代演化以强化跨用户共享模式，从而无需依赖外部预训练协同过滤模型即可捕捉协同信号。

- **[From Atom to Community: Structured and Evolving Agent Memory for User Behavior Modeling](https://arxiv.org/abs/2601.16872)** — `🤖 Core-Agent` · `2026-01-23` · `arXiv:2601.16872` · _Hefei University of Technology_
  <br>**问题与动机**：现有推荐智能体多用单一非结构化文本摘要表示用户偏好并通过直接覆写更新记忆，面对点击等无真值监督的隐式行为时，易混淆多维兴趣、遗忘历史偏好且难以利用跨用户协同信号。
  <br>**核心方法**：提出结构化与可演化的智能体记忆框架 STEAM：将用户多维偏好拆解为关联具体观测行为的原子记忆单元，并将跨用户相似记忆聚合成社区以提炼原型记忆，实现协同信号传播；同时引入记忆整合与新兴趣生成等自适应演化机制，持续提炼并更新动态用户画像。

- **[Hierarchical Conditional Transition Memory for Generative Recommendation](https://arxiv.org/abs/2612.03251)** — `📎 Adjacent` · 🏛️ `2026-12-02` · `arXiv:2612.03251` · _USTC · BUPT · Shanxi University_
  <br>**问题与动机**：Semantic ID 生成式推荐需同时处理跨实例复用的细粒度 token 转移结构与基于用户历史的动态上下文推理，标准稠密 Transformer 将二者混杂在统一计算中，未能充分挖掘可复用转移模式。
  <br>**核心方法**：提出分层条件转移记忆 HCTM，将生成解耦为转移查找与上下文推理：分别在编码端引入物品内部 token 记忆、在解码端引入前缀条件转移记忆，并通过上下文条件残差门控将检索到的转移记忆融入隐藏状态，实现可复用结构模式的高效提取。

- **[Beyond Sequences: Distilling Structured Decision Memory for LLM Recommendation](https://arxiv.org/abs/2610.11501)** — `📎 Adjacent` · 🏛️ `2026-10-08` · `arXiv:2610.11501` · _Alibaba Group_
  <br>**问题与动机**：现有基于 LLM 的推荐多仅建模单一行为或将异构行为拍平为同构序列，抹除了不同行为在决策中的角色差异及价格-质量权衡等语义层次，导致面对高度相似物品的“艰难抉择”场景时性能下降。
  <br>**核心方法**：提出结构化决策记忆增强框架 MARI：离线通过事后决策蒸馏从异构行为与用户评论中提炼包含目标、约束与权衡逻辑的精简结构化决策记忆并存入记忆库；在线推理时仅检索相关决策记忆辅助 LLM 推理，兼顾复杂抉择场景的可解释性与低延迟扩展性。

- **[MuSeR: Scalable Long-sequence Recommendation with Multi-interest Modeling](https://arxiv.org/abs/2609.23677)** — `📎 Adjacent` · 🏛️ `2026-09-20` · `arXiv:2609.23677` · _Baidu · City University of Hong Kong (CityU) · CUHK_
  <br>**问题与动机**：超长用户行为序列蕴含稳定且多样的偏好信号，但受限于严格延迟与内存预算，工业系统常截断历史至数百步，浪费长期兴趣；同时用户在跨模态场景下的多元意图也难以仅靠稀疏 ID 嵌入充分表达。
  <br>**核心方法**：提出可扩展长序列多兴趣召回系统 MuSeR：采用分层时间压缩保留近期全量行为并渐进池化远期片段以容纳超长历史，结合正交正则化的多查询兴趣解耦提取与 LLM 蒸馏文本摘要增强多模态语义对齐；工程上辅以异步自适应缓存刷新及异构硬件层级束搜索实现生产部署。

- **[LoopMemGR: From Behavior Logs to Evolving Memory for Generative Recommendation](https://arxiv.org/abs/2607.27647)** — `📎 Adjacent` · 🏛️ `2026-07-30` · `arXiv:2607.27647` · _Alibaba Group_
  <br>**问题与动机**：现有生成式推荐仅将用户行为历史作为上下文，每次请求后即丢弃系统推荐决策，形成“只记用户、不记系统”的非对称记忆，导致偏好验证与负反馈等经验无法跨请求复用。
  <br>**核心方法**：提出闭环经验记忆框架 LoopMemGR，增设推荐经验日志记录历史“推荐-反馈”轨迹，并从近期动态、高频模式与跨用户全局规律三视角提取证据，压缩为固定数量的经验 token 输入生成式骨干。

- **[Conditional Memory Enhanced Item Representation for Generative Recommendation](https://arxiv.org/abs/2605.11447)** — `📎 Adjacent` · 🏛️ `2026-05-12` · `arXiv:2605.11447` · _City University of Hong Kong (CityU) · Tsinghua University_
  <br>**问题与动机**：现有生成式推荐在表征衔接环节存在两大短板：量化或压缩造成物品语义流失，且物品内部编码组合及物品间前缀转移等结构化 Semantic ID 关系未能显式保留。
  <br>**核心方法**：提出条件记忆增强表征框架 ComeIR：通过物品引导的词元评分利用原始嵌入评估各 Semantic ID 编码贡献以恢复语义，借助双层条件记忆分别捕获物品内组合与物品间转移模式并融入历史表征，最后利用记忆恢复预测头结合前缀与历史转移证据完成生成。

- **[When KV Meets Embeddings: Dynamic GPU Memory Allocation for Accelerating Generative Recommender Serving](https://arxiv.org/abs/2605.04450)** — `📎 Adjacent` · 🏛️ `2026-05-06` · `arXiv:2605.04450` · _Hong Kong Baptist University · Alibaba Group_
  <br>**问题与动机**：生成式推荐服务中嵌入热缓存与 KV 缓存竞争有限 GPU 显存，而最优配比随负载动态变化；现有静态分配或朴素在线重调易引发关键路径数据回填，导致严重的尾延迟违约。
  <br>**核心方法**：提出运行时协同管理系统 RACER：一方面采用三层 PPO 控制器（冻结基础策略、在线残差适配器及突发恢复控制器）实现微秒级自适应显存分配；另一方面设计缓存感知调度器，综合考量 KV 驻留、嵌入局部性与节点负载来路由请求。

- **[Efficient Retrieval Scaling with Hierarchical Indexing for Large Scale Recommendation](https://arxiv.org/abs/2604.12965)** — `📎 Adjacent` · 🏛️ `2026-04-14` · `arXiv:2604.12965` · _Meta_
  <br>**问题与动机**：大规模基础召回模型部署成本极高，现有依赖离线缓存或蒸馏为小模型的权宜方案虽能降本，却无法在推理时充分释放大模型本身的深层表征与检索推理能力。
  <br>**核心方法**：提出利用交叉注意力与残差量化为大规模基础召回模型联合学习分层索引记忆结构，在保持检索精确性的同时显著压缩搜索开销；并发现索引中间节点天然对应一组高价值样本，通过在推理前对该子集进行测试时微调进一步提升模型预测表现。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（54 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[Narratives as Guidance Paths: Interest Elicitation for Proactive Recommendation](https://arxiv.org/abs/2612.19667)** — `🤖 Core-Agent` · 🏛️ `2026-12-12` · `arXiv:2612.19667` · _Fudan University_
  <br>**问题与动机**：主动推荐通常依赖多轮中间物品推荐逐步引导用户至目标物品，交互冗长且灵活性受限；而直接用 LLM 生成单段推荐文本时，又常流于重复套话或静态商品描述，难以激发探索兴趣。
  <br>**核心方法**：提出基于叙事引导的兴趣激发范式 NGIE 及其三维度引导框架，依次通过基于用户偏好的内容选择建立偏好与目标的关联、兴趣导向的叙事规划编排渐进说服路径、对话风格实现生成自然叙事，并配套设计了评估叙事质量与引导有效性的评测框架。

- **[AgentCR: Self-Improving Agentic Recommendation by Evolving Decision Competence](https://arxiv.org/abs/2612.11277)** — `🤖 Core-Agent` · 🏛️ `2026-12-07` · `arXiv:2612.11277` · _Xiaohongshu · Renmin University of China (RUC)_
  <br>**问题与动机**：智能体推荐虽引入了显式偏好认知与多智能体协作，但更丰富的用户理解并不必然转化为更优决策，暴露出“偏好认知”与“实际决策能力”之间的脱节。
  <br>**核心方法**：提出经验驱动的多智能体自进化框架 AgentCR，经由两条路径将交互经验转化为决策能力：反思式经验留存从反馈中提炼可复用偏好知识以演进认知，参数化经验内化则将行为结果转化为保留先验的决策监督以更新排序策略，再共同反哺协同决策形成自改进闭环。

- **[Agent-R: Making More Evidence Matter in Agentic Multi-Path Recommendation](https://arxiv.org/abs/2612.01134)** — `🤖 Core-Agent` · 🏛️ `2026-12-01` · `arXiv:2612.01134` · _Xiaohongshu · Renmin University of China (RUC)_
  <br>**问题与动机**：多路召回推荐系统虽汇集了异构信号源，但在智能体协作中，相关候选仍可能在固定预算筛选时被遗漏，或因上下文偏好建模不足而在重排阶段被低估，使丰富证据未能转化为有效推荐。
  <br>**核心方法**：提出连接候选考量与上下文偏好精炼的双智能体框架 Agent-R：规划智能体在固定候选预算下自适应协调并分配异构召回路径以防漏召，排序智能体则结合用户记忆、上下文信息与现有推荐信号精细调整个性化排序，打通多路证据到最终决策的链路。

- **[Dialogue Generation for Conversational Recommendation Using User Search Interactions and Knowledge Graphs](https://arxiv.org/abs/2610.25182)** — `🤖 Core-Agent` · 🏛️ `2026-10-18` · `arXiv:2610.25182` · _KAIST · LG_
  <br>**问题与动机**：大规模对话式推荐数据集长期依赖高成本的人工编写与标注，现有构造流程难以低成本批量生成既符合真实搜索意图又具备实体关系知识支撑的高质量训练语料。
  <br>**核心方法**：提出自动化对话生成框架 SearCl，先依据用户搜索与点击日志切分查询会话并提取搜后选中的目标物品，再由可配置概率状态机调控对话流程，驱动扮演“求推荐者”与“推荐者”的双 LLM 智能体按轮次约束生成交互文本，其中推荐智能体结合由物品元数据构建的知识图谱进行事实落地。

- **[Re2A: Situated Conversational Recommendation via Rubric-based Preference Reasoning and Alignment](https://arxiv.org/abs/2609.18249)** — `🤖 Core-Agent` · 🏛️ `2026-09-16` · `arXiv:2609.18249`
  <br>**问题与动机**：面向共享物理场景的情境对话推荐需联合推理对话历史、共视画面与场景内物品属性，现有方法难以在交互中精准追踪显式偏好状态，且生成回复常顾此失彼，无法同时满足偏好与情境约束。
  <br>**核心方法**：提出“先推理后对齐”框架 Re2A：先利用自动化评分细则引导模型开展基于细则的偏好推理，从多轮对话与共视场景中提炼显式偏好状态；再以该偏好状态为条件进行偏好条件化优化，使生成的推荐回复同时对齐用户偏好满足度与物理情境一致性双重目标。

- **[Ask to Be Sure: Informative Interactions for Confident Multi-Turn LLM Recommendation](https://arxiv.org/abs/2608.15949)** — `🤖 Core-Agent` · 🏛️ `2026-08-16` · `arXiv:2608.15949` · _Amazon_
  <br>**问题与动机**：多轮对话推荐中，现有 LLM 要么依赖独立强化学习配合模板化追问，要么用另一 LLM 主观评判交互度，始终未能直接度量单次提问究竟为推荐决策降低了多少不确定性。
  <br>**核心方法**：提出以信息增益驱动的多轮交互策略，直接利用模型对推荐分布的熵减（entropy reduction）量化每次追问消除偏好不确定性的效果；在无需真实标注推荐目标的设定下，将该熵减作为奖励信号结合 SFT 与 DPO 微调 LLM，以学会发起高信息量的战略性提问。

- **[MACS: A Hybrid Multi-Agent Framework for Reliable Conversational E-Commerce Recommendation](https://arxiv.org/abs/2608.14068)** — `🤖 Core-Agent` · 🏛️ `2026-08-14` · `arXiv:2608.14068` · _Stanford University · University of Southern California · MIT_
  <br>**问题与动机**：在严格限定于商家自有固定目录、禁止联网搜索的电商对话场景下，纯提示词驱动的 LLM 常出现库存幻觉、多轮预算覆盖失效及品牌排除条件漂移等可靠性问题。
  <br>**核心方法**：提出混合多智能体框架 MACS：由 LLM 承担意图解析、偏好引导与自然语言回复生成，而商品检索、硬性约束过滤、品牌排除及渐进放宽等关键操作则交由商家智能体以确定性逻辑执行，并配备跨轮持久的会话偏好层精确维护预算重写与条件反转。

- **[Can We Steer the Black-Box? Towards Controllability-Centric Evaluation of Recommender Systems with Collaborative Agents](https://arxiv.org/abs/2607.13418)** — `🤖 Core-Agent` · 🏛️ `2026-07-15` · `arXiv:2607.13418` · _Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：现有推荐系统普遍如同黑盒，用户与监管方难以按特定意图引导推荐输出或审计其行为，而当前评测范式长期聚焦匹配精度，普遍缺失对系统“可控性”的系统化评估。
  <br>**核心方法**：提出协同多智能体可控性评测框架 CtrlBench-Rec，围绕“从显式指令到算法纠偏”的递进维度形式化三项核心任务：目标内容发现、兴趣画像塑形与流行度偏差缓解，通过智能体与推荐系统的多轮交互系统审计模型对显式引导及长尾内容调控的响应瓶颈。

- **[HGCRS: Hypergraph-Enhanced Generative Conversational Recommender System](https://arxiv.org/abs/2605.21987)** — `🤖 Core-Agent` · 🏛️ `2026-05-21` · `arXiv:2605.21987` · _Nanyang Technological University (NTU)_
  <br>**问题与动机**：统一生成式对话推荐系统普遍采用组合式 `Semantic ID` 表征物品，但结构化目录知识通常围绕物品级实体组织，二者在结构与粒度上的失配阻碍了系统有效利用目录关系知识。
  <br>**核心方法**：提出超图增强的生成式对话推荐模型 HGCRS：将每个物品构建为连接其 `Semantic ID` 编码与属性实体的超边以搭建编码—实体超图，并通过类型感知超图编码器将关系知识注入生成式选品过程；同时引入“模式—物品—回复”协议，联合建模含推荐轮次与纯对话轮次。

- **[Reddit2Deezer: A Scalable Dataset for Real-World Grounded Conversational Music Recommendation](https://arxiv.org/abs/2605.09120)** — `🤖 Core-Agent` · 🏛️ `2026-05-09` · `arXiv:2605.09120` · _UC San Diego (UCSD)_
  <br>**问题与动机**：对话式音乐推荐研究长期面临两难困境：真实对话语料规模受限，而大规模合成语料缺乏自然交互的真实性，且现有语料往往缺少与实际音乐实体及声学元数据的可靠对齐。
  <br>**核心方法**：基于真实社区中的帖子与叶评论对构建大规模对话音乐推荐数据集 Reddit2Deezer，同时提供保留真实对话原貌的原始版本与兼顾长期可复现性的改写版本，并将音乐实体链接至 Deezer 标识符以关联音频预览及流派、BPM 等元数据，经人工校验确保对话与实体对齐质量。

- **[Where and What: Reasoning Dynamic and Implicit Preferences in Situated Conversational Recommendation](https://arxiv.org/abs/2604.20749)** — `🤖 Core-Agent` · 🏛️ `2026-04-22` · `arXiv:2604.20749`
  <br>**问题与动机**：情境对话推荐不仅需要理解语言交互，还需应对视觉场景与用户隐含兴趣在多轮对话中相互影响、动态演变的复杂性，现有方法难以同时准确判断推荐时机、场景适配度与潜在偏好。
  <br>**核心方法**：提出情境偏好推理框架 SiPeR，融合两项核心机制：首先通过场景转移估计模块判断当前视觉场景是否满足用户需求，并在必要时引导用户切换至更合适的新场景；随后利用 `MLLM` 的似然概率执行贝叶斯逆向推理，结合场景上下文推断用户对候选物品的潜在偏好。

- **[Transparent and Controllable Recommendation Filtering via Multimodal Multi-Agent Collaboration](https://arxiv.org/abs/2604.17459)** — `🤖 Core-Agent` · 🏛️ `2026-04-19` · `arXiv:2604.17459` · _Fudan University · Microsoft_
  <br>**问题与动机**：现有基于 LLM 的推荐内容过滤方法缺乏对视觉不适内容的多模态感知，且极易发生“过度联想”幻觉（如将特定厌恶泛化至屏蔽正常科普内容），产生大量误杀并削弱用户对信息流的控制权。
  <br>**核心方法**：提出融合端云协同、多模态感知与 `Multi-Agent` 编排的透明可控过滤框架：通过基于事实依据的裁决流水线消除推断幻觉，降低跨模态误判；同时构建支持人在回路显式增量调整的动态双层偏好图，精准更新用户细粒度过滤意图并防止原有偏好被遗忘。

- **[RecThinker: An Agentic Framework for Tool-Augmented Reasoning in Recommendation](https://arxiv.org/abs/2603.09843)** — `🤖 Core-Agent` · 🏛️ `2026-03-10` · `arXiv:2603.09843` · _Renmin University of China (RUC) · JD.com_
  <br>**问题与动机**：现有基于 LLM 的推荐智能体多遵循被动信息获取范式，在静态流程或受限上下文中直接推理，当面对碎片化用户画像或稀疏物品元数据时，难以自主识别信息缺口并补充关键线索。
  <br>**核心方法**：提出工具增强推理的推荐智能体框架 RecThinker，采用“分析—规划—行动”范式评估信息充分性，并通过自主 `Tool Use` 动态调用用户侧、物品侧及协同信息工具链主动补全决策依据；训练上采用结合有监督微调与强化学习的自增强流程，兼顾推理路径内化与工具调用效率优化。

- **[ChainRec: An Agentic Recommender Learning to Route Tool Chains for Diverse and Evolving Interests](https://arxiv.org/abs/2602.10490)** — `🤖 Core-Agent` · 🏛️ `2026-02-11` · `arXiv:2602.10490` · _Chinese Academy of Sciences (CAS) · Tencent · Wuhan University_
  <br>**问题与动机**：现有推理型推荐智能体往往对所有推荐场景套用固定的工具调用或推理流程，面对冷启动、兴趣迁移等差异化用户上下文时，无法动态调整所需证据的获取路径与停止时机。
  <br>**核心方法**：提出动态路由工具链的推荐智能体 ChainRec：首先从专家交互轨迹中提炼构建标准化的工具智能体库，随后结合有监督微调与偏好优化训练规划器，使其能够根据当前用户上下文自适应决策工具选择、调用顺序以及推理终止时机。

- **[AgenticTagger: Structured Item Representation for Recommendation with LLM Agents](https://arxiv.org/abs/2602.05945)** — `🤖 Core-Agent` · 🏛️ `2026-02-05` · `arXiv:2602.05945`
  <br>**问题与动机**：直接利用 LLM 为物品生成开放式自然语言描述词时，由于生成空间缺乏约束，容易产生高基数、碎片化且表征质量参差的标签词表，反而制约下游检索与排序模型的建模效果。
  <br>**核心方法**：提出结构化物品表征框架 AgenticTagger，分两阶段构建可控语义空间：在词表构建阶段，由架构师 LLM 根据并行标注者 LLM 对真实物品数据的验证反馈进行多轮 `Multi-Agent` 反思迭代，提炼出层次化、低基数的高质量词表；在词表分配阶段，再严格依据该受控词表为各物品分配标准化描述序列。

- **[Integrating Vision-Centric Text Understanding for Conversational Recommender Systems](https://arxiv.org/abs/2601.13505)** — `🤖 Core-Agent` · 🏛️ `2026-01-20` · `arXiv:2601.13505` · _University of Queensland (UQ) · Griffith University_
  <br>**问题与动机**：对话推荐系统在引入实体描述与相关历史对话以丰富上下文时，长且异构的文本输入会引发上下文长度受限、文本风格不一致及无关噪声干扰等问题，制约偏好理解与回复生成。
  <br>**核心方法**：提出融合视觉中心文本理解的对话推荐框架 STARCRS，协同两条互补通路：其一为“屏幕阅读”通路，将辅助文本渲染编码为视觉词元以实现高效略读压缩；其二为 LLM 文本通路，聚焦少量核心对话内容进行精细推理；两者再通过结合对比对齐、交叉注意力交互与自适应门控的知识锚定融合模块实现优势互补。

- **[Learning How to Ask: Closing the User Information Gap through Multi-Turn Interactions](https://arxiv.org/abs/2612.17625)** — `🤖 Core-Agent` · `2026-12-10` · `arXiv:2612.17625` · _University of Southern California_
  <br>**问题与动机**：在面向新用户的多轮交互推荐与信息补全中，若仅用最终任务结果衡量交互质量，既无法针对单轮提问的好坏提供细粒度归因反馈，也难以教会模型判断何时信息已足够、应当适时停止追问。
  <br>**核心方法**：提出面向主动提问与停止时机学习的框架 BluePen：在训练阶段借助特权用户信息与多种行为特征的 `User Simulator`，引导模型对自身生成的提问是否存在信息遗漏或重复进行自我批判，并通过自蒸馏将批判经验内化至模型参数；推理阶段无需特权信息即可向新用户高效发问并适时终止交互。

- **[Needwise: Generation-Free Conversational Recommendation from Need-Level Typed Decisions](https://arxiv.org/abs/2611.31175)** — `🤖 Core-Agent` · `2026-11-23` · `arXiv:2611.31175` · _Adobe Systems_
  <br>**问题与动机**：对话推荐中用户需求动态增删且常超出商品目录的显式属性，现有 LLM 重排器每轮重读完整对话导致延迟高，且直接输出排序无法明确体现候选物品满足了哪些具体需求。
  <br>**核心方法**：提出免生成的对话推荐方法 Needwise，将偏好追踪与排序转化为面向固定选项的概率化类型决策：每轮通过单次类型化请求将用户话语映射至目录字段、保留未覆盖的长尾需求并更新历史状态；排序采用核心约束优先策略，先按品类、地点和价格分层，再将整体决策概率与各需求维度的支持、矛盾或未知判别概率等权融合。

- **[MADRec: Reliable Multi-Agent Reasoning with Evidence-Grounded Debate for Recommendation](https://arxiv.org/abs/2611.28604)** — `🤖 Core-Agent` · `2026-11-21` · `arXiv:2611.28604` · _Hefei University of Technology · Tongji University_
  <br>**问题与动机**：多智能体协作能从不同视角推进推荐推理，但现有框架缺乏对中间推理可靠性的评估机制，导致智能体间的错误判断持续传播并最终损害推荐质量。
  <br>**核心方法**：提出证据锚定的多智能体辩论框架 MADRec：首先由交互智能体与语义智能体分别从行为序列和内容语义视角展开结构化辩论生成多样判断；接着通过证据检索增强推理模块将语义论述锚定至物品级证据并按支撑度修正得分；最后由裁判校准模块依据辩论暴露的可靠性线索，自适应融合交互排序与语义排序结果。

- **[MAREval: A Multi-Agent Framework for Evaluating Natural Language Recommendation Explanations](https://arxiv.org/abs/2610.36389)** — `🤖 Core-Agent` · `2026-10-26` · `arXiv:2610.36389` · _Walmart_
  <br>**问题与动机**：推荐自然语言解释的人工评测成本高昂且难以规模化，而现有的单智能体 LLM 自动评测器普遍存在对提示词敏感、输出不稳定以及与人类判断对齐度不足的问题。
  <br>**核心方法**：提出多智能体解释评测框架 MAREval，通过角色分工提升评测稳健性：规划智能体采用辩论链提示协调角色并制定一致的评估方案，协调智能体实时调控讨论以抑制提示词漂移，仲裁智能体汇总多轮评估结果，并结合蒙特卡洛采样降低随机波动，使自动评分更可靠地对齐人类判断。

- **[FAIRGate: Agentic Runtime Policy Selection and Verified Repair for Fairer Recommendation Delivery](https://arxiv.org/abs/2610.30359)** — `🤖 Core-Agent` · `2026-10-21` · `arXiv:2610.30359` · _University of Massachusetts Boston_
  <br>**问题与动机**：现有公平性推荐常在训练期固化单一目标或采用固定重排规则，无法应对线上请求中候选池构成、曝光欠账、用户历史偏好与效用预算的实时动态变化。
  <br>**核心方法**：提出模型无关的交付控制层 FAIRGate，置于基础排序器与最终列表之间：运行时智能体先依据请求上下文从长尾扶持、群体均衡、集中度控制、校准保护与弃权等预设策略库中选择适配策略；随后由确定性执行器执行受限修复并经校验器核验相关性、可行性与审计约束，最后仅由 LLM 基于核验后的审计轨迹生成客观解释，确保公平干预有界且可回放。

- **[Decision4Rec: A Jev-Inspired Framework of Decision Models on Knowledge and Active Graphs for Multi-Agent Recommender Systems](https://arxiv.org/abs/2610.26035)** — `🤖 Core-Agent` · `2026-10-19` · `arXiv:2610.26035` · _University of Bari Aldo Moro · Leibniz Institute for Educational Media | Georg Eckert Institute · Otto-von-Guericke-Universität Magdeburg_
  <br>**问题与动机**：传统生成式模型依赖自回归文本输出，难以直接提供稳定的定量推荐排序，而能够直接对固定选项输出概率分布的决策模型虽具潜力，却缺少将场景日志与多智能体候选转化为结构化决策接口的通用框架。
  <br>**核心方法**：提出开源模块化框架 Decision4Rec，先利用知识图谱将推荐场景日志转写为带量化尺度的短陈述，由多智能体池生成候选并经残差排序器筛出前列；再通过统一的类型化提问接口让能够输出选项概率的决策模型并行评估候选，最终将其判别概率与基础排序分数融合，使一次训练的决策模型即可跨场景迁移。

- **[LightCRS: Lightweight Multi-Domain Conversational Recommendation System](https://arxiv.org/abs/2610.26948)** — `🤖 Core-Agent` · `2026-10-18` · `arXiv:2610.26948` · _The University of Sydney · Nankai University_
  <br>**问题与动机**：将视觉语言模型应用于多领域多模态对话推荐面临两难：为每个领域单独适配部署模型会导致成本线性膨胀且需额外路由，而直接合并多领域训练又因品类特性差异大而拉低精度。
  <br>**核心方法**：提出轻量级多领域多模态对话推荐框架 LightCRS，离线利用冻结编码器一次性预计算商品多模态表征；在线仅通过跨领域共享的轻量级模块，利用查询条件交叉注意力融合对话意图与候选特征，并借助候选间 Transformer 进行联合对比排序。同时构建涵盖 25 个品类的多模态真实对话推荐基准 MM-R2A-25。

- **[Adapting Generative Recommenders for Multi-Turn Interaction](https://arxiv.org/abs/2610.08136)** — `🤖 Core-Agent` · `2026-10-06` · `arXiv:2610.08136` · _National Taiwan University · Johns Hopkins University_
  <br>**问题与动机**：生成式推荐直接从历史交互中解码目标物品，无法让用户在交互中纠偏；虽然物品与自然语言共享输出空间，但直接叠加对话微调极易覆写模型原有的“历史行为到物品”映射，导致推荐能力遗忘。
  <br>**核心方法**：提出支持多轮交互的生成式推荐适应框架 INTEGER：引入可学习的路由词元使模型自主判断何时推荐或继续对话；通过历史重锚定机制让每次物品解码同时对齐长期行为历史与当前对话上下文；在适配训练中结合行为回放与指令数据排练，在不破坏原有协同推荐表征的前提下实现多轮反馈纠偏。

- **[When the Label Ignores the Request: Auditing Policy-Selected Targets in Synthetic Conversational Music Recommendation](https://arxiv.org/abs/2609.39696)** — `🤖 Core-Agent` · `2026-09-30` · `arXiv:2609.39696`
  <br>**问题与动机**：合成对话推荐基准普遍采用交互流水线日志中的下一首播放曲目作为官方真值标签，但这种由策略选出的代理标签常与用户明确点歌的当轮请求自相矛盾，导致基准评估与真实用户意图严重错位。
  <br>**核心方法**：这项实证审计研究针对对话中“用户指名点播特定歌曲”的轮次，仅利用可见对话与曲库元数据对合成基准的官方标签展开一致性核查；为弥合这种标签偏差，作者进一步提出轻量级训练期纠偏方案，仅需对少量冲突训练轮次补充经曲库精确解析的匹配曲目标签，即可在不破坏原评测体系的前提下大幅缓解错位。

- **[Automatic multimodal UX improvement recommendations from LLM agent user simulations](https://arxiv.org/abs/2609.22971)** — `🤖 Core-Agent` · `2026-09-19` · `arXiv:2609.22971` · _University College London_
  <br>**问题与动机**：线上网站的用户体验（UX）测试成本高且主观性强，而现有的 LLM 模拟测试普遍缺乏视觉多模态感知，且仍需人工耗费大量精力从交互日志中提炼可执行建议。
  <br>**核心方法**：提出自动化多模态体验优化推荐框架 AMUSER，将基于仿真数据的 UX 改进建议形式化为结构化生成与排序任务：先驱动具备视觉感知能力的多模态 LLM 智能体在网页中模拟真实浏览并记录丰富轨迹，再基于交互轨迹自动生成按优先级排序的改进建议，并配套建立了专家标注与 LLM-as-a-Judge 双重评估协议。

- **[Agentic Share-of-Search: A Multi-Agent AI System for Competitive Decision-Making in LLM-Mediated E-Commerce](https://arxiv.org/abs/2609.11190)** — `🤖 Core-Agent` · `2026-09-10` · `arXiv:2609.11190`
  <br>**问题与动机**：随着 AI 导购助手接管消费者的商品发现入口，传统搜索曝光逻辑失效，商家迫切需要能够量化自身在 LLM 介导电商中的竞争可见度并定位曝光短板的自动化决策工具。
  <br>**核心方法**：提出面向 AI 导购生态的多智能体竞争决策系统，首先定义“智能体搜索份额（ASoS）”作为核心监测指标；随后部署跨平台查询智能体在主流 AI 购物助手中自动化采样商品呈现结果，并由基于 ReAct 范式的诊断智能体归因曝光劣势的根本原因，最终为商家输出分优先级的商品运营与信息优化干预建议。

- **[Towards Effective Structured Context Modeling for Conversational Recommender Systems via Dual-node Monte Carlo Tree Search](https://arxiv.org/abs/2609.00618)** — `🤖 Core-Agent` · `2026-09-01` · `arXiv:2609.00618`
  <br>**问题与动机**：对话推荐系统需要在多轮交互中持续追踪演化中的用户偏好，但现有扁平化的上下文拼接方式难以有效平衡“主动提问探索潜在需求”与“精准利用已知偏好进行检索”这两大核心目标。
  <br>**核心方法**：提出树结构上下文建模框架 DREAMS，以显式树状状态记录多轮偏好演化，并针对两类核心任务设计双节点机制：引导节点利用蒙特卡洛树搜索（MCTS）战略性探索对话动作以挖掘潜在偏好，利用节点则依托 LLM 将追踪到的最新偏好状态提炼为结构化检索查询，驱动推荐候选的精准召回。

- **[Retrieval, Scoring, and Decoding Shape Performance and Stability in LLM-based Conversational Recommendation](https://arxiv.org/abs/2609.00086)** — `🤖 Core-Agent` · `2026-08-31` · `arXiv:2609.00086`
  <br>**问题与动机**：LLM 越来越多地被用作对话推荐重排器，但现有研究往往各自采用不同的召回源、候选池规模与解码配置，导致无法公正分辨推荐增益究竟源自 LLM 推理本身还是评测协议差异。
  <br>**核心方法**：这项实证诊断研究构建了统一的“先召回后重排”对照评测管线，将闭源、开源及微调 LLM 重排器与传统协同过滤、序列模型置于同一基准线；分析框架系统性地交叉考察首阶段召回器类型（语义与协同）、候选池大小、严格候选约束与无约束评分策略以及解码温度等变量，剖析各工程环节对重排表现与输出稳定性的影响。

- **[Personalized Communication Skills for Agentic Recommender Systems](https://arxiv.org/abs/2608.08417)** — `🤖 Core-Agent` · `2026-08-09` · `arXiv:2608.08417` · _Chongqing University · University of Queensland (UQ)_
  <br>**问题与动机**：基于 LLM 的用户仿真智能体在评估候选物品时，常因仅依赖有限个人历史进行孤立推理而陷入“视角狭窄”，遗漏关键偏好维度；而引入其他用户充当顾问的通用沟通机制，又无法适应不同决策状态下的差异化咨询需求。
  <br>**核心方法**：提出个性化沟通技能框架 AgentCom，将可复用的交流策略沉淀为包含“需求动因（why）、信息任务（what）、交互协议（how）与顾问检索（who）”的四元组共享技能库；框架通过个性化技能路由为当前用户及上下文动态编排沟通路径，并借助失败驱动的技能演化机制从低效沟通案例中持续归纳新技能，精准引入互补跨用户视角纠偏决策。

- **[HyperAgent4POI: Dynamic Semantic Message Passing on Multi-Agent Hypergraphs for Missing-Modality Recommendation](https://arxiv.org/abs/2608.01846)** — `🤖 Core-Agent` · `2026-08-03` · `arXiv:2608.01846` · _Tongji University · Swinburne University of Technology · Singapore University of Technology and Design_
  <br>**问题与动机**：真实位置服务中的兴趣点（POI）常缺失文本或图像描述，这不仅削弱了单点语义表征，还会使基于残缺信息构建的高阶用户—POI 交互关系变得不可靠。
  <br>**核心方法**：提出多智能体超图框架 HyperAgent4POI，核心为每层超图内的动态语义消息传递（DSMP）机制：各常驻节点智能体共享冻结 LLM 主干并配备角色专属适配器，生成节点向超边传递的语义消息；随后据此聚合出的语义超边模体指导超图软关联度修正与缺失模态补全，最终将优化后的节点表征离线缓存，实现线上无 LLM 调用的高效排序。

- **[CARA: Cognitive Adaptive Recommendation Agent](https://arxiv.org/abs/2608.16919)** — `🤖 Core-Agent` · `2026-08-02` · `arXiv:2608.16919` · _CUHK · Tongji University_
  <br>**问题与动机**：现有 LLM 与智能体推荐多依赖浅层语义匹配、端到端生成或松散的工作流编排，未能显式刻画用户偏好在认知层面如何经过心理加工并最终转化为实际决策。
  <br>**核心方法**：提出受认知心理学启发的推荐智能体 CARA，将推荐建模为两阶段结构化决策：先依据粗粒度偏好约束完成候选初筛，再从“直觉情感偏好”与“审慎理性评估”双重视角联合建模最终决策；训练中引入边界感知的 KTO 偏好优化策略，重点筛选模型偶发正确但不稳定的样本进行对齐，以提高有效训练信号密度。

- **[MARS: Multi-Agent Re-ranking for Repeat-Order Food Delivery Recommendation](https://arxiv.org/abs/2607.25420)** — `🤖 Core-Agent` · `2026-07-28` · `arXiv:2607.25420`
  <br>**问题与动机**：在外卖复购推荐场景中，强预训练 LLM 若置于结构化管线内部究竟能贡献多少增量尚不明晰，且单一依靠纯文本提示往往难以有效融入时空与地理邻近性等特定领域约束。
  <br>**核心方法**：提出模块化多智能体混合重排框架 MARS（并构建配套复现评测协议），采用“先菜系预测、后商家排序”的由粗到细两阶段流程：框架先融合基于图卷积的全局协同信号、基于邻域的局部共现证据以及地理空间过滤缩小候选范围，再调度多智能体提示 LLM 结合历史复购行为、用餐时段与地理上下文进行联合推理重排。

- **[FacetCRS: Multi-Faceted Preference Learning for Pricking Filter Bubbles in Conversational Recommender System](https://arxiv.org/abs/2609.20175)** — `🤖 Core-Agent` · `2026-07-24` · `arXiv:2609.20175`
  <br>**问题与动机**：现有过滤气泡研究多局限于静态推荐场景，难以应对真实对话推荐中用户与系统反馈循环导致的偏好不断固化与信息窄化问题。
  <br>**核心方法**：提出多面偏好学习对话推荐框架 FacetCRS，通过自然语言多轮交互实时捕捉动态意图；该端到端架构将用户偏好细分为实体、词汇、上下文和评论四个维度，并自适应融合多类外部知识表征，从而主动刺破对话反馈循环中的过滤气泡。

- **[HyCoRec: Hypergraph-Enhanced Multi-Preference Learning for Alleviating Matthew Effect in Conversational Recommendation](https://arxiv.org/abs/2607.17461)** — `🤖 Core-Agent` · `2026-07-20` · `arXiv:2607.17461`
  <br>**问题与动机**：现有针对马太效应的研究主要停留在静态推荐场景，而在对话推荐的多轮人机交互中，用户与系统的持续反馈循环会不断放大热门过曝与长尾受冷的倾斜问题。
  <br>**核心方法**：提出超图增强的多偏好学习框架 HyCoRec，在多轮对话过程中联合建模物品、实体、词汇、评论及外部知识五个层面的用户偏好表征，以此协同赋能对话回复生成与物品精准预测，缓解交互演化下的马太效应。

- **[An LLM-powered Agentic Recommendation System for Connected TV Content Discovery](https://arxiv.org/abs/2607.09988)** — `🤖 Core-Agent` · `2026-07-10` · `arXiv:2607.09988`
  <br>**问题与动机**：传统排序管线依赖固定结构化特征，难以直接融合热点新闻、文化事件等异构非结构化上下文；而纯 LLM 推荐方案则在检索效率、精度与线上推理延迟上存在瓶颈。
  <br>**核心方法**：面向智能电视内容发现设计混合式 Agentic 推荐架构，利用 LLM 推理能力直接解析并综合多源异构上下文信号，再由智能体编排各子任务交由传统机器学习模型或 LLM 各自擅长的模块执行，在减少人工特征工程的同时兼顾工业部署的推理时效。

- **[RouteRec: Strict Evaluation of Recommender-Agent Selection and Aggregation](https://arxiv.org/abs/2607.09908)** — `🤖 Core-Agent` · `2026-07-10` · `arXiv:2607.09908` · _University of Birmingham_
  <br>**问题与动机**：协同过滤、序列模型、内容检索与 LLM 重排等异构推荐智能体各有优劣，但如何在成本约束下对其有效选择或融合尚缺乏无数据泄漏的严格对比分析。
  <br>**核心方法**：提出无泄漏五折交叉评测框架 RouteRec，在成本约束下对比“请求级硬选择单智能体”与“物品级学习聚合多智能体”两种路由范式（涵盖四类传统推荐器与 LLM 重排器）；该诊断框架指明请求级切换粒度过粗，带门控的物品级聚合是更有效的融合动作空间。

- **[AgentGR: Semantic-aware Agentic Group Decision-Making Simulator for Group Recommendation](https://arxiv.org/abs/2605.10367)** — `🤖 Core-Agent` · `2026-05-11` · `arXiv:2605.10367` · _Xidian University_
  <br>**问题与动机**：现有群组推荐方法多通过神经网络简单聚合个体偏好来推断群体偏好，忽略了真实群体决策中成员角色分化、主题引导与动态协商的复杂交互过程。
  <br>**核心方法**：提出语义感知的多智能体群组决策模拟器 AgentGR：先以语义元路径引导的偏好链推理融合高阶协同信号与文本语义，构建成员画像以进行角色扮演；再显式识别群组主题与领导角色，通过静态工作流或动态对话两种 Multi-Agent 策略模拟群体协商决策。

- **[Intent-Driven Semantic ID Generation for Grounded Conversational News Recommendation](https://arxiv.org/abs/2605.07613)** — `🤖 Core-Agent` · `2026-05-08` · `arXiv:2605.07613`
  <br>**问题与动机**：对话新闻推荐的大量用户意图为隐式表达且缺乏显式检索关键词，加之新闻语料高频更新，使传统“先检索再生成”的 RAG 管线陷入检索失效与实体幻觉瓶颈。
  <br>**核心方法**：提出“先生成后匹配”的意图驱动 Semantic ID（SID）生成框架，经多任务 SID 对齐与思维链蒸馏两阶段训练，使 LLM 将隐式意图映射为层次化 SID 前缀并模糊匹配至实时新闻池以保障严格落地；同时设计画像感知双信号推理服务冷启动用户。

- **[Signal or Noise in Multi-Agent LLM-based Stock Recommendations?](https://arxiv.org/abs/2604.17327)** — `🤖 Core-Agent` · `2026-04-19` · `arXiv:2604.17327`
  <br>**问题与动机**：多智能体 LLM 股票推荐系统的真实投资价值及内部信号来源尚不明确，亟需在消除前视偏差的条件下，检验其相较基准的选股能力并剖析多智能体协同机制。
  <br>**核心方法**：对多智能体选股系统 MarketSenseAI 开展无前视偏差的组合级验证：由新闻、基本面、动态与宏观四类专家智能体经综合智能体生成月度评级，再通过非负最小二乘投影将观点嵌入映射回各专家向量，揭示其随市场环境与宏观事件自适应轮动的机制。

- **[HARPO: Hierarchical Agentic Reasoning for User-Aligned Conversational Recommendation](https://arxiv.org/abs/2604.10048)** — `🤖 Core-Agent` · `2026-04-11` · `arXiv:2604.10048`
  <br>**问题与动机**：现有基于 LLM 的对话推荐常在渐进式偏好揭示过程中优化检索召回率或文本流畅度等中间代理指标，导致生成结果偏离相关性、多样性与用户满意度等真实推荐质量目标。
  <br>**核心方法**：提出分层智能体推理与偏好优化框架 HARPO：通过分层偏好学习将推荐质量拆解为相关性、多样性、满意度与参与度四个可随上下文动态加权的维度；利用价值网络引导树搜索推演候选决策路径，并结合虚拟工具操作与 Multi-Agent 细化完成对齐决策。

- **[Evaluating Scene-based In-Situ Item Labeling for Immersive Conversational Recommendation](https://arxiv.org/abs/2604.09698)** — `🤖 Core-Agent` · `2026-04-06` · `arXiv:2604.09698`
  <br>**问题与动机**：扩展现实（XR）推动沉浸式对话推荐直接在视觉场景中为推荐物品挂载原位标签，但现有研究仍局限于物品推荐本身，对如何筛选并评估标签展示信息缺乏系统化范式。
  <br>**核心方法**：将沉浸式原位标签的信息需求形式化划分为“显式意图满足”与“主动信息需求”两类，并据此定义标签选择专属评估指标；以此在时尚、电影与零售多场景中对检索、LLM 及 VLM 方法开展系统基准评测，诊断其在模态融合、视觉冗余与主动需求预判上的缺陷。

- **[Multi-Agent Video Recommenders: Evolution, Patterns, and Open Challenges](https://arxiv.org/abs/2604.02211)** — `🤖 Core-Agent` · `2026-04-02` · `arXiv:2604.02211`
  <br>**问题与动机**：传统单一视频推荐模型仅优化静态表层指标，愈发难以适应现代视频平台动态复杂的生态需求、可解释性与多方交互诉求，亟需系统梳理多智能体协同演进脉络。
  <br>**核心方法**：本文系统梳理多智能体视频推荐从早期多智能体强化学习到现代 LLM 驱动架构的演进脉络，构建涵盖视频理解、推理、记忆与反馈智能体的协作模式分类法，并跨场景剖析协同机制及规模扩展、多模态融合与激励对齐等开放挑战。

- **[AgenticRec: A Recommendation-Oriented Agentic Framework with Progressive Tool-Integrated Reasoning Optimization](https://arxiv.org/abs/2603.21613)** — `🤖 Core-Agent` · `2026-03-23` · `arXiv:2603.21613`
  <br>**问题与动机**：在基于 LLM 的推荐智能体中，工具调用推理轨迹往往与真实推荐反馈信号错位，导致模型难以精确区分用户的细粒度偏好。
  <br>**核心方法**：提出面向推荐的智能体框架 AgenticRec，将推荐建模为基于专用工具集的推理过程，并设计两阶段训练范式：第一阶段利用隐式反馈开展面向推荐的轨迹激活，赋予智能体基础推荐决策能力；第二阶段通过自举挖掘的难负例对进行双向偏好推理，渐进式优化以锐化细粒度偏好边界。

- **[Interplay: Training Independent Simulators for Reference-Free Conversational Recommendation](https://arxiv.org/abs/2603.18573)** — `🤖 Core-Agent` · `2026-03-19` · `arXiv:2603.18573`
  <br>**问题与动机**：训练对话推荐系统依赖大规模对话数据，但传统基于单一 LLM 且预设目标物品的模拟方式易生成生硬、脚本化的虚假对话，难以反映真实交互过程。
  <br>**核心方法**：提出无参考对话模拟框架 Interplay，分别训练独立的用户 LLM 与推荐器 LLM 进行实时双边交互：模型交互时不提供预设的目标物品，而是仅向用户模拟器提供偏好摘要与目标属性，迫使推荐器在多轮对话中真实推断用户偏好，从而可扩展地生成更自然多样的对话训练数据。

- **[Entropy Guided Diversification and Preference Elicitation in Agentic Recommendation Systems](https://arxiv.org/abs/2603.11399)** — `🤖 Core-Agent` · `2026-03-12` · `arXiv:2603.11399`
  <br>**问题与动机**：电商用户的初始查询往往模糊且不完整，现有主动推荐智能体面对不确定性时，要么过度追问引发用户疲劳，要么过早输出过度自信的推荐而过早坍缩搜索空间。
  <br>**核心方法**：提出以熵为统一信号的交互式决策支持系统 IDSS：动态维护候选商品集并用熵量化属性不确定性，据此选择最大化期望信息增益的追问以高效澄清偏好；对未消除的残余不确定性，则通过不确定性感知排序与熵引导多样化策略生成更具包容性的推荐集合。

- **[LLMGreenRec: LLM-Based Multi-Agent Recommender System for Sustainable E-Commerce](https://arxiv.org/abs/2603.11025)** — `🤖 Core-Agent` · `2026-03-11` · `arXiv:2603.11025`
  <br>**问题与动机**：传统基于会话的推荐系统主要针对短期转化率优化，难以捕捉用户潜在的环保消费意图，导致绿色消费意愿与实际购买脱节，同时频繁交互也增加了系统自身的数字碳足迹。
  <br>**核心方法**：提出面向可持续电商的 LLM Multi-Agent 推荐框架 LLMGreenRec，通过多个专业智能体协同分析用户交互历史并进行迭代式提示词优化，共同推断用户的绿色消费意图并优先推荐环保商品；这种意图驱动的精准协作还能减少冗余交互轮次，从而同步降低推荐系统的计算能耗。

- **[Can Third-Party Annotators Reliably Evaluate Conversational Recommender Systems?](https://arxiv.org/abs/2602.17264)** — `🤖 Core-Agent` · `2026-02-19` · `arXiv:2602.17264`
  <br>**问题与动机**：离线评测对话推荐系统常依赖众包人员或 LLM 对静态对话日志进行第三方用户视角标注（如满意度、信任感与亲和度），但这类替代性评估的信度与结构有效性长期缺乏严格检验。
  <br>**核心方法**：基于 18 维 CRS-Que 评估框架对静态对话日志采集大规模第三方众包标注数据，构建随机效应信度模型与相关性分析框架，量化不同评价维度在跨标注者下的稳定性及相互依赖关系，以此诊断工具性结果维度与社交感知维度的信度差异及全局晕轮效应。

- **[MATRAG: Multi-Agent Transparent Retrieval-Augmented Generation for Explainable Recommendations](https://arxiv.org/abs/2604.20848)** — `🤖 Core-Agent` · `2026-02-11` · `arXiv:2604.20848`
  <br>**问题与动机**：现有基于 LLM 的推荐系统在推理过程透明性、外部知识锚定以及生成能赢得用户信任的连贯可信解释方面仍存在明显短板。
  <br>**核心方法**：提出结合知识图谱检索增强与 Multi-Agent 协作的可解释框架 MATRAG，由用户建模、物品分析、信号推理与解释生成四智能体协同运作：分别提取动态偏好与图谱语义特征，融合协同和内容信号后生成基于检索知识的自然语言解释，并利用透明度评分机制约束解释忠实度。

- **[Internalizing Multi-Agent Reasoning for Accurate and Efficient LLM-based Recommendation](https://arxiv.org/abs/2602.09829)** — `🤖 Core-Agent` · `2026-02-10` · `arXiv:2602.09829`
  <br>**问题与动机**：基于 LLM 的推荐虽能结合世界知识理解用户意图，但多智能体与多轮工具推理带来了高昂的在线推理延迟，且难以高效融合隐式协同过滤信号。
  <br>**核心方法**：提出轨迹驱动的内化框架构建单模型推荐器 STAR：先搭建支持多轮 Tool Use 与反思的 Multi-Agent 教师系统，并通过协同信号翻译机制将隐式行为模式转为自然语言证据；再通过轨迹蒸馏将规划、工具调用与反思逻辑内化进单智能体模型，消除多轮推理延迟。

- **[RoFiGR: Coarse Routing, Fine Refinement via Level-Adaptive Distillation in Multimodal Generative Recommendation](https://arxiv.org/abs/2610.39470)** — `📎 Adjacent` · 🏛️ `2026-10-29` · `arXiv:2610.39470` · _BUPT · Kuaishou_
  <br>**问题与动机**：生成式推荐逐码位预测 Semantic ID（SID）时，浅层粗粒度码位的路由失误会直接将相关物品排除在候选之外；在多模态场景下，这类粗粒度决策若仅依靠内容语义而未融入协同偏好，极易引发早期分支误判。
  <br>**核心方法**：提出粗路由与细精修双树推荐框架 RoFiGR：在 SID 构建与历史序列化中将累计 L1-L2 码向量对齐至冻结协同嵌入并显式编码距离与来源层级；生成期引入序列教师对合法分支实施层级自适应蒸馏，以固定粗层权重稳定路由监督，并用有界自适应残差按需分配细化权重。

- **[ReliGRec: Reliability-Oriented LLM-Based Generative Recommendation via User-Risk-Aware Prompt Routing](https://arxiv.org/abs/2609.16560)** — `📎 Adjacent` · 🏛️ `2026-09-15` · `arXiv:2609.16560` · _Central South University · Beihang University · South China University of Technology_
  <br>**问题与动机**：真实推荐中部分用户存在兴趣突变、突发交互、过度重复或与协同邻域不一致等高风险行为偏差，现有鲁棒推荐多在训练期做重加权或图聚合，而如何在基于 LLM 的生成式推荐推理阶段依据用户风险动态调控生成行为仍缺乏探索。
  <br>**核心方法**：提出弱监督生成框架 ReliGRec：从评论反馈抽取用户级弱风险代理标签，分别用行为 Token 与时序图 Token 编码序列行为和协同上下文，经双视角弱风险估计器融合打分后在推理时动态路由至简单或谨慎提示词，引导模型关注稳定协同证据并抑制短期孤立或重复交互干扰。

- **[Hierarchical Quantization with Domain-Adaptive Sparse Routing for Generative Cross-Domain Recommendation](https://arxiv.org/abs/2608.06997)** — `📎 Adjacent` · 🏛️ `2026-08-07` · `arXiv:2608.06997` · _City University of Hong Kong (CityU) · Kuaishou_
  <br>**问题与动机**：将生成式推荐拓展至跨域场景时，单一模型需同时容纳跨领域差异巨大的物品语义与用户行为模式，现有基于全局共享表征或轻量领域适配的方案在不同语义粒度上均存在容量受限与特征混淆问题。
  <br>**核心方法**：提出跨域生成式推荐框架 HD-Rec：构建结合全局共享粗码本与动态路由细码本的层级领域感知量化器；并在序列模型中采用常驻共享专家与动态领域专家组成的稀疏混合专家，辅以跨粒度路由一致性目标对齐 token 路由与物品共识。

- **[SPARC: Sequence-aware Progressive Attribute Routing and Compression Framework for Generative Recommendation](https://arxiv.org/abs/2607.25339)** — `📎 Adjacent` · 🏛️ `2026-07-28` · `arXiv:2607.25339` · _Alibaba Group_
  <br>**问题与动机**：现有 SID 静态分配且独立于当前上下文；工业行为含类目、品牌、价格、时间等异构属性，直接展开会大幅拉长序列，直接压缩成单向量又会过早丢失上下文相关线索。
  <br>**核心方法**：提出 SPARC 框架，先分别建模各属性字段的序列依赖获取上下文表征，再将各字段的原始、上下文与身份表征多槽位路由保留互补信息，最后经轻量跨物品交互将每个历史物品压缩为单 token 而不增输入长度。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（127 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[Is Serving-Time Language-Model Inference Necessary for Recommendation? Evidence from Generative and Agentic Settings](https://arxiv.org/abs/2608.01260)** — `🤖 Core-Agent` · 🏛️ `2026-08-02` · `arXiv:2608.01260` · _Tongji University · Dalian University of Technology · Chinese Academy of Sciences (CAS) (+3)_
  <br>**问题与动机**：当前生成式与智能体推荐普遍在在线服务阶段依赖高开销的语言模型（LM）推理来生成物品或调度工具，但学界尚未严格验证在线 LM 推理本身是否是实现高推荐精度的必要机制。
  <br>**核心方法**：提出基于恢复的机制审计方法，在严格控制信息输入与评测条件的前提下构建剔除在线 LM 推理的替代系统：以融合序列、协同与离线语义特征且无自回归解码的 LIME-Rec 审计生成式推荐，以确定性融合与固定专家选择的 DART-Rec 审计智能体工具控制器。

- **[Do Generative Recommenders Deepen the Information Cocoon? A Closed-Loop Simulation with LLM-powered User Simulators](https://arxiv.org/abs/2606.17707)** — `🤖 Core-Agent` · 🏛️ `2026-06-16` · `arXiv:2606.17707` · _Shandong University · Renmin University of China (RUC)_
  <br>**问题与动机**：生成式推荐以 `Semantic ID` 序列替代原子物品 ID 后，推荐与用户交互的持续反馈循环是否会加剧信息茧房尚不明确，且现有曝光级指标无法刻画生成码本空间内部的集中化效应。
  <br>**核心方法**：提出闭环仿真框架 RecLoop，利用 LLM 驱动的 `User Simulator` 与推荐模型开展多轮交互反馈模拟；在传统曝光多样性指标之外，设计模型级的“码空间结构茧房”指标度量生成 `Semantic ID` 空间的集中度，并从分词策略与模型规模维度剖析茧房成因。

- **[Enhancing Local Life Service Recommendation with Agentic Reasoning in Large Language Model](https://arxiv.org/abs/2604.14051)** — `🤖 Core-Agent` · 🏛️ `2026-04-15` · `arXiv:2604.14051` · _Tsinghua University · Meituan_
  <br>**问题与动机**：本地生活服务推荐高度依赖即时生活需求，精准预测需求与匹配服务本应紧密耦合，但现有方法常将二者割裂建模，且面临原始消费数据噪声大以及“需求—类目—商家服务”搜索空间庞杂的难题。
  <br>**核心方法**：提出融合需求预测与服务推荐的统一 LLM 智能体推理框架：先通过行为聚类过滤偶发噪声并保留典型消费模式，以增强需求生成与长尾泛化能力；再采用课程学习结合带可验证奖励的强化学习，引导模型循序学习从生活需求生成、类目映射到具体服务选择的完整推理链路。

- **[ShopX: A Foundation Model for Intent-to-Item Fulfillment in Agentic Shopping](https://arxiv.org/abs/2606.31693)** — `🤖 Core-Agent` · `2026-06-30` · `arXiv:2606.31693`
  <br>**问题与动机**：现有购物智能体常将 LLM 简单包裹在传统搜索与推荐管线外层，复杂意图必须经过低带宽检索或排序接口，导致语言理解与物品空间履约之间存在明显语义断层。
  <br>**核心方法**：提出意图履约基础模型 ShopX，构建可语义恢复且便于 LLM 操控的 Semantic ID（SID）及对应多轮训练方案，并配套模型原生服务框架暴露目录落地与状态管理接口，使智能体直接编排 SID 束搜索检索、列表排序与商品捆绑，消除低带宽接口损耗。

- **[ReasonRec: A Reasoning-Augmented Multimodal Agent for Unified Recommendation](https://arxiv.org/abs/2606.28357)** — `🤖 Core-Agent` · `2026-06-08` · `arXiv:2606.28357`
  <br>**问题与动机**：现有多模态推荐系统虽擅长特征融合，但决策过程黑盒不透明、缺乏显式推理与不确定性自省能力，且冷启动与长尾场景泛化受限、全量推理开销高昂。
  <br>**核心方法**：提出三阶段推理增强多模态智能体 ReasonRec：以视觉指令微调将多任务统一为显式思维链推理；以证据视界课程学习逐步提升难度以增强冷启动与长尾泛化；并通过不确定性感知机制按置信度将部分查询动态分流至高效子模型，统筹决策质量与推理开销。

- **[TopoSID: Topological Pairwise Alignment for Semantic ID in Generative Recommendation](https://arxiv.org/abs/2612.20909)** — `📎 Adjacent` · 🏛️ `2026-12-13` · `arXiv:2612.20909` · _Alibaba Group_
  <br>**问题与动机**：生成式推荐通常采用向量量化为物品分配离散 Semantic ID，但现有量化方法仅优化逐点重构损失，完全忽略了决定推荐质量的高阶物品间成对关系拓扑结构。
  <br>**核心方法**：提出拓扑成对对齐框架 TopoSID：利用交互图与属性图捕捉协同及属性关联，定义一种理论等价于图卷积传播的无参多阶拓扑相似度，并将其作为成对对齐监督目标直接约束 Semantic ID 的相似度空间，在不引入联合图网络训练瓶颈和推理延迟的前提下注入高阶结构信息。

- **[Factorizing Sequences for Generative Recommendation](https://arxiv.org/abs/2612.17611)** — `📎 Adjacent` · 🏛️ `2026-12-10` · `arXiv:2612.17611`
  <br>**问题与动机**：传统生成式推荐在训练前基于物品内容固定 Semantic ID，导致功能可替代的同类物品共享相同编码前缀，从而在用户购买某物品后错误地继续推荐同类替代品而非互补的下一件物品。
  <br>**核心方法**：提出序列解耦框架 PAIR，将“哪些物品搭配使用”与“谁先谁后”分离：利用 PairCode 分词器从无向相邻物品共现对中学习共享首 token，并用首 token 浓缩早期历史表达；随后结合物品转移的有向顺序对解码生成的候选集进行重排序。

- **[PAT: Popularity-Aware Tokenization for Generative Recommendation](https://arxiv.org/abs/2612.08742)** — `📎 Adjacent` · 🏛️ `2026-12-05` · `arXiv:2612.08742` · _Zhejiang University (ZJU)_
  <br>**问题与动机**：生成式推荐存在严重的热度偏差，根源在于上游与频率无关的量化过程将热门物品集中映射到少数语义 token 上，并在下游自回归生成阶段被进一步放大。
  <br>**核心方法**：提出骨干无关的热度感知分词框架 PAT：在分词器训练中引入基于指数移动平均追踪历史 token 热度的可微代理正则项，引导软分配避开过度拥挤的热门 token，并与语义重构损失联合优化，从而在不改模型结构且零推理开销下从源头缓解热度偏差。

- **[BAD: Backtracking Autoregressive Decoding in Generative Recommendation](https://arxiv.org/abs/2612.07775)** — `📎 Adjacent` · 🏛️ `2026-12-04` · `arXiv:2612.07775` · _Alibaba Group · Hangzhou City University · Zhejiang University (ZJU)_
  <br>**问题与动机**：生成式推荐采用严格单向的前向自回归解码，一旦在早期（尤其是首个 token）选错分支便无法回退，导致目标物品永久不可达，而显式试错回溯又会带来高延迟且难兼容束搜索。
  <br>**核心方法**：提出高效解码框架 BAD：冻结预训练骨干并附加带概率重加权的轻量级回溯头，用以估计高置信错误 token 的回溯概率；随后将步进回溯建模为马尔可夫链并由其闭合稳态分布推导回溯感知前向概率，从而免除显式试错延迟并直接兼容束搜索等标准解码。

- **[Beyond Late Fusion: Reciprocal Critique and Revocable Decoding for Multimodal Generative Recommendation](https://arxiv.org/abs/2612.04884)** — `📎 Adjacent` · 🏛️ `2026-12-03` · `arXiv:2612.04884` · _BUPT · Kuaishou_
  <br>**问题与动机**：现有跨模态生成式推荐在推理阶段仍各自独立解码文本与视觉 Semantic ID 后再做列表融合，缺乏对错误前缀决策的跨模态纠偏，导致大量正样本落出束搜索候选之外。
  <br>**核心方法**：提出轻量级有监督修正插件 RECAP，挂载于冻结的双向互译多模态骨干模型上：先利用跨模态互评定位可能出错的首个分歧 token，若无可靠合法替代则放弃干预，否则撤销错误后缀并在刷新后的跨模态证据下重新修复后缀生成，再由原模型重打分后竞争进入原有束搜索列表。

- **[Aligning Where It Matters: Critical-Branch Preference Optimization for LLM-based Generative Recommendation](https://arxiv.org/abs/2612.01649)** — `📎 Adjacent` · 🏛️ `2026-12-01` · `arXiv:2612.01649` · _Renmin University of China (RUC) · Tencent_
  <br>**问题与动机**：分层 Semantic ID 的语义与行为相关性高度集中于浅层早期决策，而标准 DPO 将完整后缀纳入对比目标，后缀 token 会引入尺度与梯度方向干扰，难以保证关键分歧位置的边界优化。
  <br>**核心方法**：提出关键分支直接偏好优化方法 CB-DPO：针对每一对偏好样本序列，自动定位其首个发生分歧的关键前缀位置，并将 DPO 偏好监督信号直接施加于该分歧节点上，从而剔除冗余后缀噪声干扰、获得更纯净的优化梯度并确保关键分支边际间隔的单调提升。

- **[Semantic IDs Are Interfaces: Stability-Constrained Evolution for Continual Generative Recommendation](https://arxiv.org/abs/2612.01572)** — `📎 Adjacent` · 🏛️ `2026-12-01` · `arXiv:2612.01572` · _University of British Columbia · Hong Kong Polytechnic University (PolyU) · HKUST (+1)_
  <br>**问题与动机**：在持续推荐场景中，Semantic ID 是商品库与自回归模型间的核心接口；无约束地更新编码虽能拟合新交互，却会引起高频头部物品码值剧烈迁移，扰动历史序列并破坏已学表征对齐。
  <br>**核心方法**：提出部署层演化框架 SCOPE，将更新后的编码视为候选迁移方案，结合表征漂移效用或教师排序对齐效用评估收益，并在显式迁移预算与稳定性约束下选择性执行真正提升排序性能的迁移，在自适应更新与接口稳定间取得平衡。

- **[Structure Diffusion Quantization: Learning Stable Coarse-to-Fine Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2612.01219)** — `📎 Adjacent` · 🏛️ `2026-12-01` · `arXiv:2612.01219` · _Shanghai Normal University · Ant Group · East China Normal University_
  <br>**问题与动机**：现有广泛采用的残差量化（RQ）在构建 Semantic ID 时，每步贪心编码使模型缺乏严格的由粗到细层次保证，同时对码本初始化和训练检查点高度敏感，导致收敛不稳定与复现性差。
  <br>**核心方法**：提出结构扩散量化 SDQ，将残差量化各层映射为不同时间步的离散图扩散：基于狄利克雷能量严格刻画各层编码的层次结构信息，直接利用图先验注入协同关联，并通过强制图扩散的前向—后向一致性提供更充分监督，显著提升层次性与优化稳定性。

- **[Does Positional Encoding Matter for Semantic ID-based Generative Recommendation?](https://arxiv.org/abs/2611.40349)** — `📎 Adjacent` · 🏛️ `2026-11-30` · `arXiv:2611.40349` · _University of Illinois Chicago · Amazon · Stanford University_
  <br>**问题与动机**：将物品多位 Semantic ID 沿用户历史展平为一维序列后，直接沿用 Transformer 原生位置编码会将“用户交互时序”与“残差量化层级”两种异质位置结构耦合混淆，制约序列建模能力。
  <br>**核心方法**：提出无额外参数的结构感知位置建模方法 SimPos，移除 Transformer 骨干原本的一维位置编码，改为分别面向用户交互序列轴与残差量化层级轴构建解耦的注意力偏置，从而在零新增参数下精准刻画两类异质结构位置关系。

- **[LAMP: Language-Aligned Multi-Intent Parallel Decoding of Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2611.41409)** — `📎 Adjacent` · 🏛️ `2026-11-30` · `arXiv:2611.41409` · _HKUST_
  <br>**问题与动机**：生成式推荐解码器面临速度与码字耦合的矛盾：自回归解码需多步前向且束搜索易剪枝误伤目标，而现有并行解码独立预测各位边缘概率，破坏了物品内部码字耦合且易拼出无效“幽灵”编码。
  <br>**核心方法**：提出语言对齐的多意图并行解码框架 LAMP：通过多组可学习意图槽在单次前向中对候选完整 Semantic ID 打分并经 LogSumExp 聚合以保留码字耦合；训练期结合软赢者通吃损失与零推理开销的双向语言对齐目标（标题预测与文本-编码对齐），兼顾多意图表达与高效检索。

- **[Bidirectional Across Items, Sequential Within IDs: Hierarchy-Preserving Masked Discrete Diffusion for Generative Recommendation](https://arxiv.org/abs/2611.37093)** — `📎 Adjacent` · 🏛️ `2026-11-27` · `arXiv:2611.37093` · _UIUC_
  <br>**问题与动机**：自回归模型在跨物品交互上强加因果约束，而常规掩码离散扩散模型独立随机掩码 Semantic ID 组件时，可能隐藏粗粒度前缀却暴露细粒度残差后缀，破坏由粗到细的层次依赖。
  <br>**核心方法**：提出保序掩码离散扩散框架 HPD，解耦两级依赖：跨 Semantic ID 间使用全自注意力实现双向交互建模，ID 内部则限制为保留观测前缀、掩码连续后缀的层次掩码策略；配合先训新词表头再联合全参微调的两阶段训练与目录约束束搜索，无须改动模型架构即可由粗到细生成目标。

- **[MT-STAR: Spatio-Temporally Aware Generative Recommendation for Meituan's Local-Life Services](https://arxiv.org/abs/2611.36946)** — `📎 Adjacent` · 🏛️ `2026-11-27` · `arXiv:2611.36946` · _Meituan_
  <br>**问题与动机**：本地生活服务高度依赖时空上下文，常规生成式推荐的 Semantic ID 仅基于语义或通用交互构建，且生成阶段缺乏对随请求时空变化的偏好与服务可达性的约束，容易产生时空不可达推荐。
  <br>**核心方法**：提出时空感知框架 MT-STAR：先构建融合地理邻近与行为交互的协同地理标识 CoGeo-SID；再通过渐进式学习将新增时空上下文 token 与领域知识对齐；最后提出束引导偏好优化（BGPO），在依据行为偏好调整候选排序的同时融入请求相关的时空可达性约束与惩罚。

- **[Beyond Post-hoc Rationales: Improving Reasoning SFT for LLM-based Recommendation](https://arxiv.org/abs/2611.36031)** — `📎 Adjacent` · 🏛️ `2026-11-26` · `arXiv:2611.36031` · _USTC · Kuaishou_
  <br>**问题与动机**：在基于 Semantic ID（SID）的 LLM 生成式推荐中，思维链推理在 SFT 阶段常落后于直接预测，根源在于暴露目标的事后推理难复现、文本级过滤脱离推荐质量，且长推理词元稀释了目标监督信号。
  <br>**核心方法**：提出框架 R^2-SFT：先仅依据用户历史合成对目标盲目的推理过程，再用预热推荐器计算目标 SID 困惑度以按推荐目标对齐准则筛选高质量推理，最后添加目标感知损失强化对最终目标 SID 的监督权重。

- **[CONCORD-Rec: Catalog-Conditioned Modality Utility for Semantic-ID Diffusion Recommendation](https://arxiv.org/abs/2611.23710)** — `📎 Adjacent` · 🏛️ `2026-11-18` · `arXiv:2611.23710` · _Tencent · Chinese Academy of Sciences (CAS) · BUPT_
  <br>**问题与动机**：多模态 Semantic ID（SID）离散扩散推荐中，视听或图文模态常发生缺失、退化或语义冲突；均匀融合与无约束词元门控难以分辨真正消解目录歧义的信号与仅扰动词元预测的噪声，进而在迭代去噪中传播误差。
  <br>**核心方法**：提出扩散推荐框架 CONCORD-Rec：给定部分掩码 SID 状态，通过交叉折教师组合在可行目录支撑集上聚合后验，以反事实损失差监督带可用性掩码的词元门控，在保留精确行为去噪回退槽位的同时为有界模态残差分配可靠性权重。

- **[Better Rankers, Worse Retrievers: The Hidden Cost of RL Post-Training in Generative Recommendation](https://arxiv.org/abs/2611.22838)** — `📎 Adjacent` · 🏛️ `2026-11-17` · `arXiv:2611.22838` · _HKUST_
  <br>**问题与动机**：生成式推荐在 SFT 后常经强化学习（RL）提升头部精度，却导致大候选列表召回率下降；因每名用户仅记录单一真实下一项，RL 惩罚采样中其余高潜候选会误伤相似用户的真实选择，将其挤出召回列表。
  <br>**核心方法**：基于上述归因提出“采样外锚定（out-of-rollout anchoring）”机制：在常规 RL 损失之外增加单一锚定损失项，以保留 SFT 模型对未进入当前采样候选的其余物品的相对排序关系，从而兼顾头部精排收益与底层召回能力。

- **[CARE: Contrastive-Anchored Residual Encoding with Listwise Reconstruction for Retrieval-Oriented Semantic IDs](https://arxiv.org/abs/2611.20721)** — `📎 Adjacent` · 🏛️ `2026-11-16` · `arXiv:2611.20721` · _Tencent_
  <br>**问题与动机**：生成式检索的召回上限受制于 Semantic ID（SID）分词器，但残差 k-means、RQ-VAE 等常见构建方法仅在文档自身嵌入上优化，并未约束量化后的编码能否确保查询依然准确召回相关文档。
  <br>**核心方法**：提出两种检索导向 SID 分词器：CARE-SID 先用查询-文档对比损失训练零初始化残差对齐网络，结合防漂移锚点损失与原始嵌入重构目标后执行参考向量残差量化；CARE-LR 则进一步借助层解析头将原始嵌入诱导的候选列表相似度分布蒸馏至 SID 重构中。

- **[Learning to Reason with Predictive Gains for Generative Recommendation](https://arxiv.org/abs/2611.21441)** — `📎 Adjacent` · 🏛️ `2026-11-16` · `arXiv:2611.21441` · _Renmin University of China (RUC) · University of International Business and Economics · Alibaba Group_
  <br>**问题与动机**：现有推理增强生成式推荐多采用基于最终推荐结果的 GRPO 策略优化，存在两大局限：个体推理步骤对预测的实际贡献未获直接度量，且组内不同推理轨迹常获得无差别的奖励信号，削弱了策略优化的判别力。
  <br>**核心方法**：提出基于预测增益（PG）的框架 GainReason：用单条推理语句引发的目标 Semantic ID 对数似然变化量化句子级贡献并设计高效因果注意力计算，据此构建对齐排序目标的推理优化方法 PGRO，再辅以强化推理利用的辅助任务 PGRU 协同提升推荐。

- **[From Tokens to Behaviors: Rethinking Generative Recommendation for User Trajectory Prediction](https://arxiv.org/abs/2611.16159)** — `📎 Adjacent` · 🏛️ `2026-11-12` · `arXiv:2611.16159` · _Tongji University · CUHK · Kuaishou (+1)_
  <br>**问题与动机**：将生成式推荐用于用户行为轨迹预测时，串行解码 Semantic ID（SID）将词元生成与行为状态转移耦合且每步依赖多次解码，离散物品反馈丢失了预测不确定性，而教师强制训练则导致多步轨迹生成存在训练推理偏差。
  <br>**核心方法**：提出行为感知生成框架 TraGR：单次交互内并行预测 SID 词元并通过循环状态更新建模行为转移，实施 SID 与物品级联合监督；交互间引入融合选中项与概率加权备选项的概率反馈指导后续预测，并在模型自生成轨迹上开展融合协同转移与远期信用分配的关系感知学习。

- **[ReSID: Rethinking Long-Tail Retrieval in Generative Recommendation through Item Reachability](https://arxiv.org/abs/2611.16404)** — `📎 Adjacent` · 🏛️ `2026-11-12` · `arXiv:2611.16404` · _Alibaba Group · Nankai University_
  <br>**问题与动机**：在交互分布偏斜且在线预算受限的场景下，基于离散 Semantic ID（SID）生成的推荐模型难以召回长尾物品；既有研究亦缺少从 SID 构建、解码搜索到匹配恢复全链路对长尾可达性的系统性剖析。
  <br>**核心方法**：提出面向长尾保存与恢复的 ReSID 框架：基于等长下并行 SID 比串行更利长尾的发现采用长并行 SID，解码期设计流行度去偏且感知用户语义的束搜索避免高潜长尾前缀被剪枝，并在末端结合部分 SID 匹配从存活词元中恢复目标尾物品。

- **[RecoGEM: A Serving System for Production-Scale Generative Recommendation](https://arxiv.org/abs/2611.12296)** — `📎 Adjacent` · 🏛️ `2026-11-09` · `arXiv:2611.12296` · _University of Hong Kong (HKU) · Kuaishou · Peking University (PKU) (+1)_
  <br>**问题与动机**：生产级生成式推荐需在严格低延迟路径上执行依赖性短序列自回归解码并探索海量物品空间，这种短序列、大候选群与可预测步态的特征与传统推荐打分流水线及常规 LLM 服务栈的优化假设存在结构性错配。
  <br>**核心方法**：构建生产级生成式推荐服务系统 RecoGEM，采用运行时与引擎解耦架构，将候选状态转移与实时产物更新剥离至专用运行时；其执行引擎充分挖掘短词元序列、大候选规模与确定性步态特点，针对性优化自注意力计算、候选筛选与执行规划。

- **[Rethinking Latent Reasoning for Generative Recommendation: Beyond Teacher-Generated CoT and Recurrent Hidden-State Feedback](https://arxiv.org/abs/2611.09006)** — `📎 Adjacent` · 🏛️ `2026-11-06` · `arXiv:2611.09006` · _Beihang University · Baidu_
  <br>**问题与动机**：生成式推荐中的潜空间推理面临两大落地瓶颈：构造教师思维链监督成本高昂，且循环隐藏状态反馈需专用执行环路；步骤诊断亦显示仅历史分析对预测与连贯性稳定起正向作用，后续意图推演反而易产生负贡献。
  <br>**核心方法**：提出预填充历史信息思考词元框架 PHiT：直接聚合缓存的稀疏物品编码从观测历史提取语义目标，用以监督词表中专属思考词元的上下文隐状态；所有思考词元作为普通输入 ID 在单次因果预填充中并行处理，无需循环隐藏状态反馈，仅凭 SFT 即可高效训练。

- **[BRIDGE: Bridging the Semantic Quantization Gap for Generative Recommendation](https://arxiv.org/abs/2611.07425)** — `📎 Adjacent` · 🏛️ `2026-11-05` · `arXiv:2611.07425` · _Kuaishou_
  <br>**问题与动机**：自回归生成 Semantic ID（SID）时存在语义量化鸿沟：量化后仅向解码器提供离散标识，导致目标侧失去码本语义锚点（接地鸿沟）、词元监督丢失类间邻域相似性并加剧曝光偏差（邻域鸿沟），且各层计算未按递减难度差异分配（难度鸿沟）。
  <br>**核心方法**：提出 BRIDGE 框架弥合上述鸿沟：通过码本锚定潜推理在生成 SID 前注入冻结量化器中心作为语义锚点；利用特权指数移动平均自蒸馏向在策学生迁移邻域几何知识并缓解曝光偏差；采用难度感知循环机制将更多计算资源集中于较难的浅层码位并逐层递减。

- **[Deliberate Latent Reasoning for Sequential Recommendation](https://arxiv.org/abs/2611.06521)** — `📎 Adjacent` · 🏛️ `2026-11-04` · `arXiv:2611.06521` · _Renmin University of China (RUC) · Ministry of Education of the People's Republic of China · Beijing Normal University_
  <br>**问题与动机**：现有潜空间推理序列推荐通过自回归生成中间推理向量来精炼用户表征，但对所有用户一律采用固定推理步数，这种“一刀切”策略易导致简单历史“过度思考”而复杂历史“思考不足”，损害个性化表征质量。
  <br>**核心方法**：提出个性化慎思潜推理框架 DESRec：先用渐进偏好提取将用户历史动态切分为可变阶段并汇总为潜里程碑输入推理；训练期引入步数选择模块为每条序列定位最优推理步，再经自蒸馏将该最优状态压缩至最终推理步，使推理阶段直接输出高信息量表征用于排序。

- **[ZeroGR: Filtering-First Constrained Decoding for Generative Recommendation](https://arxiv.org/abs/2611.04715)** — `📎 Adjacent` · 🏛️ `2026-11-03` · `arXiv:2611.04715` · _University of Hong Kong (HKU) · Peking University (PKU) · Kuaishou (+1)_
  <br>**问题与动机**：生成式推荐逐词元生成物品标识时需确保结果对应真实目录物品，但组合空间中绝大多数序列无效；传统受限解码将相关性打分与合法性过滤耦合或先打分后过滤，使大量算力白白消耗在最终会被丢弃的无效候选上。
  <br>**核心方法**：提出“先过滤、后打分”的受限解码系统 ZeroGR：设计分步切片过滤索引以按解码步定制数据排布从而压缩显存；执行引擎采用共享槽位加速跨阶段数据交换并用混合投影适配负载；索引更新期间则通过布局引导的流式构建加快刷新并降低服务干扰。

- **[Diverse-Teacher On-Policy Distillation for Generative Recommendation](https://arxiv.org/abs/2611.03272)** — `📎 Adjacent` · 🏛️ `2026-11-02` · `arXiv:2611.03272` · _USTC · National University of Singapore (NUS) · Alibaba Group_
  <br>**问题与动机**：在策蒸馏（OPD）虽能利用教师的全词表概率分布为生成式推荐提供密集监督，但会加剧流行度偏差：教师反馈倾向热门词元，学生采样也多落入热门物品，二者相互强化使冷门物品的 Semantic ID（SID）路径长期缺乏训练覆盖。
  <br>**核心方法**：提出多样性感知在策蒸馏框架 HERO：训练分别专精热门与冷门物品的异构双教师，依据真实目标的流行度分组将学生自生成轨迹路由至对应教师获取分布监督；同时设计多样性感知物品采样机制将冷门真实物品 SID 路径主动纳入训练，推理期仅保留单个学生模型。

- **[Think Globally, Generate Personally: Multi-View Thinking with Adaptive Generation for Generative Recommendation](https://arxiv.org/abs/2611.02463)** — `📎 Adjacent` · 🏛️ `2026-11-02` · `arXiv:2611.02463` · _City University of Hong Kong (CityU) · Tencent_
  <br>**问题与动机**：Semantic ID（SID）生成式推荐面临双重视角与决策瓶颈：全量历史与近期行为互补但混排于单序列易稀释近期意图、分流又缺乏协同；且解码输出侧通常跨实例共享固定变换，缺乏针对当前用户需求的自适应调整。
  <br>**核心方法**：提出多视图思考与自适应生成框架 MV-Thinker：先用多视图时序思考模块借助专属查询与读取器协同整合全量与近期历史视图，构造互补用户上下文；进而在共享词表投影前引入层次残差适配机制，通过嵌套轻量适配器动态变换含上下文的解码状态以做出个性化 SID 决策。

- **[Utility-Aware Generative Recommendation: Utility-Enriched Semantic Codes and Utility-Guided Decoding](https://arxiv.org/abs/2611.02981)** — `📎 Adjacent` · 🏛️ `2026-11-02` · `arXiv:2611.02981` · _Kuaishou_
  <br>**问题与动机**：工业生成式推荐的传统 Semantic ID（SID）难以刻画分享、长看等高频变化的曝光后效用信号，导致语义相近但效用悬殊的物品缺乏区分度；同时生成似然与多目标效用不对齐，束搜索易过早剪枝高价值候选。
  <br>**核心方法**：提出效用感知框架 UAGR 从编码与解码两端对齐多目标效用：设计效用增强语义码，在不增 SID 长度或词表大小下融合效用信号且支持增量更新；解码期采用效用引导解码，综合多项曝光后行为预测估计候选效用并融入束搜索打分，防止高价值路径被提前剪除。

- **[HiGenTrans: Hierarchical LLM Knowledge Transfer for Generative Recommendation](https://arxiv.org/abs/2611.01129)** — `📎 Adjacent` · 🏛️ `2026-10-31` · `arXiv:2611.01129` · _Hong Kong Polytechnic University (PolyU) · Kuaishou_
  <br>**问题与动机**：工业场景下的生成式推荐若仅依赖交互序列监督，难以充分利用预训练语言模型蕴含的丰富语义知识；同时束搜索按词元生成似然进行排序，未能直接反映并校准候选物品与用户的真实相关性。
  <br>**核心方法**：提出三级层次化 LLM 知识迁移框架 HiGenTrans，所有特征仅由可观测前缀计算且可离线缓存防泄露：输入层通过全局语义启动注入 LLM 用户表征；表征层经均值中心化投影与门控残差对齐深层匹配的中间表示；决策层用轻量混合专家校准器融合多信号对束搜索结果重排。

- **[SIDRec: End-to-End Semantic ID Representation and Modeling for Recommendation](https://arxiv.org/abs/2611.01136)** — `📎 Adjacent` · 🏛️ `2026-10-31` · `arXiv:2611.01136` · _Hong Kong Polytechnic University (PolyU) · Southwest Jiaotong University · UESTC (+1)_
  <br>**问题与动机**：面向判别式推荐的现有 Semantic ID（SID）方法常将量化编码与推荐建模割裂，导致两大根本矛盾：预训练内容语义与用户协同偏好之间存在语义错配，且 SID 构建目标与下游推荐优化目标彼此脱节。
  <br>**核心方法**：提出端到端推荐感知 SID 学习框架 SIDRec：先以自更新融合机制显式整合预训练内容表征与推荐模型初始化的协同嵌入，实现偏好感知语义建模；再采用类似 MMoE 的共享专家与任务特定门控联合优化架构，让推荐监督信号直接指导可微量化过程生成任务自适应编码。

- **[Beyond Semantic IDs: Atomic Creator Tokens for Large-Scale Generative Recommendation](https://arxiv.org/abs/2611.00323)** — `📎 Adjacent` · 🏛️ `2026-10-30` · `arXiv:2611.00323` · _Meta_
  <br>**问题与动机**：创作者冷启动生成式推荐普遍通过量化冻结嵌入构造多对一的 Semantic ID（SID），这一编码层成为核心瓶颈：ID 碰撞须依赖流行度平局裁决而压低召回上限并偏向头部创作者，且冻结量化器阻断了训练梯度向创作者表征回传。
  <br>**核心方法**：提出端到端训练的原子创作者词元（ACT）替代离散 SID 层，在词表中为每位创作者分配唯一专属词元构建双射映射；由此彻底消除编码碰撞并恢复对创作者表征的端到端梯度更新，推理时也无需复杂解码约束，直接对创作者词元 logits 取 top-k 即可完成推荐。

- **[PFA: Attention Can Be Progressively Focused in Long-Sequence Generative Recommendation](https://arxiv.org/abs/2610.39273)** — `📎 Adjacent` · 🏛️ `2026-10-29` · `arXiv:2610.39273` · _Alibaba Group · Zhejiang University (ZJU)_
  <br>**问题与动机**：长用户序列虽有益于生成式推荐，但束搜索解码期反复计算全注意力推高了在线延迟；现有静态历史压缩易丢失关键语义，而动态 top-k 稀疏注意力又因高频重选词元及非连续内存访问引入高额运行时开销。
  <br>**核心方法**：基于解码期注意力呈“渐进聚焦”与“跨步排序一致”的发现，提出渐进聚焦注意力稀疏解码框架 PFA：仅在首个解码步保留全注意力探索全局偏好，随后跨束加权聚合共享重要度排序并将选中词元的键值缓存重排为连续内存；后续步骤直接复用该排序并按几何级数逐级缩减词元预算。

- **[Towards Reliable, Scalable, and Value-Aligned Generative Recommendation for Large-Scale Advertising](https://arxiv.org/abs/2610.38378)** — `📎 Adjacent` · 🏛️ `2026-10-28` · `arXiv:2610.38378` · _Kuaishou_
  <br>**问题与动机**：工业广告生成式推荐框架 GR4AD 在长期部署中暴露出三大瓶颈：确定性单路径 Semantic ID（SID）对语义边界敏感；严苛延迟约束下单纯加宽加深骨干网络收益递减；序列级价值优化缺乏中间词元信用分配，使束搜索过早剪枝高价值广告。
  <br>**核心方法**：提出改进框架 GR4AD-X：在词元层引入多路径 SID 分配提升语义边界鲁棒性；在结构层沿多互补维度扩展模型容量以突破严格服务约束下的效能上限；在优化与决策层设计统一价值引导生成与判别模块 UniVGD，在单一模型内整合前缀级奖励优化、价值引导束剪枝与判别式重排。

- **[JevRec: Linguistic Encoding with Jev-like Decision Modeling for LLM-based Generative Recommendation](https://arxiv.org/abs/2610.36937)** — `📎 Adjacent` · 🏛️ `2026-10-27` · `arXiv:2610.36937` · _Zhejiang University (ZJU)_
  <br>**问题与动机**：现有生成式推荐为所有物品分配固定长度的 Semantic ID，对热门物品反复生成长编码造成冗余开销，而整体缩短编码又会压缩长尾物品的语义表达；同时用共享输出头预测长度与内容易引发梯度冲突。
  <br>**核心方法**：提出 JevRec：借鉴自然语言高频词简写规律对物品进行变长语言学编码，从共享码本中保留频次相关的语义前缀，为热门物品分配更短编码、为长尾物品保留更丰富描述；在生成端共享交互历史表征的同时拆分为独立的长度分布预测头与长度条件内容生成头，消除优化冲突。

- **[KL-MOPD: Discrepancy-Aware Multi-Objective On-Policy Distillation for Generative Recommendation](https://arxiv.org/abs/2610.36973)** — `📎 Adjacent` · 🏛️ `2026-10-27` · `arXiv:2610.36973` · _Alibaba Group · Zhejiang University (ZJU)_
  <br>**问题与动机**：在多目标生成式推荐中，正样本需在每个解码步连续选对 token 才能被召回，传统物品级方法缺乏细粒度指导；而直接引入多目标同策略蒸馏时，各目标教师在单步的蒸馏难度存在失衡且跨步动态变化，导致部分目标学习不足。
  <br>**核心方法**：提出差异感知的多目标同策略蒸馏方法 KL-MOPD：仅需在训练前执行一次轻量校准，根据初始学生与各单目标教师在每个解码步的 KL 散度按比例动态分配教师权重，从而在每一步强化对更难蒸馏教师的 token 级监督，以即插即用的方式提升联合多目标检索表现。

- **[Latent Residual Reasoning for Ranking in Generative Recommendation](https://arxiv.org/abs/2610.36890)** — `📎 Adjacent` · 🏛️ `2026-10-27` · `arXiv:2610.36890`
  <br>**问题与动机**：生成式推荐排序多采用单次直接预测范式，难以满足多候选精细打分需求；而将文本空间的显式推理引入非文本、ID 主导的工业推荐模型并不适用，且多步隐式推理如何逐步修正候选细粒度得分尚不明确。
  <br>**核心方法**：提出参数高效的隐式残差推理排序框架 Refiner：利用历史查询浓缩用户行为表征以支撑候选特定推理，通过残差推理机制以累积加性修正的方式在多步中渐进精炼候选排序得分，并借助 LoRA 模块对预训练模型进行参数高效微调以激活隐式推理能力。

- **[REGER: Modeling inter-item Relations with Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2610.37584)** — `📎 Adjacent` · 🏛️ `2026-10-27` · `arXiv:2610.37584` · _UESTC_
  <br>**问题与动机**：在基于 Semantic ID 的生成式推荐中，从头训练的词表嵌入难以直接继承物品固有的语义关联，而物品间的协同转移关系也仅通过 token 级注意力与下一词预测被隐式学习，缺乏显式建模。
  <br>**核心方法**：提出统一框架 REGER：先通过生成式语义检索预训练让模型学会生成语义近邻的 Semantic ID，再结合全局与对齐 ID 边界的局部注意力捕捉历史上下文及相邻物品的有向转移；同时在前缀树上对物品级偏好分布与 KL 散度做精确因式分解，沿真实路径将合法下一词的归一化条件分布与教师对齐并联合交叉熵优化。

- **[The Vocabulary Is Already Here: Adapting Pretrained Interpretable Features for Generative Recommendation](https://arxiv.org/abs/2610.36763)** — `📎 Adjacent` · 🏛️ `2026-10-27` · `arXiv:2610.36763` · _Central South University · HKUST · Hong Kong Polytechnic University (PolyU) (+1)_
  <br>**问题与动机**：现有生成式推荐需针对物品文本重新拟合 Semantic ID 词表，带来额外训练开销且覆盖度受限于拟合域；虽可复用预训练稀疏自编码器的可解释特征，但面临在紧凑词预算下区分相似候选及解释检索决策的难题。
  <br>**核心方法**：提出 API 框架：直接复用预训练稀疏自编码器特征索引与相对激活强度构建可解释物品标识，无需额外学习词表；其语义预测适配器从交互历史中联合预测特征索引与强度，结合物品级排序监督对候选打分，并依据特征贡献及其语义注释解释检索决策差异。

- **[MuSID-KD: Multigranularity Knowledge Distillation for Generative Recommendation with Semantic IDs](https://arxiv.org/abs/2610.35218)** — `📎 Adjacent` · 🏛️ `2026-10-26` · `arXiv:2610.35218` · _Shanghai Normal University · Fudan University_
  <br>**问题与动机**：基于 Semantic ID 的自回归解码推理开销大，需借助蒸馏压缩至轻量学生模型；但常规蒸馏要么只对齐物品级分布而破坏共享前缀候选组的排序结构，要么在各编码位置均匀施压而忽视不同位置对最终排序的差异化影响。
  <br>**核心方法**：提出多粒度蒸馏框架 MuSID-KD：先通过层级候选分布对齐按共享前缀逐层聚合概率，实现从前缀候选组到单个物品的对齐；再通过排序影响引导的逐层蒸馏，评估用教师单步得分替换学生贡献后成对排序损失的下降幅度并据此分配各编码层监督权重，且不改动学生推理架构。

- **[RedMall: Generative Recommendation for Large-Scale E-commerce](https://arxiv.org/abs/2611.08519)** — `📎 Adjacent` · 🏛️ `2026-10-26` · `arXiv:2611.08519` · _Xiaohongshu · Tongji University_
  <br>**问题与动机**：现有工业级生成式推荐存在三方面瓶颈：将 Semantic ID 视为一维序列而忽视层级依赖、依赖下一词预测难以显式优化会话级列表推荐、以及现有强化学习对齐方法缺乏对会话内正样本排序位置的直接优化。
  <br>**核心方法**：提出面向大规模电商的生成式推荐框架 RedMall：通过多模态残差量化构建层级 Semantic ID 并设计轻量编码器显式建模层间依赖，结合稀疏混合专家、双门控注意力与多目标预测优化会话表征，同时引入曝光负反馈损失并将 GRPO 与辅助 LambdaRank 损失结合以联合对齐偏好与列表排序。

- **[LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth](https://arxiv.org/abs/2610.34157)** — `📎 Adjacent` · 🏛️ `2026-10-25` · `arXiv:2610.34157` · _Sun Yat-sen University (SYSU) · Tencent_
  <br>**问题与动机**：生成式推荐虽展现出良好的参数缩放潜力，但工业系统对模型体积和在线推理成本有严格限制，如何在不按比例膨胀参数量的前提下同时增强交互历史建模能力并灵活扩展计算深度成为核心难题。
  <br>**核心方法**：提出基于循环深度的参数高效缩放框架 LoopGR：在计算过程中交替运行参数共享的生成式解码器与轻量上下文更新器，以循环迭代深度替代堆叠参数层；同时设计循环轨迹自蒸馏，通过对齐预测分布与表征演化方向，将高计算预算教师的知识迁移至低推理预算学生。

- **[Knowledge Distillation across Item and Code Spaces for Parallel Generative Recommendation](https://arxiv.org/abs/2610.32943)** — `📎 Adjacent` · 🏛️ `2026-10-23` · `arXiv:2610.32943` · _HKUST · USTC_
  <br>**问题与动机**：并行生成式推荐同时预测 Semantic ID 各位置编码，但常规硬标签监督缺乏同一历史下备选物品的分布信息；而序贯推荐教师与并行编码学生分别处于物品空间与编码空间，直接跨空间蒸馏存在表征鸿沟。
  <br>**核心方法**：提出两种跨空间蒸馏目标：物品分布匹配利用学生各位置并行预测的概率重构完整物品词表分布，并与教师的软分布对齐；编码边际匹配则通过固定物品-编码映射将教师的物品概率投影至各编码位置，与学生对应预测头的边际分布对齐，从而在保留并行结构的同时传递软分布知识。

- **[OneLatent: Latent Reasoning for Efficient Foundation Recommendation Models](https://arxiv.org/abs/2610.30675)** — `📎 Adjacent` · 🏛️ `2026-10-22` · `arXiv:2610.30675` · _Kuaishou_
  <br>**问题与动机**：推荐基础模型引入显式思维链推理虽能提升效果，但生成的长文本推理轨迹带来高昂推理延迟，且依赖人工固定模板难以捕捉多样化、动态变化的用户兴趣。
  <br>**核心方法**：提出高效隐式推理框架 OneLatent：先通过多视角自适应思维链生成涵盖多维兴趣且复杂度自适应的教师推理轨迹，再经三阶段对齐将其内化为少量可学习隐式 token，最后通过多阶段课程后训练激活“先隐式推理再作答”的高吞吐推荐能力，并配套构建生产级服务系统。

- **[SPAR: Stepwise Personalized Autoregressive Recommendation with Prefix-Balanced Semantic IDs](https://arxiv.org/abs/2610.27898)** — `📎 Adjacent` · 🏛️ `2026-10-20` · `arXiv:2610.27898` · _UESTC · USTC · Southwest Jiaotong University_
  <br>**问题与动机**：基于 Semantic ID 的自回归推荐通过逐 token 决策检索物品，但现有方法在解码每一步缺乏与当前前缀匹配的个性化用户证据，且候选树兄弟分支上的历史交互负载极不均衡，容易引发不可逆的分支错选并偏向热门路径。
  <br>**核心方法**：提出逐级个性化生成框架 SPAR：其 PATH 解码器从压缩的长期用户记忆中动态检索与当前前缀相关的证据，融合近期行为、画像与上下文指导每步 token 生成；同时通过前缀均衡残差量化模块在保留语义结构的前提下平衡同一父前缀下各子分支的历史交互负载。

- **[Structure-Aligned History Learning with Subspace-Structured Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2610.25093)** — `📎 Adjacent` · 🏛️ `2026-10-18` · `arXiv:2610.25093` · _Chongqing University · Chinese Academy of Sciences (CAS) · USTB (+3)_
  <br>**问题与动机**：现有生成式推荐面临量化与建模脱节问题：常规量化器易产生不均衡编码且缺乏介于单 token 与整物品之间的中层语义单元；同时下一词预测仅将历史当作条件上下文，难以充分挖掘跨越远距离交互的持久偏好信号。
  <br>**核心方法**：提出结构对齐的历史学习框架 SAHL：先通过语义残差均衡量化构建“token-子空间-整物品”的均衡层级结构，随后在同一多粒度结构上直接执行用户历史重构；训练中依据预测熵优先关注不确定转移，并通过课程优化逐步向对齐推理的下一物品预测过渡。

- **[Reasoning Reranking with Semantic IDs as the Sole Item Representation](https://arxiv.org/abs/2610.22797)** — `📎 Adjacent` · 🏛️ `2026-10-16` · `arXiv:2610.22797` · _Google / DeepMind · University of Toronto_
  <br>**问题与动机**：推理重排器通常依赖文本元数据撰写理由，而 Semantic ID 提示更短且嵌入蕴含交互协同信号；但仅靠 Semantic ID 能否支撑“先推理再重排”未经检验，直接输入时模型常退化为照抄原序列顺序。
  <br>**核心方法**：构建纯 Semantic ID 推理重排受控测试平台 ReRankID，逐一控制变量考察物品呈现、历史长度与候选列表规模；在此基础上系统对比监督微调、拒绝采样自训练、同策略蒸馏与基于验证器奖励的强化学习等后训练范式，并设计成对推理轨迹审计框架以同时检验重排行为激发与物品描述忠实度。

- **[UniSGR-V2: Stepwise Target-Side Feature Anticipation and Crossing for Generative Recommendation](https://arxiv.org/abs/2610.16132)** — `📎 Adjacent` · 🏛️ `2026-10-12` · `arXiv:2610.16132` · _Alibaba Group_
  <br>**问题与动机**：基于 Semantic ID 的自回归解码在生成过程中目标物品尚未确定，无法像判别式模型那样查询丰富的目标侧属性特征，这种“目标侧特征真空”导致单步条件熵高、误差级联以及最终排序缺乏目标侧特征交叉。
  <br>**核心方法**：提出逐步目标侧特征预判与交叉框架 TacGR：在解码每个码字前预判连续的目标侧特征向量并与语义前缀及行为序列在解码器内交叉，以指导生成和排序；通过语义锚定辅助塔与单向可见性掩码防止表征坍塌与噪声传播，并利用门控卷积去噪与金字塔记忆漏斗压缩超长行为序列。

- **[Training with Missed Targets in Generative Recommendation: Separating Supervision from Probability Competition](https://arxiv.org/abs/2610.10124)** — `📎 Adjacent` · 🏛️ `2026-10-07` · `arXiv:2610.10124` · _Zhejiang University (ZJU)_
  <br>**问题与动机**：针对生成式推荐漏召回问题，重排训练常将漏召回目标补入候选列表（推理仍仅排原始候选）；但该操作同时改变了已召回目标权重、增加补入监督并引发跨组概率竞争，使得简单的加/不加对比无法归因真实影响。
  <br>**核心方法**：构造三组受控匹配的损失函数以解耦上述混淆因素：在固定已召回目标权重的前提下，分别独立引入补入目标监督与跨组概率竞争，其中对照损失在两组内部各自归一化概率以消除训练专有目标与推理候选间的竞争；并据此提出基于验证集的保守准则以决定是否启用候选补全。

- **[KUAISHOU Explorer LLM-Rec Challenge 2026: Reasoning Generative Recommendation](https://arxiv.org/abs/2609.39828)** — `📎 Adjacent` · 🏛️ `2026-09-30` · `arXiv:2609.39828`
  <br>**问题与动机**：基于 Semantic ID 的自回归推荐虽已在工业界规模化部署，但将自然语言思维链引入推荐基础模型时，初步探索发现显式推理并不总能提升推荐效果，亟需系统性的语义对齐、推理监督与强化学习机制来释放推理潜力。
  <br>**核心方法**：作为竞赛与前沿技术方向介绍，阐述了 OneRec 至 OneReason 系列推荐推理基础模型的演进路径：将物品 Semantic ID 与自然语言统一至同一表征空间、加强语义对齐、引入结构化模板监督进行兴趣推理，并结合强化学习优化推理过程以推动社区共同探索。

- **[FineSID: Scalable and Efficient Semantic Identifier Learning for Generative Recommendation](https://arxiv.org/abs/2609.36670)** — `📎 Adjacent` · 🏛️ `2026-09-29` · `arXiv:2609.36670` · _Tsinghua University · USTC_
  <br>**问题与动机**：现有 Semantic ID 学习在向量量化阶段依赖 Top-1 硬分配，导致梯度高度集中于少数高频码字而使大部分码本欠训练并引发严重 ID 冲突；而聚类初始化或事后强制消解冲突等启发式手段会破坏端到端语义对齐。
  <br>**核心方法**：提出无需复杂初始化的统一量化框架 FineSID，突破传统 Top-1 硬分配限制，在向量量化过程中以软性、可微的方式将梯度信号细粒度地传播至整个码本的所有码字，从而促进全局码本均衡优化、严格保持语义一致性并有效缓解高维码本中的 ID 冲突。

- **[Beyond the Beam: Constructive Repair and Candidate Completion for Generative Recommendation](https://arxiv.org/abs/2609.33745)** — `📎 Adjacent` · 🏛️ `2026-09-27` · `arXiv:2609.33745` · _BIT · China Meteorological Administration · Tsinghua University (+1)_
  <br>**问题与动机**：目录扩展后已有合法 Semantic ID 可能会掉出生成式推荐器的束搜索（Beam Search）范围之外；在固定生成器且保留旧物品 ID 的约束下，哪些失效可通过新物品 ID 重分配修复以及如何超越初始束安全补全候选尚缺乏理论与算法刻画。
  <br>**核心方法**：提出“超越束搜索”框架 BB：从理论上刻画可修复的边界与可行新物品计数区间，并通过最小替换整数流模型构建共享映射以修复 ID 分配、适配生成器；推理时融合生成似然与协同证据定义统一打分，在保留前缀界限引导下进行候选补全并证明全局 Top-K 终止条件。

- **[Learning Better Reasoning for Generative Recommendation with Semantic IDs](https://arxiv.org/abs/2609.29973)** — `📎 Adjacent` · 🏛️ `2026-09-24` · `arXiv:2609.29973` · _Emory University · Microsoft · Cornell University_
  <br>**问题与动机**：在生成 Semantic ID 前引入显式推理虽有助概括用户兴趣与偏好转移，但不准确或空洞的推理反而会误导后续物品生成；如何让模型从自身生成中筛选有效推理轨迹并持续演化出更优推理策略是核心挑战。
  <br>**核心方法**：提出三阶段渐进式推理优化框架 Evo-Rec：首先将 Semantic ID 与文本及行为上下文对齐以夯实标识理解；其次采样多条候选推理轨迹，筛选能提升真实目标预测概率的轨迹进行监督微调初始化；最后结合词表受限生成与排序感知反馈，通过强化学习持续优化推理策略。

- **[LIGE-GR: A Smooth Leap from Ranking to Generative Recommendation in the LLM Era](https://arxiv.org/abs/2609.18148)** — `📎 Adjacent` · 🏛️ `2026-09-16` · `arXiv:2609.18148` · _Meta_
  <br>**问题与动机**：将 LLM 序列生成与优化范式引入工业推荐系统面临两大阻碍：既不明确如何精确融合生成范式，且成熟工业系统深度绑定特定业务、价值函数与服务基建，推倒重来在技术与组织上均风险极高。
  <br>**核心方法**：提出平滑演进的列表级生成与评估框架 LIGE-GR：无需推翻重构现有推荐技术栈，而是将传统逐点排序系统直接泛化升级为列表级生成系统，从而在保持与既有排序模型、价值函数及线上服务基建兼容的同时，以适度推理增量释放列表级生成优化的收益。

- **[Efficient Multimodal Generative Recommendation with Latent Narrative Reasoning](https://arxiv.org/abs/2609.16070)** — `📎 Adjacent` · 🏛️ `2026-09-13` · `arXiv:2609.16070` · _Tencent · Hong Kong Polytechnic University (PolyU)_
  <br>**问题与动机**：在剧集或短剧续集的多模态生成式推荐中，目标物品由剧情演进而非单纯用户偏好决定，现有方法不仅面临长视觉上下文冗余，还需自回归解码显式文本推理导致开销过高。
  <br>**核心方法**：提出 NarraLite 框架：先通过渐进式谱压缩（Progressive Spectral Compression）将长视觉序列提炼为保留剧情转折的关键证据，再引入上下文路由的潜推理 token 并与后续剧情语义对齐，免去显式文本生成实现隐式叙事推理（并构建短剧续集基准）。

- **[P$^3$Rec: Distilling Prior--Posterior Preference Reasoning for LLM-based Recommendation](https://arxiv.org/abs/2609.13993)** — `📎 Adjacent` · 🏛️ `2026-09-12` · `arXiv:2609.13993` · _Chongqing University of Technology · Peking University (PKU) · Chongqing University_
  <br>**问题与动机**：将 LLM 推理知识蒸馏到轻量推荐器时，现有方法往往仅依赖单一视角：先验偏好虽稳定却缺乏对当前决策的针对性引导，而后验偏好虽贴近目标却易过度依赖目标线索。
  <br>**核心方法**：提出 P^3Rec 框架：从用户侧提取目标无关的先验偏好与目标条件化的后验偏好，并融合语义与前序交互的物品侧偏好，分阶段吸收并蒸馏至行为表征；再以兴趣熵度量历史兴趣离散度，在对比检索优化前自适应校准用户表征。

- **[Preference-Drift-Aware Subsequence Learning and Hierarchical Context Fusion for Long-Sequence Generative Recommendation](https://arxiv.org/abs/2609.12556)** — `📎 Adjacent` · 🏛️ `2026-09-11` · `arXiv:2609.12556` · _Northeastern University · Tencent_
  <br>**问题与动机**：长序列生成式推荐中，全序列建模计算成本随长度剧增且易受噪声干扰导致精度饱和退化，而目标感知上下文检索易引入语义一致但偏好不一致的噪声及片段化缺失，两者均忽略了偏好动态漂移与跨子序列依赖。
  <br>**核心方法**：提出偏好漂移感知的子序列学习与分层融合方法：利用多维偏好漂移学习可微分软边界，以软权重线性注意力聚合子序列表征规避全序列开销；再经交叉注意力关联近期交互与子序列上下文降噪，最后通过门控机制融合长短期偏好。

- **[Distill Globally, Adapt Locally: Reasoning Distillation and Product-Type Test-Time Training for Scalable Trade-Up Recommendation](https://arxiv.org/abs/2609.05363)** — `📎 Adjacent` · 🏛️ `2026-09-04` · `arXiv:2609.05363` · _Amazon_
  <br>**问题与动机**：升级推荐（Trade-up）需在保留购买意图的同时识别更高品质替代品，直接用 LLM 推理海量商品对在算力和延迟上不可行，而仅靠标签监督的小模型难以捕捉细粒度升级逻辑与类目差异。
  <br>**核心方法**：提出两级框架：第一级由检索增强少样本 LLM 教师生成关系标签与推理依据，经对齐与对比损失蒸馏至仅接收双商品预计算嵌入的非生成式分类器，推理零 LLM 调用；第二级采用商品类目测试时训练，以少样本微调冻结学生模型上的轻量类目适配器。

- **[Latent-Aligned Reasoning for Multimodal Recommendation](https://arxiv.org/abs/2609.04645)** — `📎 Adjacent` · 🏛️ `2026-09-04` · `arXiv:2609.04645` · _Xiaohongshu · Nanjing University_
  <br>**问题与动机**：将视觉语言模型（VLM）的多步推理直接用于多模态推荐时，随着推理链路不断向前传播，视觉与文本信号会逐步衰减，造成“跨模态稀释”问题并削弱推荐表征质量。
  <br>**核心方法**：提出单 VLM 两阶段潜对齐框架 LARK：第一阶段在多步思维链推理中交错插入可学习潜 token，并与冻结视觉编码器对齐充当视觉检查点；第二阶段通过桥接 MLP 映射潜表征开展物品对比学习，同时将中间特征锚定对齐至首阶段思维链隐状态。

- **[HypRQ-VAE: Hyperbolic Item Indexing for Long-Tail-Aware Generative Recommender Systems](https://arxiv.org/abs/2609.03369)** — `📎 Adjacent` · 🏛️ `2026-09-03` · `arXiv:2609.03369` · _Virginia Tech · Amazon · Meta (+2)_
  <br>**问题与动机**：基于 LLM 的生成式推荐常在欧氏空间学习离散物品索引以弥合文本与 ID 鸿沟，但欧氏几何难以刻画现实商品中少数头部热门与大量长尾小众交互形成的幂律长尾分布，易导致长尾推荐失真与幻觉。
  <br>**核心方法**：提出双曲残差量化变分自编码器 HypRQ-VAE，将生成式推荐的物品索引构建于双曲空间；利用双曲几何指数级膨胀的容量自然容纳交互幂律分布与层级结构，在编码文本语义的同时高保真保留稀疏长尾物品表征。

- **[HF-SID: High-Fidelity Semantic IDs for Generative Retrieval in Location-Based Services](https://arxiv.org/abs/2608.30479)** — `📎 Adjacent` · 🏛️ `2026-08-31` · `arXiv:2608.30479` · _Alibaba Group · USTC · Tsinghua University_
  <br>**问题与动机**：在基于位置的生成式检索中，Semantic ID 是模型感知 POI 的唯一通道，但 LLM 对连续坐标编码不连续、不同数值属性量纲跨度大及短文本难以区分局部层级归属，导致离散编码后丢失关键细粒度差异。
  <br>**核心方法**：提出高保真编码框架 HF-SID：在量化前将坐标转为连续三维笛卡尔形式并将各数值属性整体编码，经地理与数值持续预训练及类型感知嵌入融入 LLM；再仅于末层残差施加结构对比学习区分共现细粒度 POI，不增加 SID 长度与解码开销。

- **[Controllable Generative Recommendation via Guided Token Refinement](https://arxiv.org/abs/2610.28642)** — `📎 Adjacent` · 🏛️ `2026-08-27` · `arXiv:2610.28642` · _University of Liverpool · Xi’an Jiaotong-Liverpool University · Hong Kong Polytechnic University (PolyU)_
  <br>**问题与动机**：现实推荐系统常需实时调控精度与多样性等目标，但现有基于 Semantic ID 的自回归模型严格从左到右逐词解码，早期决策一旦锁定便难以全局规划，直接干预极易破坏语义结构并生成不存在的无效物品。
  <br>**核心方法**：提出受控迭代精炼框架 ReGen：将自回归解码转为类似掩码填充的并行全词预测，凭借全局视角无需重训即可向高层语义 token 施加可控引导；并构建拓扑受限前缀树在束搜索中迭代修正低置信度预测，确保生成合法有效物品。

- **[PRQ-KMeans: Projection Residual Quantization for Semantic ID Tokenization](https://arxiv.org/abs/2608.24207)** — `📎 Adjacent` · 🏛️ `2026-08-25` · `arXiv:2608.24207` · _Kuaishou_
  <br>**问题与动机**：残差量化构建 Semantic ID 时逐层去除共性以编码差异，但现有做法存在三重缺陷：全局共性成分过早耗尽首层码本容量、硬分配忽略邻近码字相似性、整码字相减后仍会在残差中残留选定码字方向上的方差。
  <br>**核心方法**：在无需输入重构约束的后置量化场景中提出 PRQ-KMeans：先剥离全局均值成分以释放首层容量，再采用 Top-k 相似度加权更新聚类中心，并将整码字减法替换为投影残差计算，显式剔除表征在所选码字方向上的分量。

- **[TAGR: Temporally Adaptive Generative Recommendation for Industrial Live-Streaming Advertising](https://arxiv.org/abs/2608.24034)** — `📎 Adjacent` · 🏛️ `2026-08-25` · `arXiv:2608.24034` · _Kuaishou · Tsinghua University_
  <br>**问题与动机**：电商与短视频直播广告中直播内容、主推商品和用户反馈高频动态变化，传统静态生成式推荐面临三重失效：静态 Semantic ID 无法追踪演化中的直播间、单尺度行为建模忽略即时意图漂移、在线新反馈与训练稳定性间存在冲突。
  <br>**核心方法**：提出三层时间自适应框架 TAGR：词元层以实时语义协同 ID 动态刷新活跃广告编码并保持词表稳定；意图层以多粒度进房史为主意图并按请求后意图与商业价值加权训练；对齐层采用间歇式同策略偏好优化，交替采样新策略更新与监督维护以兼顾新鲜度与稳定性。

- **[Adaptive Item-based Collaborative Structures via Noise Rescheduling in Diffusion for Generative Recommendation](https://arxiv.org/abs/2608.23400)** — `📎 Adjacent` · 🏛️ `2026-08-24` · `arXiv:2608.23400` · _Tongji University · Huawei · Fudan University_
  <br>**问题与动机**：将离散扩散模型用于序列推荐虽能捕捉用户侧时序模式，却普遍缺失显式的物品级协同过滤结构先验；这表现为物品表征过度偏向语义而缺乏协同结构，且去噪过程采用均匀噪声调度，忽略了局部上下文可恢复性与物品间的协同依赖差异。
  <br>**核心方法**：提出协同结构引导的离散扩散框架 ANR-DiffRec：先用物品共现矩阵引导 Semantic ID 生成以注入结构化协同先验；再设计物品级自适应噪声重调度机制，结合局部上下文可恢复性与行为级物品依赖动态调整各 token 去噪权重。

- **[The Disconnect Between Better Descriptive Reasoning Trace Quality and Recommendation Effectiveness](https://arxiv.org/abs/2608.23154)** — `📎 Adjacent` · 🏛️ `2026-08-24` · `arXiv:2608.23154` · _Spotify_
  <br>**问题与动机**：近期工作常在 Semantic ID 预测中引入显式自然语言推理链，但非自然语言的 SID 需高昂对齐才能供 LLM 推理，且“更高质量、更可解释的描述性推理轨迹是否真的能带来更高推荐效果”这一核心假设尚未得到严格解耦验证。
  <br>**核心方法**：本文属实证诊断研究，构建以物品表征形式（自然语言标题 vs. Semantic ID）和语义对齐程度（极简 vs. 充分对齐）为轴的 2×2 析因对照实验框架；在标准 SFT 与 RL 范式下解耦检验推理轨迹质量、对齐成本及奖励信号对推荐效果的真实影响。

- **[From a Static Multi-Level Small Semantic Codebook to a Dynamic Single-Level Large Semantic Codebook for Generative Recommendation](https://arxiv.org/abs/2608.21012)** — `📎 Adjacent` · 🏛️ `2026-08-21` · `arXiv:2608.21012` · _Kuaishou_
  <br>**问题与动机**：传统生成式推荐采用多层小码本残差量化构造 Semantic ID，不仅拉长自回归解码步数增加推理开销，还易造成层级空间稀疏占用；同时静态码本难以随新物品涌入和曝光分布迁移而保持对齐。
  <br>**核心方法**：用单层大语义码本替代多层残差码并搭配独立协同消歧 token 构成短两级 SID；结合时间衰减、指数移动平均中心更新及曝光加权变动惩罚实现码本动态演化，并建立涵盖表征质量、利用率、碰撞与稳定性的离线评估体系。

- **[EchoRec: Multi-Item Prediction-Empowered Generative Recommendation via Cycle-Consistent Preference Alignment](https://arxiv.org/abs/2608.14011)** — `📎 Adjacent` · 🏛️ `2026-08-14` · `arXiv:2608.14011` · _National University of Singapore (NUS) · BUPT · Tencent (+1)_
  <br>**问题与动机**：将多词元预测（MTP）引入生成式推荐目前多仅用于加速解码，未能挖掘未来多步行为作为密集监督信号的潜力；未来行为虽含当前意图的语义回响，但随步长增加受意图漂移影响而顺序依赖衰减，直接对齐易引发伪对齐与表征坍塌。
  <br>**核心方法**：提出多物品预测增强框架 EchoRec：通过横向感知偏好生成模块顺序串联轻量辅助分支，使各步预测条件化于前序分支以顺应意图演进；再经可验证全息偏好对齐模块聚合并通过可逆循环投影抑制秩坍塌式伪对齐，辅助分支推理期丢弃零额外开销。

- **[Towards Efficient Reasoning in LLM-Based Recommender Systems via Model Merging](https://arxiv.org/abs/2608.10447)** — `📎 Adjacent` · 🏛️ `2026-08-11` · `arXiv:2608.10447` · _University of Queensland (UQ) · Griffith University_
  <br>**问题与动机**：基于慢思考 LLM 的推荐器通过逐步推理提升了准确度，但生成的推理链往往过于冗长导致推理成本激增；现有基于训练的压缩方法适应代价高，而推理期控制方法又脆弱且难以扩展。
  <br>**核心方法**：提出免训练的注意力头级模型融合框架：在共享参数空间将慢思考与快思考推荐模型按单注意力头粒度融合；依据各注意力头对关键推理证据的贡献度与参数敏感度自适应分配融合系数，在保持推荐准确度的同时精准注入快思考的精简表达行为。

- **[Adaptive Semantic Capacity Allocation for Parallel Generative Recommendation](https://arxiv.org/abs/2608.09685)** — `📎 Adjacent` · 🏛️ `2026-08-10` · `arXiv:2608.09685` · _Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：并行生成式推荐虽摆脱了自回归束搜索长度限制，支持同时预测更长 Semantic ID，但现有方法仍采用人为预定义的均质 ID 结构（固定槽位数与等大码本），忽视了不同语义子空间的异质容量需求并造成冗余容量浪费。
  <br>**核心方法**：提出面向并行生成式推荐的轻量自适应语义容量分配框架 InforID：在固定总容量预算约束下打破各槽位均质配置限制，自动为不同候选语义槽位分配差异化容量，联合确定有效 ID 长度与各槽位码本规模并保持一步并行预测。

- **[PushDualGen: Enabling LLMs to Generate Semantic IDs with Interpretable Copy for Industrial Push Recommendation](https://arxiv.org/abs/2608.07989)** — `📎 Adjacent` · 🏛️ `2026-08-08` · `arXiv:2608.07989` · _Kuaishou_
  <br>**问题与动机**：在大规模工业 Push 推送场景中，基于 Semantic ID 的端到端生成式推荐因黑盒特性导致推荐逻辑难以追溯；若在生成 ID 前先输出思维链解释，又会显著增加在线推理开销而阻碍部署。
  <br>**核心方法**：提出轻量双阶段生成框架 PushDualGen，令模型先直接生成目标物品的 Semantic ID，再紧接着生成一段面向推送解释的可跳过文案（copy），在不增加核心 ID 解码时延的前提下为生成式推送提供可解释性。

- **[SmartGR: Hierarchy and Beam-Aware Knowledge Distillation for Generative Recommendation](https://arxiv.org/abs/2608.02048)** — `📎 Adjacent` · 🏛️ `2026-08-03` · `arXiv:2608.02048` · _Zhejiang University (ZJU) · Ant Group_
  <br>**问题与动机**：扩大生成式推荐模型规模虽可提升效果却显著推高推理延迟，而直接套用常规知识蒸馏无法解决生成式推荐特有的两大难题：Semantic ID 各层级之间的蒸馏难度分布失衡，以及束搜索解码过程中出现的前缀错误剪枝。
  <br>**核心方法**：提出面向生成式推荐的知识蒸馏框架 SmartGR：通过层级感知 SID 蒸馏平衡教师模型在 Semantic ID 各语义层级上的能力迁移，并借助束感知排序蒸馏向轻量学生模型传递教师在束搜索中的候选前缀排序偏好。

- **[Unpaired Modality-Agnostic Generative Recommendation](https://arxiv.org/abs/2608.02477)** — `📎 Adjacent` · 🏛️ `2026-08-03` · `arXiv:2608.02477` · _Beihang University · Meituan_
  <br>**问题与动机**：现有融合图文信息构建 Semantic ID 的多模态生成式推荐通常强依赖物品级成对模态数据，将词表构建局限在模态齐全的交集物品上；而直接混入单模态样本易因微小的表征偏移跨越量化边界，产生互不兼容的 ID 序列。
  <br>**核心方法**：提出模态无关框架 UnpairGR：将模态差异隔离在轻量输入投影层，令后续 Transformer 与残差码本在成对、纯图及纯文样本间完全共享；由成对样本建立跨模态共识，单模态样本直接精调同一码本，再冻结分词器训练单自回归推荐器。

- **[From Understanding to Action: Feedback-Grounded Policy Discovery for Generative Recommendation](https://arxiv.org/abs/2607.27789)** — `📎 Adjacent` · 🏛️ `2026-07-30` · `arXiv:2607.27789` · _Huazhong Agricultural University · Fudan University · Kuaishou (+1)_
  <br>**问题与动机**：Semantic ID 生成式推荐主要拟合共现与局部转移，而引入 LLM 虽能推理用户当前需求，但因其未经推荐结果反馈训练，语言上看似合理的推理未必能转化为有效推荐决策，形成“理解-行动鸿沟”。
  <br>**核心方法**：提出反馈接地策略发现框架：先由智能体归纳用户意图，再基于真实交互结果反馈（而非语言合理性）以相对意图基线的增量效用筛选并精炼规定推荐方向与拒推边界的策略知识；随后经双空间关系蒸馏将两类知识注入轻量 Semantic ID 生成器的两个潜 token。

- **[Hierarchical Latent Reasoning for LLM-based Recommendation](https://arxiv.org/abs/2607.27760)** — `📎 Adjacent` · 🏛️ `2026-07-30` · `arXiv:2607.27760` · _Xiaohongshu · Xi’an Jiaotong-Liverpool University · Peking University (PKU) (+1)_
  <br>**问题与动机**：显式自然语言推理为 LLM 推荐带来高昂延迟，而现有潜空间推理方法仅关注中间状态的生成或校验，未能充分刻画不同网络层在用户偏好建模中的分工与边际贡献。
  <br>**核心方法**：提出分层潜推理框架 HiLaR，先构建时间引导的层级用户偏好表征并与 LLM 多层潜推理状态对齐，实现由粗偏好到细意图的渐进推理；再结合最终反馈与各层目标似然边际增益的过程奖励进行强化优化。

- **[Interpretable Representation via LLM-Driven Generative Disentanglement for Local-Life Service Recommendation](https://arxiv.org/abs/2607.27944)** — `📎 Adjacent` · 🏛️ `2026-07-30` · `arXiv:2607.27944` · _Kuaishou_
  <br>**问题与动机**：本地生活服务中传统“单表征后量化”SID 范式将地理、品牌与类目等异构属性混杂纠缠，造成量化信息损失与高碰撞率，且黑盒表征使 SID 各位缺乏可解释含义。
  <br>**核心方法**：提出 LGRID，采用“编码-解耦-对齐-量化”流程：先由 LLM 联合编码保留地理语义依赖，经结构化解耦块路由至地理与语义槽位，通过协同对齐兼顾生成与检索，再双流残差量化出属性明确的紧凑 SID。

- **[Restoring Collaborative Signals in Semantic-ID Generative Recommendation via Personalized Natural Language](https://arxiv.org/abs/2607.27682)** — `📎 Adjacent` · 🏛️ `2026-07-30` · `arXiv:2607.27682` · _JD.com · Mohamed bin Zayed University of Artificial Intelligence · Salesforce (+2)_
  <br>**问题与动机**：LLM 生成式推荐需自回归输出离散 Semantic ID，但文本与 SID 嵌入空间错位，且紧凑的 SID 难以同时容纳内容与协同信号，导致协同信号丢失、显式推理难以提升准确率。
  <br>**核心方法**：提出由个性化自然语言引导的推理期增强框架，在不修改骨干或重训 SID 的前提下，利用自然语言在协同模式与受众间建立可分析关联，在生成时按层级注入协同线索以恢复 SID 缺失的协同结构。

- **[Multi-Decoder OneRec: Controllable Generative Retrieval for Multi-Objective Industrial Recommendation](https://arxiv.org/abs/2607.26500)** — `📎 Adjacent` · 🏛️ `2026-07-29` · `arXiv:2607.26500` · _Kuaishou_
  <br>**问题与动机**：工业多路召回配额制导致建模与服务碎片化；而单解码器 Semantic ID 生成式检索虽能统一架构，却会将不同目标策略纠缠在一起，削弱候选集的互补性与配额可控性。
  <br>**核心方法**：提出 Multi-Decoder OneRec，各目标共享用户上下文与通用解码器并独享轻量 LoRA 专家。训练通过梯度路由隔离曝光 NTP、目标过滤 NTP 与 KL 正则优化；推理按配额以多解码器约束束搜索去重。

- **[WhisperRec: Latent Reasoning for Efficient Foundation Recommendation Models](https://arxiv.org/abs/2607.26621)** — `📎 Adjacent` · 🏛️ `2026-07-29` · `arXiv:2607.26621` · _Kuaishou_
  <br>**问题与动机**：基于“先思考再作答”的显式 CoT 推理虽能增强基础推荐模型，但生成冗长文本会造成高推理延迟，且固定 CoT 模板难以刻画动态多变、依赖上下文的用户兴趣。
  <br>**核心方法**：提出潜空间推理框架 WhisperRec，先由多视角自适应 CoT 按样本难度生成多样化教师监督，再经三阶段潜推理对齐将教师 CoT 压缩内化为可学习潜 token，最后以课程式后训练激活潜空间推理。

- **[Grevo: A Unified Generative Recommendation Framework with Evolutionary Item Indexing](https://arxiv.org/abs/2607.25329)** — `📎 Adjacent` · 🏛️ `2026-07-28` · `arXiv:2607.25329` · _BUPT · University of Illinois Chicago_
  <br>**问题与动机**：传统 SID 在推荐器训练前即被内容分词器冻结，导致内容重构与行为预测目标脱节；而联合训练分词器与推荐器又会破坏索引空间稳定性，且依赖额外模型与脆弱的交替优化。
  <br>**核心方法**：提出统一框架 Grevo，将 SID 分配视为随行为反馈演化的离散变量：先用单模型多任务联合学习行为 SID 生成与语义 SID 接地，再通过演化物品索引以推荐器为后验评估器重分配高风险编码，实现稳定索引构建。

- **[Reward Guided Decoding for Generative Recommendation](https://arxiv.org/abs/2607.25344)** — `📎 Adjacent` · 🏛️ `2026-07-28` · `arXiv:2607.25344` · _Chinese Academy of Sciences (CAS) · Kuaishou · Peking University (PKU)_
  <br>**问题与动机**：生成式推荐解码常由生成似然主导，使高商业价值候选因概率偏低而在束搜索中被提前剪枝；后置重排介入过晚，而训练期对齐在业务偏好变化时又需高昂重训成本。
  <br>**核心方法**：提出奖励引导解码框架 RGD，将价值对齐形式化为 KL 正则奖励最大化并推导闭式解码分布。以基础生成器为参考策略、奖励模型为测试期控制器，在每步解码注入奖励重塑轨迹，无需重训即可对齐业务价值。

- **[TopoGR: Revealing and Preserving Latent Structure of Semantic ID in Generative Recommendation](https://arxiv.org/abs/2607.25216)** — `📎 Adjacent` · 🏛️ `2026-07-28` · `arXiv:2607.25216` · _Xidian University · Alibaba Group · USTC_
  <br>**问题与动机**：现有生成式推荐存在结构失配：分词器学到的 SID 空间具语义邻域结构，但生成器却将其视为独立符号，导致相关性退化为精确编码重合，难以识别语义相近的非重合项。
  <br>**核心方法**：提出拓扑保持框架 TopoGR，基于可按位分解的二进制 SID 显式暴露汉明几何结构：输入层以二进制特征保留汉明邻近性，训练时引入汉明软目标注入拓扑监督，推理时通过汉明一致性重排对齐预测二进制原型。

- **[VaLiDRec: Variable-Length LLM-Aligned Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2607.25209)** — `📎 Adjacent` · 🏛️ `2026-07-28` · `arXiv:2607.25209` · _University of Queensland (UQ) · Chinese Academy of Sciences (CAS) · Griffith University_
  <br>**问题与动机**：基于聚类量化构建的定长 SID 易过度压缩物品语义且与预训练 LLM 词表空间不对齐，同时在推理阶段依赖开销高昂的自回归解码与束搜索。
  <br>**核心方法**：提出 VaLiDRec，经 token 重要性估计、质量剪枝与碰撞精炼从 LLM 原生词表中抽取变长 SID 以适配语义复杂度；并引入图感知软提示，将推荐转为 token 集合预测与 token 级打分，消除自回归解码。

- **[CogRec: Structure-Cognitive Fast-and-Slow Reasoning for Generative Recommendation](https://arxiv.org/abs/2607.24402)** — `📎 Adjacent` · 🏛️ `2026-07-27` · `arXiv:2607.24402` · _Chinese Academy of Sciences (CAS) · Beijing Normal University_
  <br>**问题与动机**：现有生成式推荐多将 SID 仅当作待记忆的目标标签序列，未能充分利用其自身的层级结构与同层语义关联来支撑显式的多步推荐推理。
  <br>**核心方法**：提出快慢结构推理框架 CogRec，在 SID 垂直层级上增补层内语义图，并以层内匹配、横向跳跃与探索构成 SID 路由操作将推理接地至 SID 拓扑；经多阶段有监督训练对齐 SID 后分支训练自然语言与路由推理。

- **[LaRec: Unleashing LLM-based Latent Reasoning for Generative Recommendation](https://arxiv.org/abs/2607.24617)** — `📎 Adjacent` · 🏛️ `2026-07-27` · `arXiv:2607.24617` · _Chinese Academy of Sciences (CAS) · Xiaohongshu_
  <br>**问题与动机**：潜空间推理虽避免了显式 CoT 的高延迟，但面临两大瓶颈：仅靠最终标签反馈导致多步潜推理缺乏细粒度监督，且确定性单路径难以探索用户多元兴趣偏好。
  <br>**核心方法**：提出 LaRec 框架：先通过潜空间预训练，利用步级对齐与过程方向对齐为隐藏推理步提供密集监督；再引入个性化强化微调，基于用户历史构建个性化高斯混合分布并随机采样推理起点，引导模型探索多条潜推理路径。

- **[OxygenREC-v2: Internalizing Discrimination into Generative Recommendation](https://arxiv.org/abs/2607.24255)** — `📎 Adjacent` · 🏛️ `2026-07-27` · `arXiv:2607.24255` · _JD.com_
  <br>**问题与动机**：生成式推荐融入点击、加购、下单等行为信号时面临两难：联合优化生成与判别目标难以权衡，而外接排序器作强化学习奖励又面临分布外打分与奖励失真风险。
  <br>**核心方法**：提出单骨干判别内化框架 OxygenREC-v2：预训练阶段以行为指令条件化目标行为生成；后训练阶段提出熵感知轨迹优化自蒸馏框架，将未来交互作为特权知识指导策略优化，无需额外判别器或奖励模型。

- **[Understanding Semantic IDs: From Item Representation to Item Selection in Generative Recommendation](https://arxiv.org/abs/2607.24995)** — `📎 Adjacent` · 🏛️ `2026-07-27` · `arXiv:2607.24995` · _UIUC_
  <br>**问题与动机**：生成式推荐将粗粒度组织、单品识别与候选剪枝三重职责压在 SID 上，但目前缺乏系统检验来厘清 SID 编码对局部邻域结构的破坏及其对束搜索候选筛选的影响。
  <br>**核心方法**：系统剖析从物品编码、SID 构造到自回归生成的全链路结构保真度与语义改写稳定性；针对细粒度结构丢失导致的束搜索误剪枝，提出免训练方法 ISD，在剪枝前用用户特定物品排序支撑 SID 前缀并重排最终结果。

- **[Escaping the Euclidean Void: Manifold-Informed Flow Matching for Sequential Recommendation](https://arxiv.org/abs/2607.23762)** — `📎 Adjacent` · 🏛️ `2026-07-26` · `arXiv:2607.23762` · _Jilin University · City University of Hong Kong (CityU)_
  <br>**问题与动机**：流匹配虽能沿连续空间的直线概率路径高效生成目标表征，但真实物品目录离散稀疏，直线欧氏路径常穿过缺乏有效物品语义支撑的“欧氏空洞”，导致生成偏移。
  <br>**核心方法**：提出流形引导矫正框架 MIRAGE，在不改变直线概率路径下，训练期以物品共现图作为语义流形代理，将插值路径状态对齐至局部锚点以重塑嵌入几何；推理时无需图结构即可实现准确的单步生成。

- **[Can Generative Recommendation Reach Cold Items? A Temporal Perspective on Semantic-ID Generation](https://arxiv.org/abs/2607.21101)** — `📎 Adjacent` · 🏛️ `2026-07-23` · `arXiv:2607.21101` · _Renmin University of China (RUC) · Alibaba Group_
  <br>**问题与动机**：现有 SID 生成式推荐评测多局限于封闭世界重组合，尚不明确在真实时间演化中面对含未见原子 token 或弱支撑路径的冷启动新物品时模型的实际可达边界。
  <br>**核心方法**：建立严格区分已见与未见目标的绝对时间演化评测协议，结合已见/未见命中分析、冷度分类法及真实前缀探针实验，在 token 级诊断 SID 模型的冷物品可达性，将生成过程解构为粗粒度分桶与细粒度路径精炼。

- **[Diffusion Language Model for Recommendation](https://arxiv.org/abs/2607.21519)** — `📎 Adjacent` · 🏛️ `2026-07-23` · `arXiv:2607.21519` · _Hong Kong Polytechnic University (PolyU) · Tencent_
  <br>**问题与动机**：基于 LLM 的自回归推荐过度强调严格时序而非偏好背后的结构性物品依赖，且单向前缀约束解码限制双向上下文利用，使早期预测误差不断累积且无法修正。
  <br>**核心方法**：提出推荐离散扩散语言模型 DLMRec：先以协同感知随机分词器将多跳协同信号编为离散 token；再通过课程式训练从物品级到 token 级渐进对齐去噪与偏好恢复；最后用稳定性感知投票聚合迭代预测结果。

- **[Not Only NTP: Extending Training Signal Coverage for Generative Recommendation](https://arxiv.org/abs/2607.12277)** — `📎 Adjacent` · 🏛️ `2026-07-14` · `arXiv:2607.12277` · _Meituan_
  <br>**问题与动机**：下一 token 预测（NTP）存在双重局限：时间局部性使其仅监督单步而忽视长程行为结构，空间局部性使多域序列中目标嵌入仅从紧邻状态获梯度而缺跨域通路。
  <br>**核心方法**：提出 NONTP 在训练期扩展两个无推理开销的辅助目标：时间对比学习（TCL）用 EMA 教师与 InfoNCE 对齐隐藏状态与未来多步轨迹；跨领域学习（TDL）对跨域隐藏状态均值池化后经共享头预测以开辟第二梯度通路。

- **[UniSGR: Unified Framework for Semantic ID Generation and Ranking](https://arxiv.org/abs/2607.04068)** — `📎 Adjacent` · 🏛️ `2026-07-05` · `arXiv:2607.04068` · _Alibaba Group_
  <br>**问题与动机**：生成式检索虽能打破传统多阶段级联架构限制，但现有方法在端到端生成过程中仍难以兼顾细粒度的多目标排序对齐与大规模束搜索推理效率。
  <br>**核心方法**：提出统一框架 UniSGR，经多场景预训练与场景对齐两阶段训练，联合优化价值感知并行多 token 预测与多目标排序，并以漏斗感知对比学习引导任务感知 token 桥接生成与排序；推理采用重组 KV 缓存的语义树注意力 STARK 加速。

- **[Memorization in LLM-Based Generative Recommendation: Observations, Implications, and Improved Training](https://arxiv.org/abs/2606.17276)** — `📎 Adjacent` · 🏛️ `2026-06-15` · `arXiv:2606.17276` · _KAIST · Sungkyunkwan University · Snap_
  <br>**问题与动机**：微调后的 LLM 生成式推荐虽被期望利用预训练知识泛化，但实际高度依赖“单跳记忆”直接复现训练集后继物品，导致其增益集中于记忆覆盖用户而难以泛化到长尾新路径。
  <br>**核心方法**：提出物品间关系引导训练策略 IIRG，在下一物品预测之外显式教导 LLM 突破单跳转移局限，同时捕获用户序列中多跳物品共现蕴含的协同关系与主题相似物品间的语义关系，增强非单跳覆盖用户的泛化预测。

- **[HoloRec: Holistic Encoding and Interleaved Reasoning for Generative Recommendation](https://arxiv.org/abs/2606.15331)** — `📎 Adjacent` · 🏛️ `2026-06-13` · `arXiv:2606.15331` · _Chinese Academy of Sciences (CAS) · Beijing Normal University · JD.com_
  <br>**问题与动机**：结合 CoT 的生成式推荐面临两难：扁平语义表征缺乏支撑多步推理的层级结构，而外部构建的 CoT 不仅标注成本高昂，且与生成目标本身相脱节。
  <br>**核心方法**：提出内生思维链框架 HoloRec，经整体重构损失优化的多粒度嵌套残差量化构建层级语义编码矩阵以统一表征与推理；支持快速多粒度对齐的非思考模式，以及在生成过程中动态交错输出 CoT 的思考模式，无需外部标注。

- **[ChronoID: Infusing Explicit Temporal Signals into Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2606.14260)** — `📎 Adjacent` · 🏛️ `2026-06-12` · `arXiv:2606.14260` · _University of Rochester · Meta · Mohamed bin Zayed University of Artificial Intelligence_
  <br>**问题与动机**：现有生成式推荐仅隐式利用序列顺序或会话划分体现时间，而 SID 学习本身完全时间无关，默认语义与意图静态不变，混淆了不同时间语境下的用户交互。
  <br>**核心方法**：提出时间感知 SID 学习框架 ChronoID 与显式时间生成推荐基准：先沿三个正交时间信号维度系统刻画时间注入设计空间并建立统一建模框架；再借助新构建的时间显式基准剖析时间注入方式、架构设计与增益来源。

- **[SSRLive: Live Streaming Recommendation with Dynamic Semantic ID](https://arxiv.org/abs/2606.06970)** — `📎 Adjacent` · 🏛️ `2026-06-05` · `arXiv:2606.06970` · _Alibaba Group_
  <br>**问题与动机**：直播推荐引入生成式范式面临两大挑战：静态 SID 无法反映实时变化的直播间内容，且传统生成管线缺失点赞、下单等用户-主播互动信号来刻画即时消费意图。
  <br>**核心方法**：提出融合生成与判别的直播推荐框架 SSRLive：生成模块通过编码器-解码器结合多模态信息实时产出静态与动态 SID 追踪直播内容变化；判别模块融合 SID、用户特征及用户-主播互动信号执行多任务精炼预测。

- **[OneReason Technical Report](https://arxiv.org/abs/2606.06260)** — `📎 Adjacent` · 🏛️ `2026-06-04` · `arXiv:2606.06260`
  <br>**问题与动机**：工业生成式推荐难以激活推理能力，症结在于模型既缺乏将离散物品 token 接地到语言语义的“感知”力，也缺乏将行为序列重组为连贯兴趣的“认知”力。
  <br>**核心方法**：提出 OneReason 三阶段训练方案：预训练阶段强化离散物品 token 的语言语义感知接地；有监督微调阶段设计三层级认知增强 CoT 格式训练结构化兴趣推演；强化学习阶段采用“先专精后统一”策略提升思考模式收益。

- **[Learning What to Transfer: Reasoning-Guided Multimodal Representation Learning for Cross-Domain Recommendation](https://arxiv.org/abs/2606.04448)** — `📎 Adjacent` · 🏛️ `2026-06-03` · `arXiv:2606.04448` · _Kuaishou_
  <br>**问题与动机**：跨域推荐中观测到的跨域物品关联未必代表真正可迁移的兴趣（即“可迁移性歧义”），若直接对所有跨域关联做均匀对齐，会污染共享表征并引发负迁移。
  <br>**核心方法**：提出 RGCD-Rep：先用冻结 MLLM 结合行为证据推理物品对的可迁移性并蒸馏为学生模型的物品级监督；再经共享编码器与软路由分离可迁移与域特有残差表征，仅在可迁移空间施加对比对齐并支持离线表征生成。

- **[Time-aware Diffusion based on Preference Disentanglement for Generative Recommendation](https://arxiv.org/abs/2606.01670)** — `📎 Adjacent` · 🏛️ `2026-06-01` · `arXiv:2606.01670` · _Central South University · National Supercomputer Center in Tianjin · Renmin University of China (RUC) (+1)_
  <br>**问题与动机**：现有基于扩散模型的生成式推荐对所有历史交互物品施加统一的扩散加噪过程，忽略了用户偏好随时间动态演化的非平稳特性，难以区分稳定偏好与瞬时意图。
  <br>**核心方法**：提出时间感知扩散生成式推荐框架 TDPM，先将用户偏好解耦为长期稳定偏好与近期焦点事件触发的短期偏好，再利用两者分别调控扩散模型在离散 Semantic ID 上的全局与局部噪声调度表，在保留长期画像的同时精准重构用户的瞬时意图。

- **[SynGR: Unleashing the Potential of Cross-Modal Synergy for Generative Recommendation](https://arxiv.org/abs/2605.18920)** — `📎 Adjacent` · 🏛️ `2026-05-18` · `arXiv:2605.18920` · _Beihang University_
  <br>**问题与动机**：现有的多模态生成式推荐大多依赖以特征对齐为核心的融合方式，忽视了单模态无法独立推断的跨模态协同信息，导致模型停留在表层特征匹配而难以捕捉物品的涌现语义。
  <br>**核心方法**：提出跨模态协同生成式推荐框架 SynGR，通过约束生成过程中对单一主导模态的过度依赖，显式鼓励模型挖掘并利用跨模态间的互补依赖关系，从而在 Semantic ID 序列生成中捕捉超越共享或单模态信号的深层物品协同语义。

- **[RAGR: Review-Augmented Generative Recommendation](https://arxiv.org/abs/2605.17267)** — `📎 Adjacent` · 🏛️ `2026-05-17` · `arXiv:2605.17267` · _City University of Hong Kong (CityU) · Dalian University of Technology · Huawei_
  <br>**问题与动机**：现有基于 Semantic ID 的生成式推荐沿用纯物品序列假设，仅将揭示决策动因的用户评论作为辅助边信息，难以在自回归生成中直接刻画行为背后的潜在评价因素。
  <br>**核心方法**：提出评论增强生成式推荐框架 RAGR，将物品与评论的 Semantic ID 按时间交错拼接为混合行为-语义序列，使评论词元直接参与自回归预测；同时设计基于 DPO 的以物品为中心的任务生成对齐策略，引导模型在预测位置优先生成物品词元而非评论词元。

- **[Asymmetric Generative Recommendation via Kronecker Residual Bridge and Multi-Faceted Hierarchical Quantization](https://arxiv.org/abs/2605.14512)** — `📎 Adjacent` · 🏛️ `2026-05-14` · `arXiv:2605.14512` · _Tsinghua University · Tencent_
  <br>**问题与动机**：传统生成式推荐将离散 Semantic ID 对称用作输入与目标，引发输入端语义损失与热门倾斜、输出端离散监督精度受限的双重信息瓶颈。
  <br>**核心方法**：提出非对称框架 AsymRec 解耦输入与输出表征：输入端通过克罗内克残差桥（KRB）将连续嵌入投影至隐空间以保留语义并提升长尾泛化；输出端利用多面分层量化（MHQ）结合多视角量化与语义正则构造高容量结构化目标，防止维度坍缩。

- **[MLPs are Efficient Distilled Generative Recommenders](https://arxiv.org/abs/2605.12617)** — `📎 Adjacent` · 🏛️ `2026-05-12` · `arXiv:2605.12617` · _UC San Diego (UCSD) · Snap_
  <br>**问题与动机**：基于 Semantic ID 的生成式推荐受限于束搜索自回归解码的高延迟；鉴于 SID 的分层特性使首词元后预测难度锐减，重型 Transformer 解码器的重复注意力计算存在严重冗余。
  <br>**核心方法**：提出轻量级蒸馏框架 SID-MLP，用单步全局用户上下文聚合替代自回归注意力解码，将重型教师模型蒸馏为位置特定的 MLP 预测头以保留前缀依赖并消除解码开销；进一步提出 SID-MLP++ 替换编码器端，在推理速度与精度间提供更优权衡。

- **[TwiSTAR:Think Fast, Think Slow, Then Act,Generative Recommendation with Adaptive Reasoning](https://arxiv.org/abs/2605.11553)** — `📎 Adjacent` · 🏛️ `2026-05-12` · `arXiv:2605.11553` · _Tsinghua University_
  <br>**问题与动机**：现有 Semantic ID 生成式推荐对所有用户采用固定推理模式，导致直接生成的快模型难以应对复杂样本，而全局启用慢思考推理又造成高延迟与算力浪费。
  <br>**核心方法**：提出“快慢思考结合”的自适应推理框架 TwiSTAR，为 LLM 配备快速 Semantic ID 检索器、轻量级候选排序器与融合协同常识解释的慢推理模型三类工具，并通过监督热身与智能体强化学习训练规划器，按用户序列动态分配最优推理工具。

- **[LASAR: Latent Adaptive Semantic Aligned Reasoning for Generative Recommendation](https://arxiv.org/abs/2605.10207)** — `📎 Adjacent` · 🏛️ `2026-05-11` · `arXiv:2605.10207` · _Beihang University · Baidu_
  <br>**问题与动机**：推荐场景难以承受显式生成 CoT 的高延迟，但直接采用连续隐空间推理面临无先验 Semantic ID 联合优化难、隐状态表征漂移及固定推理深度次优的三大挑战。
  <br>**核心方法**：提出“先 SFT 后 RL”的潜空间自适应推理框架 LASAR：SFT 阶段先锚定 Semantic ID 语义再引入隐推理，并通过双向 KL 散度将隐状态轨迹与 CoT 文本隐层锚点对齐；RL 阶段结合终端 KL 约束下的 GRPO 与策略头控制每样本动态推理步数。

- **[Expressiveness Limits of Autoregressive Semantic ID Generation in Generative Recommendation](https://arxiv.org/abs/2605.06331)** — `📎 Adjacent` · 🏛️ `2026-05-07` · `arXiv:2605.06331` · _UC San Diego (UCSD) · Snap_
  <br>**问题与动机**：自回归生成 Semantic ID 相当于遍历单一解码树，树中位置相近的物品易被赋予相似概率，这种结构性概率耦合削弱了模型刻画细粒度个性化协同偏好的表达能力。
  <br>**核心方法**：为突破单树结构的表达局限，提出 Latte 方法，在每个 Semantic ID 序列前注入一个潜词元，将原本单一的解码树重塑为多个以潜词元为条件的解码树；借此构建物品间不同树距的多元生成路径，有效松弛了树结构诱发的概率耦合。

- **[UniVA: Unified Value Alignment for Generative Recommendation in Online Advertising at Tencent](https://arxiv.org/abs/2605.05803)** — `📎 Adjacent` · 🏛️ `2026-05-07` · `arXiv:2605.05803` · _Wuhan University · Tencent · Peking University (PKU)_
  <br>**问题与动机**：广告生成式推荐需兼顾用户相关性与商业价值，但高生成概率不代表高广告效用，易导致高价值广告在 Semantic ID 空间区分度弱、解码被剪枝或被无效路径挤占束搜索容量。
  <br>**核心方法**：提出统一价值对齐框架 UniVA，贯穿全链路对齐商业价值：在词元化阶段将商业属性与出价注入商业 Semantic ID 构建；在解码阶段通过“生成即排序”解码器融合生成得分与词元级价值预估；在服务阶段依托个性化前缀树将搜索严格约束在有效广告路径内。

- **[TriAlignGR: Triangular Multitask Alignment with Multimodal Deep Interest Mining for Generative Recommendation](https://arxiv.org/abs/2605.05249)** — `📎 Adjacent` · 🏛️ `2026-05-05` · `arXiv:2605.05249` · _Southeast University · Tsinghua University · Shenzhen University (+3)_
  <br>**问题与动机**：现有 Semantic ID 流程面临内容退化与语义不透明痛点：级联量化易丢失视觉与深层兴趣语义，且模型自回归生成 SID 时不理解其底层含义，导致幻觉与泛化受限。
  <br>**核心方法**：提出 TriAlignGR 框架：通过跨模态语义对齐将图文特征编入 Semantic ID；借助 LLM 思维链挖掘潜在用户兴趣以丰富离散化前语义；并在单一自回归损失下联合训练包括视觉描述至 SID 和标题映射在内的八项任务，形成 SID-文本-图像语义闭环。

- **[Position-Aware Drafting for Inference Acceleration in LLM-Based Generative List-Wise Recommendation](https://arxiv.org/abs/2604.27747)** — `📎 Adjacent` · 🏛️ `2026-04-30` · `arXiv:2604.27747` · _USTC_
  <br>**问题与动机**：投机解码可加速 LLM 生成式列表推荐，但现有草稿模型均等对待所有词元，忽略了同一物品内部 Semantic ID 槽位的语义差异及不确定性随投机深度加剧的特性，制约了加速潜力。
  <br>**核心方法**：提出轻量级位置感知草稿模块 PAD-Rec，在投机解码的草稿模型中同时注入标识物品内槽位的物品位置嵌入与刻画投机深度的步位置嵌入，并分别通过可学习系数与上下文门控机制将其与基础特征融合，从而提升多词元物品草稿的命中率与解码速度。

- **[Modeling Behavioral Intensity and Transitions for Generative Recommendation](https://arxiv.org/abs/2604.24472)** — `📎 Adjacent` · 🏛️ `2026-04-27` · `arXiv:2604.24472` · _Fudan University · Ant Group_
  <br>**问题与动机**：现有生成式多行为推荐常将行为类型作为普通特征输入统一注意力机制，因均等激活历史依赖而无法区分探索与转化等行为强度差异，也难以显式刻画行为间的转移模式。
  <br>**核心方法**：提出多行为生成式推荐框架 BITRec，通过选择性依赖激活实现结构化行为建模：利用层次化行为聚合（HBA）分离探索与承诺两条通路以显式区分行为强度，并引入转移关系编码（TRE），借助可学习的显式关系矩阵刻画多行为间的转化结构。

- **[ReRec: Reasoning-Augmented LLM-based Recommendation Assistant via Reinforcement Fine-tuning](https://arxiv.org/abs/2604.07851)** — `📎 Adjacent` · 🏛️ `2026-04-09` · `arXiv:2604.07851`
  <br>**问题与动机**：基于 LLM 的智能推荐助手在应对复杂多约束查询时，往往受限于多步推理能力不足以及推荐任务细粒度对齐信号的缺失，难以在增强复杂推荐推理的同时不损害通用指令遵循能力。
  <br>**核心方法**：提出强化微调框架 ReRec，包含三大核心模块：通过双图增强奖励塑形融合排序指标与查询及偏好对齐得分以提供细粒度反馈；利用推理感知优势估计将输出拆分为推理片段并惩罚错误步骤；借助在线课程调度器按查询难度动态编排训练进度以确保稳定收敛。

- **[Cold-Starts in Generative Recommendation: A Reproducibility Study](https://arxiv.org/abs/2603.29845)** — `📎 Adjacent` · 🏛️ `2026-03-31` · `arXiv:2603.29845` · _Shandong University · Leiden University · Baidu (+1)_
  <br>**问题与动机**：生成式推荐常被认为能借语义信息缓解新用户与新物品冷启动，但现有研究少将其设为首要评测场景，且常耦合变动模型规模、标识符设计与训练策略，导致性能收益难以归因。
  <br>**核心方法**：构建一套统一的用户冷启动与物品冷启动评测协议，对基于预训练语言模型的生成式推荐开展系统性复现与控制变量分析，在隔离模型规模、物品标识符设计及训练策略等关键变量的前提下，厘清各组件在稀疏或无交互场景下对冷启动泛化能力的真实贡献。

- **[How Well Does Generative Recommendation Generalize?](https://arxiv.org/abs/2603.19809)** — `📎 Adjacent` · 🏛️ `2026-03-20` · `arXiv:2603.19809`
  <br>**问题与动机**：生成式推荐常被认为比传统物品 ID 模型更具泛化优势，但现有研究仅关注整体指标对比，缺乏在机制层面区分与验证“模式记忆”和“组合泛化”的系统分析框架。
  <br>**核心方法**：将测试样本按所需能力拆分为“记忆型”与“泛化型”两类，并从物品级下沉至 token 级揭示生成式推荐将物品泛化转化为 token 记忆的内在机理；基于两者的互补性，进一步提出记忆感知指示器，在单样本粒度上自适应融合生成式与 ID 模型。

- **[GEMs: Breaking the Long-Sequence Barrier in Generative Recommendation with a Multi-Stream Decoder](https://arxiv.org/abs/2602.13631)** — `📎 Adjacent` · 🏛️ `2026-02-14` · `arXiv:2602.13631` · _Kuaishou_
  <br>**问题与动机**：生成式推荐处理超长用户行为序列时受限于高昂计算开销，难以突破序列长度截断以捕捉终身兴趣；同时注意力机制固有的“近因偏差”会进一步削弱模型对长期历史偏好的学习。
  <br>**核心方法**：提出多流解码框架 GEMs，将用户序列按时间跨度拆分为近期、中期与终身三路行为流：近期流用单阶段实时提取器捕捉即时动态，中期流借轻量索引器平衡交叉注意力开销，终身流通过离线-在线两阶段压缩提炼长程偏好，最终经无参融合整合为全局兴趣表征。

- **[QARM V2: Quantitative Alignment Multi-Modal Recommendation for Reasoning User Sequence Modeling](https://arxiv.org/abs/2602.08559)** — `📎 Adjacent` · 🏛️ `2026-02-09` · `arXiv:2602.08559` · _Kuaishou_
  <br>**问题与动机**：传统推荐检索排序单元依赖 ID 嵌入，存在信息密度低与泛化弱的局限；而直接复用 LLM 语义表征又面临与业务目标脱节、且无法随下游任务端到端联合更新的困境。
  <br>**核心方法**：提出面向推理式用户序列建模的统一框架 QARM V2，将大模型的多模态与语义理解能力通过量化对齐机制衔接推荐业务需求，解决语义表征与业务目标失配及无法随下游任务端到端协同学习的难题。

- **[RankGR: Rank-Enhanced Generative Retrieval with Listwise Direct Preference Optimization in Recommendation](https://arxiv.org/abs/2602.08575)** — `📎 Adjacent` · 🏛️ `2026-02-09` · `arXiv:2602.08575` · _Zhejiang University (ZJU) · Alibaba Group_
  <br>**问题与动机**：现有生成式召回多依赖 next-token 预测，仅以单一交互物品为目标，既难以刻画用户偏好的层次化偏序结构，又忽视了解码标识符与用户行为序列间的深度交互。
  <br>**核心方法**：提出 RankGR 统一框架，将检索拆分为协同优化的两阶段：初筛阶段将列表级 DPO 引入生成式召回，以建模跨候选的层次偏好与偏序关系；精排阶段则借助轻量打分模块促使生成出的 Top 候选与输入行为序列进行深度交互，从而实现兼顾效率与精度的联合优化。

- **[Multimodal Generative Recommendation for Fusing Semantic and Collaborative Signals](https://arxiv.org/abs/2602.03713)** — `📎 Adjacent` · 🏛️ `2026-02-03` · `arXiv:2602.03713` · _ETH Zurich · Meta_
  <br>**问题与动机**：生成式推荐虽能通过离散语义码避免存储海量物品嵌入的内存开销，但在大规模物品库场景下仍难以超越传统序列推荐模型，核心瓶颈在于跨模态语义表达不足以及协同过滤信号的缺失。
  <br>**核心方法**：提出多模态语义与协同融合生成式推荐器 MSCGRec：引入基于 DINO 的图像自监督量化以整合多模态语义，并将序列模型提取的协同特征作为独立模态与语义信号融合；同时在训练中采用受限序列学习，将输出空间约束至合法 token 集合以应对大规模物品库。

- **[OneMall: One Architecture, More Scenarios -- End-to-End Generative Recommender Family at Kuaishou E-Commerce](https://arxiv.org/abs/2601.21770)** — `📎 Adjacent` · 🏛️ `2026-01-29` · `arXiv:2601.21770`
  <br>**问题与动机**：工业电商平台常同时包含商品卡、短视频与直播等多类差异化分发场景，传统碎片化级联架构难以在多场景间统一建模并实现检索与排序的端到端联动优化。
  <br>**核心方法**：提出端到端生成式推荐框架 OneMall 以统一商品卡、短视频与直播等多电商场景：先构建兼顾语义与业务关联的跨场景分词器；再以集成长序压缩、多行为交叉注意力与稀疏 MoE 的 Transformer 主干进行自回归生成；最后以精排模型作为奖励信号，通过 RL 端到端闭环优化召回策略。

- **[UniGRec: Unified Generative Recommendation with Soft Identifiers for End-to-End Optimization](https://arxiv.org/abs/2601.17438)** — `📎 Adjacent` · 🏛️ `2026-01-24` · `arXiv:2601.17438` · _USTC · National University of Singapore (NUS) · CUHK_
  <br>**问题与动机**：现有生成式推荐多将分词器与推荐器解耦或异步交替训练，难以实现目标对齐；而直接引入可微软标识符联合训练，又会引发软硬切换失配、码字坍缩与协同信号衰减等新问题。
  <br>**核心方法**：提出端到端联合框架 UniGRec，利用可微软标识符将分词器与推荐器统一于推荐目标下训练：通过退火推理对齐平滑弥合软训练与硬推理差异，利用码字均匀性正则防止码本坍缩，并设计双路协同蒸馏从轻量教师模型同步向两端注入协同过滤先验。

- **[PRISM: Purified Representation and Integrated Semantic Modeling for Generative Sequential Recommendation](https://arxiv.org/abs/2601.16556)** — `📎 Adjacent` · 🏛️ `2026-01-23` · `arXiv:2601.16556` · _Jilin University · City University of Hong Kong (CityU)_
  <br>**问题与动机**：生成式序列推荐面临量化不纯与生成信息损失双重困境：码本易受交互噪声与坍缩影响而生成模糊 Semantic ID，且仅靠离散码元预测会丢失细粒度语义并忽视物品层级逻辑。
  <br>**核心方法**：提出 PRISM 框架，在编码端设计净化语义量化器，结合自适应协同去噪与层次语义锚定构建纯净稳定的离散码本；在生成端提出集成语义推荐器，通过动态语义融合机制回补细粒度连续语义，并借助语义结构对齐目标约束生成路径的层级逻辑一致性。

- **[When Text-as-Vision Meets Semantic IDs in Generative Recommendation: An Empirical Study](https://arxiv.org/abs/2601.14697)** — `📎 Adjacent` · 🏛️ `2026-01-21` · `arXiv:2601.14697` · _University of Queensland (UQ) · City University of Hong Kong (CityU) · Griffith University_
  <br>**问题与动机**：生成式推荐常用自然语言文本编码器构造 Semantic ID，但商品描述富含数值、单位与缩写，常规分词易致符号碎片化与属性失真；在多模态下图文表征的几何错位也令融合不够稳定。
  <br>**核心方法**：提出“文本视觉化”表征新思路并开展系统实证研究：将商品属性文本渲染为图像，改用基于视觉的 OCR 模型提取统一视觉语义特征用于构建 Semantic ID；分析框架从单模态符号保真度、多模态同构空间融合稳定性以及极端空间分辨率压缩下的鲁棒性三个维度展开系统评估。

- **[FusID: Modality-Fused Semantic IDs for Generative Music Recommendation](https://arxiv.org/abs/2601.08764)** — `📎 Adjacent` · 🏛️ `2026-01-13` · `arXiv:2601.08764` · _UC San Diego (UCSD)_
  <br>**问题与动机**：现有基于 Semantic ID 的生成式音乐推荐通常对各模态独立分词编码，既产生大量跨模态特征冗余而降低效率，又因割裂模态间交互导致歌曲语义表征残缺及 ID 冲突。
  <br>**核心方法**：提出模态融合语义标识框架 FusID：首先联合编码多模态信息学习统一表征以捕捉跨模态交互；随后利用表征学习拉近高频共现歌曲嵌入的距离，同时抑制冗余并保持个体区分度；最后通过乘积量化将融合后的连续表征离散化为互不冲突的唯一码元序列。

- **[Unleashing the Native Recommendation Potential: LLM-Based Generative Recommendation via Structured Term Identifiers](https://arxiv.org/abs/2601.06798)** — `📎 Adjacent` · 🏛️ `2026-01-11` · `arXiv:2601.06798`
  <br>**问题与动机**：基于 LLM 的生成式推荐面临物品标识两难：直接生成自然语言标题易因输出空间过大引发幻觉，而引入离散 Semantic ID 又与 LLM 原生词表存在语义鸿沟，需付出高昂的扩词与对齐训练代价。
  <br>**核心方法**：提出以标准化关键词序列 Term ID 为核心的 GRLM 框架：先由上下文感知生成模块将元数据规整为原生词表内的结构化术语标识；再通过整合指令微调同步完成术语内化与序列推荐；最后利用弹性标识符落地机制将生成术语稳健映射至目标物品。

- **[RelayGR: Scaling Long-Sequence Generative Recommendation via Cross-Stage Relay-Race Inference](https://arxiv.org/abs/2601.01712)** — `📎 Adjacent` · 🏛️ `2026-01-05` · `arXiv:2601.01712` · _Huawei_
  <br>**问题与动机**：严苛的在线 P99 尾延迟限制了生成式排序模型可处理的用户行为序列长度；而若跨阶段预计算与候选无关的用户前缀 KV 缓存，又面临实例路由失配、HBM 显存受限及高并发过载的系统难题。
  <br>**核心方法**：提出显存内接力推理系统 RelayGR：通过序列感知触发器在资源预算内筛选长序请求提前预推理前缀；借助亲和性路由器将缓存生成与精排消费共置同一节点，使 KV 缓存驻留 HBM 零拷贝复用；并利用本地 DRAM 扩展层承接跨请求短期缓存复用。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（32 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[More Than a Score: Reinforcement Learning with Verbalized Feedback for Generative Recommendation](https://arxiv.org/abs/2611.22410)** — `🤖 Core-Agent` · 🏛️ `2026-11-17` · `arXiv:2611.22410` · _Tencent · National University of Singapore (NUS) · CUHK_
  <br>**问题与动机**：现有将强化学习引入生成式推荐的工作多依赖标量奖励隐式引导探索，单一数值无法说明候选物品在哪些方面违背用户偏好，也无法指导模型如何针对性修正下一候选。
  <br>**核心方法**：提出语言化反馈强化学习框架 VerRec：训练时引入 User Simulator，结合用户历史偏好与候选物品画像生成指明冲突点的文本反馈，策略模型据此生成精炼候选，再将原始与精炼候选组成扩展组以 GRPO 联合优化；推理阶段移除模拟器，不增加额外交互开销。

- **[Self-Distilled Reinforcement Learning for Co-Evolving Agentic Recommender Systems](https://arxiv.org/abs/2604.10029)** — `🤖 Core-Agent` · 🏛️ `2026-04-11` · `arXiv:2604.10029`
  <br>**问题与动机**：现有智能体推荐系统多将交互经验存为外部文本记忆，无法把决策能力内化进模型参数；而常规强化学习方法既未利用推荐与用户智能体间的内生双向交互监督，又将多轮过程简化为稀疏的终局奖励。
  <br>**核心方法**：提出协同演化的自蒸馏强化学习框架 CoARS：一方面设计交互奖励机制，从同一条多轮交互轨迹中同时为推荐智能体与用户智能体提取耦合的任务级监督信号；另一方面提出自蒸馏信用分配方法，在师生条件约束下将历史轨迹转化为细粒度的词元级信用信号，驱动双智能体参数共同进化。

- **[Retrieval Augmented Conversational Recommendation with Reinforcement Learning](https://arxiv.org/abs/2604.04457)** — `🤖 Core-Agent` · 🏛️ `2026-04-06` · `arXiv:2604.04457` · _UIUC · Google / DeepMind · UC San Diego (UCSD)_
  <br>**问题与动机**：现有基于 LLM 的对话推荐方法过度依赖预训练参数知识，缺乏面向新物品的外部检索机制与统一语料支撑，且传统两阶段检索与生成模块间存在目标错位，易引发事实幻觉与意图理解偏差。
  <br>**核心方法**：提出融合强化学习的检索增强对话推荐框架 RAR：先构建含丰富元数据的大规模电影语料库作为统一知识底座，推理时由检索器依据用户历史召回候选并交由 LLM 结合对话上下文与元数据精炼推荐；同时利用强化学习将 LLM 反馈与排序指标回传以迭代更新检索器，弥合检索与生成阶段的不一致。

- **[MARS Technical Report](https://arxiv.org/abs/2611.24006)** — `🤖 Core-Agent` · `2026-11-18` · `arXiv:2611.24006`
  <br>**问题与动机**：工业级多阶段级联推荐在各环节均已深度个性化，但决定通道激活、召回配额、模型选择与分数融合的整条流水线编排策略仍依赖人工调参，对所有用户一视同仁。
  <br>**核心方法**：提出面向全链路编排的近线智能体系统 MARS，利用微调的小参数 LLM 在受限动作空间中异步生成七维用户级流水线配置，经格式校验、缓存与兜底保护后供在线级联无等待读取；策略训练分为三阶段：置信度感知的监督微调蒸馏教师经验、结合动作掩码与后验加权的格式锚定偏好优化，以及依托离线沙盒与冻结奖励模型的 GRPO 强化学习。

- **[Learning Complementary Agent Groups via Task Hypergraphs for Next-POI Recommendation with Missing Modalities](https://arxiv.org/abs/2610.25801)** — `🤖 Core-Agent` · `2026-10-19` · `arXiv:2610.25801` · _Swinburne University of Technology · Australian Catholic University · University of Tennessee at Knoxville (+2)_
  <br>**问题与动机**：下一兴趣点（POI）推荐常面临文本与图像模态缺失的问题，现有基于 LLM 智能体的方案难以针对每次请求中残缺不一的可用证据，动态挑选并组合能够优势互补的协作智能体团队。
  <br>**核心方法**：提出基于任务超图的互补智能体组学习框架 CATH，将不同角色的智能体建模为超图节点，以超边连接选中的智能体小组并记录分析目标与目标 POI；选择策略结合请求、子任务与已选成员动态组队，执行中成员共享候选关联结论并更新状态与记忆，最后由共享排序头将候选状态转化为对基础排序的修正项，并结合计算代价进行策略优化。

- **[Creator Incentives in Recommender Systems: A Cooperative Game-Theoretic Approach for Stable and Fair Collaboration in Multi-Agent Bandits](https://arxiv.org/abs/2604.08643)** — `🤖 Core-Agent` · `2026-04-09` · `arXiv:2604.08643` · _Indian Institute of Technology Bombay · NYU · Courant Institute School of Mathematics, Computing, and Data Science_
  <br>**问题与动机**：推荐平台中用户对单一创作者的反馈会影响系统学习进而改变其他创作者的曝光机会，如何在这种多智能体交互外溢下设计兼具联盟稳定性与分配公平性的激励机制仍是难题。
  <br>**核心方法**：将创作者协作建模为可转移效用的多智能体线性 Bandit 合作博弈，以成员累积遗憾负和定义联盟价值；理论刻画同质与异质智能体下博弈核与 Shapley 值的稳定公平边界，并提出一种在异质场景下兼顾核心稳定与公理公平的遗憾分配规则。

- **[Lim-PO: Replacing Reinforcement Learning with Fine-Tuning for Generative Recommendation](https://arxiv.org/abs/2612.19841)** — `📎 Adjacent` · 🏛️ `2026-12-12` · `arXiv:2612.19841` · _Fudan University_
  <br>**问题与动机**：在端到端生成式推荐的强化学习对齐阶段，较低的信噪比与稀疏奖励严重限制了算法收益，而传统改进思路往往依赖更复杂的强化学习算法或额外引入排序模型提供监督。
  <br>**核心方法**：提出轻量级后训练方法族 Lim-PO，通过理论证明揭示在无显式思考过程的生成式推荐中，包括 GRPO 在内的多种强化学习算法均可被加权监督微调完全等价复现；该方法仅依据非零奖励轨迹的概率函数计算样本权重，从而以极低训练开销替代强化学习完成偏好对齐。

- **[Learning Semantic and Co-engagement Aware Embedding for Item-to-Item Recommendation](https://arxiv.org/abs/2612.10396)** — `📎 Adjacent` · 🏛️ `2026-12-07` · `arXiv:2612.10396` · _Meta_
  <br>**问题与动机**：物品到物品（I2I）推荐要求物品表征不仅理解内容语义，还必须刻画用户行为中的协同共现关系，使内容不同但常吸引相似用户互动的物品在嵌入空间中彼此靠近。
  <br>**核心方法**：基于 MLLM 设计双任务 I2I 表征学习框架：主任务通过批内对比学习从正样本对中学习物品嵌入；辅助任务让模型联合语义与其他信号推理物品对的共互动强度，并借助教师 MLLM 蒸馏或强化学习对齐真实交互模式，从而将语义与协同行为结构同步注入物品嵌入。

- **[Exploration of Reinforcement Learning in Generative Recommendation Models](https://arxiv.org/abs/2611.19742)** — `📎 Adjacent` · 🏛️ `2026-11-15` · `arXiv:2611.19742` · _USTC · Kuaishou_
  <br>**问题与动机**：将 GRPO 等基于比率的强化学习目标直接用于自回归生成式推荐易引发训练失稳：裁剪代理损失制造梯度死区造成样本浪费，负优势更新随重要性比率增长而无界，且比率控制忽略策略绝对置信度导致高置信样本梯度难消退。
  <br>**核心方法**：从统一对数几率梯度视角剖析上述缺陷后，提出梯度有界策略优化（GBPO）：采用停止梯度归一化设计，使更新在全样本上保持梯度活跃、对正负优势实现符号对称有界约束，并显式按当前策略概率进行置信度加权，保证策略趋于确定时梯度平滑归零。

- **[What Gets Hacked in a Collaborative Reward for LLM Recommenders: The Part That Does Not Depend on the User](https://arxiv.org/abs/2611.07588)** — `📎 Adjacent` · 🏛️ `2026-11-05` · `arXiv:2611.07588` · _UC San Diego (UCSD) · Google / DeepMind · University of Virginia (+2)_
  <br>**问题与动机**：在基于强化学习训练 LLM 推荐器时，引入协同过滤（CF）打分作为分级个性化奖励虽符合直觉，却会诱发严重的曝光塌缩：即使原 CF 模型输出多样，优化后的 LLM 仍会将推荐高度集中于少数物品。
  <br>**核心方法**：将 CF 奖励分解为跨用户历史均值（物品均值分量）与当前用户偏离（残差分量），经控制干预定位出与用户无关的物品均值分量是曝光塌缩主因；据此提出逐物品中心化（减去估计物品均值）与逐物品标准化（再按估计标准差缩放残差）两种奖励校正方案恢复曝光均衡。

- **[Multi-Teacher Reasoning Distillation for LLM Recommendation with Self-Exploration](https://arxiv.org/abs/2611.02457)** — `📎 Adjacent` · 🏛️ `2026-11-02` · `arXiv:2611.02457` · _Hong Kong Polytechnic University (PolyU) · Nanyang Technological University (NTU)_
  <br>**问题与动机**：将推理能力从大模型蒸馏至轻量级推荐系统时，现有方法多局限于单一固定教师，不仅受制于单教师的能力上限，且不加区分地蒸馏全部推理轨迹，未能甄别各类推理过程对下游推荐排序的实际效用。
  <br>**核心方法**：提出多教师效用引导选择与自探索框架 MUSE：汇聚多教师 LLM 构建多样推理池并借学生自探索持续拓展策略；随后设计基于全目录真实物品排位提升的效用评估器 RGUA 筛出最有与最无益处的推理轨迹对，结合双层对比学习协同优化推理生成与编码器对关键证据的利用。

- **[Search-Aware On-Policy Self-Distillation with Sibling Alignment for Generative Recommendation](https://arxiv.org/abs/2611.01568)** — `📎 Adjacent` · 🏛️ `2026-11-01` · `arXiv:2611.01568` · _Kuaishou · University of Amsterdam (UvA) · HUST_
  <br>**问题与动机**：在策自蒸馏（OPSD）忽视了束搜索的前缀竞争机制：不同访问状态的重要性随训练动态逼近剪枝边界而分化；同时传统分布匹配将目标置信度与竞争续写偏好耦合，在自教师高度确信目标时削弱了兄弟分支间的关系监督。
  <br>**核心方法**：提出搜索感知在策自蒸馏框架 SA-OPSD：借助演化边界采样综合评估当前剪枝边界邻近度与初始保留裕度降幅，在受控蒸馏预算下聚焦搜索关键状态；同时设计置信度解耦分支蒸馏，将目标概率校准与兄弟节点偏好关系分离，更完整地保留教师在竞争分支上的序关系。

- **[From Interests to Semantic IDs: Retrieval-Grounded Credit Assignment for Generative Recommendation](https://arxiv.org/abs/2609.29983)** — `📎 Adjacent` · 🏛️ `2026-09-24` · `arXiv:2609.29983` · _Emory University · Microsoft · Cornell University_
  <br>**问题与动机**：基于 GRPO 与最终 Semantic ID 精确匹配奖励训练推理推荐器时，大物品库下奖励极其稀疏，全未命中时梯度为零，且命中同一 ID 的不同推理轨迹共享相同优势值，导致奖惩无法精准归因至具体推理假设。
  <br>**核心方法**：提出基于检索归因的信用分配机制：将推理轨迹结构化为历史摘要、多条兴趣假设与最终 Semantic ID，并用冻结检索器把每条假设作为查询在物品库中独立检索验证；根据单条假设的 Top-K 命中情况在片段级分配局部检索优势（且不更新 ID 片段），使相同最终结果的不同轨迹获得差异化更新。

- **[Scaling Articulated Rationales for MLLM-based Recommendation](https://arxiv.org/abs/2609.17639)** — `📎 Adjacent` · 🏛️ `2026-09-15` · `arXiv:2609.17639`
  <br>**问题与动机**：用户显式表达的推荐正负向理由蕴含细粒度偏好依据，但这类反馈在工业平台上覆盖极其稀疏，如何将稀疏的人类理由规模化转化为全量生态可用的多模态排序信号是关键痛点。
  <br>**核心方法**：提出工业级理由扩展框架 SARA：其数据引擎将问卷反馈提炼为高质量偏好数据，通过监督微调与质量精炼 DPO 对齐多模态大模型 SARA-7B，将正负向理由生成从少量覆盖作者扩展至全量作者空间；随后 SARA-Ranker 将生成理由转化为交互与负反馈历史特征注入生产排序模型。

- **[UniRec: Cross-stage Multi-Task Fusion with Preference Optimization for Cascaded Recommender Systems](https://arxiv.org/abs/2609.11052)** — `📎 Adjacent` · 🏛️ `2026-09-10` · `arXiv:2609.11052` · _Kuaishou_
  <br>**问题与动机**：工业级联推荐系统的各阶段具有不同候选空间与延迟约束，现有跨阶段协同多仅向打分模型传递监督信号，而各阶段多任务融合（MTF）模块仍各自独立优化，易造成跨阶段偏好不一致。
  <br>**核心方法**：提出跨阶段融合框架 UniRec：采用部分共享嵌入与阶段专属融合函数的耦合双智能体联合优化粗排与精排融合模块；并引入双轴偏好优化整合阶段内偏好与下游向上游的迁移，同时缓解奖励分布漂移并降低成对学习开销。

- **[SelfDR: Self-Distillation from Reasoning for LLM-Based Recommendation](https://arxiv.org/abs/2609.03313)** — `📎 Adjacent` · 🏛️ `2026-09-03` · `arXiv:2609.03313`
  <br>**问题与动机**：在基于 LLM 的推荐中引入显式推理有助于解析丰富文本信号并提升准确度，但推理阶段逐字生成冗长中间推理过程会带来高昂计算开销，严重制约系统实际部署效率。
  <br>**核心方法**：提出推理自蒸馏框架 SelfDR：基于同一基座 LLM，先以下游推荐效果为奖励训练推理器生成针对性依据，将其并入输入构建教师推荐器；再通过动态加权策略将教师输出自蒸馏至免推理学生推荐器，无需外部模型即可兼具精度与直接推理效率。

- **[DMRL: Document-Mediated Reinforcement Learning for Skill Optimization in Advertising Recommendation](https://arxiv.org/abs/2609.02170)** — `📎 Adjacent` · 🏛️ `2026-09-02` · `arXiv:2609.02170` · _Shanghai Jiao Tong University (SJTU) · Kuaishou_
  <br>**问题与动机**：广告推荐需持续调优系统参数以平衡商业收益与用户体验，现有借助 LLM 优化技能文档的做法仍停留在经验式提示词驱动，缺乏将在线反馈奖励精准归因至具体文档修改及预测长期收益的机制。
  <br>**核心方法**：提出文档介导的强化学习框架 DMRL，将技能文档优化建模为结构化编辑序列，由上层智能体编辑并交由冻结任务智能体评测；引入双相对策略优化做风险感知优势估计，并利用基于解耦表征与交叉注意力迁移的长期奖励预测器预估长期效果。

- **[Learning from Unreachable Rewards: Hint-Conditioned Reinforcement Learning for Generative Recommendation](https://arxiv.org/abs/2608.11980)** — `📎 Adjacent` · 🏛️ `2026-08-12` · `arXiv:2608.11980`
  <br>**问题与动机**：在基于 Semantic ID 的生成式推荐强化学习后训练中，一旦自回归生成的前缀语义 token 踏入错误分支，有限次采样的轨迹组几乎无法命中真实目标物品，导致组相对奖励全为零而无法产生有效梯度信号。
  <br>**核心方法**：提出提示条件化强化学习框架 HCGRec：通过检查点采样诊断模型无法命中的难样本并注入最小目标前缀提示，引导模型在正确语义分支下补全后缀以恢复可比奖励；再采用提示感知信用分解，以监督学习对齐提示前缀、用 GRPO 优化采样后缀。

- **[Exponential Reward Weighting for Fine-Tuning Generative Recommenders under Sparse and Noisy Feedback](https://arxiv.org/abs/2608.00816)** — `📎 Adjacent` · 🏛️ `2026-08-01` · `arXiv:2608.00816` · _Stanford University_
  <br>**问题与动机**：推荐场景交互稀疏且充满噪声，直接利用日志拟合奖励模型并用 PPO 或 DPO 等方法微调生成式推荐器时，奖励模型往往泛化不足，且直接追逐不完美奖励信号极易引发奖励过优化问题。
  <br>**核心方法**：提出指数奖励加权微调方法 Exp-RSFT，直接以 exp(r/λ) 对日志交互加权开展监督微调，无需构造偏好对或拟合外挂奖励模型；并通过温度参数 λ 调节策略覆盖成本与噪声成本间的权衡，抑制不完美奖励引发的过优化。

- **[NEXT: Reasoning-Driven Video Recommendation via a Vision-Language Model](https://arxiv.org/abs/2607.24789)** — `📎 Adjacent` · 🏛️ `2026-06-27` · `arXiv:2607.24789` · _Meta_
  <br>**问题与动机**：传统视频推荐依赖共现关联或浅层语义相似性，难以基于用户刚观看的视频主动推理其后续观看意图，无法给出有方向性的精准接续推荐。
  <br>**核心方法**：提出基于视觉语言模型的推理驱动框架 NEXT，构建“物品-意图-物品”范式：显式续集直接关联，隐式兴趣先生成意图查询再检索视频；模型经感知增强 RL、分布对齐 SFT 与 GRPO 三阶段训练实现精准意图推理。

- **[Adaptive Loss Balancing for Noise-Robust GRPO in Generative Recommendation](https://arxiv.org/abs/2606.08480)** — `📎 Adjacent` · 🏛️ `2026-06-07` · `arXiv:2606.08480` · _Waseda University · UESTC · JD.com_
  <br>**问题与动机**：以含曝光偏差日志训练的排序器作为 GRPO 奖励模型时，部分样本的奖励信号存在噪声或缺乏区分度，若对所有样本均匀施加 RL 更新反而会放大噪声梯度。
  <br>**核心方法**：提出噪声鲁棒自适应损失平衡框架 AdaGRPO，以有监督负对数似然为锚点，依据策略不确定性与奖励模型正负样本区分度两项采样诊断指标生成二值门控，不达标样本退回纯监督更新以抑制噪声梯度。

- **[Taiji: Pareto Optimal Policy Optimization with Semantics-IDs Trade-off for Industrial LLM-Enhanced Recommendation](https://arxiv.org/abs/2606.03866)** — `📎 Adjacent` · 🏛️ `2026-06-02` · `arXiv:2606.03866` · _Kuaishou_
  <br>**问题与动机**：工业级 LLM 增强推荐在对齐阶段面临两大瓶颈：SFT 阶段难以衡量和提升开放域推荐的思维链（CoT）质量，且 RL 对齐时忽略了 LLM 语义奖励与协同偏好奖励之间的权衡。
  <br>**核心方法**：提出 Taiji 框架，在 SFT 阶段利用逆向推理与开放式拒绝采样生成高质量领域 CoT 数据；在 RL 阶段提出帕累托最优策略优化（POPO），自适应调节跨域奖励权重，实现 LLM 世界语义知识与表征线上用户偏好的协同 ID 特征之间的最优权衡。

- **[ProRL: Effective Reinforcement Learning for Proactive Recommendation via Rectified Policy Gradient Estimation](https://arxiv.org/abs/2605.28293)** — `📎 Adjacent` · 🏛️ `2026-05-27` · `arXiv:2605.28293` · _Fudan University_
  <br>**问题与动机**：在通过推荐路径引导用户偏好迁移的主动推荐中，直接应用策略梯度存在两大缺陷：路径奖励的正均值分解会诱发盲目延长路径的偏差，且按整条路径奖励加权各步会导致过高的梯度方差。
  <br>**核心方法**：提出面向主动推荐的强化学习框架 ProRL：一方面通过分步奖励中心化减去期望奖励，使单纯延长路径的期望梯度信号归零以消除长度偏差；另一方面利用奖励分解结构进行位置特定优势估计，计算分步基线以显著降低梯度估计方差。

- **[Reinforced Preference Optimization for Reasoning-Augmented Recommendations](https://arxiv.org/abs/2605.21967)** — `📎 Adjacent` · 🏛️ `2026-05-21` · `arXiv:2605.21967` · _City University of Hong Kong (CityU) · Kuaishou_
  <br>**问题与动机**：现有结合 LLM 推理能力的推荐方法在融合过程中易产生结构破坏，且难以将自由文本形式的推理生成精准映射为具体推荐物品，导致推理过程与推荐目标未能充分对齐。
  <br>**核心方法**：提出强化偏好优化框架 RPORec，融合 LLM 推理骨干与专用推荐头（Rechead）：第一阶段生成高质量 CoT 辅助 Rechead 学习推荐表征；第二阶段由训练好的 Rechead 产生可验证奖励来强化微调 LLM 骨干，使推理质量与推荐目标保持一致。

- **[F-GRPO: Factorized Group-Relative Policy Optimization for Unified Candidate Generation and Ranking](https://arxiv.org/abs/2605.12995)** — `📎 Adjacent` · 🏛️ `2026-05-13` · `arXiv:2605.12995` · _UC San Diego (UCSD) · UIUC · Adobe Systems_
  <br>**问题与动机**：LLM 统一执行生成与排序时，序列末尾的整体反馈无法区分误差源于候选生成失误还是排序不当，这一信用分配缺口导致端到端强化学习训练不稳定且样本效率低。
  <br>**核心方法**：提出因子化组相对策略优化框架 F-GRPO，在共享同一 LLM 骨干的前提下将策略解耦为候选生成与排序两阶段：分别结合顺序无关的覆盖度奖励与位置感知的效用奖励，在两阶段序列级目标中独立计算组相对优势，精准完成分阶段信用分配。

- **[From Local Indices to Global Identifiers: Generative Reranking for Recommender Systems via Global Action Space](https://arxiv.org/abs/2604.25291)** — `📎 Adjacent` · 🏛️ `2026-04-28` · `arXiv:2604.25291`
  <br>**问题与动机**：现有列表级重排大多在输入候选列表的局部索引空间中选出结果，导致同一输出神经元的语义随输入序列顺序而变化，这种不稳定的动作空间阻碍了模型建立对物品内在属性的一致理解。
  <br>**核心方法**：提出全局动作空间生成式重排框架 GloRank，将物品编码为离散词元序列，把重排任务从选择局部索引重构为生成全局标识符，从而将打分机制与可变的输入顺序解耦；并采用“监督预训练初始化 + 强化学习后训练直接最大化列表效用”的两阶段优化流程。

- **[ReCast: Recasting Learning Signals for Reinforcement Learning in Generative Recommendation](https://arxiv.org/abs/2604.22169)** — `📎 Adjacent` · 🏛️ `2026-04-24` · `arXiv:2604.22169` · _Huawei_
  <br>**问题与动机**：通用组相对强化学习假设采样组天然具备可学习性，但在稀疏命中的生成式推荐中常出现全零命中组，导致大量采样算力被浪费且模型无法获得有效的更新信号。
  <br>**核心方法**：提出“先修复后对比”的学习信号重构框架 ReCast，在不改动外层 RL 框架的前提下，先对全零反馈组恢复基础可学习性，再以针对最强正例与最难负例的边界对比更新替代全组奖励归一化，同时部分解耦采样搜索宽度与策略更新宽度。

- **[Fairness Begins with State: Purifying Latent Preferences for Hierarchical Reinforcement Learning in Interactive Recommendation](https://arxiv.org/abs/2603.03820)** — `📎 Adjacent` · 🏛️ `2026-03-04` · `arXiv:2603.03820` · _Chinese Academy of Sciences (CAS) · Chongqing Institute of Green and Intelligent Technology · USTC (+1)_
  <br>**问题与动机**：现有公平性强化学习交互推荐默认观测状态即真实偏好，忽视了隐式反馈受流行度噪声与曝光偏差污染导致的状态失真，使效用与公平冲突沦为源头上的状态估计失效。
  <br>**核心方法**：提出 DSRM-HRL 框架：先通过基于扩散模型的去噪状态表征模块，从高熵噪声交互历史中重构低熵的潜在真实偏好流形；再依托净化后的状态构建分层强化学习智能体，由高层策略调控长期公平性轨迹，低层策略在其动态约束下优化短期用户参与度，实现双目标解耦。

- **[Improving LLM-based Recommendation with Self-Hard Negatives from Intermediate Layers](https://arxiv.org/abs/2602.17410)** — `📎 Adjacent` · 🏛️ `2026-02-19` · `arXiv:2602.17410` · _Renmin University of China (RUC) · Meituan_
  <br>**问题与动机**：面向大语言模型推荐的偏好微调通常依赖离线生成的序列级负样本，在面对庞大候选物品空间时缺乏细粒度区分度与信息量，难以动态贴合模型自身的偏好学习进程。
  <br>**核心方法**：提出 ILRec 框架，直接从 LLM 中间层动态挖掘自生成难负例 token 作为细粒度负向监督信号，并通过“跨层偏好优化”与“跨层偏好蒸馏”两阶段联合提升模型辨别力及中间层负信号质量；同时引入轻量级协同过滤模型提供 token 级奖励，避免过度惩罚潜在假负例。

- **[MiniRec: Data-Efficient Reinforcement Learning for LLM-based Recommendation](https://arxiv.org/abs/2602.04278)** — `📎 Adjacent` · 🏛️ `2026-02-04` · `arXiv:2602.04278` · _Hong Kong Polytechnic University (PolyU) · National University of Singapore (NUS) · CUHK_
  <br>**问题与动机**：基于强化学习的 LLM 推荐全量训练成本高昂，而现有基于损失值或数据集覆盖率的样本筛选策略与强化学习动态优化机制错位，难以精准识别高价值训练样本。
  <br>**核心方法**：提出数据高效的强化学习筛选框架 MiniRec：先依据奖励信号剔除过易与过难样本以评估可学性，再筛选梯度方向契合全局理想 RL 优化轨迹且具备多样性的代表性样本以减少冗余，最后结合由易到难的课程学习策略大幅压缩训练开销。

- **[Towards Sample-Efficient and Stable Reinforcement Learning for LLM-based Recommendation](https://arxiv.org/abs/2602.00632)** — `📎 Adjacent` · 🏛️ `2026-01-31` · `arXiv:2602.00632` · _USTC_
  <br>**问题与动机**：长思维链（Long CoT）推理延迟过高且脱离用户行为缺乏显式推理规律的本质；但若绕过思维链直接用 RL 探索物品空间，又面临有效学习信号稀疏、样本效率低及训练不稳定的双重困境。
  <br>**核心方法**：提出高效稳定的强化学习探索框架 RISER：舍弃冗余的 CoT 推理结构，直接通过机制转化将原本不可学习的探索轨迹重组为有效的成对偏好数据以提升样本利用率；同时结合防重复采样展开与 token 级更新幅度约束策略，保障物品空间 RL 优化的平稳收敛。

- **[PROMISE: Process Reward Models Unlock Test-Time Scaling Laws in Generative Recommendations](https://arxiv.org/abs/2601.04674)** — `📎 Adjacent` · 🏛️ `2026-01-08` · `arXiv:2601.04674`
  <br>**问题与动机**：在基于层次化 Semantic ID 的生成式推荐中，模型在生成初期的粗粒度高层 token 一旦出错，便会引发不可逆的“语义漂移”，导致后续解码轨线彻底偏离目标语义子空间。
  <br>**核心方法**：借鉴大模型推理中的过程奖励模型（PRM）提出 Promise 框架：在解码过程中引入轻量级 PRM 对每一步中间 token 进行稠密打分校验，并结合 PRM 引导的束搜索动态剪枝错误分支；从而以增加测试时推理算力为杠杆，在推荐场景解锁测试时缩放定律。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（12 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[Breaking User-Centric Agency: A Tri-Party Framework for Agent-Based Recommendation](https://arxiv.org/abs/2603.10673)** — `🤖 Core-Agent` · 🏛️ `2026-03-11` · `arXiv:2603.10673` · _USTC_
  <br>**问题与动机**：现有智能体推荐系统大多以用户智能体为中心，物品仅作为被动候选等待相关性打分，这种单边能动性加剧了曝光集中效应与冷启动、长尾物品的长期曝光不足。
  <br>**核心方法**：提出三方协同的智能体推荐框架 TriRec，显式划分用户、物品与平台三方职责：第一阶段允许物品智能体基于目标用户上下文与目录可验证属性生成克制的自我推介，缓解冷启动壁垒；第二阶段由平台掌控曝光预算，通过序列重排器综合权衡相关性、物品效用与曝光公平性输出最终列表。

- **[Multi-Modal Causal Disentanglement for Multi-Domain Sequential Audio Recommendation](https://arxiv.org/abs/2611.33628)** — `📎 Adjacent` · 🏛️ `2026-11-25` · `arXiv:2611.33628` · _Hangzhou Dianzi University_
  <br>**问题与动机**：在歌曲、歌单与播客等多领域音频序列推荐中，联合优化易受高流量域主导而引发对弱势域的负迁移；同时传统 ID 协同信号难以关联语义相近但交互重叠稀疏的跨域内容。
  <br>**核心方法**：提出多模态因果解耦框架 CAMAR：将用户表征解耦为域不变与域特定分量并施加域对抗不变性与正交约束，将跨域交互限制在不变子空间以阻断负迁移；同时利用残差量化从文本、视觉、音频特征学习可训练 Semantic ID 嵌入，并用迁移网络补全不活跃域的用户表征。

- **[Floor It, Then Fill It: Simulating Creator Ecosystems for Fair Video-Content Recommendation Systems at Billion User Scale](https://arxiv.org/abs/2610.38155)** — `📎 Adjacent` · 🏛️ `2026-10-28` · `arXiv:2610.38155` · _Meta_
  <br>**问题与动机**：互动率导向的视频推荐易强化“富者愈富”效应并挤压新兴创作者，而大规模评估公平去偏干预依赖高保真的创作者-观众耦合仿真器，但现有仿真器在创作者多样性、行为保真度与宏观可信度校准方面研究不足。
  <br>**核心方法**：构建基于实证分布的创作者-观众耦合模拟器以评估带预算多臂老虎机公平分配策略：用聚类刻画数万级异质创作者，以耦合状态机建模成长、互动积累与毕业动态并校准宏观指标；继而设计保底流量保护的每内容目标、浏览平价差距奖励及 Sim2Real 验证规程。

- **[Incremental Recommendation via Causal Models](https://arxiv.org/abs/2608.26804)** — `📎 Adjacent` · 🏛️ `2026-08-27` · `arXiv:2608.26804` · _Imperial College London · Spotify · University College London_
  <br>**问题与动机**：推荐曝光属于稀缺资源，将有限曝光位分给本就会自然消费该内容的用户毫无增量价值且会挤占其他有效推荐；但在利用现成实验留出组数据时，实验组短归因窗与留出组长周期自然归因窗的不一致导致直接相减估算处理效应失效。
  <br>**核心方法**：利用现成实验留出数据联合训练因果推荐模型，无需额外采数即可同步预测实验组曝光与留出组自然转化概率；针对实验短窗与自然长窗的归因窗口错配，设计双阈值定向策略，仅在曝光转化概率高且自然转化概率低时才下发推荐。

- **[PEARL: Unbiased Percentile Estimation via Contrastive Learning for Industrial-Scale Livestream Recommendation](https://arxiv.org/abs/2605.21752)** — `📎 Adjacent` · 🏛️ `2026-05-20` · `arXiv:2605.21752` · _ByteDance_
  <br>**问题与动机**：用户行为强度失衡会导致反馈信号失真，使模型过度放大高活跃用户信号而低估低活跃用户的真实偏好，从而损害大规模推荐系统的排序质量与鲁棒性。
  <br>**核心方法**：提出无偏分位数近似框架 PEARL，利用真实交互的对比样本直接建模相对偏好分位数而非绝对交互量，并结合基于预测的自助法平滑离散稀疏反馈，同时引入值加权形式与协同训练策略以增强表征学习与多目标适配能力。

- **[DADF: A Distribution-Aware Debiasing Framework for Watch-Time Regression in Recommender Systems](https://arxiv.org/abs/2605.17863)** — `📎 Adjacent` · 🏛️ `2026-05-18` · `arXiv:2605.17863` · _Kuaishou_
  <br>**问题与动机**：短视频观看时长模型常出现高估短播、低估长播的标签空间均值收缩偏差，亟需在不替换成熟一阶段模型的前提下，利用推理时可预测的残差结构进行有效修正。
  <br>**核心方法**：提出分布感知二阶段去偏框架 DADF，对冻结的一阶段预测值施加乘法修正：利用分组特定变换稳定长尾修正目标，以视频时长为索引将样本路由至专属修正专家以刻画异质残差分布，并融合辅助交互表征实现模型无关的即插即用校准。

- **[Echoes in Filter Bubble: Diagnosing and Curing Popularity Bias in Generative Recommenders](https://arxiv.org/abs/2605.16825)** — `📎 Adjacent` · 🏛️ `2026-05-16` · `arXiv:2605.16825` · _Hong Kong Polytechnic University (PolyU) · Central South University · National Supercomputer Center in Tianjin (+1)_
  <br>**问题与动机**：生成式推荐同样深受流行度偏差困扰，现有传统去偏方法迁移至此效果甚微，且从生成优化与语义索引词元化层面解释该偏差产生根源的机理尚不明确。
  <br>**核心方法**：本文从生成优化与基于语义索引的物品词元化两方面定位了诱发流行度偏差的词元级优化缺陷及无差别词元化问题，进而提出 Ghost 框架，通过非对称似然抑制优化与骨架基础词元化（skeleton-founded tokenization）从根源缓解流行度偏差。

- **[Context-Aware Disentanglement for Cross-Domain Sequential Recommendation: A Causal View](https://arxiv.org/abs/2604.07992)** — `📎 Adjacent` · 🏛️ `2026-04-09` · `arXiv:2604.07992` · _Shanghai University of Finance and Economics · Nanyang Technological University (NTU)_
  <br>**问题与动机**：跨域序列推荐存在三大痛点：忽略序列上下文易引入混淆因果的伪相关、跨域梯度冲突诱发跷跷板效应，以及过度依赖现实中罕见的高用户重叠率假设。
  <br>**核心方法**：从因果视角提出上下文感知解耦框架 CoDiS：首先利用变分上下文调整消除上下文混杂因子引起的伪相关；其次通过专家隔离与选择策略化解域间梯度冲突；最后借助变分对抗解耦模块彻底分离域共享表征与域特定表征，降低对重叠用户的依赖。

- **[Robust Post-Training for Generative Recommenders: Why Exponential Reward-Weighted SFT Outperforms RLHF](https://arxiv.org/abs/2603.10279)** — `📎 Adjacent` · 🏛️ `2026-03-10` · `arXiv:2603.10279` · _Stanford University · Meta · Netflix_
  <br>**问题与动机**：将生成式推荐后训练对齐用户偏好时，RLHF 易因噪声反馈引发 reward hacking，离线 RL 依赖难以获取的倾向得分，而在线交互在工业场景下成本过高且不可行。
  <br>**核心方法**：采用权重为 w = exp(r/λ) 的指数奖励加权 SFT 进行全离线优化，直接利用观测奖励训练而无需学习奖励模型或估计倾向得分，从而规避 reward hacking；同时建立噪声奖励下的策略提升理论保证，并通过温度 λ 显式调控鲁棒性与提升幅度间的权衡。

- **[Contrastive Learning for Diversity-Aware Product Recommendations in Retail](https://arxiv.org/abs/2602.08886)** — `📎 Adjacent` · 🏛️ `2026-02-09` · `arXiv:2602.08886` · _University of Amsterdam (UvA)_
  <br>**问题与动机**：在大规模在线零售场景中，推荐系统普遍受长尾分布与流行度偏差困扰，少数热门商品长期占据曝光主导，导致庞大商品目录的整体覆盖率与推荐多样性严重受限。
  <br>**核心方法**：在现有零售数字推荐链路中引入面向多样性的对比学习机制，通过精心筛选并构造针对流行度偏差的负样本进行对比表征学习，抑制头部热门商品对表示空间的挤压，从而在不牺牲推荐相关性与精准度的前提下提升长尾商品目录曝光覆盖率。

- **[The Unfairness of Multifactorial Bias in Recommendation](https://arxiv.org/abs/2601.12828)** — `📎 Adjacent` · 🏛️ `2026-01-19` · `arXiv:2601.12828`
  <br>**问题与动机**：现有推荐去偏研究多孤立探讨流行度偏差与正向评分偏差，忽视了两者交织叠加形成的“多因子偏差”会不成比例地聚集于热门物品，进一步加剧物品侧曝光不公。
  <br>**核心方法**：先通过仿真分析揭示正向评分偏差在热门物品上富集并放大马太效应的耦合机制，继而提出一种基于分位数的评分变换作为数据预处理策略，在入模前剥离高分与流行度的关联畸变；该策略还可无缝嵌入后处理公平性流水线，以更低计算代价协同提升曝光公平。

- **[A Causal Information-Flow Framework for Unbiased Learning-to-Rank](https://arxiv.org/abs/2601.05590)** — `📎 Adjacent` · 🏛️ `2026-01-09` · `arXiv:2601.05590`
  <br>**问题与动机**：现有无偏排序学习（ULTR）多局限于单一位置偏差且高度依赖倾向得分估计，不仅难以协同应对位置、选择与信任等多重耦合偏差，也缺乏对模型残留偏差泄漏量的度量与风险保证。
  <br>**核心方法**：构建融合结构因果模型（SCM）与信息论的因果排序框架：先以 SCM 显式刻画多重偏差下的点击生成路径以识别真实相关性；再利用条件互信息定量测度学得相关性中的偏差泄漏量，并将其作为解耦正则项纳入训练；同时引入双重稳健估计器确保无偏风险评估的可靠性。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（30 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[HabitSim: Habit-Aware LLMs for User Simulation in Short-Video Recommendation](https://arxiv.org/abs/2612.21573)** — `🤖 Core-Agent` · 🏛️ `2026-12-14` · `arXiv:2612.21573` · _USTC · Renmin University of China (RUC) · Kuaishou_
  <br>**问题与动机**：现有短视频推荐 LLM 用户模拟器多通过提示或词元级微调拟合单视频或单次会话响应，未在训练目标中显式建模用户跨会话消费强度的持久惯性，导致跨会话行为一致性失真。
  <br>**核心方法**：基于经济学习惯形成理论提出习惯感知模拟器 HabitSim，构建融合单次会话凹效用与跨会话习惯存量奖励的代理奖励；先经多任务去噪校准互动目标，并按用户数据量混合插值群体与个性化效用参数，再经监督微调初始化后用 GRPO 优化会话级观看时长轨迹。

- **[Experience-Driven Online Learning for Agentic Recommender Systems](https://arxiv.org/abs/2611.36008)** — `🤖 Core-Agent` · 🏛️ `2026-11-26` · `arXiv:2611.36008` · _Griffith University · Chongqing University · University of Queensland (UQ)_
  <br>**问题与动机**：现有智能体推荐系统多依赖离线历史数据训练或标量奖励优化，在用户偏好持续演化的动态部署环境中，仅靠标量奖励代理难以忠实捕捉结构化交互反馈并实现持续在线学习。
  <br>**核心方法**：提出在线经验驱动学习框架 OEAR，将“经验”作为连接实时交互与模型演进的可复用中间表征：从智能体运行时交互轨迹中抽取可迁移经验，通过同策略经验蒸馏将其内化进智能体基座参数，并由更新后的模型在后续轮次产出新轨迹形成持续进化闭环。

- **[SimRec: Learning to Search, Ask, and Recommend from Simulated Interaction](https://arxiv.org/abs/2611.15426)** — `🤖 Core-Agent` · 🏛️ `2026-11-11` · `arXiv:2611.15426` · _Zhejiang University (ZJU) · Tsinghua University · Hikvision_
  <br>**问题与动机**：能检索目录、提问并修正推荐的工具集成智能体多依赖手工设计工作流，现有训练方法也仅孤立优化查询改写或重排等局部环节，缺乏对完整多轮交互策略的端到端优化。
  <br>**核心方法**：提出强化学习框架 SimRec 对工具集成推荐智能体的全交互策略进行端到端优化：由锚定当前任务需求的 User Simulator（外部 LLM 或自博弈）提供逐轮反馈，并采用融合检索质量、合法 Tool Use 与最终命中的任务对齐奖励及训练期目标注入机制，以 GRPO 优化整条轨迹。

- **[PMRecBench: A Benchmark for Personalization in Recommendation Agents under Multimodal Queries](https://arxiv.org/abs/2611.06349)** — `🤖 Core-Agent` · 🏛️ `2026-11-04` · `arXiv:2611.06349` · _University College London · University of Amsterdam (UvA)_
  <br>**问题与动机**：现有个性化推荐基准局限于纯文本查询，而既有视觉多模态推荐基准只检验图文匹配度，缺乏结合真实用户历史评估多模态查询下“视觉需求满足与历史偏好遵循”协同能力的评测基准。
  <br>**核心方法**：构建多模态查询个性化推荐基准 PMRecBench，在服饰与电影场景配对高质量图文查询及真实用户历史；查询源于真实行为规律，并专门设置“高偏好但违背查询要求”与“满足要求但未曾高评”两类诊断候选池，分别隔离评测偏好遵循与需求理解能力。

- **[$τ$-Rec-Books: A Disclosure-Controlled Benchmark for Requirement Elicitation in Agentic Recommender Systems](https://arxiv.org/abs/2611.04459)** — `🤖 Core-Agent` · 🏛️ `2026-11-03` · `arXiv:2611.04459` · _Princeton University_
  <br>**问题与动机**：对话式与智能体推荐系统需在推荐前逐步探明用户需求，但现有评测难以精确控制用户需求披露时机，无法独立衡量智能体主动提问以及通过试探反馈推断隐含约束的需求探询能力。
  <br>**核心方法**：提出需求披露可控基准 $\tau$-Rec-Books，保持用户请求固定，仅改变需求披露方式（开局全披露、首条披露+追问披露、隐含需求须靠试推书目并依据接受/拒绝反馈推断）；基于大规模图书目录与规则驱动 User Simulator，直接依据目录元数据客观判定合规性而无需 LLM 裁判。

- **[Towards Fast Domain Adaptation and Fine-Grained User Simulation for Evaluating Conversational Recommender Systems](https://arxiv.org/abs/2606.22803)** — `🤖 Core-Agent` · 🏛️ `2026-06-22` · `arXiv:2606.22803` · _Renmin University of China (RUC) · Huawei_
  <br>**问题与动机**：在对话推荐系统评估中，现有基于 LLM 的 `User Simulator` 依赖固定提示与预定义动作空间，难以迁移至新领域，且无法精准刻画动态偏好与语言风格，难以充分检验系统基础能力与鲁棒性。
  <br>**核心方法**：提出自适应用户模拟与评估框架 AdaptSim：先利用自动提示生成与开放动作机制降低配置成本并实现跨领域适配，再通过“先思考后回复”的受控文本生成细粒度调控语言风格；评测阶段则引入基于广度优先搜索的轮次级成对比较框架，对对话推荐能力开展全面评估。

- **[RecRM-Bench: Benchmarking Multidimensional Reward Modeling for Agentic Recommender Systems](https://arxiv.org/abs/2605.11874)** — `🤖 Core-Agent` · 🏛️ `2026-05-12` · `arXiv:2605.11874` · _Fudan University · Meituan · Nankai University (+2)_
  <br>**问题与动机**：基于强化学习的推荐智能体训练多依赖单一维度的结果型奖励，仅关注最终用户交互而忽视指令遵循、复杂意图理解等关键中间能力，且领域内缺乏多维奖励建模的统一评测基准。
  <br>**核心方法**：构建了包含百万级结构化样本的评测基准 RecRM-Bench，围绕指令遵循、事实一致性、查询—物品相关性与细粒度用户行为预测四个核心维度支撑多维奖励评估与训练；同时提出多维奖励模型的系统化构建框架与混合奖励函数设计，以兼顾语法合规、意图落地与偏好建模。

- **[PIRA-Bench: A Transition from Reactive GUI Agents to GUI-based Proactive Intent Recommendation Agents](https://arxiv.org/abs/2603.08013)** — `🤖 Core-Agent` · 🏛️ `2026-03-09` · `arXiv:2603.08013` · _Nankai University · Huawei_
  <br>**问题与动机**：现有图形界面智能体普遍处于依赖显式指令的被动响应范式，难以从包含噪声浏览、冗余操作与多线程任务切换的长程连续屏幕视觉轨迹中，主动感知并推荐用户潜在意图。
  <br>**核心方法**：构建面向主动意图推荐的评测基准 PIRA-Bench，利用含多任务交织意图与噪声片段的弱监督连续视觉轨迹及多样用户画像评估 `MLLM`；同时提出具备记忆感知与状态追踪能力的基线框架 PIRF，辅助模型在动态界面中并行管理多条任务线索、过滤误导性视觉信息并触发适时推荐。

- **[PersonaAct: Simulating Short-Video Users with Personalized Agents for Counterfactual Filter Bubble Auditing](https://arxiv.org/abs/2601.22547)** — `🤖 Core-Agent` · 🏛️ `2026-01-30` · `arXiv:2601.22547` · _Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：开展真实用户研究以审计短视频平台的过滤气泡不仅成本高昂且涉及隐私风险，而现有用户模拟器仅依赖文本信号且缺乏深层个性化，无法逼真复现用户在短视频流中的交互行为。
  <br>**核心方法**：提出面向反事实过滤气泡审计的多模态个性化用户模拟框架 PersonaAct：通过融合行为分析与结构化访谈的自动化流程合成可解释用户画像，再基于真实多模态观测轨迹利用有监督微调与强化学习训练画像条件智能体，最后将其部署于平台以从内容多样性与气泡逃逸潜力两维度审计过滤气泡的广度与深度。

- **[SimInter: Evidence-Grounded User Simulation with Interview-Based Profile Enrichment for Conversational Recommender Systems](https://arxiv.org/abs/2610.18308)** — `🤖 Core-Agent` · `2026-10-13` · `arXiv:2610.18308` · _University of Tehran · Institute for Research in Fundamental Sciences_
  <br>**问题与动机**：现有基于 LLM 的对话推荐用户模拟器多依赖显式评分与人口统计学等静态画像，仅能反映浅层偏好，往往遗漏决策风格、细粒度属性偏好与领域专业度等隐式行为特征。
  <br>**核心方法**：提出基于访谈增强与证据校验的用户模拟流水线 SimInter：由两个 LLM 智能体基于用户的统计画像与历史对话证据开展合成访谈，主动挖掘隐式行为属性；在将访谈结论写入画像前，引入专门的审计智能体在轮次粒度上核查并拦截潜在的捏造信息与刻板印象，确保增强后的画像有据可依。

- **[RealWorldShop: Benchmarking and Improving Conversational Shopping Agents in Real-World E-commerce](https://arxiv.org/abs/2609.38974)** — `🤖 Core-Agent` · `2026-09-30` · `arXiv:2609.38974`
  <br>**问题与动机**：真实电商导购要求助手在完整会话中持续支持约束修改与多目标协同，而现有评测基准多聚焦单步执行或最终结果，忽视了用户决策动态演进的评估，且现有系统在多意图与模糊需求下易出现状态跟踪失灵与脱离目录的幻觉。
  <br>**核心方法**：构建导购评测基准 REALWORLDSHOP，依托大规模真实商品目录设计结构化购物片段，并配备画像驱动、动作受控的用户模拟器开展角色扮演评测；针对暴露出的状态追踪短板，进一步提出可执行会话控制框架 REALSHOP_AGENT，集成显式状态管理、导购流程控制、目录锚定检索与运行时安全护栏以提升多轮收敛准确性。

- **[RecToolBench: Benchmarking Recommendation-Specific Tool Orchestration under Fuzzy User Intent](https://arxiv.org/abs/2609.30717)** — `🤖 Core-Agent` · `2026-09-25` · `arXiv:2609.30717`
  <br>**问题与动机**：现有工具增强型推荐智能体基准大多假设用户意图明确、工具环境高度简化且以孤立函数调用为主，未能考察真实场景下智能体面对模糊指令时进行多工具复杂编排的能力。
  <br>**核心方法**：提出基于模型上下文协议（MCP）的评测基准 RecToolBench，涵盖多领域 MCP 服务与工具，囊括单工具、并行调用、串行链及混合编排任务；论文设计“合成—模糊化—评判”流水线自动构造可执行的模糊意图任务，并结合基于规则的执行校验与基于细则的 LLM 评分体系，全面评估智能体在参数语义接地与多步证据整合上的轨迹表现。

- **[PersonaMem-v3: Toward Omni-Platform Personal Intelligence for Holistic User Understanding, Recommendation, and Agentic Tasks](https://arxiv.org/abs/2608.21381)** — `🤖 Core-Agent` · `2026-07-16` · `arXiv:2608.21381` · _University of Pennsylvania · MIT_
  <br>**问题与动机**：现有个性化 AI 多局限于单一应用内，缺乏评测智能体如何跨平台构建完整用户理解、支持可控推荐、主动服务并避免过度或不当个性化的综合评估基准。
  <br>**核心方法**：构建全域个人智能基准 PersonaMem-v3，基于真实隐式交互信号生成跨社交媒体、对话机器人、日程与 AI 伴侣的时序数字世界，结合心理学与社会语言学理论，综合评测智能体的跨平台推理、推荐重排、自然语言引导及克制个性化能力。

- **[Beyond expert users: agents should help users construct preferences, not just elicit them](https://arxiv.org/abs/2606.30863)** — `🤖 Core-Agent` · `2026-06-29` · `arXiv:2606.30863`
  <br>**问题与动机**：现有对话智能体默认用户已具备清晰完备的偏好，遇到欠明确需求时只会不断追问；但现实用户往往缺乏领域知识，无法直接回答自己尚不了解的属性偏好。
  <br>**核心方法**：借鉴信息经济学中的“搜寻-体验-信任”框架提出用户偏好构建模型 CoPref，刻画用户如何随智能体的解释与示例逐步习得领域知识并形成偏好；进而设计交互式推荐基准 CoShop，以智能体能否通过多轮对话有效拓展用户认知来作为核心评测机制。

- **[RecoAtlas: A Benchmark and RL Environment for LLM Recommendation Agents Optimizing Set-Level Utility](https://arxiv.org/abs/2605.18805)** — `🤖 Core-Agent` · `2026-05-11` · `arXiv:2605.18805` · _Criteo_
  <br>**问题与动机**：现有推荐智能体评测多聚焦小规模候选重排或只检验推荐理由的语义通顺度，缺乏依托真实用户行为数据来评估与训练“集合级效用”的基准与强化学习环境。
  <br>**核心方法**：构建购物智能体基准与强化学习环境 RecoAtlas，提供涵盖商品检索、互补性与多样性计算的交互式工具集，要求智能体调用工具生成结构化推荐报告；该环境依据真实行为参考集支持精确恢复度评测，并训练组合级奖励模型为策略优化提供强化学习反馈。

- **[Prompt Optimization for User Simulation in Conversational Recommender Systems: A Multi-Objective Framework](https://arxiv.org/abs/2607.00010)** — `🤖 Core-Agent` · `2026-05-08` · `arXiv:2607.00010` · _Monash University_
  <br>**问题与动机**：对话推荐面临人工评测昂贵与交互数据稀缺的双重瓶颈，而现有 LLM User Simulator 存在正向偏置、数据泄漏与行为多样性不足等缺陷，且高度依赖脆弱的人工提示工程。
  <br>**核心方法**：提出面向对话推荐 User Simulator 的多目标自动提示优化框架，将消除正向偏置、防止数据泄漏与增强交互行为多样性纳入统一优化目标，自动迭代生成并筛选能与人类真实交互模式高度对齐的仿真提示词，以产出更可靠的合成训练与评测交互数据。

- **[Decision-aware User Simulation Agent for Evaluating Conversational Recommender Systems](https://arxiv.org/abs/2605.05250)** — `🤖 Core-Agent` · `2026-05-05` · `arXiv:2605.05250`
  <br>**问题与动机**：现有用于评估对话推荐的 LLM User Simulator 缺乏对人类内部决策过程的显式建模，表现出过强的信息处理能力与虚高接受率，极少体现真实消费中的犹豫与延迟决策。
  <br>**核心方法**：提出决策感知的仿真框架 Hesitator，借鉴心理经济学中的选择过载理论引入模块化决策组件，将基于效用的候选筛选与受信息过载影响的最终承诺决策解耦，从而在候选过多或条件复杂时自然复现真实消费者的犹豫、推迟购买等行为特征。

- **[AutoPKG: An Automated Framework for Dynamic E-commerce Product-Attribute Knowledge Graph Construction](https://arxiv.org/abs/2604.16950)** — `🤖 Core-Agent` · `2026-04-18` · `arXiv:2604.16950`
  <br>**问题与动机**：电商商品属性抽取长期受限于本体体系不一致、不完整以及人工维护成本高昂的瓶颈，难以从海量多模态商品信息中自动构建高质量的动态属性知识图谱。
  <br>**核心方法**：提出多智能体 LLM 框架 AutoPKG，从多模态商品内容中按需归纳商品类目与属性键、抽取属性值，并由中心决策智能体统筹消歧合并以维护全局规范图谱；同时建立涵盖类目及属性有效性、图谱合并质量与规范化边级精度的动态评测协议。

- **[DialBGM: A Benchmark for Background Music Recommendation from Everyday Multi-Turn Dialogues](https://arxiv.org/abs/2604.07895)** — `🤖 Core-Agent` · `2026-04-09` · `arXiv:2604.07895` · _Sungkyunkwan University_
  <br>**问题与动机**：为日常自然对话匹配背景音乐（BGM）时，对话文本往往不含任何显式音乐描述词，如何从语境中捕捉隐式配乐需求且缺乏标准化评测基准，制约了该任务的自动化发展。
  <br>**核心方法**：构建对话条件下的背景音乐推荐基准 DialBGM，汇集开放域日常多轮对话与候选音乐片段，由人工依据相关性、非侵入性与一致性三项准则进行偏好排序标注；同时配套零样本多模态 LLM 排序与轻量级有监督评分头两种评估范式，支持检索式与生成式方法验证。

- **[User Simulator-Guided Multi-Turn Preference Optimization for Reasoning LLM-based Conversational Recommendation](https://arxiv.org/abs/2604.03671)** — `🤖 Core-Agent` · `2026-04-04` · `arXiv:2604.03671` · _HUST_
  <br>**问题与动机**：单轮推荐范式难以捕捉复杂用户偏好，而引入 LLM User Simulator 开展多轮交互优化时，模拟器因缺失真实偏好标签产生的反馈偏差会在多轮累积，破坏策略泛化。
  <br>**核心方法**：提出 User Simulator 引导的多轮偏好优化框架 SMTPO：先通过多任务监督微调（SFT）提升模拟器生成反馈与真实偏好的对齐度；再让推理型 LLM 推荐器经 SFT 掌握基础偏好推理模式，随后结合细粒度奖励设计开展多轮强化学习以对抗含噪反馈偏差。

- **[Shopping Companion: Benchmarking and Training LLM Agents for Long-Horizon Preference-Grounded E-Commerce Tasks](https://arxiv.org/abs/2603.14864)** — `🤖 Core-Agent` · `2026-03-16` · `arXiv:2603.14864`
  <br>**问题与动机**：电商购物智能体需在长程对话中持续追踪用户偏好，但现有研究既缺乏跨会话长程偏好评测基准，也因缺少过程监督而易出现偏好幻觉导致的级联错误及商品属性核验不足。
  <br>**核心方法**：一方面构建依托百万级真实商品池的 Shopping Companion Bench，涵盖两类需要跨会话偏好记忆的长程购物任务；另一方面设计免人工标注的逐工具调用奖励机制，对智能体每一步工具调用提供细粒度过程监督，从而缓解长程决策中的奖励稀疏与偏差累积问题。

- **[ConvApparel: A Benchmark Dataset and Validation Framework for User Simulators in Conversational Recommenders](https://arxiv.org/abs/2602.16938)** — `🤖 Core-Agent` · `2026-02-18` · `arXiv:2602.16938`
  <br>**问题与动机**：基于 LLM 的 User Simulator 常存在“真实性鸿沟”，使在模拟环境中调优的对话推荐系统一旦面对真实用户便可能失效，且现有研究缺乏针对模拟器泛化能力的系统性验证框架。
  <br>**核心方法**：构建含第一人称满意度标注的对话基准数据集 ConvApparel，通过“好/差”双推荐器交互协议采集多样体验以支持反事实检验；并提出融合统计对齐、拟人度评分与反事实测试的验证框架，系统评估 User Simulator 对未见推荐行为的适应真实性。

- **[Less is More: Benchmarking LLM Based Recommendation Agents](https://arxiv.org/abs/2601.20316)** — `🤖 Core-Agent` · `2026-01-28` · `arXiv:2601.20316` · _University of California, Santa Cruz · Georgia Institute of Technology_
  <br>**问题与动机**：在使用 LLM 开展个性化商品推荐时，业界普遍默认传入越长的用户购买历史上下文越能提升预测质量，但这一高成本假设的真实有效性尚未经过严格检验。
  <br>**核心方法**：采用被试内实验设计，构建跨上下文长度的评测基准框架，选取四款主流 LLM 在 5 至 50 条历史交互物品的不同长度条件下执行商品推荐，系统考察推荐质量随历史长度的变化规律，并同步分析不同模型服务商的延迟特征以给出性价比部署准则。

- **[FaithProfile-Bench: Benchmarking Faithfulness in LLM-Generated Natural-Language User Profiles for Recommendation](https://arxiv.org/abs/2612.28814)** — `📎 Adjacent` · 🏛️ `2026-12-17` · `arXiv:2612.28814`
  <br>**问题与动机**：LLM 生成的自然语言用户画像在推荐系统中通常仅通过下游任务效果间接评估，缺乏直接核验画像陈述是否有历史交互支撑、以及是否歪曲用户兴趣时序演变的评测标准与诊断工具。
  <br>**核心方法**：构建证据驱动的忠实度基准 FaithProfile-Bench，提供陈述级证据标注、二元标签及涵盖静态偏差与时间扭曲的五类错误体系，区分静态与动态时序忠实度；并设计反事实时间忠实度评估器 CTF，对比原始与时间反转历史生成的画像以诊断时序行为顺序的一致性。

- **[LQ-Rec: Late Quantization for Sequential Recommendation](https://arxiv.org/abs/2611.25256)** — `📎 Adjacent` · 🏛️ `2026-11-18` · `arXiv:2611.25256` · _Toyota Motor North America · UC San Diego (UCSD)_
  <br>**问题与动机**：基于自回归 Semantic ID 的生成式序列检索虽利于冷启动和存储压缩，但存在结构性扩展瓶颈：加长 Semantic ID 虽能减小量化误差，却反而损害排序质量并导致随码长呈平方级增长的内存开销。
  <br>**核心方法**：提出延迟量化范式 LQ-Rec，将离散化严格限制在输出端物品侧：用户编码器与打分规则全程在连续空间运行，物品侧则由端到端训练的残差量化器生成 Semantic ID 存储匹配，借由加性误差分解与成对排序边界使排序质量随码长单调提升且支持免重训的动态压缩。

- **[OpticalRec: Unified Optical Vision-Language Representation for Multimodal Recommendation](https://arxiv.org/abs/2610.05432)** — `📎 Adjacent` · 🏛️ `2026-10-04` · `arXiv:2610.05432` · _UC San Diego (UCSD) · Alibaba Group · UIUC (+3)_
  <br>**问题与动机**：多模态协同过滤主流方法通常独立编码视觉与文本模态后再采用拼接等晚期融合，既丢失了原生的图文细粒度交互，又容易引入跨模态语义失真，制约了物品表征与用户-物品匹配精度。
  <br>**核心方法**：提出视觉空间统一编码范式 OpticalRec：将物品文本元数据渲染为视觉字形并与原图共同输入视觉编码器，在感知层实现原生的图像-文本联合交互，再经由语言解码器在语义层借助视觉语言模型的双重注意力机制深化表征，并以即插即用方式集成至现有协同过滤模型。

- **[Component Benchmark: Hierarchical Model Profiling for Large-scale Recommendation Systems](https://arxiv.org/abs/2609.30656)** — `📎 Adjacent` · 🏛️ `2026-09-25` · `arXiv:2609.30656` · _Meta_
  <br>**问题与动机**：大规模推荐模型结构高度异构，交织着访存受限操作、小规模密集层、动态变长特征及低算术强度算子；现有性能分析工具仅提供端到端吞吐或底层算子级追踪，无法将硬件执行瓶颈精准归因到建模人员关注的逻辑子模块上。
  <br>**核心方法**：提出层级化推荐模型性能剖析系统 Component Benchmark：基于可扩展的插件式子模块基准测试框架，自顶向下独立刻画各功能子模块的硬件执行性能，并通过交互式树状可视化呈现层级剖析结果，帮助工程师精准定位并优化超大规模推荐模型的性能瓶颈。

- **[An Empirical Evaluation of Cross-City POI Recommendation on a Large-Scale Benchmark](https://arxiv.org/abs/2608.27840)** — `📎 Adjacent` · 🏛️ `2026-08-28` · `arXiv:2608.27840` · _UNSW Sydney · HKUST · University of Amsterdam (UvA)_
  <br>**问题与动机**：跨城市 POI 推荐长期受限于小规模数据集，在全球覆盖、低出发地-目的地重合度以及大规模丰富语义库存场景下，既有基于小数据集得出的模型结论和效率假设是否依然成立尚不明确。
  <br>**核心方法**：本文属实证评测研究，依托全球跨城基准 Trip World 系统评估代表性推荐方法与适配智能体方法；从“家乡先验依赖与真实偏好迁移区分”“大规模库存下的精度-效率权衡”及“语义元数据融合效果”三大维度展开诊断分析。

- **[VirtualMLE: A Virtual ML Engineer that Optimizes Sequential Recommenders](https://arxiv.org/abs/2606.03221)** — `📎 Adjacent` · 🏛️ `2026-06-02` · `arXiv:2606.03221` · _Tsinghua University · BUPT_
  <br>**问题与动机**：在序列推荐任务中，将模型迁移调优至新数据集仍高度依赖资深工程师的手动试错，缺乏能够自动化执行并跨数据集复用调优经验的高效范式。
  <br>**核心方法**：提出基于 LLM 的虚拟机器学习工程师框架 VirtualMLE，将序列推荐调优组织为“执行—反思—记忆更新”的闭环流程；每次实验后由智能体分析观测结果，将提炼出的启发式反馈存入分层记忆系统，并跨数据集迁移认知摘要以加速新场景的寻优过程。

- **[ALPBench: A Benchmark for Attribution-level Long-term Personal Behavior Understanding](https://arxiv.org/abs/2602.03056)** — `📎 Adjacent` · 🏛️ `2026-02-03` · `arXiv:2602.03056` · _Kuaishou_
  <br>**问题与动机**：现有个性化评测基准多局限于物品级匹配或依赖用户显式指令，难以对新上线物品进行真值评测，也无法充分检验 LLM 从长期隐式行为中推理多属性组合偏好的能力。
  <br>**核心方法**：构建属性级长期个人行为理解基准 ALPBench：将用户长期历史交互转化为自然语言序列，以“预测用户感兴趣的复合属性组合”替代传统单一物品预测作为核心评测任务，从而支持冷门与新物品的客观评估，重点考察模型跨长序列捕捉多属性复杂交互与可解释推理的能力。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（33 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[ANTIDOTE: A Defense Harness for Retrieval Diversification and Evidence Consolidation in Agentic Recommender Systems](https://arxiv.org/abs/2611.40294)** — `🤖 Core-Agent` · 🏛️ `2026-11-30` · `arXiv:2611.40294` · _Fudan University_
  <br>**问题与动机**：依赖外部工具执行“检索—重排”的智能体推荐系统面临双重风险：检索阶段多样性不足限制品牌与特征覆盖，重排阶段则易受外部注入的无属性纯主观评论文本操控排序。
  <br>**核心方法**：先构建智能体推荐基准 ARSBench 以系统剖析上述两类失效模式，再提出防御框架 Antidote：在检索阶段通过 Forage 模块主动探测局部欠曝光特征以拓宽候选多样性，在重排阶段利用 Sieve 模块整合并核验绑定具体属性的证据陈述，从而抑制主观文本体量放大带来的排序操控。

- **[Reflection Is Not Always Worth It: Budgeted Reflection Allocation for Recommendation Agents](https://arxiv.org/abs/2611.19847)** — `🤖 Core-Agent` · 🏛️ `2026-11-15` · `arXiv:2611.19847` · _University of British Columbia · Hong Kong Polytechnic University (PolyU) · HKUST (+3)_
  <br>**问题与动机**：推荐智能体频繁调用 LLM 进行反思会带来高昂计算成本，但若无差别削减反思预算，则可能损害偏好稀疏、长尾或代表性不足用户的个性化效果与物品公平曝光。
  <br>**核心方法**：提出成本感知的预算反射分配层 BRAVE，在不引入额外用户隐私数据且保留全库召回与推理重排的前提下，仅依据任务侧排序证据动态分配训练期反思预算（避免依赖敏感属性），并结合分群审计与保守/兜底覆盖设计保障稀疏或长尾用户群体的鲁棒性与公平曝光。

- **[Toward User-Centered Agentic Recommendation: When Does Platform Competition Benefit Users?](https://arxiv.org/abs/2611.04203)** — `🤖 Core-Agent` · 🏛️ `2026-11-03` · `arXiv:2611.04203` · _Tsinghua University · Tencent_
  <br>**问题与动机**：传统推荐系统局限于单平台目录内分发，用户难以触达跨平台高价值资源；即便引入多平台竞争，平台在商品描述上的策略性夸大与用户有限的核验能力也会抵消资源扩展带来的福利增益。
  <br>**核心方法**：提出以用户为中心的智能体推荐范式，将用户智能体与多个竞争平台智能体的交互建模为重复博弈：平台在不改变物品真实价值的前提下策略性修改描述，用户智能体仅依据已消费物品的反馈评估平台可信度，进而理论刻画使竞争增进用户长期福利的资源与上报条件。

- **[EvoRec: A Unified Self-Evolving Agentic Recommender with Dynamic Reflection Trees](https://arxiv.org/abs/2611.01977)** — `🤖 Core-Agent` · 🏛️ `2026-11-01` · `arXiv:2611.01977` · _Kuaishou_
  <br>**问题与动机**：传统级联推荐流水线结构固定，难以适应动态变化的用户需求；而现有智能体推荐虽引入推理与工具调用，却普遍缺乏端到端决策控制以及针对推荐失误的系统性归因反思机制。
  <br>**核心方法**：提出自演化智能体框架 EvoRec：Need Agent 融合多级记忆推断用户需求，Planning Agent 动态分配行为延续与需求满足的检索预算并调控重排权重，执行器记录决策轨迹后由动态反思树定位失误并回放验证修复方案，最终将有效修正沉淀为可复用的跨用户策略，实现免参数更新的持续进化。

- **[AutoRSE: Evaluating LLM Agents as Recommendation Engineers for Self-Evolving Recommender Systems](https://arxiv.org/abs/2610.37228)** — `🤖 Core-Agent` · 🏛️ `2026-10-27` · `arXiv:2610.37228` · _USTC · National University of Singapore (NUS)_
  <br>**问题与动机**：尽管基于 LLM 的推荐工程智能体已能自主改进推荐代码，但学界缺乏统一的标准化评测框架与轨迹级剖析，尚不清楚其能力边界及收益究竟源于算法创新还是工程调优。
  <br>**核心方法**：构建覆盖六类典型工业级推荐任务的标准化评测框架 AutoRSE，跨多款前沿 LLM 与智能体执行框架开展轨迹级实证诊断，将修改行为拆解为超参调优、训练策略、模型集成与算法创新等维度，并进一步设计结合前沿研究或专家先验的“想法注入”对照实验以剖析创新瓶颈。

- **[TGR-EvoDAG: A DAG-based Multi-Agent Code Evolution Framework for Generative Recommendation on Tencent](https://arxiv.org/abs/2610.32326)** — `🤖 Core-Agent` · 🏛️ `2026-10-23` · `arXiv:2610.32326` · _Hong Kong Polytechnic University (PolyU) · Tencent · McGill University_
  <br>**问题与动机**：将自动化代码演化用于码本分词、预训练与对齐级联的生成式推荐时，现有方法往往忽视各阶段悬殊的重训算力开销，且易因短视评估误杀需经下游适配才生效的上游改动。
  <br>**核心方法**：提出多智能体代码演化框架 TGR-EvoDAG，将代码演化建模为有向无环图（DAG）以并行维护多分支并融合互补改动；同时引入阶段感知的成本规划器统筹 GPU 时长预算，并通过主动下游协同适配机制在评估上游创新时联调下游模块，从而跨过短期回撤发掘跨阶段收益。

- **[Personal-Agent Mediated Recommendation with Cross-Platform User History](https://arxiv.org/abs/2610.07588)** — `🤖 Core-Agent` · 🏛️ `2026-10-06` · `arXiv:2610.07588` · _UC San Diego (UCSD) · Meta_
  <br>**问题与动机**：当个人智能体利用跨平台历史代用户调整平台推荐排序时，平台原始排序往往编码了智能体不可见的群体强信号，导致介导过程极易出现“盲目覆盖平台结果”的有害改写，亟需平衡挽救与误伤。
  <br>**核心方法**：形式化个人智能体介导推荐任务并构建含代理环境与真实跨平台评测的基准 MediateRec；训练侧提出个人归因介导优化（PAMO），通过反事实掩蔽跨平台历史量化个人支撑度，在保证平台相对价值下界的前提下对排位感知的优势质量进行一阶重分配。

- **[VirusCascade: Hijacking Collaborative Reflection in LLM-Powered Recommender Agents](https://arxiv.org/abs/2609.38270)** — `🤖 Core-Agent` · 🏛️ `2026-09-29` · `arXiv:2609.38270` · _Nanyang Technological University (NTU)_
  <br>**问题与动机**：LLM 智能体推荐借助协同反思动态更新语义记忆，但注入单个智能体的对抗证据会被合理化写入记忆并在多智能体交互中级联放大；传统针对静态流水线的投毒攻击无法利用该循环放大通路。
  <br>**核心方法**：先通过受控漏洞分析揭示协同反思劫持背后的“反思持久性”与“跨智能体传播”两大可利用特性，进而提出黑盒定向推广攻击框架 VirusCascade，联合优化语义攻击面与结构攻击面，诱导目标智能体将恶意物品合理化为广泛偏好叙事并沿交互网络高效扩散。

- **[Self-Evolving Memory for Generative Recommendation](https://arxiv.org/abs/2609.15598)** — `🤖 Core-Agent` · 🏛️ `2026-09-14` · `arXiv:2609.15598`
  <br>**问题与动机**：将传统增量重训练或蒸馏用于生成式推荐时，会在全共享的自回归参数空间内引发“演化冲突”，使不同用户的异质偏好漂移相互挤压，导致主流模式持续吞噬小众长尾偏好。
  <br>**核心方法**：围绕隔离记忆、强化演化与可扩展部署原则提出 LION 框架，在生成式推荐模型中嵌入稀疏 Key-Value 记忆层，通过稀疏激活将不同行为模式的演化路径隔离至不同记忆槽位以消解参数冲突，并设计巩固损失在持续适配中定向强化低频弱势偏好的学习。

- **[Auto-RecSys: Harnessing Autonomous Research Agents for Industry-Scale Recommender System](https://arxiv.org/abs/2609.10922)** — `🤖 Core-Agent` · 🏛️ `2026-09-10` · `arXiv:2609.10922` · _UIUC_
  <br>**问题与动机**：将自主科研智能体落地到工业级大规模推荐模型时面临两大壁垒：单次训练耗时数天导致串行试错极慢，以及复杂配置、脆弱依赖与多日 GPU 任务对高可靠容错执行的要求。
  <br>**核心方法**：构建面向长周期工业实验的自主科研系统 Auto-RecSys，采用跨服务器分布式异步执行、持久化跨会话记忆及“自然语言技能引导推理+确定性脚本保障运维”的认知-过程分离架构；并设计执行与想法双闭环演化机制，通过沉淀排障剧本与反馈迭代实验假设。

- **[EvoReason: Self-Evolving Reasoning Primitive-Guided On-Policy Distillation for Latent Reasoning in Generative Recommendation](https://arxiv.org/abs/2607.29010)** — `🤖 Core-Agent` · 🏛️ `2026-07-31` · `arXiv:2607.29010` · _Kuaishou · Shenzhen University_
  <br>**问题与动机**：潜空间推理虽能将思维链压缩为紧凑连续表征以满足推荐低延迟部署，但直接蒸馏原始文本思维链会因推荐推理路径多变且夹杂大量冗余表达，导致监督噪声大、潜表征迁移低效。
  <br>**核心方法**：提出自演化潜推理框架 EvoReason：先从高质量智能体轨迹中提炼可复用的“推理原语”作为伪工具，引导教师模型生成低冗余、结构化的思维链监督；再构建自演化 on-policy 蒸馏闭环，依据学生潜推理的实际产出动态演化教师的原语推理过程以实现对齐迁移。

- **[RecHarness: A Bandit-Routed Agentic Harness for Self-Evolving Recommender Systems](https://arxiv.org/abs/2607.29241)** — `🤖 Core-Agent` · 🏛️ `2026-07-31` · `arXiv:2607.29241` · _Georgia Institute of Technology · Kuaishou_
  <br>**问题与动机**：使用 LLM 智能体自动迭代推荐模型时，若同时由 LLM 自主决定修改方向并构造具体实验假设，在有限试错预算下极易因盲目发散导致优化轨迹不稳定、算力利用率低。
  <br>**核心方法**：提出老虎机路由的智能体优化框架 RecHarness，将搜索过程解耦为两层：上层多臂老虎机路由器依据历史验证反馈选择下一轮改动方向，下层 LLM 仅在选定方向内提出具体假设并生成可执行代码改动；同时引入 jump-basin 机制在局部优化停滞时触发结构级跳跃探索。

- **[The User Asks, Platforms Compete: How Agentic Recommendation Markets Take Shape](https://arxiv.org/abs/2607.25253)** — `🤖 Core-Agent` · 🏛️ `2026-07-28` · `arXiv:2607.25253` · _Tsinghua University · Tencent_
  <br>**问题与动机**：在用户通过 LLM 智能体先行表达需求、多平台竞争展示的新型市场格局下，候选准入范围扩大虽增加了相关物品曝光机会，却会诱发平台策略性夸大解释与用户注意力稀缺的新矛盾。
  <br>**核心方法**：构建跨三类商品领域的受控 LLM 智能体推荐市场仿真环境，系统模拟用户智能体的需求提问、平台竞价解释生成、跨平台重排与消费决策流程，并重点考察引入“平台历史披露行为—用户后续反馈”跨轮归因问责机制后对准入、注意力分配与用户效用的调控规律。

- **[Position: Recommender Systems Should Move Beyond Platform-Centric Ranking toward Personal Agent-Mediated Recommendation](https://arxiv.org/abs/2609.11942)** — `🤖 Core-Agent` · 🏛️ `2026-07-21` · `arXiv:2609.11942` · _University of North Carolina at Charlotte · Tsinghua University · BUPT (+2)_
  <br>**问题与动机**：传统推荐被窄化为平台侧的物品排序问题，掩盖了平台对候选准入、证据边界与解释口径的垄断控制；未来推荐的深层瓶颈不仅在于偏好建模，更在于由谁掌控证据获取与披露的主导权。
  <br>**核心方法**：作为立场论文，系统界定个人智能体介导推荐（PAMR）新范式，主张将控制中心从平台排序迁移至用户侧个人智能体的跨源证据发现、过滤与披露治理；论文明确了范式边界准则与核心介导决策，并提出围绕效用、可追溯性、曝光与成本的介导中心评测框架。

- **[SR-Agent: An Experience-Driven Agentic Framework for Post-Ranking Strategy Refinement in E-Commerce Recommendation](https://arxiv.org/abs/2607.17719)** — `🤖 Core-Agent` · 🏛️ `2026-07-20` · `arXiv:2607.17719` · _Kuaishou_
  <br>**问题与动机**：工业电商中的后排策略（调控多样性与曝光等）随线上环境演变易逐步老化，传统人工巡检归因与更新周期长、成本高，而现有模拟智能体也未能打通自动化策略精炼的完整线上闭环。
  <br>**核心方法**：提出工业级经验驱动后排策略精炼框架 SR-Agent，通过三模块形成闭环：UserSim 智能体模拟巡检以暴露用户感知坏例，Analysis 智能体将高频坏例提炼为结构化诊断报告，受限策略精炼框架将诊断映射为带边界约束的动作，并经四阶段奖励门控与可逆回滚机制安全上线。

- **[AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems](https://arxiv.org/abs/2606.26859)** — `🤖 Core-Agent` · 🏛️ `2026-06-25` · `arXiv:2606.26859`
  <br>**问题与动机**：工业推荐算法迭代仍受制于人工工程师瓶颈——从提出假设、修改生产代码、线上灰度到 A/B 归因均依赖人力，导致创新速度仅随研发人数线性增长，难以借助算力与历史实验知识实现复利演进。
  <br>**核心方法**：提出生产级闭环多智能体引擎 AgentX：Brainstorm Agent 综合历史实验与外部研究产出可执行提案；Developing Agent 基于代码库生成带多维校验的生产代码；Evaluation Agent 执行带护栏熔断的线上 A/B 实验并沉淀知识；SGPO 层则将轨迹提炼为语义梯度以持续进化智能体自身。

- **[EvoRec: Self Evolving Agentic Recommender Systems](https://arxiv.org/abs/2606.28368)** — `🤖 Core-Agent` · 🏛️ `2026-06-15` · `arXiv:2606.28368` · _Alibaba Group_
  <br>**问题与动机**：现代推荐系统优化高度依赖人工试错，而现有基于 LLM 的自动化方案仅充当代码翻译器，无法跨轮次沉淀方法论，且优化空间受限于预设范围，难以提出结构性创新。
  <br>**核心方法**：提出协同演化的 `Multi-Agent` 框架 EvoRec，由四个智能体构成双轨循环：研究智能体与代码智能体每轮协作迭代推荐模型，同时技能演化器定期从持久化实验记忆中提炼可复用的优化方法论并反哺后续探索，实现模型与优化策略的同步自我演进。

- **[From Hidden Profiles to Governable Personalization: Recommender Systems in the Age of LLM Agents](https://arxiv.org/abs/2604.20065)** — `🤖 Core-Agent` · 🏛️ `2026-04-22` · `arXiv:2604.20065` · _Fudan University · Microsoft_
  <br>**问题与动机**：传统个性化推荐依赖平台内部封闭且用户不可见的用户画像，而在 LLM 助手日益成为用户与数字平台中介的背景下，现有隐式画像范式难以满足跨平台可控、透明与可迁移的个性化需求。
  <br>**核心方法**：提出从“隐式平台画像”转向“可治理个性化”的概念框架，主张使推荐中的用户表征具备可审视、可修改、可携带与可生效特性；文章围绕透明隐私建模、意图翻译对齐、跨领域表征与记忆设计、可信商业化及权属问责机制五大互联研究方向构建系统性分析议程。

- **[AgenticRecTune: Multi-Agent with Self-Evolving Skillhub for Recommendation System Optimization](https://arxiv.org/abs/2604.26969)** — `🤖 Core-Agent` · 🏛️ `2026-04-21` · `arXiv:2604.26969` · _Google / DeepMind_
  <br>**问题与动机**：大规模多阶段推荐系统依赖系统级融合配置来整合各阶段模型输出，但任一模型改动都会导致最优配置失效，且各阶段目标异构、多线上指标相互制衡，使人工调参成本极高。
  <br>**核心方法**：提出由五类专业智能体协同的 `Multi-Agent` 框架 AgenticRecTune：执行者生成多组候选配置并由评论者筛选淘汰，线上智能体自动筹备线上实验并回传结果；同时构建自我演化的技能中心，由洞察与技能智能体协同总结历史反馈、提炼各阶段机理并持续更新调优技能。

- **[SAGER: Self-Evolving User Policy Skills for Recommendation Agent](https://arxiv.org/abs/2604.14972)** — `🤖 Core-Agent` · 🏛️ `2026-04-16` · `arXiv:2604.14972` · _Hong Kong Baptist University · Sun Yat-sen University (SYSU) · Tencent (+1)_
  <br>**问题与动机**：现有 LLM 推荐智能体虽能为不同用户维护个性化语义记忆，却对所有用户共享一套静态系统提示执行推理，导致推荐失误后仅更新偏好记忆而无法修正出错的决策逻辑本身。
  <br>**核心方法**：提出用户策略技能自我演化框架 SAGER，为每位用户维护一份随交互演进的结构化决策原则文档：设计双表征技能架构将丰富的演化载体与极简推理注入解耦，通过增量对比思维链引擎对比采纳与未选物品以诊断推理缺陷并保留先验，最终结合技能增强的列表级推理划定精细决策边界。

- **[Rethinking Recommendation Paradigms: From Pipelines to Agentic Recommender Systems](https://arxiv.org/abs/2603.26100)** — `🤖 Core-Agent` · 🏛️ `2026-03-27` · `arXiv:2603.26100` · _Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：工业界多阶段推荐流水线及单一黑盒大模型均属于静态范式，系统演进高度依赖人工假设与工程调优，在异构数据与多目标业务约束下难以实现可扩展的自主迭代。
  <br>**核心方法**：提出从静态流水线迈向智能体推荐系统 AgenticRS 的架构蓝图：仅将具备功能闭环、可独立评测且拥有可演化决策空间的模块升级为智能体，针对有界与开放设计空间分别引入强化学习与 LLM 方案生成两类自演进机制，并区分个体与组合演化，借助内外分层奖励使局部优化与全局目标对齐。

- **[RecNet: Self-Evolving Preference Propagation for Agentic Recommender Systems](https://arxiv.org/abs/2601.21609)** — `🤖 Core-Agent` · 🏛️ `2026-01-29` · `arXiv:2601.21609` · _Renmin University of China (RUC) · City University of Hong Kong (CityU) · Meituan_
  <br>**问题与动机**：现有智能体推荐系统主要依据显式用户—物品交互记录更新偏好，但交互数据往往稀疏且含噪，难以刻画相关用户与物品之间实时存在的相互影响与动态偏好传导。
  <br>**核心方法**：提出自演化的偏好传播框架 RecNet，分为前向传播与反向优化两阶段：前向阶段通过中心化路由智能体动态整合与分发实时偏好更新，并由接收方借助消息缓存与可优化规则过滤记忆完成选择性吸收；反向阶段模拟多智能体强化学习，利用 LLM 执行信用分配、梯度分析与模块级优化，驱动传播策略持续自我演进。

- **[Open-Ended Autonomous Model Research for Recommendation Systems](https://arxiv.org/abs/2612.16576)** — `🤖 Core-Agent` · `2026-12-10` · `arXiv:2612.16576`
  <br>**问题与动机**：现有科研智能体多依赖单一标量指标驱动模型探索，但在训练代价高昂的推荐系统场景中，标量分数容易将核心创新设想、工程实现、训练配置与评测噪声混为一谈，从而误导后续搜索方向。
  <br>**核心方法**：提出三层假设驱动的自主推荐模型研究系统 RECTHRY：将探索空间分层组织为性能瓶颈假设、具体干预构想与可执行代码配置候选，并以批量并行闭环运行——每轮通过显式建模算子生成协同候选批次并并行评测，将结果作为证据回溯更新假设；同时借助共享谱系图记录跨层演化脉络，支撑跨轮推理与人工干预引导。

- **[EvoUSR: Self-Evolving Expert Teachers for Low-Resource User Simulation in Recommender Systems](https://arxiv.org/abs/2612.13269)** — `🤖 Core-Agent` · `2026-12-08` · `arXiv:2612.13269`
  <br>**问题与动机**：推荐系统上线前常用 User Simulator 评估策略改动，但真实选择标注稀缺导致轻量模拟器监督不足，而直接用通用 LLM 打标会引入行为偏差，逐条校验真值又消耗大量标注成本。
  <br>**核心方法**：提出自我演化的专家教师框架 EvoUSR，将有限的真实反馈转化为冻结教师 LLM 可复用的决策规则：模型结合完整预测上下文重写整套规则，并通过执行验证统计修复与新引入的错误数来筛选优质规则，随后利用该专家教师在海量无标注场景生成的伪标签训练轻量级学生模拟器。

- **[CollabBank: Compact Collaborative Memory for Accurate Federated Recommendation](https://arxiv.org/abs/2611.40811)** — `🤖 Core-Agent` · `2026-11-30` · `arXiv:2611.40811` · _Soongsil University_
  <br>**问题与动机**：联邦推荐需在不集中原始交互数据的前提下跨端共享知识，但现有方法常将异构客户端的协同信号笼统混合而引入无关干扰，且依赖多轮迭代优化导致通信开销高。
  <br>**核心方法**：提出基于紧凑协同记忆库的联邦框架 CollabBank，服务端先利用预训练语言模型的物品语义嵌入划分共享语义物品组，并从相似语义模式的客户端群中提炼独立协同记忆存入记忆库；目标客户端仅需单轮通信发送紧凑查询，服务端即可检索融合相关记忆并返回专属协同信息辅助本地推荐。

- **[Federated Recommender Agents](https://arxiv.org/abs/2610.39289)** — `🤖 Core-Agent` · `2026-10-29` · `arXiv:2610.39289` · _Pohang University of Science and Technology · Sungkyunkwan University_
  <br>**问题与动机**：基于 LLM 的推荐智能体依赖用户推理与记忆实现个性化，但集中访问隐私信息存在泄露风险，而隔离运行又无法借鉴他人经验；如何在不更新参数与不暴露原始历史的前提下，解决“相似情境对应不同选择”的跨端推理筛选难题成为关键瓶颈。
  <br>**核心方法**：提出免参数微调的联邦智能体框架 FedRecAgent，将本地经验编码为“条件—转移—推理（C-T-R）”单元并按条件与状态转移层级聚合，合并相似解释并区分不同抉择的推理逻辑；各客户端同时维护语义记忆与决策记忆，用于表征偏好与条件选择倾向，从而精准检索并筛选适用的外部推理辅助本地推荐。

- **[Delegation Asymmetry in Agentic Recommender Systems: Measuring Two-Sided Receptivity in Online Dating](https://arxiv.org/abs/2608.18058)** — `🤖 Core-Agent` · `2026-08-18` · `arXiv:2608.18058` · _University of Notre Dame_
  <br>**问题与动机**：在线约会等双边匹配平台正兴起由自主 LLM 智能体代用户开启对话的模式，但现有设计普遍忽视了一个核心前提：用户对于“派己方智能体发言”与“接收他人智能体搭讪”的心理接受度并不对等。
  <br>**核心方法**：这项实证与计量研究基于大规模平台用户调研数据，构建了融合等级反应模型与潜变量回归的智能体接受度测量框架，将发送意愿与接收意愿解耦为独立潜构念以量化双向“委托不对称性”；同时通过构造随机配对、互惠准入要求及基于接收意愿路由的多种设计反事实模拟，为智能体匹配系统的披露机制与双边撮合策略提供决策依据。

- **[NOVA: A Verification-Aware Agent Harness for Architecture Evolution in Industrial Recommender Systems](https://arxiv.org/abs/2606.27243)** — `🤖 Core-Agent` · `2026-06-25` · `arXiv:2606.27243`
  <br>**问题与动机**：工业推荐架构演进受制于严格的接口与资源约束，AutoML 局限于预定义搜索空间，而通用代码智能体只检可运行性、忽略推荐语义契约，导致大量无效修改重复试错。
  <br>**核心方法**：提出验证感知的智能体框架 NOVA，将生产架构演化组织为固定评估预算下的多轮搜索：每轮在部署约束下生成候选、过滤语义违规项并排序进行本地测试与离线评估，同时借助轨迹记忆将语义诊断与指标变化提炼为改进方向与禁忌模式，指导后续搜索。

- **[SafeGEO: Understanding Generative Engine Optimization Risks in Recommendation Agents](https://arxiv.org/abs/2606.28356)** — `🤖 Core-Agent` · `2026-06-08` · `arXiv:2606.28356`
  <br>**问题与动机**：生成式引擎优化（GEO）使内容方可通过改写网页提升可见度，然而这可能误导推荐智能体高估有缺陷商品的支持度，导致推荐决策偏离真实用户效用。
  <br>**核心方法**：构建安全性评测套件 SafeGEO，设计多种 GEO 攻击变体与推荐测试场景，用于检验推荐智能体在卖家改写外部文本时是否仍能维持与用户效用一致的生成阶段决策，并进一步分析智能体侧防御设计在抑制有害商品推广上的有效性边界。

- **[ANCHOR: Agentic Noise Creation Framework for Human Simulation and Denoising Recommendation](https://arxiv.org/abs/2606.05621)** — `🤖 Core-Agent` · `2026-06-04` · `arXiv:2606.05621` · _Xidian University_
  <br>**问题与动机**：隐式反馈包含大量噪声且真实数据缺乏显式噪声标注，现有去噪方法依赖无监督辅助信息或手工启发式规则，存在外部成本高、泛化差及误删真实偏好的风险。
  <br>**核心方法**：提出“创建—识别”有监督去噪框架 ANCHOR：先依托推荐器闭环的 User Simulator，结合五类噪声仿真机制与对抗边界精炼主动合成带标签的偏离偏好及边界噪声；再利用生成标签训练融合协同信号与语义表征的参数化识别器，在真实数据中精准识别噪声。

- **[Visual Inception: Compromising Long-term Planning in Agentic Recommenders via Multimodal Memory Poisoning](https://arxiv.org/abs/2604.16966)** — `🤖 Core-Agent` · `2026-04-18` · `arXiv:2604.16966`
  <br>**问题与动机**：依赖长期记忆的 Agentic 推荐系统面临新型持久性威胁：攻击者可在用户上传图像中植入隐蔽触发器，潜伏于记忆中并在后续检索规划时悄然劫持推荐决策。
  <br>**核心方法**：提出防御多模态记忆投毒的双过程框架 CognitiveGuard：借鉴人类双系统认知理论，前端设置基于扩散模型的“系统 1 感知净化器”清洗图像中的隐蔽触发器，后端配备基于反事实一致性检查的“系统 2 推理验证器”审计长期记忆驱动的规划链条以拦截异常推荐。

- **[Neighborhood-Aware Unlearning for Generative Recommendation](https://arxiv.org/abs/2610.27232)** — `📎 Adjacent` · 🏛️ `2026-10-19` · `arXiv:2610.27232` · _Berlin Institute for the Foundations of Learning and Data · Technische Universität Berlin · University of Amsterdam (UvA)_
  <br>**问题与动机**：由于生成式推荐中语义相近物品共享 Semantic ID token，当需要遗忘特定交互或垃圾数据时，常规遗忘更新会因编码共享而意外扰动被遗忘物品语义近邻的预测概率，这种局部退化往往被全局指标所掩盖。
  <br>**核心方法**：揭示了 Semantic ID 推荐遗忘中的局部概率重分布失效机制，并提出近邻感知遗忘方法 NAU：在常规交互级遗忘的基础上，显式约束并调控分配给被遗忘物品 Semantic ID 邻域的概率质量，从而在清除特定训练交互影响的同时保护近邻物品预测效用且不损失全局表现。

- **[Trustworthy Recommendation in the Era of Large Language Models: Opportunities and Challenges](https://arxiv.org/abs/2606.00540)** — `📎 Adjacent` · 🏛️ `2026-05-30` · `arXiv:2606.00540`
  <br>**问题与动机**：推荐系统正转向兼顾鲁棒性、公平性与隐私保护等可信目标并深度融合 LLM，但 LLM 在增强语义理解的同时也引入了新型偏见与幻觉风险，亟需系统梳理其双重影响。
  <br>**核心方法**：本文系统综述了基于 LLM 的可信推荐研究，围绕可信性的六大核心维度提炼出 13 项机遇与 18 项挑战并构建了全新分类体系，同时全面梳理了该领域的常用评测数据集、指标体系及未来开放研究方向。
