# SIGIR 2026 推荐系统 Agent 与前沿论文精读清单

> **官方会议**：[SIGIR 2026](https://sigir2026.org/) ｜ 共 **95 篇**（`🤖 Core-Agent` **10 篇** + `📎 Adjacent` **85 篇**），每篇附 3–4 句中文核心要点 · [← 中文总览](../README.zh-CN.md) / [English](../README.md)

## 🧭 目录

- [🗂️ 导航分组](#nav-groups)
- [📋 完整清单](#full-list)
  - [💾 用户状态与长期记忆（4 篇）](#t1)
  - [🛠️ 规划、工具调度与对话 Agent（4 篇）](#t2)
  - [🧬 生成式推理与 Semantic ID（42 篇）](#t3)
  - [🎯 RL 后训练、奖励与信用分配（17 篇）](#t4)
  - [⚖️ 因果推断、去偏与反事实推荐（13 篇）](#t5)
  - [📊 用户模拟、沙盒与评测基准（10 篇）](#t6)
  - [🛡️ 离线自进化、Agentic Web 与安全隐私（5 篇）](#t7)

<a id="nav-groups"></a>
## 🗂️ 导航分组

| 图标 | 主题 | 数量 | 关注点 |
| :---: | :--- | :---: | :--- |
| 💾 | [用户状态与长期记忆 / User State & Lifelong Memory](#t1) | 4 | 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。 |
| 🛠️ | [规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents](#t2) | 4 | 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。 |
| 🧬 | [生成式推理与 Semantic ID / Generative Reasoning & Semantic ID](#t3) | 42 | 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。 |
| 🎯 | [RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment](#t4) | 17 | 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。 |
| ⚖️ | [因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec](#t5) | 13 | 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。 |
| 📊 | [用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation](#t6) | 10 | 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。 |
| 🛡️ | [离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy](#t7) | 5 | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。 |

<a id="full-list"></a>
## 📋 完整清单

<a id="t1"></a>
### 💾 用户状态与长期记忆 / User State & Lifelong Memory（4 篇）

> 围绕情节/协同/信念状态记忆、多兴趣演化、记忆压缩遗忘与长期用户画像建模展开。

- **[PEARL: Profile-based Explainable Agent for Edge LLM Recommendation via Latent Decomposition](https://doi.org/10.1145/3805712.3809957)** — `🤖 Core-Agent` · _Sungkyunkwan University_
  <br>针对 2B 级端侧 LLM 存在显著用户行为差异、单一模型难以泛化的问题，作者提出基于画像的可解释推荐智能体 PEARL，用于选出最优端侧模型并给出解释。其核心方法 ELD 将各模型的画像对齐指纹映射至低相关性共享潜空间，实现画像到模型的直接匹配与可解释对齐。在 PersonaLens 数据集上，PEARL 在 TSD 与 TMD 任务上均超越最佳固定单模型 0.11 并缩减约 34%–35% 的 Oracle 上界差距，消融验证了 Top-1 潜维度的关键归因作用。

- **[Beyond Item IDs: Scaling Short-Form-Video Recommendation via Semantic-Native Long Sequence Modeling](https://doi.org/10.1145/3805712.3808503)** — `📎 Adjacent` · _Google / DeepMind_
  <br>短视频超长序列建模受限于原子 ID 语义稀疏与词表过大，以及自注意力二次复杂度。作者提出十亿级生产框架，先以深度截断的粗粒度 Semantic ID 缩减嵌入表并借助共享前缀泛化冷启动，再通过带非参数时间折叠与全局查询整合的压缩 Transformer 浓缩序列。离线评测峰值显存降一个数量级，线上 A/B 测试在可控成本下显著提升了满意交互与内容消费。

- **[Countering Interest Over-Smoothing: Distilling Latent Factors via Diffusion for Multi-Interest Retrieval](https://doi.org/10.1145/3805712.3809736)** — `📎 Adjacent` · _Northeastern University · Xiaohongshu_
  <br>传统多兴趣召回模型多依赖注意力加权聚合历史行为，容易引发兴趣表征过平滑并稀释局部显著模式。为此，作者提出模型无关的扩散蒸馏框架 DMI，与重构单一目标物品的既往扩散方法不同，DMI 直接重构兴趣向量本身以保持各兴趣间的分布独立性。框架引入跨注意力 Transformer（cross-transformer）实现受引导的解耦扩散，并通过梯度反传解耦策略分离重构损失与推荐损失以稳定训练。DMI 在 Amazon Books 上实现平均指标相对提升 11.2% 与多样性提升 11.8%，且已大规模部署服务数亿日活用户。

- **[Learning to Forget: Satiation-Aware Long-Sequence Transducers for Mitigating Post-Purchase Redundancy](https://doi.org/10.1145/3805712.3808427)** — `📎 Adjacent` · _Alibaba Group_
  <br>序列推荐模型常将所有交互视作正向偏好累积，忽略了电商购买往往意味着特定意图终止（“兴趣退出”）这一行为—意图不对称现象，导致严重的购后冗余推荐。为此，作者提出饱和度感知机制 SAM：利用双路交叉注意力追溯抑制已满足意图的历史点击并从长期购买中提取补货节律，同时借助自适应饱和门控单元（ASGU）生成时敏软掩码以在购后抑制兴趣并在复购周期临近时逐步唤醒。此外，SAM 还设计了自监督的距下次购买时间（TTNP）辅助任务以无标注学习商品生命周期。工业数据集离线实验与在线 A/B 测试表明，SAM 将购后重复推荐率（PPRR）大幅降低了 60% 以上。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（4 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[A Standardized Re-evaluation of Conversational Recommender Systems on the ReDial Dataset](https://doi.org/10.1145/3805712.3808573)** — `🤖 Core-Agent` · [`arXiv:2605.13053`](https://arxiv.org/abs/2605.13053) · _University of Stavanger_
  <br>ReDial 基准常因预处理、真值定义与 LLM 底座差异导致各 CRS 研究难以公平对比。作者在统一标准下重评七种代表性 CRS 方法，发现 Recall@1 存在“粒度鸿沟”、近 50% 准确率来自“重复捷径”，且性能增益更多源于 LLM 底座而非架构创新。用户效用评测进一步表明传统召回高估了实际对话效果，工作据此建立了注重交互效率与新颖性的透明基线。

- **[Building a Production Shopping Agent at Scale](https://doi.org/10.1145/3805712.3808408)** — `🤖 Core-Agent` · _Amazon_
  <br>将对话式购物智能体部署至大规模生产环境，需同时满足准确率、延迟、可靠性与成本等严苛约束。作者总结在亚马逊一年期生产购物智能体的实践，通过融合智能体推理、生产感知检索、工具编排与系统优化，使单一智能体在高并发流量下统一支持商品发现、购物问答与智能体行动。该实践证实 LLM 智能体可在亚马逊量级稳定运行，并为工业搜推系统提供了可落地的架构设计原则。

- **[Multi-Agentic Recommender Systems: Foundations, Perspectives, and Lessons from Large Scale Deployments in eCommerce](https://doi.org/10.1145/3805712.3808643)** — `🤖 Core-Agent` · _Walmart · Polytechnic University of Bari_
  <br>面对需要多步推理、工具调用（Tool Use）与交互式决策的复杂推荐场景，本专题教程（Tutorial）系统阐述了基于 LLM 与多智能体协同的多智能体推荐系统（Multi-Agentic RecSys）。教程首先梳理生成式推荐向智能体范式演进的理论脉络，随后综述工业界大规模电商场景中的主要落地方向、可复用设计模式与智能体编排框架。最后，通过覆盖需求界定、数据构建、建模、部署及监控的全生命周期项目实战演练，为信息检索与推荐系统的工业级智能体落地提供可操作的实践经验。

- **[When and How to Ask: Dynamic Preference Elicitation Strategies for Conversational Recommendation](https://doi.org/10.1145/3805712.3809624)** — `🤖 Core-Agent` · [`arXiv:2607.06765`](https://arxiv.org/abs/2607.06765) · _University of Sheffield_
  <br>现有对话式推荐多静态询问物品属性，而询问时机及属性与物品式诱导如何随对话阶段动态演化仍缺乏探究。作者实证揭示了早期宜用属性提问、后期偏好收敛宜用物品诱导的阶段规律，构建并开源含细粒度诱导标注的 InPE 数据集，进而提出混合专家策略模型 COPE。离线评测证实上下文动态诱导有益对话推荐，策略分析亦印证了对话演进的阶段特征。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（42 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[Adaptive Autoguidance for Item-Side Fairness in Diffusion Recommender Systems](https://doi.org/10.1145/3805712.3809912)** — `📎 Adjacent` · _Johannes Kepler University of Linz_
  <br>扩散推荐系统精度虽高但易受流行度偏差影响，导致物品曝光不均。论文提出自适应自引导模型 A2G-DiffRec，利用欠充分训练的弱化版自身来引导主模型，并在公平性正则化监督下于训练期自适应学习主弱模型输出权重，以平衡高低热度物品的曝光机会。三个公开数据集上的实验表明，A2G-DiffRec 仅以微小的精度折损为代价，显著改善了物品侧公平性。

- **[Adaptive Mix Preference Optimization for Generative Recommendation](https://doi.org/10.1145/3805712.3809727)** — `📎 Adjacent` · _Waseda University · JD.com · Harbin Institute of Technology (HIT)_
  <br>生成式推荐的偏好对齐面临反馈异质不确定难题，且对比目标易引发正负样本概率同降的似然坍塌并依赖参考模型。论文提出自适应混合偏好优化 AMPO，借模型自身概率比动态调整样本置信边际，并在正样本引入负对数似然正则以防止似然坍塌及省去参考模型。该方案提速达 2.5 倍并省 35% 显存，在公开基准、工业数据及线上 A/B 测试中均显著提升点击率与转化率。

- **[Beyond Unimodal Perspectives: Generative Retrieval with Multimodal Semantics](https://doi.org/10.1145/3805712.3809844)** — `📎 Adjacent` · _University of Michigan · Snap_
  <br>现有生成式检索（GR）多孤立使用单一模态，忽视了真实物品的多模态特性，而朴素早期或晚期融合又面临模态敏感性与跨模态 Semantic ID 对齐难题。针对多模态生成式检索（MGR）挑战，作者在系统分析融合缺陷后提出增强型晚期融合框架 MGR-LF++。该框架通过对比模态对齐强制实现跨模态语义一致性，并引入特殊 token 保持自回归生成序列的完整性。大量实验表明，MGR-LF++ 相比单模态及朴素多模态基线取得了超过 20% 的性能提升。

- **[Bi-Level Optimization for Generative Recommendation: Bridging Tokenization and Generation](https://doi.org/10.1145/3805712.3809632)** — `📎 Adjacent` · _USTC · Beihang University · National University of Singapore (NUS)_
  <br>生成式推荐中的分词器优化与推荐器训练常被独立或交替执行，导致分词器缺乏推荐目标的直接指导，生成次优物品标识符并损害推荐效果。作者提出双层优化框架 BLOGER，将分词与推荐建模为统一双层优化过程，下层基于离散序列训练推荐器，上层结合分词与推荐损失更新分词器。方法采用元学习高效求解双层优化，并引入梯度手术（gradient surgery）缓解上层更新中的梯度冲突。多数据集实验显示，BLOGER 在几乎不增加额外计算开销下持续优于主流基线。

- **[Bridging the Gap: An End-to-End Framework for Decoupled Alignment in Dynamic Semantic ID Generation](https://doi.org/10.1145/3805712.3808454)** — `📎 Adjacent` · _Ant Group_
  <br>针对 MLLM 生成的 Semantic ID 缺乏协同信号且静态码本易随数据分布演化产生漂移的问题，论文提出基于解耦表征对齐的动态端到端 Semantic ID 生成框架。该方法对齐 MLLM 内容特征与 CF 嵌入中的共享及私有成分，并通过分层自适应融合模块将其注入 RQ-VAE 进行联合优化，兼顾语义粒度、协同感知与动态码本更新。离线评测及支付宝 Tab3 短视频线上 A/B 测试均验证了其优越性，目前已全量上线服务全部用户。

- **[Bridging the Gap: Generative Retrieval via Query-to-Multi-Span Framework for Effective E-commerce Search](https://doi.org/10.1145/3805712.3808479)** — `📎 Adjacent` · _Chinese Academy of Sciences (CAS) · JD.com · Tsinghua University_
  <br>生成式检索依赖的不透明 Semantic ID 难适应电商动态库存与可解释性要求，而从短查询直接生成噪声标题亦具挑战。论文提出 Query-to-Multi-Span 生成式检索框架，从查询生成可解释的多片段标识，结合点击日志对齐偏好，并采用约束束搜索锁定关键片段完成召回。离线评测显示其检索性能优越，线上 A/B 测试证实其在生产环境中带来显著转化增益。

- **[CARD: Non-Uniform Quantization of Visual Semantic Unit for Generative Recommendation](https://doi.org/10.1145/3805712.3809538)** — `📎 Adjacent` · [`arXiv:2604.26427`](https://arxiv.org/abs/2604.26427) · _UESTC · Southwestern University of Finance and Economics_
  <br>现有两阶段生成式推荐面临异构模态融合监督不足，以及语义嵌入非均匀分布引发码字失衡与生成偏差两大挑战。论文提出 CARD 框架，首先在编码前将文本、视觉与协同信号统一构造为结构化视觉语义单元，以缩减模态鸿沟并降低对监督信号的依赖。其次，针对分布偏斜设计可插拔的 NU-RQ-VAE，通过可学习且可逆的非均匀变换将语义分布映射至均衡潜空间。多数据集实验表明，CARD 全面超越基线方法，且该非均匀变换模块在不同量化方案下均显著提升码本利用率与鲁棒性。

- **[Differentiable Semantic ID for Generative Recommendation](https://doi.org/10.1145/3805712.3809641)** — `📎 Adjacent` · _University of Glasgow · Shandong University · Telefónica Innovación Digital (+1)_
  <br>生成式推荐通常基于内容重建静态学习 Semantic ID（SID），导致索引目标与推荐预测目标失配，而直接令索引可微又会因早期确定性分配引发码本坍缩与优化失衡。为此，作者提出可微语义标识框架 DIGER，利用 Gumbel 噪声显式促进编码早期探索以缓解码本坍缩。同时引入两种不确定性衰减策略逐步降低噪声，实现从前期探索向稳定利用已学 SID 的平滑过渡。多个公开数据集上的实验验证了对齐索引与推荐目标的有效性及持续性能增益。

- **[Drift-Aware Incremental Token Adaptation with Collaborative Semantics for Generative Recommendation](https://doi.org/10.1145/3805712.3809645)** — `📎 Adjacent` · _Fudan University · Microsoft_
  <br>该研究聚焦于生成式推荐场景，重点探讨分布漂移感知的增量 Token 适配问题。研究方向围绕在动态演进环境中结合协同语义对生成式推荐的离散 Token 表征进行增量式更新与适应。（官方索引暂缺原文摘要）

- **[Dual-Diffusional Generative Fashion Recommendation](https://doi.org/10.1145/3805712.3809557)** — `📎 Adjacent` · _SMU · Shandong University_
  <br>现有生成式时尚推荐多依赖含噪隐式视觉嵌入，且仅生成图像而缺乏可解释性。论文提出双扩散架构 DualFashion，利用图文双分支扩散 Transformer 以结构化属性标题与视觉穿搭为条件同步生成商品图与文本描述，并结合文本增强微调以低成本提升多样性。在 iFashion 与 Polyvore-U 上的实验表明，其在行为建模、可解释性与效率上均优于最优基线。

- **[Factorized Latent Reasoning for LLM-based Recommendation](https://doi.org/10.1145/3805712.3809559)** — `📎 Adjacent` · [`arXiv:2604.26760`](https://arxiv.org/abs/2604.26760) · _UNSW Sydney · Meituan_
  <br>现有面向 LLM 推荐的隐式推理方法通常仅用单一隐向量表征用户意图，难以捕捉用户多维度的复合偏好特征。论文提出分解式隐式推理框架 FLR，利用轻量级多因子注意力模块迭代精炼隐式思维表征，使各因子分别关注交互历史中的不同偏好侧面。通过设计正交性、注意力多样性与稀疏性正则化及动态聚合机制，并结合基于 GRPO 的强化学习直接在隐式推理空间完成稳定对齐。多基准实验表明，FLR 不仅持续超越强基线，还提升了模型的鲁棒性与可解释性。

- **[Filling the Gaps: Selective Knowledge Augmentation for LLM Recommenders](https://doi.org/10.1145/3805712.3809656)** — `📎 Adjacent` · _Pohang University of Science and Technology · Korea University_
  <br>免微调 LLM 推荐器因预训练曝光不均存在知识鸿沟，而全量追加外部信息的均匀增强方案既浪费上下文预算又干扰推理。论文提出免微调框架 KnowSACKP，通过对比知识探测评估 LLM 捕捉协同关系的能力以估测内部知识，仅对急需补充的物品做选择性增强。四个真实数据集上的实验表明，KnowSACKP 无需微调即可同时提升推荐准确率与上下文效率。

- **[From Clues to Generation: Language-Guided Conditional Diffusion for Cross-Domain Recommendation](https://doi.org/10.1145/3805712.3809563)** — `📎 Adjacent` · _Anhui University_
  <br>跨域推荐常依赖重叠用户迁移知识，但多数用户仅具单域交互，缺乏对齐信号使偏好迁移困难。论文提出融合 LLM 与扩散模型的 LGCD 框架，先利用 LLM 推理潜在目标偏好并映射至真实物品以构建伪重叠数据，同时区分真伪交互路径并加约束以去噪；再通过条件扩散架构依据源域模式精准生成目标用户表征。实验表明，LGCD 在跨域序列推荐中显著优于现有最优方法。

- **[Full Retraining, Incremental Fine-tuning, and Hybrid Serving: Model Updating and Serving for Industrial Generative Recommender Systems](https://doi.org/10.1145/3805712.3808403)** — `📎 Adjacent` · _Hong Kong Polytechnic University (PolyU) · Huawei_
  <br>工业界生成式推荐系统在动态环境中面临模型更新难题：滑窗全量重训成本高昂，而增量微调易引入分布偏差与灾难性遗忘。为此，该研究系统探讨了模型更新策略，并提出混合服务（hybrid serving）框架：在长期数据上维护稳定的基座模型，同时基于近期交互轻量微调出更新模型。在线推理时，系统将带有新鲜行为信号的活跃用户路由至更新模型，其余用户仍由基座模型服务。在公开与大规模工业数据集上的对比显示，更新策略效果强依赖于更新人群与服务人群间的分布偏移，而混合服务在适配性、稳定性与成本间取得了良好平衡。

- **[GFlowGR: Fine-tuning Generative Recommendation Frameworks with Generative Flow Networks](https://doi.org/10.1145/3805712.3809663)** — `📎 Adjacent` · _City University of Hong Kong (CityU) · Alibaba Group_
  <br>现有生成式推荐（GR）训练范式偏重单点真值预测且平等对待所有交互，忽视了生成多样高价值候选集的需求及效用差异，而常规奖励微调缺乏 token 级监督。论文将 GR 重构为序列集合生成问题，提出基于 GFlowNet 的微调框架 GFlowGR，结合轨迹采样器与行为感知奖励模型实现集合级、价值感知的优化。同时利用 GFlowNet 目标提供精细的 token 级监督，使生成概率对齐物品效用。该方案在多数据集上表现优异，且自 2025 年中在淘宝搜索广告上线以来带来 0.4% 的年收入相对提升。

- **[Gated Bidirectional Linear Attention for Generative Retrieval](https://doi.org/10.1145/3805712.3808495)** — `📎 Adjacent` · _Yandex_
  <br>生成式检索处理超长历史时，编码器双向注意力的二次复杂度造成延迟瓶颈，且现有亚二次方法多为因果型。论文提出门控双向线性注意力 GBLA，为线性注意力引入局部 Conv1D 混合、序列级键门控遗忘与门控 RMSNorm，并与自注意力按 1:2 交错构建混合编码器。该设计在 Yandex Music 与 Amazon 基准保持原有质量，在 H100 达 32768 长度时实现最高 8.2 倍单层加速。

- **[GenRecEdit: Adapting Model Editing for Generative Recommendation with Cold-Start Items](https://doi.org/10.1145/3805712.3809662)** — `📎 Adjacent` · _Renmin University of China (RUC) · University of International Business and Economics_
  <br>现有生成式推荐在冷启动物品上精度近乎归零，重训不仅反馈稀疏、算力昂贵且更新滞后；若直接借鉴 NLP 模型编辑，又因推荐序列缺乏主宾句法结构与固定词共现模式而难以注入。论文提出面向生成式推荐的模型编辑框架 GenRecEdit，通过显式建模全序列上下文与下一 Semantic ID（SID）生成的内在关联来弥补结构缺失。同时采用迭代式 token 级编辑注入物品编码块，并引入 One-One 触发机制隔离推理阶段多个编辑间的相互干扰。多数据集实验表明，该框架仅用重训约 9.5% 的时间即可大幅提升冷启动性能并完好保留原有推荐质量。

- **[Generative Enhanced Modeling: A Collaborative Framework for Enhancing User Representations via Semantic ID](https://doi.org/10.1145/3805712.3808448)** — `📎 Adjacent` · _Ant Group_
  <br>传统物品级序列模型受限于行为稀疏与噪声，对新用户及低活用户尤为脆弱，且仅依赖个体历史容易加剧信息茧房。为此，作者提出生成增强建模框架 GEM，基于 LLM 构建 Semantic ID 与嵌入表征，将兴趣建模范式从个体行为归纳转向群体经验迁移。依托信息论基础，GEM 在用户级与物品级实施多阶段去噪，在抑制奖励驱动噪声的同时保留目标感知信号。GEM 已部署于支付宝（Alipay）Tab3 视频流，不仅带来显著的离线 GAUC 增益，更在线上 A/B 测试中取得观看时长 +0.9% 及曝光多样性提升的效果。

- **[ItemRAG: Item-Based Retrieval-Augmented Generation for LLM-Based Recommendation](https://doi.org/10.1145/3805712.3809942)** — `📎 Adjacent` · _KAIST · Seoul National University (SNU)_
  <br>现有基于 RAG 的 LLM 推荐通常检索相似用户的购买历史，但这类粗粒度信息往往包含大量噪声或弱相关交互，难以对候选物品提供有效判别依据。为此，论文提出细粒度物品级检索增强框架 ItemRAG，将检索重心从用户历史转向用户历史物品与候选物品本身。通过联合利用共购信息与语义相似度，ItemRAG 优先检索更具推荐信息量的关联物品以增强物品描述，并有效惠及冷启动物品。大量实验验证，ItemRAG 在标准推荐与冷启动推荐设置下均稳定优于现有 RAG 方法。

- **[LWGR: Lagrangian-Constrained Personalized World Knowledge for Generative Recommendation](https://doi.org/10.1145/3805712.3809677)** — `📎 Adjacent` · _Chinese Academy of Sciences (CAS) · Alibaba Group_
  <br>针对 LLM 生成式推荐依赖固定指令难以刻画异质兴趣、且无约束知识融合易冲突行为信号的问题，论文提出拉格朗日约束框架 LWGR。该方法构建个性化软指令以提取行为相关世界知识，并将知识融合建模为带性能退化约束的优化问题，通过拉格朗日原对偶求解实现选择性融入，同时给出多规模训练与近线预计算部署方案。实验表明 LWGR 超越 8 个基线最高 11.23%，并在大型广告平台带来 1.35% 收入提升。

- **[Learning Decomposed Contextual Token Representations from Pretrained and Collaborative Signals for Generative Recommendation](https://doi.org/10.1145/3805712.3809578)** — `📎 Adjacent` · _UIUC_
  <br>两阶段生成式推荐存在分词语义重构与交互建模目标不一致的问题，导致静态分词僵化且预训练语义易被覆盖。作者提出 DECOR 框架以兼顾预训练语义与表征适应性，通过上下文 token 组合依据用户交互细化嵌入，并利用分解嵌入融合整合预训练码本与协同嵌入。在三个真实数据集上的实验表明，DECOR 的推荐性能持续优于现有最优基线。

- **[MLLMRec: A Preference Reasoning Paradigm with Graph Refinement for Multimodal Recommendation](https://doi.org/10.1145/3805712.3809749)** — `📎 Adjacent` · _National University of Defense Technology_
  <br>现有多模态推荐存在用户表征易受噪声污染或脱离历史行为，以及 KNN 物品图存在低相似噪声边且缺失受众共现关系的缺陷。作者提出带图精炼的偏好推理范式 MLLMRec，先利用 MLLM 将物品图像转化为高质量文本描述以弥合模态鸿沟，再将用户行为序列输入 MLLM 推理出提纯的潜在意图画像。同时，设计阈值控制去噪与拓扑感知增强策略精炼物品图结构。三个公开数据集上的实验显示，MLLMRec 取得最优性能，相比最佳基线平均提升达 21.48%。

- **[MVIGER: Multi-View Variational Integration of Complementary Knowledge for Generative Recommender](https://doi.org/10.1145/3805712.3809591)** — `📎 Adjacent` · _Yonsei University · Korea University_
  <br>在基于语言模型的生成式推荐中，即便面对同一用户交互历史，不同的提示模板与异构物品索引类型也会导致生成结果不一致，且各视图蕴含互补偏好知识。为整合这种互补性并保障输出稳定，论文提出统一变分框架 MVIGER，将信息源的选择建模为带有可学习先验的离散隐变量。推理阶段，该先验支持模型自适应选取最相关信息源或聚合多源预测，以适配不同模板与索引组合。三个真实数据集的实验表明，MVIGER 通过有效融合互补知识显著超越现有生成式推荐基线。

- **[Mining Informative Interests via Latent Cross Reasoning for Search Enhanced Recommendation](https://doi.org/10.1145/3805712.3809678)** — `📎 Adjacent` · _Renmin University of China (RUC) · University of International Business and Economics · Lenovo_
  <br>现有搜索增强推荐常平等编码所有搜索记录，忽略了大量无关或过时搜索带来的伪相关噪声。受人类决策启发，论文提出潜空间交叉推理方法 LCR-SER，先将搜推历史编码为全局兴趣，再于潜空间迭代推理动态筛选高价值搜索线索，并结合对比学习对齐目标物品与强化学习直优排序指标。公开数据集实验表明，LCR-SER 持续优于强基线，验证了潜空间推理的有效性。

- **[Mitigating Collaborative Semantic ID Staleness in Generative Retrieval](https://doi.org/10.1145/3805712.3809877)** — `📎 Adjacent` · _ITMO University_
  <br>融合交互信号的 Semantic ID（SID）会随时间漂移而陈旧，导致协同语义脱离近期日志，而现有方案多假定词表固定或直接全量重建并重训检索器，计算代价高昂。论文在严格时序评测下系统分析了 SID 陈旧问题，提出轻量且模型无关的 SID 对齐更新方法。该方法将基于近期日志刷新的 SID 对齐至既有 SID 词表，使模型权重保持兼容并支持热启动微调，无需全量重建与重训。三个公开基准的实验表明，该方案在 Recall@K 与 nDCG@K 上稳定超越陈旧微调并将算力消耗降低约 8 至 9 倍。

- **[M²GR: Generative User Interest Modeling via Multi-Granularity Multi-Objective CoT for Industrial Recommendation](https://doi.org/10.1145/3805712.3808461)** — `📎 Adjacent` · _JD.com_
  <br>针对现有单步生成式推荐难以刻画复杂动态兴趣、而已有 CoT 推理存在语义转换信息损失或隐式链条同质化的问题，本文提出工业级多粒度多目标思维链方法 M²GR。其多粒度链先并行预测品牌类目等粗粒度兴趣再细化到具体点击物品，多目标链则在此基础上递推预测下单兴趣；全程在物品空间开展隐式分步推理，完整保留行为信息并增强可控性与多样性。离线实验与线上 A/B 测试验证了 M²GR 的优越性及其工业可插拔部署能力。

- **[One-Pass Decoding for Generative Recommendation with WFST-Constrained A* Search](https://doi.org/10.1145/3805712.3809884)** — `📎 Adjacent` · _Chinese Academy of Sciences (CAS)_
  <br>现有基于前缀树（trie）约束的生成式推荐采用自回归局部贪心解码，早期次优前缀会不可逆地限制后续搜索空间，引发误差传播与次优检索。论文提出单次前向解码框架 OneGR，在单次神经网络前向传播中全局一致地计算各位置 Semantic ID（SID）得分，消除迭代假设扩展与重复推理开销。针对合法 SID 的极度稀疏性，方法将合法 SID 空间编码为确定性加权有限状态转换器（WFST），并以单次得分作为加性路径代价执行 A* 搜索，从而保证全局最优 SID 预测。多基准实验表明，OneGR 持续超越强基线模型。

- **[OxygenREC: An Instruction-Following Generative Framework for E-commerce Recommendation](https://doi.org/10.1145/3805712.3808404)** — `📎 Adjacent` · _JD.com_
  <br>传统推荐存在多阶段目标失配，现有生成式模型缺乏世界知识演绎推理能力，而线上直接部署 LLM 成本过高且多场景需分别训练。论文提出工业级快慢思考框架 OxygenREC，由近线 LLM 生成上下文推理指令并由高效编码器-解码器在线快速生成，通过指令引导检索（IGR）与 Q2I 损失实现可控语义对齐。后训练结合 MCTS 候选搜索与 Joint Pareto Optimization（JPO）实现跨场景策略对齐。在线部署在核心电商场景中持续提升了 GMV 与订单量。

- **[Pin-SCALE: Semantic Cascading and Alignment Learning for Engagement-Aware IDs in Cold-Start Recommendations](https://doi.org/10.1145/3805712.3808507)** — `📎 Adjacent` · _Pinterest · Carnegie Mellon University (CMU)_
  <br>针对 Semantic ID 虽利好冷启动但难以有效融入级联判别式稠密检索系统的问题，本文提出端到端框架 Pin-SCALE。该框架通过保留残差量化层级的级联池化、融合协同互动模式的参与度感知分词，以及结合查询-物品与物品共现的多视图对比学习，使 SID 表征精准对齐用户互动预测。在 Pinterest 多场景测试并上线服务日均数十亿请求后，Pin-SCALE 取得新增 repins +3.67% 与全站 DAU +0.05% 的显著增长。

- **[RCLRec: Reverse Curriculum Learning for Modeling Sparse Conversions in Generative Recommendation](https://doi.org/10.1145/3805712.3809887)** — `📎 Adjacent` · _Alibaba Group · Guangdong Laboratory of Artificial Intelligence and Digital Economy_
  <br>推荐中转化信号高度稀疏，现有行为感知生成式推荐仍依赖全历史注意力且缺乏额外转化监督。论文提出逆向课程学习框架 RCLRec，为转化目标逆序抽取相关历史子序列构造短课程作为解码前缀联合生成，并引入课程质量感知损失聚焦用户关键决策。离线实验与线上 A/B 测试均证明其优势，在线上部署中取得广告收入 +2.09%、订单 +1.86% 的显著收益。

- **[RQ-GMM: Residual Quantized Gaussian Mixture Model for Multimodal Semantic Discretization in CTR Prediction](https://doi.org/10.1145/3805712.3809968)** — `📎 Adjacent` · _Tencent · Fudan University_
  <br>在 CTR 预测中直接联合训练预训练多模态连续嵌入易因目标失配与收敛速度不一导致次优结果，而传统离散化方法受限于码本利用率、重建精度与语义区分度不足。作者提出残差量化高斯混合模型 RQ-GMM，将概率建模引入多模态语义离散化以更好刻画嵌入空间的统计结构。通过结合高斯混合模型与残差量化，RQ-GMM 显著提升了码本利用率与重建精度。公开数据集与服务数亿用户的超大规模短视频平台线上 A/B 测试表明，RQ-GMM 带来 1.502% 的 Advertiser Value 提升并已全量部署。

- **[Reasoning-Grounded Intent Injection for Generative Recommendation](https://doi.org/10.1145/3805712.3808423)** — `📎 Adjacent` · _JD.com_
  <br>基于 Semantic ID（SID）的工业生成式推荐依赖显式历史行为，难以主动激活用户潜在需求。为此，RIGER 离线通过提示校准与未来查询过滤流水线，将 LLM 意图推理蒸馏至轻量预测模型；在线通过行为锚定映射将预测意图转为 SID 原生 token 注入召回骨干，并结合带 KL 正则的 beam-aware GRPO 优化分层意图对齐奖励。离线与电商展示广告线上实验显示，RIGER 在微幅影响历史召回下大幅提升了意图对齐密度与多样性，并带来点击 +1.6% 与广告消耗 +1.3% 的收益。

- **[RecGPT-Mobile: On-Device Large Language Models for User Intent Understanding in Taobao Feed Recommendation](https://doi.org/10.1145/3805712.3808410)** — `📎 Adjacent` · _Alibaba Group_
  <br>在用户意图快速演变的移动电商场景中，云端 LLM 推理往往带来高昂成本。论文提出面向淘宝信息流推荐的框架 RecGPT-Mobile，设计轻量级 LLM 意图理解智能体并直接部署于移动设备端，从而更快捕捉动态兴趣并实时调控推荐结果。大量离线分析与线上实验表明，该方法显著提升了推荐准确率，探索出生产级推荐端侧部署 LLM 的可行路径。

- **[RedGR: Unified Generative Retrieval for Recommendation in REDnote](https://doi.org/10.1145/3805712.3808417)** — `📎 Adjacent` · _Xiaohongshu_
  <br>现有基于 Semantic ID（SID）的生成式召回多局限于单一点击任务，难以兼顾停留时长与互动等指标，且 SID 到具体物品的映射精度仍有不足。为此，小红书提出统一多任务生成式召回模型 RedGR：先利用 RQ-Kmeans 构建物品 SID 并在大规模行为数据上预训练，再通过任务专属指令微调联合生成多任务 SID 候选并取并集。同时，RedGR 引入 Swing 算法将显式协同信号融入 SID 至物品的映射阶段以保障召回质量。该模型已全量部署于小红书首页信息流服务数亿日活用户，线上 A/B 测试实现浏览时长 +0.178%、人均互动 +0.734% 与信息流活跃用户 +0.076% 的收益。

- **[SID-Coord: Coordinating Semantic IDs for ID-based Ranking in Short-Video Search](https://doi.org/10.1145/3805712.3808436)** — `📎 Adjacent` · _Kuaishou_
  <br>大规模短视频搜索精排模型高度依赖稀疏哈希 ID（HID）的共现记忆，难以泛化至曝光稀缺的长尾物品，长期受困于记忆与泛化的权衡难题。对此，作者提出轻量级框架 SID-Coord，无需修改主干即可将离散可训练的 Semantic ID（SID）直接融入现有 ID 精排系统以协同记忆与泛化能力。该框架包含层次化 SID 注意力融合模块、自适应平衡两者的目标感知 HID-SID 门控机制，以及建模目标与历史语义分布的 SID 驱动兴趣对齐模块。真实生产环境线上 A/B 测试取得显著收益，搜索长播率提升 0.664%，搜索播放时长增加 0.369%。

- **[SIGMA: A Semantic-Grounded Instruction-Driven Generative Multi-Task Recommender at AliExpress](https://doi.org/10.1145/3805712.3808421)** — `📎 Adjacent` · _Alibaba Group_
  <br>现有生成式推荐多局限于交互驱动的下一物品预测，难以追踪实时趋势演变并满足真实电商中多样化的业务任务与约束需求。论文提出在速卖通（AliExpress）部署的语义锚定指令驱动多任务生成推荐框架 SIGMA，先在统一潜空间融合通用语义与协同信号，并设计混合物品分词器兼顾精度与效率。随后构建大规模多任务指令微调数据集赋予指令遵循能力，并结合自适应概率融合的三步生成流程按任务需求校准准确度与多样性。离线实验与线上 A/B 测试均验证了 SIGMA 在多种真实任务中的有效性。

- **[Semantic IDs for Recommender Systems at Snapchat: Use Cases, Technical Challenges, and Design Choices](https://doi.org/10.1145/3805712.3808405)** — `📎 Adjacent` · _Snap_
  <br>传统原子 ID 词表庞大且缺乏语义聚类能力，而如何将残差量化生成的 Semantic ID（SID）有效落地到工业精排与多路召回系统仍面临诸多工程挑战。论文系统总结了 Snapchat 将 SID 作为精排辅助特征及召回源的实践经验，剖析了实际落地遇到的技术难点、对照实验及迭代设计选择。通过将基础模型或协同信号表征量化为紧凑有序编码，SID 在更小基数下诱导了 ID 空间的语义聚类。离线基准测试与线上 A/B 实验均验证其收益，多个 SID 变体已成功上线生产模型。

- **[TRACE: Term-level Reasoning And Chain-of-thought Enhanced distillation for E-commerce Multi-modal Relevance Learning](https://doi.org/10.1145/3805712.3808468)** — `📎 Adjacent` · _Alibaba Group · Shandong University · Ant Group_
  <br>电商搜索中的多模态相关性建模常因营销化标题与图像语义冲突而难以进行细粒度推理，而直接在线部署 LLM 计算开销过大。为此，作者提出两阶段框架 TRACE：首先利用词元级（term-level）CoT 奖励函数引导 GRPO，增强 LLM 对视觉与文本模态分别满足哪些查询词的逐步推理能力。随后，通过词元级知识蒸馏将该细粒度推理能力迁移至轻量级可部署模型中。离线评测及 1688.com 在线 A/B 测试表明，TRACE 显著提升了相关性判断效果，并带来 GMV +1.04%、LTV +0.906% 与 UV_L2O +0.523% 的业务收益。

- **[Towards Efficient and Generalizable Retrieval: Adaptive Semantic Quantization and Residual Knowledge Transfer](https://doi.org/10.1145/3805712.3808477)** — `📎 Adjacent` · _Chinese Academy of Sciences (CAS) · JD.com · Harbin Institute of Technology (HIT) (+1)_
  <br>基于 Semantic ID 的生成式检索在工业应用中面临头部与尾部物品的权衡困境：数据丰富的头部物品易发生 ID 碰撞，而稀疏冷启动长尾物品易因语义碎片化导致泛化受阻。对此，作者提出 SA2CRQ 框架，通过序列自适应残差量化（SARQ）依据路径熵动态分配码长，为头部物品分配更长且具区分度的 ID、为尾部物品分配更短且易泛化的 ID。同时，锚定课程残差量化（ACRQ）利用头部物品学得的冻结语义流形正则化并加速尾部物品表征学习。工业搜索系统与多公开数据集实验证明，SA2CRQ 在冷启动检索场景下取得了持续改进。

- **[Universal Item Tokenization for Transferable Generative Recommendation](https://doi.org/10.1145/3805712.3809720)** — `📎 Adjacent` · _Renmin University of China (RUC) · Tencent_
  <br>现有生成式推荐的物品分词器与推荐器通常局限于单一领域，难以有效迁移或适配至新领域。论文提出通用物品分词框架 UTGRec，通过适配 MLLM 与树状码本将多模态内容离散化为通用表征。在多域学习中，方法利用双轻量解码器重建文本与图像以捕获通用知识，并通过共现对齐与重建融入协同信号，继而联合预训练与跨域适配推荐器。四个公开数据集的实验表明，UTGRec 显著优于传统及现有生成式推荐基线。

- **[Verbalizing LightGCN: Direct Learning of Textual Representations from User-Item Interaction Graph via LLMs](https://doi.org/10.1145/3805712.3809621)** — `📎 Adjacent` · _SMU_
  <br>传统协同过滤将 ID 映射为潜空间数值向量，但预训练 LLM 难以原生解读此类嵌入。论文提出 VerbaLightGCN，采用 CF-as-text 范式，沿用 LightGCN 消息传递并以 Chain-of-Thought 提示取代数值计算，直接用自然语言从交互图联合语义生成用户与物品画像。实验表明其优于零样本 LLM 与传统 CF 基线，生成画像有效融合了语义与协同信号。

- **[Verifiable Reasoning for LLM-based Generative Recommendation](https://doi.org/10.1145/3805712.3809622)** — `📎 Adjacent` · [`arXiv:2603.07725`](https://arxiv.org/abs/2603.07725) · _National University of Singapore (NUS) · Meta_
  <br>现有基于 LLM 推理的生成式推荐多遵循“先推理后推荐”范式，由于缺乏中间过程校验，推理链条易出现同质化或误差累积导致的推理退化。论文提出“推理-验证-推荐”交错范式及实现模型 VRec，通过过程级验证提供可靠反馈以引导模型忠实理解用户偏好。依据可靠性与多维性原则，VRec 采用多维度混合验证器评估不同维度的偏好推理，并结合代理预测目标保证验证反馈的准确性。四个真实数据集的实验表明，VRec 在不牺牲效率的前提下大幅提升了推荐效果与可扩展性。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（17 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[AIPO: Adaptive Anchored Intent-aware Policy Optimization for Generative Recommendation](https://doi.org/10.1145/3805712.3808424)** — `📎 Adjacent` · _JD.com_
  <br>端到端生成式推荐（GenRec）在 RL 对齐阶段易受低信噪比点击噪声与稀疏奖励影响，引发 reward hacking 与分布漂移。为此，该工作提出 AIPO 框架，从数据提纯与先验锚定两方面协同提升优化稳定性：一方面通过意图感知非对称重采样筛选高置信转化意图，放大高价值路径的梯度贡献；另一方面利用基于分布漂移程度的障碍映射动态调节先验锚定强度，抑制策略退化。公开基准与京东工业数据集上的离线实验均验证了 AIPO 的优越性。

- **[Additive Control Variates Dominate Self-Normalisation in Off-Policy Evaluation](https://doi.org/10.1145/3805712.3809837)** — `📎 Adjacent` · _Microsoft_
  <br>离线策略评估（OPE）常采用基于乘性控制变量的 SNIPS 降低方差，但加性控制变量（基线修正）在评估中的理论优越性此前尚缺证明。论文严格证明带最优加性基线的 β*-IPS 估计器在均方误差上渐近支配 SNIPS，并通过解析分解方差差距，揭示 SNIPS 渐近等价于某特定但次优的加性基线。该结论为排序与推荐系统的 OPE 从自归一化转向最优基线修正提供了理论依据。

- **[Advantage-Conditioned Flow Policy for Offline Reinforcement Learning in Recommendation](https://doi.org/10.1145/3805712.3809626)** — `📎 Adjacent` · _Commonwealth Scientific and Industrial Research Organisation · Data61 · Macquarie University (+1)_
  <br>推荐系统中的离线强化学习面临用户偏好呈多模态分布的挑战，单峰策略易产生模式平均，而扩散策略往往需多步去噪。为此，作者提出基于流匹配的离线强化学习框架 PerfRec：先训练条件流模型克隆日志动作分布并据此采样训练双 Q 网络，再结合 Q 引导与蒸馏损失学习优势条件单步策略。通过二值优势条件（binary advantage conditioning）划分高/低优势动作区域，PerfRec 在推理时仅需单次前向传播即可从高优势模式采样。在 5 个基准数据集与 1 个在线仿真平台上的实验显示，PerfRec 相比强离线 RL 基线取得了稳定的性能提升。

- **[Beyond the Single Path: Divergent Reasoning for LLM-based Recommendation](https://doi.org/10.1145/3805712.3809732)** — `📎 Adjacent` · _UESTC · Southwestern University of Finance and Economics_
  <br>现有 LLM 推荐常依赖单一推理路径生成 Top-K 结果，易导致推理路径坍塌并限制精度与多样性。受发散-聚合认知理论启发，论文提出 DivReason 框架，利用 Monte Carlo Dropout 与方向扰动免训练生成多元推理路径，再自适应聚合优质路径并结合交替强化学习平衡准确与多样。实验表明，DivReason 有效缓解路径坍塌并同步提升了推荐准确率与多样性。

- **[Breaking the Relevance–Diversity Seesaw: Hierarchical LLM Reasoning with RL for Industrial Novelty Recommendation](https://doi.org/10.1145/3805712.3808399)** — `📎 Adjacent` · _Harbin Institute of Technology (HIT) · JD.com · Waseda University_
  <br>工业级新颖性推荐受困于相关性与多样性的跷跷板效应，而引入 LLM 面临新颖过渡监督信号稀缺及序列级 RL 奖励无法刻画物品级冗余与互补性的粒度失配问题。为此，作者提出分层推理生成框架 BALANCE，将任务拆解为生成新颖标签、细化兴趣主题与构建多维度覆盖列表三个阶段。框架利用结合真实日志的自我反思流水线合成高质量推理监督数据，并提出序列-物品策略优化（SIPO）通过粒度感知优势融合联合优化序列与物品级目标。离线实验与京东（JD.com）在线 A/B 测试表明，BALANCE 在不损失相关性的前提下显著提升了推荐的新颖性与多样性。

- **[FairSpec: Expert Specialization for Fair LLM-based Recommendation](https://doi.org/10.1145/3805712.3809652)** — `📎 Adjacent` · _Nankai University · Tiangong University · Shanghai Jiao Tong University (SJTU)_
  <br>基于 LLM 的推荐模型易受预训练参数中性别、年龄等敏感属性偏见影响而产生不公平结果，且传统微调往往因参数纠缠导致公平性与推荐精度难以兼得。为此，作者提出轻量级微调框架 FairSpec，采用带公平性感知路由器的参数高效混合专家架构（PE-MoE），将专家分化为效用专家与经对抗训练以剥离敏感信息的公平性专家。同时，框架设计了公平性感知直接偏好优化（FA-DPO），通过复合奖励协同优化推荐效用与公平性指标。在 3 个公开基准与 4 种 LLM 底座上的实验及路由权重可视化证明，FairSpec 在性能与公平性权衡上取得了最优综合排名。

- **[GenFacet: End-to-End Generative Faceted Search via Multi-Task Preference Alignment in E-Commerce](https://doi.org/10.1145/3805712.3808451)** — `📎 Adjacent` · _JD.com_
  <br>传统电商分面搜索依赖静态规则或统计排序，难以应对新词、语义鸿沟及分面与检索脱节问题。作者提出京东落地的端到端框架 GenFacet，在统一 LLM 中耦合上下文分面生成与意图查询改写形成检索闭环，并融合师生蒸馏与 GRPO 进行多任务偏好对齐。离线评测与线上 A/B 测试显示，GenFacet 使分面 CTR 相对提升 42.0%，用户转化率（UCVR）提升 2.0%。

- **[GenRec: A Preference-Oriented Generative Framework for Large-Scale Recommendation](https://doi.org/10.1145/3805712.3808437)** — `📎 Adjacent` · _JD.com · Waseda University_
  <br>工业级生成式检索（GR）面临分页请求输出不一致、长序列多 token Semantic ID 编码昂贵及细粒度偏好难对齐三大难题。京东提出的 GenRec 采用单解码器架构，通过 Page-wise NTP 监督整页交互消除一对多歧义，并以非对称线性 Token Merger 将输入长度压缩约 2 倍。后训练提出结合 NLL 正则与相关性门控混合奖励的 GRPO-SR，以稳定对齐用户满意度并防止奖励黑客。在京东 App 为期一月的线上 A/B 测试中，GenRec 实现了 9.5% 的点击量与 8.7% 的交易量提升。

- **[LLM-EDT: Large Language Models Enhanced Cross-domain Sequential Recommendation with Dual-phase Training](https://doi.org/10.1145/3805712.3809748)** — `📎 Adjacent` · _City University of Hong Kong (CityU) · Xi'an Jiaotong University (XJTU) · USTC (+1)_
  <br>跨域序贯推荐（CDSR）受困于域间交互不平衡与混合序列偏好转移困难，而现有基于 LLM 的方案仍存在引入无关交互噪声与用户画像粗略的局限。论文提出双阶段训练的 LLM 增强框架 LLM-EDT，利用可迁移物品增强器自适应生成高质量跨域行为以缓解数据不平衡并抑制噪声。同时设计双阶段训练策略在域共享背景下强化域特定分支以解决转移难题，并构建域感知画像模块汇总各域偏好生成精细用户画像。三个公开数据集上的实验充分验证了 LLM-EDT 相比现有基线的有效性。

- **[Large-Scale Online Learning for Generative List Recommendation in E-commerce: An Environment Policy Optimization Approach](https://doi.org/10.1145/3805712.3809577)** — `📎 Adjacent` · _Alibaba Group · Renmin University of China (RUC)_
  <br>生成式列表推荐（GLR）在流式在线学习场景中因传统同策略强化学习稳定性差及代理损失存在梯度偏差而难以落地。为此，作者提出环境策略优化方法 EPO，利用“生成器—评估器”架构中神经网络评估器的可微性直接提供端到端梯度，从而优化真实的列表级总奖励。EPO 结合 NeuralSort 与 Gumbel 噪声将离散物品选择松弛为可微的索引与探索操作。离线与工业级在线 A/B 测试表明，EPO 在相同硬件下减少 76% 训练时间即可追平基线，并在线上实现用户点击量 +1.18% 的相对提升。

- **[Learning to Trust: Dynamic Utilization of Retrieval-Augmented Generation for E-commerce Search Relevance](https://doi.org/10.1145/3805712.3808439)** — `📎 Adjacent` · _Shanghai Jiao Tong University (SJTU) · Alibaba Group_
  <br>电商搜索引入 RAG 判断相关性时，面临外部噪声大、难容多阶段延迟及需单次兼顾可信度判定的挑战。作者提出基于 GRPO 的 DyKnow-RAG 框架，通过双组 rollout 与后验组间优势缩放，结合结构化 CoT 与不确定性采样池，零额外推理开销动态利用外部知识。方案已在淘宝部署且 p99 延迟低于 400ms，离线 Macro-F1 及线上 GSB、Item Goodrate 均显著提升。

- **[LiBRA: Enhancing Live-streaming Recommendation with Bigraph-based Capacity-aware Ranking Approach](https://doi.org/10.1145/3805712.3808456)** — `📎 Adjacent` · _ByteDance_
  <br>针对直播推荐过度向热门主播倾斜、导致热门主播容量过载降质与长尾主播流量饥饿的双重困境，本文提出基于二部图容量感知排序的方法 LiBRA。该框架将人播匹配建模为容量受限最优子图问题，先用强化学习估计主播服务容量，再提出可证明全局最优的图算法 FIMWS 求解匹配，并将匹配结果蒸馏至深度模型用于线上逐点排序。目前 LiBRA 已部署于 TikTok Live，线上实验实现观众观看时长提升 0.9%、非热门主播开播时长提升 2%。

- **[Multimodal Large Language Models with Adaptive Preference Optimization for Sequential Recommendation](https://doi.org/10.1145/3805712.3809590)** — `📎 Adjacent` · _Hefei University of Technology · National University of Singapore (NUS) · Anhui University_
  <br>基于文本 LLM 的序贯推荐忽略了商品图等视觉信号，而 MLLM 常用的 SFT+DPO 范式仍面临随机负采样导致的样本难易失衡，以及固定参考模型引发的跨模态语义偏差问题。论文提出自适应偏好优化框架 HaNoRec，依据样本估计难度与策略模型实时响应动态调整权重，使训练聚焦于困难样本。同时在输出 logits 上引入高斯扰动分布优化，缓解参考模型遗留的模态偏差并增强图文语义一致性。三个基准数据集的实验证明，HaNoRec 显著超越现有序贯推荐与 MLLM 基线。

- **[RAD-DPO: Robust Adaptive Denoising Direct Preference Optimization for Generative Retrieval in E-commerce](https://doi.org/10.1145/3805712.3808512)** — `📎 Adjacent` · _JD.com · Peking University (PKU) · Chinese Academy of Sciences (CAS)_
  <br>将 DPO 直接应用于电商生成式检索的层次化 Semantic ID（SID）面临三重阻碍：惩罚共享前缀引发梯度冲突、隐式反馈伪负样本噪声干扰，以及多标签查询中有效候选间的概率“挤压效应”。对此，论文提出鲁棒自适应去噪偏好优化框架 RAD-DPO，通过 token 级梯度分离保护前缀结构，并借助基于相似度的动态奖励加权抑制标签噪声。同时将多标签全局对比目标与全局 SFT 损失结合，显式扩展正样本覆盖空间。离线评测及京东核心搜索引擎大规模线上 A/B 测试证明，RAD-DPO 显著提升了检索精度与训练效率。

- **[Reinforcing User Interest Evolution in Multi-Scenario Learning for recommender systems](https://doi.org/10.1145/3805712.3809964)** — `📎 Adjacent` · _ByteDance_
  <br>在首页、搜索与相关推荐等多场景中，用户的决策过程与偏好表达存在显著异质性，导致统一多场景建模难以精准捕捉动态兴趣。为此，作者提出强化学习增强框架 RUIE，将用户偏好的动态演化建模为序贯决策过程。RUIE 利用跨场景行为序列识别用户兴趣迁移点，并动态调整训练样本的利用权重，在多场景推荐基准实验中显著超越了现有最优方法。

- **[STAR: Staged Training with Aligned Reinforcement Learning and Multi-Faceted Distillation for Interpretable E-commerce Relevance](https://doi.org/10.1145/3805712.3808444)** — `📎 Adjacent` · _Alibaba Group · Ant Group_
  <br>针对电商相关性建模中传统模型难解复杂查询、LLM 自回归 CoT 延迟高且常规蒸馏牺牲可解释性的问题，本文提出分阶段框架 STAR。STAR 先利用二值标签与 GRPO 多粒度奖励对齐教师推理，再经 token 级监督校准实现单次前向排序，最后通过多维度蒸馏把推理逻辑与排序行为迁至小模型。离线 0.6B 学生模型比肩 8B 基线，1688.com 主搜全量部署取得 GoodRate +0.93% 与 GMV +1.04% 收益。

- **[Towards End-to-End Alignment of User Satisfaction via Questionnaire in Video Recommendation](https://doi.org/10.1145/3805712.3809715)** — `📎 Adjacent` · [`arXiv:2601.20215`](https://arxiv.org/abs/2601.20215) · _Kuaishou_
  <br>短视频推荐常依赖含噪隐式信号，而直接反映满意度的问卷反馈极其稀疏，极易被海量行为淹没。论文提出端到端框架 EASQ，通过多任务结构与轻量 LoRA 为稀疏问卷构建参数隔离通路以稳固主干，并借助面向在线学习的 DPO 目标实时对齐真实满意度。离线评测、线上 A/B 测试及生产部署均验证，EASQ 持续提升了多场景满意度并取得稳定业务收益。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（13 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations](https://doi.org/10.1145/3805712.3808370)** — `🤖 Core-Agent` · [`arXiv:2604.14223`](https://arxiv.org/abs/2604.14223) · _Technical University of Munich (TUM) · Polytechnic University of Bari_
  <br>传统对话旅游推荐偏重相关性与便利性，易助长热门拥挤与高碳出行。为此，作者提出基于 Multi-Agent 的框架 TRACE，通过编排器-工作者架构挖掘潜在可持续偏好并构建画像，结合智能体反事实解释与 LLM 澄清提问在不强迫的前提下引导绿色选择。用户研究与语义对齐分析证实，TRACE 在保障推荐质量与响应度的同时有效促进了可持续决策。

- **[Beyond Exposure Diversity: Debiasing News Consumption With Topic-Locality Calibration and Personalized Preview Nudges](https://doi.org/10.1145/3805712.3809534)** — `📎 Adjacent` · _University of Minnesota · Northwestern University_
  <br>针对新闻推荐中用户阅读地域覆盖失衡的问题，该研究围绕“个性化多样性助推（nudge）”框架探索如何拓展读者在国内与国际新闻间的消费广度。作者设计了主题-地域双重校准（topic-locality dual calibration）算法助推机制及基于 LLM 的新闻个性化展示助推策略，并在 POPROX 平台上开展了为期 5 周、覆盖 120 名美国读者的真实用户研究。交互日志与问卷分析表明，算法校准助推能有效提升曝光与实际消费多样性，而 LLM 展示助推的效果则因人而异，其中突出新文章与已读内容关联的预览方式优于泛化主题或无个性化展示。此外，纵向实验证明持续接触校准新闻有助于引导用户逐步养成兼顾国内与国际新闻的均衡阅读习惯。

- **[Bridging Behavior and Semantics for Time-aware Cross-Domain Sequential Recommendation](https://doi.org/10.1145/3805712.3809733)** — `📎 Adjacent` · _BIT · Xi'an Jiaotong University (XJTU) · Beijing Jiaotong University_
  <br>现有跨域序列推荐（CDSR）普遍忽略了不同域在相同时间间隔下交互频率与兴趣衰减速率的差异，且将语义偏好视为时间不变特征。为此，作者提出时间感知跨域序列推荐框架 BST-CDSR：其行为演化模块解耦长短期意图并采用带事件驱动更新的神经常微分方程（ODE）刻画连续时间偏好。同时，时间反事实增强语义生成器通过离散时间间隔词元与反事实扰动引导 LLM 提取时敏语义，再由时间偏好引导的域迁移模块自适应调控迁移权重以抑制负迁移。在真实数据集上的广泛实验证明，BST-CDSR 的推荐表现持续优于各类对比基线。

- **[Bridging Passive and Active: Enhancing Conversation Starter Recommendation via Active Expression Modeling](https://doi.org/10.1145/3805712.3808483)** — `📎 Adjacent` · _ByteDance_
  <br>LLM 对话式搜索中的开场白（Conversation Starters）推荐受限于“曝光—点击”闭环而易陷入热门回音室，而引入用户主动输入的自由查询又面临分布偏移与开放文本无法按 ID 统计流行度的瓶颈。为此，PA-Bridge 框架利用对抗分布对齐器弥合被动开场白与主动查询间的分布差异，并设计语义离散化器以支撑流式场景下的流行度去偏。在服务数亿用户的线上 A/B 测试中，PA-Bridge 实现功能渗透率 +0.54% 与用户活跃天数 +0.04% 的显著提升。

- **[Cheaper is Better: A Discount-Aware Network for Conversion Rate Prediction in E-commerce Recommendation System](https://doi.org/10.1145/3805712.3808419)** — `📎 Adjacent` · _Alibaba Group_
  <br>点击后转化率（CVR）预估长期关注数据稀疏与样本选择偏差，却忽略了商品折扣率这一影响购买决策的关键价格因素。为此，作者提出折扣感知网络 DANet，利用傅里叶时频变换模块捕捉商品长期折扣变化趋势，并借助分布去偏模块消除促销周期与组合购买引致的用户折扣率偏差。此外，DANet 引入显式折扣标签的监督回归辅助任务，以提升折扣表征的数值准确性。实验表明，DANet 在真实数据集上实现离线 AUC 提升 1.61%，并在阿里天猫 App 在线 A/B 测试中取得 pCVR +3.63% 与 GMV +2.23% 的收益。

- **[CoCo: Conformal Confidence Suppression to Optimize Search Results](https://doi.org/10.1145/3805712.3809847)** — `📎 Adjacent` · _Amazon_
  <br>在搜索结果页（SRP）中展示顶部排序内容并非总能带来正向收益，而既有基于 CATE 的因果增益抑制方法忽略了预测不确定性，容易导致过度抑制。为此，作者提出保形置信抑制器（Conformal Confidence, CoCo），将不确定性量化显式融入因果增益建模中，从而在恰当上下文下审慎抑制低价值内容。在受控合成数据集及线上真实流量测试中，CoCo 均优于既有基线并在收入与利润指标上取得统计显著的提升。

- **[Counterfactual Multi-task Learning for Delayed Conversion Modeling in E-commerce Sales Pre-Promotion](https://doi.org/10.1145/3805712.3809849)** — `📎 Adjacent` · _Alibaba Group_
  <br>电商大促预热期用户常通过搜索加购等待折扣，使转化集中在促销当日爆发而非连续分布，现有延迟转化建模忽略了这一独特的分布偏移。为此，作者提出反事实多任务延迟转化模型 CM-DCM，利用历史预热期数据联合建模直接转化与延迟转化。该模型设计了个性化用户行为门控模块以缓解预热期样本稀疏问题，并引入反事实因果机制刻画从加购（ATC）到延迟转化的转移概率。离线对比与大促期间在线 A/B 测试表明，CM-DCM 显著优于主流延迟 CVR 模型，并有效提升了广告收入、延迟转化 GMV 与整体 GMV。

- **[Cross-Category Basket Recommendation via Transactional Debiasing and Graph Propagation](https://doi.org/10.1145/3805712.3808425)** — `📎 Adjacent`
  <br>该研究聚焦于跨品类购物篮推荐（Cross-Category Basket Recommendation）任务，旨在精准建模用户在同一篮子中跨品类搭配购买的商品关联。技术路线上主要结合交易去偏（Transactional Debiasing）与图传播（Graph Propagation）机制，以消除历史交易数据中的偏差并捕捉高阶跨品类协同信号。（官方索引暂缺原文摘要）

- **[Debiased Recommendation Beyond the Positive Propensity Assumption](https://doi.org/10.1145/3805712.3809636)** — `📎 Adjacent` · _Chinese Academy of Sciences (CAS) · Zhejiang University (ZJU) · Peking University (PKU) (+1)_
  <br>现有基于倾向性得分（IPS 与 DR）的去偏 CVR 预估方法依赖严格正倾向性假设，但在外卖超距拦截等存在零倾向性“外推样本”的场景中，这类估计器在理论上会产生偏差。作者证明了零倾向性样本导致的偏差并提出 ExtraDebias 方法，先训练倾向性模型识别极小倾向性的外推样本，进而估计其伪标签区间并推导外推样本学习目标的上界。通过最小化该上界实现外推样本的去偏学习，同时在非外推样本上沿用标准 IPS 保证无偏性。四个真实离线数据集及线上 A/B 测试显示，ExtraDebias 有效降低了外推样本误差并取得最优性能。

- **[Diagnosing and Mitigating Mid-Sequence Degradation in Recommender Systems](https://doi.org/10.1145/3805712.3809738)** — `📎 Adjacent` · _UTS · City University of Macau · Education University of Hong Kong_
  <br>注意力序列推荐存在系统性“中间迷失”现象，即使迁移协同信号位置，注意力仍呈 U 型聚焦首尾而忽略中部有效行为，证实其源于架构本身。论文提出即插即用的位置偏置解耦与校准框架，在训练期施用偏置自适应掩码，并在推理期通过反事实 logit 校准消除残留位置效应。多数据集实验证实其持续提升排序质量，消融实验验证了双组件的独立贡献。

- **[RecPFN: Prior-Fitted Networks for In-Context-Based Recommendations](https://doi.org/10.1145/3805712.3809696)** — `📎 Adjacent`
  <br>针对跨域及冷启动场景下序列推荐对大量真实交互微调的依赖，该研究提出将上下文学习（ICL）引入序列推荐的先验拟合网络 RecPFN。该模型完全在基于广泛结构因果先验采样的合成点击流环境中预训练，从而学会对小规模支持集执行摊销贝叶斯推理。推理阶段，轻量级 decoder-only Transformer 仅需以少量目标域序列为上下文条件，即可在单次前向传播中免参数更新完成下一物品预测。在 8 个公开基准上的评测表明，RecPFN 取得了最优零样本（zero-shot）性能，且在低算力与少样本条件下可媲美有监督方法。

- **[Revisiting the Role of Learned Attention Weighting in SASRec](https://doi.org/10.1145/3805712.3809967)** — `📎 Adjacent` · _Hokkaido University_
  <br>以 SASRec 为代表的因果自注意力序列推荐模型通常假定学得的非均匀注意力权重起关键作用，但其究竟何时真正影响预测性能尚不明确。为此，作者在 14 个基准数据集上对比了标准 SASRec 与将注意力权重替换为均匀聚合的受控变体，发现均匀聚合在多数数据集上竟能取得相近性能，仅在特定数据集上存在明显差异。为解释这一现象，研究提出分阶段范数分解方法以量化块内的自保留与跨位置混合程度，揭示出低混合稳健、高混合多敏感等不同机制状态。该工作为诊断序列推荐中注意力权重是否真正发挥功能性作用提供了实用工具。

- **[XFoodRec: An Explainable Mobile Recommender for Personalized Healthy Eating](https://doi.org/10.1145/3805712.3808380)** — `📎 Adjacent` · _University of Oulu_
  <br>食物推荐系统常受流行度偏差影响而偏向不健康食谱，且在真实移动端开展可解释健康推荐的在线用户实验面临较高的工程门槛。为此，作者推出了可扩展的移动研究平台 XFoodRec，将个性化食谱推荐与基于 LLM 的解释流水线相结合，能够把结构化营养数据转化为富有说服力的自然语言推荐理由。平台内置自动化 A/B 测试框架以分流评估解释机制对真实饮食决策与参与度的影响，为研究者打通了离线算法验证与移动端在线行为研究之间的鸿沟。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（10 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[Conv-FinRe: A Conversational and Longitudinal Benchmark for Utility-Grounded Financial Recommendation](https://doi.org/10.1145/3805712.3808658)** — `🤖 Core-Agent` · _Georgia Institute of Technology · Columbia University · California State University, Monterey Bay (+4)_
  <br>现有推荐基准多以模仿用户行为作为唯一真值，但在金融投顾场景中，投资者受市场波动影响的行为往往短视且含噪声，易将行为拟合与长期决策质量相混淆。论文推出对话式纵向股票推荐基准 Conv-FinRe，基于真实市场数据、人类决策轨迹及受控投顾对话，要求 LLM 结合访谈与市场语境生成固定期限排序。该基准提供多视角参考以区分描述性行为与基于风险偏好的规范性效用，用于诊断模型是否真正理性分析。主流 LLM 评测揭示了理性决策与行为对齐间的张力：高风险效用模型常偏离用户选择，而高行为对齐模型易过拟合短期噪声。

- **[Towards a General Intelligent Information Agent: Framework, Models, and Evaluation](https://doi.org/10.1145/3805712.3808543)** — `🤖 Core-Agent` · _UIUC_
  <br>针对现有搜索与推荐等 IR 系统孤立部署导致用户信息分散、任务支持碎片化的问题，本文提出通用智能信息体 GIANT，旨在统一多模态信息获取并提供个性化任务完成。论文将其形式化为最小化用户精力与资源开销的交互智能体，建立包含 Situation、Content、Task 与 User 四大组件模型的概率建模框架。文中进一步讨论了基于通用 MDP 架构生成交互策略的方法，并提出利用 User Simulation 进行评测及未来研究方向。

- **[Verifiable User Simulation for Search and Recommendation Systems](https://doi.org/10.1145/3805712.3808645)** — `🤖 Core-Agent` · [`arXiv:2606.14474`](https://arxiv.org/abs/2606.14474) · _RMIT University_
  <br>基于 LLM 的 User Simulator 虽广泛用于搜索与推荐评测，但普遍存在决策不透明、难核验人设一致性及易受用户背景偏见影响的问题。本教程提出一种可验证的工程化设计审计框架，包含结构化 Persona、Contract、人机对照执行、Trace、验证、反馈及 Refinement 闭环七个可审计组件。通过推荐列表评估与查询构造两项实操，参与者可端到端检验模拟器的保真度、可信度与偏见。

- **[Bridging LLM Embeddings and VAE Parameters for Disentangled Recommendation](https://doi.org/10.1145/3805712.3809537)** — `📎 Adjacent` · _SMU_
  <br>针对传统 VAE 解耦推荐仅靠交互数据缺乏语义支撑、而现有 LLM 融合方法多停留在单兴趣或浅层表征对齐的问题，本文提出将 LLM 嵌入直接桥接至 VAE 参数空间的新范式。该框架设计超网络，以 LLM 推导的用户嵌入为条件直接生成控制兴趣发现的解耦 VAE 参数，从而在保留解耦建模能力的同时将结构化语义先验注入底层参数空间。多个基准数据集上的实验表明，该方法在多兴趣解耦推荐上取得了显著性能提升。

- **[CATS: Cluster-Aware Thompson Sampling for Negative Mining in Sequential Recommendation](https://doi.org/10.1145/3805712.3809539)** — `📎 Adjacent` · _University of Pisa · Istituto Nazionale di Geofisica e Vulcanologia · Sapienza University of Rome_
  <br>针对序列推荐常规负采样易引入无信息样本、流行度偏差及假负样本的问题，论文提出融合无监督聚类与多臂老虎机的自适应负采样方法 CATS。基于假负样本多落入正样本同簇而真难负样本常位于近邻簇的规律，CATS 从同簇、近邻簇与其余空间自适应采样，并随训练衰减同簇采样概率以抑制假负样本累积。在 SASRec、BERT4Rec 等模型及三个基准数据集上，CATS 的 NDCG@10 较常规及先进采样方法分别提升超 20% 与 16%。

- **[FAVE: Flow-based Average Velocity Establishment for Sequential Recommendation](https://doi.org/10.1145/3805712.3809653)** — `📎 Adjacent` · _UESTC_
  <br>现有基于“噪声到数据”范式的流匹配生成推荐存在先验失配问题（从无信息噪声出发导致采样轨迹冗长）与线性冗余（迭代求解器在确定性偏好转移上浪费算力）。为此，论文提出支持单步生成的平均速度流框架 FAVE，第一阶段通过双端语义对齐约束用户历史与目标物品以防表征坍缩。第二阶段引入基于历史掩码嵌入的语义锚点先验，学习全局平均速度并利用 JVP 一致性约束拉直轨迹，实现单步生成。三个基准的实验证明，FAVE 在取得最优推荐性能的同时将推理效率提升了一个数量级。

- **[From Top-1 to Top-K: A Reproducibility Study and Benchmarking of Counterfactual Explanations for Recommender Systems](https://doi.org/10.1145/3805712.3808574)** — `📎 Adjacent` · [`arXiv:2604.19663`](https://arxiv.org/abs/2604.19663) · _VNU University of Engineering and Technology · Delft University of Technology_
  <br>现有推荐系统反事实解释（CE）方法长期采用异构评测协议，导致实验难以复现与公平对比。为此，该研究构建了统一基准评测框架，按解释形式（隐式/显式）、评估粒度（单物品/Top-K 列表级）与扰动范围（交互向量/交互图）三个维度，系统复现并重估了 11 种主流 CE 方法（含原生解释器与图解释器）。基于 3 个真实数据集与 6 类推荐模型的实验发现，有效性—稀疏度权衡高度依赖具体方法与设置（尤以显式格式最为明显），且各方法在单物品级与列表级评估下的表现基本一致。此外，评测还揭示部分图反事实解释器在大规模推荐图上存在显著的可扩展性瓶颈。

- **[PGSF: Profile-Guided Semantic Fusion for Decoupled Industrial Pre-Ranking](https://doi.org/10.1145/3805712.3808480)** — `📎 Adjacent` · _Alibaba Group_
  <br>工业级粗排（pre-ranking）普遍采用的双塔架构虽兼顾推理效率，却因表征解耦而限制了用户与物品间的细粒度语义交互。为此，作者提出即插即用框架 PGSF，在保持推理阶段双塔解耦的同时于训练期注入目标物品引导。PGSF 由对比学习的画像-物品语义对齐模块（PISA）、基于 RQ-VAE 构建离散语义空间的多兴趣建模模块（MISM）以及分层自适应融合模块（MLAF）组成，并联合优化排序、对齐与兴趣预测损失。在天猫（Tmall）App 的评估中，PGSF 平滑接入现有系统并取得了 uCTR +2.66% 与 IPV +3.13% 的提升。

- **[Think, But Don't Tell: Implicit Reasoning for LLM-based Sequential Recommendation via Multi-Teacher Distillation](https://doi.org/10.1145/3805712.3809758)** — `📎 Adjacent` · _Peking University (PKU) · Xi’an Jiaotong-Liverpool University_
  <br>在序列推荐中引入 LLM 的显式 CoT 推理虽能深化偏好理解，却面临大模型资源受限与自回归生成推理链延迟过高的双重部署瓶颈。为此，作者提出多教师蒸馏隐式推理框架 IRMD，将教师 LLM 的推理能力“编译”至轻量级小语言模型（SLM）。IRMD 先通过多教师 CoT 合成与双约束拒绝采样模块生成高质量、多样化的推理路径，再经退火调度推理蒸馏策略引导学生在训练中从模仿显式 CoT 逐步过渡到纯隐式推理。多个基准数据集上的实验证实，IRMD 在推荐准确率与推理效率上均显著优于现有最优基线。

- **[Unifying Search and Recommendation in LLMs via Gradient Multi-Subspace Tuning](https://doi.org/10.1145/3805712.3809719)** — `📎 Adjacent` · _Leiden University · Helmholtz Center for Information Security_
  <br>在基于 LLM 统一搜索与推荐（S&R）时，全量微调开销过大，而参数高效微调（PEFT）又面临跨任务梯度冲突以及过拟合引发的通用知识扭曲与意图理解偏移问题。作者提出梯度多子空间微调框架 GEMS，通过多子空间分解将共享信号与任务特有优化信号解耦至互补低秩子空间，消除跨任务梯度干扰。同时引入零空间投影（Null-Space Projection），将参数更新约束在与通用知识空间正交的子空间内以保持推理能力。基准实验表明，GEMS 在搜索与推荐任务上一致优于 SOTA 基线，且在十亿参数级 LLM 上增益稳定。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（5 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[DPEO: Dynamic Preference Evolution Optimization for Self-Evolving CTR Prediction](https://doi.org/10.1145/3805712.3808390)** — `🤖 Core-Agent` · _JD.com_
  <br>传统 CTR 预测受限于单策略单体架构，因缺乏竞争与多样性易陷入局部最优。论文提出协同演进框架 DPEO，将单体解耦为双子学习器，由角色仲裁器按批动态指定优者为 Reference Policy、另一方为 Target Policy，依托概率与 logit 空间的不对称梯度流实现交替自演进。公开基准及百亿级工业数据实验表明，DPEO 显著优于现有最优模型。

- **[ERASE - A Real-World Aligned Benchmark for Unlearning in Recommender Systems](https://doi.org/10.1145/3805712.3808596)** — `📎 Adjacent` · [`arXiv:2603.08341`](https://arxiv.org/abs/2603.08341) · _Berlin Institute for the Foundations of Learning and Data · Technische Universität Berlin · University of Amsterdam (UvA)_
  <br>现有推荐机器遗忘基准多限于协同过滤且忽视顺序删除与效率约束，脱离真实部署。作者构建大规模基准 ERASE，涵盖协同过滤、会话与下一篮子三大任务及顺序删敏、去噪场景，在 9 个数据集与 9 个模型上评测 7 种遗忘算法并释放超 600 GB 产物。评测发现，通用近似遗忘在连续删除下对注意力与循环模型表现脆弱，而推荐专用遗忘方法整体更稳健。

- **[FedMM: Federated Collaborative Signal Quantization for Multi-Market CTR Prediction](https://doi.org/10.1145/3805712.3809654)** — `📎 Adjacent` · _Shenzhen University · Shenzhen Technology University_
  <br>多市场推荐集中式训练有隐私风险，传统联邦聚合又难克服市场异质性与不相交 ID 空间问题。论文提出联邦协同信号量化方法 FedMM 用于多市场 CTR 预测，利用带双层码本的 RQ-VAE 实现隐私传输与 ID 对齐：全局联邦码本聚合跨市场共性，局部码本学习市场特性，并将离散码融入下游 CTR 模型。基准实验表明，FedMM 在隐私保护下显著提升了预测精度。

- **[SAER: Scalable Assessment of E-commerce Recommendations using Large Language Models](https://doi.org/10.1145/3805712.3808462)** — `📎 Adjacent` · _Amazon_
  <br>针对电商推荐算法选型中人工评估耗时主观、而 nDCG 等离线指标与真实偏好脱节的痛点，本文提出基于 LLM 裁判的可扩展评估框架 SAER。该框架采用逐点过滤与成对比较两阶段机制评判推荐质量，其中逐点一致性（κw=0.58）超越人类标注员间水平（0.38），成对评估在位置偏差一致率与对抗检测率上分别达 88.0% 与 91.0%。千万级曝光线上案例显示 SAER 优选算法取得显著 CTR 提升，且单次评估仅耗时约 30 分钟、成本 28 美元。

- **[Trustworthy Personalized Retrieval in the LLM Era: Fairness, Bias Awareness, Privacy, and Multimodality](https://doi.org/10.1145/3805712.3808647)** — `📎 Adjacent` · _Universität Koblenz · University of Sheffield · City St George's, University of London_
  <br>随着 LLM 与多模态深度学习广泛赋能个性化检索与推荐，自适应端到端链路中的偏见放大、公平性缺失、隐私泄露及对话式界面下的溯源透明性挑战日益突出。本专题教程（Tutorial）从检索视角系统梳理了可信个性化技术体系，涵盖排序与聚类中的公平性度量与纠偏、偏见感知的交互式检索设计，以及面向邮件与生活日志等场景的隐私保护个人信息检索。此外，教程还深入剖析了多模态及检索增强生成式推荐中的新风险，为从业者提供具体的评测协议、常见失效模式与端到端管线审计蓝图。
