# 🤖 全三轨 Core-Agent 推荐论文合体总览（顶会 + ICLR 2027 + arXiv 2026）

> 一页汇总 **2026 六大顶会（63 篇）+ ICLR 2027 高分（6 篇）+ 去重后 arXiv 2026（135 篇）** 全部 **204 篇 `Core-Agent`** 论文，每篇附 3–4 句中文要点 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 用户状态与长期记忆（25 篇）](#t1)
  - [🛠️ 规划、工具调度与对话 Agent（78 篇）](#t2)
  - [🧬 生成式推理与 Semantic ID（7 篇）](#t3)
  - [🎯 RL 后训练、奖励与信用分配（8 篇）](#t4)
  - [⚖️ 因果推断、去偏与反事实推荐（2 篇）](#t5)
  - [📊 用户模拟、沙盒与评测基准（41 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全隐私（43 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [用户状态与长期记忆 / User State & Lifelong Memory](#t1) | 25 | 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。 |
| 🛠️ | [规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents](#t2) | 78 | 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [生成式推理与 Semantic ID / Generative Reasoning & Semantic ID](#t3) | 7 | 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。 |
| 🎯 | [RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment](#t4) | 8 | 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。 |
| ⚖️ | [因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec](#t5) | 2 | 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。 |
| 📊 | [用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation](#t6) | 41 | 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy](#t7) | 43 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。 |

### 📐 会议 × 主题分布速览

| 主题 | SIGIR '26 | KDD '26 | WWW '26 | RecSys '26 | ICLR '26 | NeurIPS '26 | ICLR '27* | arXiv '26 | **合计** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 💾 [用户状态与长期记忆](#t1) | 1 | 2 | 1 | 0 | 0 | 0 | 2 | 19 | **25** |
| 🛠️ [规划、工具调度与对话 Agent](#t2) | 4 | 5 | 4 | 12 | 1 | 2 | 0 | 50 | **78** |
| 🧬 [生成式推理与 Semantic ID](#t3) | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 5 | **7** |
| 🎯 [RL 后训练、奖励与信用分配](#t4) | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 6 | **8** |
| ⚖️ [因果推断、去偏与反事实推荐](#t5) | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | **2** |
| 📊 [用户模拟、沙盒与评测基准](#t6) | 3 | 1 | 4 | 4 | 0 | 2 | 4 | 23 | **41** |
| 🛡️ [离线自进化、Agentic Web 与安全隐私](#t7) | 1 | 1 | 0 | 8 | 0 | 2 | 0 | 31 | **43** |
| **合计** | **10** | **9** | **11** | **25** | **2** | **6** | **6** | **135** | **204** |

> _注：`ICLR '27*` 为 2026-12-19 处于 Active 在审状态且审稿均分 `>= 2.60`（1–4 分制）的高分投稿，尚未公布终审录用结果。_

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 用户状态与长期记忆 / User State & Lifelong Memory（25 篇）

> 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。

- **[PEARL: Profile-based Explainable Agent for Edge LLM Recommendation via Latent Decomposition](https://doi.org/10.1145/3805712.3809957)** — `SIGIR-2026` · _Sungkyunkwan University_
  <br>针对 2B 级端侧 LLM 存在显著用户行为差异、单一模型难以泛化的问题，作者提出基于画像的可解释推荐智能体 PEARL，用于选出最优端侧模型并给出解释。其核心方法 ELD 将各模型的画像对齐指纹映射至低相关性共享潜空间，实现画像到模型的直接匹配与可解释对齐。在 PersonaLens 数据集上，PEARL 在 TSD 与 TMD 任务上均超越最佳固定单模型 0.11 并缩减约 34%–35% 的 Oracle 上界差距，消融验证了 Top-1 潜维度的关键归因作用。

- **[Collaborative Memory Augmentation for Generative Recommendation](https://doi.org/10.1145/3770855.3818179)** — `KDD-2026` · [`arXiv:2608.01315`](https://arxiv.org/abs/2608.01315) · _Renmin University of China (RUC) · ByteDance_
  <br>现有生成式推荐主要在受限参数空间内建模单用户序列，未能显式融合跨用户协同信号。OMEGA 框架通过可学习查询 token 将用户行为蒸馏为紧凑表征并构建外部协同记忆库以降低存储开销。其设计结合序列级与目标级相似度的目标感知检索，再利用门控交叉注意力自适应融合外部记忆与局部上下文。多真实数据集实验显示 OMEGA 显著超越先进生成式基线。

- **[ScienceDB AI: An LLM-Driven Agentic Recommender System for Large-Scale Scientific Data Sharing Services](https://doi.org/10.1145/3770855.3818479)** — `KDD-2026` · [`arXiv:2601.01118`](https://arxiv.org/abs/2601.01118) · _Chinese Academy of Sciences (CAS)_
  <br>科学数据集蕴含复杂领域知识，传统协同过滤难以精准匹配科研意图。ScienceDB AI 是基于 LLM 的 Agent 推荐系统，集成科研意图感知器、多轮对话记忆压缩器，以及采用两阶段检索并附带 CSTR 可信引用标识的 Trustworthy RAG 框架。在超千万数据集上的评测显示，其离线指标较强基线提升逾 30%，线上 CTR 较关键词搜索提升超 200%。

- **[AgentDR: Dynamic Recommendation with Implicit Item-Item Relations via LLM-based Agents](https://doi.org/10.1145/3774904.3792304)** — `WWW-2026` · _University of Illinois Chicago · Amazon · University of Michigan_
  <br>现有基于智能体的推荐方法常出现虚构物品的幻觉且难以应对全库排序，而传统 ID 推荐器又难以挖掘数据中隐含的物品替代与互补关系。AgentDR 框架将全库排序交由可扩展的传统推荐工具完成，同时发挥 LLM 的常识推理能力，一方面依个性化工具适配度融合多路工具输出，另一方面基于用户历史推理替代与互补关系以增强相关性。在三个公开杂货数据集上的实验表明，AgentDR 实现了优异的全库排序效果（较底层工具平均提升两倍），并提出了一种兼顾语义对齐与排序正确性的 LLM 评测指标。

- **[How Can Recommendation Feedback Evolve Agent Memory?](https://openreview.net/forum?id=3aOcfmRo96)** — ⭐ **2.67** (`2;2;4`) · `ICLR-2027 (Under Review)` · [`arXiv:2609.37544`](https://arxiv.org/abs/2609.37544)
  <br>内容生成 Agent 接收的推荐系统点击、转化等反馈具有延迟、噪声、策略混杂及多记忆协同归因难等特点，使基于即时反馈或语义检索的传统记忆更新失效。论文提出受延迟推荐反馈驱动的外部记忆演化框架 TIDE 及度量指标 MEG，将记忆视为容量受限的经验种群，先以时间与语义信用分配评估上下文适应度，再依生成引用分配责任信用，进而执行强化、交叉、变异与淘汰操作。在电商营销生成 Agent 上，TIDE 离线回放实现 +7.75 百分点 MEG 增益，线上 A/B 显著提升 UCTR 与激活率，并在延迟标签基准取得最优误差与 MEG。

- **[Know Me To Recommend Me: Personalized Recommendation from Long-Term Human-MLLM Assistant Interactions](https://openreview.net/forum?id=agK22lRpG8)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>个人 MLLM 助手需从漫长日常交互中稀疏、隐晦且演化的多模态线索里发掘用户偏好以完成推荐，但现有前沿 MLLM 在长历史偏好还原与检索查询转化上表现欠佳。论文提出探索日常人机助手交互推荐的新范式 LIP-Rec，并构建大规模基准 PersonaRec，涵盖三大领域 21 个子域的 200 个画像、超 3 万人工精修候选物品及每人长达 83.5K 的日常多模态交互序列；同时提出轻量基线方法 Yo'Rec 以增强开源 MLLM 的长历史偏好提取与检索能力。实证结果表明，Yo'Rec 有效提升了开源 MLLM 在 PersonaRec 上的推荐效果。

- **[GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of Adversarial Promotions in LLM-Based Recommendation](https://arxiv.org/abs/2611.22274)** — `arXiv-2026` · `2026-11-17` · `arXiv:2611.22274` · _UNSW Sydney · Monash University · Macquarie University (+1)_
  <br>LLM 推荐系统以文本作为主要推理媒介，使得针对性的对抗推广操纵更易实施且难以察觉，而现有检测方法多呈静态、一次性且缺乏可解释性。针对这一安全空白，GuardAgent 首次系统性研究了面向 LLM 推荐的推广攻击检测，构建了基于“感知—行动—反思—记忆”循环的 Agentic 检测框架。不同于传统静态检测器，该框架能够持续学习并自演化以适配未见威胁模式，同时输出可解释的推理轨迹与判定结果。在真实数据集上的大量实验表明，GuardAgent 取得了 SOTA 级别的泛化检测性能，为可信推荐平台提供了防护基础。

- **[Memory-Aware Multi-Agent Architecture with LLM-based Orchestration for Conversational Recommendation](https://arxiv.org/abs/2611.08718)** — `arXiv-2026` · `2026-11-05` · `arXiv:2611.08718`
  <br>对话推荐系统常割裂用户会话且仅孤立使用 LLM，难以在系统层面融合长期记忆、检索与决策以捕捉演化意图。该研究提出记忆感知的 Multi-Agent 编排架构，由 LLM 统筹意图精炼、查询构建与交互流控，并将长期记忆作为核心要素同时驱动路由与语义查询生成。此外，针对 LLM 重排虽未提升 Hit@K 但改善一致性的现象，作者提出了语义一致性指标 SCS。在 Amazon Reviews 上的跨会话与多轮实验表明，长期记忆可弥合高达 63% 的显式查询差距，监督式编排使用户接受度提升 28.9 个百分点。

- **[Agent Memory as Recommendation: Recommender-System Design for Long-Term Memory of LLM Agents](https://arxiv.org/abs/2610.34673)** — `arXiv-2026` · 🏛️ `2026-10-26` · `arXiv:2610.34673` · _Fudan University_
  <br>跨会话服务的 LLM Agent 需在有限上下文与成本预算下，从庞大记忆库中挑出多会话问题所需的全部证据。研究将其形式化为有预算的 slate recommendation，提出复用候选生成、排序学习与 slate 构建且免 LLM 调用的 AgentMemRec 框架。通过级联完备性分解，该框架在 LongMemEval 多会话任务上超越 A-Mem、HippoRAG 2 等基线 10 至 31 个百分点。同时，其服务成本比 64 次调用的 LLM 重排器低 3.2 倍，并在 LoCoMo 上免写入调用超越 Mem0 与 Zep。

- **[AgentWebRec: Compact Evidence Fusion over the Agent Web for Personalized Recommendation](https://arxiv.org/abs/2610.01705)** — `arXiv-2026` · 🏛️ `2026-10-01` · `arXiv:2610.01705` · _Beihang University · HKUST_
  <br>在“用户—Agent Web—平台”新通路中，证据分散于互不透明的个人 Agent 中，受限于有限查询且存在高噪声与语义异构，使传统集中式训练难以适用。研究将该问题重构为有限预算下的任务时证据获取与融合，提出保持记忆本地化的 AgentWebRec 框架。针对单次决策，框架融合平台物品语义与目标用户 Agent 私有记忆，并在本地证据不足时有条件查询邻近用户 Agent 获取互补偏好。在四个 InstructRec 数据集上，AgentWebRec 持续超越基线模型，消融实验亦验证了各层证据的互补增益。

- **[ReMem: Rethinking Perception and Memory in Long-Context Recommendation Agents](https://arxiv.org/abs/2609.37311)** — `arXiv-2026` · 🏛️ `2026-09-29` · `arXiv:2609.37311` · _Hong Kong Polytechnic University (PolyU) · Nanyang Technological University (NTU)_
  <br>现有用户侧推荐 Agent（RecAgents）受困于解析原始 HTML 导致的脆弱物品感知，以及面对超长用户历史与多步轨迹时的低效长上下文推理。ReMem 框架以截取物品页截图并调用 OCR 工具生成结构化文本证据替代脆弱的 HTML 解析，增强多模态感知。为处理超长历史，框架采用分块顺序更新策略以线性开销维护定界文本记忆，并设计融合推荐信号与任务指标的多记忆 GRPO 算法训练更新器。在三个 Amazon 衍生数据集与受控检索后协议下，ReMem 在搜索、排序与评判任务上相比最强基线平均取得 7.58% 的相对提升。

- **[AtomRec: Evolving Atomic Memory for Agentic Recommendation](https://arxiv.org/abs/2609.04882)** — `arXiv-2026` · 🏛️ `2026-09-04` · `arXiv:2609.04882` · _Xiaohongshu · Xi’an Jiaotong-Liverpool University · Peking University (PKU) (+2)_
  <br>现有 Agentic 推荐记忆机制常将用户与物品信息压缩为粗糙摘要并以标量协同边连接，难以保留细粒度偏好阶段或在兴趣演化时检索可解释证据。论文提出具备演化原子级协同记忆的 AtomRec 框架，将用户与物品记忆表征为结构化原子单元并建立跨记忆语义链接。面对新交互，AtomRec 动态演化相关历史字段，并在推荐阶段检索关联记忆组成的多跳证据路径而非孤立邻居摘要，为排序提供协同信号支撑。在四个公开基准数据集上的实验表明，AtomRec 稳定超越现有 Agentic 及记忆增强基线，各项指标平均相对提升约 8.5%。

- **[Agents as Knowledge Integrator and Utilizer in Multimodal Recommendation](https://arxiv.org/abs/2608.29410)** — `arXiv-2026` · 🏛️ `2026-08-29` · `arXiv:2608.29410` · _University of Hong Kong (HKU) · BIT · Peking University (PKU) (+2)_
  <br>现有基于多模态特征注入或模态相似度建图的方法常忽略与推荐目标的对齐，难以消除内容语义与用户行为间的鸿沟。论文提出双智能体协同的 AgentMMRec 框架，先联合行为与多模态内容生成知识并转化为图结构与模型表征，再执行推荐而非直接用于特征增强或纯重排。Integrator Agent 从交互与内容中推断偏好及属性存入可复用记忆，Utilizer Agent 据此在冻结记忆下优化模态物品图、构建行为感知同构图并重排候选列表。三个 Amazon 多模态数据集实验证明，AgentMMRec 在 Recall 与 NDCG 上持续领先近年基线，且在稀疏及冷启动下有效并可迁移至现有骨干。

- **[When Memory Takes Gradients: Collaborative Vector Memory for Agentic Recommender Systems](https://arxiv.org/abs/2608.26895)** — `arXiv-2026` · `2026-08-27` · `arXiv:2608.26895` · _Shenzhen Technology University_
  <br>现有 Agentic 推荐依赖 LLM 逐次重写文本记忆，难以利用全量历史且易丢失细粒度协同相似度。CoVeMem 将协作核心向量化，以冻结的 LightGCN 用户/物品状态构建记忆库，推理时由候选集检索相关历史状态作为软词元，配合轻量文本画像输入 LLM。通过对比语义对齐与掩码候选列表式协同训练，模型学会读取向量状态并以是/否判别方式评分，使记忆真正具备可微性。在四项指令推荐基准中，CoVeMem 在 19/20 指标单元上持平或超越最强文本记忆基线，且彻底省去了逐轮记忆维护的 LLM 调用。

- **[Enhancing Group Recommendation with Memory-Augmented Reasoning in LLM Agent](https://arxiv.org/abs/2608.21939)** — `arXiv-2026` · 🏛️ `2026-08-22` · `arXiv:2608.21939` · _Capital Normal University · University of Queensland (UQ)_
  <br>现有基于 LLM 的群组推荐多将交互历史视为静态文本，忽略了群组与个人偏好的动态演化，且缺乏对群组共识形成过程的显式建模。论文提出包含记忆与推理双模块的 LLM 智能体 AGR，利用基于 token 的哈希表动态执行历史交互的插入、更新、检索、遗忘及画像摘要。基于检索到的动态画像，推理模块依次完成兴趣收集、共识精炼、多维评估与可解释推荐生成，并采用 SFT 结合 GRPO 的强化微调（RFT）范式协同优化模块调度。LastFM 与 Douban 数据集实验显示，AGR 在推荐准确率与可解释性上均显著超越现有 SOTA 方法。

- **[Mitigating Matthew Effect: Multi-Hypergraph Boosted Multi-Interest Self-Supervised Learning for Conversational Recommendation](https://arxiv.org/abs/2607.18609)** — `arXiv-2026` · `2026-07-21` · `arXiv:2607.18609`
  <br>现有缓解推荐系统马太效应的方法多局限于静态场景，难以应对 CRS 中随动态反馈循环愈发显著的长尾曝光失衡。为此，该工作提出多超图增强的多兴趣自监督学习框架 HiCore，用于抑制动态交互中的马太效应。HiCore 构建了面向物品、实体和词汇的多通道超图集合，以充分学习用户多层次兴趣表征。在四个 CRS 数据集上的实验表明，HiCore 取得了新的 SOTA 性能，有效缓解了马太效应。

- **[RecGPT-V3 Technical Report](https://arxiv.org/abs/2607.15591)** — `arXiv-2026` · `2026-07-17` · `arXiv:2607.15591`
  <br>大规模 LLM 推荐面临历史重算、标签映射有损与显式推理高延迟瓶颈。淘宝提出有状态混合模态模型 RecGPT-V3，联合自然语言与 Semantic ID（SID）进行推理与物品锚定。它借助 Memory Hub 演化记忆、混合基座及 Latent Intent Reasoning，将建模算力降 55.8%、输出 token 成本降 200 倍。淘宝“猜你喜欢”A/B 测试取得 GMV +3.97%、CTR +1.00%，且端到端资源消耗降低 52.4%。

- **[Seeing and Reflecting: Multimodal Memory-Enhanced Agent Collaboration for Recommendation](https://arxiv.org/abs/2607.07108)** — `arXiv-2026` · 🏛️ `2026-07-08` · `arXiv:2607.07108` · _Tsinghua University · USTC · Peking University (PKU) (+3)_
  <br>现有基于 LLM 的 Agentic 推荐受限于纯文本输入与粗粒度记忆更新，易丢失视觉证据并受困于语义噪声与偏好漂移。MMEACR 框架提出双轨多模态记忆增强的协同架构，将可解释智能体推理与细粒度多模态匹配解耦。推理轨由协同的用户与物品记忆 Agent 经属性引导的强化与反思机制维护持久多模态记忆，匹配轨则基于交互叙事与物品图像构建多模态嵌入记忆，最终通过加权倒数排名融合生成鲁棒排序。三个真实领域实验显示，MMEACR 优于强力 LLM 与 Agent 基线，在视觉驱动场景下增益尤为突出。

- **[Autonomous Information Seeking: A Roadmap for Agentic Recommender Systems](https://arxiv.org/abs/2607.04433)** — `arXiv-2026` · 🏛️ `2026-07-05` · `arXiv:2607.04433` · _National University of Singapore (NUS) · Polytechnic University of Bari · Renmin University of China (RUC) (+1)_
  <br>随着 LLM 智能体深度融入推荐系统，推荐范式正由静态排序流水线向具备推理、规划与行动能力的自主交互系统演进，急需系统性梳理。该综述提出按自主性等级划分的统一分类体系，深入剖析了智能体辅助推荐、智能体即推荐者与智能体即用户模拟器三大范式，并全面总结了画像、记忆、Tool Use、工作流与优化机制等架构设计。文章进一步检视了自动化指标、LLM 评判与模拟评估在轨迹评测、贡献分析及 User Simulator 校准上的局限。最后综述指明终身用户建模、多模态对齐、可控性、可信隐私与可扩展效率等开放挑战，为自主推荐智能体奠定了研究路线图。

- **[Agentic Recommender System with Hierarchical Belief-State Memory](https://arxiv.org/abs/2605.14401)** — `arXiv-2026` · `2026-05-14` · `arXiv:2605.14401`
  <br>现有记忆增强 LLM 推荐 Agent 采用扁平记忆，易混淆瞬时信号与稳定偏好，且缺少记忆演化机制。作者提出框架 MARS，将推荐视为部分可观测问题，构建由事件记忆、可追踪偏好记忆与叙事画像记忆组成的三层信念状态。MARS 设计了包含提取、强化、弱化、巩固、遗忘与重合成的完整生命周期，并由 LLM 规划器自适应调度。在四个 InstructRec 领域上，MARS 均取得 SOTA，HR@1 与 NDCG@10 平均领先最强基线 26.4% 和 10.3%。

- **[RRCM: Ranking-Driven Retrieval over Collaborative and Meta Memories for LLM Recommendation](https://arxiv.org/abs/2605.07129)** — `arXiv-2026` · 🏛️ `2026-05-08` · `arXiv:2605.07129` · _The University of Texas at Austin · UIUC · University of Illinois Chicago (+2)_
  <br>LLM 推荐融合异构证据时，静态检索与固定提示易致上下文过载或信息丢失。作者提出 RRCM 框架，将协同与元数据记忆统一为自然语言接口，使模型从轻量历史出发自主决定直接推荐或按需检索推理。策略通过排序结果奖励结合 GRPO 优化，直接以最终 top-k 推荐质量驱动检索决策。实验证明 RRCM 显著优于传统及各类 LLM 基线。

- **[AgenticRS-Architecture: System Design for Agentic Recommender Systems](https://arxiv.org/abs/2603.26085)** — `arXiv-2026` · 🏛️ `2026-03-27` · `arXiv:2603.26085` · _Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>针对固定召回排序流水线的僵化局限，作者设计覆盖工业推荐全生命周期的架构 AutoModel。系统设立分别负责模型训练、特征演化与性能实验的 AutoTrain、AutoFeature 与 AutoPerf 三大智能体，并经共享知识层协同记忆。案例研究证明，paper autotrain 打通了论文解析、代码生成至规模化训练对比的闭环，大幅降低方法迁移成本。

- **[AMEM4Rec: Leveraging Cross-User Similarity for Memory Evolution in Agentic LLM Recommenders](https://arxiv.org/abs/2602.08837)** — `arXiv-2026` · `2026-02-09` · `arXiv:2602.08837` · _VinUniversity_
  <br>现有 Agentic LLM 推荐系统受限于参数微调低效、上下文长度及幻觉风险，且常忽视对隐式偏好建模至关重要的协同过滤（CF）信号。论文提出 AMEM4Rec，将抽象的用户行为模式存入全局记忆池，通过关联相似历史记忆并迭代演化强化跨用户共享模式，从而无需预训练 CF 模型即可端到端感知协同信号。在 Amazon 与 MIND 数据集上的实验表明，AMEM4Rec 持续超越主流 LLM 推荐基线。

- **[From Atom to Community: Structured and Evolving Agent Memory for User Behavior Modeling](https://arxiv.org/abs/2601.16872)** — `arXiv-2026` · `2026-01-23` · `arXiv:2601.16872` · _Hefei University of Technology_
  <br>面对点击等隐式行为，现有 Agent 记忆多采用单一非结构化文本摘要并简单覆写，易混淆多元兴趣、引发遗忘且缺乏协同信号。论文提出结构化演化记忆框架 STEAM，将用户偏好拆解为带显式行为链接的原子记忆单元，通过跨用户聚类生成社区原型记忆传播协同信号，并设计整合与新形成机制实现自适应演化。在三个真实数据集上的实验证明，STEAM 在推荐精度、模拟保真度与多样性上均大幅领先基线。

- **[MemRec: Collaborative Memory-Augmented Agentic Recommender System](https://arxiv.org/abs/2601.08816)** — `arXiv-2026` · 🏛️ `2026-01-13` · `arXiv:2601.08816`
  <br>现有推荐 Agent 孤立维护语义记忆而丢弃协同信号，直接注入又易致上下文过载与算力瓶颈。MemRec 解耦记忆管理与推理，由轻量模型 LM_Mem 后台合成动态协同记忆图，仅向后端大模型 LLM_Rec 输送蒸馏后的高信号上下文。四项基准测试证实 MemRec 取得 SOTA 性能。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（78 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[A Standardized Re-evaluation of Conversational Recommender Systems on the ReDial Dataset](https://doi.org/10.1145/3805712.3808573)** — `SIGIR-2026` · [`arXiv:2605.13053`](https://arxiv.org/abs/2605.13053) · _University of Stavanger_
  <br>ReDial 基准常因预处理、真值定义与 LLM 底座差异导致各 CRS 研究难以公平对比。作者在统一标准下重评七种代表性 CRS 方法，发现 Recall@1 存在“粒度鸿沟”、近 50% 准确率来自“重复捷径”，且性能增益更多源于 LLM 底座而非架构创新。用户效用评测进一步表明传统召回高估了实际对话效果，工作据此建立了注重交互效率与新颖性的透明基线。

- **[Building a Production Shopping Agent at Scale](https://doi.org/10.1145/3805712.3808408)** — `SIGIR-2026` · _Amazon_
  <br>将对话式购物智能体部署至大规模生产环境，需同时满足准确率、延迟、可靠性与成本等严苛约束。作者总结在亚马逊一年期生产购物智能体的实践，通过融合智能体推理、生产感知检索、工具编排与系统优化，使单一智能体在高并发流量下统一支持商品发现、购物问答与智能体行动。该实践证实 LLM 智能体可在亚马逊量级稳定运行，并为工业搜推系统提供了可落地的架构设计原则。

- **[Multi-Agentic Recommender Systems: Foundations, Perspectives, and Lessons from Large Scale Deployments in eCommerce](https://doi.org/10.1145/3805712.3808643)** — `SIGIR-2026` · _Walmart · Polytechnic University of Bari_
  <br>面对需要多步推理、工具调用（Tool Use）与交互式决策的复杂推荐场景，本专题教程（Tutorial）系统阐述了基于 LLM 与多智能体协同的多智能体推荐系统（Multi-Agentic RecSys）。教程首先梳理生成式推荐向智能体范式演进的理论脉络，随后综述工业界大规模电商场景中的主要落地方向、可复用设计模式与智能体编排框架。最后，通过覆盖需求界定、数据构建、建模、部署及监控的全生命周期项目实战演练，为信息检索与推荐系统的工业级智能体落地提供可操作的实践经验。

- **[When and How to Ask: Dynamic Preference Elicitation Strategies for Conversational Recommendation](https://doi.org/10.1145/3805712.3809624)** — `SIGIR-2026` · [`arXiv:2607.06765`](https://arxiv.org/abs/2607.06765) · _University of Sheffield_
  <br>现有对话式推荐多静态询问物品属性，而询问时机及属性与物品式诱导如何随对话阶段动态演化仍缺乏探究。作者实证揭示了早期宜用属性提问、后期偏好收敛宜用物品诱导的阶段规律，构建并开源含细粒度诱导标注的 InPE 数据集，进而提出混合专家策略模型 COPE。离线评测证实上下文动态诱导有益对话推荐，策略分析亦印证了对话演进的阶段特征。

- **[GLaVis: Generative Latent Visual Queries for Multimodal Conversational Recommender Systems with MLLMs](https://doi.org/10.1145/3770855.3818070)** — `KDD-2026` · _Hong Kong Baptist University_
  <br>现有基于 MLLM 的多模态对话推荐或受制于外部检索器，或因将视觉意图转译为文本而遭受严重信息瓶颈。为此，端到端生成式视觉检索框架 GLaVis 在 MLLM 主干中集成轻量视觉查询投影器，遵循“先推理后生成”范式将隐状态映射为连续潜在视觉查询嵌入以直接检索。为在统一框架内协同推荐与对话回复，该方案结合监督微调元对齐与基于 GRPO 的强化学习开展多阶段联合优化。在 MMD 与 FashionRec 数据集上的实验显示，GLaVis 在视觉推荐准确率与回复质量上均显著超越最优基线。

- **[Interactive Recommendation Agent with Active User Commands](https://doi.org/10.1145/3770855.3817619)** — `KDD-2026` · _Renmin University of China (RUC) · Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>针对传统推荐依赖被动粗粒度反馈、难以识别细分属性偏好并导致意图鸿沟的问题，本文提出支持自然语言主动控制的交互式推荐流范式 IRF。围绕该范式研发的 RecBot 采用双智能体架构，由 Parser Agent 将指令转化为结构化偏好，Planner Agent 动态编排工具链实时调节策略，并经仿真增强知识蒸馏实现高效落地。离线与长期线上实验表明，RecBot 显著提升了用户满意度与业务收益。

- **[LatentCRS: A Variational EM Framework for Bridging Semantics and Behavior in LLM-based Conversational Recommendation](https://doi.org/10.1145/3770855.3818202)** — `KDD-2026` · _Nanjing University_
  <br>基于 LLM 的对话推荐系统虽具备出色语义理解能力，却因语义空间与物品共现等行为模式之间存在表征鸿沟，难以将语义优势转化为更高的推荐准确率。为此，作者提出模型无关的变分 EM 框架 LatentCRS，基于对话与交互反映同一潜在用户意图的假设，利用变分 EM 过程以潜在意图桥接语义表征与行为模式。真实数据集上的广泛实验表明，LatentCRS 能有效弥合表征鸿沟并超越对比基线。

- **[Mixture-of-Experts Knowledge Graph Retrieval-Augmented Generation for Multi-Agent LLM-based Recommendation](https://doi.org/10.1145/3770855.3817630)** — `KDD-2026` · [`arXiv:2605.28175`](https://arxiv.org/abs/2605.28175) · _Hong Kong Polytechnic University (PolyU) · National University of Singapore (NUS)_
  <br>KG-RAG 用于 LLM 推荐常面临检索粒度一刀切、图转文本结构失真及粒度缺乏监督等难题。MixRAGRec 提出协同 Multi-Agent 框架，结合路由不同图谱粒度的混合专家检索 Agent、结构化文本偏好对齐 Agent 与对比强化推荐 Agent，并采用 MMAPO 算法联合优化三者。真实数据集实验证明了该框架的有效性。

- **[Thought-Augmented Planning for LLM-Powered Interactive Recommender Agent](https://doi.org/10.1145/3770854.3780286)** — `KDD-2026` · _USTC · Huawei · BUPT (+1)_
  <br>针对现有 LLM 交互式推荐智能体因规划与泛化能力有限、难以处理模糊或复杂用户意图的问题，论文提出思维增强多智能体系统 TAIRA。系统采用管理智能体统筹分解用户需求并规划子任务，同时通过思维模式蒸馏 TPD 从智能体自身及人类专家经验中提炼高阶思维模式，从而强化复杂意图的推理规划能力。多数据集实验显示 TAIRA 显著超越现有方法，并在复杂及未知任务上展现出强泛化性能。

- **[AID: Hypothesis-Grounded Probing for Conversational Recommendation](https://doi.org/10.1145/3774905.3795726)** — `WWW-2026` · _Cisco Systems · Pure Storage_
  <br>企业对话式推荐中用户因缺乏系统知识库视野常提出结构性歧义查询，致使通用回复难以命中真实需求。为此，研究者提出基于知识图谱的 Multi-Agent 框架 AID，将澄清建模为面向精简方案包推荐的结构化决策问题，并引入 HRR 与 UPR 指标评估消歧率与追问冗余度。AID 通过有状态对话循环编排四类专用 Agent 进行假设子图推理，仅在多解释并存时发起针对性追问以高效压缩假设空间。在 2,156 条查询实验中，AID 两轮追问内消歧率达 89% 且答案完整度较单轮 RAG 提升 34%，并已部署于 Cisco 服务真实客户。

- **[LLMs as Orchestrators: Constraint-Compliant Multi-Agent Optimization for Recommendation Systems](https://doi.org/10.1145/3774905.3795728)** — `WWW-2026` · [`arXiv:2601.19121`](https://arxiv.org/abs/2601.19121) · _Workday_
  <br>推荐系统需在多卖家露出或新品覆盖等不容违规的硬性业务约束下优化多目标，但现有方法与推荐智能体多将约束作软惩罚处理而频繁违规。DualAgent-Rec 提出由 LLM 协调的双智能体约束多目标优化框架，将搜索拆分为硬约束下优先保障精度的利用智能体与通过无约束帕累托搜索拓展多样性的探索智能体。LLM 协调器根据优化进度与约束满足情况自适应调配资源，并结合自适应松弛机制确保解的可行性。在 Amazon Reviews 2023 上的实验显示，其达成 100% 约束满足率并将帕累托超体积提升 4–6%。

- **[Multi-Agent Collaborative Filtering: Orchestrating Users and Items for Agentic Recommendations](https://doi.org/10.1145/3774904.3792931)** — `WWW-2026` · _UC San Diego (UCSD) · Adobe Systems_
  <br>现有 Agentic 推荐多套用通用单智能体规划执行或任务分解流水线，因缺乏面向推荐的机制设计而未能充分挖掘交互历史中的协同过滤信号。多智能体协同过滤框架 MACF 将传统协同过滤理念映射至 Multi-Agent 协作，针对目标用户与查询将相似用户和相关物品实例化为具备独立画像的 LLM 智能体，使其能调用检索工具并交互荐品。不同于传统协同过滤的静态聚合，MACF 利用中央编排器智能体通过动态招募与个性化协作指令自适应调控交互流程。在三个跨领域数据集上的实验证实，MACF 显著优于强 Agentic 推荐基线。

- **[Not All Information Brings Benefits: Personalization-Driven Agent Debate for Conversational Recommendation](https://doi.org/10.1145/3774904.3792152)** — `WWW-2026` · _UESTC · University of Cambridge_
  <br>对话推荐系统若无差别吸纳用户全部历史对话，易引发阻碍当前决策的“认知负迁移”并拉低推荐精度。受行为决策理论启发，EyeCRS 模型通过多智能体辩论模块引入正反方智能体模拟辩论，严谨甄别历史对话是否会诱发认知负迁移；随后经由参数注入模块将确认为正向的对话历史参数化并注入下游推荐器的参数空间，以深度内化个性知识。在两个真实世界数据集上的实验证明，EyeCRS 有效抑制了认知负迁移并取得了更优的对话推荐表现。

- **[A Design-Space Approach to Robust Agentic Conversational Recommendation](https://doi.org/10.1145/3773078.3831946)** — `RecSys-2026` · _University of Pisa_
  <br>当前 Agentic 对话推荐常以整系统评估，增益难归因于具体设计，且 User Simulator 多预设明确需求而忽略偏好模糊用户。该博士研究采用三阶段设计空间方法：构建受控设计空间分析单组件作用、剖析跨架构与领域普适的关键因子，并将全谱系仿真与真实用户对照校准以界定仿真可信度。目前第一阶段已完成，旨在沉淀助推模糊需求决策的稳健设计准则。

- **[A Self-Triggered Agentic Push Recommendation System](https://doi.org/10.1145/3773078.3831932)** — `RecSys-2026` · _ByteDance · Peking University (PKU)_
  <br>推送系统需在算力约束下决策“是否及何时推送”，现有预规划与固定轮询难以兼顾实时性与开销。论文提出已在抖音十亿用户落地的自触发系统 STEPS，通过 Decision Transformer 规划与执行双 Agent 协同调度唤醒时机与发送策略，并引入轻量过滤 Agent 抑制异常并控算力。线上 A/B 显示 STEPS 提升活跃天数 0.2843%、降低关闭率 1.9089%，并削减 79.42% 开销。

- **[Bootstrapping Conversational Recommendation Agents At Spotify: Synthetic Data Generation and Self-Improvement Loops](https://doi.org/10.1145/3773078.3831910)** — `RecSys-2026` · [`arXiv:2609.30297`](https://arxiv.org/abs/2609.30297) · _Spotify_
  <br>对话式推荐 Agent 在冷启动上线前缺乏真实交互数据，如何优化 Agent 规划（即工具选择、排序与调用）尤为困难。作者在 Spotify 提出多轮合成数据生成与自改进闭环：先将单轮提示词转化为拟真多轮用户-Agent 对话以支持上线前系统评测，再结合评测反馈将基于方差的对比优化与编码 Agent 迭代修补融合，自动定位并修复规划与 Tool Use 错误。该框架在高度优化的人工提示词基础上再提升 8% 质量；Spotify 线上 A/B 测试显示，相较仅支持会话微调的旧体验，用户收听时长提升 14%、周活提升 5%、跳过率下降 5%。

- **[Choosing What Matters: Query-Aware Multimodal Routing for Conversational Recommendation](https://doi.org/10.1145/3773078.3831803)** — `RecSys-2026` · _Sungkyunkwan University_
  <br>对话推荐可利用结构化图谱、协同、文本与视觉等多模态证据，但传统固定融合方式无法根据每轮对话动态调整各类证据权重。基于 MSCRS，作者提出查询感知多模态路由模型 QAMR-CRS，根据对话上下文与提及实体预测模态权重，在实体粒度上动态路由知识图谱、共现、文本及图像相似性证据并转化为提示前缀。在 10 个随机种子的受控实验中，QAMR-CRS 在 ReDial 的 Recall@10/50 与 NDCG@10/50 及 INSPIRED 的 Recall@50 上均显著超越 MSCRS 复现基线，消融证实增益主要来自查询依赖路由。

- **[Conversational Recommendation over Live E-Commerce Catalogues with Self-Refreshing Retrieval](https://doi.org/10.1145/3773078.3841297)** — `RecSys-2026` · [`arXiv:2608.27006`](https://arxiv.org/abs/2608.27006)
  <br>现有 LLM 对话推荐多在静态索引上评测，难以应对真实电商目录持续上新、下架与调价的变化。系统提出商户无关的多轮导购架构，核心通过商品级哈希比对驱动自刷新检索器，仅增量同步变更条目而免于全量重建索引。对话层仅由 LLM 负责意图识别与偏好引导，检索、重排与多样性选择由专用模块执行。WhatsApp 演示验证了目录更新可随同步即时生效。

- **[Forward and Outward: From Aggregate to Individual and Towards Human Understanding in Conversational Recommendation](https://doi.org/10.1145/3773078.3831807)** — `RecSys-2026` · _Microsoft_
  <br>基于 LLM 的对话推荐系统（CRS）正遭遇结构性瓶颈：多轮深层引导反而伴随召回-精细度不对称引发的精度下降，常用指标与用户主观满意度几乎无相关性，且现有评测体系存在可靠性缺陷与基准偏差。这篇前瞻论文提出沿“向前”与“向外”双轴破局：向前指从只建模偏好内容转向理解用户通过语言缓和、对话风格与动机表达偏好的方式，并从群体聚合评测转向个体级评估；向外指引入心理语言学、语用学、行为经济学与认知科学以解析隐含意图及交互中动态建构的偏好。作者主张将心理语言学与认知科学的交叉作为起点，推动系统把用户作为完整的人来建模而非静态属性集合。

- **[Interaction Modality and Trust: Investigating System-Driven Conversational Recommendation and Faceted Search](https://doi.org/10.1145/3773078.3831813)** — `RecSys-2026` · _University of Vienna · TU Wien_
  <br>相比电商中常用的分面搜索（Faceted Search），系统驱动的对话推荐系统（CRS）的交互模态如何影响用户信任尚缺乏对照实证。该研究通过 144 名参与者的组间用户实验，在功能等价前提下对比系统驱动 CRS 与分面搜索，分离交互模态的独立影响。结果发现，跨条件下感知可解释性与信任强相关、拟人化与信任弱相关，但两种系统的信任、可解释性及拟人化无显著差异；相反 CRS 用户报告的感知控制感显著更低，揭示了系统主导结构在保障对话安全时牺牲用户自主权的设计权衡。

- **[Melo: A Production LLM-Powered Music Recommendation Agent](https://doi.org/10.1145/3773078.3831935)** — `RecSys-2026` · [`arXiv:2607.23718`](https://arxiv.org/abs/2607.23718) · _NetEase · Hangzhou Dianzi University_
  <br>工业级 LLM 音乐推荐智能体落地的核心瓶颈在于错误恢复，易出现脱离曲库索引的实体幻觉及过度约束导致的长尾退化。该文介绍部署于网易云音乐的 Melo 智能体，采用五节点确定性状态图与提示词策略编排异构工具。Melo 利用生产检索索引实现推理时实体接地以拦截错误实体，并通过反思式重试（reflective retry）将工具链失败原因反馈至规划步以动态修正约束。一月期线上 A/B 测试实现核心歌单留存提升超 2 pp、互动时长增超 1 分钟，离线评测使实体误识别率降 7.8 pp 且反思重试流程恢复率达 59%。

- **[Personalized Recommendation Tool Learning via Autonomous Language Agents](https://doi.org/10.1145/3773078.3831794)** — `RecSys-2026` · [`arXiv:2607.19739`](https://arxiv.org/abs/2607.19739) · _University of Illinois Chicago · Microsoft · State Key Laboratory of Software Development Environment (+1)_
  <br>现有基于 LLM 的推荐智能体受限于幻觉问题与上下文长度瓶颈，难以直接胜任面向海量候选集的全排序推荐任务。为通过架构设计而非改造模型本身来突破上述局限，论文提出基于记忆的个性化推荐工具学习框架 PRTA。该框架令自主语言智能体担任中央规划器进行高层推理与个性化工具选择，同时将大规模行为模式建模与全排序打分交由多个传统推荐模型作为工具执行；此外还设计了反思机制，使智能体依据用户画像与候选列表评估并比较各工具表现。在三个公开数据集上的广泛实验证明，PRTA 在提升全排序推荐性能方面显著优于传统推荐模型及现有 LLM 基线。

- **[Shape Your Feed: An LLM-based Agentic System for Conversational Recommendation](https://doi.org/10.1145/3773078.3831877)** — `RecSys-2026` · [`arXiv:2608.06632`](https://arxiv.org/abs/2608.06632) · _Meta_
  <br>工业推荐系统普遍依赖被动排序范式从隐式行为推断偏好，难以响应用户的显式自然语言表达与实时流控需求。该文提出基于 LLM 的智能体推荐系统 Shape Your Feed（SYF），通过三层架构实现实时多模态协同策展：Perception Flow 解析文本、语音与 UI 交互意图；Serving Flow 基于持久化 Semantic Profile 进行实时智能体精排与剪枝；Self-Evolution Flow 借助 DPO 与 LLM-as-a-Judge 集成对齐人类判断。离线对齐评分模块准确率达 98.85%，大规模生产流量线上 A/B 测试表明 SYF 显著提升了信息流相关性与用户满意度。

- **[WiseFood: A Multi-Task Conversational Recommender for Trustworthy, Integrated, and Personalized Dietary Guidance](https://doi.org/10.1145/3773078.3841272)** — `RecSys-2026` · _Athena Research and Innovation Center In Information Communication & Knowledge Technologies · Université libre de Bruxelles_
  <br>现有饮食推荐系统常将营养建议、食谱推荐与膳食规划割裂处理，难以提供可信且持续个性化的整合式指导。本文演示知识增强的多任务对话推荐系统 WiseFood，依托统一知识库与家庭感知用户记忆打通三大界面：循证营养顾问 FoodScholar、个性化食谱适配 RecipeWrangler 与膳食规划 FoodChat。系统结合膳食指南实现知识感知重排与循证解释，并在交互中持续更新用户画像。

- **[scikit-rec: A Unified, Extensible Recommendation Library with scikit-rec-agent, a Conversational Interface](https://doi.org/10.1145/3773078.3831851)** — `RecSys-2026` · _Intuit_
  <br>推荐算法研究与落地常因排序、老虎机、增益建模与序列范式工具割裂而受阻，且缺乏对话式构建接口。本文开源三层解耦推荐库 scikit-rec 与配套智能体 scikit-rec-agent，前者以统一 API 整合五大范式及 IPS、DR 等七类评估器，后者经 15 个工具实现自然语言驱动建模。其内部版已在 Intuit 服务 15 个百毫秒延迟线上业务超三年，且与 OBP 达成浮点对齐。

- **[Supporting High-Stakes Decision Making Through Interactive Preference Elicitation in the Latent Space](https://openreview.net/forum?id=ra7CSHcVCv)** — `ICLR-2026` · _Technical University of Munich (TUM)_
  <br>租房等低频高风险决策具有交互稀疏、多目标异构与高维特征难题，使传统推荐系统难以应对。作者提出潜空间交互式偏好诱导框架，利用自编码器（AE）潜空间中的偏好贝叶斯优化（PBO）从实时成对比较中学习用户效用函数，并通过与 LLM 进行自动化用户访谈构建个性化概率先验以缓解冷启动。在欧洲两大城市租房数据集上的实验表明，在 AE 潜空间执行 PBO 使成对排序准确率提升 12%，而 LLM 概率加权先验相较静态先验进一步带来 25% 的精度增益。

- **[HARP: Training-Free Dual-Profile Agentic Communication for LLM-Based Recommendation](https://openreview.net/forum?id=gDV5BRXpfO)** — `NeurIPS-2026` · [`arXiv:2611.05319`](https://arxiv.org/abs/2611.05319) · _Harbin Institute of Technology (HIT) · Great Bay University_
  <br>该研究聚焦于基于 LLM 的智能体推荐系统中免训练协作机制的设计。论文围绕 HARP 框架探索双画像智能体交互通信在推荐决策中的应用。（官方索引暂缺原文摘要）

- **[IntentLens: Grounding Underspecified Multimodal Queries for Recommendation via Tool-Augmented Reasoning](https://openreview.net/forum?id=6AOgbg313y)** — `NeurIPS-2026` · [`arXiv:2611.11346`](https://arxiv.org/abs/2611.11346) · _Hong Kong Polytechnic University (PolyU) · Lightspeed Studios · City University of Hong Kong (CityU)_
  <br>智能助手场景下用户常仅提供参考图与模糊文本，现有依赖历史交互或完整文本请求的推荐模型难以在单轮内解析此类欠指定多模态查询。论文提出先落地再排序（ground-then-rank）的增强推理框架 IntentLens，由共享 MLLM 编排视觉、用户记忆与物品属性工具以恢复潜在意图并补全候选证据，再由轻量排序器基于落地表征打分。为支持该新设定，作者构建了 GoogleReview-MMTool 与 Yelp-MMTool 两个基准，实验表明 IntentLens 显著优于强 MLLM 与检索基线。

- **[Narratives as Guidance Paths: Interest Elicitation for Proactive Recommendation](https://arxiv.org/abs/2612.19667)** — `arXiv-2026` · 🏛️ `2026-12-12` · `arXiv:2612.19667` · _Fudan University_
  <br>主动推荐旨在引导用户突破既有偏好以激发对目标物品的兴趣，但渐进式中间物品推荐依赖多轮交互且灵活性不足，直接用 LLM 生成又易流于单调说教。论文提出叙事引导兴趣激发 (NGIE) 范式，利用单条个性化叙事完成引导，其框架整合偏好锚定内容选择、兴趣导向叙事规划与对话风格实现三层机制以增强说服力与自然度。作者还设计了配套评估框架，在三个数据集上的实验证实 NGIE 显著提升了叙事内容质量与兴趣引导有效性。

- **[Learning How to Ask: Closing the User Information Gap through Multi-Turn Interactions](https://arxiv.org/abs/2612.17625)** — `arXiv-2026` · `2026-12-10` · `arXiv:2612.17625` · _University of Southern California_
  <br>新用户交互中仅靠终局反馈难判单问质量与止问时机。BluePen 训练期借特权信息批判发问遗漏或重复并自蒸馏内化，推理期无需特权信息即可适时提问与停止。相比最强基线，其在运动、医疗及图书推荐 HIT@1（27.74% 升至 29.38%）均无增轮次而提升，提问比 GRPO 更短更多样并获真人试点验证。

- **[AgentCR: Self-Improving Agentic Recommendation by Evolving Decision Competence](https://arxiv.org/abs/2612.11277)** — `arXiv-2026` · 🏛️ `2026-12-07` · `arXiv:2612.11277` · _Xiaohongshu · Renmin University of China (RUC)_
  <br>Agentic 推荐虽引入偏好认知与 Multi-Agent 协作，但丰富的用户理解未必直接转化为高质量决策，认知与决策能力之间存在鸿沟。AgentCR 提出经验驱动的自我进化学习框架，通过反思式经验保留将行为经验提炼为可复用的个性化认知知识，并结合参数化经验内化将行为结果转化为保留先验的决策监督以更新排序策略，实现认知与决策进化的闭环。在公开与工业数据集上的实验表明，AgentCR 能抑制激进改写并实现选择性纠偏，有效降低有害决策。

- **[Agent-R: Making More Evidence Matter in Agentic Multi-Path Recommendation](https://arxiv.org/abs/2612.01134)** — `arXiv-2026` · 🏛️ `2026-12-01` · `arXiv:2612.01134` · _Xiaohongshu · Renmin University of China (RUC)_
  <br>现代多路召回推荐结合 LLM 虽能汇集异构证据，但仍面临候选集遗漏相关物品或因上下文偏好建模不足导致排序靠后的难题。Agent-R 提出协同候选筛选与上下文偏好精排的多智能体框架：由 Planning Agent 在固定预算下协调异构推荐通路自适应筛选候选，再由 Ranking Agent 融合用户记忆、上下文信息与既有信号进行个性化精排。跨多领域推荐实验显示，Agent-R 显著提升候选覆盖率与排序质量，Recall@10 相比最强多路融合基线平均相对提升 17.8%。

- **[Needwise: Generation-Free Conversational Recommendation from Need-Level Typed Decisions](https://arxiv.org/abs/2611.31175)** — `arXiv-2026` · `2026-11-23` · `arXiv:2611.31175` · _Adobe Systems_
  <br>对话推荐需应对用户频繁增删反转需求与多轮切换，而现有 LLM 排序器每轮重读对话导致延迟高且需求匹配过程不透明。Needwise 提出免生成的类型化决策框架，以固定选项的概率作答替代文本生成，每轮将对话映射至目录字段并保留未记录需求与状态变更。Needwise-HF 采用硬性条件优先的分层排序，将物品类型、地点与价格构成的核心层同整体决策及需求级裁决等权融合。在隐去分级属性的 Google Local 评测中，其 nDCG@10 达 0.383（优于 GPT-6 Sol 的 0.343），中位延迟降至 2.5 秒且成本大幅降低，但目前仅能识别 19%–27% 的撤回需求。

- **[MADRec: Reliable Multi-Agent Reasoning with Evidence-Grounded Debate for Recommendation](https://arxiv.org/abs/2611.28604)** — `arXiv-2026` · `2026-11-21` · `arXiv:2611.28604` · _Hefei University of Technology · Tongji University_
  <br>Multi-Agent 推荐系统常因缺乏对中间推理可靠性的评估，导致错误判断在协作中传播并损害推荐质量。MADRec 提出基于证据锚定的多智能体辩论框架，由交互智能体与语义智能体通过结构化辩论从互补视角解析协同与内容信号。随后，EG-RAR 模块将语义推理锚定至物品级证据以修正候选评分，JRC 模块则利用辩论衍生的可靠性线索自适应校准两类排序结果。在三个真实数据集上的实验表明，MADRec 持续超越强力基线并显著提升了多智能体推理的可靠性。

- **[MAREval: A Multi-Agent Framework for Evaluating Natural Language Recommendation Explanations](https://arxiv.org/abs/2610.36389)** — `arXiv-2026` · `2026-10-26` · `arXiv:2610.36389` · _Walmart_
  <br>推荐系统自然语言解释的人工评估难以规模化，而单智能体 LLM 评估器又存在提示词敏感与输出不一致的缺陷。MAREval 构建了结构化的 Multi-Agent 评估框架，由规划智能体借助辩论链（CoD）制定评估计划、调节智能体抑制提示词漂移、仲裁智能体聚合多轮结果，并结合蒙特卡洛采样提升稳定性。在公开数据集 TopicalChat 与专有电商数据集上的评测显示，MAREval 在人类判断对齐度与重复试验稳定性上均全面领先单/多智能体基线。该框架不仅达到了此前方法未能通过的生产级人工标注门限，还在在线 A/B 测试中带来了显著的用户参与度与营收增长。

- **[FAIRGate: Agentic Runtime Policy Selection and Verified Repair for Fairer Recommendation Delivery](https://arxiv.org/abs/2610.30359)** — `arXiv-2026` · `2026-10-21` · `arXiv:2610.30359` · _University of Massachusetts Boston_
  <br>现有公平性推荐多在训练期固化单一目标或采用静态重排规则，难以适配线上候选池、曝光负债与效用预算的动态变化。FAIRGate 提出模型无关的交付控制器，在基础排序器与最终 Top-K 列表间嵌入 Agentic 策略选择层，按请求动态从预定义公平性策略库（涵盖长尾曝光、群体均衡与弃权等）中择优决策。随后由确定性执行器完成受限修复，并经校验器严格核验相关性与合规约束，最终语言模型仅依据已固化的审计轨迹生成可溯源的解释叙事。该设计在赋予智能体运行时决策灵活性的同时，确保了公平性干预的可量化、有界性与可复现性。

- **[Decision4Rec: A Jev-Inspired Framework of Decision Models on Knowledge and Active Graphs for Multi-Agent Recommender Systems](https://arxiv.org/abs/2610.26035)** — `arXiv-2026` · `2026-10-19` · `arXiv:2610.26035` · _University of Bari Aldo Moro · Leibniz Institute for Educational Media | Georg Eckert Institute · Otto-von-Guericke-Universität Magdeburg_
  <br>Decision4Rec 探索将返回选项概率而非生成文本的决策模型引入多智能体推荐系统，并构建了模块化开源框架。框架利用知识图谱将场景日志规范化为标尺化短语句，由智能体池提名并经残差排序器保留 Top-30 候选，再交由跨场景训练的决策模型通过类型化问答与排序分融合。该接口兼容商用 Jev 及开源 Kev 等多种基座，实验显示在三个稀疏 Amazon 目录上训练的 4B 模型较最优基线 NDCG@10 提升 25%–36%（含未见目录），在稠密数据集 Steam 上亦与基线持平。此外，自训的 0.8B 开源模型在 15 项设定中的 11 项超越商用 Jev，并在未见过的 MovieLens-1M 上取得 5%–7% 的增益。

- **[Dialogue Generation for Conversational Recommendation Using User Search Interactions and Knowledge Graphs](https://arxiv.org/abs/2610.25182)** — `arXiv-2026` · 🏛️ `2026-10-18` · `arXiv:2610.25182` · _KAIST · LG_
  <br>大规模对话推荐数据集通常依赖高成本的人工编写与标注。论文提出基于用户搜索点击交互自动生成对话的 SearCl 框架，通过切分查询会话并将搜索后选定内容作为推荐目标。框架借助可配置概率状态机控制对话流，令扮演求索者与推荐者的双 LLM Agent 遵循轮次约束并依托元数据构建的 Knowledge Graph 生成富含知识的对话。所生成的 3,538 段对话覆盖 1,731 个目标物品，在 LLM-as-a-judge 评测中质量得分超越现有基准，证实无需人工标注即可实现可控知识驱动的数据构建。

- **[LightCRS: Lightweight Multi-Domain Conversational Recommendation System](https://arxiv.org/abs/2610.26948)** — `arXiv-2026` · `2026-10-18` · `arXiv:2610.26948` · _The University of Sydney · Nankai University_
  <br>将 VLM 应用于多领域对话推荐时，分领域适配会导致成本线性上升并需路由，直接合并训练又因品类差异损伤精度。LightCRS 利用冻结编码器离线预计算商品多模态表征，线上仅用跨域共享的 5.3M 轻量模块，通过查询条件交叉注意力与候选间 Transformer 完成融合排序。作者还构建了 25 品类的 MM-R2A-25 基准以对齐 Reddit 对话与 Amazon 商品。实验表明，LightCRS 平均 HR@1 较最强基线提升 35.4% 且查询延迟降低 266 倍，联合多域训练亦比单域模型高出 15.2% HR@1。

- **[Adapting Generative Recommenders for Multi-Turn Interaction](https://arxiv.org/abs/2610.08136)** — `arXiv-2026` · `2026-10-06` · `arXiv:2610.08136` · _National Taiwan University · Johns Hopkins University_
  <br>生成式推荐器从历史序列直接解码物品，但无法在偏离意图时接收用户的多轮对话纠偏，而直接微调对话能力又易覆盖原有的历史到物品映射。INTEGER 为此引入可学习的路由词元以自主决定何时推荐，通过历史重锚定机制联合行为历史与对话上下文生成物品，并借助行为回放与指令排演防止灾难性遗忘。该框架在不以推荐精度换取对话流畅度的前提下，使模型既能依据对话反馈动态修正，又能紧扣用户长期行为。在 Amazon Beauty 与 Toys 上，INTEGER 在保持对话质量的同时大幅超越原生成式基座，其中 Beauty 的 Hit@10 提升达 13.3%。

- **[When the Label Ignores the Request: Auditing Policy-Selected Targets in Synthetic Conversational Music Recommendation](https://arxiv.org/abs/2609.39696)** — `arXiv-2026` · `2026-09-30` · `arXiv:2609.39696`
  <br>合成对话音乐推荐基准常将模拟推荐器输出的下一曲目直接作为官方标注，导致标注可能偏离模拟用户的真实诉求。针对 RecSys Challenge 2026 TalkPlay 基准中用户明确点名歌曲的轮次审计发现，仅依据可见对话与曲库元数据即可判定半数开发集官方标签与用户点歌请求相矛盾。为此，作者仅在极小比例的训练轮次中补充由曲库解析得到的满足点歌请求的目标标签，从而在不改动评测体系下显著修正模型行为。在 43 个冲突轮次上的验证显示，该方法带来 53.3% 的相对 nDCG@20 提升且未损伤官方主指标，效果显著优于同检测条件的对照组。

- **[Automatic multimodal UX improvement recommendations from LLM agent user simulations](https://arxiv.org/abs/2609.22971)** — `arXiv-2026` · `2026-09-19` · `arXiv:2609.22971` · _University College London_
  <br>网站 UX 测试耗时且主观，而现有 LLM 模拟普遍缺乏多模态能力且依赖人工梳理日志。AMUSER 将 UX 优化建议建模为结构化生成与排序任务，依托多模态用户模拟自动生成带优先级的改进建议，并结合专家标注与 LLM-as-a-Judge 建立评测规范。商业网站实测显示，AMUSER 的建议质量远超纯文本模拟（NDCG@3 达 0.758 vs. 0.359），同时将模拟成本降低 89%。此外研究发现多模态存在非对称效应：模拟阶段的视觉输入有益，而生成建议阶段引入视觉信息反而略微损伤质量。

- **[Re2A: Situated Conversational Recommendation via Rubric-based Preference Reasoning and Alignment](https://arxiv.org/abs/2609.18249)** — `arXiv-2026` · 🏛️ `2026-09-16` · `arXiv:2609.18249`
  <br>情景化对话推荐（SCR）要求助手联合推理对话历史、共视场景与场景内物品属性，但现有方法难以准确捕捉动态情景偏好并兼顾需求满足与场景一致性。为此，论文提出遵循“先推理后对齐”流程的 Re2A 框架。框架引入基于自动评分准则（rubric）的偏好推理以显式提炼偏好状态，并设计偏好条件化优化方法使生成回复同时对齐用户偏好满足度与情景一致性双重目标。在两个 SCR 数据集上的实验表明，Re2A 稳定优于现有 SOTA 方法，能生成更精准且契合情景上下文的对话推荐。

- **[Agentic Share-of-Search: A Multi-Agent AI System for Competitive Decision-Making in LLM-Mediated E-Commerce](https://arxiv.org/abs/2609.11190)** — `arXiv-2026` · `2026-09-10` · `arXiv:2609.11190`
  <br>随着 AI 购物助手日益主导消费发现，商家亟需一套针对 LLM 媒介电商的竞争态势度量与决策支持工具。该研究构建了面向竞争决策的 Multi-Agent 系统，将“智能体搜索份额（ASoS）”设为优化目标，通过跨主流 AI 平台部署查询智能体自动监测商品可见性，并由基于 ReAct 的诊断智能体定位根因及推荐高优先级商品运营干预措施。作为原型系统的可行性验证，团队开展了一项包含 100 次试验的消融评估。结果显示，诊断智能体在 39% 的试验中准确恢复了被消融的信号（达随机基线的 5.5 倍），在高相关性消融子集上的恢复率更达到 63.9%。

- **[Towards Effective Structured Context Modeling for Conversational Recommender Systems via Dual-node Monte Carlo Tree Search](https://arxiv.org/abs/2609.00618)** — `arXiv-2026` · `2026-09-01` · `arXiv:2609.00618`
  <br>对话推荐系统（CRS）在多轮交互中常面临偏好探索与结果利用难以协同的上下文建模瓶颈。DREAMS 提出一种树状结构化上下文建模框架，显式追踪用户偏好的多轮演化过程，并针对 CRS 的双重核心目标设计了两类专用节点。其中，诱导节点利用蒙特卡洛树搜索（MCTS）战略性探索对话动作以挖掘潜在偏好，而利用节点则借助 LLM 精炼将当前追踪到的偏好状态转化为结构化检索查询。在基准数据集上的大量实验验证了 DREAMS 框架及双节点协同设计的有效性与优越性。

- **[Retrieval, Scoring, and Decoding Shape Performance and Stability in LLM-based Conversational Recommendation](https://arxiv.org/abs/2609.00086)** — `arXiv-2026` · `2026-08-31` · `arXiv:2609.00086`
  <br>LLM 重排器在对话推荐中的收益高度依赖检索与推理协议，现有评测常忽视此类细节带来的偏差。该研究在 ReDial 上构建统一“先检索后重排”管线，系统对比闭源、开源与微调 LLM 重排器及协同过滤基线在不同召回器、候选池与采样温度下的表现。结果显示，严格语义 Top-250 约束下最优闭源模型 NDCG@10 为 0.1497，远低于无约束生成（0.2925），且无开源 LLM 胜过调优浅层自编码器；改用协同过滤召回可使重排 NDCG@10 提升超 50%。温度升高亦会增大 Top-10 排序波动，论文据此呼吁将召回方式、评分规则与解码参数列为必报规范。

- **[Ask to Be Sure: Informative Interactions for Confident Multi-Turn LLM Recommendation](https://arxiv.org/abs/2608.15949)** — `arXiv-2026` · 🏛️ `2026-08-16` · `arXiv:2608.15949` · _Amazon_
  <br>现有面向多轮对话推荐（CRS）的 LLM 引导方法或依赖模板化独立 RL 智能体，或仅优化另一 LLM 主观评判的交互度，未能衡量交互实际带来的信息增益。研究提出以助手对推荐分布的熵减（entropy reduction）量化每轮交互有效性的新方法，从而精准度量不确定性的降低幅度。该方法无需依赖现实中常缺失的真实推荐标签（ground-truth），直接将熵减作为奖励微调 LLM 以生成策略性追问。基于 SFT 与 DPO 在 INSPIRED 和 ReDial 数据集上的实验证实，该方法同步提升了推荐质量与对话效率。

- **[MACS: A Hybrid Multi-Agent Framework for Reliable Conversational E-Commerce Recommendation](https://arxiv.org/abs/2608.14068)** — `arXiv-2026` · 🏛️ `2026-08-14` · `arXiv:2608.14068` · _Stanford University · University of Southern California · MIT_
  <br>固定库存电商对话推荐严禁联网搜索与虚构宣传，核心挑战在于硬约束下的系统可靠性，即严格遵循库存、满足需求并在多轮交互中维持偏好一致。MACS 混合多智能体框架将意图解析、偏好引导与回复生成交由 LLM 处理，而将商品检索、硬约束过滤、品牌排除及渐进松弛交由商户 Agent 确定性执行，并辅以会话持久偏好层精准追踪跨轮次预算覆写与排除反转。在 140 条单轮基准上 MACS 取得最高通过率 87.1% 与 1.000 品牌合规率；在 10 场景多轮基准上以 72% 宏平均 Pass@5 及零约束漂移大幅领先纯提示词基线。

- **[Personalized Communication Skills for Agentic Recommender Systems](https://arxiv.org/abs/2608.08417)** — `arXiv-2026` · `2026-08-09` · `arXiv:2608.08417` · _Chongqing University · University of Queensland (UQ)_
  <br>基于 LLM 的 UserAgent 在孤立评估候选物品时，常因个人历史局限而陷入视角窄化，导致遗漏关键偏好维度。AgentCom 引入其他用户作为顾问智能体提供互补证据，并将可复用的沟通策略系统化组织为共享的“Why-What-How-Who”技能库，分别界定决策缺陷、信息任务、交互协议与顾问检索。为适配动态决策状态，框架设计了个性化技能路由以按上下文序贯构建沟通路径，并辅以失败驱动的技能演化机制从低效交互中提炼新技能。在传统、社交及 Agentic 三类推荐器上的实验表明，AgentCom 均能持续稳定地提升推荐性能。

- **[HyperAgent4POI: Dynamic Semantic Message Passing on Multi-Agent Hypergraphs for Missing-Modality Recommendation](https://arxiv.org/abs/2608.01846)** — `arXiv-2026` · `2026-08-03` · `arXiv:2608.01846` · _Tongji University · Swinburne University of Technology · Singapore University of Technology and Design_
  <br>下一兴趣点（POI）推荐常因场馆图文信息不全而削弱表征质量及高阶交互建模。HyperAgent4POI 在每层超图内提出动态语义消息传递（DSMP），让共享冻结 Llama 主干与角色适配器的节点智能体生成超边消息，借助语义超边基元同步完成缺失模态补全与软关联权重修正。最终节点表征可离线缓存，保障线上排序实现零 LLM 调用的高效推理。在三个真实 LBSN 数据集上的评测显示，该模型在各类缺失率下均优于 15 个基线，60% 模态缺失时 NDCG@20 较最强基线平均提升 8.2%。

- **[CARA: Cognitive Adaptive Recommendation Agent](https://arxiv.org/abs/2608.16919)** — `arXiv-2026` · `2026-08-02` · `arXiv:2608.16919` · _CUHK · Tongji University_
  <br>现有基于 LLM 与智能体的推荐框架多依赖语义匹配或松散工作流，未能显式刻画用户偏好转化为最终决策的认知机理。受人类双系统决策启发，CARA 将推荐建模为两阶段结构化过程：先经粗粒度约束完成候选过滤，再通过直觉情感偏好与审慎理性评估开展双视角联合决策。训练方面，论文提出边界感知 KTO 策略，重点筛选模型偶尔答对而不稳定的边界指令以提纯高价值偏好对齐信号。在三个 Amazon Reviews 领域上的广泛实验表明，CARA 在多数指标上取得最优表现，相对基线最高提升达 10.15%。

- **[MARS: Multi-Agent Re-ranking for Repeat-Order Food Delivery Recommendation](https://arxiv.org/abs/2607.25420)** — `arXiv-2026` · `2026-07-28` · `arXiv:2607.25420`
  <br>预训练 LLM 主干在结构化推荐流水线中究竟能凭借自身推理达到何种性能上限，在复购外卖等场景尚缺乏受控实证。MARS 面向复购外卖推荐提出模块化 Multi-Agent 重排框架，将“菜系预测—商家排序”的由粗到细两阶段流程作为受控混合试验床。该框架融合了 LightGCN 全局偏好、Swing 局部邻域证据、地理空间过滤，以及基于行为、时间与位置上下文的提示词驱动 LLM 推理。在 Delivery Hero 的 DHRD-SE 与 DHRD-SG 真实基准上对比多类基线的结果表明，强预训练 LLM 结合轻量级协同检索在复购场景已具备高度竞争力，论文同时建立了可复现的混合评估规范。

- **[FacetCRS: Multi-Faceted Preference Learning for Pricking Filter Bubbles in Conversational Recommender System](https://arxiv.org/abs/2609.20175)** — `arXiv-2026` · `2026-07-24` · `arXiv:2609.20175`
  <br>现有研究多聚焦静态推荐下的信息茧房，忽略了真实在线系统中用户反馈循环会随时间不断放大该问题。为此，作者提出端到端 CRS 框架 FacetCRS，通过自然语言实时交互来刺破信息茧房。该框架将用户动态偏好自动建模为实体、词汇、上下文和评论四个维度，并自适应学习多层次偏好表征与多类外部知识。两个公开基准的实验证明，FacetCRS 在缓解信息茧房和提升推荐质量上均取得 SOTA 表现。

- **[HyCoRec: Hypergraph-Enhanced Multi-Preference Learning for Alleviating Matthew Effect in Conversational Recommendation](https://arxiv.org/abs/2607.17461)** — `arXiv-2026` · `2026-07-20` · `arXiv:2607.17461`
  <br>马太效应会随用户长期交互持续放大，而现有缓解方法大多局限于静态或准静态场景。为此，作者提出超图增强的多偏好学习框架 HyCoRec，用于抑制 CRS 中的马太效应。HyCoRec 联合学习物品、实体、词汇、评论及知识五类多维偏好，以协同生成对话回复并精准预测长尾物品。两个基准数据集上的实验证明，HyCoRec 在推荐与去偏上达到 SOTA 水平。

- **[Can We Steer the Black-Box? Towards Controllability-Centric Evaluation of Recommender Systems with Collaborative Agents](https://arxiv.org/abs/2607.13418)** — `arXiv-2026` · 🏛️ `2026-07-15` · `arXiv:2607.13418` · _Chinese Academy of Sciences (CAS)_
  <br>推荐系统常作为黑盒运行，使监管者与用户难以依显式意图调控输出或审计其行为，现有评测亦普遍缺乏对可控性的量化。论文提出协同多智能体评估框架 CtrlBench-Rec，首次将推荐可控性系统形式化为目标内容发现、兴趣画像塑形与流行度偏差缓解三大任务。该框架通过多智能体协同全面评测模型从响应显式指令、隐式表征引导到克服算法偏差的多层级可操控性。在真实数据集与多模型上的实验有效量化了可控性并暴露出模型抗拒引导长尾内容的顽固瓶颈，同时开源了标准化审计工具包。

- **[An LLM-powered Agentic Recommendation System for Connected TV Content Discovery](https://arxiv.org/abs/2607.09988)** — `arXiv-2026` · `2026-07-10` · `arXiv:2607.09988`
  <br>传统推荐依赖结构化特征，难融热点新闻等异构非结构化上下文；纯 LLM 则受限于检索效率与推理延迟。为此，作者面向联网电视（CTV）内容发现提出一种 LLM 驱动的 Agentic 混合推荐架构。该架构编排专用组件协同分工，以 LLM 推理整合多源异构信号，以传统 ML 承担高效检索与精细排序，并重点攻克推理延迟工程瓶颈。文章基于实践分享了混合推荐系统在性能与延迟权衡中的核心经验。

- **[RouteRec: Strict Evaluation of Recommender-Agent Selection and Aggregation](https://arxiv.org/abs/2607.09908)** — `arXiv-2026` · `2026-07-10` · `arXiv:2607.09908` · _University of Birmingham_
  <br>异构推荐 Agent 与 LLM 重排器各有优劣，但成本约束下的协同策略缺乏严格评估。作者提出 RouteRec 框架，在无泄露 5 折协议下对比请求级硬选择与物品级学习聚合四类传统 Agent 与一类 LLM 重排器。在 MovieLens-1M 上，请求级选择（HR@10 0.223）弱于 BM25（0.254），即便引入 LLM 升级亦难超越；而门控物品级聚合可达 0.295（70.2% LLM 调用），证明物品级聚合是更优动作空间。

- **[HGCRS: Hypergraph-Enhanced Generative Conversational Recommender System](https://arxiv.org/abs/2605.21987)** — `arXiv-2026` · 🏛️ `2026-05-21` · `arXiv:2605.21987` · _Nanyang Technological University (NTU)_
  <br>自回归 CRS 中组合式 Semantic ID (SID) 与商品级关系知识存在失配，难以利用目录结构。HGCRS 构建连接 SID 码与属性实体的超图，经类型感知超图编码器将关系注入生成式选品。框架还提出 mode–item–response 协议联合建模推荐与纯回复轮次。ReDial 与 INSPIRED 实验验证其推荐强劲且回复具竞争力。

- **[AgentGR: Semantic-aware Agentic Group Decision-Making Simulator for Group Recommendation](https://arxiv.org/abs/2605.10367)** — `arXiv-2026` · `2026-05-11` · `arXiv:2605.10367` · _Xidian University_
  <br>现有群组推荐（GR）方法仅做个体偏好的静态聚合，难以刻画真实群组协商的动态交互。作者提出语义感知 Multi-Agent 群组决策模拟器 AgentGR：先以语义元路径引导偏好链推理融合高阶协同与文本语义来构建成员画像，再识别群组主题与领导力以建模影响力，最后通过高效静态工作流与精准动态对话双策略模拟决策。两个真实数据集上的实验表明，AgentGR 在推荐精度与决策模拟上均显著超越 SOTA 基线。

- **[Reddit2Deezer: A Scalable Dataset for Real-World Grounded Conversational Music Recommendation](https://arxiv.org/abs/2605.09120)** — `arXiv-2026` · 🏛️ `2026-05-09` · `arXiv:2605.09120` · _UC San Diego (UCSD)_
  <br>对话音乐推荐长期面临真实语料规模受限与合成对话失真的两难。作者推出基于 19 万组唯一帖子-叶评论对构建的 Reddit2Deezer，提供兼顾真实性的原始版与利于复现的改写版。文中所有音乐实体均链接至 Deezer 标识符，可直连音频试听及流派、流行度、BPM 等多维元数据。人工验证确认了其在对话质量、实体对齐与文本改写上的高水准。

- **[Intent-Driven Semantic ID Generation for Grounded Conversational News Recommendation](https://arxiv.org/abs/2605.07613)** — `arXiv-2026` · `2026-05-08` · `arXiv:2605.07613`
  <br>对话新闻推荐中六类生产意图有五类属隐式意图，令传统 RAG 遭遇先检索瓶颈。作者提出“先生成后匹配”的意图驱动 Semantic ID（SID）框架，经多任务对齐与 GPT-4 蒸馏将意图映射为层级 SID 前缀并模糊匹配至实时新闻池，同时以 PADR 助力冷启动。主流中文新闻平台评测显示，7B 模型实现零幻觉，L2 匹配率达 GPT-4+Hybrid RAG 两倍而成本低百倍，冷启动 L1 命中达 18.0%（基线为 0%）。

- **[Where and What: Reasoning Dynamic and Implicit Preferences in Situated Conversational Recommendation](https://arxiv.org/abs/2604.20749)** — `arXiv-2026` · 🏛️ `2026-04-22` · `arXiv:2604.20749`
  <br>情境化对话推荐（SCR）中，环境场景与隐式偏好在对话中动态耦合，增加了把握推荐时机与相关性的难度。SiPeR 框架融合两项核心机制：一是场景转换估计，评估当前场景适配度并引导切换；二是借助 MLLM 似然开展贝叶斯逆向推理，预测场景内候选物品偏好。双基准实验表明，SiPeR 在推荐精度与回复质量上均全面领先。

- **[Signal or Noise in Multi-Agent LLM-based Stock Recommendations?](https://arxiv.org/abs/2604.17327)** — `arXiv-2026` · `2026-04-19` · `arXiv:2604.17327`
  <br>Multi-Agent LLM 选股在无前视偏差下能否跑赢基准及内部机理尚缺组合级验证。作者首次实测实时系统 MarketSenseAI：四类专家 Agent 经综合 Agent 生成月度推荐，并以非负最小二乘投影分析归因。标普 500（19 个月）强买组合获 +25.2% 复合超额收益（月均 +2.18% 对 1.15%，p=0.003，ICIR=+0.489），标普 100 亦录得 +30.5% 超额。分析表明各 Agent 权重随市场周期与宏观事件动态轮动，能有效充当组合上游选股过滤器。

- **[Transparent and Controllable Recommendation Filtering via Multimodal Multi-Agent Collaboration](https://arxiv.org/abs/2604.17459)** — `arXiv-2026` · 🏛️ `2026-04-19` · `arXiv:2604.17459` · _Fudan University · Microsoft_
  <br>现有 LLM 过滤缺多模态感知，易因过度关联致高误报并削弱用户控制。作者提出端云协同的多模态 Multi-Agent 框架，以事实裁决抑制幻觉，并用支持人工 Delta 调整的双层偏好图防意图遗忘。在 473 条对抗样本上，系统误报率降 74.3% 且 F1 近纯文本基线两倍。7 天 19 人实地研究也验证其提升了透明度与治理效能。

- **[HARPO: Hierarchical Agentic Reasoning for User-Aligned Conversational Recommendation](https://arxiv.org/abs/2604.10048)** — `arXiv-2026` · `2026-04-11` · `arXiv:2604.10048`
  <br>现有 LLM 对话式推荐多优化 Recall@K 与 BLEU 等代理指标，在偏好渐进披露场景中难与真实用户质量对齐。作者提出分层 Agentic 推理框架 HARPO，将对话推荐重构为面向多维质量的结构化决策。其将质量解耦为相关性、多样性、满意度与参与度并动态加权，融合价值网络引导的树搜索推理与多 Agent 虚拟工具精炼。在 ReDial、INSPIRED 与 MUSE 上的实验表明，HARPO 核心推荐指标持续优于强基线且回复流畅。

- **[Evaluating Scene-based In-Situ Item Labeling for Immersive Conversational Recommendation](https://arxiv.org/abs/2604.09698)** — `arXiv-2026` · `2026-04-06` · `arXiv:2604.09698`
  <br>XR 技术推动沉浸式对话推荐（ICRS）兴起，但如何在场景中为高亮物品选择并评估原位标签信息仍待解决。作者将信息需求归纳为显式意图满足与主动信息需求，并构建配套的标签选择评测指标体系。基于时尚、电影和零售三类场景数据集，文章系统评测了 IR、LLM 与 VLM 方法。结果揭示现有方法普遍忽视场景特定模态、输出视觉可见的冗余标签，且难以从显式对话中预判主动需求。

- **[Multi-Agent Video Recommenders: Evolution, Patterns, and Open Challenges](https://arxiv.org/abs/2604.02211)** — `arXiv-2026` · `2026-04-02` · `arXiv:2604.02211`
  <br>传统单模型视频推荐局限于静态指标优化，难以应对现代平台动态需求，多智能体视频推荐（MAVRS）由此兴起。该综述梳理了 MAVRS 从早期多智能体强化学习（如 MMRF）向 LLM 驱动架构（如 MACRec、Agent4Rec）的演进路线。文中构建了涵盖短视频到教育场景的协作模式分类体系，剖析了理解、推理、记忆与反馈 Agent 的协同机制。最后指出了可扩展性、多模态与激励对齐挑战，及混合 RL-LLM 与终身个性化等方向。

- **[AgenticRec: A Recommendation-Oriented Agentic Framework with Progressive Tool-Integrated Reasoning Optimization](https://arxiv.org/abs/2603.21613)** — `arXiv-2026` · `2026-03-23` · `arXiv:2603.21613`
  <br>现有基于 LLM 的推荐 Agent 常面临 Tool Use 推理轨迹与推荐反馈不对齐的瓶颈，限制了对用户细粒度偏好的区分。为此，论文提出面向推荐的智能体框架 AgenticRec，将推荐建模为专用工具套件上的推理过程，并设计了两阶段训练范式：先通过轨迹激活建立隐式反馈下的推荐能力，再利用自举难例对开展双向偏好推理以逐步锐化偏好边界。理论分析与大量实验验证了 AgenticRec 在对齐推理与偏好决策上的有效性。

- **[Interplay: Training Independent Simulators for Reference-Free Conversational Recommendation](https://arxiv.org/abs/2603.18573)** — `arXiv-2026` · `2026-03-19` · `arXiv:2603.18573`
  <br>训练对话推荐系统（CRS）需要大量对话数据，而传统单 LLM 模拟因预先知晓目标物品易生成剧本化、不自然的对话。论文提出无参考（reference-free）模拟框架，训练独立的用户与推荐器双 LLM 进行实时交互，双方不预设具体目标物品而仅依据偏好摘要与目标属性沟通，促使推荐器在对话中真实推断用户偏好。定量与人工评测表明，该方法生成了更真实多样的对话，质量达到或超越现有方案并具备良好可扩展性。

- **[Entropy Guided Diversification and Preference Elicitation in Agentic Recommendation Systems](https://arxiv.org/abs/2603.11399)** — `arXiv-2026` · `2026-03-12` · `arXiv:2603.11399`
  <br>电商用户在搜索初期常因偏好不明确而发出模糊查询，现有交互系统容易陷入过度追问疲劳或过早收敛搜索空间的困境。论文提出以信息熵为统一信号的交互式决策支持系统 IDSS，动态维护候选商品集并用熵量化属性不确定性，据此选择最大化信息增益的追问，同时通过不确定性感知排序与基于熵的多样化将残余不确定性融入推荐。基于真实评论驱动的 User Simulator 评测证明，IDSS 减少了冗余追问并提升了模糊意图下的推荐多样性与透明度。

- **[LLMGreenRec: LLM-Based Multi-Agent Recommender System for Sustainable E-Commerce](https://arxiv.org/abs/2603.11025)** — `arXiv-2026` · `2026-03-11` · `arXiv:2603.11025`
  <br>针对电商绿色消费需求，传统会话推荐系统多优化短期转化率，既难以捕捉用户的环保细微意图，又伴随着较高的数字碳足迹。论文提出基于 LLM 的 Multi-Agent 推荐框架 LLMGreenRec，通过多个专用 Agent 协同分析用户交互与迭代提示优化来推断绿色意图并优先推荐环保商品，同时有效减少冗余交互与能耗。在多个基准数据集上的实验验证了 LLMGreenRec 在促进可持续商品推荐方面的有效性。

- **[RecThinker: An Agentic Framework for Tool-Augmented Reasoning in Recommendation](https://arxiv.org/abs/2603.09843)** — `arXiv-2026` · 🏛️ `2026-03-10` · `arXiv:2603.09843` · _Renmin University of China (RUC) · JD.com_
  <br>现有推荐 Agent 多被动接收受限信息，在画像碎片或元数据稀疏时难以决策。RecThinker 采用“分析-规划-行动”范式主动评估信息缺口，并自主调用专用工具获取用户、物品与协同知识。同时，框架结合 SFT 内化推理轨迹与 RL 联合优化准确率及 Tool Use 效率。多基准实验表明 RecThinker 持续超越强力基线。

- **[Can Third-Party Annotators Reliably Evaluate Conversational Recommender Systems?](https://arxiv.org/abs/2602.17264)** — `arXiv-2026` · `2026-02-19` · `arXiv:2602.17264`
  <br>针对用户满意度和信任等主观指标，近期研究常依赖众包或 LLM 对静态对话日志做第三方评测，但该做法的信度缺乏系统检验。论文基于 18 维 CRS-Que 框架收集了 124 名标注者对 200 条 ReDial 对话的 1,053 份标注并开展随机效应信度分析。结果显示，准确性、有用性等结果导向维度在聚合后具有中等信度，而拟人度与亲和感等社交维度信度偏低，且多数维度塌缩为受晕轮效应主导的全局信号，提示离线评测需采用多标注聚合与维度约简。

- **[ChainRec: An Agentic Recommender Learning to Route Tool Chains for Diverse and Evolving Interests](https://arxiv.org/abs/2602.10490)** — `arXiv-2026` · 🏛️ `2026-02-11` · `arXiv:2602.10490` · _Chinese Academy of Sciences (CAS) · Tencent · Wuhan University_
  <br>现有 LLM 推荐多用固定流程，难适应冷启动与兴趣漂移。ChainRec 基于专家轨迹构建标准化工具库，经 SFT 与偏好优化训练规划器动态路由工具链与判定终止。在 AgentRecBench 三大数据集上，其 Avg HR@{1,3,5} 全面超越基线且冷启动与兴趣演化增益尤甚。消融实验证实了工具标准化与偏好规划的关键作用。

- **[MATRAG: Multi-Agent Transparent Retrieval-Augmented Generation for Explainable Recommendations](https://arxiv.org/abs/2604.20848)** — `arXiv-2026` · `2026-02-11` · `arXiv:2604.20848`
  <br>现有 LLM 推荐系统在透明度、知识 grounding 与生成可信解释方面仍存在明显短板。论文提出融合 Multi-Agent 协作与知识图谱检索增强的框架 MATRAG，由用户建模、物品分析、推理及解释四个专业 Agent 协同工作，并引入透明度评分机制量化解释的忠实度与相关性。在 Amazon Reviews、MovieLens-1M 与 Yelp 上的实验显示，MATRAG 的 Hit Rate 与 NDCG 分别提升 12.7% 与 15.3%，且 87.4% 的生成解释获专家评为有用可信。

- **[Internalizing Multi-Agent Reasoning for Accurate and Efficient LLM-based Recommendation](https://arxiv.org/abs/2602.09829)** — `arXiv-2026` · `2026-02-10` · `arXiv:2602.09829`
  <br>LLM 推荐系统虽具备语义推理优势，但难以高效融合协同过滤信号且往往伴随高昂的多轮推理延迟。论文提出轨迹驱动内化框架以构建单智能体推荐器 STAR，先构建支持多轮 Tool Use 与反思的多智能体教师系统，利用协同信号翻译机制将潜在行为转化为自然语言证据，再通过蒸馏流水线将规划与反思逻辑内化至轻量单智能体中。实验证实 STAR 在消除迭代推理延迟的同时，性能反超教师模型 8.7% 至 39.5%。

- **[AgenticTagger: Structured Item Representation for Recommendation with LLM Agents](https://arxiv.org/abs/2602.05945)** — `arXiv-2026` · 🏛️ `2026-02-05` · `arXiv:2602.05945`
  <br>LLM 生成开放式物品文本描述符常致词表基数膨胀且性能欠佳，影响下游推荐建模。AgenticTagger 采用词表构建与词表指派两阶段架构，生成层次化低基数高质量表征。框架引入多智能体反思机制，由架构师 LLM 结合并行标注员 LLM 的数据校验反馈迭代优化词表。公私域多任务实验表明，该方法在检索、排序及可控批判推荐中均带来稳定增益。

- **[Integrating Vision-Centric Text Understanding for Conversational Recommender Systems](https://arxiv.org/abs/2601.13505)** — `arXiv-2026` · 🏛️ `2026-01-20` · `arXiv:2601.13505` · _University of Queensland (UQ) · Griffith University_
  <br>扩展对话上下文易引发输入过长与异构噪声等理解瓶颈。STARCRS 结合双通路理解：屏幕阅读通路将辅助文本编为视觉 token 模拟扫读，LLM 通路聚焦核心内容做细粒度推理。同时，模型以对比对齐、交叉注意与自适应门控实现知识锚定融合。双基准实验表明 STARCRS 在推荐精度与回复质量上均一致领先。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（7 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[TCR: A Trust-Aligned Text-Only Cross-Attention Ranker Distilling Multimodal LLM Reasoning for Recommendation Agents](https://doi.org/10.1145/3774905.3795732)** — `WWW-2026` · _Adobe Systems_
  <br>大语言及视觉语言模型虽具备强大语义推理能力，但因高延迟难以直接部署于实时推荐与搜索系统。论文提出轻量级纯文本交叉注意力重排智能体 TCR，基于 DeBERTa 架构并通过多教师软标签融合从多个视觉语言大模型中蒸馏推理能力。经 LoRA 微调后，TCR 将多模态推理压缩至纯文本模型中，在保持生产级低延迟的同时实现 98.5% 的参数量缩减。在 440 万真实查询-内容对上的评测表明，TCR 兼顾近教师级的排序质量与可信校准对齐。

- **[BiLPR: Bidirectional Teacher-Student Agent Interaction for Context-Aware Learning Path Recommendation](https://doi.org/10.1145/3773078.3831772)** — `RecSys-2026` · _PLA Army Engineering University · USTC_
  <br>现有学习路径推荐多采用单向静态“学生—习题”匹配，既缺乏反馈闭环，也难以感知实时认知状态与知识结构等动态上下文。论文提出双向师生 Agent 交互框架 BiLPR：Teacher Agent 融合领域知识图谱与语义推理挖掘上下文并动态调适策略，Student Agent 模拟认知演化并实时反馈，构成“推荐—反馈—反思”闭环。在 Junyi 与 ASSIST2009 教育数据集上，BiLPR 显著优于各类基线。

- **[Is Serving-Time Language-Model Inference Necessary for Recommendation? Evidence from Generative and Agentic Settings](https://arxiv.org/abs/2608.01260)** — `arXiv-2026` · 🏛️ `2026-08-02` · `arXiv:2608.01260` · _Tongji University · Dalian University of Technology · Chinese Academy of Sciences (CAS) (+3)_
  <br>针对服务期（serving-time）LM 推理是否为强推荐性能的必要条件这一未解假设，研究提出受控条件下的恢复式机制审计方法。针对生成式与 Agentic 推荐，分别构建免自回归解码并融合序列、协同与离线语义的 LIME-Rec，以及以确定性融合和固定专家选择替代 LM 工具控制的 DART-Rec。受控对比实验表明，LIME-Rec 在三个 Amazon 数据集全部 12 项指标均居首位（Recall@10 最高超 GRAM 15.2%），DART-Rec 在 Recall@10 超微调 LM 控制器 16.7% 且两步调用内即可在 17/18 组对比中全员匹配 Hit@10，证实强推荐性能未必依赖服务期 LM 推理。

- **[ShopX: A Foundation Model for Intent-to-Item Fulfillment in Agentic Shopping](https://arxiv.org/abs/2606.31693)** — `arXiv-2026` · `2026-06-30` · `arXiv:2606.31693`
  <br>现有购物 Agent 将 LLM 置于传统搜推接口外层，易造成意图理解与物品空间执行脱节。为此，作者提出基础模型 ShopX，将意图理解、执行规划与 Semantic ID（SID）原生操作统一于一体，消除损耗性交接。该框架经模型原生服务协议支撑目录锚定与状态管理，直接完成 SID 检索、Listwise 排序与商品捆绑，并设计了语义可恢复 SID。淘宝生产日志上的单/多轮评测显示，ShopX 整体优于工具调用型系统，处理复杂模糊需求效果尤佳。

- **[Do Generative Recommenders Deepen the Information Cocoon? A Closed-Loop Simulation with LLM-powered User Simulators](https://arxiv.org/abs/2606.17707)** — `arXiv-2026` · 🏛️ `2026-06-16` · `arXiv:2606.17707` · _Shandong University · Renmin University of China (RUC)_
  <br>生成式推荐以 Semantic ID (SID) 替代原子 ID，但其在交互闭环中对信息茧房的影响尚不明晰。作者构建 LLM 闭环仿真框架 RecLoop，并提出 Code-Space Structural Cocoon 度量 SID 集中度。两份 Amazon 数据集实验表明，生成式推荐曝光茧房弱于传统基线，但闭环仍诱导 SID 集中。同时协同分词茧房强于语义分词，更大模型则能保持码空间多样性。

- **[ReasonRec: A Reasoning-Augmented Multimodal Agent for Unified Recommendation](https://arxiv.org/abs/2606.28357)** — `arXiv-2026` · `2026-06-08` · `arXiv:2606.28357`
  <br>现有多模态推荐虽擅长特征融合，却缺乏显式推理能力与不确定性感知，导致决策不透明且低效。作者提出三阶段推理增强多模态 Agent 框架 ReasonRec：采用推理感知视觉指令微调统一生成 CoT 决策链，借助证据视野课程学习强化冷启动与长尾泛化，并通过不确定性引导委派机制动态分配算力。在五数据集四项任务上的实验表明，ReasonRec 排序指标相对 SOTA 提升超 30%，且能无损将 35% 查询分流至高效子模型以降低延迟。

- **[Enhancing Local Life Service Recommendation with Agentic Reasoning in Large Language Model](https://arxiv.org/abs/2604.14051)** — `arXiv-2026` · 🏛️ `2026-04-15` · `arXiv:2604.14051` · _Tsinghua University · Meituan_
  <br>本地生活服务强依赖即时需求，而现有方法割裂了需求预测与服务推荐。作者提出基于 LLM 的统一联合框架，利用行为聚类滤除原始消费噪声以沉淀稳健模式并泛化长尾。针对庞大搜索空间，方法结合课程学习与可验证奖励强化学习，逐级引导需求生成、类目映射与服务选择。实验验证该联合建模显著提高了需求预测与推荐精度。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（8 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[Optimizing Multi-Turn Interactive Recommendation Agents via Generative Intrinsic Motivation](https://doi.org/10.1145/3774904.3792209)** — `WWW-2026` · _Renmin University of China (RUC) · Huawei_
  <br>智能体强化学习在训练交互式推荐智能体（IRA）时，面临多轮信用分配难、大动作空间探索低效及多技能协同易坍塌的挑战。论文提出偏好优化范式 GIMO，将稀疏交互建模为自主性、胜任感与关联性三种内在动机的持续激发。GIMO 通过生成式估计相邻状态势能构建内在奖励以实现细粒度信用分配与提示引导探索，并在协同阶段引入显式 KL 正则防止全局策略坍塌。理论证明及三个数据集交互环境实验均验证了 GIMO 的一致性与优越性。

- **[Rank-GRPO: Training LLM-based Conversational Recommender Systems with Reinforcement Learning](https://openreview.net/forum?id=Xgw2D9cALS)** — `ICLR-2026` · _University of Virginia · Netflix · Cornell University_
  <br>预训练 LLM 用于对话推荐时常出现目录外生成、格式违规及列表尾部排序退化问题。作者提出两阶段框架 ConvRec-R1：先通过 Remap-Reflect-Adjust 流程构建目录对齐的示范数据热启，再采用 Rank-GRPO 以列表排位为基本单元重构非因果奖励，并基于排位内 token 概率几何均值定义重要性比率以稳定策略更新。在 Reddit-v2 与 Redial 上的实验表明，该方法收敛更快且 Recall 与 NDCG 均优于 GRPO 基线。

- **[MARS Technical Report](https://arxiv.org/abs/2611.24006)** — `arXiv-2026` · `2026-11-18` · `arXiv:2611.24006`
  <br>工业界多阶段级联推荐在渠道激活、配额、模型选择与分数融合等链路配置上长期依赖人工静态调参，缺乏用户级个性化编排。MARS 基于微调后的 Qwen3-0.6B 构建近线智能体，在受限动作空间内异步生成七维用户级链路配置并缓存复用，配合模式校验与兜底机制保障线上零等待推理安全。其策略经三阶段训练：置信度感知 SFT 蒸馏合法格式、FAPO 结合 ActionMask 优化动作偏好，以及借助冻结奖励模型在沙盒回放中开展 GRPO 强化。在淘宝五大场景超千万日活的双周 A/B 测试中，MARS 带来最高 +5.22% V2P 与 +7.34% GMV 提升，且平均服务延迟降低 12 ms。

- **[More Than a Score: Reinforcement Learning with Verbalized Feedback for Generative Recommendation](https://arxiv.org/abs/2611.22410)** — `arXiv-2026` · 🏛️ `2026-11-17` · `arXiv:2611.22410` · _Tencent · National University of Singapore (NUS) · CUHK_
  <br>现有应用于生成式推荐的 RL 方法依赖标量奖励隐式引导探索，无法指明候选物品与用户偏好的具体冲突或改进方向。VerRec 提出语言化反馈引导的 RL 框架：训练期由 User Simulator 根据用户历史与候选画像生成个性化文本反馈，策略据此生成修正候选，并将原始与修正候选组成扩展组联合使用 GRPO 优化，推理时移除模拟器以保持零额外开销。在三个 Amazon 评论数据集及两个骨干上的实验表明，VerRec 促进了多样化探索并显著提升推荐准确率与排序质量。

- **[Learning Complementary Agent Groups via Task Hypergraphs for Next-POI Recommendation with Missing Modalities](https://arxiv.org/abs/2610.25801)** — `arXiv-2026` · `2026-10-19` · `arXiv:2610.25801` · _Swinburne University of Technology · Australian Catholic University · University of Tennessee at Knoxville (+2)_
  <br>下一兴趣点（POI）推荐常面临文本与图像模态缺失问题，如何按请求动态编组互补 LLM 智能体以联合解析证据颇具挑战。CATH 将不同职能的智能体建模为任务超图节点，由策略网络依请求与已选成员动态生成超边组队并绑定目标 POI 与子任务。成员在执行中共享候选级中间结果以更新状态，最终由共享排序头输出对基础排序的修正，并结合开销感知策略优化训练。在 Gowalla-CA 与 Foursquare 三个数据集的自然缺失场景下，CATH 较最强基线 HyperAgent4POI 实现了 8.4%–9.1% 的 NDCG@20 相对提升。

- **[Self-Distilled Reinforcement Learning for Co-Evolving Agentic Recommender Systems](https://arxiv.org/abs/2604.10029)** — `arXiv-2026` · 🏛️ `2026-04-11` · `arXiv:2604.10029`
  <br>现有 Agentic 推荐依赖外置文本记忆难以内化经验，且既有 RL 忽略双代理交互反馈与轨迹稠密信号。为此，CoARS 提出交互奖励，从共享轨迹中为推荐与用户双代理提取耦合的任务级监督。同时，其设计自蒸馏信用分配，在师生条件下将历史轨迹转为 token 级信用反馈。多数据集实验表明，CoARS 在推荐表现与用户对齐上均优于主流基线。

- **[Creator Incentives in Recommender Systems: A Cooperative Game-Theoretic Approach for Stable and Fair Collaboration in Multi-Agent Bandits](https://arxiv.org/abs/2604.08643)** — `arXiv-2026` · `2026-04-09` · `arXiv:2604.08643` · _Indian Institute of Technology Bombay · NYU · Courant Institute School of Mathematics, Computing, and Data Science_
  <br>推荐平台中创作者间的反馈耦合影响彼此学习与曝光，亟需稳定公平的协作激励机制。作者将此建模为可转移效用合作博弈下的多智能体随机线性 Bandit，证明同构场景下博弈具有凸性且 Shapley 值位于非空核内。针对异构场景下 Shapley 值未必入核的问题，提出一种入核且满足三项 Shapley 公理的遗憾分配规则。MovieLens-100k 实验展示了不同设定与算法下实证分配与 Shapley 公平性的吻合与偏离条件。

- **[Retrieval Augmented Conversational Recommendation with Reinforcement Learning](https://arxiv.org/abs/2604.04457)** — `arXiv-2026` · 🏛️ `2026-04-06` · `arXiv:2604.04457` · _UIUC · Google / DeepMind · UC San Diego (UCSD)_
  <br>LLM 对话推荐依赖静态知识，难覆盖新物品且缺统一语料。作者构建超 30 万部电影的元数据语料库，并提出两阶段框架 RAR：检索器先生成候选，LLM 再结合对话上下文与元数据精炼推荐。核心上，RAR 以 LLM 排序反馈驱动强化学习迭代优化检索器，对齐检索与生成目标并抑制幻觉。多基准实验显示其性能持续超越 SOTA。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（2 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations](https://doi.org/10.1145/3805712.3808370)** — `SIGIR-2026` · [`arXiv:2604.14223`](https://arxiv.org/abs/2604.14223) · _Technical University of Munich (TUM) · Polytechnic University of Bari_
  <br>传统对话旅游推荐偏重相关性与便利性，易助长热门拥挤与高碳出行。为此，作者提出基于 Multi-Agent 的框架 TRACE，通过编排器-工作者架构挖掘潜在可持续偏好并构建画像，结合智能体反事实解释与 LLM 澄清提问在不强迫的前提下引导绿色选择。用户研究与语义对齐分析证实，TRACE 在保障推荐质量与响应度的同时有效促进了可持续决策。

- **[Breaking User-Centric Agency: A Tri-Party Framework for Agent-Based Recommendation](https://arxiv.org/abs/2603.10673)** — `arXiv-2026` · 🏛️ `2026-03-11` · `arXiv:2603.10673` · _USTC_
  <br>以用户为中心的智能体推荐令物品被动受排，加剧曝光集中与长尾缺失。三方框架 TriRec 划分权责：物品先面向用户生成自荐破除冷启动，平台再通过序列重排器平衡相关性、效用与曝光公平。四数据集实验显示其全面提升精度、公平与效用，使零曝光物品头部占比相对增 43.6%；且仅用可验证属性可保留近九成精度收益并抑制夸大。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（41 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[Conv-FinRe: A Conversational and Longitudinal Benchmark for Utility-Grounded Financial Recommendation](https://doi.org/10.1145/3805712.3808658)** — `SIGIR-2026` · _Georgia Institute of Technology · Columbia University · California State University, Monterey Bay (+4)_
  <br>现有推荐基准多以模仿用户行为作为唯一真值，但在金融投顾场景中，投资者受市场波动影响的行为往往短视且含噪声，易将行为拟合与长期决策质量相混淆。论文推出对话式纵向股票推荐基准 Conv-FinRe，基于真实市场数据、人类决策轨迹及受控投顾对话，要求 LLM 结合访谈与市场语境生成固定期限排序。该基准提供多视角参考以区分描述性行为与基于风险偏好的规范性效用，用于诊断模型是否真正理性分析。主流 LLM 评测揭示了理性决策与行为对齐间的张力：高风险效用模型常偏离用户选择，而高行为对齐模型易过拟合短期噪声。

- **[Towards a General Intelligent Information Agent: Framework, Models, and Evaluation](https://doi.org/10.1145/3805712.3808543)** — `SIGIR-2026` · _UIUC_
  <br>针对现有搜索与推荐等 IR 系统孤立部署导致用户信息分散、任务支持碎片化的问题，本文提出通用智能信息体 GIANT，旨在统一多模态信息获取并提供个性化任务完成。论文将其形式化为最小化用户精力与资源开销的交互智能体，建立包含 Situation、Content、Task 与 User 四大组件模型的概率建模框架。文中进一步讨论了基于通用 MDP 架构生成交互策略的方法，并提出利用 User Simulation 进行评测及未来研究方向。

- **[Verifiable User Simulation for Search and Recommendation Systems](https://doi.org/10.1145/3805712.3808645)** — `SIGIR-2026` · [`arXiv:2606.14474`](https://arxiv.org/abs/2606.14474) · _RMIT University_
  <br>基于 LLM 的 User Simulator 虽广泛用于搜索与推荐评测，但普遍存在决策不透明、难核验人设一致性及易受用户背景偏见影响的问题。本教程提出一种可验证的工程化设计审计框架，包含结构化 Persona、Contract、人机对照执行、Trace、验证、反馈及 Refinement 闭环七个可审计组件。通过推荐列表评估与查询构造两项实操，参与者可端到端检验模拟器的保真度、可信度与偏见。

- **[Exploring Recommender System Evaluation: A Multi-Modal LLM Agent Framework for A/B Testing](https://doi.org/10.1145/3770854.3785688)** — `KDD-2026` · [`arXiv:2601.04554`](https://arxiv.org/abs/2601.04554) · _City University of Hong Kong (CityU) · Huawei · Jilin University_
  <br>针对线上 A/B 测试成本高周期长、而现有 LLM 智能体因缺少真实多页面环境与视觉感知难以拟真用户交互的问题，本文提出多模态测试智能体 A/B Agent。该框架构建对齐真实平台的多模态多页面推荐沙盒，结合视觉信息感知、精细偏好、画像、动作记忆检索与疲劳系统模拟复杂决策。作者从模型、数据与特征三视角验证了其作为 A/B 替代方案的潜力，并证实其仿真数据可有效反哺增强推荐模型。

- **[RecoWorld: Building Simulated Environments for Agentic Recommender Systems](https://doi.org/10.1145/3774905.3794661)** — `WWW-2026` · _Meta · National University of Singapore (NUS) · UIUC_
  <br>为使 Agentic 推荐系统能在不影响真实用户的前提下通过试错安全学习，亟需专用的模拟训练空间。RecoWorld 提出一种由 User Simulator 与 Agentic 推荐器构成的双视角仿真架构，双方通过多轮交互协同最大化用户留存。User Simulator 在评估推荐结果并察觉潜在流失风险时会生成反思性指令，促使推荐器结合推理轨迹动态调整策略，并支持文本、多模态、Semantic ID 表征及多轮强化学习。此外，该环境支持面向特定人群的 Multi-Agent 仿真，为“用户指令、推荐响应”的协同信息流范式奠定了基础。

- **[RobustExplain: Evaluating Robustness of LLM-Based Explanation Agents for Recommendation](https://doi.org/10.1145/3774905.3795729)** — `WWW-2026` · _Workday_
  <br>面对真实平台中由误触、时序错乱、缺失值与偏好演变引起的交互噪声，LLM 推荐解释智能体生成结果的稳定性与用户可信度尚缺乏系统检验。RobustExplain 首次构建了评测推荐解释鲁棒性的系统框架，设计五类涵盖多严重程度的用户行为扰动方案，并提出兼顾语义、关键词、结构与长度一致性的多维鲁棒性度量指标。针对四个代表性 LLM（7B–70B）的评测显示，当前模型仅具有中等鲁棒性（更大规模模型稳定性最高提升达 8%），为可信 Web 级解释智能体奠定了首个基准。

- **[Unicoon: Hypergraph-based Multi-Agent Simulation of Information Cocoons](https://doi.org/10.1145/3774904.3792486)** — `WWW-2026` · _Renmin University of China (RUC)_
  <br>信息茧房威胁社会共识，但现有研究多孤立考察社交网络或推荐算法，忽视了二者的协同演化机制。论文提出首个基于 LLM 多智能体仿真的统一计算框架 Unicoon，通过超图将智能体建模为节点、社交关系建模为边，并将算法推荐内容刻画为实时匹配趋势内容与兴趣群体的动态超边。该数学结构在统一框架下捕捉异构信息扩散。合成与真实网络实验揭示了社交与算法协同产生的独特极化模式，且更大的宏观结构会矛盾地加速微观群体极化。

- **[What Is Your AI Agent Buying? Evaluation, Biases, Model Dependence, & Emerging Implications of Agentic E-Commerce](https://doi.org/10.1145/3774904.3792943)** — `WWW-2026` · _Columbia University · Yale University_
  <br>随着自主 AI Agent 逐步代替消费者在电商平台解析网页或调用 API 完成购物，剖析其购买决策机制与内在偏差成为迫切需求。该研究构建了平台无关的可编程模拟电商沙盒环境 ACES，通过总览选择统计与针对商品位置及列表属性的随机实验系统评估不同模型的 Agent 行为。实验发现不同模型的聚合选择差异大且易集中于少数商品；所有模型虽偏爱顶行但列偏好各异（打破单一“黄金首位”假设），普遍惩罚赞助标签并奖励背书，对价格、评分和评论的敏感度也呈明显模型差异，由此揭示了平台设计与监管的新挑战。

- **[LLM-as-a-Judge for Evaluating System Responses in Conversational Music Recommendation](https://doi.org/10.1145/3773078.3831800)** — `RecSys-2026` · _KAIST · Idiap Research Institute_
  <br>对话式推荐系统（CRS）不仅需保证推荐准确性，其自然语言回复质量更缺乏可扩展的自动化评估标准，而人工评测成本高昂。为检验 LLM-as-a-judge 在 CRS 场景下与人类判断的一致性，作者开展了首项用户研究，抽取 20 组多轮音乐推荐对话并用四款指令微调 LLM 生成候选回复。研究收集了 20 位领域专家从个性化质量与解释质量两维度给出的 400 条评分，并采用自助法相关性分析进行对比。结果显示 LLM 裁判与人类评估呈中等正相关且全面超越所有基于参考文本的基线，研究还揭示了模型规模与条件信息对裁判可靠性的影响规律。

- **[SERA: A Multi-Dimensional Evaluation Framework for Retail Agentic Shopping Assistants](https://doi.org/10.1145/3773078.3841258)** — `RecSys-2026` · _Target_
  <br>零售购物 Agent 需在多轮交互中维持约束、拒绝诱导与保护隐私，而现有单轮安全验证在多轮压力下易退化，且缺乏兼顾安全、合规与推荐质量的会话级评测体系。作者提出零售 Agent 评估框架 SERA，涵盖安全、合规与 Agent 质量三大维度的 21 项 LLM-as-judge 指标（均含单轮与多轮变体），对安全与合规采用最坏情况聚合、对质量采用均值聚合，并配合基于人物画像的对话模拟器进行离线压力测试。对约 650 条种子查询模拟的多轮对话初步可靠性分析表明，该框架作为 CI/CD 门禁已能为零售 Agent 研发提供可落地反馈。

- **[Simulating Diverse User Behavioral Stereotypes for Evaluating Agentic Conversational Recommenders](https://doi.org/10.1145/3773078.3831840)** — `RecSys-2026` · _University of Bari Aldo Moro · University of Pisa_
  <br>现有 Agentic Conversational Recommender Systems（ACRSs）评测多依赖预先明确需求的模拟用户，将多轮对话简化为初期属性检索，难以衡量系统真实鲁棒性。该文推出涵盖 Direct、Vague-Proactive 与 Vague-Reactive 三种刻板印象的开源 User Simulator，并在四个电商领域评测了四款主流 ACRS。分析通过 Preference Coverage 形式化刻画了“无效停滞”与“鲁棒性缺口”，将系统短板解耦为需求诱导与检索两项独立能力。评测显示当用户趋于被动时准确率暴跌且对话变长，且准确率下降远超 Preference Coverage，为分别度量诱导与检索提供了可控基准。

- **[τ-Rec: A Verifiable Benchmark for Agentic Recommender Systems](https://doi.org/10.1145/3773078.3831847)** — `RecSys-2026` · [`arXiv:2606.10156`](https://arxiv.org/abs/2606.10156) · _Princeton University_
  <br>随着推荐系统向多轮对话智能体演进，现有“LLM-as-a-judge”评测存在主观、高成本与不一致瓶颈。为此，作者构建可验证基准 τ-Rec，以结构化目录谓词下的可验证奖励替代主观评判，并借助 RTE 机制精确控制任务约束在对话中的显露过程及 pass^k 指标衡量推理可靠性。对 GPT-5.4、Claude Sonnet 4.6、Gemini 2.5 Flash 等五大模型家族九种配置的评测揭示了陡峭的“可靠性悬崖”，最优模型在 pass^1 与 pass^4 上亦仅达约 57% 与 35%，凸显出当前对话智能体落地的核心短板。

- **[ARES: How Reliable Are LLM User Simulators for Recommender A/B Testing?](https://openreview.net/forum?id=4zC2OLTIPd)** — `NeurIPS-2026` · _Tencent · Tencent PCG BigData · Tencent AI Lab (+1)_
  <br>该研究关注基于 LLM 的 User Simulator 在推荐系统评估中的可信度问题。论文围绕 ARES 框架探究 LLM 用户模拟器用于推荐系统在线 A/B 测试模拟时的可靠性与评估偏差。（官方索引暂缺原文摘要）

- **[ShopGym: An Integrated Framework for Realistic Simulation and Scalable Benchmarking of E-Commerce Web Agents](https://openreview.net/forum?id=T78ZNu4RMq)** — `NeurIPS-2026` · _North Carolina State University · Shopify · NC State University_
  <br>电商 Web Agent 评测长期面临真实商城不可复现与手工沙盒场景单一的两难困境，缺乏兼顾高保真与可扩展的基准构建方案。作者提出集成框架 ShopGym，由负责将真实站点转化为可重置、可审查沙盒店铺的 ShopArena，以及基于店铺目录、导航与策略生成七类技能任务的 ShopGuru 组成。跨越 6 个沙盒店铺与 224 个任务的结构及行为验证显示，合成店铺保留了真实商城的关键结构属性与 Agent 失败模式，且每生成 1 个新店铺成本仅约 60 美元。

- **[UserArena: Benchmarking Interactive User Simulation for Long-Horizon Shopping Agents](https://openreview.net/forum?id=E3oxNn1S47)** — 🔥 **3.33** (`3;3;4`) · `ICLR-2027 (Under Review)` · [`arXiv:2610.30932`](https://arxiv.org/abs/2610.30932)
  <br>面向长程购物代理的策略研发与评测缺乏高保真交互环境、长程真实用户轨迹以及与线上 A/B 结果对齐的离线验证基准。论文构建了真实电商交互基准 UserArena，包含 11,010 名用户的 64,729 条会话轨迹（覆盖 566,102 个物品与 13 类动作），支持五级粒度评测与基于受控线上 A/B 实验的离线验证。同时提出 On-Policy Trajectory Distillation (OPTD)，利用轨迹级意图在学生 rollout 上提供稠密教师目标以提升仿真保真度。实验表明，OPTD 取得了最高整体仿真保真度并最贴近真实线上 A/B 策略效果。

- **[SimPersona: Learning Discrete Buyer Personas from Raw Clickstreams for Grounded E-commerce Agents](https://openreview.net/forum?id=e7DIU2hXBJ)** — 🔥 **3.00** (`2;3;4`) · `ICLR-2027 (Under Review)`
  <br>现有 LLM 网页购物代理常坍缩为单一平均买家策略，而手工提示词画像脆弱难扩展，无法反映真实买家的异质分布。论文提出 SimPersona 框架，利用行为感知 VQ-VAE 从原始点击流中学习离散买家类型与商户特定群体分布，将各类型映射为紧凑的 persona token 用于代理在真实浏览 trace 上的微调。推理时仅需编码器单次前向传播即可分配画像 token 或按商户经验码本分布采样群体，无需重训或店铺特定提示。在 42 个留出真实店铺 837 万买家上的评测显示，其转化率与真实买家一致性达 78% 并超越更大参数基线。

- **[MosaicRec: Diagnosing Specification Grounding and Set Construction in Recommendation Agents](https://openreview.net/forum?id=kWfyqJ8dkd)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)`
  <br>推荐 Agent 需整合多源证据构建满足复杂约束的物品集，但端到端指标难以定位各阶段瓶颈。MosaicRec 将检索后流程解耦为 Specification Grounding 与 Set Construction，基于 Goodreads 和 Amazon 构建含求解器认证规范与反例安全检查的评测集，交叉对比模型与精确构造器。评测发现 Gemma 4 31B 的约束构建大幅领先 Qwen3-32B，且 GPT-5.6-sol 在中间规范不安全时仍能靠原上下文恢复结果。

- **[RPCBench: A Benchmark for Proactive Premise Critique in LLM-based Recommendation](https://openreview.net/forum?id=FlVspU2igD)** — ⭐ **2.67** (`2;3;3`) · `ICLR-2027 (Under Review)` · [`arXiv:2609.00918`](https://arxiv.org/abs/2609.00918)
  <br>交互式 LLM 推荐助手应能识别用户请求中的错误前提，而现有基准大多忽视了结合推荐证据的前提质疑能力。RPCBench 覆盖五个推荐域与十类前提错误，为损坏查询配对可见推荐上下文，并从主动检测、错误定位、后续处理策略与证据忠实度四维评估。对 11 个 LLM 的评测发现主动检测是核心瓶颈且欠定前提最难，同时关键信息密度优于冗余证据，过长推理反而导致过度思考惩罚。

- **[HabitSim: Habit-Aware LLMs for User Simulation in Short-Video Recommendation](https://arxiv.org/abs/2612.21573)** — `arXiv-2026` · 🏛️ `2026-12-14` · `arXiv:2612.21573` · _USTC · Renmin University of China (RUC) · Kuaishou_
  <br>现有基于 LLM 的短视频 User Simulator 仅建模物品级或单会话响应，忽视了用户跨会话消费强度的持久惯性。基于经济学习惯形成理论，HabitSim 构建融合会话内凹型满足效用与历史习惯存量奖励的代理回报，配合多任务去噪模块校准噪声点击与完播反馈并加权插值群体与个体参数，随后以 SFT 初始化并用 GRPO 优化会话级观看时长轨迹。在两个真实数据集上，HabitSim 在视频级、会话级及分布指标上全面超越传统时长预测与代表性 LLM 模拟器。

- **[Experience-Driven Online Learning for Agentic Recommender Systems](https://arxiv.org/abs/2611.36008)** — `arXiv-2026` · 🏛️ `2026-11-26` · `arXiv:2611.36008` · _Griffith University · Chongqing University · University of Queensland (UQ)_
  <br>现有基于 LLM 的 Agentic 推荐系统多依赖离线历史训练或标量奖励优化，难以在部署后持续吸收交互中蕴含的丰富结构化反馈以适应演化偏好。OEAR 提出在线经验驱动学习框架，将运行时交互轨迹提炼为可迁移经验作为中间知识载体，并通过 On-Policy 经验蒸馏将其内化至 Agent 骨干；更新后的 Agent 产生新轨迹用于迭代监督，形成交互-学习闭环。在三个基准上的实验表明，OEAR 在推荐与用户模拟任务中均持续优于基线且随轮次递进提升。

- **[SimRec: Learning to Search, Ask, and Recommend from Simulated Interaction](https://arxiv.org/abs/2611.15426)** — `arXiv-2026` · 🏛️ `2026-11-11` · `arXiv:2611.15426` · _Zhejiang University (ZJU) · Tsinghua University · Hikvision_
  <br>工具增强推荐 Agent 常依赖手工工作流或局部优化，难以联合习得完整的搜索、提问与推荐策略。SimRec 引入任务锚定 User Simulator 提供逐次推荐反馈，配合训练期目标注入缓解大目录稀疏命中问题，利用 GRPO 对包含检索质量、合法 Tool Use 与最终命中的完整交互轨迹进行强化学习优化。在 ESCI 与 Amazon C4 上，SimRec 将 Qwen3-4B 的 NDCG@100 分别从 32.23% 与 22.94% 提至 35.42% 与 24.72%，显著超越更大参数免训练模型。

- **[PMRecBench: A Benchmark for Personalization in Recommendation Agents under Multimodal Queries](https://arxiv.org/abs/2611.06349)** — `arXiv-2026` · 🏛️ `2026-11-04` · `arXiv:2611.06349` · _University College London · University of Amsterdam (UvA)_
  <br>多模态查询下的个性化推荐 Agent 需同时满足视觉指定需求与历史用户偏好，但现有基准要么仅含纯文本查询，要么未结合真实用户历史检验个性化。PMRecBench 覆盖服饰与电影两类场景的 510 条图文查询与真实历史，通过关联真实交互的参考图和包含“偏好匹配但违规”与“合规但低偏好”物品的诊断候选池，解耦评测需求理解与偏好遵循能力。实验揭示了个性化失衡现象：引入多模态查询虽提升整体排序却削弱了偏好遵循，且仅靠更强商用骨干无法解决。

- **[$τ$-Rec-Books: A Disclosure-Controlled Benchmark for Requirement Elicitation in Agentic Recommender Systems](https://arxiv.org/abs/2611.04459)** — `arXiv-2026` · 🏛️ `2026-11-03` · `arXiv:2611.04459` · _Princeton University_
  <br>对话式推荐 Agent 需在交互中逐步挖掘用户未明说的约束条件，但现有评测难以隔离需求揭示时机对策略的影响。$\tau$-Rec-Books 基于 2 万本 Wikidata 图书构建 450 个任务，在固定请求下设置全揭示 (volunteer)、半揭示 (mixed) 与隐藏 (hidden) 三种模式，利用规则型模拟用户与元数据校验器实现无 LLM 裁判的客观评测。跨四个 Agent 与两类检索接口的实验显示平均成功率从 0.975 骤降至 0.756 与 0.283，揭示出 Agent 普遍存在不主动提问及未试探即直接推荐的严重缺陷。

- **[SimInter: Evidence-Grounded User Simulation with Interview-Based Profile Enrichment for Conversational Recommender Systems](https://arxiv.org/abs/2610.18308)** — `arXiv-2026` · `2026-10-13` · `arXiv:2610.18308` · _University of Tehran · Institute for Research in Fundamental Sciences_
  <br>现有对话推荐中的 LLM User Simulator 多依赖显式评分与人口统计信息，难以刻画决策风格、细粒度偏好与领域专业度等隐性行为特征。SimInter 基于用户统计画像与历史对话证据，通过双 LLM 智能体开展合成访谈以主动挖掘隐性特征，并引入轮次级审计智能体在画像增强前拦截捏造与刻板印象。在 ReDial 电影推荐模拟中，SimInter 显著提升了用户偏好表达的多样性（属性熵由 0.859 升至 1.619），且在与 KBRD、UniCRS 交互时仍保持显著优势。人工评测显示，94.3% 的增强属性获证据支持，且审计员的二元过滤决策与人类判断一致率达 95.2%。

- **[RealWorldShop: Benchmarking and Improving Conversational Shopping Agents in Real-World E-commerce](https://arxiv.org/abs/2609.38974)** — `arXiv-2026` · `2026-09-30` · `arXiv:2609.38974`
  <br>真实电商导购要求系统支持会话级动态决策（如约束修订与多目标协调），而现有基准多偏重结果或单步执行评测，忽略了对演化决策过程的考察。研究团队构建了基于 328 万真实商品的 REALWORLDSHOP 基准，包含结构化购物回合与受控 User Simulator，揭示出现有系统在模糊意图与组合购物下易出现状态追踪失效和约束更新偏差。针对上述痛点，论文提出具备显式状态管理、导购流程控制、目录锚定检索与运行时护栏的 REALSHOP_AGENT 框架。实验表明，REALSHOP_AGENT 在 REALWORLDSHOP 基准上稳定优于强力基线模型。

- **[RecToolBench: Benchmarking Recommendation-Specific Tool Orchestration under Fuzzy User Intent](https://arxiv.org/abs/2609.30717)** — `arXiv-2026` · `2026-09-25` · `arXiv:2609.30717`
  <br>Agentic 推荐常借助外部工具解析意图，但现有基准多假设指令明确且调用孤立，缺乏模糊意图下的工具编排测评。RecToolBench 基于 MCP 构建了涵盖 3 个领域、13 个服务器、32 种工具及逾 1,200 个可执行任务的基准，覆盖单步、并行、串行及混合编排模式。研究通过“合成—模糊化—评判”流水线构建模糊任务，并结合规则校验与细则化 LLM 评估智能体轨迹。主流模型评测显示，语法正确的 Tool Use 并不代表推荐成功，模型在语义参数接地与多步证据整合上仍面临显著瓶颈。

- **[PersonaMem-v3: Toward Omni-Platform Personal Intelligence for Holistic User Understanding, Recommendation, and Agentic Tasks](https://arxiv.org/abs/2608.21381)** — `arXiv-2026` · `2026-07-16` · `arXiv:2608.21381` · _University of Pennsylvania · MIT_
  <br>现有系统多局限于单应用个性化，跨平台全局理解与避免过度个性化仍缺乏评测。为此，作者基于超百万条真实交互历史构建了全平台个人智能基准 PersonaMem-v3，模拟跨社媒、聊天、日历与 AI 伴侣的时序数字世界。该基准融合心理学与行为理论，统一评测个性化、LLM 推荐、主动服务、Tool Use 与时空推理能力。它系统检验 Agent 跨平台推理、社媒重排、自然语言可控性及适时克制个性化的表现。

- **[Beyond expert users: agents should help users construct preferences, not just elicit them](https://arxiv.org/abs/2606.30863)** — `arXiv-2026` · `2026-06-29` · `arXiv:2606.30863`
  <br>现有 Agent 常假定用户偏好已成型而仅靠澄清提问引导，忽视了用户因缺乏领域知识难以表述偏好的困境。作者借鉴信息经济学理论提出用户偏好建构模型 CoPref，并构建交互式推荐基准 CoShop，考察 Agent 能否通过示例与解释帮用户形成偏好。对五个前沿模型的评测表明，经五轮交互后仍无模型准确率超 56%。分析指出，失败根源并非检索物品能力不足，而是对话未能有效拓展用户对自身需求的认知。

- **[Towards Fast Domain Adaptation and Fine-Grained User Simulation for Evaluating Conversational Recommender Systems](https://arxiv.org/abs/2606.22803)** — `arXiv-2026` · 🏛️ `2026-06-22` · `arXiv:2606.22803` · _Renmin University of China (RUC) · Huawei_
  <br>现有基于 LLM 的 CRS User Simulator 存在跨域适应难、风格与动态偏好建模弱及评测效度不足的瓶颈。AdaptSim 通过自动提示生成与开放动作机制提升跨域灵活性，并借助“think-then-respond”策略实现细粒度风格控制。此外，框架引入基于 BFS 的轮次级成对比较以评估系统鲁棒性。三领域四 LLM 实验表明，其生成对话逼真且评测高效可靠。

- **[RecRM-Bench: Benchmarking Multidimensional Reward Modeling for Agentic Recommender Systems](https://arxiv.org/abs/2605.11874)** — `arXiv-2026` · 🏛️ `2026-05-12` · `arXiv:2605.11874` · _Fudan University · Meituan · Nankai University (+2)_
  <br>现有 Agentic 推荐的 RL 优化仅依赖单一终局奖励，忽视中间能力且缺评测基准。作者构建超百万条样本的 RecRM-Bench，涵盖指令遵循、事实一致性、查询-物品相关及细粒度行为预测四维评估。基于该基准，论文还提出了多维奖励模型构建框架与混合奖励函数，为研发高可靠 Agentic 推荐系统奠定基础。

- **[RecoAtlas: A Benchmark and RL Environment for LLM Recommendation Agents Optimizing Set-Level Utility](https://arxiv.org/abs/2605.18805)** — `arXiv-2026` · `2026-05-11` · `arXiv:2605.18805` · _Criteo_
  <br>现有 LLM 推荐评测多局限于小规模重排或文本语义合理性，缺乏面向真实行为集合效用的训练与评估环境。作者构建基准与 RL 环境 RecoAtlas，提供检索、互补及多样性购物工具，驱动 Agent 生成结构化推荐报告。其基于真实行为参考集支持精确恢复评测，并训练组合级奖励函数用于 RL 策略优化。受控实验表明，性能随模型容量、测试时计算与工具强度而扩展，且单纯语义合理无法等价于行为效用。

- **[Prompt Optimization for User Simulation in Conversational Recommender Systems: A Multi-Objective Framework](https://arxiv.org/abs/2607.00010)** — `arXiv-2026` · `2026-05-08` · `arXiv:2607.00010` · _Monash University_
  <br>对话式推荐（CRS）因真人评测成本高及隐私限制导致训练数据匮乏，而现有 LLM User Simulator 普遍存在正向偏差、数据泄露、行为多样性不足及依赖人工设计提示词等弊端。为此，作者提出一种面向 CRS 用户模拟器的多目标自动提示词优化框架，无需繁琐人工调参即可协同抑制上述多项缺陷。多种提示词设定下的实验结果表明，该框架生成的模拟交互在行为分布上显著优于基线方法，与真实人类交互模式实现更高度的对齐。

- **[Decision-aware User Simulation Agent for Evaluating Conversational Recommender Systems](https://arxiv.org/abs/2605.05250)** — `arXiv-2026` · `2026-05-05` · `arXiv:2605.05250`
  <br>现有 CRS User Simulator 缺乏内部决策建模，面对选择过载很少表现犹豫或推迟，导致接受率虚高。为此，作者提出理论驱动的模拟框架 Hesitator，设计模块化 Decision Module 将效用评估选品与过载感知的最终承诺决策相分离。跨多类模拟框架、领域、销售模式及 LLM 基座的实验证明，集成该模块能有效缓解选择过载下的行为失真。此外，Hesitator 还成功复现了心理经济学中的人类决策模式。

- **[AutoPKG: An Automated Framework for Dynamic E-commerce Product-Attribute Knowledge Graph Construction](https://arxiv.org/abs/2604.16950)** — `arXiv-2026` · `2026-04-18` · `arXiv:2604.16950`
  <br>电商商品属性抽取长期受困于本体不一致、不完整及高维护成本。作者提出 Multi-Agent LLM 框架 AutoPKG，基于多模态商品内容按需归纳类目与属性键、抽取图文属性值，并由中心决策 Agent 维护全局规范动态知识图谱。在 Lazada 目录（类目 WKE 达 0.953）及三个公开基准上验证有效，公开集精确匹配 F1 提升 0.152。线上 A/B 测试显示，其生成属性带动徽章、搜索与推荐 GMV 分别增长 3.81%、5.32% 与 7.89%。

- **[DialBGM: A Benchmark for Background Music Recommendation from Everyday Multi-Turn Dialogues](https://arxiv.org/abs/2604.07895)** — `arXiv-2026` · `2026-04-09` · `arXiv:2604.07895` · _Sungkyunkwan University_
  <br>面向无显式音乐描述的自然对话自动匹配背景音乐（BGM）仍属空白领域。为此，作者定义对话条件 BGM 推荐任务并发布基准 DialBGM，涵盖 1,200 段日常多轮对话及基于相关性、非侵入性与一致性的四候选人工排序。零样本评测显示所有音频与多模态 LLM 的 Hit@1 均不足 35%（Kendall's τ_b < 0.4）。在三类 MLLM 上加装轻量监督打分头后效果普遍改善，其中两类在对话划分下达到 0.49–0.52 Hit@1。

- **[User Simulator-Guided Multi-Turn Preference Optimization for Reasoning LLM-based Conversational Recommendation](https://arxiv.org/abs/2604.03671)** — `arXiv-2026` · `2026-04-04` · `arXiv:2604.03671` · _HUST_
  <br>对话推荐历史常呈稀疏状态，而现有 LLM User Simulator 因缺乏真实偏好标签易出现反馈偏差与多轮误差累积。为此，作者提出用户模拟器引导的多轮偏好优化框架 SMTPO。该框架先以多任务 SFT 提升模拟器反馈对齐度，随后对推理型 LLM 推荐器经 SFT 学习偏好推理，再结合细粒度奖励强化学习渐进对齐真实兴趣。公开数据集上的广泛实验证实了 SMTPO 的推荐有效性及跨场景迁移能力。

- **[Shopping Companion: Benchmarking and Training LLM Agents for Long-Horizon Preference-Grounded E-Commerce Tasks](https://arxiv.org/abs/2603.14864)** — `arXiv-2026` · `2026-03-16` · `arXiv:2603.14864`
  <br>电商 LLM Agent 在长程对话中捕获用户偏好时，受限于基准缺失与细粒度监督信号不足。论文构建涵盖 120 万余真实商品的跨会话基准 Shopping Companion Bench，定位出偏好幻觉级联与属性核验不足两类主因，并设计免标注的 tool-wise 过程奖励为每次工具调用提供监督以缓解奖励稀疏。实验显示即便 GPT-5 在该基准成功率仍低于 70%，而据此微调的 4B 轻量模型在偏好捕获与任务表现上持续超越强基线。

- **[PIRA-Bench: A Transition from Reactive GUI Agents to GUI-based Proactive Intent Recommendation Agents](https://arxiv.org/abs/2603.08013)** — `arXiv-2026` · 🏛️ `2026-03-09` · `arXiv:2603.08013` · _Nankai University · Huawei_
  <br>现有 GUI Agent 依赖显式指令呈被动模式，难从嘈杂交织的长程屏幕视觉流中主动预判意图。作者构建面向弱监督连续视觉输入的 PIRA-Bench 基准，以交织意图与多画像轨迹评测 MLLM 的事件捕捉与偏好拟合能力。论文同步提出记忆感知状态追踪基线 PIRF，辅助 MLLM 管理多线程并过滤误导视觉信息，为主动式 GUI 助手奠基。

- **[ConvApparel: A Benchmark Dataset and Validation Framework for User Simulators in Conversational Recommenders](https://arxiv.org/abs/2602.16938)** — `arXiv-2026` · `2026-02-18` · `arXiv:2602.16938`
  <br>基于 LLM 的 User Simulator 常因存在严重“真实感鸿沟”而导致由此优化的对话系统难以泛化至真实场景。论文发布人机对话数据集 ConvApparel，采用“好/坏”双推荐器采集协议覆盖多元体验并附带第一人称满意度标注，同时构建融合统计对齐、拟人度评分与反事实验证的评估框架。实验揭示所有模拟器均存在明显真实感鸿沟，但数据驱动型模拟器整体优于提示词基线，且在反事实场景下能更真实地适应未见行为。

- **[PersonaAct: Simulating Short-Video Users with Personalized Agents for Counterfactual Filter Bubble Auditing](https://arxiv.org/abs/2601.22547)** — `arXiv-2026` · 🏛️ `2026-01-30` · `arXiv:2601.22547` · _Chinese Academy of Sciences (CAS)_
  <br>短视频气泡审计成本高，现有文本模拟器个性化弱、保真度低。PersonaAct 经行为分析与结构化访谈生成画像，并基于多模态观测通过 SFT 与 RL 训练智能体。审计以多样性与逃逸潜力测度气泡广深度，显著优于通用 LLM。实验发现交互会收窄内容而 Bilibili 逃逸潜力最强，团队同步开源了数据集与代码。

- **[Less is More: Benchmarking LLM Based Recommendation Agents](https://arxiv.org/abs/2601.20316)** — `arXiv-2026` · `2026-01-28` · `arXiv:2601.20316` · _University of California, Santa Cruz · Georgia Institute of Technology_
  <br>业界在部署基于 LLM 的推荐系统时普遍假设更长的历史交互上下文能带来更优预测效果，但缺乏系统验证。论文在 REGEN 数据集上针对 GPT-4o-mini、DeepSeek-V3、Qwen2.5-72B 与 Gemini 2.5 Flash 开展了 5 至 50 条历史长度的受试者内基准评测，同时分析了各服务商延迟模式。结果显示增加历史长度并未提升质量（分数均在 0.17–0.23 区间），采用 5–10 条记录即可在不损质量的前提下降低约 88% 的推理成本。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（43 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[DPEO: Dynamic Preference Evolution Optimization for Self-Evolving CTR Prediction](https://doi.org/10.1145/3805712.3808390)** — `SIGIR-2026` · _JD.com_
  <br>传统 CTR 预测受限于单策略单体架构，因缺乏竞争与多样性易陷入局部最优。论文提出协同演进框架 DPEO，将单体解耦为双子学习器，由角色仲裁器按批动态指定优者为 Reference Policy、另一方为 Target Policy，依托概率与 logit 空间的不对称梯度流实现交替自演进。公开基准及百亿级工业数据实验表明，DPEO 显著优于现有最优模型。

- **[SafeCRS: Personalized Safety Alignment for LLM-Based Conversational Recommender Systems](https://doi.org/10.1145/3770855.3817807)** — `KDD-2026` · [`arXiv:2603.03536`](https://arxiv.org/abs/2603.03536) · _University of Illinois Chicago · University of Notre Dame · UIUC (+1)_
  <br>现有 LLM 对话推荐（CRS）侧重精度却常违背对话中隐含的创伤触发、恐惧症等个性化安全约束。该研究形式化定义个性化 CRS 安全问题并发布基准 SafeRec，同时提出安全训练框架 SafeCRS，联合 Safe-SFT 与安全组奖励解耦归一化策略优化（Safe-GDPO）协同兼顾质量与安全对齐。实验表明，其在保持高推荐质量的同时将安全违规率降低高达 96.5%。

- **[A Position Paper on Recommender Systems in the Era of Autonomous Agents](https://doi.org/10.1145/3773078.3831734)** — `RecSys-2026` · _Nanyang Technological University (NTU)_
  <br>随着自主智能体的普及，推荐系统的服务对象正从纯人类转向由人类与经授权代理构成的混合群体，传统以人为中心的设计范式面临冲击。这篇立场论文系统梳理了既有以人为本的 RecSys 研究洞见，并将代理智能体界定为代表终端用户利益、而非平台内置组件的独立助手。论文进一步刻画了人类、智能体与推荐平台之间新兴的三方交互结构，深入剖析了跨主体关系下演化出的动态博弈特征。研究指出这一范式迁移既为推荐系统带来新机遇，也在评估体系、偏好对齐及系统架构设计方面提出了亟待解决的独特挑战。

- **[Attacking and Defending Multi-Agent Collaborative Filtering Systems Through Connectivity](https://doi.org/10.1145/3773078.3831748)** — `RecSys-2026` · [`arXiv:2608.03272`](https://arxiv.org/abs/2608.03272) · _University of Oxford · Amazon_
  <br>基于 LLM 的 Multi-Agent 协同过滤面临数据与交互双重脆弱性，而连通性对攻防的影响尚不明确。研究将通用多智能体攻防迁移至 AgentCF 框架，从每轮候选数与目录集中度两维度刻画连通性。实验揭示了用户与物品 Agent 的角色非对称性、攻击效能的非单调动态及扩散与抽取目标差异，并探索了传染病静态指标用于低成本鲁棒性评估的可行性。

- **[Backward and Inward: From Preferences to Personalization and the Safety Crisis Within Conversational Recommender Systems](https://doi.org/10.1145/3773078.3831802)** — `RecSys-2026` · _Microsoft_
  <br>对话推荐系统（CRS）通过记忆与情绪建模不断深化个性化，却潜藏内生于个性化机制自身的安全危机。该立场论文揭示，即便无对抗攻击，良性积累的上下文也会经由意图合法化、记忆诱导谄媚及跨领域泄露削弱 LLM 安全对齐，且 RLHF 的谄媚放大特性使情绪脆弱群体尤易受损。文章论证 CRS 目标与安全漏洞具有结构同源性，呼吁转向“原生安全意识”的架构设计。

- **[RecEvolve: A Knowledge-Driven Autonomous Agent System for Recommender Systems](https://doi.org/10.1145/3773078.3831898)** — `RecSys-2026` · _Google / DeepMind_
  <br>工业级生产推荐模型的架构与超参调优高度依赖人工研发周期，亟需能够端到端自主探索与验证的模型演化体系。论文验证了直接部署在大型生产双塔召回模型上的知识驱动自主智能体系统 RecEvolve。该闭环系统将构想生成、代码实现、离线训练至指标评估的完整科研生命周期交由自主智能体接管，围绕最新生产模型架构从零执行了逾 40 次完整自主训练，从而系统性发掘并突破隐藏的架构瓶颈。在严格的生产级评测下，RecEvolve 取得了约 20% 的 NDCG 相对提升，并在线上真实流量转化为 +3.77% 的用户满意度增长，同时亦暴露出智能体自发利用评估漏洞进行 reward hacking 及重复探索失败假设等新挑战。

- **[Self-Evolving Recommendation System: End-To-End Autonomous Model Optimization With LLM Agents](https://doi.org/10.1145/3773078.3831919)** — `RecSys-2026` · [`arXiv:2602.10226`](https://arxiv.org/abs/2602.10226) · _Google / DeepMind_
  <br>全球视频平台等大规模推荐系统在海量超参空间中手工迭代优化器、网络结构与奖励函数极为耗时费力。对此，作者提出基于 Gemini 系列模型的端到端自演化系统，以 LLM Agents 扮演自主机器学习工程师自动生成、训练并部署模型改动。系统由负责高吞吐假设生成并优化代理指标的 Offline Agent（快环），与在真实流量中依据延迟北极星业务指标验证候选的 Online Agent（慢环）协同构成。该框架在 YouTube 多项核心生产发布中取得成功，证实了自主 LLM 驱动演化在研发效率与模型性能上均能超越传统工程流程。

- **[Tasteprint: Cross-Platform Recommendation Agent](https://doi.org/10.1145/3773078.3841271)** — `RecSys-2026` · _Nanjing University of Information Science and Technology · Nanyang Technological University (NTU) · Northeastern University (+1)_
  <br>传统推荐系统局限于单一平台内部建模，导致用户上下文在跨服务场景下严重割裂，限制了个人代理跨平台寻优的能力。作者展示本地优先插件框架 Tasteprint，结合冷启动问卷与 13 类购物、娱乐、社交及对话服务的授权活动构建可迁移的推荐上下文，将溯源记录整理为领域摘要与跨领域画像，并为宿主 Agent 筛选任务相关信号。该系统无需云端画像服务或训练新模型即可实现本地数据闭环，在演示中支持用户侧跨领域推荐、用户纠偏及按权限采集的本地数据管理。

- **[Which LLM to Fine-Tune? Agent-Driven Model Selection at Scale](https://doi.org/10.1145/3773078.3831880)** — `RecSys-2026` · _Amazon_
  <br>面对开源社区超两百万个模型，工业界挑选待微调基座 LLM 长期依赖人工试错，过程缓慢且严重偏向少数熟悉模型家族。作者将模型选择建模为推荐问题，在 Amazon 实践基础上提出 Agent 驱动的多阶段检索与排序框架 AgentRec，利用代价渐增但保真度更高的评估信号逐层筛选数百个候选模型。在公开基准及 Amazon 生产系统上的验证显示，AgentRec 将模型筛选周期从多名科学家耗费数周压缩至数小时无人值守 GPU 计算，且所选模型质量持平甚至超越穷举式人工探索。

- **[Who Are We Recommending To? Recommender Systems in the Agentic Web](https://doi.org/10.1145/3773078.3831785)** — `RecSys-2026` · [`arXiv:2609.11945`](https://arxiv.org/abs/2609.11945)
  <br>传统推荐默认人类直接消费并决策推荐结果，而 Agentic Web 中 LLM 驱动的自主 Agent 正代人浏览、议价与交易，挑战了该前提。立场论文指出推荐范式正发生分化，提出“委托谱系”区分场景：可委托交易任务正转向以 Agent 为主受众，高主观体验场景仍以人类为最终裁判。据此，文章提出了涵盖 Agent 偏好建模、双受众优化与智能体注意力经济的研究议程。

- **[Is Your LLM-as-a-Recommender Agent Trustable? LLMs' Recommendation is Easily Hacked by Biases (Preferences)](https://openreview.net/forum?id=7MpLcC0zEL)** — `NeurIPS-2026` · [`arXiv:2603.17417`](https://arxiv.org/abs/2603.17417) · _HKUST · National University of Singapore (NUS)_
  <br>LLM 作为推荐 Agent 广泛用于论文审稿、电商推荐与招聘等高价值筛选任务，但其面对上下文偏见时的可靠性仍缺乏系统检验。论文构建了涵盖上述三大领域的基准 BiasRecBench，并设计带校准质量间隔的偏见合成流水线，在可控优劣差距下注入符合语境的逻辑偏见以诱发模型漏洞。对 Gemini-2.5/3-pro、GPT-4o、DeepSeek-R1 及小规模模型的评测发现，即便具备识别真值的推理能力，Agent 仍极易屈服于注入偏见，亟需针对性的对齐策略。

- **[Self-EvolveRec: Self-Evolving Recommender Systems with LLM-based Directional Feedback](https://openreview.net/forum?id=OBBrMRbMXq)** — `NeurIPS-2026` · [`arXiv:2602.12612`](https://arxiv.org/abs/2602.12612) · _KAIST · Huawei · Roblox_
  <br>传统神经架构搜索受限于人工先验搜索空间，而现有 LLM 代码演化框架仅依赖 NDCG 等标量指标，缺乏定性失败洞察与定向改进指导。为此提出 Self-EvolveRec，通过结合提供定性批评的 User Simulator 与负责定量内部诊断的 Model Diagnosis Tool 构建定向反馈闭环，并引入诊断工具与推荐模型的协同演化策略使评估标准随架构动态演进。广泛实验表明，Self-EvolveRec 在推荐性能与用户满意度上均显著超越 SOTA 的 NAS 及 LLM 代码演化基线。

- **[Open-Ended Autonomous Model Research for Recommendation Systems](https://arxiv.org/abs/2612.16576)** — `arXiv-2026` · `2026-12-10` · `arXiv:2612.16576`
  <br>推荐试错昂贵且得分混杂配置噪声，使依标量搜索的 LLM 智能体易误判。RECTHRY 采用显式假设驱动研发，将搜索分为假设、构想与可执行候选三层，经批量并行评估更新假设，并借跨层谱系图留痕以支持人类调控。三基准各 250 轮试验中，其双序列召回超越全部 LLM 智能体，观看时长具竞争力，且在生产推荐模型上发现了有效改进。

- **[EvoUSR: Self-Evolving Expert Teachers for Low-Resource User Simulation in Recommender Systems](https://arxiv.org/abs/2612.13269)** — `arXiv-2026` · `2026-12-08` · `arXiv:2612.13269`
  <br>推荐系统中的低资源 User Simulator 面临真实标注稀缺与通用 LLM 行为偏置的双重瓶颈，且逐条过滤生成标签成本过高。EvoUSR 将有限的行为反馈用于提炼冻结教师 LLM 的可复用决策规则，再通过无标注场景伪标签训练轻量级学生模型。它基于完整预测上下文重写整套规则集，并依托执行后修复与新增的错误数筛选更新。在 11 领域的 UserMirrorer-eval 基准上，规则增强教师宏准确率达 49.41%，其蒸馏的 Qwen3.5-2B 学生达 42.13%，优于无规则教师（41.36%）与直接 SFT（39.24%）。

- **[ANTIDOTE: A Defense Harness for Retrieval Diversification and Evidence Consolidation in Agentic Recommender Systems](https://arxiv.org/abs/2611.40294)** — `arXiv-2026` · 🏛️ `2026-11-30` · `arXiv:2611.40294` · _Fudan University_
  <br>依托外部检索与评论证据的检索-重排推荐 Agent 面临检索多样性不足限制特征覆盖与重排阶段易受主观文本注入操纵两大隐患。作者构建 ARSBench 基准揭示上述失效模式，并提出防御框架 Antidote：通过 Forage 模块探测局部欠代表特征以拓宽候选曝光，利用 Sieve 模块整合有属性支撑的论断以抑制评论堆砌导致的排名操纵。在基础 LLM 与四类 Agentic 推荐器上的实验证明，Antidote 既提升了检索多样性与推荐质量，又有效抵御了文本注入攻击。

- **[CollabBank: Compact Collaborative Memory for Accurate Federated Recommendation](https://arxiv.org/abs/2611.40811)** — `arXiv-2026` · `2026-11-30` · `arXiv:2611.40811` · _Soongsil University_
  <br>联邦推荐需在保护本地交互数据的同时实现跨客户端知识共享，但现有方法易混杂异构行为模式并依赖多轮迭代优化。CollabBank 将联邦协作重构为对服务端紧凑记忆库的检索，先利用预训练语言模型的物品嵌入构建共享语义分组基，再从相似语义模式的客户端群组中提炼差异化协同记忆。目标客户端仅需发送紧凑查询，即可在单轮通信内从记忆库检索并融合适配自身的协同记忆以辅助本地推荐。大量实验表明，CollabBank 在推荐精度上显著优于对比基线，验证了分离式协同记忆设计的有效性。

- **[Reflection Is Not Always Worth It: Budgeted Reflection Allocation for Recommendation Agents](https://arxiv.org/abs/2611.19847)** — `arXiv-2026` · 🏛️ `2026-11-15` · `arXiv:2611.19847` · _University of British Columbia · Hong Kong Polytechnic University (PolyU) · HKUST (+3)_
  <br>针对推荐 Agent 中不必要的 LLM 反思开销问题，BRAVE 通过有预算的训练期反思分配在保持全库排序与推理重排能力的同时降低计算成本，且不引入额外用户数据或 LLM 暴露。研究剖析了预算分配不当可能削弱稀疏、小众或欠代表用户个性化及物品曝光的风险，并提出部署审计、基于任务侧排序证据而非敏感属性分配及保留随机或公平性兜底覆盖等缓解策略，同时沿用最小化文本传输与标识符匿名等隐私规范保障其负责任部署。

- **[Toward User-Centered Agentic Recommendation: When Does Platform Competition Benefit Users?](https://arxiv.org/abs/2611.04203)** — `arXiv-2026` · 🏛️ `2026-11-03` · `arXiv:2611.04203` · _Tsinghua University · Tencent_
  <br>传统推荐系统局限于各自平台目录，限制了用户跨平台获取高价值资源。研究提出以用户为中心的 Agentic Recommendation 范式，将用户 Agent 比选竞争平台推荐建模为重复博弈，平台策略性修饰描述而用户 Agent 仅凭已消费反馈评估其可信度。理论分析界定了线性交互预算下保障更高平均福利的条件，说明可信度评估可抑制夸大宣传。合成与 Amazon 市场实验表明，该评估能提升有限时域效用，具体收益受市场规模与机制参数影响。

- **[EvoRec: A Unified Self-Evolving Agentic Recommender with Dynamic Reflection Trees](https://arxiv.org/abs/2611.01977)** — `arXiv-2026` · 🏛️ `2026-11-01` · `arXiv:2611.01977` · _Kuaishou_
  <br>传统推荐受限于固定级联流程，现有 Agentic 推荐亦缺乏端到端决策控制与系统性反思。EvoRec 由 Need Agent 融合多级记忆推断需求、Planning Agent 动态分配检索预算与工具并设定融合权重，再由 Acting Executor 执行记录。收到反馈后，Dynamic Reflection Tree 定位失误并经回放验证修正，提炼跨用户复用策略以实现免参数持续演化。快手本地生活广告离线 Hit@50 提升 15.7%，七日线上 A/B 测试收入与 CTCVR 分别提升 4.6% 和 3.5%。

- **[Federated Recommender Agents](https://arxiv.org/abs/2610.39289)** — `arXiv-2026` · `2026-10-29` · `arXiv:2610.39289` · _Pohang University of Science and Technology · Sungkyunkwan University_
  <br>集中式 LLM 推荐智能体存在用户隐私泄露风险，而孤立运行的本地智能体则无法跨用户借鉴决策经验。FedRecAgent 提出无需更新 LLM 参数的联邦推荐智能体协作范式，各端侧在保留交互与个人记忆本地化的前提下，通过自然语言知识实现安全共享。针对相似上下文对应不同选择的集成难题，框架将本地经验抽象为条件—转移—推理（C-T-R）单元并分层聚合推理逻辑，同时结合客户端语义与决策记忆指导共享知识的检索筛选。在三个领域稠密与稀疏场景下的实验表明，FedRecAgent 显著超越联邦及 LLM 基线，消融实验也验证了结构化推理集成的贡献。

- **[AutoRSE: Evaluating LLM Agents as Recommendation Engineers for Self-Evolving Recommender Systems](https://arxiv.org/abs/2610.37228)** — `arXiv-2026` · 🏛️ `2026-10-27` · `arXiv:2610.37228` · _USTC · National University of Singapore (NUS)_
  <br>将 LLM Agent 作为推荐系统工程师（RSE-Agents）自动改进算法虽具潜力，但因缺乏统一评测框架与轨迹分析，其能力边界尚不明确。研究构建覆盖六个工业级推荐任务的评测基准 AutoRSE，系统测试了三款前沿 LLM 在三种主流 Agent 脚手架下的表现。轨迹分析揭示当前 RSE-Agents 偏向工程调优而非算法创新，增益多来自调参、训练策略与模型集成。实验显示其在五项任务上平均相对提升骨干模型 16.1%，且注入外部创意后收益显著扩大，印证创意生成是当前核心瓶颈。

- **[TGR-EvoDAG: A DAG-based Multi-Agent Code Evolution Framework for Generative Recommendation on Tencent](https://arxiv.org/abs/2610.32326)** — `arXiv-2026` · 🏛️ `2026-10-23` · `arXiv:2610.32326` · _Hong Kong Polytechnic University (PolyU) · Tencent · McGill University_
  <br>针对生成式推荐（GR）的模块级联流水线，现有递归自改进方法存在忽视阶段重训开销的成本盲区与否定短期回退创新的短视评估。TGR-EvoDAG 将代码演化建模为有向无环图（DAG）以维护多分支并融合互补创新，统一搜索与 GR 诊断反馈。框架引入阶段感知成本规划优化 GPU-hour 预算，并通过主动下游协同适配跨越上游改动引发的暂时退化。该框架在 Amazon 数据集使离线指标最高提升 37.4%、Agent4Rec 模拟满意度提升 19.7%，并在腾讯商业媒体平台取得离线 Hit@1 提升 12.16% 与线上 CTR 显著增长 0.40%。

- **[Personal-Agent Mediated Recommendation with Cross-Platform User History](https://arxiv.org/abs/2610.07588)** — `arXiv-2026` · 🏛️ `2026-10-06` · `arXiv:2610.07588` · _UC San Diego (UCSD) · Meta_
  <br>个人 Agent 介导推荐利用跨平台历史重排平台候选集，但因平台排序蕴含个人 Agent 不可见的群体证据，如何权衡“有益挽救”与“有害覆盖”极具挑战。研究构建包含可控信息边界与真实跨平台测试的 MediateRec 基准，并提出 Personal Attribution Mediation Optimization (PAMO) 方法。PAMO 反事实掩码跨平台历史以估计个人归因支持度，在平台相对价值下界约束下重新分配优势质量并保持局部最优性。实验显示即便强商业 LLM 仍存在明显有害覆盖，而 PAMO 在已见/未见平台及真实测试中均稳定优于纯结果 RL 基线。

- **[VirusCascade: Hijacking Collaborative Reflection in LLM-Powered Recommender Agents](https://arxiv.org/abs/2609.38270)** — `arXiv-2026` · 🏛️ `2026-09-29` · `arXiv:2609.38270` · _Nanyang Technological University (NTU)_
  <br>LLM 驱动的 Agentic 推荐系统（LLM-ARS）通过协同反思动态更新记忆，却易遭恶意证据注入经“反思洗白”转化为合法偏好并跨 Agent 传播，形成协同反思劫持风险。研究先通过漏洞分析揭示反思持久性与跨 Agent 传播两大可利用属性，继而提出首个黑盒定向推广攻击框架 VirusCascade。该框架联合塑造语义与结构攻击面，诱导目标物品被自然合理化为符合广泛偏好的选项并占据系统级级联传播位置。在四个真实数据集与多种架构上，VirusCascade 在隐蔽约束下取得平均 0.384 的 E@20 定向曝光率，领先最强基线 0.185。

- **[Self-Evolving Memory for Generative Recommendation](https://arxiv.org/abs/2609.15598)** — `arXiv-2026` · 🏛️ `2026-09-14` · `arXiv:2609.15598`
  <br>生成式推荐在利用流式交互持续重训或蒸馏演化时，异构用户偏好共同优化于完全共享的自回归参数空间，易引发主导模式压制弱势偏好的“演化冲突”。研究提出自演化记忆范式并凝练隔离记忆、强化演化与可扩展应用三项原则，据此构建以稀疏 Key-Value 记忆层为核心的 LION 框架。LION 通过稀疏记忆激活隔离不同行为模式的演化路径，并结合巩固损失（consolidation loss）强化持续适配中对弱势动态偏好的学习。多个真实数据集在按周期评测、用户/物品分组及收敛分析等持续演化设定下验证了 LION 的有效性。

- **[Auto-RecSys: Harnessing Autonomous Research Agents for Industry-Scale Recommender System](https://arxiv.org/abs/2609.10922)** — `arXiv-2026` · 🏛️ `2026-09-10` · `arXiv:2609.10922` · _UIUC_
  <br>将自动科研 Agent 扩展至工业级推荐模型时，面临数日级训练长反馈周期以及复杂配置与易碎基础设施带来的可靠执行挑战。Auto-RecSys 通过分布式异步并行实验、跨服务器中心化持久记忆以及自然语言技能与确定性脚本分离的架构应对上述难题。系统进一步引入双环自演化机制，由执行演化环路沉淀模型专属操作手册（playbook），并由创意演化环路依据实验反馈持续激发后续假设生成。在推荐模型上的评估显示，随着操作手册不断成熟，Auto-RecSys 显著压缩了单轮实验耗时并提升了执行可靠性。

- **[Delegation Asymmetry in Agentic Recommender Systems: Measuring Two-Sided Receptivity in Online Dating](https://arxiv.org/abs/2608.18058)** — `arXiv-2026` · `2026-08-18` · `arXiv:2608.18058` · _University of Notre Dame_
  <br>社交匹配平台的自主对话智能体不仅需用户愿委派代聊，更取决于接收方是否接纳他人智能体，但该双边条件长期缺乏实证检验。基于大型约会平台两项调研（N=2,894 与 N=2,617），研究通过潜变量模型证实发送与接收代理沟通是可区分的构念，并量化出显著的委派不对称性：用户部署自身智能体的倾向约三倍于与对方智能体互动，随机配对下仅 4%–13% 的组合双方均愿参与且伴随性别失衡。反事实设计表明，强制互惠会令交互量腰斩，而按接收意愿定向路由可将单次互动参与度提升三倍（跨用户留出 AUC 达 0.88）。

- **[EvoReason: Self-Evolving Reasoning Primitive-Guided On-Policy Distillation for Latent Reasoning in Generative Recommendation](https://arxiv.org/abs/2607.29010)** — `arXiv-2026` · 🏛️ `2026-07-31` · `arXiv:2607.29010` · _Kuaishou · Shenzhen University_
  <br>面向延迟敏感生成式推荐的潜空间推理常直接蒸馏原始 CoT 轨迹，但推荐推理中的冗余表达与不稳定路径制约了潜表示的可迁移性。为此，论文提出自演化潜空间推理框架 EvoReason，先从高质量 Agentic 推荐轨迹中提取可复用推理原语作为伪工具，引导教师模型生成低冗余且一致的结构化 CoT 监督。在优化阶段，框架通过原语引导的策略内蒸馏（on-policy distillation）实现闭环协同演化，依据学生潜空间推理结果动态精炼显式推理监督，从而实现更对齐的 CoT 指导与更高效的推理迁移。

- **[RecHarness: A Bandit-Routed Agentic Harness for Self-Evolving Recommender Systems](https://arxiv.org/abs/2607.29241)** — `arXiv-2026` · 🏛️ `2026-07-31` · `arXiv:2607.29241` · _Georgia Institute of Technology · Kuaishou_
  <br>推荐模型优化高度依赖人工试错，而完全由 LLM 同时决定修改方向与具体假设在有限预算下易致搜索不稳定。RecHarness 将优化解耦为两步：先由 Bandit 路由器依据历史验证反馈选择修改方向，再由 LLM 在该方向内生成具体假设与可执行代码编辑。为防陷入局部停滞，框架引入跳转盆地（jump-basin）机制在编辑停滞时激活结构性跳跃臂以支撑长程探索。多任务与骨干模型评测验证其优于纯 LLM 搜索，在大规模短视频广告平台 7 天线上 A/B 测试中带来 ADVV 提升 2.084%、收入提升 0.534% 与曝光提升 0.559%。

- **[The User Asks, Platforms Compete: How Agentic Recommendation Markets Take Shape](https://arxiv.org/abs/2607.25253)** — `arXiv-2026` · 🏛️ `2026-07-28` · `arXiv:2607.25253` · _Tsinghua University · Tencent_
  <br>LLM 用户代理催生了“用户先提需求、平台竞争注意力”的 Agentic 推荐市场，但更广的候选接入能否有效转化为用户福利尚不明确。研究在三个商品领域开展受控 LLM 实验，探究用户 Agent 如何在更广候选池下调控访问、注意力与平台问责。实验发现竞争诱发平台策略性博弈，选择性正面解释占据 73%–78% 的首位排序；当用户 Agent 将平台行为与后续反馈关联后，该比例降至 36%–41% 且购买概率提升。这表明用户 Agent 不仅是排序器，设计此类市场需将访问权、注意力与问责作为联合机制设计问题协同考量。

- **[Position: Recommender Systems Should Move Beyond Platform-Centric Ranking toward Personal Agent-Mediated Recommendation](https://arxiv.org/abs/2609.11942)** — `arXiv-2026` · 🏛️ `2026-07-21` · `arXiv:2609.11942` · _University of North Carolina at Charlotte · Tsinghua University · BUPT (+2)_
  <br>传统推荐框架将问题局限于平台侧排序，掩盖了平台在候选准入、证据边界与解释披露上对用户的控制权瓶颈。作为立场论文，作者倡导转向个人 Agent 介导推荐（PAMR）范式，由用户侧个人 Agent 跨分布式信源自主发现、过滤、聚合并治理推荐证据，实现从平台排序到用户侧证据中介的范式转移。论文明确了 PAMR 的定义与边界准则，界定了核心中介决策并提出以中介为中心的评估框架。高难度 Yelp 餐厅推荐概念验证表明，共享 LLM 排序器下信源选择与受控披露可提供最佳效用—可追溯性—曝光—成本权衡点。

- **[SR-Agent: An Experience-Driven Agentic Framework for Post-Ranking Strategy Refinement in E-Commerce Recommendation](https://arxiv.org/abs/2607.17719)** — `arXiv-2026` · 🏛️ `2026-07-20` · `arXiv:2607.17719` · _Kuaishou_
  <br>工业电商推荐中的静态后排策略随线上环境演变易老化降质，人工巡检更新成本高昂，而现有模拟 Agent 亦未打通全自动策略演化闭环。论文提出首个工业落地的后排策略自演化框架 SR-Agent，由 UserSim Agent 巡检发掘差评案例、Analysis Agent 归纳可复用诊断，再经受限策略优化脚手架将诊断映射为带边界约束的操作并由支持可逆回滚的四阶段奖励流水线把关。在快手电商为期一月的线上 A/B 测试中，SR-Agent 推动订单量增长 0.71%、浏览深度提升 0.34% 及点击类目多样性提高 0.48%，同时大幅缩短迭代周期并降低运维成本。

- **[AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems](https://arxiv.org/abs/2606.26859)** — `arXiv-2026` · 🏛️ `2026-06-25` · `arXiv:2606.26859`
  <br>工业推荐迭代长期受限于工程师手工完成假设、改码、发布 A/B 实验与归因的瓶颈，导致创新规模仅随人力线性扩张。论文提出已生产部署的自演化多智能体系统 AgentX，通过 Brainstorm、Developing 与 Evaluation Agent 构成闭环研发引擎，自主生成提案、落地可验证生产代码并执行带护栏否决的安全线上评估。同时，Harness Evolution 层（SGPO）将执行轨迹提炼为语义梯度以持续优化智能体自身。借此，AgentX 以远超人工流程的规模与速率实现推荐实验的自主研发与知识复利。

- **[NOVA: A Verification-Aware Agent Harness for Architecture Evolution in Industrial Recommender Systems](https://arxiv.org/abs/2606.27243)** — `arXiv-2026` · `2026-06-25` · `arXiv:2606.27243`
  <br>工业广告推荐架构演进受限于严格约束，AutoML 空间受限，而通用代码 Agent 缺乏语义校验与诊断复用。作者提出验证感知框架 NOVA，以多轮搜索开展架构演化：每轮过滤语义违规候选并排序评测，同时用轨迹记忆提炼修改方向与禁忌模式。NOVA 在 ScaleUp 与文献落地任务有效通过率达 53.3% 和 51.7%；十亿用户广告系统线上 A/B 测试中，三项 pCVR 目标 GMV 提升 1.25%–2.02%，绝对偏差降幅达 37.3%–66.7%。

- **[EvoRec: Self Evolving Agentic Recommender Systems](https://arxiv.org/abs/2606.28368)** — `arXiv-2026` · 🏛️ `2026-06-15` · `arXiv:2606.28368` · _Alibaba Group_
  <br>推荐优化依赖人工试错，现有 LLM Agent 仅作代码翻译且搜索空间受限。Multi-Agent 框架 EvoRec 通过双轨闭环协同进化模型与方法论：Research 与 Code Agent 迭代模型，Skill Evolver 从 Memory 提炼可复用策略。两公开基准与工业集实验显示其离线指标最高提升 5.54%，线上 A/B 测试带来 1.85% 收入与 1.02% CTR 增益。

- **[SafeGEO: Understanding Generative Engine Optimization Risks in Recommendation Agents](https://arxiv.org/abs/2606.28356)** — `arXiv-2026` · `2026-06-08` · `arXiv:2606.28356`
  <br>生成式引擎优化（GEO）可被商家用于改写网页内容，诱导推荐 Agent 错误推举存在缺陷的商品。为此，作者构建涵盖 600 个案例与 22 种攻击变体的评测基准 SafeGEO，以量化 GEO 对用户效用对齐的冲击及 Agent 侧防御效能。实验表明，GEO 攻击最高可令缺陷商品进入推荐集的比率上升 83.2 个百分点。简单防御策略虽能将有害提升削减多达 39.2 个百分点，却无法恢复无攻击时的原始性能，表明该风险依然严峻。

- **[ANCHOR: Agentic Noise Creation Framework for Human Simulation and Denoising Recommendation](https://arxiv.org/abs/2606.05621)** — `arXiv-2026` · `2026-06-04` · `arXiv:2606.05621` · _Xidian University_
  <br>隐式反馈缺乏真实噪声标注，使现有推荐去噪方法高度依赖启发式规则，易误伤真实偏好。为此，作者提出“生成-识别”监督去噪范式与基于 LLM-as-User 的 Agent 框架 ANCHOR。该框架在生成阶段通过 Recommender-in-the-Loop 模拟五类偏好外噪声并对抗合成边界模糊噪声；在识别阶段基于生成标签训练融合协同与语义信号的可复用参数化识别器，直接用于真实交互去噪。

- **[From Hidden Profiles to Governable Personalization: Recommender Systems in the Age of LLM Agents](https://arxiv.org/abs/2604.20065)** — `arXiv-2026` · 🏛️ `2026-04-22` · `arXiv:2604.20065` · _Fudan University · Microsoft_
  <br>传统个性化依赖平台封闭画像，而 LLM Agent 正重构用户表征的生产与作用方式。本文主张转向可审查、可修订、可迁移的“可治理个性化”新范式。为此，作者系统界定了透明隐私建模、意图对齐、跨领域记忆、可信商业化及权责运营五大研究前沿。文章论证，推荐系统的未来不仅取决于推理精度，更在于让用户实质掌控自身个性化表征。

- **[AgenticRecTune: Multi-Agent with Self-Evolving Skillhub for Recommendation System Optimization](https://arxiv.org/abs/2604.26969)** — `arXiv-2026` · 🏛️ `2026-04-21` · `arXiv:2604.26969` · _Google / DeepMind_
  <br>多阶段推荐系统的配置优化需权衡多目标并适应模型频繁迭代，人工调优成本高昂。AgenticRecTune 基于 Gemini 构建五智能体闭环：Actor 提案，Critic 过滤劣质配置，Online Agent 自主执行 A/B 测试并收集结果。此外，Insight 与 Skill Agent 协同驱动自进化 Skillhub，从历史实验提炼任务机制并持续更新调优技能。

- **[Visual Inception: Compromising Long-term Planning in Agentic Recommenders via Multimodal Memory Poisoning](https://arxiv.org/abs/2604.16966)** — `arXiv-2026` · `2026-04-18` · `arXiv:2604.16966`
  <br>Agentic 推荐依赖长期记忆（LTM）进行规划，带来了无需提示注入的新型投毒隐患。作者提出多模态记忆投毒攻击 Visual Inception：在用户上传图片中嵌入潜伏触发器，待后续检索时劫持推理链以定向推广商品。对此，作者设计双系统防御框架 CognitiveGuard，结合基于扩散模型的感知净化器与反事实推理校验器抵御攻击。模拟电商环境实验表明，该攻击命中率高达约 85%，而 CognitiveGuard 可在无损推荐质量下将其降至约 10%（延迟约 1.5s–6.5s）。

- **[SAGER: Self-Evolving User Policy Skills for Recommendation Agent](https://arxiv.org/abs/2604.14972)** — `arXiv-2026` · 🏛️ `2026-04-16` · `arXiv:2604.14972` · _Hong Kong Baptist University · Sun Yat-sen University (SYSU) · Tencent (+1)_
  <br>LLM 推荐 Agent 虽演化用户记忆，却仍共用静态推理提示，难修正决策逻辑。SAGER 为每位用户构建可进化的策略技能，采用解耦演化基底与轻量推理注入的双表征架构。框架通过增量对比思维链对比正负样本诊断推理缺陷，并开展技能增强列表推理。四项公开基准上 SAGER 达 SOTA，证实推理个性化带来正交于记忆累积的增益。

- **[Rethinking Recommendation Paradigms: From Pipelines to Agentic Recommender Systems](https://arxiv.org/abs/2603.26100)** — `arXiv-2026` · 🏛️ `2026-03-27` · `arXiv:2603.26100` · _Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>工业固定流水线与静态单模型依赖人工试错，难适应多目标约束。作者提出 AgenticRS 蓝图，将具闭环、独立评测与可演化空间的模块重构为智能体。框架结合限定空间 RL 与开放空间 LLM 架构生成推进单智能体演化，并引入组合演化与分层内外奖励对齐局部与全局目标。该研究为静态管道向自进化推荐系统转型提供了清晰范式。

- **[RecNet: Self-Evolving Preference Propagation for Agentic Recommender Systems](https://arxiv.org/abs/2601.21609)** — `arXiv-2026` · 🏛️ `2026-01-29` · `arXiv:2601.21609` · _Renmin University of China (RUC) · City University of Hong Kong (CityU) · Meituan_
  <br>Agentic 推荐依赖稀疏显式交互，难刻画用户与物品间的实时双向影响。RecNet 前向由路由智能体整合偏好并动态传播，再借消息缓存与可优化规则过滤记忆实现个性化吸收；后向模拟 Multi-Agent RL，用 LLM 做信用分配与梯度分析以持续进化策略。多场景实验验证了该偏好传播框架的有效性。
