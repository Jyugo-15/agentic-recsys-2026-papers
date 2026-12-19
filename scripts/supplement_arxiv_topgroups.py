import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

BASE_DIR = "./cache"
ARXIV_PATH = os.path.join(BASE_DIR, "raw_arxiv_2026.json")


def get_text(url, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "mailto:agent-rec-survey@example.com"}
            )
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", errors="ignore")
        except Exception as e:
            if attempt == retries - 1:
                print("  FAILED:", url[:80], e)
                return ""
            time.sleep(2.0 * (attempt + 1))
    return ""


def fetch_arxiv(query, max_results=120):
    items = []
    ns = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    url = (
        "https://export.arxiv.org/api/query?search_query="
        + urllib.parse.quote(query)
        + "&start=0&max_results="
        + str(max_results)
        + "&sortBy=submittedDate&sortOrder=descending"
    )
    xml_txt = get_text(url)
    if not xml_txt:
        return items
    root = ET.fromstring(xml_txt)
    for e in root.findall("atom:entry", ns):
        pub = (e.findtext("atom:published", "", ns) or "")[:10]
        upd = (e.findtext("atom:updated", "", ns) or "")[:10]
        if pub < "2026-01-01":
            continue
        aid_url = (e.findtext("atom:id", "", ns) or "").strip()
        m = re.search(r"(\d{4}\.\d{4,5})(?:v\d+)?$", aid_url)
        arxiv_id = m.group(1) if m else aid_url
        title = re.sub(r"\s+", " ", (e.findtext("atom:title", "", ns) or "")).strip()
        abstract = re.sub(r"\s+", " ", (e.findtext("atom:summary", "", ns) or "")).strip()
        authors = [
            (a.findtext("atom:name", "", ns) or "").strip()
            for a in e.findall("atom:author", ns)
            if (a.findtext("atom:name", "", ns) or "").strip()
        ]
        comment = re.sub(r"\s+", " ", (e.findtext("arxiv:comment", "", ns) or "")).strip()
        cats = [c.attrib.get("term", "") for c in e.findall("atom:category", ns)]
        items.append(
            {
                "venue": "arXiv-2026",
                "source": "arXivAPI",
                "arxiv_id": arxiv_id,
                "url": "https://arxiv.org/abs/" + arxiv_id if m else aid_url,
                "doi": "",
                "published": pub,
                "updated": upd,
                "title": title,
                "abstract": abstract,
                "authors": authors,
                "institutions": [],
                "comment": comment,
                "categories": cats,
                "decision": "Preprint",
            }
        )
    return items


def enrich_insts(arxiv_ids):
    inst_map = {}
    ids = [x for x in arxiv_ids if re.match(r"^\d{4}\.\d{4,5}$", x)]
    for i in range(0, len(ids), 45):
        chunk = ids[i : i + 45]
        dois = "|".join("10.48550/arXiv." + x for x in chunk)
        url = "https://api.openalex.org/works?filter=doi:" + urllib.parse.quote(dois) + "&per-page=50"
        txt = get_text(url)
        if not txt:
            continue
        try:
            d = json.loads(txt)
        except Exception:
            continue
        for w in d.get("results", []):
            doi = (w.get("doi") or "").lower()
            m = re.search(r"arxiv\.(\d{4}\.\d{4,5})", doi)
            if not m:
                continue
            aid = m.group(1)
            insts = []
            for au in w.get("authorships", []):
                for ins in au.get("institutions", []):
                    nm = ins.get("display_name")
                    if nm and nm not in insts:
                        insts.append(nm)
            if insts:
                inst_map[aid] = insts
        time.sleep(0.25)
    return inst_map


def main():
    d = json.load(open(ARXIV_PATH, encoding="utf-8"))
    by_id = {w["arxiv_id"]: w for w in d["works"]}
    before = len(by_id)

    extra_queries = [
        # Proactive / clarification / abstention / interactive shopping / agentic search-rec
        '(all:"clarification" OR all:"abstention" OR all:"ask to" OR all:"when to ask" OR all:"proactive" OR all:"hidden preference") AND (all:"recommender" OR all:"recommendation" OR all:"shopping agent") AND (cat:cs.IR OR cat:cs.CL OR cat:cs.AI OR cat:cs.LG)',
        # Top RecSys PI sweep Batch 1 (RUC, USTC, Rutgers, HKU, CityU, UvA)
        '(au:"Wayne Xin Zhao" OR au:"Xiangnan He" OR au:"Fuli Feng" OR au:"Yongfeng Zhang" OR au:"Chao Huang" OR au:"Xiangyu Zhao" OR au:"Maarten de Rijke") AND (all:"recommend" OR all:"recommender")',
        # Top RecSys PI sweep Batch 2 (UCSD, NUS, PolyU, Tsinghua, Kuaishou, Alibaba/Tencent/Princeton)
        '(au:"Julian McAuley" OR au:"Tat-Seng Chua" OR au:"Wenjie Li" OR au:"Wenqi Fan" OR au:"Chen Gao" OR au:"Guorui Zhou" OR au:"Kun Gai" OR au:"Karthik Narasimhan") AND (all:"recommend" OR all:"recommender")',
        # Also catch explicit benchmark / memory / survey / reasoning RecSys preprints
        '(ti:"benchmark" OR ti:"memory" OR ti:"survey" OR ti:"reasoning" OR ti:"world model") AND (ti:"recommendation" OR ti:"recommender" OR ti:"recsys") AND (cat:cs.IR OR cat:cs.AI OR cat:cs.CL OR cat:cs.LG)',
    ]

    new_ids = []
    for idx, q in enumerate(extra_queries):
        print("Extra arXiv query {}/{}...".format(idx + 1, len(extra_queries)))
        rows = fetch_arxiv(q, max_results=120)
        added = 0
        for r in rows:
            if r["arxiv_id"] not in by_id:
                by_id[r["arxiv_id"]] = r
                new_ids.append(r["arxiv_id"])
                added += 1
        print("  got {} rows, {} new".format(len(rows), added))
        time.sleep(3.2)

    if new_ids:
        print("Enriching institutions for {} new arXiv papers...".format(len(new_ids)))
        imap = enrich_insts(new_ids)
        for aid, ins in imap.items():
            by_id[aid]["institutions"] = ins

    all_rows = sorted(by_id.values(), key=lambda x: x.get("published", ""), reverse=True)
    with open(ARXIV_PATH, "w", encoding="utf-8") as f:
        json.dump({"count": len(all_rows), "works": all_rows}, f, ensure_ascii=False)
    print("DONE! arXiv 2026 grew from {} -> {} (+{})".format(before, len(all_rows), len(all_rows) - before))


if __name__ == "__main__":
    main()
