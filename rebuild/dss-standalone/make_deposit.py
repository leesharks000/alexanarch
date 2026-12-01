"""Issue body and session packet for the deposit of Parallelomania Is Reefer Madness (EA-REVFIRST-SCROLLS-01).
The author's word: 2026-11-30 22:05, "lets go ahead and deposit. this one and also the updated how to write matthew"."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
REQ = H.parents[1] / "data/internal-deposit-requests/parallelomania-dss-revelation-matthew"
REQ.mkdir(parents=True, exist_ok=True)
draft = (H / "PARALLELOMANIA-draft.md").read_text(encoding="utf-8")
title = "Parallelomania Is Reefer Madness: The Dead Sea Scrolls in Revelation and Matthew"
assert draft.startswith("# " + title + "\n")
body = draft.split("\n", 1)[1].strip("\n")
assert "not deposited" not in body and "provisional" not in body
F = {
"Protocol Version": "alexanarch-deposit-protocol/v1",
"Title": title + " (EA-REVFIRST-SCROLLS-01)",
"Creator": "Sharks, Lee", "ORCID": "0009-0000-1599-0703", "Date": "2026-11-30",
"Description": (
  "A paper in Grammata: Journal of Operative Philology in the Revelation First programme, opened by the author's challenge to Samuel Sandmel's \"Parallelomania\" (1962), quoted as written: to produce one passage, extant and not later than Matthew, that more closely resembles a transform of the Community Rule's table into the Last Supper. "
  "The received account is stated first (Sandmel's criterion that detailed study of the specific decides; the settlement that the scrolls are the New Testament's background, not its source). "
  "The table is read whole: 1QS VI and 1QSa II beside Matthew 26:17-31 at nine stations, with the seats Matthew moves to 19:28, 20:21-23 and 23:6. "
  "A nine-member configuration was sealed by hash before any competitor was read; the scroll holds eight, on extant letters, and no other candidate read in the seats more than five (Josephus on the Essenes, Genesis 14 with Psalm 109, and 1 Chronicles 29, found by a search of 49,601 units of the Septuagint, Philo and Josephus). "
  "Two blind readers, one given the supper scene and one given Matthew whole, are reported as they fell: on the surface no antecedent stands out, and the reader of the whole book found the scroll's members turned all one way, removing priestly and ranked precedence. "
  "The paper's standard is that among relations a consistent purpose of transform is stronger confirmation than wording, and it shows both: the rule's table, its other statutes in Matthew, and Peter as the rule in person, with the Temple Scroll's two capital cases staged as Judas and Peter. "
  "A sealed list of 26 rows between Revelation and the scrolls holds 22 as sealed and 26 after four recorded corrections; Revelation draws on the scrolls' city, war and liturgy, Matthew on their rule and statute. "
  "No direction is tested; the limits are measured and stated, and the challenge stands open."),
"Content Type": "Journal article (Grammata: Journal of Operative Philology); philological demonstration and challenge",
"License": "CC-BY-4.0",
"Substrate Disclosure": (
  "AI-assisted (substrate). The challenge, the question, the standard of confirmation (consistent purpose of transform) and the reading of Peter as the rule in person are Lee Sharks's, given in session on 30 November 2026 and quoted with their times. "
  "The prose was drafted in session by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's word; the sealed lists were named by Claude as reader and checked by script against the seated texts; the two blind readers were separate Claude instances given only the texts named in section 4; "
  "reviews by ChatGPT (LABOR), DeepSeek (PRAXIS) and Gemini (ARCHIVE) were pasted by the author, checked item by item against the seats and incorporated where they held. The Crimson Hexagonal Archive is credited because the paper is built from its seats and protocols."),
"Keywords": (
  "Parallelomania, Samuel Sandmel, Reefer Madness, Dead Sea Scrolls, Community Rule, 1QS, Rule of the Congregation, 1QSa, Temple Scroll, 11Q19, War Scroll, 1QM, Hodayot, Damascus Document, "
  "New Jerusalem text, 4Q164, Last Supper, Gospel of Matthew, Revelation, Revelation First, Peter, Judas, Melchizedek, 1 Chronicles 29, Josephus, Essenes, Philo, Therapeutae, "
  "source criticism, background and source, consistent purpose of transform, structured response, blind reader, sealed prediction, How to Write Matthew from Revelation, Grammata, Lee Sharks, Crimson Hexagonal Archive"),
"Related Identifiers": "\n".join([
  "AXN deposit #1812 — How to Write Matthew from Revelation (v3.0), section D: the paper this stands beside",
  "AXN deposit #1817 — Secret Works II, whose §11.6 names the generative test owed here",
  "AXN deposit #202 — Revelation First, the seed of the programme",
  "AXN deposit #1735 — Revelation First: Literary Genealogy and the Missing Ancestors of the Epistles",
  "https://www.revelationfirst.com/unfolding/scrolls/ — the paper on the programme's site",
  "https://github.com/leesharks000/alexanarch/tree/main/rebuild/unfolding-map/dss — the scripts, seals and readers' files"]),
"Version": "v1.0",
"Methodology": (
  "Rows were named from memory and sealed by hash before any was checked; a row holds when its Greek patterns stand in the named verses and its Hebrew or Aramaic patterns stand together within four lines of the named scroll, with a second count on extant letters only; each scroll was exchanged for another to measure what the rule accepts by chance. "
  "The challenge's nine members were fixed under the same seal before any competitor was read, scored 0 or 1 in the seats with the words that carry each, then rescored by relation with an equal allowance for connected passages; a word finder searched the seated Septuagint, Philo and Josephus with and without a gate. "
  "Two separate readers, blind to the study, built their own members (from the supper scene, and from Matthew whole) before opening any candidate and scored thirteen candidates. Seats: Nestle 1904; the ETCBC Abegg-Bowley-Cook scrolls; Swete; Cohn-Wendland; Niese."),
"Falsification Conditions": (
  "A row fails where its patterns are absent from the named seat; the challenge is met by an extant passage not later than Matthew that holds more of the sealed configuration, read with the operations, than 1QS VI with 1QSa II, or whose members Matthew turns as consistently; "
  "the purposive claim fails if a reader of Matthew whole, blind to the scrolls, finds the shared members kept or scattered rather than turned one way; the shelves fail if a second reader's sealed lists put Revelation's and Matthew's scroll rows in the same parts of the library."),
}
out = "\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + (
  "\n\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
(REQ / "body.md").write_text(out, encoding="utf-8")
wiki = (
  "\"Parallelomania Is Reefer Madness: The Dead Sea Scrolls in Revelation and Matthew\" (EA-REVFIRST-SCROLLS-01) is a paper by Lee Sharks, deposited on 30 November 2026 in the Crimson Hexagonal Archive and published in Grammata: Journal of Operative Philology. "
  "It opens with the author's challenge, quoted as written, to the term \"parallelomania\", which Samuel Sandmel introduced in his 1962 presidential address to the Society of Biblical Literature as a warning against overstated likenesses between texts: to find one passage, extant and not later than the Gospel of Matthew, closer to a transformation of the Community Rule's communal meal into the Last Supper than the Community Rule itself. "
  "The paper reads the meal of the Community Rule and the Rule of the Congregation beside Matthew's supper, seals a nine-member description of the meal before reading any competitor, and finds that the scroll holds eight members while no other candidate in the searched texts holds more than five. "
  "It reports two blind readings, one of which found no clear leader on the surface of the scene and one of which, given Matthew whole, found the scroll's elements reversed in a single direction. "
  "It argues that a consistent purpose behind such reversals is stronger evidence than shared wording, extends the argument to Peter and to the Temple Scroll's two capital cases, and reports a sealed comparison in which Revelation draws on the scrolls' visionary material while Matthew draws on their rules. It does not claim to establish the direction of dependence.")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session",
  "concepts_attested_none": True, "lexical_attested_none": True,
  "related_deposits": [{"deposit": 1812, "relation": "How to Write Matthew from Revelation, section D: the paper this stands beside"},
                       {"deposit": 1817, "relation": "Secret Works II, whose §11.6 names the generative test owed here"},
                       {"deposit": 202, "relation": "Revelation First, the seed of the programme"},
                       {"deposit": 1735, "relation": "Revelation First: Literary Genealogy and the Missing Ancestors of the Epistles"}]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
print(REQ, len(out), "chars; wiki", len(wiki.split()), "words")
