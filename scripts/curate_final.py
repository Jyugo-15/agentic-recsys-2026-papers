import csv
import html as html_mod
import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

BASE_DIR = "./cache"
RAW_CONF_PATH = os.path.join(BASE_DIR, "raw_2026_all6_fullabs.json")
RAW_ICLR27_PATH = os.path.join(BASE_DIR, "iclr2027_full.json")
RAW_ARXIV_PATH = os.path.join(BASE_DIR, "raw_arxiv_2026.json")

INST_ALIASES = {
    "Renmin University of China": "Renmin University of China (RUC)",
    "Tsinghua University": "Tsinghua University",
    "Tsinghua Shenzhen International Graduate School": "Tsinghua University",
    "Peking University": "Peking University (PKU)",
    "University of Science and Technology of China": "USTC",
    "Zhejiang University": "Zhejiang University (ZJU)",
    "Shanghai Jiao Tong University": "Shanghai Jiao Tong University (SJTU)",
    "National University of Singapore": "National University of Singapore (NUS)",
    "University of Amsterdam": "University of Amsterdam (UvA)",
    "Alibaba Group (China)": "Alibaba Group",
    "Alibaba Group": "Alibaba Group",
    "Alibaba": "Alibaba Group",
    "Taobao & Tmall Group": "Alibaba Group",
    "Ant Group": "Ant Group",
    "Ant Group (China)": "Ant Group",
    "Tencent (China)": "Tencent",
    "Tencent": "Tencent",
    "Tencent Inc.": "Tencent",
    "Tencent PCG": "Tencent",
    "Tencent PCG group": "Tencent",
    "ByteDance (China)": "ByteDance",
    "ByteDance": "ByteDance",
    "ByteDance Seed": "ByteDance",
    "TikTok": "ByteDance",
    "Kuaishou (China)": "Kuaishou",
    "Kuaishou": "Kuaishou",
    "Kuaishou Technology": "Kuaishou",
    "Huawei Technologies (China)": "Huawei",
    "Huawei Technologies Ltd.": "Huawei",
    "Huawei": "Huawei",
    "Huawei Noah's Ark Lab": "Huawei",
    "Google (United States)": "Google / DeepMind",
    "Google": "Google / DeepMind",
    "Google Research": "Google / DeepMind",
    "Google DeepMind": "Google / DeepMind",
    "DeepMind (United Kingdom)": "Google / DeepMind",
    "YouTube": "Google / DeepMind",
    "Meta (United States)": "Meta",
    "Meta": "Meta",
    "Meta AI": "Meta",
    "Amazon (United States)": "Amazon",
    "Amazon": "Amazon",
    "Amazon Science": "Amazon",
    "Microsoft (United States)": "Microsoft",
    "Microsoft Research Asia (China)": "Microsoft",
    "Microsoft Research": "Microsoft",
    "Microsoft": "Microsoft",
    "Spotify (Sweden)": "Spotify",
    "Spotify (United States)": "Spotify",
    "Spotify": "Spotify",
    "Meituan (China)": "Meituan",
    "Meituan": "Meituan",
    "JD.com (China)": "JD.com",
    "JD.com": "JD.com",
    "Jingdong": "JD.com",
    "Jingdong (China)": "JD.com",
    "Baidu (China)": "Baidu",
    "Baidu": "Baidu",
    "Xiaohongshu": "Xiaohongshu",
    "Xiaohongshu Inc.": "Xiaohongshu",
    "Xiaohongshu (Little Red Book)": "Xiaohongshu",
    "Chinese Academy of Sciences": "Chinese Academy of Sciences (CAS)",
    "Institute of Computing Technology": "Chinese Academy of Sciences (CAS)",
    "Institute of Automation": "Chinese Academy of Sciences (CAS)",
    "Institute of Information Engineering": "Chinese Academy of Sciences (CAS)",
    "Computer Network Information Center": "Chinese Academy of Sciences (CAS)",
    "University of Chinese Academy of Sciences": "Chinese Academy of Sciences (CAS)",
    "City University of Hong Kong": "City University of Hong Kong (CityU)",
    "The Hong Kong Polytechnic University": "Hong Kong Polytechnic University (PolyU)",
    "Hong Kong Polytechnic University": "Hong Kong Polytechnic University (PolyU)",
    "The University of Hong Kong": "University of Hong Kong (HKU)",
    "University of Hong Kong": "University of Hong Kong (HKU)",
    "The Hong Kong University of Science and Technology": "HKUST",
    "Hong Kong University of Science and Technology": "HKUST",
    "Hong Kong University of Science and Technology (Guangzhou)": "HKUST (Guangzhou)",
    "The Chinese University of Hong Kong": "CUHK",
    "Chinese University of Hong Kong": "CUHK",
    "The Chinese University of Hong Kong, Shenzhen": "CUHK-Shenzhen",
    "Nanyang Technological University": "Nanyang Technological University (NTU)",
    "The University of Queensland": "University of Queensland (UQ)",
    "University of Queensland": "University of Queensland (UQ)",
    "University of California, San Diego": "UC San Diego (UCSD)",
    "University of California San Diego": "UC San Diego (UCSD)",
    "University of California, Berkeley": "UC Berkeley",
    "University of California Berkeley": "UC Berkeley",
    "Rutgers, The State University of New Jersey": "Rutgers University",
    "Rutgers University": "Rutgers University",
    "Korea Advanced Institute of Science and Technology": "KAIST",
    "Korea Advanced Institute of Science & Technology": "KAIST",
    "KAIST": "KAIST",
    "Fudan University": "Fudan University",
    "Nanjing University": "Nanjing University",
    "Harbin Institute of Technology": "Harbin Institute of Technology (HIT)",
    "Harbin Institute of Technology, Shenzhen": "Harbin Institute of Technology (HIT)",
    "Sun Yat-sen University": "Sun Yat-sen University (SYSU)",
    "Shandong University": "Shandong University",
    "University of Electronic Science and Technology of China": "UESTC",
    "Huazhong University of Science and Technology": "HUST",
    "Wuhan University": "Wuhan University",
    "Beijing University of Posts and Telecommunications": "BUPT",
    "Beijing University of Post and Telecommunication": "BUPT",
    "Beijing Universitu of Posts and Telecommunications": "BUPT",
    "Beijing Institute of Technology": "BIT",
    "Beihang University": "Beihang University",
    "Xiamen University": "Xiamen University",
    "University of Illinois Urbana-Champaign": "UIUC",
    "University of Illinois at Urbana-Champaign": "UIUC",
    "Stanford University": "Stanford University",
    "Carnegie Mellon University": "Carnegie Mellon University (CMU)",
    "Cornell University": "Cornell University",
    "Princeton University": "Princeton University",
    "Massachusetts Institute of Technology": "MIT",
    "University of Michigan": "University of Michigan",
    "University of Michigan–Ann Arbor": "University of Michigan",
    "University of Washington": "University of Washington",
    "New York University": "NYU",
    "ETH Zurich": "ETH Zurich",
    "University of Oxford": "University of Oxford",
    "University of Cambridge": "University of Cambridge",
    "Technical University of Munich": "Technical University of Munich (TUM)",
    "Technische Universität München": "Technical University of Munich (TUM)",
    "University of Virginia, Charlottesville": "University of Virginia",
    "University of Virginia": "University of Virginia",
    "Shopify": "Shopify",
    "shopify": "Shopify",
    "LIGHTSPEED STUDIOS": "Lightspeed Studios",
    "Lightspeed Studios": "Lightspeed Studios",
    "Singapore Management University": "SMU",
    "Tongji University": "Tongji University",
    "Xi'an Jiaotong University": "Xi'an Jiaotong University (XJTU)",
    "Sichuan University": "Sichuan University",
    "Tianjin University": "Tianjin University",
    "Southeast University": "Southeast University",
    "University of Science and Technology Beijing": "USTB",
    "University of Technology Sydney": "UTS",
    "Monash University": "Monash University",
    "University of Melbourne": "University of Melbourne",
    "Seoul National University": "Seoul National University (SNU)",
    "Netflix": "Netflix",
    "Netflix (United States)": "Netflix",
    "LinkedIn": "LinkedIn",
    "LinkedIn (United States)": "LinkedIn",
    "Shopee": "Shopee",
    "eBay": "eBay",
    "Pinterest": "Pinterest",
    "Snap": "Snap",
    "NVIDIA": "NVIDIA",
}

TOP_RECSYS_PIS = {
    "wayne xin zhao", "xiangnan he", "fuli feng", "yongfeng zhang", "chao huang",
    "xiangyu zhao", "maarten de rijke", "julian mcauley", "tat-seng chua",
    "wenjie li", "wenqi fan", "chen gao", "yong li", "guorui zhou", "kun gai",
    "karthik narasimhan", "min zhang", "ji-rong wen", "xu chen", "weinan zhang",
    "jiliang tang", "hongzhi yin", "haokai ma", "defu lian", "jianxun lian",
    "xing xie", "dietmar jannach", "thorsten joachims", "ed chi", "minmin chen",
}


def norm_inst(name):
    s = html_mod.unescape((name or "").strip())
    if not s:
        return ""
    if s in INST_ALIASES:
        return INST_ALIASES[s]
    sl = s.lower()
    for k, v in INST_ALIASES.items():
        if sl == k.lower():
            return v
    s_clean = re.sub(r"\s*\([^)]+\)\s*$", "", s).strip()
    if s_clean in INST_ALIASES:
        return INST_ALIASES[s_clean]
    for k, v in INST_ALIASES.items():
        if s_clean.lower() == k.lower():
            return v
    return s_clean if s_clean else s


def norm_title(title):
    return re.sub(r"\W+", "", (title or "").lower())


# Ensure 2608.15949 (Ask to Be Sure) is present in arXiv data
def ensure_key_arxiv(arxiv_works):
    have = {w.get("arxiv_id") for w in arxiv_works}
    for aid in ["2608.15949"]:
        if aid in have:
            continue
        try:
            url = "https://export.arxiv.org/api/query?id_list=" + aid
            req = urllib.request.Request(url, headers={"User-Agent": "mailto:agent-rec-survey@example.com"})
            with urllib.request.urlopen(req, timeout=20) as r:
                xml_txt = r.read().decode("utf-8", errors="ignore")
            ns = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
            root = ET.fromstring(xml_txt)
            for e in root.findall("atom:entry", ns):
                pub = (e.findtext("atom:published", "", ns) or "")[:10]
                title = re.sub(r"\s+", " ", (e.findtext("atom:title", "", ns) or "")).strip()
                abstract = re.sub(r"\s+", " ", (e.findtext("atom:summary", "", ns) or "")).strip()
                authors = [
                    (a.findtext("atom:name", "", ns) or "").strip()
                    for a in e.findall("atom:author", ns)
                    if (a.findtext("atom:name", "", ns) or "").strip()
                ]
                arxiv_works.append(
                    {
                        "venue": "arXiv-2026",
                        "source": "arXivAPI",
                        "arxiv_id": aid,
                        "url": "https://arxiv.org/abs/" + aid,
                        "doi": "",
                        "published": pub,
                        "updated": pub,
                        "title": title,
                        "abstract": abstract,
                        "authors": authors,
                        "institutions": ["Amazon"],
                        "comment": re.sub(r"\s+", " ", (e.findtext("arxiv:comment", "", ns) or "")).strip(),
                        "categories": [c.attrib.get("term", "") for c in e.findall("atom:category", ns)],
                        "decision": "Preprint",
                    }
                )
        except Exception as e:
            print("Warning ensuring", aid, e)
    return arxiv_works


FRONT_MATTER_RE = re.compile(
    r"(^(proceedings of|preface|front matter|keynote|editorial|welcome|chairs'? message|"
    r"organizing committee|program committee|table of contents|author index|erratum|corrigendum|"
    r"tutorial:|workshop on |summary of the |report on the |doctoral consortium|recsys challenge 2026)|"
    r"\b(\d+(?:st|nd|rd|th)|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth)\s+"
    r"(joint\s+)?workshop\s+on\b|"
    r":\s*the\s+(first|second|third)\s+workshop\s+on\b|"
    r":\s*a\s+tutorial\s+on\b|"
    r"\bworkshop$|\bworkshop\s+summary\b|\btutorial\s+summary\b|\bpanel\s+summary\b|"
    r"llm and agents for recommendation systems \(lars\))",
    re.I,
)

NON_RECSYS_TITLE_RE = re.compile(
    r"\b(clinical|medical|medication|drug|drug-drug|treatment|therapy|healthcare|patient|"
    r"diagnosis|diagnostic|disease|radiology|antibiotic|epilepsy|protein|molecular|molecule|rna|dna|"
    r"peptide|material|battery|catalyst|solar|weather|climate|seismic|earthquake|astronomy|"
    r"urban segregation|traffic|pedestrian|autonomous driving|vehicle|robot|embodied|vla|"
    r"vision-language-action|3d rendering|3d reconstruction|text-to-image|image editing|"
    r"image generation|video generation|speech synthesis|voice cloning|audio generation|"
    r"code review|code generation|bug triage|api recommendation|reviewer recommendation|"
    r"citation recommendation|theorem|math|time-series segmentation|time series anomaly|"
    r"anomaly detection|outlier detection model|malware|intrusion detection|nft|blockchain|"
    r"quantum program|circuit|fpga|chip|compiler|kernel|sparse attention|kv cache|"
    r"personalized medicine|personalized federated fine-tuning|personalized diffusion|"
    r"personalized text-to-image|personalized image|personalized generation|personalized speech|"
    r"personalized llm alignment|personalized rlhf|personalized visual|personalized video|"
    r"subject-driven|identity-preserving|"
    r"poster design|text patch generation|autonomous business operation|security control recommendation|"
    r"stock recommendation|ux improvement recommendation|collective opinion dynamics|"
    r"multi-agent subgraphs from calling trees|composing agentic workflows with agent recommendation|"
    r"pareto recommendation for llm agentic workflows|autonomous ml pipeline|recommend and cache|"
    r"learning to recommend in unknown games|evolutionary search agents|herding and runaway cascades|"
    r"scaling reinforcement learning to massive populations|natural language-driven data ecosystem|"
    r"llms for graph inference|combinatorial rising bandits|assistive dueling bandits|"
    r"bandit convex optimization|preference-based bandits|large discrete action spaces|"
    r"semi-offline value estimation|bayesian ensemble for sequential decision-making|"
    r"personality detection|action recommendations and status claims|adaptive learner intelligence|"
    r"physical activity recommendations in temporal wearable|autoresearch at production scale|"
    r"query-to-agent recommendation|recipemoe|recommender regret for improving regularised rl|"
    r"human mobility generation)\b",
    re.I,
)

RECSYS_TITLE_RE = re.compile(
    r"\b(recommend\w*|recsys|collaborative filtering|next[- ]item|next[- ]poi|next[- ]basket|"
    r"click[- ]through rate|\bctr\b|\bcvr\b|conversion rate|semantic id|semantic ids|"
    r"shopping agent|e-commerce|feed rank\w*|slate recommend\w*|bundle recommend\w*|"
    r"cold[- ]start.*(?:user|item|rec)|kuairec|movielens|onerec|user simulator.*(?:rec|shop|a/b)|"
    r"(?:rec|shop|a/b).*user simulator|rerank\w*.*(?:rec|item|user|feed)|"
    r"user modeling.*(?:rec|shop|feed|behavior)|multi-interest.*(?:retriev|rec)|"
    r"buyer personas.*e-commerce|e-commerce.*user simulation|conversational shopping|"
    r"shape your feed|tasteprint|agentic e-commerce)\b",
    re.I,
)

RECSYS_STRONG_ABS_RE = re.compile(
    r"\b(recommender system|recommender systems|recommendation system|recommendation systems|"
    r"sequential recommendation|generative recommendation|generative recommender|"
    r"conversational recommendation|conversational recommender|"
    r"agentic recommender|agentic recommendation|recommender agent|recommendation agent|"
    r"collaborative filtering|next-item recommendation|next item recommendation|"
    r"next-poi recommendation|bundle recommendation|slate recommendation|basket recommendation|"
    r"cross-domain recommendation|multi-behavior recommendation|session-based recommendation|"
    r"personalized recommendation|item recommendation|video recommendation|news recommendation|"
    r"music recommendation|book recommendation|e-commerce recommendation|product recommendation|"
    r"cold-start recommendation|group recommendation|explainable recommendation|"
    r"fair recommendation|debiased recommendation|unbiased recommendation|top-k recommendation|"
    r"click-through rate prediction|ctr prediction|post-click conversion rate|"
    r"semantic id|semantic ids|user-item interaction|user-item graph|"
    r"shopping agent|e-commerce agent|recsys)\b",
    re.I,
)

# Catches Agent, Multi-Agent, RecDataAgent, GuardAgent, UserAgent, Agentic, etc. (excludes management/fragment/reagent)
CORE_AGENT_TITLE_RE = re.compile(
    r"(?:(?<![a-z])(?!reagent\b|management\b|fragment\b)[a-z]*agent(?:ic|s)?\b|"
    r"\b(simulator\w*|user simulation|simulated user|simpersona|habitsim|simrec|siminter|evousr|"
    r"self-evolving|self-iterating|conversational|tool[- ]?use|tool[- ]?integrated|tool[- ]?augmented|"
    r"tool orchestration|tool learning|mcp|collaborative memory|agent memory|belief[- ]?state|"
    r"memory evolution|atomic memory|meta memories|relational memory|long-context recommendation|"
    r"multi-turn|elicitation|proactive|self-triggered|shopping assistant|user[- ]proxy|"
    r"debate|coevolution|co-evolving|ask to be sure|when and how to ask|learning how to ask|"
    r"clarif\w*|abstention|personal[- ]?agent|agentic web|tasteprint|shape your feed|"
    r"self-improving|autonomous.*(?:model|research|optimization)|proactive premise critique|"
    r"human-mllm assistant)\b)",
    re.I,
)

CORE_AGENT_ABS_STRONG_RE = re.compile(
    r"\b(llm[- ]based agent|language agent|agentic recommender|agentic recommendation|"
    r"recommender agent|recommendation agent|multi-agent|shopping agent|personal agent|"
    r"user simulator|user simulation|simulated user|user-proxy agent|agentic user|"
    r"self-evolving recommender|self-evolving recommendation|autonomous agent|"
    r"tool[- ]calling|tool[- ]use|tool invocation|tool-integrated reasoning|"
    r"model context protocol|agentic web|agentic workflow|agentic framework|"
    r"conversational recommender|conversational recommendation|preference elicitation|"
    r"proactive agent|self-triggered agentic|collaborative memory|agentic memory|"
    r"episodic memory|belief-state memory|memory manager|interactive agent|"
    r"multi-turn interaction|co-evolving.*agent|agent.*co-evolv)\b",
    re.I,
)

FORCE_NOT_CORE_AGENT_RE = re.compile(
    r"(gradsup:|evaluation on entity matching in recommender systems)",
    re.I,
)

ADJ_GEN_RE = re.compile(
    r"\b(generative recommendation|generative recommender|generative retrieval|"
    r"semantic id|semantic ids|item tokeniz\w*|rq-vae|chain-of-thought|reasoning.*recommend|"
    r"recommend.*reasoning|llm-based.*recommend|large language model.*recommend|"
    r"diffusion.*recommend|flow matching.*recommend|in-context learning.*recommend|"
    r"foundation model.*recommend|transducer.*recommend)\b",
    re.I,
)
ADJ_RL_RE = re.compile(
    r"\b(reinforcement learning|grpo|dpo|ppo|policy optimization|reward model\w*|bandit|bandits|"
    r"off-policy|offline rl|credit assignment|preference optimization|rlhf|actor-critic|"
    r"on-policy.*distillation|self-distillation.*recommend|mdp|pomdp|negative advantage)\b",
    re.I,
)
ADJ_CAUSAL_RE = re.compile(
    r"\b(causal|counterfactual|debias\w*|deconfound\w*|confounder|propensity|inverse propensity|"
    r"doubly robust|exposure bias|popularity bias|selection bias|position bias|"
    r"incrementality|incremental recommendation|unlearning|mnar|out-of-distribution|ood)\b",
    re.I,
)
ADJ_MEM_RE = re.compile(
    r"\b(long-term memory|lifelong.*memory|lifelong.*user|recurrent memory|memory compression|"
    r"hierarchical.*memory|memory network|multi-interest|satiation|user fatigue|"
    r"forgetting|interest drift|denoising.*sequential|long-sequence.*recommend)\b",
    re.I,
)


def is_genuine_recsys(venue, title, abstract, keywords=""):
    if not title or FRONT_MATTER_RE.search(title):
        return False
    if NON_RECSYS_TITLE_RE.search(title):
        return False
    if venue == "RecSys-2026":
        return True

    t = title
    a = abstract or ""
    kw = keywords if isinstance(keywords, str) else " ".join(keywords or [])

    if RECSYS_TITLE_RE.search(t):
        if re.search(
            r"\b(recommend\w*|recsys|collaborative filtering|next[- ]item|next[- ]poi|next[- ]basket|"
            r"semantic id|click[- ]through|kuairec|movielens|onerec|shopping agent|conversational shopping|"
            r"buyer personas|e-commerce.*user simulation|shape your feed|tasteprint|agentic e-commerce)\b",
            t,
            re.I,
        ):
            return True
        if RECSYS_STRONG_ABS_RE.search(a) or re.search(
            r"\b(recommend\w*|user-item|collaborative|ctr|ranking|shopping|product|preference)\b",
            a + " " + kw,
            re.I,
        ):
            return True

    abs_matches = RECSYS_STRONG_ABS_RE.findall(a + " " + kw)
    if len(abs_matches) >= 2:
        if re.search(
            r"\b(clinical trial|medical diagnosis|drug discovery|electronic health record|"
            r"protein folding|text-to-image|3d scene|autonomous driving|robotic manipulation|epilepsy)\b",
            a[:700],
            re.I,
        ):
            return False
        return True
    if len(abs_matches) == 1:
        if RECSYS_STRONG_ABS_RE.search(a[:350]) or re.search(
            r"\b(movielens|amazon|yelp|kuairec|kuairand|taobao|ndcg|recall@|hit@|"
            r"user-item|sequential recommendation|generative recommendation|recommender)\b",
            a,
            re.I,
        ):
            if re.search(
                r"\b(clinical|medical|drug|patient|protein|text-to-image|code review|bug triage|citation|epilepsy)\b",
                a[:550],
                re.I,
            ):
                return False
            return True
    return False


def is_core_agent_paper(title, abstract):
    t = title or ""
    a = abstract or ""
    if FORCE_NOT_CORE_AGENT_RE.search(t):
        return False
    if CORE_AGENT_TITLE_RE.search(t):
        # Guard against generic non-agentic "proactive" or "memory" without agent/LLM/interactive framing
        if re.search(r"\b(recurrent memory compression|value-aware memory intervention|massive memorization)\b", t, re.I):
            return False
        if re.search(
            r"(?:(?<![a-z])(?!reagent\b|management\b|fragment\b)[a-z]*agent(?:ic|s)?\b|"
            r"\b(simulator\w*|user simulation|simulated user|simpersona|habitsim|simrec|siminter|evousr|"
            r"self-evolving|self-iterating|conversational|tool[- ]?use|tool[- ]?integrated|tool[- ]?augmented|"
            r"tool orchestration|tool learning|mcp|collaborative memory|agent memory|belief[- ]?state|"
            r"memory evolution|atomic memory|meta memories|relational memory|"
            r"multi-turn|elicitation|self-triggered|shopping assistant|user[- ]proxy|"
            r"debate|coevolution|co-evolving|ask to be sure|when and how to ask|learning how to ask|"
            r"clarif\w*|abstention|tasteprint|shape your feed|self-improving|autonomous.*(?:model|research|optimization)|"
            r"proactive premise critique|human-mllm assistant)\b)",
            t,
            re.I,
        ):
            return True
        if CORE_AGENT_ABS_STRONG_RE.search(a):
            return True
    if CORE_AGENT_ABS_STRONG_RE.search(a):
        hits = CORE_AGENT_ABS_STRONG_RE.findall(a)
        if len(hits) >= 2 or CORE_AGENT_ABS_STRONG_RE.search(a[:500]):
            return True
    return False


def classify_topic(title, abstract, is_core_agent):
    t = (title or "").lower()
    a = (abstract or "").lower()

    # High-priority deterministic title-level overrides for crystal-clear categories
    if re.search(r"\b(unlearning|concept erasure|poison\w*|backdoor|promotion attack|adversarial promotion|hijacking|hacked by biases|attacking and defending|attackrecbench|safegeo|safecrs|safety crisis|defense harness|antidote|federated)\b", t):
        return "T7"
    if re.search(r"\b(self-evolving|self-iterating|autonomous model|autonomous research|autorse|auto-recsys|recevolve|evorec|evodag|recharness|agentx|nova:.*architecture evolution|agent-driven model selection|agentic web|platform competition|recommendation markets|personal[- ]?agent[- ]?mediated|cross-platform recommendation agent|era of autonomous agents|governable personalization|delegation asymmetry|from pipelines to agentic)\b", t):
        return "T7"
    if re.search(r"\b(benchmark\w*|tau-rec|τ-rec|userarena|ares:|shopgym|recoworld|rectoolbench|recrm-bench|mosaicrec|shoplife-bench|recoAtlas|kuairecv2|pmrecbench|pira-bench|dialbgm|realworldshop|convapparel|personamem|user simulator|user simulation|simulated user|simulating diverse|simpersona|habitsim|siminter|evousr|shopmind|psyber-agent|a/b testing|llm-as-a-judge|information cocoons|filter bubble auditing|sign-aware evaluation|robustexplain|multidimensional reward modeling)\b", t):
        # Exception: Counterfactual filter bubble auditing -> T5 or T6? PersonaAct is User Sim + Counterfactual -> T6!
        return "T6"
    if re.search(r"\b(credit assignment|nested credit|grpo|dpo|ppo|policy optimization|reinforcement learning|verbalized feedback|self-distilled rl|self-distillation|negative advantages|actor-critic|bandit\w*|intrinsic motivation)\b", t):
        return "T4"
    if re.search(r"\b(causal|counterfactual|debias\w*|deconfound\w*|popularity bias|exposure bias|selection bias|position bias|propensity|doubly robust|incrementality|unbiased|pareto optimality in popularity)\b", t):
        return "T5"
    if re.search(r"\b(memory|memrec|recmem|mars:|vamirec|atomrec|amem4rec|memvista|firm:|rrcm:|collabbank|belief[- ]?state|satiation|fatigue|multi-interest|interest drift|know me to recommend me)\b", t):
        # Distinguish "MARS: Multi-Agent Re-ranking" (T2) vs "MARS" belief-state memory (T1)
        if "multi-agent re-ranking" in t:
            return "T2"
        return "T1"
    if re.search(r"\b(tool[- ]?use|tool[- ]?integrated|tool[- ]?augmented|tool learning|tool orchestration|tool chains|routing|routerec|chainrec|conversational|elicitation|ask to be sure|when and how to ask|learning how to ask|probing|clarif\w*|abstention|self-triggered.*push|debate|shopping agent|shopping assistant|shape your feed|active user commands|thought-augmented planning|multi-agent collaborative filtering|orchestrator|melo:|needwise|agentcr|agent-r)\b", t):
        return "T2"
    if re.search(r"\b(semantic id|semantic ids|generative recommendation|generative recommender|generative retrieval|masked diffusion|prediff|trie-aware|simpos|cuber|coin:|maprec|onerec|catalog-native|transducer.*generative|flow matching.*collaborative)\b", t):
        return "T3"

    # Weighted fallback scoring
    rules = {
        "T7": [
            (r"\b(self-evolving|self-iterating|autonomous.*engineer|auto-recsys|autorse|harness)\b", 5),
            (r"\b(agentic web|personal[- ]?agent|user-side|cross-platform.*mediat|platform competition|delegation)\b", 4),
            (r"\b(unlearning|privacy|federated|backdoor|poison\w*|attack\w*|defense|adversarial|trustworthy|safety|jailbreak|injection)\b", 4),
        ],
        "T6": [
            (r"\b(benchmark\w*|user simulator|user simulation|simulated user|user[- ]proxy|sandbox|arena|offline a/b)\b", 5),
            (r"\b(fidelity|simulator.*reliab|evaluation framework|audit.*simulator)\b", 4),
        ],
        "T5": [
            (r"\b(causal|counterfactual|deconfound\w*|confounder|debias\w*|propensity|doubly robust|mnar|incrementality|uplift)\b", 5),
            (r"\b(exposure bias|popularity bias|selection bias|position bias|unbiased|out-of-distribution|ood|fairness)\b", 3),
        ],
        "T4": [
            (r"\b(reinforcement learning|grpo|ppo|dpo|policy optimization|reward model\w*|credit assignment|offline rl|off-policy|actor-critic)\b", 5),
            (r"\b(bandit\w*|exploration|preference optimization|verbalized feedback|self-distill\w*|on-policy|rft)\b", 3),
        ],
        "T2": [
            (r"\b(tool[- ]?use|tool[- ]?integrated|tool[- ]?augmented|tool[- ]?calling|mcp|routing)\b", 5),
            (r"\b(conversational|multi-turn|dialogue|dialog|elicitation|clarif\w*|abstention|proactive|push)\b", 4),
            (r"\b(multi-agent|planning agent|planner|debate|orchestrat\w*|shopping agent)\b", 3),
        ],
        "T1": [
            (r"\b(memory|belief[- ]?state|episodic|lifelong|forgetting|satiation|fatigue)\b", 5),
            (r"\b(multi-interest|user profile|user modeling|user representation|interest drift|evolving interest|long-sequence)\b", 3),
        ],
        "T3": [
            (r"\b(generative recommendation|generative recommender|generative retrieval|semantic id|tokeniz\w*|rq-vae|diffusion|flow matching)\b", 5),
            (r"\b(chain-of-thought|cot|reasoning|in-context learning|llm-based.*recommend|instruction tuning|foundation model)\b", 2),
        ],
    }

    scores = {}
    for topic, pats in rules.items():
        sc = 0
        for pat, w in pats:
            if re.search(pat, t):
                sc += w * 3
            if re.search(pat, a):
                sc += w
        scores[topic] = sc

    order = ["T6", "T7", "T2", "T1", "T4", "T5", "T3"] if is_core_agent else ["T5", "T4", "T6", "T7", "T1", "T3", "T2"]
    best_t = max(order, key=lambda k: scores[k])
    if scores[best_t] == 0:
        return "T2" if is_core_agent else "T3"
    return best_t


def detect_paradigms(title, abstract):
    ta = ((title or "") + " " + (abstract or "")).lower()
    tags = []
    if re.search(r"\b(sequential|next-item|next-poi|next-basket|session-based|lifelong|long-sequence|behavior sequence)\b", ta):
        tags.append("Sequential")
    if re.search(r"\b(conversational|multi-turn|dialogue|dialog|elicitation|clarification|interactive)\b", ta):
        tags.append("Conversational")
    if re.search(r"\b(multimodal|multi-modal|video|image|visual|audio|micro-video)\b", ta):
        tags.append("Multimodal")
    if re.search(r"\b(industrial|production|online a/b|a/b test|deployed|billion|douyin|kuaishou|taobao|youtube|spotify|meta|amazon|meituan|tencent|alibaba|bytedance|xiaohongshu|linkedin|netflix|jd\.com|walmart|target|netease|shopify)\b", ta):
        tags.append("Industrial")
    return tags


def fuzzy_title_key(title):
    # Catches tiny title variations like "Multi-Modal User Agent" vs "Multi-Modal LLM Agent"
    s = re.sub(r"[^a-z0-9 ]", " ", (title or "").lower())
    toks = [w for w in s.split() if w not in ("a", "an", "the", "for", "of", "in", "on", "with", "to", "and", "via", "using", "based", "llm", "user")]
    return " ".join(toks[:7])


def main():
    # ==========================================================
    # TRACK 1: 2026 Peer-Reviewed Official Accepted (6 Venues)
    # ==========================================================
    raw_conf = json.load(open(RAW_CONF_PATH, encoding="utf-8"))
    totals_conf = raw_conf["totals"]
    seen_conf = set()
    conf_title_idx = {}
    conf_fuzzy_idx = {}
    recsys_all_conf = []
    curated_conf = []

    for w in raw_conf["works"]:
        venue = w["venue"]
        title = (w.get("title") or "").strip()
        abstract = (w.get("abstract") or "").strip()
        keywords = w.get("keywords") or ""
        if not title:
            continue
        k = (venue, norm_title(title))
        if k in seen_conf:
            continue
        seen_conf.add(k)

        if not is_genuine_recsys(venue, title, abstract, keywords):
            continue

        insts = []
        for ins in w.get("institutions", []):
            ni = norm_inst(ins)
            if ni and ni not in insts:
                insts.append(ni)

        rec_row = {
            "track": "Track1-Conf2026",
            "venue": venue,
            "title": title,
            "authors": w.get("authors", []),
            "institutions": insts,
            "url": w.get("url", ""),
            "doi": w.get("doi", ""),
            "decision": w.get("decision", ""),
            "abstract": abstract,
            "arxiv_id": "",
        }
        recsys_all_conf.append(rec_row)
        conf_title_idx[norm_title(title)] = rec_row
        fk = fuzzy_title_key(title)
        if len(fk) >= 24:
            conf_fuzzy_idx[fk] = rec_row

        core = is_core_agent_paper(title, abstract)
        ta = title + " " + abstract
        if core:
            scope = "Core-Agent"
        elif (
            ADJ_GEN_RE.search(ta)
            or ADJ_RL_RE.search(ta)
            or ADJ_CAUSAL_RE.search(ta)
            or ADJ_MEM_RE.search(ta)
        ):
            scope = "Adjacent-Rec"
        else:
            continue

        topic = classify_topic(title, abstract, core)
        paradigms = detect_paradigms(title, abstract)
        cur_item = {
            **rec_row,
            "scope": scope,
            "topic": topic,
            "paradigms": paradigms,
        }
        curated_conf.append(cur_item)
        conf_title_idx[norm_title(title)] = cur_item
        if len(fk) >= 24:
            conf_fuzzy_idx[fk] = cur_item

    # ==========================================================
    # TRACK 2: ICLR 2027 Active Submissions (Under Review)
    # ==========================================================
    raw_iclr27 = json.load(open(RAW_ICLR27_PATH, encoding="utf-8"))
    iclr27_total = len(raw_iclr27)
    iclr27_active = [x for x in raw_iclr27 if x.get("status") == "Active"]
    curated_iclr27 = []
    iclr27_title_idx = {}
    iclr27_recsys_count = 0

    for x in iclr27_active:
        title = (x.get("title") or "").strip()
        abstract = (x.get("abstract") or "").strip()
        keywords = x.get("keywords") or ""
        if not is_genuine_recsys("ICLR-2027", title, abstract, keywords):
            continue
        iclr27_recsys_count += 1

        core = is_core_agent_paper(title, abstract)
        ta = title + " " + abstract
        if core:
            scope = "Core-Agent"
        elif (
            ADJ_GEN_RE.search(ta)
            or ADJ_RL_RE.search(ta)
            or ADJ_CAUSAL_RE.search(ta)
            or ADJ_MEM_RE.search(ta)
        ):
            scope = "Adjacent-Rec"
        else:
            continue

        r_avg = 0.0
        if isinstance(x.get("rating_avg"), list) and x["rating_avg"] and x["rating_avg"][0] is not None:
            r_avg = float(x["rating_avg"][0])
        if r_avg < 2.6:
            continue
        c_avg = 0.0
        if isinstance(x.get("confidence_avg"), list) and x["confidence_avg"] and x["confidence_avg"][0] is not None:
            c_avg = float(x["confidence_avg"][0])

        topic = classify_topic(title, abstract, core)
        paradigms = detect_paradigms(title, abstract)
        item = {
            "track": "Track2-ICLR2027",
            "venue": "ICLR-2027 (Under Review)",
            "scope": scope,
            "topic": topic,
            "paradigms": paradigms,
            "title": title,
            "authors": ["Anonymous (Double-Blind Review)"],
            "institutions": [],
            "url": x.get("site") or ("https://openreview.net/forum?id=" + (x.get("id") or "")),
            "openreview_id": x.get("id") or "",
            "doi": "",
            "decision": "Active Submission",
            "rating_avg": round(r_avg, 2),
            "rating_raw": x.get("rating") or "",
            "confidence_avg": round(c_avg, 2),
            "tldr": (x.get("tldr") or "").strip(),
            "abstract": abstract,
            "arxiv_id": "",
        }
        curated_iclr27.append(item)
        iclr27_title_idx[norm_title(title)] = item

    curated_iclr27.sort(key=lambda z: (-z["rating_avg"], z["scope"] != "Core-Agent", z["title"]))

    # ==========================================================
    # Compute Top-30 Institutions from Track 1
    # ==========================================================
    ic_all_conf = Counter()
    ic_agent_conf = Counter()
    ic_adj_conf = Counter()
    for x in recsys_all_conf:
        for ins in set(x["institutions"]):
            ic_all_conf[ins] += 1
    for x in curated_conf:
        for ins in set(x["institutions"]):
            if x["scope"] == "Core-Agent":
                ic_agent_conf[ins] += 1
            else:
                ic_adj_conf[ins] += 1

    top_inst_set = {ins for ins, _ in ic_all_conf.most_common(30)} | {
        "Alibaba Group", "Tencent", "ByteDance", "Kuaishou", "Meituan", "Amazon", "JD.com",
        "Google / DeepMind", "Spotify", "Meta", "Microsoft", "Xiaohongshu", "Huawei",
        "Renmin University of China (RUC)", "Tsinghua University", "USTC",
        "National University of Singapore (NUS)", "University of Hong Kong (HKU)",
        "City University of Hong Kong (CityU)", "Hong Kong Polytechnic University (PolyU)",
        "Zhejiang University (ZJU)", "Shanghai Jiao Tong University (SJTU)",
        "Peking University (PKU)", "Chinese Academy of Sciences (CAS)",
        "University of Amsterdam (UvA)", "Rutgers University", "Princeton University",
        "Stanford University", "UC San Diego (UCSD)", "Fudan University", "KAIST", "UIUC",
    }

    # ==========================================================
    # TRACK 3: arXiv 2026 Preprints & Top-Group Radar (Deduped)
    # ==========================================================
    raw_arxiv = json.load(open(RAW_ARXIV_PATH, encoding="utf-8"))
    arxiv_works = ensure_key_arxiv(raw_arxiv["works"])
    curated_arxiv = []
    dedup_conf_hits = 0
    dedup_iclr27_hits = 0
    seen_arx_titles = set()

    for w in arxiv_works:
        title = (w.get("title") or "").strip()
        abstract = (w.get("abstract") or "").strip()
        aid = w.get("arxiv_id") or ""
        nt = norm_title(title)
        if nt in seen_arx_titles:
            continue
        seen_arx_titles.add(nt)

        # Exact or fuzzy link to Track 1 (Conf-2026)
        fk = fuzzy_title_key(title)
        if nt in conf_title_idx:
            conf_title_idx[nt]["arxiv_id"] = aid
            dedup_conf_hits += 1
            continue
        if len(fk) >= 24 and fk in conf_fuzzy_idx:
            conf_fuzzy_idx[fk]["arxiv_id"] = aid
            dedup_conf_hits += 1
            continue
        # Link to Track 2 (ICLR-2027)
        if nt in iclr27_title_idx:
            iclr27_title_idx[nt]["arxiv_id"] = aid
            dedup_iclr27_hits += 1
            continue

        if not is_genuine_recsys("arXiv-2026", title, abstract):
            continue

        insts = []
        for ins in w.get("institutions", []):
            ni = norm_inst(ins)
            if ni and ni not in insts:
                insts.append(ni)

        authors = w.get("authors", [])
        is_top_group = bool(
            any(ins in top_inst_set for ins in insts)
            or any(a.lower() in TOP_RECSYS_PIS for a in authors)
        )

        core = is_core_agent_paper(title, abstract)
        ta = title + " " + abstract
        if core:
            scope = "Core-Agent"
        elif (
            ADJ_GEN_RE.search(ta)
            or ADJ_RL_RE.search(ta)
            or ADJ_CAUSAL_RE.search(ta)
            or ADJ_MEM_RE.search(ta)
        ):
            scope = "Adjacent-Rec"
        else:
            continue

        topic = classify_topic(title, abstract, core)
        paradigms = detect_paradigms(title, abstract)
        curated_arxiv.append(
            {
                "track": "Track3-arXiv2026",
                "venue": "arXiv-2026",
                "scope": scope,
                "topic": topic,
                "paradigms": paradigms,
                "title": title,
                "authors": authors,
                "institutions": insts,
                "top_group": is_top_group,
                "published": w.get("published", ""),
                "comment": w.get("comment", ""),
                "url": w.get("url", ""),
                "arxiv_id": aid,
                "doi": "",
                "decision": "Preprint",
                "abstract": abstract,
            }
        )

    curated_arxiv.sort(
        key=lambda z: (
            z["scope"] != "Core-Agent",
            not z["top_group"],
            -(int((z["published"] or "0").replace("-", "") or 0)),
        )
    )

    # Track 3 Top-Group Institution counts (for separate arXiv Top-Group table)
    ic_arxiv_agent = Counter()
    for x in curated_arxiv:
        if x["scope"] == "Core-Agent":
            for ins in set(x["institutions"]):
                ic_arxiv_agent[ins] += 1

    # ==========================================================
    # PRINT FINAL AUDITED SUMMARY
    # ==========================================================
    print("================ FINAL TRACK 1: 2026 6-CONF ACCEPTED ================")
    rc = Counter(x["venue"] for x in recsys_all_conf)
    vs = Counter((x["venue"], x["scope"]) for x in curated_conf)
    for v in ["SIGIR-2026", "KDD-2026", "WWW-2026", "RecSys-2026", "ICLR-2026", "NeurIPS-2026"]:
        print("  {:12s} | Raw:{:5d} | RecSys:{:3d} | Core-Agent:{:3d} | Adjacent-Rec:{:3d}".format(
            v, totals_conf[v], rc[v], vs[(v, "Core-Agent")], vs[(v, "Adjacent-Rec")]
        ))
    print("  {:12s} | Raw:{:5d} | RecSys:{:3d} | Core-Agent:{:3d} | Adjacent-Rec:{:3d}".format(
        "TOTAL", sum(totals_conf.values()), len(recsys_all_conf),
        sum(1 for x in curated_conf if x["scope"] == "Core-Agent"),
        sum(1 for x in curated_conf if x["scope"] == "Adjacent-Rec"),
    ))

    print("\n--- Track 1 Topic x Scope ---")
    for t in ["T1", "T2", "T3", "T4", "T5", "T6", "T7"]:
        ca = sum(1 for x in curated_conf if x["topic"] == t and x["scope"] == "Core-Agent")
        ad = sum(1 for x in curated_conf if x["topic"] == t and x["scope"] == "Adjacent-Rec")
        print("  {} | Core-Agent:{:3d} | Adjacent-Rec:{:3d} | Total:{:3d}".format(t, ca, ad, ca + ad))

    print("\n================ FINAL TRACK 2: ICLR 2027 ACTIVE ================")
    i_ca = [x for x in curated_iclr27 if x["scope"] == "Core-Agent"]
    i_ad = [x for x in curated_iclr27 if x["scope"] == "Adjacent-Rec"]
    print("  Active RecSys:{:3d} | Core-Agent:{:2d} (>=3.0:{:2d}, >=2.5:{:2d}) | Adjacent-Rec:{:3d} (>=3.0:{:2d}, >=2.5:{:2d})".format(
        iclr27_recsys_count,
        len(i_ca), sum(1 for x in i_ca if x["rating_avg"] >= 3.0), sum(1 for x in i_ca if x["rating_avg"] >= 2.5),
        len(i_ad), sum(1 for x in i_ad if x["rating_avg"] >= 3.0), sum(1 for x in i_ad if x["rating_avg"] >= 2.5),
    ))
    print("  Track 2 Topic x Scope:")
    for t in ["T1", "T2", "T3", "T4", "T5", "T6", "T7"]:
        ca = sum(1 for x in i_ca if x["topic"] == t)
        ad = sum(1 for x in i_ad if x["topic"] == t)
        print("    {} | Core-Agent:{:2d} | Adjacent-Rec:{:2d}".format(t, ca, ad))

    print("\n================ FINAL TRACK 3: arXiv 2026 PREPRINTS ================")
    a_ca = [x for x in curated_arxiv if x["scope"] == "Core-Agent"]
    a_ad = [x for x in curated_arxiv if x["scope"] == "Adjacent-Rec"]
    print("  Dedup->Conf2026:{:3d} | Dedup->ICLR27:{:2d} | Net Core-Agent:{:3d} (TopGroup:{:2d}) | Net Adjacent-Rec:{:3d} (TopGroup:{:3d})".format(
        dedup_conf_hits, dedup_iclr27_hits,
        len(a_ca), sum(1 for x in a_ca if x["top_group"]),
        len(a_ad), sum(1 for x in a_ad if x["top_group"]),
    ))
    print("  Track 3 Core-Agent by Topic:")
    for t in ["T1", "T2", "T3", "T4", "T5", "T6", "T7"]:
        ca = sum(1 for x in a_ca if x["topic"] == t)
        tg = sum(1 for x in a_ca if x["topic"] == t and x["top_group"])
        print("    {} | Core-Agent:{:2d} (TopGroup:{:2d})".format(t, ca, tg))

    print("\n--- Top 25 Institutions (Track 1: 2026 6-Conf Accepted + arXiv Core-Agent) ---")
    for ins, cnt in ic_all_conf.most_common(25):
        print("  {:40s} | Conf-RecSys:{:3d} | Conf-Agent:{:2d} | Conf-Adj:{:2d} | arXiv-Agent:{:2d}".format(
            ins, cnt, ic_agent_conf[ins], ic_adj_conf[ins], ic_arxiv_agent[ins]
        ))

    out = {
        "meta": {
            "generated_at": "2026-12-19",
            "conf_totals": totals_conf,
            "conf_recsys_counts": dict(rc),
            "iclr27_total": iclr27_total,
            "iclr27_active": len(iclr27_active),
            "iclr27_recsys_active": iclr27_recsys_count,
            "arxiv_raw": len(arxiv_works),
            "arxiv_dedup_conf2026": dedup_conf_hits,
            "arxiv_dedup_iclr2027": dedup_iclr27_hits,
        },
        "track1_conf2026": curated_conf,
        "track2_iclr2027": curated_iclr27,
        "track3_arxiv2026": curated_arxiv,
        "inst_stats_conf2026": [
            {
                "institution": ins,
                "conf_all_recsys": cnt,
                "conf_core_agent": ic_agent_conf[ins],
                "conf_adjacent_rec": ic_adj_conf[ins],
                "arxiv_core_agent": ic_arxiv_agent[ins],
            }
            for ins, cnt in ic_all_conf.most_common(60)
        ],
    }
    with open(os.path.join(BASE_DIR, "curated_final.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("\nSaved curated_final.json")


if __name__ == "__main__":
    main()
