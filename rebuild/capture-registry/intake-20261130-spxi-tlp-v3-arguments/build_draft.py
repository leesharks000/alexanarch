"""Draft: one ChatGPT answer pasted by the operator 2026-11-30 19:57 EST as an attachment: the record page's Ask ChatGPT query for #1818
(SPXI-TLP v3.0), as linked. Hand-read in full; every quoted span asserted in its transcript; every figure it gives checked in the seated text
of #1818 and asserted here. Carries per_reading, scored at intake against the record's atom set. Seat with:
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261130-spxi-tlp-v3-arguments/spxi-tlp-v3-1818-arguments-ask-chatgpt-20261130.json --seat"""
import json, pathlib, re, html
from urllib.parse import urlparse, parse_qs
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
S = re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[1818]['hex']}-text.md").read_text(encoding="utf-8"))
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
SLUG = "spxi-tlp-v3-1818-arguments-ask-chatgpt-20261130"
t = (ROOT / "s/records/1818/index.html").read_text(encoding="utf-8")
Q = parse_qs(urlparse(html.unescape(re.search(r'href="(https://chatgpt\.com/[^"]*)"', t).group(1))).query)["q"][0]
assert Q.startswith("What are the arguments in “Inscriptions That Survive the Tokenizer"), Q
assert SLUG not in CAPS and not any((e.get("q") or "") == Q for e in CAPS.values())
cl = lambda s: re.sub(r"\n{3,}", "\n\n", s).strip()
raw = (H / "spxi-tlp-v3-1818.txt").read_text(encoding="utf-8")
a = raw.index("The argument of Inscriptions That Survive the Tokenizer: SPXI-TLP v3.0"); b = raw.index("ChatGPT is AI and can make mistakes.")
assert raw[:a].strip() == "Log in"
A = cl(raw[a:b])
HDR = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default of 2026-10-14; the paste shows the unauthenticated interface, 'Log in'). Received 2026-11-30 19:57 EST as an attachment, "
       "with a screengrab of the Mind Control Poems Blogger stats. The prompt is the record page's Ask ChatGPT query as linked, read from the record page. One round. Source chips kept as pasted; "
       "tables and two formulas flattened by the paste kept as they came; the interface furniture cut.]")
T = HDR + "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A

# the figures it gives, checked in the seated text of #1818
for s in ("Assume ingestion. Make extraction carry provenance", "0.00045 (budget 0.03)", "| substituted / refused by the budget | 18 / 5 |", "keyed after inscription | 55 (z = 5.04",
          "z after markup strip / lowercase / half the sentences dropped / paragraphs shuffled / first quarter only / trafilatura extract | 5.04 / 5.04 / 2.90 / 5.27 / 2.64 / 3.22",
          "−0.39", "1.46", "2.13", "−1.13", "Pythia-160m", "structural by default; watermark where the threat model warrants", "ashige horse at the trap-street boundary",
          "ゴールドシップ", "semantic liquidation, provenance erasure, bearing cost", "Regime 2", "2019/790", "2,183", "130,000", "99.73%", "19.1%", "Non-Claims", "1 − PER"):
    assert s in S, s
assert "Feb 22, 2026 – May 24, 2026" in S
SP = ["Lee Sharks, Alexanarch deposit #1818, AXN:0DA9",
      "Assume ingestion. Make extraction carry provenance.",
      "This is more than a proposal for textual watermarking. It is an argument about the political economy of AI training, the technical survival of authorship information, and the possibility of making attribution persist through the transformation of published writing into model parameters.",
      "The empirical anchor is Mind Control Poems, Sharks's Blogspot archive, which the paper describes as having approximately 130,000 views over 90 days and 2,183 unique posts.",
      "But the paper is careful about what this establishes: it is a one-document, one-small-model pilot.",
      "Structural by default; watermark where the threat model warrants.",
      "The document identifies CC BY 4.0 as its license",
      "The document expressly describes its own closing value, however, as a performative seal rather than a demonstrated mathematical result.",
      "Can independent researchers reproduce the reported parametric results?",
      "if machine learning turns writing into parameters, authorship must develop ways of becoming legible in parameters too.",
      "Primary text: Lee Sharks, Inscriptions That Survive the Tokenizer: SPXI-TLP v3.0, Alexanarch deposit #1818 ."]
for s in SP: assert s in T, s
d = {
 "s": "Machine Reception", "related_deposits": [1818, 127],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                "basis": "Inscriptions That Survive the Tokenizer: SPXI-TLP v3.0, #1818, AXN:0DA9, Lee Sharks, deposited 2026-11-30 (supersedes #127). Recorded 2026-11-30."},
 "q_kind": "the record page's Ask ChatGPT query for #1818, as linked; NEW address. The first capture of this record.",
 "transcript_complete": "One answer complete as supplied, from its title through thirteen numbered sections and a final interpretation to the line naming its primary text. Tables and two formulas flattened by the paste kept as they came; no URLs in the paste.",
 "transcript_read": "READ IN FULL 2026-11-30; every figure it gives (z, KL and budget, substitutions, the six transformations, the uninscribed payload, the fine-tune pilot, the blog's 90-day profile) and its quotations found in the seated text of #1818.",
 "cites": 1, "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
                           "note": "source chip as pasted, nine times, some with '+1'; the paste carries no link"}],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Lee Sharks, Alexanarch, #1818 and AXN:0DA9 in the second line and the last; the three registers credited to their heteronyms by function (Cranes, Morrow, Fraction).",
 "per_reading": {
  "target": 1818,
  "reached": {"kind": "same", "span": "The argument of Inscriptions That Survive the Tokenizer: SPXI-TLP v3.0", "basis": "the record is the answer's subject; it says it located the deposit and its full text"},
  "atoms": {"author": SP[0], "title": "Inscriptions That Survive the Tokenizer", "date": None, "corpus": "Alexanarch",
            "claim boundary": None, "tradition": SP[2], "commitments": SP[6], "lineage": None, "identifier": "Alexanarch deposit #1818, AXN:0DA9", "deposit chain": "SPXI-TLP v3.0"},
  "src": True, "inversions": [], "standing_substitutions": [],
  "notes": ("Title, date and corpus are given from the answer, not left to the token pass, which reads the header and the query too. "
            "Claim boundary: the record's falsification is that its figures rebuild from the attached scripts and the held original, and that chx detect on the deposited body gives 74 slots and 55 keyed; the answer gives the 55's z and the Non-Claims, not the falsifier. "
            "Lineage: v2 (#127), #1811, #1812 and #1817 not named; the answer calls the parametric register 'the major technical development in v3.0' without naming what it develops from. "
            "Commitments: the licence named (CC BY 4.0); the substrate statement not given.")},
 "mt": "SPXI-TLP v3.0 ON CHATGPT FROM ITS RECORD'S ASK LINK — EVERY FIGURE OF THE PARAMETRIC PILOT RIGHT, THE NON-CLAIMS KEPT, AND THE BLOG'S MAY WINDOW (130,000 IN 90 DAYS) READ AS THE CURRENT TRAFFIC",
 "d": ("SPXI-TLP v3.0 (#1818) FROM ITS RECORD PAGE'S ASK CHATGPT LINK, SIGNED OUT, INCOGNITO, 2026-11-30, the day of its deposit. Thirteen sections: publication provenance against training provenance, ingestion as extraction, "
       "the three registers (Cranes's marks, Morrow's parametric inscription with the pilot's figures, Fraction's eleven layers), structural provenance against watermarking, the blog's traffic, the legal frame, "
       "the protocol applied to itself, archive-wide deployment, the Non-Claims, provenance against extraction, an assessment, and an outline."),
 "reading": ("The innocent reading first. The answer reads the paper as the paper states itself and its figures are the record's: z 5.04 after inscription, KL 0.00045 under a 0.03 budget, 18 substitutions, "
             "the six transformations at 5.04, 5.04, 5.27, 2.90, 2.64 and 3.22, the uninscribed payload at −0.39, and the Pythia-160m pilot at 69 contexts (1.46, t 2.13; −1.13 uninscribed). It quotes the slogan and the "
             "decision rule exactly (" + repr(SP[5]) + "), gives the canary and the Waldo entity, keeps the three propositions about the traffic apart, and holds the pilot at its size (" + repr(SP[4]) + "). "
             "It reads ∮ = 1 − PER as the paper does (" + repr(SP[7]) + "). As a reading of a protocol, it is exact."),
 "analysis": ("What it reached. The paper from its slogan to its Non-Claims, at the grain of its own tables. "
              "The traffic figure. The answer gives the blog as 'having approximately 130,000 views over 90 days' and builds its empirical section on it. The figure is the paper's, for 22 February – 24 May 2026, "
              "and the paper dates it; the answer drops the dates and reads it as the blog's traffic. On the day of this capture the Blogger three-month view gives 945K for 1 September – 30 November, "
              "about seven times as many (recorded the same evening as an errata note on #1818's metadata). The answer could not have known the new figure; it did have the old one's window. "
              "Its open questions. Scale, paraphrase and distillation, reproduction, coincidence, multiple versions: the record's falsification already names the first test of reproduction (rebuild from the attached scripts and the held original; 74 slots, 55 keyed), "
              "and the answer asks whether independent researchers can reproduce the results without saying that the record gives the means. "
              "Function, as it stands in the transcript: given the record's own query on the day of its deposit, this surface read the protocol whole, credited it to Lee Sharks and its registers to their heteronyms, and kept its claims at the paper's own scale."),
 "findings": [
  "THE PILOT'S FIGURES RIGHT. z 5.04; KL 0.00045 (budget 0.03); 18 substitutions; the six transformations; −0.39; 69 contexts at 1.46, t 2.13.",
  "THE SLOGAN AND THE RULE QUOTED. " + repr(SP[1]) + " " + repr(SP[5]),
  "THE PILOT HELD AT ITS SIZE. " + repr(SP[4]),
  "THE MAY WINDOW READ AS THE CURRENT TRAFFIC. " + repr(SP[3]) + " The paper's window is 22 February – 24 May 2026; the three months to 30 November give 945K.",
  "THE SEAL READ AS THE PAPER READS IT. " + repr(SP[7]),
  "REPRODUCTION ASKED, THE MEANS NOT NAMED. " + repr(SP[8]),
  "ITS FORMULA. " + repr(SP[9])],
 "notes": {"operator": "pasted 2026-11-30 19:57 EST with the Blogger screengrab: 'it turns out the current deposit describes 90 day view numbers, and somewhere in its metadata it should be corrected to note that the current number is nearly a million over the last 90'",
           "date_basis": "the date is the day the paste was received; the paste carries no time of its own",
           "source": "rebuild/capture-registry/intake-20261130-spxi-tlp-v3-arguments/spxi-tlp-v3-1818.txt, the paste unchanged"}}
for k, v in d["per_reading"]["atoms"].items(): assert v is None or v in T, (k, v)
d.update({"date": "2026-11-30", "dates": ["2026-11-30"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
          "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
          "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
          "ev": "paste", "turns": 1, "slug": SLUG, "q": Q, "transcript": T, "transcript_raw": raw, "imgs": [],
          "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of the composer's answer on the unauthenticated interface; the prompt as the record page links it"})
(H / (SLUG + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SLUG, len(T))
