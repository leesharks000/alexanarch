"""#1527: the Japanese quotations from the correspondent's paper removed (Lee Sharks, 2026-12-25 14:56 EST: "yup - lets remove the quotations.
i want there to be nothing for a takedown notice to attach to, with or without merit").
The quotations were short and kept so a reader with Japanese could check the reading. They are replaced by English paraphrase, the English
translations printed beside quoted sentences are recast as paraphrase, and present-tense statements that the Japanese is quoted are
corrected. Change-log entries keep their history, with a pointer to the new note §0.14. The text and deposit file are identical; the
registry entry carries no Japanese, only the substrate sentence saying the Japanese is reproduced. The AXN is re-derived.
    python3 rebuild/withdrawals-20261220/unquote_1527_20261225.py
then  python3 scripts/rerender_records.py 1527  and  python3 scripts/regenerate_surfaces.py"""
import hashlib, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib
raise SystemExit("Ran once, 2026-12-25. The quoted Japanese is not carried in this script; each [removed] marks where it stood.")
WHEN = "2026-12-25"; RAISED = "Lee Sharks, 2026-12-25 14:56 EST"; N = 1527
JP = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff\uff10-\uff19]")
SUP = " *(Superseded 2026-12-25: the Japanese quotations are removed; see §0.14.)*"

R = [  # (old, new) — each old must occur exactly once
 ("And her rebuttal standard — [removed] — **governs",
  "And her rebuttal standard — that objections be fully reproduced and verified by a third party before they are presented — **governs"),
 ("The Japanese is quoted at every load-bearing point precisely so the reading can be checked without gating on it.",
  "The Japanese is quoted at every load-bearing point precisely so the reading can be checked without gating on it." + SUP),
 ("The Japanese is quoted at every load-bearing point so the reading can be checked against the pages directly.",
  "The Japanese is quoted at every load-bearing point so the reading can be checked against the pages directly." + SUP),
 ("A correspondent's paper, its quotations and the declared translation provenance are unchanged.",
  "A correspondent's paper, its quotations and the declared translation provenance are unchanged." + SUP),
 ("Her governing claim:\n\n> **AI[removed]**\n> *AI always fills a blank with something. Three kinds of filling have been confirmed.*",
  "Her governing claim, in paraphrase: **an AI system always fills a blank with something, and she confirmed three kinds of filling.**"),
 ("**the object is answered as though it does not exist** — [removed].",
  "**the object is answered as though it does not exist**."),
 ("and fills the text with [removed] — fabrication *entirely different from fact*.",
  "and fills the text with fabrication *entirely different from fact*."),
 ("Searched together with the name of a [removed] — a great figure — it **arbitrarily compares and praises**, [removed]. Asked directly whether it would have answered the same had that name not been supplied, the response was **[removed]** — it would not.",
  "Searched together with the name of a great figure, it **arbitrarily compares and praises**. Asked directly whether it would have answered the same had that name not been supplied, the system said **it would not**."),
 ("Her conclusion is restrained and carries both halves: *it does pick up facts — but that a considerable amount of the explanatory text is composed of fabricated information is obvious.*",
  "Her conclusion is restrained and carries both halves: the system does pick up facts, but a considerable part of its explanatory text is plainly made of fabricated information."),
 ("Objections must be [removed] — fully reproduced and presented after third-party verification — and claims that do not satisfy this are treated as [removed], reference material only.",
  "Objections must be fully reproduced and presented after third-party verification, and claims that do not satisfy this are treated as reference material only."),
 ("Materials [removed] and [removed] (51 and 50 pages of screen captures)",
  "Materials 1 and 2 (51 and 50 pages of screen captures)"),
 ("The correspondent's method: ask the system to report whether its output would have differed under a counterfactual input condition.\n\n> [removed]?」\n> *Would you have answered the same had that great figure's name not been supplied?*",
  "The correspondent's method: ask the system to report whether its output would have differed under a counterfactual input condition. In her case the question was whether it would have answered the same had the great figure's name not been supplied."),
 ("**The materials are held.** [removed] (51pp) and [removed] (50pp) are dated photographs at `data-rhizome`, commit `9db6f8d1` — the manuscript shot beside a device showing the date and time. **A primary source.** The Japanese is quoted at every load-bearing point so the reading can be checked against the pages.",
  "**The materials are held.** Materials 1 (51pp) and 2 (50pp) are dated photographs at `data-rhizome`, commit `9db6f8d1` — the manuscript shot beside a device showing the date and time. **A primary source.** Since 2026-12-25 this document quotes nothing from the paper; the readings are paraphrase."),
 ("**The four numbered observations are close paraphrase, not verbatim translation.** The Japanese is quoted where it is load-bearing — [removed], [removed], [removed], [removed] — so a reader with Japanese can check the reading against the original.",
  "**The four numbered observations are close paraphrase, not verbatim translation.** The Japanese formerly quoted at load-bearing points was removed on 2026-12-25 at the author's ruling (§0.14)."),
 ("all three are already present: the quotations accurate, the translation provenance declared,",
  "all three are already present: the reading marked as paraphrase, the translation provenance declared,"),
 ("**They do not alter the Japanese quotations or the English renderings at load-bearing points**, which are unchanged since v2.0: [removed], [removed], [removed], [removed].",
  "**They did not alter the quotations or the English renderings at load-bearing points**, which were unchanged from v2.0 until the quotations were removed on 2026-12-25 (§0.14)."),
 ("**101 pages of dated photographs, held.** [removed] (51pp) and [removed] (50pp) at `data-rhizome`",
  "**101 pages of dated photographs, held.** Materials 1 (51pp) and 2 (50pp) at `data-rhizome`"),
 ("**That is a primary source, not a pending item.** The Japanese is quoted at every load-bearing point in §1 so a reader with Japanese can check the reading directly against the pages. **Nothing here waits on anything.**",
  "**That is a primary source, not a pending item.** **Nothing here waits on anything.**"),
 ("short of that they are [removed].", "short of that they are reference material."),
 ('"translation": "substrate-translated from manuscript images; Japanese quoted at load-bearing points for direct checking"',
  '"translation": "substrate-translated from manuscript images; rendered in English paraphrase, the quotations removed 2026-12-25"'),
]
OLD_SUB = "the Japanese is reproduced at every load-bearing point so the reading can be checked against the pages."
NEW_SUB = "the Japanese quotations were removed on 2026-12-25 at the author's ruling, and the observations are given in English paraphrase."
NOTE_AT = "**Line breaks.** Hard-coded breaks inside prose paragraphs are joined"
NOTE = ("## 0.14 2026-12-25 — QUOTATIONS REMOVED\n\n"
 "**The Japanese quotations from a correspondent's paper are removed, at the author's ruling.** Each was short and kept so a reader with "
 "Japanese could check the reading against the source. The observations now stand in English paraphrase, in this document's words, marked "
 "as paraphrase, and the English translations printed beside quoted sentences are recast the same way. No observation, construct or measure "
 "changes. The prior text is kept by its hash in the record.\n\n---\n\n")

regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
e = next(d for d in reg["deposits"] if d["deposit_number"] == N)
tp = ROOT / f"data/texts/AXN-{e['hex']}-text.md"; dp = ROOT / f"data/deposits/AXN-{e['hex']}.md"
t = tp.read_text(encoding="utf-8")
assert hashlib.sha256(t.encode("utf-8")).hexdigest() == e["hash"] and dp.read_text(encoding="utf-8") == t
for old, new in R:
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)
assert t.count(OLD_SUB) == 1; t = t.replace(OLD_SUB, NEW_SUB)
i = t.index(NOTE_AT); j = t.index("\n---\n", i) + len("\n---\n\n")
assert t[j:].startswith("## 1. THE ORIGINATING OBSERVATION"), t[j:j+60]
t = t[:j] + NOTE + t[j:]
left = JP.findall(t)
assert not left, "Japanese remains: " + "".join(sorted(set(left)))
tp.write_text(t, encoding="utf-8"); dp.write_text(t, encoding="utf-8")

assert e["substrate"].count(OLD_SUB) == 1
e.setdefault("modifications", []).append({"date": WHEN, "field": "substrate", "reason": "the Japanese quotations removed from the text",
    "was": e["substrate"], "now": e["substrate"].replace(OLD_SUB, NEW_SUB)})
e["substrate"] = e["substrate"].replace(OLD_SUB, NEW_SUB)
h = hashlib.sha256(t.encode("utf-8")).hexdigest()
axn = axn_lib.derive_axn(h, e["hex"], e["family"]); axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
e.setdefault("axn_prior", []).append({"axn": e["axn"], "hash": e["hash"], "until": WHEN,
    "why": "the Japanese quotations from a correspondent's paper removed (operator, 2026-12-25 14:56); the AXN is re-derived from the changed text"})
e["modifications"].append({"date": WHEN, "field": "axn", "reason": "AXN re-derived from the changed text", "was": e["axn"], "now": axn})
clusters = axn_lib.axn_clusters_from_hash(h)
e.update({"axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
          "axn_reading": axn_lib.axn_reading_from_clusters(clusters), "date_modified": WHEN})
e["errata"] = (e.get("errata") or []) + [{"date": WHEN, "kind": "redaction", "locus": "§0.9, §1, §4, §7, §9 and the substrate disclosure",
    "was": "short Japanese quotations from a correspondent's paper, with English translations beside them",
    "now": "English paraphrase, marked as paraphrase; the change noted at §0.14",
    "reason": "The author's ruling: the document carries no quotation from the paper.", "raised_by": RAISED, "status": "recorded"}]
regp.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("unquoted #1527", e["axn"])
