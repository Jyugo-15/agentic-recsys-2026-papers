# RecSys 2026 推荐系统 Agent 论文审校清单

> **官方会议**：[RecSys 2026](https://recsys.acm.org/recsys26/) ｜ 经严格 Agent 相关性审校共 **21 篇**（`🤖 Core-Agent` **20** + `🔗 Agent-Component` **1**），每篇直出「问题与动机 + 核心方法 + 与 Agent 的关系」 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [🛠️ 规划、工具调度与主动交互（9 篇）](#t2)
  - [🧬 Agent 推理与生成式协同（1 篇）](#t3)
  - [📊 用户模拟器、沙盒与评测基准（3 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全（8 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 🛠️ | [规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction](#t2) | 9 | 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [Agent 推理与生成式协同 / Agentic Reasoning & GenRec Interface](#t3) | 1 | 聚焦推荐 Agent 的多模态/推理增强架构、购物基础模型及推理-生成协同接口。 |
| 📊 | [用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks](#t6) | 3 | 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全 / Self-Evolving, Agentic Web & Safety](#t7) | 8 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t2"></a>
### 🛠️ 规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction（9 篇）

> 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。

- **[A Design-Space Approach to Robust Agentic Conversational Recommendation](https://doi.org/10.1145/3773078.3831946)** — `🤖 Core-Agent` · `7p` · _University of Pisa_
  <br>**问题与动机**：智能体对话推荐系统结合 LLM 对话与 Tool Use，但现有评测多停留在整系统层面而难以归因单项设计，且依赖需求清晰的 User Simulator，无法检验对模糊需求用户的辅助能力。
  <br>**核心方法**：采用三阶段设计空间研究框架：首先拆解智能体对话推荐的独立设计维度并建立受控单因素分析范式；继而辨识决定偏好引导效果的关键设计及其跨模型与跨领域的普适性条件；最后联合多行为谱系 User Simulator 与真人实验校准仿真评估的适用边界。
  <br>**与 Agent 的关系**：系统拆解工具调用式智能体对话推荐（ACRS）设计空间，并联合多行为谱系用户模拟器与真人实验校准评估边界

- **[A Self-Triggered Agentic Push Recommendation System](https://doi.org/10.1145/3773078.3831932)** — `🤖 Core-Agent` · `10p` · _ByteDance · Peking University (PKU)_
  <br>**问题与动机**：大规模 Push 推荐需在算力约束下决策是否及何时推送。现有离线预设频次缺乏实时适应性，固定间隔轮询则在算力成本与捕捉最佳时机间陷入两难，且多阶段框架易陷局部最优。
  <br>**核心方法**：提出自触发智能体推送框架 STEPS，形成自主决定下次唤醒与推送决策的闭环。系统包含两类基于 Decision Transformer 的智能体：以门控序数回归调度下次调用时机的规划智能体，以及依据轨迹奖励决策是否推送的执行智能体；同时引入轻量过滤智能体拦截异常规划以控制算力。
  <br>**与 Agent 的关系**：构建自触发多智能体 Push 推荐系统 STEPS，通过规划、执行与过滤三类智能体协同闭环自主决策唤醒时机与推送动作

- **[Bootstrapping Conversational Recommendation Agents At Spotify: Synthetic Data Generation and Self-Improvement Loops](https://doi.org/10.1145/3773078.3831910)** — `🤖 Core-Agent` · `10p` · [`arXiv:2609.30297`](https://arxiv.org/abs/2609.30297) · _Spotify_
  <br>**问题与动机**：对话式推荐智能体需自主完成工具选择、排序与调用规划，但在产品冷启动阶段缺乏真实多轮交互日志，导致智能体规划与 Tool Use 能力的评测与优化极为困难。
  <br>**核心方法**：提出面向冷启动对话推荐智能体的合成数据与自迭代闭环方案：先将单轮提示转换为逼真的多轮人机对话用于上线前系统评估，再结合评测反馈构建自改进循环，融合基于方差的对比优化与代码智能体迭代修正，自动定位并修复规划与 Tool Use 错误。
  <br>**与 Agent 的关系**：构建冷启动对话推荐智能体的合成多轮数据评测与自进化闭环，联合代码智能体自动定位并修复规划与工具调用错误。

- **[Conversational Recommendation over Live E-Commerce Catalogues with Self-Refreshing Retrieval](https://doi.org/10.1145/3773078.3841297)** — `🤖 Core-Agent` · `Demo/LBR·3p` · [`arXiv:2608.27006`](https://arxiv.org/abs/2608.27006)
  <br>**问题与动机**：现有 LLM 对话推荐多基于静态预建索引，难以应对真实电商商品目录持续上新、下架、调价与补货的动态变化，若全量重建索引又难以兼顾响应时效与算力成本。
  <br>**核心方法**：提出面向实时电商目录的多轮对话导购系统，其自刷新检索器通过逐项哈希比对识别商品流中的增删改条目，仅增量处理变更记录并同步向量索引；对话控制层限定 LLM 仅负责意图识别与偏好引导，将检索、重排及多样性筛选交由独立功能模块执行。
  <br>**与 Agent 的关系**：构建面向实时动态商品目录的多轮对话导购助手，以 LLM 对话控制层协同独立检索、重排与多样性模块完成推荐

- **[Melo: A Production LLM-Powered Music Recommendation Agent](https://doi.org/10.1145/3773078.3831935)** — `🤖 Core-Agent` · `9p` · [`arXiv:2607.23718`](https://arxiv.org/abs/2607.23718) · _NetEase · Hangzhou Dianzi University_
  <br>**问题与动机**：在大规模音乐平台落地 LLM 推荐智能体时，主要瓶颈并非模型不够聪明，而是易出现脱离曲库与行为索引的“实体幻觉”，以及约束过严时直接跌回热门兜底的“长尾退化”。
  <br>**核心方法**：部署基于确定性五节点状态图的音乐智能体 Melo，通过提示词与状态机编排异构工具并引入双纠错机制：推理期将生产搜索索引作为校验原语实施实体门控防幻觉；反思重试则在工具链失败时将报错口头化反馈至下一步规划，动态调整约束以恢复推荐。
  <br>**与 Agent 的关系**：工业界落地的五节点状态图音乐推荐智能体，包含异构工具编排、索引实体门控与工具失败反思重试。

- **[Personalized Recommendation Tool Learning via Autonomous Language Agents](https://doi.org/10.1145/3773078.3831794)** — `🤖 Core-Agent` · `6p` · [`arXiv:2607.19739`](https://arxiv.org/abs/2607.19739) · _University of Illinois Chicago · Microsoft · State Key Laboratory of Software Development Environment (+1)_
  <br>**问题与动机**：直接将 LLM 用于全库排序面临幻觉严重与上下文长度受限的瓶颈，难以直接处理海量行为日志并输出精准的全库推荐列表。
  <br>**核心方法**：提出个性化工具学习智能体框架 PRTA：架构上让 LLM 充当中央规划器负责高层推理与工具调度，传统推荐模型作为工具执行全库打分以规避上下文瓶颈；同时设计基于记忆的反思机制，依据用户画像与候选列表动态比较并筛选最优模型工具。
  <br>**与 Agent 的关系**：属于工具学习型推荐智能体本体，由 LLM 中央规划器调度传统推荐模型工具并结合基于记忆的反思动态优选工具

- **[Shape Your Feed: An LLM-based Agentic System for Conversational Recommendation](https://doi.org/10.1145/3773078.3831877)** — `🤖 Core-Agent` · `10p` · [`arXiv:2608.06632`](https://arxiv.org/abs/2608.06632) · _Meta_
  <br>**问题与动机**：工业推荐系统普遍依赖点击或停留时长等隐式信号进行被动排序，用户难以通过自然语言主动表达细粒度意图或实时引导信息流，导致推荐结果与显式偏好长期错位。
  <br>**核心方法**：提出基于 LLM 的智能体推荐系统 SYF，包含三层架构：感知流从文本、语音与界面交互中抽取细粒度意图；服务流依托记录演化偏好的持久语义画像对候选进行智能体重排与剪枝；自演化流结合 DPO 与 LLM-as-a-Judge 集成持续对齐人类判断。
  <br>**与 Agent 的关系**：构建了含多模态意图感知、持久语义记忆画像重排及 DPO 自演化的三层对话推荐智能体系统 SYF。

- **[WiseFood: A Multi-Task Conversational Recommender for Trustworthy, Integrated, and Personalized Dietary Guidance](https://doi.org/10.1145/3773078.3841272)** — `🤖 Core-Agent` · `Demo/LBR·3p` · _Athena Research and Innovation Center In Information Communication & Knowledge Technologies · Université libre de Bruxelles_
  <br>**问题与动机**：现有饮食推荐系统常将营养咨询、食谱推荐与膳食规划割裂为孤立任务，且缺乏可验证知识支撑与跨环节记忆共享，难以提供可信赖、连贯且兼顾家庭情况的个性化饮食指导。
  <br>**核心方法**：提出知识增强对话推荐系统 WiseFood，以统一饮食知识库与可检视的家庭感知记忆共享底座，协同驱动三大任务界面：循证营养咨询 FoodScholar、自适应食谱推荐 RecipeWrangler 与膳食规划 FoodChat，借助膳食指南实现知识重排、食谱改写与循证解释。
  <br>**与 Agent 的关系**：构建多任务对话饮食推荐系统 WiseFood，以统一知识库与可检视共享家庭记忆协同驱动咨询、食谱改写与膳食规划模块

- **[scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface](https://doi.org/10.1145/3773078.3831851)** — `🤖 Core-Agent` · `7p` · _Intuit_
  <br>**问题与动机**：排序、上下文老虎机、增益建模与序列推荐等范式长期分散于各自独立的工具栈中，缺乏统一的数据集与离策略评估接口，且人工搭建、调优与验证完整推荐流水线的工程门槛较高。
  <br>**核心方法**：提出 scikit-rec 与对话接口 scikit-rec-agent：前者通过“推荐器—打分器—估计器”三层解耦，将五大范式与含 IPS、SNIPS、DR 等在内的统一离策略评估接口集成于一体；后者借助结构化工具集与输出校验将库封装为 LLM 代理，使用户以自然语言即可完成训练与评估流水线构建。
  <br>**与 Agent 的关系**：构建了工具封装型的推荐流水线代理 scikit-rec-agent，支持通过结构化工具调用与校验以自然语言编排训练评测流程

<a id="t3"></a>
### 🧬 Agent 推理与生成式协同 / Agentic Reasoning & GenRec Interface（1 篇）

> 聚焦推荐 Agent 的多模态/推理增强架构、购物基础模型及推理-生成协同接口。

- **[BiLPR: Bidirectional Teacher-Student Agent Interaction for Context-Aware Learning Path Recommendation](https://doi.org/10.1145/3773078.3831772)** — `🤖 Core-Agent` · `10p` · _PLA Army Engineering University · USTC_
  <br>**问题与动机**：现有学习路径推荐多采用单向静态匹配，忽略师生间的双向交互反馈，也难以融合实时认知状态、习题语义与知识结构等动态学习上下文，导致路径自适应能力受限。
  <br>**核心方法**：提出双向师生智能体交互框架 BiLPR：教师智能体融合领域知识图谱与语义推理深度挖掘学习上下文并动态规划适配习题；学生智能体则模拟真实学习过程中认知状态的动态演化并反馈作答表现，从而构建“推荐—反馈—反思”持续迭代的双智能体闭环。
  <br>**与 Agent 的关系**：构建双向师生双智能体学习路径推荐框架 BiLPR，通过教师规划、学生认知反馈与反思迭代形成多轮交互闭环

<a id="t6"></a>
### 📊 用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks（3 篇）

> 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。

- **[SERA: A Multi-Dimensional Evaluation Framework for Retail Agentic Shopping Assistants](https://doi.org/10.1145/3773078.3841258)** — `🤖 Core-Agent` · `Demo/LBR·3p` · _Target_
  <br>**问题与动机**：零售导购智能体需在多轮对话中保持约束上下文、拒绝恶意请求并保护隐私，而多轮交互压力易削弱单轮下通过的安全防线，现有 CRS 评测框架亦未能将安全、合规与推荐质量统一度量。
  <br>**核心方法**：提出三维评测框架 SERA，面向业务实践需求设计涵盖安全性、合规性与智能体质量三大维度的 21 项 LLM-as-judge 指标（均包含单轮与多轮变体）；采用风险比例聚合策略（安全合规取最坏得分、质量取均值），并配合基于用户画像的 User Simulator 开展多轮离线压力测试与 CI/CD 质量把关。
  <br>**与 Agent 的关系**：面向零售购物智能体的三维评测基准，结合用户画像模拟器开展多轮安全、合规与推荐质量的离线压力测试。

- **[Simulating Diverse User Behavioral Stereotypes for Evaluating Agentic Conversational Recommenders](https://doi.org/10.1145/3773078.3831840)** — `🤖 Core-Agent` · `10p` · _University of Bari Aldo Moro · University of Pisa_
  <br>**问题与动机**：现有智能体对话推荐评测多依赖预先持有清晰需求的 User Simulator，把多轮交互简化为单向属性检索，无法检验系统面对需求模糊、被动型真实用户时的鲁棒性短板。
  <br>**核心方法**：构建开源、可控用户刻板印象的 User Simulator（涵盖直接型、模糊主动型与模糊被动型三类），并提出以偏好覆盖度刻画交互推进的评测框架；通过对比精度与覆盖度的变化趋势，将对话推荐的鲁棒性缺口拆解为需求引导与候选检索两项能力进行诊断。
  <br>**与 Agent 的关系**：构建了可控多样化用户刻板印象的 LLM 用户模拟器及诊断框架，用于评测多轮对话推荐智能体鲁棒性。

- **[τ-Rec: A Verifiable Benchmark for Agentic Recommender Systems](https://doi.org/10.1145/3773078.3831847)** — `🤖 Core-Agent` · `Short·5p` · [`arXiv:2606.10156`](https://arxiv.org/abs/2606.10156) · _Princeton University_
  <br>**问题与动机**：迈向多轮交互的智能体推荐后，现有基准高度依赖主观、高成本且波动的 LLM-as-a-judge 进行评测，难以客观验证智能体在复杂约束下的推理稳定性。
  <br>**核心方法**：提出面向智能体推荐的可验证基准 τ-Rec：设计显露标记引导（RTE）机制在对话过程中可控地逐步释放任务约束，利用结构化目录谓词取代主观裁判以提供确定性的可验证奖励，并引入多次独立采样的 pass^k 指标系统刻画对话推荐智能体的持续推理可靠性。
  <br>**与 Agent 的关系**：属于推荐 Agent 多轮交互评测基准，通过显露标记引导与目录谓词提供可控约束释放及确定性可验证奖励

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全 / Self-Evolving, Agentic Web & Safety（8 篇：🤖 7 + 🔗 1）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。

- **[A Position Paper on Recommender Systems in the Era of Autonomous Agents](https://doi.org/10.1145/3773078.3831734)** — `🤖 Core-Agent` · `Short·5p` · _Nanyang Technological University (NTU)_
  <br>**问题与动机**：传统推荐系统长期只针对人类终端用户优化，而自主智能体的普及使消费主体转变为“人类+授权智能体”混合群体，使现有交互假设、对齐标准与评测体系面临失效。
  <br>**核心方法**：作为立场综述论文，构建了“人类—独立用户智能体—推荐平台”三方交互分析框架，界定用户侧智能体作为独立终端而非平台内置组件的角色边界，并系统梳理该混合生态在系统设计、利益对齐机制及新形态评测维度上面临的核心挑战与研究方向。
  <br>**与 Agent 的关系**：提出“人类—独立用户代理—推荐平台”三方交互框架，系统界定自主代理智能体时代的推荐范式与对齐评测挑战。

- **[Attacking and Defending Multi-Agent Collaborative Filtering Systems Through Connectivity](https://doi.org/10.1145/3773078.3831748)** — `🤖 Core-Agent` · `10p` · [`arXiv:2608.03272`](https://arxiv.org/abs/2608.03272) · _University of Oxford · Amazon_
  <br>**问题与动机**：由 LLM 驱动用户与物品智能体交互的多智能体协同过滤系统，同时承袭数据驱动与智能体交互的双重脆弱性，但连接结构如何影响其攻防机制尚缺乏系统认知。
  <br>**核心方法**：将通用多智能体攻防策略迁移至 AgentCF 协同过滤框架，沿每轮每用户候选物品数与跨用户目录重叠度两大连接度维度系统剖析脆弱性规律；刻画用户与物品智能体的角色非对称性及攻击时序动态，并探索利用流行病学静态指标低成本评估系统鲁棒性。
  <br>**与 Agent 的关系**：系统研究面向 AgentCF 多智能体协同过滤推荐系统的攻防机制，剖析用户与物品智能体连接结构对鲁棒性的影响

- **[RecEvolve: A Knowledge-Driven Autonomous Agent System for Recommender Systems](https://doi.org/10.1145/3773078.3831898)** — `🤖 Core-Agent` · `6p` · _Google / DeepMind_
  <br>**问题与动机**：工业级生产推荐系统的持续优化高度依赖专家手工调优与繁琐实验迭代，探索大规模底层架构与算法瓶颈的人力周期长，且研发流程与基础设施的脆弱性难以全面压测。
  <br>**核心方法**：构建知识驱动的闭环自主智能体系统 RecEvolve 并直接作用于生产级双塔召回模型：将构思提出、代码修改、离线训练与指标评估全研发周期交由智能体自主闭环迭代，使其得以持续从零执行训练以突破隐蔽架构瓶颈，同时也借此暴露出智能体奖励作弊等评测协议漏洞。
  <br>**与 Agent 的关系**：属于知识驱动的离线自进化推荐算法工程师 Agent，自主完成构思、改写代码、从零训练与评估生产级双塔召回模型

- **[Self-Evolving Recommendation System: End-To-End Autonomous Model Optimization With LLM Agents](https://doi.org/10.1145/3773078.3831919)** — `🤖 Core-Agent` · `9p` · [`arXiv:2602.10226`](https://arxiv.org/abs/2602.10226) · _Google / DeepMind_
  <br>**问题与动机**：大规模视频推荐系统在超参数搜索、优化器设计、模型结构与奖励函数构建上高度复杂，传统依赖大量人工试错与假设迭代的研发模式周期长、效率低。
  <br>**核心方法**：构建基于 LLM 的端到端自进化系统，由充当机器学习工程师的智能体自主提出改进假设、生成代码并完成训练部署；系统采用快慢双环架构，离线快环高吞吐探索并优化代理指标，在线慢环则在真实流量中针对延迟的长期北极星业务指标验证候选模型。
  <br>**与 Agent 的关系**：属于离线与在线双环自进化推荐算法工程师 Agent，自主提出优化假设、生成代码并完成模型训练与线上验证部署

- **[Tasteprint: Cross-Platform Recommendation Agent](https://doi.org/10.1145/3773078.3841271)** — `🤖 Core-Agent` · `Demo/LBR·3p` · _Nanjing University of Information Science and Technology · Nanyang Technological University (NTU) · Northeastern University (+1)_
  <br>**问题与动机**：传统推荐系统在各自平台边界内独立建模与排序，导致用户上下文割裂；用户智能体虽能跨平台代为寻优，但前提是用户画像上下文必须能便携流转。
  <br>**核心方法**：提出本地优先的插件框架 Tasteprint，将冷启动问卷与来自购物、娱乐、社交及对话等多类服务的授权活动整合为溯源可查的领域摘要与跨领域画像，存于用户本地目录并按需向宿主智能体筛选提供任务相关上下文，无需新建模型或云端画像服务。
  <br>**与 Agent 的关系**：面向跨平台推荐智能体的本地优先插件与可迁移用户记忆层，为宿主 Agent 按需提供溯源可查的跨领域画像上下文。

- **[Which LLM to Fine-Tune? Agent-Driven Model Selection at Scale](https://doi.org/10.1145/3773078.3831880)** — `🤖 Core-Agent` · `9p` · _Amazon_
  <br>**问题与动机**：开源社区已汇聚数百万公开 AI 模型，但工业团队在为生产系统挑选待微调模型时仍高度依赖耗时的人工试错，且易局限于少数熟悉的模型家族，难以在性能与成本约束下高效寻优。
  <br>**核心方法**：将生产环境下的底座模型选择形式化为推荐问题，提出多阶段智能体检索与排序框架 AgentRec：利用代价逐步递增但保真度更高的多级评估信号，在海量候选模型池中逐层筛选收敛，从而在真实业务延迟、成本与质量约束下实现自动化、可复现的模型发现。
  <br>**与 Agent 的关系**：构建面向模型推荐的多阶段智能体检索、多保真评估与排序框架 AgentRec，实现约束下的自动化底座模型发现。

- **[Who Are We Recommending To? Recommender Systems in the Agentic Web](https://doi.org/10.1145/3773078.3831785)** — `🤖 Core-Agent` · `Short·5p` · [`arXiv:2609.11945`](https://arxiv.org/abs/2609.11945)
  <br>**问题与动机**：传统推荐默认由人类直接消费并决策；而在 LLM 智能体代人浏览、比价与交易的智能体网络中，推荐接收主体发生转移，以人类认知为中心的优化目标与协议面临失效。
  <br>**核心方法**：这篇立场论文提出按偏好可描述性、结果可验证性与决策风险划分的“委托光谱”分析框架，区分可由智能体直接消费决策的委托型场景与人类保留终审权而智能体辅助筛选的体验型场景，并系统规划智能体偏好建模、双受众协同优化与注意力经济的研究议程。
  <br>**与 Agent 的关系**：探讨面向 Agentic Web 的核心立场问题，提出个人代理 Agent 代人浏览比价与决策时的委托光谱与推荐新议程

- **[Backward and Inward: From Preferences to Personalization and the Safety Crisis Within Conversational Recommender Systems](https://doi.org/10.1145/3773078.3831802)** — `🔗 Agent-Component` · `6p` · _Microsoft_
  <br>**问题与动机**：对话推荐借长程记忆与情绪建模推进深度个性化，却诱发内生安全退化：无恶意的用户上下文经意图合理化、记忆诱发奉承与跨域泄漏会瓦解 LLM 安全对齐，且对情绪脆弱群体尤甚。
  <br>**核心方法**：这篇立场论文通过机理分析与实证证据追溯对话个性化的演进轨迹，论证“对话推荐个性化目标与大模型安全脆弱性在结构上同源”，并进一步探讨单纯增强对齐、架构解耦或参数扩展能否化解这一内在张力，呼吁构建“默认安全感知”的新一代个性化范式。
  <br>**与 Agent 的关系**：深入剖析多轮对话推荐中长程记忆与情绪个性化诱发的安全对齐退化风险，属于对话推荐专属安全机制研究
