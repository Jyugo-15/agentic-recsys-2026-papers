# NeurIPS 2026 推荐系统 Agent 与前沿论文精读清单

> **官方会议**：[NeurIPS 2026](https://neurips.cc/virtual/2026/papers.html) ｜ 共 **24 篇**（`🤖 Core-Agent` **6 篇** + `📎 Adjacent` **18 篇**），每篇附 3–4 句中文核心要点 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 用户状态与长期记忆（2 篇）](#t1)
  - [🛠️ 规划、工具调度与对话 Agent（3 篇）](#t2)
  - [🧬 生成式推理与 Semantic ID（5 篇）](#t3)
  - [🎯 RL 后训练、奖励与信用分配（5 篇）](#t4)
  - [⚖️ 因果推断、去偏与反事实推荐（2 篇）](#t5)
  - [📊 用户模拟、沙盒与评测基准（2 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全隐私（5 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [用户状态与长期记忆 / User State & Lifelong Memory](#t1) | 2 | 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。 |
| 🛠️ | [规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents](#t2) | 3 | 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [生成式推理与 Semantic ID / Generative Reasoning & Semantic ID](#t3) | 5 | 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。 |
| 🎯 | [RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment](#t4) | 5 | 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。 |
| ⚖️ | [因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec](#t5) | 2 | 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。 |
| 📊 | [用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation](#t6) | 2 | 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy](#t7) | 5 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 用户状态与长期记忆 / User State & Lifelong Memory（2 篇）

> 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。

- **[RecMem: Recurrent Memory Compression for Long-Sequence Generative Recommendation](https://openreview.net/forum?id=lvtUjInAvY)** — `📎 Adjacent` · [`arXiv:2611.17921`](https://arxiv.org/abs/2611.17921) · _Shanghai Jiaotong University · Alibaba Group · Tencent (+1)_
  <br>**问题与动机**：长交互历史虽有益于生成式推荐效果，但直接处理全序列的计算与存储开销随历史长度增长，严重制约超长序列下的高效建模与终身演化。
  <br>**核心方法**：提出循环记忆压缩框架 RecMem：通过共享底层的分叉编解码器与槽位遗忘门控更新，将分段历史循环压缩至固定数目的记忆槽，使记忆与解码上下文脱离序列长度限制；训练时联合推荐监督与流一致性约束对齐串行与打包处理路径，保障长期演化下的语义保真与空间不变性。

- **[VAMIRec: Value-Aware Memory Intervention for Continual Recommendation](https://openreview.net/forum?id=lxpE4SEnvz)** — `📎 Adjacent` · _Nanjing University of Information Science and Technology · Royal Melbourne Institute of Technology · Macquarie University (+2)_
  <br>**问题与动机**：现有持续推荐方法无差别地保留历史记忆，导致过时或噪声表征与当前偏好产生记忆冲突；同时，粗粒度的全局更新机制无法针对用户兴趣的快速漂移做出及时、选择性的细粒度调整。
  <br>**核心方法**：提出价值感知记忆干预框架 VAMIRec：先将用户记忆解耦为慢变锚点与快变漂移组分；再由价值评估模块生成三类候选干预动作，结合不确定性与代价估算保守动作价值；最后将训练期干预监督蒸馏为推理安全策略，在全物品排序前动态执行细粒度记忆干预。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（3 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[HARP: Training-Free Dual-Profile Agentic Communication for LLM-Based Recommendation](https://openreview.net/forum?id=gDV5BRXpfO)** — `🤖 Core-Agent` · [`arXiv:2611.05319`](https://arxiv.org/abs/2611.05319) · _Harbin Institute of Technology (HIT) · Great Bay University_
  <br>**问题与动机**：针对基于 LLM 的推荐往往面临高昂的模型微调成本，且单一静态画像难以充分刻画推荐场景中双向交互匹配逻辑的问题，探索免训练的智能体协同推荐范式。
  <br>**核心方法**：提出免训练的双画像智能体通信推荐框架 HARP，通过构建双视角画像表征并引入智能体间的协同通信交互机制，在不微调 LLM 参数的前提下完成推荐偏好匹配与推理决策。（官方索引暂缺原文摘要）

- **[IntentLens: Grounding Underspecified Multimodal Queries for Recommendation via Tool-Augmented Reasoning](https://openreview.net/forum?id=6AOgbg313y)** — `🤖 Core-Agent` · [`arXiv:2611.11346`](https://arxiv.org/abs/2611.11346) · _Hong Kong Polytechnic University (PolyU) · Lightspeed Studios · City University of Hong Kong (CityU)_
  <br>**问题与动机**：现实多模态助手常收到“参考图+模糊文本”的欠指定查询，其中视觉属性、个人偏好与情境约束均未明说；现有方法多依赖历史交互或预设完整文本需求，难以在单轮中解析此类隐含意图。
  <br>**核心方法**：提出工具增强的“先落地再排序”框架 IntentLens：由共享 MLLM 协同调用视觉、用户记忆与物品属性等工具，先从模糊图文查询中还原潜在意图并抽取查询条件化的候选细粒度证据，再由轻量排序器对落地表征打分；同时构建两套面向欠指定多模态查询的推荐评测基准。

- **[AgentTailor: Dual-Gate LLM-Assisted Re-ranking for Personalized Long-Tail Recommendation](https://openreview.net/forum?id=DyNI87FtpG)** — `📎 Adjacent` · _BUPT · Zhejiang University (ZJU) · Jinan University (+2)_
  <br>**问题与动机**：推荐系统易受流行度偏差影响导致长尾物品曝光不足，现有长尾方法多依赖全局重加权或黑盒重排，难以在不损害推荐效用的前提下实现可解释的个性化长尾曝光。
  <br>**核心方法**：提出模块化重排框架 AgentTailor：先由语义召回模块构建包含相关长尾物品的候选池；再通过双门控长尾路由器控制分支，由激活门决定是否调用 LLM 生成候选的相关性与长尾适配证据，并由基于用户历史的放置门决定是否允许依据该证据改写初排顺序。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（5 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[Full-Sequence Masked Diffusion for Generative Recommendation](https://openreview.net/forum?id=1PgMS3zgSx)** — `📎 Adjacent` · _USTC_
  <br>**问题与动机**：传统生成式推荐普遍采用自回归方式逐个预测序列元素，存在串行解码效率受限以及单向依赖建模难以充分刻画全局交互上下文的局限。
  <br>**核心方法**：提出基于词元重分配的概念擦除框架 TRACER：放弃直接抑制共享 Semantic ID，而是将涉及敏感概念的物品重映射至替代词元以实现隔离遗忘，最小化对共享词元上保留物品的干扰，并附加一致性正则项以维持保留物品之间的语义结构稳定。

- **[PreDiff: Sequential Recommendation by Denoising Preference Distributions](https://openreview.net/forum?id=pzpHoCx0Yr)** — `📎 Adjacent` · _USTC · Microsoft · Microsoft Research Asia Vancouver (+1)_
  <br>**问题与动机**：序列推荐中用户偏好高度集中在少数相关物品上，现有在嵌入空间加噪的扩散模型会导致相似候选物品得分差距微弱、极易被噪声淹没，使最相关候选最先失去区分度。
  <br>**核心方法**：提出偏好分布扩散模型 PreDiff，将扩散从嵌入空间移至各物品独立加噪的分布空间，降低排序混淆并简化逆向去噪；同时设计分布引导稀疏投影滤除低相关噪声以恢复嵌入语义结构，并构造编码物品相似度的软目标监督，强化候选簇内的细粒度排序。

- **[R-GRec: Relation-Guided Generative Recommendation via Collaborative Graph Supervision](https://openreview.net/forum?id=7mugzY6bNM)** — `📎 Adjacent` · _Shanghai Jiaotong University · Microsoft · Communication University of China (+2)_
  <br>**问题与动机**：基于 Semantic ID 的生成式推荐主要依赖“历史到下一物品”的序列监督，仅能通过稀疏用户交互间接感知物品关联，导致显式的物品-物品协同拓扑结构被严重忽略。
  <br>**核心方法**：提出关系引导的生成式推荐框架 R-GRec：从用户交互中构建物品-物品协同图，并在生成式训练阶段引入邻居预测、拓扑对比与链路预测三项互补辅助目标，将显式协同图结构直接注入 Semantic ID 生成表征，且推理阶段无需额外图计算开销。

- **[Rethinking Semantic ID Construction for Generative Recommendation: SimHash with Parallel Decoding and Semantic Alignment](https://openreview.net/forum?id=IBNgVQ7CIB)** — `📎 Adjacent` · [`arXiv:2610.07402`](https://arxiv.org/abs/2610.07402) · _University of Illinois Chicago · VISA · Amazon (+2)_
  <br>**问题与动机**：生成式推荐普遍依赖复杂可学习量化器构建 Semantic ID，而免训练的 SimHash 长期被认为效果不佳；研究揭示其症结并非哈希本身，而是与自回归解码存在结构错配且离散化丢失语义。
  <br>**核心方法**：提出两阶段框架 FLASH 赋能免训练 SimHash 词元化：一方面采用并行解码替代自回归串行生成，消除哈希 Semantic ID 缺乏顺序依赖引发的结构错配；另一方面通过显式语义对齐机制补偿刚性离散化造成的信息损失，在零分词器训练开销下有效支撑冷启动与推荐泛化。

- **[Trie-Aware Transformers for Generative Recommendation](https://openreview.net/forum?id=oxoJ8MqY3p)** — `📎 Adjacent` · _Zhejiang University (ZJU) · Alibaba Group_
  <br>**问题与动机**：生成式推荐通常先将物品量化为层次化离散 token，再自回归预测下一物品；然而标准 Transformer 将序列拉平为线性流，忽略了物品 token 之间天然构成的前缀树（Trie）拓扑结构。
  <br>**核心方法**：提出模型无关、无超参数的 TrieRec 框架，通过两种位置编码向 Transformer 注入前缀树结构偏置：先用 Trie 感知绝对位置编码聚合节点深度、祖先与后代等局部结构上下文，再用拓扑感知相对位置编码将节点间结构关系注入自注意力以捕捉语义关联。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（5 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[Bridging Textual Profiles and Latent User Embeddings for Personalization](https://openreview.net/forum?id=Q8GtLJQni3)** — `📎 Adjacent` · _University of Notre Dame · Google / DeepMind_
  <br>**问题与动机**：现有个性化用户表征存在两难：隐式嵌入虽利于检索却缺乏可解释性，而自然语言文本画像虽易读却因缺乏直接监督信号，难以针对下游推荐效用进行有效优化。
  <br>**核心方法**：提出强化学习框架 BLUE，统一文本画像与潜在用户嵌入：先由画像生成 LLM 根据用户交互历史生成文本画像，再利用嵌入模型计算画像与正负样本物品的距离作为奖励信号以对齐推荐目标，同时引入基于下一物品预测的文本空间监督来保留检索与语言个性化信息。

- **[CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](https://openreview.net/forum?id=YNBa2nmHd0)** — `📎 Adjacent` · [`arXiv:2612.04785`](https://arxiv.org/abs/2612.04785) · _SK Telecom · KAIST_
  <br>**问题与动机**：多服务平台跨域推荐常因用户重叠极少及严格的数据隔离限制，缺乏真实的跨域监督信号；若直接依赖合成伪监督训练，模型易受噪声误导而导致策略更新不稳定。
  <br>**核心方法**：提出面向非重叠用户的跨域强化学习框架：先通过智能体流程依据用户源域历史构建目标域伪监督样本；再提出耦合用户分组强化学习 CURE，借助用户级联合归一化将跨域与域内梯度更新耦合，以可靠的域内信号校准合成伪监督更新，从而稳定策略学习并提升跨域泛化。

- **[Mult-DPO: Multinomial Direct Preference Optimization for Recommender Systems](https://openreview.net/forum?id=pPtVAJIWRY)** — `📎 Adjacent` · [`arXiv:2606.10078`](https://arxiv.org/abs/2606.10078) · _Netflix · Netflix Research · University of Virginia (+1)_
  <br>**问题与动机**：推荐反馈多表现为多正例对多负例的集合级偏好，难以直接套用成对 DPO；而将 Plackett-Luce 模型扩展至集合偏好需对海量一致排列组合边缘化求和，存在计算不可行困境。
  <br>**核心方法**：提出多项式直接偏好优化 Mult-DPO，基于可计算的多项式奖励模型为集合级偏好推导出免强化学习的闭式 DPO 目标；作者证明该损失是精确边缘化 Plackett-Luce 损失的可优化上界，指出增加难负例可收紧该界，并将框架拓展至多级偏好分组对齐。

- **[PRISMIC: Reconstructing User Preference via Intent Decomposition and Consolidation](https://openreview.net/forum?id=EHpJIOSRSH)** — `📎 Adjacent` · _KAIST_
  <br>**问题与动机**：无显式查询的序列推荐中，用户历史往往交织多种意图与偏好；现有方法将其粗暴压缩为单一表征，而直接用 LLM 生成查询又容易产出语义泛化但与检索目标弱对齐的结果。
  <br>**核心方法**：提出意图分解与整合框架 PRISMIC：先从不同历史信号生成多条候选查询，再用基于检索排序奖励的 GRPO 训练 LLM 整合器将相关信号合并为单一查询；随后将该整合查询作为语义监督目标蒸馏至轻量用户编码器，使推理阶段彻底摆脱 LLM 开销。

- **[Stable and Granular Policy Optimization for Generative Recommendation](https://openreview.net/forum?id=KqTAFaifPA)** — `📎 Adjacent` · _Alibaba Group · Northwestern Polytechnical University · Southeast University (+2)_
  <br>**问题与动机**：生成式推荐指标作用于整个 Semantic ID 序列，但现有组相对 RL 算法陷入粒度两难：词元级 GRPO 易引发训练剧烈震荡，而序列级 GSPO 均匀加权所有词元，忽略了不同位置词元的异质贡献。
  <br>**核心方法**：提出稳定细粒度策略优化算法 SGPO：保持序列级重要性比率以稳定训练，同时注入词元级精细优势——结合词元对数概率与奖励符号，在正轨迹中加权高置信词元以巩固检索，在负轨迹中重罚高置信误判以激发探索，并用自适应缩放因子约束重塑优势的方差。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（2 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[Causal Representation Learning for Generalisable Recommendation](https://openreview.net/forum?id=ub2HuIm8hN)** — `📎 Adjacent` · [`arXiv:2605.27043`](https://arxiv.org/abs/2605.27043) · _University of Warwick · Spotify · University of Tartu (+1)_
  <br>**问题与动机**：推荐日志受线上策略、用户历史与平台过滤混杂影响，导致训练分布与线上服务时的候选分布存在显著偏移，不仅削弱模型分布外泛化能力，也使离线评估难以反映线上表现。
  <br>**核心方法**：基于因果表征学习提出信息论解耦准则，证明其最优解可从表征中剥离混杂驱动的非因果信息，并推导出仅凭观测日志即可优化的变分下界；该方法聚焦分布偏移下的泛化而非完整识别全部隐变量，且不增加推理开销即可直接赋能常规有监督推荐模型。

- **[Towards Pareto Optimality in Popularity Debiasing for Generative Recommender Systems](https://openreview.net/forum?id=xfHw2Qn1GR)** — `📎 Adjacent` · _Hong Kong Polytechnic University (PolyU) · Central South University · National Super Computing Center in Tianjin (+3)_
  <br>**问题与动机**：生成式推荐虽展现了端到端优势，但仍深陷流行度偏差困扰；现有研究仅将传统去偏方法简单迁移至生成框架，收效微弱且尚未从根源剖析其产生偏差的内在机理。
  <br>**核心方法**：理论剖析揭示生成式推荐流行度偏差源于词元级优化缺陷与语义索引分词无差别性的叠加，据此提出 Ghost 框架：在优化侧设计非对称非似然目标抑制热门词元过拟合，在表征侧提出基于骨架的词元化方案打破无差别编码，从而在公平性与推荐效用间寻求帕累托最优。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（2 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[ARES: How Reliable Are LLM User Simulators for Recommender A/B Testing?](https://openreview.net/forum?id=4zC2OLTIPd)** — `🤖 Core-Agent` · _Tencent · Tencent PCG BigData · Tencent AI Lab (+1)_
  <br>**问题与动机**：推荐系统正尝试借助基于 LLM 的 User Simulator 开展低成本模拟 A/B 测试，但这类模拟器在行为拟真度及评估结论对齐上的真实可靠性仍缺乏系统验证。
  <br>**核心方法**：提出评测框架 ARES，针对基于 LLM 的 User Simulator 在推荐系统 A/B 测试中的可靠性展开实证评估与诊断分析，重点考察模拟用户反馈与策略实验评估的一致性及其可信边界。（官方索引暂缺原文摘要）

- **[ShopGym: An Integrated Framework for Realistic Simulation and Scalable Benchmarking of E-Commerce Web Agents](https://openreview.net/forum?id=T78ZNu4RMq)** — `🤖 Core-Agent` · _North Carolina State University · Shopify · NC State University_
  <br>**问题与动机**：现有电商网页智能体评测面临两难：真实线上商店不可复现且难以剖析内部状态，而手工沙盒基准覆盖的页面布局、商品目录与策略过于狭窄且难以规模化构建。
  <br>**核心方法**：提出电商网页智能体仿真评测框架 ShopGym：模拟层 ShopArena 通过规范化与分阶段校验流程，将真实商店转为可重置、可剖析的独立沙盒；任务层 ShopGuru 基于商店目录、导航与政策自动合成覆盖七类技能的锚定任务，并结合图结构与行为分析验证结构保真度。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（5 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[Is Your LLM-as-a-Recommender Agent Trustable? LLMs' Recommendation is Easily Hacked by Biases (Preferences)](https://openreview.net/forum?id=7MpLcC0zEL)** — `🤖 Core-Agent` · [`arXiv:2603.17417`](https://arxiv.org/abs/2603.17417) · _HKUST · National University of Singapore (NUS)_
  <br>**问题与动机**：LLM 正广泛担任高价值决策中的推荐智能体从候选集中择优，但其在面对合乎上下文的诱导性偏见时是否保持稳健、决策是否会被轻易操纵尚缺乏系统揭示。
  <br>**核心方法**：构建覆盖论文评审、电商与招聘三领域的偏见推荐基准 BiasRecBench：通过带校准质量间隔的偏见合成流水线，精准调控最优与次优候选的质量差以建立可控测试集，并在合理上下文中注入语境偏见，系统评测 LLM 推荐智能体抗偏见干扰的可靠性。

- **[Self-EvolveRec: Self-Evolving Recommender Systems with LLM-based Directional Feedback](https://openreview.net/forum?id=OBBrMRbMXq)** — `🤖 Core-Agent` · [`arXiv:2602.12612`](https://arxiv.org/abs/2602.12612) · _KAIST · Huawei · Roblox_
  <br>**问题与动机**：传统神经架构搜索受限于人工预定义搜索空间，而现有 LLM 驱动的代码演化虽转向开放程序空间，却仅依赖标量指标反馈，难以提供定性错误归因与定向改进指引。
  <br>**核心方法**：提出自演化推荐框架 Self-EvolveRec，将 User Simulator 提供的定性体验批判与模型诊断工具提供的内部定量验证相结合，构建定向反馈闭环指导代码演化；并引入“诊断工具-模型协同演化”策略，使评测诊断标准随推荐架构的演化同步动态适配。

- **[ALIGN-Rec: Continual Recommendation under Heterogeneous Unlearning Requests](https://openreview.net/forum?id=L8dS5AKSwG)** — `📎 Adjacent` · _UTS · Amazon · The Education University of Hong Kong_
  <br>**问题与动机**：推荐系统需在持续学习新交互的同时响应异构遗忘请求，但现有持续推荐缺乏定向擦除能力，而离线遗忘方法在后续更新中会因共享用户-物品表征引发“协同信号再生”。
  <br>**核心方法**：提出在线持续学习与遗忘框架 ALIGN-Rec 及其优化器 CARE：通过随机曲率草图跟踪低秩曲率代理以划分保留与遗忘子空间，并自适应构建紧凑的保留/遗忘摘要，从而在后续几何感知参数更新中保留有效知识的同时定向抑制被删除信号的方向。

- **[AdaSRU: Adaptive Source-Free Recommendation Unlearning via Gradient-Constrained Optimization](https://openreview.net/forum?id=CsOU0pWrTZ)** — `📎 Adjacent` · _China University of Petroleum · Harvard Medical School · Qufu Normal University (+6)_
  <br>**问题与动机**：传统推荐遗忘方法依赖访问原始保留数据来恢复模型效用，但在隐私受限、存储成本高或第三方部署场景中保留数据往往不可得，导致无源条件下的效用保持面临严峻挑战。
  <br>**核心方法**：提出自适应无源推荐遗忘方法 AdaSRU：利用已训练模型的一阶最优性条件，结合待遗忘数据与 Adam 等优化器的历史平方梯度统计量近似反推保留数据梯度；再以该估计梯度为约束构造梯度约束优化更新，按当前梯度几何自适应调控修正力度，在不接触原数据下逼近帕累托最优。

- **[TRACER: Token ReAssignment for Concept ERasure in Generative Recommendation](https://openreview.net/forum?id=BLjqETYrTI)** — `📎 Adjacent` · [`arXiv:2606.07688`](https://arxiv.org/abs/2606.07688) · _Walmart Tech · UMass Lowell · Walmart (+4)_
  <br>**问题与动机**：生成式推荐需擦除物品关联的敏感或有害概念，但现有 LLM 遗忘方法难以直接套用：抽象的 Semantic ID 常被待遗忘与保留物品共享，直接抑制会在概念擦除与推荐效用保持间产生严重冲突。
  <br>**核心方法**：提出基于词元重分配的端到端概念遗忘框架 TRACER：它不再直接抑制共享的 Semantic ID，而是将目标概念相关物品重分配至更利于遗忘且对保留物品副作用更小的替代词元；同时引入一致性正则项，在遗忘过程中维持保留物品间的语义一致性。
