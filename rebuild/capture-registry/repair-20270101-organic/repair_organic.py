"""Repair (2027-01-01; operator 18:38 EST, "lets tie up those loose ends"): organic_results of the 2027-01-01 bare AIO captures
dropped the ranked results that the page prints without a URL line (Medium, Reddit, Facebook, YouTube, Quora: a 'Site · author'
line, a meta line such as '1 year ago' or '20+ comments · 6 years ago', a title, a snippet), and in several entries ran that
site label into the preceding result's snippet. This pass reads each entry's transcript_raw (the paste, unchanged), inserts each
such result at its place in the page's order with url null, strips a run-on label from the snippet before it, and renumbers.
Nothing else in the entry changes. Each inserted string is asserted to occur in transcript_raw.
    python3 rebuild/capture-registry/repair-20270101-organic/repair_organic.py [--apply]"""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]; REG = ROOT / "data/EA-WG-CAPTURES-01.json"
META = re.compile(r"(ago|comments?|views?|reactions?|answers?|followers?|votes?)\b", re.I)
DUR = re.compile(r"^\d{1,2}:\d{2}(:\d{2})?$")
STOP = ("People also ask", "People also search for", "More search results", "More results from", "Dark theme")
def blocks(raw):
    i = raw.find("Ask anything"); L = raw[i:].split("\n") if i >= 0 else []
    out = []
    for j, ln in enumerate(L):
        s = ln.strip()
        m = re.match(r"^(\S[^·]{0,80}?) · (\S.{0,80})$", s)
        if not m or j + 2 >= len(L): continue
        if L[j + 1].strip().startswith("https://"): continue
        meta = L[j + 1].strip()
        if not META.search(meta) or len(meta) > 60: continue
        k = j + 2
        while k < len(L) and (DUR.match(L[k].strip()) or not L[k].strip()): k += 1
        title = L[k].strip(); sn = []
        k += 1
        while k < len(L) and L[k].strip() and not L[k].strip().startswith(STOP) and not (k + 1 < len(L) and L[k + 1].strip().startswith("https://")) \
                and not re.match(r"^(\S[^·]{0,80}?) · (\S.{0,80})$", L[k].strip()) \
                and not (k + 2 < len(L) and L[k + 2].strip() == "·") and L[k].strip() != "·":
            if not DUR.match(L[k].strip()): sn.append(L[k].strip())
            k += 1
        out.append({"site": s, "meta": meta, "title": title, "snip": " ".join(sn) or None})
    return out
def run(apply):
    d = json.loads(REG.read_text(encoding="utf-8")); changed = []
    for e in d["entries"]:
        if not e["slug"].endswith("-bare-aio-20270101"): continue
        raw = e.get("transcript_raw") or ""; org = e.get("organic_results") or []
        new = [b for b in blocks(raw) if not any(b["title"] == o.get("title") for o in org)]
        if not new: continue
        pos = lambda t: raw.find(t) if t else -1
        for b in new:
            for o in org:
                sn = o.get("snip") or ""
                if sn.endswith(" " + b["site"]): o["snip"] = sn[: -len(b["site"]) - 1].rstrip()
            assert b["title"] in raw and b["site"] in raw
            org.append({"site": b["site"], "url": None, "title": b["title"], "snip": b["snip"], "rel": "external",
                        "note": f"ranked result printed without a URL line ('{b['meta']}'); added 2027-01-01 from transcript_raw by repair_organic.py"})
        org.sort(key=lambda o: pos(o.get("title") or "") if pos(o.get("title") or "") >= 0 else 10**9)
        for n, o in enumerate(org, 1): o["n"] = n
        e["organic_results"] = org; changed.append((e["slug"], [b["site"] + " — " + b["title"][:50] for b in new]))
    for c in changed: print(c)
    if apply: REG.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(changed), "entries", "written" if apply else "(dry run)")
run("--apply" in sys.argv)
