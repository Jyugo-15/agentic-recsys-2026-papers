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
  <br>**问题与动机**：在端侧部署 2B 级小参数 LLM 时，不同模型在各类用户画像上的行为表现差异显著，单一固定模型难以泛化到多样用户，且现有模型选择方式缺乏透明依据。
  <br>**核心方法**：提出画像驱动的可解释模型推荐智能体 PEARL，先刻画各候选端侧模型的画像对齐指纹，再将其分解投影到低相关性的共享潜空间；推理时将新用户画像映射至同一潜空间即可直接匹配最优端侧模型，并依据主导潜维度给出自然语言选择解释。

- **[Beyond Item IDs: Scaling Short-Form-Video Recommendation via Semantic-Native Long Sequence Modeling](https://doi.org/10.1145/3805712.3808503)** — `📎 Adjacent` · _Google / DeepMind_
  <br>**问题与动机**：短视频超长用户序列建模受限于双重瓶颈：传统正交 Video ID 缺乏内容关联且嵌入表庞大，而自注意力的二次方复杂度严重限制了工业严苛延迟下可建模的序列长度。
  <br>**核心方法**：提出面向超长序列建模的语义原生框架：先采用深度截断的粗粒度内容原生 Semantic ID 压缩嵌入表规模并借由共享语义前缀泛化冷启动内容；再设计全局感知压缩 Transformer，利用非参数时间折叠与统一全局查询融合高效压缩序列，突破自注意力内存与算力限制。

- **[Countering Interest Over-Smoothing: Distilling Latent Factors via Diffusion for Multi-Interest Retrieval](https://doi.org/10.1145/3805712.3809736)** — `📎 Adjacent` · _Northeastern University · Xiaohongshu_
  <br>**问题与动机**：多兴趣召回常采用注意力加权聚合历史行为，易造成表征过平滑并稀释局部强共现偏好；而现有重构下一物品的扩散模型又容易使多元兴趣坍缩为单一模态。
  <br>**核心方法**：提出模型无关的扩散多兴趣蒸馏框架 DMI，直接重构多兴趣向量以保留兴趣间的分布独立性；其中交叉 Transformer 从指定历史行为提取兴趣特定信息以引导解耦扩散，并设计梯度反传策略解耦重构损失与推荐损失的联合优化以稳固训练。

- **[Learning to Forget: Satiation-Aware Long-Sequence Transducers for Mitigating Post-Purchase Redundancy](https://doi.org/10.1145/3805712.3808427)** — `📎 Adjacent` · _Alibaba Group_
  <br>**问题与动机**：传统序列推荐将所有交互等同为正向偏好累积，忽略了电商场景中“购买”往往标志着特定意图终结（动作-意图不对称性），从而导致严重的购后冗余推荐。
  <br>**核心方法**：提出饱腹感感知框架 SAM：以双路径交叉注意力追溯抑制已购意图对应的历史点击并抽取复购节律；由自适应饱腹感门控在购后抑制已满足兴趣并随复购周期临近渐进唤醒；同时引入自监督下次购买时间预测任务隐式学习商品生命周期。

<a id="t2"></a>
### 🛠️ 规划、工具调度与对话 Agent / Planning, Tools & Conversational Agents（4 篇）

> 整理工具集成/路由、多智能体规划与辩论、主动追问澄清、隐性约束挖掘与无解拒答。

- **[A Standardized Re-evaluation of Conversational Recommender Systems on the ReDial Dataset](https://doi.org/10.1145/3805712.3808573)** — `🤖 Core-Agent` · [`arXiv:2605.13053`](https://arxiv.org/abs/2605.13053) · _University of Stavanger_
  <br>**问题与动机**：ReDial 是对话推荐领域最常用的基准数据集，但各研究在数据预处理、真实物品定义、LLM 底座选择及外部数据使用上的差异，使跨方法性能难以公平比较且真实对话效用被掩盖。
  <br>**核心方法**：在统一标准化条件下对三类架构共七种主流对话推荐方法开展可复现与可重复性重估：严格对齐数据预处理与目标定义以剥离 LLM 骨干容量与外部数据等混淆因素，区分新颖性评测与“重复捷径”效应，并引入以用户为中心的效用指标替代单一召回率进行诊断分析。

- **[Building a Production Shopping Agent at Scale](https://doi.org/10.1145/3805712.3808408)** — `🤖 Core-Agent` · _Amazon_
  <br>**问题与动机**：将对话式购物智能体从研究原型推向大规模工业生产时，系统必须同时在准确率、低延迟、可靠性与成本控制上满足严苛约束，单纯的 LLM 原型难以可靠承接海量真实流量。
  <br>**核心方法**：总结大规模工业级单一购物智能体的系统构建范式，将智能体推理与生产感知检索、Tool Use 编排及系统级延迟与成本优化深度耦合，使单一入口能够在高并发真实流量下稳定支撑商品发现、购物问答与代理式行动。

- **[Multi-Agentic Recommender Systems: Foundations, Perspectives, and Lessons from Large Scale Deployments in eCommerce](https://doi.org/10.1145/3805712.3808643)** — `🤖 Core-Agent` · _Walmart · Polytechnic University of Bari_
  <br>**问题与动机**：融合 LLM 与 `Multi-Agent` 编排的智能体推荐系统虽能支持多步推理与 `Tool Use`，但如何在工业级电商场景中跨越从架构设计到大规模落地的鸿沟仍缺乏系统方法论指导。
  <br>**核心方法**：面向多智能体推荐系统构建实战教程框架：首先阐明生成式推荐向智能体范式演进的理论基础与可复用设计模式，随后剖析工业界核心部署领域与编排框架，最后结合完整项目案例追踪从需求界定、建模到上线监控的全生命周期工程实践经验。

- **[When and How to Ask: Dynamic Preference Elicitation Strategies for Conversational Recommendation](https://doi.org/10.1145/3805712.3809624)** — `🤖 Core-Agent` · [`arXiv:2607.06765`](https://arxiv.org/abs/2607.06765) · _University of Sheffield_
  <br>**问题与动机**：对话式推荐依赖偏好引导主动采集用户线索，但现有研究多侧重显式物品属性询问且采用静态策略，对“何时询问”以及“不同对话阶段如何动态切换属性级与物品级引导”缺乏系统探索。
  <br>**核心方法**：从阶段感知视角研究动态偏好引导并提出三部分设计：实证揭示早期适用属性询问、偏好明晰后适用物品引导的阶段规律；构建包含引导必要性与策略标注的数据集 InPE；提出基于混合专家架构（MoE）的策略建模模型 COPE，依据对话上下文动态决策引导时机与方式。

<a id="t3"></a>
### 🧬 生成式推理与 Semantic ID / Generative Reasoning & Semantic ID（42 篇）

> 覆盖生成式推荐/检索、Semantic ID 词表与对齐、扩散/流匹配推荐与思维链推理。

- **[Adaptive Autoguidance for Item-Side Fairness in Diffusion Recommender Systems](https://doi.org/10.1145/3805712.3809912)** — `📎 Adjacent` · _Johannes Kepler University of Linz_
  <br>**问题与动机**：扩散推荐系统虽能取得较高推荐精度，但生成过程中易受流行度偏差影响，导致不同流行度物品的曝光分配严重失衡，损害物品侧公平性。
  <br>**核心方法**：提出结合自适应自引导的公平扩散推荐模型 A2G-DiffRec，利用同架构但训练程度较弱的自身版本引导主扩散模型，训练时不再使用固定引导权重，而是在公平感知正则化项监督下自适应学习主弱模型输出的融合权重，以均衡不同流行度物品的曝光。

- **[Adaptive Mix Preference Optimization for Generative Recommendation](https://doi.org/10.1145/3805712.3809727)** — `📎 Adjacent` · _Waseda University · JD.com · Harbin Institute of Technology (HIT)_
  <br>**问题与动机**：生成式推荐的两阶段偏好对齐面临用户反馈异构且充满不确定性的痛点，现有对比偏好目标不仅难区分不同意图置信度，还易引发似然偏移并依赖额外的参考模型。
  <br>**核心方法**：提出无需参考模型的自适应混合偏好优化框架 AMPO。基于模型自身概率比构建样本级自适应目标边际，对高置信交互赋予完整边际强化排序、对模糊交互收缩边际防过拟合，并引入偏好物品的负对数似然正则项混合优化以抑制正负样本概率同步塌缩的似然偏移。

- **[Beyond Unimodal Perspectives: Generative Retrieval with Multimodal Semantics](https://doi.org/10.1145/3805712.3809844)** — `📎 Adjacent` · _University of Michigan · Snap_
  <br>**问题与动机**：现有生成式检索多局限于单模态构建语义标识，而简单多模态融合又面临单模态主导的敏感性问题，以及不同模态 `Semantic ID` 间缺乏对应关系的对齐难题。
  <br>**核心方法**：提出增强型晚期融合框架 MGR-LF++，在多模态生成式检索中引入对比模态对齐机制以强制跨模态语义表征保持一致，并在序列生成过程中嵌入特殊标记来维持自回归解码的完整性，从而稳健融合多模态信息。

- **[Bi-Level Optimization for Generative Recommendation: Bridging Tokenization and Generation](https://doi.org/10.1145/3805712.3809632)** — `📎 Adjacent` · _USTC · Beihang University · National University of Singapore (NUS)_
  <br>**问题与动机**：生成式推荐通常顺序或交替独立训练分词器与推荐器，忽略了二者间的相互依赖，导致分词器缺乏推荐目标的直接指导，产出的物品标识次优并制约生成推荐效果。
  <br>**核心方法**：提出双层优化框架 BLOGER，将分词与生成纳入统一优化过程：下层基于离散序列训练推荐器，上层同时依据分词重构损失与推荐损失反向优化分词器；引入元学习实现高效双层求解，并采用梯度手术消解上层更新中的梯度冲突。

- **[Bridging the Gap: An End-to-End Framework for Decoupled Alignment in Dynamic Semantic ID Generation](https://doi.org/10.1145/3805712.3808454)** — `📎 Adjacent` · _Ant Group_
  <br>**问题与动机**：基于 MLLM 生成的 Semantic ID 富含内容语义却缺乏捕获用户行为所需的协同信号，同时静态生成方式无法适应演化的数据分布而导致码本漂移。
  <br>**核心方法**：提出基于解耦表征对齐的动态端到端 Semantic ID 生成框架，将 MLLM 内容表征与协同过滤表征拆分为共享与私有分量进行对齐，并通过分层自适应融合模块注入 RQ-VAE，在联合优化语义粒度与协同感知的同时支持码本动态更新。

- **[Bridging the Gap: Generative Retrieval via Query-to-Multi-Span Framework for Effective E-commerce Search](https://doi.org/10.1145/3805712.3808479)** — `📎 Adjacent` · _Chinese Academy of Sciences (CAS) · JD.com · Tsinghua University_
  <br>**问题与动机**：生成式检索常用 Semantic ID 作为文档标识，但其不透明性及刚性映射难以适应电商动态库存与可解释性需求，而从简短查询直接生成完整噪声商品标题也极易出错。
  <br>**核心方法**：提出面向电商搜索的 Query-to-Multi-Span 生成式检索框架。放弃不透明的 Semantic ID 与完整标题，训练自回归模型直接依据查询生成可解释的多片段关键标识，结合点击日志对齐用户偏好，并在解码时通过基于约束的束搜索抽取核心片段完成精准且透明的商品检索。

- **[CARD: Non-Uniform Quantization of Visual Semantic Unit for Generative Recommendation](https://doi.org/10.1145/3805712.3809538)** — `📎 Adjacent` · [`arXiv:2604.26427`](https://arxiv.org/abs/2604.26427) · _UESTC · Southwestern University of Finance and Economics_
  <br>**问题与动机**：两阶段生成式推荐在构建 `Semantic ID` 时缺乏足够的异构融合监督信号，且推荐场景中高度非均匀的物品语义嵌入分布容易导致码字负载不均与自回归生成偏差。
  <br>**核心方法**：提出非均匀量化框架 CARD：在编码前先构建视觉语义单元，将文本、视觉与协同信号统一为结构化视觉表征以缩小语义鸿沟；同时设计带可学习可逆非均匀变换的残差量化模块 `NU-RQ-VAE`，将偏态语义分布映射至均衡潜空间以提升码本利用与量化精度。

- **[Differentiable Semantic ID for Generative Recommendation](https://doi.org/10.1145/3805712.3809641)** — `📎 Adjacent` · _University of Glasgow · Shandong University · Telefónica Innovación Digital (+1)_
  <br>**问题与动机**：生成式推荐的离散 `Semantic ID` 通常静态独立训练，仅服务内容重构而与推荐目标失配；若直接使索引可微，早期确定性分配又会限制码本探索，导致码本坍缩与训练不稳定。
  <br>**核心方法**：提出可微语义索引框架 DIGER，在量化分配中引入 Gumbel 噪声以显式鼓励早期码本探索、缓解坍缩并提升码字利用率；随后通过两种不确定性衰减策略逐步降低噪声强度，实现从早期探索到稳定利用的平滑过渡，从而对齐索引与推荐目标。

- **[Drift-Aware Incremental Token Adaptation with Collaborative Semantics for Generative Recommendation](https://doi.org/10.1145/3805712.3809645)** — `📎 Adjacent` · _Fudan University · Microsoft_
  <br>**问题与动机**：生成式推荐通常将物品编码为离散词元表征，但动态推荐场景中用户行为与物品分布会随时间发生漂移，静态词元面临表征失效与增量适配困难的挑战。
  <br>**核心方法**：聚焦生成式推荐场景下的分布漂移问题，围绕“漂移感知的增量词元适配”切入，将协同语义信息融入离散词元的增量更新机制中，以在动态演化的数据分布下维持词元表征的适应性。（官方索引暂缺原文摘要）

- **[Dual-Diffusional Generative Fashion Recommendation](https://doi.org/10.1145/3805712.3809557)** — `📎 Adjacent` · _SMU · Shandong University_
  <br>**问题与动机**：现有生成式时尚推荐多依赖历史交互中的隐式视觉嵌入，容易混入与偏好无关的噪声而削弱行为建模，且通常仅生成图像，缺乏语义层面的可解释性。
  <br>**核心方法**：提出图文联合的双扩散生成式时尚推荐架构 DualFashion，采用含图像与文本双分支的扩散 Transformer，以结构化属性级描述和视觉穿搭共同作为条件信号建模用户行为，同步生成搭配和谐的商品图像与文本解释，并结合文本增强微调以低开销提升生成多样性。

- **[Factorized Latent Reasoning for LLM-based Recommendation](https://doi.org/10.1145/3805712.3809559)** — `📎 Adjacent` · [`arXiv:2604.26760`](https://arxiv.org/abs/2604.26760) · _UNSW Sydney · Meituan_
  <br>**问题与动机**：现有面向推荐系统的 `LLM` 隐式推理方法通常仅用单一隐向量表征用户意图，难以刻画真实交互中多维度、多侧面的复杂偏好结构。
  <br>**核心方法**：提出因子化隐式推理框架 FLR，通过轻量级多因子注意力模块迭代提炼隐式思考表征，使各解耦因子分别聚焦交互历史的不同侧面；引入正交、注意力多样性及稀疏正则约束动态聚合各因子贡献，并结合 `GRPO` 在隐式推理空间内直接完成稳定策略对齐。

- **[Filling the Gaps: Selective Knowledge Augmentation for LLM Recommenders](https://doi.org/10.1145/3805712.3809656)** — `📎 Adjacent` · _Pohang University of Science and Technology · Korea University_
  <br>**问题与动机**：LLM 预训练接触各物品的信息极不均衡，导致无微调推荐存在知识鸿沟；现有方法对输入中所有物品统一追加外部信息，既浪费有限上下文预算又会干扰已知物品推理。
  <br>**核心方法**：提出无需微调的选择性知识增强框架 KnowSACKP。通过对比知识探测评估 LLM 捕捉物品协同关系的内在知识掌握程度，精准识别存在知识缺口的物品并仅对其按需注入外部信息，从而把有限上下文预算集中用于真正需要补充知识的物品。

- **[From Clues to Generation: Language-Guided Conditional Diffusion for Cross-Domain Recommendation](https://doi.org/10.1145/3805712.3809563)** — `📎 Adjacent` · _Anhui University_
  <br>**问题与动机**：跨域推荐通常依赖重叠用户作为知识迁移锚点，但现实场景中重叠用户极其稀缺，绝大多数单域用户缺乏显式对齐信号，导致细粒度偏好迁移难以有效开展。
  <br>**核心方法**：提出融合 LLM 与扩散模型的 LGCD 框架：先利用 LLM 推理单域用户的潜在目标域偏好并映射至真实物品构建伪重叠交互，区分真伪通路并施加监督约束抑制噪声，再由条件扩散架构依据源域模式引导生成目标用户表征。

- **[Full Retraining, Incremental Fine-tuning, and Hybrid Serving: Model Updating and Serving for Industrial Generative Recommender Systems](https://doi.org/10.1145/3805712.3808403)** — `📎 Adjacent` · _Hong Kong Polytechnic University (PolyU) · Huawei_
  <br>**问题与动机**：工业界生成式推荐在动态环境中面临模型更新难题：基于滑动窗口全量重训耗时昂贵，而仅用近期数据增量微调则易引入分布偏差与灾难性遗忘。
  <br>**核心方法**：系统研究生成式推荐的模型更新策略并提出混合服务框架：在长期历史数据上维护稳定的基础模型，对近期交互轻量微调得到更新模型；线上推理时将有新鲜行为信号的用户路由至更新模型，其余用户由基础模型服务，从而平衡适应性、稳定性与成本。

- **[GFlowGR: Fine-tuning Generative Recommendation Frameworks with Generative Flow Networks](https://doi.org/10.1145/3805712.3809663)** — `📎 Adjacent` · _City University of Hong Kong (CityU) · Alibaba Group_
  <br>**问题与动机**：现有生成式推荐仅针对单个正样本做逐点预测且对所有交互一视同仁，与线上需返回高价值多样化候选集的诉求失配，而常规奖励微调又缺乏细粒度的标记级监督信号。
  <br>**核心方法**：将生成式推荐重构为序列集合生成任务并提出 GFlowGR 微调框架：通过轨迹采样器从候选集中构建训练轨迹以支持集合级学习，利用行为感知奖励模型量化物品效用，再借助生成流网络目标函数提供标记级监督，使生成概率精确对齐物品价值。

- **[Gated Bidirectional Linear Attention for Generative Retrieval](https://doi.org/10.1145/3805712.3808495)** — `📎 Adjacent` · _Yandex_
  <br>**问题与动机**：生成式检索的编码器-解码器架构中，双向注意力编码器虽能显著提升长历史序列的表征质量，但其二次方复杂度使超长历史成为延迟瓶颈，而现有亚二次方注意力多局限于单向因果形式。
  <br>**核心方法**：提出线性时间复杂度的门控双向线性注意力层 GBLA，在核化线性注意力中融入一维局部因果卷积、用于软遗忘的序列级键门控以及门控 RMSNorm 输出三大轻量组件，并采用自注意力与 GBLA 按 1:2 交替堆叠的混合编码器兼顾长序列建模质量与推理效率。

- **[GenRecEdit: Adapting Model Editing for Generative Recommendation with Cold-Start Items](https://doi.org/10.1145/3805712.3809662)** — `📎 Adjacent` · _Renmin University of China (RUC) · University of International Business and Economics_
  <br>**问题与动机**：生成式推荐在冷启动物品上极易失效而重训代价高昂；若直接迁移 NLP 模型编辑技术，推荐序列又缺乏显式主宾结构及固定共现模式，导致多标记注入不可靠。
  <br>**核心方法**：提出面向生成式推荐的模型编辑框架 GenRecEdit：显式建模完整交互上下文与下一 `Semantic ID` 标记间的内在映射以弥补句法结构缺失，采用迭代式标记级编辑逐位注入物品标识，并引入一对一触发机制隔离推理阶段多次编辑间的相互干扰。

- **[Generative Enhanced Modeling: A Collaborative Framework for Enhancing User Representations via Semantic ID](https://doi.org/10.1145/3805712.3808448)** — `📎 Adjacent` · _Ant Group_
  <br>**问题与动机**：传统基于物品 ID 的序列模型在面对低活或新用户稀疏且含噪的交互行为时极易脆弱，且仅依赖个体历史进行兴趣归纳容易加剧信息茧房、限制探索空间。
  <br>**核心方法**：提出生成式增强建模框架 GEM，将兴趣建模从个体行为归纳转向群体经验迁移：先构建基于 LLM 的 `Semantic ID` 与表征以引入语义共享，再基于信息论在用户级与物品级执行多阶段去噪，从而抑制奖励驱动噪声并保留目标感知的泛化信号。

- **[ItemRAG: Item-Based Retrieval-Augmented Generation for LLM-Based Recommendation](https://doi.org/10.1145/3805712.3809942)** — `📎 Adjacent` · _KAIST · Seoul National University (SNU)_
  <br>**问题与动机**：现有结合检索增强的 `LLM` 推荐多检索相似用户的完整购买历史，但这类粗粒度记录常混杂大量无关噪声，难以为候选物品提供有效判别信息。
  <br>**核心方法**：提出细粒度物品级检索增强框架 ItemRAG，将检索重心由用户历史转向物品本身，联合利用共购关系与语义相似度为历史交互物品及候选集物品检索高信息量的关联物品，以此扩充物品描述、提升推荐与冷启动判断依据。

- **[LWGR: Lagrangian-Constrained Personalized World Knowledge for Generative Recommendation](https://doi.org/10.1145/3805712.3809677)** — `📎 Adjacent` · _Chinese Academy of Sciences (CAS) · Alibaba Group_
  <br>**问题与动机**：现有结合 LLM 世界知识的生成式推荐依赖人工固定指令，既无法刻画用户多维异质兴趣，直接融合时也可能因知识与行为信号冲突而损害推荐效果。
  <br>**核心方法**：提出带拉格朗日约束的 LWGR 框架：先构建用户个性化软指令以提取行为相关的 LLM 世界知识，再将知识融合建模为带性能退化明确上界的约束优化问题，通过拉格朗日原始—对偶方法选择性融入有益知识，并结合近线预计算与轻量在线服务部署。

- **[Learning Decomposed Contextual Token Representations from Pretrained and Collaborative Signals for Generative Recommendation](https://doi.org/10.1145/3805712.3809578)** — `📎 Adjacent` · _UIUC_
  <br>**问题与动机**：生成式推荐的两阶段范式分别优化语义重建与用户交互建模，目标错位导致静态 Semantic ID 分词难以适配多样交互语境，且训练中会覆盖预训练语言模型语义。
  <br>**核心方法**：提出统一框架 DECOR 以保留预训练语义并增强词元适应性。方法先通过上下文词元组合依据用户交互语境动态细化词元表征，再利用分解嵌入融合将预训练码本嵌入与新学到的协同嵌入结合，统筹语义与协同信号。

- **[MLLMRec: A Preference Reasoning Paradigm with Graph Refinement for Multimodal Recommendation](https://doi.org/10.1145/3805712.3809749)** — `📎 Adjacent` · _National University of Defense Technology_
  <br>**问题与动机**：现有多模态推荐存在双重缺陷：用户初始表征脱离交互意图或受模态噪声污染，且 KNN 构建的物品关联图既含低相似噪声边，又缺失用户共现拓扑关系。
  <br>**核心方法**：提出偏好推理与图精炼框架 MLLMRec：先利用 `MLLM` 将物品图像转化为文本语义描述，再输入用户行为序列推理提纯出蕴含潜在意图的偏好画像；同时对物品图实施阈值去噪与拓扑感知增强，注入受众共现信号以优化物品表征。

- **[MVIGER: Multi-View Variational Integration of Complementary Knowledge for Generative Recommender](https://doi.org/10.1145/3805712.3809591)** — `📎 Adjacent` · _Yonsei University · Korea University_
  <br>**问题与动机**：基于语言模型的生成式推荐对提示模板与物品索引类型敏感，同一交互历史在不同配置下输出不一致，且多视角蕴含的互补偏好知识尚未得到统一利用。
  <br>**核心方法**：提出多视角变分整合框架 MVIGER，将不同提示模板与异构索引组合视作多源信息，引入带可学习先验的离散隐变量建模信息源选择；推理时依据该先验自适应筛选最相关视角或聚合多视角预测，从而在多样配置下稳定融合互补知识。

- **[Mining Informative Interests via Latent Cross Reasoning for Search Enhanced Recommendation](https://doi.org/10.1145/3805712.3809678)** — `📎 Adjacent` · _Renmin University of China (RUC) · University of International Business and Economics · Lenovo_
  <br>**问题与动机**：现有搜索增强推荐虽联合或分别编码用户的搜索与推荐历史，却往往平等对待所有搜索信号，忽视了搜索日志中大量无关、过时或含噪行为引入伪相关并损害推荐效果。
  <br>**核心方法**：受人类“先明确推荐意图再选择性回溯相关搜索线索”的决策过程启发，提出隐空间交叉推理方法 LCR-SER：先将搜推历史编码为全局兴趣隐表征，再在隐空间迭代推理动态筛选有效搜索信号，并结合对比学习对齐目标物品与强化学习直接优化排序目标。

- **[Mitigating Collaborative Semantic ID Staleness in Generative Retrieval](https://doi.org/10.1145/3805712.3809877)** — `📎 Adjacent` · _ITMO University_
  <br>**问题与动机**：融入协同信号的 `Semantic ID` 会随用户行为分布的时间漂移而陈旧失准；现有方案要么固化旧词表导致推荐退化，要么全量重建索引并从头重训，代价高昂。
  <br>**核心方法**：在严格按时间划分的评测设定下分析标识陈旧问题，并提出轻量级且模型无关的 `Semantic ID` 对齐更新机制：将基于近期日志刷新的标识对齐回既有词表空间，使原检索器检查点保持兼容，从而支持热启动微调并避免全量重训。

- **[M²GR: Generative User Interest Modeling via Multi-Granularity Multi-Objective CoT for Industrial Recommendation](https://doi.org/10.1145/3805712.3808461)** — `📎 Adjacent` · _JD.com_
  <br>**问题与动机**：现有生成式推荐多采用单步直接推理，难以建模复杂演化的用户兴趣；而引入 CoT 的方法要么在显式语义空间转换中丢失信息，要么在隐式推理中产生不可控、同质化的推理链。
  <br>**核心方法**：提出多粒度多目标链式推理框架 M²GR，全程在物品空间内执行分步隐式推理以保留完整行为信息并提升可控性与多样性：多粒度链先并行预测品牌、类目等粗粒度兴趣再细化为下一点击物品，多目标链进一步在此基础上预测更复杂的下单兴趣。

- **[One-Pass Decoding for Generative Recommendation with WFST-Constrained A* Search](https://doi.org/10.1145/3805712.3809884)** — `📎 Adjacent` · _Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：现有生成式推荐多基于前缀树执行自回归受限解码，其局部贪心特性使早期次优前缀决策不可逆地锁死后续搜索空间，从而引发误差传播并影响最终检索最优性。
  <br>**核心方法**：提出单步解码框架 OneGR：先通过单次神经网络前向并行算出全局一致的逐位 `Semantic ID` 得分，省去逐步自回归展开；再将合法标识空间编码为加权有限状态转换器，以逐位得分为累加路径代价执行 A* 搜索，保证在合法路径内求得全局最优解。

- **[OxygenREC: An Instruction-Following Generative Framework for E-commerce Recommendation](https://doi.org/10.1145/3805712.3808404)** — `📎 Adjacent` · _JD.com_
  <br>**问题与动机**：传统多阶段推荐存在目标失配，现有生成式推荐又偏归纳学习而缺乏世界知识演绎推理能力；直接使用 `LLM` 线上推理延迟成本过高，且多场景仍需独立训练部署。
  <br>**核心方法**：提出快慢思考工业级框架 OxygenREC：近线侧由 `LLM` 生成上下文推理指令，线上由高效编解码主干网络执行快速生成，并引入指令引导检索与查询到物品对齐损失实现可控语义对齐；后训练阶段结合蒙特卡洛树搜索与联合帕累托优化实现跨场景策略统一。

- **[Pin-SCALE: Semantic Cascading and Alignment Learning for Engagement-Aware IDs in Cold-Start Recommendations](https://doi.org/10.1145/3805712.3808507)** — `📎 Adjacent` · _Pinterest · Carnegie Mellon University (CMU)_
  <br>**问题与动机**：基于残差量化学习的层级 Semantic ID 为冷启动推荐提供了新路径，但将其有效融入工业级级联系统中的判别式稠密检索仍存在表征对齐困难且缺乏系统性方案。
  <br>**核心方法**：提出面向冷启动稠密检索的端到端框架 Pin-SCALE，包含三项核心设计：保留残差量化层级结构的级联池化、编码协同信号与交互模式的参与度感知词元化，以及利用查询—物品与物品—物品共现关系对齐交互预测的多视角对比学习。

- **[RCLRec: Reverse Curriculum Learning for Modeling Sparse Conversions in Generative Recommendation](https://doi.org/10.1145/3805712.3809887)** — `📎 Adjacent` · _Alibaba Group · Guangdong Laboratory of Artificial Intelligence and Digital Economy_
  <br>**问题与动机**：大规模推荐中的转化信号极为稀疏，现有行为感知生成式推荐虽编码行为类型并突出关键中间行为，但仍依赖全历史标准注意力且缺乏对转化的额外监督，稀疏问题仍未解决。
  <br>**核心方法**：提出基于逆向课程学习的 RCLRec 框架。针对每个转化目标，从历史序列中逆向筛选转化相关子序列构建短课程，将其语义词元前缀与目标转化词元拼接进行联合生成以提供中间监督，并引入课程质量感知损失保证课程信息有效性。

- **[RQ-GMM: Residual Quantized Gaussian Mixture Model for Multimodal Semantic Discretization in CTR Prediction](https://doi.org/10.1145/3805712.3809968)** — `📎 Adjacent` · _Tencent · Fudan University_
  <br>**问题与动机**：直接联合训练预训练多模态连续嵌入与 `CTR` 模型易因目标及收敛速度失配而受限；改用离散 `Semantic ID` 时，现有量化器又存在码本利用率与语义区分度不足。
  <br>**核心方法**：提出残差量化高斯混合模型 RQ-GMM，将概率建模引入多模态语义离散化过程，通过高斯混合模型与残差量化相结合精准刻画连续嵌入空间的统计分布结构，从而在提升码本利用率与重构保真度的同时增强离散表征对 `CTR` 预测的判别力。

- **[Reasoning-Grounded Intent Injection for Generative Recommendation](https://doi.org/10.1145/3805712.3808423)** — `📎 Adjacent` · _JD.com_
  <br>**问题与动机**：基于离散 `Semantic ID` 的工业界生成式推荐主要依赖历史行为驱动，在显式用户信号出现前难以主动激活潜在需求，面临意图冷启动困境，且 LLM 受限于延迟约束难以直接在线推理。
  <br>**核心方法**：提出两阶段框架 RIGER：离线借助提示词校准与未来查询拒绝采样，将强 LLM 的潜在意图推理能力蒸馏至轻量预测模型；在线通过行为接地映射将文本意图转为原生 `Semantic ID` token 注入检索主干，并用束感知 GRPO 平衡意图探索与历史行为利用。

- **[RecGPT-Mobile: On-Device Large Language Models for User Intent Understanding in Taobao Feed Recommendation](https://doi.org/10.1145/3805712.3808410)** — `📎 Adjacent` · _Alibaba Group_
  <br>**问题与动机**：电商信息流中用户搜索意图演变迅速，现有用于下一搜索词预测的 LLM 方案受限于端侧算力而部署于云端服务器，带来高昂的推理成本与交互响应延迟。
  <br>**核心方法**：提出面向移动端部署的轻量级 LLM 意图理解智能体框架 RecGPT-Mobile。通过将轻量意图理解模型直接下沉至用户移动设备进行端侧推理，快速捕获演变中的即时交互兴趣，从而实时动态调整信息流推荐结果。

- **[RedGR: Unified Generative Retrieval for Recommendation in REDnote](https://doi.org/10.1145/3805712.3808417)** — `📎 Adjacent` · _Xiaohongshu_
  <br>**问题与动机**：现有工业生成式召回多聚焦点击等单任务而忽略停留时长与互动等关键目标，独立建模多任务算力开销大，且从 `Semantic ID` 到具体物品的映射精准度仍待加强。
  <br>**核心方法**：提出统一生成式召回模型 RedGR：先通过 RQ-Kmeans 构建物品 `Semantic ID` 并完成行为预训练，再利用任务专属指令提示微调以联合生成多任务 `Semantic ID` 集合并取并集，最后借助 Swing 协同信号增强从 `Semantic ID` 到具体物品的精准检索映射。

- **[SID-Coord: Coordinating Semantic IDs for ID-based Ranking in Short-Video Search](https://doi.org/10.1145/3805712.3808436)** — `📎 Adjacent` · _Kuaishou_
  <br>**问题与动机**：大规模短视频搜索精排依赖稀疏共现训练哈希物品标识，虽擅长记忆高频交互却难以泛化至曝光受限的长尾视频，长期面临记忆与泛化难以兼得的权衡困境。
  <br>**核心方法**：提出轻量级框架 SID-Coord，无需改动主干即可将可训练 `Semantic ID` 融入传统 ID 精排：通过层级注意力融合模块提取多级语义，借助目标感知的 HID-SID 门控动态权衡记忆与泛化，并引入语义兴趣对齐模块建模目标与历史间的相似分布。

- **[SIGMA: A Semantic-Grounded Instruction-Driven Generative Multi-Task Recommender at AliExpress](https://doi.org/10.1145/3805712.3808421)** — `📎 Adjacent` · _Alibaba Group_
  <br>**问题与动机**：现有生成式推荐大多局限于交互驱动的下一物品预测范式，难以紧跟实时流行趋势演变，也无法以统一模型灵活响应工业界多样化的推荐任务与业务定制诉求。
  <br>**核心方法**：提出语义扎根的指令驱动框架 SIGMA：先在统一潜空间融合通用语义与协同信号并设计混合分词器；再以大规模多任务指令微调支持多样业务需求；推理时通过三步生成及自适应概率融合按需动态校准精度与多样性。

- **[Semantic IDs for Recommender Systems at Snapchat: Use Cases, Technical Challenges, and Design Choices](https://doi.org/10.1145/3805712.3808405)** — `📎 Adjacent` · _Snap_
  <br>**问题与动机**：传统原子 ID 空间基数庞大且缺乏语义聚类特性；在工业级排序与多路召回中引入由基础模型或协同信号量化得到的 `Semantic ID` 时，面临落地适配与工程权衡等实际挑战。
  <br>**核心方法**：本文为工业实践与设计经验总结，系统梳理了 Snapchat 将 `Semantic ID` 作为排序辅助特征及附加召回源的应用场景、核心技术挑战与迭代设计选择，涵盖残差量化构建路径、表征来源选取及工业部署适配方案。

- **[TRACE: Term-level Reasoning And Chain-of-thought Enhanced distillation for E-commerce Multi-modal Relevance Learning](https://doi.org/10.1145/3805712.3808468)** — `📎 Adjacent` · _Alibaba Group · Shandong University · Ant Group_
  <br>**问题与动机**：大规模电商搜索需精准建模多模态相关性，但现有方法难以进行细粒度推理（如标题含营销噪音而图像高相关），也无法区分不同查询词究竟由视觉还是文本模态满足，而直接部署 LLM 开销过高。
  <br>**核心方法**：提出两阶段推理增强蒸馏框架 TRACE：第一阶段以词元级思维链奖励函数引导 GRPO 训练，强化 LLM 对图文相关性逐步推理及词元模态消歧的能力；第二阶段通过词元级知识蒸馏策略，将该细粒度推理能力迁移至可在线部署的轻量级模型中。

- **[Towards Efficient and Generalizable Retrieval: Adaptive Semantic Quantization and Residual Knowledge Transfer](https://doi.org/10.1145/3805712.3808477)** — `📎 Adjacent` · _Chinese Academy of Sciences (CAS) · JD.com · Harbin Institute of Technology (HIT) (+1)_
  <br>**问题与动机**：生成式检索中的 `Semantic ID` 面临头尾矛盾：高频头部物品易发生标识冲突并削弱区分度，而稀疏尾部及冷启动物品在量化中易被割裂为孤立点，阻碍泛化。
  <br>**核心方法**：提出自适应量化与知识迁移框架 SA2CRQ：通过序列自适应残差量化依据路径熵动态分配编码长度，为头部物品分配更长的高区分度标识、为尾部物品分配更短的泛化标识；同时以头部物品学得的冻结语义流形作为锚点课程正则化并加速尾部表征学习。

- **[Universal Item Tokenization for Transferable Generative Recommendation](https://doi.org/10.1145/3805712.3809720)** — `📎 Adjacent` · _Renmin University of China (RUC) · Tencent_
  <br>**问题与动机**：现有生成式推荐的物品分词器与推荐模型均绑定单一领域，依赖领域内特征与结构，导致模型难以跨领域迁移或快速适配新场景。
  <br>**核心方法**：提出通用物品分词框架 UTGRec，通过适配 `MLLM` 并结合树状码本将物品多模态语义离散化；采用双轻量解码器重构原始图文以保留通用知识，借助共现对齐与重构融入协同信号，最终通过联合学习框架实现跨领域预训练与迁移适配。

- **[Verbalizing LightGCN: Direct Learning of Textual Representations from User-Item Interaction Graph via LLMs](https://doi.org/10.1145/3805712.3809621)** — `📎 Adjacent` · _SMU_
  <br>**问题与动机**：传统协同过滤模型将用户与物品 ID 映射为数值潜向量以编码交互信号，但预训练 LLM 无法原生解析此类数值嵌入，阻碍了语言语义理解与协同过滤信号的深度融合。
  <br>**核心方法**：提出全语言原生推荐框架 VerbaLightGCN，采用“协同过滤即文本”范式保留 LightGCN 的图消息传递结构，将数值嵌入聚合替换为思维链提示机制，引导 LLM 直接在用户-物品交互图上以自然语言模拟邻域聚合，将协同信号与语义融合为可读的用户和物品文本画像。

- **[Verifiable Reasoning for LLM-based Generative Recommendation](https://doi.org/10.1145/3805712.3809622)** — `📎 Adjacent` · [`arXiv:2603.07725`](https://arxiv.org/abs/2603.07725) · _National University of Singapore (NUS) · Meta_
  <br>**问题与动机**：现有“先推理后推荐”的 `LLM` 生成式推荐缺乏中间步骤校验，导致推理过程易出现同质化或误差累积等退化现象，从而削弱最终推荐质量。
  <br>**核心方法**：提出“推理-验证-推荐”交替范式并实现 VRec 框架，将验证反馈实时嵌入推理流程以引导更忠实的用户偏好理解；通过构建混合验证器全面覆盖多维用户偏好，并设计代理预测目标保障验证结果的可靠性与指导有效性。

<a id="t4"></a>
### 🎯 RL 后训练、奖励与信用分配 / RL Post-Training, Reward & Credit Assignment（17 篇）

> 聚焦 GRPO/DPO/自蒸馏 RL、过程奖励建模、多轮信用分配、Bandit 探索与多目标策略优化。

- **[AIPO: Adaptive Anchored Intent-aware Policy Optimization for Generative Recommendation](https://doi.org/10.1145/3805712.3808424)** — `📎 Adjacent` · _JD.com_
  <br>**问题与动机**：在端到端生成式推荐的强化学习对齐阶段，反馈信号信噪比低、点击噪声大且奖励稀疏，导致策略梯度剧烈波动，进而引发奖励黑客与严重的策略分布漂移问题。
  <br>**核心方法**：提出自适应锚定意图感知策略优化框架 AIPO：一方面引入意图感知的非对称重采样机制，提纯高置信转化意图数据以放大高价值路径的梯度贡献；另一方面设计先验锚定机制，依据策略分布漂移程度通过障碍映射动态调节锚定强度，兼顾奖励优化与生成稳定性。

- **[Additive Control Variates Dominate Self-Normalisation in Off-Policy Evaluation](https://doi.org/10.1145/3805712.3809837)** — `📎 Adjacent` · _Microsoft_
  <br>**问题与动机**：离政策评估（OPE）常采用基于乘性控制变量的自归一化逆倾向评分（SNIPS）降低方差；尽管学习领域提示加性基线修正可能更优，但评估场景下仍缺乏严格的理论优劣证明。
  <br>**核心方法**：从理论上严格解析离线评估的方差缩减机制，构造具备最优加性基线的估计器 β*-IPS 并证明其在均方误差上渐近支配 SNIPS；通过解析分解方差差距，揭示 SNIPS 渐近等价于使用某种通常次优的特定加性基线，从而为评估转向最优基线修正提供理论依据。

- **[Advantage-Conditioned Flow Policy for Offline Reinforcement Learning in Recommendation](https://doi.org/10.1145/3805712.3809626)** — `📎 Adjacent` · _Commonwealth Scientific and Industrial Research Organisation · Data61 · Macquarie University (+1)_
  <br>**问题与动机**：离线强化学习可在无在线探索下优化长期反馈，但用户偏好呈多模态分布，单峰策略易产生居中失效动作，而现有扩散策略又需多步去噪导致推理耗时过高。
  <br>**核心方法**：提出基于流匹配的离线强化学习框架 PerfRec：先训练条件流模型克隆日志动作分布，再基于流策略采样训练双 Q 网络，最后结合 Q 引导与流策略蒸馏训练带二值优势条件的一步策略，使推理时单次前向传播即可直接采样高优势动作模式。

- **[Beyond the Single Path: Divergent Reasoning for LLM-based Recommendation](https://doi.org/10.1145/3805712.3809732)** — `📎 Adjacent` · _UESTC · Southwestern University of Finance and Economics_
  <br>**问题与动机**：现有基于 LLM 的推荐方法通常仅依赖单一推理路径生成全部 Top-K 推荐结果，容易陷入“推理路径坍缩”，限制了对更优多样路径的探索，进而制约推荐的准确性与多样性。
  <br>**核心方法**：受“发散-聚合”两阶段认知启发，提出 DivReason 框架。发散模块通过蒙特卡洛 Dropout 与方向扰动引入无训练可控不确定性以拓展隐空间多路径探索，聚合模块自适应筛选优质路径融合为统一推理表征，并结合交替强化学习策略平衡准确率与多样性。

- **[Breaking the Relevance–Diversity Seesaw: Hierarchical LLM Reasoning with RL for Industrial Novelty Recommendation](https://doi.org/10.1145/3805712.3808399)** — `📎 Adjacent` · _Harbin Institute of Technology (HIT) · JD.com · Waseda University_
  <br>**问题与动机**：工业新颖性推荐受困于相关性与多样性的跷跷板矛盾，引入 LLM 面临两重阻碍：缺乏探索转移动机的监督数据，且常规强化学习仅提供序列级粗粒度奖励，无法刻画列表内物品的冗余与互补性。
  <br>**核心方法**：提出分层推理生成框架 BALANCE：将生成拆解为探索新颖标签、细化兴趣主题与构建多面覆盖列表三阶段；通过融合真实日志与结构化理据的自反思流水线合成高质量监督数据，并设计序列-物品策略优化（SIPO）实现多粒度优势融合的强化学习对齐。

- **[FairSpec: Expert Specialization for Fair LLM-based Recommendation](https://doi.org/10.1145/3805712.3809652)** — `📎 Adjacent` · _Nankai University · Tiangong University · Shanghai Jiao Tong University (SJTU)_
  <br>**问题与动机**：LLM 易受预训练参数中性别、年龄等敏感属性偏差影响而生成不公平推荐；现有提示词工程效果不稳定，而直接微调又因模型参数混淆用户偏好与敏感属性，常以牺牲推荐精度为代价。
  <br>**核心方法**：提出轻量微调框架 FairSpec，采用参数高效混合专家架构（PE-MoE）并配备公平性感知路由器，将专家划分为效用专家与经对抗训练抑制敏感信息的公平专家；同时提出公平感知直接偏好优化（FA-DPO），通过复合奖励联合优化推荐效用与公平性。

- **[GenFacet: End-to-End Generative Faceted Search via Multi-Task Preference Alignment in E-Commerce](https://doi.org/10.1145/3805712.3808451)** — `📎 Adjacent` · _JD.com_
  <br>**问题与动机**：传统电商分面搜索依赖静态规则抽取或统计排序，难以应对新兴词汇与语义鸿沟，且前端分面属性选择与底层检索流程相互割裂。
  <br>**核心方法**：提出端到端生成式分面搜索框架 GenFacet，在同一 LLM 内耦合两项生成任务：结合上下文动态生成顺应趋势的导航分面，以及基于用户意图将交互改写为精准搜索词闭环检索；训练结合师生蒸馏与 GRPO 多任务对齐，直接优化搜索满意度。

- **[GenRec: A Preference-Oriented Generative Framework for Large-Scale Recommendation](https://doi.org/10.1145/3805712.3808437)** — `📎 Adjacent` · _JD.com · Waseda University_
  <br>**问题与动机**：大规模工业场景下的生成式检索面临分页请求导致的一对多监督歧义、多标记 `Semantic ID` 带来的长序列编码高开销，以及生成策略难对齐细粒度用户偏好的瓶颈。
  <br>**核心方法**：提出面向偏好的纯解码器框架 GenRec：采用整页下一标记预测替代单物品监督以消除一对多歧义并加密梯度；利用非对称线性标记合并器压缩输入端长序列同时保留全分辨率解码；后训练通过带负对数似然正则的 `GRPO` 及带相关性门控的混合奖励防止奖励劫持。

- **[LLM-EDT: Large Language Models Enhanced Cross-domain Sequential Recommendation with Dual-phase Training](https://doi.org/10.1145/3805712.3809748)** — `📎 Adjacent` · _City University of Hong Kong (CityU) · Xi'an Jiaotong University (XJTU) · USTC (+1)_
  <br>**问题与动机**：跨域序列推荐受困于领域交互失衡及混合序列中的跨域偏好转移难题；而现有基于 `LLM` 的增强方案在跨界生成与建模时又易引入无关噪声并导致用户画像粗糙。
  <br>**核心方法**：提出双阶段训练的跨域序列推荐框架 LLM-EDT：设计可迁移物品增强器自适应生成低噪跨域交互以缓解数据失衡；采用双阶段训练让领域专属分支在领域共享背景下协同演化以捕捉跨域转移；并构建领域感知画像模块分域提炼并聚合精准用户偏好。

- **[Large-Scale Online Learning for Generative List Recommendation in E-commerce: An Environment Policy Optimization Approach](https://doi.org/10.1145/3805712.3809577)** — `📎 Adjacent` · _Alibaba Group · Renmin University of China (RUC)_
  <br>**问题与动机**：电商生成式列表推荐难以直接接入在线流式学习，根源在于传统同策强化学习依赖间接且有偏的代理损失，梯度方差大且不稳定，无法快速适应线上细微的偏好分布漂移。
  <br>**核心方法**：提出环境策略优化框架 EPO，利用生成-评估器架构中神经网络评估器自身的可微性，直接回传列表级真实总奖励的梯度信号进行端到端优化；同时结合 NeuralSort 与 Gumbel 噪声将离散物品选择松弛为可微的连续排序探索操作。

- **[Learning to Trust: Dynamic Utilization of Retrieval-Augmented Generation for E-commerce Search Relevance](https://doi.org/10.1145/3805712.3808439)** — `📎 Adjacent` · _Shanghai Jiao Tong University (SJTU) · Alibaba Group_
  <br>**问题与动机**：电商搜索相关性评估引入外部检索增强面临三大痛点：外部上下文含噪且不一致、严格延迟预算禁止多阶段精炼、模型须在单次推理中同时评估相关性与上下文可信度。
  <br>**核心方法**：提出基于 GRPO 强化学习的动态知识利用框架 DyKnow-RAG。通过“仅参数化推理 vs. 引入上下文”双组采样与后验驱动组间优势缩放，结合结构化思维链与不确定性优先采样池，无需人工过程标签或额外推理开销即可动态甄别并信任外部知识。

- **[LiBRA: Enhancing Live-streaming Recommendation with Bigraph-based Capacity-aware Ranking Approach](https://doi.org/10.1145/3805712.3808456)** — `📎 Adjacent` · _ByteDance_
  <br>**问题与动机**：现有直播推荐过度按历史相关性推送热门主播，引发双边困境：观众向有限服务能力的头部主播集中导致体验下滑，而长尾非热门主播则面临流量饥饿。
  <br>**核心方法**：将观众—主播匹配形式化为二部图上的容量感知最优子图问题，先通过强化学习估计主播服务容量，再提出图算法 FIMWS 求得全局最优的容量感知匹配方案，最后将图优化结果蒸馏至深度模型以支持线上逐点排序。

- **[Multimodal Large Language Models with Adaptive Preference Optimization for Sequential Recommendation](https://doi.org/10.1145/3805712.3809590)** — `📎 Adjacent` · _Hefei University of Technology · National University of Singapore (NUS) · Anhui University_
  <br>**问题与动机**：多模态大模型序列推荐在 `DPO` 训练中受困于两大难题：随机负采样导致易样本过拟合而难样本训练不足，且固定参考模型会遗传并固化跨模态语义偏差。
  <br>**核心方法**：提出硬度感知与噪声正则化的偏好优化框架 HaNoRec：结合样本估计难度与策略模型的实时响应动态调整优化权重以聚焦困难样本，并在输出 logits 上施加高斯扰动分布优化以增强跨模态语义一致性、削弱参考模型带来的模态偏置。

- **[RAD-DPO: Robust Adaptive Denoising Direct Preference Optimization for Generative Retrieval in E-commerce](https://doi.org/10.1145/3805712.3808512)** — `📎 Adjacent` · _JD.com · Peking University (PKU) · Chinese Academy of Sciences (CAS)_
  <br>**问题与动机**：直接将 `DPO` 应用于结构化 `Semantic ID` 存在三重缺陷：惩罚共享层级前缀引发梯度冲突、易受隐式反馈伪负样本噪声干扰，并在多相关物品查询中加剧候选概率挤压。
  <br>**核心方法**：提出鲁棒自适应去噪偏好优化框架 RAD-DPO：在标记级实施梯度分离以保护共享前缀结构，结合基于相似度的动态奖励加权抑制标签噪声，并将多标签全局对比目标与全局监督微调损失融合，以显式扩展多正样本覆盖范围。

- **[Reinforcing User Interest Evolution in Multi-Scenario Learning for recommender systems](https://doi.org/10.1145/3805712.3809964)** — `📎 Adjacent` · _ByteDance_
  <br>**问题与动机**：用户在主页、搜索与相关推荐等多场景下决策过程与偏好表达方式各异，兴趣跨场景呈现高度异质性与动态漂移，使得单一模型难以统一刻画全场景兴趣演化。
  <br>**核心方法**：提出强化学习增强的多场景推荐框架 RUIE，将跨场景下的动态偏好演化形式化为序列决策问题，利用跨场景行为序列实时检测用户兴趣转移，并据此动态调节不同场景样本的利用权重，从而精准捕捉跨场景兴趣演进。

- **[STAR: Staged Training with Aligned Reinforcement Learning and Multi-Faceted Distillation for Interpretable E-commerce Relevance](https://doi.org/10.1145/3805712.3808444)** — `📎 Adjacent` · _Alibaba Group · Ant Group_
  <br>**问题与动机**：电商搜索相关性面临两难：传统模型难以应对复杂查询，LLM 虽推理能力强但自回归 CoT 延迟过高难以部署，而常规知识蒸馏又常牺牲可解释性或依赖昂贵人工标注推理过程。
  <br>**核心方法**：提出渐进式三阶段框架 STAR：先仅用二元标注结合多粒度奖励与 GRPO 对齐教师 LLM 的推理逻辑，再通过词元级监督校准其单次前向传播打分能力，最后经多维度蒸馏将推理逻辑与排序行为同步迁移至可高效部署的紧凑学生模型。

- **[Towards End-to-End Alignment of User Satisfaction via Questionnaire in Video Recommendation](https://doi.org/10.1145/3805712.3809715)** — `📎 Adjacent` · [`arXiv:2601.20215`](https://arxiv.org/abs/2601.20215) · _Kuaishou_
  <br>**问题与动机**：短视频排序模型多依赖点击、观看时长等隐式代理信号，易受噪声与偏差干扰；而问卷显式满意度反馈虽准确却极度稀疏，联合训练极易被海量行为数据淹没并冲击主干稳定性。
  <br>**核心方法**：提出端到端在线满意度对齐框架 EASQ。通过多任务架构为稀疏问卷信号构建独立参数通路以防被行为数据淹没，结合轻量级 LoRA 模块以参数隔离方式预注入满意度偏好保障主干稳定，并采用适配在线学习的 DPO 目标将主模型输出实时对齐至满意度反馈。

<a id="t5"></a>
### ⚖️ 因果推断、去偏与反事实推荐 / Causal, Debiasing & Counterfactual Rec（13 篇）

> 涵盖流行度/曝光/位置/选择偏差去除、反事实推理、因果表征学习与 OOD 泛化。

- **[TRACE: A Conversational Framework for Sustainable Tourism Recommendation with Agentic Counterfactual Explanations](https://doi.org/10.1145/3805712.3808370)** — `🤖 Core-Agent` · [`arXiv:2604.14223`](https://arxiv.org/abs/2604.14223) · _Technical University of Munich (TUM) · Polytechnic University of Bari_
  <br>**问题与动机**：传统对话式旅游推荐主要优化相关性与便利性，往往加剧热门景点过度拥挤并诱导高碳排出行选择，缺乏对可持续旅游偏好的有效引导。
  <br>**核心方法**：提出基于 Multi-Agent 的对话式可持续旅游推荐框架 TRACE，采用“编排器-工作者”模块化架构协同挖掘潜在环保偏好、构建结构化用户画像并生成兼顾相关性与低碳环保的推荐，核心通过智能体反事实解释与 LLM 澄清提问以非强制方式引导用户权衡绿色替代方案。

- **[Beyond Exposure Diversity: Debiasing News Consumption With Topic-Locality Calibration and Personalized Preview Nudges](https://doi.org/10.1145/3805712.3809534)** — `📎 Adjacent` · _University of Minnesota · Northwestern University_
  <br>**问题与动机**：新闻推荐中用户的阅读覆盖面常局限于本地或单一视角，如何通过算法校准与界面呈现干预打破信息窄化、引导读者均衡消费国内与国际新闻仍缺乏系统探索与真实用户验证。
  <br>**核心方法**：将“个性化多样性助推”框架应用于新闻场景，设计结合主题与地域（国内/国际）的双重校准算法助推，以及基于 LLM 生成个性化文章预览的呈现助推，并在在线新闻推荐实验平台开展为期五周的真实用户纵向研究，结合交互日志与问卷分析助推机制对消费习惯的影响。

- **[Bridging Behavior and Semantics for Time-aware Cross-Domain Sequential Recommendation](https://doi.org/10.1145/3805712.3809733)** — `📎 Adjacent` · _BIT · Xi'an Jiaotong University (XJTU) · Beijing Jiaotong University_
  <br>**问题与动机**：现有跨域序列推荐忽视了相同时间间隔下不同领域交互频率与兴趣衰减速率的差异，且在跨域迁移时将用户语义偏好视为时间静态变量，限制了动态偏好迁移效果。
  <br>**核心方法**：提出时间感知跨域序列推荐框架 BST-CDSR：利用事件驱动的神经常微分方程（ODE）建模解耦后的长短期行为连续演化；将时间间隔离散化后结合 LLM 与反事实扰动提取时间敏感的语义偏好；最后由时间偏好引导域迁移权重以抑制负迁移。

- **[Bridging Passive and Active: Enhancing Conversation Starter Recommendation via Active Expression Modeling](https://doi.org/10.1145/3805712.3808483)** — `📎 Adjacent` · _ByteDance_
  <br>**问题与动机**：对话式搜索中的开场白推荐依赖封闭的“曝光-点击”反馈环，易陷入信息茧房并偏向通用热门问题；而用户主动输入的开放文本查询虽富含真实意图，却与系统推荐存在分布偏移且无固定 ID 难以直接去偏。
  <br>**核心方法**：提出主被动桥接框架 PA-Bridge，利用用户自由输入的开放查询打破被动曝光闭环：先通过基于对抗学习的分布对齐器弥合被动开场白与主动表达间的分布差异，再引入语义离散化器将开放文本映射为离散表征，从而兼容大规模流式流行度去偏算法。

- **[Cheaper is Better: A Discount-Aware Network for Conversion Rate Prediction in E-commerce Recommendation System](https://doi.org/10.1145/3805712.3808419)** — `📎 Adjacent` · _Alibaba Group_
  <br>**问题与动机**：电商点击后转化率预测常受数据稀疏、样本选择偏差与延迟反馈困扰，而商品折扣率这一直接驱动购买决策的价格因子却长期缺乏针对性的频域与去偏建模。
  <br>**核心方法**：提出折扣感知网络 DANet：首先利用傅里叶变换的时频转换模块提取商品折扣率的长期趋势；其次设计分布去偏模块消除不同凑单组合及大促周期导致的折扣偏差；最后引入显式商品折扣标签的监督回归辅助任务以强化折扣表征的数值精度。

- **[CoCo: Conformal Confidence Suppression to Optimize Search Results](https://doi.org/10.1145/3805712.3809847)** — `📎 Adjacent` · _Amazon_
  <br>**问题与动机**：电商搜索结果页并非所有高排内容都对用户有益，需在特定场景下选择性抑制冗余或误导结果；但现有基于条件平均处理效应（CATE）的抑制方法忽略了增益预测的不确定性，易引发过度抑制。
  <br>**核心方法**：提出共形置信抑制器 CoCo，基于因果效应学习量化展示与抑制内容的增量价值，并将共形预测引入增益建模框架以显式刻画预测不确定性，仅在抑制收益具备足够统计置信度时才执行内容抑制，从而避免误杀优质结果。

- **[Counterfactual Multi-task Learning for Delayed Conversion Modeling in E-commerce Sales Pre-Promotion](https://doi.org/10.1145/3805712.3809849)** — `📎 Adjacent` · _Alibaba Group_
  <br>**问题与动机**：电商大促预热期用户多浏览加购而延迟至大促当天才下单，导致预热期即时转化率偏低；现有延迟反馈模型假设转化在连续时间窗内发生，难以适应预热期特有的分布偏移。
  <br>**核心方法**：提出反事实多任务延迟转化模型 CM-DCM：基于历史预热数据以多任务架构联合建模即时与延迟转化，通过个性化用户行为门控缓解短周期数据稀疏性，并引入反事实因果建模精准刻画从加购行为向大促延迟转化的转移概率。

- **[Cross-Category Basket Recommendation via Transactional Debiasing and Graph Propagation](https://doi.org/10.1145/3805712.3808425)** — `📎 Adjacent`
  <br>**问题与动机**：在跨品类购物篮推荐任务中，传统方法易受历史交易共现偏差影响，且难以有效捕捉跨品类商品间的高阶关联结构，限制了篮子补全与跨类目推荐效果。
  <br>**核心方法**：围绕交易去偏与图传播两条核心思路展开，旨在消除交易记录中的固有偏差，并利用图结构传播跨品类高阶语义与协同信号以提升篮子推荐质量。（官方索引暂缺原文摘要）

- **[Debiased Recommendation Beyond the Positive Propensity Assumption](https://doi.org/10.1145/3805712.3809636)** — `📎 Adjacent` · _Chinese Academy of Sciences (CAS) · Zhejiang University (ZJU) · Peking University (PKU) (+1)_
  <br>**问题与动机**：转化率纠偏常用的 `IPS` 与双重稳健方法均假设所有样本倾向性严格为正，但在如超距屏蔽等真实业务中存在零概率“外推样本”，导致传统估计器产生系统偏差。
  <br>**核心方法**：提出兼顾外推区域的去偏方法 ExtraDebias：先通过倾向性模型识别倾向估计极小的外推样本并估计其伪标签区间，进而推导出外推样本学习目标的上界并予以最小化以实现无偏学习，同时对非外推样本保留标准 `IPS` 纠偏。

- **[Diagnosing and Mitigating Mid-Sequence Degradation in Recommender Systems](https://doi.org/10.1145/3805712.3809738)** — `📎 Adjacent` · _UTS · City University of Macau · Education University of Hong Kong_
  <br>**问题与动机**：基于注意力的序列推荐存在系统的“中间迷失”失效模式，注意力过度集中于序列首尾边界而忽略中间行为；受控扰动诊断表明该 U 型偏差源于架构本身而非位置编码伪影。
  <br>**核心方法**：提出轻量级即插即用的“解耦与校准位置偏差”框架：训练阶段引入偏差自适应掩码抑制边界集中效应，迫使模型充分关注序列中部协同信号；推理阶段再结合反事实 logit 校准剥离残余的纯位置效应，从而消除 U 型注意力偏差。

- **[RecPFN: Prior-Fitted Networks for In-Context-Based Recommendations](https://doi.org/10.1145/3805712.3809696)** — `📎 Adjacent`
  <br>**问题与动机**：传统序列推荐高度依赖大量真实交互数据微调，面对冷启动或跨域分布偏移时泛化困难且更新成本高，亟需具备即插即用上下文学习能力的轻量通用架构。
  <br>**核心方法**：提出基于先验拟合网络的上下文推荐框架 RecPFN，完全在从广义结构因果先验采样的合成点击流数据上预训练以分摊贝叶斯推理；推理阶段仅通过轻量解码器 Transformer 对少量领域支持序列进行条件化，无需任何参数更新即可单次前向预测下一物品。

- **[Revisiting the Role of Learned Attention Weighting in SASRec](https://doi.org/10.1145/3805712.3809967)** — `📎 Adjacent` · _Hokkaido University_
  <br>**问题与动机**：因果自注意力模型 SASRec 广泛假设学到的非均匀注意力权重对筛选关键历史交互至关重要，但这一假设在不同数据集下的真实作用机制与成立边界尚不明确。
  <br>**核心方法**：构建受控实证分析框架，在保持网络结构与训练配置不变的前提下将 SASRec 的学习注意力替换为均匀聚合以检验性能敏感度；并提出分阶段范数分解诊断工具，量化注意力块内的自保留与跨位置混合强度，以此揭示模型何时真正依赖非均匀权重。

- **[XFoodRec: An Explainable Mobile Recommender for Personalized Healthy Eating](https://doi.org/10.1145/3805712.3808380)** — `📎 Adjacent` · _University of Oulu_
  <br>**问题与动机**：食物推荐常受流行度偏差影响而偏向不健康食谱，且在真实移动端场景中验证“健康权衡可解释性”对用户饮食决策的影响存在较高的工程与在线实验门槛。
  <br>**核心方法**：构建可扩展的移动端可解释健康饮食研究平台 XFoodRec，将个性化食谱推荐与基于 LLM 的解释流水线集成以将结构化营养数据转化为自然语言说服依据，并内置自动分组 A/B 测试框架以直接在真实移动环境中量化透明机制对行为决策的影响。

<a id="t6"></a>
### 📊 用户模拟、沙盒与评测基准 / User Simulation, Benchmarks & Evaluation（10 篇）

> 面向 LLM 用户模拟器、交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证推荐基准。

- **[Conv-FinRe: A Conversational and Longitudinal Benchmark for Utility-Grounded Financial Recommendation](https://doi.org/10.1145/3805712.3808658)** — `🤖 Core-Agent` · _Georgia Institute of Technology · Columbia University · California State University, Monterey Bay (+4)_
  <br>**问题与动机**：现有推荐基准多以拟合用户观测行为作为唯一标准，但在金融投顾中用户决策常受波动影响而短视含噪，仅比对历史选择会混淆行为模仿与长期决策质量。
  <br>**核心方法**：构建对话式纵向股票推荐基准 Conv-FinRe，融合真实行情、人类决策轨迹与受控投顾对话，要求模型结合风险访谈与分步上下文输出投资排序；其核心设立了区分“描述性行为”与“风险效用规范”的多视角参考标准，用于诊断模型是否具备理性决策能力而非盲从短期噪声。

- **[Towards a General Intelligent Information Agent: Framework, Models, and Evaluation](https://doi.org/10.1145/3805712.3808543)** — `🤖 Core-Agent` · _UIUC_
  <br>**问题与动机**：搜索引擎与推荐系统等现有信息获取系统通常在不同场景下独立部署，导致用户信息分散且任务支持碎片化，难以在多模态交互中为用户提供连贯的个性化任务完成能力。
  <br>**核心方法**：提出通用智能信息体（GIANT）构想及概率建模框架，将其形式化为以最小化用户任务付出和系统资源开销为目标的交互式智能体，通过情境、内容、任务与用户四个核心组件模型及 MDP 架构衍生具体交互策略，并探讨基于 User Simulator 的评估框架。

- **[Verifiable User Simulation for Search and Recommendation Systems](https://doi.org/10.1145/3805712.3808645)** — `🤖 Core-Agent` · [`arXiv:2606.14474`](https://arxiv.org/abs/2606.14474) · _RMIT University_
  <br>**问题与动机**：基于 LLM 的 User Simulator 虽广泛用于评估搜推与检索增强系统，但过程往往不透明，难以验证决策是否忠实于设定画像，且易因用户背景特征诱发偏见与歧视。
  <br>**核心方法**：该教程提出将 User Simulator 视为可验证工程制品的七组件设计与审计框架，涵盖结构化画像、任务契约、人机对比执行、可审计轨迹、画像对齐验证、结构化反馈及画像契约迭代优化闭环，并结合搜推实操检查保真度、可信度与群体偏见。

- **[Bridging LLM Embeddings and VAE Parameters for Disentangled Recommendation](https://doi.org/10.1145/3805712.3809537)** — `📎 Adjacent` · _SMU_
  <br>**问题与动机**：基于 VAE 的解耦推荐仅依赖交互数据，缺乏外部语义知识来有效划分潜在兴趣；而现有结合 LLM 的方法多聚焦单兴趣或只在表征空间浅层对齐，未能从根本上重塑 VAE 多兴趣潜空间。
  <br>**核心方法**：提出将整合位点从表征空间前移至模型参数空间：利用超网络以 LLM 提取的用户文本偏好嵌入为条件，直接生成解耦 VAE 中主导兴趣发现的网络参数，在保留多兴趣解耦能力的同时注入结构化的 LLM 语义先验。

- **[CATS: Cluster-Aware Thompson Sampling for Negative Mining in Sequential Recommendation](https://doi.org/10.1145/3805712.3809539)** — `📎 Adjacent` · _University of Pisa · Istituto Nazionale di Geofisica e Vulcanologia · Sapienza University of Rome_
  <br>**问题与动机**：序列推荐的常规负采样策略存在明显缺陷：均匀或流行度采样信息量不足或引入流行度偏差，硬负样本挖掘则易混入假负样本损害训练，且现有方法较少利用物品潜空间结构缓解假负样本问题。
  <br>**核心方法**：提出聚类感知汤普森采样方法 CATS，基于“假负样本常位于正样本同簇、真实硬负样本多在邻近簇”的洞察，利用无监督物品聚类结合多臂老虎机机制，自适应从同簇、邻近簇及全局空间采样，并随训练衰减同簇采样概率以抑制假负样本累积。

- **[FAVE: Flow-based Average Velocity Establishment for Sequential Recommendation](https://doi.org/10.1145/3805712.3809653)** — `📎 Adjacent` · _UESTC_
  <br>**问题与动机**：现有流式生成推荐虽优于扩散模型，但仍遵循“从噪声到数据”范式，导致先验与目标失配而轨迹冗长，且多步迭代求解在确定性偏好转移上造成大量线性计算冗余。
  <br>**核心方法**：提出一步生成流式推荐框架 FAVE：一阶段通过历史端与目标端双端对齐建立稳定偏好空间；二阶段以历史掩码嵌入作语义锚点先验替代无信息噪声起点，并借助平均速度学习与基于 JVP 的轨迹平直一致性约束将多步采样压缩为单步位移生成。

- **[From Top-1 to Top-K: A Reproducibility Study and Benchmarking of Counterfactual Explanations for Recommender Systems](https://doi.org/10.1145/3805712.3808574)** — `📎 Adjacent` · [`arXiv:2604.19663`](https://arxiv.org/abs/2604.19663) · _VNU University of Engineering and Technology · Delft University of Technology_
  <br>**问题与动机**：推荐系统反事实解释方法虽多，但现有研究在数据集、推荐器、指标及解释格式上评估协议高度异构，且多局限于单项预测，严重阻碍了方法的可复现性与公平对比。
  <br>**核心方法**：面向 11 种原生与图神经网络反事实解释器构建统一基准与复现框架，从解释格式（隐式/显式）、评估粒度（单项/Top-K 列表）及扰动范围（交互向量/交互图）三个维度系统评测有效性、稀疏性与计算复杂度。

- **[PGSF: Profile-Guided Semantic Fusion for Decoupled Industrial Pre-Ranking](https://doi.org/10.1145/3805712.3808480)** — `📎 Adjacent` · _Alibaba Group_
  <br>**问题与动机**：工业粗排普遍采用双塔解耦结构以保障线上效率，但塔间解耦机制天然限制了用户侧与目标物品之间细粒度的语义交互，制约了粗排打分的表征精度。
  <br>**核心方法**：提出即插即用的画像引导语义融合框架 PGSF，在保留推理解耦的同时于训练期注入目标物品引导：通过画像-物品语义对齐模块生成引导查询、借助 RQ-VAE 离散语义空间建模多元兴趣，并经多级自适应融合模块分层检索目标感知兴趣与主干表征联合优化。

- **[Think, But Don't Tell: Implicit Reasoning for LLM-based Sequential Recommendation via Multi-Teacher Distillation](https://doi.org/10.1145/3805712.3809758)** — `📎 Adjacent` · _Peking University (PKU) · Xi’an Jiaotong-Liverpool University_
  <br>**问题与动机**：将 LLM 的显式思维链推理引入序列推荐虽能深化偏好理解，但在真实系统中面临两难：高保真推理依赖大模型规模而受限于线上资源，且自回归生成推理文本会带来过高推理延迟。
  <br>**核心方法**：提出多教师蒸馏隐式推理框架 IRMD：首先利用多教师思维链合成与双约束拒绝采样模块生成高质量且多样的推理路径；随后通过退火调度推理蒸馏策略，逐步引导轻量级学生小语言模型从模仿显式推理过渡到直接执行隐式推理，兼顾精度与推理效率。

- **[Unifying Search and Recommendation in LLMs via Gradient Multi-Subspace Tuning](https://doi.org/10.1145/3805712.3809719)** — `📎 Adjacent` · _Leiden University · Helmholtz Center for Information Security_
  <br>**问题与动机**：在 `LLM` 中以参数高效微调统一搜索与推荐面临双重挑战：跨任务目标差异导致梯度更新冲突，且微调数据过拟合会侵蚀通用域知识，削弱意图推理能力。
  <br>**核心方法**：提出梯度多子空间微调框架 GEMS：通过多子空间分解将任务共享信号与搜推专属信号解耦至互补的低秩子空间以消解梯度干扰；同时利用零空间投影将参数更新严格约束在与通用知识空间正交的子空间内，从而在统一搜推的同时保留通用推理能力。

<a id="t7"></a>
### 🛡️ 离线自进化、Agentic Web 与安全隐私 / Self-Evolving, Agentic Web & Safety/Privacy（5 篇）

> 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、投毒/推广攻防与遗忘隐私展开。

- **[DPEO: Dynamic Preference Evolution Optimization for Self-Evolving CTR Prediction](https://doi.org/10.1145/3805712.3808390)** — `🤖 Core-Agent` · _JD.com_
  <br>**问题与动机**：传统工业级 CTR 预测受限于单一策略优化的单体架构，缺乏内在策略多样性与内部竞争演化机制，模型在性能接近饱和后极易陷入局部最优而难以继续突破上限。
  <br>**核心方法**：提出自我演化协同框架 DPEO，将 CTR 建模转化为无需外部奖励的动态策略博弈：将单体模型解耦为两个子学习器以引入策略多样性，由性能驱动的角色仲裁器按批次动态指定优胜者为参考策略、另一方为目标策略，并通过非对称梯度流驱动目标策略在概率与 logit 空间持续超越参考策略。

- **[ERASE - A Real-World Aligned Benchmark for Unlearning in Recommender Systems](https://doi.org/10.1145/3805712.3808596)** — `📎 Adjacent` · [`arXiv:2603.08341`](https://arxiv.org/abs/2603.08341) · _Berlin Institute for the Foundations of Learning and Data · Technische Universität Berlin · University of Amsterdam (UvA)_
  <br>**问题与动机**：现有推荐机器遗忘基准严重脱离真实应用约束，大多局限于协同过滤任务、假设不切实际的大规模批量删除请求，且忽视连续顺序遗忘与运行效率等实际问题。
  <br>**核心方法**：构建贴合真实业务约束的大规模推荐遗忘基准 ERASE，覆盖协同过滤、会话推荐与下一篮子推荐三大任务，设计如连续移除敏感交互或垃圾信息的现实遗忘场景，纳入通用及推荐专用遗忘算法、多类模型与数据集并公开完整日志与检查点，以评估效用、效率及重复遗忘鲁棒性。

- **[FedMM: Federated Collaborative Signal Quantization for Multi-Market CTR Prediction](https://doi.org/10.1145/3805712.3809654)** — `📎 Adjacent` · _Shenzhen University · Shenzhen Technology University_
  <br>**问题与动机**：多市场 CTR 预测中，集中式预训练与微调忽视市场数据隐私，而传统联邦参数聚合既忽略市场异质性，又因各市场物品 ID 空间互不相交而难以有效聚合嵌入。
  <br>**核心方法**：提出基于离散码本的联邦协同信号量化方法 FedMM。各市场部署双层码本结构的残差量化变分自编码器（RQ-VAE）量化协同嵌入：第一层全局联邦码本经聚合捕捉跨市场共享模式，第二层本地码本学习市场特有语义，再将融合后的离散编码输入下游 CTR 模型。

- **[SAER: Scalable Assessment of E-commerce Recommendations using Large Language Models](https://doi.org/10.1145/3805712.3808462)** — `📎 Adjacent` · _Amazon_
  <br>**问题与动机**：电商推荐上线前筛选算法变体时，人工评估主观且耗时，而传统离线指标往往与真实用户偏好脱节，亟需可扩展且贴近线上体验的预筛选评估机制。
  <br>**核心方法**：提出基于 LLM 充当裁判的两阶段评估框架 SAER：第一阶段开展逐点（pointwise）打分过滤，第二阶段进行成对（pairwise）比较并结合位置偏差缓解与对抗鲁棒性校验设计，从而以低成本高效产出可复现、可解释的算法优选信号。

- **[Trustworthy Personalized Retrieval in the LLM Era: Fairness, Bias Awareness, Privacy, and Multimodality](https://doi.org/10.1145/3805712.3808647)** — `📎 Adjacent` · _Universität Koblenz · University of Sheffield · City St George's, University of London_
  <br>**问题与动机**：随着 LLM 与多模态学习深度融入个性化检索与生成式推荐，端到端自适应流水线易放大偏差、不公平曝光、隐私泄露及溯源不透明风险，亟需系统性的可信设计与审计指南。
  <br>**核心方法**：以检索为中心梳理可信个性化的教程框架，涵盖四大维度：排序与聚类中的公平性及偏差度量与缓解、提升用户感知的偏差意识检索体验设计、兼顾效用的隐私保护个人检索，以及面向多模态和检索增强生成推荐的端到端评估协议与失效模式审计蓝图。
