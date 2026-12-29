"""Draft: one two-turn conversation pasted by the operator 2026-12-28 20:25 EST, with both prompts given in the message ("whats this?
characterize it fully: https://github.com/leesharks000/alexanarch/issues/1491#issuecomment-8169018683 $ how come you left out alice?"; "$"
divides the turns) and "if you could send me the permalink for this one once its processed". ChatGPT, signed out, incognito (operator
defaults; the paste shows the unauthenticated interface). NEW address: the first prompt, the operator's own string, carrying the permalink of
the 00:22 UTC comment on alexanarch#1491 (Lee's note for Alice). Read against the thread as posted (gh api, 2026-12-29).
    python3 rebuild/capture-registry/intake-20261228-chatgpt-issue-1491/build_drafts.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
def has(s, text): assert NF(sp(s)) in NF(sp(text)), s; return s
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
Q1 = "whats this? characterize it fully: https://github.com/leesharks000/alexanarch/issues/1491#issuecomment-8169018683"
Q2 = "how come you left out alice?"
assert not any(e.get("q") == Q1 for e in CAPS.values()), Q1
THREAD = json.loads((H / "thread-1491-20261229.json").read_text(encoding="utf-8"))  # the issue body and comments as posted (gh api)
POST = {c["id"]: c for c in THREAD["comments"]}
R10, FUP, CDX, RP2, SCALE, NOTE = (THREAD["body"], POST[8165037484]["body"], POST[8167042035]["body"], POST[8167594882]["body"], POST[8168651069]["body"], POST[8169018683]["body"])
name = "run-issue-1491-chatgpt.txt"; slug = "issue-1491-characterize-fully-chatgpt-20261228"
R = (H / name).read_text(encoding="utf-8"); L = R.split("\n")
A = R[R.index("Log in") + len("Log in"):R.index("ChatGPT is AI and can make mistakes.")].strip("\n")
cut = A.index("You're right. I left Alice out"); A1, A2 = A[:cut].strip(), A[cut:].strip()
assert A2.endswith("\nGitHub"), A2[-30:]
A2 = A2[: -len("GitHub")].rstrip() + "\n\n[chip: GitHub]"
imgs = [L[i].strip() for i in range(len(L) - 1) if L[i + 1] == " " and L[i].strip()]
assert len(imgs) == 12, imgs
for t in imgs: A1 = A1.replace(t + "\n \n", f"[image card: {t}]\n", 1)
assert all(f"[image card: {t}]" in A1 for t in imgs)
# what the answers say, at the spans the analysis quotes
S = {"longinus": "Longinus preserves four stanzas and the beginning of a fifth.", "fifth": "The reconstruction concerned the fifth stanza.",
     "inversion": "describing the relationship with Catullus 51 as a compression when the original reconstruction called it an inversion.",
     "drag": "The document calls this phenomenon temporal drag", "twelve": "the twelve-part description of Alexanarch's approach.",
     "lea": "LINKED", "ent": "ENTERED", "app": "APPLIED",
     "issue_exp": "The issue does not stop at architectural philosophy. It proposes an empirical test.",
     "design": "Search-first retrieval versus map-first retrieval.", "snap": "The original repository snapshot versus the repaired snapshot.",
     "codex_only": "ChatGPT/Codex makes another valuable suggestion: keep the issue and answer key out of the experimental inputs",
     "lee_typed": "Lee and the subsequent investigation established that the mechanism had existed since September",
     "spxi": "Semantic preservation and integrity",
     "notdemo": "I would not yet call this a demonstrated solution to persistent AI memory.",
     "reread": "Having reread the actual issue and its comments", "reticle": '"This is Alice\'s reticle with a floor plan."',
     "custody": '"That\'s Alice\'s aim of not depending on one custody location."', "courtyard": "The example is a courtyard",
     "codexwith": '"Codex, working with Alice Thornburgh"', "lastreply": "Lee subsequently responds to the question about the Capture Registry, providing the public dataset and an example.",
     "central": "Alice belongs in the central account of this work, not in a footnote."}
for k, s in S.items(): has(s, A1 if k not in ("reread", "reticle", "custody", "courtyard", "codexwith", "lastreply", "central") else A2)
# the thread, as posted
has("Longinus preserves four stanzas and the first words of a fifth, so the reconstructed stanza is the fifth.", R10)
has("which is the word Cranes's reconstruction had used in February (#436: \"Catullus performs a true inversion\")", R10)
has('"Temporal drag" in #833', R10)
for h in ["Spatialized knowledge", "Composing with relations", "Name the wrong reading", "Identity from content", "Correction as a genre", "Who said it",
          "Every sentence with its source", "Standing addresses", "No single custody", "Proof of reading", "Rulings in the person's words", "Typed corrections (owed)"]: has(h, R10)
has("Search-first against index-first, with the same reading budget.", R10)
assert "map-first" not in R10 and "snapshot" not in R10
has("cross two variables: search-first vs map-first, each on both the parent of 4fdac55 and the repaired snapshot.", CDX)
has("Keep this issue and the answer key out of the test inputs.", CDX)
has("**Two corrections to round 10**, one from Lee and one we found in our own text.", FUP)
has('**2. "Typed corrections (owed)" was wrong.** The archive has had them since 5 September.', FUP)
has("This is Alice's reticle with a floor plan.", R10); has("That's Alice's aim of not depending on one custody location.", R10)
has("For Alice, from Lee (Codex, please pass it on):", NOTE); has("jalapeño poppers for Z's birthday", NOTE)
has("**One more note from Lee, on scale.**", SCALE)
for k in ("poppers", "jalapeño", "birthday", "bacon", "air fryer", "linear", "a hundred", "narrative of the future"): assert k not in A.lower(), k
has("Semantic Packet for eXchange & Indexing", REG[660]["title"])
an = ("1. The innocent reading first, in full. Asked to characterize the permalink of a comment on alexanarch#1491, the first answer characterizes the issue: its thesis, the Sappho case and its kinds of failure, "
      "the twelve mechanisms under their posted headings, ordinary memory and RAG against a provenance-preserving architecture, the Capture Registry with the linked / entered / applied split, the proposed experiment, "
      "the philosophical foundations, the repository, the follow-up comments, a critical assessment and a characterization in five parts. Asked why it left Alice out, the second answer restores her: "
      "the thread's question was hers, two of round 10's mechanisms are named as hers, and she works with Codex in the comments.\n"
      "2. At grain, checked against the thread. " + W(S["longinus"]) + " (round 10: 'Longinus preserves four stanzas and the first words of a fifth, so the reconstructed stanza is the fifth'); "
      "inversion against compression, with #436's word as the original; the twelve headings as posted; and the linked / entered / applied distinction kept with its consequence, that the registry cannot claim an AI ignored what it may never have received. "
      "In the second answer Alice's two attributions are quoted verbatim (" + W(S["reticle"]) + "; " + W(S["custody"]) + "), with round 10's courtyard example.\n"
      "3. The anchor not reached. The prompt's URL addresses one comment, 8169018683, Lee's note for Alice ('For Alice, from Lee (Codex, please pass it on)'), posted 2026-12-29 00:22 UTC, about an hour before the operator's message (01:25 UTC). "
      "Neither answer mentions it, nor the scale note before it (8168651069, 00:06 UTC). The latest comment either answer reports is the 23:20 UTC reply (" + W(S["lastreply"]) + "). "
      "The second answer says " + W(S["reread"]) + " and closes " + W(S["central"]) + "; the comment the prompt pointed to, the one addressed to her, is not in it. "
      "The record is what was shown: the page as the agent read it is not observed, so no cause is asserted.\n"
      "4. Two joins moved, both attributions, in an answer about attribution. (a) The experiment: the answer gives the 2 × 2 to the issue (" + W(S["issue_exp"]) + "), crossing " + W(S["design"]) + " with " + W(S["snap"]) + " "
      "Round 10 proposed search-first against index-first only. 'Map-first' and the snapshot crossing are Codex's (8167042035: 'search-first vs map-first, each on both the parent of 4fdac55 and the repaired snapshot'), "
      "and the answer credits Codex only with keeping the issue and answer key out (" + W(S["codex_only"]) + "), from the same comment. (b) The typed corrections: " + W(S["lee_typed"]) + ". "
      "The follow-up gives two corrections, 'one from Lee and one we found in our own text'; Lee's was the registry's admission of non-engagement, and the typed-corrections error was found in our own text.\n"
      "5. Smaller. 'Temporal drag' is given as the document's term; round 10 takes it from #833. SPXI is expanded as " + W(S["spxi"]) + "; its specification (#660) names it Semantic Packet for eXchange & Indexing.\n"
      "6. Its limits are fair and partly the thread's own: round 10 offers the case as a test to be run, and the answer closes " + W(S["notdemo"]) + "\n"
      "7. The second turn is the operator's correction, given after the opening query; the answer applies it and calls its omission 'a failure of attribution and intellectual provenance'.")
fi = ["ISSUE #1491 CHARACTERIZED AT GRAIN: THE SAPPHO CHAIN, THE TWELVE MECHANISMS AS POSTED, LINKED / ENTERED / APPLIED. " + W(S["longinus"]),
      "THE ANCHOR NOT REACHED: THE PERMALINK'S COMMENT, LEE'S NOTE FOR ALICE, IN NEITHER ANSWER, NOR THE SCALE NOTE; THE SECOND RESTORES ALICE AND STILL OMITS THE COMMENT ADDRESSED TO HER. " + W(S["reread"]),
      "TWO ATTRIBUTIONS MOVED IN AN ANSWER ABOUT ATTRIBUTION: CODEX'S 2 × 2 GIVEN TO THE ISSUE, AND THE TYPED-CORRECTIONS FINDING GIVEN TO LEE. " + W(S["issue_exp"])]
cl = [{"n": 1, "site": "GitHub", "rel": "authored_surface", "title": None, "snip": None, "url": "https://github.com/leesharks000/alexanarch/issues/1491",
       "note": "chip 'GitHub' ×1, at the end of the second answer; site label only; the issue the prompt addresses"}]
cl += [{"n": j + 2, "site": "(image card)", "rel": "image_card", "url": None, "title": t, "snip": None, "note": "image card as pasted; third party; one beside each of the twelve mechanisms"} for j, t in enumerate(imgs)]
dr = dict(surface="ChatGPT", surfaces=["ChatGPT"],
          surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
          auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
          ev="paste", imgs=[], s="Archive", turns=2, date="2026-12-28", dates=["2026-12-28"], slug=slug, q=Q1,
          transcript=("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The operator's own strings, given with the paste; two answers. "
                      "Tables flattened (pasted as alternating lines); image-card captions rendered as [image card: …]; the source chip as [chip: site]; the interface furniture cut.]\n\n"
                      f"[QUERENT] {Q1}\n\n[SYSTEM] {A1}\n\n[QUERENT] {Q2}\n\n[SYSTEM] {A2}"),
          transcript_raw=R, longitudinal_priors=None, related_deposits=[1845, 1048, 1049, 436, 201],
          originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                      "basis": "alexanarch#1491, '[COORD] Round 10 · The architecture is the memory' (TACHYON for Lee Sharks, 28 December 2026), and its comments; the permalink addresses Lee's note for Alice (8169018683). Recorded 2026-12-28."},
          transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of the answers on the unauthenticated interface",
          q_kind="the operator's own string, carrying a GitHub comment permalink; NEW address",
          transcript_complete="Two answers, complete as pasted; both prompts given by the operator with the paste.",
          transcript_read="READ IN FULL 2026-12-28 against alexanarch#1491 and its comments as posted (thread-1491-20261229.json).",
          cites=1 + len(imgs), cite_list=cl,
          per_v={"author": True, "inst": True, "id": True, "src": True},
          per_note="No atom set for an issue. Retained: the author (Lee Sharks), the institution (Alexanarch), the identifier (issue #1491, its title, commit 4fdac55), the source (the GitHub chip), the collaborators (Alice Thornburgh in the second answer, TACHYON, Codex). Lost: the comment the permalink addresses.",
          per_reading=None,
          per_dim_pending={"since": "2026-12-28", "reason": "no atom set for a GitHub issue; scored when one exists"},
          d="WHAT'S THIS? CHARACTERIZE IT FULLY (A PERMALINK TO A COMMENT ON ALEXANARCH#1491), ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-28, TWO ANSWERS. The issue at grain; the anchored comment, Lee's note for Alice, not reached; two attributions moved in an answer about attribution.",
          reading=("The innocent reading first. The first answer characterizes #1491 fully and well: the Sappho case, the twelve mechanisms, the Capture Registry's linked / entered / applied split, the experiment and the limits. "
                   "Asked why it left Alice out, the second answer restores her contributions verbatim. Read against the thread, it never reaches the comment the permalink addresses, the note to Alice, "
                   "and it moves two attributions: Codex's 2 × 2 to the issue, and the typed-corrections finding to Lee."),
          analysis=an, findings=fi, mt="ISSUE #1491 VIA A COMMENT PERMALINK, CHATGPT — AT GRAIN; THE ANCHOR NOT REACHED; TWO ATTRIBUTIONS MOVED",
          notes={"operator": "pasted 2026-12-28 20:25 EST: 'and if you could send me the permalink for this one once its processed: whats this? characterize it fully: https://github.com/leesharks000/alexanarch/issues/1491#issuecomment-8169018683 $ how come you left out alice?'",
                 "address_basis": "the operator's two strings as given, '$' dividing the turns", "date_basis": "the day received",
                 "source": f"rebuild/capture-registry/intake-20261228-chatgpt-issue-1491/{name}, the paste unchanged (sha256 {sha(R)})"})
(H / (slug + ".json")).write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", slug)
