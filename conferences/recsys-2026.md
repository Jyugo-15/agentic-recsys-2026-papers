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
  <br>真实推荐场景中用户年龄与兴趣标签等画像常大量缺失，而现有基于 LLM 的方法多依赖外部信息浅层抽取，在稀疏数据下难以准确推理补全。为此作者提出面向稀疏画像推理的基础模型 GRIP，构建三阶段统一训练框架：先在大规模结构化用户数据上持续预训练以建模属性相关性，再结合分解式思维链与迭代自蒸馏进行深度推理，最后通过多维奖励强化学习联合优化事实准确性与推理连贯性。真实基准评测与线上业务部署均表明，GRIP 在缺失属性补全上显著优于现有 LLM 方法，并为下游推荐带来可观业务收益。

- **[Space Efficient Item Embeddings for Large Recommender Systems](https://doi.org/10.1145/3773078.3831890)** — `📎 Adjacent` · _Boston University · Google / DeepMind_
  <br>在百万至十亿级物品目录中，存储大规模物品嵌入面临严峻内存瓶颈，而简单降维或截断词表会加剧流行度偏差并损害长尾物品曝光。作者提出一种按物品流行度分配表征容量的混合嵌入方案：对热门物品采用高维嵌入以刻画精细用户-物品交互，对长尾低频物品则使用压缩表征，从而在严格内存预算下实现全词表覆盖。在公开数据集和大型专有数据集上的实验表明，在同等内存占用下，该方法显著提升了推荐质量（尤其是长尾物品效果），并在保持整体精度的同时改善覆盖率。

- **[Toward Human-Aligned Recommender Systems via Cognitive and Behavioral User Modeling](https://doi.org/10.1145/3773078.3831942)** — `📎 Adjacent` · _Drexel University_
  <br>现有用户建模多依赖静态人格特质，忽略了人类受认知偏差、上下文权衡与不确定性影响的动态决策本质。该博士研究引入认知科学理论，围绕四项方向推进：识别解释行为差异的关键认知属性、结合经典模型与 LLM 推理进行表征、探索从 RetailRocket 数据反推认知属性，并通过人类研究检验感知对齐与满意度提升。整体旨在突破静态偏好假设，构建认知对齐的以人为本推荐系统。

- **[TransAct V2: Production System for Lifelong User Sequence Modeling at Scale](https://doi.org/10.1145/3773078.3831868)** — `📎 Adjacent` · _Pinterest · OpenAI_
  <br>在 CTR 预测中建模万级用户行为序列面临 Transformer 二次方计算复杂度、随序列与候选数膨胀的存储通信开销及监督信号微弱等难题。为此，作者推出服务 Pinterest 超 6.3 亿用户的生产排序模型 TransAct V2，通过带请求级去重与 int8 量化的双路径架构将日志成本降至 1%，利用融合 Triton 核与锁页内存管理实现 250 倍 p99 延迟优化。此外，模型引入 Next Action Loss 为序列编码提供直接监督，线上部署显著提升了用户互动与推荐多样性，相关推理优化已开源。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（13 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[A Design-Space Approach to Robust Agentic Conversational Recommendation](https://doi.org/10.1145/3773078.3831946)** — `🤖 Core-Agent` · _University of Pisa_
  <br>当前 Agentic 对话推荐常以整系统评估，增益难归因于具体设计，且 User Simulator 多预设明确需求而忽略偏好模糊用户。该博士研究采用三阶段设计空间方法：构建受控设计空间分析单组件作用、剖析跨架构与领域普适的关键因子，并将全谱系仿真与真实用户对照校准以界定仿真可信度。目前第一阶段已完成，旨在沉淀助推模糊需求决策的稳健设计准则。

- **[A Self-Triggered Agentic Push Recommendation System](https://doi.org/10.1145/3773078.3831932)** — `🤖 Core-Agent` · _ByteDance · Peking University (PKU)_
  <br>推送系统需在算力约束下决策“是否及何时推送”，现有预规划与固定轮询难以兼顾实时性与开销。论文提出已在抖音十亿用户落地的自触发系统 STEPS，通过 Decision Transformer 规划与执行双 Agent 协同调度唤醒时机与发送策略，并引入轻量过滤 Agent 抑制异常并控算力。线上 A/B 显示 STEPS 提升活跃天数 0.2843%、降低关闭率 1.9089%，并削减 79.42% 开销。

- **[Bootstrapping Conversational Recommendation Agents At Spotify: Synthetic Data Generation and Self-Improvement Loops](https://doi.org/10.1145/3773078.3831910)** — `🤖 Core-Agent` · [`arXiv:2609.30297`](https://arxiv.org/abs/2609.30297) · _Spotify_
  <br>对话式推荐 Agent 在冷启动上线前缺乏真实交互数据，如何优化 Agent 规划（即工具选择、排序与调用）尤为困难。作者在 Spotify 提出多轮合成数据生成与自改进闭环：先将单轮提示词转化为拟真多轮用户-Agent 对话以支持上线前系统评测，再结合评测反馈将基于方差的对比优化与编码 Agent 迭代修补融合，自动定位并修复规划与 Tool Use 错误。该框架在高度优化的人工提示词基础上再提升 8% 质量；Spotify 线上 A/B 测试显示，相较仅支持会话微调的旧体验，用户收听时长提升 14%、周活提升 5%、跳过率下降 5%。

- **[Choosing What Matters: Query-Aware Multimodal Routing for Conversational Recommendation](https://doi.org/10.1145/3773078.3831803)** — `🤖 Core-Agent` · _Sungkyunkwan University_
  <br>对话推荐可利用结构化图谱、协同、文本与视觉等多模态证据，但传统固定融合方式无法根据每轮对话动态调整各类证据权重。基于 MSCRS，作者提出查询感知多模态路由模型 QAMR-CRS，根据对话上下文与提及实体预测模态权重，在实体粒度上动态路由知识图谱、共现、文本及图像相似性证据并转化为提示前缀。在 10 个随机种子的受控实验中，QAMR-CRS 在 ReDial 的 Recall@10/50 与 NDCG@10/50 及 INSPIRED 的 Recall@50 上均显著超越 MSCRS 复现基线，消融证实增益主要来自查询依赖路由。

- **[Conversational Recommendation over Live E-Commerce Catalogues with Self-Refreshing Retrieval](https://doi.org/10.1145/3773078.3841297)** — `🤖 Core-Agent` · [`arXiv:2608.27006`](https://arxiv.org/abs/2608.27006)
  <br>现有 LLM 对话推荐多在静态索引上评测，难以应对真实电商目录持续上新、下架与调价的变化。系统提出商户无关的多轮导购架构，核心通过商品级哈希比对驱动自刷新检索器，仅增量同步变更条目而免于全量重建索引。对话层仅由 LLM 负责意图识别与偏好引导，检索、重排与多样性选择由专用模块执行。WhatsApp 演示验证了目录更新可随同步即时生效。

- **[Forward and Outward: From Aggregate to Individual and Towards Human Understanding in Conversational Recommendation](https://doi.org/10.1145/3773078.3831807)** — `🤖 Core-Agent` · _Microsoft_
  <br>基于 LLM 的对话推荐系统（CRS）正遭遇结构性瓶颈：多轮深层引导反而伴随召回-精细度不对称引发的精度下降，常用指标与用户主观满意度几乎无相关性，且现有评测体系存在可靠性缺陷与基准偏差。这篇前瞻论文提出沿“向前”与“向外”双轴破局：向前指从只建模偏好内容转向理解用户通过语言缓和、对话风格与动机表达偏好的方式，并从群体聚合评测转向个体级评估；向外指引入心理语言学、语用学、行为经济学与认知科学以解析隐含意图及交互中动态建构的偏好。作者主张将心理语言学与认知科学的交叉作为起点，推动系统把用户作为完整的人来建模而非静态属性集合。

- **[Interaction Modality and Trust: Investigating System-Driven Conversational Recommendation and Faceted Search](https://doi.org/10.1145/3773078.3831813)** — `🤖 Core-Agent` · _University of Vienna · TU Wien_
  <br>相比电商中常用的分面搜索（Faceted Search），系统驱动的对话推荐系统（CRS）的交互模态如何影响用户信任尚缺乏对照实证。该研究通过 144 名参与者的组间用户实验，在功能等价前提下对比系统驱动 CRS 与分面搜索，分离交互模态的独立影响。结果发现，跨条件下感知可解释性与信任强相关、拟人化与信任弱相关，但两种系统的信任、可解释性及拟人化无显著差异；相反 CRS 用户报告的感知控制感显著更低，揭示了系统主导结构在保障对话安全时牺牲用户自主权的设计权衡。

- **[Melo: A Production LLM-Powered Music Recommendation Agent](https://doi.org/10.1145/3773078.3831935)** — `🤖 Core-Agent` · [`arXiv:2607.23718`](https://arxiv.org/abs/2607.23718) · _NetEase · Hangzhou Dianzi University_
  <br>工业级 LLM 音乐推荐智能体落地的核心瓶颈在于错误恢复，易出现脱离曲库索引的实体幻觉及过度约束导致的长尾退化。该文介绍部署于网易云音乐的 Melo 智能体，采用五节点确定性状态图与提示词策略编排异构工具。Melo 利用生产检索索引实现推理时实体接地以拦截错误实体，并通过反思式重试（reflective retry）将工具链失败原因反馈至规划步以动态修正约束。一月期线上 A/B 测试实现核心歌单留存提升超 2 pp、互动时长增超 1 分钟，离线评测使实体误识别率降 7.8 pp 且反思重试流程恢复率达 59%。

- **[Personalized Recommendation Tool Learning via Autonomous Language Agents](https://doi.org/10.1145/3773078.3831794)** — `🤖 Core-Agent` · [`arXiv:2607.19739`](https://arxiv.org/abs/2607.19739) · _University of Illinois Chicago · Microsoft · State Key Laboratory of Software Development Environment (+1)_
  <br>现有基于 LLM 的推荐智能体受限于幻觉问题与上下文长度瓶颈，难以直接胜任面向海量候选集的全排序推荐任务。为通过架构设计而非改造模型本身来突破上述局限，论文提出基于记忆的个性化推荐工具学习框架 PRTA。该框架令自主语言智能体担任中央规划器进行高层推理与个性化工具选择，同时将大规模行为模式建模与全排序打分交由多个传统推荐模型作为工具执行；此外还设计了反思机制，使智能体依据用户画像与候选列表评估并比较各工具表现。在三个公开数据集上的广泛实验证明，PRTA 在提升全排序推荐性能方面显著优于传统推荐模型及现有 LLM 基线。

- **[Shape Your Feed: An LLM-based Agentic System for Conversational Recommendation](https://doi.org/10.1145/3773078.3831877)** — `🤖 Core-Agent` · [`arXiv:2608.06632`](https://arxiv.org/abs/2608.06632) · _Meta_
  <br>工业推荐系统普遍依赖被动排序范式从隐式行为推断偏好，难以响应用户的显式自然语言表达与实时流控需求。该文提出基于 LLM 的智能体推荐系统 Shape Your Feed（SYF），通过三层架构实现实时多模态协同策展：Perception Flow 解析文本、语音与 UI 交互意图；Serving Flow 基于持久化 Semantic Profile 进行实时智能体精排与剪枝；Self-Evolution Flow 借助 DPO 与 LLM-as-a-Judge 集成对齐人类判断。离线对齐评分模块准确率达 98.85%，大规模生产流量线上 A/B 测试表明 SYF 显著提升了信息流相关性与用户满意度。

- **[WiseFood: A Multi-Task Conversational Recommender for Trustworthy, Integrated, and Personalized Dietary Guidance](https://doi.org/10.1145/3773078.3841272)** — `🤖 Core-Agent` · _Athena Research and Innovation Center In Information Communication & Knowledge Technologies · Université libre de Bruxelles_
  <br>现有饮食推荐系统常将营养建议、食谱推荐与膳食规划割裂处理，难以提供可信且持续个性化的整合式指导。本文演示知识增强的多任务对话推荐系统 WiseFood，依托统一知识库与家庭感知用户记忆打通三大界面：循证营养顾问 FoodScholar、个性化食谱适配 RecipeWrangler 与膳食规划 FoodChat。系统结合膳食指南实现知识感知重排与循证解释，并在交互中持续更新用户画像。

- **[scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface](https://doi.org/10.1145/3773078.3831851)** — `🤖 Core-Agent` · _Intuit_
  <br>推荐算法研究与落地常因排序、老虎机、增益建模与序列范式工具割裂而受阻，且缺乏对话式构建接口。本文开源三层解耦推荐库 scikit-rec 与配套智能体 scikit-rec-agent，前者以统一 API 整合五大范式及 IPS、DR 等七类评估器，后者经 15 个工具实现自然语言驱动建模。其内部版已在 Intuit 服务 15 个百毫秒延迟线上业务超三年，且与 OBP 达成浮点对齐。

- **[LLM Reasoning for Subjective Tasks: Failure Modes, Mitigation, and Dynamic Reasoning Routing](https://doi.org/10.1145/3773078.3831929)** — `📎 Adjacent` · _Duke University · Netflix_
  <br>在缺乏二元客观标准的推荐质量与安全主观审核中，基于客观数学任务的 RLVR 训练范式常失效，甚至引发模型放弃推理转而启发式猜测的“推理坍塌”现象。作者在生产推荐平台的四项真实审核任务上评估了闭源与开源模型，提出一种条件长度惩罚后训练算法，将审核准确率与有界推理长度耦合，从而遏制推理坍塌并恢复性能。针对 1500 个合成人设导致准确率波动近 0.38 macro-F1 的现象，论文进一步提出上下文对齐人设的动态推理路由中训练架构以消除推理风格失配。实证结果证实刚性数学推理链会损害主观审核表现，而所提算法与动态路由架构兼顾了当下算法修补与长期对齐蓝图。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（36 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[BiLPR: Bidirectional Teacher-Student Agent Interaction for Context-Aware Learning Path Recommendation](https://doi.org/10.1145/3773078.3831772)** — `🤖 Core-Agent` · _PLA Army Engineering University · USTC_
  <br>现有学习路径推荐多采用单向静态“学生—习题”匹配，既缺乏反馈闭环，也难以感知实时认知状态与知识结构等动态上下文。论文提出双向师生 Agent 交互框架 BiLPR：Teacher Agent 融合领域知识图谱与语义推理挖掘上下文并动态调适策略，Student Agent 模拟认知演化并实时反馈，构成“推荐—反馈—反思”闭环。在 Junyi 与 ASSIST2009 教育数据集上，BiLPR 显著优于各类基线。

- **[Addressing Cross-Stage Decoupling of Semantic and Collaborative Signals in Generative Recommendation](https://doi.org/10.1145/3773078.3831736)** — `📎 Adjacent` · [`arXiv:2609.13678`](https://arxiv.org/abs/2609.13678) · _Kuaishou_
  <br>现有生成式推荐的两阶段流程存在跨阶段信息解耦问题：分词阶段偏重文本语义而缺少协同交互对齐，生成阶段基于交互重嵌码本索引时又易丢失原始语义先验。为此，该文提出通用框架 SCRec 进行双向信息补充：首先设计协同增强分词机制，无需额外对齐任务即可将文本化协同信号显式注入语义分词；其次引入语义引导生成，在生成阶段动态融合语义先验与可学习码本嵌入；最后通过流形对齐消弭离散码本索引空间与稠密连续语义空间间的几何失配。大量实验验证 SCRec 以极低的额外训练与推理成本显著提升了生成式推荐的准确性、鲁棒性与泛化性。

- **[Beyond Fixed Depths and Widths: Optimizing Textual Decoding Tries in LLM-based Generative Recommendation](https://doi.org/10.1145/3773078.3831786)** — `📎 Adjacent` · [`arXiv:2607.16633`](https://arxiv.org/abs/2607.16633) · _Michigan State University · Snap_
  <br>基于文本词项 ID 的 LLM 生成式推荐依赖解码前缀树上的受限束搜索，但现有研究普遍忽略了前缀树自身结构设计对搜索成功率的制约。为此，论文从解码前缀树优化视角提出联合设计词项 ID 与树结构的框架 BONSAI。通过理论与实证分析，作者总结出可变自适应 ID 长度与浅层受限分支因子两大理想特性，并抽取具推荐信息量的元数据词汇结合最小集合覆盖算法递归构建满足该特性的前缀树。实验表明 BONSAI 较现有最优基线取得最高 21.6% 的相对提升，且所提结构原则可泛化增强其他词项 ID 生成方法的性能。

- **[Beyond Index-Only RoPE: Integrating Time and Order for Generative Recommendation](https://doi.org/10.1145/3773078.3831831)** — `📎 Adjacent` · _University of Maryland, College Park_
  <br>生成式推荐中的位置蕴含序列顺序与实际挂钟时间双重语义，但标准 RoPE 仅捕获序号，而现有方法多依赖额外嵌入或相对注意力偏置来注入时间信号。为在旋转位置编码中同时保留二者优势，作者提出时间与顺序融合的旋转编码家族 TO-RoPE，并探索了早期融合、按维度拆分及按注意力头拆分三种轻量级变体。其核心洞见在于早期融合易导致时间与顺序信号在同一旋转平面内相互干扰，而拆分分配策略能提供更清晰的归纳偏置。在公开与专有工业数据集上的实验表明，TO-RoPE 持续优于绝对位置编码、相对偏置及单一信号源 RoPE 基线。

- **[CoFiRec: Coarse-to-Fine Tokenization for Generative Recommendation](https://doi.org/10.1145/3773078.3831740)** — `📎 Adjacent` · _UIUC · Meta · UC San Diego (UCSD)_
  <br>现有生成式推荐通常将异构物品属性压缩为单一潜表示后再量化为离散 token，掩盖了语义层级结构并难以刻画用户从宽泛到具体的偏好演化。为此，论文提出由粗到细的生成式推荐框架 CoFiRec，将物品信息显式划分为高层类目、细粒度文本与协同信号等多级语义。其核心 CoFiRec Tokenizer 在保留层级顺序下独立量化各级语义，并引导自回归解码由粗到细逐级生成物品 token 以匹配用户意图精化过程。在多个公开基准与骨干模型上的实验表明 CoFiRec 持续优于现有基线，理论分析亦证明层级结构化分词能降低生成物品与真实目标间的期望差异。

- **[CoSID: Concept-Conditioned Semantic-ID Decoding for Efficient Generative Recommendation](https://doi.org/10.1145/3773078.3841283)** — `📎 Adjacent` · _National Research University Higher School of Economics_
  <br>标准自回归 Semantic ID 接口（SID-AR）不仅将 T 个历史物品膨胀为 TK 个 token，更在束搜索解码每一步重复穿越完整骨干网络，导致推理吞吐受限。对此，论文提出概念条件化的高效解码框架 CoSID，将解码解耦为历史编码与轻量级生成两阶段。CoSID 仅单次运行骨干网络将交互历史编码为紧凑的下一物品概念表征，随后把整个基于前缀树约束的束搜索过程完全下放给带 KV 缓存的轻量级解码器执行，使解码耗时几乎与骨干深度无关。在全球时间划分下的四个数据集实验显示，CoSID 在匹配或超越基线精度与目录覆盖率的同时，于束宽 100 和 1000 时分别实现了高达 6.2 倍与 7.3 倍的吞吐提升。

- **[Coarse-to-Fine Long-term Interest Modeling for Generative Recommendation](https://doi.org/10.1145/3773078.3831769)** — `📎 Adjacent` · [`arXiv:2602.05663`](https://arxiv.org/abs/2602.05663) · _Tsinghua University · BUPT · Kuaishou_
  <br>受限于注意力机制的二次复杂度，现有生成式推荐多局限于短序列，且将 SIM 迁入生成式场景时忽视了 SID 前缀定粗类目、后缀定具体物品的层级差异。为此，论文提出面向长期兴趣建模的粗到细生成框架 GLASS，针对 SID 前后缀差异化注入长周期用户信号。生成 SID 前缀时，SID-Tier 模块将长期交互映射为统一兴趣向量并融合候选语义码交叉特征；生成后缀时，语义硬搜索以已生成粗粒度 SID 为动态键检索相关历史，再经自适应门控融合校准细粒度轨迹。在 TAOBAO-MM 与 KuaiRec 上的实验及短视频平台两周线上 A/B 测试均证实 GLASS 显著提升了推荐质量。

- **[Codebook-Based Semantic IDs in Generative Recommendation: Enabling Interface, Emerging Bottleneck](https://doi.org/10.1145/3773078.3831806)** — `📎 Adjacent` · [`arXiv:2611.40864`](https://arxiv.org/abs/2611.40864) · _National Research University Higher School of Economics_
  <br>基于码本的 Semantic ID（SID）虽使生成式推荐得以实现目录级低基数生成，却也使物品表征稳定性与对齐问题成为当前制约该范式发展的核心瓶颈。本文系统审视了“RQ-VAE 或 K-means 量化分词+生成器解码”这一经典两阶段范式，指出单一 SID 尚难同步满足行为相似性保持、长尾保护、目录漂移适应及与 LLM 对齐等多重需求。作者将现有文献矛盾归纳为目标失配、身份与共享张力、动态场景静态码、LLM 对齐税及服务反馈缺失五大裂痕，并论证了 SID 效用的状态依赖性。文章最后提出面向推荐原生的分词、自适应身份、显式对齐协议与服务协同设计等未来研究议程。

- **[DPGR: Dual-Domain Spatiotemporal Generative Retrieval for Intent-Aware Local Life Service Recommendation](https://doi.org/10.1145/3773078.3831742)** — `📎 Adjacent` · _Meituan_
  <br>本地生活服务推荐（LLSR）同一会话内的内容浏览与 POI 交互源自同一潜在意图，但现有生成式检索方法常独立建模两域信号。该文提出双域时空生成式检索框架 DPGR，通过时空状态条件 token 建模在编码器多层注入动态上下文以自适应重加权偏好。DPGR 对双域行为量化学习离散意图码并预测 top-K 意图，随后经并行 ANN 独立召回候选以在不增延迟下提升覆盖。大众点评线上 A/B 测试显著提升内容访问（+1.486%）与观看时长（+1.015%），并带动 POI 点击（+0.527%）与收藏（+5.209%）增长。

- **[Distribution-Level Contrastive Supervision for Generative Recommendation](https://doi.org/10.1145/3773078.3831770)** — `📎 Adjacent` · _USTC · CUHK · National University of Singapore (NUS)_
  <br>现有生成式推荐主要依赖离散编码预测作为训练信号，忽略了分词器（tokenizer）天然产出的软分配概率信息，限制了语义迁移与整体优化。作者提出分布级监督方案及即插即用对齐框架 SODA，将多层码本概率视为软语义目标，在不改变解码阶段的前提下，采用 BPR 风格的对比目标将推荐模型表征与目标侧分布表征对齐并拉开负样本距离。在多个真实基准上的实验表明，SODA 能够以细粒度语义监督持续增强多种生成式推荐架构的性能。

- **[Do SID Alignments Help Generative Recommendation? A Research and Practice Note on OpenOneRec Diagnostics](https://doi.org/10.1145/3773078.3841246)** — `📎 Adjacent` · _Tsinghua University_
  <br>该研究围绕生成式推荐中 Semantic ID（SID）对齐的有效性问题展开实证与诊断分析。文章以 OpenOneRec 为诊断对象，探讨并总结 SID 对齐机制在生成式推荐研究与工程实践中的实际作用。（官方索引暂缺原文摘要）

- **[Don't Waste the Last Token: A Quantizer-Agnostic Quality Boost from Semantic ID Collision Resolution](https://doi.org/10.1145/3773078.3841287)** — `📎 Adjacent` · _National Research University Higher School of Economics_
  <br>生成式推荐将物品映射为离散 Semantic ID 时，RQ-VAE 等算法易产生编码冲突，而传统在末位追加递增序号的消歧法浪费了码本容量。该文保持量化器、模型与 ID 长度不变，将末尾消歧 token 替换为兼具唯一标识与内容或协同信息的有效信号。跨多数据集实验表明，仅凭该量化器无关的冲突消歧策略，即可低成本获得最高达 +12.7% 的 NDCG@10 推荐增益。

- **[EGR: Embedding-Native Generative Retrieval with a Shared LLM](https://doi.org/10.1145/3773078.3831916)** — `📎 Adjacent` · _Snap_
  <br>大规模推荐与广告中的生成式检索常受限于 Semantic ID 量化与可变词表接地难题，或因物品编码器与查询生成器分离训练而削弱用户-物品对齐。该文提出 Embedding-Native 生成式检索框架 EGR，利用单一共享 LLM 在同一嵌入空间内从元数据学习物品表征、从交互历史学习用户查询表征。物品直接索引为稠密向量，并通过联合对比训练聚合相关物品、对齐查询与目标物品。EGR 在 Amazon Reviews 上超越现有基线，在 Snap DPA 上展现出良好扩展性与冷启动及多模态增益，线上部署实现 +2.91% 转化率提升。

- **[Empowering Cross-Domain Sequential Recommendation with Hybrid Tokenization and Serial-Parallel Decoding](https://doi.org/10.1145/3773078.3831777)** — `📎 Adjacent` · [`arXiv:2607.28659`](https://arxiv.org/abs/2607.28659) · _City University of Hong Kong (CityU) · ByteDance_
  <br>现有跨领域序列推荐（CDSR）引入生成式推荐范式后，常面临分词阶段忽视跨域协同相关性以及生成阶段依赖束搜索导致推理延迟过高两大瓶颈。该文提出高效生成框架 GenCDSR，在分词阶段设计跨域混合分词机制，通过多塔架构结合层次共享-专有码本及细粒度码本同时捕捉跨域共性与域内差异。在解码阶段利用层次 Semantic ID（SID）结构开发跨域串并行解码策略，在保持生成一致性的同时实现部分并行加速。在三个公开数据集上的实验表明，GenCDSR 相比 SOTA 基线平均准确率提升 1.5%，同时推理延迟大幅降低 85.1%。

- **[Fusion AutoEncoder: Feature-Grounded Embeddings for Products with Mixed Structured Attributes](https://doi.org/10.1145/3773078.3841259)** — `📎 Adjacent`
  <br>工业商品库混杂类别、数值、多值属性与缺失字段，导致表征难复用且大文本编码器刷新成本高。论文提出掩码自编码架构 Fusion AutoEncoder，通过特征专属编码器、残差融合、缺失感知掩码与轻量重构头恢复完整特征，生成紧凑且属性扎根的表征。在酒店预订与 Amazon Appliances 评测中，该表征在低部署开销下显著优于结构化文本嵌入，提升了近邻保真度与双塔排序效果。

- **[Generative Spatiotemporal Intent Sequence Recommendation via Implicit Reasoning in Amap](https://doi.org/10.1145/3773078.3831861)** — `📎 Adjacent` · [`arXiv:2605.28888`](https://arxiv.org/abs/2605.28888) · _Alibaba Group_
  <br>面向真实时空依赖场景的 Generative Spatiotemporal Intent Sequence Recommendation（GSISR）要求生成逻辑连贯且物理可执行的意图序列，但 LLM 直接上线存在推理延迟高与时空上下文失配问题。为此，该文在高德地图提出轻量生成框架 GPlan，通过 Progressive Implicit CoT Distillation 将显式思维链推理压缩至预留潜变量 token，在低延迟约束下让小模型继承复杂规划逻辑。同时设计 Spatiotemporal Counterfactual DPO，利用反事实上下文-规划对提升时空敏感度并减少不可行方案。离线实验与线上 A/B 测试表明 GPlan 显著改善了序列连贯性与上下文响应能力，代码与匿名数据集已开源。

- **[Hypothesis-Driven Shelf Generation for Personalised Recommendation](https://doi.org/10.1145/3773078.3831914)** — `📎 Adjacent` · _Spotify_
  <br>现代推荐系统常以货架（shelves）形式组织主题内容，但生产环境普遍依赖人工模板搭配专用检索逻辑，难以规模化覆盖用户的长尾个性化品味。该文为 Spotify Home 提出内容假设驱动的货架生成系统，以描述个性化货架内容的自然语言假设替代固定模板，并拆解为假设生成、曲库履约、货架对齐与离线服务四阶段流水线。该解耦架构支持独立优化规划与检索，支持基于受限生成式检索实体匹配、LLM-as-a-Judge 离线评估及将前沿 LLM 行为蒸馏至轻量模型。离线分析与随机曝光早期线上评估显示，该方法显著扩展了个性化货架供给，在部分场景下取得与强现有货架相当且随内容类型变化的互动表现。

- **[MDGR: Masked Diffusion Generative Recommendation](https://doi.org/10.1145/3773078.3831862)** — `📎 Adjacent` · _Alibaba Group · Wuhan University_
  <br>传统基于 Semantic ID 自回归解码的生成式推荐受限于局部单向依赖建模、固定解码顺序假设及低效的串行推理瓶颈。对此，论文提出掩码扩散生成式推荐框架 MDGR，从词表、离线训练与在线推理三方面重构流程。MDGR 采用并行 codebook 奠定扩散生成结构基础，在训练阶段沿时间与样本维度自适应构建掩码监督信号，并在推理阶段设计基于预热的两阶段并行解码策略以加速 SID 生成。在多个公开与工业级数据集上 MDGR 击败了 13 个主流基线，且在阿里巴巴在线广告平台部署后实现了 1.20% 的收入提升。

- **[Not All Branches Are Equal: Adaptive Semantic ID Construction for Generative Recommendation](https://doi.org/10.1145/3773078.3831756)** — `📎 Adjacent` · [`arXiv:2611.11549`](https://arxiv.org/abs/2611.11549) · _Ben-Gurion University of the Negev_
  <br>现有生成式推荐多通过残差或层次向量量化构建 Semantic ID，默认各层 token 语义独立，与模型实际学习的条件前缀树状层次结构存在失配。为此，该文提出自顶向下的分裂聚类方法 Adaptive Silhouette Tree（AST），将 Semantic ID 构建为树结构路径。与固定分支数不同，AST 在每个节点通过最大化轮廓系数动态决定分支数，从而在稠密区域细分、在均质区域紧凑聚合，并引入带最小概率质量约束的变体以强化长尾物品监督。在五个不同规模与领域的 Amazon Review 数据集上，AST 显著优于强基线，验证了对齐内在层次结构可提升推荐效果。

- **[PCP-Decoding: Training-Free Personalized Category-Relative Popularity Calibration for Generative Retrieval](https://doi.org/10.1145/3773078.3841288)** — `📎 Adjacent` · _JD.com · Zhejiang University (ZJU)_
  <br>该研究聚焦生成式检索中的流行度偏差校准问题，探索名为 PCP-Decoding 的免训练个性化类目相对流行度校准方法。其核心研究方向是在无需额外训练的前提下，结合个性化与类目相对维度对生成式检索的流行度进行校准。（官方索引暂缺原文摘要）

- **[PLAIN: An Explainable Generative Search System Enhanced by Multi-granularity Semantic Alignment](https://doi.org/10.1145/3773078.3831884)** — `📎 Adjacent` · _Kuaishou_
  <br>现有工业生成式搜索（GS）生成的 Semantic ID 缺乏明确语义对应导致码本可解释性差，且非结构化码本构成全连接搜索空间使解码路径高度纠缠。为此作者提出 PLAIN，集成多阶段码本构建（MCC）与统一生成式检索（UGR）：MCC 利用 LLM 生成的分类体系与元数据，分别以硬分配与软分配构建可解释的层级主题路径；UGR 通过对称上下文编码器（SCE）结合知识蒸馏与半监督层级量化将查询和物品对齐至结构化标签空间。大规模实验与快手线上搜索系统 A/B 测试验证，PLAIN 显著提升了用户互动与内容消费指标。

- **[Purifying Interaction Sequences: Topology-Aware Spectral Denoising for Side-Information Integrated Sequential Recommendation](https://doi.org/10.1145/3773078.3831773)** — `📎 Adjacent` · _Hunan University_
  <br>该论文聚焦融合辅助信息的序列推荐任务，探讨如何净化用户交互序列中的噪声干扰。其核心研究方向为拓扑感知的谱域去噪方法，旨在提升序列交互与辅助信息融合建模的鲁棒性。（官方索引暂缺原文摘要）

- **[RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation](https://doi.org/10.1145/3773078.3831821)** — `📎 Adjacent` · [`arXiv:2607.12945`](https://arxiv.org/abs/2607.12945) · _University of Glasgow · The Ohio State University · Carnegie Mellon University (CMU) (+1)_
  <br>现有基于推理时计算扩展的序列推荐方法将推理与预测耦合在单一 d 维状态中，限制了推理深度且常依赖复杂的多阶段强化学习流程。为此，论文提出无需强化学习的递归推理框架 RecRec，通过上下文压缩器与递归推理器两阶段有监督训练实现推理与预测的解耦。上下文压缩器借助兴趣多样性正则化将骨干隐藏状态蒸馏为一组表征不同行为维度的潜兴趣向量，递归推理器则在独立中间潜空间中利用深度监督对多向量兴趣进行多步迭代精炼，从而支持推理阶段无需重训即可自由调节推理深度。在四个真实数据集上，RecRec 不仅击败了主流推理增强方法，还在其中三个数据集上展现出超越训练深度的持续推理外推增益。

- **[RecTemp: Temporal Reasoning in Recommendation Systems](https://doi.org/10.1145/3773078.3831724)** — `📎 Adjacent` · _University of Haifa · LinkedIn · Ben-Gurion University of the Negev_
  <br>用户偏好、意图、行为与上下文随时间持续演化，精准捕捉长短期动态并开展时序推理是推荐系统跨电商、媒体、出行与金融等场景的基础挑战。RecTemp 2026 研讨会顺应 LLM 与基础模型融入序列历史与时变特征的趋势，搭建了专注推荐系统时序信息建模、分析与利用的学术工业交流平台。研讨会重点涵盖序列与会话推荐、时间感知学习、动态用户画像、时序上下文融合、跨领域时序模式及 LLM 推荐系统的时序推理等前沿议题。

- **[SAGE: Sequence-level Adaptive Gradient Evolution for Generative Recommendation](https://doi.org/10.1145/3773078.3831745)** — `📎 Adjacent` · _Xiaohongshu_
  <br>生成式推荐采用 GBPO 进行强化学习对齐时，其基于单样本的静态裁剪边界无法感知稀有正样本价值、低多样性负列表及多目标奖励分辨率，形成静态边界瓶颈。对此，作者提出保持 OneRec 架构与先 SFT 后 RLHF 范式的优化器 SAGE，将静态边界替换为列表感知的自适应裁剪代理目标。该机制以序列级几何平均比率控制列表更新，依据优势符号与列表多样性动态设定正负自适应边界，并通过先解耦再聚合的优势函数保留多目标区分度。仅替换优化器后，OneRec-SAGE 在保持 top-K 精度的同时，于 Amazon 数据集上将离线冷启动召回提升 89.9%–101%、多样性提升约 11%，并在 RecIF-Bench 上展现一致的超越精度收益。

- **[SequenceO1: End-to-End Ultra-Long (100K) Sequence Modeling in Recommendation with Low-Rank Caching](https://doi.org/10.1145/3773078.3831864)** — `📎 Adjacent` · [`arXiv:2609.08443`](https://arxiv.org/abs/2609.08443) · _ByteDance_
  <br>短视频推荐需利用高达十万乃至百万级的超长用户历史，但现有端到端交叉注意力模型（STCA）计算开销随序列长度线性增长，在严苛延迟与吞吐预算下难以落地。对此，论文提出已在抖音全量部署、支持 100K 级端到端建模的框架 SequenceO1。模型层面，Sketch Attention（SA）利用可学习原型与原型级归一化将超长历史压缩为仅依赖用户的定长草图，再联合最近 10K 序列的 STCA 与草图 STCA 进行双尺度融合；系统层面，通过训练侧局部 KV 缓存复用用户草图、多请求用户级批处理及融合 FlashSA 算子大幅消除重复序列计算。软硬协同优化使 100K 级端到端建模在生产环境落地，并为迈向百万级序列提供了可扩展路径。

- **[Structuring and Tokenizing Distributed User Interest Context for Generative Recommendation](https://doi.org/10.1145/3773078.3831928)** — `📎 Adjacent` · [`arXiv:2606.20554`](https://arxiv.org/abs/2606.20554) · _UIUC · Meta_
  <br>生成式推荐在联合建模用户行为图上下文与物品语义时面临瓶颈：图方法受限于扩展性或局部视野，而语义量化多依赖启发式规则且缺乏显式监督。该文提出可扩展框架 G2Rec，首先构建仅含 O(M log M) 条边的稀疏化物品共现图作为底层结构，再设计时间复杂度为 O(ρ M log M) 的软聚类算法提取分布式兴趣原型，最后将兴趣原型、物品兴趣画像与交互物品共同 tokenization 以训练生成式序列推荐模型。该设计无需真实兴趣标签即可全面刻画用户兴趣上下文，多业务场景线上部署及公开数据集实验均证明 G2Rec 优于现有方法。

- **[The Text on the Creative: An Under-Exploited Ranking Modality for Short-Form Video Ads](https://doi.org/10.1145/3773078.3831887)** — `📎 Adjacent` · _Meta_
  <br>短视频广告画面叠加的促销文案、价格与品牌文本长期被排序模型低估。论文在 Instagram 广告中规模化落地该模态：采用吞吐达 VLM 约 80 倍的专用 OCR 主干，结合 CTR 质检与无窗 SSIM 去重使抽帧预算减半，并将 TF-IDF 与 3 字节 RQ-VAE Semantic ID 接入现有稀疏表。多周 80% 流量 A/B 获 0.06–0.08% NE 增益，3 字节语义码以 500 倍小存储贡献主提升。

- **[Tokens are All You Need: Dual-purpose Semantic IDs for Achieving LLM-Level I/O Efficiency in Recommendation Systems](https://doi.org/10.1145/3773078.3831900)** — `📎 Adjacent` · [`arXiv:2607.24865`](https://arxiv.org/abs/2607.24865) · _Google / DeepMind_
  <br>大规模推荐系统因海量稠密嵌入表而面临“内存墙”瓶颈，且现有生成式检索中离散 ID 与高维上下文仍依赖低效稠密存储。受视觉压缩启发，该文提出 Dual-purpose Semantic IDs，通过层次量化将连续嵌入压缩为兼顾两种角色的离散 token。其一作为协同身份借助可学习嵌入表建模用户-物品交互，其二通过轻量 Semantic Decoder 实现内容表征的按需重构，从而替代海量向量存储。离线评估与大型视频平台检索及排序生产环境的线上部署均验证，该方法能以 LLM 级 I/O 效率实现富内容推荐。

- **[Topology-Aware Tokenization for Generative Recommendation](https://doi.org/10.1145/3773078.3831780)** — `📎 Adjacent` · [`arXiv:2607.18600`](https://arxiv.org/abs/2607.18600) · _UIUC_
  <br>生成式推荐在将预训练语义嵌入量化为离散物品 token 时，常严重破坏物品原有的邻域拓扑结构，从而误导模型对物品相似性的认知并限制推荐上限。为此，论文提出拓扑感知分词框架 TopoTok，在量化层级中全流程保留物品关系结构。不同于以往单一全局监督，TopoTok 设计了由粗到细的三级蒸馏方案：通过簇间蒸馏捕获全局聚类关系、簇内蒸馏细化语义簇局部结构，以及物品间蒸馏实现个体级细粒度对齐。在三个基准数据集上的实验证明 TopoTok 有效缓解了拓扑畸变并持续超越主流分词器，在 Recall@5 指标上最高取得了 9.42% 的显著提升。

- **[Towards Full Candidate Interaction: A Comprehensive Comparison Network for Better Route Recommendation](https://doi.org/10.1145/3773078.3831869)** — `📎 Adjacent` · _Alibaba Group_
  <br>路线推荐的本质在于对比非重叠路段的细粒度空间差异，而现有基于 item 的排序或成对方法先聚合单路线特征，导致关键差异信息不可逆丢失。该文提出 Comprehensive Comparison Network（CCN），直接基于路线对的非重叠路段构造显式对比特征并在成对空间推理。其中的 Comprehensive Comparison Block 引入全候选上下文感知成对推理，Pair Scoring Network 则将偏好分解为独立物理维度以提供字段级可解释性。CCN 已在高德地图（Amap）线上服役超两年，离线轨迹覆盖率达 85.70% 且线上较前代提升 1.2%，同时开源了涵盖 1.75 亿用户与 60 亿条路线的大规模数据集。

- **[Towards Generalizable and Efficient Large-Scale Generative Recommenders](https://doi.org/10.1145/3773078.3831905)** — `📎 Adjacent` · [`arXiv:2605.23312`](https://arxiv.org/abs/2605.23312) · _Netflix_
  <br>将生成式推荐骨干网络从 2M 扩展至 1B 参数时，预训练收益并不会自动转化为线上效果，还受制于任务上限、重训开销、服务延迟与新物品时效性。作者先通过带偏移的 scaling-law 拟合诊断各下游任务的扩容收益差异，再提出针对性工程方案：采用 multi-token prediction 对齐服务延迟、以采样 softmax 与投影解码头加速万亿级 token 重训，并结合语义物品塔与协同嵌入掩码实现冷启动适配。在覆盖百万用户的生产影子评估中，1B 骨干模型在所有任务上的 MRR 均超越 2M 基线，其中低可预测性任务 A 相对提升达 22.5%。

- **[UniPinRec: Unifying Generative Retrieval and Ranking at Pinterest Scale](https://doi.org/10.1145/3773078.3831921)** — `📎 Adjacent` · _Pinterest_
  <br>现代推荐系统多将召回与精排拆分为独立模型，尽管二者均依赖大型 Transformer 编码相同用户行为，却导致参数、算力与服务成本重复开销。论文提出在 Pinterest 实现全栈统一的 UniPinRec，以单一输入格式、模型与训练阶段兼顾生成式召回（ANN 点积）与精排（交叉注意力）双任务头。其核心包含消除序列交错的 Masked Action Modeling（MAM）、联合动作与曝光列表的混合训练样本构建，以及复用召回阶段用户历史 KV 缓存的跨阶段共享机制。部署于 Pinterest 核心场景后，UniPinRec 在实现约 +1% 线上互动提升的同时，将端到端服务延迟降低 11.1% 并使 QPS 提升 63.6%。

- **[UniRec: A Unified Expressive-Aligned Generative Recommendation Framework for E-commerce](https://doi.org/10.1145/3773078.3831776)** — `📎 Adjacent`
  <br>传统生成式推荐在缺乏物品侧特征的紧凑 Semantic ID 上解码，因缺失显式特征交叉导致性能上限受限于判别式模型。为此，作者提出电商统一生成框架 UniRec，基于贝叶斯定理揭示特征覆盖差距后，设计 Chain-of-Attribute（CoA）机制在解码 SID 前预生成物品属性以恢复显式交叉并降低步熵。框架还引入容量受限 SID 抑制 token 坍塌、条件解码上下文（CDC）模块强化场景信号与层间条件依赖，并采用 RFT 与 DPO 联合对齐业务目标。在大规模电商平台线上 A/B 测试中，UniRec 实现 PVCTR +5.37%、订单量 +4.76% 及 GMV +5.60% 的显著提升。

- **[What Reasoning Should a Recommender Have? Designing Reasoning for Inference-Time Scaling in Recommendation](https://doi.org/10.1145/3773078.3831944)** — `📎 Adjacent` · _University of Glasgow_
  <br>LLM 可通过思维链在推理期以算力换精度，但推荐系统如何设计推理轨迹以兑现推理时扩展增益尚无定论。该博士论文围绕三项问题展开：为传统序列推荐设计独立于兴趣预测的推理轨迹（即已发表的 RecRec）、探索基于 Semantic ID 的生成式推荐原生推理路径，以及对比潜空间与文本轨迹在等算力下的经济性。前期 RecRec 已在四项数据集上超越现有推理增强基线。

- **[hoploy: a Plugin-Based Inference Layer for Path-Based Explainable Recommendation over Knowledge Graphs](https://doi.org/10.1145/3773078.3831856)** — `📎 Adjacent` · _University of Cagliari_
  <br>基于知识图谱（KG）路径推理的可解释推荐现有实现多局限于离线训练评测，缺乏面向交互式线上部署的模型加载、KG 访问与推理解释生成层。作者为 hopwise 生态开源了插件化推理与解释层 hoploy，通过可配置 API 暴露预训练路径推理模型，支持训练期未知用户仅凭请求时实时偏好进行无状态推理。其插件机制允许开发者自定义请求响应模式、配置文件及将 KG token 映射为人类可读解释的解码逻辑。论文在兴趣点（POI）与美食领域演示了 hoploy 的接入，并评估了实现工作量与服务资源开销。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（19 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[Adaptive Retraining of Recommender Systems via Reinforcement Learning](https://doi.org/10.1145/3773078.3831804)** — `📎 Adjacent` · _University of Bergamo · Northwestern University · University of Naples Federico II_
  <br>动态环境下偏好漂移与新物品涌现导致推荐模型逐渐老化，现有研究多将“何时重训”与“如何更新”割裂求解。论文将重训形式化为预算受限的序贯决策问题，提出强化学习智能体 RT_agent，在全局次数约束下联合决策重训时机并择优调用全量重训、微调或样本更新策略。在 MovieLens 1M 与 Yelp 跨 SVD、CAFE、NeuMF 的实验表明，RT_agent 优于静态调度并逼近全量重训效果。

- **[Breaking the Loop: An Empirical Comparison of Strategies for Novelty and Freshness in YouTube Music](https://doi.org/10.1145/3773078.3831876)** — `📎 Adjacent` · _Google / DeepMind_
  <br>持续训练的音乐推荐排序模型易陷入历史消费主导的反馈闭环，压制新歌时效性与未听曲库新颖性。作者在 YouTube Music 首页固定上游召回，针对服务层、训练重加权、架构去偏及不确定性探索四个层面的六种干预方案及组合开展了线上 A/B 对比实验。结果揭示：持续学习闭环会抵消服务层干预效果；架构去偏可增进多样性却难促进新发现且集成成本隐蔽；而采用 SNGP 头的不确定性探索能最大化提升新歌曝光，但伴随互动与多样性权衡。

- **[From Click Modeling to Offline and Off-Policy Evaluation in Carousel Recommendation](https://doi.org/10.1145/3773078.3831937)** — `📎 Adjacent` · _University of Amsterdam (UvA)_
  <br>轮播（Carousel）界面通过二维堆叠的多行列表呈现内容，使用户点击受行排布、视口约束与上下文耦合影响，导致反馈归因与评估困难。该博士研究旨在打通轮播点击建模与评估链条，已提出优先刻画可观测变量数学关系的点击建模框架，并正基于离散选择模型开发专用离线指标及后续离策略评估（OPE）方法。该体系期望为轮播推荐策略提供更可靠的迭代依据。

- **[From Exploitation to Balance: Efficient Retargeting Recommendation via DPO-Guided Slot Allocation](https://doi.org/10.1145/3773078.3831888)** — `📎 Adjacent` · _Alibaba Group_
  <br>电商重定向推荐虽转化率高，但易因多路重复召回与排序过拟合历史信号而陷入同质化与用户疲劳陷阱。作者提出工业框架 RetargetRec：通过重定向感知召回控制规模，在排序阶段采用基于物品级奖励的 DPOIR 范式依托复合奖励偏好对优化长远目标以替代高开销强化学习，并经偏好槽位分配联合决策数量与位置。Lazada 线上 A/B 测试表明，该框架有效抑制过度曝光，同时提升交易量 2.3% 与 GMV 4.4%。

- **[From M Passes to One: A MapReduce-Style Bootstrap for Pointwise Off-Policy Evaluation in Production Recommenders](https://doi.org/10.1145/3773078.3831911)** — `📎 Adjacent` · _LinkedIn_
  <br>工业推荐离策略评估常需专用随机流量分支，且 M 次 Bootstrap 方差估计在十亿级日志上遍历代价高昂。论文提出 Bootstrap IIPS@K，利用分片二值掩码的 MapReduce 式因式分解将多遍采样压缩至单遍读取，结合分位数校准应对多目标重加权，直接基于生产日志评估。LinkedIn Feed 部署实现 70% 离线—线上一致性及 τ = +0.29 显著秩相关，远超 τ = -0.13 的基线。

- **[From Placements to Pages: Modeling Recommendation Module Interactions with Sequential Transformer Neural Bandits](https://doi.org/10.1145/3773078.3831913)** — `📎 Adjacent` · _eBay_
  <br>现有页面多展位推荐常由相互独立的 Bandit 或排序模型决策，忽略模块间的交互影响导致页面整体收益次优。作者将多展位推荐重构为序贯决策问题，提出 Sequential Transformer Neural Bandit（STNB），学习序列感知的页面表征，结合多目标 Bandit 层对齐点击互动与商业转化目标。为满足低延迟部署，STNB 采用可配置自回归截断的解耦推理架构，仅对高曝光展位执行严格序贯推理，其余展位单次批量打分。离线评测及 eBay 商品详情页大规模线上 A/B 测试表明，STNB 在保持平台整体体验的同时稳定提升推广商品收入。

- **[GenPage: Towards End-to-End Generative Homepage Construction at Netflix](https://doi.org/10.1145/3773078.3831915)** — `📎 Adjacent` · _Netflix_
  <br>传统多阶段串联推荐栈难以对复杂首页布局进行端到端全局生成优化。为此，论文提出面向 Netflix 首页的单一 Transformer 生成框架 GenPage，将用户与请求上下文视为提示词自回归生成整页多行结构化内容。模型采用生产页预训练结合加权二元分类（WBC）或 RL 后训练的 LLM 范式，并配套冷启动、新鲜度、业务规则强制约束与高效服务设计。线上 A/B 测试表明 GenPage 在核心互动指标显著提升的同时降低了 20% 端到端延迟，离线分析还发现丰富提示比单纯扩容更有效且 RL 后训练能自发提升页面多样性。

- **[Generalized Position-Based Model: Rethinking Position Weights in Ranking Off-Policy Evaluation](https://doi.org/10.1145/3773078.3831731)** — `📎 Adjacent` · _Radboud University Nijmegen · Amazon_
  <br>排序离策略估计器 INTERPOL 虽利用窗口权衡偏差与方差，但需人工预设窗口且窗内位置权重均一，限制了估计精度。为此，论文提出广义位置模型估计器 GPBM，通过最小化估计误差近似上界自适应学习位置专属权重，在保持无偏性同时大幅简化超参数选择。跨多种位置偏差误估程度、日志策略及数据规模的实验证实，GPBM 能提供更精准且鲁棒的策略估计。

- **[Generating Personalized Images for Sparse-Interaction Users with Uncertainty-Aware Retrieval and Dense Knowledge Guidance](https://doi.org/10.1145/3773078.3831767)** — `📎 Adjacent` · _HKUST · National University of Defense Technology · Nanjing University of Aeronautics and Astronautics_
  <br>面向稀疏交互用户的个性化图像生成面临偏好失配与监督匮乏双重瓶颈：稀疏历史难反映目标风格且缺少直接反馈。论文提出 UDSIG 框架，通过从全库检索在稀疏历史下具备低不确定性匹配的参考图像校正偏好对齐，并设计稠密向稀疏知识迁移方案，利用活跃用户数据训练的奖励模型提供可靠监督。三项公开数据集与人工评估验证了 UDSIG 在稀疏及稠密场景下的优越性与泛化力。

- **[Guess Where You Go: Generative Next Point-of-Interest Recommendation in Amap](https://doi.org/10.1145/3773078.3831863)** — `📎 Adjacent` · _Alibaba Group_
  <br>将生成式检索应用于工业级下一兴趣点（POI）推荐时，常因 token 分配冗余冲突及多模态与时空协同信号融合不足而难以落地。该文提出端到端工业框架 Gwhere，首先利用对比残差量化分词器对齐文本、视觉、空间与协同信号，生成具判别力的 POI Semantic ID（SID）。随后基于丰富时空语料对 LLM 进行持续预训练与有监督微调，并提出曝光感知的强化学习目标 Exposure-Aware Kahneman-Tversky Optimization（EAKTO）以对齐用户真实行为偏好。在公开与高德地图（Amap）大规模数据上均验证了模型有效性，已在高德首页高并发低延迟上线，长期线上 A/B 测试实现 P-CTR 提升 5.83%、U-CTR 提升 6.20%。

- **[LLM-Based User Personas for Recommendations at Scale](https://doi.org/10.1145/3773078.3831903)** — `📎 Adjacent` · _Google / DeepMind_
  <br>现有融合 LLM 的推荐方法多依赖结构化 ID 或离线批处理，难以在十亿级用户规模下兼顾丰富语义表达、实时适应性与可解释性。对此，作者提出一套面向大型商业视频平台实时生成自然语言用户兴趣画像的框架，在服务阶段直接融合历史兴趣总结与新颖主题以权衡利用与探索。为突破在线 LLM 推理算力瓶颈，系统结合知识蒸馏、异步推理以及基于语义聚类视频表征的输入压缩优化以控制成本。大规模离线评估、用户调研与线上 A/B 测试表明，该框架在显著提升观众价值的同时，成功打通了高层语义理解与工业级实时个性化推荐的桥梁。

- **[Long-term User Engagement Optimization through Model-agnostic Downstream Rewards Learning](https://doi.org/10.1145/3773078.3831912)** — `📎 Adjacent` · _Pinterest_
  <br>推荐系统正从短期点击转向长期留存与用户参与度优化，但回访信号稀疏、延迟且难以归因，而现有序列建模与 RL 方案工程开销大且难跨场景复用。对此，作者提出统一且模型无关的下游奖励学习框架以优化大规模系统的长期价值。首先定义下游奖励学习问题并构建离线筛选框架，识别早期可观测且能有效预测未来留存的会话级行为，进而基于多来源用户行为模式构造多种模型无关的下游奖励信号，并系统阐述了将其接入排序模型的工程化落地细节与挑战应对。线上 A/B 实验显示各项参与度与留存指标持续提升，该框架已成功部署于 Pinterest 的 Homefeed、Related Pins、Search 与 Notifications 等多个业务面。

- **[MoR: An Adaptive Retrieval Allocation Balancing Long-Term Interest and Short-Term Evidence](https://doi.org/10.1145/3773078.3831920)** — `📎 Adjacent` · _Amazon_
  <br>现代多路召回推荐系统需在多个候选来源间动态分配最优配额，传统静态策略难以兼顾长期兴趣与即时反馈并平衡探索。作者提出 Mixture of Retrieval（MoR）Bandit 框架，采用改进的 Thompson Sampling 算法，结合用户对第三方视频频道的长期偏好得分与近期行为信号，并引入指数衰减防止陈旧信号干扰，在强化个性化的同时鼓励探索低曝光潜力频道。在 Prime Video 的大规模 A/B 测试中，MoR 使第三方频道订阅量显著提升 4% 并改善用户互动指标，现已全球全量上线服务数亿用户。

- **[PROMISE: Process Reward Models for Unlocking Test-Time Scaling Laws in Generative Recommendations](https://doi.org/10.1145/3773078.3831741)** — `📎 Adjacent` · _Kuaishou_
  <br>基于层级 Semantic ID 的生成式推荐面临“语义漂移”瓶颈，即早期高层 token 的预测错误会不可逆地将生成轨迹导向无关语义子空间。受 LLM 推理中过程奖励模型启发，作者提出将密集逐步验证引入生成式推荐的框架 PROMISE。该框架利用轻量级 PRM 评估中间推理步骤质量，并通过 PRM 引导的束搜索动态剪枝错误分支，从而在推荐系统中解锁 Test-Time Scaling Laws，使小模型借由增加推理算力追平乃至超越大模型。大规模离线实验与线上 A/B 测试表明，PROMISE 有效缓解了语义漂移，在兼顾高效部署的同时显著提升了推荐精度。

- **[Pairwise Ranking Outperforms Single-Action RL for Offline Explanation Selection: A Practical Lesson](https://doi.org/10.1145/3773078.3841274)** — `📎 Adjacent` · _Amazon_
  <br>面向无 GPU 的离线候选池可解释推荐服务，如何利用轻量模型优选解释亟需实践指导。研究在 XRec Google Local 基准上对比了基于全池 BERTScore-F1 标注的 LambdaRank、单步 DPO 与蒸馏选择器。结果表明 LambdaRank 因利用全池候选标签而非仅采样偏好对，F1 领先 0.019–0.025，同时揭示了二次 RL 退化及端到端生成器奖励作弊风险。

- **[Progressive Alignment of Recommender Foundation Model through Multi-Phase Post-Training](https://doi.org/10.1145/3773078.3831870)** — `📎 Adjacent` · _Naver_
  <br>推荐基础模型经 SFT 适配点击等目标后，常与实际业务指标存在对齐偏差。论文提出三阶段后训练框架 LP-FFT-RFT，将适配解耦为线性探测与全量微调以稳定表征，再基于稀疏业务指标训练奖励模型指导强化微调，而策略本身仍依托稠密隐式反馈优化。离线与大规模线上 A/B 测试表明，该框架优于单阶段方案及直接用奖励模型排序，显著提升生产推荐质量。

- **[RECAP: Feedback-Driven Streaming Semantic User Profiles for Short-Video Recommendation](https://doi.org/10.1145/3773078.3831930)** — `📎 Adjacent` · [`arXiv:2607.15730`](https://arxiv.org/abs/2607.15730) · _USTC · Kuaishou_
  <br>现有基于语言的推荐用户画像多采用开环优化，虽能总结历史却未针对未来推荐效果训练，在流式短视频场景下面临容量受限与反馈构造难题。为此，该文提出离线闭环框架 RECAP，结合 LLM 语义更新与确定性生命周期及容量控制，将画像维护为有界结构化记忆。同时利用 LLM judge 过滤标签一致的行为对，训练双塔评估器并以匹配得分作为 GRPO 奖励构建画像针对性语义反馈。快手短视频实验显示 RECAP 较基线提升 uAUC 0.0084、Recall@2000 约 4.9%，7 天线上 A/B 测试人均使用时长显著提升 0.139%。

- **[There’s Something About You: Epistemic Recommendation for Latent Interest Discovery](https://doi.org/10.1145/3773078.3831822)** — `📎 Adjacent` · _Walt Disney_
  <br>传统推荐仅围绕已有行为拟合即时点击，却忽略了系统对用户潜在兴趣认知的匮乏。作者提出探索信号 Epistemic Gain（EG）及框架 EGRec，通过模拟用户交互与否两种反事实下全目录相关性分布的散度，量化推荐结果对用户认知的增益，并在冻结嵌入上训练轻量预测头实现单次前向近似；同时构建双悔值理论框架，证明 EG 引导可在结构条件下实现与时间跨度无关的有界覆盖悔值。在 KuaiRec 与 MovieLens-1M 上，将 EG 与 Bandit 探索结合在绝大多数配置下同时领先兴趣覆盖率与准确率，且性能增益超越单纯的类别新颖性基线。

- **[Uncertainty-Aware Reward Modeling: A Large-Scale Case Study in Video Recommendation](https://doi.org/10.1145/3773078.3831895)** — `📎 Adjacent` · _Google / DeepMind_
  <br>传统推荐系统将用户偏好视为静态目标并依赖启发式“预留槽位”探索，忽略了人类行为随机性与模型置信度差异。该研究在 YouTube 首页排序模型中将不确定性建模融入排序分，对比了捕捉参数不确定性的 VBLL 与刻画奖励分布方差的 Quantile Regression (QR) 架构，并探讨了二者融合方案。大规模在线 A/B 测试表明，两种范式均打破了传统探索—利用权衡，显著提升了用户参与度与内容发现指标。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（23 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[A Causal Transformer Multi-Touch Attribution with Dual Debiasing and Explainable Visualization for Advertising Recommendation](https://doi.org/10.1145/3773078.3831779)** — `📎 Adjacent` · _Qingdao Huanghai University_
  <br>广告多触点归因（MTA）面临长触点序列复杂时序依赖难以捕捉，以及用户静态画像与动态行为双重混杂偏差未充分消除的难题。作者提出端到端因果框架 CT-MTA，采用因果掩码 Transformer 建模触点序列依赖，联合变分自编码器（VAE）与梯度反转层（GRL）缓解双重混杂偏差，并设计基于 Mixture-of-Experts（MoE）的反事实归因模块生成个性化可解释归因结果。在合成与真实数据集上，CT-MTA 将转化预测 AUC 相比 SOTA 提升 1.2%，并在预算受限的投放分配中持续降低 CPA、提升 CVR，同时缓解对历史热门触点的过度归因。

- **[A Control Function Framework for Mitigating Position Bias in Learning to Rank Systems](https://doi.org/10.1145/3773078.3831824)** — `📎 Adjacent` · _University of Illinois Chicago · California Polytechnic State University_
  <br>排序学习（LTR）高度依赖点击等隐式反馈，但此类数据受位置偏差严重扭曲，靠前物品无论真实相关性如何都会获得不成比例的点击。为此，作者提出一种基于控制函数的新型两阶段去偏框架。第一阶段利用排序过程残差中的外生变异，第二阶段将其融入点击模型以剥离位置相关的系统性畸变；同时团队还提出了无偏验证数据缺失下的验证集点击去偏策略用于可靠超参调优。相较现有方法，该框架无需显式倾向性得分估计且天然支持非线性模型与各类主流 LTR 算法，在公开基准及真实工业数据集上均优于现有最先进位置纠偏方法。

- **[ConAlign: Conditional Alignment Framework for Balancing Biased and Unbiased Recommendation](https://doi.org/10.1145/3773078.3831873)** — `📎 Adjacent` · [`arXiv:2607.24092`](https://arxiv.org/abs/2607.24092) · _Kuaishou_
  <br>基于观测数据训练的工业推荐系统易受偏差影响陷入信息茧房，而现有利用无偏随机流量的纠偏方法常忽视有偏（事实）推荐精度或带来过高计算开销，难以工业化流式部署。该文提出条件对齐纠偏框架 ConAlign，核心在于设计基于离散门控的条件对齐机制，采取选择性干预而非全局修正策略，将知识有选择地从有偏塔迁移至无偏塔。该机制在平衡事实预测精度与无偏偏好估计的同时，可依托小比例无偏随机流量支持实时流式适配。三个真实数据集离线实验与快手大规模线上 A/B 测试表明，ConAlign 在几乎零额外延迟下显著提升了用户长期参与度与兴趣多样性。

- **[Consensus vs. Dissent: Dynamic LLM Modeling of Subjective Preferences in Group Recommenders](https://doi.org/10.1145/3773078.3831775)** — `📎 Adjacent` · _Maastricht University_
  <br>群组推荐系统需根据组内偏好分布选择聚合策略，但如何让模型感知人类对公平性、满意度与共识的主观判断仍是难题。该文基于 DeepSeek-V3.1 蒸馏推理数据集与人类调查真实标注，微调出 Judgmental Llama 和 Judgmental OLMo 作为实时评判模型来模拟群组评估。推荐流水线先基于社会选择聚合策略生成多个候选推荐，再动态挑选最大化预测人类评分的结果。在 284 人参与的用户研究中，该方法在满意度与群组共识上均获最高分，且结合群组结构交互效应时对齐效果最佳。

- **[DART - Drift Aware Ranking with forecasTing and uncertainty](https://doi.org/10.1145/3773078.3831908)** — `📎 Adjacent`
  <br>在线排序系统面临商品分布与上下文相关性随时间演变的时序漂移问题，现有重加权或滑动窗口方法未能将漂移预测信号及数据波动有效融入排序模型。作者提出两阶段架构 DART，将排序模型与前瞻窗口预测模型结合，利用不确定性感知注意力机制按预测置信度动态调制预测信息的流入，无需线上更新排序器即可实现稳健适应。实验表明，DART 在大规模电商大促排序中使大促期与预热期 MRR 分别相对提升 11.11% 与 7.37%，在 Coveo SIGIR 数据集的突变与缓变漂移期均取得约 22% 的 MRR 提升，且机制同样适用于回归任务。

- **[DRanker: A Transformer-Based Multi-Task Ranking Model for the Disney+ Homepage](https://doi.org/10.1145/3773078.3831875)** — `📎 Adjacent` · _Walt Disney_
  <br>在 Disney+ 主页大规模部署基于 Transformer 的多任务个性化排序模型，面临复杂架构收益不稳与偏差控制及线上推理效率的挑战。作者介绍了生产排序模型 DRanker，采用基于丰富互动历史序列的纯编码器（encoder-only）Transformer 架构，搭配轻量级因果去偏机制与可扩展推理栈。通过系统迭代对比，研究发现简洁架构在离线指标、定性行为评估及线上效果上均稳定超越更复杂的替代方案。目前 DRanker 已全球部署，驱动核心互动指标提升超 1%、日活用户（DAU）提升 0.5%，论文同时分享了数据工程与去偏实践经验。

- **[GTP: Mitigating Popularity Bias in PLM-based Sequential Recommendation via Group-Aware Token Pruning](https://doi.org/10.1145/3773078.3831805)** — `📎 Adjacent` · _Shenzhen University · Shenzhen Technology University_
  <br>基于 PLM 的序列推荐在语义层仍存流行度偏差，现有词元级去偏均一视同仁地处理输入词元而忽略其分布差异。实证分析发现热门与长尾物品的独有词元差异是致偏主因，据此提出分组感知词元剪枝框架 GTP，将词元划分为热门独有、长尾独有与共享三组，并经自适应选择网络学习差异化保留策略。三项真实数据集实验表明，GTP 可在不损精度的前提下持续缓解流行度偏差。

- **[How Faithful Is the Reasoning of LLM Recommenders? A Counterfactual Audit](https://doi.org/10.1145/3773078.3841294)** — `📎 Adjacent` · _Microsoft_
  <br>LLM 推荐模型常附带生成推荐理由，但这些文本是真实驱动决策的推理依据还是事后修饰尚不明确。该文提出反事实审计框架，通过反转、替换、擦除推理轨迹及复述对照四类编辑算子测量 top-1 推荐变化，据此定义忠实度缺口（faithfulness gap）。在 Amazon Video Games 数据集上的评测显示，GPT-5 Chat 缺口达 0.57，而 DeepSeek-R1 与 GPT-5 Reasoning 的外显解释缺口仅为 0.02 和 -0.11；但审计 DeepSeek-R1 内部 <think> 轨迹可得 0.30 缺口，表明其决策更依赖内部推理而非外部展示解释。

- **[Impression Share Prediction: An Offline Evaluation Task for Ranking Systems](https://doi.org/10.1145/3773078.3831809)** — `📎 Adjacent` · _Meta_
  <br>传统离线排序指标仅度量预测精度而无法反映候选模型上线后跨优化目标桶的曝光分配偏移，常导致离线指标提升但下游效用受损。对此，论文提出“曝光份额预测”这一离线反事实评估任务，以预估未上线候选模型在点击、视频播放等不同目标桶间的曝光分布。作者构建了刻画模型预估与投放容量共同决定曝光分配的结构因果模型以证明其可识别性，并进一步提出统计学习框架及基于编码器条件化、模拟两小时竞价动态 rollout 的模型来应对冷启动时容量状态滞后的难题。在多族排序模型数据上的实验显示，随机森林对已见模型将 L1 误差降低 49%，而模拟 rollout 架构在最贴近线上评估的首小时未见模型场景中挽回了 +22% 的 L1 误差。

- **[Inverse Theory of Mind Modeling for Content Recommendation: From Web Browsing to Dynamic Intelligent Interfaces](https://doi.org/10.1145/3773078.3831787)** — `📎 Adjacent` · _JPMorgan Chase & Co_
  <br>现代推荐系统常将用户交互直接视为稳定偏好代理，忽视了探索与比较等非稳态动机，难以满足生成式 UI 与 XR 等动态智能界面对深层意图理解的需求。该文提出逆心智理论（IToM）流水线，先重构包含已选与备选方案的决策上下文，再应用 LLM 反事实推理生成基于证据的自然语言信念陈述，最后通过多假设溯因推理将信念合成为结构化用户画像。在 OPeRA 数据集四项任务（含下一动作预测与大五人格推断等）上的评测表明，推理画像可媲美甚至超越真实调查画像且多假设推理至关重要，并在 VisionOS 空间银行应用中验证了跨模态迁移性。

- **[Mend the Measurement Gap: Latent User Preference Modeling for Short-Form Video Recommendation](https://doi.org/10.1145/3773078.3831923)** — `📎 Adjacent` · _Google / DeepMind_
  <br>短视频推荐依赖异构行为反馈推断偏好，但观看时长等观测信号深受视频时长等测量混杂因素干扰，直接优化原始互动指标容易放大测量偏差而非提升真实体验。为此，该文提出因子化潜在价值模型（FLVM），将观测行为视为低维因子化潜在价值状态的带噪测量，并采用结构化输出头联合建模异构信号。模型通过受限基线路径吸收视频时长、用户倾向与会话上下文等混杂变异，同时利用路由潜在路径估计纯粹与偏好相关的价值增益并输出可用于排序的潜在价值分。在 YouTube Shorts 上，FLVM 不仅改善了离线指标，还在核心观看愉悦度指标的线上 A/B 测试中取得 2.67% 的显著提升。

- **[Personalizing Incremental Video Search with Hybrid Text and ID Embeddings](https://doi.org/10.1145/3773078.3831896)** — `📎 Adjacent` · _Apple_
  <br>增量视频搜索需要在每次按键后面对极短且意图不明的前缀（如 1–3 个字符）即时完成高质量排序，传统非个性化检索在模糊前缀下表现不佳。该文为 Apple TV 搜索构建了融合多模态语义与协同信号的个性化排序系统：通过对比学习微调多语言文本编码器 TextEmb，并基于交互正样本训练 ID 协同嵌入 IdEmb，再在服务期由近期观看历史构造用户表征并将两类余弦相似度注入成对 XGBoost 排序器。离线评测提升 NDCG@10 2.99%、MRR 3.30%（其中 1–3 字符模糊前缀达 +8.63%，长历史用户达 +4.37%），为期三周的线上实验实现点击率 +1.14%、转化率 +1.23% 及转化位次改善 2.91%。

- **[Position Bias Undermines Preference Consistency in Listwise LLM-Based Reranking](https://doi.org/10.1145/3773078.3831801)** — `📎 Adjacent` · _RMIT University_
  <br>将候选集序列化输入解码器架构 LLM 进行列表式重排时，输入位置偏差往往会干扰模型打分与偏好排序，破坏重排结果对等价排列的不变性。为此，作者将等价排列下生成的排序视为诱导偏好系统的观测，构建了涵盖成对偏好不稳定性、全局偏好不一致性与列表输出一致性的多层级评估框架，从局部到全局刻画候选顺序敏感度。跨多款 LLM、数据集与列表长度的实验表明，这三类一致性指标高度一致但可能与推荐效果及边际位置曝光偏差相背离。结论指出，单纯提升相关性或拉平不同位置的边际曝光并不足以保障 LLM 重排器的偏好结构稳定性与排序函数有效性。

- **[Probabilistic Residual Learning for Online Recommendations](https://doi.org/10.1145/3773078.3831754)** — `📎 Adjacent` · _Rutgers University · Meta · University of Copenhagen_
  <br>现代深度推荐系统依赖稠密编码器，常因黑盒特性与高计算复杂度而难以系统性地针对基础模型进行增量优化。该文提出一种因果贝叶斯模型 Probabilistic Residual Learning（PRL），直接对真实标签与基线模型预测之间的残差进行建模，实现即插即用的精准修正。具体而言，PRL 对用户进行概率聚类以支持局部残差建模，显式刻画影响用户与物品表征的域级混杂因素，并利用 do-calculus 对跨簇残差预测进行聚合。实验表明 PRL 兼容多种深度推荐基线，在提升推荐性能的同时还能自动发现具有实际意义的用户群体。

- **[RankGraph-2: Lifecycle Co-Design for Billion-Node Graph Learning in Recommendation](https://doi.org/10.1145/3773078.3831843)** — `📎 Adjacent` · _Meta_
  <br>十亿节点规模图检索涉及构图、表征学习与实时服务三大强耦合阶段，现有研究孤立设计易引发端到端瓶颈。为此，论文提出已在 Meta 部署的生命周期协同框架 RankGraph-2，面向 U2U2I 与 U2I2I 检索打通三阶段约束：经带流行度偏差修正采样将边规模压缩至数千亿，借助个性化 PageRank 预计算多跳邻域以支持小时级刷新，并联合训练残差量化聚类索引来规避在线 KNN 从而降低 83% 服务开销。该设计在召回上分别达到 GAT + Deep Graph Infomax 的 3.8 倍与 PyTorch-BigGraph 的 2.1 倍，支撑逾 20 次线上发布并最高带来 +0.96% CTR 与 +2.75% CVR 提升。

- **[Residual Dominance as a Structural Account of Last-Item Reliance in Causal Self-Attention Recommenders](https://doi.org/10.1145/3773078.3831798)** — `📎 Adjacent` · [`arXiv:2608.14021`](https://arxiv.org/abs/2608.14021) · _Hokkaido University_
  <br>因果自注意力序列推荐在推理时高度依赖末次交互，但其表征结构成因尚不清晰。研究结合预测诊断与模块范数分析指出，虽然自注意力会聚合上下文，但残差连接使输出强烈偏向同位置贡献，形成“残差主导”。通过推理期残差缩放干预，降低残差强度可在结构混合与末位依赖间权衡，并挽回非末位表征已正确排序的漏检样本，阐明了末位依赖的结构机理。

- **[Reward Optimizing Recommender Systems](https://doi.org/10.1145/3773078.3831747)** — `📎 Adjacent` · _Criteo_
  <br>尽管推荐系统长期以 A/B 测试业务指标为核心目标，但实际工程仍依赖协同过滤、点击模型、离策略评估（OPE）与强化学习等技术的零散拼接，缺乏统一的长期收益优化实践。本教程从第一性原理出发优化推荐系统长期奖励，系统梳理贝叶斯推断、因果推断与强化学习等理论框架如何与协同过滤、离策略评估、点击模型及生成式 AI 等实用技术产生联系。教程进一步探讨生成式 AI 的最新进展是否有望推动推荐系统迈向真正意义上的全局奖励优化。

- **[Stabilizing Stability and Plasticity in Graph-based Continual Recommender System](https://doi.org/10.1145/3773078.3831837)** — `📎 Adjacent` · _Jilin University · Hong Kong Polytechnic University (PolyU) · Curtin University_
  <br>现实图推荐系统在交互图持续演化时面临分布外（OOD）漂移，而现有持续学习方法受制于消息传递引发的过度稳定、新旧物品权衡冲突及图拓扑演变导致的表征遗忘。作者提出基于图提示的持续学习框架 SSPRec，通过冻结预训练骨干并引入上下文与时间提示增强稳定性，设计前向知识引导的对比目标提升对新交互的可塑性，并利用偏好漂移感知机制在用户粒度自适应平衡稳定性与可塑性。大量动态演化图实验表明，SSPRec 在稳定性与可塑性兼顾上持续超越现有 SOTA 方法。

- **[TRACE: Targeted Ranking-Aware Counterfactual Explanation for Sequential Recommendation](https://doi.org/10.1145/3773078.3831796)** — `📎 Adjacent` · _Gyeongsang National University_
  <br>序列推荐的排序约束反事实解释需要在有限查询次数内搜索编辑位置与替换物品，其查询效率瓶颈更多取决于搜索空间如何组织而非单纯变异率。该文在可访问嵌入、免训练设定下提出 TRACE（Targeted Ranking-Aware Counterfactual Explanation），将搜索过程解耦为三个阶段：基于影响力的编辑位置选择、兼顾合理性的候选检索，以及基于实际边际（actual-margin）的束剪枝。在五个数据集与三种推荐架构上，TRACE 在有效性、查询效率、编辑代价与似然保持上全面超越遗传算法基线 GECE，在“推离（push-out）”任务上查询次数降幅达一个数量级。

- **[TSMOO: Solving Multi-Objective Experimentation with Constrained Thompson Sampling](https://doi.org/10.1145/3773078.3831812)** — `📎 Adjacent` · _Amazon_
  <br>在线自适应实验中，单指标 Thompson Sampling 抗新奇效应但难以适配多指标约束，而淘汰类多目标方法易过早剔除潜力策略。作者提出约束多目标方法 TSMOO，基于随机约束最优臂识别在每步评估多约束可行性以动态分配批量流量并全程保留候选组，同时结合 uplift 建模消除共同时序效应以保障高斯分布假设。在真实历史实验回放仿真中，TSMOO 在多赢家及含新奇效应场景下分别取得 93%-94% 与 63%-66% 的成功率，优于单指标和淘汰类基线。

- **[Towards welfare-oriented recommendations in activity-travel behavior](https://doi.org/10.1145/3773078.3831788)** — `📎 Adjacent` · _University of Houston · NYU_
  <br>传统推荐多依赖协同过滤或流行度排序，忽视出行活动场景中时间、精力等不可逆成本对用户福利的损耗。研究提出福利导向框架，将净效用定义为体验收益减出行成本，并形式化非负净效用概率准则 PUP 与期望遗憾准则 RM。依托包含真实出行成本、拥堵与行为反馈环的智能体仿真环境，该框架为以用户福利为核心的反事实评估奠定了基础。

- **[Transformer-based Sequential Recommender Systems](https://doi.org/10.1145/3773078.3831855)** — `📎 Adjacent`
  <br>基于 Transformer 的序列推荐虽已成为主流，但常被视为刻板的工程配方或彼此割裂的模型集合，缺乏统一视角。本教程以“何种推荐非序列推荐”切入，将用户意图、目录与上下文的动态演化统一至时序建模框架下，第一部分以 SASRec 为基准剖析物品嵌入、因果自注意力与位置编码，第二部分对比因果与掩码（如 BERT4Rec）建模并探讨基于量化与 Semantic ID 的大规模目录扩展及内容表征融合。教程兼顾科研与工业落地，配备实时交互演练平台与开源资料，帮助从业者把握模型适用边界与架构权衡。

- **[Unbiased Recommender Systems with Implicit Feedback](https://doi.org/10.1145/3773078.3831945)** — `📎 Adjacent` · [`arXiv:2608.16704`](https://arxiv.org/abs/2608.16704) · _University of Illinois Chicago_
  <br>隐式反馈天然夹杂位置偏差与流行度偏差，直接建模易误判用户真实偏好。该研究聚焦无偏推荐系统构建，重点针对学习排序（LTR）中的位置偏差，以及协同过滤和图神经网络社交推荐中的流行度偏差设计纠偏方法。所提方案旨在突破现有去偏局限，从而更精准地捕获用户真实兴趣并提供高质量个性化推荐。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（8 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[LLM-as-a-Judge for Evaluating System Responses in Conversational Music Recommendation](https://doi.org/10.1145/3773078.3831800)** — `🤖 Core-Agent` · _KAIST · Idiap Research Institute_
  <br>对话式推荐系统（CRS）不仅需保证推荐准确性，其自然语言回复质量更缺乏可扩展的自动化评估标准，而人工评测成本高昂。为检验 LLM-as-a-judge 在 CRS 场景下与人类判断的一致性，作者开展了首项用户研究，抽取 20 组多轮音乐推荐对话并用四款指令微调 LLM 生成候选回复。研究收集了 20 位领域专家从个性化质量与解释质量两维度给出的 400 条评分，并采用自助法相关性分析进行对比。结果显示 LLM 裁判与人类评估呈中等正相关且全面超越所有基于参考文本的基线，研究还揭示了模型规模与条件信息对裁判可靠性的影响规律。

- **[SERA: A Multi-Dimensional Evaluation Framework for Retail Agentic Shopping Assistants](https://doi.org/10.1145/3773078.3841258)** — `🤖 Core-Agent` · _Target_
  <br>零售购物 Agent 需在多轮交互中维持约束、拒绝诱导与保护隐私，而现有单轮安全验证在多轮压力下易退化，且缺乏兼顾安全、合规与推荐质量的会话级评测体系。作者提出零售 Agent 评估框架 SERA，涵盖安全、合规与 Agent 质量三大维度的 21 项 LLM-as-judge 指标（均含单轮与多轮变体），对安全与合规采用最坏情况聚合、对质量采用均值聚合，并配合基于人物画像的对话模拟器进行离线压力测试。对约 650 条种子查询模拟的多轮对话初步可靠性分析表明，该框架作为 CI/CD 门禁已能为零售 Agent 研发提供可落地反馈。

- **[Simulating Diverse User Behavioral Stereotypes for Evaluating Agentic Conversational Recommenders](https://doi.org/10.1145/3773078.3831840)** — `🤖 Core-Agent` · _University of Bari Aldo Moro · University of Pisa_
  <br>现有 Agentic Conversational Recommender Systems（ACRSs）评测多依赖预先明确需求的模拟用户，将多轮对话简化为初期属性检索，难以衡量系统真实鲁棒性。该文推出涵盖 Direct、Vague-Proactive 与 Vague-Reactive 三种刻板印象的开源 User Simulator，并在四个电商领域评测了四款主流 ACRS。分析通过 Preference Coverage 形式化刻画了“无效停滞”与“鲁棒性缺口”，将系统短板解耦为需求诱导与检索两项独立能力。评测显示当用户趋于被动时准确率暴跌且对话变长，且准确率下降远超 Preference Coverage，为分别度量诱导与检索提供了可控基准。

- **[τ-Rec: A Verifiable Benchmark for Agentic Recommender Systems](https://doi.org/10.1145/3773078.3831847)** — `🤖 Core-Agent` · [`arXiv:2606.10156`](https://arxiv.org/abs/2606.10156) · _Princeton University_
  <br>随着推荐系统向多轮对话智能体演进，现有“LLM-as-a-judge”评测存在主观、高成本与不一致瓶颈。为此，作者构建可验证基准 τ-Rec，以结构化目录谓词下的可验证奖励替代主观评判，并借助 RTE 机制精确控制任务约束在对话中的显露过程及 pass^k 指标衡量推理可靠性。对 GPT-5.4、Claude Sonnet 4.6、Gemini 2.5 Flash 等五大模型家族九种配置的评测揭示了陡峭的“可靠性悬崖”，最优模型在 pass^1 与 pass^4 上亦仅达约 57% 与 35%，凸显出当前对话智能体落地的核心短板。

- **[Assessing Sentiment Semantics in KG-Based Explainable Recommender Systems](https://doi.org/10.1145/3773078.3831784)** — `📎 Adjacent` · _Universitat de Barcelona · University of Cagliari_
  <br>情感语义可增强基于知识图谱的可解释路径推荐，但领域长期缺乏情感感知知识图谱（SAKG）推理的公开基准。本文开源 SAKG 基准并在四个真实数据集上系统评估了不同情感表征与奖励机制对效用、公平性及解释质量的影响。实验揭示了情感增强对精度与公平性的权衡、跨异构关系盲目共享情感引发的负迁移，以及路径一致性奖励对质量与解释连贯性的协同提升。

- **[CONGA: Continual Neural Gated Architecture for Long-History Sequential Recommendation](https://doi.org/10.1145/3773078.3831761)** — `📎 Adjacent` · _Ho Chi Minh City University of Science · Vietnam National University Ho Chi Minh City_
  <br>依赖绝对位置编码和固定上下文窗口的序列推荐模型在面对超长历史序列时存在分布外退化及长程交互被截断的问题。作者提出连续神经门控架构 CONGA，通过三项设计破局：以自定义 CUDA 核加速保范数旋转位置编码（RoPE）；提出基于 Kronecker 积双随机混合的 KromHC 多流融合及自适应流选择机制；首次将 TITANS 神经联想记忆引入离散物品推荐，经两阶段训练冻结基础编码器以防遗忘并增量学习记忆项。在 ML-1M 等四个基准的全排序评测中，CONGA 在长历史数据集刷新 SOTA（ML-1M 的 HR@5 最高提升 18.7%），在短历史场景亦保持竞争力。

- **[Covariance-Aware Newton-Schulz Orthogonalization for Noise-Robust Sequential Recommendation](https://doi.org/10.1145/3773078.3831766)** — `📎 Adjacent` · _Alibaba Group_
  <br>Muon 优化器利用 Newton-Schulz 正交化将梯度投影至 Stiefel 流形，却将所有梯度奇异值拉平，在长尾分布、隐式反馈噪声和曝光偏差严重的推荐场景中把噪声方向放大到与信号同等量级。针对这种梯度裁剪和 SAM 无法解决的方向性噪声放大问题，作者提出协方差感知方法 CovNS，通过梯度外积的指数移动平均（EMA）估计方向稳定性，在正交化前预先衰减易变噪声方向。在公开基准与工业数据集上的实验表明，CovNS 仅引入极小额外开销，即在所有检索指标上超越 Muon 及各类对比基线。

- **[Towards Reliable Social A/B Testing: Spillover-Contained Clustering with Robust Post-Experiment Analysis](https://doi.org/10.1145/3773078.3831886)** — `📎 Adjacent` · _Kuaishou_
  <br>社交平台 A/B 测试常因用户间互动产生网络溢出效应而污染对照组，传统用户级随机分组会扭曲因果估计，现有通用聚类分组又难以在规模化下兼顾溢出抑制与统计检验功效。该文提出两阶段防溢出实验框架：在实验前阶段基于社交互动图设计 Balanced Louvain 算法，在最小化跨簇连边的同时生成规模均衡且稳定的簇用于簇级随机分组；在实验后阶段构建定制化 CUPAC 估计量，利用实验前行为协变量降低簇分配引入的方差以恢复检验功效。在服务数亿用户的快手社交分享场景开展的大规模实验证实，该方法大幅抑制了溢出效应并提供了比用户级实验更准确可靠的因果评估。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（8 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[A Position Paper on Recommender Systems in the Era of Autonomous Agents](https://doi.org/10.1145/3773078.3831734)** — `🤖 Core-Agent` · _Nanyang Technological University (NTU)_
  <br>随着自主智能体的普及，推荐系统的服务对象正从纯人类转向由人类与经授权代理构成的混合群体，传统以人为中心的设计范式面临冲击。这篇立场论文系统梳理了既有以人为本的 RecSys 研究洞见，并将代理智能体界定为代表终端用户利益、而非平台内置组件的独立助手。论文进一步刻画了人类、智能体与推荐平台之间新兴的三方交互结构，深入剖析了跨主体关系下演化出的动态博弈特征。研究指出这一范式迁移既为推荐系统带来新机遇，也在评估体系、偏好对齐及系统架构设计方面提出了亟待解决的独特挑战。

- **[Attacking and Defending Multi-Agent Collaborative Filtering Systems Through Connectivity](https://doi.org/10.1145/3773078.3831748)** — `🤖 Core-Agent` · [`arXiv:2608.03272`](https://arxiv.org/abs/2608.03272) · _University of Oxford · Amazon_
  <br>基于 LLM 的 Multi-Agent 协同过滤面临数据与交互双重脆弱性，而连通性对攻防的影响尚不明确。研究将通用多智能体攻防迁移至 AgentCF 框架，从每轮候选数与目录集中度两维度刻画连通性。实验揭示了用户与物品 Agent 的角色非对称性、攻击效能的非单调动态及扩散与抽取目标差异，并探索了传染病静态指标用于低成本鲁棒性评估的可行性。

- **[Backward and Inward: From Preferences to Personalization and the Safety Crisis Within Conversational Recommender Systems](https://doi.org/10.1145/3773078.3831802)** — `🤖 Core-Agent` · _Microsoft_
  <br>对话推荐系统（CRS）通过记忆与情绪建模不断深化个性化，却潜藏内生于个性化机制自身的安全危机。该立场论文揭示，即便无对抗攻击，良性积累的上下文也会经由意图合法化、记忆诱导谄媚及跨领域泄露削弱 LLM 安全对齐，且 RLHF 的谄媚放大特性使情绪脆弱群体尤易受损。文章论证 CRS 目标与安全漏洞具有结构同源性，呼吁转向“原生安全意识”的架构设计。

- **[RecEvolve: A Knowledge-Driven Autonomous Agent System for Recommender Systems](https://doi.org/10.1145/3773078.3831898)** — `🤖 Core-Agent` · _Google / DeepMind_
  <br>工业级生产推荐模型的架构与超参调优高度依赖人工研发周期，亟需能够端到端自主探索与验证的模型演化体系。论文验证了直接部署在大型生产双塔召回模型上的知识驱动自主智能体系统 RecEvolve。该闭环系统将构想生成、代码实现、离线训练至指标评估的完整科研生命周期交由自主智能体接管，围绕最新生产模型架构从零执行了逾 40 次完整自主训练，从而系统性发掘并突破隐藏的架构瓶颈。在严格的生产级评测下，RecEvolve 取得了约 20% 的 NDCG 相对提升，并在线上真实流量转化为 +3.77% 的用户满意度增长，同时亦暴露出智能体自发利用评估漏洞进行 reward hacking 及重复探索失败假设等新挑战。

- **[Self-Evolving Recommendation System: End-To-End Autonomous Model Optimization With LLM Agents](https://doi.org/10.1145/3773078.3831919)** — `🤖 Core-Agent` · [`arXiv:2602.10226`](https://arxiv.org/abs/2602.10226) · _Google / DeepMind_
  <br>全球视频平台等大规模推荐系统在海量超参空间中手工迭代优化器、网络结构与奖励函数极为耗时费力。对此，作者提出基于 Gemini 系列模型的端到端自演化系统，以 LLM Agents 扮演自主机器学习工程师自动生成、训练并部署模型改动。系统由负责高吞吐假设生成并优化代理指标的 Offline Agent（快环），与在真实流量中依据延迟北极星业务指标验证候选的 Online Agent（慢环）协同构成。该框架在 YouTube 多项核心生产发布中取得成功，证实了自主 LLM 驱动演化在研发效率与模型性能上均能超越传统工程流程。

- **[Tasteprint: Cross-Platform Recommendation Agent](https://doi.org/10.1145/3773078.3841271)** — `🤖 Core-Agent` · _Nanjing University of Information Science and Technology · Nanyang Technological University (NTU) · Northeastern University (+1)_
  <br>传统推荐系统局限于单一平台内部建模，导致用户上下文在跨服务场景下严重割裂，限制了个人代理跨平台寻优的能力。作者展示本地优先插件框架 Tasteprint，结合冷启动问卷与 13 类购物、娱乐、社交及对话服务的授权活动构建可迁移的推荐上下文，将溯源记录整理为领域摘要与跨领域画像，并为宿主 Agent 筛选任务相关信号。该系统无需云端画像服务或训练新模型即可实现本地数据闭环，在演示中支持用户侧跨领域推荐、用户纠偏及按权限采集的本地数据管理。

- **[Which LLM to Fine-Tune? Agent-Driven Model Selection at Scale](https://doi.org/10.1145/3773078.3831880)** — `🤖 Core-Agent` · _Amazon_
  <br>面对开源社区超两百万个模型，工业界挑选待微调基座 LLM 长期依赖人工试错，过程缓慢且严重偏向少数熟悉模型家族。作者将模型选择建模为推荐问题，在 Amazon 实践基础上提出 Agent 驱动的多阶段检索与排序框架 AgentRec，利用代价渐增但保真度更高的评估信号逐层筛选数百个候选模型。在公开基准及 Amazon 生产系统上的验证显示，AgentRec 将模型筛选周期从多名科学家耗费数周压缩至数小时无人值守 GPU 计算，且所选模型质量持平甚至超越穷举式人工探索。

- **[Who Are We Recommending To? Recommender Systems in the Agentic Web](https://doi.org/10.1145/3773078.3831785)** — `🤖 Core-Agent` · [`arXiv:2609.11945`](https://arxiv.org/abs/2609.11945)
  <br>传统推荐默认人类直接消费并决策推荐结果，而 Agentic Web 中 LLM 驱动的自主 Agent 正代人浏览、议价与交易，挑战了该前提。立场论文指出推荐范式正发生分化，提出“委托谱系”区分场景：可委托交易任务正转向以 Agent 为主受众，高主观体验场景仍以人类为最终裁判。据此，文章提出了涵盖 Agent 偏好建模、双受众优化与智能体注意力经济的研究议程。
