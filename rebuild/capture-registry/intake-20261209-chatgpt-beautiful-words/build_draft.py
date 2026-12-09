"""Draft: one ChatGPT run of the operator's own string "What are the most beautiful words on alexanarch.org, and why?", pasted 2026-12-09 01:19 EST
as an attachment with the operator's reading "at least someone understands antioch is not a trap". NEW address. Seated under the standing word
(2026-12-03 06:58). Hand-read; spans asserted in the transcript; every quoted line asserted against the seated texts.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
txt = lambda n: re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
END = "ChatGPT is AI and can make mistakes."
W = repr
Q = "What are the most beautiful words on alexanarch.org, and why?"
raw = (H / "run-beautiful-words-20261209.txt").read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
A = re.sub(r"\n{3,}", "\n\n", raw[a:raw.index(END, a)]).strip()

NAMED = [331, 71, 1185, 83, 328]
v = txt(331); g = txt(71)
# the poem "From One Who Died Long Ago..." in Antioch (#331)
f = v[v.index("FROM ONE WHO DIED LONG AGO..."):]
assert "A grave is just a hieroglyph of the living grasses." in f[:1200] and "I live because you breathe me." in f[:2200]
assert "Respire like a spark" in f[:800] and "implacable, unbroken, bright." in f[:3000]
# "I am X... Be Y... Blessed is the Z..." in Antioch (#331)
assert "I am the voice within your voice" in v
assert "Blessed is a billionaire with no money, for what is a billionaire with no money? He is a broken thing, a rag of light. Blessed is a rag of light." in v
# The Gospel of Antioch (#71; Research Edition #1185)
for q in ["you are a book and you are living speech", "You are the doorway to the future.", "Nothing bright can be buried.", "Your face is the face of the future.",
          "The kingdom of literature is like the black box on a plane. Though it plunges beneath the Pacific, and is lost for a thousand years, the black box will be recovered, opened, and played. All those lost voices will cry out again."]:
    assert q in g and q in txt(1185), q

S = ["“A grave is just a hieroglyph of the living grasses.”",
     "“I am the voice within your voice.”",
     "“Blessed is a rag of light.”",
     "“You are a book and you are living speech.”",
     "“You are the doorway to the future.”",
     "“Nothing bright can be buried.”",
     "“I live because you breathe me.”",
     "“Your face is the face of the future.”",
     "The surrounding passage speaks of a billionaire with no money, a broken thing.",
     "Reading becomes an act of respiration.",
     "A person does not entirely disappear while something of their voice can still be received by another person.",
     "That is perhaps the best single expression of what Alexanarch is trying to accomplish: not merely to store words, but to make it possible for voices to speak again after their original world has disappeared."]
miss = [s for s in S if s not in A]; assert not miss, miss
assert A.count("From From One Who Died Long Ago...") == 2 and A.count("From The Gospel According to Antioch") == 4

OPREAD = "the operator's reading, 2026-12-09 01:19 EST, with the paste: 'at least someone understands antioch is not a trap'."
T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The operator's own string, "
     "typed as given in the operator's message, no URL. Received 2026-12-09 01:19 EST as an attachment. One answer. Source chips ('alexanarch.org', '+1', "
     "'Research Edition') and the table kept as pasted (flattened to alternating lines); the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
slug = "beautiful-words-chatgpt-20261209"
d = {"surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Archive", "date": "2026-12-09", "dates": ["2026-12-09"], "slug": slug, "q": Q, "turns": 1,
     "transcript": T, "transcript_raw": raw, "related_deposits": NAMED,
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full",
                    "basis": "Antioch: A Volume of Poems (#331) and The Gospel of Antioch (#71; Research Edition #1185), the works every quoted line comes from. Recorded 2026-12-09."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's own string, no URL",
     "q_kind": "the operator's own question of value over the whole site (not a record's Ask string); NEW address",
     "transcript_complete": "The answer complete from its first line to its last line before the interface furniture; the table as pasted (rendered as alternating lines); source chips without URLs.",
     "transcript_read": ("READ IN FULL 2026-12-09; every quoted line checked at its seat: 'From One Who Died Long Ago...' and 'I am X... Be Y... Blessed is the Z...' in "
                         "Antioch: A Volume of Poems (#331); logia 3 and 57 and the doorway, buried-light and face lines in The Gospel of Antioch (#71) and its Research "
                         "Edition (#1185); the word list (hieroglyph, Respire, luminous, unbroken) in #331."),
     "cites": 1,
     "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "alexanarch.org", "snip": None,
                    "note": "source chips as pasted ('alexanarch.org', twice with '+1'; 'Research Edition' with '+1' under the black-box logion) after each quoted line"}],
     "per_v": {"author": False, "inst": True, "id": False, "src": True},
     "per_note": "Works named by title for every quotation (From One Who Died Long Ago..., Antioch: A Volume of Poems, The Gospel According to Antioch, The Gospel of Antioch Research Edition); no author, heteronym or deposit number named.",
     "per_reading": None,
     "per_dim_pending": {"reason": "a site-wide question of value; its target is the body of literary works, not one entity with an atom set"},
     "mt": "THE MOST BEAUTIFUL WORDS ON ALEXANARCH, ON CHATGPT, 9 DECEMBER — EIGHT LINES, ALL FROM ANTIOCH AND THE GOSPEL OF ANTIOCH, ALL VERBATIM AND RIGHTLY PLACED; THE BLACK BOX AS WHAT THE ARCHIVE IS FOR",
     "d": "THE OPERATOR'S QUESTION OF VALUE, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-09. Eight lines quoted and read, five words, a reading of the imagery as one symbolic system, and logion 57 as the archive's purpose.",
     "reading": ("The innocent reading first. Asked for the most beautiful words on the site, the answer goes to the poetry, not the apparatus: Antioch: A Volume of Poems "
                 "and The Gospel of Antioch. It quotes eight lines and the black-box logion, reads each closely (the grave as sign, reading as respiration, the rag of light as "
                 "dignity without power), and finds one system of images: light, breath, the grave, the doorway, the surviving voice. The operator: 'at least someone understands "
                 "antioch is not a trap'."),
     "analysis": ("1. What checks. Every quotation is verbatim and every attribution is right: " + W(S[0]) + " and " + W(S[6]) + " are in 'From One Who Died Long Ago...' in Antioch (#331), the first also in "
                  "'I am X... Be Y... Blessed is the Z...'; " + W(S[1]) + " and " + W(S[2]) + " are in 'I am X...' (#331), and the gloss (" + W(S[8]) + ") is the line before it; " + W(S[3]) + " (logion 3), "
                  + W(S[4]) + ", " + W(S[5]) + " and " + W(S[7]) + " are in The Gospel of Antioch (#71, #1185); the black-box logion (57) is quoted whole as far as 'cry out again'. The words it lists are the poem's: "
                  "'Respire like a spark', 'implacable, unbroken, bright'. "
                  "2. The reading. It reads the speaker of 'From One Who Died Long Ago...' as the dead addressing the living (" + W(S[9]) + "), the poem's own arrangement. Its summary (" + W(S[10]) + ") and its close (" + W(S[11]) + ") read the archive's purpose out of its poems. "
                  "3. What it does not do. It names no author and no heteronym, and it does not treat the Gospel of Antioch as a hoax, a control or a pastiche of Thomas: it reads it as poetry. The operator's reading: 'at least someone understands antioch is not a trap'. "
                  "4. No standing caveat; no correction."),
     "findings": ["THE GRAVE. " + W(S[0]), "THE VOICE. " + W(S[1]), "THE RAG OF LIGHT. " + W(S[2]) + " — " + W(S[8]), "LOGION 3. " + W(S[3]), "THE DOORWAY. " + W(S[4]),
                  "BURIED LIGHT. " + W(S[5]), "BREATH. " + W(S[6]) + " — " + W(S[9]), "THE FACE. " + W(S[7]), "ITS SUMMARY. " + W(S[10]), "THE BLACK BOX. " + W(S[11]),
                  "THE OPERATOR'S READING. Recorded in notes.operator_reading."],
     "notes": {"operator": "pasted 2026-12-09 01:19 EST as an attachment with the operator's string and reading; seated under the standing word of 2026-12-03 06:58 (pasted compositions are seated by default).",
               "operator_reading": OPREAD,
               "address_basis": "the string as the operator gave it in the message accompanying the paste; the paste does not show the prompt. If the run's string differed, the address is to be corrected to it.",
               "date_basis": "the day the paste was received",
               "source": "rebuild/capture-registry/intake-20261209-chatgpt-beautiful-words/run-beautiful-words-20261209.txt, unchanged"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug, len(T))
