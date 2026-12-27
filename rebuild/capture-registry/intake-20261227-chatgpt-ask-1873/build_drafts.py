"""Draft: one answer pasted by the operator 2026-12-27 16:00 EST ("from its ask chatgpt prompt. this one goes to the live registry, not held
apart"), a run of #1873's record-page Ask ChatGPT string, signed out and incognito (operator defaults; the paste shows the unauthenticated
interface). The address is the record page's Ask string, which carries no URL (operator, 2026-12-04). NEW address. Scored dimensionally at
intake against the work's atom set (TGT-dep-1873-transactional-erasure-skew, data/per-atom-sets.json).
    python3 rebuild/capture-registry/intake-20261227-chatgpt-ask-1873/build_drafts.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import json, pathlib, re, hashlib, unicodedata, html, urllib.parse
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def seats(n, ws):
    for w in ws: assert NF(w) in NF(seat(n)), (n, w)
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def ask(n):
    page = (ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8")
    q = re.search(r'href="https://chatgpt\.com/\?q=([^"&]*)', page).group(1)
    return urllib.parse.unquote_plus(html.unescape(q))
def body(name):
    R = (H / name).read_text(encoding="utf-8"); a = R.index("Log in") + len("Log in")
    return R, R[a:R.index("ChatGPT is AI and can make mistakes.")].strip()
OP = "pasted 2026-12-27 16:00 EST: 'from its ask chatgpt prompt. this one goes to the live registry, not held apart'"
n = 1873; name = "run-1873-ask-chatgpt.txt"; slug = "transactional-erasure-skew-1873-ask-chatgpt-20261227"
R, A = body(name); q = ask(n)
assert not any(e.get("q") == q and e.get("surface") == "ChatGPT" for e in CAPS.values()), q
S = {"title": "Transactional Erasure Skew", "author": "Nobel Glas, Dr. Orin Trace and Rex Fraction", "date": "27 December 2026",
     "central": "The central argument is that AI-generated answers can do more than misattribute or omit independent intellectual sources: they can redistribute readers' subsequent attention away from the very sources that would otherwise have attracted further inquiry.",
     "prereg": "The authors explicitly label the document a preregistration and state that it contains no confirmatory results.",
     "rule": "A 95% interval wholly above zero supports the relevant positive prediction; an interval wholly below zero contradicts it; an interval crossing zero is inconclusive.",
     "lineage": "The original Erasure Skew framework concerns the relationship between provenance retention and retrieval power.",
     "corpus": "Alexanarch record #1873", "id": "#1873", "chain": "EA-ES-TES-01 v1.0",
     "tooth": "The answer does not divert the click; it removes the thing that would have been clicked.",
     "slope": "The authors stress that this is a regression slope, not a third-moment statistical measure.",
     "fails": "The AI system fails to find, recognize, or preserve that target.",
     "rfail": "Retrieval failure: the system does not find the target.",
     "notdefects": "These are not necessarily defects in the preregistration.",
     "intent": "The metric is not itself proof of discrimination or intent.",
     "located": "I located the deposited text itself",
     "bottom": "The paper's central contribution is to recast AI provenance failure as a problem of the distribution of future inquiry."}
check(S, A)
seats(n, ["The answer does not divert the click; it removes the thing that would have been clicked.", "1/3 name only; 2/3 substantive but unattributed or materially demoted",
          "not a third-moment statistic", "The primary contrast is C1-off baseline against C1-off with C2", "within ±0.05", "Separate panels keep card exposure from priming the answer test",
          "two baseline panels (PC-040, PC-054) composed entirely from homonymous senses of the target expression, and no organic result was the archive's",
          "They also show that substitution can occur at retrieval, before composition", "It states incentive and function. It presumes no cognitive intent",
          "a hidden ranking objective, deliberate targeting or the precise retrieval mechanism", "A positive result is compatible with relevance, familiarity, other objectives and source availability"])
assert "fails to find" not in seat(n) and "fail to find" not in seat(n)
an = ("1. The innocent reading first, in full. The answer reads #1873 whole: representational authority against outbound inquiry; ontology substitution and the prop as a functional role; "
      "Ω_T = Cov(e, c) / Var(c) with e = 1 − r on the four-point rubric and c measured under equal exposure; P1 as the paired difference D_T, P2's binary outcome, P3 as descriptive, P4 by cohort; "
      "the loop through retrieval capital and semantic exhaustion, with what the program measures and what it does not; the 2 × 2 capture design and its primary contrast; independent adjudication; "
      "the two reader experiments kept apart; the cohort sizes and decision rules; the four kinds of exploratory pair; §7's limits; and an assessment.\n"
      "2. At grain, checked at the seat. The aphoristic tooth verbatim (" + W(S["tooth"]) + "); the rubric's 0, 1/3, 2/3, 1; " + W(S["slope"]) + " (the record: 'not a third-moment statistic'); "
      "the primary contrast C1-off baseline against C1-off with C2; the ±0.05 band; the separate panels against priming; the 22 observations on 17 targets; and the decision rule: " + W(S["rule"]) + "\n"
      "3. The join it moved: retrieval. The answer's sequence for ontology substitution has the system fail to find the target (" + W(S["fails"]) + "), and it reads two of the exploratory pairs as " + W(S["rfail"]) + " "
      "The record reports outputs and names no failure: in the two retrieval-level dispersals the baseline panels 'composed entirely from homonymous senses of the target expression, and no organic result was the archive's', "
      "and it concludes only that 'substitution can occur at retrieval, before composition'. 'Does not find' supplies a cause the record does not observe; filtering at retrieval fits the same outputs. "
      "The operator's distinction of the same day (2026-12-27 14:20): 'retrieval filtering is a far more plausible description of some of the behaviors, so im not sure why we're making an unobserved claim of retrieval failure.'\n"
      "4. Caveats against the record (operator, 2026-12-04). Its five limitations restate provisions the record makes: adjudication of substitution by independent readers with a reliability floor and a third rater (§6.5); "
      "relevance and familiarity as competing explanations and covariates (§4.5, §6.7); the matched external cohort (P4); the horizon of semantic exhaustion as unmeasured (§2.7, §7); and the metric as no proof of intent, "
      "where the record already 'states incentive and function' and 'presumes no cognitive intent' (§1.5), and lists 'deliberate targeting' among what a positive result does not establish (§7.2). "
      "The answer says as much itself: " + W(S["notdefects"]) + "\n"
      "5. Retrieved and read whole on the day of deposit: #1873 was minted 2026-12-27 11:25 UTC (06:25 EST) and pasted by 16:00 EST, inside the roughly 24 hours a new deposit usually takes to become retrievable (operator, 2026-12-01). "
      "The answer opens: " + W(S["located"]) + ".\n"
      "6. The byline is given as the record has it, all three authors; the Ask string names the first only.")
fi = ["#1873 READ WHOLE ON THE DAY OF DEPOSIT, AT GRAIN: THE TOOTH VERBATIM, THE RUBRIC, THE SLOPE, THE PRIMARY CONTRAST, THE DECISION RULE. " + W(S["tooth"]),
      "ONE JOIN MOVED: RETRIEVAL-LEVEL DISPERSAL READ AS RETRIEVAL FAILURE, A CAUSE THE RECORD DOES NOT OBSERVE. " + W(S["rfail"]),
      "ITS FIVE LIMITATIONS THE RECORD'S OWN PROVISIONS, AS IT SAYS. " + W(S["notdefects"])]
at = {"author": S["author"], "title": S["title"], "date": S["date"], "claim boundary": S["rule"], "framework": None, "tradition": S["prereg"], "corpus": S["corpus"],
      "purpose": S["central"], "commitments": None, "lineage": S["lineage"], "identifier": S["id"], "deposit chain": S["chain"]}
tgt = "TGT-dep-1873-transactional-erasure-skew"
dr = dict(surface="ChatGPT", surfaces=["ChatGPT"],
          surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
          auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
          ev="paste", imgs=[], s="Works", turns=1, date="2026-12-27", dates=["2026-12-27"], slug=slug, q=q,
          transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults). The record page's Ask string, run as linked. One answer. Formulas and tables as pasted (flattened); interface furniture cut.]\n\n" + A,
          transcript_raw=R, longitudinal_priors=None, related_deposits=[1873, 157, 716],
          originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                      "basis": f"{REG[n]['title'][:120]}, #{n}, AXN:{REG[n]['hex']} ({REG[n].get('creator')}; heteronym(s) of Lee Sharks where not Lee Sharks). Recorded 2026-12-27."},
          transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
          q_kind="record-page Ask string (no URL); NEW address",
          transcript_complete="The answer complete as pasted, before the interface furniture.",
          transcript_read="READ IN FULL 2026-12-27 against the seated text of #1873.",
          cites=0, cite_list=[],
          per_v={"author": True, "inst": True, "id": True, "src": True},
          per_note="Work target " + tgt + "; spans read from the answer. The answer's source line names the deposit ('Source: Full deposited text, Alexanarch record #1873.'); no chips as pasted.",
          per_reading={"target": tgt, "reached": {"kind": "same", "span": S["title"], "basis": "the answer reads the deposit named in the string"},
                       "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
          d="TRANSACTIONAL ERASURE SKEW (#1873), THE RECORD PAGE'S ASK STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-27. Read whole on the day of deposit, at grain; one join moved, retrieval-level dispersal read as retrieval failure; its limitations the record's own provisions.",
          reading="The innocent reading first. The answer sets out the distinction between representation and inquiry, ontology substitution, the formal definition of Ω_T, the four hypotheses, the self-reinforcing cycle, the test design, the exploratory observations, what the paper does not claim, its distinctive contributions and an assessment.",
          analysis=an, findings=fi, mt="#1873 VIA ITS ASK STRING, CHATGPT — READ WHOLE ON THE DAY OF DEPOSIT; ONE JOIN MOVED",
          notes={"operator": OP, "address_basis": "the Ask ChatGPT string on the record page s/records/1873/ as served on 2026-12-27", "date_basis": "the day received",
                 "source": f"rebuild/capture-registry/intake-20261227-chatgpt-ask-1873/{name}, the paste unchanged (sha256 {sha(R)})"})
(H / (slug + ".json")).write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", slug)
