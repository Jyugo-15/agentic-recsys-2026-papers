# 🤖 2026–2027 推荐系统 Agent 与前沿方向精筛论文库

🌐 **语言：** [English](./README.md) | 中文

> 面向 **Agentic Recommender Systems** 及强协同前沿（**生成式推荐 / Semantic ID、RL 后训练与信用分配、因果去偏、长期记忆**）的全量官方源精筛论文库。覆盖 **2026 六大顶会正式录用**、**ICLR 2027 高分在审投稿（`>= 2.60`）** 以及 **去重后的 arXiv 2026 预印本**，共 **828 篇**（**99.3%** 含完整官方摘要）。

- 🗓️ **统计截止：** `2026-12-19`
- 📝 **阅读体验：** 每篇论文均基于官方摘要提炼 **问题与动机 + 核心方法**（聚焦想解决什么问题与大概怎么做，不堆砌刷榜指标与实验数字），内置 `🧭 目录` 与 `🗂️ 导航分组` 速览表；完整英文原文摘要保留在 `data/` 中。
- 🏛️ **Track 1（2026 六大顶会正式录用）：** **63 篇 `Core-Agent`** + **305 篇 `Adjacent-Rec`**（自 18,369 篇官方录用 / 851 篇 RecSys 实测筛出）
- 🔥 **Track 2（ICLR 2027 高分在审，`Active & rating >= 2.60`）：** **6 篇 `Core-Agent`** + **35 篇 `Adjacent-Rec`**（独立建轨，不混入 2026 录用统计）
- 🚀 **Track 3（arXiv 2026 预印本，`2026.01–12.17`，已去重）：** **135 篇 `Core-Agent`**（大组 65）+ **284 篇 `Adjacent-Rec`**（大组 179）

## 📚 分会议与分轨论文列表

👉 **一页合体总览**：[🌟 **所有顶会合体总览（409 篇：2026 六大顶会 + ICLR 2027 高分）**](./conferences/all-conferences.md) · [🤖 **全三轨 `Core-Agent` 合体总览（204 篇：顶会 + ICLR'27 + arXiv）**](./topics/all-core-agent.md)

### Track 1 · 2026 六大顶会正式录用

| 顶会 | 官方全量录用 | 实测 RecSys | **Core-Agent** | Adjacent-Rec | 论文列表 | 数据源 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| [SIGIR 2026](https://sigir2026.org/) | 685 | 209 | **10** | 85 | [查看 (95)](./conferences/sigir-2026.md) | OpenAlex (`S4363608773`) |
| [KDD 2026](https://kdd2026.kdd.org/) | 1,475 | 161 | **9** | 68 | [查看 (77)](./conferences/kdd-2026.md) | OpenAlex (`S4363608767`) |
| [WWW 2026](https://www2026.thewebconf.org/) | 961 | 136 | **11** | 43 | [查看 (54)](./conferences/www-2026.md) | OpenAlex (`S7407088480`) |
| [RecSys 2026](https://recsys.acm.org/recsys26/) | 284 | 271 | **25** | 86 | [查看 (111)](./conferences/recsys-2026.md) | OpenAlex (`S7407086088`) |
| [ICLR 2026](https://iclr.cc/virtual/2026/papers.html) | 5,691 | 22 | **2** | 5 | [查看 (7)](./conferences/iclr-2026.md) | `iclr.cc` + PaperCopilot |
| [NeurIPS 2026](https://neurips.cc/virtual/2026/papers.html) | 9,273 | 52 | **6** | 18 | [查看 (24)](./conferences/neurips-2026.md) | `neurips.cc` + PaperCopilot |
| **六会合计** | **18,369** | **851** | **63** | **305** | [**所有会议合体 (409)**](./conferences/all-conferences.md) · [Core-Agent (63)](./topics/core-agent-conf-2026.md) · [Adjacent (305)](./topics/adjacent-rec-conf-2026.md) | 官方论文集 / 会议虚拟站 |

### Track 2 & Track 3 · ICLR 2027 高分在审与 arXiv 2026 大组雷达

| 轨道 | 原始检索池 | **Core-Agent** | Adjacent-Rec | 论文列表 | 说明 |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **ICLR 2027（`Active & >= 2.60`）** | 42,762（33,136 Active） | **6** (`>=3.0`: 2) | **35** (`>=3.0`: 16) | [查看高分列表](./conferences/iclr-2027-high-score.md) | ⚠️ 双盲在审（1–4 分制，非正式录用） |
| **arXiv 2026（`2026.01–12.17`）** | 878（去重 90 篇） | **135**（大组 65） | **284**（大组 179） | [查看 arXiv 雷达](./topics/arxiv-2026-preprints.md) | 已剔除 Track 1/2 重复项 |

📦 **机器可读数据：** [`data/papers_curated_all.csv`](./data/papers_curated_all.csv) · [`data/papers_curated_all.json`](./data/papers_curated_all.json) · [`data/institution_stats_2026.csv`](./data/institution_stats_2026.csv)

## 🏷️ 主题分布（`T1–T7`）

<img src="./assets/topic-distribution.svg" alt="2026 推荐系统 Agent 主题分布图" width="100%">

| 主题 | 定义 | 六会 Core-Agent | 六会 Adjacent | ICLR'27 `>=2.6` (Core/Adj) | arXiv'26 Core-Agent |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **T1 · 用户状态与长期记忆** | 情节/协同/信念状态记忆、多兴趣与遗忘演化 | **4** | 14 | 2 / 2 | **19** |
| **T2 · 规划、工具调度与对话 Agent** | 工具集成/路由、多 Agent 规划、主动追问/澄清与拒答 | **28** | 3 | 0 / 1 | **50** |
| **T3 · 生成式推理与 Semantic ID** | 生成式推荐、Semantic ID、扩散/流匹配与 CoT 推理 | **2** | 140 | 0 / 15 | **5** |
| **T4 · RL 后训练、奖励与信用分配** | GRPO/DPO/自蒸馏 RL、奖励建模、多轮信用分配与 Bandit | **2** | 63 | 0 / 10 | **6** |
| **T5 · 因果推断、去偏与反事实推荐** | 因果推断、流行度/曝光/选择偏差去除与 OOD 泛化 | **1** | 56 | 0 / 6 | **1** |
| **T6 · 用户模拟、沙盒与评测基准** | LLM 用户模拟器、仿真沙盒、保真度审计、离线 A/B 与基准 | **14** | 18 | 4 / 0 | **23** |
| **T7 · 离线自进化、Agentic Web 与安全隐私** | 自进化推荐算法工程师、Agentic Web/个人代理博弈、安全攻防与遗忘 | **12** | 11 | 0 / 1 | **31** |

## 🏛️ 2026 实测机构排行榜

<img src="./assets/institution-leaderboard.svg" alt="2026 实测机构排行图" width="100%">

<details><summary>展开查看 2026 六大顶会实测 Top-25 机构完整数据</summary>

| 排名 | 机构 | 2026 六会 RecSys 总量 | **六会 Core-Agent** | 六会 Adjacent | arXiv'26 Core-Agent | **Core-Agent 合计** |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | **Alibaba Group** | 61 | **1** | 38 | 3 | **4** |
| 2 | **Kuaishou** | 51 | **0** | 26 | 5 | **5** |
| 3 | **USTC** | 39 | **2** | 19 | 6 | **8** |
| 4 | **Meta** | 38 | **2** | 12 | 1 | **3** |
| 5 | **Zhejiang University (ZJU)** | 29 | **0** | 16 | 1 | **1** |
| 6 | **National University of Singapore (NUS)** | 28 | **3** | 16 | 3 | **6** |
| 7 | **Tsinghua University** | 28 | **0** | 12 | 6 | **6** |
| 8 | **Chinese Academy of Sciences (CAS)** | 25 | **2** | 9 | 6 | **8** |
| 9 | **Google / DeepMind** | 23 | **2** | 11 | 2 | **4** |
| 10 | **JD.com** | 22 | **1** | 15 | 1 | **2** |
| 11 | **Renmin University of China (RUC)** | 20 | **4** | 10 | 8 | **12** |
| 12 | **Peking University (PKU)** | 20 | **1** | 8 | 4 | **5** |
| 13 | **Amazon** | 20 | **5** | 9 | 1 | **6** |
| 14 | **ByteDance** | 19 | **3** | 5 | 0 | **3** |
| 15 | **HKUST** | 19 | **1** | 4 | 2 | **3** |
| 16 | **Tencent** | 18 | **1** | 9 | 6 | **7** |
| 17 | **Fudan University** | 18 | **0** | 7 | 6 | **6** |
| 18 | **Huawei** | 18 | **4** | 3 | 2 | **6** |
| 19 | **City University of Hong Kong (CityU)** | 16 | **2** | 9 | 1 | **3** |
| 20 | **Hong Kong Polytechnic University (PolyU)** | 16 | **2** | 6 | 3 | **5** |
| 21 | **Nanyang Technological University (NTU)** | 16 | **2** | 5 | 3 | **5** |
| 22 | **Beihang University** | 14 | **1** | 6 | 2 | **3** |
| 23 | **UESTC** | 14 | **1** | 7 | 0 | **1** |
| 24 | **Shanghai Jiao Tong University (SJTU)** | 14 | **0** | 5 | 0 | **0** |
| 25 | **Microsoft** | 14 | **3** | 7 | 2 | **5** |

</details>

## 🔎 筛选标准

- **双层收录**：`Core-Agent` 仅保留将 Agent、多智能体、工具调度、Agent 记忆、主动追问/对话、用户模拟器、离线自进化或 Agentic Web 作为核心贡献的论文；`Adjacent-Rec` 收录生成式推荐/Semantic ID、RL 后训练/信用分配、因果去偏与长期记忆等高协同非 Agent 论文。
- **严格去噪**：剔除 Workshop/Tutorial/Challenge 简介、非推荐领域干扰（医疗/用药、代码评审/API/引用、交通/城市仿真、图像生成个性化、通用多智能体工作流路由、纯 Bandit/RL 理论）及摘要顺口提及的伪相关论文。
