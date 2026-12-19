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
  <br>生成式推荐依赖长交互历史，但直接建模的开销随序列长度急剧增长。作者提出循环记忆压缩框架 RecMem，利用共享底层的双分叉编解码器与槽位遗忘门控将历史片段压缩至固定槽位，并通过流一致性训练对齐顺序与打包处理预测，推导出长度无关的状态误差界。在 MerRec 上，RecMem 仅用 16 槽位与 216 token 便保留了 HSTU-1200 97.0% 的 Recall@200，且优于 PHSTU 等基线。

- **[VAMIRec: Value-Aware Memory Intervention for Continual Recommendation](https://openreview.net/forum?id=lxpE4SEnvz)** — `📎 Adjacent` · _Nanjing University of Information Science and Technology · Royal Melbourne Institute of Technology · Macquarie University (+2)_
  <br>现有持续推荐方法通过重放、蒸馏或正则化无差别保留历史记忆，易因过时表征引发记忆冲突，且全局粗粒度机制难以响应用户兴趣的快速突变。作者提出价值感知记忆干预框架 VAMIRec，将继承记忆拆分为慢锚定与快漂移双分量，借助价值感知动作评估模块计入不确定性与干预成本以估算保守动作价值，再将训练期动作监督蒸馏为推理安全的策略，在全物品排序前执行选择性记忆干预。在三个真实数据集上的广泛实验证明，VAMIRec 的性能持续超越现有 SOTA 基线。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（3 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[HARP: Training-Free Dual-Profile Agentic Communication for LLM-Based Recommendation](https://openreview.net/forum?id=gDV5BRXpfO)** — `🤖 Core-Agent` · [`arXiv:2611.05319`](https://arxiv.org/abs/2611.05319) · _Harbin Institute of Technology (HIT) · Great Bay University_
  <br>该研究聚焦于基于 LLM 的智能体推荐系统中免训练协作机制的设计。论文围绕 HARP 框架探索双画像智能体交互通信在推荐决策中的应用。（官方索引暂缺原文摘要）

- **[IntentLens: Grounding Underspecified Multimodal Queries for Recommendation via Tool-Augmented Reasoning](https://openreview.net/forum?id=6AOgbg313y)** — `🤖 Core-Agent` · [`arXiv:2611.11346`](https://arxiv.org/abs/2611.11346) · _Hong Kong Polytechnic University (PolyU) · Lightspeed Studios · City University of Hong Kong (CityU)_
  <br>智能助手场景下用户常仅提供参考图与模糊文本，现有依赖历史交互或完整文本请求的推荐模型难以在单轮内解析此类欠指定多模态查询。论文提出先落地再排序（ground-then-rank）的增强推理框架 IntentLens，由共享 MLLM 编排视觉、用户记忆与物品属性工具以恢复潜在意图并补全候选证据，再由轻量排序器基于落地表征打分。为支持该新设定，作者构建了 GoogleReview-MMTool 与 Yelp-MMTool 两个基准，实验表明 IntentLens 显著优于强 MLLM 与检索基线。

- **[AgentTailor: Dual-Gate LLM-Assisted Re-ranking for Personalized Long-Tail Recommendation](https://openreview.net/forum?id=DyNI87FtpG)** — `📎 Adjacent` · _BUPT · Zhejiang University (ZJU) · Jinan University (+2)_
  <br>推荐系统长期受流行度偏差困扰，现有长尾方法多依赖全局重加权或不透明排序模型，难以在不损害推荐效用的前提下实现个性化长尾曝光。论文提出模块化 LLM 辅助框架 AgentTailor，先由语义召回模块构建语义对齐候选池，再通过双门控尾压路由分支执行循证重排。其中激活门决策是否调用 LLM 评估物品相关性与长尾适配证据，放置门则依据历史行为决定是否允许证据修改第一阶段排序，避免 LLM 自由生成排序。在 MovieLens-1M 与 BookCrossing 上的受控重排实验表明，AgentTailor 提升了长尾表现并保持了有竞争力的整体性能。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（5 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[Full-Sequence Masked Diffusion for Generative Recommendation](https://openreview.net/forum?id=1PgMS3zgSx)** — `📎 Adjacent` · _USTC_
  <br>该研究聚焦于生成式推荐范式下的序列生成机制优化问题。论文围绕全序列掩码扩散模型（Full-Sequence Masked Diffusion）在生成式推荐中的建模与推理展开探索。（官方索引暂缺原文摘要）

- **[PreDiff: Sequential Recommendation by Denoising Preference Distributions](https://openreview.net/forum?id=pzpHoCx0Yr)** — `📎 Adjacent` · _USTC · Microsoft · Microsoft Research Asia Vancouver (+1)_
  <br>现有扩散序列推荐在物品嵌入空间加噪，但高相关候选物品的嵌入相近、得分差微弱，加噪后最相关候选极易率先变得不可区分。论文证明在分布空间独立加噪更利于保留排序结构与逆向去噪，据此提出 PreDiff，利用分布引导稀疏投影将偏好分布映射回嵌入空间以过滤低相关噪声，并结合软目标编码物品间相似度以实现簇内细粒度排序。在四个基准数据集上的实验显示，PreDiff 相较现有方法取得了 8% 至 17% 的相对性能提升。

- **[R-GRec: Relation-Guided Generative Recommendation via Collaborative Graph Supervision](https://openreview.net/forum?id=7mugzY6bNM)** — `📎 Adjacent` · _Shanghai Jiaotong University · Microsoft · Communication University of China (+2)_
  <br>现有基于 Semantic ID (SID) 的生成式推荐主要依赖历史到下一物品的序列监督，仅能通过稀疏序列间接捕捉物品间的协同拓扑结构。论文提出图结构监督框架 R-GRec，基于用户交互构建物品—物品协同图，并设计邻居预测、拓扑对比与链路预测三项互补辅助目标，在生成式训练阶段显式注入协同关系。在两个公开 Amazon 数据集上的实验表明，R-GRec 超越了传统、生成式及 LLM 推荐基线，且在不增加推理期图计算开销的前提下有效提升了 SID 生成质量。

- **[Rethinking Semantic ID Construction for Generative Recommendation: SimHash with Parallel Decoding and Semantic Alignment](https://openreview.net/forum?id=IBNgVQ7CIB)** — `📎 Adjacent` · [`arXiv:2610.07402`](https://arxiv.org/abs/2610.07402) · _University of Illinois Chicago · VISA · Amazon (+2)_
  <br>生成式推荐广泛采用复杂的学习型量化构建 Semantic ID，而无需训练的 SimHash 长期被认为因离散化损失而性能劣势明显。作者揭示该差距实则源于 SimHash 与自回归解码的结构失配，并提出两阶段框架 FLASH，通过并行解码与显式语义对齐充分激活免训练 SimHash 词表化方案的潜力。实验表明 FLASH 无需训练分词器即可在多个数据集达到 SOTA，在冷启动场景下泛化性更强，且语义对齐机制在多种范式间均具有普适有效性。

- **[Trie-Aware Transformers for Generative Recommendation](https://openreview.net/forum?id=oxoJ8MqY3p)** — `📎 Adjacent` · _Zhejiang University (ZJU) · Alibaba Group_
  <br>现有基于层次化物品分词的生成式推荐（GR）常将物品 token 展平为线性序列输入传统 Transformer，忽略了前缀树（trie）背后的拓扑结构。论文提出模型无关、无超参数的 TrieRec，通过两种位置编码向 Transformer 注入结构归纳偏置：trie-aware absolute positional encoding 聚合节点深度、祖先与后代等局部结构上下文，topology-aware relative positional encoding 则将成对结构关系注入自注意力以捕获拓扑语义相关性。在三个代表性 GR 骨干模型与四个真实数据集上的实验表明，TrieRec 平均取得了 8.83% 的性能提升。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（5 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[Bridging Textual Profiles and Latent User Embeddings for Personalization](https://openreview.net/forum?id=Q8GtLJQni3)** — `📎 Adjacent` · _University of Notre Dame · Google / DeepMind_
  <br>个性化系统中，有监督隐式用户嵌入利于检索却缺乏可解释性，而文本用户画像可解释性强却因缺少直接监督难以针对下游效用优化。论文提出强化学习框架 BLUE，利用画像 LLM 基于用户历史生成文本画像，并以嵌入模型提供奖励来拉近正样本、推远负样本，同时引入基于下一物品预测的文本空间监督信号以兼顾检索与语言个性化。在 Amazon Reviews 2023 与 Google Local Reviews 上的实验表明，BLUE 提升了零样本跨域检索表现并增强了个性化问答上下文效用，但在部分域内设定下传统推荐器仍占优。

- **[CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](https://openreview.net/forum?id=YNBa2nmHd0)** — `📎 Adjacent` · [`arXiv:2612.04785`](https://arxiv.org/abs/2612.04785) · _SK Telecom · KAIST_
  <br>跨域推荐受限于用户重叠度低及严格的跨服务数据隔离约束，往往缺乏足够的跨域监督信号。作者提出面向非重叠用户场景的框架 CURE：先构建基于 Agent 的流程，利用用户源域历史生成目标域伪监督数据；再通过用户级联合归一化耦合域内与跨域梯度更新，以可靠的域内信号校准合成跨域更新。理论证明用户级耦合能在不完美伪监督下稳定策略更新，Amazon Reviews 与 MovieLens 实验及在线 A/B 测试表明，CURE 在提升域内表现的同时实现跨域 CTR 显著提升 56%。

- **[Mult-DPO: Multinomial Direct Preference Optimization for Recommender Systems](https://openreview.net/forum?id=pPtVAJIWRY)** — `📎 Adjacent` · [`arXiv:2606.10078`](https://arxiv.org/abs/2606.10078) · _Netflix · Netflix Research · University of Virginia (+1)_
  <br>标准 DPO 面向成对偏好，而推荐反馈常为集合级偏序，若直接推广至 Plackett–Luce (PL) 模型会因排列边缘化而导致计算不可行。为此作者提出 Mult-DPO，基于多项式奖励模型导出无需强化学习的闭式 DPO 目标函数，并证明其为精确边缘化 PL-DPO 损失的可计算上界。文中进一步刻画了正负样本权重比对该上界紧度的影响，并将框架拓展至支持多偏好层级的分组设定。

- **[PRISMIC: Reconstructing User Preference via Intent Decomposition and Consolidation](https://openreview.net/forum?id=EHpJIOSRSH)** — `📎 Adjacent` · _KAIST_
  <br>序列推荐缺乏显式查询且用户历史中多种意图交织，现有压缩单向量或 LLM 直接生成的查询往往过于宽泛而与检索弱对齐。论文提出 PRISMIC，先从多维历史信号生成多个候选查询，再利用基于 NDCG 检索奖励的 GRPO 训练 LLM 整合器将相关信号聚合成单一意图查询，随后将该整合查询作为语义监督信号蒸馏至轻量级用户编码器以实现推理阶段的无 LLM 高效检索。在四个真实数据集上的实验表明，PRISMIC 稳定超越强基线，消融实验也证实性能增益源于多信号意图整合与编码器蒸馏。

- **[Stable and Granular Policy Optimization for Generative Recommendation](https://openreview.net/forum?id=KqTAFaifPA)** — `📎 Adjacent` · _Alibaba Group · Northwestern Polytechnical University · Southeast University (+2)_
  <br>将组基 RL 引入生成式推荐时，token 级方法（如 GRPO）训练稳定性差，而序列级方法（如 GSPO）对 token 均匀加权又忽视了不同 token 的异质作用。为此作者提出 SGPO，在保持序列级比率以稳定优化的同时注入细粒度 token 优势，依据对数概率与奖励符号在正轨迹中强化高置信 token、在负轨迹中严厉惩罚以促探索，并利用自适应缩放因子控制重塑优势的方差。在两个公开基准与十亿级工业数据集上 SGPO 一致超越六种强 RL 基线，商业平台在线 A/B 测试实现 CTR 提升 2.36% 与广告收入增长 1.95%。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（2 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[Causal Representation Learning for Generalisable Recommendation](https://openreview.net/forum?id=ub2HuIm8hN)** — `📎 Adjacent` · [`arXiv:2605.27043`](https://arxiv.org/abs/2605.27043) · _University of Warwick · Spotify · University of Tartu (+1)_
  <br>推荐日志受部署策略、历史行为与平台过滤混杂，导致训练分布与线上候选打分分布存在显著偏移，使离线指标难以可靠预测线上表现。作者从因果表征学习（CRL）出发，提出信息论解耦准则以从表征中剔除依赖混杂因子的非因果信息，并推导可仅凭观测日志优化的变分下界，在不增加推理延迟的前提下兼容任意监督模型。在 Spotify 百万级用户的生产排序器在线 A/B 测试、合成数据及 KuaiRand 半合成数据上，该方法虽与基线离线表现相近，但在分布偏移与线上听众参与度上取得显著增益。

- **[Towards Pareto Optimality in Popularity Debiasing for Generative Recommender Systems](https://openreview.net/forum?id=xfHw2Qn1GR)** — `📎 Adjacent` · _Hong Kong Polytechnic University (PolyU) · Central South University · National Super Computing Center in Tianjin (+3)_
  <br>生成式推荐（GR）同样深受流行度偏差困扰，而既有去偏方法直接迁移收效甚微且其内在成因尚未明晰。作者从理论层面剖析出偏差源于 token 级优化缺陷与物品词表化无差异性的叠加，并据此提出 Ghost 框架，通过设计非对称非似然优化与骨架基础词表化实现协同去偏。在三个数据集上对比多个 SOTA 基线的实验表明，Ghost 在仅带来轻微整体效用下降的代价下显著缓解了流行度偏差并提升了推荐公平性。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（2 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[ARES: How Reliable Are LLM User Simulators for Recommender A/B Testing?](https://openreview.net/forum?id=4zC2OLTIPd)** — `🤖 Core-Agent` · _Tencent · Tencent PCG BigData · Tencent AI Lab (+1)_
  <br>该研究关注基于 LLM 的 User Simulator 在推荐系统评估中的可信度问题。论文围绕 ARES 框架探究 LLM 用户模拟器用于推荐系统在线 A/B 测试模拟时的可靠性与评估偏差。（官方索引暂缺原文摘要）

- **[ShopGym: An Integrated Framework for Realistic Simulation and Scalable Benchmarking of E-Commerce Web Agents](https://openreview.net/forum?id=T78ZNu4RMq)** — `🤖 Core-Agent` · _North Carolina State University · Shopify · NC State University_
  <br>电商 Web Agent 评测长期面临真实商城不可复现与手工沙盒场景单一的两难困境，缺乏兼顾高保真与可扩展的基准构建方案。作者提出集成框架 ShopGym，由负责将真实站点转化为可重置、可审查沙盒店铺的 ShopArena，以及基于店铺目录、导航与策略生成七类技能任务的 ShopGuru 组成。跨越 6 个沙盒店铺与 224 个任务的结构及行为验证显示，合成店铺保留了真实商城的关键结构属性与 Agent 失败模式，且每生成 1 个新店铺成本仅约 60 美元。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（5 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[Is Your LLM-as-a-Recommender Agent Trustable? LLMs' Recommendation is Easily Hacked by Biases (Preferences)](https://openreview.net/forum?id=7MpLcC0zEL)** — `🤖 Core-Agent` · [`arXiv:2603.17417`](https://arxiv.org/abs/2603.17417) · _HKUST · National University of Singapore (NUS)_
  <br>LLM 作为推荐 Agent 广泛用于论文审稿、电商推荐与招聘等高价值筛选任务，但其面对上下文偏见时的可靠性仍缺乏系统检验。论文构建了涵盖上述三大领域的基准 BiasRecBench，并设计带校准质量间隔的偏见合成流水线，在可控优劣差距下注入符合语境的逻辑偏见以诱发模型漏洞。对 Gemini-2.5/3-pro、GPT-4o、DeepSeek-R1 及小规模模型的评测发现，即便具备识别真值的推理能力，Agent 仍极易屈服于注入偏见，亟需针对性的对齐策略。

- **[Self-EvolveRec: Self-Evolving Recommender Systems with LLM-based Directional Feedback](https://openreview.net/forum?id=OBBrMRbMXq)** — `🤖 Core-Agent` · [`arXiv:2602.12612`](https://arxiv.org/abs/2602.12612) · _KAIST · Huawei · Roblox_
  <br>传统神经架构搜索受限于人工先验搜索空间，而现有 LLM 代码演化框架仅依赖 NDCG 等标量指标，缺乏定性失败洞察与定向改进指导。为此提出 Self-EvolveRec，通过结合提供定性批评的 User Simulator 与负责定量内部诊断的 Model Diagnosis Tool 构建定向反馈闭环，并引入诊断工具与推荐模型的协同演化策略使评估标准随架构动态演进。广泛实验表明，Self-EvolveRec 在推荐性能与用户满意度上均显著超越 SOTA 的 NAS 及 LLM 代码演化基线。

- **[ALIGN-Rec: Continual Recommendation under Heterogeneous Unlearning Requests](https://openreview.net/forum?id=L8dS5AKSwG)** — `📎 Adjacent` · _UTS · Amazon · The Education University of Hong Kong_
  <br>现有持续推荐方法无法擦除指定交互，而离线推荐遗忘方法在后续增量更新中易通过共享用户—物品表征重新激活已删信号，引发协同信号再生。为此，论文提出模型无关的在线框架 ALIGN-Rec 及其基于随机曲率草图与自适应摘要选择的优化器 CARE，用于处理交错的学习与遗忘请求。该框架通过追踪低秩曲率代理识别保留与遗忘子空间并构建紧凑摘要，在维持保留效用的同时沿遗忘方向抑制已删信号，并提供了相应理论保证。多数据集、多遗忘粒度与流式设定的实验验证了该方法的有效性。

- **[AdaSRU: Adaptive Source-Free Recommendation Unlearning via Gradient-Constrained Optimization](https://openreview.net/forum?id=CsOU0pWrTZ)** — `📎 Adjacent` · _China University of Petroleum · Harvard Medical School · Qufu Normal University (+6)_
  <br>现有推荐遗忘（RU）方法通常依赖原始保留数据来恢复效用，但在隐私受限、存储受限或第三方部署下难以获取源数据。作者提出自适应无源推荐遗忘方法 AdaSRU，利用已训练模型的一阶最优性条件，结合遗忘数据与 Adam 等优化器的平方梯度累积量估算不可见的保留数据梯度，进而将遗忘建模为受该估算梯度约束的自适应优化问题以平衡遗忘目标与效用保持。理论证明该方法收敛至近似 Pareto 平稳解，三个真实数据集实验表明 AdaSRU 在遗忘效果与推荐精度上均表现优异。

- **[TRACER: Token ReAssignment for Concept ERasure in Generative Recommendation](https://openreview.net/forum?id=BLjqETYrTI)** — `📎 Adjacent` · [`arXiv:2606.07688`](https://arxiv.org/abs/2606.07688) · _Walmart Tech · UMass Lowell · Walmart (+4)_
  <br>生成式推荐依赖抽象的 Semantic ID (SID) 序列，由于遗忘物品与保留物品常共享 SID，直接套用 LLM 概念遗忘方法会严重破坏正常推荐效用。为此提出基于 token 重分配的端到端概念遗忘框架 TRACER，不再粗暴压制共享 SID，而是将待遗忘概念相关物品重分配至替代 token，同时引入一致性正则项以维持保留物品间的语义连贯性。在真实推荐数据集上的实验表明，TRACER 在有效擦除目标概念的同时，大幅优于现有遗忘基线并更好地保留了推荐性能。
