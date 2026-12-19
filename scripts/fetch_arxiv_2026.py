import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

OUT_DIR = "./cache"
OUT_PATH = os.path.join(OUT_DIR, "raw_arxiv_2026.json")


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
                print("  FAILED:", url[:90], e)
                return ""
            time.sleep(2.0 * (attempt + 1))
    return ""


def fetch_arxiv_query(query, max_results=200):
    items = []
    start = 0
    step = 100
    ns = {
        "atom": "http://www.w3.org/2005/Atom",
        "arxiv": "http://arxiv.org/schemas/atom",
    }
    while start < max_results:
        url = (
            "https://export.arxiv.org/api/query?search_query="
            + urllib.parse.quote(query)
            + "&start="
            + str(start)
            + "&max_results="
            + str(min(step, max_results - start))
            + "&sortBy=submittedDate&sortOrder=descending"
        )
        xml_txt = get_text(url)
        if not xml_txt:
            break
        try:
            root = ET.fromstring(xml_txt)
        except Exception as e:
            print("  XML parse err:", e)
            break
        entries = root.findall("atom:entry", ns)
        if not entries:
            break
        reached_old = False
        for e in entries:
            pub = (e.findtext("atom:published", "", ns) or "")[:10]
            upd = (e.findtext("atom:updated", "", ns) or "")[:10]
            if pub < "2026-01-01":
                reached_old = True
                continue
            aid_url = (e.findtext("atom:id", "", ns) or "").strip()
            m = re.search(r"(\d{4}\.\d{4,5})(?:v\d+)?$", aid_url)
            arxiv_id = m.group(1) if m else aid_url
            title = re.sub(r"\s+", " ", (e.findtext("atom:title", "", ns) or "")).strip()
            abstract = re.sub(r"\s+", " ", (e.findtext("atom:summary", "", ns) or "")).strip()
            authors = []
            for a in e.findall("atom:author", ns):
                nm = (a.findtext("atom:name", "", ns) or "").strip()
                if nm:
                    authors.append(nm)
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
        if reached_old or len(entries) < step:
            break
        start += step
        time.sleep(3.2)  # arXiv API polite rate limit (1 req / 3s)
    return items


def reconstruct_abstract(inv):
    if not inv:
        return ""
    pos_map = {}
    for word, positions in inv.items():
        for p in positions:
            pos_map[p] = word
    if not pos_map:
        return ""
    return " ".join(pos_map[i] for i in sorted(pos_map.keys()))


def fetch_openalex_arxiv_institutions(arxiv_ids):
    """Batch-enrich institutions for arXiv papers using OpenAlex DOI filter (50 per call)."""
    inst_map = {}
    ids = [x for x in arxiv_ids if re.match(r"^\d{4}\.\d{4,5}$", x)]
    batch_size = 45
    for i in range(0, len(ids), batch_size):
        chunk = ids[i : i + batch_size]
        dois = "|".join("10.48550/arXiv." + x for x in chunk)
        url = (
            "https://api.openalex.org/works?filter=doi:"
            + urllib.parse.quote(dois)
            + "&per-page=50"
        )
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
    queries = [
        # Core Agentic RecSys on arXiv 2026
        '(all:"agentic recommend" OR all:"agentic recommender" OR all:"recommender agent" OR all:"recommendation agent") AND (cat:cs.IR OR cat:cs.AI OR cat:cs.CL OR cat:cs.LG OR cat:cs.MA)',
        '(all:"multi-agent" OR all:"shopping agent" OR all:"personal agent" OR all:"agentic web") AND (all:"recommender" OR all:"recommendation") AND (cat:cs.IR OR cat:cs.AI OR cat:cs.CL OR cat:cs.LG OR cat:cs.MA)',
        '(all:"user simulator" OR all:"user simulation" OR all:"simulated user") AND (all:"recommender" OR all:"recommendation") AND (cat:cs.IR OR cat:cs.AI OR cat:cs.CL OR cat:cs.LG)',
        '(all:"self-evolving" OR all:"tool-integrated" OR all:"tool use" OR all:"memory") AND (all:"recommender system" OR all:"sequential recommendation" OR all:"conversational recommendation") AND (cat:cs.IR OR cat:cs.AI OR cat:cs.CL OR cat:cs.LG)',
        # Adjacent: Generative / Semantic ID / RL / Causal Sequential Rec on arXiv 2026 (focus on recent high-signal)
        '(ti:"generative recommendation" OR ti:"generative recommender" OR ti:"semantic id" OR ti:"onerec") AND (cat:cs.IR OR cat:cs.LG OR cat:cs.CL OR cat:cs.AI)',
        '(ti:"reinforcement learning" OR ti:"GRPO" OR ti:"preference optimization" OR ti:"reward") AND (ti:"recommendation" OR ti:"recommender") AND (cat:cs.IR OR cat:cs.LG OR cat:cs.AI)',
        '(ti:"causal" OR ti:"counterfactual" OR ti:"debias" OR ti:"deconfound" OR ti:"unbiased") AND (ti:"recommendation" OR ti:"recommender") AND (cat:cs.IR OR cat:cs.LG OR cat:cs.AI)',
        '(ti:"conversational recommendation" OR ti:"conversational recommender" OR ti:"preference elicitation" OR ti:"proactive recommendation") AND (cat:cs.IR OR cat:cs.CL OR cat:cs.AI)',
    ]

    by_id = {}
    for idx, q in enumerate(queries):
        print("Running arXiv query {}/{}...".format(idx + 1, len(queries)))
        rows = fetch_arxiv_query(q, max_results=200)
        print("  got {} 2026 records".format(len(rows)))
        for r in rows:
            by_id[r["arxiv_id"]] = r
        time.sleep(3.2)

    all_rows = list(by_id.values())
    print("Total unique 2026 arXiv papers fetched:", len(all_rows))

    # Batch-enrich institutions from OpenAlex via arXiv DOI (very few requests!)
    print("Enriching arXiv institutions via OpenAlex DOI batch...")
    inst_map = fetch_openalex_arxiv_institutions(list(by_id.keys()))
    enriched = 0
    for r in all_rows:
        ins = inst_map.get(r["arxiv_id"])
        if ins:
            r["institutions"] = ins
            enriched += 1
    print("Enriched institutions for {}/{} arXiv papers".format(enriched, len(all_rows)))

    all_rows.sort(key=lambda x: x.get("published", ""), reverse=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump({"count": len(all_rows), "works": all_rows}, f, ensure_ascii=False)
    print("Saved", OUT_PATH)


if __name__ == "__main__":
    main()
