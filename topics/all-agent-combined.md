# 🌐 全三轨推荐 Agent 相关论文全集（Core-Agent + Agent-Component）

> 一页汇总 2026 六大顶会 + ICLR 2027 高分 + 去重后 arXiv 2026 全部通过 Agent 审校的 **167 篇**论文（`🤖 Core-Agent` **143** + `🔗 Agent-Component` **24**） · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 Agent 记忆与用户状态（22 篇）](#t1)
  - [🛠️ 规划、工具调度与主动交互（52 篇）](#t2)
  - [🧬 Agent 推理与生成式协同（5 篇）](#t3)
  - [🎯 交互式 RL、奖励与信用分配（10 篇）](#t4)
  - [⚖️ 闭环因果、反事实与去偏（2 篇）](#t5)
  - [📊 用户模拟器、沙盒与评测基准（36 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全（40 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [Agent 记忆与用户状态 / Agent Memory & User State](#t1) | 22 | 围绕 Agent 显式外部记忆读写/演化、协同记忆图谱、信念状态记忆与个人助手长期画像展开。 |
| 🛠️ | [规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction](#t2) | 52 | 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [Agent 推理与生成式协同 / Agentic Reasoning & GenRec Interface](#t3) | 5 | 聚焦推荐 Agent 的多模态/推理增强架构、购物基础模型及推理-生成协同接口。 |
| 🎯 | [交互式 RL、奖励与信用分配 / Interactive RL, Reward & Credit Assignment](#t4) | 10 | 聚焦基于模拟器/自然语言反馈的 RL 后训练、多轮过程信用分配、自蒸馏协同进化与交互式 Bandit。 |
| ⚖️ | [闭环因果、反事实与去偏 / Closed-Loop Causal & Counterfactual Rec](#t5) | 2 | 涵盖 Agent 反事实解释、多轮交互反馈循环中的信息茧房/马太效应治理与三方代理激励去偏。 |
| 📊 | [用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks](#t6) | 36 | 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全 / Self-Evolving, Agentic Web & Safety](#t7) | 40 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。 |

### 📐 会议 / 来源 × 主题分布速览

| 主题 | SIGIR '26 | KDD '26 | WWW '26 | RecSys '26 | ICLR '26 | NeurIPS '26 | ICLR '27* | arXiv '26 | **合计** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 💾 [Agent 记忆与用户状态](#t1) | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 18 | **22** |
| 🛠️ [规划、工具调度与主动交互](#t2) | 3 | 3 | 4 | 9 | 1 | 2 | 0 | 30 | **52** |
| 🧬 [Agent 推理与生成式协同](#t3) | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 3 | **5** |
| 🎯 [交互式 RL、奖励与信用分配](#t4) | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 8 | **10** |
| ⚖️ [闭环因果、反事实与去偏](#t5) | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **2** |
| 📊 [用户模拟器、沙盒与评测基准](#t6) | 2 | 1 | 3 | 3 | 0 | 2 | 4 | 21 | **36** |
| 🛡️ [离线自进化、Agentic Web 与安全](#t7) | 0 | 1 | 0 | 8 | 0 | 2 | 0 | 29 | **40** |
| **合计** | **6** | **7** | **9** | **21** | **2** | **6** | **6** | **110** | **167** |

> _注：`ICLR '27*` 为 2026-12-19 处于 Active 在审状态且审稿均分 `>= 2.60`（1–4 分制）的高分投稿，尚未公布终审录用结果。_

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 Agent 记忆与用户状态 / Agent Memory & User State（22 篇：🤖 19 + 🔗 3）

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

- **[Memory-Aware Multi-Agent Architecture with LLM-based Orchestration for Conversational Recommendation](https://arxiv.org/abs/2611.08718)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-11-05` · `arXiv:2611.08718`
  <br>**问题与动机**：现有对话推荐常将用户会话孤立看待，难以追踪长期意图的动态演变，且多把 LLM 当作孤立模块使用，缺乏记忆管理、检索与决策流程在系统层面的协同编排。
  <br>**核心方法**：构建以 LLM 为核心编排层的多智能体对话推荐架构，统一协调意图精炼、检索式构造与交互流转，并将长期记忆作为一等组件直接驱动路由选择与语义查询生成；同时针对重排后语义一致性提升却受限于候选曝光瓶颈的现象，提出语义一致性指标 SCS，从系统设计及评测维度补全传统排序指标的不足。
  <br>**与 Agent 的关系**：构建由 LLM 编排的多智能体对话推荐架构，以长期记忆作为一等组件协同驱动意图精炼、检索与交互路由。

- **[AgentWebRec: Compact Evidence Fusion over the Agent Web for Personalized Recommendation](https://arxiv.org/abs/2610.01705)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-10-01` · `arXiv:2610.01705` · _Beihang University · HKUST_
  <br>**问题与动机**：当推荐演进为“用户—智能体网络—平台”通路后，用户语义分散在互不透明的各个人智能体本地，仅能通过有限预算查询获取，且跨智能体反馈稀疏异构，无法直接沿用传统集中式数据聚合学习。
  <br>**核心方法**：提出轻量证据融合框架 AgentWebRec，将推荐重构为有限预算下的任务态按需取证与融合问题：决策时在本地融合平台物品语义与目标用户智能体私有记忆中的任务相关证据，仅当本地信息不足时按需向相邻用户智能体发起有界查询，在保留各记忆本地化前提下完成排序。
  <br>**与 Agent 的关系**：面向 Agentic Web“用户—智能体网络—平台”通路，构建个人 Agent 本地记忆融合与跨 Agent 有限预算按需取证推荐框架

- **[ReMem: Rethinking Perception and Memory in Long-Context Recommendation Agents](https://arxiv.org/abs/2609.37311)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-09-29` · `arXiv:2609.37311` · _Hong Kong Polytechnic University (PolyU) · Nanyang Technological University (NTU)_
  <br>**问题与动机**：主动型用户侧推荐智能体在真实网页环境中面临两大瓶颈：直接解析噪声繁杂的原始 HTML 导致物品感知脆弱，以及超长交互历史与多步轨迹超出上下文窗口引发长程推理低效。
  <br>**核心方法**：提出融合多模态感知与动态记忆的框架 ReMem：用页面截图配合 OCR 工具替代原始 HTML 解析以提取结构化证据；采用分块顺序更新策略在固定预算内线性压缩超长历史并维持自回归连贯性；并设计结合推荐信息与任务指标的 multi-memory GRPO 优化记忆更新器。
  <br>**与 Agent 的关系**：面向主动式用户侧网页推荐 Agent，集成截图 OCR 工具感知、分块动态记忆压缩及 multi-memory GRPO 优化机制

- **[AtomRec: Evolving Atomic Memory for Agentic Recommendation](https://arxiv.org/abs/2609.04882)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-09-04` · `arXiv:2609.04882` · _Xiaohongshu · Xi’an Jiaotong-Liverpool University · Peking University (PKU) (+2)_
  <br>**问题与动机**：现有智能体推荐记忆机制常将用户与物品信息压缩为粗粒度文本摘要并仅以标量协同边相连，导致用户兴趣演化时难以保留细粒度偏好阶段，也无法检索出可解释的多跳协同证据。
  <br>**核心方法**：提出具备演化原子协同记忆的框架 AtomRec：将用户与物品记忆拆解为结构化原子单元并建立跨记忆语义连接，当新交互到达时动态更新相关历史字段；推荐时沿语义链路检索多跳证据路径替代孤立邻域摘要，从而以可追溯的协同信号支撑排序决策。
  <br>**与 Agent 的关系**：面向智能体推荐构建可演化原子级外部协同语义记忆机制，支持细粒度偏好动态更新与多跳证据路径检索

- **[Enhancing Group Recommendation with Memory-Augmented Reasoning in LLM Agent](https://arxiv.org/abs/2608.21939)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-08-22` · `arXiv:2608.21939` · _Capital Normal University · University of Queensland (UQ)_
  <br>**问题与动机**：群组推荐的核心在于刻画偏好随时间的动态演变并解释群体共识的形成过程，而现有 LLM 方法多将交互历史视为静态文本，既忽略偏好动态性，也缺乏对复杂群体决策流程的显式推理建模。
  <br>**核心方法**：提出记忆增强推理智能体 AGR：记忆模块利用基于 token 的哈希表动态执行群体与用户记录的插入、更新、检索、遗忘及画像摘要；推理模块依次执行兴趣汇总、共识精炼、多维评估与可解释生成；训练上采用 SFT 初始化模块调用并结合 GRPO 强化两模块协同。
  <br>**与 Agent 的关系**：构建面向群组推荐的记忆增强推理 Agent，具备用户与群体外部记忆动态读写遗忘及 SFT+GRPO 协同推理机制

- **[rEDMRec: Distilling Large Language Model Reasoning into an Editable Experience Memory for Recommendation](https://arxiv.org/abs/2608.18952)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-08-19` · `arXiv:2608.18952` · _Vietnam National University Ho Chi Minh City · Ho Chi Minh City University of Science_
  <br>**问题与动机**：让 LLM 在每次推荐请求时实时针对用户历史与候选物品显式推理不仅在线成本高昂，且推理结论往往随用即弃，既无法跨请求复用，也难以在用户兴趣漂移时被直观审查与修正。
  <br>**核心方法**：提出经验记忆蒸馏框架 rEDMRec：将教师 LLM 的推理离线压缩进长期偏好、短期上下文、物品感知与反事实负例对比四类可编辑经验通道，经由支持增删改留的控制器及多智能体辩论提纯去重；在线阶段轻量学生 LLM 仅检索该记忆完成排序，实现推理深度与在线成本解耦。
  <br>**与 Agent 的关系**：结合多智能体辩论与支持增删改留的外部经验记忆控制器，将 LLM 推理提纯为可编辑可复用的推荐 Agent 记忆。

- **[DREAM Technical Report](https://arxiv.org/abs/2608.09408)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-08-10` · `arXiv:2608.09408`
  <br>**问题与动机**：传统工业级联推荐架构各阶段信息与目标割裂、依赖刚性规则，难以实时响应用户在单次会话中浏览、对比与购买的动态意图切换；而直接替换现有服务管线又面临极高成本与稳定性风险。
  <br>**核心方法**：提出外挂于既有工业管线之上的智能体元控制架构 DREAM：由端云协同的三层意图引擎聚合结构化实时意图，交由元引擎依次执行意图摘要、基于策略记忆的规划及带安全护栏的参数翻译以统一调控下游阶段，并通过离线仿真探索与在线反馈校准的双环奖励持续优化。
  <br>**与 Agent 的关系**：构建外挂于工业管线的智能体元控制架构，基于实时意图与策略记忆进行规划与护栏参数调度，并经离线仿真双环优化。

- **[RecGPT-V3 Technical Report](https://arxiv.org/abs/2607.15591)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-07-17` · `arXiv:2607.15591`
  <br>**问题与动机**：大规模部署的 LLM 推荐系统面临三大瓶颈：无状态建模重复计算全量历史导致算力浪费、自然语言标签到物品映射存在信息损失，以及显式长思维链推理延迟过高。
  <br>**核心方法**：提出有状态混合模态推荐框架 RecGPT-V3：通过 Memory Hub 持续提炼演化的用户记忆替代全量历史重算；以混合模态基座联合推理文本与 Semantic ID 打通物品空间；再以潜意图推理将显式思维链压缩为可解码的紧凑潜 token 以控制推理开销。
  <br>**与 Agent 的关系**：在 RecGPT 多智能体推理谱系上构建带 Memory Hub 持续提炼演化用户记忆的有状态推荐智能体，解决长历史重算与延迟瓶颈

- **[Seeing and Reflecting: Multimodal Memory-Enhanced Agent Collaboration for Recommendation](https://arxiv.org/abs/2607.07108)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-07-08` · `arXiv:2607.07108` · _Tsinghua University · USTC · Peking University (PKU) (+3)_
  <br>**问题与动机**：现有基于 LLM 的智能体推荐过度依赖纯文本输入与粗粒度记忆摘要更新，在视觉主导的商品推荐场景下容易丢失关键视觉证据，并因语义噪声积累导致偏好漂移。
  <br>**核心方法**：提出双轨记忆增强的多智能体协同框架 MMEACR：推理轨由用户与物品记忆智能体维护持久化多模态记忆，并通过属性引导的强化与反思机制精准更新；匹配轨基于原始交互叙事与商品图像构建解耦的多模态嵌入记忆保留细粒度信号，最终通过加权倒数排序融合双轨结果。
  <br>**与 Agent 的关系**：构建多模态双轨记忆增强的多智能体协同推荐框架 MMEACR，由用户与物品记忆 Agent 协同执行属性引导反思与记忆更新

- **[Autonomous Information Seeking: A Roadmap for Agentic Recommender Systems](https://arxiv.org/abs/2607.04433)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-07-05` · `arXiv:2607.04433` · _National University of Singapore (NUS) · Polytechnic University of Bari · Renmin University of China (RUC) (+1)_
  <br>**问题与动机**：随着具备推理与规划能力的 LLM 智能体融入推荐领域，既有综述尚缺乏按自主性等级统筹三大智能体推荐范式的统一框架，也未系统厘清轨迹级评测与仿真校准等新兴核心难题。
  <br>**核心方法**：作为系统性综述，构建以自主性分级为纵轴、智能体辅助、智能体即推荐器与智能体即用户模拟器三大范式为横轴的统一分类蓝图，逐层剖析画像、记忆、Tool Use、工作流与优化机制等组件，并梳理轨迹级评估、贡献归因与 User Simulator 校准等开放评测难题。
  <br>**与 Agent 的关系**：按自主性等级构建 Agentic RecSys 统一分类蓝图的综述，系统梳理记忆、工具调用、用户模拟器校准与轨迹评测难题

- **[Agentic Recommender System with Hierarchical Belief-State Memory](https://arxiv.org/abs/2605.14401)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-05-14` · `arXiv:2605.14401`
  <br>**问题与动机**：现有记忆增强 LLM 推荐智能体普遍采用扁平化记忆表示，容易将短暂交互噪声与长期稳定偏好混为一谈，且缺乏控制记忆全生命周期演化的自适应管理机制。
  <br>**核心方法**：提出分层信念状态记忆推荐框架 MARS，构建事件记忆、带强度与证据追踪的可变偏好记忆、以及自然语言画像记忆三层结构，将噪声交互渐进抽象为用户偏好估计；并由 LLM 规划器自适应调度提取、强化、削弱、整合、遗忘与重合成六类生命周期操作。
  <br>**与 Agent 的关系**：提出配备三层分层信念状态记忆与 LLM 生命周期调度规划器的 Agentic 推荐系统，实现噪声过滤与偏好记忆自适应演化

- **[RRCM: Ranking-Driven Retrieval over Collaborative and Meta Memories for LLM Recommendation](https://arxiv.org/abs/2605.07129)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-05-08` · `arXiv:2605.07129` · _The University of Texas at Austin · UIUC · University of Illinois Chicago (+2)_
  <br>**问题与动机**：现有 LLM 推荐方法多依赖固定提示或静态检索规则注入协同与元数据证据，难以按样本需求自适应筛选信息；而全量拼接异构记录易引发上下文冗余与效率瓶颈，粗粒度压缩又会丢失关键细节。
  <br>**核心方法**：提出排序驱动的记忆检索推理框架 RRCM：以轻量用户历史为起点，将协同与元数据两类记忆统一表征为自然语言并通过统一接口按需调用，自主决策直接推荐、检索协同记忆、检索元记忆或交替推理；并利用基于最终排序结果的 `GRPO` 奖励直接优化记忆读取策略。
  <br>**与 Agent 的关系**：属于自主记忆检索与交替推理推荐 Agent 框架，通过统一接口按需调用自然语言协同与元记忆并经 GRPO 优化读取策略。

- **[AgenticRS-Architecture: System Design for Agentic Recommender Systems](https://arxiv.org/abs/2603.26085)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-03-27` · `arXiv:2603.26085` · _Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：传统工业推荐系统围绕固定召回与排序流水线构建，模型设计、特征工程与部署实验各自割裂，新方法从论文解析到大规模训练验证的全生命周期仍高度依赖人工干预。
  <br>**核心方法**：提出覆盖工业推荐全生命周期的智能体系统架构 AutoModel：围绕模型、特征与资源三条轴线实例化模型训练、特征演化与性能实验三大智能体，并由共享协调与知识层串联记录决策、配置与结果；通过方法解析、代码生成到离线评测的自动化闭环，实现推荐系统局部自主且全局协同的持续演进。
  <br>**与 Agent 的关系**：属于工业推荐全生命周期的 Multi-Agent 自演进系统，通过模型、特征与实验智能体协同实现从论文解析到代码评测的闭环。

- **[AMEM4Rec: Leveraging Cross-User Similarity for Memory Evolution in Agentic LLM Recommenders](https://arxiv.org/abs/2602.08837)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-02-09` · `arXiv:2602.08837` · _VinUniversity_
  <br>**问题与动机**：基于微调的 LLM 推荐参数效率低，基于提示词的推理受限于上下文长度与幻觉风险，且现有智能体推荐大多只关注语义知识而忽视了对隐式偏好至关重要的协同过滤信号。
  <br>**核心方法**：提出通过跨用户记忆演化端到端学习协同信号的智能体推荐框架 AMEM4Rec：将各用户历史中的抽象行为模式存入全局记忆池，在池内将新记忆与相似历史记忆关联并持续迭代演化以强化跨用户共享模式，从而无需依赖外部预训练协同过滤模型即可捕捉协同信号。
  <br>**与 Agent 的关系**：属于具备显式跨用户记忆演化机制的推荐 Agent 框架，在全局记忆池中关联并迭代演化行为模式以捕捉协同信号。

- **[From Atom to Community: Structured and Evolving Agent Memory for User Behavior Modeling](https://arxiv.org/abs/2601.16872)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-01-23` · `arXiv:2601.16872` · _Hefei University of Technology_
  <br>**问题与动机**：现有推荐智能体多用单一非结构化文本摘要表示用户偏好并通过直接覆写更新记忆，面对点击等无真值监督的隐式行为时，易混淆多维兴趣、遗忘历史偏好且难以利用跨用户协同信号。
  <br>**核心方法**：提出结构化与可演化的智能体记忆框架 STEAM：将用户多维偏好拆解为关联具体观测行为的原子记忆单元，并将跨用户相似记忆聚合成社区以提炼原型记忆，实现协同信号传播；同时引入记忆整合与新兴趣生成等自适应演化机制，持续提炼并更新动态用户画像。
  <br>**与 Agent 的关系**：属于面向用户行为建模的结构化可演化 Agent 记忆框架，通过原子记忆、社区原型聚合与整合机制更新动态画像。

- **[MemRec: Collaborative Memory-Augmented Agentic Recommender System](https://arxiv.org/abs/2601.08816)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-01-13` · `arXiv:2601.08816`
  <br>**问题与动机**：现有 LLM 推荐智能体通常孤立地维护单个用户或物品的语义记忆，忽视了共现交互与群体关联等协同信号，对稀疏用户尤为不利；但直接将全局协同记忆输入推理模型又会造成严重的上下文过载、噪声干扰与高昂算力开销。
  <br>**核心方法**：提出将记忆管理与推荐推理架构解耦的协同记忆增强框架 MemRec：在后台引入专用轻量级语言模型持续维护并动态聚合协同记忆图谱，过滤冗余后提炼出高信噪比的关联上下文，再将其输入下游大参数推荐推理模型完成最终决策。
  <br>**与 Agent 的关系**：属于协同记忆增强的推荐 Agent 系统，通过后台轻量模型持续维护与聚合协同记忆图谱，为推理大模型提供动态外部记忆。

- **[Know Me To Recommend Me: Personalized Recommendation from Long-Term Human-MLLM Assistant Interactions](https://openreview.net/forum?id=agK22lRpG8)** — ⭐ **2.67** (`2;3;3`) · `🔗 Agent-Component` · `ICLR-2027 (Under Review)`
  <br>**问题与动机**：日常人机多模态交互中用户偏好往往稀疏、隐式且随时间演化，现有 MLLM 助手难以从超长多模态交互历史中有效挖掘此类线索并将其转化为精准的物品推荐查询。
  <br>**核心方法**：提出日常人机 MLLM 交互推荐任务 LIP-Rec 并构建基准 PersonaRec，涵盖跨领域多人物画像及长程日常多模态交互序列以评测隐式与演化偏好的检索能力；同时提出基线方法 Yo'Rec，针对性提升开源 MLLM 从长交互中还原偏好并构造检索查询的能力。
  <br>**与 Agent 的关系**：面向长期人机 MLLM 个人助手交互构建偏好记忆基准 PersonaRec 与检索查询还原方法，直接支撑个人助手长期记忆推荐

- **[Agent Memory as Recommendation: Recommender-System Design for Long-Term Memory of LLM Agents](https://arxiv.org/abs/2610.34673)** — `🔗 Agent-Component` · `arXiv-2026` · 🏛️ `2026-10-26` · `arXiv:2610.34673` · _Fudan University_
  <br>**问题与动机**：长程 LLM 智能体每次请求都需从膨胀的记忆库中挑选少数条目放入有限上下文窗口；现有方法依赖高频调用 LLM 构建笔记或图谱，不仅在线开销高，且组件孤立设计使精度归因困难。
  <br>**核心方法**：将智能体记忆选择形式化为预算受限的列表推荐，以当前请求为“用户”、历史记忆为“物品”、上下文窗口为“推荐列表”；据此提出 AgentMemRec，将推荐系统的候选召回、学习排序与列表构建级联迁移至记忆筛选中，无需在写入或筛选阶段调用 LLM 即可实现高证据覆盖。
  <br>**与 Agent 的关系**：将长程 LLM Agent 跨会话外部记忆筛选形式化为预算受限列表推荐，可作为智能体外部记忆的高效检索排序组件

- **[CALMRec: Causally Aligned Language Memory for Long-Horizon Recommendation](https://arxiv.org/abs/2607.23647)** — `🔗 Agent-Component` · `arXiv-2026` · `2026-07-26` · `arXiv:2607.23647` · _Shenzhen University_
  <br>**问题与动机**：现有 LLM 推荐器常将长期偏好、短期意图与曝光诱发行为混入同一用户画像，导致重复曝光被误判为偏好、短期点击掩盖长期价值，且生成的解释与实际排序依据脱节。
  <br>**核心方法**：提出框架 CALMRec：用冻结 MLLM 将内容与反馈抽取为带证据的语义原子并分设短期、长期与曝光记忆；通过倾向性加权抑制曝光偏差，由带行为支撑约束的保守离线评估器重排长期价值，并借助反事实删减校验提取真实驱动决策的解释原子。
  <br>**与 Agent 的关系**：构建可解释的短期、长期与曝光自然语言语义原子记忆及反事实校验机制，可作为长程推荐 Agent 的可演化用户记忆模块。

<a id="t2"></a>
### 🛠️ 规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction（52 篇：🤖 44 + 🔗 8）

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

- **[AgentCR: Self-Improving Agentic Recommendation by Evolving Decision Competence](https://arxiv.org/abs/2612.11277)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-12-07` · `arXiv:2612.11277` · _Xiaohongshu · Renmin University of China (RUC)_
  <br>**问题与动机**：智能体推荐虽引入了显式偏好认知与多智能体协作，但更丰富的用户理解并不必然转化为更优决策，暴露出“偏好认知”与“实际决策能力”之间的脱节。
  <br>**核心方法**：提出经验驱动的多智能体自进化框架 AgentCR，经由两条路径将交互经验转化为决策能力：反思式经验留存从反馈中提炼可复用偏好知识以演进认知，参数化经验内化则将行为结果转化为保留先验的决策监督以更新排序策略，再共同反哺协同决策形成自改进闭环。
  <br>**与 Agent 的关系**：属于自进化多智能体推荐系统本体，通过反思式经验留存与参数化内化闭环演进偏好认知与排序决策能力。

- **[Agent-R: Making More Evidence Matter in Agentic Multi-Path Recommendation](https://arxiv.org/abs/2612.01134)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-12-01` · `arXiv:2612.01134` · _Xiaohongshu · Renmin University of China (RUC)_
  <br>**问题与动机**：多路召回推荐系统虽汇集了异构信号源，但在智能体协作中，相关候选仍可能在固定预算筛选时被遗漏，或因上下文偏好建模不足而在重排阶段被低估，使丰富证据未能转化为有效推荐。
  <br>**核心方法**：提出连接候选考量与上下文偏好精炼的双智能体框架 Agent-R：规划智能体在固定候选预算下自适应协调并分配异构召回路径以防漏召，排序智能体则结合用户记忆、上下文信息与现有推荐信号精细调整个性化排序，打通多路证据到最终决策的链路。
  <br>**与 Agent 的关系**：属于双智能体多路推荐系统，由规划智能体协调异构召回路径并由排序智能体结合用户记忆完成上下文决策。

- **[MADRec: Reliable Multi-Agent Reasoning with Evidence-Grounded Debate for Recommendation](https://arxiv.org/abs/2611.28604)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-11-21` · `arXiv:2611.28604` · _Hefei University of Technology · Tongji University_
  <br>**问题与动机**：多智能体协作能从不同视角推进推荐推理，但现有框架缺乏对中间推理可靠性的评估机制，导致智能体间的错误判断持续传播并最终损害推荐质量。
  <br>**核心方法**：提出证据锚定的多智能体辩论框架 MADRec：首先由交互智能体与语义智能体分别从行为序列和内容语义视角展开结构化辩论生成多样判断；接着通过证据检索增强推理模块将语义论述锚定至物品级证据并按支撑度修正得分；最后由裁判校准模块依据辩论暴露的可靠性线索，自适应融合交互排序与语义排序结果。
  <br>**与 Agent 的关系**：构建证据锚定的多智能体辩论推荐框架，通过交互与语义智能体辩论、证据核验及裁判融合提升推理可靠性。

- **[MAREval: A Multi-Agent Framework for Evaluating Natural Language Recommendation Explanations](https://arxiv.org/abs/2610.36389)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-10-26` · `arXiv:2610.36389` · _Walmart_
  <br>**问题与动机**：推荐自然语言解释的人工评测成本高昂且难以规模化，而现有的单智能体 LLM 自动评测器普遍存在对提示词敏感、输出不稳定以及与人类判断对齐度不足的问题。
  <br>**核心方法**：提出多智能体解释评测框架 MAREval，通过角色分工提升评测稳健性：规划智能体采用辩论链提示协调角色并制定一致的评估方案，协调智能体实时调控讨论以抑制提示词漂移，仲裁智能体汇总多轮评估结果，并结合蒙特卡洛采样降低随机波动，使自动评分更可靠地对齐人类判断。
  <br>**与 Agent 的关系**：构建多智能体推荐解释评测框架，通过规划、协调与仲裁智能体分工辩论及采样聚合对齐人类评估判断。

- **[When the Label Ignores the Request: Auditing Policy-Selected Targets in Synthetic Conversational Music Recommendation](https://arxiv.org/abs/2609.39696)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-09-30` · `arXiv:2609.39696`
  <br>**问题与动机**：合成对话推荐基准普遍采用交互流水线日志中的下一首播放曲目作为官方真值标签，但这种由策略选出的代理标签常与用户明确点歌的当轮请求自相矛盾，导致基准评估与真实用户意图严重错位。
  <br>**核心方法**：这项实证审计研究针对对话中“用户指名点播特定歌曲”的轮次，仅利用可见对话与曲库元数据对合成基准的官方标签展开一致性核查；为弥合这种标签偏差，作者进一步提出轻量级训练期纠偏方案，仅需对少量冲突训练轮次补充经曲库精确解析的匹配曲目标签，即可在不破坏原评测体系的前提下大幅缓解错位。
  <br>**与 Agent 的关系**：针对 LLM 用户模拟器与推荐器对话合成的多轮评测基准开展标签错位审计，并提出精确曲目对齐纠偏方案。

- **[Automatic multimodal UX improvement recommendations from LLM agent user simulations](https://arxiv.org/abs/2609.22971)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-09-19` · `arXiv:2609.22971` · _University College London_
  <br>**问题与动机**：线上网站的用户体验（UX）测试成本高且主观性强，而现有的 LLM 模拟测试普遍缺乏视觉多模态感知，且仍需人工耗费大量精力从交互日志中提炼可执行建议。
  <br>**核心方法**：提出自动化多模态体验优化推荐框架 AMUSER，将基于仿真数据的 UX 改进建议形式化为结构化生成与排序任务：先驱动具备视觉感知能力的多模态 LLM 智能体在网页中模拟真实浏览并记录丰富轨迹，再基于交互轨迹自动生成按优先级排序的改进建议，并配套建立了专家标注与 LLM-as-a-Judge 双重评估协议。
  <br>**与 Agent 的关系**：构建具备视觉感知的多模态网页浏览用户模拟智能体，并基于仿真交互轨迹自动生成按优先级排序的 UX 建议。

- **[Agentic Share-of-Search: A Multi-Agent AI System for Competitive Decision-Making in LLM-Mediated E-Commerce](https://arxiv.org/abs/2609.11190)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-09-10` · `arXiv:2609.11190`
  <br>**问题与动机**：随着 AI 导购助手接管消费者的商品发现入口，传统搜索曝光逻辑失效，商家迫切需要能够量化自身在 LLM 介导电商中的竞争可见度并定位曝光短板的自动化决策工具。
  <br>**核心方法**：提出面向 AI 导购生态的多智能体竞争决策系统，首先定义“智能体搜索份额（ASoS）”作为核心监测指标；随后部署跨平台查询智能体在主流 AI 购物助手中自动化采样商品呈现结果，并由基于 ReAct 范式的诊断智能体归因曝光劣势的根本原因，最终为商家输出分优先级的商品运营与信息优化干预建议。
  <br>**与 Agent 的关系**：构建面向 AI 导购生态的多智能体竞争决策系统，通过跨平台采样与 ReAct 归因智能体审计购物助手曝光并给建议。

- **[MACS: A Hybrid Multi-Agent Framework for Reliable Conversational E-Commerce Recommendation](https://arxiv.org/abs/2608.14068)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-08-14` · `arXiv:2608.14068` · _Stanford University · University of Southern California · MIT_
  <br>**问题与动机**：在严格限定于商家自有固定目录、禁止联网搜索的电商对话场景下，纯提示词驱动的 LLM 常出现库存幻觉、多轮预算覆盖失效及品牌排除条件漂移等可靠性问题。
  <br>**核心方法**：提出混合多智能体框架 MACS：由 LLM 承担意图解析、偏好引导与自然语言回复生成，而商品检索、硬性约束过滤、品牌排除及渐进放宽等关键操作则交由商家智能体以确定性逻辑执行，并配备跨轮持久的会话偏好层精确维护预算重写与条件反转。
  <br>**与 Agent 的关系**：构建混合多智能体电商对话推荐框架 MACS，协同 LLM 交互智能体与确定性商家目录检索过滤工具及跨轮偏好层

- **[Personalized Communication Skills for Agentic Recommender Systems](https://arxiv.org/abs/2608.08417)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-08-09` · `arXiv:2608.08417` · _Chongqing University · University of Queensland (UQ)_
  <br>**问题与动机**：基于 LLM 的用户仿真智能体在评估候选物品时，常因仅依赖有限个人历史进行孤立推理而陷入“视角狭窄”，遗漏关键偏好维度；而引入其他用户充当顾问的通用沟通机制，又无法适应不同决策状态下的差异化咨询需求。
  <br>**核心方法**：提出个性化沟通技能框架 AgentCom，将可复用的交流策略沉淀为包含“需求动因（why）、信息任务（what）、交互协议（how）与顾问检索（who）”的四元组共享技能库；框架通过个性化技能路由为当前用户及上下文动态编排沟通路径，并借助失败驱动的技能演化机制从低效沟通案例中持续归纳新技能，精准引入互补跨用户视角纠偏决策。
  <br>**与 Agent 的关系**：面向用户仿真智能体（UserAgent）构建个性化跨用户咨询技能库，通过技能路由与失败演化克服孤立推理偏差。

- **[MARS: Multi-Agent Re-ranking for Repeat-Order Food Delivery Recommendation](https://arxiv.org/abs/2607.25420)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-07-28` · `arXiv:2607.25420`
  <br>**问题与动机**：在外卖复购推荐场景中，强预训练 LLM 若置于结构化管线内部究竟能贡献多少增量尚不明晰，且单一依靠纯文本提示往往难以有效融入时空与地理邻近性等特定领域约束。
  <br>**核心方法**：提出模块化多智能体混合重排框架 MARS（并构建配套复现评测协议），采用“先菜系预测、后商家排序”的由粗到细两阶段流程：框架先融合基于图卷积的全局协同信号、基于邻域的局部共现证据以及地理空间过滤缩小候选范围，再调度多智能体提示 LLM 结合历史复购行为、用餐时段与地理上下文进行联合推理重排。
  <br>**与 Agent 的关系**：构建模块化多智能体外卖复购重排框架，调度多智能体结合时空地理与协同信号完成两阶段联合推理重排。

- **[Can We Steer the Black-Box? Towards Controllability-Centric Evaluation of Recommender Systems with Collaborative Agents](https://arxiv.org/abs/2607.13418)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-07-15` · `arXiv:2607.13418` · _Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：现有推荐系统普遍如同黑盒，用户与监管方难以按特定意图引导推荐输出或审计其行为，而当前评测范式长期聚焦匹配精度，普遍缺失对系统“可控性”的系统化评估。
  <br>**核心方法**：提出协同多智能体可控性评测框架 CtrlBench-Rec，围绕“从显式指令到算法纠偏”的递进维度形式化三项核心任务：目标内容发现、兴趣画像塑形与流行度偏差缓解，通过智能体与推荐系统的多轮交互系统审计模型对显式引导及长尾内容调控的响应瓶颈。
  <br>**与 Agent 的关系**：构建协同多智能体多轮交互可控性评测基准 CtrlBench-Rec，用于审计推荐系统对显式引导与算法纠偏的响应能力

- **[An LLM-powered Agentic Recommendation System for Connected TV Content Discovery](https://arxiv.org/abs/2607.09988)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-07-10` · `arXiv:2607.09988`
  <br>**问题与动机**：传统排序管线依赖固定结构化特征，难以直接融合热点新闻、文化事件等异构非结构化上下文；而纯 LLM 推荐方案则在检索效率、精度与线上推理延迟上存在瓶颈。
  <br>**核心方法**：面向智能电视内容发现设计混合式 Agentic 推荐架构，利用 LLM 推理能力直接解析并综合多源异构上下文信号，再由智能体编排各子任务交由传统机器学习模型或 LLM 各自擅长的模块执行，在减少人工特征工程的同时兼顾工业部署的推理时效。
  <br>**与 Agent 的关系**：构建智能电视混合式 Agentic 推荐架构，利用 LLM 推理融合异构非结构化上下文并由智能体编排路由至传统或大模型模块

- **[AgentGR: Semantic-aware Agentic Group Decision-Making Simulator for Group Recommendation](https://arxiv.org/abs/2605.10367)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-05-11` · `arXiv:2605.10367` · _Xidian University_
  <br>**问题与动机**：现有群组推荐方法多通过神经网络简单聚合个体偏好来推断群体偏好，忽略了真实群体决策中成员角色分化、主题引导与动态协商的复杂交互过程。
  <br>**核心方法**：提出语义感知的多智能体群组决策模拟器 AgentGR：先以语义元路径引导的偏好链推理融合高阶协同信号与文本语义，构建成员画像以进行角色扮演；再显式识别群组主题与领导角色，通过静态工作流或动态对话两种 Multi-Agent 策略模拟群体协商决策。
  <br>**与 Agent 的关系**：构建语义感知的多智能体群组决策模拟器，通过角色扮演、领导识别与动态协商仿真群组推荐中的多方交互决策过程

- **[Signal or Noise in Multi-Agent LLM-based Stock Recommendations?](https://arxiv.org/abs/2604.17327)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-04-19` · `arXiv:2604.17327`
  <br>**问题与动机**：多智能体 LLM 股票推荐系统的真实投资价值及内部信号来源尚不明确，亟需在消除前视偏差的条件下，检验其相较基准的选股能力并剖析多智能体协同机制。
  <br>**核心方法**：对多智能体选股系统 MarketSenseAI 开展无前视偏差的组合级验证：由新闻、基本面、动态与宏观四类专家智能体经综合智能体生成月度评级，再通过非负最小二乘投影将观点嵌入映射回各专家向量，揭示其随市场环境与宏观事件自适应轮动的机制。
  <br>**与 Agent 的关系**：对已部署的多智能体 LLM 股票推荐系统开展无前视偏差的组合级评测，剖析多专家智能体信号协同与轮动机制

- **[Transparent and Controllable Recommendation Filtering via Multimodal Multi-Agent Collaboration](https://arxiv.org/abs/2604.17459)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-04-19` · `arXiv:2604.17459` · _Fudan University · Microsoft_
  <br>**问题与动机**：现有基于 LLM 的推荐内容过滤方法缺乏对视觉不适内容的多模态感知，且极易发生“过度联想”幻觉（如将特定厌恶泛化至屏蔽正常科普内容），产生大量误杀并削弱用户对信息流的控制权。
  <br>**核心方法**：提出融合端云协同、多模态感知与 `Multi-Agent` 编排的透明可控过滤框架：通过基于事实依据的裁决流水线消除推断幻觉，降低跨模态误判；同时构建支持人在回路显式增量调整的动态双层偏好图，精准更新用户细粒度过滤意图并防止原有偏好被遗忘。
  <br>**与 Agent 的关系**：属于多模态 Multi-Agent 推荐内容过滤系统，通过多智能体事实裁决与人在回路偏好图实现透明可控过滤。

- **[HARPO: Hierarchical Agentic Reasoning for User-Aligned Conversational Recommendation](https://arxiv.org/abs/2604.10048)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-04-11` · `arXiv:2604.10048`
  <br>**问题与动机**：现有基于 LLM 的对话推荐常在渐进式偏好揭示过程中优化检索召回率或文本流畅度等中间代理指标，导致生成结果偏离相关性、多样性与用户满意度等真实推荐质量目标。
  <br>**核心方法**：提出分层智能体推理与偏好优化框架 HARPO：通过分层偏好学习将推荐质量拆解为相关性、多样性、满意度与参与度四个可随上下文动态加权的维度；利用价值网络引导树搜索推演候选决策路径，并结合虚拟工具操作与 Multi-Agent 细化完成对齐决策。
  <br>**与 Agent 的关系**：提出分层智能体推理对话推荐框架，结合价值网络树搜索规划、虚拟工具操作与 Multi-Agent 细化对齐多维推荐质量目标

- **[Multi-Agent Video Recommenders: Evolution, Patterns, and Open Challenges](https://arxiv.org/abs/2604.02211)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-04-02` · `arXiv:2604.02211`
  <br>**问题与动机**：传统单一视频推荐模型仅优化静态表层指标，愈发难以适应现代视频平台动态复杂的生态需求、可解释性与多方交互诉求，亟需系统梳理多智能体协同演进脉络。
  <br>**核心方法**：本文系统梳理多智能体视频推荐从早期多智能体强化学习到现代 LLM 驱动架构的演进脉络，构建涵盖视频理解、推理、记忆与反馈智能体的协作模式分类法，并跨场景剖析协同机制及规模扩展、多模态融合与激励对齐等开放挑战。
  <br>**与 Agent 的关系**：系统综述多智能体视频推荐从 MARL 到 LLM 驱动架构的演进，构建涵盖理解、推理、记忆与反馈智能体的协作分类体系

- **[AgenticRec: A Recommendation-Oriented Agentic Framework with Progressive Tool-Integrated Reasoning Optimization](https://arxiv.org/abs/2603.21613)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-03-23` · `arXiv:2603.21613`
  <br>**问题与动机**：在基于 LLM 的推荐智能体中，工具调用推理轨迹往往与真实推荐反馈信号错位，导致模型难以精确区分用户的细粒度偏好。
  <br>**核心方法**：提出面向推荐的智能体框架 AgenticRec，将推荐建模为基于专用工具集的推理过程，并设计两阶段训练范式：第一阶段利用隐式反馈开展面向推荐的轨迹激活，赋予智能体基础推荐决策能力；第二阶段通过自举挖掘的难负例对进行双向偏好推理，渐进式优化以锐化细粒度偏好边界。
  <br>**与 Agent 的关系**：属于推荐 Agent 本体框架与训练方法，通过两阶段对齐优化智能体的工具调用推理轨迹与细粒度偏好边界。

- **[Interplay: Training Independent Simulators for Reference-Free Conversational Recommendation](https://arxiv.org/abs/2603.18573)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-03-19` · `arXiv:2603.18573`
  <br>**问题与动机**：训练对话推荐系统依赖大规模对话数据，但传统基于单一 LLM 且预设目标物品的模拟方式易生成生硬、脚本化的虚假对话，难以反映真实交互过程。
  <br>**核心方法**：提出无参考对话模拟框架 Interplay，分别训练独立的用户 LLM 与推荐器 LLM 进行实时双边交互：模型交互时不提供预设的目标物品，而是仅向用户模拟器提供偏好摘要与目标属性，迫使推荐器在多轮对话中真实推断用户偏好，从而可扩展地生成更自然多样的对话训练数据。
  <br>**与 Agent 的关系**：属于 LLM User Simulator 与交互式推荐智能体框架，通过双边独立模型无预设目标的实时交互生成真实对话轨迹。

- **[LLMGreenRec: LLM-Based Multi-Agent Recommender System for Sustainable E-Commerce](https://arxiv.org/abs/2603.11025)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-03-11` · `arXiv:2603.11025`
  <br>**问题与动机**：传统基于会话的推荐系统主要针对短期转化率优化，难以捕捉用户潜在的环保消费意图，导致绿色消费意愿与实际购买脱节，同时频繁交互也增加了系统自身的数字碳足迹。
  <br>**核心方法**：提出面向可持续电商的 LLM Multi-Agent 推荐框架 LLMGreenRec，通过多个专业智能体协同分析用户交互历史并进行迭代式提示词优化，共同推断用户的绿色消费意图并优先推荐环保商品；这种意图驱动的精准协作还能减少冗余交互轮次，从而同步降低推荐系统的计算能耗。
  <br>**与 Agent 的关系**：属于面向可持续电商的 Multi-Agent 推荐框架，通过多智能体协同迭代推理绿色消费意图以精准推荐并降低能耗。

- **[RecThinker: An Agentic Framework for Tool-Augmented Reasoning in Recommendation](https://arxiv.org/abs/2603.09843)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-03-10` · `arXiv:2603.09843` · _Renmin University of China (RUC) · JD.com_
  <br>**问题与动机**：现有基于 LLM 的推荐智能体多遵循被动信息获取范式，在静态流程或受限上下文中直接推理，当面对碎片化用户画像或稀疏物品元数据时，难以自主识别信息缺口并补充关键线索。
  <br>**核心方法**：提出工具增强推理的推荐智能体框架 RecThinker，采用“分析—规划—行动”范式评估信息充分性，并通过自主 `Tool Use` 动态调用用户侧、物品侧及协同信息工具链主动补全决策依据；训练上采用结合有监督微调与强化学习的自增强流程，兼顾推理路径内化与工具调用效率优化。
  <br>**与 Agent 的关系**：属于工具增强推理的推荐 Agent 框架，基于“分析—规划—行动”闭环自主调用多源工具链并通过 SFT+RL 优化工具调度。

- **[ChainRec: An Agentic Recommender Learning to Route Tool Chains for Diverse and Evolving Interests](https://arxiv.org/abs/2602.10490)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-02-11` · `arXiv:2602.10490` · _Chinese Academy of Sciences (CAS) · Tencent · Wuhan University_
  <br>**问题与动机**：现有推理型推荐智能体往往对所有推荐场景套用固定的工具调用或推理流程，面对冷启动、兴趣迁移等差异化用户上下文时，无法动态调整所需证据的获取路径与停止时机。
  <br>**核心方法**：提出动态路由工具链的推荐智能体 ChainRec：首先从专家交互轨迹中提炼构建标准化的工具智能体库，随后结合有监督微调与偏好优化训练规划器，使其能够根据当前用户上下文自适应决策工具选择、调用顺序以及推理终止时机。
  <br>**与 Agent 的关系**：属于动态路由工具链的推荐 Agent，通过规划器按用户上下文自适应决策工具选择、调用顺序与推理终止时机。

- **[MATRAG: Multi-Agent Transparent Retrieval-Augmented Generation for Explainable Recommendations](https://arxiv.org/abs/2604.20848)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-02-11` · `arXiv:2604.20848`
  <br>**问题与动机**：现有基于 LLM 的推荐系统在推理过程透明性、外部知识锚定以及生成能赢得用户信任的连贯可信解释方面仍存在明显短板。
  <br>**核心方法**：提出结合知识图谱检索增强与 Multi-Agent 协作的可解释框架 MATRAG，由用户建模、物品分析、信号推理与解释生成四智能体协同运作：分别提取动态偏好与图谱语义特征，融合协同和内容信号后生成基于检索知识的自然语言解释，并利用透明度评分机制约束解释忠实度。
  <br>**与 Agent 的关系**：属于结合知识图谱检索的 Multi-Agent 可解释推荐框架，通过四类专业智能体协作推理信号并生成可信解释。

- **[Internalizing Multi-Agent Reasoning for Accurate and Efficient LLM-based Recommendation](https://arxiv.org/abs/2602.09829)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-02-10` · `arXiv:2602.09829`
  <br>**问题与动机**：基于 LLM 的推荐虽能结合世界知识理解用户意图，但多智能体与多轮工具推理带来了高昂的在线推理延迟，且难以高效融合隐式协同过滤信号。
  <br>**核心方法**：提出轨迹驱动的内化框架构建单模型推荐器 STAR：先搭建支持多轮 Tool Use 与反思的 Multi-Agent 教师系统，并通过协同信号翻译机制将隐式行为模式转为自然语言证据；再通过轨迹蒸馏将规划、工具调用与反思逻辑内化进单智能体模型，消除多轮推理延迟。
  <br>**与 Agent 的关系**：属于基于多轮 Tool Use 与反思的 Multi-Agent 推荐及轨迹蒸馏框架，将多智能体推理内化进单模型以消除延迟。

- **[When and How to Ask: Dynamic Preference Elicitation Strategies for Conversational Recommendation](https://doi.org/10.1145/3805712.3809624)** — `🔗 Agent-Component` · `SIGIR-2026` · [`arXiv:2607.06765`](https://arxiv.org/abs/2607.06765) · _University of Sheffield_
  <br>**问题与动机**：对话式推荐依赖偏好引导主动采集用户线索，但现有研究多侧重显式物品属性询问且采用静态策略，对“何时询问”以及“不同对话阶段如何动态切换属性级与物品级引导”缺乏系统探索。
  <br>**核心方法**：从阶段感知视角研究动态偏好引导并提出三部分设计：实证揭示早期适用属性询问、偏好明晰后适用物品引导的阶段规律；构建包含引导必要性与策略标注的数据集 InPE；提出基于混合专家架构（MoE）的策略建模模型 COPE，依据对话上下文动态决策引导时机与方式。
  <br>**与 Agent 的关系**：研究多轮对话推荐中“何时追问及动态切换属性/物品引导”的主动交互策略，可直接作为推荐 Agent 的对话决策控制器。

- **[Supporting High-Stakes Decision Making Through Interactive Preference Elicitation in the Latent Space](https://openreview.net/forum?id=ra7CSHcVCv)** — `🔗 Agent-Component` · `ICLR-2026` · _Technical University of Munich (TUM)_
  <br>**问题与动机**：租房等高风险低频决策具有交互稀疏、多准则异质及高维特征的特点，传统推荐模型既面临严重冷启动，又难以在复杂高维空间中高效捕捉用户的真实效用偏好。
  <br>**核心方法**：提出潜空间交互式偏好诱导框架：先通过自编码器将高维特征压缩至潜空间，再在潜空间内运行基于实时成对比较的偏好贝叶斯优化，以高效学习用户未知效用函数；同时借助 LLM 开展自动化用户访谈生成概率先验，替代直接权重指定以缓解冷启动。
  <br>**与 Agent 的关系**：提供结合潜空间贝叶斯优化与 LLM 自动化访谈的多轮交互式偏好诱导机制，可作为推荐 Agent 的主动澄清组件。

- **[Learning How to Ask: Closing the User Information Gap through Multi-Turn Interactions](https://arxiv.org/abs/2612.17625)** — `🔗 Agent-Component` · `arXiv-2026` · `2026-12-10` · `arXiv:2612.17625` · _University of Southern California_
  <br>**问题与动机**：在面向新用户的多轮交互推荐与信息补全中，若仅用最终任务结果衡量交互质量，既无法针对单轮提问的好坏提供细粒度归因反馈，也难以教会模型判断何时信息已足够、应当适时停止追问。
  <br>**核心方法**：提出面向主动提问与停止时机学习的框架 BluePen：在训练阶段借助特权用户信息与多种行为特征的 `User Simulator`，引导模型对自身生成的提问是否存在信息遗漏或重复进行自我批判，并通过自蒸馏将批判经验内化至模型参数；推理阶段无需特权信息即可向新用户高效发问并适时终止交互。
  <br>**与 Agent 的关系**：属于多轮主动追问与停止时机决策方法，结合用户模拟器与单轮自我批判自蒸馏解决交互归因，可作推荐 Agent 提问控制器。

- **[Adapting Generative Recommenders for Multi-Turn Interaction](https://arxiv.org/abs/2610.08136)** — `🔗 Agent-Component` · `arXiv-2026` · `2026-10-06` · `arXiv:2610.08136` · _National Taiwan University · Johns Hopkins University_
  <br>**问题与动机**：生成式推荐直接从历史交互中解码目标物品，无法让用户在交互中纠偏；虽然物品与自然语言共享输出空间，但直接叠加对话微调极易覆写模型原有的“历史行为到物品”映射，导致推荐能力遗忘。
  <br>**核心方法**：提出支持多轮交互的生成式推荐适应框架 INTEGER：引入可学习的路由词元使模型自主判断何时推荐或继续对话；通过历史重锚定机制让每次物品解码同时对齐长期行为历史与当前对话上下文；在适配训练中结合行为回放与指令数据排练，在不破坏原有协同推荐表征的前提下实现多轮反馈纠偏。
  <br>**与 Agent 的关系**：面向多轮生成推荐引入可学习路由词元与历史重锚定机制，提供对话与推荐切换控制及反馈纠偏交互策略。

- **[Towards Effective Structured Context Modeling for Conversational Recommender Systems via Dual-node Monte Carlo Tree Search](https://arxiv.org/abs/2609.00618)** — `🔗 Agent-Component` · `arXiv-2026` · `2026-09-01` · `arXiv:2609.00618`
  <br>**问题与动机**：对话推荐系统需要在多轮交互中持续追踪演化中的用户偏好，但现有扁平化的上下文拼接方式难以有效平衡“主动提问探索潜在需求”与“精准利用已知偏好进行检索”这两大核心目标。
  <br>**核心方法**：提出树结构上下文建模框架 DREAMS，以显式树状状态记录多轮偏好演化，并针对两类核心任务设计双节点机制：引导节点利用蒙特卡洛树搜索（MCTS）战略性探索对话动作以挖掘潜在偏好，利用节点则依托 LLM 将追踪到的最新偏好状态提炼为结构化检索查询，驱动推荐候选的精准召回。
  <br>**与 Agent 的关系**：构建双节点树结构上下文框架，通过 MCTS 战略探索主动提问与偏好诱导动作，可作推荐智能体交互规划器。

- **[Ask to Be Sure: Informative Interactions for Confident Multi-Turn LLM Recommendation](https://arxiv.org/abs/2608.15949)** — `🔗 Agent-Component` · `arXiv-2026` · 🏛️ `2026-08-16` · `arXiv:2608.15949` · _Amazon_
  <br>**问题与动机**：多轮对话推荐中，现有 LLM 要么依赖独立强化学习配合模板化追问，要么用另一 LLM 主观评判交互度，始终未能直接度量单次提问究竟为推荐决策降低了多少不确定性。
  <br>**核心方法**：提出以信息增益驱动的多轮交互策略，直接利用模型对推荐分布的熵减（entropy reduction）量化每次追问消除偏好不确定性的效果；在无需真实标注推荐目标的设定下，将该熵减作为奖励信号结合 SFT 与 DPO 微调 LLM，以学会发起高信息量的战略性提问。
  <br>**与 Agent 的关系**：研究多轮对话推荐中的主动追问策略，以推荐分布熵减作为信息增益奖励优化高信息量偏好诱导提问决策

- **[Where and What: Reasoning Dynamic and Implicit Preferences in Situated Conversational Recommendation](https://arxiv.org/abs/2604.20749)** — `🔗 Agent-Component` · `arXiv-2026` · 🏛️ `2026-04-22` · `arXiv:2604.20749`
  <br>**问题与动机**：情境对话推荐不仅需要理解语言交互，还需应对视觉场景与用户隐含兴趣在多轮对话中相互影响、动态演变的复杂性，现有方法难以同时准确判断推荐时机、场景适配度与潜在偏好。
  <br>**核心方法**：提出情境偏好推理框架 SiPeR，融合两项核心机制：首先通过场景转移估计模块判断当前视觉场景是否满足用户需求，并在必要时引导用户切换至更合适的新场景；随后利用 `MLLM` 的似然概率执行贝叶斯逆向推理，结合场景上下文推断用户对候选物品的潜在偏好。
  <br>**与 Agent 的关系**：属于情境对话推荐的多轮交互与偏好推理方法，包含场景切换引导时机决策与隐式偏好逆向推断，可作交互推理组件。

- **[Entropy Guided Diversification and Preference Elicitation in Agentic Recommendation Systems](https://arxiv.org/abs/2603.11399)** — `🔗 Agent-Component` · `arXiv-2026` · `2026-03-12` · `arXiv:2603.11399`
  <br>**问题与动机**：电商用户的初始查询往往模糊且不完整，现有主动推荐智能体面对不确定性时，要么过度追问引发用户疲劳，要么过早输出过度自信的推荐而过早坍缩搜索空间。
  <br>**核心方法**：提出以熵为统一信号的交互式决策支持系统 IDSS：动态维护候选商品集并用熵量化属性不确定性，据此选择最大化期望信息增益的追问以高效澄清偏好；对未消除的残余不确定性，则通过不确定性感知排序与熵引导多样化策略生成更具包容性的推荐集合。
  <br>**与 Agent 的关系**：提供多轮交互中基于信息熵增益的主动追问与不确定性感知排序策略，可直接充当推荐 Agent 的偏好诱导组件。

<a id="t3"></a>
### 🧬 Agent 推理与生成式协同 / Agentic Reasoning & GenRec Interface（5 篇：🤖 4 + 🔗 1）

> 聚焦推荐 Agent 的多模态/推理增强架构、购物基础模型及推理-生成协同接口。

- **[BiLPR: Bidirectional Teacher-Student Agent Interaction for Context-Aware Learning Path Recommendation](https://doi.org/10.1145/3773078.3831772)** — `🤖 Core-Agent` · `RecSys-2026` · _PLA Army Engineering University · USTC_
  <br>**问题与动机**：现有学习路径推荐多采用单向静态匹配，忽略师生间的双向交互反馈，也难以融合实时认知状态、习题语义与知识结构等动态学习上下文，导致路径自适应能力受限。
  <br>**核心方法**：提出双向师生智能体交互框架 BiLPR：教师智能体融合领域知识图谱与语义推理深度挖掘学习上下文并动态规划适配习题；学生智能体则模拟真实学习过程中认知状态的动态演化并反馈作答表现，从而构建“推荐—反馈—反思”持续迭代的双智能体闭环。
  <br>**与 Agent 的关系**：构建双向师生双智能体学习路径推荐框架 BiLPR，通过教师规划、学生认知反馈与反思迭代形成多轮交互闭环

- **[Is Serving-Time Language-Model Inference Necessary for Recommendation? Evidence from Generative and Agentic Settings](https://arxiv.org/abs/2608.01260)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-08-02` · `arXiv:2608.01260` · _Tongji University · Dalian University of Technology · Chinese Academy of Sciences (CAS) (+3)_
  <br>**问题与动机**：当前生成式与智能体推荐普遍在在线服务阶段依赖高开销的语言模型（LM）推理来生成物品或调度工具，但学界尚未严格验证在线 LM 推理本身是否是实现高推荐精度的必要机制。
  <br>**核心方法**：提出基于恢复的机制审计方法，在严格控制信息输入与评测条件的前提下构建剔除在线 LM 推理的替代系统：以融合序列、协同与离线语义特征且无自回归解码的 LIME-Rec 审计生成式推荐，以确定性融合与固定专家选择的 DART-Rec 审计智能体工具控制器。
  <br>**与 Agent 的关系**：构建确定性融合与固定专家选择框架 DART-Rec 审计智能体推荐工具控制器，评测在线语言模型推理的必要性

- **[ShopX: A Foundation Model for Intent-to-Item Fulfillment in Agentic Shopping](https://arxiv.org/abs/2606.31693)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-06-30` · `arXiv:2606.31693`
  <br>**问题与动机**：现有购物智能体常将 LLM 简单包裹在传统搜索与推荐管线外层，复杂意图必须经过低带宽检索或排序接口，导致语言理解与物品空间履约之间存在明显语义断层。
  <br>**核心方法**：提出意图履约基础模型 ShopX，构建可语义恢复且便于 LLM 操控的 Semantic ID（SID）及对应多轮训练方案，并配套模型原生服务框架暴露目录落地与状态管理接口，使智能体直接编排 SID 束搜索检索、列表排序与商品捆绑，消除低带宽接口损耗。
  <br>**与 Agent 的关系**：面向 Agentic 购物构建意图履约基础模型与原生服务接口，支持购物智能体直接编排 SID 检索、列表排序与商品捆绑

- **[TwiSTAR:Think Fast, Think Slow, Then Act,Generative Recommendation with Adaptive Reasoning](https://arxiv.org/abs/2605.11553)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-05-12` · `arXiv:2605.11553` · _Tsinghua University_
  <br>**问题与动机**：现有 Semantic ID 生成式推荐对所有用户采用固定推理模式，导致直接生成的快模型难以应对复杂样本，而全局启用慢思考推理又造成高延迟与算力浪费。
  <br>**核心方法**：提出“快慢思考结合”的自适应推理框架 TwiSTAR，为 LLM 配备快速 Semantic ID 检索器、轻量级候选排序器与融合协同常识解释的慢推理模型三类工具，并通过监督热身与智能体强化学习训练规划器，按用户序列动态分配最优推理工具。
  <br>**与 Agent 的关系**：属于具备规划与工具路由能力的推荐 Agent，利用智能体 RL 按样本动态调度检索、排序与慢思考推理工具。

- **[MGFRec: Towards Reinforced Reasoning Recommendation with Multiple Groundings and Feedback](https://doi.org/10.1145/3770854.3780206)** — `🔗 Agent-Component` · `KDD-2026` · _USTC · Hefei University of Technology · Kuaishou_
  <br>**问题与动机**：现有基于 LLM 的推理式推荐往往仅在纯自然语言空间内对用户兴趣进行推演，未能接入真实物品空间，导致模型容易过度解读用户意图，使推理结果偏离实际可推荐的物品集合。
  <br>**核心方法**：提出融合多轮锚定与反馈的强化推理推荐框架 MGFRec。在推理阶段引入多轮真实物品空间锚定（grounding），不断将 LLM 的语言推演拉回实际候选物品分布；同时引入用户智能体在每轮锚定处提供偏好反馈，引导模型动态校准并适应用户兴趣。
  <br>**与 Agent 的关系**：属于面向模拟反馈的强化推理推荐方法，在多轮物品空间锚定中引入用户智能体偏好反馈以动态校准推荐推理。

<a id="t4"></a>
### 🎯 交互式 RL、奖励与信用分配 / Interactive RL, Reward & Credit Assignment（10 篇：🤖 4 + 🔗 6）

> 聚焦基于模拟器/自然语言反馈的 RL 后训练、多轮过程信用分配、自蒸馏协同进化与交互式 Bandit。

- **[Optimizing Multi-Turn Interactive Recommendation Agents via Generative Intrinsic Motivation](https://doi.org/10.1145/3774904.3792209)** — `🤖 Core-Agent` · `WWW-2026` · _Renmin University of China (RUC) · Huawei_
  <br>**问题与动机**：在稀疏反馈环境中用强化学习训练多轮交互式推荐智能体时，面临多轮信用分配模糊、大动作空间探索低效，以及多种交互技能协同优化时易发生全局策略崩塌三大瓶颈。
  <br>**核心方法**：提出生成式内在动机偏好优化范式 GIMO，围绕自主性、胜任感与关联性三类内在驱动力，以生成式方式估计相邻状态间的势能差构建细粒度内在奖励并指导提示动作探索；同时在多技能协同阶段引入显式 KL 正则化约束策略编排，保证全局策略一致性。
  <br>**与 Agent 的关系**：面向多轮交互式推荐智能体（IRA），通过生成式内在动机与 KL 正则化优化主动澄清、工具调用及多技能协同策略。

- **[Learning Complementary Agent Groups via Task Hypergraphs for Next-POI Recommendation with Missing Modalities](https://arxiv.org/abs/2610.25801)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-10-19` · `arXiv:2610.25801` · _Swinburne University of Technology · Australian Catholic University · University of Tennessee at Knoxville (+2)_
  <br>**问题与动机**：下一兴趣点（POI）推荐常面临文本与图像模态缺失的问题，现有基于 LLM 智能体的方案难以针对每次请求中残缺不一的可用证据，动态挑选并组合能够优势互补的协作智能体团队。
  <br>**核心方法**：提出基于任务超图的互补智能体组学习框架 CATH，将不同角色的智能体建模为超图节点，以超边连接选中的智能体小组并记录分析目标与目标 POI；选择策略结合请求、子任务与已选成员动态组队，执行中成员共享候选关联结论并更新状态与记忆，最后由共享排序头将候选状态转化为对基础排序的修正项，并结合计算代价进行策略优化。
  <br>**与 Agent 的关系**：构建基于任务超图的动态多智能体协同推荐框架，按请求残缺模态自适应组队并共享状态记忆完成 POI 排序。

- **[DMRL: Document-Mediated Reinforcement Learning for Skill Optimization in Advertising Recommendation](https://arxiv.org/abs/2609.02170)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-09-02` · `arXiv:2609.02170` · _Shanghai Jiao Tong University (SJTU) · Kuaishou_
  <br>**问题与动机**：广告推荐需持续调优系统参数以平衡商业收益与用户体验，现有借助 LLM 优化技能文档的做法仍停留在经验式提示词驱动，缺乏将在线反馈奖励精准归因至具体文档修改及预测长期收益的机制。
  <br>**核心方法**：提出文档介导的强化学习框架 DMRL，将技能文档优化建模为结构化编辑序列，由上层智能体编辑并交由冻结任务智能体评测；引入双相对策略优化做风险感知优势估计，并利用基于解耦表征与交叉注意力迁移的长期奖励预测器预估长期效果。
  <br>**与 Agent 的关系**：构建由上层编辑 Agent 与冻结任务 Agent 协同的广告推荐技能文档自进化优化框架，以 RL 实现文档修改归因与长期收益调优。

- **[Self-Distilled Reinforcement Learning for Co-Evolving Agentic Recommender Systems](https://arxiv.org/abs/2604.10029)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-04-11` · `arXiv:2604.10029`
  <br>**问题与动机**：现有智能体推荐系统多将交互经验存为外部文本记忆，无法把决策能力内化进模型参数；而常规强化学习方法既未利用推荐与用户智能体间的内生双向交互监督，又将多轮过程简化为稀疏的终局奖励。
  <br>**核心方法**：提出协同演化的自蒸馏强化学习框架 CoARS：一方面设计交互奖励机制，从同一条多轮交互轨迹中同时为推荐智能体与用户智能体提取耦合的任务级监督信号；另一方面提出自蒸馏信用分配方法，在师生条件约束下将历史轨迹转化为细粒度的词元级信用信号，驱动双智能体参数共同进化。
  <br>**与 Agent 的关系**：属于双智能体交互式推荐的强化学习训练框架，通过多轮轨迹双向奖励与自蒸馏词元级信用分配协同优化推荐与用户 Agent。

- **[Rank-GRPO: Training LLM-based Conversational Recommender Systems with Reinforcement Learning](https://openreview.net/forum?id=Xgw2D9cALS)** — `🔗 Agent-Component` · `ICLR-2026` · _University of Virginia · Netflix · Cornell University_
  <br>**问题与动机**：对话式 LLM 推荐在对齐时常生成目录外物品、违反输出格式且列表尾部排序质量骤降，而现有 token 级或整句级 RL 策略优化存在粒度失配与非因果归因偏差。
  <br>**核心方法**：提出两阶段对话推荐框架 ConvRec-R1：先以“重映射-反思-调整”流程生成目录对齐示范数据完成行为克隆冷启动；再提出 Rank-GRPO，以推荐列表中的单个排位而非 token 或整句为优化单元，重定义消除非因果归因的奖励，并用排位内 token 概率几何平均构建重要性比率以稳定更新。
  <br>**与 Agent 的关系**：提出面向对话式推荐的排位级强化学习与非因果信用分配消除方法，可直接用于优化推荐 Agent 的对话排序策略。

- **[More Than a Score: Reinforcement Learning with Verbalized Feedback for Generative Recommendation](https://arxiv.org/abs/2611.22410)** — `🔗 Agent-Component` · `arXiv-2026` · 🏛️ `2026-11-17` · `arXiv:2611.22410` · _Tencent · National University of Singapore (NUS) · CUHK_
  <br>**问题与动机**：现有将强化学习引入生成式推荐的工作多依赖标量奖励隐式引导探索，单一数值无法说明候选物品在哪些方面违背用户偏好，也无法指导模型如何针对性修正下一候选。
  <br>**核心方法**：提出语言化反馈强化学习框架 VerRec：训练时引入 User Simulator，结合用户历史偏好与候选物品画像生成指明冲突点的文本反馈，策略模型据此生成精炼候选，再将原始与精炼候选组成扩展组以 GRPO 联合优化；推理阶段移除模拟器，不增加额外交互开销。
  <br>**与 Agent 的关系**：面向模拟反馈的推荐强化学习方法，训练期利用用户模拟器生成语言化冲突反馈引导候选精炼并做 GRPO 优化。

- **[Affective Music Recommendation: A Rollout-Based World Model for Offline Preference Optimization](https://arxiv.org/abs/2605.28810)** — `🔗 Agent-Component` · `arXiv-2026` · `2026-05-27` · `arXiv:2605.28810` · _Mila - Quebec Artificial Intelligence Institute_
  <br>**问题与动机**：面向身心健康与临床干预的功能性音乐推荐以调节听众情绪状态为目标，但由于临床人群无法可靠反馈或存在伦理限制，直接在线开展情绪试错实验不可行。
  <br>**核心方法**：提出情感音乐推荐系统 AMRS：基于日志训练因果 Transformer 世界模型以联合预测用户参与度与情绪效价/唤醒度，将其作为在线试错的离线仿真替代与压测环境；随后以行为克隆策略为起点，面向多目标效用函数通过 DPO 离线微调推荐策略。
  <br>**与 Agent 的关系**：构建基于离线推演的世界模型仿真环境并结合多目标 DPO 优化策略，属于面向模拟反馈的策略优化组件。

- **[ProRL: Effective Reinforcement Learning for Proactive Recommendation via Rectified Policy Gradient Estimation](https://arxiv.org/abs/2605.28293)** — `🔗 Agent-Component` · `arXiv-2026` · 🏛️ `2026-05-27` · `arXiv:2605.28293` · _Fudan University_
  <br>**问题与动机**：在通过推荐路径引导用户偏好迁移的主动推荐中，直接应用策略梯度存在两大缺陷：路径奖励的正均值分解会诱发盲目延长路径的偏差，且按整条路径奖励加权各步会导致过高的梯度方差。
  <br>**核心方法**：提出面向主动推荐的强化学习框架 ProRL：一方面通过分步奖励中心化减去期望奖励，使单纯延长路径的期望梯度信号归零以消除长度偏差；另一方面利用奖励分解结构进行位置特定优势估计，计算分步基线以显著降低梯度估计方差。
  <br>**与 Agent 的关系**：属于多轮主动推荐的路径引导与过程信用分配 RL 优化，通过分步奖励中心化与位置优势估计降低长程引导方差。

- **[Fairness Begins with State: Purifying Latent Preferences for Hierarchical Reinforcement Learning in Interactive Recommendation](https://arxiv.org/abs/2603.03820)** — `🔗 Agent-Component` · `arXiv-2026` · 🏛️ `2026-03-04` · `arXiv:2603.03820` · _Chinese Academy of Sciences (CAS) · Chongqing Institute of Green and Intelligent Technology · USTC (+1)_
  <br>**问题与动机**：现有公平性强化学习交互推荐默认观测状态即真实偏好，忽视了隐式反馈受流行度噪声与曝光偏差污染导致的状态失真，使效用与公平冲突沦为源头上的状态估计失效。
  <br>**核心方法**：提出 DSRM-HRL 框架：先通过基于扩散模型的去噪状态表征模块，从高熵噪声交互历史中重构低熵的潜在真实偏好流形；再依托净化后的状态构建分层强化学习智能体，由高层策略调控长期公平性轨迹，低层策略在其动态约束下优化短期用户参与度，实现双目标解耦。
  <br>**与 Agent 的关系**：面向多轮交互式推荐轨迹提出去噪状态表征与分层 RL 智能体，可作为交互 Agent 平衡长期公平与短期参与度的决策策略

- **[LLM-Enhanced Reinforcement Learning for Long-Term User Satisfaction in Interactive Recommendation](https://arxiv.org/abs/2601.19585)** — `🔗 Agent-Component` · `arXiv-2026` · `2026-01-27` · `arXiv:2601.19585`
  <br>**问题与动机**：交互式推荐因过度拟合短期反馈易陷入内容同质化与信息茧房，现有提升多样性的静态方法忽视了兴趣长期演进；而直接用强化学习优化长期满意度又受限于稀疏长尾交互与语义规划能力不足。
  <br>**核心方法**：提出分层框架 LERL 将 LLM 语义规划与强化学习细粒度适应相结合：上层基于 LLM 的规划器负责规划并挑选语义多样化的内容类别，下层强化学习策略则在划定的语义子空间内精准推荐个性化物品，以此缩减动作空间、提升规划效率并缓解冗余曝光。
  <br>**与 Agent 的关系**：针对交互式推荐闭环下的信息茧房与长期满意度问题，提供“LLM 高层语义规划+RL 底层推荐”的分层交互决策策略

<a id="t5"></a>
### ⚖️ 闭环因果、反事实与去偏 / Closed-Loop Causal & Counterfactual Rec（2 篇：🤖 1 + 🔗 1）

> 涵盖 Agent 反事实解释、多轮交互反馈循环中的信息茧房/马太效应治理与三方代理激励去偏。

- **[Breaking User-Centric Agency: A Tri-Party Framework for Agent-Based Recommendation](https://arxiv.org/abs/2603.10673)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-03-11` · `arXiv:2603.10673` · _USTC_
  <br>**问题与动机**：现有智能体推荐系统大多以用户智能体为中心，物品仅作为被动候选等待相关性打分，这种单边能动性加剧了曝光集中效应与冷启动、长尾物品的长期曝光不足。
  <br>**核心方法**：提出三方协同的智能体推荐框架 TriRec，显式划分用户、物品与平台三方职责：第一阶段允许物品智能体基于目标用户上下文与目录可验证属性生成克制的自我推介，缓解冷启动壁垒；第二阶段由平台掌控曝光预算，通过序列重排器综合权衡相关性、物品效用与曝光公平性输出最终列表。
  <br>**与 Agent 的关系**：属于用户—物品—平台三方协作的 Multi-Agent 推荐框架，赋予物品智能体可验证自主推介能力并协调曝光公平性。

- **[TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations](https://doi.org/10.1145/3805712.3808370)** — `🔗 Agent-Component` · `SIGIR-2026` · [`arXiv:2604.14223`](https://arxiv.org/abs/2604.14223) · _Technical University of Munich (TUM) · Polytechnic University of Bari_
  <br>**问题与动机**：传统对话式旅游推荐主要优化相关性与便利性，往往加剧热门景点过度拥挤并诱导高碳排出行选择，缺乏对可持续旅游偏好的有效引导。
  <br>**核心方法**：提出基于 Multi-Agent 的对话式可持续旅游推荐框架 TRACE，采用“编排器-工作者”模块化架构协同挖掘潜在环保偏好、构建结构化用户画像并生成兼顾相关性与低碳环保的推荐，核心通过智能体反事实解释与 LLM 澄清提问以非强制方式引导用户权衡绿色替代方案。
  <br>**与 Agent 的关系**：属于带智能体反事实解释与澄清提问的对话推荐框架，直接对应交互式推荐 Agent 的绿色偏好引导与解释反馈机制。

<a id="t6"></a>
### 📊 用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks（36 篇：🤖 34 + 🔗 2）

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

- **[HabitSim: Habit-Aware LLMs for User Simulation in Short-Video Recommendation](https://arxiv.org/abs/2612.21573)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-12-14` · `arXiv:2612.21573` · _USTC · Renmin University of China (RUC) · Kuaishou_
  <br>**问题与动机**：现有短视频推荐 LLM 用户模拟器多通过提示或词元级微调拟合单视频或单次会话响应，未在训练目标中显式建模用户跨会话消费强度的持久惯性，导致跨会话行为一致性失真。
  <br>**核心方法**：基于经济学习惯形成理论提出习惯感知模拟器 HabitSim，构建融合单次会话凹效用与跨会话习惯存量奖励的代理奖励；先经多任务去噪校准互动目标，并按用户数据量混合插值群体与个性化效用参数，再经监督微调初始化后用 GRPO 优化会话级观看时长轨迹。
  <br>**与 Agent 的关系**：属于推荐系统 LLM 用户模拟器，显式建模跨会话消费习惯与效用轨迹以仿真用户多轮交互反馈，用于评估与训练推荐策略。

- **[Experience-Driven Online Learning for Agentic Recommender Systems](https://arxiv.org/abs/2611.36008)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-11-26` · `arXiv:2611.36008` · _Griffith University · Chongqing University · University of Queensland (UQ)_
  <br>**问题与动机**：现有智能体推荐系统多依赖离线历史数据训练或标量奖励优化，在用户偏好持续演化的动态部署环境中，仅靠标量奖励代理难以忠实捕捉结构化交互反馈并实现持续在线学习。
  <br>**核心方法**：提出在线经验驱动学习框架 OEAR，将“经验”作为连接实时交互与模型演进的可复用中间表征：从智能体运行时交互轨迹中抽取可迁移经验，通过同策略经验蒸馏将其内化进智能体基座参数，并由更新后的模型在后续轮次产出新轨迹形成持续进化闭环。
  <br>**与 Agent 的关系**：面向智能体推荐系统的在线经验驱动持续学习框架，从运行时交互轨迹提炼经验并同策略蒸馏进智能体基座。

- **[SimRec: Learning to Search, Ask, and Recommend from Simulated Interaction](https://arxiv.org/abs/2611.15426)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-11-11` · `arXiv:2611.15426` · _Zhejiang University (ZJU) · Tsinghua University · Hikvision_
  <br>**问题与动机**：能检索目录、提问并修正推荐的工具集成智能体多依赖手工设计工作流，现有训练方法也仅孤立优化查询改写或重排等局部环节，缺乏对完整多轮交互策略的端到端优化。
  <br>**核心方法**：提出强化学习框架 SimRec 对工具集成推荐智能体的全交互策略进行端到端优化：由锚定当前任务需求的 User Simulator（外部 LLM 或自博弈）提供逐轮反馈，并采用融合检索质量、合法 Tool Use 与最终命中的任务对齐奖励及训练期目标注入机制，以 GRPO 优化整条轨迹。
  <br>**与 Agent 的关系**：面向工具集成推荐智能体的端到端模拟交互强化学习框架，联合优化目录检索、主动提问、合法工具调用与多轮推荐修正策略。

- **[$τ$-Rec-Books: A Disclosure-Controlled Benchmark for Requirement Elicitation in Agentic Recommender Systems](https://arxiv.org/abs/2611.04459)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-11-03` · `arXiv:2611.04459` · _Princeton University_
  <br>**问题与动机**：对话式与智能体推荐系统需在推荐前逐步探明用户需求，但现有评测难以精确控制用户需求披露时机，无法独立衡量智能体主动提问以及通过试探反馈推断隐含约束的需求探询能力。
  <br>**核心方法**：提出需求披露可控基准 $\tau$-Rec-Books，保持用户请求固定，仅改变需求披露方式（开局全披露、首条披露+追问披露、隐含需求须靠试推书目并依据接受/拒绝反馈推断）；基于大规模图书目录与规则驱动 User Simulator，直接依据目录元数据客观判定合规性而无需 LLM 裁判。
  <br>**与 Agent 的关系**：属于智能体推荐系统多轮需求探询评测基准，通过规则驱动用户模拟器与可控披露协议评估主动提问及隐含约束推理能力。

- **[SimInter: Evidence-Grounded User Simulation with Interview-Based Profile Enrichment for Conversational Recommender Systems](https://arxiv.org/abs/2610.18308)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-10-13` · `arXiv:2610.18308` · _University of Tehran · Institute for Research in Fundamental Sciences_
  <br>**问题与动机**：现有基于 LLM 的对话推荐用户模拟器多依赖显式评分与人口统计学等静态画像，仅能反映浅层偏好，往往遗漏决策风格、细粒度属性偏好与领域专业度等隐式行为特征。
  <br>**核心方法**：提出基于访谈增强与证据校验的用户模拟流水线 SimInter：由两个 LLM 智能体基于用户的统计画像与历史对话证据开展合成访谈，主动挖掘隐式行为属性；在将访谈结论写入画像前，引入专门的审计智能体在轮次粒度上核查并拦截潜在的捏造信息与刻板印象，确保增强后的画像有据可依。
  <br>**与 Agent 的关系**：构建带轮次证据审计的多智能体访谈用户模拟器，挖掘隐式行为偏好以生成有据可依的对话推荐仿真画像。

- **[RealWorldShop: Benchmarking and Improving Conversational Shopping Agents in Real-World E-commerce](https://arxiv.org/abs/2609.38974)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-09-30` · `arXiv:2609.38974`
  <br>**问题与动机**：真实电商导购要求助手在完整会话中持续支持约束修改与多目标协同，而现有评测基准多聚焦单步执行或最终结果，忽视了用户决策动态演进的评估，且现有系统在多意图与模糊需求下易出现状态跟踪失灵与脱离目录的幻觉。
  <br>**核心方法**：构建导购评测基准 REALWORLDSHOP，依托大规模真实商品目录设计结构化购物片段，并配备画像驱动、动作受控的用户模拟器开展角色扮演评测；针对暴露出的状态追踪短板，进一步提出可执行会话控制框架 REALSHOP_AGENT，集成显式状态管理、导购流程控制、目录锚定检索与运行时安全护栏以提升多轮收敛准确性。
  <br>**与 Agent 的关系**：提出真实电商多轮导购智能体及配套评测基准，涵盖画像驱动用户模拟、显式状态管理与目录锚定检索护栏。

- **[RecToolBench: Benchmarking Recommendation-Specific Tool Orchestration under Fuzzy User Intent](https://arxiv.org/abs/2609.30717)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-09-25` · `arXiv:2609.30717`
  <br>**问题与动机**：现有工具增强型推荐智能体基准大多假设用户意图明确、工具环境高度简化且以孤立函数调用为主，未能考察真实场景下智能体面对模糊指令时进行多工具复杂编排的能力。
  <br>**核心方法**：提出基于模型上下文协议（MCP）的评测基准 RecToolBench，涵盖多领域 MCP 服务与工具，囊括单工具、并行调用、串行链及混合编排任务；论文设计“合成—模糊化—评判”流水线自动构造可执行的模糊意图任务，并结合基于规则的执行校验与基于细则的 LLM 评分体系，全面评估智能体在参数语义接地与多步证据整合上的轨迹表现。
  <br>**与 Agent 的关系**：提出基于 MCP 的推荐智能体工具编排评测基准，系统评估智能体在模糊用户意图下的多工具参数接地与编排。

- **[PersonaMem-v3: Toward Omni-Platform Personal Intelligence for Holistic User Understanding, Recommendation, and Agentic Tasks](https://arxiv.org/abs/2608.21381)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-07-16` · `arXiv:2608.21381` · _University of Pennsylvania · MIT_
  <br>**问题与动机**：现有个性化 AI 多局限于单一应用内，缺乏评测智能体如何跨平台构建完整用户理解、支持可控推荐、主动服务并避免过度或不当个性化的综合评估基准。
  <br>**核心方法**：构建全域个人智能基准 PersonaMem-v3，基于真实隐式交互信号生成跨社交媒体、对话机器人、日程与 AI 伴侣的时序数字世界，结合心理学与社会语言学理论，综合评测智能体的跨平台推理、推荐重排、自然语言引导及克制个性化能力。
  <br>**与 Agent 的关系**：构建跨平台时序数字世界智能体评测基准，专门评估个人智能体在跨应用用户理解、推荐重排与克制个性化上的能力

- **[Beyond expert users: agents should help users construct preferences, not just elicit them](https://arxiv.org/abs/2606.30863)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-06-29` · `arXiv:2606.30863`
  <br>**问题与动机**：现有对话智能体默认用户已具备清晰完备的偏好，遇到欠明确需求时只会不断追问；但现实用户往往缺乏领域知识，无法直接回答自己尚不了解的属性偏好。
  <br>**核心方法**：借鉴信息经济学中的“搜寻-体验-信任”框架提出用户偏好构建模型 CoPref，刻画用户如何随智能体的解释与示例逐步习得领域知识并形成偏好；进而设计交互式推荐基准 CoShop，以智能体能否通过多轮对话有效拓展用户认知来作为核心评测机制。
  <br>**与 Agent 的关系**：提出非专家用户偏好构建模型与 CoShop 交互基准，评测对话推荐智能体通过多轮解释引导用户形成偏好的能力

- **[Towards Fast Domain Adaptation and Fine-Grained User Simulation for Evaluating Conversational Recommender Systems](https://arxiv.org/abs/2606.22803)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-06-22` · `arXiv:2606.22803` · _Renmin University of China (RUC) · Huawei_
  <br>**问题与动机**：在对话推荐系统评估中，现有基于 LLM 的 `User Simulator` 依赖固定提示与预定义动作空间，难以迁移至新领域，且无法精准刻画动态偏好与语言风格，难以充分检验系统基础能力与鲁棒性。
  <br>**核心方法**：提出自适应用户模拟与评估框架 AdaptSim：先利用自动提示生成与开放动作机制降低配置成本并实现跨领域适配，再通过“先思考后回复”的受控文本生成细粒度调控语言风格；评测阶段则引入基于广度优先搜索的轮次级成对比较框架，对对话推荐能力开展全面评估。
  <br>**与 Agent 的关系**：属于推荐 Agent 用户模拟与评测框架，构建跨领域自适应的 LLM 用户模拟器及轮次级成对评估方法。

- **[VirtualMLE: A Virtual ML Engineer that Optimizes Sequential Recommenders](https://arxiv.org/abs/2606.03221)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-06-02` · `arXiv:2606.03221` · _Tsinghua University · BUPT_
  <br>**问题与动机**：在序列推荐任务中，将模型迁移调优至新数据集仍高度依赖资深工程师的手动试错，缺乏能够自动化执行并跨数据集复用调优经验的高效范式。
  <br>**核心方法**：提出基于 LLM 的虚拟机器学习工程师框架 VirtualMLE，将序列推荐调优组织为“执行—反思—记忆更新”的闭环流程；每次实验后由智能体分析观测结果，将提炼出的启发式反馈存入分层记忆系统，并跨数据集迁移认知摘要以加速新场景的寻优过程。
  <br>**与 Agent 的关系**：属于离线自进化推荐算法工程师 Agent，通过执行—反思—分层记忆闭环自主调优序列推荐并跨数据集复用经验。

- **[RecRM-Bench: Benchmarking Multidimensional Reward Modeling for Agentic Recommender Systems](https://arxiv.org/abs/2605.11874)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-05-12` · `arXiv:2605.11874` · _Fudan University · Meituan · Nankai University (+2)_
  <br>**问题与动机**：基于强化学习的推荐智能体训练多依赖单一维度的结果型奖励，仅关注最终用户交互而忽视指令遵循、复杂意图理解等关键中间能力，且领域内缺乏多维奖励建模的统一评测基准。
  <br>**核心方法**：构建了包含百万级结构化样本的评测基准 RecRM-Bench，围绕指令遵循、事实一致性、查询—物品相关性与细粒度用户行为预测四个核心维度支撑多维奖励评估与训练；同时提出多维奖励模型的系统化构建框架与混合奖励函数设计，以兼顾语法合规、意图落地与偏好建模。
  <br>**与 Agent 的关系**：属于 Agentic 推荐系统的多维奖励建模评测基准与训练框架，评估并支撑推荐智能体 RL 的指令遵循与事实一致性。

- **[RecoAtlas: A Benchmark and RL Environment for LLM Recommendation Agents Optimizing Set-Level Utility](https://arxiv.org/abs/2605.18805)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-05-11` · `arXiv:2605.18805` · _Criteo_
  <br>**问题与动机**：现有推荐智能体评测多聚焦小规模候选重排或只检验推荐理由的语义通顺度，缺乏依托真实用户行为数据来评估与训练“集合级效用”的基准与强化学习环境。
  <br>**核心方法**：构建购物智能体基准与强化学习环境 RecoAtlas，提供涵盖商品检索、互补性与多样性计算的交互式工具集，要求智能体调用工具生成结构化推荐报告；该环境依据真实行为参考集支持精确恢复度评测，并训练组合级奖励模型为策略优化提供强化学习反馈。
  <br>**与 Agent 的关系**：构建面向 LLM 推荐智能体的工具交互基准与强化学习环境，评测并训练智能体调用检索与多样性工具优化集合级效用

- **[Prompt Optimization for User Simulation in Conversational Recommender Systems: A Multi-Objective Framework](https://arxiv.org/abs/2607.00010)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-05-08` · `arXiv:2607.00010` · _Monash University_
  <br>**问题与动机**：对话推荐面临人工评测昂贵与交互数据稀缺的双重瓶颈，而现有 LLM User Simulator 存在正向偏置、数据泄漏与行为多样性不足等缺陷，且高度依赖脆弱的人工提示工程。
  <br>**核心方法**：提出面向对话推荐 User Simulator 的多目标自动提示优化框架，将消除正向偏置、防止数据泄漏与增强交互行为多样性纳入统一优化目标，自动迭代生成并筛选能与人类真实交互模式高度对齐的仿真提示词，以产出更可靠的合成训练与评测交互数据。
  <br>**与 Agent 的关系**：提出面向对话推荐 LLM User Simulator 的多目标提示词自动优化框架，专门消除模拟器正向偏置、数据泄漏与行为单一问题

- **[Decision-aware User Simulation Agent for Evaluating Conversational Recommender Systems](https://arxiv.org/abs/2605.05250)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-05-05` · `arXiv:2605.05250`
  <br>**问题与动机**：现有用于评估对话推荐的 LLM User Simulator 缺乏对人类内部决策过程的显式建模，表现出过强的信息处理能力与虚高接受率，极少体现真实消费中的犹豫与延迟决策。
  <br>**核心方法**：提出决策感知的仿真框架 Hesitator，借鉴心理经济学中的选择过载理论引入模块化决策组件，将基于效用的候选筛选与受信息过载影响的最终承诺决策解耦，从而在候选过多或条件复杂时自然复现真实消费者的犹豫、推迟购买等行为特征。
  <br>**与 Agent 的关系**：构建融合选择过载理论的决策感知 User Simulation Agent，在对话推荐评测中真实复现消费者的犹豫与延迟购买行为

- **[User Simulator-Guided Multi-Turn Preference Optimization for Reasoning LLM-based Conversational Recommendation](https://arxiv.org/abs/2604.03671)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-04-04` · `arXiv:2604.03671` · _HUST_
  <br>**问题与动机**：单轮推荐范式难以捕捉复杂用户偏好，而引入 LLM User Simulator 开展多轮交互优化时，模拟器因缺失真实偏好标签产生的反馈偏差会在多轮累积，破坏策略泛化。
  <br>**核心方法**：提出 User Simulator 引导的多轮偏好优化框架 SMTPO：先通过多任务监督微调（SFT）提升模拟器生成反馈与真实偏好的对齐度；再让推理型 LLM 推荐器经 SFT 掌握基础偏好推理模式，随后结合细粒度奖励设计开展多轮强化学习以对抗含噪反馈偏差。
  <br>**与 Agent 的关系**：通过多任务 SFT 专门对齐并校准 LLM User Simulator 反馈偏差，进而引导推理推荐模型开展多轮强化学习交互优化

- **[Shopping Companion: Benchmarking and Training LLM Agents for Long-Horizon Preference-Grounded E-Commerce Tasks](https://arxiv.org/abs/2603.14864)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-03-16` · `arXiv:2603.14864`
  <br>**问题与动机**：电商购物智能体需在长程对话中持续追踪用户偏好，但现有研究既缺乏跨会话长程偏好评测基准，也因缺少过程监督而易出现偏好幻觉导致的级联错误及商品属性核验不足。
  <br>**核心方法**：一方面构建依托百万级真实商品池的 Shopping Companion Bench，涵盖两类需要跨会话偏好记忆的长程购物任务；另一方面设计免人工标注的逐工具调用奖励机制，对智能体每一步工具调用提供细粒度过程监督，从而缓解长程决策中的奖励稀疏与偏差累积问题。
  <br>**与 Agent 的关系**：属于电商购物 Agent 基准与过程监督训练框架，评测跨会话长程偏好记忆并对每步工具调用提供细粒度奖励。

- **[PIRA-Bench: A Transition from Reactive GUI Agents to GUI-based Proactive Intent Recommendation Agents](https://arxiv.org/abs/2603.08013)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-03-09` · `arXiv:2603.08013` · _Nankai University · Huawei_
  <br>**问题与动机**：现有图形界面智能体普遍处于依赖显式指令的被动响应范式，难以从包含噪声浏览、冗余操作与多线程任务切换的长程连续屏幕视觉轨迹中，主动感知并推荐用户潜在意图。
  <br>**核心方法**：构建面向主动意图推荐的评测基准 PIRA-Bench，利用含多任务交织意图与噪声片段的弱监督连续视觉轨迹及多样用户画像评估 `MLLM`；同时提出具备记忆感知与状态追踪能力的基线框架 PIRF，辅助模型在动态界面中并行管理多条任务线索、过滤误导性视觉信息并触发适时推荐。
  <br>**与 Agent 的关系**：属于面向 GUI 主动意图推荐 Agent 的评测基准与基线框架，评估并支撑智能体从长程带噪屏幕轨迹中主动发起推荐。

- **[ConvApparel: A Benchmark Dataset and Validation Framework for User Simulators in Conversational Recommenders](https://arxiv.org/abs/2602.16938)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-02-18` · `arXiv:2602.16938`
  <br>**问题与动机**：基于 LLM 的 User Simulator 常存在“真实性鸿沟”，使在模拟环境中调优的对话推荐系统一旦面对真实用户便可能失效，且现有研究缺乏针对模拟器泛化能力的系统性验证框架。
  <br>**核心方法**：构建含第一人称满意度标注的对话基准数据集 ConvApparel，通过“好/差”双推荐器交互协议采集多样体验以支持反事实检验；并提出融合统计对齐、拟人度评分与反事实测试的验证框架，系统评估 User Simulator 对未见推荐行为的适应真实性。
  <br>**与 Agent 的关系**：属于对话推荐 LLM User Simulator 的验证基准与反事实评估框架，用于审计用户模拟器对未见行为的适配真实性。

- **[PersonaAct: Simulating Short-Video Users with Personalized Agents for Counterfactual Filter Bubble Auditing](https://arxiv.org/abs/2601.22547)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-01-30` · `arXiv:2601.22547` · _Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：开展真实用户研究以审计短视频平台的过滤气泡不仅成本高昂且涉及隐私风险，而现有用户模拟器仅依赖文本信号且缺乏深层个性化，无法逼真复现用户在短视频流中的交互行为。
  <br>**核心方法**：提出面向反事实过滤气泡审计的多模态个性化用户模拟框架 PersonaAct：通过融合行为分析与结构化访谈的自动化流程合成可解释用户画像，再基于真实多模态观测轨迹利用有监督微调与强化学习训练画像条件智能体，最后将其部署于平台以从内容多样性与气泡逃逸潜力两维度审计过滤气泡的广度与深度。
  <br>**与 Agent 的关系**：属于面向过滤气泡审计的个性化多模态用户模拟器 Agent 框架，通过画像合成与 SFT+RL 训练复现短视频用户交互轨迹。

- **[RPCBench: A Benchmark for Proactive Premise Critique in LLM-based Recommendation](https://openreview.net/forum?id=FlVspU2igD)** — ⭐ **2.67** (`2;3;3`) · `🔗 Agent-Component` · `ICLR-2027 (Under Review)` · [`arXiv:2609.00918`](https://arxiv.org/abs/2609.00918)
  <br>**问题与动机**：现有 LLM 推荐评测多聚焦排序、生成或偏好满足，而既有错误检测基准又缺乏推荐场景的上下文与候选证据支撑，难以检验交互式推荐助手识别并处理有缺陷用户请求的能力。
  <br>**核心方法**：构建面向上下文证据的推荐前提批判评测基准 RPCBench，覆盖五个推荐领域及十类前提错误，每条样本配对可见推荐上下文与受损查询；并设计细粒度评测框架，从主动检测、错误定位、检后处理策略与证据忠实度四个维度综合评估模型能力。
  <br>**与 Agent 的关系**：面向交互式推荐助手的主动前提批判评测基准，评估其面对有缺陷用户请求时的错误检测、定位与处理策略。

- **[Do Generative Recommenders Deepen the Information Cocoon? A Closed-Loop Simulation with LLM-powered User Simulators](https://arxiv.org/abs/2606.17707)** — `🔗 Agent-Component` · `arXiv-2026` · 🏛️ `2026-06-16` · `arXiv:2606.17707` · _Shandong University · Renmin University of China (RUC)_
  <br>**问题与动机**：生成式推荐以 `Semantic ID` 序列替代原子物品 ID 后，推荐与用户交互的持续反馈循环是否会加剧信息茧房尚不明确，且现有曝光级指标无法刻画生成码本空间内部的集中化效应。
  <br>**核心方法**：提出闭环仿真框架 RecLoop，利用 LLM 驱动的 `User Simulator` 与推荐模型开展多轮交互反馈模拟；在传统曝光多样性指标之外，设计模型级的“码空间结构茧房”指标度量生成 `Semantic ID` 空间的集中度，并从分词策略与模型规模维度剖析茧房成因。
  <br>**与 Agent 的关系**：研究多轮交互闭环下的信息茧房演化，利用 LLM 用户模拟器构建 RecLoop 闭环仿真并度量生成式码本茧房效应。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全 / Self-Evolving, Agentic Web & Safety（40 篇：🤖 37 + 🔗 3）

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

- **[Open-Ended Autonomous Model Research for Recommendation Systems](https://arxiv.org/abs/2612.16576)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-12-10` · `arXiv:2612.16576`
  <br>**问题与动机**：现有科研智能体多依赖单一标量指标驱动模型探索，但在训练代价高昂的推荐系统场景中，标量分数容易将核心创新设想、工程实现、训练配置与评测噪声混为一谈，从而误导后续搜索方向。
  <br>**核心方法**：提出三层假设驱动的自主推荐模型研究系统 RECTHRY：将探索空间分层组织为性能瓶颈假设、具体干预构想与可执行代码配置候选，并以批量并行闭环运行——每轮通过显式建模算子生成协同候选批次并并行评测，将结果作为证据回溯更新假设；同时借助共享谱系图记录跨层演化脉络，支撑跨轮推理与人工干预引导。
  <br>**与 Agent 的关系**：属于面向推荐模型研发的开放式自主科研 Agent，通过三层假设—干预—代码闭环并行实验与谱系图追踪实现模型自演进。

- **[EvoUSR: Self-Evolving Expert Teachers for Low-Resource User Simulation in Recommender Systems](https://arxiv.org/abs/2612.13269)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-12-08` · `arXiv:2612.13269`
  <br>**问题与动机**：推荐系统上线前常用 User Simulator 评估策略改动，但真实选择标注稀缺导致轻量模拟器监督不足，而直接用通用 LLM 打标会引入行为偏差，逐条校验真值又消耗大量标注成本。
  <br>**核心方法**：提出自我演化的专家教师框架 EvoUSR，将有限的真实反馈转化为冻结教师 LLM 可复用的决策规则：模型结合完整预测上下文重写整套规则，并通过执行验证统计修复与新引入的错误数来筛选优质规则，随后利用该专家教师在海量无标注场景生成的伪标签训练轻量级学生模拟器。
  <br>**与 Agent 的关系**：构建面向推荐策略评测的自我演化 LLM 用户模拟器，通过规则重写与执行验证提升低资源仿真准确度。

- **[ANTIDOTE: A Defense Harness for Retrieval Diversification and Evidence Consolidation in Agentic Recommender Systems](https://arxiv.org/abs/2611.40294)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-11-30` · `arXiv:2611.40294` · _Fudan University_
  <br>**问题与动机**：依赖外部工具执行“检索—重排”的智能体推荐系统面临双重风险：检索阶段多样性不足限制品牌与特征覆盖，重排阶段则易受外部注入的无属性纯主观评论文本操控排序。
  <br>**核心方法**：先构建智能体推荐基准 ARSBench 以系统剖析上述两类失效模式，再提出防御框架 Antidote：在检索阶段通过 Forage 模块主动探测局部欠曝光特征以拓宽候选多样性，在重排阶段利用 Sieve 模块整合并核验绑定具体属性的证据陈述，从而抑制主观文本体量放大带来的排序操控。
  <br>**与 Agent 的关系**：面向调用外部检索工具的智能体推荐系统构建评测基准 ARSBench 与防御框架，解决召回多样性不足与评论注入操控问题。

- **[GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of Adversarial Promotions in LLM-Based Recommendation](https://arxiv.org/abs/2611.22274)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-11-17` · `arXiv:2611.22274` · _UNSW Sydney · Monash University · Macquarie University (+1)_
  <br>**问题与动机**：在以文本为核心媒介的 LLM 推荐系统中，面向商业推广的对抗性操纵更易得手且隐蔽性强，而现有的 LLM 检测器多以静态、单次且缺乏解释的黑盒方式运行，难以应对持续演变的攻击手法。
  <br>**核心方法**：提出记忆增强的智能体检测框架 GuardAgent，针对 LLM 推荐中的恶意推广攻击构建“感知—行动—反思—记忆”闭环：智能体在动态识别异常信号并执行检测后，通过反思提炼攻击规律并写入长期记忆以实现自我演化，从而自适应识别未知威胁模式并同步输出可解释的推理路径与判定结果。
  <br>**与 Agent 的关系**：构建面向 LLM 推荐对抗推广检测的记忆增强智能体，通过感知、反思与长期记忆演化实现自适应安全防御。

- **[Reflection Is Not Always Worth It: Budgeted Reflection Allocation for Recommendation Agents](https://arxiv.org/abs/2611.19847)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-11-15` · `arXiv:2611.19847` · _University of British Columbia · Hong Kong Polytechnic University (PolyU) · HKUST (+3)_
  <br>**问题与动机**：推荐智能体频繁调用 LLM 进行反思会带来高昂计算成本，但若无差别削减反思预算，则可能损害偏好稀疏、长尾或代表性不足用户的个性化效果与物品公平曝光。
  <br>**核心方法**：提出成本感知的预算反射分配层 BRAVE，在不引入额外用户隐私数据且保留全库召回与推理重排的前提下，仅依据任务侧排序证据动态分配训练期反思预算（避免依赖敏感属性），并结合分群审计与保守/兜底覆盖设计保障稀疏或长尾用户群体的鲁棒性与公平曝光。
  <br>**与 Agent 的关系**：面向推荐智能体的预算感知反思分配机制，依据排序证据动态调控训练期 LLM 反思预算以兼顾效率与长尾公平性。

- **[Toward User-Centered Agentic Recommendation: When Does Platform Competition Benefit Users?](https://arxiv.org/abs/2611.04203)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-11-03` · `arXiv:2611.04203` · _Tsinghua University · Tencent_
  <br>**问题与动机**：传统推荐系统局限于单平台目录内分发，用户难以触达跨平台高价值资源；即便引入多平台竞争，平台在商品描述上的策略性夸大与用户有限的核验能力也会抵消资源扩展带来的福利增益。
  <br>**核心方法**：提出以用户为中心的智能体推荐范式，将用户智能体与多个竞争平台智能体的交互建模为重复博弈：平台在不改变物品真实价值的前提下策略性修改描述，用户智能体仅依据已消费物品的反馈评估平台可信度，进而理论刻画使竞争增进用户长期福利的资源与上报条件。
  <br>**与 Agent 的关系**：构建用户侧 Agent 与多竞争平台 Agent 的重复博弈交互模型，属于以用户为中心的 Agentic Web 推荐范式研究

- **[EvoRec: A Unified Self-Evolving Agentic Recommender with Dynamic Reflection Trees](https://arxiv.org/abs/2611.01977)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-11-01` · `arXiv:2611.01977` · _Kuaishou_
  <br>**问题与动机**：传统级联推荐流水线结构固定，难以适应动态变化的用户需求；而现有智能体推荐虽引入推理与工具调用，却普遍缺乏端到端决策控制以及针对推荐失误的系统性归因反思机制。
  <br>**核心方法**：提出自演化智能体框架 EvoRec：Need Agent 融合多级记忆推断用户需求，Planning Agent 动态分配行为延续与需求满足的检索预算并调控重排权重，执行器记录决策轨迹后由动态反思树定位失误并回放验证修复方案，最终将有效修正沉淀为可复用的跨用户策略，实现免参数更新的持续进化。
  <br>**与 Agent 的关系**：构建包含需求与规划双智能体及动态反思树的自演化推荐 Agent，实现端到端检索调控与跨用户策略复用

- **[Federated Recommender Agents](https://arxiv.org/abs/2610.39289)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-10-29` · `arXiv:2610.39289` · _Pohang University of Science and Technology · Sungkyunkwan University_
  <br>**问题与动机**：基于 LLM 的推荐智能体依赖用户推理与记忆实现个性化，但集中访问隐私信息存在泄露风险，而隔离运行又无法借鉴他人经验；如何在不更新参数与不暴露原始历史的前提下，解决“相似情境对应不同选择”的跨端推理筛选难题成为关键瓶颈。
  <br>**核心方法**：提出免参数微调的联邦智能体框架 FedRecAgent，将本地经验编码为“条件—转移—推理（C-T-R）”单元并按条件与状态转移层级聚合，合并相似解释并区分不同抉择的推理逻辑；各客户端同时维护语义记忆与决策记忆，用于表征偏好与条件选择倾向，从而精准检索并筛选适用的外部推理辅助本地推荐。
  <br>**与 Agent 的关系**：提出免微调的联邦推荐智能体框架，依托语义与决策双记忆及自然语言推理单元实现跨端隐私协同经验共享。

- **[AutoRSE: Evaluating LLM Agents as Recommendation Engineers for Self-Evolving Recommender Systems](https://arxiv.org/abs/2610.37228)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-10-27` · `arXiv:2610.37228` · _USTC · National University of Singapore (NUS)_
  <br>**问题与动机**：尽管基于 LLM 的推荐工程智能体已能自主改进推荐代码，但学界缺乏统一的标准化评测框架与轨迹级剖析，尚不清楚其能力边界及收益究竟源于算法创新还是工程调优。
  <br>**核心方法**：构建覆盖六类典型工业级推荐任务的标准化评测框架 AutoRSE，跨多款前沿 LLM 与智能体执行框架开展轨迹级实证诊断，将修改行为拆解为超参调优、训练策略、模型集成与算法创新等维度，并进一步设计结合前沿研究或专家先验的“想法注入”对照实验以剖析创新瓶颈。
  <br>**与 Agent 的关系**：构建自主推荐算法工程 Agent（RSE-Agents）的标准化评测框架与轨迹剖析基准，诊断代码演化能力边界

- **[TGR-EvoDAG: A DAG-based Multi-Agent Code Evolution Framework for Generative Recommendation on Tencent](https://arxiv.org/abs/2610.32326)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-10-23` · `arXiv:2610.32326` · _Hong Kong Polytechnic University (PolyU) · Tencent · McGill University_
  <br>**问题与动机**：将自动化代码演化用于码本分词、预训练与对齐级联的生成式推荐时，现有方法往往忽视各阶段悬殊的重训算力开销，且易因短视评估误杀需经下游适配才生效的上游改动。
  <br>**核心方法**：提出多智能体代码演化框架 TGR-EvoDAG，将代码演化建模为有向无环图（DAG）以并行维护多分支并融合互补改动；同时引入阶段感知的成本规划器统筹 GPU 时长预算，并通过主动下游协同适配机制在评估上游创新时联调下游模块，从而跨过短期回撤发掘跨阶段收益。
  <br>**与 Agent 的关系**：属于离线自进化推荐算法工程 Multi-Agent 系统，通过 DAG 多分支代码演化与成本规划协同优化生成式推荐流水线

- **[Personal-Agent Mediated Recommendation with Cross-Platform User History](https://arxiv.org/abs/2610.07588)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-10-06` · `arXiv:2610.07588` · _UC San Diego (UCSD) · Meta_
  <br>**问题与动机**：当个人智能体利用跨平台历史代用户调整平台推荐排序时，平台原始排序往往编码了智能体不可见的群体强信号，导致介导过程极易出现“盲目覆盖平台结果”的有害改写，亟需平衡挽救与误伤。
  <br>**核心方法**：形式化个人智能体介导推荐任务并构建含代理环境与真实跨平台评测的基准 MediateRec；训练侧提出个人归因介导优化（PAMO），通过反事实掩蔽跨平台历史量化个人支撑度，在保证平台相对价值下界的前提下对排位感知的优势质量进行一阶重分配。
  <br>**与 Agent 的关系**：形式化个人代理 Agent 介导推荐并构建基准 MediateRec，解决个人 Agent 依据跨平台历史改写平台排序的有害覆盖问题

- **[VirusCascade: Hijacking Collaborative Reflection in LLM-Powered Recommender Agents](https://arxiv.org/abs/2609.38270)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-09-29` · `arXiv:2609.38270` · _Nanyang Technological University (NTU)_
  <br>**问题与动机**：LLM 智能体推荐借助协同反思动态更新语义记忆，但注入单个智能体的对抗证据会被合理化写入记忆并在多智能体交互中级联放大；传统针对静态流水线的投毒攻击无法利用该循环放大通路。
  <br>**核心方法**：先通过受控漏洞分析揭示协同反思劫持背后的“反思持久性”与“跨智能体传播”两大可利用特性，进而提出黑盒定向推广攻击框架 VirusCascade，联合优化语义攻击面与结构攻击面，诱导目标智能体将恶意物品合理化为广泛偏好叙事并沿交互网络高效扩散。
  <br>**与 Agent 的关系**：针对具备协同反思与记忆演化的 LLM 推荐 Agent 系统，揭示跨智能体传播漏洞并提出黑盒级联投毒攻击框架

- **[Auto-RecSys: Harnessing Autonomous Research Agents for Industry-Scale Recommender System](https://arxiv.org/abs/2609.10922)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-09-10` · `arXiv:2609.10922` · _UIUC_
  <br>**问题与动机**：将自主科研智能体落地到工业级大规模推荐模型时面临两大壁垒：单次训练耗时数天导致串行试错极慢，以及复杂配置、脆弱依赖与多日 GPU 任务对高可靠容错执行的要求。
  <br>**核心方法**：构建面向长周期工业实验的自主科研系统 Auto-RecSys，采用跨服务器分布式异步执行、持久化跨会话记忆及“自然语言技能引导推理+确定性脚本保障运维”的认知-过程分离架构；并设计执行与想法双闭环演化机制，通过沉淀排障剧本与反馈迭代实验假设。
  <br>**与 Agent 的关系**：构建面向工业级推荐系统的自主科研 Agent，具备跨会话持久化记忆、异步实验执行与双闭环迭代演化能力

- **[Delegation Asymmetry in Agentic Recommender Systems: Measuring Two-Sided Receptivity in Online Dating](https://arxiv.org/abs/2608.18058)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-08-18` · `arXiv:2608.18058` · _University of Notre Dame_
  <br>**问题与动机**：在线约会等双边匹配平台正兴起由自主 LLM 智能体代用户开启对话的模式，但现有设计普遍忽视了一个核心前提：用户对于“派己方智能体发言”与“接收他人智能体搭讪”的心理接受度并不对等。
  <br>**核心方法**：这项实证与计量研究基于大规模平台用户调研数据，构建了融合等级反应模型与潜变量回归的智能体接受度测量框架，将发送意愿与接收意愿解耦为独立潜构念以量化双向“委托不对称性”；同时通过构造随机配对、互惠准入要求及基于接收意愿路由的多种设计反事实模拟，为智能体匹配系统的披露机制与双边撮合策略提供决策依据。
  <br>**与 Agent 的关系**：对双边匹配平台中代用户沟通的个人代理智能体委托不对称性开展实证测量与反事实路由仿真，指导系统设计。

- **[RecHarness: A Bandit-Routed Agentic Harness for Self-Evolving Recommender Systems](https://arxiv.org/abs/2607.29241)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-07-31` · `arXiv:2607.29241` · _Georgia Institute of Technology · Kuaishou_
  <br>**问题与动机**：使用 LLM 智能体自动迭代推荐模型时，若同时由 LLM 自主决定修改方向并构造具体实验假设，在有限试错预算下极易因盲目发散导致优化轨迹不稳定、算力利用率低。
  <br>**核心方法**：提出老虎机路由的智能体优化框架 RecHarness，将搜索过程解耦为两层：上层多臂老虎机路由器依据历史验证反馈选择下一轮改动方向，下层 LLM 仅在选定方向内提出具体假设并生成可执行代码改动；同时引入 jump-basin 机制在局部优化停滞时触发结构级跳跃探索。
  <br>**与 Agent 的关系**：属于离线自进化推荐工程 Agent 框架，通过上层老虎机方向路由与下层 LLM 假设及代码改动实现模型自动迭代

- **[The User Asks, Platforms Compete: How Agentic Recommendation Markets Take Shape](https://arxiv.org/abs/2607.25253)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-07-28` · `arXiv:2607.25253` · _Tsinghua University · Tencent_
  <br>**问题与动机**：在用户通过 LLM 智能体先行表达需求、多平台竞争展示的新型市场格局下，候选准入范围扩大虽增加了相关物品曝光机会，却会诱发平台策略性夸大解释与用户注意力稀缺的新矛盾。
  <br>**核心方法**：构建跨三类商品领域的受控 LLM 智能体推荐市场仿真环境，系统模拟用户智能体的需求提问、平台竞价解释生成、跨平台重排与消费决策流程，并重点考察引入“平台历史披露行为—用户后续反馈”跨轮归因问责机制后对准入、注意力分配与用户效用的调控规律。
  <br>**与 Agent 的关系**：构建多平台竞争的 Agentic 推荐市场仿真沙盒，模拟用户 Agent 与多平台 Agent 的交互博弈及跨轮归因问责演化规律

- **[Position: Recommender Systems Should Move Beyond Platform-Centric Ranking toward Personal Agent-Mediated Recommendation](https://arxiv.org/abs/2609.11942)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-07-21` · `arXiv:2609.11942` · _University of North Carolina at Charlotte · Tsinghua University · BUPT (+2)_
  <br>**问题与动机**：传统推荐被窄化为平台侧的物品排序问题，掩盖了平台对候选准入、证据边界与解释口径的垄断控制；未来推荐的深层瓶颈不仅在于偏好建模，更在于由谁掌控证据获取与披露的主导权。
  <br>**核心方法**：作为立场论文，系统界定个人智能体介导推荐（PAMR）新范式，主张将控制中心从平台排序迁移至用户侧个人智能体的跨源证据发现、过滤与披露治理；论文明确了范式边界准则与核心介导决策，并提出围绕效用、可追溯性、曝光与成本的介导中心评测框架。
  <br>**与 Agent 的关系**：提出并系统界定个人代理 Agent 介导推荐（PAMR）新范式的立场论文，确立以用户侧 Agent 跨源取证治理为核心的评测框架

- **[SR-Agent: An Experience-Driven Agentic Framework for Post-Ranking Strategy Refinement in E-Commerce Recommendation](https://arxiv.org/abs/2607.17719)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-07-20` · `arXiv:2607.17719` · _Kuaishou_
  <br>**问题与动机**：工业电商中的后排策略（调控多样性与曝光等）随线上环境演变易逐步老化，传统人工巡检归因与更新周期长、成本高，而现有模拟智能体也未能打通自动化策略精炼的完整线上闭环。
  <br>**核心方法**：提出工业级经验驱动后排策略精炼框架 SR-Agent，通过三模块形成闭环：UserSim 智能体模拟巡检以暴露用户感知坏例，Analysis 智能体将高频坏例提炼为结构化诊断报告，受限策略精炼框架将诊断映射为带边界约束的动作，并经四阶段奖励门控与可逆回滚机制安全上线。
  <br>**与 Agent 的关系**：面向工业电商构建经验驱动的后排策略自演化 Multi-Agent 闭环系统，集成 UserSim 巡检、归因诊断与带门控策略精炼

- **[AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems](https://arxiv.org/abs/2606.26859)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-06-25` · `arXiv:2606.26859`
  <br>**问题与动机**：工业推荐算法迭代仍受制于人工工程师瓶颈——从提出假设、修改生产代码、线上灰度到 A/B 归因均依赖人力，导致创新速度仅随研发人数线性增长，难以借助算力与历史实验知识实现复利演进。
  <br>**核心方法**：提出生产级闭环多智能体引擎 AgentX：Brainstorm Agent 综合历史实验与外部研究产出可执行提案；Developing Agent 基于代码库生成带多维校验的生产代码；Evaluation Agent 执行带护栏熔断的线上 A/B 实验并沉淀知识；SGPO 层则将轨迹提炼为语义梯度以持续进化智能体自身。
  <br>**与 Agent 的关系**：构建工业级推荐算法自迭代 Multi-Agent 引擎 AgentX，打通假设生成、生产代码修改、护栏 A/B 评测与语义梯度自进化闭环

- **[NOVA: A Verification-Aware Agent Harness for Architecture Evolution in Industrial Recommender Systems](https://arxiv.org/abs/2606.27243)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-06-25` · `arXiv:2606.27243`
  <br>**问题与动机**：工业推荐架构演进受制于严格的接口与资源约束，AutoML 局限于预定义搜索空间，而通用代码智能体只检可运行性、忽略推荐语义契约，导致大量无效修改重复试错。
  <br>**核心方法**：提出验证感知的智能体框架 NOVA，将生产架构演化组织为固定评估预算下的多轮搜索：每轮在部署约束下生成候选、过滤语义违规项并排序进行本地测试与离线评估，同时借助轨迹记忆将语义诊断与指标变化提炼为改进方向与禁忌模式，指导后续搜索。
  <br>**与 Agent 的关系**：构建验证感知的离线推荐架构自进化工程师 Agent，结合语义契约校验与轨迹记忆在部署约束下自动搜索迭代生产模型架构

- **[EvoRec: Self Evolving Agentic Recommender Systems](https://arxiv.org/abs/2606.28368)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-06-15` · `arXiv:2606.28368` · _Alibaba Group_
  <br>**问题与动机**：现代推荐系统优化高度依赖人工试错，而现有基于 LLM 的自动化方案仅充当代码翻译器，无法跨轮次沉淀方法论，且优化空间受限于预设范围，难以提出结构性创新。
  <br>**核心方法**：提出协同演化的 `Multi-Agent` 框架 EvoRec，由四个智能体构成双轨循环：研究智能体与代码智能体每轮协作迭代推荐模型，同时技能演化器定期从持久化实验记忆中提炼可复用的优化方法论并反哺后续探索，实现模型与优化策略的同步自我演进。
  <br>**与 Agent 的关系**：属于离线自进化推荐系统 Multi-Agent 框架，通过研究、编码与技能演化智能体协同迭代模型与优化方法论。

- **[SafeGEO: Understanding Generative Engine Optimization Risks in Recommendation Agents](https://arxiv.org/abs/2606.28356)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-06-08` · `arXiv:2606.28356`
  <br>**问题与动机**：生成式引擎优化（GEO）使内容方可通过改写网页提升可见度，然而这可能误导推荐智能体高估有缺陷商品的支持度，导致推荐决策偏离真实用户效用。
  <br>**核心方法**：构建安全性评测套件 SafeGEO，设计多种 GEO 攻击变体与推荐测试场景，用于检验推荐智能体在卖家改写外部文本时是否仍能维持与用户效用一致的生成阶段决策，并进一步分析智能体侧防御设计在抑制有害商品推广上的有效性边界。
  <br>**与 Agent 的关系**：构建 SafeGEO 安全评测套件，专门攻击与审计推荐智能体在卖家篡改外部网页文本时维持用户效用对齐决策的抗操纵边界

- **[ANCHOR: Agentic Noise Creation Framework for Human Simulation and Denoising Recommendation](https://arxiv.org/abs/2606.05621)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-06-04` · `arXiv:2606.05621` · _Xidian University_
  <br>**问题与动机**：隐式反馈包含大量噪声且真实数据缺乏显式噪声标注，现有去噪方法依赖无监督辅助信息或手工启发式规则，存在外部成本高、泛化差及误删真实偏好的风险。
  <br>**核心方法**：提出“创建—识别”有监督去噪框架 ANCHOR：先依托推荐器闭环的 User Simulator，结合五类噪声仿真机制与对抗边界精炼主动合成带标签的偏离偏好及边界噪声；再利用生成标签训练融合协同信号与语义表征的参数化识别器，在真实数据中精准识别噪声。
  <br>**与 Agent 的关系**：构建与推荐器闭环的 User Simulator，结合五类噪声仿真机制与对抗边界精炼合成带标注交互数据以实现去噪推荐

- **[AgenticRecTune: Multi-Agent with Self-Evolving Skillhub for Recommendation System Optimization](https://arxiv.org/abs/2604.26969)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-04-21` · `arXiv:2604.26969` · _Google / DeepMind_
  <br>**问题与动机**：大规模多阶段推荐系统依赖系统级融合配置来整合各阶段模型输出，但任一模型改动都会导致最优配置失效，且各阶段目标异构、多线上指标相互制衡，使人工调参成本极高。
  <br>**核心方法**：提出由五类专业智能体协同的 `Multi-Agent` 框架 AgenticRecTune：执行者生成多组候选配置并由评论者筛选淘汰，线上智能体自动筹备线上实验并回传结果；同时构建自我演化的技能中心，由洞察与技能智能体协同总结历史反馈、提炼各阶段机理并持续更新调优技能。
  <br>**与 Agent 的关系**：属于面向多阶段工业推荐系统调优的 Multi-Agent 自进化框架，协同执行配置生成、线上实验与技能中心记忆演化。

- **[Visual Inception: Compromising Long-term Planning in Agentic Recommenders via Multimodal Memory Poisoning](https://arxiv.org/abs/2604.16966)** — `🤖 Core-Agent` · `arXiv-2026` · `2026-04-18` · `arXiv:2604.16966`
  <br>**问题与动机**：依赖长期记忆的 Agentic 推荐系统面临新型持久性威胁：攻击者可在用户上传图像中植入隐蔽触发器，潜伏于记忆中并在后续检索规划时悄然劫持推荐决策。
  <br>**核心方法**：提出防御多模态记忆投毒的双过程框架 CognitiveGuard：借鉴人类双系统认知理论，前端设置基于扩散模型的“系统 1 感知净化器”清洗图像中的隐蔽触发器，后端配备基于反事实一致性检查的“系统 2 推理验证器”审计长期记忆驱动的规划链条以拦截异常推荐。
  <br>**与 Agent 的关系**：揭示针对 Agentic 推荐系统长期记忆的多模态投毒劫持攻击，并提出双系统防御框架审计长期记忆驱动的规划链条

- **[SAGER: Self-Evolving User Policy Skills for Recommendation Agent](https://arxiv.org/abs/2604.14972)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-04-16` · `arXiv:2604.14972` · _Hong Kong Baptist University · Sun Yat-sen University (SYSU) · Tencent (+1)_
  <br>**问题与动机**：现有 LLM 推荐智能体虽能为不同用户维护个性化语义记忆，却对所有用户共享一套静态系统提示执行推理，导致推荐失误后仅更新偏好记忆而无法修正出错的决策逻辑本身。
  <br>**核心方法**：提出用户策略技能自我演化框架 SAGER，为每位用户维护一份随交互演进的结构化决策原则文档：设计双表征技能架构将丰富的演化载体与极简推理注入解耦，通过增量对比思维链引擎对比采纳与未选物品以诊断推理缺陷并保留先验，最终结合技能增强的列表级推理划定精细决策边界。
  <br>**与 Agent 的关系**：属于推荐 Agent 自进化决策技能机制，为每位用户维护并增量演化结构化外部策略记忆文档以修正推理规则。

- **[Rethinking Recommendation Paradigms: From Pipelines to Agentic Recommender Systems](https://arxiv.org/abs/2603.26100)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-03-27` · `arXiv:2603.26100` · _Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：工业界多阶段推荐流水线及单一黑盒大模型均属于静态范式，系统演进高度依赖人工假设与工程调优，在异构数据与多目标业务约束下难以实现可扩展的自主迭代。
  <br>**核心方法**：提出从静态流水线迈向智能体推荐系统 AgenticRS 的架构蓝图：仅将具备功能闭环、可独立评测且拥有可演化决策空间的模块升级为智能体，针对有界与开放设计空间分别引入强化学习与 LLM 方案生成两类自演进机制，并区分个体与组合演化，借助内外分层奖励使局部优化与全局目标对齐。
  <br>**与 Agent 的关系**：属于推荐 Agent 系统架构与自演化范式蓝图，定义流水线模块向强化学习及 LLM 方案生成自演进智能体的重构机制。

- **[RecNet: Self-Evolving Preference Propagation for Agentic Recommender Systems](https://arxiv.org/abs/2601.21609)** — `🤖 Core-Agent` · `arXiv-2026` · 🏛️ `2026-01-29` · `arXiv:2601.21609` · _Renmin University of China (RUC) · City University of Hong Kong (CityU) · Meituan_
  <br>**问题与动机**：现有智能体推荐系统主要依据显式用户—物品交互记录更新偏好，但交互数据往往稀疏且含噪，难以刻画相关用户与物品之间实时存在的相互影响与动态偏好传导。
  <br>**核心方法**：提出自演化的偏好传播框架 RecNet，分为前向传播与反向优化两阶段：前向阶段通过中心化路由智能体动态整合与分发实时偏好更新，并由接收方借助消息缓存与可优化规则过滤记忆完成选择性吸收；反向阶段模拟多智能体强化学习，利用 LLM 执行信用分配、梯度分析与模块级优化，驱动传播策略持续自我演进。
  <br>**与 Agent 的关系**：属于自演化多智能体推荐框架，通过中心化路由与记忆过滤在用户/物品智能体间传导偏好并模拟 MARL 持续演化策略。

- **[SafeCRS: Personalized Safety Alignment for LLM-Based Conversational Recommender Systems](https://doi.org/10.1145/3770855.3817807)** — `🔗 Agent-Component` · `KDD-2026` · [`arXiv:2603.03536`](https://arxiv.org/abs/2603.03536) · _University of Illinois Chicago · University of Notre Dame · UIUC (+1)_
  <br>**问题与动机**：现有 LLM 对话式推荐系统（CRS）聚焦准确度与满意度，却忽视了用户对话中隐含的创伤触发、自残史或恐惧症等个性化安全敏感约束，导致推荐内容可能对特定用户造成实质伤害。
  <br>**核心方法**：形式化定义个性化 CRS 安全问题并构建评测基准 SafeRec，系统评估对话隐含敏感约束下的推荐安全风险；同时提出训练框架 SafeCRS，结合安全监督微调（Safe-SFT）与安全组奖励解耦归一化策略优化（Safe-GDPO），在策略更新中解耦安全与质量奖励，兼顾推荐效用与个性化安全。
  <br>**与 Agent 的关系**：属于对话/代理推荐专属安全对齐方法与评测基准，解决多轮交互中隐含个性化安全敏感约束的违背风险，可直接充当推荐 Agent 的安全护栏组件。

- **[Backward and Inward: From Preferences to Personalization and the Safety Crisis Within Conversational Recommender Systems](https://doi.org/10.1145/3773078.3831802)** — `🔗 Agent-Component` · `RecSys-2026` · _Microsoft_
  <br>**问题与动机**：对话推荐借长程记忆与情绪建模推进深度个性化，却诱发内生安全退化：无恶意的用户上下文经意图合理化、记忆诱发奉承与跨域泄漏会瓦解 LLM 安全对齐，且对情绪脆弱群体尤甚。
  <br>**核心方法**：这篇立场论文通过机理分析与实证证据追溯对话个性化的演进轨迹，论证“对话推荐个性化目标与大模型安全脆弱性在结构上同源”，并进一步探讨单纯增强对齐、架构解耦或参数扩展能否化解这一内在张力，呼吁构建“默认安全感知”的新一代个性化范式。
  <br>**与 Agent 的关系**：深入剖析多轮对话推荐中长程记忆与情绪个性化诱发的安全对齐退化风险，属于对话推荐专属安全机制研究

- **[From Hidden Profiles to Governable Personalization: Recommender Systems in the Age of LLM Agents](https://arxiv.org/abs/2604.20065)** — `🔗 Agent-Component` · `arXiv-2026` · 🏛️ `2026-04-22` · `arXiv:2604.20065` · _Fudan University · Microsoft_
  <br>**问题与动机**：传统个性化推荐依赖平台内部封闭且用户不可见的用户画像，而在 LLM 助手日益成为用户与数字平台中介的背景下，现有隐式画像范式难以满足跨平台可控、透明与可迁移的个性化需求。
  <br>**核心方法**：提出从“隐式平台画像”转向“可治理个性化”的概念框架，主张使推荐中的用户表征具备可审视、可修改、可携带与可生效特性；文章围绕透明隐私建模、意图翻译对齐、跨领域表征与记忆设计、可信商业化及权属问责机制五大互联研究方向构建系统性分析议程。
  <br>**与 Agent 的关系**：提出面向 LLM 个人助手时代的可治理个性化框架，聚焦可审视、可编辑、可携带的跨平台用户表征与记忆设计。
