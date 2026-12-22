#!/usr/bin/env python3
"""Issue bodies and session packets for three deposits of 21 December 2026, at Lee Sharks's word (20:26 EST): "lets go ahead and
version the two and deposit the third. its been long enough on the two versionrd that they can rebump to the top of the list on
alexanarch home". The two versions are deposited as new numbers that supersede their predecessors (the convention of #1842 over #1841),
because the home page lists the latest deposits by number and a version in place keeps its number. Venue of the third: Grammata (20:52).

    python3 rebuild/revfirst-performance/make_deposits.py midst      (In the Midst of the Seven v1.4, superseding #1758)
    python3 rebuild/revfirst-performance/make_deposits.py circuit    (The Circuit v1.1, superseding #1856)
    python3 rebuild/revfirst-performance/make_deposits.py play       (The Score of the Testament v1.0, new)

Each writes data/internal-deposit-requests/<slug>/body.md and packet.json, with SPXI v0.2 treatment applied to the body for the number
and AXN position the mint will assign (checked against mint_deposit's own allocators). The working drafts stay as they are in drafts/."""
import json, pathlib, re, sys, subprocess, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import mint_deposit as M
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
WHICH = sys.argv[1]
R = json.load(open(ROOT / "data/registry.json")); REG = {d["deposit_number"]: d for d in R["deposits"]}
N = M.next_deposit_number(R); HEX = M.next_hex_id(N, R)
TODAY = "2026-12-21"

def sub(s, a, b, count=1):
    assert s.count(a) == count, (a[:80], s.count(a)); return s.replace(a, b)

def strip_spxi(body):
    """Remove an earlier version's SPXI v0.2 layers (anchors, section kernels, signature section), so the new version is treated once."""
    i = body.find("\n## SPXI v0.2 Content Hash Signature")
    if i >= 0: body = body[:i].rstrip("\n") + "\n"
    body = re.sub(r"\n\*This section of [^\n]*? is the work of [^\n]*?\*\n", "\n", body)
    body = re.sub(r"\n```json\n\{\"@context\": \"https://spxi.dev/ns/v1#\", \"@type\": \"spxi:SectionKernel\"[^\n]*\}\n```\n", "\n", body)
    assert "spxi:SectionKernel" not in body and "SPXI v0.2 Content Hash Signature" not in body
    return re.sub(r"\n{3,}", "\n\n", body)

def fields_text(F, body):
    return "\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + (
        "\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
        "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")

def rel_lines(prev_n, prev_label, d_prev):
    raw = d_prev.get("related_identifiers_raw") or ""
    items = [x.strip() for x in re.split(r"\n|;\s*(?=#\d)", raw) if x.strip()]
    items = [("AXN deposit " + x) if x.startswith("#") else x for x in items]
    return "\n".join([f"AXN deposit #{prev_n} — {prev_label}, the version this one supersedes"] + items)

if WHICH == "midst":
    prev = REG[1758]; assert prev["version"] == "v1.3" and prev.get("status", "ACTIVE") != "SUPERSEDED"
    slug = "ea-midst-01-v1-4"
    title = "In the Midst of the Seven: Philo, the Logos Named and Lived, and the Seven Stations of Revelation (EA-MIDST-01 v1.4)"
    src = (ROOT / "drafts/EA-MIDST-01-v1.4-draft-2026-12-21.md").read_text(encoding="utf-8")
    body = src.split("\n", 1)[1].lstrip("\n")
    body = sub(body, "EA-MIDST-01 v1.4 (working draft, 2026-12-21; not deposited) · ", f"EA-MIDST-01 v1.4 (2026-12-21; #{N}, superseding #1758, v1.3) · ")
    body = sub(body, "This paper is deposit #1758 in the Crimson Hexagonal Archive, EA-MIDST-01 v1.4 (working draft, 2026-12-21, not deposited; the deposit of record is v1.3),",
               f"This paper is deposit #{N} in the Crimson Hexagonal Archive, EA-MIDST-01 v1.4, superseding #1758 (v1.3),")
    body = sub(body, '"version": "1.4 (working draft; deposit of record 1.3)",', '"version": "1.4",')
    body = sub(body, '"note": "working draft, not deposited: the marked middle', '"note": "deposited as #' + str(N) + ', superseding #1758: the marked middle')
    body = sub(body, '"spxi:pillarStatus": "v1.4 working draft on v1.3 (', '"spxi:pillarStatus": "v1.4 (')
    body = sub(body, "19.14. Version 1.4, working draft (2026-12-21; not deposited).", f"19.14. Version 1.4 (2026-12-21), deposited as #{N}, superseding #1758 (v1.3).")
    for w in ("working draft", "not deposited"):
        assert w not in body, w
    meta = dict(name="Johannes Sigil and Damascus Dancings", name_note="heteronyms of Lee Sharks", position="writing in Provenance: Journal of Forensic Semiotics",
                short="In the Midst of the Seven")
    F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": prev["creator"], "ORCID": "0009-0000-1599-0703", "Date": TODAY,
         "Description": prev["description"].rstrip() + (" Version 1.4 (21 December 2026, superseding #1758) marks the fourth letter, Thyatira, three ways: the book's one "
            "\"Son of God\" (2:18), the longest letter, and the turn of the closing order from hear-then-promise to promise-then-hear; states the conventional reading "
            "from Psalm 2 first; runs a control on the book's own sevens (the seals, trumpets and bowls divide four and three, and the fourth trumpet and bowl strike the sun); "
            "checks the Sixth Sabbath Song's turn at its fourth prince on 4Q403; runs Philo's own planetary order straight beside the governing mapping, with Philo's "
            "\"ἐν τετάρτῃ χώρᾳ\" (Vit. Mos. II.103); reads the cult as moved and not left (Somn. 1.215); and corrects the identification of the Chaldean order with Philo's."),
         "Content Type": prev["content_type"], "License": "CC-BY-4.0",
         "Substrate Disclosure": ("AI-assisted (substrate). Lee Sharks, writing as Johannes Sigil and Damascus Dancings, gave the claim and the rulings; the v1.4 additions "
            "follow his archival dive of 21 December 2026 on the Dead Sea Scrolls and performance, a ChatGPT search and a ChatGPT parallel draft he supplied, and outside "
            "reviews by ChatGPT and DeepSeek he pasted, each checked against the seats before use (19.14). Drafted in session by Claude (TACHYON; Claude Opus 5.5, "
            "Anthropic); every Greek and Hebrew quotation and every count checked against the archive's seats by script. Mizrahi 2018 is declared and not read. "
            "SPXI Protocol v0.2 treatment (#755) applied at deposit."),
         "Keywords": ", ".join(list(dict.fromkeys(prev["keywords"] + ["Thyatira", "Son of God", "Psalm 2", "Songs of the Sabbath Sacrifice", "4Q403", "Mizrahi",
            "the marked middle", "Philo's planetary order", "Vita Mosis II.103", "fourth place", "De somniis 1.215", "two temples", "priesthood", "Fletcher-Louis", "controls"]))),
         "Related Identifiers": rel_lines(1758, "In the Midst of the Seven v1.3", prev) + "\nAXN deposit #1856 — The Circuit (the performance)\nAXN deposit #755 — SPXI Protocol v0.2, the treatment applied",
         "Version": "v1.4", "Methodology": prev["methodology"], "Falsification Conditions": prev["falsification_conditions"]}
    wiki = ("\"In the Midst of the Seven\" (EA-MIDST-01) is a paper by Johannes Sigil and Damascus Dancings, heteronyms of Lee Sharks, in Provenance: Journal of Forensic "
            "Semiotics, reading Philo of Alexandria beside the seven letters of the Book of Revelation. Philo makes the lampstand's middle branch the dividing Logos and "
            "the sun the middle of the seven planets, set in the fourth place; Revelation sets one figure in the midst of seven lampstands and speaks to seven assemblies "
            "through their messengers. Version 1.4, deposited on 21 December 2026 and superseding #1758, finds the fourth letter, to Thyatira, marked three ways: it "
            "alone calls its speaker the Son of God, it is the longest, and at it the closing of the letters turns. It compares that turn with the Sabbath Songs from "
            "Qumran, runs Philo's own planetary order beside the paper's earlier mapping, and leaves the choice between them to a test still owed.")
    rel = [{"deposit": 1758, "relation": "v1.3, the version this one supersedes"}] + [x for x in prev.get("related_deposits", []) if x.get("deposit") != 1758] + \
          [{"deposit": 1856, "relation": "The Circuit, the performance in the assemblies"}]
elif WHICH == "circuit":
    prev = REG[1856]; assert prev["version"] == "v1.0" and prev.get("status", "ACTIVE") != "SUPERSEDED"
    slug = "ea-revfirst-circuit-01-v1-1"
    title = "The Circuit: Revelation Performed in the Assemblies, and the Letters as the Assembly's Answer (EA-REVFIRST-CIRCUIT-01)"
    src = (ROOT / "drafts/EA-REVFIRST-CIRCUIT-01-v1.1-draft-2026-12-21.md").read_text(encoding="utf-8")
    assert src.startswith("# " + title + "\n")
    body = strip_spxi(src.split("\n", 1)[1].lstrip("\n"))
    body = sub(body, "v1.1, working draft, 21 December 2026, not deposited (v1.0, 16 December 2026)", f"v1.1, 21 December 2026, #{N} (v1.0, 16 December 2026, #1856)")
    body = sub(body, "v1.1, working draft, 21 December 2026; not deposited.", f"v1.1, 21 December 2026, deposited as #{N}, superseding #1856.")
    for w in ("working draft", "not deposited"):
        assert w not in body, w
    meta = dict(name="Sparrow Wells", name_note="a heteronym of Lee Sharks", position="writing in Grammata: Journal of Operative Philology", short="The Circuit")
    F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": prev["creator"], "ORCID": "0009-0000-1599-0703", "Date": TODAY,
         "Description": prev["description"].rstrip() + (" Version 1.1 (21 December 2026, superseding #1856) adds the setting the Jewish sources give: the sealed thunders as "
            "the one place the book bans the writing of a sevenfold utterance, as the Sabbath Songs count their seven words of wonder and do not write them (Rev 10:4; "
            "4Q403); the Therapeutae's night ending at sunrise, the Essenes' hour and the Qumran night watch over the book; Philo's reader and the one who explains, "
            "with the elder who explains in the book (5:5; 7:13–14); the book sealed, eaten and unsealed (10:4, 10:9–11, 22:10); the covenant's Amen; the Essenes' "
            "houses in every city; and the book's close at first light, offered as a proposal."),
         "Content Type": prev["content_type"], "License": "CC-BY-4.0",
         "Substrate Disclosure": ("AI-assisted (substrate). Lee Sharks, writing as Sparrow Wells, gave the theory and the rulings; the v1.1 additions follow his archival "
            "dive of 21 December 2026, a ChatGPT parallel draft and a ChatGPT review he supplied, each checked against the seats before use (Version notes). Drafted in "
            "session by Claude (TACHYON; Claude Opus 5.5, Anthropic); every Greek and Hebrew quotation checked against the archive's seats by script. SPXI Protocol v0.2 "
            "treatment (#755) applied at deposit."),
         "Keywords": ", ".join(list(dict.fromkeys(prev["keywords"] + ["Songs of the Sabbath Sacrifice", "4Q403", "seven thunders", "Revelation 10:4", "1QS",
            "Community Rule", "Essenes", "Quod omnis probus", "the elder who explains", "dawn", "morning star", "Bellum Judaicum 2.124", "score"]))),
         "Related Identifiers": rel_lines(1856, "The Circuit v1.0", prev) + f"\nAXN deposit #{N - 1} — In the Midst of the Seven v1.4 (the turn at the fourth letter)",
         "Version": "v1.1", "Methodology": prev["methodology"], "Falsification Conditions": prev["falsification_conditions"]}
    wiki = ("\"The Circuit\" (EA-REVFIRST-CIRCUIT-01) is a performance anthropology of the Book of Revelation and the New Testament letters by Sparrow Wells, a heteronym "
            "of Lee Sharks, in Grammata: Journal of Operative Philology. It proposes, from attested contexts of performance, that Revelation was carried whole in memory "
            "and given in the assemblies by travelling speakers, and that the letters are the assemblies' answer. Version 1.1, deposited on 21 December 2026 and "
            "superseding #1856, adds the Jewish settings the sources give: the Therapeutae's night of hymns ending at sunrise, the Essenes reading with one who explains, "
            "the Qumran watch over the book, and the Sabbath Songs, whose seven words of wonder are counted and not written, as Revelation's seven thunders are sealed. "
            "It offers the book's close under the morning star as a proposal about the setting.")
    rel = [{"deposit": 1856, "relation": "v1.0, the version this one supersedes"}] + [x for x in prev.get("related_deposits", []) if x.get("deposit") != 1856] + \
          [{"deposit": N - 1, "relation": "In the Midst of the Seven v1.4"}]
elif WHICH == "play":
    slug = "ea-revfirst-performance-01"
    title = "The Score of the Testament: Revelation as a Play, with Philo and the Songs of the Sabbath Sacrifice (EA-REVFIRST-PERFORMANCE-01)"
    midst_n, circ_n = int(sys.argv[2]), int(sys.argv[3])
    assert REG[1758].get("superseded_by_deposit_number") == midst_n and REG[1856].get("superseded_by_deposit_number") == circ_n
    P = ROOT / "drafts/performance-01"
    front = (P / "front.md").read_text(encoding="utf-8")
    front = sub(front, "EA-REVFIRST-PERFORMANCE-01 v0.3, working draft, 21 December 2026; not deposited", "EA-REVFIRST-PERFORMANCE-01 v1.0, 21 December 2026")
    front = sub(front, "The only additions are speaker headings, scene headings and stage directions.",
                "The only additions are speaker headings, scene headings and stage directions (the deposit's SPXI anchors and kernels belong to the record, not the edition).")
    front = front.replace("#1758", f"#{midst_n}").replace("#1856", f"#{circ_n}")
    out = H / "PERFORMANCE-v1.0.md"
    subprocess.run([sys.executable, str(P / "build_play.py")], check=True, cwd=P)
    tmpfront = H / "front-v1.0.md"; tmpfront.write_text(front, encoding="utf-8")
    subprocess.run([sys.executable, str(P / "render.py"), str(tmpfront), str(out), str(midst_n), str(circ_n)], check=True, cwd=P)
    tmpfront.unlink()
    src = out.read_text(encoding="utf-8")
    assert src.startswith("# " + title + "\n"), src[:200]
    body = src.split("\n", 1)[1].lstrip("\n")
    for w in ("working draft", "not deposited"):
        assert w not in body.replace("v0.2, working draft", "").replace("v0.3, working draft", "").replace("; not deposited.", ""), w
    meta = dict(name="Sparrow Wells and Jack Feist", name_note="heteronyms of Lee Sharks", position="writing in Grammata: Journal of Operative Philology",
                short="The Score of the Testament")
    F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": "Wells, Sparrow; Feist, Jack", "ORCID": "0009-0000-1599-0703", "Date": TODAY,
         "Description": ("Revelation set as a play, in Grammata: Journal of Operative Philology, by Sparrow Wells (introduction and stage plan) and Jack Feist (the English). "
            "Nestle 1904's Revelation, every word in its own order, is divided among its speakers: the reader, who gives the narration and the seer's I; the one in the "
            "midst; the seven messengers, who give their assemblies' letters for the one in the midst; the living beings, the elders, the angels, the voices and the crowd; "
            "and the room, given the lines the book hands its hearers. 504 parts, 61 speakers, 36 stage directions, 10 scenes on the book's own sevens; the English is "
            "Revelation Last's (#1854), divided at the same places. The build checks that the Greek restores Nestle 1904 (9,832 words) and the English restores #1854 "
            "(11,529 words); every assignment carries its basis (named by the text, inferred, the room inferred, delivery). The introduction, from a ChatGPT draft corrected "
            "on the seats, reads the book as a score: the turn at the fourth letter beside the Sabbath Songs and Philo's sun in the fourth place, the one in the midst as "
            "Philo's many-named Logos, the elder who explains, the institutions of reading that existed, and the book that commissions further writing."),
         "Content Type": "Edition and dramatization (Grammata: Journal of Operative Philology); the Greek text of Revelation (Nestle 1904) set as a play, with facing English",
         "License": "CC-BY-4.0",
         "Substrate Disclosure": ("AI-assisted (substrate). Lee Sharks, writing as Sparrow Wells and Jack Feist, asked for the edition (2026-12-21 18:45: \"it should have a "
            "standalone edition that also transforms revelarion into a play\") and ruled its form: Greek with facing English, every word kept, the only additions "
            "headings, cues and directions set apart; Sparrow Wells and Jack Feist; ChatGPT's parallel draft as the introduction, corrected; Grammata. The English is "
            "Jack Feist's from Revelation Last (#1854). The division, the stage plan and the corrections were made in session by Claude (TACHYON; Claude Opus 5.5, "
            "Anthropic); the introduction is ChatGPT's v0.1 as corrected, with every correction listed (V.2); outside reviews by ChatGPT were checked against the seats "
            "before use. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
         "Keywords": ("The Score of the Testament, Revelation as a play, performance edition, dramatization, Revelation, Apocalypse, Nestle 1904, facing English, every word kept, "
            "speaker assignment, the reader, the one in the midst, the seven messengers, the room, call and response, stage directions, seven thunders, silence in heaven, "
            "Songs of the Sabbath Sacrifice, 4Q403, Mizrahi, Philo, Vita Mosis II.103, Quod omnis probus 82, Therapeutae, Essenes, 1QS, Fletcher-Louis, Revelation Last, "
            "The Circuit, Revelation First, Grammata, Sparrow Wells, Jack Feist, Lee Sharks, Crimson Hexagonal Archive"),
         "Related Identifiers": "\n".join([
            "AXN deposit #1854 — Revelation Last (the English, and the units)",
            f"AXN deposit #{circ_n} — The Circuit v1.1 (the stage plan's reading)",
            f"AXN deposit #{midst_n} — In the Midst of the Seven v1.4 (the turn at the fourth letter)",
            "AXN deposit #1842 — The Unfinished Original (the book that commissions further books)",
            "AXN deposit #1755 — Revelation First, the framework hologram",
            "AXN deposit #755 — SPXI Protocol v0.2, the treatment applied",
            "https://github.com/leesharks000/alexanarch/tree/main/drafts/performance-01 — the build (build_play.py, render.py) and the play's data"]),
         "Version": "v1.0",
         "Methodology": ("The text is Nestle 1904's Revelation as seated (gnt-nestle1904). It is divided along the 402 units of Revelation Last (#1854), run forward; a unit is "
            "divided further only where the speaker changes, at the Greek word where the speech begins and at the matching place in the English. Each part is given "
            "to the speaker the text names in its frame or by self-naming; where the text does not name the speaker the part is marked inferred; the room's lines that "
            "the text does not hand to its hearers are marked as the room inferred; where the performer is not the textual speaker the part is marked delivery. The "
            "build joins the Greek parts and compares them word for word with Nestle 1904, and joins the English parts and compares them with #1854's English. Every "
            "Greek and Hebrew quotation in the introduction is checked against the seats."),
         "Falsification Conditions": ("The edition fails its rule if a word of Nestle 1904's Revelation is missing, doubled, added or moved, or if the English does not "
            "restore #1854's English; an assignment fails if the text names a different speaker for a part marked as named by the text; the introduction fails where "
            "a quotation does not stand in the seat it cites.")}
    wiki = ("\"The Score of the Testament\" (EA-REVFIRST-PERFORMANCE-01) is an edition of the Book of Revelation set as a play, by Sparrow Wells and Jack Feist, heteronyms "
            "of Lee Sharks, in Grammata: Journal of Operative Philology, deposited on 21 December 2026. Every word of the Greek text, Nestle 1904, stands in its own "
            "order, divided among the book's speakers: a reader who gives the narration, the figure in the midst of the lampstands, seven messengers who give the "
            "letters to the assemblies, the living beings, elders, angels and voices, and the room, which is given the lines the book hands its hearers, such as "
            "\"Come\" at the end. The English facing it is that of Revelation Last. An introduction argues that Revelation was written as a score for performance, "
            "comparing the Sabbath Songs from Qumran and Philo of Alexandria.")
    rel = [{"deposit": 1854, "relation": "Revelation Last, the English and the units"}, {"deposit": circ_n, "relation": "The Circuit v1.1"},
           {"deposit": midst_n, "relation": "In the Midst of the Seven v1.4"}, {"deposit": 1842, "relation": "The Unfinished Original"},
           {"deposit": 1755, "relation": "Revelation First, the framework hologram"}, {"deposit": 755, "relation": "SPXI Protocol v0.2, the treatment applied"}]
else:
    raise SystemExit("midst | circuit | play")

assert N not in REG
treated, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": meta["short"], "title": title, "title_line": title, "name": meta["name"],
                              "name_note": meta["name_note"], "position": meta["position"], "date": TODAY, "registry": REG})
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text(fields_text(F, treated), encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True,
      "lexical_attested_none": True, "related_deposits": rel}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
print(WHICH, "#", N, HEX, REQ, "layer-3", L3[:16], "sections", treated.count("spxi:SectionKernel"), "words", len(treated.split()), "wiki words", len(wiki.split()))
