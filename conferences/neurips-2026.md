# NeurIPS 2026 推荐系统 Agent 论文审校清单

> **官方会议**：[NeurIPS 2026](https://neurips.cc/virtual/2026/papers.html) ｜ 经严格 Agent 相关性审校共 **6 篇**（`🤖 Core-Agent` **6** + `🔗 Agent-Component` **0**），每篇直出「问题与动机 + 核心方法 + 与 Agent 的关系」 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [🛠️ 规划、工具调度与主动交互（2 篇）](#t2)
  - [📊 用户模拟器、沙盒与评测基准（2 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全（2 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 🛠️ | [规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction](#t2) | 2 | 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。 |
| 📊 | [用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks](#t6) | 2 | 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全 / Self-Evolving, Agentic Web & Safety](#t7) | 2 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t2"></a>
### 🛠️ 规划、工具调度与主动交互 / Planning, Tools & Proactive Interaction（2 篇）

> 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。

- **[HARP: Training-Free Dual-Profile Agentic Communication for LLM-Based Recommendation](https://openreview.net/forum?id=gDV5BRXpfO)** — `🤖 Core-Agent` · [`arXiv:2611.05319`](https://arxiv.org/abs/2611.05319) · _Harbin Institute of Technology (HIT) · Great Bay University_
  <br>**问题与动机**：针对基于 LLM 的推荐往往面临高昂的模型微调成本，且单一静态画像难以充分刻画推荐场景中双向交互匹配逻辑的问题，探索免训练的智能体协同推荐范式。
  <br>**核心方法**：提出免训练的双画像智能体通信推荐框架 HARP，通过构建双视角画像表征并引入智能体间的协同通信交互机制，在不微调 LLM 参数的前提下完成推荐偏好匹配与推理决策。（官方索引暂缺原文摘要）
  <br>**与 Agent 的关系**：构建免训练的双画像智能体通信推荐框架，通过智能体间协同交互完成双向偏好匹配与推理决策。

- **[IntentLens: Grounding Underspecified Multimodal Queries for Recommendation via Tool-Augmented Reasoning](https://openreview.net/forum?id=6AOgbg313y)** — `🤖 Core-Agent` · [`arXiv:2611.11346`](https://arxiv.org/abs/2611.11346) · _Hong Kong Polytechnic University (PolyU) · Lightspeed Studios · City University of Hong Kong (CityU)_
  <br>**问题与动机**：现实多模态助手常收到“参考图+模糊文本”的欠指定查询，其中视觉属性、个人偏好与情境约束均未明说；现有方法多依赖历史交互或预设完整文本需求，难以在单轮中解析此类隐含意图。
  <br>**核心方法**：提出工具增强的“先落地再排序”框架 IntentLens：由共享 MLLM 协同调用视觉、用户记忆与物品属性等工具，先从模糊图文查询中还原潜在意图并抽取查询条件化的候选细粒度证据，再由轻量排序器对落地表征打分；同时构建两套面向欠指定多模态查询的推荐评测基准。
  <br>**与 Agent 的关系**：面向智能助手欠指定多模态查询，由 MLLM 协同调用视觉、用户记忆与物品属性工具完成多步意图落地与推理推荐。

<a id="t6"></a>
### 📊 用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks（2 篇）

> 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。

- **[ARES: How Reliable Are LLM User Simulators for Recommender A/B Testing?](https://openreview.net/forum?id=4zC2OLTIPd)** — `🤖 Core-Agent` · _Tencent · Tencent PCG BigData · Tencent AI Lab (+1)_
  <br>**问题与动机**：推荐系统正尝试借助基于 LLM 的 User Simulator 开展低成本模拟 A/B 测试，但这类模拟器在行为拟真度及评估结论对齐上的真实可靠性仍缺乏系统验证。
  <br>**核心方法**：提出评测框架 ARES，针对基于 LLM 的 User Simulator 在推荐系统 A/B 测试中的可靠性展开实证评估与诊断分析，重点考察模拟用户反馈与策略实验评估的一致性及其可信边界。（官方索引暂缺原文摘要）
  <br>**与 Agent 的关系**：专门审计基于 LLM 的推荐 User Simulator 在模拟 A/B 测试中的行为拟真度及评估可靠性，属于模拟器核心评测基准。

- **[ShopGym: An Integrated Framework for Realistic Simulation and Scalable Benchmarking of E-Commerce Web Agents](https://openreview.net/forum?id=T78ZNu4RMq)** — `🤖 Core-Agent` · _North Carolina State University · Shopify · NC State University_
  <br>**问题与动机**：现有电商网页智能体评测面临两难：真实线上商店不可复现且难以剖析内部状态，而手工沙盒基准覆盖的页面布局、商品目录与策略过于狭窄且难以规模化构建。
  <br>**核心方法**：提出电商网页智能体仿真评测框架 ShopGym：模拟层 ShopArena 通过规范化与分阶段校验流程，将真实商店转为可重置、可剖析的独立沙盒；任务层 ShopGuru 基于商店目录、导航与政策自动合成覆盖七类技能的锚定任务，并结合图结构与行为分析验证结构保真度。
  <br>**与 Agent 的关系**：属于电商购物网页智能体仿真沙盒与评测基准，将真实商店转为可重置环境并自动合成多技能任务以评估 Agent。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全 / Self-Evolving, Agentic Web & Safety（2 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。

- **[Is Your LLM-as-a-Recommender Agent Trustable? LLMs' Recommendation is Easily Hacked by Biases (Preferences)](https://openreview.net/forum?id=7MpLcC0zEL)** — `🤖 Core-Agent` · [`arXiv:2603.17417`](https://arxiv.org/abs/2603.17417) · _HKUST · National University of Singapore (NUS)_
  <br>**问题与动机**：LLM 正广泛担任高价值决策中的推荐智能体从候选集中择优，但其在面对合乎上下文的诱导性偏见时是否保持稳健、决策是否会被轻易操纵尚缺乏系统揭示。
  <br>**核心方法**：构建覆盖论文评审、电商与招聘三领域的偏见推荐基准 BiasRecBench：通过带校准质量间隔的偏见合成流水线，精准调控最优与次优候选的质量差以建立可控测试集，并在合理上下文中注入语境偏见，系统评测 LLM 推荐智能体抗偏见干扰的可靠性。
  <br>**与 Agent 的关系**：构建 BiasRecBench 基准直接评测 LLM 推荐智能体在代理工作流中面对语境偏好偏见诱导时的决策可靠性。

- **[Self-EvolveRec: Self-Evolving Recommender Systems with LLM-based Directional Feedback](https://openreview.net/forum?id=OBBrMRbMXq)** — `🤖 Core-Agent` · [`arXiv:2602.12612`](https://arxiv.org/abs/2602.12612) · _KAIST · Huawei · Roblox_
  <br>**问题与动机**：传统神经架构搜索受限于人工预定义搜索空间，而现有 LLM 驱动的代码演化虽转向开放程序空间，却仅依赖标量指标反馈，难以提供定性错误归因与定向改进指引。
  <br>**核心方法**：提出自演化推荐框架 Self-EvolveRec，将 User Simulator 提供的定性体验批判与模型诊断工具提供的内部定量验证相结合，构建定向反馈闭环指导代码演化；并引入“诊断工具-模型协同演化”策略，使评测诊断标准随推荐架构的演化同步动态适配。
  <br>**与 Agent 的关系**：属于离线自进化推荐算法工程师 Agent，融合模拟器定性批判与诊断工具定量反馈构建闭环自主演化推荐代码架构。
