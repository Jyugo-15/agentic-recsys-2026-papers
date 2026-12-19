# ICLR 2027 高分在审推荐 Agent 论文清单（Active & >= 2.60）

> ⚠️ **双盲在审（非正式录用）** ｜ 1–4 分制仅保留 `>= 2.60` 且通过 Agent 相关性审校的高分稿件，共 **6 篇**（`🤖 Core-Agent` **4** + `🔗 Agent-Component` **2**） · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 Agent 记忆与用户状态（2 篇）](#t1)
  - [📊 用户模拟器、沙盒与评测基准（4 篇）](#t6)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [Agent 记忆与用户状态 / Agent Memory & User State](#t1) | 2 | 围绕 Agent 显式外部记忆读写/演化、协同记忆图谱、信念状态记忆与个人助手长期画像展开。 |
| 📊 | [用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks](#t6) | 4 | 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 Agent 记忆与用户状态 / Agent Memory & User State（2 篇：🤖 1 + 🔗 1）

> 围绕 Agent 显式外部记忆读写/演化、协同记忆图谱、信念状态记忆与个人助手长期画像展开。

- **[How Can Recommendation Feedback Evolve Agent Memory?](https://openreview.net/forum?id=3aOcfmRo96)** — ⭐ **2.67** (`2;2;4`) · `🤖 Core-Agent` · [`arXiv:2609.37544`](https://arxiv.org/abs/2609.37544)
  <br>**问题与动机**：内容生成智能体收到的推荐结果反馈普遍存在延迟、噪声以及策略混杂问题，且单次生成常依赖多条记忆协同，导致现有方法难以将结果准确归因于记忆优劣。
  <br>**核心方法**：提出受延迟推荐反馈驱动的外部记忆演化框架 TIDE，并定义记忆演化增益指标：将记忆库视作容量受限的经验种群，通过时序与语义信用分配估计上下文适应度，再依生成时的引用路径执行责任归因，进而驱动记忆的强化、交叉、变异与淘汰更新。
  <br>**与 Agent 的关系**：针对内容生成智能体提出受延迟推荐反馈驱动的显式外部记忆归因与演化框架 TIDE，直接负责 Agent 记忆读写演化

- **[Know Me To Recommend Me: Personalized Recommendation from Long-Term Human-MLLM Assistant Interactions](https://openreview.net/forum?id=agK22lRpG8)** — ⭐ **2.67** (`2;3;3`) · `🔗 Agent-Component`
  <br>**问题与动机**：日常人机多模态交互中用户偏好往往稀疏、隐式且随时间演化，现有 MLLM 助手难以从超长多模态交互历史中有效挖掘此类线索并将其转化为精准的物品推荐查询。
  <br>**核心方法**：提出日常人机 MLLM 交互推荐任务 LIP-Rec 并构建基准 PersonaRec，涵盖跨领域多人物画像及长程日常多模态交互序列以评测隐式与演化偏好的检索能力；同时提出基线方法 Yo'Rec，针对性提升开源 MLLM 从长交互中还原偏好并构造检索查询的能力。
  <br>**与 Agent 的关系**：面向长期人机 MLLM 个人助手交互构建偏好记忆基准 PersonaRec 与检索查询还原方法，直接支撑个人助手长期记忆推荐

<a id="t6"></a>
### 📊 用户模拟器、沙盒与评测基准 / User Simulators, Sandboxes & Benchmarks（4 篇：🤖 3 + 🔗 1）

> 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。

- **[UserArena: Benchmarking Interactive User Simulation for Long-Horizon Shopping Agents](https://openreview.net/forum?id=E3oxNn1S47)** — 🔥 **3.33** (`3;3;4`) · `🤖 Core-Agent` · [`arXiv:2610.30932`](https://arxiv.org/abs/2610.30932)
  <br>**问题与动机**：购物智能体的策略开发与评估依赖能刻画长程交互环境与用户动态反馈的用户模拟器，但现有基准缺乏长程细粒度真实用户轨迹，且难以支持轨迹级评估与线上效果一致性验证。
  <br>**核心方法**：构造真实电商交互基准 UserArena，配套环境与从输出合法性、局部决策到序列行为、个性化及结果效用的五级评测体系；同时提出在策略轨迹蒸馏方法 OPTD，利用轨迹级意图在学生生成的交互轨迹上提供稠密教师信号以提升长程 User Simulator 保真度。
  <br>**与 Agent 的关系**：构建面向长程购物智能体的真实电商交互评测基准 UserArena 及策略轨迹蒸馏用户模拟器，直接服务 Agent 评测与训练

- **[SimPersona: Learning Discrete Buyer Personas from Raw Clickstreams for Grounded E-commerce Agents](https://openreview.net/forum?id=e7DIU2hXBJ)** — 🔥 **3.00** (`2;3;4`) · `🤖 Core-Agent`
  <br>**问题与动机**：基于 LLM 的电商网页智能体易坍缩为单一“平均买家”策略，而现有基于手工提示词的画像既脆弱又难以扩展，无法真实反映不同商户下买家群体的异质分布特性。
  <br>**核心方法**：提出 SimPersona 框架，利用行为感知的 VQ-VAE 从原始点击流日志中学习离散买家类型空间及商户级经验码本分布，并将各买家类型映射为紧凑画像 token 用于微调浏览轨迹上的购物智能体；推理时仅需单次前向编码或按码本分布采样即可赋予智能体差异化买家行为。
  <br>**与 Agent 的关系**：从原始点击流学习离散买家画像以微调和驱动真实电商网页购物智能体，直接构建异质化具身购物 Agent 策略

- **[MosaicRec: Diagnosing Specification Grounding and Set Construction in Recommendation Agents](https://openreview.net/forum?id=kWfyqJ8dkd)** — ⭐ **2.67** (`2;3;3`) · `🤖 Core-Agent`
  <br>**问题与动机**：推荐智能体需结合用户历史、目录和外部工具构造同时满足多约束的推荐集合，而仅看端到端成功率无法区分其约束解析是否正确、集合构造是否合规，还是仅靠后续容错掩盖了前序错误。
  <br>**核心方法**：提出两阶段解耦评测基准 MosaicRec，将检索后流程拆分为规范落地与集合构造，针对单义可执行显式请求配对求解器认证的可行规范；通过交叉组合预测/标准规范与模型/精确构造器、反例搜索安全校验及缓存对照执行，实现逐阶段诊断与跨阶段交互分析。
  <br>**与 Agent 的关系**：属于推荐 Agent 诊断评测基准，解耦评测推荐智能体在使用工具与目录时的规范落地与多约束集合构造能力。

- **[RPCBench: A Benchmark for Proactive Premise Critique in LLM-based Recommendation](https://openreview.net/forum?id=FlVspU2igD)** — ⭐ **2.67** (`2;3;3`) · `🔗 Agent-Component` · [`arXiv:2609.00918`](https://arxiv.org/abs/2609.00918)
  <br>**问题与动机**：现有 LLM 推荐评测多聚焦排序、生成或偏好满足，而既有错误检测基准又缺乏推荐场景的上下文与候选证据支撑，难以检验交互式推荐助手识别并处理有缺陷用户请求的能力。
  <br>**核心方法**：构建面向上下文证据的推荐前提批判评测基准 RPCBench，覆盖五个推荐领域及十类前提错误，每条样本配对可见推荐上下文与受损查询；并设计细粒度评测框架，从主动检测、错误定位、检后处理策略与证据忠实度四个维度综合评估模型能力。
  <br>**与 Agent 的关系**：面向交互式推荐助手的主动前提批判评测基准，评估其面对有缺陷用户请求时的错误检测、定位与处理策略。
