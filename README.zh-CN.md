# 🤖 2026–2027 推荐系统 Agent 严格审校论文库

🌐 **语言：** [English](./README.md) | 中文

> 面向 **Agentic Recommender Systems** 的全量官方源、**逐篇完成 Agent 相关性审校** 的精筛论文库。覆盖 **2026 六大顶会正式录用**、**ICLR 2027 高分在审（`>= 2.60`）** 以及 **去重后的 arXiv 2026 预印本**。
> 每篇入选论文均直出三行核心信息：**问题与动机** · **核心方法**（不堆砌刷榜指标）· **与 Agent 的关系**（逐篇把关，绝不硬凑非 Agent 论文）。

- 🗓️ **统计截止：** `2026-12-20`
- ✅ **通过 Agent 审校论文总数：** **167 篇**（**143 篇 `🤖 Core-Agent`** + **24 篇 `🔗 Agent-Component`**）；其余 **661 篇** 与 Agent 无直接关系的纯生成式/Semantic ID/单轮画像补全/因果去偏论文（如 `GRIP`、`OMEGA` 等）已透明移出主榜，单独归档于 [`archive/non-agent-recsys-2026.md`](./archive/non-agent-recsys-2026.md) 并附排除理由。
- 🏛️ **Track 1（2026 六大顶会正式录用）：** **51 篇**（`🤖 Core-Agent` **44** + `🔗 Agent-Component` **7**，自 18,369 篇官方录用 / 851 篇 RecSys 审校筛出）
- 🔥 **Track 2（ICLR 2027 Active 高分 `>= 2.60`）：** **6 篇**（`🤖 Core` **4** + `🔗 Component` **2**，独立建轨，不混入 2026 录用统计）
- 🚀 **Track 3（arXiv 2026 预印本 `01.01–12.17`，已去重）：** **110 篇**（`🤖 Core` **95** + `🔗 Component` **15**）

## 📚 分会议与合体总览

👉 **一页合体总览**：[🌟 **全部顶会 Agent 合体总览（57 篇：六大顶会 + ICLR'27 高分）**](./conferences/all-conferences.md) · [🤖 **全三轨 `Core-Agent` 合体（143 篇）**](./topics/all-core-agent.md) · [🌐 **全三轨全部 Agent 相关合体（167 篇）**](./topics/all-agent-combined.md)

### Track 1 · 2026 六大顶会正式录用（严格审校 Agent 论文）

| 顶会 | 官方全量录用 | 全部 RecSys | **🤖 Core-Agent** | **🔗 Agent-Component** | **Agent 合计** | 论文列表 | 数据源 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| [SIGIR 2026](https://sigir2026.org/) | 685 | 209 | **4** | 2 | **6** | [查看 (6)](./conferences/sigir-2026.md) | OpenAlex (`S4363608773`) |
| [KDD 2026](https://kdd2026.kdd.org/) | 1,475 | 161 | **5** | 2 | **7** | [查看 (7)](./conferences/kdd-2026.md) | OpenAlex (`S4363608767`) |
| [WWW 2026](https://www2026.thewebconf.org/) | 961 | 136 | **9** | 0 | **9** | [查看 (9)](./conferences/www-2026.md) | OpenAlex (`S7407088480`) |
| [RecSys 2026](https://recsys.acm.org/recsys26/) | 284 | 271 | **20** | 1 | **21** | [查看 (21)](./conferences/recsys-2026.md) | OpenAlex (`S7407086088`) |
| [ICLR 2026](https://iclr.cc/virtual/2026/papers.html) | 5,691 | 22 | **0** | 2 | **2** | [查看 (2)](./conferences/iclr-2026.md) | `iclr.cc` + PaperCopilot |
| [NeurIPS 2026](https://neurips.cc/virtual/2026/papers.html) | 9,273 | 52 | **6** | 0 | **6** | [查看 (6)](./conferences/neurips-2026.md) | `neurips.cc` + PaperCopilot |
| **六会合计** | **18,369** | **851** | **44** | **7** | **51** | [**全部顶会合体 (57)**](./conferences/all-conferences.md) | 官方论文集 / 会议虚拟站 |

### Track 2 & Track 3 · ICLR 2027 高分与 arXiv 2026 大组雷达

| 轨道 | 检索池 | **🤖 Core-Agent** | **🔗 Agent-Component** | **Agent 合计** | 论文列表 | 说明 |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **ICLR 2027（`Active & >= 2.60`）** | 42,762（33,136 Active） | **4** | 2 | **6** | [查看高分列表](./conferences/iclr-2027-high-score.md) | ⚠️ 双盲在审（1–4 分制） |
| **arXiv 2026（`2026.01–12.17`）** | 878（已去重 90 篇） | **95** | 15 | **110** | [查看 arXiv 雷达](./topics/arxiv-2026-preprints.md) | 已剔除 Track 1/2 重复项 |

📦 **结构化数据**：[`data/papers_agent_audited.csv`](./data/papers_agent_audited.csv) · [`data/papers_agent_audited.json`](./data/papers_agent_audited.json) · [`data/institution_stats_2026.csv`](./data/institution_stats_2026.csv)
🗂️ **非 Agent 推荐参考归档（已移出主榜）**：[`archive/non-agent-recsys-2026.md`](./archive/non-agent-recsys-2026.md)（661 篇纯生成式/Semantic ID/因果/序列推荐，均附排除原因，方便非 Agent 方向查阅）

## 🏷️ 主题分布（`T1–T7`）

<img src="./assets/topic-distribution.svg" alt="2026 Agent 推荐主题分布图" width="100%">

| 主题 | 关注点 | 六会 (Core / Comp) | ICLR'27 `>=2.6` | arXiv'26 | **Agent 总计** |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 💾 **Agent 记忆与用户状态** | 围绕 Agent 显式外部记忆读写/演化、协同记忆图谱、信念状态记忆与个人助手长期画像展开。 | 2 / 0 | 2 | 18 | **22** |
| 🛠️ **规划、工具调度与主动交互** | 整理工具调用/路由、Multi-Agent 规划辩论、多轮主动追问澄清、隐性约束挖掘与无解拒答。 | 20 / 2 | 0 | 30 | **52** |
| 🧬 **Agent 推理与生成式协同** | 聚焦推荐 Agent 的多模态/推理增强架构、购物基础模型及推理-生成协同接口。 | 1 / 1 | 0 | 3 | **5** |
| 🎯 **交互式 RL、奖励与信用分配** | 聚焦基于模拟器/自然语言反馈的 RL 后训练、多轮过程信用分配、自蒸馏协同进化与交互式 Bandit。 | 1 / 1 | 0 | 8 | **10** |
| ⚖️ **闭环因果、反事实与去偏** | 涵盖 Agent 反事实解释、多轮交互反馈循环中的信息茧房/马太效应治理与三方代理激励去偏。 | 0 / 1 | 0 | 1 | **2** |
| 📊 **用户模拟器、沙盒与评测基准** | 面向 LLM 用户模拟器、电商/对话交互沙盒、模拟器保真度审计、离线 A/B 测试与可验证基准。 | 11 / 0 | 4 | 21 | **36** |
| 🛡️ **离线自进化、Agentic Web 与安全** | 围绕自进化算法工程 Agent、个人代理与平台博弈（Agentic Web）、推广投毒攻防与安全对齐展开。 | 9 / 2 | 0 | 29 | **40** |

## 🏛️ 2026 实测机构排行榜

<img src="./assets/institution-leaderboard.svg" alt="2026 实测机构排行图" width="100%">

<details><summary>展开查看 2026 六大顶会实测 Top-25 机构完整数据</summary>

| 排名 | 机构 | 2026 六会 RecSys 总量 | **六会审校 Agent** | arXiv'26 审校 Agent | **Agent 合计** |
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

## 🔎 Agent 相关性三档审校标准（宁缺毋滥）

- **`🤖 Core-Agent`（核心本体）**：直接构建、训练、评测或攻防推荐智能体、多智能体协同、工具调用/路由、Agent 显式外部记忆、LLM 用户模拟器/沙盒、离线自进化算法工程 Agent 或 Agentic Web 个人代理。
- **`🔗 Agent-Component`（关键交互组件）**：虽未主打 Agent 命名，但直接提供推荐 Agent 不可或缺的核心能力（主动追问/澄清/拒答策略、模拟器或轨迹反馈 RL 与信用分配、可读写自然语言长期助手记忆、闭环交互因果/安全机制）。
- **`Not-Agent`（移出主榜 → `archive/`）**：纯单轮生成式推荐/Semantic ID、神经网络内部记忆层（如 `OMEGA`、`LION`）、单轮画像补全（如 `GRIP`）、静态序列/CTR/GNN/静态去偏等。
