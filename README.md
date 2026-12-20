# 🤖 Agentic Recommender Systems Papers (2026–2027)

🌐 **Language:** English | [中文](./README.zh-CN.md)

[![Audited Agent Papers](https://img.shields.io/badge/Audited_Agent_Papers-165-blue.svg)](#conference--track-lists) [![Core-Agent](https://img.shields.io/badge/Core--Agent-141-0EA5E9.svg)](#topic-distribution) [![Agent-Component](https://img.shields.io/badge/Agent--Component-24-6366F1.svg)](#topic-distribution) [![Updated](https://img.shields.io/badge/Updated-2026--12--20-10B981.svg)](#)

> A **strictly Agent-relevance-audited** curated paper database for **Agentic Recommender Systems**, covering **6 premier 2026 conferences**, **ICLR 2027 high-score under-review submissions (`>= 2.60`)**, and **deduplicated arXiv 2026 preprints**.
> Every single paper passes an explicit **Agent-Relevance Check** and includes **3 structured Chinese takeaways**: **问题与动机 (Problem & Motivation)** · **核心方法 (Core Method)** · **与 Agent 的关系 (Why It Matters to Agents)** — zero result-metric fluff, and zero non-agentic GenRec/CTR/GNN noise.

- 🗓️ **Last updated:** `2026-12-20`
- ✅ **Strictly Audited Agent Papers:** **165** total (**141 `🤖 Core-Agent`** + **24 `🔗 Agent-Component`**) — **663** non-agentic GenRec/Causal/CTR papers (e.g., `GRIP`, `OMEGA`, pure Semantic ID) were transparently separated into [`archive/`](./archive/non-agent-recsys-2026.md) with explicit audit reasons.
- 🏛️ **Track 1 (2026 Official Accepted, 6 Conferences):** **49** audited Agent papers (**42** Core + **7** Component, screened from **18,369** accepted / **851** RecSys papers)
- 🔥 **Track 2 (ICLR 2027 Active & High-Score `>= 2.60`):** **6** audited Agent papers (**4** Core + **2** Component; **Under Review**, kept strictly separate)
- 🚀 **Track 3 (arXiv 2026 Preprints `01.01–12.17`, Deduped):** **110** audited Agent preprints (**95** Core + **15** Component)

## 📚 Conference & Track Lists

👉 **One-Page Combined Overviews:** [🌟 **All Conferences Combined (55 papers)**](./conferences/all-conferences.md) · [🤖 **All Core-Agent Combined (141 papers)**](./topics/all-core-agent.md) · [🌐 **All 3 Tracks Agent Combined (165 papers)**](./topics/all-agent-combined.md)

### Track 1 · 2026 Peer-Reviewed Conferences (Strictly Audited Agent Papers)

| Conference | Accepted Total | All RecSys | **🤖 Core-Agent** | **🔗 Agent-Component** | **Total Agent** | Paper List | Source |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| [SIGIR 2026](https://sigir2026.org/) | 685 | 209 | **2** | 2 | **4** | [View (4)](./conferences/sigir-2026.md) | OpenAlex (`S4363608773`) |
| [KDD 2026](https://kdd2026.kdd.org/) | 1,475 | 161 | **5** | 2 | **7** | [View (7)](./conferences/kdd-2026.md) | OpenAlex (`S4363608767`) |
| [WWW 2026](https://www2026.thewebconf.org/) | 961 | 136 | **9** | 0 | **9** | [View (9)](./conferences/www-2026.md) | OpenAlex (`S7407088480`) |
| [RecSys 2026](https://recsys.acm.org/recsys26/) | 284 | 271 | **20** | 1 | **21** | [View (21)](./conferences/recsys-2026.md) | OpenAlex (`S7407086088`) |
| [ICLR 2026](https://iclr.cc/virtual/2026/papers.html) | 5,691 | 22 | **0** | 2 | **2** | [View (2)](./conferences/iclr-2026.md) | `iclr.cc` + PaperCopilot |
| [NeurIPS 2026](https://neurips.cc/virtual/2026/papers.html) | 9,273 | 52 | **6** | 0 | **6** | [View (6)](./conferences/neurips-2026.md) | `neurips.cc` + PaperCopilot |
| **Total (6 Conferences)** | **18,369** | **851** | **42** | **7** | **49** | [**All Confs Combined (55)**](./conferences/all-conferences.md) | Official Proceedings / Virtual Lists |

### Track 2 & Track 3 · ICLR 2027 High-Score & arXiv 2026 Radar

| Track | Pool Screened | **🤖 Core-Agent** | **🔗 Agent-Component** | **Total Agent** | Paper List | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **ICLR 2027 (`Active & >= 2.60`)** | 42,762 (33,136 Active) | **4** | 2 | **6** | [View High-Score List](./conferences/iclr-2027-high-score.md) | ⚠️ Under Review (1–4 scale) |
| **arXiv 2026 (`2026.01–12.17`)** | 878 (90 deduped) | **95** | 15 | **110** | [View arXiv Radar](./topics/arxiv-2026-preprints.md) | Deduplicated against Track 1 & 2 |

📦 **Machine-Readable Data:** [`data/papers_agent_audited.csv`](./data/papers_agent_audited.csv) · [`data/papers_agent_audited.json`](./data/papers_agent_audited.json) · [`data/institution_stats_2026.csv`](./data/institution_stats_2026.csv)
🗂️ **Excluded Non-Agent Reference Archive:** [`archive/non-agent-recsys-2026.md`](./archive/non-agent-recsys-2026.md) (663 pure GenRec / Semantic ID / Causal / SeqRec papers with explicit `Not-Agent` audit notes)

## 🏷️ Topic Distribution (`T1–T7`)

<img src="./assets/topic-distribution.svg" alt="Audited Agentic RecSys 2026 topic distribution" width="100%">

| Topic | Focus | 6-Conf (Core / Comp) | ICLR '27 `>=2.6` | arXiv '26 | **Total Agent** |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 💾 **Agent Memory & User State** | 围绕 Agent 显式外部记忆读写/演化、协同记忆图谱、信念状态记忆与个人助手长期画像展开。 | 2 / 0 | 2 | 18 | **22** |
| 🛠️ **Planning, Tools & Proactive Interaction** | 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。 | 19 / 2 | 0 | 30 | **51** |
| 🧬 **Agentic Reasoning & GenRec Interface** | 聚焦推荐 Agent 的多模态/推理增强架构、购物基础模型及推理-生成协同接口。 | 1 / 1 | 0 | 3 | **5** |
| 🎯 **Interactive RL, Reward & Credit Assignment** | 聚焦基于模拟器/自然语言反馈的 RL 后训练、多轮过程信用分配、自蒸馏协同进化与交互式 Bandit。 | 1 / 1 | 0 | 8 | **10** |
| ⚖️ **Closed-Loop Causal & Counterfactual Rec** | 涵盖 Agent 反事实解释、多轮交互反馈循环中的信息茧房/马太效应治理与三方代理激励去偏。 | 0 / 1 | 0 | 1 | **2** |
| 📊 **User Simulators, Sandboxes & Benchmarks** | 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。 | 10 / 0 | 4 | 21 | **35** |
| 🛡️ **Self-Evolving, Agentic Web & Safety** | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。 | 9 / 2 | 0 | 29 | **40** |

## 🏛️ Measured Institution Leaderboard (2026)

<img src="./assets/institution-leaderboard.svg" alt="Measured Top-12 Institutions" width="100%">

<details><summary>Click to view full measured Top-25 Institutions table</summary>

| Rank | Institution | 2026 6-Conf All RecSys | **6-Conf Audited Agent** | arXiv '26 Audited Agent | **Total Audited Agent** |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | **Alibaba Group** | 61 | **1** | 3 | **4** |
| 2 | **Kuaishou** | 51 | **1** | 5 | **6** |
| 3 | **USTC** | 39 | **3** | 7 | **10** |
| 4 | **Meta** | 38 | **2** | 1 | **3** |
| 5 | **Zhejiang University (ZJU)** | 29 | **0** | 1 | **1** |
| 6 | **National University of Singapore (NUS)** | 28 | **3** | 3 | **6** |
| 7 | **Tsinghua University** | 28 | **0** | 7 | **7** |
| 8 | **Chinese Academy of Sciences (CAS)** | 25 | **2** | 7 | **9** |
| 9 | **Google / DeepMind** | 23 | **2** | 1 | **3** |
| 10 | **JD.com** | 22 | **0** | 1 | **1** |
| 11 | **Renmin University of China (RUC)** | 20 | **3** | 8 | **11** |
| 12 | **Peking University (PKU)** | 20 | **1** | 3 | **4** |
| 13 | **Amazon** | 20 | **5** | 1 | **6** |
| 14 | **ByteDance** | 19 | **2** | 0 | **2** |
| 15 | **HKUST** | 19 | **1** | 2 | **3** |
| 16 | **Tencent** | 18 | **1** | 6 | **7** |
| 17 | **Fudan University** | 18 | **0** | 6 | **6** |
| 18 | **Huawei** | 18 | **4** | 2 | **6** |
| 19 | **City University of Hong Kong (CityU)** | 16 | **2** | 2 | **4** |
| 20 | **Hong Kong Polytechnic University (PolyU)** | 16 | **2** | 3 | **5** |
| 21 | **Nanyang Technological University (NTU)** | 16 | **2** | 2 | **4** |
| 22 | **Beihang University** | 14 | **1** | 2 | **3** |
| 23 | **UESTC** | 14 | **1** | 0 | **1** |
| 24 | **Shanghai Jiao Tong University (SJTU)** | 14 | **0** | 1 | **1** |
| 25 | **Microsoft** | 14 | **2** | 2 | **4** |

</details>

## 🔎 Strict Agent-Relevance Audit Gate

Every candidate paper from the 828-paper pool was audited against a 3-tier rubric:
1. **`🤖 Core-Agent`**: Directly builds, trains, evaluates, or attacks a Recommender Agent, Multi-Agent RecSys, Tool-Use/Routing Agent, Agentic External Memory, LLM User Simulator / Sandbox, Self-Evolving RecSys Engineer, or Personal Agent (Agentic Web).
2. **`🔗 Agent-Component`**: Directly provides a reusable interactive/decision module for Recommender Agents (proactive elicitation / clarification / abstention, simulator/multi-turn RL & credit assignment, editable natural-language assistant memory, or closed-loop causal/safety control).
3. **`Not-Agent` (Excluded from Main Lists)**: Single-turn Generative Rec / Semantic ID quantization, neural embedding memory layers (`OMEGA`, `LION`), single-turn profile completion (`GRIP`), static SeqRec / CTR / GNN / static debiasing. Preserved transparently in [`archive/non-agent-recsys-2026.md`](./archive/non-agent-recsys-2026.md).

## 📄 License

MIT License. Metadata and abstracts belong to their respective authors and publishers.
