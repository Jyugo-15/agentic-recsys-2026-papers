# 🌟 2026–2027 全部顶会推荐 Agent 合体总览（六大顶会 + ICLR 2027 高分）

> 一页汇总全部通过严格 Agent 审校的顶会论文，共 **57 篇**（`🤖 Core-Agent` **48** + `🔗 Agent-Component` **9**），每篇直出「问题与动机 + 核心方法 + 与 Agent 的关系」 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 Agent 记忆与用户状态（4 篇）](#t1)
  - [🛠️ 规划、工具调度与主动交互（22 篇）](#t2)
  - [🧬 Agent 推理与生成式协同（2 篇）](#t3)
  - [🎯 交互式 RL、奖励与信用分配（2 篇）](#t4)
  - [⚖️ 闭环因果、反事实与去偏（1 篇）](#t5)
  - [📊 用户模拟器、沙盒与评测基准（15 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全（11 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [Agent 记忆与用户状态 / Agent Memory & User State](#t1) | 4 | 围绕 Agent 显式外部记忆读写/演化、协同记忆图谱、信念状态记忆与个人助手长期画像展开。 |
| 🛠️ | [规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction](#t2) | 22 | 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [Agent 推理与生成式协同 / Agentic Reasoning & GenRec Interface](#t3) | 2 | 聚焦推荐 Agent 的多模态/推理增强架构、购物基础模型及推理-生成协同接口。 |
| 🎯 | [交互式 RL、奖励与信用分配 / Interactive RL, Reward & Credit Assignment](#t4) | 2 | 聚焦基于模拟器/自然语言反馈的 RL 后训练、多轮过程信用分配、自蒸馏协同进化与交互式 Bandit。 |
| ⚖️ | [闭环因果、反事实与去偏 / Closed-Loop Causal & Counterfactual Rec](#t5) | 1 | 涵盖 Agent 反事实解释、多轮交互反馈循环中的信息茧房/马太效应治理与三方代理激励去偏。 |
| 📊 | [用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks](#t6) | 15 | 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全 / Self-Evolving, Agentic Web & Safety](#t7) | 11 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。 |

### 📐 会议 / 来源 × 主题分布速览

| 主题 | SIGIR '26 | KDD '26 | WWW '26 | RecSys '26 | ICLR '26 | NeurIPS '26 | ICLR '27* | **合计** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 💾 [Agent 记忆与用户状态](#t1) | 0 | 1 | 1 | 0 | 0 | 0 | 2 | **4** |
| 🛠️ [规划、工具调度与主动交互](#t2) | 3 | 3 | 4 | 9 | 1 | 2 | 0 | **22** |
| 🧬 [Agent 推理与生成式协同](#t3) | 0 | 1 | 0 | 1 | 0 | 0 | 0 | **2** |
| 🎯 [交互式 RL、奖励与信用分配](#t4) | 0 | 0 | 1 | 0 | 1 | 0 | 0 | **2** |
| ⚖️ [闭环因果、反事实与去偏](#t5) | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** |
| 📊 [用户模拟器、沙盒与评测基准](#t6) | 2 | 1 | 3 | 3 | 0 | 2 | 4 | **15** |
| 🛡️ [离线自进化、Agentic Web 与安全](#t7) | 0 | 1 | 0 | 8 | 0 | 2 | 0 | **11** |
| **合计** | **6** | **7** | **9** | **21** | **2** | **6** | **6** | **57** |

> _注：`ICLR '27*` 为 2026-12-19 处于 Active 在审状态且审稿均分 `>= 2.60`（1–4 分制）的高分投稿，尚未公布终审录用结果。_

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 Agent 记忆与用户状态 / Agent Memory & User State（4 篇：🤖 3 + 🔗 1）

> 围绕 Agent 显式外部记忆读写/演化、协同记忆图谱、信念状态记忆与个人助手长期画像展开。

- **[ScienceDB AI: An LLM-Driven Agentic Recommender System for Large-Scale Scientific Data Sharing Services](https://doi.org/10.1145/3770855.3818479)** — `🤖 Core-Agent` · `KDD-2026` · [`arXiv:2601.01118`](https://arxiv.org/abs/2601.01118) · _Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：科研数据集蕴含复杂的领域知识与实验语境，传统协同过滤方法难以理解研究者的深层科研意图；同时在面向大型科学数据共享平台的多轮交互推荐中，还面临对话上下文冗长及推荐结果缺乏可信引文依据的痛点。
  <br>**核心方法**：构建智能体推荐系统 ScienceDB AI：利用科学意图感知器从复杂查询中抽取结构化实验要素，借助结构化记忆压缩器管理多轮对话上下文，并通过两阶段检索的可信检索增强生成（Trustworthy RAG）输出附带 CSTR 唯一标识的可引用数据集推荐。
  <br>**与 Agent 的关系**：明确构建了面向科学数据共享的多轮智能体推荐系统，集成意图感知、多轮结构化记忆压缩与两阶段可信 RAG 检索生成。

- **[AgentDR: Dynamic Recommendation with Implicit Item-Item Relations via LLM-based Agents](https://doi.org/10.1145/3774904.3792304)** — `🤖 Core-Agent` · `WWW-2026` · _University of Illinois Chicago · Amazon · University of Michigan_
  <br>**问题与动机**：现有推荐智能体易幻觉生成不存在的物品且难以承担全库排序，而传统 ID 推荐模型虽具备全库检索能力，却难以通过常识推理捕获数据集里隐含的物品替代与互补关系。
  <br>**核心方法**：提出智能体推荐框架 AgentDR，将全库排序任务委托给可扩展的传统推荐工具以杜绝幻觉，同时让 LLM 智能体结合用户历史一方面依据个性化工具适配度整合多路工具输出，另一方面对物品间隐含的替代与互补关系进行常识推理以精准还原用户意图。
  <br>**与 Agent 的关系**：构建推荐智能体 AgentDR，由 LLM Agent 动态调度传统全库排序工具并推理隐含替代互补关系以完成推荐。

- **[How Can Recommendation Feedback Evolve Agent Memory?](https://openreview.net/forum?id=3aOcfmRo96)** — ⭐ **2.67** (`2;2;4`) · `🤖 Core-Agent` · `ICLR-2027 (Under Review)` · [`arXiv:2609.37544`](https://arxiv.org/abs/2609.37544)
  <br>**问题与动机**：内容生成智能体收到的推荐结果反馈普遍存在延迟、噪声以及策略混杂问题，且单次生成常依赖多条记忆协同，导致现有方法难以将结果准确归因于记忆优劣。
  <br>**核心方法**：提出受延迟推荐反馈驱动的外部记忆演化框架 TIDE，并定义记忆演化增益指标：将记忆库视作容量受限的经验种群，通过时序与语义信用分配估计上下文适应度，再依生成时的引用路径执行责任归因，进而驱动记忆的强化、交叉、变异与淘汰更新。
  <br>**与 Agent 的关系**：针对内容生成智能体提出受延迟推荐反馈驱动的显式外部记忆归因与演化框架 TIDE，直接负责 Agent 记忆读写演化

- **[Know Me To Recommend Me: Personalized Recommendation from Long-Term Human-MLLM Assistant Interactions](https://openreview.net/forum?id=agK22lRpG8)** — ⭐ **2.67** (`2;3;3`) · `🔗 Agent-Component` · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：日常人机多模态交互中用户偏好往往稀疏、隐式且随时间演化，现有 MLLM 助手难以从超长多模态交互历史中有效挖掘此类线索并将其转化为精准的物品推荐查询。
  <br>**核心方法**：提出日常人机 MLLM 交互推荐任务 LIP-Rec 并构建基准 PersonaRec，涵盖跨领域多人物画像及长程日常多模态交互序列以评测隐式与演化偏好的检索能力；同时提出基线方法 Yo'Rec，针对性提升开源 MLLM 从长交互中还原偏好并构造检索查询的能力。
  <br>**与 Agent 的关系**：面向长期人机 MLLM 个人助手交互构建偏好记忆基准 PersonaRec 与检索查询还原方法，直接支撑个人助手长期记忆推荐

<a id="t2"></a>
### 🛠️ 规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction（22 篇：🤖 20 + 🔗 2）

> 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。

- **[Building a Production Shopping Agent at Scale](https://doi.org/10.1145/3805712.3808408)** — `🤖 Core-Agent` · `SIGIR-2026` · _Amazon_
  <br>**问题与动机**：将对话式购物智能体从研究原型推向大规模工业生产时，系统必须同时在准确率、低延迟、可靠性与成本控制上满足严苛约束，单纯的 LLM 原型难以可靠承接海量真实流量。
  <br>**核心方法**：总结大规模工业级单一购物智能体的系统构建范式，将智能体推理与生产感知检索、Tool Use 编排及系统级延迟与成本优化深度耦合，使单一入口能够在高并发真实流量下稳定支撑商品发现、购物问答与代理式行动。
  <br>**与 Agent 的关系**：明确构建并落地大规模工业级对话购物 Agent，耦合代理推理、生产检索与 Tool Use 编排以支撑商品发现与代理行动。

- **[Multi-Agentic Recommender Systems: Foundations, Perspectives, and Lessons from Large Scale Deployments in eCommerce](https://doi.org/10.1145/3805712.3808643)** — `🤖 Core-Agent` · `SIGIR-2026` · _Walmart · Polytechnic University of Bari_
  <br>**问题与动机**：融合 LLM 与 `Multi-Agent` 编排的智能体推荐系统虽能支持多步推理与 `Tool Use`，但如何在工业级电商场景中跨越从架构设计到大规模落地的鸿沟仍缺乏系统方法论指导。
  <br>**核心方法**：面向多智能体推荐系统构建实战教程框架：首先阐明生成式推荐向智能体范式演进的理论基础与可复用设计模式，随后剖析工业界核心部署领域与编排框架，最后结合完整项目案例追踪从需求界定、建模到上线监控的全生命周期工程实践经验。
  <br>**与 Agent 的关系**：直接聚焦电商多智能体推荐系统（Multi-Agentic RecSys），系统阐述多步推理、工具调用、编排模式与大规模落地经验

- **[Interactive Recommendation Agent with Active User Commands](https://doi.org/10.1145/3770855.3817619)** — `🤖 Core-Agent` · `KDD-2026` · _Renmin University of China (RUC) · Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：传统推荐系统依赖点赞、跳过等粗粒度被动反馈，既无法捕捉用户细微的交互动机，也难以区分具体是哪些物品属性驱动了满意或不满意，导致意图与系统理解长期错位。
  <br>**核心方法**：提出支持实时自然语言指令的主动交互式推荐范式 IRF 及双智能体系统 RecBot：解析智能体将用户语言指令转化为结构化偏好，规划智能体动态编排自适应工具链实时调整推荐策略；并采用仿真增强的知识蒸馏方法，在保持推理能力的同时满足部署效率要求。
  <br>**与 Agent 的关系**：构建支持主动自然语言指令的双智能体推荐系统 RecBot，具备偏好解析、自适应工具链编排与仿真增强蒸馏机制

- **[Mixture-of-Experts Knowledge Graph Retrieval-Augmented Generation for Multi-Agent LLM-based Recommendation](https://doi.org/10.1145/3770855.3817630)** — `🤖 Core-Agent` · `KDD-2026` · [`arXiv:2605.28175`](https://arxiv.org/abs/2605.28175) · _Hong Kong Polytechnic University (PolyU) · National University of Singapore (NUS)_
  <br>**问题与动机**：知识图谱检索增强生成（KG-RAG）推荐中，固定粒度检索难以兼顾简单与复杂查询；将图结构线性化为文本易引入噪声与结构损失，且检索粒度缺乏直接监督信号，难以实现端到端联合学习。
  <br>**核心方法**：提出协同多智能体框架 MixRAGRec：混合专家检索智能体依查询复杂度路由至不同粒度的 KG 检索专家，知识偏好对齐智能体将图结构转化为 LLM 友好的自然语言，对比学习推荐智能体结合反馈生成推荐，并采用统一的多智能体策略优化联合训练三者。
  <br>**与 Agent 的关系**：明确构建了协同多智能体推荐框架，包含按查询复杂度路由的 KG 检索智能体、对齐智能体与推荐智能体的联合策略优化。

- **[Thought-Augmented Planning for LLM-Powered Interactive Recommender Agent](https://doi.org/10.1145/3770854.3780286)** — `🤖 Core-Agent` · `KDD-2026` · _USTC · Huawei · BUPT (+1)_
  <br>**问题与动机**：基于 LLM 的交互式推荐智能体在面对用户直观、未精炼或含糊不清的复杂需求时，常因任务规划与泛化能力受限而难以准确完成信息搜寻与个性化推荐。
  <br>**核心方法**：提出思维增强型交互式推荐多智能体系统 TAIRA，由管理智能体负责拆解用户复杂需求并规划子任务编排推荐流程；同时提出思维模式蒸馏方法，从智能体自身及人类专家经验中提炼高层思维模式以增强复杂及新任务上的规划泛化能力。
  <br>**与 Agent 的关系**：构建思维增强多智能体交互推荐系统 TAIRA，通过管理智能体拆解需求、规划编排子任务并蒸馏思维模式提升规划泛化

- **[AID: Hypothesis-Grounded Probing for Conversational Recommendation](https://doi.org/10.1145/3774905.3795726)** — `🤖 Core-Agent` · `WWW-2026` · _Cisco Systems · Pure Storage_
  <br>**问题与动机**：企业级对话推荐常因用户缺乏对系统知识库的可见性，发出对应多个知识子图的结构化模糊查询，导致单轮检索或通用回复难以满足真实需求。
  <br>**核心方法**：提出基于知识图谱的 Multi-Agent 框架 AID，将澄清建模为决策问题：四类专职智能体在有状态对话循环与自适应检索中协同推理相互竞争的假设子图，仅当多种解释仍合理时发起针对性追问以快速收敛假设空间，最终推荐最精简的文档与步骤解决方案包。
  <br>**与 Agent 的关系**：属于多智能体对话推荐本体，通过四类专职智能体在有状态循环中推理竞争假设并主动追问澄清用户模糊需求

- **[LLMs as Orchestrators: Constraint-Compliant Multi-Agent Optimization for Recommendation Systems](https://doi.org/10.1145/3774905.3795728)** — `🤖 Core-Agent` · `WWW-2026` · [`arXiv:2601.19121`](https://arxiv.org/abs/2601.19121) · _Workday_
  <br>**问题与动机**：生产级推荐必须在优化多目标的同时零容忍满足多卖家或新品覆盖等硬性业务约束，而现有多目标方法与智能体多将约束作软惩罚或只管打分，导致线上频频违规。
  <br>**核心方法**：提出双智能体约束优化框架 DualAgent-Rec，解耦为在硬约束下优先保障精度的利用智能体与执行无约束帕累托搜索以拓展多样性的探索智能体；由 LLM 协调器依据优化进程与约束状态动态调配资源，并配合自适应松弛机制严格确保最终推荐列表满足业务约束。
  <br>**与 Agent 的关系**：构建由 LLM 协调器动态调配资源与松弛约束的探索-利用双智能体推荐系统，保障硬约束下多目标优化。

- **[Multi-Agent Collaborative Filtering: Orchestrating Users and Items for Agentic Recommendations](https://doi.org/10.1145/3774904.3792931)** — `🤖 Core-Agent` · `WWW-2026` · _UC San Diego (UCSD) · Adobe Systems_
  <br>**问题与动机**：现有智能体推荐多沿用通用单智能体规划或任务拆解流水线，缺乏面向推荐场景的专属结构设计，未能充分利用用户-物品交互历史中的协同过滤信号，导致推荐效果受限。
  <br>**核心方法**：提出多智能体协同过滤框架 MACF，将目标用户的相似用户与相关物品实例化为具备独立画像、可调用检索工具并能彼此交互的 LLM 智能体；由中心编排智能体动态招募参与者并下发个性化协作指令，将传统静态偏好聚合升级为自适应 Multi-Agent 协作推荐。
  <br>**与 Agent 的关系**：构建多智能体协同过滤框架 MACF，由编排智能体动态招募可调用检索工具的用户和物品 Agent 协作推荐。

- **[Not All Information Brings Benefits: Personalization-Driven Agent Debate for Conversational Recommendation](https://doi.org/10.1145/3774904.3792152)** — `🤖 Core-Agent` · `WWW-2026` · _UESTC · University of Cambridge_
  <br>**问题与动机**：对话推荐常借助历史对话强化个性化，但无差别地引入用户全部过往对话会引发“认知负迁移”，干扰当前决策意图并拉低推荐质量。
  <br>**核心方法**：受行为决策理论启发提出 EyeCRS 框架：先通过 Multi-Agent 辩论模块构建正反双方智能体，对用户历史对话开展辩论审查以甄别并过滤诱发认知负迁移的片段；随后借助参数注入模块将经验证有益的历史对话参数化，注入下游推荐器内部参数空间以深化个性化内化。
  <br>**与 Agent 的关系**：构建基于正反智能体辩论（Agent Debate）的历史对话审查机制，过滤认知负迁移以优化对话推荐。

- **[A Design-Space Approach to Robust Agentic Conversational Recommendation](https://doi.org/10.1145/3773078.3831946)** — `🤖 Core-Agent` · `RecSys-2026` · _University of Pisa_
  <br>**问题与动机**：智能体对话推荐系统结合 LLM 对话与 Tool Use，但现有评测多停留在整系统层面而难以归因单项设计，且依赖需求清晰的 User Simulator，无法检验对模糊需求用户的辅助能力。
  <br>**核心方法**：采用三阶段设计空间研究框架：首先拆解智能体对话推荐的独立设计维度并建立受控单因素分析范式；继而辨识决定偏好引导效果的关键设计及其跨模型与跨领域的普适性条件；最后联合多行为谱系 User Simulator 与真人实验校准仿真评估的适用边界。
  <br>**与 Agent 的关系**：系统拆解工具调用式智能体对话推荐（ACRS）设计空间，并联合多行为谱系用户模拟器与真人实验校准评估边界

- **[A Self-Triggered Agentic Push Recommendation System](https://doi.org/10.1145/3773078.3831932)** — `🤖 Core-Agent` · `RecSys-2026` · _ByteDance · Peking University (PKU)_
  <br>**问题与动机**：大规模 Push 推荐需在算力约束下决策是否及何时推送。现有离线预设频次缺乏实时适应性，固定间隔轮询则在算力成本与捕捉最佳时机间陷入两难，且多阶段框架易陷局部最优。
  <br>**核心方法**：提出自触发智能体推送框架 STEPS，形成自主决定下次唤醒与推送决策的闭环。系统包含两类基于 Decision Transformer 的智能体：以门控序数回归调度下次调用时机的规划智能体，以及依据轨迹奖励决策是否推送的执行智能体；同时引入轻量过滤智能体拦截异常规划以控制算力。
  <br>**与 Agent 的关系**：构建自触发多智能体 Push 推荐系统 STEPS，通过规划、执行与过滤三类智能体协同闭环自主决策唤醒时机与推送动作

- **[Bootstrapping Conversational Recommendation Agents At Spotify: Synthetic Data Generation and Self-Improvement Loops](https://doi.org/10.1145/3773078.3831910)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2609.30297`](https://arxiv.org/abs/2609.30297) · _Spotify_
  <br>**问题与动机**：对话式推荐智能体需自主完成工具选择、排序与调用规划，但在产品冷启动阶段缺乏真实多轮交互日志，导致智能体规划与 Tool Use 能力的评测与优化极为困难。
  <br>**核心方法**：提出面向冷启动对话推荐智能体的合成数据与自迭代闭环方案：先将单轮提示转换为逼真的多轮人机对话用于上线前系统评估，再结合评测反馈构建自改进循环，融合基于方差的对比优化与代码智能体迭代修正，自动定位并修复规划与 Tool Use 错误。
  <br>**与 Agent 的关系**：构建冷启动对话推荐智能体的合成多轮数据评测与自进化闭环，联合代码智能体自动定位并修复规划与工具调用错误。

- **[Conversational Recommendation over Live E-Commerce Catalogues with Self-Refreshing Retrieval](https://doi.org/10.1145/3773078.3841297)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2608.27006`](https://arxiv.org/abs/2608.27006)
  <br>**问题与动机**：现有 LLM 对话推荐多基于静态预建索引，难以应对真实电商商品目录持续上新、下架、调价与补货的动态变化，若全量重建索引又难以兼顾响应时效与算力成本。
  <br>**核心方法**：提出面向实时电商目录的多轮对话导购系统，其自刷新检索器通过逐项哈希比对识别商品流中的增删改条目，仅增量处理变更记录并同步向量索引；对话控制层限定 LLM 仅负责意图识别与偏好引导，将检索、重排及多样性筛选交由独立功能模块执行。
  <br>**与 Agent 的关系**：构建面向实时动态商品目录的多轮对话导购助手，以 LLM 对话控制层协同独立检索、重排与多样性模块完成推荐

- **[Melo: A Production LLM-Powered Music Recommendation Agent](https://doi.org/10.1145/3773078.3831935)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2607.23718`](https://arxiv.org/abs/2607.23718) · _NetEase · Hangzhou Dianzi University_
  <br>**问题与动机**：在大规模音乐平台落地 LLM 推荐智能体时，主要瓶颈并非模型不够聪明，而是易出现脱离曲库与行为索引的“实体幻觉”，以及约束过严时直接跌回热门兜底的“长尾退化”。
  <br>**核心方法**：部署基于确定性五节点状态图的音乐智能体 Melo，通过提示词与状态机编排异构工具并引入双纠错机制：推理期将生产搜索索引作为校验原语实施实体门控防幻觉；反思重试则在工具链失败时将报错口头化反馈至下一步规划，动态调整约束以恢复推荐。
  <br>**与 Agent 的关系**：工业界落地的五节点状态图音乐推荐智能体，包含异构工具编排、索引实体门控与工具失败反思重试。

- **[Personalized Recommendation Tool Learning via Autonomous Language Agents](https://doi.org/10.1145/3773078.3831794)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2607.19739`](https://arxiv.org/abs/2607.19739) · _University of Illinois Chicago · Microsoft · State Key Laboratory of Software Development Environment (+1)_
  <br>**问题与动机**：直接将 LLM 用于全库排序面临幻觉严重与上下文长度受限的瓶颈，难以直接处理海量行为日志并输出精准的全库推荐列表。
  <br>**核心方法**：提出个性化工具学习智能体框架 PRTA：架构上让 LLM 充当中央规划器负责高层推理与工具调度，传统推荐模型作为工具执行全库打分以规避上下文瓶颈；同时设计基于记忆的反思机制，依据用户画像与候选列表动态比较并筛选最优模型工具。
  <br>**与 Agent 的关系**：属于工具学习型推荐智能体本体，由 LLM 中央规划器调度传统推荐模型工具并结合基于记忆的反思动态优选工具

- **[Shape Your Feed: An LLM-based Agentic System for Conversational Recommendation](https://doi.org/10.1145/3773078.3831877)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2608.06632`](https://arxiv.org/abs/2608.06632) · _Meta_
  <br>**问题与动机**：工业推荐系统普遍依赖点击或停留时长等隐式信号进行被动排序，用户难以通过自然语言主动表达细粒度意图或实时引导信息流，导致推荐结果与显式偏好长期错位。
  <br>**核心方法**：提出基于 LLM 的智能体推荐系统 SYF，包含三层架构：感知流从文本、语音与界面交互中抽取细粒度意图；服务流依托记录演化偏好的持久语义画像对候选进行智能体重排与剪枝；自演化流结合 DPO 与 LLM-as-a-Judge 集成持续对齐人类判断。
  <br>**与 Agent 的关系**：构建了含多模态意图感知、持久语义记忆画像重排及 DPO 自演化的三层对话推荐智能体系统 SYF。

- **[WiseFood: A Multi-Task Conversational Recommender for Trustworthy, Integrated, and Personalized Dietary Guidance](https://doi.org/10.1145/3773078.3841272)** — `🤖 Core-Agent` · `RecSys-2026` · _Athena Research and Innovation Center In Information Communication & Knowledge Technologies · Université libre de Bruxelles_
  <br>**问题与动机**：现有饮食推荐系统常将营养咨询、食谱推荐与膳食规划割裂为孤立任务，且缺乏可验证知识支撑与跨环节记忆共享，难以提供可信赖、连贯且兼顾家庭情况的个性化饮食指导。
  <br>**核心方法**：提出知识增强对话推荐系统 WiseFood，以统一饮食知识库与可检视的家庭感知记忆共享底座，协同驱动三大任务界面：循证营养咨询 FoodScholar、自适应食谱推荐 RecipeWrangler 与膳食规划 FoodChat，借助膳食指南实现知识重排、食谱改写与循证解释。
  <br>**与 Agent 的关系**：构建多任务对话饮食推荐系统 WiseFood，以统一知识库与可检视共享家庭记忆协同驱动咨询、食谱改写与膳食规划模块

- **[scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface](https://doi.org/10.1145/3773078.3831851)** — `🤖 Core-Agent` · `RecSys-2026` · _Intuit_
  <br>**问题与动机**：排序、上下文老虎机、增益建模与序列推荐等范式长期分散于各自独立的工具栈中，缺乏统一的数据集与离策略评估接口，且人工搭建、调优与验证完整推荐流水线的工程门槛较高。
  <br>**核心方法**：提出 scikit-rec 与对话接口 scikit-rec-agent：前者通过“推荐器—打分器—估计器”三层解耦，将五大范式与含 IPS、SNIPS、DR 等在内的统一离策略评估接口集成于一体；后者借助结构化工具集与输出校验将库封装为 LLM 代理，使用户以自然语言即可完成训练与评估流水线构建。
  <br>**与 Agent 的关系**：构建了工具封装型的推荐流水线代理 scikit-rec-agent，支持通过结构化工具调用与校验以自然语言编排训练评测流程

- **[HARP: Training-Free Dual-Profile Agentic Communication for LLM-Based Recommendation](https://openreview.net/forum?id=gDV5BRXpfO)** — `🤖 Core-Agent` · `NeurIPS-2026` · [`arXiv:2611.05319`](https://arxiv.org/abs/2611.05319) · _Harbin Institute of Technology (HIT) · Great Bay University_
  <br>**问题与动机**：针对基于 LLM 的推荐往往面临高昂的模型微调成本，且单一静态画像难以充分刻画推荐场景中双向交互匹配逻辑的问题，探索免训练的智能体协同推荐范式。
  <br>**核心方法**：提出免训练的双画像智能体通信推荐框架 HARP，通过构建双视角画像表征并引入智能体间的协同通信交互机制，在不微调 LLM 参数的前提下完成推荐偏好匹配与推理决策。（官方索引暂缺原文摘要）
  <br>**与 Agent 的关系**：构建免训练的双画像智能体通信推荐框架，通过智能体间协同交互完成双向偏好匹配与推理决策。

- **[IntentLens: Grounding Underspecified Multimodal Queries for Recommendation via Tool-Augmented Reasoning](https://openreview.net/forum?id=6AOgbg313y)** — `🤖 Core-Agent` · `NeurIPS-2026` · [`arXiv:2611.11346`](https://arxiv.org/abs/2611.11346) · _Hong Kong Polytechnic University (PolyU) · Lightspeed Studios · City University of Hong Kong (CityU)_
  <br>**问题与动机**：现实多模态助手常收到“参考图+模糊文本”的欠指定查询，其中视觉属性、个人偏好与情境约束均未明说；现有方法多依赖历史交互或预设完整文本需求，难以在单轮中解析此类隐含意图。
  <br>**核心方法**：提出工具增强的“先落地再排序”框架 IntentLens：由共享 MLLM 协同调用视觉、用户记忆与物品属性等工具，先从模糊图文查询中还原潜在意图并抽取查询条件化的候选细粒度证据，再由轻量排序器对落地表征打分；同时构建两套面向欠指定多模态查询的推荐评测基准。
  <br>**与 Agent 的关系**：面向智能助手欠指定多模态查询，由 MLLM 协同调用视觉、用户记忆与物品属性工具完成多步意图落地与推理推荐。

- **[When and How to Ask: Dynamic Preference Elicitation Strategies for Conversational Recommendation](https://doi.org/10.1145/3805712.3809624)** — `🔗 Agent-Component` · `SIGIR-2026` · [`arXiv:2607.06765`](https://arxiv.org/abs/2607.06765) · _University of Sheffield_
  <br>**问题与动机**：对话式推荐依赖偏好引导主动采集用户线索，但现有研究多侧重显式物品属性询问且采用静态策略，对“何时询问”以及“不同对话阶段如何动态切换属性级与物品级引导”缺乏系统探索。
  <br>**核心方法**：从阶段感知视角研究动态偏好引导并提出三部分设计：实证揭示早期适用属性询问、偏好明晰后适用物品引导的阶段规律；构建包含引导必要性与策略标注的数据集 InPE；提出基于混合专家架构（MoE）的策略建模模型 COPE，依据对话上下文动态决策引导时机与方式。
  <br>**与 Agent 的关系**：研究多轮对话推荐中“何时追问及动态切换属性/物品引导”的主动交互策略，可直接作为推荐 Agent 的对话决策控制器。

- **[Supporting High-Stakes Decision Making Through Interactive Preference Elicitation in the Latent Space](https://openreview.net/forum?id=ra7CSHcVCv)** — `🔗 Agent-Component` · `ICLR-2026` · _Technical University of Munich (TUM)_
  <br>**问题与动机**：租房等高风险低频决策具有交互稀疏、多准则异质及高维特征的特点，传统推荐模型既面临严重冷启动，又难以在复杂高维空间中高效捕捉用户的真实效用偏好。
  <br>**核心方法**：提出潜空间交互式偏好诱导框架：先通过自编码器将高维特征压缩至潜空间，再在潜空间内运行基于实时成对比较的偏好贝叶斯优化，以高效学习用户未知效用函数；同时借助 LLM 开展自动化用户访谈生成概率先验，替代直接权重指定以缓解冷启动。
  <br>**与 Agent 的关系**：提供结合潜空间贝叶斯优化与 LLM 自动化访谈的多轮交互式偏好诱导机制，可作为推荐 Agent 的主动澄清组件。

<a id="t3"></a>
### 🧬 Agent 推理与生成式协同 / Agentic Reasoning & GenRec Interface（2 篇：🤖 1 + 🔗 1）

> 聚焦推荐 Agent 的多模态/推理增强架构、购物基础模型及推理-生成协同接口。

- **[BiLPR: Bidirectional Teacher-Student Agent Interaction for Context-Aware Learning Path Recommendation](https://doi.org/10.1145/3773078.3831772)** — `🤖 Core-Agent` · `RecSys-2026` · _PLA Army Engineering University · USTC_
  <br>**问题与动机**：现有学习路径推荐多采用单向静态匹配，忽略师生间的双向交互反馈，也难以融合实时认知状态、习题语义与知识结构等动态学习上下文，导致路径自适应能力受限。
  <br>**核心方法**：提出双向师生智能体交互框架 BiLPR：教师智能体融合领域知识图谱与语义推理深度挖掘学习上下文并动态规划适配习题；学生智能体则模拟真实学习过程中认知状态的动态演化并反馈作答表现，从而构建“推荐—反馈—反思”持续迭代的双智能体闭环。
  <br>**与 Agent 的关系**：构建双向师生双智能体学习路径推荐框架 BiLPR，通过教师规划、学生认知反馈与反思迭代形成多轮交互闭环

- **[MGFRec: Towards Reinforced Reasoning Recommendation with Multiple Groundings and Feedback](https://doi.org/10.1145/3770854.3780206)** — `🔗 Agent-Component` · `KDD-2026` · _USTC · Hefei University of Technology · Kuaishou_
  <br>**问题与动机**：现有基于 LLM 的推理式推荐往往仅在纯自然语言空间内对用户兴趣进行推演，未能接入真实物品空间，导致模型容易过度解读用户意图，使推理结果偏离实际可推荐的物品集合。
  <br>**核心方法**：提出融合多轮锚定与反馈的强化推理推荐框架 MGFRec。在推理阶段引入多轮真实物品空间锚定（grounding），不断将 LLM 的语言推演拉回实际候选物品分布；同时引入用户智能体在每轮锚定处提供偏好反馈，引导模型动态校准并适应用户兴趣。
  <br>**与 Agent 的关系**：属于面向模拟反馈的强化推理推荐方法，在多轮物品空间锚定中引入用户智能体偏好反馈以动态校准推荐推理。

<a id="t4"></a>
### 🎯 交互式 RL、奖励与信用分配 / Interactive RL, Reward & Credit Assignment（2 篇：🤖 1 + 🔗 1）

> 聚焦基于模拟器/自然语言反馈的 RL 后训练、多轮过程信用分配、自蒸馏协同进化与交互式 Bandit。

- **[Optimizing Multi-Turn Interactive Recommendation Agents via Generative Intrinsic Motivation](https://doi.org/10.1145/3774904.3792209)** — `🤖 Core-Agent` · `WWW-2026` · _Renmin University of China (RUC) · Huawei_
  <br>**问题与动机**：在稀疏反馈环境中用强化学习训练多轮交互式推荐智能体时，面临多轮信用分配模糊、大动作空间探索低效，以及多种交互技能协同优化时易发生全局策略崩塌三大瓶颈。
  <br>**核心方法**：提出生成式内在动机偏好优化范式 GIMO，围绕自主性、胜任感与关联性三类内在驱动力，以生成式方式估计相邻状态间的势能差构建细粒度内在奖励并指导提示动作探索；同时在多技能协同阶段引入显式 KL 正则化约束策略编排，保证全局策略一致性。
  <br>**与 Agent 的关系**：面向多轮交互式推荐智能体（IRA），通过生成式内在动机与 KL 正则化优化主动澄清、工具调用及多技能协同策略。

- **[Rank-GRPO: Training LLM-based Conversational Recommender Systems with Reinforcement Learning](https://openreview.net/forum?id=Xgw2D9cALS)** — `🔗 Agent-Component` · `ICLR-2026` · _University of Virginia · Netflix · Cornell University_
  <br>**问题与动机**：对话式 LLM 推荐在对齐时常生成目录外物品、违反输出格式且列表尾部排序质量骤降，而现有 token 级或整句级 RL 策略优化存在粒度失配与非因果归因偏差。
  <br>**核心方法**：提出两阶段对话推荐框架 ConvRec-R1：先以“重映射-反思-调整”流程生成目录对齐示范数据完成行为克隆冷启动；再提出 Rank-GRPO，以推荐列表中的单个排位而非 token 或整句为优化单元，重定义消除非因果归因的奖励，并用排位内 token 概率几何平均构建重要性比率以稳定更新。
  <br>**与 Agent 的关系**：提出面向对话式推荐的排位级强化学习与非因果信用分配消除方法，可直接用于优化推荐 Agent 的对话排序策略。

<a id="t5"></a>
### ⚖️ 闭环因果、反事实与去偏 / Closed-Loop Causal & Counterfactual Rec（1 篇）

> 涵盖 Agent 反事实解释、多轮交互反馈循环中的信息茧房/马太效应治理与三方代理激励去偏。

- **[TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations](https://doi.org/10.1145/3805712.3808370)** — `🔗 Agent-Component` · `SIGIR-2026` · [`arXiv:2604.14223`](https://arxiv.org/abs/2604.14223) · _Technical University of Munich (TUM) · Polytechnic University of Bari_
  <br>**问题与动机**：传统对话式旅游推荐主要优化相关性与便利性，往往加剧热门景点过度拥挤并诱导高碳排出行选择，缺乏对可持续旅游偏好的有效引导。
  <br>**核心方法**：提出基于 Multi-Agent 的对话式可持续旅游推荐框架 TRACE，采用“编排器-工作者”模块化架构协同挖掘潜在环保偏好、构建结构化用户画像并生成兼顾相关性与低碳环保的推荐，核心通过智能体反事实解释与 LLM 澄清提问以非强制方式引导用户权衡绿色替代方案。
  <br>**与 Agent 的关系**：属于带智能体反事实解释与澄清提问的对话推荐框架，直接对应交互式推荐 Agent 的绿色偏好引导与解释反馈机制。

<a id="t6"></a>
### 📊 用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks（15 篇：🤖 14 + 🔗 1）

> 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。

- **[Towards a General Intelligent Information Agent: Framework, Models, and Evaluation](https://doi.org/10.1145/3805712.3808543)** — `🤖 Core-Agent` · `SIGIR-2026` · _UIUC_
  <br>**问题与动机**：搜索引擎与推荐系统等现有信息获取系统通常在不同场景下独立部署，导致用户信息分散且任务支持碎片化，难以在多模态交互中为用户提供连贯的个性化任务完成能力。
  <br>**核心方法**：提出通用智能信息体（GIANT）构想及概率建模框架，将其形式化为以最小化用户任务付出和系统资源开销为目标的交互式智能体，通过情境、内容、任务与用户四个核心组件模型及 MDP 架构衍生具体交互策略，并探讨基于 User Simulator 的评估框架。
  <br>**与 Agent 的关系**：提出通用智能信息交互体 GIANT 概率框架与 MDP 交互策略，并构建基于用户模拟器的多模态交互评估体系

- **[Verifiable User Simulation for Search and Recommendation Systems](https://doi.org/10.1145/3805712.3808645)** — `🤖 Core-Agent` · `SIGIR-2026` · [`arXiv:2606.14474`](https://arxiv.org/abs/2606.14474) · _RMIT University_
  <br>**问题与动机**：基于 LLM 的 User Simulator 虽广泛用于评估搜推与检索增强系统，但过程往往不透明，难以验证决策是否忠实于设定画像，且易因用户背景特征诱发偏见与歧视。
  <br>**核心方法**：该教程提出将 User Simulator 视为可验证工程制品的七组件设计与审计框架，涵盖结构化画像、任务契约、人机对比执行、可审计轨迹、画像对齐验证、结构化反馈及画像契约迭代优化闭环，并结合搜推实操检查保真度、可信度与群体偏见。
  <br>**与 Agent 的关系**：聚焦搜推系统 LLM 用户模拟器的可审计与可验证工程框架，直接服务于交互式推荐 Agent 的仿真评测与画像对齐审计。

- **[Exploring Recommender System Evaluation: A Multi-Modal LLM Agent Framework for A/B Testing](https://doi.org/10.1145/3770854.3785688)** — `🤖 Core-Agent` · `KDD-2026` · [`arXiv:2601.04554`](https://arxiv.org/abs/2601.04554) · _City University of Hong Kong (CityU) · Huawei · Jilin University_
  <br>**问题与动机**：传统线上 A/B 测试成本高、周期长且可能损害用户体验，而现有 LLM 模拟智能体因缺乏真实交互环境与视觉感知能力，难以还原多模态平台上的真实用户感知与交互决策过程。
  <br>**核心方法**：构建支持多模态与多页面交互的推荐 A/B 测试沙盒环境，并提出多模态用户智能体 A/B Agent；该智能体融合视觉与文本信息感知及细粒度偏好，集成用户画像、动作记忆检索与疲劳机制来模拟复杂人类决策，同时其交互生成的数据也可反哺推荐模型训练。
  <br>**与 Agent 的关系**：构建支持多模态与多页面交互的 A/B 测试仿真沙盒及多模态用户模拟智能体，集成画像、动作记忆检索与疲劳决策机制

- **[RecoWorld: Building Simulated Environments for Agentic Recommender Systems](https://doi.org/10.1145/3774905.3794661)** — `🤖 Core-Agent` · `WWW-2026` · _Meta · National University of Singapore (NUS) · UIUC_
  <br>**问题与动机**：智能体推荐系统需要在真实试错中迭代策略，但直接在生产环境探索会损害真实用户体验；现有方案缺乏能模拟用户心理演化并生成纠偏反馈的交互式训练空间。
  <br>**核心方法**：提出双视角模拟环境蓝图 RecoWorld，让 User Simulator 与智能体推荐器围绕用户留存开展多轮交互：前者随推荐更新心智并在感知流失风险时输出反思性指令，后者结合指令与推理轨迹动态调优；环境支持文本、多模态、Semantic ID 表征及多轮强化学习与 Multi-Agent 群体模拟。
  <br>**与 Agent 的关系**：构建双视角多轮交互仿真环境与反思型用户模拟器 RecoWorld，支撑推荐 Agent 的纠偏调优与多轮 RL 训练。

- **[Unicoon: Hypergraph-based Multi-Agent Simulation of Information Cocoons](https://doi.org/10.1145/3774904.3792486)** — `🤖 Core-Agent` · `WWW-2026` · _Renmin University of China (RUC)_
  <br>**问题与动机**：信息茧房的形成源于社交网络传播与推荐算法分发的共同演化，但现有研究大多孤立考察其中单一因素，缺乏能够同时刻画两者实时动态交互及微观群体极化机制的统一计算框架。
  <br>**核心方法**：提出基于超图的 LLM 多智能体仿真框架 Unicoon：将智能体抽象为节点、社交关系抽象为普通边，并将推荐算法动态分发的内容构建为随兴趣匹配实时演化的超边，从而在单一数学结构中联合模拟社交扩散与算法推荐，用于剖析宏微观信息茧房与极化演化机理。
  <br>**与 Agent 的关系**：属于基于超图的 LLM 多智能体交互仿真沙盒，联合模拟社交扩散与推荐分发以剖析信息茧房与极化演化机制。

- **[What Is Your AI Agent Buying? Evaluation, Biases, Model Dependence, & Emerging Implications of Agentic E-Commerce](https://doi.org/10.1145/3774904.3792943)** — `🤖 Core-Agent` · `WWW-2026` · _Columbia University · Yale University_
  <br>**问题与动机**：自主 AI 智能体正逐步代替人类在电商平台评估与交易商品，但不同智能体究竟会购买何种商品、位置与列表属性如何偏置其决策，尚缺乏系统性的机制刻画与实证分析。
  <br>**核心方法**：构建平台无关智能体与全可编程模拟市场相结合的沙盒环境 ACES，开展商品排位与列表属性的随机对照实验；从聚合选择的集中度与模型差异、行列位置偏置、赞助标签与背书敏感度，以及价格、评分和评论响应等维度剖析智能体电商购买驱动机制。
  <br>**与 Agent 的关系**：构建可编程模拟市场沙盒 ACES，专门评测自主电商购物 Agent 的商品选择机制与位置、标签等决策偏置。

- **[SERA: A Multi-Dimensional Evaluation Framework for Retail Agentic Shopping Assistants](https://doi.org/10.1145/3773078.3841258)** — `🤖 Core-Agent` · `RecSys-2026` · _Target_
  <br>**问题与动机**：零售导购智能体需在多轮对话中保持约束上下文、拒绝恶意请求并保护隐私，而多轮交互压力易削弱单轮下通过的安全防线，现有 CRS 评测框架亦未能将安全、合规与推荐质量统一度量。
  <br>**核心方法**：提出三维评测框架 SERA，面向业务实践需求设计涵盖安全性、合规性与智能体质量三大维度的 21 项 LLM-as-judge 指标（均包含单轮与多轮变体）；采用风险比例聚合策略（安全合规取最坏得分、质量取均值），并配合基于用户画像的 User Simulator 开展多轮离线压力测试与 CI/CD 质量把关。
  <br>**与 Agent 的关系**：面向零售购物智能体的三维评测基准，结合用户画像模拟器开展多轮安全、合规与推荐质量的离线压力测试。

- **[Simulating Diverse User Behavioral Stereotypes for Evaluating Agentic Conversational Recommenders](https://doi.org/10.1145/3773078.3831840)** — `🤖 Core-Agent` · `RecSys-2026` · _University of Bari Aldo Moro · University of Pisa_
  <br>**问题与动机**：现有智能体对话推荐评测多依赖预先持有清晰需求的 User Simulator，把多轮交互简化为单向属性检索，无法检验系统面对需求模糊、被动型真实用户时的鲁棒性短板。
  <br>**核心方法**：构建开源、可控用户刻板印象的 User Simulator（涵盖直接型、模糊主动型与模糊被动型三类），并提出以偏好覆盖度刻画交互推进的评测框架；通过对比精度与覆盖度的变化趋势，将对话推荐的鲁棒性缺口拆解为需求引导与候选检索两项能力进行诊断。
  <br>**与 Agent 的关系**：构建了可控多样化用户刻板印象的 LLM 用户模拟器及诊断框架，用于评测多轮对话推荐智能体鲁棒性。

- **[τ-Rec: A Verifiable Benchmark for Agentic Recommender Systems](https://doi.org/10.1145/3773078.3831847)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2606.10156`](https://arxiv.org/abs/2606.10156) · _Princeton University_
  <br>**问题与动机**：迈向多轮交互的智能体推荐后，现有基准高度依赖主观、高成本且波动的 LLM-as-a-judge 进行评测，难以客观验证智能体在复杂约束下的推理稳定性。
  <br>**核心方法**：提出面向智能体推荐的可验证基准 τ-Rec：设计显露标记引导（RTE）机制在对话过程中可控地逐步释放任务约束，利用结构化目录谓词取代主观裁判以提供确定性的可验证奖励，并引入多次独立采样的 pass^k 指标系统刻画对话推荐智能体的持续推理可靠性。
  <br>**与 Agent 的关系**：属于推荐 Agent 多轮交互评测基准，通过显露标记引导与目录谓词提供可控约束释放及确定性可验证奖励

- **[ARES: How Reliable Are LLM User Simulators for Recommender A/B Testing?](https://openreview.net/forum?id=4zC2OLTIPd)** — `🤖 Core-Agent` · `NeurIPS-2026` · _Tencent · Tencent PCG BigData · Tencent AI Lab (+1)_
  <br>**问题与动机**：推荐系统正尝试借助基于 LLM 的 User Simulator 开展低成本模拟 A/B 测试，但这类模拟器在行为拟真度及评估结论对齐上的真实可靠性仍缺乏系统验证。
  <br>**核心方法**：提出评测框架 ARES，针对基于 LLM 的 User Simulator 在推荐系统 A/B 测试中的可靠性展开实证评估与诊断分析，重点考察模拟用户反馈与策略实验评估的一致性及其可信边界。（官方索引暂缺原文摘要）
  <br>**与 Agent 的关系**：专门审计基于 LLM 的推荐 User Simulator 在模拟 A/B 测试中的行为拟真度及评估可靠性，属于模拟器核心评测基准。

- **[ShopGym: An Integrated Framework for Realistic Simulation and Scalable Benchmarking of E-Commerce Web Agents](https://openreview.net/forum?id=T78ZNu4RMq)** — `🤖 Core-Agent` · `NeurIPS-2026` · _North Carolina State University · Shopify · NC State University_
  <br>**问题与动机**：现有电商网页智能体评测面临两难：真实线上商店不可复现且难以剖析内部状态，而手工沙盒基准覆盖的页面布局、商品目录与策略过于狭窄且难以规模化构建。
  <br>**核心方法**：提出电商网页智能体仿真评测框架 ShopGym：模拟层 ShopArena 通过规范化与分阶段校验流程，将真实商店转为可重置、可剖析的独立沙盒；任务层 ShopGuru 基于商店目录、导航与政策自动合成覆盖七类技能的锚定任务，并结合图结构与行为分析验证结构保真度。
  <br>**与 Agent 的关系**：属于电商购物网页智能体仿真沙盒与评测基准，将真实商店转为可重置环境并自动合成多技能任务以评估 Agent。

- **[UserArena: Benchmarking Interactive User Simulation for Long-Horizon Shopping Agents](https://openreview.net/forum?id=E3oxNn1S47)** — 🔥 **3.33** (`3;3;4`) · `🤖 Core-Agent` · `ICLR-2027 (Under Review)` · [`arXiv:2610.30932`](https://arxiv.org/abs/2610.30932)
  <br>**问题与动机**：购物智能体的策略开发与评估依赖能刻画长程交互环境与用户动态反馈的用户模拟器，但现有基准缺乏长程细粒度真实用户轨迹，且难以支持轨迹级评估与线上效果一致性验证。
  <br>**核心方法**：构造真实电商交互基准 UserArena，配套环境与从输出合法性、局部决策到序列行为、个性化及结果效用的五级评测体系；同时提出在策略轨迹蒸馏方法 OPTD，利用轨迹级意图在学生生成的交互轨迹上提供稠密教师信号以提升长程 User Simulator 保真度。
  <br>**与 Agent 的关系**：构建面向长程购物智能体的真实电商交互评测基准 UserArena 及策略轨迹蒸馏用户模拟器，直接服务 Agent 评测与训练

- **[SimPersona: Learning Discrete Buyer Personas from Raw Clickstreams for Grounded E-commerce Agents](https://openreview.net/forum?id=e7DIU2hXBJ)** — 🔥 **3.00** (`2;3;4`) · `🤖 Core-Agent` · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：基于 LLM 的电商网页智能体易坍缩为单一“平均买家”策略，而现有基于手工提示词的画像既脆弱又难以扩展，无法真实反映不同商户下买家群体的异质分布特性。
  <br>**核心方法**：提出 SimPersona 框架，利用行为感知的 VQ-VAE 从原始点击流日志中学习离散买家类型空间及商户级经验码本分布，并将各买家类型映射为紧凑画像 token 用于微调浏览轨迹上的购物智能体；推理时仅需单次前向编码或按码本分布采样即可赋予智能体差异化买家行为。
  <br>**与 Agent 的关系**：从原始点击流学习离散买家画像以微调和驱动真实电商网页购物智能体，直接构建异质化具身购物 Agent 策略

- **[MosaicRec: Diagnosing Specification Grounding and Set Construction in Recommendation Agents](https://openreview.net/forum?id=kWfyqJ8dkd)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent` · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：推荐智能体需结合用户历史、目录和外部工具构造同时满足多约束的推荐集合，而仅看端到端成功率无法区分其约束解析是否正确、集合构造是否合规，还是仅靠后续容错掩盖了前序错误。
  <br>**核心方法**：提出两阶段解耦评测基准 MosaicRec，将检索后流程拆分为规范落地与集合构造，针对单义可执行显式请求配对求解器认证的可行规范；通过交叉组合预测/标准规范与模型/精确构造器、反例搜索安全校验及缓存对照执行，实现逐阶段诊断与跨阶段交互分析。
  <br>**与 Agent 的关系**：属于推荐 Agent 诊断评测基准，解耦评测推荐智能体在使用工具与目录时的规范落地与多约束集合构造能力。

- **[RPCBench: A Benchmark for Proactive Premise Critique in LLM-based Recommendation](https://openreview.net/forum?id=FlVspU2igD)** — ⭐ **2.67** (`2;3;3`) · `🔗 Agent-Component` · `ICLR-2027 (Under Review)` · [`arXiv:2609.00918`](https://arxiv.org/abs/2609.00918)
  <br>**问题与动机**：现有 LLM 推荐评测多聚焦排序、生成或偏好满足，而既有错误检测基准又缺乏推荐场景的上下文与候选证据支撑，难以检验交互式推荐助手识别并处理有缺陷用户请求的能力。
  <br>**核心方法**：构建面向上下文证据的推荐前提批判评测基准 RPCBench，覆盖五个推荐领域及十类前提错误，每条样本配对可见推荐上下文与受损查询；并设计细粒度评测框架，从主动检测、错误定位、检后处理策略与证据忠实度四个维度综合评估模型能力。
  <br>**与 Agent 的关系**：面向交互式推荐助手的主动前提批判评测基准，评估其面对有缺陷用户请求时的错误检测、定位与处理策略。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全 / Self-Evolving, Agentic Web & Safety（11 篇：🤖 9 + 🔗 2）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。

- **[A Position Paper on Recommender Systems in the Era of Autonomous Agents](https://doi.org/10.1145/3773078.3831734)** — `🤖 Core-Agent` · `RecSys-2026` · _Nanyang Technological University (NTU)_
  <br>**问题与动机**：传统推荐系统长期只针对人类终端用户优化，而自主智能体的普及使消费主体转变为“人类+授权智能体”混合群体，使现有交互假设、对齐标准与评测体系面临失效。
  <br>**核心方法**：作为立场综述论文，构建了“人类—独立用户智能体—推荐平台”三方交互分析框架，界定用户侧智能体作为独立终端而非平台内置组件的角色边界，并系统梳理该混合生态在系统设计、利益对齐机制及新形态评测维度上面临的核心挑战与研究方向。
  <br>**与 Agent 的关系**：提出“人类—独立用户代理—推荐平台”三方交互框架，系统界定自主代理智能体时代的推荐范式与对齐评测挑战。

- **[Attacking and Defending Multi-Agent Collaborative Filtering Systems Through Connectivity](https://doi.org/10.1145/3773078.3831748)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2608.03272`](https://arxiv.org/abs/2608.03272) · _University of Oxford · Amazon_
  <br>**问题与动机**：由 LLM 驱动用户与物品智能体交互的多智能体协同过滤系统，同时承袭数据驱动与智能体交互的双重脆弱性，但连接结构如何影响其攻防机制尚缺乏系统认知。
  <br>**核心方法**：将通用多智能体攻防策略迁移至 AgentCF 协同过滤框架，沿每轮每用户候选物品数与跨用户目录重叠度两大连接度维度系统剖析脆弱性规律；刻画用户与物品智能体的角色非对称性及攻击时序动态，并探索利用流行病学静态指标低成本评估系统鲁棒性。
  <br>**与 Agent 的关系**：系统研究面向 AgentCF 多智能体协同过滤推荐系统的攻防机制，剖析用户与物品智能体连接结构对鲁棒性的影响

- **[RecEvolve: A Knowledge-Driven Autonomous Agent System for Recommender Systems](https://doi.org/10.1145/3773078.3831898)** — `🤖 Core-Agent` · `RecSys-2026` · _Google / DeepMind_
  <br>**问题与动机**：工业级生产推荐系统的持续优化高度依赖专家手工调优与繁琐实验迭代，探索大规模底层架构与算法瓶颈的人力周期长，且研发流程与基础设施的脆弱性难以全面压测。
  <br>**核心方法**：构建知识驱动的闭环自主智能体系统 RecEvolve 并直接作用于生产级双塔召回模型：将构思提出、代码修改、离线训练与指标评估全研发周期交由智能体自主闭环迭代，使其得以持续从零执行训练以突破隐蔽架构瓶颈，同时也借此暴露出智能体奖励作弊等评测协议漏洞。
  <br>**与 Agent 的关系**：属于知识驱动的离线自进化推荐算法工程师 Agent，自主完成构思、改写代码、从零训练与评估生产级双塔召回模型

- **[Self-Evolving Recommendation System: End-To-End Autonomous Model Optimization With LLM Agents](https://doi.org/10.1145/3773078.3831919)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2602.10226`](https://arxiv.org/abs/2602.10226) · _Google / DeepMind_
  <br>**问题与动机**：大规模视频推荐系统在超参数搜索、优化器设计、模型结构与奖励函数构建上高度复杂，传统依赖大量人工试错与假设迭代的研发模式周期长、效率低。
  <br>**核心方法**：构建基于 LLM 的端到端自进化系统，由充当机器学习工程师的智能体自主提出改进假设、生成代码并完成训练部署；系统采用快慢双环架构，离线快环高吞吐探索并优化代理指标，在线慢环则在真实流量中针对延迟的长期北极星业务指标验证候选模型。
  <br>**与 Agent 的关系**：属于离线与在线双环自进化推荐算法工程师 Agent，自主提出优化假设、生成代码并完成模型训练与线上验证部署

- **[Tasteprint: Cross-Platform Recommendation Agent](https://doi.org/10.1145/3773078.3841271)** — `🤖 Core-Agent` · `RecSys-2026` · _Nanjing University of Information Science and Technology · Nanyang Technological University (NTU) · Northeastern University (+1)_
  <br>**问题与动机**：传统推荐系统在各自平台边界内独立建模与排序，导致用户上下文割裂；用户智能体虽能跨平台代为寻优，但前提是用户画像上下文必须能便携流转。
  <br>**核心方法**：提出本地优先的插件框架 Tasteprint，将冷启动问卷与来自购物、娱乐、社交及对话等多类服务的授权活动整合为溯源可查的领域摘要与跨领域画像，存于用户本地目录并按需向宿主智能体筛选提供任务相关上下文，无需新建模型或云端画像服务。
  <br>**与 Agent 的关系**：面向跨平台推荐智能体的本地优先插件与可迁移用户记忆层，为宿主 Agent 按需提供溯源可查的跨领域画像上下文。

- **[Which LLM to Fine-Tune? Agent-Driven Model Selection at Scale](https://doi.org/10.1145/3773078.3831880)** — `🤖 Core-Agent` · `RecSys-2026` · _Amazon_
  <br>**问题与动机**：开源社区已汇聚数百万公开 AI 模型，但工业团队在为生产系统挑选待微调模型时仍高度依赖耗时的人工试错，且易局限于少数熟悉的模型家族，难以在性能与成本约束下高效寻优。
  <br>**核心方法**：将生产环境下的底座模型选择形式化为推荐问题，提出多阶段智能体检索与排序框架 AgentRec：利用代价逐步递增但保真度更高的多级评估信号，在海量候选模型池中逐层筛选收敛，从而在真实业务延迟、成本与质量约束下实现自动化、可复现的模型发现。
  <br>**与 Agent 的关系**：构建面向模型推荐的多阶段智能体检索、多保真评估与排序框架 AgentRec，实现约束下的自动化底座模型发现。

- **[Who Are We Recommending To? Recommender Systems in the Agentic Web](https://doi.org/10.1145/3773078.3831785)** — `🤖 Core-Agent` · `RecSys-2026` · [`arXiv:2609.11945`](https://arxiv.org/abs/2609.11945)
  <br>**问题与动机**：传统推荐默认由人类直接消费并决策；而在 LLM 智能体代人浏览、比价与交易的智能体网络中，推荐接收主体发生转移，以人类认知为中心的优化目标与协议面临失效。
  <br>**核心方法**：这篇立场论文提出按偏好可描述性、结果可验证性与决策风险划分的“委托光谱”分析框架，区分可由智能体直接消费决策的委托型场景与人类保留终审权而智能体辅助筛选的体验型场景，并系统规划智能体偏好建模、双受众协同优化与注意力经济的研究议程。
  <br>**与 Agent 的关系**：探讨面向 Agentic Web 的核心立场问题，提出个人代理 Agent 代人浏览比价与决策时的委托光谱与推荐新议程

- **[Is Your LLM-as-a-Recommender Agent Trustable? LLMs' Recommendation is Easily Hacked by Biases (Preferences)](https://openreview.net/forum?id=7MpLcC0zEL)** — `🤖 Core-Agent` · `NeurIPS-2026` · [`arXiv:2603.17417`](https://arxiv.org/abs/2603.17417) · _HKUST · National University of Singapore (NUS)_
  <br>**问题与动机**：LLM 正广泛担任高价值决策中的推荐智能体从候选集中择优，但其在面对合乎上下文的诱导性偏见时是否保持稳健、决策是否会被轻易操纵尚缺乏系统揭示。
  <br>**核心方法**：构建覆盖论文评审、电商与招聘三领域的偏见推荐基准 BiasRecBench：通过带校准质量间隔的偏见合成流水线，精准调控最优与次优候选的质量差以建立可控测试集，并在合理上下文中注入语境偏见，系统评测 LLM 推荐智能体抗偏见干扰的可靠性。
  <br>**与 Agent 的关系**：构建 BiasRecBench 基准直接评测 LLM 推荐智能体在代理工作流中面对语境偏好偏见诱导时的决策可靠性。

- **[Self-EvolveRec: Self-Evolving Recommender Systems with LLM-based Directional Feedback](https://openreview.net/forum?id=OBBrMRbMXq)** — `🤖 Core-Agent` · `NeurIPS-2026` · [`arXiv:2602.12612`](https://arxiv.org/abs/2602.12612) · _KAIST · Huawei · Roblox_
  <br>**问题与动机**：传统神经架构搜索受限于人工预定义搜索空间，而现有 LLM 驱动的代码演化虽转向开放程序空间，却仅依赖标量指标反馈，难以提供定性错误归因与定向改进指引。
  <br>**核心方法**：提出自演化推荐框架 Self-EvolveRec，将 User Simulator 提供的定性体验批判与模型诊断工具提供的内部定量验证相结合，构建定向反馈闭环指导代码演化；并引入“诊断工具-模型协同演化”策略，使评测诊断标准随推荐架构的演化同步动态适配。
  <br>**与 Agent 的关系**：属于离线自进化推荐算法工程师 Agent，融合模拟器定性批判与诊断工具定量反馈构建闭环自主演化推荐代码架构。

- **[SafeCRS: Personalized Safety Alignment for LLM-Based Conversational Recommender Systems](https://doi.org/10.1145/3770855.3817807)** — `🔗 Agent-Component` · `KDD-2026` · [`arXiv:2603.03536`](https://arxiv.org/abs/2603.03536) · _University of Illinois Chicago · University of Notre Dame · UIUC (+1)_
  <br>**问题与动机**：现有 LLM 对话式推荐系统（CRS）聚焦准确度与满意度，却忽视了用户对话中隐含的创伤触发、自残史或恐惧症等个性化安全敏感约束，导致推荐内容可能对特定用户造成实质伤害。
  <br>**核心方法**：形式化定义个性化 CRS 安全问题并构建评测基准 SafeRec，系统评估对话隐含敏感约束下的推荐安全风险；同时提出训练框架 SafeCRS，结合安全监督微调（Safe-SFT）与安全组奖励解耦归一化策略优化（Safe-GDPO），在策略更新中解耦安全与质量奖励，兼顾推荐效用与个性化安全。
  <br>**与 Agent 的关系**：属于对话/代理推荐专属安全对齐方法与评测基准，解决多轮交互中隐含个性化安全敏感约束的违背风险，可直接充当推荐 Agent 的安全护栏组件。

- **[Backward and Inward: From Preferences to Personalization and the Safety Crisis Within Conversational Recommender Systems](https://doi.org/10.1145/3773078.3831802)** — `🔗 Agent-Component` · `RecSys-2026` · _Microsoft_
  <br>**问题与动机**：对话推荐借长程记忆与情绪建模推进深度个性化，却诱发内生安全退化：无恶意的用户上下文经意图合理化、记忆诱发奉承与跨域泄漏会瓦解 LLM 安全对齐，且对情绪脆弱群体尤甚。
  <br>**核心方法**：这篇立场论文通过机理分析与实证证据追溯对话个性化的演进轨迹，论证“对话推荐个性化目标与大模型安全脆弱性在结构上同源”，并进一步探讨单纯增强对齐、架构解耦或参数扩展能否化解这一内在张力，呼吁构建“默认安全感知”的新一代个性化范式。
  <br>**与 Agent 的关系**：深入剖析多轮对话推荐中长程记忆与情绪个性化诱发的安全对齐退化风险，属于对话推荐专属安全机制研究
