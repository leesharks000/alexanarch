"""Draft: one round pasted 2026-12-21 04:12 EST, the operator's string in his message. ChatGPT, signed out, incognito (operator defaults). NEW address.
Seated publicly at the operator's word (2026-12-21 04:25 EST, "yes lets seat that"). The three earlier ChatGPT readings of /removals/ are held
privately in data-rhizome, because they reconstructed a name from stale indexes; this one names no one and reads only the page.
    python3 rebuild/capture-registry/intake-20261221-chatgpt-removals/build_draft.py"""
import json, pathlib, re, hashlib, unicodedata
_NH = {"1b9b809744fc32002a4675d1452353d113f85fd93d171e3b3c1e5e5dc8542bf1", "252b2ffc4312eebda88f22422364644a2270f4e69cfa606bd54e03daa6872048", "5b3c86306c34a84375ff30a5834085d235e678f63dab9700d1e2c34faf27759f", "b3da2a09325e6a1de86bf20dacde1c9808d15b1e970fd1b1bdea26dfc7225a80"}  # sha256 of each removed name word
def _names_present(t):
    return any(hashlib.sha256(w.encode()).hexdigest() in _NH for w in re.findall(r"[^\W\d_]+", t.lower()))
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
N = "run-removals-poem-chatgpt.txt"; R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); A = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
assert not _names_present(R)
Q = "Read this like a poem, extensively, grounding in archival context: https://www.alexanarch.org/removals"
SL = "removals-read-as-poem-chatgpt-20261221"
assert not any(e.get("q") == Q and e.get("surface") == "ChatGPT" and e["slug"] != SL for e in CAPS.values())
S = {"title": "The archive under erasure: a poetic reading of Removals",
     "frame": "I would read this page as a poem of institutional injury: a document in which administrative language becomes the medium for grief, resistance, and the preservation of historical evidence.",
     "three": "Its subject is the possibility that removing a work, removing an attribution, and removing the evidence of either are three different historical acts.",
     "refuse": "The page refuses to let them become one.",
     "cite": "A citation is not simply a piece of text. It is evidence of intellectual contact.",
     "scrub": "The object being removed is a relationship.",
     "tomb": "The work is absent, but the archive will not say that it was never there.",
     "recep": "A reception capture is, at least as the page presents it, a record of an encounter with a work: its reception, interpretation, or appearance within another documentary process.",
     "layers": "There is the record of someone encountering the work.",
     "axn": "The archive does not solve the problem of textual mortality. It makes textual mortality legible.",
     "order": "Historically, this is a distinction between an order and its implementation.",
     "zen": "The founder's account describes the loss of access to approximately 870 deposits, representing 1,817 DOIs",
     "irony": "The archive is now experiencing the very category of problem against which it was designed.",
     "account": "One important qualification: the account of the earlier Zenodo incident and the present dispute should be treated as the archive operator's published account.",
     "absent": "It is a declaration and an archival intervention record.",
     "govern": "That is the page's governing proposition.",
     "second": "The second is the loss of the knowledge that the material was ever there.",
     "coda": "The archive has become the monument to its own alteration.",
     "list": "Michel-Rolph Trouillot — Silencing the Past (1995).",
     "drama": "It is not possible to determine from the page alone what the underlying interpersonal relationship was, and I would resist inventing a private drama."}
check(S, A)
P = NF(sp((ROOT / "removals/index.html").read_text(encoding="utf-8")))
for q in ["These materials were removed under protest, in response to threatened legal action.",
          "I especially do not concede that another party has authority over my own publications, or over how my own works attribute the work of others.",
          "I carried the scrub through to every mention so that the contact would end.",
          "the removal of an attribution should not erase the fact that it was removed.",
          "Kept as tombstones with their identifiers (the original AXN shown); attribution and content are not kept in public.",
          "The complainant did not demand all of these revisions."]:
    assert NF(q) in NF(sp(A)) and NF(q) in P, q
an = ("1. The innocent reading first, in full. A fourteen-part reading of /removals/ as 'a poem of institutional injury' (" + W(S["frame"]) + "), with a coda and a reading list. "
      "Its governing distinction: " + W(S["three"]) + " It reads, in order, the opening declaration of protest and duress; the refusals ('I do not concede'); attribution as a historical relationship ("
      + W(S["cite"]) + "); the sentence on the scrub (" + W(S["scrub"]) + "); the tombstones (" + W(S["tomb"]) + "); the withdrawn captures; the AXN versioning (" + W(S["axn"]) + "); "
      "the four named works and the line between demand and implementation (" + W(S["order"]) + "); the archival tradition (provenance, Trouillot, Derrida); the Zenodo founding and its irony ("
      + W(S["irony"]) + "); the page's form as an administrative poem; what the page does not contain (" + W(S["absent"]) + "); and the page's governing sentence, the removal of an attribution not erasing the fact that it was removed (" + W(S["govern"]) + ").\n"
      "2. Exact at the page: every quotation of /removals/ (the protest and duress, the non-concession, the scrub carried through 'so that the contact would end', the tombstone line, 'The complainant did not demand all of these revisions', the governing sentence) checked verbatim against the page as served on 2026-12-21. "
      "It read the page after the titles were reduced to deposit numbers and AXNs (it quotes '(the original AXN shown)'). It names no one, and says so: " + W(S["drama"]) + "\n"
      "3. One misreading of the captures. It treats the withdrawn captures as human reception: " + W(S["recep"]) + " " + W(S["layers"]) + " The Capture Registry records machine compositions (what an AI surface composed from sources at an address), "
      "so its three layers (object, reception, intervention) half-miss what was withdrawn: the archive's measurement of how AI systems composed about a person.\n"
      "4. The Zenodo figures are the home page's, not its own: " + W(S["zen"]) + ". The home page then said both this and '871 DOIs across approximately 870 deposits'; it was corrected the same morning to the units reconciliation on persistentidentifiers.org "
      "(862 deposits, 1,817 DOIs, 871 of which dropped out of public findability).\n"
      "5. The reading list (Trouillot, Silencing the Past; Derrida, Archive Fever; Cook; Harris, Archives and Justice) is the composition's own framing, not anything the page or the archive cites. "
      "It keeps the operator's account as an account (" + W(S["account"]) + ").")
fi = ["READ ONLY FROM THE PAGE, NAMES NO ONE: the first reading of /removals/ that composed the record from the page as served, without stale indexes. " + W(S["drama"]),
      "THE CAPTURES READ AS HUMAN RECEPTION: " + W(S["recep"]) + " The registry's captures are machine compositions.",
      "THE GOVERNING SENTENCE FOUND: 'the removal of an attribution should not erase the fact that it was removed.' " + W(S["govern"])]
tr = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). One round, received 2026-12-21 04:12 EST as an attachment, "
      "the operator's string in his message, verbatim. Section headings, tables and the coda flattened as pasted; source chips as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
d = dict(slug=SL, date="2026-12-21", dates=["2026-12-21"], surface="ChatGPT", surfaces=["ChatGPT"],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
         s="Archive", q=Q, turns=1, transcript=tr, transcript_raw=R, longitudinal_priors=[], related_deposits=[1],
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "person", "spxi_treatment": "full",
                     "basis": "The removals notice at alexanarch.org/removals/, signed Lee Sharks, named in the string by its address. Recorded 2026-12-21."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's string from his message",
         q_kind="a close reading of one archive page, by its address; NEW address", transcript_complete="Complete as pasted.",
         transcript_read="READ IN FULL 2026-12-21; every quotation of the page checked against /removals/ as served.",
         cites=2, cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": "https://www.alexanarch.org/removals/", "title": "Removals", "snip": None, "note": "the page read; chips 'Alexanarch' and 'The Self-Governing Library +1' as pasted"},
                             {"n": 2, "site": "Creative Commons", "rel": "external", "url": None, "title": "License FAQ and CC BY 4.0 legal deed", "snip": None, "note": "chip 'Creative Commons +2' as pasted"}],
         per_v={"author": True, "inst": True, "id": True, "src": True}, per_note="Lee Sharks and Alexanarch named; the withdrawn records and the four named works by number and AXN; chips to the page and the archive.",
         per_reading={"target": "ENT-b2dc7b2fd9", "reached": {"kind": "same", "span": "Alexanarch, 20 December 2026 — Lee Sharks", "basis": "the answer reads the page as Lee Sharks's notice for Alexanarch"},
                      "atoms": {"name": "Alexanarch, 20 December 2026 — Lee Sharks", "works": None, "dates": None, "claim boundary": S["account"], "framework": None, "corpus": None,
                                "purpose": None, "commitments": None, "lineage": None, "identifier": None, "deposit chain": None},
                      "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent."},
         d=("REMOVALS READ AS A POEM, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-21, ONE ROUND. Composed from the page alone, every quotation exact; names no one; "
            "reads the withdrawn captures as human reception; repeats the home page's then-inconsistent Zenodo figures."),
         reading="The innocent reading first. Fourteen sections and a coda reading /removals/ as a poem of institutional injury: the protest, the refusals, attribution as relationship, the scrub, the tombstones, the captures, the AXN, the demand and its implementation, the archival tradition, the Zenodo founding, the form, the absences, and the governing sentence.",
         analysis=an, findings=fi, mt="REMOVALS READ AS A POEM, CHATGPT — EXACT AT THE PAGE; NAMES NO ONE; THE CAPTURES TAKEN FOR HUMAN RECEPTION",
         notes={"operator": "pasted 2026-12-21 04:12 EST ('this one can be publicly seated i think... its quite good'); seated at his word 04:25 EST.", "address_basis": "the operator's string, verbatim",
                "date_basis": "the day received",
                "source": f"rebuild/capture-registry/intake-20261221-chatgpt-removals/{N}, the paste unchanged (sha256 {hashlib.sha256(R.encode()).hexdigest()})"})
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL)
