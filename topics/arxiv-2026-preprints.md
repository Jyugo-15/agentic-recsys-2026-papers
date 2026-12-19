# arXiv 2026 推荐 Agent 与核心大组预印本雷达（2026.01–12.17）

> 已严格去重 Track 1/2 重复论文 ｜ 收录全部 **135 篇 `🤖 Core-Agent`** + **179 篇大组 `📎 Adjacent`**（共 **314 篇**），组内 `🤖 Core-Agent` 与 `🏛️ 大组` 优先、按日期倒序 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 用户状态与长期记忆（26 篇）](#t1)
  - [🛠️ 规划、工具调度与对话 Agent（54 篇）](#t2)
  - [🧬 生成式推理与 Semantic ID（127 篇）](#t3)
  - [🎯 RL 后训练、奖励与信用分配（32 篇）](#t4)
  - [⚖️ 因果推断、去偏与反事实推荐（12 篇）](#t5)
  - [📊 用户模拟、沙盒与评测基准（30 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全隐私（33 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [用户状态与长期记忆 / User State & Lifelong Memory](#t1) | 26 | 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。 |
| 🛠️ | [规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents](#t2) | 54 | 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [生成式推理与 Semantic ID / Generative Reasoning & Semantic ID](#t3) | 127 | 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。 |
| 🎯 | [RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment](#t4) | 32 | 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。 |
| ⚖️ | [因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec](#t5) | 12 | 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。 |
| 📊 | [用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation](#t6) | 30 | 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy](#t7) | 33 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 用户状态与长期记忆 / User State & Lifelong Memory（26 篇）

> 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。

- **[Agent Memory as Recommendation: Recommender-System Design for Long-Term Memory of LLM Agents](https://arxiv.org/abs/2610.34673)** — `🤖 Core-Agent` · 🏛️ `2026-10-26` · `arXiv:2610.34673` · _Fudan University_
  <br>跨会话服务的 LLM Agent 需在有限上下文与成本预算下，从庞大记忆库中挑出多会话问题所需的全部证据。研究将其形式化为有预算的 slate recommendation，提出复用候选生成、排序学习与 slate 构建且免 LLM 调用的 AgentMemRec 框架。通过级联完备性分解，该框架在 LongMemEval 多会话任务上超越 A-Mem、HippoRAG 2 等基线 10 至 31 个百分点。同时，其服务成本比 64 次调用的 LLM 重排器低 3.2 倍，并在 LoCoMo 上免写入调用超越 Mem0 与 Zep。

- **[AgentWebRec: Compact Evidence Fusion over the Agent Web for Personalized Recommendation](https://arxiv.org/abs/2610.01705)** — `🤖 Core-Agent` · 🏛️ `2026-10-01` · `arXiv:2610.01705` · _Beihang University · HKUST_
  <br>在“用户—Agent Web—平台”新通路中，证据分散于互不透明的个人 Agent 中，受限于有限查询且存在高噪声与语义异构，使传统集中式训练难以适用。研究将该问题重构为有限预算下的任务时证据获取与融合，提出保持记忆本地化的 AgentWebRec 框架。针对单次决策，框架融合平台物品语义与目标用户 Agent 私有记忆，并在本地证据不足时有条件查询邻近用户 Agent 获取互补偏好。在四个 InstructRec 数据集上，AgentWebRec 持续超越基线模型，消融实验亦验证了各层证据的互补增益。

- **[ReMem: Rethinking Perception and Memory in Long-Context Recommendation Agents](https://arxiv.org/abs/2609.37311)** — `🤖 Core-Agent` · 🏛️ `2026-09-29` · `arXiv:2609.37311` · _Hong Kong Polytechnic University (PolyU) · Nanyang Technological University (NTU)_
  <br>现有用户侧推荐 Agent（RecAgents）受困于解析原始 HTML 导致的脆弱物品感知，以及面对超长用户历史与多步轨迹时的低效长上下文推理。ReMem 框架以截取物品页截图并调用 OCR 工具生成结构化文本证据替代脆弱的 HTML 解析，增强多模态感知。为处理超长历史，框架采用分块顺序更新策略以线性开销维护定界文本记忆，并设计融合推荐信号与任务指标的多记忆 GRPO 算法训练更新器。在三个 Amazon 衍生数据集与受控检索后协议下，ReMem 在搜索、排序与评判任务上相比最强基线平均取得 7.58% 的相对提升。

- **[AtomRec: Evolving Atomic Memory for Agentic Recommendation](https://arxiv.org/abs/2609.04882)** — `🤖 Core-Agent` · 🏛️ `2026-09-04` · `arXiv:2609.04882` · _Xiaohongshu · Xi’an Jiaotong-Liverpool University · Peking University (PKU) (+2)_
  <br>现有 Agentic 推荐记忆机制常将用户与物品信息压缩为粗糙摘要并以标量协同边连接，难以保留细粒度偏好阶段或在兴趣演化时检索可解释证据。论文提出具备演化原子级协同记忆的 AtomRec 框架，将用户与物品记忆表征为结构化原子单元并建立跨记忆语义链接。面对新交互，AtomRec 动态演化相关历史字段，并在推荐阶段检索关联记忆组成的多跳证据路径而非孤立邻居摘要，为排序提供协同信号支撑。在四个公开基准数据集上的实验表明，AtomRec 稳定超越现有 Agentic 及记忆增强基线，各项指标平均相对提升约 8.5%。

- **[Agents as Knowledge Integrator and Utilizer in Multimodal Recommendation](https://arxiv.org/abs/2608.29410)** — `🤖 Core-Agent` · 🏛️ `2026-08-29` · `arXiv:2608.29410` · _University of Hong Kong (HKU) · BIT · Peking University (PKU) (+2)_
  <br>现有基于多模态特征注入或模态相似度建图的方法常忽略与推荐目标的对齐，难以消除内容语义与用户行为间的鸿沟。论文提出双智能体协同的 AgentMMRec 框架，先联合行为与多模态内容生成知识并转化为图结构与模型表征，再执行推荐而非直接用于特征增强或纯重排。Integrator Agent 从交互与内容中推断偏好及属性存入可复用记忆，Utilizer Agent 据此在冻结记忆下优化模态物品图、构建行为感知同构图并重排候选列表。三个 Amazon 多模态数据集实验证明，AgentMMRec 在 Recall 与 NDCG 上持续领先近年基线，且在稀疏及冷启动下有效并可迁移至现有骨干。

- **[Enhancing Group Recommendation with Memory-Augmented Reasoning in LLM Agent](https://arxiv.org/abs/2608.21939)** — `🤖 Core-Agent` · 🏛️ `2026-08-22` · `arXiv:2608.21939` · _Capital Normal University · University of Queensland (UQ)_
  <br>现有基于 LLM 的群组推荐多将交互历史视为静态文本，忽略了群组与个人偏好的动态演化，且缺乏对群组共识形成过程的显式建模。论文提出包含记忆与推理双模块的 LLM 智能体 AGR，利用基于 token 的哈希表动态执行历史交互的插入、更新、检索、遗忘及画像摘要。基于检索到的动态画像，推理模块依次完成兴趣收集、共识精炼、多维评估与可解释推荐生成，并采用 SFT 结合 GRPO 的强化微调（RFT）范式协同优化模块调度。LastFM 与 Douban 数据集实验显示，AGR 在推荐准确率与可解释性上均显著超越现有 SOTA 方法。

- **[Seeing and Reflecting: Multimodal Memory-Enhanced Agent Collaboration for Recommendation](https://arxiv.org/abs/2607.07108)** — `🤖 Core-Agent` · 🏛️ `2026-07-08` · `arXiv:2607.07108` · _Tsinghua University · USTC · Peking University (PKU) (+3)_
  <br>现有基于 LLM 的 Agentic 推荐受限于纯文本输入与粗粒度记忆更新，易丢失视觉证据并受困于语义噪声与偏好漂移。MMEACR 框架提出双轨多模态记忆增强的协同架构，将可解释智能体推理与细粒度多模态匹配解耦。推理轨由协同的用户与物品记忆 Agent 经属性引导的强化与反思机制维护持久多模态记忆，匹配轨则基于交互叙事与物品图像构建多模态嵌入记忆，最终通过加权倒数排名融合生成鲁棒排序。三个真实领域实验显示，MMEACR 优于强力 LLM 与 Agent 基线，在视觉驱动场景下增益尤为突出。

- **[Autonomous Information Seeking: A Roadmap for Agentic Recommender Systems](https://arxiv.org/abs/2607.04433)** — `🤖 Core-Agent` · 🏛️ `2026-07-05` · `arXiv:2607.04433` · _National University of Singapore (NUS) · Polytechnic University of Bari · Renmin University of China (RUC) (+1)_
  <br>随着 LLM 智能体深度融入推荐系统，推荐范式正由静态排序流水线向具备推理、规划与行动能力的自主交互系统演进，急需系统性梳理。该综述提出按自主性等级划分的统一分类体系，深入剖析了智能体辅助推荐、智能体即推荐者与智能体即用户模拟器三大范式，并全面总结了画像、记忆、Tool Use、工作流与优化机制等架构设计。文章进一步检视了自动化指标、LLM 评判与模拟评估在轨迹评测、贡献分析及 User Simulator 校准上的局限。最后综述指明终身用户建模、多模态对齐、可控性、可信隐私与可扩展效率等开放挑战，为自主推荐智能体奠定了研究路线图。

- **[RRCM: Ranking-Driven Retrieval over Collaborative and Meta Memories for LLM Recommendation](https://arxiv.org/abs/2605.07129)** — `🤖 Core-Agent` · 🏛️ `2026-05-08` · `arXiv:2605.07129` · _The University of Texas at Austin · UIUC · University of Illinois Chicago (+2)_
  <br>LLM 推荐融合异构证据时，静态检索与固定提示易致上下文过载或信息丢失。作者提出 RRCM 框架，将协同与元数据记忆统一为自然语言接口，使模型从轻量历史出发自主决定直接推荐或按需检索推理。策略通过排序结果奖励结合 GRPO 优化，直接以最终 top-k 推荐质量驱动检索决策。实验证明 RRCM 显著优于传统及各类 LLM 基线。

- **[AgenticRS-Architecture: System Design for Agentic Recommender Systems](https://arxiv.org/abs/2603.26085)** — `🤖 Core-Agent` · 🏛️ `2026-03-27` · `arXiv:2603.26085` · _Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>针对固定召回排序流水线的僵化局限，作者设计覆盖工业推荐全生命周期的架构 AutoModel。系统设立分别负责模型训练、特征演化与性能实验的 AutoTrain、AutoFeature 与 AutoPerf 三大智能体，并经共享知识层协同记忆。案例研究证明，paper autotrain 打通了论文解析、代码生成至规模化训练对比的闭环，大幅降低方法迁移成本。

- **[MemRec: Collaborative Memory-Augmented Agentic Recommender System](https://arxiv.org/abs/2601.08816)** — `🤖 Core-Agent` · 🏛️ `2026-01-13` · `arXiv:2601.08816`
  <br>现有推荐 Agent 孤立维护语义记忆而丢弃协同信号，直接注入又易致上下文过载与算力瓶颈。MemRec 解耦记忆管理与推理，由轻量模型 LM_Mem 后台合成动态协同记忆图，仅向后端大模型 LLM_Rec 输送蒸馏后的高信号上下文。四项基准测试证实 MemRec 取得 SOTA 性能。

- **[GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of Adversarial Promotions in LLM-Based Recommendation](https://arxiv.org/abs/2611.22274)** — `🤖 Core-Agent` · `2026-11-17` · `arXiv:2611.22274` · _UNSW Sydney · Monash University · Macquarie University (+1)_
  <br>LLM 推荐系统以文本作为主要推理媒介，使得针对性的对抗推广操纵更易实施且难以察觉，而现有检测方法多呈静态、一次性且缺乏可解释性。针对这一安全空白，GuardAgent 首次系统性研究了面向 LLM 推荐的推广攻击检测，构建了基于“感知—行动—反思—记忆”循环的 Agentic 检测框架。不同于传统静态检测器，该框架能够持续学习并自演化以适配未见威胁模式，同时输出可解释的推理轨迹与判定结果。在真实数据集上的大量实验表明，GuardAgent 取得了 SOTA 级别的泛化检测性能，为可信推荐平台提供了防护基础。

- **[Memory-Aware Multi-Agent Architecture with LLM-based Orchestration for Conversational Recommendation](https://arxiv.org/abs/2611.08718)** — `🤖 Core-Agent` · `2026-11-05` · `arXiv:2611.08718`
  <br>对话推荐系统常割裂用户会话且仅孤立使用 LLM，难以在系统层面融合长期记忆、检索与决策以捕捉演化意图。该研究提出记忆感知的 Multi-Agent 编排架构，由 LLM 统筹意图精炼、查询构建与交互流控，并将长期记忆作为核心要素同时驱动路由与语义查询生成。此外，针对 LLM 重排虽未提升 Hit@K 但改善一致性的现象，作者提出了语义一致性指标 SCS。在 Amazon Reviews 上的跨会话与多轮实验表明，长期记忆可弥合高达 63% 的显式查询差距，监督式编排使用户接受度提升 28.9 个百分点。

- **[When Memory Takes Gradients: Collaborative Vector Memory for Agentic Recommender Systems](https://arxiv.org/abs/2608.26895)** — `🤖 Core-Agent` · `2026-08-27` · `arXiv:2608.26895` · _Shenzhen Technology University_
  <br>现有 Agentic 推荐依赖 LLM 逐次重写文本记忆，难以利用全量历史且易丢失细粒度协同相似度。CoVeMem 将协作核心向量化，以冻结的 LightGCN 用户/物品状态构建记忆库，推理时由候选集检索相关历史状态作为软词元，配合轻量文本画像输入 LLM。通过对比语义对齐与掩码候选列表式协同训练，模型学会读取向量状态并以是/否判别方式评分，使记忆真正具备可微性。在四项指令推荐基准中，CoVeMem 在 19/20 指标单元上持平或超越最强文本记忆基线，且彻底省去了逐轮记忆维护的 LLM 调用。

- **[Mitigating Matthew Effect: Multi-Hypergraph Boosted Multi-Interest Self-Supervised Learning for Conversational Recommendation](https://arxiv.org/abs/2607.18609)** — `🤖 Core-Agent` · `2026-07-21` · `arXiv:2607.18609`
  <br>现有缓解推荐系统马太效应的方法多局限于静态场景，难以应对 CRS 中随动态反馈循环愈发显著的长尾曝光失衡。为此，该工作提出多超图增强的多兴趣自监督学习框架 HiCore，用于抑制动态交互中的马太效应。HiCore 构建了面向物品、实体和词汇的多通道超图集合，以充分学习用户多层次兴趣表征。在四个 CRS 数据集上的实验表明，HiCore 取得了新的 SOTA 性能，有效缓解了马太效应。

- **[RecGPT-V3 Technical Report](https://arxiv.org/abs/2607.15591)** — `🤖 Core-Agent` · `2026-07-17` · `arXiv:2607.15591`
  <br>大规模 LLM 推荐面临历史重算、标签映射有损与显式推理高延迟瓶颈。淘宝提出有状态混合模态模型 RecGPT-V3，联合自然语言与 Semantic ID（SID）进行推理与物品锚定。它借助 Memory Hub 演化记忆、混合基座及 Latent Intent Reasoning，将建模算力降 55.8%、输出 token 成本降 200 倍。淘宝“猜你喜欢”A/B 测试取得 GMV +3.97%、CTR +1.00%，且端到端资源消耗降低 52.4%。

- **[Agentic Recommender System with Hierarchical Belief-State Memory](https://arxiv.org/abs/2605.14401)** — `🤖 Core-Agent` · `2026-05-14` · `arXiv:2605.14401`
  <br>现有记忆增强 LLM 推荐 Agent 采用扁平记忆，易混淆瞬时信号与稳定偏好，且缺少记忆演化机制。作者提出框架 MARS，将推荐视为部分可观测问题，构建由事件记忆、可追踪偏好记忆与叙事画像记忆组成的三层信念状态。MARS 设计了包含提取、强化、弱化、巩固、遗忘与重合成的完整生命周期，并由 LLM 规划器自适应调度。在四个 InstructRec 领域上，MARS 均取得 SOTA，HR@1 与 NDCG@10 平均领先最强基线 26.4% 和 10.3%。

- **[AMEM4Rec: Leveraging Cross-User Similarity for Memory Evolution in Agentic LLM Recommenders](https://arxiv.org/abs/2602.08837)** — `🤖 Core-Agent` · `2026-02-09` · `arXiv:2602.08837` · _VinUniversity_
  <br>现有 Agentic LLM 推荐系统受限于参数微调低效、上下文长度及幻觉风险，且常忽视对隐式偏好建模至关重要的协同过滤（CF）信号。论文提出 AMEM4Rec，将抽象的用户行为模式存入全局记忆池，通过关联相似历史记忆并迭代演化强化跨用户共享模式，从而无需预训练 CF 模型即可端到端感知协同信号。在 Amazon 与 MIND 数据集上的实验表明，AMEM4Rec 持续超越主流 LLM 推荐基线。

- **[From Atom to Community: Structured and Evolving Agent Memory for User Behavior Modeling](https://arxiv.org/abs/2601.16872)** — `🤖 Core-Agent` · `2026-01-23` · `arXiv:2601.16872` · _Hefei University of Technology_
  <br>面对点击等隐式行为，现有 Agent 记忆多采用单一非结构化文本摘要并简单覆写，易混淆多元兴趣、引发遗忘且缺乏协同信号。论文提出结构化演化记忆框架 STEAM，将用户偏好拆解为带显式行为链接的原子记忆单元，通过跨用户聚类生成社区原型记忆传播协同信号，并设计整合与新形成机制实现自适应演化。在三个真实数据集上的实验证明，STEAM 在推荐精度、模拟保真度与多样性上均大幅领先基线。

- **[Hierarchical Conditional Transition Memory for Generative Recommendation](https://arxiv.org/abs/2612.03251)** — `📎 Adjacent` · 🏛️ `2026-12-02` · `arXiv:2612.03251` · _USTC · BUPT · Shanxi University_
  <br>在基于 Semantic ID 的生成式推荐中，词元序列兼顾跨实例复用的结构转移与动态历史上下文推理，标准稠密 Transformer 混杂计算导致难以显式检索复用模式。论文提出层次条件转换记忆网络 HCTM，在编码器端集成物品内部词元记忆、在解码器端引入前缀条件转换记忆，并通过上下文条件残差门控融合检索结果，实现转移查找与偏好推理的解耦。三个基准上的实验证明 HCTM 持续超越强力基线，并显著加速训练收敛。

- **[Beyond Sequences: Distilling Structured Decision Memory for LLM Recommendation](https://arxiv.org/abs/2610.11501)** — `📎 Adjacent` · 🏛️ `2026-10-08` · `arXiv:2610.11501` · _Alibaba Group_
  <br>现有 `LLM` 推荐常将异构用户行为扁平化为同质序列，难以刻画价格与质量权衡等深层决策语义，导致在相似物品“困难选择”场景中表现受限。为此，论文提出可解释记忆增强框架 `MARI`，离线通过事后决策蒸馏将异构行为与用户生成内容提炼为包含目标、约束与权衡的结构化决策记忆（SDM）并存入决策记忆库。推理时检索相关 SDM 增强 `LLM` 推理，在避免长原始序列开销的同时赋予推荐可解释性。实验表明，`MARI` 在下一物品预测与新设定的困难选择预测任务上均显著超越基线，且在线延迟增量极低。

- **[MuSeR: Scalable Long-sequence Recommendation with Multi-interest Modeling](https://arxiv.org/abs/2609.23677)** — `📎 Adjacent` · 🏛️ `2026-09-20` · `arXiv:2609.23677` · _Baidu · City University of Hong Kong (CityU) · CUHK_
  <br>工业推荐系统受延迟与显存限制常将数万级超长用户历史截断至数百条，且稀疏 ID 难以及时表征跨模态多意图。基于已部署的 `MGS` 系统，论文提出检索框架 `MuSeR`，通过层级时间压缩保留近期全量行为并池化远期片段，结合正交正则解耦多查询兴趣提取，并引入 `LLM` 蒸馏文本摘要增强多模态语义对齐。工程上采用异步表征刷新、自适应缓存与跨异构硬件层级束搜索保障实时服务。三项公开基准、工业数据集及百度 App 多场景 A/B 测试表明，其显著提升 `Recall@K`，带来 `DAU` +0.26% 与总会话时长 +0.89% 的收益并降低服务成本。

- **[LoopMemGR: From Behavior Logs to Evolving Memory for Generative Recommendation](https://arxiv.org/abs/2607.27647)** — `📎 Adjacent` · 🏛️ `2026-07-30` · `arXiv:2607.27647` · _Alibaba Group_
  <br>现有基于Semantic ID的生成式推荐多采用“历史即上下文”范式，每次请求后丢弃系统侧推荐决策，造成只记用户行为却忘自身推荐与反馈的“非对称记忆”，无法跨请求复用偏好验证与探索证据。为此，论文提出闭环经验记忆框架LoopMemGR，在行为日志之外维护推荐经验日志，并从时效、频次与跨用户全局三个互补视图提取相关证据。这些信号被压缩为固定数量的经验token以在有限输入预算下条件化生成骨干，在淘宝工业数据集上的实验验证了该闭环记忆与多视图提取的有效性。

- **[Conditional Memory Enhanced Item Representation for Generative Recommendation](https://arxiv.org/abs/2605.11447)** — `📎 Adjacent` · 🏛️ `2026-05-12` · `arXiv:2605.11447` · _City University of Hong Kong (CityU) · Tsinghua University_
  <br>在生成式推荐（GR）的量化-表征-生成管线中，衔接量化与生成的表征环节仍存在量化压缩导致的语义丢失，以及物品内码组合与物品间前缀转移结构刻画不足的问题。为此，作者提出条件记忆增强的物品表征框架 ComeIR，通过物品引导的 token 评分评估各 Semantic ID（SID）码元的语义贡献以重构物品感知输入。同时，ComeIR 构建双层条件记忆捕获物品内前缀组合与物品间前缀转移规律，并利用记忆融合与记忆恢复预测头将结构化转移证据注入历史表征与 SID 预测过程。广泛实验验证了 ComeIR 的有效性与灵活性，并进一步揭示了扩大条件记忆规模带来的可扩展性能收益。

- **[When KV Meets Embeddings: Dynamic GPU Memory Allocation for Accelerating Generative Recommender Serving](https://arxiv.org/abs/2605.04450)** — `📎 Adjacent` · 🏛️ `2026-05-06` · `arXiv:2605.04450` · _Hong Kong Baptist University · Alibaba Group_
  <br>生成式推荐推理中嵌入热缓存（EMB）与 KV 缓存竞争有限 GPU HBM，静态隔离分配因无法适应动态工作负载偏移而损失 20–30% 延迟优化空间，而朴素在线重分配又会引发 H2D 阻塞导致 P99 SLO 违约。为此，作者提出运行时联合管理框架 RACER，设计了融合冻结基础策略、在线残差适配器与突发恢复控制器的三层 PPO 自适应内存分配器，实现 32 微秒级决策延迟。配套的 EMB-KV 感知调度器则在路由请求时综合考量 KV 驻留、嵌入局部性与节点负载，以适应异构内存分配。在 32 节点 A100 集群上的生产级数据集评测表明，RACER 相比最优静态策略将 P99 延迟降低 24–38%，并在多种负载下实现 93.5–99.6% 的 SLO 满足率。

- **[Efficient Retrieval Scaling with Hierarchical Indexing for Large Scale Recommendation](https://arxiv.org/abs/2604.12965)** — `📎 Adjacent` · 🏛️ `2026-04-14` · `arXiv:2604.12965` · _Meta_
  <br>大规模基础召回模型在工业部署中面临高昂推理成本，而依赖离线用户词典缓存或蒸馏至小模型的传统方案均无法充分释放基础模型的表征与推理潜力。为此，作者提出利用交叉注意力与残差量化联合学习分层索引结构，在不牺牲检索精确度的前提下显著降低大规模基础召回模型的搜索开销。论文同时揭示索引中间节点对应少量高质量数据子集，基于该子集微调可进一步提升推理表现，从而在推荐领域具象化了测试时训练（test-time training）范式。该方案已在 Meta 生产环境落地，每日为 Facebook 和 Instagram 数十亿用户提供广告推荐，并在内外部数据集上超越强力基线。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（54 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[Narratives as Guidance Paths: Interest Elicitation for Proactive Recommendation](https://arxiv.org/abs/2612.19667)** — `🤖 Core-Agent` · 🏛️ `2026-12-12` · `arXiv:2612.19667` · _Fudan University_
  <br>主动推荐旨在引导用户突破既有偏好以激发对目标物品的兴趣，但渐进式中间物品推荐依赖多轮交互且灵活性不足，直接用 LLM 生成又易流于单调说教。论文提出叙事引导兴趣激发 (NGIE) 范式，利用单条个性化叙事完成引导，其框架整合偏好锚定内容选择、兴趣导向叙事规划与对话风格实现三层机制以增强说服力与自然度。作者还设计了配套评估框架，在三个数据集上的实验证实 NGIE 显著提升了叙事内容质量与兴趣引导有效性。

- **[AgentCR: Self-Improving Agentic Recommendation by Evolving Decision Competence](https://arxiv.org/abs/2612.11277)** — `🤖 Core-Agent` · 🏛️ `2026-12-07` · `arXiv:2612.11277` · _Xiaohongshu · Renmin University of China (RUC)_
  <br>Agentic 推荐虽引入偏好认知与 Multi-Agent 协作，但丰富的用户理解未必直接转化为高质量决策，认知与决策能力之间存在鸿沟。AgentCR 提出经验驱动的自我进化学习框架，通过反思式经验保留将行为经验提炼为可复用的个性化认知知识，并结合参数化经验内化将行为结果转化为保留先验的决策监督以更新排序策略，实现认知与决策进化的闭环。在公开与工业数据集上的实验表明，AgentCR 能抑制激进改写并实现选择性纠偏，有效降低有害决策。

- **[Agent-R: Making More Evidence Matter in Agentic Multi-Path Recommendation](https://arxiv.org/abs/2612.01134)** — `🤖 Core-Agent` · 🏛️ `2026-12-01` · `arXiv:2612.01134` · _Xiaohongshu · Renmin University of China (RUC)_
  <br>现代多路召回推荐结合 LLM 虽能汇集异构证据，但仍面临候选集遗漏相关物品或因上下文偏好建模不足导致排序靠后的难题。Agent-R 提出协同候选筛选与上下文偏好精排的多智能体框架：由 Planning Agent 在固定预算下协调异构推荐通路自适应筛选候选，再由 Ranking Agent 融合用户记忆、上下文信息与既有信号进行个性化精排。跨多领域推荐实验显示，Agent-R 显著提升候选覆盖率与排序质量，Recall@10 相比最强多路融合基线平均相对提升 17.8%。

- **[Dialogue Generation for Conversational Recommendation Using User Search Interactions and Knowledge Graphs](https://arxiv.org/abs/2610.25182)** — `🤖 Core-Agent` · 🏛️ `2026-10-18` · `arXiv:2610.25182` · _KAIST · LG_
  <br>大规模对话推荐数据集通常依赖高成本的人工编写与标注。论文提出基于用户搜索点击交互自动生成对话的 SearCl 框架，通过切分查询会话并将搜索后选定内容作为推荐目标。框架借助可配置概率状态机控制对话流，令扮演求索者与推荐者的双 LLM Agent 遵循轮次约束并依托元数据构建的 Knowledge Graph 生成富含知识的对话。所生成的 3,538 段对话覆盖 1,731 个目标物品，在 LLM-as-a-judge 评测中质量得分超越现有基准，证实无需人工标注即可实现可控知识驱动的数据构建。

- **[Re2A: Situated Conversational Recommendation via Rubric-based Preference Reasoning and Alignment](https://arxiv.org/abs/2609.18249)** — `🤖 Core-Agent` · 🏛️ `2026-09-16` · `arXiv:2609.18249`
  <br>情景化对话推荐（SCR）要求助手联合推理对话历史、共视场景与场景内物品属性，但现有方法难以准确捕捉动态情景偏好并兼顾需求满足与场景一致性。为此，论文提出遵循“先推理后对齐”流程的 Re2A 框架。框架引入基于自动评分准则（rubric）的偏好推理以显式提炼偏好状态，并设计偏好条件化优化方法使生成回复同时对齐用户偏好满足度与情景一致性双重目标。在两个 SCR 数据集上的实验表明，Re2A 稳定优于现有 SOTA 方法，能生成更精准且契合情景上下文的对话推荐。

- **[Ask to Be Sure: Informative Interactions for Confident Multi-Turn LLM Recommendation](https://arxiv.org/abs/2608.15949)** — `🤖 Core-Agent` · 🏛️ `2026-08-16` · `arXiv:2608.15949` · _Amazon_
  <br>现有面向多轮对话推荐（CRS）的 LLM 引导方法或依赖模板化独立 RL 智能体，或仅优化另一 LLM 主观评判的交互度，未能衡量交互实际带来的信息增益。研究提出以助手对推荐分布的熵减（entropy reduction）量化每轮交互有效性的新方法，从而精准度量不确定性的降低幅度。该方法无需依赖现实中常缺失的真实推荐标签（ground-truth），直接将熵减作为奖励微调 LLM 以生成策略性追问。基于 SFT 与 DPO 在 INSPIRED 和 ReDial 数据集上的实验证实，该方法同步提升了推荐质量与对话效率。

- **[MACS: A Hybrid Multi-Agent Framework for Reliable Conversational E-Commerce Recommendation](https://arxiv.org/abs/2608.14068)** — `🤖 Core-Agent` · 🏛️ `2026-08-14` · `arXiv:2608.14068` · _Stanford University · University of Southern California · MIT_
  <br>固定库存电商对话推荐严禁联网搜索与虚构宣传，核心挑战在于硬约束下的系统可靠性，即严格遵循库存、满足需求并在多轮交互中维持偏好一致。MACS 混合多智能体框架将意图解析、偏好引导与回复生成交由 LLM 处理，而将商品检索、硬约束过滤、品牌排除及渐进松弛交由商户 Agent 确定性执行，并辅以会话持久偏好层精准追踪跨轮次预算覆写与排除反转。在 140 条单轮基准上 MACS 取得最高通过率 87.1% 与 1.000 品牌合规率；在 10 场景多轮基准上以 72% 宏平均 Pass@5 及零约束漂移大幅领先纯提示词基线。

- **[Can We Steer the Black-Box? Towards Controllability-Centric Evaluation of Recommender Systems with Collaborative Agents](https://arxiv.org/abs/2607.13418)** — `🤖 Core-Agent` · 🏛️ `2026-07-15` · `arXiv:2607.13418` · _Chinese Academy of Sciences (CAS)_
  <br>推荐系统常作为黑盒运行，使监管者与用户难以依显式意图调控输出或审计其行为，现有评测亦普遍缺乏对可控性的量化。论文提出协同多智能体评估框架 CtrlBench-Rec，首次将推荐可控性系统形式化为目标内容发现、兴趣画像塑形与流行度偏差缓解三大任务。该框架通过多智能体协同全面评测模型从响应显式指令、隐式表征引导到克服算法偏差的多层级可操控性。在真实数据集与多模型上的实验有效量化了可控性并暴露出模型抗拒引导长尾内容的顽固瓶颈，同时开源了标准化审计工具包。

- **[HGCRS: Hypergraph-Enhanced Generative Conversational Recommender System](https://arxiv.org/abs/2605.21987)** — `🤖 Core-Agent` · 🏛️ `2026-05-21` · `arXiv:2605.21987` · _Nanyang Technological University (NTU)_
  <br>自回归 CRS 中组合式 Semantic ID (SID) 与商品级关系知识存在失配，难以利用目录结构。HGCRS 构建连接 SID 码与属性实体的超图，经类型感知超图编码器将关系注入生成式选品。框架还提出 mode–item–response 协议联合建模推荐与纯回复轮次。ReDial 与 INSPIRED 实验验证其推荐强劲且回复具竞争力。

- **[Reddit2Deezer: A Scalable Dataset for Real-World Grounded Conversational Music Recommendation](https://arxiv.org/abs/2605.09120)** — `🤖 Core-Agent` · 🏛️ `2026-05-09` · `arXiv:2605.09120` · _UC San Diego (UCSD)_
  <br>对话音乐推荐长期面临真实语料规模受限与合成对话失真的两难。作者推出基于 19 万组唯一帖子-叶评论对构建的 Reddit2Deezer，提供兼顾真实性的原始版与利于复现的改写版。文中所有音乐实体均链接至 Deezer 标识符，可直连音频试听及流派、流行度、BPM 等多维元数据。人工验证确认了其在对话质量、实体对齐与文本改写上的高水准。

- **[Where and What: Reasoning Dynamic and Implicit Preferences in Situated Conversational Recommendation](https://arxiv.org/abs/2604.20749)** — `🤖 Core-Agent` · 🏛️ `2026-04-22` · `arXiv:2604.20749`
  <br>情境化对话推荐（SCR）中，环境场景与隐式偏好在对话中动态耦合，增加了把握推荐时机与相关性的难度。SiPeR 框架融合两项核心机制：一是场景转换估计，评估当前场景适配度并引导切换；二是借助 MLLM 似然开展贝叶斯逆向推理，预测场景内候选物品偏好。双基准实验表明，SiPeR 在推荐精度与回复质量上均全面领先。

- **[Transparent and Controllable Recommendation Filtering via Multimodal Multi-Agent Collaboration](https://arxiv.org/abs/2604.17459)** — `🤖 Core-Agent` · 🏛️ `2026-04-19` · `arXiv:2604.17459` · _Fudan University · Microsoft_
  <br>现有 LLM 过滤缺多模态感知，易因过度关联致高误报并削弱用户控制。作者提出端云协同的多模态 Multi-Agent 框架，以事实裁决抑制幻觉，并用支持人工 Delta 调整的双层偏好图防意图遗忘。在 473 条对抗样本上，系统误报率降 74.3% 且 F1 近纯文本基线两倍。7 天 19 人实地研究也验证其提升了透明度与治理效能。

- **[RecThinker: An Agentic Framework for Tool-Augmented Reasoning in Recommendation](https://arxiv.org/abs/2603.09843)** — `🤖 Core-Agent` · 🏛️ `2026-03-10` · `arXiv:2603.09843` · _Renmin University of China (RUC) · JD.com_
  <br>现有推荐 Agent 多被动接收受限信息，在画像碎片或元数据稀疏时难以决策。RecThinker 采用“分析-规划-行动”范式主动评估信息缺口，并自主调用专用工具获取用户、物品与协同知识。同时，框架结合 SFT 内化推理轨迹与 RL 联合优化准确率及 Tool Use 效率。多基准实验表明 RecThinker 持续超越强力基线。

- **[ChainRec: An Agentic Recommender Learning to Route Tool Chains for Diverse and Evolving Interests](https://arxiv.org/abs/2602.10490)** — `🤖 Core-Agent` · 🏛️ `2026-02-11` · `arXiv:2602.10490` · _Chinese Academy of Sciences (CAS) · Tencent · Wuhan University_
  <br>现有 LLM 推荐多用固定流程，难适应冷启动与兴趣漂移。ChainRec 基于专家轨迹构建标准化工具库，经 SFT 与偏好优化训练规划器动态路由工具链与判定终止。在 AgentRecBench 三大数据集上，其 Avg HR@{1,3,5} 全面超越基线且冷启动与兴趣演化增益尤甚。消融实验证实了工具标准化与偏好规划的关键作用。

- **[AgenticTagger: Structured Item Representation for Recommendation with LLM Agents](https://arxiv.org/abs/2602.05945)** — `🤖 Core-Agent` · 🏛️ `2026-02-05` · `arXiv:2602.05945`
  <br>LLM 生成开放式物品文本描述符常致词表基数膨胀且性能欠佳，影响下游推荐建模。AgenticTagger 采用词表构建与词表指派两阶段架构，生成层次化低基数高质量表征。框架引入多智能体反思机制，由架构师 LLM 结合并行标注员 LLM 的数据校验反馈迭代优化词表。公私域多任务实验表明，该方法在检索、排序及可控批判推荐中均带来稳定增益。

- **[Integrating Vision-Centric Text Understanding for Conversational Recommender Systems](https://arxiv.org/abs/2601.13505)** — `🤖 Core-Agent` · 🏛️ `2026-01-20` · `arXiv:2601.13505` · _University of Queensland (UQ) · Griffith University_
  <br>扩展对话上下文易引发输入过长与异构噪声等理解瓶颈。STARCRS 结合双通路理解：屏幕阅读通路将辅助文本编为视觉 token 模拟扫读，LLM 通路聚焦核心内容做细粒度推理。同时，模型以对比对齐、交叉注意与自适应门控实现知识锚定融合。双基准实验表明 STARCRS 在推荐精度与回复质量上均一致领先。

- **[Learning How to Ask: Closing the User Information Gap through Multi-Turn Interactions](https://arxiv.org/abs/2612.17625)** — `🤖 Core-Agent` · `2026-12-10` · `arXiv:2612.17625` · _University of Southern California_
  <br>新用户交互中仅靠终局反馈难判单问质量与止问时机。BluePen 训练期借特权信息批判发问遗漏或重复并自蒸馏内化，推理期无需特权信息即可适时提问与停止。相比最强基线，其在运动、医疗及图书推荐 HIT@1（27.74% 升至 29.38%）均无增轮次而提升，提问比 GRPO 更短更多样并获真人试点验证。

- **[Needwise: Generation-Free Conversational Recommendation from Need-Level Typed Decisions](https://arxiv.org/abs/2611.31175)** — `🤖 Core-Agent` · `2026-11-23` · `arXiv:2611.31175` · _Adobe Systems_
  <br>对话推荐需应对用户频繁增删反转需求与多轮切换，而现有 LLM 排序器每轮重读对话导致延迟高且需求匹配过程不透明。Needwise 提出免生成的类型化决策框架，以固定选项的概率作答替代文本生成，每轮将对话映射至目录字段并保留未记录需求与状态变更。Needwise-HF 采用硬性条件优先的分层排序，将物品类型、地点与价格构成的核心层同整体决策及需求级裁决等权融合。在隐去分级属性的 Google Local 评测中，其 nDCG@10 达 0.383（优于 GPT-6 Sol 的 0.343），中位延迟降至 2.5 秒且成本大幅降低，但目前仅能识别 19%–27% 的撤回需求。

- **[MADRec: Reliable Multi-Agent Reasoning with Evidence-Grounded Debate for Recommendation](https://arxiv.org/abs/2611.28604)** — `🤖 Core-Agent` · `2026-11-21` · `arXiv:2611.28604` · _Hefei University of Technology · Tongji University_
  <br>Multi-Agent 推荐系统常因缺乏对中间推理可靠性的评估，导致错误判断在协作中传播并损害推荐质量。MADRec 提出基于证据锚定的多智能体辩论框架，由交互智能体与语义智能体通过结构化辩论从互补视角解析协同与内容信号。随后，EG-RAR 模块将语义推理锚定至物品级证据以修正候选评分，JRC 模块则利用辩论衍生的可靠性线索自适应校准两类排序结果。在三个真实数据集上的实验表明，MADRec 持续超越强力基线并显著提升了多智能体推理的可靠性。

- **[MAREval: A Multi-Agent Framework for Evaluating Natural Language Recommendation Explanations](https://arxiv.org/abs/2610.36389)** — `🤖 Core-Agent` · `2026-10-26` · `arXiv:2610.36389` · _Walmart_
  <br>推荐系统自然语言解释的人工评估难以规模化，而单智能体 LLM 评估器又存在提示词敏感与输出不一致的缺陷。MAREval 构建了结构化的 Multi-Agent 评估框架，由规划智能体借助辩论链（CoD）制定评估计划、调节智能体抑制提示词漂移、仲裁智能体聚合多轮结果，并结合蒙特卡洛采样提升稳定性。在公开数据集 TopicalChat 与专有电商数据集上的评测显示，MAREval 在人类判断对齐度与重复试验稳定性上均全面领先单/多智能体基线。该框架不仅达到了此前方法未能通过的生产级人工标注门限，还在在线 A/B 测试中带来了显著的用户参与度与营收增长。

- **[FAIRGate: Agentic Runtime Policy Selection and Verified Repair for Fairer Recommendation Delivery](https://arxiv.org/abs/2610.30359)** — `🤖 Core-Agent` · `2026-10-21` · `arXiv:2610.30359` · _University of Massachusetts Boston_
  <br>现有公平性推荐多在训练期固化单一目标或采用静态重排规则，难以适配线上候选池、曝光负债与效用预算的动态变化。FAIRGate 提出模型无关的交付控制器，在基础排序器与最终 Top-K 列表间嵌入 Agentic 策略选择层，按请求动态从预定义公平性策略库（涵盖长尾曝光、群体均衡与弃权等）中择优决策。随后由确定性执行器完成受限修复，并经校验器严格核验相关性与合规约束，最终语言模型仅依据已固化的审计轨迹生成可溯源的解释叙事。该设计在赋予智能体运行时决策灵活性的同时，确保了公平性干预的可量化、有界性与可复现性。

- **[Decision4Rec: A Jev-Inspired Framework of Decision Models on Knowledge and Active Graphs for Multi-Agent Recommender Systems](https://arxiv.org/abs/2610.26035)** — `🤖 Core-Agent` · `2026-10-19` · `arXiv:2610.26035` · _University of Bari Aldo Moro · Leibniz Institute for Educational Media | Georg Eckert Institute · Otto-von-Guericke-Universität Magdeburg_
  <br>Decision4Rec 探索将返回选项概率而非生成文本的决策模型引入多智能体推荐系统，并构建了模块化开源框架。框架利用知识图谱将场景日志规范化为标尺化短语句，由智能体池提名并经残差排序器保留 Top-30 候选，再交由跨场景训练的决策模型通过类型化问答与排序分融合。该接口兼容商用 Jev 及开源 Kev 等多种基座，实验显示在三个稀疏 Amazon 目录上训练的 4B 模型较最优基线 NDCG@10 提升 25%–36%（含未见目录），在稠密数据集 Steam 上亦与基线持平。此外，自训的 0.8B 开源模型在 15 项设定中的 11 项超越商用 Jev，并在未见过的 MovieLens-1M 上取得 5%–7% 的增益。

- **[LightCRS: Lightweight Multi-Domain Conversational Recommendation System](https://arxiv.org/abs/2610.26948)** — `🤖 Core-Agent` · `2026-10-18` · `arXiv:2610.26948` · _The University of Sydney · Nankai University_
  <br>将 VLM 应用于多领域对话推荐时，分领域适配会导致成本线性上升并需路由，直接合并训练又因品类差异损伤精度。LightCRS 利用冻结编码器离线预计算商品多模态表征，线上仅用跨域共享的 5.3M 轻量模块，通过查询条件交叉注意力与候选间 Transformer 完成融合排序。作者还构建了 25 品类的 MM-R2A-25 基准以对齐 Reddit 对话与 Amazon 商品。实验表明，LightCRS 平均 HR@1 较最强基线提升 35.4% 且查询延迟降低 266 倍，联合多域训练亦比单域模型高出 15.2% HR@1。

- **[Adapting Generative Recommenders for Multi-Turn Interaction](https://arxiv.org/abs/2610.08136)** — `🤖 Core-Agent` · `2026-10-06` · `arXiv:2610.08136` · _National Taiwan University · Johns Hopkins University_
  <br>生成式推荐器从历史序列直接解码物品，但无法在偏离意图时接收用户的多轮对话纠偏，而直接微调对话能力又易覆盖原有的历史到物品映射。INTEGER 为此引入可学习的路由词元以自主决定何时推荐，通过历史重锚定机制联合行为历史与对话上下文生成物品，并借助行为回放与指令排演防止灾难性遗忘。该框架在不以推荐精度换取对话流畅度的前提下，使模型既能依据对话反馈动态修正，又能紧扣用户长期行为。在 Amazon Beauty 与 Toys 上，INTEGER 在保持对话质量的同时大幅超越原生成式基座，其中 Beauty 的 Hit@10 提升达 13.3%。

- **[When the Label Ignores the Request: Auditing Policy-Selected Targets in Synthetic Conversational Music Recommendation](https://arxiv.org/abs/2609.39696)** — `🤖 Core-Agent` · `2026-09-30` · `arXiv:2609.39696`
  <br>合成对话音乐推荐基准常将模拟推荐器输出的下一曲目直接作为官方标注，导致标注可能偏离模拟用户的真实诉求。针对 RecSys Challenge 2026 TalkPlay 基准中用户明确点名歌曲的轮次审计发现，仅依据可见对话与曲库元数据即可判定半数开发集官方标签与用户点歌请求相矛盾。为此，作者仅在极小比例的训练轮次中补充由曲库解析得到的满足点歌请求的目标标签，从而在不改动评测体系下显著修正模型行为。在 43 个冲突轮次上的验证显示，该方法带来 53.3% 的相对 nDCG@20 提升且未损伤官方主指标，效果显著优于同检测条件的对照组。

- **[Automatic multimodal UX improvement recommendations from LLM agent user simulations](https://arxiv.org/abs/2609.22971)** — `🤖 Core-Agent` · `2026-09-19` · `arXiv:2609.22971` · _University College London_
  <br>网站 UX 测试耗时且主观，而现有 LLM 模拟普遍缺乏多模态能力且依赖人工梳理日志。AMUSER 将 UX 优化建议建模为结构化生成与排序任务，依托多模态用户模拟自动生成带优先级的改进建议，并结合专家标注与 LLM-as-a-Judge 建立评测规范。商业网站实测显示，AMUSER 的建议质量远超纯文本模拟（NDCG@3 达 0.758 vs. 0.359），同时将模拟成本降低 89%。此外研究发现多模态存在非对称效应：模拟阶段的视觉输入有益，而生成建议阶段引入视觉信息反而略微损伤质量。

- **[Agentic Share-of-Search: A Multi-Agent AI System for Competitive Decision-Making in LLM-Mediated E-Commerce](https://arxiv.org/abs/2609.11190)** — `🤖 Core-Agent` · `2026-09-10` · `arXiv:2609.11190`
  <br>随着 AI 购物助手日益主导消费发现，商家亟需一套针对 LLM 媒介电商的竞争态势度量与决策支持工具。该研究构建了面向竞争决策的 Multi-Agent 系统，将“智能体搜索份额（ASoS）”设为优化目标，通过跨主流 AI 平台部署查询智能体自动监测商品可见性，并由基于 ReAct 的诊断智能体定位根因及推荐高优先级商品运营干预措施。作为原型系统的可行性验证，团队开展了一项包含 100 次试验的消融评估。结果显示，诊断智能体在 39% 的试验中准确恢复了被消融的信号（达随机基线的 5.5 倍），在高相关性消融子集上的恢复率更达到 63.9%。

- **[Towards Effective Structured Context Modeling for Conversational Recommender Systems via Dual-node Monte Carlo Tree Search](https://arxiv.org/abs/2609.00618)** — `🤖 Core-Agent` · `2026-09-01` · `arXiv:2609.00618`
  <br>对话推荐系统（CRS）在多轮交互中常面临偏好探索与结果利用难以协同的上下文建模瓶颈。DREAMS 提出一种树状结构化上下文建模框架，显式追踪用户偏好的多轮演化过程，并针对 CRS 的双重核心目标设计了两类专用节点。其中，诱导节点利用蒙特卡洛树搜索（MCTS）战略性探索对话动作以挖掘潜在偏好，而利用节点则借助 LLM 精炼将当前追踪到的偏好状态转化为结构化检索查询。在基准数据集上的大量实验验证了 DREAMS 框架及双节点协同设计的有效性与优越性。

- **[Retrieval, Scoring, and Decoding Shape Performance and Stability in LLM-based Conversational Recommendation](https://arxiv.org/abs/2609.00086)** — `🤖 Core-Agent` · `2026-08-31` · `arXiv:2609.00086`
  <br>LLM 重排器在对话推荐中的收益高度依赖检索与推理协议，现有评测常忽视此类细节带来的偏差。该研究在 ReDial 上构建统一“先检索后重排”管线，系统对比闭源、开源与微调 LLM 重排器及协同过滤基线在不同召回器、候选池与采样温度下的表现。结果显示，严格语义 Top-250 约束下最优闭源模型 NDCG@10 为 0.1497，远低于无约束生成（0.2925），且无开源 LLM 胜过调优浅层自编码器；改用协同过滤召回可使重排 NDCG@10 提升超 50%。温度升高亦会增大 Top-10 排序波动，论文据此呼吁将召回方式、评分规则与解码参数列为必报规范。

- **[Personalized Communication Skills for Agentic Recommender Systems](https://arxiv.org/abs/2608.08417)** — `🤖 Core-Agent` · `2026-08-09` · `arXiv:2608.08417` · _Chongqing University · University of Queensland (UQ)_
  <br>基于 LLM 的 UserAgent 在孤立评估候选物品时，常因个人历史局限而陷入视角窄化，导致遗漏关键偏好维度。AgentCom 引入其他用户作为顾问智能体提供互补证据，并将可复用的沟通策略系统化组织为共享的“Why-What-How-Who”技能库，分别界定决策缺陷、信息任务、交互协议与顾问检索。为适配动态决策状态，框架设计了个性化技能路由以按上下文序贯构建沟通路径，并辅以失败驱动的技能演化机制从低效交互中提炼新技能。在传统、社交及 Agentic 三类推荐器上的实验表明，AgentCom 均能持续稳定地提升推荐性能。

- **[HyperAgent4POI: Dynamic Semantic Message Passing on Multi-Agent Hypergraphs for Missing-Modality Recommendation](https://arxiv.org/abs/2608.01846)** — `🤖 Core-Agent` · `2026-08-03` · `arXiv:2608.01846` · _Tongji University · Swinburne University of Technology · Singapore University of Technology and Design_
  <br>下一兴趣点（POI）推荐常因场馆图文信息不全而削弱表征质量及高阶交互建模。HyperAgent4POI 在每层超图内提出动态语义消息传递（DSMP），让共享冻结 Llama 主干与角色适配器的节点智能体生成超边消息，借助语义超边基元同步完成缺失模态补全与软关联权重修正。最终节点表征可离线缓存，保障线上排序实现零 LLM 调用的高效推理。在三个真实 LBSN 数据集上的评测显示，该模型在各类缺失率下均优于 15 个基线，60% 模态缺失时 NDCG@20 较最强基线平均提升 8.2%。

- **[CARA: Cognitive Adaptive Recommendation Agent](https://arxiv.org/abs/2608.16919)** — `🤖 Core-Agent` · `2026-08-02` · `arXiv:2608.16919` · _CUHK · Tongji University_
  <br>现有基于 LLM 与智能体的推荐框架多依赖语义匹配或松散工作流，未能显式刻画用户偏好转化为最终决策的认知机理。受人类双系统决策启发，CARA 将推荐建模为两阶段结构化过程：先经粗粒度约束完成候选过滤，再通过直觉情感偏好与审慎理性评估开展双视角联合决策。训练方面，论文提出边界感知 KTO 策略，重点筛选模型偶尔答对而不稳定的边界指令以提纯高价值偏好对齐信号。在三个 Amazon Reviews 领域上的广泛实验表明，CARA 在多数指标上取得最优表现，相对基线最高提升达 10.15%。

- **[MARS: Multi-Agent Re-ranking for Repeat-Order Food Delivery Recommendation](https://arxiv.org/abs/2607.25420)** — `🤖 Core-Agent` · `2026-07-28` · `arXiv:2607.25420`
  <br>预训练 LLM 主干在结构化推荐流水线中究竟能凭借自身推理达到何种性能上限，在复购外卖等场景尚缺乏受控实证。MARS 面向复购外卖推荐提出模块化 Multi-Agent 重排框架，将“菜系预测—商家排序”的由粗到细两阶段流程作为受控混合试验床。该框架融合了 LightGCN 全局偏好、Swing 局部邻域证据、地理空间过滤，以及基于行为、时间与位置上下文的提示词驱动 LLM 推理。在 Delivery Hero 的 DHRD-SE 与 DHRD-SG 真实基准上对比多类基线的结果表明，强预训练 LLM 结合轻量级协同检索在复购场景已具备高度竞争力，论文同时建立了可复现的混合评估规范。

- **[FacetCRS: Multi-Faceted Preference Learning for Pricking Filter Bubbles in Conversational Recommender System](https://arxiv.org/abs/2609.20175)** — `🤖 Core-Agent` · `2026-07-24` · `arXiv:2609.20175`
  <br>现有研究多聚焦静态推荐下的信息茧房，忽略了真实在线系统中用户反馈循环会随时间不断放大该问题。为此，作者提出端到端 CRS 框架 FacetCRS，通过自然语言实时交互来刺破信息茧房。该框架将用户动态偏好自动建模为实体、词汇、上下文和评论四个维度，并自适应学习多层次偏好表征与多类外部知识。两个公开基准的实验证明，FacetCRS 在缓解信息茧房和提升推荐质量上均取得 SOTA 表现。

- **[HyCoRec: Hypergraph-Enhanced Multi-Preference Learning for Alleviating Matthew Effect in Conversational Recommendation](https://arxiv.org/abs/2607.17461)** — `🤖 Core-Agent` · `2026-07-20` · `arXiv:2607.17461`
  <br>马太效应会随用户长期交互持续放大，而现有缓解方法大多局限于静态或准静态场景。为此，作者提出超图增强的多偏好学习框架 HyCoRec，用于抑制 CRS 中的马太效应。HyCoRec 联合学习物品、实体、词汇、评论及知识五类多维偏好，以协同生成对话回复并精准预测长尾物品。两个基准数据集上的实验证明，HyCoRec 在推荐与去偏上达到 SOTA 水平。

- **[An LLM-powered Agentic Recommendation System for Connected TV Content Discovery](https://arxiv.org/abs/2607.09988)** — `🤖 Core-Agent` · `2026-07-10` · `arXiv:2607.09988`
  <br>传统推荐依赖结构化特征，难融热点新闻等异构非结构化上下文；纯 LLM 则受限于检索效率与推理延迟。为此，作者面向联网电视（CTV）内容发现提出一种 LLM 驱动的 Agentic 混合推荐架构。该架构编排专用组件协同分工，以 LLM 推理整合多源异构信号，以传统 ML 承担高效检索与精细排序，并重点攻克推理延迟工程瓶颈。文章基于实践分享了混合推荐系统在性能与延迟权衡中的核心经验。

- **[RouteRec: Strict Evaluation of Recommender-Agent Selection and Aggregation](https://arxiv.org/abs/2607.09908)** — `🤖 Core-Agent` · `2026-07-10` · `arXiv:2607.09908` · _University of Birmingham_
  <br>异构推荐 Agent 与 LLM 重排器各有优劣，但成本约束下的协同策略缺乏严格评估。作者提出 RouteRec 框架，在无泄露 5 折协议下对比请求级硬选择与物品级学习聚合四类传统 Agent 与一类 LLM 重排器。在 MovieLens-1M 上，请求级选择（HR@10 0.223）弱于 BM25（0.254），即便引入 LLM 升级亦难超越；而门控物品级聚合可达 0.295（70.2% LLM 调用），证明物品级聚合是更优动作空间。

- **[AgentGR: Semantic-aware Agentic Group Decision-Making Simulator for Group Recommendation](https://arxiv.org/abs/2605.10367)** — `🤖 Core-Agent` · `2026-05-11` · `arXiv:2605.10367` · _Xidian University_
  <br>现有群组推荐（GR）方法仅做个体偏好的静态聚合，难以刻画真实群组协商的动态交互。作者提出语义感知 Multi-Agent 群组决策模拟器 AgentGR：先以语义元路径引导偏好链推理融合高阶协同与文本语义来构建成员画像，再识别群组主题与领导力以建模影响力，最后通过高效静态工作流与精准动态对话双策略模拟决策。两个真实数据集上的实验表明，AgentGR 在推荐精度与决策模拟上均显著超越 SOTA 基线。

- **[Intent-Driven Semantic ID Generation for Grounded Conversational News Recommendation](https://arxiv.org/abs/2605.07613)** — `🤖 Core-Agent` · `2026-05-08` · `arXiv:2605.07613`
  <br>对话新闻推荐中六类生产意图有五类属隐式意图，令传统 RAG 遭遇先检索瓶颈。作者提出“先生成后匹配”的意图驱动 Semantic ID（SID）框架，经多任务对齐与 GPT-4 蒸馏将意图映射为层级 SID 前缀并模糊匹配至实时新闻池，同时以 PADR 助力冷启动。主流中文新闻平台评测显示，7B 模型实现零幻觉，L2 匹配率达 GPT-4+Hybrid RAG 两倍而成本低百倍，冷启动 L1 命中达 18.0%（基线为 0%）。

- **[Signal or Noise in Multi-Agent LLM-based Stock Recommendations?](https://arxiv.org/abs/2604.17327)** — `🤖 Core-Agent` · `2026-04-19` · `arXiv:2604.17327`
  <br>Multi-Agent LLM 选股在无前视偏差下能否跑赢基准及内部机理尚缺组合级验证。作者首次实测实时系统 MarketSenseAI：四类专家 Agent 经综合 Agent 生成月度推荐，并以非负最小二乘投影分析归因。标普 500（19 个月）强买组合获 +25.2% 复合超额收益（月均 +2.18% 对 1.15%，p=0.003，ICIR=+0.489），标普 100 亦录得 +30.5% 超额。分析表明各 Agent 权重随市场周期与宏观事件动态轮动，能有效充当组合上游选股过滤器。

- **[HARPO: Hierarchical Agentic Reasoning for User-Aligned Conversational Recommendation](https://arxiv.org/abs/2604.10048)** — `🤖 Core-Agent` · `2026-04-11` · `arXiv:2604.10048`
  <br>现有 LLM 对话式推荐多优化 Recall@K 与 BLEU 等代理指标，在偏好渐进披露场景中难与真实用户质量对齐。作者提出分层 Agentic 推理框架 HARPO，将对话推荐重构为面向多维质量的结构化决策。其将质量解耦为相关性、多样性、满意度与参与度并动态加权，融合价值网络引导的树搜索推理与多 Agent 虚拟工具精炼。在 ReDial、INSPIRED 与 MUSE 上的实验表明，HARPO 核心推荐指标持续优于强基线且回复流畅。

- **[Evaluating Scene-based In-Situ Item Labeling for Immersive Conversational Recommendation](https://arxiv.org/abs/2604.09698)** — `🤖 Core-Agent` · `2026-04-06` · `arXiv:2604.09698`
  <br>XR 技术推动沉浸式对话推荐（ICRS）兴起，但如何在场景中为高亮物品选择并评估原位标签信息仍待解决。作者将信息需求归纳为显式意图满足与主动信息需求，并构建配套的标签选择评测指标体系。基于时尚、电影和零售三类场景数据集，文章系统评测了 IR、LLM 与 VLM 方法。结果揭示现有方法普遍忽视场景特定模态、输出视觉可见的冗余标签，且难以从显式对话中预判主动需求。

- **[Multi-Agent Video Recommenders: Evolution, Patterns, and Open Challenges](https://arxiv.org/abs/2604.02211)** — `🤖 Core-Agent` · `2026-04-02` · `arXiv:2604.02211`
  <br>传统单模型视频推荐局限于静态指标优化，难以应对现代平台动态需求，多智能体视频推荐（MAVRS）由此兴起。该综述梳理了 MAVRS 从早期多智能体强化学习（如 MMRF）向 LLM 驱动架构（如 MACRec、Agent4Rec）的演进路线。文中构建了涵盖短视频到教育场景的协作模式分类体系，剖析了理解、推理、记忆与反馈 Agent 的协同机制。最后指出了可扩展性、多模态与激励对齐挑战，及混合 RL-LLM 与终身个性化等方向。

- **[AgenticRec: A Recommendation-Oriented Agentic Framework with Progressive Tool-Integrated Reasoning Optimization](https://arxiv.org/abs/2603.21613)** — `🤖 Core-Agent` · `2026-03-23` · `arXiv:2603.21613`
  <br>现有基于 LLM 的推荐 Agent 常面临 Tool Use 推理轨迹与推荐反馈不对齐的瓶颈，限制了对用户细粒度偏好的区分。为此，论文提出面向推荐的智能体框架 AgenticRec，将推荐建模为专用工具套件上的推理过程，并设计了两阶段训练范式：先通过轨迹激活建立隐式反馈下的推荐能力，再利用自举难例对开展双向偏好推理以逐步锐化偏好边界。理论分析与大量实验验证了 AgenticRec 在对齐推理与偏好决策上的有效性。

- **[Interplay: Training Independent Simulators for Reference-Free Conversational Recommendation](https://arxiv.org/abs/2603.18573)** — `🤖 Core-Agent` · `2026-03-19` · `arXiv:2603.18573`
  <br>训练对话推荐系统（CRS）需要大量对话数据，而传统单 LLM 模拟因预先知晓目标物品易生成剧本化、不自然的对话。论文提出无参考（reference-free）模拟框架，训练独立的用户与推荐器双 LLM 进行实时交互，双方不预设具体目标物品而仅依据偏好摘要与目标属性沟通，促使推荐器在对话中真实推断用户偏好。定量与人工评测表明，该方法生成了更真实多样的对话，质量达到或超越现有方案并具备良好可扩展性。

- **[Entropy Guided Diversification and Preference Elicitation in Agentic Recommendation Systems](https://arxiv.org/abs/2603.11399)** — `🤖 Core-Agent` · `2026-03-12` · `arXiv:2603.11399`
  <br>电商用户在搜索初期常因偏好不明确而发出模糊查询，现有交互系统容易陷入过度追问疲劳或过早收敛搜索空间的困境。论文提出以信息熵为统一信号的交互式决策支持系统 IDSS，动态维护候选商品集并用熵量化属性不确定性，据此选择最大化信息增益的追问，同时通过不确定性感知排序与基于熵的多样化将残余不确定性融入推荐。基于真实评论驱动的 User Simulator 评测证明，IDSS 减少了冗余追问并提升了模糊意图下的推荐多样性与透明度。

- **[LLMGreenRec: LLM-Based Multi-Agent Recommender System for Sustainable E-Commerce](https://arxiv.org/abs/2603.11025)** — `🤖 Core-Agent` · `2026-03-11` · `arXiv:2603.11025`
  <br>针对电商绿色消费需求，传统会话推荐系统多优化短期转化率，既难以捕捉用户的环保细微意图，又伴随着较高的数字碳足迹。论文提出基于 LLM 的 Multi-Agent 推荐框架 LLMGreenRec，通过多个专用 Agent 协同分析用户交互与迭代提示优化来推断绿色意图并优先推荐环保商品，同时有效减少冗余交互与能耗。在多个基准数据集上的实验验证了 LLMGreenRec 在促进可持续商品推荐方面的有效性。

- **[Can Third-Party Annotators Reliably Evaluate Conversational Recommender Systems?](https://arxiv.org/abs/2602.17264)** — `🤖 Core-Agent` · `2026-02-19` · `arXiv:2602.17264`
  <br>针对用户满意度和信任等主观指标，近期研究常依赖众包或 LLM 对静态对话日志做第三方评测，但该做法的信度缺乏系统检验。论文基于 18 维 CRS-Que 框架收集了 124 名标注者对 200 条 ReDial 对话的 1,053 份标注并开展随机效应信度分析。结果显示，准确性、有用性等结果导向维度在聚合后具有中等信度，而拟人度与亲和感等社交维度信度偏低，且多数维度塌缩为受晕轮效应主导的全局信号，提示离线评测需采用多标注聚合与维度约简。

- **[MATRAG: Multi-Agent Transparent Retrieval-Augmented Generation for Explainable Recommendations](https://arxiv.org/abs/2604.20848)** — `🤖 Core-Agent` · `2026-02-11` · `arXiv:2604.20848`
  <br>现有 LLM 推荐系统在透明度、知识 grounding 与生成可信解释方面仍存在明显短板。论文提出融合 Multi-Agent 协作与知识图谱检索增强的框架 MATRAG，由用户建模、物品分析、推理及解释四个专业 Agent 协同工作，并引入透明度评分机制量化解释的忠实度与相关性。在 Amazon Reviews、MovieLens-1M 与 Yelp 上的实验显示，MATRAG 的 Hit Rate 与 NDCG 分别提升 12.7% 与 15.3%，且 87.4% 的生成解释获专家评为有用可信。

- **[Internalizing Multi-Agent Reasoning for Accurate and Efficient LLM-based Recommendation](https://arxiv.org/abs/2602.09829)** — `🤖 Core-Agent` · `2026-02-10` · `arXiv:2602.09829`
  <br>LLM 推荐系统虽具备语义推理优势，但难以高效融合协同过滤信号且往往伴随高昂的多轮推理延迟。论文提出轨迹驱动内化框架以构建单智能体推荐器 STAR，先构建支持多轮 Tool Use 与反思的多智能体教师系统，利用协同信号翻译机制将潜在行为转化为自然语言证据，再通过蒸馏流水线将规划与反思逻辑内化至轻量单智能体中。实验证实 STAR 在消除迭代推理延迟的同时，性能反超教师模型 8.7% 至 39.5%。

- **[RoFiGR: Coarse Routing, Fine Refinement via Level-Adaptive Distillation in Multimodal Generative Recommendation](https://arxiv.org/abs/2610.39470)** — `📎 Adjacent` · 🏛️ `2026-10-29` · `arXiv:2610.39470` · _BUPT · Kuaishou_
  <br>逐码生成 `Semantic ID` 的多模态生成式推荐中，早期粗粒度编码一旦发生路由偏差，便会在精细预测开始前错失相关物品，因此粗粒度决策必须兼顾物品语义与协同偏好。为此，该研究提出双树推荐框架 `RoFiGR`，在构码与生成阶段同步融入协同信号：不仅将累积 L1-L2 码向量与冻结协同嵌入对齐，还在序列化历史中显式编码物品距离与来源层级。在生成阶段引入序列教师监督合法分支，借助固定粗层级权重稳固路由监督，并通过有界自适应残差按师生差异需求动态分配额外权重。在 Instruments、Arts 与 Games 数据集上，`RoFiGR` 在全部五项排序指标上超越外部基线，且多随机种子检验验证了 NDCG@10 的显著提升。

- **[ReliGRec: Reliability-Oriented LLM-Based Generative Recommendation via User-Risk-Aware Prompt Routing](https://arxiv.org/abs/2609.16560)** — `📎 Adjacent` · 🏛️ `2026-09-15` · `arXiv:2609.16560` · _Central South University · Beihang University · South China University of Technology_
  <br>现实用户行为存在突发偏移、高频重复或协同不一致等异质性，而基于 `LLM` 的生成式推荐尚缺乏针对用户级弱风险的生成期自适应机制。为此，论文提出弱监督框架 `ReliGRec`，利用评论反馈信号构建弱风险代理标签，并分别以行为 Token 和时序图 Token 表征序列行为与协同上下文。其双视角弱风险估计器融合两类表征输出风险得分，在推理时动态路由至简洁提示或谨慎提示，引导模型依循稳定协同证据生成下一物品 `Semantic ID`。实验表明 `ReliGRec` 在推荐精度与弱风险预测上均具竞争力，并揭示了风险路由下的质量与推理成本权衡。

- **[Hierarchical Quantization with Domain-Adaptive Sparse Routing for Generative Cross-Domain Recommendation](https://arxiv.org/abs/2608.06997)** — `📎 Adjacent` · 🏛️ `2026-08-07` · `arXiv:2608.06997` · _City University of Hong Kong (CityU) · Kuaishou_
  <br>将生成式推荐拓展至跨域场景时，统一模型需应对异构物品语义与跨域行为模式，而现有全局共享表征或轻量域适配方法难以在不同语义粒度上充分刻画域间差异。为此，论文提出面向跨域推荐的统一生成式框架 HD-Rec。HD-Rec 采用分层域感知量化器，以全局共享粗粒度码本与自适应路由细粒度码本构建 Semantic ID，并引入融合持续激活共享专家与动态选择专属专家的域自适应稀疏 MoE 模块，辅以跨粒度路由一致性目标约束 token 与物品级路由共识。在三个公开跨域推荐基准上的实验表明，HD-Rec 的性能稳定优于有竞争力的序列、生成式及跨域推荐基线。

- **[SPARC: Sequence-aware Progressive Attribute Routing and Compression Framework for Generative Recommendation](https://arxiv.org/abs/2607.25339)** — `📎 Adjacent` · 🏛️ `2026-07-28` · `arXiv:2607.25339` · _Alibaba Group_
  <br>现有生成式推荐的Semantic ID多为静态分配且忽视当前交互上下文，而工业行为包含品类、品牌、价格、时间戳等异构属性，全量展开会暴增序列长度，直接压缩又易丢失上下文信息。论文提出SPARC框架，遵循“先上下文化再压缩”原则：先对各字段分别建模序列依赖以获取上下文表征，再将原始、上下文与身份表征路由至定容多槽位保留互补信息，最后通过轻量跨物品交互将历史物品压缩为单token。在淘宝工业与Amazon公开数据集上，SPARC均超越强力传统与生成式基线，且收益源于上下文条件化的信息保留。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（127 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[Is Serving-Time Language-Model Inference Necessary for Recommendation? Evidence from Generative and Agentic Settings](https://arxiv.org/abs/2608.01260)** — `🤖 Core-Agent` · 🏛️ `2026-08-02` · `arXiv:2608.01260` · _Tongji University · Dalian University of Technology · Chinese Academy of Sciences (CAS) (+3)_
  <br>针对服务期（serving-time）LM 推理是否为强推荐性能的必要条件这一未解假设，研究提出受控条件下的恢复式机制审计方法。针对生成式与 Agentic 推荐，分别构建免自回归解码并融合序列、协同与离线语义的 LIME-Rec，以及以确定性融合和固定专家选择替代 LM 工具控制的 DART-Rec。受控对比实验表明，LIME-Rec 在三个 Amazon 数据集全部 12 项指标均居首位（Recall@10 最高超 GRAM 15.2%），DART-Rec 在 Recall@10 超微调 LM 控制器 16.7% 且两步调用内即可在 17/18 组对比中全员匹配 Hit@10，证实强推荐性能未必依赖服务期 LM 推理。

- **[Do Generative Recommenders Deepen the Information Cocoon? A Closed-Loop Simulation with LLM-powered User Simulators](https://arxiv.org/abs/2606.17707)** — `🤖 Core-Agent` · 🏛️ `2026-06-16` · `arXiv:2606.17707` · _Shandong University · Renmin University of China (RUC)_
  <br>生成式推荐以 Semantic ID (SID) 替代原子 ID，但其在交互闭环中对信息茧房的影响尚不明晰。作者构建 LLM 闭环仿真框架 RecLoop，并提出 Code-Space Structural Cocoon 度量 SID 集中度。两份 Amazon 数据集实验表明，生成式推荐曝光茧房弱于传统基线，但闭环仍诱导 SID 集中。同时协同分词茧房强于语义分词，更大模型则能保持码空间多样性。

- **[Enhancing Local Life Service Recommendation with Agentic Reasoning in Large Language Model](https://arxiv.org/abs/2604.14051)** — `🤖 Core-Agent` · 🏛️ `2026-04-15` · `arXiv:2604.14051` · _Tsinghua University · Meituan_
  <br>本地生活服务强依赖即时需求，而现有方法割裂了需求预测与服务推荐。作者提出基于 LLM 的统一联合框架，利用行为聚类滤除原始消费噪声以沉淀稳健模式并泛化长尾。针对庞大搜索空间，方法结合课程学习与可验证奖励强化学习，逐级引导需求生成、类目映射与服务选择。实验验证该联合建模显著提高了需求预测与推荐精度。

- **[ShopX: A Foundation Model for Intent-to-Item Fulfillment in Agentic Shopping](https://arxiv.org/abs/2606.31693)** — `🤖 Core-Agent` · `2026-06-30` · `arXiv:2606.31693`
  <br>现有购物 Agent 将 LLM 置于传统搜推接口外层，易造成意图理解与物品空间执行脱节。为此，作者提出基础模型 ShopX，将意图理解、执行规划与 Semantic ID（SID）原生操作统一于一体，消除损耗性交接。该框架经模型原生服务协议支撑目录锚定与状态管理，直接完成 SID 检索、Listwise 排序与商品捆绑，并设计了语义可恢复 SID。淘宝生产日志上的单/多轮评测显示，ShopX 整体优于工具调用型系统，处理复杂模糊需求效果尤佳。

- **[ReasonRec: A Reasoning-Augmented Multimodal Agent for Unified Recommendation](https://arxiv.org/abs/2606.28357)** — `🤖 Core-Agent` · `2026-06-08` · `arXiv:2606.28357`
  <br>现有多模态推荐虽擅长特征融合，却缺乏显式推理能力与不确定性感知，导致决策不透明且低效。作者提出三阶段推理增强多模态 Agent 框架 ReasonRec：采用推理感知视觉指令微调统一生成 CoT 决策链，借助证据视野课程学习强化冷启动与长尾泛化，并通过不确定性引导委派机制动态分配算力。在五数据集四项任务上的实验表明，ReasonRec 排序指标相对 SOTA 提升超 30%，且能无损将 35% 查询分流至高效子模型以降低延迟。

- **[TopoSID: Topological Pairwise Alignment for Semantic ID in Generative Recommendation](https://arxiv.org/abs/2612.20909)** — `📎 Adjacent` · 🏛️ `2026-12-13` · `arXiv:2612.20909` · _Alibaba Group_
  <br>生成式推荐通过向量量化分配离散 Semantic ID，但现有方法仅优化逐点重构，忽视了物品间对推荐至关重要的成对关系拓扑。论文提出拓扑成对对齐框架 TopoSID，构建交互图与属性图并定义理论上等价于 GCN 传播的无参多阶拓扑相似度，以此作为成对对齐目标监督离散词元空间而规避联合训练图网络的冲突。实验证明其对多种 tokenizer 有效，且线上广告 A/B 测试在零额外延迟下实现营收 +1.77%、ROI +2.90% 与 GMV +4.64%。

- **[Factorizing Sequences for Generative Recommendation](https://arxiv.org/abs/2612.17611)** — `📎 Adjacent` · 🏛️ `2026-12-10` · `arXiv:2612.17611`
  <br>传统生成式推荐基于物品内容预生成固定 Semantic ID，不仅导致可替代品共享前缀、难以捕捉互补共现（如露营炉与锅），且共享前缀对称、无法表征先后顺序。论文提出序列分解框架 PAIR，通过 PairCode 从无向连续共现对学习首词元以塑造共享上下文（甚至支持早期历史仅以首词元表征），再利用有向转移顺序对解码候选重排。在三个数据集上 PAIR 的 NDCG@10 超越最强基线 5.0% 至 15.1%，且长尾稀有物品增益最为突出。

- **[PAT: Popularity-Aware Tokenization for Generative Recommendation](https://arxiv.org/abs/2612.08742)** — `📎 Adjacent` · 🏛️ `2026-12-05` · `arXiv:2612.08742` · _Zhejiang University (ZJU)_
  <br>自回归生成式推荐存在严重流行度偏差，根源在于上游频率无关量化器将热门物品集中映射至少数 Semantic ID 词元并在下游生成中被放大。论文提出骨干无关的上游词元化框架 PAT，在训练中引入基于指数移动平均追踪词元流行度的可微代理正则项，引导软分配远离过度集中的词元并与语义重构联合优化。在三个数据集与两种骨干上的实验表明，PAT 在不改变架构且无推理开销下有效缓解了偏差并提升了推荐质量。

- **[BAD: Backtracking Autoregressive Decoding in Generative Recommendation](https://arxiv.org/abs/2612.07775)** — `📎 Adjacent` · 🏛️ `2026-12-04` · `arXiv:2612.07775` · _Alibaba Group · Hangzhou City University · Zhejiang University (ZJU)_
  <br>生成式推荐因严格单向的前向自回归解码，一旦选错词元便会陷入错误分支（超 80% 错例在首词元即偏离）导致目标不可达。论文提出即插即用的推理高效框架 BAD，冻结骨干并附加带 p-aware 重加权的轻量回溯头，同时将回溯建模为马尔可夫链并通过封闭形式稳态分布推导隐式回溯前向概率，从而免除试错延迟并兼容束搜索。在四个数据集与三种骨干上的离线评测平均超越基线 4.44%，线上工业 A/B 测试亦取得显著业务增益。

- **[Beyond Late Fusion: Reciprocal Critique and Revocable Decoding for Multimodal Generative Recommendation](https://arxiv.org/abs/2612.04884)** — `📎 Adjacent` · 🏛️ `2026-12-03` · `arXiv:2612.04884` · _BUPT · Kuaishou_
  <br>现有跨条件多模态生成式推荐常分别生成单模态列表再后期融合，缺乏单步纠错，导致近半 Top-10 漏检超出原生光束范围。论文提出 6.1M 参数的监督纠错插件 RECAP，通过互反证据批判定位首个分歧点（无可靠替代则弃权），随后基于刷新证据撤销并修复后缀供原生模型重打分回流固定宽度光束。在三类模型与三个 Amazon 品类上的实验表明，RECAP 保留超 98.9% 原生命中且将 NDCG@10 相对提升 4.4%–5.7%，同延迟下优于更宽搜索与昂贵重排器。

- **[Aligning Where It Matters: Critical-Branch Preference Optimization for LLM-based Generative Recommendation](https://arxiv.org/abs/2612.01649)** — `📎 Adjacent` · 🏛️ `2026-12-01` · `arXiv:2612.01649` · _Renmin University of China (RUC) · Tencent_
  <br>实证发现预训练 LLM 在层次化 Semantic ID 生成式推荐中的优势高度集中于早期层级，但标准 DPO 因受后缀词元尺度与梯度方向干扰，无法保证关键决策位置的优化。论文提出关键分支直接偏好优化 CB-DPO，直接在每个偏好样本对的首个分歧位置施加偏好监督，消除后缀干扰并提供更纯净的信号以确保关键边界提升。在 KuaiRec 与 KuaiRand-1K 上的实验证实，CB-DPO 在 LLM 与无 LLM 生成式推荐模型上均有效。

- **[Semantic IDs Are Interfaces: Stability-Constrained Evolution for Continual Generative Recommendation](https://arxiv.org/abs/2612.01572)** — `📎 Adjacent` · 🏛️ `2026-12-01` · `arXiv:2612.01572` · _University of British Columbia · Hong Kong Polytechnic University (PolyU) · HKUST (+1)_
  <br>在持续演化推荐场景中，刷新 Semantic ID 虽能适应新交互，却会导致高频老物品词元目标漂移，破坏历史对齐并浪费算力。论文形式化定义了兼顾排序效用与接口迁移成本的稳定性约束演化问题，并提出部署层方法 SCOPE，将更新编码视为候选，在显式稳定性约束与预算控制下仅筛选能切实提升推荐的迁移。在持续 Amazon 基准上，SCOPE 在 H@10 与 N@10 上优于全量迁移，同时将支持度加权词元流失率降低高达 82.7%，位置扰动减少 57.2%。

- **[Structure Diffusion Quantization: Learning Stable Coarse-to-Fine Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2612.01219)** — `📎 Adjacent` · 🏛️ `2026-12-01` · `arXiv:2612.01219` · _Shanghai Normal University · Ant Group · East China Normal University_
  <br>广泛用于生成式推荐 Semantic ID 构建的残差量化（RQ）存在贪心编码缺乏粗细层次保障以及对码本初始化敏感、稳定性差两类局限。论文提出结构扩散量化 SDQ，将残差量化各阶段阐释为不同时间步的离散图扩散，基于狄利克雷能量组织能量引导的层次结构，并注入图先验及约束正反向扩散一致性以提升数据利用率。衍生出的 SDQ-KMeans 与 SDQ-VAE 在层次性、训练稳定性及下游推荐性能上均大幅优于 RQ 基线。

- **[Does Positional Encoding Matter for Semantic ID-based Generative Recommendation?](https://arxiv.org/abs/2611.40349)** — `📎 Adjacent` · 🏛️ `2026-11-30` · `arXiv:2611.40349` · _University of Illinois Chicago · Amazon · Stanford University_
  <br>在基于 Semantic ID 的生成式推荐中，将物品离散代码沿历史展平为单序列会使“交互顺序”与“残差量化层次顺序”两类位置结构发生耦合。论文主张在各自位置轴上独立建模这两种结构，提出无额外可学习参数的 SimPos，以相互独立的交互级与残差级注意力偏置取代 Transformer 原有位置编码。在四个真实数据集、多类骨干与残差词元化器上的实验表明，SimPos 持续优于现有位置编码方案，Recall@5 相对提升最高达 +24.88%。

- **[LAMP: Language-Aligned Multi-Intent Parallel Decoding of Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2611.41409)** — `📎 Adjacent` · 🏛️ `2026-11-30` · `arXiv:2611.41409` · _HKUST_
  <br>现有 Semantic ID 解码器在分辨率、效率与多意图表达间面临冲突：自回归延迟高且束搜索易剪枝，传统并行解码则破坏词元耦合易生“幽灵”组合。论文提出单步并行解码器 LAMP，在多意图槽位下对候选完整 ID 打分并经 LogSumExp 池化保持耦合，训练时结合软赢者通吃损失与零推理开销的双向语言对齐目标锚定槽位。在三个 Amazon 品类上 LAMP 超越 RPG 25.0%–29.9%，同 0.6B 骨干下领先 MiniOneRec-SFT-AR 89.2%–127.9% 且 p95 延迟降 4.7x–11.9x。

- **[Bidirectional Across Items, Sequential Within IDs: Hierarchy-Preserving Masked Discrete Diffusion for Generative Recommendation](https://arxiv.org/abs/2611.37093)** — `📎 Adjacent` · 🏛️ `2026-11-27` · `arXiv:2611.37093` · _UIUC_
  <br>掩码离散扩散支持跨物品双向学习，但对 Semantic ID 独立掩码易暴露细粒度残差码而隐藏其粗粒度前缀。论文提出层次保持掩码离散扩散框架 HPD，物品间采用全自注意力，ID 内部限制为“可见前缀+掩码后缀”的前缀独立掩码，并结合两阶段微调及目录约束束搜索完成由粗到细解码。在三个 Amazon 领域的 7B/8B 模型对比中，HPD 的 Hit Rate 与 NDCG 在各截断处均超越对应自回归 LLM 及 MDLM、DiffGRM 等扩散基线。

- **[MT-STAR: Spatio-Temporally Aware Generative Recommendation for Meituan's Local-Life Services](https://arxiv.org/abs/2611.36946)** — `📎 Adjacent` · 🏛️ `2026-11-27` · `arXiv:2611.36946` · _Meituan_
  <br>本地生活生成式推荐不仅要求 Semantic ID 兼顾用户行为与地理位置关系，还需生成器感知随时间地点动态变化的偏好及可达性。论文提出时空感知框架 MT-STAR，先构建融合地理邻近与协同交互的 CoGeo-SID，再通过渐进式学习对齐上下文领域知识，并引入束引导偏好优化 BGPO 联合时空可达性重排候选。离线实验将 Order-Recall@30 相对提升 35.79% 且超距候选占比由 6.43% 降至 2.57%，线上 UV_CTCVR 提升 0.26% 并已全量部署服务美团酒店数千万用户。

- **[Beyond Post-hoc Rationales: Improving Reasoning SFT for LLM-based Recommendation](https://arxiv.org/abs/2611.36031)** — `📎 Adjacent` · 🏛️ `2026-11-26` · `arXiv:2611.36031` · _USTC · Kuaishou_
  <br>基于 `Semantic ID` (SID) 的 LLM 推荐在 SFT 阶段常出现推理模式落后于直接预测的瓶颈，源于目标暴露的 CoT 事后合成、文本级过滤与推荐目标失配及长推理稀释监督。为此，该研究提出 `R$^2$-SFT` 框架，仅依据用户历史合成目标盲态的推理依据，再利用预热推荐器作为 SID 困惑度打分器筛选符合推荐目标的推理。同时引入 target-aware 损失以强化最终目标 SID 监督。在 RecIF-Bench 上，`R$^2$-SFT` 使推理模式在 SFT 阶段稳定超越非推理模式，Pass@32 相比 OpenOneRec-SFT 平均提升 69%。

- **[CONCORD-Rec: Catalog-Conditioned Modality Utility for Semantic-ID Diffusion Recommendation](https://arxiv.org/abs/2611.23710)** — `📎 Adjacent` · 🏛️ `2026-11-18` · `arXiv:2611.23710` · _Tencent · Chinese Academy of Sciences (CAS) · BUPT_
  <br>基于离散 `Semantic ID` 的多模态扩散推荐在面对模态缺失、退化或语义冲突时，均匀融合与无约束门控易在去噪步中传播误导信息。为此，作者提出 `CONCORD-Rec`，在固定分词器与部分掩码状态下于精确可行目录支集评估折外教师联盟，并按目标码划分聚合未解析位置后验。进而用反事实目录划分效用差监督可用性掩码的 token 级门控，在行为去噪器旁分配有界残差并保留行为回退槽位，同时建立排序稳定性界。在多组基准上，`CONCORD-Rec` 平均提升 NDCG 4%，在 30% 冲突下提升 14.63%，并降 p95 延迟最高 86.89%。

- **[Better Rankers, Worse Retrievers: The Hidden Cost of RL Post-Training in Generative Recommendation](https://arxiv.org/abs/2611.22838)** — `📎 Adjacent` · 🏛️ `2026-11-17` · `arXiv:2611.22838` · _HKUST_
  <br>生成式推荐在 SFT 后常采用 `RL` 后训练提升前十位精度，但该研究在五个数据集上发现 `RL` 虽提升了小 K 下的 hit@K，却降低了大 K 候选集召回率，使模型成为更好的排序器却成了更差的检索器。受控实验将该损失归因于 `RL` 对 rollout 采样候选施加的负向优势：由于每名用户仅记录单一真实物品，其余相似用户的潜在正样本被误判惩罚并挤出候选列表。据此提出的 `out-of-rollout anchoring` 损失项可维持 SFT 模型对 rollout 外物品的相对排序。实验表明，该方法在五个数据集及多种 `RL` 配置下均能保留顶部增益并恢复 SFT 级别召回率。

- **[CARE: Contrastive-Anchored Residual Encoding with Listwise Reconstruction for Retrieval-Oriented Semantic IDs](https://arxiv.org/abs/2611.20721)** — `📎 Adjacent` · 🏛️ `2026-11-16` · `arXiv:2611.20721` · _Tencent_
  <br>传统 `Semantic ID`（SID）构建方法仅基于文档自身嵌入进行量化优化，无法保障量化后查询仍能准确检索相关文档，从而限制了生成式检索的召回上限。为此，该研究提出保持文档侧单端编码接口的两类检索导向分词器：`CARE-SID` 先经查询-文档对比损失训练零初始化残差对齐网络，再结合锚点损失与固定重构目标通过参考向量评分残差量化生成码本；`CARE-LR` 则进一步借助保函数逐层重构头，将原始嵌入的查询候选相似度分布以列表级方式蒸馏至 SID 重构表示。工业视频搜索离线评测显示二者重构视图召回率均优于残差 k-means，且 `CARE-SID` 已部署于生产检索阶段。

- **[Learning to Reason with Predictive Gains for Generative Recommendation](https://arxiv.org/abs/2611.21441)** — `📎 Adjacent` · 🏛️ `2026-11-16` · `arXiv:2611.21441` · _Renmin University of China (RUC) · University of International Business and Economics · Alibaba Group_
  <br>现有基于 `GRPO` 的推理增强生成式推荐主要依赖终局规则奖励，面临单步推理预测贡献不可衡量以及组内推理轨迹奖励区分度弱的两大局限。为此，该研究提出 `GainReason` 框架，通过 `Predictive Gain`（PG）量化各推理句引发的目标 `Semantic ID` 对数似然变化，并证明了期望 PG 与推荐排序目标的理论一致性。基于该信号，研究设计了结合定制因果注意力以高效计算句级奖励的 `PGRO` 优化方法，并辅以强化推理利用的 `PGRU` 任务。在三个公开基准上的实验表明，`GainReason` 稳定超越了各类竞争性基线。

- **[From Tokens to Behaviors: Rethinking Generative Recommendation for User Trajectory Prediction](https://arxiv.org/abs/2611.16159)** — `📎 Adjacent` · 🏛️ `2026-11-12` · `arXiv:2611.16159` · _Tongji University · CUHK · Kuaishou (+1)_
  <br>现有基于串行 `Semantic ID` 自回归生成的用户行为轨迹预测方法将 token 生成与行为状态转移强耦合，每步交互需多次依赖解码，且离散反馈与教师强制训练分别带来不确定性忽略与训推偏差。为此，该研究提出行为感知生成式推荐框架 `TraGR`，在单次交互内并行预测 SID token 并通过循环状态更新建模行为演化，同时施加 SID 与物品级联合监督。此外，`TraGR` 结合平滑概率反馈指导后续预测，并利用关系感知轨迹学习在自生成轨迹上融入协同转移信号与延迟信用分配。在四个公开数据集上的实验表明，`TraGR` 在不同预测步长下均一致超越了现有最优基线。

- **[ReSID: Rethinking Long-Tail Retrieval in Generative Recommendation through Item Reachability](https://arxiv.org/abs/2611.16404)** — `📎 Adjacent` · 🏛️ `2026-11-12` · `arXiv:2611.16404` · _Alibaba Group · Nankai University_
  <br>在交互分布偏斜与严格服务预算下，基于离散 `Semantic ID`（SID）的生成式推荐在长尾物品召回上表现受限。本文首次全链路剖析 SID 构建、解码与匹配对长尾可达性的影响，发现等长码本下并行 SID 显著优于序列 SID，且部分匹配可挽回长尾物品，但前提是前缀未被上游束搜索剪枝。据此提出 `ReSID` 框架，基于长并行 SID 结合流行度去偏且感知用户语义的束搜索保留潜在路径，并通过部分 SID 匹配恢复长尾候选。评测表明 `ReSID` 在窄束下以更低延迟和更高吞吐实现最优长尾检索与强整体精度，并已部署于主流量生产系统取得显著业务收益。

- **[RecoGEM: A Serving System for Production-Scale Generative Recommendation](https://arxiv.org/abs/2611.12296)** — `📎 Adjacent` · 🏛️ `2026-11-09` · `arXiv:2611.12296` · _University of Hong Kong (HKU) · Kuaishou · Peking University (PKU) (+1)_
  <br>工业界向自回归生成式推荐（GR）转型时，在线路径上的短序列依赖解码与大候选集探索既与传统推荐流水线结构失配，也难以直接复用常规 `LLM` 服务栈。对此，本文提出生产级 GR 服务系统 `RecoGEM`，采用运行时与执行引擎解耦架构，将候选状态转移和在线产物更新等专用逻辑剥离至独立运行时。其执行引擎充分利用 GR 序列短、候选规模大及步态可预测的特性，针对性优化自注意力计算、候选筛选与执行规划。`RecoGEM` 已在服务数亿用户及十余种 GR 模型族的生产线上稳定运行超 9 个月，在 OneModel 负载下实现单实例超 1,000 QPS、P99 延迟低于 35 ms 及相对基线 2.88 倍的吞吐提升。

- **[Rethinking Latent Reasoning for Generative Recommendation: Beyond Teacher-Generated CoT and Recurrent Hidden-State Feedback](https://arxiv.org/abs/2611.09006)** — `📎 Adjacent` · 🏛️ `2026-11-06` · `arXiv:2611.09006` · _Beihang University · Baidu_
  <br>生成式推荐中的潜式推理长期受限于教师生成 CoT 监督构建成本高昂以及循环隐状态反馈依赖专用执行回路的两大实践障碍。通过步骤级诊断，作者发现仅有历史分析步骤能同时正向促进下一物品预测与推理连贯性，据此提出无需循环反馈的 `PHiT` 方法。`PHiT` 直接聚合缓存的稀疏物品编码以构建输入匹配的语义目标来监督词表思维 token 的上下文状态，并在单次因果预填充阶段将所有思维 token 作为普通输入 ID 一并传入。仅靠监督微调，`PHiT` 在四个推荐基准上即超越了对比基线，且语义目标构建高效、训练耗时与仅做推荐的思维 token 基线相当。

- **[BRIDGE: Bridging the Semantic Quantization Gap for Generative Recommendation](https://arxiv.org/abs/2611.07425)** — `📎 Adjacent` · 🏛️ `2026-11-05` · `arXiv:2611.07425` · _Kuaishou_
  <br>基于 RQ-VAE 的生成式推荐存在“语义量化鸿沟”（SQG）：解码器仅接收离散 `Semantic ID` 而丢失连续量化语义，引发了目标锚定缺失、近邻几何丢失及各层算力均分与难度递减不匹配的三重问题。为此，该研究提出 `BRIDGE` 框架，通过码本锚定潜式推理在 SID 生成前注入冻结的量化器质心作为语义锚点。同时采用特权 EMA 自蒸馏将近邻几何知识迁移至同策略学生模型以缓解暴露偏差，并设计感知难度的循环计算为浅层高难度预测分配更多算力。在三个 Amazon 基准上 `BRIDGE` 的 Recall@10 和 NDCG@10 平均提升 10.9% 与 9.7%，并在大型电商广告平台 5% 流量的在线 A/B 测试中带来 0.65% 的 eCPM 提升。

- **[Deliberate Latent Reasoning for Sequential Recommendation](https://arxiv.org/abs/2611.06521)** — `📎 Adjacent` · 🏛️ `2026-11-04` · `arXiv:2611.06521` · _Renmin University of China (RUC) · Ministry of Education of the People's Republic of China · Beijing Normal University_
  <br>现有融合潜式推理的序列推荐方法对所有用户采用固定推理步数，导致简单历史过度思考而复杂历史思考不足，难以自适应不同序列的最优推理深度。为此，该研究提出个性化深思熟虑潜式推理框架 `DESRec`，在训练阶段引入推理步数选择模块定位各序列的最优推理步，并通过自蒸馏将其压缩至推理时使用的最终表征步。此外，`DESRec` 设计了渐进式偏好抽取机制，动态将用户历史切分为可变数量的时期并汇总为潜在里程碑，从而依据历史复杂度自适应建模演化兴趣。在六个公开数据集和四种骨干推荐模型上的实验表明，`DESRec` 的性能全面超越八种基线方法。

- **[ZeroGR: Filtering-First Constrained Decoding for Generative Recommendation](https://arxiv.org/abs/2611.04715)** — `📎 Adjacent` · 🏛️ `2026-11-03` · `arXiv:2611.04715` · _University of Hong Kong (HKU) · Peking University (PKU) · Kuaishou (+1)_
  <br>生成式推荐的受限解码需同时进行相关性打分与目录合法性过滤，而传统先打分再过滤的流程在大量无效序列上浪费了算力。经评测验证先过滤对推荐质量几乎无损后，作者提出了先过滤后打分的受限解码系统 `ZeroGR`，并设计按解码步切片的过滤索引以压缩 GPU 显存占用。其执行引擎融合共享槽位执行与混合投影以加速跨阶段数据交换并适配工作负载，同时通过布局引导的流式索引重建减少刷新干扰。全面评测表明，`ZeroGR` 相比代表性基线将过滤与打分流水线加速最高 9.9 倍，并同步降低了 GPU 索引显存占用与重建延迟。

- **[Diverse-Teacher On-Policy Distillation for Generative Recommendation](https://arxiv.org/abs/2611.03272)** — `📎 Adjacent` · 🏛️ `2026-11-02` · `arXiv:2611.03272` · _USTC · National University of Singapore (NUS) · Alibaba Group_
  <br>在生成式推荐中引入同策略蒸馏（OPD）虽能提供稠密 token 分布监督，但教师对热门物品的偏好与学生 rollout 倾向于生成热门路径相互强化，加剧流行度偏差并损害多样性。为此，该研究提出多样性感知的 OPD 框架 `HERO`，训练分别专精于热门与冷门物品的双异构教师，并在训练时根据真实标签流行度将样本路由至对应教师指导学生生成。同时引入多样性感知物品 rollout，将学生极少生成的冷门物品真实 `Semantic ID` 路径纳入训练，且推理阶段仅部署学生模型。在工业及公开数据集验证有效性与多样性后，`HERO` 在 1688 首页“猜你喜欢”的 15 天在线 A/B 测试中取得了 3.412% 的 GMV 提升。

- **[Think Globally, Generate Personally: Multi-View Thinking with Adaptive Generation for Generative Recommendation](https://arxiv.org/abs/2611.02463)** — `📎 Adjacent` · 🏛️ `2026-11-02` · `arXiv:2611.02463` · _City University of Hong Kong (CityU) · Tencent_
  <br>基于 `Semantic ID` 的生成式推荐在序列化建模中面临全历史与近期行为特征易互相稀释或难以协同的上下文建模瓶颈，且渐进解码时常采用全局共享的输出变换而缺乏针对当前用户的个性化适配。为此，该研究提出“全局思考、个性生成”框架 `MV-Thinker`，通过多视图时序思考模块利用视图专属查询与读取器协同全历史与近期视图，在 SID 生成前构建互补的用户条件上下文。在解码输出侧，框架设计了层次化残差适配机制，在共享词表投影前将轻量适配器组织为嵌套残差路径，从而对含上下文的解码器状态进行自适应个性化变换。在四个公开数据集上的实验表明，`MV-Thinker` 在多项排序指标上持续超越强力判别式与生成式推荐基线。

- **[Utility-Aware Generative Recommendation: Utility-Enriched Semantic Codes and Utility-Guided Decoding](https://arxiv.org/abs/2611.02981)** — `📎 Adjacent` · 🏛️ `2026-11-02` · `arXiv:2611.02981` · _Kuaishou_
  <br>工业生成式推荐的传统 `Semantic ID` 难以区分语义相近但曝光后效用（如分享、长观看与完播）迥异的物品，且纯似然驱动的束搜索易过早剪除高价值候选。为此，该研究提出效用感知框架 `UAGR`，其 `Utility-Enriched Semantic Codes` 在不增加 SID 长度和词表规模的前提下将物品效用融入码本，支持免重分词的增量效用更新。同时，`Utility-Guided Decoding` 结合多项曝光后行为预测值估算候选效用并融入束搜索打分，在不干扰主干训练的前提下避免高价值路径被提前剪枝。离线实验与在线 A/B 测试证实了 `UAGR` 的有效性，目前其已全量部署于快手并实现线上视频观看时长 0.206% 的提升。

- **[HiGenTrans: Hierarchical LLM Knowledge Transfer for Generative Recommendation](https://arxiv.org/abs/2611.01129)** — `📎 Adjacent` · 🏛️ `2026-10-31` · `arXiv:2611.01129` · _Hong Kong Polytechnic University (PolyU) · Kuaishou_
  <br>生成式推荐仅靠交互监督难用好预训练语言模型语义知识，且束搜索似然排序序列 token 而非物品相关性。为此，本文提出三层知识迁移框架 `HiGenTrans`：输入层以全局语义启动（GSP）注入 `LLM` 用户表征先验，表征层以层次表征迁移（HRT）对齐中间表征。决策层再以混合专家校准器（MDC）融合语义相关性、生成置信度与候选上下文进行重排，所有特征仅依赖可观测前缀并支持离线缓存。三项公开基准显示，`HiGenTrans` 相比最强基线使 Recall@10 与 NDCG@10 最高分别提升 12.9% 和 33.7%。

- **[SIDRec: End-to-End Semantic ID Representation and Modeling for Recommendation](https://arxiv.org/abs/2611.01136)** — `📎 Adjacent` · 🏛️ `2026-10-31` · `arXiv:2611.01136` · _Hong Kong Polytechnic University (PolyU) · Southwest Jiaotong University · UESTC (+1)_
  <br>面向判别式推荐的现有 `Semantic ID`（SID）方法面临内容语义与协同偏好失配，以及 SID 离散构建与下游推荐目标优化脱节的两大根本局限。为解决上述问题，本文提出端到端推荐感知学习框架 `SIDRec`，通过自更新融合机制将预训练内容表征与源自训练推荐模型的协同嵌入显式结合，实现偏好感知语义建模。同时，`SIDRec` 引入受 MMoE 启发的联合优化机制，借助共享专家与任务门控让推荐监督直接引导可微量化过程以生成任务自适应的离散码本。在三个公开基准上的实验表明，`SIDRec` 在 AUC 与 GAUC 上全面优于对比方法，相对最强基线提升最高达 5.15%。

- **[Beyond Semantic IDs: Atomic Creator Tokens for Large-Scale Generative Recommendation](https://arxiv.org/abs/2611.00323)** — `📎 Adjacent` · 🏛️ `2026-10-30` · `arXiv:2611.00323` · _Meta_
  <br>面向未关注创作者的冷启动生成式推荐常将冻结嵌入量化为 `Semantic ID`（SID），但作者指出该离散层实为性能瓶颈：多对一碰撞依赖热门度打破而压制长尾，冻结量化器亦阻断梯度传播。为此提出端到端训练的原子创作者词元 `ACT`，为每位创作者分配唯一词表 token 实现无碰撞双射映射与 logits 直接 top-k 检索。受控生产对比中，`ACT` 的创作者级 Recall@15 较匹配 SID 基线高 19.8 个百分点（1.84 倍），且单用户延迟降低约 2.7 倍。在 KuaiRand 与在线 A/B 测试中，`ACT` 均展现出显著优势。

- **[PFA: Attention Can Be Progressively Focused in Long-Sequence Generative Recommendation](https://arxiv.org/abs/2610.39273)** — `📎 Adjacent` · 🏛️ `2026-10-29` · `arXiv:2610.39273` · _Alibaba Group · Zhejiang University (ZJU)_
  <br>长用户行为序列虽能提升生成式推荐效果，但在自回归束搜索解码期间计算全注意力会带来高昂在线推理延迟，而现有静态压缩或动态 top-k 稀疏方法存在语义丢失或非连续访存开销大的问题。通过分析解码注意力模式，作者发现注意力随解码推进逐渐聚焦于少数关键历史 token 且重要性排序跨步稳定，据此提出高效稀疏解码框架 `PFA`。`PFA` 仅在首步解码保留全注意力探索全局偏好，随后利用跨束加权聚合构建共享排序并将入选 token 的 KV 缓存重排为连续内存布局，后续步骤直接复用该排序并几何级缩减 token 预算。公开基准及工业数据集实验表明 `PFA` 优于最优基线，并在大型电商广告平台 7 天在线 A/B 测试中兼顾了低延迟与显著业务收益。

- **[Towards Reliable, Scalable, and Value-Aligned Generative Recommendation for Large-Scale Advertising](https://arxiv.org/abs/2610.38378)** — `📎 Adjacent` · 🏛️ `2026-10-28` · `arXiv:2610.38378` · _Kuaishou_
  <br>工业广告生成式推荐 `GR4AD` 在落地中暴露出确定性 `Semantic ID` 对语义边界敏感、常规主干扩展效费比递减及缺少前缀级价值信用分配三大瓶颈。为此，本文提出 `GR4AD-X`，通过多路径分配提升 SID 可靠性，并沿多互补维度扩展模型容量以优化受限服务下的效果权衡。同时引入统一模块 `UniVGD`，在单模型内集成前缀级奖励优化、价值引导束剪枝与判别式重排，实现生成与商业价值对齐。快手广告平台大规模在线 A/B 测试显示，`GR4AD-X` 在满足严格时延与吞吐约束下实现了 3.07% 的累计广告收入提升。

- **[JevRec: Linguistic Encoding with Jev-like Decision Modeling for LLM-based Generative Recommendation](https://arxiv.org/abs/2610.36937)** — `📎 Adjacent` · 🏛️ `2026-10-27` · `arXiv:2610.36937` · _Zhejiang University (ZJU)_
  <br>现有生成式推荐为所有物品分配等长 `Semantic ID`（SID），既反复增加高频物品的细粒度编码开销，又压缩了长尾物品的语义表达。受自然语言词长分布启发，论文提出 `JevRec`，利用共享码本的语言学编码保留频次相关语义前缀，为热门物品分配短 SID 而为长尾物品生成更丰富描述。针对序列长度预测与内容生成的优化冲突，其设计类 Jev 决策建模，在共享历史表征上分别以独立头预测长度分布并条件生成内容。三项公开数据集实验表明，`JevRec` 全面超越对比基线，训练推理速度优于 `TIGER` 且显著缓解了梯度冲突。

- **[KL-MOPD: Discrepancy-Aware Multi-Objective On-Policy Distillation for Generative Recommendation](https://arxiv.org/abs/2610.36973)** — `📎 Adjacent` · 🏛️ `2026-10-27` · `arXiv:2610.36973` · _Alibaba Group · Zhejiang University (ZJU)_
  <br>生成式推荐协调点击与转化等多目标时，传统物品级方法缺乏逐步解码的细粒度监督，而直接引入多目标在策略蒸馏（MOPD）又面临 token 级难度不均与跨 token 不一致问题。为此，论文提出 `KL-MOPD`，依据初始学生与教师在各 token 上的 KL 散度成比例分配教师权重，从而在每步解码中强化对难学目标的监督。该方法仅需训练前一次性权重校准且可从理论上证明严格优于朴素 MOPD。三项公开基准、十亿级工业数据集及电商广告在线 A/B 测试均证实其显著提升了单目标与联合推荐效果。

- **[Latent Residual Reasoning for Ranking in Generative Recommendation](https://arxiv.org/abs/2610.36890)** — `📎 Adjacent` · 🏛️ `2026-10-27` · `arXiv:2610.36890`
  <br>生成式推荐精排多采用一次直接预测，现有文本 `CoT` 推理难以适配非文本工业模型，而基于 ID 的隐式推理在细粒度候选打分优化上仍欠探索。为此，论文提出隐式残差推理框架 `Refiner`，通过累积加性修正逐步精炼排序得分，并引入历史查询向量浓缩用户行为表征以增强特定候选的推理。此外，框架利用 `LoRA` 参数高效微调将预训练模型适配至隐式推理。两项公开基准、离线工业数据集及线上 A/B 测试表明，`Refiner` 稳定优于直接预测基线，兼具显著效果与实用价值。

- **[REGER: Modeling inter-item Relations with Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2610.37584)** — `📎 Adjacent` · 🏛️ `2026-10-27` · `arXiv:2610.37584` · _UESTC_
  <br>生成式推荐中随机初始化的 `Semantic ID`（SID）嵌入难以直接继承物品语义关系，且协同关系多靠隐式序列监督学习。为此，论文提出统一框架 `REGER`，通过生成式语义检索预训练使模型学会生成语义近邻 SID，并结合全局与对齐 SID 边界的局部注意力捕捉历史序列转移。同时，框架在 SID 前缀树上分解物品偏好分布与 KL 散度，指导合法候选 token 概率与教师条件偏好联合优化。真实数据集实验验证了其偏好蒸馏效果，`REGER` 在保持高效推理的同时持续超越现有生成式推荐基线。

- **[The Vocabulary Is Already Here: Adapting Pretrained Interpretable Features for Generative Recommendation](https://arxiv.org/abs/2610.36763)** — `📎 Adjacent` · 🏛️ `2026-10-27` · `arXiv:2610.36763` · _Central South University · HKUST · Hong Kong Polytechnic University (PolyU) (+1)_
  <br>现有生成式推荐需额外拟合词表以构建 `Semantic ID`，带来训练开销与领域依赖。针对此，论文提出 `API` 框架，直接复用预训练稀疏自编码器中具人工可解释标注的特征索引，通过保留特征索引与相对激活强度的 `PIDs` 在紧凑预算下区分物品。其中，语义预测适配器 `SPA` 联合预测特征索引与强度并融合计算候选得分，结合物品级监督提升目标排序，同时依托特征贡献与语义标注解释得分差异。广泛实验表明，`API` 在多种骨干网与解码策略下兼具优异检索精度、物品区分度与可解释性。

- **[MuSID-KD: Multigranularity Knowledge Distillation for Generative Recommendation with Semantic IDs](https://arxiv.org/abs/2610.35218)** — `📎 Adjacent` · 🏛️ `2026-10-26` · `arXiv:2610.35218` · _Shanghai Normal University · Fudan University_
  <br>为降低 `Semantic ID`（SID）多步解码的推理开销，知识蒸馏常用于训练轻量学生模型，但传统蒸馏忽视了共享 SID 前缀候选组的排序保持及各解码位置的排序贡献差异。为此，论文提出多粒度蒸馏框架 `MuSID-KD`，其中层次候选分布对齐（HCDA）按共享前缀聚合概率，实现从候选组到单个物品的逐级对齐。同时，排序影响引导的逐层蒸馏（RIGD）评估各层教师得分替换后对成对排序代理损失的降幅，以此动态分配监督权重。真实数据集及三种轻量学生架构实验表明，该方法在不改变线上推理结构的前提下显著提升了推荐精度与排序一致性。

- **[RedMall: Generative Recommendation for Large-Scale E-commerce](https://arxiv.org/abs/2611.08519)** — `📎 Adjacent` · 🏛️ `2026-10-26` · `arXiv:2611.08519` · _Xiaohongshu · Tongji University_
  <br>针对电商生成式推荐忽视 `Semantic ID`（SID）层级依赖、难以优化会话级推荐及列表排序的问题，论文提出工业级框架 `RedMall`。该模型基于多模态残差量化构建层级 SID，并以轻量 SID 编码器刻画层间依赖，同时融合稀疏 `MoE`、双门控注意力与多目标预测扩展容量并优化会话推荐。训练阶段引入曝光感知负样本损失，并将 `GRPO` 与辅助 `LambdaRank` 损失结合以对齐真实反馈和列表排序。在四项公开数据集上全面超越基线，线上 A/B 测试更带来广告价值 +2.24%、`CTR` +0.59% 及推荐 `GMV` +1.08% 的收益。

- **[LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth](https://arxiv.org/abs/2610.34157)** — `📎 Adjacent` · 🏛️ `2026-10-25` · `arXiv:2610.34157` · _Sun Yat-sen University (SYSU) · Tencent_
  <br>现实推荐系统对模型体积与推理成本限制严格，使生成式推荐难以在不成比例扩增参数的情况下享受计算深度扩展的收益。为此，论文提出参数高效扩展框架 `LoopGR`，利用层级循环深度机制在共享生成解码器与轻量上下文更新器之间交替迭代。同时，提出循环轨迹自蒸馏策略，通过对齐预测分布与演化方向，将高计算预算教师的能力蒸馏至低预算学生。实验表明 `LoopGR` 持续优于强基线，相较代表性编解码基线在性能更优的同时缩减模型参数达 52%。

- **[Knowledge Distillation across Item and Code Spaces for Parallel Generative Recommendation](https://arxiv.org/abs/2610.32943)** — `📎 Adjacent` · 🏛️ `2026-10-23` · `arXiv:2610.32943` · _HKUST · USTC_
  <br>并行 `Semantic ID` 推荐器仅依赖硬标签训练而缺乏候选物品分布信息，且教师与学生分别处于物品空间与编码空间，导致知识迁移困难。为此，论文提出两种互补蒸馏目标：物品分布匹配（IDM）由学生并行编码预测重构全库物品分布并对齐教师分布；编码边缘匹配（CMM）则通过固定映射将教师概率投影至各编码位以对齐对应学生预测头。二者在保留学生并行解码结构的同时有效传递软分布知识。基准实验显示两种方法均超越现有最优模型，平均分别将 `Recall@10` 提升 15.39% 和 `NDCG@10` 提升 8.28%。

- **[OneLatent: Latent Reasoning for Efficient Foundation Recommendation Models](https://arxiv.org/abs/2610.30675)** — `📎 Adjacent` · 🏛️ `2026-10-22` · `arXiv:2610.30675` · _Kuaishou_
  <br>基于 `LLM` 的推荐基础模型采用显式 `CoT` 会因冗长推理链路带来高推理开销，且人工模板难以适配动态用户兴趣。为此，论文提出隐式推理框架 `OneLatent`，先通过多视角自适应 `CoT`（MV-ACoT）生成自适应教师监督，再经三阶段隐式对齐与多阶段课程后训练将推理内化为可学习隐式 token，实现高效隐式推理。在快手工业数据集与公开基准上，其相比显式与无推理变体将 `SID@64` 分别提升 17.44% 和 9.33%，线上吞吐量提升超 17 倍。配套部署的在线推理系统在本地生活广告 A/B 测试中相对 `OneRec` 与 `OneReason` 预计带来 9.6% 的收入增长。

- **[SPAR: Stepwise Personalized Autoregressive Recommendation with Prefix-Balanced Semantic IDs](https://arxiv.org/abs/2610.27898)** — `📎 Adjacent` · 🏛️ `2026-10-20` · `arXiv:2610.27898` · _UESTC · USTC · Southwest Jiaotong University_
  <br>基于 `Semantic ID`（SID）的生成式推荐在逐步解码时缺乏前缀相关的个性化证据，且候选分支历史负载失衡易引发不可逆选枝错误与热门偏置。为此，论文提出 `SPAR` 框架：其 `PATH` 解码器从压缩长期用户记忆中检索前缀相关证据，并融合近期行为、画像与上下文指导每步决策；`RQ-PIB` 模块则在保持语义结构的前提下均衡同父节点下兄弟分支的交互负载。在优酷生产数据上，`SPAR` 平均相对 `HitRate` 提升 2.66%，目标前缀留存提高 5.79 个百分点且最大子分支流量占比降低 32.84%。为期 7 天覆盖 10% 流量的线上 A/B 测试带来人均观看时长 +3.95% 与播放转化率 +3.38% 的显著提升。

- **[Structure-Aligned History Learning with Subspace-Structured Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2610.25093)** — `📎 Adjacent` · 🏛️ `2026-10-18` · `arXiv:2610.25093` · _Chongqing University · Chinese Academy of Sciences (CAS) · USTB (+3)_
  <br>现有生成式推荐存在量化编码不均衡、缺乏 token 与物品间中间语义单元，以及仅靠下一物品预测难以捕获长程历史持续偏好的局限。为此，论文提出结构对齐历史学习框架 `SAHL`，首先通过语义残差均衡量化（SRBQ）构建均衡的“token—子空间—物品”层级结构。随后 `SAHL` 在相同多粒度上重构交互历史，利用预测熵聚焦高不确定性转移，并通过课程优化逐步过渡到下一物品预测。在四类 Amazon Review 数据集上，`SAHL` 的 `NDCG@10` 分别超越 `RPG` 18.6%–30.0% 及强基线 `MHL` 2.7%–6.0%。

- **[Reasoning Reranking with Semantic IDs as the Sole Item Representation](https://arxiv.org/abs/2610.22797)** — `📎 Adjacent` · 🏛️ `2026-10-16` · `arXiv:2610.22797` · _Google / DeepMind · University of Toronto_
  <br>推理重排器通常依赖冗长物品文本，而仅凭 `Semantic ID`（SID）兼具提示简短与蕴含行为信号的优势，但其能否支撑显式推理重排尚待验证。论文构建受控评测基准 `ReRankID`，发现原生模型在纯 SID 输入下常直接照搬候选顺序，即便加入可读元数据亦无法修复。通过对比多种后训练策略，采用分级排序奖励强化学习训练的 8B 模型取得了最佳纯 SID 重排效果，性能媲美提示长 20 倍的文本 `LLM` 并在超长历史上保持优势。但成对推理审计揭示，该模型虽擅长权衡论证却仍存在物品描述失真问题，表明后训练需兼顾推理忠实度。

- **[UniSGR-V2: Stepwise Target-Side Feature Anticipation and Crossing for Generative Recommendation](https://arxiv.org/abs/2610.16132)** — `📎 Adjacent` · 🏛️ `2026-10-12` · `arXiv:2610.16132` · _Alibaba Group_
  <br>基于 `Semantic ID` 的生成式推荐在解码时无法直接访问目标侧边特征，导致“目标特征真空”引发级联误差并削弱排序交叉能力。为此，论文提出 `TacGR`（`UniSGR-V2`），在每步解码前预测连续目标侧特征向量并与前缀及行为序列交互，利用语义锚定辅助塔与单向可见掩码防止表征坍缩和噪声传播。针对超长工业序列，模型进一步引入门控卷积去噪与金字塔记忆漏斗以降低推理开销。Lazada 离线实验显著超越 `OneRec` 与 `UniSGR`，线上 A/B 测试实现 `IPV` +0.79%、订单量 +5.55% 与 `GMV` +3.09%。

- **[Training with Missed Targets in Generative Recommendation: Separating Supervision from Probability Competition](https://arxiv.org/abs/2610.10124)** — `📎 Adjacent` · 🏛️ `2026-10-07` · `arXiv:2610.10124` · _Zhejiang University (ZJU)_
  <br>生成式推荐在重排前常漏召回真实目标，训练时直接补全未召回目标会同时改变已召回目标权重、引入额外监督并引发两组候选间的概率竞争。为此，论文构造了三组固定已召回权重的匹配损失函数，通过分别归一化两组候选将附加监督与概率竞争彻底解耦。基于公开 `OneRec` 模型与 Amazon 生成器的实验证实概率竞争会损害返回物品排序，移除竞争后在 Amazon Video Games 上使 `FT-NDCG` 提升 7.8%–22.2%。研究进一步提出保守验证集筛选准则，成功规避了另一品类 1.7% 的性能损失，指出候选补全需因生成器而异谨慎评估。

- **[KUAISHOU Explorer LLM-Rec Challenge 2026: Reasoning Generative Recommendation](https://arxiv.org/abs/2609.39828)** — `📎 Adjacent` · 🏛️ `2026-09-30` · `arXiv:2609.39828`
  <br>尽管基于 `Semantic ID` 的 `OneRec` 系列已实现大规模生产部署，但团队在探索 `OneRec-Think` 等结合自然语言 `CoT` 推理的模型时发现，直接引入显式推理并不总能提升推荐精度。为此，`OneReason` 强化了物品与语言的语义对齐，引入面向兴趣推理的结构化模板监督，并结合强化学习使推理真正赋能推荐效果。在此基础上，团队联合 SIGIR 2026 发起了“KUAISHOU Explorer LLM-Rec Challenge 2026”挑战赛，旨在推动推理型生成式推荐基础模型的前沿探索。

- **[FineSID: Scalable and Efficient Semantic Identifier Learning for Generative Recommendation](https://arxiv.org/abs/2609.36670)** — `📎 Adjacent` · 🏛️ `2026-09-29` · `arXiv:2609.36670` · _Tsinghua University · USTC_
  <br>现有 `Semantic ID`（SID）学习依赖向量量化中的 Top-1 硬分配，导致梯度高度集中于少数码字而使大量码字训练不足，启发式初始化或事后冲突消解又易破坏语义对齐。为此，论文提出端到端统一量化框架 `FineSID`，突破 Top-1 硬分配局限，以软性可微方式将梯度学习信号精细传播至全局码本的所有码字。该机制在严格保持语义一致性的同时促进全局均衡的码本优化，有效缓解 SID 冲突并稳定高维码本训练。多组公开基准实验证实，`FineSID` 对初始化配置鲁棒，显著提升了码本利用率与最终推荐精度。

- **[Beyond the Beam: Constructive Repair and Candidate Completion for Generative Recommendation](https://arxiv.org/abs/2609.33745)** — `📎 Adjacent` · 🏛️ `2026-09-27` · `arXiv:2609.33745` · _BIT · China Meteorological Administration · Tsinghua University (+1)_
  <br>商品目录扩展后，有效物品标识符易落出生成式推荐的束搜索范围。为此，论文提出 `Beyond the Beam`（BB）框架，先通过输出不变性证书刻画固定生成器下新旧标识符的修复可行域，并建立整数流模型求得最小替换修复映射后适配生成器。推理阶段融合生成似然与协同信号实现统一打分、候选补全及基于保留前缀边界的全局 Top-K 认证。穷举目录评估验证其可在全部可行情形下完成构造，在三类 Amazon 数据集上使 T5 基线 `Recall@10` 提升 15.5%–46.3%、`NDCG@10` 提升 15.2%–44.4%。

- **[Learning Better Reasoning for Generative Recommendation with Semantic IDs](https://arxiv.org/abs/2609.29973)** — `📎 Adjacent` · 🏛️ `2026-09-24` · `arXiv:2609.29973` · _Emory University · Microsoft · Cornell University_
  <br>在 `Semantic ID`（SID）生成前引入显式推理若不够准确或缺乏信息量，反而会误导后续物品生成并降低推荐效果。为此，论文提出三阶段演化框架 `Evo-Rec`：首先将 SID 与文本及行为上下文对齐；其次采样多条候选推理轨迹，筛选能提升真实物品预测的轨迹用于监督微调初始化。第三阶段结合目录约束生成与排序感知反馈，通过强化学习进一步优化推理策略。在三项 Amazon Review 基准上的实验表明，`Evo-Rec` 在所有指标上均稳定优于判别式、生成式及现有推理增强型推荐基线。

- **[LIGE-GR: A Smooth Leap from Ranking to Generative Recommendation in the LLM Era](https://arxiv.org/abs/2609.18148)** — `📎 Adjacent` · 🏛️ `2026-09-16` · `arXiv:2609.18148` · _Meta_
  <br>在高度定制化的成熟工业推荐系统中，直接推翻现有架构以引入 `LLM` 式的序列级生成与优化不仅技术风险高且组织改造成本巨大。为此，论文提出列表级生成与评估框架 `LIGE-GR`，将传统逐点排序系统平滑泛化为列表级生成系统，从而在不替换既有模型、价值函数与服务基础设施的前提下享受列表级优化收益。在 Instagram Reels 与 Facebook Video 短视频推荐上的部署验证表明，该框架仅以适度推理开销分别将用户停留时长提升了 1.14% 和 0.72%。

- **[Efficient Multimodal Generative Recommendation with Latent Narrative Reasoning](https://arxiv.org/abs/2609.16070)** — `📎 Adjacent` · 🏛️ `2026-09-13` · `arXiv:2609.16070` · _Tencent · Hong Kong Polytechnic University (PolyU)_
  <br>剧集类多模态生成式推荐需依据剧情演进而非单纯用户偏好预测后续内容，但现有方案面临冗余视觉上下文与显式推理生成开销过高的效率瓶颈。为此，论文提出联合压缩感知与推理的高效多模态生成式推荐框架 NarraLite。该框架先通过 Progressive Spectral Compression 蒸馏长视觉上下文并保留转折关键信息，再借助 Latent Narrative Reasoning 引入上下文路由的潜推理 token，将其对齐至未来续集语义以实现免自回归文本解码的隐式推理。在涵盖 UGC、PGC 与 OOD 设定的自建无用户短剧续集基准上，NarraLite 在准确率、叙事连贯性与鲁棒性上均优于现有方法并实现了更优的精度-效率权衡。

- **[P$^3$Rec: Distilling Prior--Posterior Preference Reasoning for LLM-based Recommendation](https://arxiv.org/abs/2609.13993)** — `📎 Adjacent` · 🏛️ `2026-09-12` · `arXiv:2609.13993` · _Chongqing University of Technology · Peking University (PKU) · Chongqing University_
  <br>现有基于 LLM 的知识增强推荐方法多从单一视角构建蒸馏知识：先验偏好虽稳定但缺乏当前决策指导，后验偏好能揭示细粒度意图却易过度依赖目标线索。论文提出联合提取并内化先验与后验偏好推理知识的框架 P³Rec。该框架先从用户侧提取目标无关的先验偏好与目标条件化的后验偏好，并结合物品语义及前置交互构造物品中心表征，再通过先验吸收与后验引导蒸馏逐步内化至行为表征，同时利用兴趣熵刻画历史兴趣离散度以自适应校准检索前的用户表征。在多个公开数据集上的广泛实验验证了 P³Rec 在保持高效推荐的同时提升了偏好推理的完整性与推荐效果。

- **[Preference-Drift-Aware Subsequence Learning and Hierarchical Context Fusion for Long-Sequence Generative Recommendation](https://arxiv.org/abs/2609.12556)** — `📎 Adjacent` · 🏛️ `2026-09-11` · `arXiv:2609.12556` · _Northeastern University · Tencent_
  <br>长序列生成式推荐中，高效全序列建模随长度增长开销剧增且易受噪声干扰，目标感知检索则易引入语义一致但偏好矛盾的噪声并导致上下文残缺，且两者均忽视偏好动态漂移与跨子序列依赖。论文提出融合偏好漂移感知子序列学习与分层上下文融合的长序列生成式推荐方法。该方法利用多维偏好漂移信息学习可微软子序列边界，通过带软分配权重的线性注意力聚合子序列表征以规避全序列注意力开销，再以交叉注意力捕获近期交互与相关子序列依赖，并经门控融合整合近长期偏好。广泛实验表明，该方法在推荐准确率与计算效率两方面均持续优于现有基线。

- **[Distill Globally, Adapt Locally: Reasoning Distillation and Product-Type Test-Time Training for Scalable Trade-Up Recommendation](https://arxiv.org/abs/2609.05363)** — `📎 Adjacent` · 🏛️ `2026-09-04` · `arXiv:2609.05363` · _Amazon_
  <br>升级推荐（trade-up recommendation）需识别兼顾购买意图与品质升级的替代商品，但直接将 LLM 应用于数亿级商品对在工程上难以承受。论文提出“全局蒸馏、局部适配”的两级框架，将 LLM 推理能力蒸馏至轻量非生成式学生模型并按品类调整决策边界。第一级由检索增强的少样本 LLM 教师生成结构化标签与自然语言依据，通过对齐与对比目标监督仅依赖预计算 768 维商品嵌入的 15.5M 参数分类器；第二级采用品类测试时训练（PT-TTT），利用少样本示例在冻结学生模型上微调轻量品类适配器。评测显示 PT-TTT 将 AUC 从 0.924 提升至 0.941（仅标签学生为 0.912），在 10 万商品对代理目录上较直接调用 LLM 提速约 5,000 倍且成本降低约 10,000 倍。

- **[Latent-Aligned Reasoning for Multimodal Recommendation](https://arxiv.org/abs/2609.04645)** — `📎 Adjacent` · 🏛️ `2026-09-04` · `arXiv:2609.04645` · _Xiaohongshu · Nanjing University_
  <br>多模态视觉语言模型（VLM）应用于推荐任务时，视觉与文本信号会在多步推理传播中逐渐衰减，即发生跨模态稀释现象。为解决该问题，论文提出在单个 VLM 内融合互补对齐机制的两阶段潜推理框架 LARK。第一阶段将可学习潜 token 交错嵌入多步 CoT 推理并与冻结视觉编码器显式对齐，充当保留感知细节的视觉检查点；第二阶段通过桥接 MLP 投影潜表征开展物品对比学习，并将中间特征对齐至第一阶段 CoT 隐状态以锚定推理语义。在三个公开基准及一个工业数据集上的实验表明，LARK 在多种推荐架构上均取得最优性能，消融实验也证实了各组件的有效性。

- **[HypRQ-VAE: Hyperbolic Item Indexing for Long-Tail-Aware Generative Recommender Systems](https://arxiv.org/abs/2609.03369)** — `📎 Adjacent` · 🏛️ `2026-09-03` · `arXiv:2609.03369` · _Virginia Tech · Amazon · Meta (+2)_
  <br>现有基于 LLM 的生成式推荐常在欧氏空间学习离散物品索引词表，难以契合真实商品目录的幂律长尾分布，导致尾物品表征失真与推荐幻觉。论文提出首个在双曲空间学习物品索引的框架 HypRQ-VAE。该方法利用双曲几何体积随半径指数扩张的特性自然适配用户-物品交互的幂律层级结构，在编码丰富文本语义的同时高保真保留稀疏长尾物品的表征精度。在三个基准数据集上的实验表明，HypRQ-VAE 显著提升了整体及长尾物品的推荐效果，验证了双曲空间对物品层级与稀疏性建模的优越容量。

- **[HF-SID: High-Fidelity Semantic IDs for Generative Retrieval in Location-Based Services](https://arxiv.org/abs/2608.30479)** — `📎 Adjacent` · 🏛️ `2026-08-31` · `arXiv:2608.30479` · _Alibaba Group · USTC · Tsinghua University_
  <br>基于位置的服务（LBS）生成式检索依赖 Semantic ID（SID）表达 POI，但现有方法因连续坐标编码不连续、动态数值尺度差异大及短文本缺失层级归属，导致细粒度地理与结构信息在编码阶段即不可逆丢失。为此，论文提出在离散量化前恢复表征层高保真度的 HF-SID 框架，将坐标转为连续三维笛卡尔形式并将各数值作为整体单元编码，经 Geo-CPT、Num-CPT 与类型感知嵌入融入 LLM。同时，该方法仅在最后一层残差施加结构对比学习以区分同址不同细粒度的 POI，并在不延长 SID 长度与不增加解码开销的前提下使用 3-token 的 SID 完成高保真检索。

- **[Controllable Generative Recommendation via Guided Token Refinement](https://arxiv.org/abs/2610.28642)** — `📎 Adjacent` · 🏛️ `2026-08-27` · `arXiv:2610.28642` · _University of Liverpool · Xi’an Jiaotong-Liverpool University · Hong Kong Polytechnic University (PolyU)_
  <br>真实推荐系统需实时调控准确率与多样性等目标，但现有基于 Semantic ID 的自回归模型严格从左至右解码，早期决策锁死导致难以全局规划，直接干预又易破坏语义结构并生成无效物品。为此，论文提出转向并行迭代精炼的可控生成式推荐框架 ReGen。ReGen 将生成重构为掩码填充任务以同步预测全部 token，从而免重训练直接向高层语义 token 注入控制信号；同时引入拓扑约束树，在束搜索推理中迭代修正低置信度预测并严格约束合法码本路径。实验表明，ReGen 在适度引导下取得了更优的准确率-多样性权衡，并保持了极高的生成 Semantic ID 有效性。

- **[PRQ-KMeans: Projection Residual Quantization for Semantic ID Tokenization](https://arxiv.org/abs/2608.24207)** — `📎 Adjacent` · 🏛️ `2026-08-25` · `arXiv:2608.24207` · _Kuaishou_
  <br>现有用于 Semantic ID（SID）分词的残差量化存在三类局限：全局共有成分挤占首层容量、硬分配忽略邻近码字渐变相似度，以及全码字相减会在残差中残留选定码字方向的变化。为此，论文在无输入重构约束的后处理设定下提出了投影残差量化分词器 PRQ-KMeans。该方法首先剔除全局均值成分，在更新质心时采用 Top-k 相似度加权细化，并以仅去除各表征在选定质心方向分量的投影残差替代全码字相减。在大型工业搜索数据集与四个公开推荐基准上的实验显示，PRQ-KMeans 取得了整体最佳性能，在工业数据集上 HitRate 与 MRR 分别最高提升 7.4% 和 11.8%。

- **[TAGR: Temporally Adaptive Generative Recommendation for Industrial Live-Streaming Advertising](https://arxiv.org/abs/2608.24034)** — `📎 Adjacent` · 🏛️ `2026-08-25` · `arXiv:2608.24034` · _Kuaishou · Tsinghua University_
  <br>直播广告内容、商品与用户反馈变化极快，静态领域生成式推荐面临静态 SID 滞后、单尺度行为忽略意图漂移及策略对齐冲突等三重失效。论文提出面向工业直播广告的三层时间自适应生成式推荐框架 TAGR。该框架在 token 层引入 Live Semantic-Collaborative ID（LSID）周期刷新活跃直播间表征；在意图层通过 Intent-Aware Generation（IAG）按多时间粒度建模进房序列并结合事后意图与商业价值加权训练；在对齐层提出 Intermittent On-Policy Preference Optimization（IOPO），交替执行在线采样偏好更新与有监督 NTP 维护。在大型电商直播广告平台部署后，TAGR 将进房率与购物车点击率分别提升 8.5% 和 7.4%，并带来 16.1% 的收入增长。

- **[Adaptive Item-based Collaborative Structures via Noise Rescheduling in Diffusion for Generative Recommendation](https://arxiv.org/abs/2608.23400)** — `📎 Adjacent` · 🏛️ `2026-08-24` · `arXiv:2608.23400` · _Tongji University · Huawei · Fudan University_
  <br>离散扩散模型（DDMs）在生成式推荐中多聚焦于语义与用户序列模式，存在物品表征缺乏协同过滤先验与均匀噪声调度无视 token 间结构依赖两大不足。为此，论文提出将物品协同结构编码进离散扩散过程的统一框架 ANR-DiffRec。该框架首先显式引入物品共现矩阵指导 Semantic ID 生成以注入协同先验，随后设计基于物品的自适应噪声重调度机制，依据局部上下文可恢复性与行为感知的物品依赖动态调整去噪权重，联合建模物品内结构与物品间协同信号。在多个基准数据集上的广泛实验证明，ANR-DiffRec 的推荐性能持续优于现有最优生成式推荐模型。

- **[The Disconnect Between Better Descriptive Reasoning Trace Quality and Recommendation Effectiveness](https://arxiv.org/abs/2608.23154)** — `📎 Adjacent` · 🏛️ `2026-08-24` · `arXiv:2608.23154` · _Spotify_
  <br>近期研究常为 Semantic ID（SID）预测附加显式自然语言推理链，但 SID 本身非自然语言，需高昂对齐成本方能供 LLM 推理，且推理质量与推荐效果的真实关联尚不明晰。论文以 Qwen3-1.7B 为共享基座，在三个 Amazon 商品域上开展了物品表征（标题 vs. SID）与语义对齐程度（最小 vs. 充分）的 2×2 析因受控实验。结果表明，在标准 SFT 与 RL 训练下引入显式描述性推理轨迹反而降低离线推荐效果；尽管标题与充分 SID 对齐提升了轨迹可解释性，却未直接转化为推荐增益，仅更丰富奖励信号可部分挽回性能。研究揭示在现有训练目标与评测范式下，单纯提高描述性推理质量并不足以稳定提升离线推荐效能。

- **[From a Static Multi-Level Small Semantic Codebook to a Dynamic Single-Level Large Semantic Codebook for Generative Recommendation](https://arxiv.org/abs/2608.21012)** — `📎 Adjacent` · 🏛️ `2026-08-21` · `arXiv:2608.21012` · _Kuaishou_
  <br>传统生成式推荐采用静态多层残差量化小码本，不仅自回归解码成本高、分层空间利用率稀疏，且静态码本难以及时适配新物品涌入与曝光分布偏移。论文提出将多层残差语义码替换为单层大语义码本并保留独立协同消歧 token 的两级 SID 方案，以及曝光感知的动态码本更新机制。动态更新机制融合时间权重衰减、指数移动平均中心更新及 SID 变更的曝光加权惩罚，同时作者还构建了涵盖表征质量、碰撞率与时间稳定性的离线评测体系。实验显示两级 SID 在 OneRec-V1/V2 上显著提升 Recall@10（5.0%–8.8%）与 NDCG@10（3.8%–8.5%），解码 FLOPs 降低约 48%、单卡 QPS 提升最高 47.0%，五天线上 A/B 测试使核心消费指标提升 0.792%。

- **[EchoRec: Multi-Item Prediction-Empowered Generative Recommendation via Cycle-Consistent Preference Alignment](https://arxiv.org/abs/2608.14011)** — `📎 Adjacent` · 🏛️ `2026-08-14` · `arXiv:2608.14011` · _National University of Singapore (NUS) · BUPT · Tencent (+1)_
  <br>多 token 预测（MTP）在生成式推荐中多仅被用于加速推理，而其作为密集监督信号的潜力因未来行为随意图演变而呈有序衰减、难以直接对齐而未获充分发掘。论文提出 EchoRec，通过跨多时间步的循环一致性整体偏好对齐赋能 MTP 生成式推荐。该框架由 Horizon-aware Preference Generation（顺序链接轻量辅助分支建模演化偏好）与 Verifiable Holistic-Preference Alignment（聚合多步偏好并通过可逆循环一致性投影消除秩坍缩等伪对齐）协同构成，且辅助结构在推理阶段完全丢弃以实现零额外线上开销。在四个数据集上的实验证实了 EchoRec 的卓越推荐性能及其自然习得的多物品生成能力。

- **[Towards Efficient Reasoning in LLM-Based Recommender Systems via Model Merging](https://arxiv.org/abs/2608.10447)** — `📎 Adjacent` · 🏛️ `2026-08-11` · `arXiv:2608.10447` · _University of Queensland (UQ) · Griffith University_
  <br>基于 LLM 的慢思考推荐模型通过逐步推理提升了精度，但冗长的推理轨迹带来了高昂推理开销，而现有基于训练或推理时的压缩方法代价高昂或脆弱难扩。论文提出首个用于 LLM 推荐推理压缩的免训练模型融合框架，在共享参数空间融合慢思考与快思考模型。不同于统一加权策略，该方法在单个注意力头粒度进行细粒度融合，依据各注意力头对关键推理证据的贡献及参数变化敏感度分配专属融合系数，从而将快思考的简洁性选择性注入慢思考模型。在三个基准数据集上的实验显示，该方法在保持甚至优于现有融合基线推荐精度的同时，将推理长度最高缩减了 24.3%。

- **[Adaptive Semantic Capacity Allocation for Parallel Generative Recommendation](https://arxiv.org/abs/2608.09685)** — `📎 Adjacent` · 🏛️ `2026-08-10` · `arXiv:2608.09685` · _Chinese Academy of Sciences (CAS)_
  <br>并行生成式推荐虽借由同步预测全部 Semantic ID token 突破了自回归束搜索的长度限制，但现有方法仍采用人工预定义的同构 ID 结构，固定了槽位数与码本大小，导致不同语义子空间出现容量冗余与错配。为此，论文提出面向并行生成式推荐的轻量自适应语义目标构建框架 InforID。该框架在固定总容量预算下动态分配各候选语义槽位的容量，从而联合自动确定有效的 ID 长度以及各槽位专属的码本规模。实验表明，InforID 在保持单步并行预测效率的前提下，于同等容量预算内取得了更高的推荐准确率。

- **[PushDualGen: Enabling LLMs to Generate Semantic IDs with Interpretable Copy for Industrial Push Recommendation](https://arxiv.org/abs/2608.07989)** — `📎 Adjacent` · 🏛️ `2026-08-08` · `arXiv:2608.07989` · _Kuaishou_
  <br>端到端生成式推荐虽已赋能快手海量用户的个性化推送，但其黑盒特性使推荐逻辑难以溯源，而像 OneRec-Thinking 这类先生成 CoT 再生成 SID 的方案又显著增加了推理耗时。为兼顾工业级推理效率与可解释性，论文提出轻量级生成器 PushDualGen。该模型先直接生成 Semantic ID（SID）以保证主推荐流程高效执行，随后再额外生成可跳过的推荐文案作为事后解释，避免了推理前置对在线延时的拖累。目前 PushDualGen 已部署于快手推送系统，线上 A/B 测试显示视频有效播放率相对提升 8.50%、用户负反馈率相对下降 37.70%，并长期提升了长尾视频曝光。

- **[SmartGR: Hierarchy and Beam-Aware Knowledge Distillation for Generative Recommendation](https://arxiv.org/abs/2608.02048)** — `📎 Adjacent` · 🏛️ `2026-08-03` · `arXiv:2608.02048` · _Zhejiang University (ZJU) · Ant Group_
  <br>扩增生成式推荐（GR）模型参数虽可提升效果，却显著推高推理耗时，而现有知识蒸馏方案忽略了 GR 特有的两大挑战：跨 Semantic ID（SID）层级的蒸馏难度失衡，以及束搜索中的错误前缀剪枝。为此，论文提出面向生成式推荐的蒸馏框架 SmartGR，将大型教师模型的能力迁移至轻量学生模型。该框架结合 Hierarchy-Aware SID Distillation 分层传递教师在不同 SID 语义层级的建模能力，并利用 Beam-Aware Ranking Distillation 在束搜索过程中蒸馏教师的排序偏好。在四个基准数据集上的实验表明，SmartGR 在平均实现 2.39 倍推理加速的同时将推荐性能提升了 8.6%。

- **[Unpaired Modality-Agnostic Generative Recommendation](https://arxiv.org/abs/2608.02477)** — `📎 Adjacent` · 🏛️ `2026-08-03` · `arXiv:2608.02477` · _Beihang University · Meituan_
  <br>现有多模态生成式推荐通常要求物品具备成对完整模态观测，将词表量化局限于模态交集，且直接引入单模态数据易因微小表征偏移跨越量化边界而破坏索引一致性。为此，论文提出无配对模态无关生成式推荐框架 UnpairGR，支持从成对、纯图像及纯文本观测中学习统一 Semantic ID 空间。UnpairGR 将模态专属处理限制于轻量输入投影层，跨观测条件共享后续 Transformer 与残差码本，利用成对观测构建可靠性引导的跨模态共识并由单模态观测直接微调同一表征与码本，随后固定分词器训练单一自回归推荐器且无需特征补全。在三个基准数据集上的实验表明，UnpairGR 在全模态与模态缺失场景下均稳定提升了推荐表现。

- **[From Understanding to Action: Feedback-Grounded Policy Discovery for Generative Recommendation](https://arxiv.org/abs/2607.27789)** — `📎 Adjacent` · 🏛️ `2026-07-30` · `arXiv:2607.27789` · _Huazhong Agricultural University · Fudan University · Kuaishou (+1)_
  <br>基于 Semantic ID 的生成式推荐偏重局部共现转移，引入 LLM 虽可理解多源交互需求，但未经结果反馈校准的语言合理推理未必转化为有效的推荐决策，形成“理解-行动鸿沟”。为此，论文提出反馈接地的智能体框架，区分用户当前需求（意图知识）与推荐方向及拒绝边界（策略知识）。该框架先诱导任务意图，再依据相对纯意图基线的增量效用挖掘候选推荐策略并用结果反馈迭代精炼；随后通过双空间关系蒸馏将意图与策略知识压缩至轻量 Semantic ID 生成器的两个潜 token 中，实现线上免 LLM 推理。公开基准实验与大规模线上 A/B 测试表明该方法表现优异，线上收入与 ADVV 分别提升 4.506% 与 4.621%。

- **[Hierarchical Latent Reasoning for LLM-based Recommendation](https://arxiv.org/abs/2607.27760)** — `📎 Adjacent` · 🏛️ `2026-07-30` · `arXiv:2607.27760` · _Xiaohongshu · Xi’an Jiaotong-Liverpool University · Peking University (PKU) (+1)_
  <br>在LLM推荐中，显式自然语言推理开销高昂，而现有潜在推理（latent reasoning）方法缺乏对各层状态在偏好演化中所起作用的刻画。为此，论文提出带层感知强化优化的层次化潜在推理框架HiLaR，构建时间引导的层次化用户偏好表征并与LLM多层潜在状态对齐，实现从宏观偏好到细粒度当前意图的推理。HiLaR结合最终推荐反馈与基于状态边际目标似然增益的层感知过程奖励优化轨迹，在四个Amazon基准上整体优于强力基线，消融实验亦验证了各模块贡献。

- **[Interpretable Representation via LLM-Driven Generative Disentanglement for Local-Life Service Recommendation](https://arxiv.org/abs/2607.27944)** — `📎 Adjacent` · 🏛️ `2026-07-30` · `arXiv:2607.27944` · _Kuaishou_
  <br>本地生活服务推荐的现有Semantic ID（SID）多先单一表征后量化，易导致地理、品牌与类目等异构属性语义纠缠，引发严重ID碰撞且缺乏可解释性。为此，论文提出基于LLM生成式解耦的LGRID框架，构建“编码—解耦—对齐—量化”流水线：先联合LLM编码保留跨属性依赖，再经结构化解耦模块路由至地理与语义槽位，并结合协同对齐与双流残差量化生成具显式属性对应的SID。在快手与Foursquare数据集上，LGRID最高实现5.44%相对AUC提升，粗粒度地理属性解码准确率超99%，全SID碰撞率由LGSID的97.0%降至39.9%。

- **[Restoring Collaborative Signals in Semantic-ID Generative Recommendation via Personalized Natural Language](https://arxiv.org/abs/2607.27682)** — `📎 Adjacent` · 🏛️ `2026-07-30` · `arXiv:2607.27682` · _JD.com · Mohamed bin Zayed University of Artificial Intelligence · Salesforce (+2)_
  <br>LLM生成式推荐在自回归生成离散Semantic ID（SID）时，因自然语言与SID嵌入空间未对齐且紧凑SID难以兼顾内容与协同信号，导致显式推理往往无益甚至有害。为此，研究提出一种由个性化自然语言引导的推理期框架，在不改动骨干模型或重训SID的前提下，在生成过程中注入层次化协同线索。该框架利用自然语言在协同模式与目标受众间建立可分析关联，从而在不依赖显式推理或重训的情况下于推理期将生成锚定于协同结构，持续提升推荐准确率。

- **[Multi-Decoder OneRec: Controllable Generative Retrieval for Multi-Objective Industrial Recommendation](https://arxiv.org/abs/2607.26500)** — `📎 Adjacent` · 🏛️ `2026-07-29` · `arXiv:2607.26500` · _Kuaishou_
  <br>工业推荐按目标分配多路召回配额易致建模与服务碎片化，而单解码器Semantic ID生成式召回则会耦合多目标策略并限制候选互补性。为此，Multi-Decoder OneRec在共享上下文与通用解码器上为各目标增设隔离的LoRA专家，训练采用曝光NTP、目标过滤NTP与KL正则策略优化并经梯度路由隔离更新，推理时以带配额约束的Beam Search降低路间重叠。在开源的Kwai26基准上，该框架在512预算下四项Recall@512提升1.69%–5.62%，线上A/B测试取得单设备使用时长+0.37%、7日留存+0.19%及新内容冷启动+2.09%的收益。

- **[WhisperRec: Latent Reasoning for Efficient Foundation Recommendation Models](https://arxiv.org/abs/2607.26621)** — `📎 Adjacent` · 🏛️ `2026-07-29` · `arXiv:2607.26621` · _Kuaishou_
  <br>基于LLM的基础推荐模型采用显式CoT会带来显著自回归推理延迟，且固定模板难以适配动态多样的用户兴趣。论文提出高效潜在推理框架WhisperRec，先通过多视图自适应CoT（MV-ACoT）按样本难度生成多样化教师监督，再经三阶段潜在推理对齐将CoT压缩进可学习潜在token，最后经课程式后训练激活“先潜在推理再作答”能力。在快手工业数据集与公开基准上，WhisperRec显著超越显式CoT与传统基线，相比显式CoT的Think与No-Think变体将SID@64分别提升17.44%和9.33%，在线推理吞吐提升超10倍。

- **[Grevo: A Unified Generative Recommendation Framework with Evolutionary Item Indexing](https://arxiv.org/abs/2607.25329)** — `📎 Adjacent` · 🏛️ `2026-07-28` · `arXiv:2607.25329` · _BUPT · University of Illinois Chicago_
  <br>传统生成式推荐中基于内容预训练并冻结的Semantic ID与行为预测目标存在错位，而联合训练分词器与推荐器易造成ID空间不稳定并引入额外模型与交替优化难题。对此，论文提出演化物品索引框架Grevo，将SID分配视为随行为反馈演化的离散变量：通过单台多任务推荐器统一行为SID生成与语义SID锚定吸收分词器角色，并以后验评估器对高风险ID进行受预算重分配，实现无辅助模型与对齐损失的稳定索引搜索。在多个真实数据集上的广泛实验表明，Grevo一致优于现有SOTA生成式推荐方法。

- **[Reward Guided Decoding for Generative Recommendation](https://arxiv.org/abs/2607.25344)** — `📎 Adjacent` · 🏛️ `2026-07-28` · `arXiv:2607.25344` · _Chinese Academy of Sciences (CAS) · Kuaishou · Peking University (PKU)_
  <br>Semantic ID自回归生成在解码时往往由生成似然主导，使高商业价值但生成概率偏低的候选在Beam Search早期被剪枝，而重排干预过晚、重训又难以响应业务变化。为此，论文提出可控解码框架RGD（Reward Guided Decoding），将价值引导解码建模为KL正则化奖励最大化问题并推导闭式解码分布。RGD以基础生成器为参考策略、奖励模型为测试期控制器，在每步解码注入奖励重塑搜索轨迹，无需重训即可对齐个性化与商业价值，且已部署于快手平台并在真实推荐场景取得持续提升。

- **[TopoGR: Revealing and Preserving Latent Structure of Semantic ID in Generative Recommendation](https://arxiv.org/abs/2607.25216)** — `📎 Adjacent` · 🏛️ `2026-07-28` · `arXiv:2607.25216` · _Xidian University · Alibaba Group · USTC_
  <br>现有生成式推荐将Semantic ID视作彼此独立的离散类别符号，忽视了分词器学到的语义邻域结构，导致难以识别SID无精确重叠的语义相似物品。论文提出基于比特可分解二值SID（Binary SID）的拓扑保持框架TopoGR，在确定性映射至标准整数SID的同时显式暴露Hamming几何结构。TopoGR在输入层保留Hamming邻近特征、在监督层施加Hamming软目标并在推理时进行Hamming一致重排，四个基准数据集实验证实其能捕捉超越精确匹配的物品关联并一致优于现有SOTA基线。

- **[VaLiDRec: Variable-Length LLM-Aligned Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2607.25209)** — `📎 Adjacent` · 🏛️ `2026-07-28` · `arXiv:2607.25209` · _University of Queensland (UQ) · Chinese Academy of Sciences (CAS) · Griffith University_
  <br>生成式推荐常用的定长聚类量化Semantic ID易过度压缩物品语义、与预训练LLM词表失配，且依赖高开销的自回归解码。为此，论文提出可变长LLM对齐SID框架VaLiDRec，通过token重要性估计、语义质量剪枝与碰撞感知精炼，直接从LLM原生词表中挑选信息token构建长度自适应SID。同时，VaLiDRec结合图感知软提示将推荐重构为token集合预测与token级打分，彻底消除自回归与Beam Search，在四个真实数据集上全面优于强力基线，兼具优异零样本冷启动性能与较LC-Rec 87.49倍的推理加速。

- **[CogRec: Structure-Cognitive Fast-and-Slow Reasoning for Generative Recommendation](https://arxiv.org/abs/2607.24402)** — `📎 Adjacent` · 🏛️ `2026-07-27` · `arXiv:2607.24402` · _Chinese Academy of Sciences (CAS) · Beijing Normal University_
  <br>现有生成式推荐多将Semantic ID仅视作待记忆的目标序列，未充分利用其层次与关系结构支撑中间推理。论文提出结构认知快慢推理框架CogRec，在垂直SID层级上扩充层内语义图，引入基于Match、LateralJump与Explore操作逐层执行的SID Routing来诠释快速定位与慢速导航，并通过多阶段有监督流程从共享检查点对齐新SID token及训练自然语言与SID Routing分支。在三个Amazon Reviews 2014子集上的实验显示了数据集依赖性：SID Routing在Beauty与Sports上超越直接生成模型，但在Toys上指标有所下降。

- **[LaRec: Unleashing LLM-based Latent Reasoning for Generative Recommendation](https://arxiv.org/abs/2607.24617)** — `📎 Adjacent` · 🏛️ `2026-07-27` · `arXiv:2607.24617` · _Chinese Academy of Sciences (CAS) · Xiaohongshu_
  <br>基于LLM的潜在推理虽避免了显式CoT的冗长延迟，但仍受限于仅靠最终标签提供的稀疏监督以及确定性单路径难以探索多元兴趣的两大瓶颈。为此，论文提出高效生成式推荐框架LaRec：在潜在预训练阶段通过步级对齐与过程方向对齐为隐空间推理提供细粒度监督；在个性化RL微调阶段基于用户历史兴趣构建高斯混合分布，随机采样不同起点以引导LLM遍历多样化推理路径。在多个数据集上的实验表明，LaRec在保持相当推理效率的同时显著优于现有对比基线。

- **[OxygenREC-v2: Internalizing Discrimination into Generative Recommendation](https://arxiv.org/abs/2607.24255)** — `📎 Adjacent` · 🏛️ `2026-07-27` · `arXiv:2607.24255` · _JD.com_
  <br>生成式推荐在融合点击、加购与下单等行为信号时，现有方法或需权衡生成与判别双目标，或因使用独立排序器作RL奖励而引发分布外打分与奖励失配。为此，京东提出将判别能力内化至生成式推荐的OxygenREC-v2（IDGR），在单一骨干上于预训练阶段以行为指令条件化生成，并于后训练阶段将未来交互行为作为特权知识嵌入熵感知轨迹优化自蒸馏框架，实现无奖励模型的策略优化。该模型以3B参数（1B激活）MoE架构部署于京东电商平台，线上A/B测试较OxygenREC-v1提升UCTCVR 1.6%–4.4%、GMV 2.8%–6.8%。

- **[Understanding Semantic IDs: From Item Representation to Item Selection in Generative Recommendation](https://arxiv.org/abs/2607.24995)** — `📎 Adjacent` · 🏛️ `2026-07-27` · `arXiv:2607.24995` · _UIUC_
  <br>现有生成式推荐让同一段Semantic ID同时承担组织、标识与逐步剪枝三重角色，但SID构建对表征与生成选择的影响尚未明确。跨三个Amazon领域与八种SID构建的实证表明，SID仅恢复编码器32.2%的十近邻，替代描述虽在99.57%情形首中目标却会改变38.4%的精确SID，且TIGER在最终token过滤前仅保留29.9%的可行目标。据此，论文提出免训练与参数的推理期方法Item-Supported Decoding（ISD），利用用户特定物品排序在剪枝前支撑SID前缀并对结果重排，在所有评估场景下将NDCG@10相对提升最高31.2%。

- **[Escaping the Euclidean Void: Manifold-Informed Flow Matching for Sequential Recommendation](https://arxiv.org/abs/2607.23762)** — `📎 Adjacent` · 🏛️ `2026-07-26` · `arXiv:2607.23762` · _Jilin University · City University of Hong Kong (CityU)_
  <br>基于Flow Matching的连续生成式序列推荐虽可通过直线概率路径加速生成，但因离散物品目录稀疏，欧氏直线路径常穿越缺乏有效语义支撑的“欧氏虚空”。为此，论文提出流形感知修正框架MIRAGE，在保持直线概率路径不变下，以物品共现图作为语义流形代理，训练时将插值路径状态对齐局部锚点以重塑嵌入几何结构。由于共现图仅用于训练，MIRAGE在推理期可实现高效的一步生成，四个真实数据集实验表明其持续超越SOTA基线并显著提升了稀疏目标的推荐精度。

- **[Can Generative Recommendation Reach Cold Items? A Temporal Perspective on Semantic-ID Generation](https://arxiv.org/abs/2607.21101)** — `📎 Adjacent` · 🏛️ `2026-07-23` · `arXiv:2607.21101` · _Renmin University of China (RUC) · Alibaba Group_
  <br>基于Semantic ID的生成式推荐虽支持封闭词表内的token重组，但在新物品携带未见原子token或弱支撑SID路径加入目录时，其时间维度上的开放冷启动可达性尚不明确。论文构建绝对时间评测协议区分已见与未见目标，结合命中分析、冷启动分类与Oracle前缀探测在token粒度诊断SID模型，并将SID生成解释为层次化语义分桶。实验表明当前模型虽能触达由已见token及前缀支撑的未来物品，但难以触及未见原子token与无支撑路径，揭示了SID生成的组合性而非完全开放性，并指出了独立SID空间与打分接口等改进方向。

- **[Diffusion Language Model for Recommendation](https://arxiv.org/abs/2607.21519)** — `📎 Adjacent` · 🏛️ `2026-07-23` · `arXiv:2607.21519` · _Hong Kong Polytechnic University (PolyU) · Tencent_
  <br>现有LLM生成式推荐多依赖自回归范式，不仅过分强调顺序而忽视物品间结构依赖，且单向前缀约束限制了双向上下文并导致早期解码错误无法修正。受扩散语言模型启发，论文提出离散扩散推荐模型DLMRec，先利用协同感知随机分词器将多跳协同信号编码为适配扩散的离散token。随后，DLMRec通过课程驱动训练以渐进式物品级与token级学习对齐去噪与偏好恢复，并引入稳定性感知投票机制聚合多轮迭代预测以提升生成一致性与鲁棒性。

- **[Not Only NTP: Extending Training Signal Coverage for Generative Recommendation](https://arxiv.org/abs/2607.12277)** — `📎 Adjacent` · 🏛️ `2026-07-14` · `arXiv:2607.12277` · _Meituan_
  <br>生成式推荐中的Next-Token Prediction（NTP）存在忽视长程行为结构的“时间局部性”，以及多域序列中目标仅受紧邻前序隐藏态梯度更新的“空间局部性”。对此，论文提出零推理开销的NONTP框架：时间对比学习（TCL）利用EMA教师网络与InfoNCE将隐藏态对齐K步未来轨迹；跨域学习（TDL）在不增参数下池化跨域隐藏态并经共享预测头反传。在美团四域全排上NONTP的HR@10较NTP与MBGR提升34.3%与18.3%，在Amazon基准亦获增益，且线上A/B测试取得CTR +1.8%和GMV +2.1%的显著提升。

- **[UniSGR: Unified Framework for Semantic ID Generation and Ranking](https://arxiv.org/abs/2607.04068)** — `📎 Adjacent` · 🏛️ `2026-07-05` · `arXiv:2607.04068` · _Alibaba Group_
  <br>针对传统多阶段级联架构的目标割裂以及现有生成式召回难以胜任细粒度多目标排序的问题，论文提出Semantic ID生成与排序统一框架UniSGR。UniSGR采用“多场景预训练+场景对齐”两阶段训练，在对齐阶段联合优化价值感知并行多token预测（VA-PMTP）与统一多目标排序模块，并引入受漏斗感知对比学习引导的任务感知token（TAT）以耦合生成与排序；同时设计带重组KV cache的语义树注意力（STARK）消除常规Beam Search效率瓶颈。在大型电商平台上的广泛离线实验验证了UniSGR的有效性与可扩展性。

- **[Memorization in LLM-Based Generative Recommendation: Observations, Implications, and Improved Training](https://arxiv.org/abs/2606.17276)** — `📎 Adjacent` · 🏛️ `2026-06-15` · `arXiv:2606.17276` · _KAIST · Sungkyunkwan University · Snap_
  <br>针对LLM生成式推荐常忽略自身强记忆倾向的问题，研究发现微调LLM高度依赖“一跳记忆”（直接推荐训练集中出现过的直接后继物品），其相对非LLM基线的大部分增益均源于此类样本。为促使LLM超越一跳转移并学习更丰富的物品关系，论文提出IIRG训练策略，显式引导模型同时捕捉来自用户序列多跳共现的协同关系以及主题相似物品间的语义关系。实验表明，IIRG显著优于仅采用标准下一物品预测训练的LLM，在测试目标未被训练期一跳转移覆盖的用户群上增益尤为突出。

- **[HoloRec: Holistic Encoding and Interleaved Reasoning for Generative Recommendation](https://arxiv.org/abs/2606.15331)** — `📎 Adjacent` · 🏛️ `2026-06-13` · `arXiv:2606.15331` · _Chinese Academy of Sciences (CAS) · Beijing Normal University · JD.com_
  <br>现有生成式推荐普遍存在语义表征扁平化、缺乏支持多步推理的层次结构，且外部构建的CoT既需高昂标注又与生成目标脱节。为此，论文提出内生思维链推荐机制HoloRec，通过整体重构损失优化的多粒度嵌套残差量化构建层次化语义编码矩阵，统一表征、推理与生成。HoloRec兼具轻量对齐的快速非思考模式与无需外部数据、在生成时动态交错产生CoT步骤的思考模式，在多组公开数据集上一致优于基线（稀疏场景尤甚），且思考模式以适度开销换取了更高精度。

- **[ChronoID: Infusing Explicit Temporal Signals into Semantic IDs for Generative Recommendation](https://arxiv.org/abs/2606.14260)** — `📎 Adjacent` · 🏛️ `2026-06-12` · `arXiv:2606.14260` · _University of Rochester · Meta · Mohamed bin Zayed University of Artificial Intelligence_
  <br>现有生成式推荐的Semantic ID学习完全时间无关，仅靠会话划分或序列顺序隐式利用时间，导致不同时间上下文下的交互被映射为同一语义表征，违背意图与语义随时间演化的规律。为此，论文系统刻画了显式时间信号融入SID的三维正交设计空间，并提出时间感知Semantic ID学习统一框架ChronoID。结合新构建的时间显式生成式推荐基准，ChronoID系统解答了有效时间注入方式、架构设计准则及性能增益来源等核心问题。

- **[SSRLive: Live Streaming Recommendation with Dynamic Semantic ID](https://arxiv.org/abs/2606.06970)** — `📎 Adjacent` · 🏛️ `2026-06-05` · `arXiv:2606.06970` · _Alibaba Group_
  <br>直接将生成式推荐应用于直播场景面临静态Semantic ID无法及时反映实时变化直播间内容，以及传统生成流水线未融入点赞、下单等用户—主播互动信号的挑战。为此，论文提出融合生成与判别模块的统一架构SSRLive：生成模块采用编码器—解码器结合多模态信息同步生成静态与动态SID实时刻画直播间；判别模块则整合SID、用户特征与用户—主播互动数据进行多任务预测。SSRLive已全量部署服务数亿活跃用户，线上A/B测试录得观看时长+3.38%、GMV+0.72%、关注增长+3.12%及互动量+2.92%的显著收益。

- **[OneReason Technical Report](https://arxiv.org/abs/2606.06260)** — `📎 Adjacent` · 🏛️ `2026-06-04` · `arXiv:2606.06260`
  <br>OneRec系列生成式推荐虽已广泛部署，但仅靠itemic token难构有效CoT，前期探索（OneRec-Think、OpenOneRec）亦发现其思考模式未能优于非思考模式。借鉴多模态CoT鲁棒性研究，报告指出推荐有效推理依赖“感知”（将itemic token锚定于底层语言语义）与“认知”（将用户行为序列重组为连贯潜在兴趣点）两大基础。基于此，作者提出OneReason，通过预训练强itemic token感知、SFT三层认知增强CoT格式以及RL“先专精后统一”训练配方来激活推荐思考能力。

- **[Learning What to Transfer: Reasoning-Guided Multimodal Representation Learning for Cross-Domain Recommendation](https://arxiv.org/abs/2606.04448)** — `📎 Adjacent` · 🏛️ `2026-06-03` · `arXiv:2606.04448` · _Kuaishou_
  <br>跨域推荐中观测到的跨域共现未必代表可迁移兴趣，对这类“可迁移性歧义”样本做统一对齐易污染共享表征并引发负迁移。为此，论文提出推理引导的跨域表征学习框架RGCD-Rep：先由冻结MLLM结合行为证据对候选物品对进行语义分析与可迁移性判别，经结构化语义知识蒸馏将监督注入轻量学生MLLM；随后通过权重共享学生编码器与可迁移—残差查询感知聚合分离共享与域特有因子，仅在可迁移空间对比对齐并离线产出表征。在公开与工业数据集及快手直播推荐线上A/B测试中，RGCD-Rep均带来显著指标提升。

- **[Time-aware Diffusion based on Preference Disentanglement for Generative Recommendation](https://arxiv.org/abs/2606.01670)** — `📎 Adjacent` · 🏛️ `2026-06-01` · `arXiv:2606.01670` · _Central South University · National Supercomputer Center in Tianjin · Renmin University of China (RUC) (+1)_
  <br>现有基于扩散模型的生成式推荐（GR）通常对所有交互物品施加统一的扩散过程，忽视了用户偏好随时间演化的非平稳分布特性。对此，作者提出基于偏好解耦的离散 Semantic ID（SID）扩散推荐框架 TDPM，将用户偏好拆分为长期稳定偏好与由焦点事件触发的短期行为趋势。进一步地，TDPM 将两类偏好融入时间感知扩散中，利用长期偏好控制全局噪声调度以保留稳定画像，同时借助短期偏好调节局部噪声调度以重构瞬时意图。在三个公开真实数据集上的实验结果表明，TDPM 的推荐性能显著优于现有 SOTA 基线方法。

- **[SynGR: Unleashing the Potential of Cross-Modal Synergy for Generative Recommendation](https://arxiv.org/abs/2605.18920)** — `📎 Adjacent` · 🏛️ `2026-05-18` · `arXiv:2605.18920` · _Beihang University_
  <br>现有引入多模态信号的生成式推荐（GR）方法多依赖对齐中心融合，未能充分挖掘单一模态无法独立推断的跨模态协同信息与涌现物品语义。为突破表层特征匹配的局限，作者提出协同生成式推荐框架 SynGR，在生成过程中显式鼓励模型利用跨模态依赖关系。通过约束模型对主导模态的过度依赖，SynGR 得以捕捉超越共享或单模态信号的深层物品固有语义并指导用户偏好建模。在三个基准数据集上的广泛实验证明，SynGR 在生成式推荐任务上取得了超越现有方法的优异性能。

- **[RAGR: Review-Augmented Generative Recommendation](https://arxiv.org/abs/2605.17267)** — `📎 Adjacent` · 🏛️ `2026-05-17` · `arXiv:2605.17267` · _City University of Hong Kong (CityU) · Dalian University of Technology · Huawei_
  <br>现有基于 Semantic ID 自回归解码的生成式推荐（GR）大多沿袭了仅建模物品序列的假设，忽略了能够揭示用户决策潜在动因的评论反馈。对此，作者提出评论增强生成式推荐框架 RAGR，不再将评论视为辅助边信息，而是通过 Review-Augmented User Sequence Modeling 将物品与评论 Semantic ID 按时间交错编排，让评论 token 直接参与自回归生成。为防止偏离推荐目标，RAGR 进一步设计了基于 DPO 的 Item-Centric Task Generation Alignment 策略，引导模型在预测位置优先生成物品 token。在三个真实数据集上的实验表明，RAGR 相比强力 GR 基线模型均取得了一致且显著的性能提升。

- **[Asymmetric Generative Recommendation via Kronecker Residual Bridge and Multi-Faceted Hierarchical Quantization](https://arxiv.org/abs/2605.14512)** — `📎 Adjacent` · 🏛️ `2026-05-14` · `arXiv:2605.14512` · _Tsinghua University · Tencent_
  <br>现有生成式推荐对称地将离散 Semantic ID 同时用作输入与预测目标，引发了有损量化削弱细粒度语义的输入瓶颈，以及离散目标不精确限制监督质量的输出瓶颈。为打破上述双阶段瓶颈，作者提出非对称连续-离散框架 AsymRec 以解耦输入与输出表征。该框架通过 Kronecker Residual Bridge (KRB) 将连续嵌入经残差与 Kronecker 投影映射至 Transformer 隐空间以保留低频物品语义，并借助 Multi-faceted Hierarchical Quantization (MHQ) 结合语义正则构建防坍缩的高容量离散目标。广泛实验表明，AsymRec 的性能持续超越现有 SOTA 生成式推荐模型，平均提升幅度达 18.7%。

- **[MLPs are Efficient Distilled Generative Recommenders](https://arxiv.org/abs/2605.12617)** — `📎 Adjacent` · 🏛️ `2026-05-12` · `arXiv:2605.12617` · _UC San Diego (UCSD) · Snap_
  <br>基于 Semantic ID（SID）的生成式推荐受限于束搜索自回归解码的高推理延迟，且作者发现首个 token 之后预测难度骤降，使繁重的解码器注意力计算存在结构冗余。对此，作者提出轻量级蒸馏框架 SID-MLP，仅通过单次操作捕获全局用户上下文，并将自回归教师模型蒸馏为位置特定的 MLP 预测头以消除密集注意力开销。论文还进一步推出 SID-MLP++，将蒸馏范围扩展至替代 Transformer 编码器以探索更高的延迟压缩空间。实验表明，SID-MLP 在保持与教师模型相当精度的同时实现了 8.74 倍推理加速，且可作为即插即用的加速器适配多种主干与分词器。

- **[TwiSTAR:Think Fast, Think Slow, Then Act,Generative Recommendation with Adaptive Reasoning](https://arxiv.org/abs/2605.11553)** — `📎 Adjacent` · 🏛️ `2026-05-12` · `arXiv:2605.11553` · _Tsinghua University_
  <br>现有基于 Semantic ID 的生成式推荐对所有用户历史采用统一的快推理或慢 CoT 推理策略，导致快模型难样本精度不足，而慢推理在简单样本上浪费算力并推高延迟。作者提出自适应推理框架 Think Fast, Think Slow, Then Act，为 LLM 配备快速 SID 检索器、轻量级候选排序器以及慢速推理模型三种互补工具。该方法将物品间协同常识转化为自然语言解释注入慢模型，并通过监督热身与智能体 RL 训练规划器以动态决策工具调用。在三个数据集上的实验显示，该方法在超越强力基线并取得一致精度增益的同时，相比统一慢推理显著降低了推理延迟。

- **[LASAR: Latent Adaptive Semantic Aligned Reasoning for Generative Recommendation](https://arxiv.org/abs/2605.10207)** — `📎 Adjacent` · 🏛️ `2026-05-11` · `arXiv:2605.10207` · _Beihang University · Baidu_
  <br>将隐式推理引入生成式推荐面临三大挑战：无先验语义的 Semantic ID（SID）与连续隐式推理存在鸿沟、缺乏推理链监督易引发表征漂移，以及全局固定推理深度次优。对此，作者提出基于先 SFT 后 RL 的框架 LASAR，通过两阶段训练先对齐 SID 语义再引入隐式推理，并借助文本 CoT 隐状态锚点的逐步双向 KL 散度约束抑制表征漂移。在基于 GRPO 的 RL 阶段，LASAR 改用终端 KL 对齐适配变长推理，并利用 REINFORCE 优化策略头动态分配每样本推理步数。在三个真实数据集上的实验表明，LASAR 取得了最优综合推荐性能，推理步数减半的同时速度比显式 CoT 生成快约 20 倍。

- **[Expressiveness Limits of Autoregressive Semantic ID Generation in Generative Recommendation](https://arxiv.org/abs/2605.06331)** — `📎 Adjacent` · 🏛️ `2026-05-07` · `arXiv:2605.06331` · _UC San Diego (UCSD) · Snap_
  <br>生成式推荐（GR）通过自回归生成 Semantic ID 隐式遍历一棵解码树，作者发现树上相近物品易获得相近预测概率，理论证明这种结构耦合甚至会限制模型表达传统协同过滤的简单模式。为缓解这一表达力受限问题，作者提出改进方案 Latte，通过在每个 Semantic ID 前注入一个潜在 token，将单一解码树重塑为多个由潜在 token 条件化的解码树。该设计在物品间构建了具有不同树距离的多条生成路径，从而有效放松了树结构引起的概率耦合约束。实验结果表明，Latte 能够有效提升模型表达能力，在 NDCG@10 指标上取得了平均 3.45% 的相对提升。

- **[UniVA: Unified Value Alignment for Generative Recommendation in Online Advertising at Tencent](https://arxiv.org/abs/2605.05803)** — `📎 Adjacent` · 🏛️ `2026-05-07` · `arXiv:2605.05803` · _Wuhan University · Tencent · Peking University (PKU)_
  <br>将生成式推荐（GR）拓展至在线广告面临生成概率高但商业效用未必高的目标错位，易导致高价值广告在 Semantic ID（SID）空间区分度不足或在束搜索与在线服务中被剪枝。对此，作者提出统一价值对齐框架 UniVA，在 SID 构建阶段将商业属性与出价信息融入商用 SID 分词，并设计融合生成分与 token 级价值估计的 Generation-as-Ranking 解码器。在线服务阶段，UniVA 进一步通过基于个性化前缀树的价值感知受限解码，确保生成路径严格限定在请求有效的候选广告内。在腾讯微信视频号广告平台的实验表明，UniVA 离线 Hit Rate@100 相对提升 37.04%，线上 A/B 测试实现 GMV 提升 1.5%。

- **[TriAlignGR: Triangular Multitask Alignment with Multimodal Deep Interest Mining for Generative Recommendation](https://arxiv.org/abs/2605.05249)** — `📎 Adjacent` · 🏛️ `2026-05-05` · `arXiv:2605.05249` · _Southeast University · Tsinghua University · Shenzhen University (+3)_
  <br>现有 Semantic ID（SID）管线存在级联编码与残差量化丢弃多模态及兴趣语义的内容退化（SCD）问题，以及模型不理解 SID 含义导致幻觉的语义不透明（SSO）问题。对此，作者提出统一多任务多模态框架 TriAlignGR，通过跨模态语义对齐（CMSA）将 VLM 生成的文本描述与图文多模态嵌入直接编码进 SID。同时，多模态深度兴趣挖掘（MDIM）利用 LLM CoT 提炼深层用户意图，并借助涵盖视觉描述映射至 SID 和标题的八项三角多任务（TMT）在单一自回归损失下完成 SID-文本-图像三角对齐。该设计无需特定任务塔或复杂损失加权，使模型能够在生成与解码阶段充分传播并理解多模态及用户兴趣语义。

- **[Position-Aware Drafting for Inference Acceleration in LLM-Based Generative List-Wise Recommendation](https://arxiv.org/abs/2604.27747)** — `📎 Adjacent` · 🏛️ `2026-04-30` · `arXiv:2604.27747` · _USTC_
  <br>基于 LLM 的生成式列表推荐推理延迟较高，而现有投机采样（SD）方法统一处理多 token 构成的物品 Semantic ID，忽视了物品内槽位语义差异及随投机深度递增的不确定性。为此，作者提出轻量级可训练模块 PAD-Rec，利用物品位置嵌入显式编码每个 token 在物品内的槽位，并结合步长位置嵌入捕捉不同草稿步的深度不确定性。PAD-Rec 还引入可学习系数与上下文驱动门控，将上述位置信号与草稿模型基础特征高效融合，仅增加可忽略的推理开销。在四个真实世界数据集上的广泛实验表明，PAD-Rec 在基本保持推荐质量的前提下，最高实现 3.1 倍墙钟加速，平均超越强力 SD 基线约 5%。

- **[Modeling Behavioral Intensity and Transitions for Generative Recommendation](https://arxiv.org/abs/2604.24472)** — `📎 Adjacent` · 🏛️ `2026-04-27` · `arXiv:2604.24472` · _Fudan University · Ant Group_
  <br>现有生成式多行为推荐方法通常将行为类型作为辅助 token 特征输入统一注意力机制，隐式假设历史行为依赖均匀激活，难以区分行为强度差异与刻画行为转移模式。对此，作者提出选择性依赖激活的生成式框架 BITRec，通过 Hierarchical Behavior Aggregation (HBA) 分离探索与承诺两条通路，显式建模不同强度的行为信号。此外，BITRec 引入 Transition Relation Encoding (TRE)，利用显式的可学习关系矩阵精准编码行为间的转移结构。在四个百万级交互数据集上的实验显示，BITRec 在多项指标上实现 15–23% 的一致提升，其中 Tmall 数据集 MRR 峰值提升 22.79%，Taobao 数据集 HR@10 与 NDCG@10 分别提升 17.83% 和 17.55%。

- **[ReRec: Reasoning-Augmented LLM-based Recommendation Assistant via Reinforcement Fine-tuning](https://arxiv.org/abs/2604.07851)** — `📎 Adjacent` · 🏛️ `2026-04-09` · `arXiv:2604.07851`
  <br>随着用户对复杂查询与个性化推理推荐需求的增长，现有基于 LLM 的推荐助手在多步推理能力与稳定性上仍面临显著挑战。为此，作者提出强化微调（RFT）框架 ReRec，设计了融合 NDCG@K 与查询/偏好对齐分数的双图增强奖励塑形机制，为模型优化提供细粒度信号。此外，ReRec 引入推理感知优势估计对错误推理片段施加惩罚，并利用在线课程调度器动态评估查询难度以保障稳定训练。实验表明，ReRec 在超越现有 SOTA 基线模型的同时，完好保留了指令遵循与通用知识等核心能力。

- **[Cold-Starts in Generative Recommendation: A Reproducibility Study](https://arxiv.org/abs/2603.29845)** — `📎 Adjacent` · 🏛️ `2026-03-31` · `arXiv:2603.29845` · _Shandong University · Leiden University · Baidu (+1)_
  <br>动态开放平台中的用户与物品冷启动推荐因交互信号稀疏或缺失而极具挑战，基于预训练语言模型（PLMs）的生成式推荐常试图利用物品语义与有限上下文来缓解该问题。然而，现有研究极少将其作为核心评测场景，且常同时变更模型规模、标识符设计与训练策略，致使性能收益难以归因。为此，该研究构建了一套统一的冷启动评测协议，对生成式推荐展开系统性的可复现性研究。

- **[How Well Does Generative Recommendation Generalize?](https://arxiv.org/abs/2603.19809)** — `📎 Adjacent` · 🏛️ `2026-03-20` · `arXiv:2603.19809`
  <br>生成式推荐（GR）常被认为因泛化能力更强而优于传统 ID 模型，但此前缺乏系统性验证手段。该研究按样本所需能力区分“记忆”与“泛化”两类场景，揭示 ID 模型更擅长记忆而 GR 更擅长泛化，且 GR 物品级泛化本质上常还原为 token 级记忆。针对两类范式的互补性，作者设计了记忆感知指示器以按样本自适应融合两者。实验表明该自适应组合策略有效提升了整体推荐性能。

- **[GEMs: Breaking the Long-Sequence Barrier in Generative Recommendation with a Multi-Stream Decoder](https://arxiv.org/abs/2602.13631)** — `📎 Adjacent` · 🏛️ `2026-02-14` · `arXiv:2602.13631` · _Kuaishou_
  <br>生成式推荐（GR）处理超长行为序列时面临计算开销大与注意力“近因偏差”瓶颈，制约了终身兴趣建模。论文提出多流解码器框架 GEMs，将行为划分为近期、中期与全生命周期三流，分别施以实时提取、轻量索引交叉注意力及离线—在线压缩方案，并通过无参数融合整合全局兴趣。大规模工业实验证实其精度显著优于现有 SOTA 方法。作为首个高并发落地的终身 GR 框架，GEMs 可高效处理超 10 万交互长度的序列。

- **[QARM V2: Quantitative Alignment Multi-Modal Recommendation for Reasoning User Sequence Modeling](https://arxiv.org/abs/2602.08559)** — `📎 Adjacent` · 🏛️ `2026-02-09` · `arXiv:2602.08559` · _Kuaishou_
  <br>传统工业推荐在 GSU/ESU 用户序列建模阶段依赖 ID 表征，普遍存在信息密度低、知识孤立及泛化能力弱等瓶颈。然而直接引入 LLM 语义表征又面临与业务目标不匹配以及难以随下游任务端到端微调更新（representation unlearning）的问题。为此，该文提出统一框架 QARM V2，旨在将 LLM 的深度语义理解能力与工业推荐系统的业务需求有效桥接，用于推理式用户序列建模。

- **[RankGR: Rank-Enhanced Generative Retrieval with Listwise Direct Preference Optimization in Recommendation](https://arxiv.org/abs/2602.08575)** — `📎 Adjacent` · 🏛️ `2026-02-09` · `arXiv:2602.08575` · _Zhejiang University (ZJU) · Alibaba Group_
  <br>现有生成式召回（GR）多局限于 next-token prediction，难以建模细微偏序偏好并忽视解码标识与历史序列的交互。论文提出统一框架 RankGR，包含初始评估（IAP）与精细打分（RSP）两阶段：IAP 融入 listwise DPO 捕捉层次偏序偏好，RSP 以轻量模块实现 Top-λ 候选与输入序列的深度交互打分。经工程优化后系统可实时支撑近万 QPS。离线评测及淘宝“猜你喜欢”线上结果均验证了其有效性与可扩展性。

- **[Multimodal Generative Recommendation for Fusing Semantic and Collaborative Signals](https://arxiv.org/abs/2602.03713)** — `📎 Adjacent` · 🏛️ `2026-02-03` · `arXiv:2602.03713` · _ETH Zurich · Meta_
  <br>生成式推荐以离散语义码节省内存，但在大规模物品集上仍常逊于传统序列推荐。为此，论文提出 MSCGRec，引入基于 DINO 的自监督图像量化以融合多模态语义，并将序列模型提取的协同信号作为独立模态加以整合。同时，模型采用约束序列学习在训练阶段将输出空间限定为合法 token 集合。在三个大型真实数据集上的实验与消融验证，MSCGRec 均显著超越序列及生成式基线。

- **[OneMall: One Architecture, More Scenarios -- End-to-End Generative Recommender Family at Kuaishou E-Commerce](https://arxiv.org/abs/2601.21770)** — `📎 Adjacent` · 🏛️ `2026-01-29` · `arXiv:2601.21770`
  <br>为统一快手电商商品卡、短视频与直播等多场景分发，论文提出端到端生成式推荐框架 OneMall。该框架对齐 LLM 预训练/后训练流程，包含跨场景电商语义 Tokenizer、融合 Query-Former 长序列压缩与 Sparse MoE 的 Transformer 主干，以及以精排为奖励信号的端到端 RL 优化链路。线上线下实验实现商品卡 GMV 增 13.01%、短视频及直播订单分别增 15.32% 与 2.78%，已服务快手超 4 亿 DAU。

- **[UniGRec: Unified Generative Recommendation with Soft Identifiers for End-to-End Optimization](https://arxiv.org/abs/2601.17438)** — `📎 Adjacent` · 🏛️ `2026-01-24` · `arXiv:2601.17438` · _USTC · National University of Singapore (NUS) · CUHK_
  <br>现有生成式推荐常将物品分词与推荐生成解耦或采用异步交替优化，制约了端到端目标对齐。论文提出统一框架 UniGRec，通过可微软物品标识符（soft identifiers）将分词器与推荐器联合端到端训练。针对软硬切换失配、码字坍缩与协同信号缺失三大挑战，UniGRec 依次设计了退火推理对齐、码字均匀性正则化以及轻量教师模型的双重协同蒸馏机制。真实数据集实验证明 UniGRec 稳定超越现有 SOTA 方法。

- **[PRISM: Purified Representation and Integrated Semantic Modeling for Generative Sequential Recommendation](https://arxiv.org/abs/2601.16556)** — `📎 Adjacent` · 🏛️ `2026-01-23` · `arXiv:2601.16556` · _Jilin University · City University of Hong Kong (CityU)_
  <br>生成式序列推荐受困于交互噪声与码本坍缩导致的 Semantic ID（SID）歧义，以及粗粒度离散生成引发的语义丢失与结构弱约束。论文提出 PRISM 框架：其净化语义量化器融合自适应协同去噪与层次语义锚定构建稳健码本；集成语义推荐器则借动态语义整合与结构对齐目标挽回细粒度语义并强化层次逻辑。四个真实数据集上的实验显示 PRISM 全面优于 SOTA 基线，高稀疏场景提升尤为显著。

- **[When Text-as-Vision Meets Semantic IDs in Generative Recommendation: An Empirical Study](https://arxiv.org/abs/2601.14697)** — `📎 Adjacent` · 🏛️ `2026-01-21` · `arXiv:2601.14697` · _University of Queensland (UQ) · City University of Hong Kong (CityU) · Griffith University_
  <br>生成式推荐学习 Semantic ID 时，标准文本编码器易割裂数字、单位等符号属性，且在多模态融合中与图像表征几何失配。该研究将文本视为视觉信号，把物品描述渲染为图像并经视觉 OCR 模型编码以学习 Semantic ID。横跨四数据集与双骨干网络的实证表明，OCR 文本表征在单/多模态下均稳定持平或超越传统文本嵌入，且在极端空间分辨率压缩下仍具高鲁棒性。

- **[FusID: Modality-Fused Semantic IDs for Generative Music Recommendation](https://arxiv.org/abs/2601.08764)** — `📎 Adjacent` · 🏛️ `2026-01-13` · `arXiv:2601.08764` · _UC San Diego (UCSD)_
  <br>现有生成式推荐对各模态独立分词，存在跨模态冗余且难以捕获模态交互。论文提出融合语义 ID 框架 FusID：先联合编码跨模态特征，再通过表征学习拉近高频共现物品嵌入并抑制冗余，最后借助乘积量化将融合表征转为离散码以缓解冲突。在多模态歌单续写基准上的评测显示，FusID 达成了零 ID 冲突与更高的码本利用率，并在 MRR 及 Recall@k 指标上均超越基线。

- **[Unleashing the Native Recommendation Potential: LLM-Based Generative Recommendation via Structured Term Identifiers](https://arxiv.org/abs/2601.06798)** — `📎 Adjacent` · 🏛️ `2026-01-11` · `arXiv:2601.06798`
  <br>LLM 生成式推荐面临标识困境：纯文本易引发幻觉，而 Semantic ID 与原生词表存在鸿沟且扩充对齐代价高。论文提出基于标准化语义关键词 Term ID（TID）的框架 GRLM，借上下文感知生成将元数据转为 TID，并通过集成指令微调协同优化术语内化与序列推荐，辅以弹性标识落地机制完成稳健物品映射。真实数据集多场景实验证明，GRLM 显著超越各类基线模型。

- **[RelayGR: Scaling Long-Sequence Generative Recommendation via Cross-Stage Relay-Race Inference](https://arxiv.org/abs/2601.01712)** — `📎 Adjacent` · 🏛️ `2026-01-05` · `arXiv:2601.01712` · _Huawei_
  <br>严苛的 P99 尾延迟 SLO 严重限制了生成式推荐（GR）在线精排的行为序列长度。鉴于多数历史行为独立于候选物品，论文提出跨阶段 HBM 接力推理系统 RelayGR，借序列感知触发器控载、亲和力路由实现预推理 KV Cache 与精排同实例消费，并用本地 DRAM 扩展复用。在华为昇腾 NPU 上的真实流量评测表明，相同 P99 约束下其支持序列长度达 1.5 倍，合规吞吐提升最高达 3.6 倍。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（32 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[More Than a Score: Reinforcement Learning with Verbalized Feedback for Generative Recommendation](https://arxiv.org/abs/2611.22410)** — `🤖 Core-Agent` · 🏛️ `2026-11-17` · `arXiv:2611.22410` · _Tencent · National University of Singapore (NUS) · CUHK_
  <br>现有应用于生成式推荐的 RL 方法依赖标量奖励隐式引导探索，无法指明候选物品与用户偏好的具体冲突或改进方向。VerRec 提出语言化反馈引导的 RL 框架：训练期由 User Simulator 根据用户历史与候选画像生成个性化文本反馈，策略据此生成修正候选，并将原始与修正候选组成扩展组联合使用 GRPO 优化，推理时移除模拟器以保持零额外开销。在三个 Amazon 评论数据集及两个骨干上的实验表明，VerRec 促进了多样化探索并显著提升推荐准确率与排序质量。

- **[Self-Distilled Reinforcement Learning for Co-Evolving Agentic Recommender Systems](https://arxiv.org/abs/2604.10029)** — `🤖 Core-Agent` · 🏛️ `2026-04-11` · `arXiv:2604.10029`
  <br>现有 Agentic 推荐依赖外置文本记忆难以内化经验，且既有 RL 忽略双代理交互反馈与轨迹稠密信号。为此，CoARS 提出交互奖励，从共享轨迹中为推荐与用户双代理提取耦合的任务级监督。同时，其设计自蒸馏信用分配，在师生条件下将历史轨迹转为 token 级信用反馈。多数据集实验表明，CoARS 在推荐表现与用户对齐上均优于主流基线。

- **[Retrieval Augmented Conversational Recommendation with Reinforcement Learning](https://arxiv.org/abs/2604.04457)** — `🤖 Core-Agent` · 🏛️ `2026-04-06` · `arXiv:2604.04457` · _UIUC · Google / DeepMind · UC San Diego (UCSD)_
  <br>LLM 对话推荐依赖静态知识，难覆盖新物品且缺统一语料。作者构建超 30 万部电影的元数据语料库，并提出两阶段框架 RAR：检索器先生成候选，LLM 再结合对话上下文与元数据精炼推荐。核心上，RAR 以 LLM 排序反馈驱动强化学习迭代优化检索器，对齐检索与生成目标并抑制幻觉。多基准实验显示其性能持续超越 SOTA。

- **[MARS Technical Report](https://arxiv.org/abs/2611.24006)** — `🤖 Core-Agent` · `2026-11-18` · `arXiv:2611.24006`
  <br>工业界多阶段级联推荐在渠道激活、配额、模型选择与分数融合等链路配置上长期依赖人工静态调参，缺乏用户级个性化编排。MARS 基于微调后的 Qwen3-0.6B 构建近线智能体，在受限动作空间内异步生成七维用户级链路配置并缓存复用，配合模式校验与兜底机制保障线上零等待推理安全。其策略经三阶段训练：置信度感知 SFT 蒸馏合法格式、FAPO 结合 ActionMask 优化动作偏好，以及借助冻结奖励模型在沙盒回放中开展 GRPO 强化。在淘宝五大场景超千万日活的双周 A/B 测试中，MARS 带来最高 +5.22% V2P 与 +7.34% GMV 提升，且平均服务延迟降低 12 ms。

- **[Learning Complementary Agent Groups via Task Hypergraphs for Next-POI Recommendation with Missing Modalities](https://arxiv.org/abs/2610.25801)** — `🤖 Core-Agent` · `2026-10-19` · `arXiv:2610.25801` · _Swinburne University of Technology · Australian Catholic University · University of Tennessee at Knoxville (+2)_
  <br>下一兴趣点（POI）推荐常面临文本与图像模态缺失问题，如何按请求动态编组互补 LLM 智能体以联合解析证据颇具挑战。CATH 将不同职能的智能体建模为任务超图节点，由策略网络依请求与已选成员动态生成超边组队并绑定目标 POI 与子任务。成员在执行中共享候选级中间结果以更新状态，最终由共享排序头输出对基础排序的修正，并结合开销感知策略优化训练。在 Gowalla-CA 与 Foursquare 三个数据集的自然缺失场景下，CATH 较最强基线 HyperAgent4POI 实现了 8.4%–9.1% 的 NDCG@20 相对提升。

- **[Creator Incentives in Recommender Systems: A Cooperative Game-Theoretic Approach for Stable and Fair Collaboration in Multi-Agent Bandits](https://arxiv.org/abs/2604.08643)** — `🤖 Core-Agent` · `2026-04-09` · `arXiv:2604.08643` · _Indian Institute of Technology Bombay · NYU · Courant Institute School of Mathematics, Computing, and Data Science_
  <br>推荐平台中创作者间的反馈耦合影响彼此学习与曝光，亟需稳定公平的协作激励机制。作者将此建模为可转移效用合作博弈下的多智能体随机线性 Bandit，证明同构场景下博弈具有凸性且 Shapley 值位于非空核内。针对异构场景下 Shapley 值未必入核的问题，提出一种入核且满足三项 Shapley 公理的遗憾分配规则。MovieLens-100k 实验展示了不同设定与算法下实证分配与 Shapley 公平性的吻合与偏离条件。

- **[Lim-PO: Replacing Reinforcement Learning with Fine-Tuning for Generative Recommendation](https://arxiv.org/abs/2612.19841)** — `📎 Adjacent` · 🏛️ `2026-12-12` · `arXiv:2612.19841` · _Fudan University_
  <br>在端到端生成式推荐的强化学习（RL）对齐中，低信噪比与稀疏奖励严重限制了收益，现有方案多聚焦改进 RL 算法或引入排序模型监督。论文从理论上证明，对于包含 GRPO 在内的多类 RL 算法，在无思考（no-thinking）生成式推荐中，监督微调可用仅依赖非零奖励轨迹概率的权重函数完全复现其效果，据此提出 Lim-PO 方法族。实验表明 Lim-PO 在训练性能与计算效率上均取得显著增益，为后训练设计提供了新思路。

- **[Learning Semantic and Co-engagement Aware Embedding for Item-to-Item Recommendation](https://arxiv.org/abs/2612.10396)** — `📎 Adjacent` · 🏛️ `2026-12-07` · `arXiv:2612.10396` · _Meta_
  <br>物品到物品（I2I）推荐需表征同时编码多模态语义内容与用户行为中的协同共现结构。论文基于 MLLM 构建多任务 I2I 嵌入模型，主任务经批内对比学习精选正样本对，辅助任务则联合语义推理成对物品的强共互动潜力，并对比了教师 MLLM 蒸馏与强化学习对齐两种实现。短视频平台实验表明该模型在冷启动场景大幅领先强多模态基线，线上 A/B 测试实现 I2I 召回观看时长 +31.5% 与大盘总时长 +3.6%。

- **[Exploration of Reinforcement Learning in Generative Recommendation Models](https://arxiv.org/abs/2611.19742)** — `📎 Adjacent` · 🏛️ `2026-11-15` · `arXiv:2611.19742` · _USTC · Kuaishou_
  <br>直接将强化学习用于生成式推荐易引发训练不稳定与质量退化；该研究从统一对数几率梯度视角剖析 `GRPO` 等比率目标，揭示出裁剪死梯度区、负优势无界放大及对策略置信度不敏感三大缺陷。据此提出 `GBPO` 目标，通过停止梯度归一化实现全样本梯度激活、正负更新符号对称有界及显式置信度加权。该设计确保高置信正负样本的梯度平滑趋零。评测表明，`GBPO` 在取得强竞争力的推荐性能同时，训练稳定性显著优于现有 `RL` 方法。

- **[What Gets Hacked in a Collaborative Reward for LLM Recommenders: The Part That Does Not Depend on the User](https://arxiv.org/abs/2611.07588)** — `📎 Adjacent` · 🏛️ `2026-11-05` · `arXiv:2611.07588` · _UC San Diego (UCSD) · Google / DeepMind · University of Virginia (+2)_
  <br>利用协同过滤（CF）分数作为 `RL` 奖励训练 `LLM` 推荐器时易引发曝光坍缩，导致模型输出过度集中在少数物品上。通过受控干预实验将 CF 分数分解为物品均值项与用户残差项后，作者定位到不依赖用户的物品均值项正是诱发曝光坍缩的关键因素。据此提出两种奖励修正策略：逐物品中心化剔除物品估计均值，而逐物品标准化进一步依据估计标准差对残差进行缩放。在两个数据集与两种标识符方案上的实验显示，两种修正方案在保持相当排序精度的同时大幅提升了目录覆盖率，使跨用户排名第一的独立物品数最高增加 9.8 倍。

- **[Multi-Teacher Reasoning Distillation for LLM Recommendation with Self-Exploration](https://arxiv.org/abs/2611.02457)** — `📎 Adjacent` · 🏛️ `2026-11-02` · `arXiv:2611.02457` · _Hong Kong Polytechnic University (PolyU) · Nanyang Technological University (NTU)_
  <br>现有的推理增强推荐知识蒸馏大多依赖单一固定教师 `LLM`，不仅受限于单教师能力上限，而且常无差别地蒸馏未评估实际推荐效用的推理轨迹。针对这些不足，该研究提出多教师自适应推理蒸馏框架 `MUSE`，首先汇聚多个教师 `LLM` 构建多样化推理池，并借助学生自我探索逐步拓展超越教师模仿的推理策略。随后提出 `Rank-Gain Utility Assessment`（RGUA），依据真实目标在全目录中的归一化排名增益筛选高、低效用轨迹对，并通过双层对比学习联合优化推理生成器与推荐编码器。在三个真实世界数据集上的实验充分验证了 `MUSE` 在提升推理质量与推荐性能上的有效性及鲁棒性。

- **[Search-Aware On-Policy Self-Distillation with Sibling Alignment for Generative Recommendation](https://arxiv.org/abs/2611.01568)** — `📎 Adjacent` · 🏛️ `2026-11-01` · `arXiv:2611.01568` · _Kuaishou · University of Amsterdam (UvA) · HUST_
  <br>生成式推荐中的同策略自蒸馏（OPSD）在束搜索前缀竞争下易因访问状态重要性不均及分布匹配将目标置信度与兄弟分支偏好强耦合，导致在教师高度偏向目标时削弱候选间关系监督。为此，该研究提出搜索感知自蒸馏框架 `SA-OPSD`，将特权自教师知识定向迁移至学生束搜索访问的关键状态。其通过演化边界采样在受控预算下优先聚焦逼近剪枝边界或保留边际下降的状态，并设计置信度解耦分支蒸馏分离目标概率校准与兄弟分支关系对齐。在 Industrial、Office 与 Instruments 三个基准上的实验证明了 `SA-OPSD` 的优异性能。

- **[From Interests to Semantic IDs: Retrieval-Grounded Credit Assignment for Generative Recommendation](https://arxiv.org/abs/2609.29983)** — `📎 Adjacent` · 🏛️ `2026-09-24` · `arXiv:2609.29983` · _Emory University · Microsoft · Cornell University_
  <br>采用 `GRPO` 与稀疏精确匹配奖励训练推理增强型 `Semantic ID` 推荐器时，存在组内全失误导致零优势及同分轨迹共享优势的信用分配鸿沟。为此，论文提出基于检索归因的信用分配机制，将推理轨迹结构化为历史摘要、兴趣假设与最终 SID，并利用冻结检索器将每条兴趣假设作为目录查询进行独立验证。系统依据各查询的 Top-K 命中情况为对应假设片段分配跨度级检索优势，而不干扰最终 SID 片段更新。在三项 Amazon 数据集上该方法持续提升了 SID 推荐精度，Oracle 分析亦验证了兴趣条件解码的潜力。

- **[Scaling Articulated Rationales for MLLM-based Recommendation](https://arxiv.org/abs/2609.17639)** — `📎 Adjacent` · 🏛️ `2026-09-15` · `arXiv:2609.17639`
  <br>针对显式用户理由数据稀疏且难以接入工业排序模型的瓶颈，论文提出多模态大语言模型推荐框架 `SARA`。其数据引擎将问卷反馈提炼为 `SARA-HQ`，通过 `SFT` 与质量精炼 `DPO` 对齐 `SARA-7B`，将正负向理由生成从 8.6 万问卷作者扩展至千万级作者空间，并由 `SARA-Ranker` 转化为用户—作者交互及负反馈特征接入排序。评测显示 `SARA-7B` 生成的理由在具体性与相关性上优于通用 `MLLM`。线上 A/B 测试表明正负向理由分别使观看时长提升 0.99% 及负向“讨厌”反馈降低 8.16%，且已完成超 30 天日级刷新生产部署。

- **[UniRec: Cross-stage Multi-Task Fusion with Preference Optimization for Cascaded Recommender Systems](https://arxiv.org/abs/2609.11052)** — `📎 Adjacent` · 🏛️ `2026-09-10` · `arXiv:2609.11052` · _Kuaishou_
  <br>工业级级联推荐系统通常分阶段独立设计与优化多任务融合（MTF）模块，易引发跨阶段偏好不一致，而现有跨阶段协同方法主要向上游打分模型迁移监督，未能联合优化融合模块。论文提出统一跨阶段推荐融合框架 UniRec，联合优化粗排与精排阶段的融合智能体。UniRec 采用部分共享嵌入与阶段专属融合函数的耦合双智能体架构，提出 Dual-Axis Preference Optimization 结合阶段局部偏好与下游向上游的偏好迁移，并解决了奖励分布漂移与成对偏好学习开销难题。在生产级短视频系统长达九周的线上 A/B 测试中，UniRec 使总观看时长提升 0.675%、App 使用时长提升 0.616%、活跃用户提升 0.189% 并已全面上线。

- **[SelfDR: Self-Distillation from Reasoning for LLM-Based Recommendation](https://arxiv.org/abs/2609.03313)** — `📎 Adjacent` · 🏛️ `2026-09-03` · `arXiv:2609.03313`
  <br>为 LLM 推荐引入显式推理虽能挖掘文本语义并提升精度，但生成中间推理链的高昂计算开销严重制约了实际部署效率。对此，论文提出无需外部模型的自推理蒸馏框架 SelfDR，将 LLM 自身推理增强后的预测直接蒸馏为免显式推理的直接推荐能力。该框架基于同一基座 LLM 构建全部组件：先以下游推荐性能为奖励训练推理器生成针对性依据并输入教师模型，再通过动态加权策略使直接推荐学生模型从教师模型进行自蒸馏。在三个公开数据集上的广泛实验验证了 SelfDR 在推荐有效性、推理合理性与效率上的综合优势。

- **[DMRL: Document-Mediated Reinforcement Learning for Skill Optimization in Advertising Recommendation](https://arxiv.org/abs/2609.02170)** — `📎 Adjacent` · 🏛️ `2026-09-02` · `arXiv:2609.02170` · _Shanghai Jiao Tong University (SJTU) · Kuaishou_
  <br>广告推荐需持续调参以平衡商业收益与用户体验，但现有借助 LLM 与技能文档的方法多依赖提示词驱动，缺乏将收益归因于具体文档编辑的严谨机制。论文提出技能自演化框架 DMRL，将技能文档优化建模为结构化编辑动作序列，由上层智能体执行可控编辑并由冻结的下层任务智能体通过 A/B 测试评估效果。为解决信用分配与长期收益评估难题，该框架引入用于鲁棒风险感知优势估计的 Dual-Relative Policy Optimization（DRPO），以及结合解耦表征学习与交叉注意力迁移建模群体异质性的 Long-term Reward Predictor（LRP）。在大型短视频广告平台的部署与评测表明，DMRL 在核心广告指标上全面优于现有最优基线。

- **[Learning from Unreachable Rewards: Hint-Conditioned Reinforcement Learning for Generative Recommendation](https://arxiv.org/abs/2608.11980)** — `📎 Adjacent` · 🏛️ `2026-08-12` · `arXiv:2608.11980`
  <br>在基于 Semantic ID 的生成式推荐后训练中，一旦早期语义 token 误入错误分支，有限采样的组内 rollout 极易全部无法命中真实物品，导致组相对优化因全零奖励而丧失有效优势信号。为此，论文提出面向难样本恢复学习信号的提示条件生成式推荐框架 HCGRec。该框架通过检查点 rollout 诊断无法触达正解的样本并按需提供最小目标前缀提示，使模型在提示分支下生成后缀以将全零组转化为有效对比；同时提出提示感知信用分解，以有监督学习维护提示前缀的结构对齐，并用 GRPO 优化采样后缀。在序列推荐基准上的实验表明，HCGRec 显著优于 SFT 与常规强化学习后训练，并将零优势训练样本比例从 70% 以上降至 20% 以下。

- **[Exponential Reward Weighting for Fine-Tuning Generative Recommenders under Sparse and Noisy Feedback](https://arxiv.org/abs/2608.00816)** — `📎 Adjacent` · 🏛️ `2026-08-01` · `arXiv:2608.00816` · _Stanford University_
  <br>推荐日志反馈高度稀疏且充满噪声，在生成式推荐后训练中，基于日志拟合的奖励模型往往泛化不足，而 PPO 或 DPO 等算法直接优化有偏奖励模型极易引发奖励过优化并损害推荐质量。为此，论文提出指数奖励加权微调方法 Exp-RSFT，直接以指数权重 exp(r/λ) 对日志交互加权微调。该方法无需训练独立奖励模型或进行在线探索，由温度参数 λ 正则化噪声干扰；作者从理论上将其次优差距分解为采样策略覆盖成本与反馈噪声成本，揭示了 λ 在平衡高奖励利用与抗噪鲁棒性上的权衡机制。在三个公开基准与大型工业数据集上的实验证实性能随 λ 呈倒 U 型变化，且 Exp-RSFT 无需偏好数据即可稳定提升排序效果。

- **[NEXT: Reasoning-Driven Video Recommendation via a Vision-Language Model](https://arxiv.org/abs/2607.24789)** — `📎 Adjacent` · 🏛️ `2026-06-27` · `arXiv:2607.24789` · _Meta_
  <br>针对传统推荐依赖共现或语义相似性、难以推理用户下一步意图的局限，论文提出“物品—意图—物品”视频推荐框架NEXT，基于前序观看视频推断后续意图以直接关联剧集或检索匹配内容。其核心8B视觉语言模型NEXT-8B依次经感知增强RL、分布对齐SFT与GRPO三阶段训练。NEXT-8B在DocVQA获单模型最佳（超越200B+大模型）且意图逻辑质量较基座提升3.3%，作为新召回路径部署于大型社交平台后，线上取得观看时长+0.53%与去重视频曝光+0.51%的显著收益。

- **[Adaptive Loss Balancing for Noise-Robust GRPO in Generative Recommendation](https://arxiv.org/abs/2606.08480)** — `📎 Adjacent` · 🏛️ `2026-06-07` · `arXiv:2606.08480` · _Waseda University · UESTC · JD.com_
  <br>生成式推荐引入RL优化时，以曝光偏差日志训练的生产排序器作为奖励模型存在样本级噪声，统一施加奖励引导在低不确定性或奖励区分度不足的样本上易放大噪声梯度。为此，论文提出自适应损失平衡框架AdaGRPO，以有监督NLL为锚点，依据“策略侧难度”与“奖励可区分性”两项rollout诊断门控逐样本GRPO优化，未通过诊断的样本则回退至纯监督以保证稳定。在大型电商数据集上，AdaGRPO最佳检查点将HR@10由11.01%提至12.18%且幻觉率低于0.22%，线上A/B测试亦显著提升CTR与停留时长。

- **[Taiji: Pareto Optimal Policy Optimization with Semantics-IDs Trade-off for Industrial LLM-Enhanced Recommendation](https://arxiv.org/abs/2606.03866)** — `📎 Adjacent` · 🏛️ `2026-06-02` · `arXiv:2606.03866` · _Kuaishou_
  <br>在工业界通过后训练将 LLM 语义空间与推荐系统 ID 空间对齐时，现有 LLM4Rec 方案面临 SFT 阶段开放域 CoT 质量难衡量与 RL 阶段忽视语义和偏好奖励权衡的两大瓶颈。针对这一挑战，作者提出工业推荐框架 Taiji，利用逆向推理与开放式拒绝采样生成高质量领域 CoT 数据以突破 SFT 瓶颈。在 RL 对齐阶段，该框架设计了 Pareto Optimal Policy Optimization (POPO) 自适应调节跨域奖励权重，理论上实现了 LLM 世界知识与协同 ID 特征间的最优权衡。离线评测与在线 A/B 测试验证了其有效性，Taiji 自 2026 年 5 月部署于快手广告平台，日均服务超 4 亿用户并带来显著商业收益。

- **[ProRL: Effective Reinforcement Learning for Proactive Recommendation via Rectified Policy Gradient Estimation](https://arxiv.org/abs/2605.28293)** — `📎 Adjacent` · 🏛️ `2026-05-27` · `arXiv:2605.28293` · _Fudan University_
  <br>主动推荐系统（PRS）通过生成中间推荐路径引导用户偏好向目标物品迁移，但直接应用策略梯度会因路径奖励拆解为正均值步级奖励而引发长度偏差，且整条路径加权会带来高梯度方差。为修正上述缺陷，作者提出强化学习框架 ProRL，通过 Stepwise Reward Centering 减去期望奖励以消除路径长度偏差，使无意义延长路径的期望梯度信号归零。同时，框架利用奖励分解结构设计了 Position-Specific Advantage Estimation，通过计算步级基准有效降低了策略梯度的估计方差。在三个真实世界数据集上的实验验证了 ProRL 能更精准地优化路径质量，性能显著超越现有 SOTA 主动推荐方法。

- **[Reinforced Preference Optimization for Reasoning-Augmented Recommendations](https://arxiv.org/abs/2605.21967)** — `📎 Adjacent` · 🏛️ `2026-05-21` · `arXiv:2605.21967` · _City University of Hong Kong (CityU) · Kuaishou_
  <br>现有基于推理的推荐方法常因结构割裂及自由文本生成难以准确映射为物品预测，导致 LLM 的推理过程无法与推荐目标充分对齐。为此，作者提出强化偏好优化框架 RPORec，将 LLM 主干的推理能力与用于精准物品检索的专用推荐头（Rechead）统一为两阶段训练流程。第一阶段生成高质量 CoT 推理作为辅助知识指导 Rechead 学习推荐表征；第二阶段则由训练好的 Rechead 产出可验证奖励，通过 RL 微调 LLM 以提升推理质量与任务相关性。在公开基准及大规模线上部署中的实验表明，RPORec 在准确性与真实系统可用性上均持续优于现有 SOTA LLM 推荐方法。

- **[F-GRPO: Factorized Group-Relative Policy Optimization for Unified Candidate Generation and Ranking](https://arxiv.org/abs/2605.12995)** — `📎 Adjacent` · 🏛️ `2026-05-13` · `arXiv:2605.12995` · _UC San Diego (UCSD) · UIUC · Adobe Systems_
  <br>利用 LLM 在单次自回归生成中完成候选检索与排序虽具灵活性，但仅在序列完成后获得的效用反馈无法区分错在候选召回还是排序，导致信用分配失灵与训练不稳定。为此，作者提出统一框架 F-GRPO，在共享同一 LLM 主干的同时将策略分解为候选生成与排序两阶段，并在单次自回归采样中端到端联合优化。该方法采用顺序无关的覆盖率奖励与位置感知的效用奖励，并通过组相对优势分解为生成和排序分别提供阶段专属的优化信号。在序列推荐与多跳问答基准上的实验显示，F-GRPO 的顶部排序表现超越 GRPO 及解耦基线，且在推理阶段无需改变模型架构。

- **[From Local Indices to Global Identifiers: Generative Reranking for Recommender Systems via Global Action Space](https://arxiv.org/abs/2604.25291)** — `📎 Adjacent` · 🏛️ `2026-04-28` · `arXiv:2604.25291`
  <br>现有列表级重排方法多从局部输入列表中选择索引，导致同一输出神经元在不同样本中对应不同物品，动作空间的语义不一致性阻碍了模型建立稳定的物品固有表征。为此，作者提出全局动作空间生成式重排框架 GloRank，将物品表示为离散 token 序列并把重排重构为全局标识符生成任务，从而使评分机制与可变输入顺序解耦。在训练上，GloRank 采用监督预训练初始化高质量示范，再结合基于强化学习的后训练直接最大化列表级效用。在两个公开基准、大规模工业数据集及线上 A/B 测试中的实验表明，GloRank 持续超越 SOTA 基线，并在冷启动场景下展现出更优鲁棒性。

- **[ReCast: Recasting Learning Signals for Reinforcement Learning in Generative Recommendation](https://arxiv.org/abs/2604.22169)** — `📎 Adjacent` · 🏛️ `2026-04-24` · `arXiv:2604.22169` · _Huawei_
  <br>通用组级 RL 假设采样轨迹组天然有效，但在稀疏命中生成式推荐中大量全零组会导致学习失效。为此，作者提出学习信号重构框架 ReCast，先恢复全零组可学性，再以最强正例与最难负例的边界对比更新替代全组归一化，并部分解耦采样与更新宽度。实验表明，ReCast 相比 OpenOneRec-RL 最高将 Pass@1 相对提升 36.6%，仅用 4.1% 采样预算即达基线性能，且更新耗时降 16.60 倍、显存降 16.5%、MFU 升 14.2%。

- **[Fairness Begins with State: Purifying Latent Preferences for Hierarchical Reinforcement Learning in Interactive Recommendation](https://arxiv.org/abs/2603.03820)** — `📎 Adjacent` · 🏛️ `2026-03-04` · `arXiv:2603.03820` · _Chinese Academy of Sciences (CAS) · Chongqing Institute of Green and Intelligent Technology · USTC (+1)_
  <br>交互式推荐中的公平性 RL 方法常忽视隐式反馈里的流行度噪声与曝光偏差，导致状态估计失真。论文提出 DSRM-HRL，先以基于扩散模型的去噪模块 DSRM 从噪声交互中恢复低熵潜在偏好流形，再通过分层 RL 解耦冲突目标：高层策略调控长期公平轨迹，低层策略优化短期互动。在 KuaiRec 与 KuaiRand 上的实验表明，该框架有效打破“富者愈富”循环，获得了更优的效用—曝光公平帕累托前沿。

- **[Improving LLM-based Recommendation with Self-Hard Negatives from Intermediate Layers](https://arxiv.org/abs/2602.17410)** — `📎 Adjacent` · 🏛️ `2026-02-19` · `arXiv:2602.17410` · _Renmin University of China (RUC) · Meituan_
  <br>现有 LLM 推荐的偏好学习依赖离线序列级负样本，在海量负物品空间中区分度不足。论文提出 ILRec 框架，从模型中间层提取自困难负样本 token 作为动态细粒度负监督信号。ILRec 设计了跨层偏好优化与跨层偏好蒸馏两阶段机制，并引入轻量协同过滤模型为负信号分配 token 级奖励以避免过度惩罚假负例。在三个数据集上的实验证实，ILRec 显著提升了 LLM 推荐系统的性能。

- **[MiniRec: Data-Efficient Reinforcement Learning for LLM-based Recommendation](https://arxiv.org/abs/2602.04278)** — `📎 Adjacent` · 🏛️ `2026-02-04` · `arXiv:2602.04278` · _Hong Kong Polytechnic University (PolyU) · National University of Singapore (NUS) · CUHK_
  <br>基于 RL 的 LLM 推荐全量训练成本高昂，而传统数据筛选准则往往与 RL 优化动态失配。论文提出 MiniRec 数据筛选框架，依据 RL 奖励剔除过易与持续低回报样本以度量可学性，并筛选梯度契合全局理想 RL 轨迹的样本兼顾多样性。结合由易到难的课程学习策略，MiniRec 大幅削减了训练成本且基本无损推荐精度。广泛实验验证了该奖励对齐与轨迹引导筛选机制的有效性。

- **[Towards Sample-Efficient and Stable Reinforcement Learning for LLM-based Recommendation](https://arxiv.org/abs/2602.00632)** — `📎 Adjacent` · 🏛️ `2026-01-31` · `arXiv:2602.00632` · _USTC_
  <br>长思维链（Long CoT）因推理延迟过高及用户行为数据缺乏显式认知推理模式，并不契合序列推荐场景。为此，论文提出转向直接利用 RL 探索物品空间的框架 RISER，以攻克样本效率低与训练不稳定的难题。RISER 将原本不可学习的轨迹转化为有效成对偏好数据，并通过抑制冗余 rollout 与约束 token 级更新幅度来保障训练稳定。在三个真实数据集上的实验证实，RISER 显著优于现有强基线。

- **[PROMISE: Process Reward Models Unlock Test-Time Scaling Laws in Generative Recommendations](https://arxiv.org/abs/2601.04674)** — `📎 Adjacent` · 🏛️ `2026-01-08` · `arXiv:2601.04674`
  <br>基于层次 Semantic ID 的生成式推荐易遭遇“语义漂移”，早期高层 token 误判会不可逆地偏离目标空间。论文提出 Promise 框架，利用轻量级过程奖励模型（PRM）评估中间推理步，结合 PRM 引导的 Beam Search 动态剪除错误分支。该机制为推荐解锁了 Test-Time Scaling Laws，令小模型增配推理算力即可比肩或超越大模型。离线评测及大规模平台线上 A/B 测试均证实其显著缓解漂移并提升推荐精度。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（12 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[Breaking User-Centric Agency: A Tri-Party Framework for Agent-Based Recommendation](https://arxiv.org/abs/2603.10673)** — `🤖 Core-Agent` · 🏛️ `2026-03-11` · `arXiv:2603.10673` · _USTC_
  <br>以用户为中心的智能体推荐令物品被动受排，加剧曝光集中与长尾缺失。三方框架 TriRec 划分权责：物品先面向用户生成自荐破除冷启动，平台再通过序列重排器平衡相关性、效用与曝光公平。四数据集实验显示其全面提升精度、公平与效用，使零曝光物品头部占比相对增 43.6%；且仅用可验证属性可保留近九成精度收益并抑制夸大。

- **[Multi-Modal Causal Disentanglement for Multi-Domain Sequential Audio Recommendation](https://arxiv.org/abs/2611.33628)** — `📎 Adjacent` · 🏛️ `2026-11-25` · `arXiv:2611.33628` · _Hangzhou Dianzi University_
  <br>音乐平台多域序列推荐面临高流量域主导导致的负迁移，以及传统 ID 信号难以桥接低行为重叠语义相关域的瓶颈。为此，该研究提出多模态因果解耦框架 `CAMAR`，将用户表征分解为域不变与域特定偏好，并通过域对抗不变性与正交约束将跨域交互限制在不变子空间。同时基于残差量化将文本、视觉与音频特征转为可训练 `Semantic ID` 嵌入以增强语义耦合，并借助迁移网络缓解跨域冷启动。在公开集、工业集及网易云音乐主流量在线 A/B 测试中，`CAMAR` 在三大音频域均获一致增益。

- **[Floor It, Then Fill It: Simulating Creator Ecosystems for Fair Video-Content Recommendation Systems at Billion User Scale](https://arxiv.org/abs/2610.38155)** — `📎 Adjacent` · 🏛️ `2026-10-28` · `arXiv:2610.38155` · _Meta_
  <br>以互动率优化为主的内容推荐易引发马太效应并挤压新兴创作者生存空间，而在十亿用户规模下评估去偏干预亟需高保真的创作者-观众生态仿真器。为此，本文构建了涵盖约 4.2 万异质创作者与耦合观众交互的 12 周仿真框架，从创作者多样性聚类、耦合状态机行为保真度及平台指标校准三个维度刻画生态动态，并基于预算化 `MAB` 评估公平流量分配策略。仿真评测表明，结合单内容观看目标保底保护与观看均等差距奖励的策略可每周保障 90% 目标达成率，使小创作者自然曝光每周增长约 33% 且分布稳定性极高（Jaccard 达 0.819）。作者进一步剖析了 Sim2Real 差距并提出验证协议，为仿真公平性结论的可信度提供了实证依据。

- **[Incremental Recommendation via Causal Models](https://arxiv.org/abs/2608.26804)** — `📎 Adjacent` · 🏛️ `2026-08-27` · `arXiv:2608.26804` · _Imperial College London · Spotify · University College London_
  <br>推荐曝光资源有限，向本就会自然发现内容的用户推送推荐并无增量价值，且利用常规实验留出（holdback）数据进行因果建模时存在干预组短归因窗与留出组多日自然归因窗不匹配的难题。论文基于现有生产模型与常规留出数据，提出无需额外采样的因果增量推荐方案。针对归因窗不对称导致朴素处理效应相减失效的问题，作者提出双阈值定向策略，仅在干预播放概率高且自然播放概率低时才下发推荐。在 Spotify 数百万用户上的生产级 A/B 测试表明，该策略在不显著降低推荐内容总消费的前提下减少了 7% 的推荐曝光，且联合训练改善了干预头的概率校准与模型泛化性。

- **[PEARL: Unbiased Percentile Estimation via Contrastive Learning for Industrial-Scale Livestream Recommendation](https://arxiv.org/abs/2605.21752)** — `📎 Adjacent` · 🏛️ `2026-05-20` · `arXiv:2605.21752` · _ByteDance_
  <br>用户交互行为存在异质的行为强度失衡，导致观测反馈偏向高活跃用户并掩盖真实偏好，从而损害大规模推荐系统的质量与鲁棒性。作者提出非参数对比百分位近似框架 PEARL，直接利用真实对比交互样本建模相对偏好信号而非绝对交互幅度，并从理论上证明了成对比较可产生百分位偏好信号的无偏估计。为应对稀疏离散反馈，PEARL 还引入了基于预测的自举平滑机制、广义价值加权公式以及协同训练策略以增强表征学习。离线实验及覆盖数十亿用户的生产级直播平台线上 A/B 测试表明，PEARL 显著缓解了行为偏差，实现了观看时长 +2.10%、消费金额 +0.80%、互动率 +1.49% 与举报率 -6.91% 的收益。

- **[DADF: A Distribution-Aware Debiasing Framework for Watch-Time Regression in Recommender Systems](https://arxiv.org/abs/2605.17863)** — `📎 Adjacent` · 🏛️ `2026-05-18` · `arXiv:2605.17863` · _Kuaishou_
  <br>短视频观看时长预测器常因标签空间均值收缩而高估短时观看、低估长时观看。为此，作者提出模型无关的二阶段分布感知去偏框架 DADF，在不替换冻结一阶段模型的前提下施加乘法修正，通过分组变换稳定长尾目标，结合视频时长路由修正专家与辅助互动表征建模异质残差。在 KuaiRec 与 WeChat21 上的评测显示其离线 MAE 平均降低 4.33%、XAUC 提升 4.01%；工业生产环境离线 MAE 降低 12.57%，三项线上 A/B 测试均实现设备人均时长正向提升并全量上线。

- **[Echoes in Filter Bubble: Diagnosing and Curing Popularity Bias in Generative Recommenders](https://arxiv.org/abs/2605.16825)** — `📎 Adjacent` · 🏛️ `2026-05-16` · `arXiv:2605.16825` · _Hong Kong Polytechnic University (PolyU) · Central South University · National Supercomputer Center in Tianjin (+1)_
  <br>生成式推荐（GR）同样深受流行度偏差困扰，但传统去偏方法迁移效果有限，且 GR 产生流行度偏差的深层机理尚缺乏研究。通过理论分析，作者指出 GR 的严重流行度偏差源于 token 级优化缺陷与基于语义索引的物品分词无差别特性的共同作用。基于此诊断，论文开发了生成式推荐模型 Ghost，通过设计非对称非似然优化与基于骨架的分词机制予以纠偏。在三个数据集上与多种 SOTA 基线的对比表明，Ghost 能大幅缓解流行度偏差并提升推荐公平性，同时仅伴随轻微的整体推荐效用折损。

- **[Context-Aware Disentanglement for Cross-Domain Sequential Recommendation: A Causal View](https://arxiv.org/abs/2604.07992)** — `📎 Adjacent` · 🏛️ `2026-04-09` · `arXiv:2604.07992` · _Shanghai University of Finance and Economics · Nanyang Technological University (NTU)_
  <br>现有跨域序列推荐（CDSR）面临三大局限：忽视序列上下文变异性导致虚假相关、域间梯度冲突引发此消彼长的跷跷板效应，以及过度依赖大量跨用户重叠的强假设。从因果视角出发，作者提出上下文感知解耦框架 CoDiS，采用变分上下文调整方法削弱上下文混杂效应以还原真实用户偏好因果关系。同时，CoDiS 结合专家隔离与选择策略化解域间梯度冲突，并引入变分对抗解耦模块彻底分离域共享与域特定偏好表征。在三个真实世界数据集上的广泛实验表明，CoDiS 的推荐表现均以统计显著优势持续超越现有 SOTA CDSR 基线模型。

- **[Robust Post-Training for Generative Recommenders: Why Exponential Reward-Weighted SFT Outperforms RLHF](https://arxiv.org/abs/2603.10279)** — `📎 Adjacent` · 🏛️ `2026-03-10` · `arXiv:2603.10279` · _Stanford University · Meta · Netflix_
  <br>生成式推荐后训练受困于 RLHF 的 reward hacking、离线 RL 缺失倾向得分及在线交互不可行。该研究采用权重为 `exp(r/λ)` 的指数奖励加权 SFT 直接优化观测奖励，无需奖励模型即可实现全离线鲁棒对齐。作者首次证明噪声奖励下误差仅随目录规模对数增长的策略提升界，并揭示温度 `λ` 对鲁棒性权衡的量化控制。在四个数据集上对比四类基线，该方法均稳定优于 RLHF 方案。

- **[Contrastive Learning for Diversity-Aware Product Recommendations in Retail](https://arxiv.org/abs/2602.08886)** — `📎 Adjacent` · 🏛️ `2026-02-09` · `arXiv:2602.08886` · _University of Amsterdam (UvA)_
  <br>大规模在线零售推荐常受困于长尾分布与目录曝光不足，导致少数热门商品长期主导推荐结果。针对宜家零售（IKEA Retail）现有数字化推荐链路，该研究将对比学习与精心筛选的负采样策略相结合，以在不损伤推荐质量的前提下抑制流行度偏差。离线与在线评估结果共同表明，该方法显著提升了商品目录覆盖率与推荐多样性，同时保持了强劲的推荐准确性。

- **[The Unfairness of Multifactorial Bias in Recommendation](https://arxiv.org/abs/2601.12828)** — `📎 Adjacent` · 🏛️ `2026-01-19` · `arXiv:2601.12828`
  <br>推荐系统中流行度偏差与正向偏差的耦合效应（多因素偏差）对曝光公平性的影响尚待明晰。仿真分析揭示，正向偏差显著聚集于热门物品并进一步加剧其过度曝光。为此，论文引入基于百分位的评分变换作为轻量级数据预处理手段。横跨四个数据集与六类算法的实验表明，该方法几乎不损精度即改善了曝光公平性，接入后处理管线亦能同步提升公平效果与计算效率。

- **[A Causal Information-Flow Framework for Unbiased Learning-to-Rank](https://arxiv.org/abs/2601.05590)** — `📎 Adjacent` · 🏛️ `2026-01-09` · `arXiv:2601.05590`
  <br>现有无偏排序学习（ULTR）多依赖倾向估计纠偏单一位置偏差，难以量化残余偏差或应对多偏差耦合。论文结合结构因果模型（SCM）与信息论构建因果排序框架：以 SCM 刻画点击生成识别真实相关性，用条件互信息度量偏差泄漏并作为解耦正则项纳入训练，同时引入双重稳健估计器确保可靠风险估计。标准基准实验表明，该方法在位置与信任偏差强交互场景下有效减少偏差泄漏并提升排序效果。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（30 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[HabitSim: Habit-Aware LLMs for User Simulation in Short-Video Recommendation](https://arxiv.org/abs/2612.21573)** — `🤖 Core-Agent` · 🏛️ `2026-12-14` · `arXiv:2612.21573` · _USTC · Renmin University of China (RUC) · Kuaishou_
  <br>现有基于 LLM 的短视频 User Simulator 仅建模物品级或单会话响应，忽视了用户跨会话消费强度的持久惯性。基于经济学习惯形成理论，HabitSim 构建融合会话内凹型满足效用与历史习惯存量奖励的代理回报，配合多任务去噪模块校准噪声点击与完播反馈并加权插值群体与个体参数，随后以 SFT 初始化并用 GRPO 优化会话级观看时长轨迹。在两个真实数据集上，HabitSim 在视频级、会话级及分布指标上全面超越传统时长预测与代表性 LLM 模拟器。

- **[Experience-Driven Online Learning for Agentic Recommender Systems](https://arxiv.org/abs/2611.36008)** — `🤖 Core-Agent` · 🏛️ `2026-11-26` · `arXiv:2611.36008` · _Griffith University · Chongqing University · University of Queensland (UQ)_
  <br>现有基于 LLM 的 Agentic 推荐系统多依赖离线历史训练或标量奖励优化，难以在部署后持续吸收交互中蕴含的丰富结构化反馈以适应演化偏好。OEAR 提出在线经验驱动学习框架，将运行时交互轨迹提炼为可迁移经验作为中间知识载体，并通过 On-Policy 经验蒸馏将其内化至 Agent 骨干；更新后的 Agent 产生新轨迹用于迭代监督，形成交互-学习闭环。在三个基准上的实验表明，OEAR 在推荐与用户模拟任务中均持续优于基线且随轮次递进提升。

- **[SimRec: Learning to Search, Ask, and Recommend from Simulated Interaction](https://arxiv.org/abs/2611.15426)** — `🤖 Core-Agent` · 🏛️ `2026-11-11` · `arXiv:2611.15426` · _Zhejiang University (ZJU) · Tsinghua University · Hikvision_
  <br>工具增强推荐 Agent 常依赖手工工作流或局部优化，难以联合习得完整的搜索、提问与推荐策略。SimRec 引入任务锚定 User Simulator 提供逐次推荐反馈，配合训练期目标注入缓解大目录稀疏命中问题，利用 GRPO 对包含检索质量、合法 Tool Use 与最终命中的完整交互轨迹进行强化学习优化。在 ESCI 与 Amazon C4 上，SimRec 将 Qwen3-4B 的 NDCG@100 分别从 32.23% 与 22.94% 提至 35.42% 与 24.72%，显著超越更大参数免训练模型。

- **[PMRecBench: A Benchmark for Personalization in Recommendation Agents under Multimodal Queries](https://arxiv.org/abs/2611.06349)** — `🤖 Core-Agent` · 🏛️ `2026-11-04` · `arXiv:2611.06349` · _University College London · University of Amsterdam (UvA)_
  <br>多模态查询下的个性化推荐 Agent 需同时满足视觉指定需求与历史用户偏好，但现有基准要么仅含纯文本查询，要么未结合真实用户历史检验个性化。PMRecBench 覆盖服饰与电影两类场景的 510 条图文查询与真实历史，通过关联真实交互的参考图和包含“偏好匹配但违规”与“合规但低偏好”物品的诊断候选池，解耦评测需求理解与偏好遵循能力。实验揭示了个性化失衡现象：引入多模态查询虽提升整体排序却削弱了偏好遵循，且仅靠更强商用骨干无法解决。

- **[$τ$-Rec-Books: A Disclosure-Controlled Benchmark for Requirement Elicitation in Agentic Recommender Systems](https://arxiv.org/abs/2611.04459)** — `🤖 Core-Agent` · 🏛️ `2026-11-03` · `arXiv:2611.04459` · _Princeton University_
  <br>对话式推荐 Agent 需在交互中逐步挖掘用户未明说的约束条件，但现有评测难以隔离需求揭示时机对策略的影响。$\tau$-Rec-Books 基于 2 万本 Wikidata 图书构建 450 个任务，在固定请求下设置全揭示 (volunteer)、半揭示 (mixed) 与隐藏 (hidden) 三种模式，利用规则型模拟用户与元数据校验器实现无 LLM 裁判的客观评测。跨四个 Agent 与两类检索接口的实验显示平均成功率从 0.975 骤降至 0.756 与 0.283，揭示出 Agent 普遍存在不主动提问及未试探即直接推荐的严重缺陷。

- **[Towards Fast Domain Adaptation and Fine-Grained User Simulation for Evaluating Conversational Recommender Systems](https://arxiv.org/abs/2606.22803)** — `🤖 Core-Agent` · 🏛️ `2026-06-22` · `arXiv:2606.22803` · _Renmin University of China (RUC) · Huawei_
  <br>现有基于 LLM 的 CRS User Simulator 存在跨域适应难、风格与动态偏好建模弱及评测效度不足的瓶颈。AdaptSim 通过自动提示生成与开放动作机制提升跨域灵活性，并借助“think-then-respond”策略实现细粒度风格控制。此外，框架引入基于 BFS 的轮次级成对比较以评估系统鲁棒性。三领域四 LLM 实验表明，其生成对话逼真且评测高效可靠。

- **[RecRM-Bench: Benchmarking Multidimensional Reward Modeling for Agentic Recommender Systems](https://arxiv.org/abs/2605.11874)** — `🤖 Core-Agent` · 🏛️ `2026-05-12` · `arXiv:2605.11874` · _Fudan University · Meituan · Nankai University (+2)_
  <br>现有 Agentic 推荐的 RL 优化仅依赖单一终局奖励，忽视中间能力且缺评测基准。作者构建超百万条样本的 RecRM-Bench，涵盖指令遵循、事实一致性、查询-物品相关及细粒度行为预测四维评估。基于该基准，论文还提出了多维奖励模型构建框架与混合奖励函数，为研发高可靠 Agentic 推荐系统奠定基础。

- **[PIRA-Bench: A Transition from Reactive GUI Agents to GUI-based Proactive Intent Recommendation Agents](https://arxiv.org/abs/2603.08013)** — `🤖 Core-Agent` · 🏛️ `2026-03-09` · `arXiv:2603.08013` · _Nankai University · Huawei_
  <br>现有 GUI Agent 依赖显式指令呈被动模式，难从嘈杂交织的长程屏幕视觉流中主动预判意图。作者构建面向弱监督连续视觉输入的 PIRA-Bench 基准，以交织意图与多画像轨迹评测 MLLM 的事件捕捉与偏好拟合能力。论文同步提出记忆感知状态追踪基线 PIRF，辅助 MLLM 管理多线程并过滤误导视觉信息，为主动式 GUI 助手奠基。

- **[PersonaAct: Simulating Short-Video Users with Personalized Agents for Counterfactual Filter Bubble Auditing](https://arxiv.org/abs/2601.22547)** — `🤖 Core-Agent` · 🏛️ `2026-01-30` · `arXiv:2601.22547` · _Chinese Academy of Sciences (CAS)_
  <br>短视频气泡审计成本高，现有文本模拟器个性化弱、保真度低。PersonaAct 经行为分析与结构化访谈生成画像，并基于多模态观测通过 SFT 与 RL 训练智能体。审计以多样性与逃逸潜力测度气泡广深度，显著优于通用 LLM。实验发现交互会收窄内容而 Bilibili 逃逸潜力最强，团队同步开源了数据集与代码。

- **[SimInter: Evidence-Grounded User Simulation with Interview-Based Profile Enrichment for Conversational Recommender Systems](https://arxiv.org/abs/2610.18308)** — `🤖 Core-Agent` · `2026-10-13` · `arXiv:2610.18308` · _University of Tehran · Institute for Research in Fundamental Sciences_
  <br>现有对话推荐中的 LLM User Simulator 多依赖显式评分与人口统计信息，难以刻画决策风格、细粒度偏好与领域专业度等隐性行为特征。SimInter 基于用户统计画像与历史对话证据，通过双 LLM 智能体开展合成访谈以主动挖掘隐性特征，并引入轮次级审计智能体在画像增强前拦截捏造与刻板印象。在 ReDial 电影推荐模拟中，SimInter 显著提升了用户偏好表达的多样性（属性熵由 0.859 升至 1.619），且在与 KBRD、UniCRS 交互时仍保持显著优势。人工评测显示，94.3% 的增强属性获证据支持，且审计员的二元过滤决策与人类判断一致率达 95.2%。

- **[RealWorldShop: Benchmarking and Improving Conversational Shopping Agents in Real-World E-commerce](https://arxiv.org/abs/2609.38974)** — `🤖 Core-Agent` · `2026-09-30` · `arXiv:2609.38974`
  <br>真实电商导购要求系统支持会话级动态决策（如约束修订与多目标协调），而现有基准多偏重结果或单步执行评测，忽略了对演化决策过程的考察。研究团队构建了基于 328 万真实商品的 REALWORLDSHOP 基准，包含结构化购物回合与受控 User Simulator，揭示出现有系统在模糊意图与组合购物下易出现状态追踪失效和约束更新偏差。针对上述痛点，论文提出具备显式状态管理、导购流程控制、目录锚定检索与运行时护栏的 REALSHOP_AGENT 框架。实验表明，REALSHOP_AGENT 在 REALWORLDSHOP 基准上稳定优于强力基线模型。

- **[RecToolBench: Benchmarking Recommendation-Specific Tool Orchestration under Fuzzy User Intent](https://arxiv.org/abs/2609.30717)** — `🤖 Core-Agent` · `2026-09-25` · `arXiv:2609.30717`
  <br>Agentic 推荐常借助外部工具解析意图，但现有基准多假设指令明确且调用孤立，缺乏模糊意图下的工具编排测评。RecToolBench 基于 MCP 构建了涵盖 3 个领域、13 个服务器、32 种工具及逾 1,200 个可执行任务的基准，覆盖单步、并行、串行及混合编排模式。研究通过“合成—模糊化—评判”流水线构建模糊任务，并结合规则校验与细则化 LLM 评估智能体轨迹。主流模型评测显示，语法正确的 Tool Use 并不代表推荐成功，模型在语义参数接地与多步证据整合上仍面临显著瓶颈。

- **[PersonaMem-v3: Toward Omni-Platform Personal Intelligence for Holistic User Understanding, Recommendation, and Agentic Tasks](https://arxiv.org/abs/2608.21381)** — `🤖 Core-Agent` · `2026-07-16` · `arXiv:2608.21381` · _University of Pennsylvania · MIT_
  <br>现有系统多局限于单应用个性化，跨平台全局理解与避免过度个性化仍缺乏评测。为此，作者基于超百万条真实交互历史构建了全平台个人智能基准 PersonaMem-v3，模拟跨社媒、聊天、日历与 AI 伴侣的时序数字世界。该基准融合心理学与行为理论，统一评测个性化、LLM 推荐、主动服务、Tool Use 与时空推理能力。它系统检验 Agent 跨平台推理、社媒重排、自然语言可控性及适时克制个性化的表现。

- **[Beyond expert users: agents should help users construct preferences, not just elicit them](https://arxiv.org/abs/2606.30863)** — `🤖 Core-Agent` · `2026-06-29` · `arXiv:2606.30863`
  <br>现有 Agent 常假定用户偏好已成型而仅靠澄清提问引导，忽视了用户因缺乏领域知识难以表述偏好的困境。作者借鉴信息经济学理论提出用户偏好建构模型 CoPref，并构建交互式推荐基准 CoShop，考察 Agent 能否通过示例与解释帮用户形成偏好。对五个前沿模型的评测表明，经五轮交互后仍无模型准确率超 56%。分析指出，失败根源并非检索物品能力不足，而是对话未能有效拓展用户对自身需求的认知。

- **[RecoAtlas: A Benchmark and RL Environment for LLM Recommendation Agents Optimizing Set-Level Utility](https://arxiv.org/abs/2605.18805)** — `🤖 Core-Agent` · `2026-05-11` · `arXiv:2605.18805` · _Criteo_
  <br>现有 LLM 推荐评测多局限于小规模重排或文本语义合理性，缺乏面向真实行为集合效用的训练与评估环境。作者构建基准与 RL 环境 RecoAtlas，提供检索、互补及多样性购物工具，驱动 Agent 生成结构化推荐报告。其基于真实行为参考集支持精确恢复评测，并训练组合级奖励函数用于 RL 策略优化。受控实验表明，性能随模型容量、测试时计算与工具强度而扩展，且单纯语义合理无法等价于行为效用。

- **[Prompt Optimization for User Simulation in Conversational Recommender Systems: A Multi-Objective Framework](https://arxiv.org/abs/2607.00010)** — `🤖 Core-Agent` · `2026-05-08` · `arXiv:2607.00010` · _Monash University_
  <br>对话式推荐（CRS）因真人评测成本高及隐私限制导致训练数据匮乏，而现有 LLM User Simulator 普遍存在正向偏差、数据泄露、行为多样性不足及依赖人工设计提示词等弊端。为此，作者提出一种面向 CRS 用户模拟器的多目标自动提示词优化框架，无需繁琐人工调参即可协同抑制上述多项缺陷。多种提示词设定下的实验结果表明，该框架生成的模拟交互在行为分布上显著优于基线方法，与真实人类交互模式实现更高度的对齐。

- **[Decision-aware User Simulation Agent for Evaluating Conversational Recommender Systems](https://arxiv.org/abs/2605.05250)** — `🤖 Core-Agent` · `2026-05-05` · `arXiv:2605.05250`
  <br>现有 CRS User Simulator 缺乏内部决策建模，面对选择过载很少表现犹豫或推迟，导致接受率虚高。为此，作者提出理论驱动的模拟框架 Hesitator，设计模块化 Decision Module 将效用评估选品与过载感知的最终承诺决策相分离。跨多类模拟框架、领域、销售模式及 LLM 基座的实验证明，集成该模块能有效缓解选择过载下的行为失真。此外，Hesitator 还成功复现了心理经济学中的人类决策模式。

- **[AutoPKG: An Automated Framework for Dynamic E-commerce Product-Attribute Knowledge Graph Construction](https://arxiv.org/abs/2604.16950)** — `🤖 Core-Agent` · `2026-04-18` · `arXiv:2604.16950`
  <br>电商商品属性抽取长期受困于本体不一致、不完整及高维护成本。作者提出 Multi-Agent LLM 框架 AutoPKG，基于多模态商品内容按需归纳类目与属性键、抽取图文属性值，并由中心决策 Agent 维护全局规范动态知识图谱。在 Lazada 目录（类目 WKE 达 0.953）及三个公开基准上验证有效，公开集精确匹配 F1 提升 0.152。线上 A/B 测试显示，其生成属性带动徽章、搜索与推荐 GMV 分别增长 3.81%、5.32% 与 7.89%。

- **[DialBGM: A Benchmark for Background Music Recommendation from Everyday Multi-Turn Dialogues](https://arxiv.org/abs/2604.07895)** — `🤖 Core-Agent` · `2026-04-09` · `arXiv:2604.07895` · _Sungkyunkwan University_
  <br>面向无显式音乐描述的自然对话自动匹配背景音乐（BGM）仍属空白领域。为此，作者定义对话条件 BGM 推荐任务并发布基准 DialBGM，涵盖 1,200 段日常多轮对话及基于相关性、非侵入性与一致性的四候选人工排序。零样本评测显示所有音频与多模态 LLM 的 Hit@1 均不足 35%（Kendall's τ_b < 0.4）。在三类 MLLM 上加装轻量监督打分头后效果普遍改善，其中两类在对话划分下达到 0.49–0.52 Hit@1。

- **[User Simulator-Guided Multi-Turn Preference Optimization for Reasoning LLM-based Conversational Recommendation](https://arxiv.org/abs/2604.03671)** — `🤖 Core-Agent` · `2026-04-04` · `arXiv:2604.03671` · _HUST_
  <br>对话推荐历史常呈稀疏状态，而现有 LLM User Simulator 因缺乏真实偏好标签易出现反馈偏差与多轮误差累积。为此，作者提出用户模拟器引导的多轮偏好优化框架 SMTPO。该框架先以多任务 SFT 提升模拟器反馈对齐度，随后对推理型 LLM 推荐器经 SFT 学习偏好推理，再结合细粒度奖励强化学习渐进对齐真实兴趣。公开数据集上的广泛实验证实了 SMTPO 的推荐有效性及跨场景迁移能力。

- **[Shopping Companion: Benchmarking and Training LLM Agents for Long-Horizon Preference-Grounded E-Commerce Tasks](https://arxiv.org/abs/2603.14864)** — `🤖 Core-Agent` · `2026-03-16` · `arXiv:2603.14864`
  <br>电商 LLM Agent 在长程对话中捕获用户偏好时，受限于基准缺失与细粒度监督信号不足。论文构建涵盖 120 万余真实商品的跨会话基准 Shopping Companion Bench，定位出偏好幻觉级联与属性核验不足两类主因，并设计免标注的 tool-wise 过程奖励为每次工具调用提供监督以缓解奖励稀疏。实验显示即便 GPT-5 在该基准成功率仍低于 70%，而据此微调的 4B 轻量模型在偏好捕获与任务表现上持续超越强基线。

- **[ConvApparel: A Benchmark Dataset and Validation Framework for User Simulators in Conversational Recommenders](https://arxiv.org/abs/2602.16938)** — `🤖 Core-Agent` · `2026-02-18` · `arXiv:2602.16938`
  <br>基于 LLM 的 User Simulator 常因存在严重“真实感鸿沟”而导致由此优化的对话系统难以泛化至真实场景。论文发布人机对话数据集 ConvApparel，采用“好/坏”双推荐器采集协议覆盖多元体验并附带第一人称满意度标注，同时构建融合统计对齐、拟人度评分与反事实验证的评估框架。实验揭示所有模拟器均存在明显真实感鸿沟，但数据驱动型模拟器整体优于提示词基线，且在反事实场景下能更真实地适应未见行为。

- **[Less is More: Benchmarking LLM Based Recommendation Agents](https://arxiv.org/abs/2601.20316)** — `🤖 Core-Agent` · `2026-01-28` · `arXiv:2601.20316` · _University of California, Santa Cruz · Georgia Institute of Technology_
  <br>业界在部署基于 LLM 的推荐系统时普遍假设更长的历史交互上下文能带来更优预测效果，但缺乏系统验证。论文在 REGEN 数据集上针对 GPT-4o-mini、DeepSeek-V3、Qwen2.5-72B 与 Gemini 2.5 Flash 开展了 5 至 50 条历史长度的受试者内基准评测，同时分析了各服务商延迟模式。结果显示增加历史长度并未提升质量（分数均在 0.17–0.23 区间），采用 5–10 条记录即可在不损质量的前提下降低约 88% 的推理成本。

- **[FaithProfile-Bench: Benchmarking Faithfulness in LLM-Generated Natural-Language User Profiles for Recommendation](https://arxiv.org/abs/2612.28814)** — `📎 Adjacent` · 🏛️ `2026-12-17` · `arXiv:2612.28814`
  <br>LLM 生成的自然语言用户画像常仅依赖下游任务效用间接评估，缺乏对事实依据与兴趣动态演变准确性的直接核验。论文构建证据锚定的评测基准 FaithProfile-Bench，包含 10 个 LLM 在三个数据集生成的 1,021 份画像及静/动态错误分类标注，并设计反事实评估器 CTF 通过对比原始与时序反转历史检验动态声明一致性。实验发现现有评估器迁移能力差，而该基准与 CTF 为提升画像忠实度提供了有效诊断工具。

- **[LQ-Rec: Late Quantization for Sequential Recommendation](https://arxiv.org/abs/2611.25256)** — `📎 Adjacent` · 🏛️ `2026-11-18` · `arXiv:2611.25256` · _Toyota Motor North America · UC San Diego (UCSD)_
  <br>自回归生成式检索虽利于冷启动与存储压缩，但存在结构性扩展瓶颈：延长 `Semantic ID` 虽能降低量化误差，却会导致排序质量下降和二次方级内存开销。为此，该研究提出非自回归范式 `Late Quantization`（`LQ-Rec`），将离散化限定在输出侧，使编码器与打分规则运行于连续空间，而物品通过端到端训练的残差量化器生成 `Semantic ID` 存储匹配。该架构支持加性误差分解与成对排序定理，联合界定了量化引起的排序退化。在四个公开基准上，`LQ-Rec` 使排序质量随 `Semantic ID` 长度单调提升，且支持免重训的任意时刻压缩与更优的泛化表现。

- **[OpticalRec: Unified Optical Vision-Language Representation for Multimodal Recommendation](https://arxiv.org/abs/2610.05432)** — `📎 Adjacent` · 🏛️ `2026-10-04` · `arXiv:2610.05432` · _UC San Diego (UCSD) · Alibaba Group · UIUC (+3)_
  <br>主流多模态推荐系统通常独立编码视觉与文本模态后再行僵化晚期融合，割裂了原生跨模态交互并引发语义失真。针对此，论文提出首个面向多模态协同过滤的视觉空间统一编码范式 `OpticalRec`，将物品文本元数据渲染为视觉字形，使图像与文本在视觉编码器感知层原生交互。所得表征随后输入语言解码器语义层，充分释放现代视觉语言模型的双注意力机制，并得到互信息理论分析支撑。作为即插即用模块，`OpticalRec` 在多基准上显著优于强基线，且具备低开销及对字体、配色与排版的强鲁棒性。

- **[Component Benchmark: Hierarchical Model Profiling for Large-scale Recommendation Systems](https://arxiv.org/abs/2609.30656)** — `📎 Adjacent` · 🏛️ `2026-09-25` · `arXiv:2609.30656` · _Meta_
  <br>大规模推荐模型结构高度异构且迭代迅速，现有性能剖析工具仅提供端到端吞吐或算子级追踪，难以将性能瓶颈精准归因于工程人员关注的子模块。为此，论文推出层次化性能剖析系统 `Component Benchmark`（CB），通过可扩展的子模块基准测试与插件架构独立刻画各层级子模块表现，并提供树状交互式可视化界面。该系统面向日均吞吐千亿样本、运行于数千 GPU 的 TB 级推荐模型提供精细化硬件执行视图。在常见开源模型及实际工业场景中的应用证实，`CB` 有效加速了现代推荐模型的性能分析与优化。

- **[An Empirical Evaluation of Cross-City POI Recommendation on a Large-Scale Benchmark](https://arxiv.org/abs/2608.27840)** — `📎 Adjacent` · 🏛️ `2026-08-28` · `arXiv:2608.27840` · _UNSW Sydney · HKUST · University of Amsterdam (UvA)_
  <br>跨城 POI 推荐长期受限于数据规模，早期小规模基准上的结论在全球覆盖、低跨区重合度及大词表场景下是否成立尚不明确。论文基于大规模基准 Trip World 对现有代表性跨城 POI 推荐方法及智能体探索方案进行了系统性实证重估。评测揭示了三项核心瓶颈：家乡感知模型更依赖目的地先验而非用户跨城偏好迁移；精度-效率权衡在大规模下恶化，最简模型反而表现居前；现有语义元数据融合机制收效甚微，且直接迁移的智能体方法甚至弱于流行度先验。结果表明未来跨城推荐亟需针对偏好迁移、语义落地及未知目的地规模化推理的专项设计。

- **[VirtualMLE: A Virtual ML Engineer that Optimizes Sequential Recommenders](https://arxiv.org/abs/2606.03221)** — `📎 Adjacent` · 🏛️ `2026-06-02` · `arXiv:2606.03221` · _Tsinghua University · BUPT_
  <br>序列推荐（SR）在新数据集上的模型调优仍高度依赖工程师的人工试错，难以高效复用经验。为此，作者提出 LLM 智能体框架 VirtualMLE，将推荐优化组织为执行、反思与记忆更新的闭环流程。每次试验后，智能体会显式分析观测结果，并将精炼的启发式反馈存入分层记忆系统。在三个 Amazon 数据集上结合 SASRec 与 HSTU 的实验表明，该框架仅需更少试验即可达到优异推荐效果，且历史认知摘要能显著加速跨数据集搜索。

- **[ALPBench: A Benchmark for Attribution-level Long-term Personal Behavior Understanding](https://arxiv.org/abs/2602.03056)** — `📎 Adjacent` · 🏛️ `2026-02-03` · `arXiv:2602.03056` · _Kuaishou_
  <br>利用 LLM 的推理与泛化能力精准捕捉用户长期行为偏好亟需系统化评测，为此论文构建了属性级长期个人行为理解基准 ALPBench。不同于面向具体物品或显式需求的评测，ALPBench 将长期历史行为表示为自然语言序列，要求模型预测用户感兴趣的多属性组合，从而支持对新物品的真值评估与可解释推理。该基准揭示了当前 LLM 在长序列下捕捉复杂多属性交互仍面临严峻挑战。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（33 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[ANTIDOTE: A Defense Harness for Retrieval Diversification and Evidence Consolidation in Agentic Recommender Systems](https://arxiv.org/abs/2611.40294)** — `🤖 Core-Agent` · 🏛️ `2026-11-30` · `arXiv:2611.40294` · _Fudan University_
  <br>依托外部检索与评论证据的检索-重排推荐 Agent 面临检索多样性不足限制特征覆盖与重排阶段易受主观文本注入操纵两大隐患。作者构建 ARSBench 基准揭示上述失效模式，并提出防御框架 Antidote：通过 Forage 模块探测局部欠代表特征以拓宽候选曝光，利用 Sieve 模块整合有属性支撑的论断以抑制评论堆砌导致的排名操纵。在基础 LLM 与四类 Agentic 推荐器上的实验证明，Antidote 既提升了检索多样性与推荐质量，又有效抵御了文本注入攻击。

- **[Reflection Is Not Always Worth It: Budgeted Reflection Allocation for Recommendation Agents](https://arxiv.org/abs/2611.19847)** — `🤖 Core-Agent` · 🏛️ `2026-11-15` · `arXiv:2611.19847` · _University of British Columbia · Hong Kong Polytechnic University (PolyU) · HKUST (+3)_
  <br>针对推荐 Agent 中不必要的 LLM 反思开销问题，BRAVE 通过有预算的训练期反思分配在保持全库排序与推理重排能力的同时降低计算成本，且不引入额外用户数据或 LLM 暴露。研究剖析了预算分配不当可能削弱稀疏、小众或欠代表用户个性化及物品曝光的风险，并提出部署审计、基于任务侧排序证据而非敏感属性分配及保留随机或公平性兜底覆盖等缓解策略，同时沿用最小化文本传输与标识符匿名等隐私规范保障其负责任部署。

- **[Toward User-Centered Agentic Recommendation: When Does Platform Competition Benefit Users?](https://arxiv.org/abs/2611.04203)** — `🤖 Core-Agent` · 🏛️ `2026-11-03` · `arXiv:2611.04203` · _Tsinghua University · Tencent_
  <br>传统推荐系统局限于各自平台目录，限制了用户跨平台获取高价值资源。研究提出以用户为中心的 Agentic Recommendation 范式，将用户 Agent 比选竞争平台推荐建模为重复博弈，平台策略性修饰描述而用户 Agent 仅凭已消费反馈评估其可信度。理论分析界定了线性交互预算下保障更高平均福利的条件，说明可信度评估可抑制夸大宣传。合成与 Amazon 市场实验表明，该评估能提升有限时域效用，具体收益受市场规模与机制参数影响。

- **[EvoRec: A Unified Self-Evolving Agentic Recommender with Dynamic Reflection Trees](https://arxiv.org/abs/2611.01977)** — `🤖 Core-Agent` · 🏛️ `2026-11-01` · `arXiv:2611.01977` · _Kuaishou_
  <br>传统推荐受限于固定级联流程，现有 Agentic 推荐亦缺乏端到端决策控制与系统性反思。EvoRec 由 Need Agent 融合多级记忆推断需求、Planning Agent 动态分配检索预算与工具并设定融合权重，再由 Acting Executor 执行记录。收到反馈后，Dynamic Reflection Tree 定位失误并经回放验证修正，提炼跨用户复用策略以实现免参数持续演化。快手本地生活广告离线 Hit@50 提升 15.7%，七日线上 A/B 测试收入与 CTCVR 分别提升 4.6% 和 3.5%。

- **[AutoRSE: Evaluating LLM Agents as Recommendation Engineers for Self-Evolving Recommender Systems](https://arxiv.org/abs/2610.37228)** — `🤖 Core-Agent` · 🏛️ `2026-10-27` · `arXiv:2610.37228` · _USTC · National University of Singapore (NUS)_
  <br>将 LLM Agent 作为推荐系统工程师（RSE-Agents）自动改进算法虽具潜力，但因缺乏统一评测框架与轨迹分析，其能力边界尚不明确。研究构建覆盖六个工业级推荐任务的评测基准 AutoRSE，系统测试了三款前沿 LLM 在三种主流 Agent 脚手架下的表现。轨迹分析揭示当前 RSE-Agents 偏向工程调优而非算法创新，增益多来自调参、训练策略与模型集成。实验显示其在五项任务上平均相对提升骨干模型 16.1%，且注入外部创意后收益显著扩大，印证创意生成是当前核心瓶颈。

- **[TGR-EvoDAG: A DAG-based Multi-Agent Code Evolution Framework for Generative Recommendation on Tencent](https://arxiv.org/abs/2610.32326)** — `🤖 Core-Agent` · 🏛️ `2026-10-23` · `arXiv:2610.32326` · _Hong Kong Polytechnic University (PolyU) · Tencent · McGill University_
  <br>针对生成式推荐（GR）的模块级联流水线，现有递归自改进方法存在忽视阶段重训开销的成本盲区与否定短期回退创新的短视评估。TGR-EvoDAG 将代码演化建模为有向无环图（DAG）以维护多分支并融合互补创新，统一搜索与 GR 诊断反馈。框架引入阶段感知成本规划优化 GPU-hour 预算，并通过主动下游协同适配跨越上游改动引发的暂时退化。该框架在 Amazon 数据集使离线指标最高提升 37.4%、Agent4Rec 模拟满意度提升 19.7%，并在腾讯商业媒体平台取得离线 Hit@1 提升 12.16% 与线上 CTR 显著增长 0.40%。

- **[Personal-Agent Mediated Recommendation with Cross-Platform User History](https://arxiv.org/abs/2610.07588)** — `🤖 Core-Agent` · 🏛️ `2026-10-06` · `arXiv:2610.07588` · _UC San Diego (UCSD) · Meta_
  <br>个人 Agent 介导推荐利用跨平台历史重排平台候选集，但因平台排序蕴含个人 Agent 不可见的群体证据，如何权衡“有益挽救”与“有害覆盖”极具挑战。研究构建包含可控信息边界与真实跨平台测试的 MediateRec 基准，并提出 Personal Attribution Mediation Optimization (PAMO) 方法。PAMO 反事实掩码跨平台历史以估计个人归因支持度，在平台相对价值下界约束下重新分配优势质量并保持局部最优性。实验显示即便强商业 LLM 仍存在明显有害覆盖，而 PAMO 在已见/未见平台及真实测试中均稳定优于纯结果 RL 基线。

- **[VirusCascade: Hijacking Collaborative Reflection in LLM-Powered Recommender Agents](https://arxiv.org/abs/2609.38270)** — `🤖 Core-Agent` · 🏛️ `2026-09-29` · `arXiv:2609.38270` · _Nanyang Technological University (NTU)_
  <br>LLM 驱动的 Agentic 推荐系统（LLM-ARS）通过协同反思动态更新记忆，却易遭恶意证据注入经“反思洗白”转化为合法偏好并跨 Agent 传播，形成协同反思劫持风险。研究先通过漏洞分析揭示反思持久性与跨 Agent 传播两大可利用属性，继而提出首个黑盒定向推广攻击框架 VirusCascade。该框架联合塑造语义与结构攻击面，诱导目标物品被自然合理化为符合广泛偏好的选项并占据系统级级联传播位置。在四个真实数据集与多种架构上，VirusCascade 在隐蔽约束下取得平均 0.384 的 E@20 定向曝光率，领先最强基线 0.185。

- **[Self-Evolving Memory for Generative Recommendation](https://arxiv.org/abs/2609.15598)** — `🤖 Core-Agent` · 🏛️ `2026-09-14` · `arXiv:2609.15598`
  <br>生成式推荐在利用流式交互持续重训或蒸馏演化时，异构用户偏好共同优化于完全共享的自回归参数空间，易引发主导模式压制弱势偏好的“演化冲突”。研究提出自演化记忆范式并凝练隔离记忆、强化演化与可扩展应用三项原则，据此构建以稀疏 Key-Value 记忆层为核心的 LION 框架。LION 通过稀疏记忆激活隔离不同行为模式的演化路径，并结合巩固损失（consolidation loss）强化持续适配中对弱势动态偏好的学习。多个真实数据集在按周期评测、用户/物品分组及收敛分析等持续演化设定下验证了 LION 的有效性。

- **[Auto-RecSys: Harnessing Autonomous Research Agents for Industry-Scale Recommender System](https://arxiv.org/abs/2609.10922)** — `🤖 Core-Agent` · 🏛️ `2026-09-10` · `arXiv:2609.10922` · _UIUC_
  <br>将自动科研 Agent 扩展至工业级推荐模型时，面临数日级训练长反馈周期以及复杂配置与易碎基础设施带来的可靠执行挑战。Auto-RecSys 通过分布式异步并行实验、跨服务器中心化持久记忆以及自然语言技能与确定性脚本分离的架构应对上述难题。系统进一步引入双环自演化机制，由执行演化环路沉淀模型专属操作手册（playbook），并由创意演化环路依据实验反馈持续激发后续假设生成。在推荐模型上的评估显示，随着操作手册不断成熟，Auto-RecSys 显著压缩了单轮实验耗时并提升了执行可靠性。

- **[EvoReason: Self-Evolving Reasoning Primitive-Guided On-Policy Distillation for Latent Reasoning in Generative Recommendation](https://arxiv.org/abs/2607.29010)** — `🤖 Core-Agent` · 🏛️ `2026-07-31` · `arXiv:2607.29010` · _Kuaishou · Shenzhen University_
  <br>面向延迟敏感生成式推荐的潜空间推理常直接蒸馏原始 CoT 轨迹，但推荐推理中的冗余表达与不稳定路径制约了潜表示的可迁移性。为此，论文提出自演化潜空间推理框架 EvoReason，先从高质量 Agentic 推荐轨迹中提取可复用推理原语作为伪工具，引导教师模型生成低冗余且一致的结构化 CoT 监督。在优化阶段，框架通过原语引导的策略内蒸馏（on-policy distillation）实现闭环协同演化，依据学生潜空间推理结果动态精炼显式推理监督，从而实现更对齐的 CoT 指导与更高效的推理迁移。

- **[RecHarness: A Bandit-Routed Agentic Harness for Self-Evolving Recommender Systems](https://arxiv.org/abs/2607.29241)** — `🤖 Core-Agent` · 🏛️ `2026-07-31` · `arXiv:2607.29241` · _Georgia Institute of Technology · Kuaishou_
  <br>推荐模型优化高度依赖人工试错，而完全由 LLM 同时决定修改方向与具体假设在有限预算下易致搜索不稳定。RecHarness 将优化解耦为两步：先由 Bandit 路由器依据历史验证反馈选择修改方向，再由 LLM 在该方向内生成具体假设与可执行代码编辑。为防陷入局部停滞，框架引入跳转盆地（jump-basin）机制在编辑停滞时激活结构性跳跃臂以支撑长程探索。多任务与骨干模型评测验证其优于纯 LLM 搜索，在大规模短视频广告平台 7 天线上 A/B 测试中带来 ADVV 提升 2.084%、收入提升 0.534% 与曝光提升 0.559%。

- **[The User Asks, Platforms Compete: How Agentic Recommendation Markets Take Shape](https://arxiv.org/abs/2607.25253)** — `🤖 Core-Agent` · 🏛️ `2026-07-28` · `arXiv:2607.25253` · _Tsinghua University · Tencent_
  <br>LLM 用户代理催生了“用户先提需求、平台竞争注意力”的 Agentic 推荐市场，但更广的候选接入能否有效转化为用户福利尚不明确。研究在三个商品领域开展受控 LLM 实验，探究用户 Agent 如何在更广候选池下调控访问、注意力与平台问责。实验发现竞争诱发平台策略性博弈，选择性正面解释占据 73%–78% 的首位排序；当用户 Agent 将平台行为与后续反馈关联后，该比例降至 36%–41% 且购买概率提升。这表明用户 Agent 不仅是排序器，设计此类市场需将访问权、注意力与问责作为联合机制设计问题协同考量。

- **[Position: Recommender Systems Should Move Beyond Platform-Centric Ranking toward Personal Agent-Mediated Recommendation](https://arxiv.org/abs/2609.11942)** — `🤖 Core-Agent` · 🏛️ `2026-07-21` · `arXiv:2609.11942` · _University of North Carolina at Charlotte · Tsinghua University · BUPT (+2)_
  <br>传统推荐框架将问题局限于平台侧排序，掩盖了平台在候选准入、证据边界与解释披露上对用户的控制权瓶颈。作为立场论文，作者倡导转向个人 Agent 介导推荐（PAMR）范式，由用户侧个人 Agent 跨分布式信源自主发现、过滤、聚合并治理推荐证据，实现从平台排序到用户侧证据中介的范式转移。论文明确了 PAMR 的定义与边界准则，界定了核心中介决策并提出以中介为中心的评估框架。高难度 Yelp 餐厅推荐概念验证表明，共享 LLM 排序器下信源选择与受控披露可提供最佳效用—可追溯性—曝光—成本权衡点。

- **[SR-Agent: An Experience-Driven Agentic Framework for Post-Ranking Strategy Refinement in E-Commerce Recommendation](https://arxiv.org/abs/2607.17719)** — `🤖 Core-Agent` · 🏛️ `2026-07-20` · `arXiv:2607.17719` · _Kuaishou_
  <br>工业电商推荐中的静态后排策略随线上环境演变易老化降质，人工巡检更新成本高昂，而现有模拟 Agent 亦未打通全自动策略演化闭环。论文提出首个工业落地的后排策略自演化框架 SR-Agent，由 UserSim Agent 巡检发掘差评案例、Analysis Agent 归纳可复用诊断，再经受限策略优化脚手架将诊断映射为带边界约束的操作并由支持可逆回滚的四阶段奖励流水线把关。在快手电商为期一月的线上 A/B 测试中，SR-Agent 推动订单量增长 0.71%、浏览深度提升 0.34% 及点击类目多样性提高 0.48%，同时大幅缩短迭代周期并降低运维成本。

- **[AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems](https://arxiv.org/abs/2606.26859)** — `🤖 Core-Agent` · 🏛️ `2026-06-25` · `arXiv:2606.26859`
  <br>工业推荐迭代长期受限于工程师手工完成假设、改码、发布 A/B 实验与归因的瓶颈，导致创新规模仅随人力线性扩张。论文提出已生产部署的自演化多智能体系统 AgentX，通过 Brainstorm、Developing 与 Evaluation Agent 构成闭环研发引擎，自主生成提案、落地可验证生产代码并执行带护栏否决的安全线上评估。同时，Harness Evolution 层（SGPO）将执行轨迹提炼为语义梯度以持续优化智能体自身。借此，AgentX 以远超人工流程的规模与速率实现推荐实验的自主研发与知识复利。

- **[EvoRec: Self Evolving Agentic Recommender Systems](https://arxiv.org/abs/2606.28368)** — `🤖 Core-Agent` · 🏛️ `2026-06-15` · `arXiv:2606.28368` · _Alibaba Group_
  <br>推荐优化依赖人工试错，现有 LLM Agent 仅作代码翻译且搜索空间受限。Multi-Agent 框架 EvoRec 通过双轨闭环协同进化模型与方法论：Research 与 Code Agent 迭代模型，Skill Evolver 从 Memory 提炼可复用策略。两公开基准与工业集实验显示其离线指标最高提升 5.54%，线上 A/B 测试带来 1.85% 收入与 1.02% CTR 增益。

- **[From Hidden Profiles to Governable Personalization: Recommender Systems in the Age of LLM Agents](https://arxiv.org/abs/2604.20065)** — `🤖 Core-Agent` · 🏛️ `2026-04-22` · `arXiv:2604.20065` · _Fudan University · Microsoft_
  <br>传统个性化依赖平台封闭画像，而 LLM Agent 正重构用户表征的生产与作用方式。本文主张转向可审查、可修订、可迁移的“可治理个性化”新范式。为此，作者系统界定了透明隐私建模、意图对齐、跨领域记忆、可信商业化及权责运营五大研究前沿。文章论证，推荐系统的未来不仅取决于推理精度，更在于让用户实质掌控自身个性化表征。

- **[AgenticRecTune: Multi-Agent with Self-Evolving Skillhub for Recommendation System Optimization](https://arxiv.org/abs/2604.26969)** — `🤖 Core-Agent` · 🏛️ `2026-04-21` · `arXiv:2604.26969` · _Google / DeepMind_
  <br>多阶段推荐系统的配置优化需权衡多目标并适应模型频繁迭代，人工调优成本高昂。AgenticRecTune 基于 Gemini 构建五智能体闭环：Actor 提案，Critic 过滤劣质配置，Online Agent 自主执行 A/B 测试并收集结果。此外，Insight 与 Skill Agent 协同驱动自进化 Skillhub，从历史实验提炼任务机制并持续更新调优技能。

- **[SAGER: Self-Evolving User Policy Skills for Recommendation Agent](https://arxiv.org/abs/2604.14972)** — `🤖 Core-Agent` · 🏛️ `2026-04-16` · `arXiv:2604.14972` · _Hong Kong Baptist University · Sun Yat-sen University (SYSU) · Tencent (+1)_
  <br>LLM 推荐 Agent 虽演化用户记忆，却仍共用静态推理提示，难修正决策逻辑。SAGER 为每位用户构建可进化的策略技能，采用解耦演化基底与轻量推理注入的双表征架构。框架通过增量对比思维链对比正负样本诊断推理缺陷，并开展技能增强列表推理。四项公开基准上 SAGER 达 SOTA，证实推理个性化带来正交于记忆累积的增益。

- **[Rethinking Recommendation Paradigms: From Pipelines to Agentic Recommender Systems](https://arxiv.org/abs/2603.26100)** — `🤖 Core-Agent` · 🏛️ `2026-03-27` · `arXiv:2603.26100` · _Alibaba Group · Chinese Academy of Sciences (CAS)_
  <br>工业固定流水线与静态单模型依赖人工试错，难适应多目标约束。作者提出 AgenticRS 蓝图，将具闭环、独立评测与可演化空间的模块重构为智能体。框架结合限定空间 RL 与开放空间 LLM 架构生成推进单智能体演化，并引入组合演化与分层内外奖励对齐局部与全局目标。该研究为静态管道向自进化推荐系统转型提供了清晰范式。

- **[RecNet: Self-Evolving Preference Propagation for Agentic Recommender Systems](https://arxiv.org/abs/2601.21609)** — `🤖 Core-Agent` · 🏛️ `2026-01-29` · `arXiv:2601.21609` · _Renmin University of China (RUC) · City University of Hong Kong (CityU) · Meituan_
  <br>Agentic 推荐依赖稀疏显式交互，难刻画用户与物品间的实时双向影响。RecNet 前向由路由智能体整合偏好并动态传播，再借消息缓存与可优化规则过滤记忆实现个性化吸收；后向模拟 Multi-Agent RL，用 LLM 做信用分配与梯度分析以持续进化策略。多场景实验验证了该偏好传播框架的有效性。

- **[Open-Ended Autonomous Model Research for Recommendation Systems](https://arxiv.org/abs/2612.16576)** — `🤖 Core-Agent` · `2026-12-10` · `arXiv:2612.16576`
  <br>推荐试错昂贵且得分混杂配置噪声，使依标量搜索的 LLM 智能体易误判。RECTHRY 采用显式假设驱动研发，将搜索分为假设、构想与可执行候选三层，经批量并行评估更新假设，并借跨层谱系图留痕以支持人类调控。三基准各 250 轮试验中，其双序列召回超越全部 LLM 智能体，观看时长具竞争力，且在生产推荐模型上发现了有效改进。

- **[EvoUSR: Self-Evolving Expert Teachers for Low-Resource User Simulation in Recommender Systems](https://arxiv.org/abs/2612.13269)** — `🤖 Core-Agent` · `2026-12-08` · `arXiv:2612.13269`
  <br>推荐系统中的低资源 User Simulator 面临真实标注稀缺与通用 LLM 行为偏置的双重瓶颈，且逐条过滤生成标签成本过高。EvoUSR 将有限的行为反馈用于提炼冻结教师 LLM 的可复用决策规则，再通过无标注场景伪标签训练轻量级学生模型。它基于完整预测上下文重写整套规则集，并依托执行后修复与新增的错误数筛选更新。在 11 领域的 UserMirrorer-eval 基准上，规则增强教师宏准确率达 49.41%，其蒸馏的 Qwen3.5-2B 学生达 42.13%，优于无规则教师（41.36%）与直接 SFT（39.24%）。

- **[CollabBank: Compact Collaborative Memory for Accurate Federated Recommendation](https://arxiv.org/abs/2611.40811)** — `🤖 Core-Agent` · `2026-11-30` · `arXiv:2611.40811` · _Soongsil University_
  <br>联邦推荐需在保护本地交互数据的同时实现跨客户端知识共享，但现有方法易混杂异构行为模式并依赖多轮迭代优化。CollabBank 将联邦协作重构为对服务端紧凑记忆库的检索，先利用预训练语言模型的物品嵌入构建共享语义分组基，再从相似语义模式的客户端群组中提炼差异化协同记忆。目标客户端仅需发送紧凑查询，即可在单轮通信内从记忆库检索并融合适配自身的协同记忆以辅助本地推荐。大量实验表明，CollabBank 在推荐精度上显著优于对比基线，验证了分离式协同记忆设计的有效性。

- **[Federated Recommender Agents](https://arxiv.org/abs/2610.39289)** — `🤖 Core-Agent` · `2026-10-29` · `arXiv:2610.39289` · _Pohang University of Science and Technology · Sungkyunkwan University_
  <br>集中式 LLM 推荐智能体存在用户隐私泄露风险，而孤立运行的本地智能体则无法跨用户借鉴决策经验。FedRecAgent 提出无需更新 LLM 参数的联邦推荐智能体协作范式，各端侧在保留交互与个人记忆本地化的前提下，通过自然语言知识实现安全共享。针对相似上下文对应不同选择的集成难题，框架将本地经验抽象为条件—转移—推理（C-T-R）单元并分层聚合推理逻辑，同时结合客户端语义与决策记忆指导共享知识的检索筛选。在三个领域稠密与稀疏场景下的实验表明，FedRecAgent 显著超越联邦及 LLM 基线，消融实验也验证了结构化推理集成的贡献。

- **[Delegation Asymmetry in Agentic Recommender Systems: Measuring Two-Sided Receptivity in Online Dating](https://arxiv.org/abs/2608.18058)** — `🤖 Core-Agent` · `2026-08-18` · `arXiv:2608.18058` · _University of Notre Dame_
  <br>社交匹配平台的自主对话智能体不仅需用户愿委派代聊，更取决于接收方是否接纳他人智能体，但该双边条件长期缺乏实证检验。基于大型约会平台两项调研（N=2,894 与 N=2,617），研究通过潜变量模型证实发送与接收代理沟通是可区分的构念，并量化出显著的委派不对称性：用户部署自身智能体的倾向约三倍于与对方智能体互动，随机配对下仅 4%–13% 的组合双方均愿参与且伴随性别失衡。反事实设计表明，强制互惠会令交互量腰斩，而按接收意愿定向路由可将单次互动参与度提升三倍（跨用户留出 AUC 达 0.88）。

- **[NOVA: A Verification-Aware Agent Harness for Architecture Evolution in Industrial Recommender Systems](https://arxiv.org/abs/2606.27243)** — `🤖 Core-Agent` · `2026-06-25` · `arXiv:2606.27243`
  <br>工业广告推荐架构演进受限于严格约束，AutoML 空间受限，而通用代码 Agent 缺乏语义校验与诊断复用。作者提出验证感知框架 NOVA，以多轮搜索开展架构演化：每轮过滤语义违规候选并排序评测，同时用轨迹记忆提炼修改方向与禁忌模式。NOVA 在 ScaleUp 与文献落地任务有效通过率达 53.3% 和 51.7%；十亿用户广告系统线上 A/B 测试中，三项 pCVR 目标 GMV 提升 1.25%–2.02%，绝对偏差降幅达 37.3%–66.7%。

- **[SafeGEO: Understanding Generative Engine Optimization Risks in Recommendation Agents](https://arxiv.org/abs/2606.28356)** — `🤖 Core-Agent` · `2026-06-08` · `arXiv:2606.28356`
  <br>生成式引擎优化（GEO）可被商家用于改写网页内容，诱导推荐 Agent 错误推举存在缺陷的商品。为此，作者构建涵盖 600 个案例与 22 种攻击变体的评测基准 SafeGEO，以量化 GEO 对用户效用对齐的冲击及 Agent 侧防御效能。实验表明，GEO 攻击最高可令缺陷商品进入推荐集的比率上升 83.2 个百分点。简单防御策略虽能将有害提升削减多达 39.2 个百分点，却无法恢复无攻击时的原始性能，表明该风险依然严峻。

- **[ANCHOR: Agentic Noise Creation Framework for Human Simulation and Denoising Recommendation](https://arxiv.org/abs/2606.05621)** — `🤖 Core-Agent` · `2026-06-04` · `arXiv:2606.05621` · _Xidian University_
  <br>隐式反馈缺乏真实噪声标注，使现有推荐去噪方法高度依赖启发式规则，易误伤真实偏好。为此，作者提出“生成-识别”监督去噪范式与基于 LLM-as-User 的 Agent 框架 ANCHOR。该框架在生成阶段通过 Recommender-in-the-Loop 模拟五类偏好外噪声并对抗合成边界模糊噪声；在识别阶段基于生成标签训练融合协同与语义信号的可复用参数化识别器，直接用于真实交互去噪。

- **[Visual Inception: Compromising Long-term Planning in Agentic Recommenders via Multimodal Memory Poisoning](https://arxiv.org/abs/2604.16966)** — `🤖 Core-Agent` · `2026-04-18` · `arXiv:2604.16966`
  <br>Agentic 推荐依赖长期记忆（LTM）进行规划，带来了无需提示注入的新型投毒隐患。作者提出多模态记忆投毒攻击 Visual Inception：在用户上传图片中嵌入潜伏触发器，待后续检索时劫持推理链以定向推广商品。对此，作者设计双系统防御框架 CognitiveGuard，结合基于扩散模型的感知净化器与反事实推理校验器抵御攻击。模拟电商环境实验表明，该攻击命中率高达约 85%，而 CognitiveGuard 可在无损推荐质量下将其降至约 10%（延迟约 1.5s–6.5s）。

- **[Neighborhood-Aware Unlearning for Generative Recommendation](https://arxiv.org/abs/2610.27232)** — `📎 Adjacent` · 🏛️ `2026-10-19` · `arXiv:2610.27232` · _Berlin Institute for the Foundations of Learning and Data · Technische Universität Berlin · University of Amsterdam (UvA)_
  <br>在基于 `Semantic ID`（SID）的生成式推荐中，语义相近物品共享 token，使机器遗忘操作在去除垃圾或受限交互时会意外损伤其 SID 邻域物品的预测，且该退化常被全局指标掩盖。针对局部概率重分配这一失效模式，论文提出邻域感知遗忘方法 `NAU`，在交互级遗忘中显式约束被遗忘物品邻域的概率质量。在三项数据集与四种 SID 分词器上的实验表明，`NAU` 将垃圾交互诱导曝光恢复至重训参考水平并保留超 95% 的重训效用。同时，该方法无损全局性能地挽回了传统“遗忘并修复”方法损失的邻域推荐效用。

- **[Trustworthy Recommendation in the Era of Large Language Models: Opportunities and Challenges](https://arxiv.org/abs/2606.00540)** — `📎 Adjacent` · 🏛️ `2026-05-30` · `arXiv:2606.00540`
  <br>随着推荐目标从单纯追求准确率转向鲁棒性、公平性与隐私保护等可信维度，以及 LLM 深度融入推荐系统，二者交汇下 LLM 如何重塑可信推荐格局亟待系统梳理。作者系统综述了 200 余项近期研究，揭示了 LLM 的引入如同一把双刃剑，在提供更强语义理解与交互能力的同时，也带来了新型偏见与幻觉等风险。据此，论文从可信度的六个基础维度提炼出 13 项机遇与 18 项挑战，构建了全新的文献分类体系，并全面梳理了常用数据集与评估指标。最后，文章指出了当前关键的开放性难题与未来研究方向，为可信 LLM 推荐的实证验证与后续探索提供了参考。
