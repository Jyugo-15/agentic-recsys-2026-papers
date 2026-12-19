# 🤖 Agentic & Frontier Recommender Systems Papers (2026–2027)

🌐 **Language:** English | [中文](./README.zh-CN.md)

[![Papers](https://img.shields.io/badge/Curated_Papers-828-blue.svg)](#conference--track-lists) [![Core-Agent](https://img.shields.io/badge/Core--Agent-176-0EA5E9.svg)](#topic-distribution) [![Abstracts](https://img.shields.io/badge/Official_Abstracts-99.3%25-10B981.svg)](#curation-criteria) [![Updated](https://img.shields.io/badge/Updated-2026--12--20-6366F1.svg)](#)

> A curated, official-abstract-verified paper database for **Agentic Recommender Systems** and directly adjacent frontiers (**Generative / Semantic ID, RL Post-Training, Causal / Debiasing, Lifelong Memory**), spanning **6 premier 2026 conferences**, **ICLR 2027 high-score under-review submissions (`>= 2.60`)**, and **deduplicated arXiv 2026 preprints**.

- 🗓️ **Last updated:** `2026-12-20`
- 📝 **Digest format:** Every paper page features a clickable topic navigation table + concise **Problem/Motivation + Core Method** Chinese digests (focusing on what problem each paper solves and how, without cluttering with benchmark scores); verbatim English abstracts are preserved in `data/`.
- 📄 **Total curated coverage:** **828** papers (**99.3%** with official abstracts, strictly deduplicated across tracks)
- 🏛️ **Track 1 (2026 Official Accepted, 6 Conferences):** **50** `Core-Agent` + **318** `Adjacent-Rec` (audited from **18,369** accepted papers / **851** RecSys papers)
- 🔥 **Track 2 (ICLR 2027 High-Score Active, `rating >= 2.60`):** **6** `Core-Agent` + **35** `Adjacent-Rec` (audited from **42,762** submissions; **Under Review**, kept strictly separate from accepted stats)
- 🚀 **Track 3 (arXiv 2026 Preprints, `2026.01–12.17`, Deduped):** **120** `Core-Agent` (**60** Top-Group) + **299** `Adjacent-Rec` (**184** Top-Group)

## 📚 Conference & Track Lists

👉 **One-Page Combined Overviews:** [🌟 **All Conferences Combined (409 papers)**](./conferences/all-conferences.md) · [🤖 **All Core-Agent Combined (176 papers: 6-Conf + ICLR '27 + arXiv)**](./topics/all-core-agent.md)

### Track 1 · 2026 Peer-Reviewed Conferences (Official Accepted)

| Conference | Accepted Total | RecSys Papers | **Core-Agent** | Adjacent-Rec | Paper List | Source |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| [SIGIR 2026](https://sigir2026.org/) | 685 | 209 | **7** | 88 | [View (95)](./conferences/sigir-2026.md) | OpenAlex (`S4363608773`) |
| [KDD 2026](https://kdd2026.kdd.org/) | 1,475 | 161 | **5** | 72 | [View (77)](./conferences/kdd-2026.md) | OpenAlex (`S4363608767`) |
| [WWW 2026](https://www2026.thewebconf.org/) | 961 | 136 | **11** | 43 | [View (54)](./conferences/www-2026.md) | OpenAlex (`S7407088480`) |
| [RecSys 2026](https://recsys.acm.org/recsys26/) | 284 | 271 | **20** | 91 | [View (111)](./conferences/recsys-2026.md) | OpenAlex (`S7407086088`) |
| [ICLR 2026](https://iclr.cc/virtual/2026/papers.html) | 5,691 | 22 | **1** | 6 | [View (7)](./conferences/iclr-2026.md) | `iclr.cc` + PaperCopilot |
| [NeurIPS 2026](https://neurips.cc/virtual/2026/papers.html) | 9,273 | 52 | **6** | 18 | [View (24)](./conferences/neurips-2026.md) | `neurips.cc` + PaperCopilot |
| **Total (6 Conferences)** | **18,369** | **851** | **50** | **318** | [**All Combined (409)**](./conferences/all-conferences.md) · [Core-Agent (50)](./topics/core-agent-conf-2026.md) · [Adjacent (318)](./topics/adjacent-rec-conf-2026.md) | Official Proceedings / Virtual Lists |

### Track 2 & Track 3 · Frontier Preprints & Under-Review Radar (Strictly Separated)

| Track | Pool Screened | **Core-Agent** | Adjacent-Rec | Paper List | Notes |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **ICLR 2027 (`Active & >= 2.60`)** | 42,762 (33,136 Active) | **6** (`>=3.0`: 2) | **35** (`>=3.0`: 16) | [View High-Score List](./conferences/iclr-2027-high-score.md) | ⚠️ Under Review (1–4 scale; decisions ~Jan 2027) |
| **arXiv 2026 (`2026.01–12.17`)** | 878 (90 deduped) | **120** (Top-Group: 60) | **299** (Top-Group: 184) | [View arXiv Radar](./topics/arxiv-2026-preprints.md) | Deduplicated against Track 1 & Track 2 |

📦 **Machine-Readable Data:** [`data/papers_curated_all.csv`](./data/papers_curated_all.csv) · [`data/papers_curated_all.json`](./data/papers_curated_all.json) · [`data/institution_stats_2026.csv`](./data/institution_stats_2026.csv)

## 🏷️ Topic Distribution (`T1–T7`)

<img src="./assets/topic-distribution.svg" alt="Agentic & Frontier RecSys 2026 topic distribution" width="100%">

| Topic | Scope | 6-Conf Core-Agent | 6-Conf Adjacent | ICLR '27 `>=2.6` (Core/Adj) | arXiv '26 Core-Agent |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **T1 · User State & Lifelong Memory** | Episodic/collaborative/belief-state memory, multi-interest, forgetting & drift | **3** | 14 | 2 / 2 | **17** |
| **T2 · Planning, Tools & Conversational Agents** | Tool-use/routing, multi-agent planning, proactive elicitation, clarification & abstention | **22** | 5 | 0 / 1 | **40** |
| **T3 · Generative Reasoning & Semantic ID** | Generative recommendation, Semantic IDs, diffusion/flow matching & CoT reasoning | **2** | 143 | 0 / 15 | **4** |
| **T4 · RL Post-Training, Reward & Credit Assignment** | GRPO/DPO/self-distilled RL, reward modeling, multi-turn credit assignment & bandits | **1** | 65 | 0 / 10 | **5** |
| **T5 · Causal, Debiasing & Counterfactual Rec** | Causal inference, counterfactual debiasing (popularity/exposure/selection) & OOD | **1** | 56 | 0 / 6 | **1** |
| **T6 · User Simulation, Benchmarks & Evaluation** | LLM user simulators, sandboxes, simulator fidelity auditing, offline A/B & benchmarks | **12** | 22 | 4 / 0 | **23** |
| **T7 · Self-Evolving, Agentic Web & Safety/Privacy** | Autonomous self-evolving RecSys engineers, Agentic Web/personal agents, attacks & unlearning | **9** | 13 | 0 / 1 | **30** |

## 🏛️ Measured Institution Leaderboard (2026)

<img src="./assets/institution-leaderboard.svg" alt="Measured Top-12 Institutions in 2026 RecSys and Core-Agent" width="100%">

<details><summary>Click to view full measured Top-25 Institutions table</summary>

| Rank | Institution | 2026 6-Conf All RecSys | **6-Conf Core-Agent** | 6-Conf Adjacent-Rec | arXiv '26 Core-Agent | **Total Core-Agent** |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | **Alibaba Group** | 61 | **1** | 38 | 3 | **4** |
| 2 | **Kuaishou** | 51 | **0** | 26 | 5 | **5** |
| 3 | **USTC** | 39 | **2** | 19 | 6 | **8** |
| 4 | **Meta** | 38 | **2** | 12 | 1 | **3** |
| 5 | **Zhejiang University (ZJU)** | 29 | **0** | 16 | 1 | **1** |
| 6 | **National University of Singapore (NUS)** | 28 | **3** | 16 | 3 | **6** |
| 7 | **Tsinghua University** | 28 | **0** | 12 | 6 | **6** |
| 8 | **Chinese Academy of Sciences (CAS)** | 25 | **2** | 9 | 6 | **8** |
| 9 | **Google / DeepMind** | 23 | **2** | 11 | 1 | **3** |
| 10 | **JD.com** | 22 | **0** | 16 | 1 | **1** |
| 11 | **Renmin University of China (RUC)** | 20 | **3** | 11 | 8 | **11** |
| 12 | **Peking University (PKU)** | 20 | **1** | 8 | 4 | **5** |
| 13 | **Amazon** | 20 | **4** | 10 | 1 | **5** |
| 14 | **ByteDance** | 19 | **2** | 6 | 0 | **2** |
| 15 | **HKUST** | 19 | **1** | 4 | 2 | **3** |
| 16 | **Tencent** | 18 | **1** | 9 | 6 | **7** |
| 17 | **Fudan University** | 18 | **0** | 7 | 6 | **6** |
| 18 | **Huawei** | 18 | **4** | 3 | 2 | **6** |
| 19 | **City University of Hong Kong (CityU)** | 16 | **2** | 9 | 1 | **3** |
| 20 | **Hong Kong Polytechnic University (PolyU)** | 16 | **2** | 6 | 3 | **5** |
| 21 | **Nanyang Technological University (NTU)** | 16 | **2** | 5 | 2 | **4** |
| 22 | **Beihang University** | 14 | **1** | 6 | 2 | **3** |
| 23 | **UESTC** | 14 | **1** | 7 | 0 | **1** |
| 24 | **Shanghai Jiao Tong University (SJTU)** | 14 | **0** | 5 | 0 | **0** |
| 25 | **Microsoft** | 14 | **1** | 9 | 2 | **3** |

</details>

## 🔎 Curation Criteria

1. **Official Complete Pools**: Collected directly from OpenAlex proceedings indices (`SIGIR/KDD/WWW/RecSys 2026`), official `iclr.cc`/`neurips.cc` virtual acceptance lists + PaperCopilot full-abstract mirrors, `ICLR 2027` active OpenReview submissions (`rating_avg >= 2.60`, 1–4 scale), and `arXiv API` (`2026.01–12.17`) + OpenAlex affiliation enrichment.
2. **Dual-Tier Inclusion**:
   - **`Core-Agent`**: Agents, multi-agent coordination, tool use/routing, agentic memory, proactive/conversational elicitation, user simulators, self-evolving RecSys engineers, or Agentic Web/safety is **central** to the paper.
   - **`Adjacent-Rec`**: Directly synergistic non-agentic frontiers in Generative Recommendation / Semantic ID (`T3`), RL Post-Training / Credit Assignment / Bandits (`T4`), Causal / Counterfactual Debiasing (`T5`), and Lifelong Memory (`T1`).
3. **Strict Noise Removal**: Excludes workshops/tutorials/challenges, non-RecSys domains (clinical/drug/medical, code review/API/citation, urban/traffic simulation, image-generation personalization, generic multi-agent workflow routing, pure bandit/RL theory), and papers mentioning *agent* or *recommendation* only incidentally.

## ⭐ Highlighted Empirical Takeaways

- **H2 2026 Breakout**: While strictly audited `Core-Agent` represents **5.9%** (50 / 851) of 2026 accepted RecSys papers across the 6 conferences, deduplicated `arXiv 2026` preprints already reached **120** (`2.4×`), with top academic & industrial labs heavily leading `T7` (Self-Evolving / Agentic Web / Safety) and `T1` (Agent Memory).
- **ICLR 2027 Bar**: Pure prompt-engineered multi-agent papers mostly stall around `2.00–2.33`; all 6 `Core-Agent` submissions crossing `>= 2.60` focus on **verifiable benchmarks & user simulation (`UserArena [3.33]`, `SimPersona [3.00]`, `MosaicRec [2.67]`, `RPCBench [2.67]`)** or **feedback-driven agent memory (`2.67`)**.
- **Widest Research Whitespace**: **`T5` (Causal × Agentic Rec)** has only 1 accepted paper in 2026 (0 in ICLR '27 `>=2.6`, 1 on arXiv '26), followed by **`T4` (Multi-Turn Agentic RL & Credit Assignment)** (2 in 2026 conferences, 6 on arXiv '26).

## 📄 License

Released under the [MIT License](./LICENSE). Paper metadata and abstracts belong to their respective authors and publishers.
