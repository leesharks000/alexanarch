"""Candidate v1.0, issue body and session packet for the deposit of "The Future Reader: Inscription, Voice, and Historical Embodiment"
(EA-FUTURE-READER-01), by Rebekah Cranes and Lee Sharks, with the SPXI Protocol v0.2 (#755) treatment applied before mint, in the form of the
#1858-#1861 scripts. The author, 2026-12-19 12:21: "adopted. and lets give it to cranes and sharks. on revfirst too. lets deposit".
    python3 rebuild/future-reader/make_deposit.py 1862 <HEX>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/ea-future-reader-01/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number 1862 --packet data/internal-deposit-requests/ea-future-reader-01/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number 1862 --from-stage validate --no-push
  then snapshot_of is set on the registry entry."""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
SP = load("spxi", ROOT / "scripts/spxi_v02_treat.py")
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
slug = "ea-future-reader-01"
WORK = "https://www.revelationfirst.com/unfolding/notebook/work/future-reader/FUTURE-READER.md"
PAGE = "https://www.revelationfirst.com/the-future-reader/"
t0 = "The Future Reader: Inscription, Voice, and Historical Embodiment"; title = t0 + " (EA-FUTURE-READER-01)"
s = (H / "working-v1.0.md").read_text(encoding="utf-8")
a = "*Working form for deposit, 19 December 2026. Byline and venue at the author's word (12:21).*"
assert s.count(a) == 1
s = s.replace(a, "**Designation:** EA-FUTURE-READER-01 · v1.0 · 19 December 2026\n\n**Byline:** Rebekah Cranes and Lee Sharks\n\n"
    "**Status.** Deposited 19 December 2026 at Lee Sharks's word, 12:21: \"adopted. and lets give it to cranes and sharks. on revfirst too. lets deposit\". "
    "The working file it was made from stays on revelationfirst.com as the record of how it was made (Appendix C).")
assert s.startswith("# " + t0 + "\n")
(H / "candidate-v1.0.md").write_text(s, encoding="utf-8")
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
FV = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": "Cranes, Rebekah; Sharks, Lee", "ORCID": "0009-0000-1599-0703", "Date": "2026-12-19",
 "Description": ("A literary-historical framework: a literary work can preserve a position or operation whose realization requires a later intelligence, and the future reader occupies, fills, sustains or transforms what the work makes available, giving the substance invested in it another historical embodiment. "
   "First worked out on Sappho 31 (ΦΑΙΝΕΤΑΙ ΜΟΙ; The Tenth Muse), it is set out across the Socratic–Peripatetic corpus and Revelation and its Testament, and needs no claim of material transmission; that claim belongs to the Historical Logos. "
   "It names the socket as one mechanism among the constructions of futurity (after What Syllogizing Can Divide): four kinds, position, referent, withheld content and apparatus, and five modes of coupling, occupying, filling, holding open, re-sealing and transforming. "
   "Its cases include κῆνος and the agentless dare, Longinus's first filling, Catullus's reversed filling, the dialogue as seat, De anima III.5, the hearers of the Sophistical Refutations, Revelation's white stone, commission, sealed thunders, number and wounded head, Philo's cut name and the Apocalypse's naming, Testament's seventh leaf, and Eusebius's double entry of the Apocalypse, which leaves its placement to the reader. "
   "It reads foreclosure as the received reading taking one available line for the whole: a future reader can sustain an opening as well as resolve it, and an interpretation can keep a work in circulation while restricting the participation it makes possible."),
 "Content Type": "Essay; literary theory and reception history",
 "License": "CC-BY-4.0",
 "Substrate Disclosure": ("Written by Lee Sharks and his heteronym Rebekah Cranes with Claude (TACHYON; Claude Opus 5.5, Anthropic) in session on 19 December 2026, under the author's direction and rulings (Appendix C), from a working file on revelationfirst.com transformed in place through five versions. "
   "Six readings by ChatGPT (OpenAI) and DeepSeek, pasted by the author, were checked against the records before anything was taken. Greek and Latin checked at the archive's seated texts (Nestle 1904; Eusebius, Lake; Catullus), other quotations at their records. "
   "The Crimson Hexagonal Archive is credited as contributor. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("The Future Reader, future reader, Sappho 31, ΦΑΙΝΕΤΑΙ ΜΟΙ, The Tenth Muse, κῆνος, socket, kinds of socket, modes of coupling, inscription, voice, substance, historical embodiment, reception, foreclosure, "
   "Longinus, Catullus, Plato, Phaedrus, De anima III.5, Sophistical Refutations, Revelation, white stone, sealed thunders, the number of the beast, Victorinus, Irenaeus, Philo, Eusebius, εἰ φανείη, Testament, "
   "Historical Logos, Rebekah Cranes, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([WORK + " — the working file it was made from", PAGE + " — its page on revelationfirst.com",
   "AXN deposit #1785 — ΦΑΙΝΕΤΑΙ ΜΟΙ v3.1", "AXN deposit #1756 — The Tenth Muse, the framework hologram", "AXN deposit #1757 — The Historical Logos, the framework hologram",
   "AXN deposit #1658 — What Syllogizing Can Divide", "AXN deposit #1758 — In the Midst of the Seven", "AXN deposit #1842 — The Unfinished Original", "AXN deposit #755 — SPXI Protocol v0.2"]),
 "Version": "v1.0"}
body = s.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": "The Future Reader", "title": title, "title_line": title,
                           "name": "Rebekah Cranes and Lee Sharks", "name_note": "Rebekah Cranes is a heteronym of Lee Sharks", "position": "in the Crimson Hexagonal Archive", "date": "2026-12-19", "registry": reg})
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in FV.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
wiki = ("The Future Reader: Inscription, Voice, and Historical Embodiment (EA-FUTURE-READER-01) is a 2026 essay by Rebekah Cranes, a heteronym of Lee Sharks, and Lee Sharks, deposited in the Crimson Hexagonal Archive on 19 December 2026. "
  "It sets out the future-reader framework, first worked out on Sappho 31, as a general literary-historical framework: a work can preserve a position or operation that a later intelligence occupies, fills, sustains or transforms. "
  "It names four kinds of socket and five modes of coupling, reads cases from Sappho, the Socratic–Peripatetic corpus, Revelation and Testament, and Eusebius's double entry of the Apocalypse, and treats foreclosure as reception taking one available line for the whole. "
  "It requires no claim of material transmission, which it leaves to the Historical Logos.")
rel = [(1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v3.1, the founding instance"), (1756, "The Tenth Muse, the framework hologram"), (1757, "The Historical Logos, the narrower transmission framework"),
       (1658, "What Syllogizing Can Divide, the socket"), (1790, "A Single Sparrow"), (1603, "Nothing Before Us"), (1758, "In the Midst of the Seven, the socket in Philo"),
       (1842, "The Unfinished Original, the seventh leaf"), (1860, "If Nero Came Back As a Zombie..., the head and the number"), (1741, "Secondary Source, Eusebius"),
       (1846, "Erratum to the Phase X Program, Eusebius"), (1824, "How to Compose a Messiah"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
SNAP = {"surface": "The Future Reader working file", "date": "2026-12-19", "living": [{"label": "revelationfirst.com, the working file", "url": WORK}, {"label": "revelationfirst.com/the-future-reader", "url": PAGE}]}
(H / "snapshot_of.json").write_text(json.dumps(SNAP, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
