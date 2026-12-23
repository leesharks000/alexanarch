"""Ask disciplines from the fields index (Lee Sharks, 2026-12-23 11:34: "take chatgpt disciplines & subfields list, finish it out,
then turn it into ask queries for each on /ask").

Source: the ChatGPT capture fields-index-chatgpt-20261223 (its raw paste, seated), which froze inside field 30. Its 30 fields are
parsed from the paste, not retyped. The /ask disciplines already seated keep their names and subfields exactly (each string is a
capture address); the index's fields merge into them where the names meet, and new fields are added. Field 30 is finished and the
families the index's frame named but never reached are added from what the archive holds (deposit counts by title, 2026-12-23).
Dropped from the index: "Damascus and the transmission of Logos" (the capture's finding: Damascus in the archive is a heteronym and
a codex, #403, #851, not patristic transmission). Ecology, named in the index's frame, is not added: five deposits touch it.
Each discipline carries a family for display only; the family never enters a query string. Idempotent.
    python3 rebuild/ask-fields-20261223/merge_fields.py && python3 scripts/build_ask_page.py"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
QP = ROOT / "data/ask-queries.json"
Q = json.loads(QP.read_text(encoding="utf-8"))
RAW = (ROOT / "rebuild/capture-registry/intake-20261223-chatgpt-fields-index/run-fields-index-chatgpt.txt").read_text(encoding="utf-8")
A = RAW[RAW.index("I. Philosophy and the history of ideas"):RAW.index("Searching the web")]

KEEP_CAP = ("Presocratic", "Socratic", "Platonic", "Aristotelian", "Neoplatonism", "Hellenistic", "Hegelian", "Marxist", "Marxian", "Marx's",
            "Old", "New", "German", "Marxism", "Gnostic", "Gospel", "Revelation", "Syriac", "Greek", "Christian", "Christology", "AI", "AI-mediated", "Patristic", "Biblical")
def norm(s):
    s = s.strip()
    w = s.split(" ", 1)[0]
    if w in KEEP_CAP: return s
    s = s[0].lower() + s[1:]
    return s.replace("biblical", "biblical")
DROP = {"Damascus and the transmission of Logos"}

FAMILIES = {}   # family -> [ (field, [subs]) ]
fam = None; field = None
for line in [l.strip() for l in A.split("\n") if l.strip()]:
    m = re.match(r"^(I|II|III|IV|V)\. (.+)$", line)
    if m: fam = m.group(2); FAMILIES[fam] = []; continue
    m = re.match(r"^(\d+)\. (.+)$", line)
    if m: field = m.group(2); FAMILIES[fam].append([field, []]); continue
    if len(line) >= 70 or line in DROP: continue            # the index's prose notes, and the one misfiling
    FAMILIES[fam][-1][1].append(line)
assert sum(len(v) for v in FAMILIES.values()) == 30

FIELD_NAME = {"Philosophy": "philosophy", "History of philosophy": "the history of philosophy", "Literary studies": "literary studies",
              "Biblical studies": "biblical studies", "Theology": "theology", "Hermeneutics of scripture": "the hermeneutics of scripture",
              "History of religion": "the history of religion", "Computer science and software engineering": "computer science",
              "Political economy": "political economy", "Money and monetary theory": "money and monetary theory"}
fname = lambda f: FIELD_NAME.get(f, norm(f))

# Field 30, finished; and the families the index's frame named (archival science, information) or the archive holds and it did not reach.
FAMILIES["Computer science, artificial intelligence, and computational theory"][-1][1] += [
    "Attribution loss under compression", "Provenance as information", "Redundancy and recovery"]
ADD = {
 "Archives, information and the commons": [
   ["archival science", ["Archival description and arrangement", "Content-derived identifiers", "Persistence after platform termination",
                         "Tombstones, versioning and withdrawal", "Custody and mirroring", "The archive as a self-governing institution"]],
   ["scholarly communication", ["Peer review and its alternatives", "Open licensing and the commons", "Preprint and repository platforms",
                                "Citation and attribution practice", "Machine-legible publication"]],
   ["information science", []]],
 "Media, platforms and machine reception": [
   ["media theory", []],
   ["platform studies", ["Search engines and AI Overviews", "Answer engines and retrieval classifiers", "Platform moderation and account termination",
                         "The political economy of search", "Consensus filtering in machine summaries"]],
   ["machine reception studies", ["The capture record of machine compositions", "Provenance erasure in summaries", "Simulated reading",
                                  "Interlocutor-conditioned inference", "Longitudinal observation of machine representations"]]],
 "Classics and the ancient world": [
   ["classics", []],
   ["ancient history", ["Second Temple Judaism", "The Flavian period", "Hellenistic Judaism", "Ancient book culture and the codex", "Ancient chronology and dating"]],
   ["Gnostic studies", ["The Nag Hammadi library", "The Gospel of Thomas", "Mandaean literature", "Valentinian and Sethian traditions"]]],
 "History": [["history", ["The Nazi labor economy", "Public knowledge and counter-infrastructure"]]],
 "Education": [["education", ["Pedagogy and the teaching of literature", "The academy as a living method", "Learning with AI", "Secondary-school world literature"]]],
 "The sciences": [["semantic physics", ["Meaning as a physical analogy", "Stratified systems", "Fields, forces and inscription"]],
                  ["mathematics", ["The provenance of machine-assisted proof", "Proof, inference and warrant"]],
                  ["astronomy and SETI", []]],
 "The arts": [["music", []]],
}
# the seated disciplines' families (display only)
SEATED_FAMILY = {"classics": "Classics and the ancient world", "biblical studies": "Theology, religion, and scriptural studies",
                 "philosophy": "Philosophy and the history of ideas", "literary studies": "Literary studies, language, and textual scholarship",
                 "media theory": "Media, platforms and machine reception", "economics": "Political economy, Marxism, and social theory",
                 "political science": "Political economy, Marxism, and social theory", "information science": "Archives, information and the commons",
                 "history": "History", "computer science": "Computer science, artificial intelligence, and computational theory",
                 "theology": "Theology, religion, and scriptural studies", "astronomy and SETI": "The sciences", "music": "The arts"}

by = {d["name"]: d for d in Q["disciplines"]}
seated = set(by)
seen = {s.lower() for d in Q["disciplines"] for s in d["subs"]}
order = []
def put(family, name, subs):
    d = by.get(name)
    if d is None:
        d = {"name": name, "subs": []}; by[name] = d
    d["family"] = family
    for s in subs:
        s = norm(s)
        if s.lower() in seen or s.lower() == name.lower(): continue
        seen.add(s.lower()); d["subs"].append(s)
    if name not in order: order.append(name)
for fam_, fields in list(FAMILIES.items()) + list(ADD.items()):
    for f, subs in fields:
        put(fam_, fname(f) if fam_ in FAMILIES else f, subs)
for n in sorted(seated):
    if "family" not in by[n]: by[n]["family"] = SEATED_FAMILY[n]
    if n not in order: order.append(n)
FAM_ORDER = list(FAMILIES) + list(ADD)
pos = {n: i for i, n in enumerate(order)}
order.sort(key=lambda n: (FAM_ORDER.index(by[n]["family"]), pos[n]))
Q["disciplines"] = [by[n] for n in order]
NOTE = ("By family, from the fields index of 2026-12-23 (ChatGPT, fields-index-chatgpt-20261223, thirty fields, frozen inside field 30), "
        "finished from the archive's holdings; the disciplines seated before keep their strings. Lee Sharks, 2026-12-23 11:34.")
# write the disciplines block only, in the file's hand format (one discipline per line), leaving every other line as it is
raw = QP.read_text(encoding="utf-8")
i = raw.index('  "disciplines": ['); j = raw.index('\n  ],\n', i) + len('\n  ],\n')
block = ('  "disciplines_note": ' + json.dumps(NOTE, ensure_ascii=False) + ',\n' if '"disciplines_note"' not in raw else '') + \
        '  "disciplines": [\n' + ',\n'.join('    ' + json.dumps(d, ensure_ascii=False) for d in Q["disciplines"]) + '\n  ],\n'
out = raw[:i] + block + raw[j:]
assert json.loads(out)["disciplines"] == Q["disciplines"]
QP.write_text(out, encoding="utf-8")
n_f, n_s = len(Q["disciplines"]), sum(len(d["subs"]) for d in Q["disciplines"])
print(f"{n_f} fields in {len(FAM_ORDER)} families; {n_s} subfields; "
      f"{n_f*len(Q['discipline_templates']) + n_s*len(Q['subdiscipline_templates'])} discipline queries")
