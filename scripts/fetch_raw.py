import json
import os
import time
import urllib.request

OUT_DIR = "./cache"
os.makedirs(OUT_DIR, exist_ok=True)


def get_json(url, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "mailto:agent-rec-survey@example.com"}
            )
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            if attempt == retries - 1:
                raise
            print(f"  retry {attempt+1} for {url[:80]} ({e})")
            time.sleep(1.5 * (attempt + 1))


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


def fetch_openalex_venue(vname, sid):
    items = []
    page = 1
    total_meta = 0
    while True:
        url = (
            "https://api.openalex.org/works?"
            f"filter=primary_location.source.id:{sid},publication_year:2026"
            f"&per-page=200&page={page}"
        )
        d = get_json(url)
        total_meta = (d.get("meta") or {}).get("count", 0)
        results = d.get("results", [])
        if not results:
            break
        for w in results:
            title = (w.get("title") or "").strip()
            abstract = reconstruct_abstract(w.get("abstract_inverted_index"))
            authors = []
            insts = []
            for au in w.get("authorships", []):
                aname = (au.get("author") or {}).get("display_name")
                if aname:
                    authors.append(aname)
                for inst in au.get("institutions", []):
                    iname = inst.get("display_name")
                    if iname and iname not in insts:
                        insts.append(iname)
            items.append(
                {
                    "venue": vname,
                    "source": "OpenAlex",
                    "url": w.get("doi") or w.get("id") or "",
                    "doi": w.get("doi") or "",
                    "title": title,
                    "abstract": abstract,
                    "authors": authors,
                    "institutions": insts,
                    "decision": w.get("type") or "proceedings-article",
                }
            )
        if len(items) >= total_meta or len(results) < 200:
            break
        page += 1
        time.sleep(0.15)
    n_abs = sum(1 for x in items if x["abstract"])
    print(f"[OpenAlex] {vname}: {len(items)}/{total_meta} fetched (with abstract: {n_abs})")
    return items, total_meta


def fetch_virtual_venue(vname, url):
    d = get_json(url)
    res = d.get("results", d) if isinstance(d, dict) else d
    total = len(res)
    items = []
    for row in res:
        title = (row.get("name") or "").strip()
        abstract = (row.get("abstract") or "").strip()
        authors = []
        insts = []
        for au in row.get("authors", []):
            if isinstance(au, dict):
                fn = (au.get("fullname") or "").strip()
                if fn:
                    authors.append(fn)
                inst = (au.get("institution") or "").strip()
                if inst and inst not in insts:
                    insts.append(inst)
            elif isinstance(au, str):
                authors.append(au)
        paper_url = row.get("paper_url") or row.get("virtualsite_url") or ""
        if paper_url and paper_url.startswith("/"):
            host = "https://neurips.cc" if "NeurIPS" in vname else "https://iclr.cc"
            paper_url = host + paper_url
        items.append(
            {
                "venue": vname,
                "source": "OfficialVirtual",
                "url": paper_url,
                "doi": "",
                "title": title,
                "abstract": abstract,
                "authors": authors,
                "institutions": insts,
                "decision": row.get("decision") or "",
                "keywords": row.get("keywords") or [],
            }
        )
    n_abs = sum(1 for x in items if x["abstract"])
    print(f"[Virtual]  {vname}: {len(items)}/{total} fetched (with abstract: {n_abs})")
    return items, total


def main():
    meta_totals = {}
    all_records = []

    for vname, sid in [
        ("SIGIR-2026", "S4363608773"),
        ("KDD-2026", "S4363608767"),
        ("WWW-2026", "S7407088480"),
        ("RecSys-2026", "S7407086088"),
    ]:
        items, tot = fetch_openalex_venue(vname, sid)
        meta_totals[vname] = tot
        all_records.extend(items)

    for vname, url in [
        ("ICLR-2026", "https://iclr.cc/static/virtual/data/iclr-2026-orals-posters.json"),
        ("NeurIPS-2026", "https://neurips.cc/static/virtual/data/neurips-2026-orals-posters.json"),
    ]:
        items, tot = fetch_virtual_venue(vname, url)
        meta_totals[vname] = tot
        all_records.extend(items)

    with open(os.path.join(OUT_DIR, "raw_2026_all6.json"), "w", encoding="utf-8") as f:
        json.dump({"totals": meta_totals, "works": all_records}, f, ensure_ascii=False)
    print(f"DONE! Grand total works saved: {len(all_records)} | totals={meta_totals}")


if __name__ == "__main__":
    main()
