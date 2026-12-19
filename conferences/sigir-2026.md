# SIGIR 2026 推荐系统 Agent 论文审校清单

> **官方会议**：[SIGIR 2026](https://sigir2026.org/) ｜ 经严格 Agent 相关性审校共 **6 篇**（`🤖 Core-Agent` **4** + `🔗 Agent-Component` **2**），每篇直出「问题与动机 + 核心方法 + 与 Agent 的关系」 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [🛠️ 规划、工具调度与主动交互（3 篇）](#t2)
  - [⚖️ 闭环因果、反事实与去偏（1 篇）](#t5)
  - [📊 用户模拟器、沙盒与评测基准（2 篇）](#t6)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 🛠️ | [规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction](#t2) | 3 | 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。 |
| ⚖️ | [闭环因果、反事实与去偏 / Closed-Loop Causal & Counterfactual Rec](#t5) | 1 | 涵盖 Agent 反事实解释、多轮交互反馈循环中的信息茧房/马太效应治理与三方代理激励去偏。 |
| 📊 | [用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks](#t6) | 2 | 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t2"></a>
### 🛠️ 规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction（3 篇：🤖 2 + 🔗 1）

> 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。

- **[Building a Production Shopping Agent at Scale](https://doi.org/10.1145/3805712.3808408)** — `🤖 Core-Agent` · _Amazon_
  <br>**问题与动机**：将对话式购物智能体从研究原型推向大规模工业生产时，系统必须同时在准确率、低延迟、可靠性与成本控制上满足严苛约束，单纯的 LLM 原型难以可靠承接海量真实流量。
  <br>**核心方法**：总结大规模工业级单一购物智能体的系统构建范式，将智能体推理与生产感知检索、Tool Use 编排及系统级延迟与成本优化深度耦合，使单一入口能够在高并发真实流量下稳定支撑商品发现、购物问答与代理式行动。
  <br>**与 Agent 的关系**：明确构建并落地大规模工业级对话购物 Agent，耦合代理推理、生产检索与 Tool Use 编排以支撑商品发现与代理行动。

- **[Multi-Agentic Recommender Systems: Foundations, Perspectives, and Lessons from Large Scale Deployments in eCommerce](https://doi.org/10.1145/3805712.3808643)** — `🤖 Core-Agent` · _Walmart · Polytechnic University of Bari_
  <br>**问题与动机**：融合 LLM 与 `Multi-Agent` 编排的智能体推荐系统虽能支持多步推理与 `Tool Use`，但如何在工业级电商场景中跨越从架构设计到大规模落地的鸿沟仍缺乏系统方法论指导。
  <br>**核心方法**：面向多智能体推荐系统构建实战教程框架：首先阐明生成式推荐向智能体范式演进的理论基础与可复用设计模式，随后剖析工业界核心部署领域与编排框架，最后结合完整项目案例追踪从需求界定、建模到上线监控的全生命周期工程实践经验。
  <br>**与 Agent 的关系**：直接聚焦电商多智能体推荐系统（Multi-Agentic RecSys），系统阐述多步推理、工具调用、编排模式与大规模落地经验

- **[When and How to Ask: Dynamic Preference Elicitation Strategies for Conversational Recommendation](https://doi.org/10.1145/3805712.3809624)** — `🔗 Agent-Component` · [`arXiv:2607.06765`](https://arxiv.org/abs/2607.06765) · _University of Sheffield_
  <br>**问题与动机**：对话式推荐依赖偏好引导主动采集用户线索，但现有研究多侧重显式物品属性询问且采用静态策略，对“何时询问”以及“不同对话阶段如何动态切换属性级与物品级引导”缺乏系统探索。
  <br>**核心方法**：从阶段感知视角研究动态偏好引导并提出三部分设计：实证揭示早期适用属性询问、偏好明晰后适用物品引导的阶段规律；构建包含引导必要性与策略标注的数据集 InPE；提出基于混合专家架构（MoE）的策略建模模型 COPE，依据对话上下文动态决策引导时机与方式。
  <br>**与 Agent 的关系**：研究多轮对话推荐中“何时追问及动态切换属性/物品引导”的主动交互策略，可直接作为推荐 Agent 的对话决策控制器。

<a id="t5"></a>
### ⚖️ 闭环因果、反事实与去偏 / Closed-Loop Causal & Counterfactual Rec（1 篇）

> 涵盖 Agent 反事实解释、多轮交互反馈循环中的信息茧房/马太效应治理与三方代理激励去偏。

- **[TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations](https://doi.org/10.1145/3805712.3808370)** — `🔗 Agent-Component` · [`arXiv:2604.14223`](https://arxiv.org/abs/2604.14223) · _Technical University of Munich (TUM) · Polytechnic University of Bari_
  <br>**问题与动机**：传统对话式旅游推荐主要优化相关性与便利性，往往加剧热门景点过度拥挤并诱导高碳排出行选择，缺乏对可持续旅游偏好的有效引导。
  <br>**核心方法**：提出基于 Multi-Agent 的对话式可持续旅游推荐框架 TRACE，采用“编排器-工作者”模块化架构协同挖掘潜在环保偏好、构建结构化用户画像并生成兼顾相关性与低碳环保的推荐，核心通过智能体反事实解释与 LLM 澄清提问以非强制方式引导用户权衡绿色替代方案。
  <br>**与 Agent 的关系**：属于带智能体反事实解释与澄清提问的对话推荐框架，直接对应交互式推荐 Agent 的绿色偏好引导与解释反馈机制。

<a id="t6"></a>
### 📊 用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks（2 篇）

> 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。

- **[Towards a General Intelligent Information Agent: Framework, Models, and Evaluation](https://doi.org/10.1145/3805712.3808543)** — `🤖 Core-Agent` · _UIUC_
  <br>**问题与动机**：搜索引擎与推荐系统等现有信息获取系统通常在不同场景下独立部署，导致用户信息分散且任务支持碎片化，难以在多模态交互中为用户提供连贯的个性化任务完成能力。
  <br>**核心方法**：提出通用智能信息体（GIANT）构想及概率建模框架，将其形式化为以最小化用户任务付出和系统资源开销为目标的交互式智能体，通过情境、内容、任务与用户四个核心组件模型及 MDP 架构衍生具体交互策略，并探讨基于 User Simulator 的评估框架。
  <br>**与 Agent 的关系**：提出通用智能信息交互体 GIANT 概率框架与 MDP 交互策略，并构建基于用户模拟器的多模态交互评估体系

- **[Verifiable User Simulation for Search and Recommendation Systems](https://doi.org/10.1145/3805712.3808645)** — `🤖 Core-Agent` · [`arXiv:2606.14474`](https://arxiv.org/abs/2606.14474) · _RMIT University_
  <br>**问题与动机**：基于 LLM 的 User Simulator 虽广泛用于评估搜推与检索增强系统，但过程往往不透明，难以验证决策是否忠实于设定画像，且易因用户背景特征诱发偏见与歧视。
  <br>**核心方法**：该教程提出将 User Simulator 视为可验证工程制品的七组件设计与审计框架，涵盖结构化画像、任务契约、人机对比执行、可审计轨迹、画像对齐验证、结构化反馈及画像契约迭代优化闭环，并结合搜推实操检查保真度、可信度与群体偏见。
  <br>**与 Agent 的关系**：聚焦搜推系统 LLM 用户模拟器的可审计与可验证工程框架，直接服务于交互式推荐 Agent 的仿真评测与画像对齐审计。
