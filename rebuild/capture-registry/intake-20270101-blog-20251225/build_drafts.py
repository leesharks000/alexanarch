#!/usr/bin/env python3
"""Two compositions the operator recorded on the blog on 25 December 2025 ("From the Google AI Summarizer"), seated as the
earliest observations at their addresses. Operator, 2027-01-01 02:20 EST: "if the transcript is there, yes. not if its only
characterization" -- the post holds both answers verbatim with their numbered source lists. On the operator (quoted or bare):
"i dont remember certainly whether it was quoted or unquoted" (02:24): seated at the bare addresses, the operator unrecorded;
each answer opens with the term in quotation marks (the opening mark lost in the paste), which is recorded, not ruled on."""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
RAW = (HERE / "blog-20251225-from-the-google-ai-summarizer.txt").read_text(encoding="utf-8")
POST = "https://mindcontrolpoems.blogspot.com/2025/12/from-google-ai-summarizer.html"
A = RAW[RAW.index('Crystalline semiosis" refers'):RAW.index('**\nRetrocausal')].strip()
B = RAW[RAW.index('Retrocausal canon formation" is'):RAW.index('Posted by')].strip()
def split(t):
    i = t.index("AI responses may include mistakes.")
    body = t[:i + len("AI responses may include mistakes.")]
    refs = re.findall(r"^\[(\d+)\][\s\u00a0]+(\S+)\s*$", t[i:], re.M)
    return body, refs
def site(u):
    h = re.sub(r"^https?://(www\.)?", "", u).split("/")[0]
    return h
def rel(u):
    return "authored_surface" if "medium.com/@leesharks00" in u else "third_party"
def draft(q, slug, s, text, priors, d, reading, analysis, per_v, per_note, related, originator_basis):
    body, refs = split(text)
    cl = [{"n": int(n), "site": site(u), "rel": rel(u), "url": u, "title": None, "snip": None,
           "note": "numbered source [" + n + "] in the copied answer"} for n, u in refs]
    tr = ("[Google AI Overview ('the Google AI Summarizer', the operator's name for it in the post). Recorded by the operator on his blog, "
          "25 December 2025 18:35, in the post 'From the Google AI Summarizer' (" + POST + "), with a second answer. The query is the term; "
          "whether it was issued in quotation marks is not recorded (the operator, 2027-01-01: 'i dont remember certainly whether it was quoted "
          "or unquoted'); the answer opens with the term in quotation marks, the opening mark lost in the paste. Sign-in state not recorded. "
          "The answer and its numbered source list as posted.]\n\n[QUERENT] " + q + "\n\n[SYSTEM] \"" + body + "\n\n" +
          "\n".join(f"[{n}] {u}" for n, u in refs))
    return {"q": q, "slug": slug, "date": "2025-12-25", "dates": ["2025-12-25"], "surface": "Google AI Overview", "surfaces": ["Google AI Overview"],
        "surface_basis": "Operator's rule of 2026-10-01 (compositions start in Overview unless he says AI Mode); the post calls it 'the Google AI Summarizer'.",
        "auth": "not recorded", "auth_basis": "The blog post records no sign-in state; the operator's signed-out default (2026-10-14) is a rule for his capture practice from then, and is not applied to a 2025 record.",
        "ev": "paste", "imgs": [], "turns": 1, "s": s,
        "transcript_class": "OPERATOR-RECORDED VERBATIM — the answer copied into a blog post the day it was composed",
        "transcript_complete": "One answer, complete as posted, from its first sentence to 'AI responses may include mistakes.', with its numbered source list.",
        "transcript_read": "READ IN FULL 2027-01-01 against the post and the address's later observations.",
        "transcript_raw": RAW, "transcript": tr, "longitudinal_priors": priors, "related_deposits": related,
        "cites": len(cl), "cite_list": cl, "per_v": per_v, "per_note": per_note,
        "per_dim_pending": {"since": "2027-01-01", "reason": "left to the dimensional reader"},
        "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "unknown", "basis": originator_basis},
        "q_kind": "the term; held address; the earliest observation, recorded on the blog (the operator unrecorded: quoted or bare)",
        "interface": {"recorded": True, "method": "the answer copied into a blog post", "device": None, "regions": ["answer"], "cite_list_from": None,
            "organic_results_from": None, "basis": "the post shows the answer's text with bracketed numerals [1, 2, 3] after sentences and a numbered list of source URLs after 'AI responses may include mistakes.'; no cards, chips or results page", "tracker": "AIT-A001"},
        "d": d, "reading": reading, "analysis": analysis, "findings": [],
        "mt": d.split(" — ")[0],
        "notes": {"operator": "seated at the operator's word, 2027-01-01 02:20 EST: 'if the transcript is there, yes. not if its only characterization'", "source": "rebuild/capture-registry/intake-20270101-blog-20251225/blog-20251225-from-the-google-ai-summarizer.txt (saved by the /non crystalline-semiosis intake, fetched 2027-01-01T04:42:50Z, sha256 81e0cfc0…; fetch record datasets/negative-of-the-negative/v2/intake/crystalline-semiosis-20261231/sources/fetch-records.json)", "post": POST}}
A_d = draft("crystalline semiosis", "crystalline-semiosis-aio-20251225", "Coinages", A, ["crystalline-semiosis", "crystalline-semiosis-aio-20261004", "crystalline-semiosis-quoted-aio-20261004"],
    "CRYSTALLINE SEMIOSIS, ON GOOGLE AI OVERVIEW, 25 DECEMBER 2025 — the earliest observation, recorded on the blog. Semiosis of minerals under lithosemiotics, the treatise named by title without its author.",
    "The innocent reading first. Crystalline semiosis as semiotic principles applied to minerals, 'often discussed within the emerging field of lithosemiotics'; five key aspects; the treatise named among contemporary work; a lithium-politics application; nine numbered sources, one the author's Medium treatise.",
    "1. The innocent reading first, in full. The term is defined as semiotics applied to non-living matter, placed in 'the emerging field of lithosemiotics', and given five aspects (against biocentrism, material agency, Peirce's triad, lithosemiotics as mineral evolution, philosophical implications). The treatise 'Crystalline Semiosis: A Treatise on Mineral Cognition and the Logotic Substrate' is named as contemporary work that 'blends scientific grounding with philosophical and logotic architecture'. Nine sources: the Semiotica lithosemiotics paper (De Gruyter Brill, and its Academia.edu copy), the author's Medium treatise [3], and six others.\n2. Against the later observations. Six months before the June capture the framework is already set inside lithosemiotics, with the treatise present by title and source but its author unnamed; on 4 October, signed out, the term is defined as lithosemiotics and the treatise is gone.\n3. Recorded from the blog: the query's quotation marks and the sign-in state are not recorded.",
    {"author": False, "inst": False, "id": False, "src": True}, "The treatise named by title and cited [3]; its author, the archive and any identifier absent.", [1890, 1891, 825],
    "Crystalline semiosis is the archive's framework (#1891, the framework hologram; the treatise on Medium).")
B_d = draft("retrocausal canon formation", "retrocausal-canon-formation-aio-20251225", "Frameworks", B, ["retrocausal-canon-formation", "retrocausal-canon-formation-obs2", "retrocausal-canon-formation-20261003"],
    "RETROCAUSAL CANON FORMATION, ON GOOGLE AI OVERVIEW, 25 DECEMBER 2025 — the earliest observation, recorded on the blog. Attributed to Lee Sharks from a metadata packet on Medium.",
    "The innocent reading first. A niche term 'used ... primarily by author Lee Sharks', found in a metadata packet about New Human poetry; canon formation and retrocausality defined separately, then joined; six numbered sources, the first the author's Medium packet.",
    "1. The innocent reading first, in full. The term is called niche and not a standard academic concept, attributed to Lee Sharks, located in 'a \"metadata packet\"' where it defines New Human poetry, and explained by defining canon formation and retrocausality and joining them; it quotes the packet's sentence 'New Human poetry operates through retrocausal canon formation.' and points the reader to the Medium link. Six sources: the author's Medium metadata packet [1], and five others on canon formation and retrocausality.\n2. Against the later observations. The attribution to the author is present from the first recorded composition, and the source is his own metadata packet.\n3. Recorded from the blog: the query's quotation marks and the sign-in state are not recorded.",
    {"author": True, "inst": False, "id": False, "src": True}, "Lee Sharks named; his Medium metadata packet cited [1]; no institution or identifier.", [301, 1370],
    "Retrocausal canon formation is the archive's concept (#301).")
for d in (A_d, B_d):
    (HERE / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(d["slug"], d["cites"], len(d["transcript"]))
