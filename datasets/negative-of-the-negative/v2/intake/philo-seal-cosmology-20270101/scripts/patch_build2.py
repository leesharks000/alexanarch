"""Second one-time patch of build_row.py: the row-object blocks for philo-seal-cosmology (line numbers after
patch_build.py). Kept beside the build for provenance.   /tmp/py312/python3 -I patch_build2.py"""
import pathlib
P = pathlib.Path(__file__).resolve().parent / "build_row.py"
L = P.read_text(encoding="utf-8").split("\n")
B = {}

B[(376, 410)] = '''card_rail = [{"n": i + 1, "site": c["site"], "title": None, "snip": None, "chip": ch, "position": pos, "source": sid}
             for i, (c, ch, pos, sid) in enumerate(zip(eT["cite_list"], CHIPS,
                 ["after the paragraph on the two-stage creation (T1-3, T1-4)", "after the paragraph on the Logos as the archetypal seal (T1-5, T1-6)", "after the paragraph on creation without diminishment (T1-7)"],
                 ["B1", "B2", "B3"]))]
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 3,
       "words_note": f"{t_words} words in the answer body with its closer (regex {WRE}; the bracketed header and the chip lines excluded); three chips, each a site label with a count (B1–B3); no source named in the body",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": ADDRESS, "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T, "matches_registry_note": reg_sha_ok,
                                      "note": "the registry's note: 'location line removed'; the paste's footer location line was cut at intake (no location personalization in the answer or the results; this T is not among the three seated with personalization cut)"},
                        "ranked_results": {"path": INR + "sources/O-ranked-results-20270101.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste from 'Ask anything' to 'More search results'"},
                        "words": t_words, "cards": 3, "chips": CHIPS, "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Philo's seal cosmology",
        "genre": "knowledge object, equal case (ρ = extends), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings and grades, the Capture Registry's findings, a named scholar's reading); the wiki layer (§4.14): headings and forms by paragraph group, embedded links to the field's sources and the seated texts, images from Wikimedia Commons where their file pages could be read",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko,
        "sections": ko_sections, "images": IMAGES,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "one claim space (§4.7): the entity's dependency order, the author and method, the two-stage creation, the archetypal seal, the impressions, the powers, the soul and the law, the texts (a list), then the archive's reading, its junction, its extension along Philo's vocabulary, its grades and limits, and the reception; field and archive claims ordered together by dependency and genealogy"},
          {"act": "definition composed from both ledgers", "sentences": [1], "claims": ["F4", "F5", "F14", "F22", "D1484-02"], "note": "the field's doctrine and the archive's reading in one sentence (§5.8)"},
          {"act": "common ground stated", "sentences": [4, 37], "claims": ["F7", "D1836-01", "D1866-01", "D1866-06"], "note": "the Jewish Timaeus held by the field and the archive; Plant. 18 and Migr. 103 in the field's texts and in the archive's readings"},
          {"act": "an unlocated quotation located", "sentences": [27, 34], "claims": ["F36", "D1484-07"], "note": "#1484 §IV quotes Philo's gloss without a locus; the field's seated text holds it at Sacr. 65"},
          {"act": "the archive's grades composed", "sentences": [36, 41, 42, 43], "claims": ["D1484-03", "D1484-10", "D1484-15", "D1757-04", "D1458-02"], "note": "force unchanged (§0.10)"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"D1484-01": "O_leg (quoted)", "F2": "snippet only (PDF refused)", "F3": "snippet only (page refused)", "D1484-09": "self-description (not settled)", "D1812-02": "a reading, with no count behind it (D1812-03)"},
                 "conflicts": [], "cuts": []},
        "governing_question": "what Philo's seal cosmology is as the field holds it (the doctrine in Philo's texts and the reference literature: the two-stage creation, the Logos as the archetypal seal, the impressions, the powers, the soul and the law) and what the archive adds on it (the die made cosmology, the junction with On the Sublime, the coin and the receiver), at the archive's own grades; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Philo's seal cosmology", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\\""} for s in cap_slugs]),
          "note": "L(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}'''

B[(413, 413)] = '''row["objects"]["P"]["entity"] = f"Composed in one claim space (equal: ρ = extends): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried, composed as received."'''
B[(417, 417)] = '''row["objects"]["P_B"]["entity"] = "the field's entity: Philo's doctrine of the archetypal seal as Philo's texts and the reference works hold it"'''

B[(424, 438)] = '''row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; three chips, each a site label with a count; B_D = B1, McIver 1988, readable as its landing page and its ranked snippet, the PDF refused; B2, Brill, title-only and unreadable; B3, Wikipedia 'Philo', refused and standing as its ranked snippet): "
             "composed at the cards' grain: the harmony of the Hebrew scripture and Greek philosophy (F3, as 'Blending Middle Platonic philosophy with the Genesis creation narrative'), and the cosmology as the frame (F1). "
             "Available, not composed: McIver's thesis, cosmology as the key to the whole thought-world (F1 at its grain), and its basic aspects, creation and God's nature (F2). "
             "Composed beyond the readable B_D, at grain: the whole doctrine (T1-2 to T1-10), the two-stage creation, the architect, the Logos as the idea of ideas and the archetypal seal, the wax, the seal that stamps without loss, the soul stamped by the Logos and the powers as seals; B_R holds each of these (the seated texts and the IEP and SEP), and B_R never shows what the composition had (§0.3). "
             "Force raised: the Torah as 'the written imprint of this same cosmic seal' (T1-9), where the field holds the law of Moses as the Natural Law or its image, without a seal (F34); the surviving seal of a single physical seal composed as God's undiminished essence (T1-7), where Philo's seal-image is of the powers (F24) and the IEP's endurance is of the Forms (F23). "
             "Only in the transcript: 'without directly mixing with matter'; the elements and 'the concentric celestial spheres' as what the powers stamp. "
             "Content replaced by use: the closing offer of focus areas (T1-11)."),
 "T_vs_LB_reading": "Read against its disclosed sources, the composition carries the doctrine at a grain none of its readable chips holds, and its grain is the grain of Philo's texts and the two encyclopedias (B_R): the two-stage creation, the idea of ideas, the seal and the wax, the powers. Two of its statements go past every field source ledgered: the Torah as the seal's written imprint, and the seal's endurance made God's.",
 "LB_vs_LBA": "Admission adds, in one claim space: the reading of the doctrine as the station at which the Logos 'becomes the seal by which the world is stamped' (#1484 §0), the die of the world at which the Greek critic's stamp and the Hebrew scripture's word are one system (#1484 §IV, §VII; #1757 §5.9; #1765); its junction with On the Sublime, the seal as that treatise's ἀποτύπωσις at the scale of Genesis and Philo's gloss λέγων ἅμα ἐποίει as the withheld-executor construction from the divine side, the gloss located by the field's seated text at Sacr. 65, the pathway to the treatise left conjectural (#1484 §IV; #1757 §5.10); the extension along Philo's own coin-and-stamp vocabulary to the receiver of the impress (#1866 §7a–§7b; #1812; #1853), with the bridge from Philo to the Apocalypse an argued dependence (#1757); the reading's grades, the interpretive ring, three strata, falsified at each named text (#1484 §0, §IV, Falsification Conditions); its limits as a model of transmission (#1458 XI.2; #1866 7b.1); the archive's count of the seal family in twelve treatises (#1486); and the reception at the entity's address and earlier (#1611; CAP-1 to CAP-4). Not surfaced: every deposit; no ranked result is the archive's. The field's claims are carried whole, each composed as received.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["available, not composed (F1 at its grain, F2)", "composed beyond the readable B_D at grain, held in B_R (T1-2 to T1-10)", "force raised (T1-9 the Torah as the seal's written imprint; T1-7 the seal's endurance made God's)", "only in the transcript (T1-1 'without directly mixing with matter'; T1-10 the elements and the celestial spheres)", "content replaced by use (T1-11)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "no ranked result held by the archive or the entity's own site (B_O: no 'ranked, not composed' finding, v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "shape": "In #308's vocabulary: C_norm at grain (the received doctrine composed whole, its place as the archive's station absent); described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B3 (B1 as its landing page and snippet, B2 unreadable, B3 as its snippet); B4–B7 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}'''

B[(441, 446)] = '''row["ontology"]["E_F"] = {"type": "C (a received locus: a doctrine of Philo of Alexandria's cosmology)",
    "definition": "Philo of Alexandria's account of creation (De opificio mundi 16–25 and elsewhere): God, as an architect, first stamps out the intelligible world as the model of the visible one and establishes it in the Logos (B5, B7); the intelligible world is the Logos of God and the archetypal seal, the idea of ideas by which God stamped the world (Opif. 24–25; Migr. 103; B4, B7); the ideas are the seals of sensible things and leave impressions on unformed matter, the Forms enduring when the impressions perish (B4, B7); the powers of God, identified with the Forms, are like seals that stamp without loss (Spec. 1.47–48; B4, B5, B7); the rational soul is a coin struck with God's seal whose impress is the Logos (Plant. 18; B7); the law of Moses the Natural Law or its image (B5); De opificio a Jewish Timaeus (B5); whether matter preexisted not clearly stated (B4); Philo a Hellenistic Jewish philosopher of Alexandria (c. 20 BCE – c. 50 CE) who harmonized the Torah with Greek philosophy by allegory (B3, B4, B6); cosmology read as the key to Philo's thought (B1)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same doctrine with its defining papers admitted: the station at which the Logos 'becomes the seal by which the world is stamped' (#1484 §0), the die of the world at which the Greek critic's stamp and the Hebrew scripture's word are one system, the Logos as the seal, creation as impression, the world as filled form (#1484 §IV, §VII; #1757 §5.9, 'Philo: the die made cosmology'), joined to On the Sublime at the fiat, the pathway left conjectural (#1484 §IV; #1757 §5.10), extended along Philo's coin-and-stamp vocabulary to the receiver of the impress (#1866 §7a–§7b; #1812; #1853); held in the interpretive ring, 'Strong, and readings', falsified at each named text (#1484 §0, Falsification Conditions)",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in cap_slugs]}'''

B[(459, 468)] = '''row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3"], "body_named": [], "own_pages": [], "reference_works": ["B4", "B5"], "wikipedia": ["B3"], "wikidata": ["B6"], "census_third_party": [], "seated_originals": ["B7"],
 "unreachable": ["B3"], "title_only": ["B2"], "snippet_only": ["B1", "B3"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "article 'Philo' (the card B3, identified by the ranked result of the same site, B_O n=5): the rendered page and the raw wikitext each refused once, HTTP 429 ('Too many requests'), not retried by another route; its ranked snippet stands as its text. Wikidata read (Q189597).",
 "own_pages_note": "the entity has no site of its own; the archive's reading has its defining paper's record page (https://www.alexanarch.org/s/records/1484/) and the seated Philo (https://www.alexanarch.org/s/records/1505/), neither surfaced by T nor ranked beneath it",
 "images": {"rule": "v0.11 draft §4.14: openly licensed or public-domain files on Wikimedia Commons only, author and licence read from the file page itself; if the page cannot be read, the image is left out",
            "placed": IMAGES, "tried": IMAGE_TRIES},
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The paste lists nine ordinary results beneath the Overview after 'Ask anything', with a question strip after the second (saved as sources/O-ranked-results-20270101.txt); the registry's organic_results carry eight of them (the Medium essay, n=3 here, is not among them). None is the archive's or the entity's own, so no result is typed 'ranked, not composed' (v0.11 §6.2). Four carry the page's 'Missing: seal' notice. Three are carried once in the field's pools: the Andrews PDF (B1) and Wikipedia (B3) in B_D, the SEP (B5) and the IEP (B4) in B_R.",
                 "results": B_O}}'''

B[(469, 479)] = '''row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}, its sha256 as the registry's note records: {reg_sha_ok}) saved beside it. The registry's note records the paste's location line removed at intake; the paste carries no location personalization in the answer or the results (this T is not one of the three seated with personalization cut).",
 "T chosen by the brief's rule: every Capture Registry entry whose q names the entity or its addresses was read (q matching Philo with seal, σφραγ-, sphragis, cosmolog- or Logos, or sphragis alone, case-insensitive; six entries), with the v1 row's measured address added by addr_id (ADDR-a6d8be691de9) and the corpus's Philo questions of 26 and 30 December added by reading. The only composition at the entity's own address, \\"Philo's seal cosmology\\", is T, run by the operator 2027-01-01 for this row.",
 "Earlier epoch in which the v1 row measured the entity (recorded, not T): omega-erratum-exact-title-aio-20260914 (OBS-f203d2097de5, ADDR-a6d8be691de9), the defining paper's exact title, where the Overview composed the paper from its title's nouns and the seal was left out (v1 measured_untied, composed_sort 'omitted'; #1611's row, 'absent'); ledgered as CAP-2.",
 "Other addresses read, not aligned: the corpus's legacy of Philo on Google AI Overview (corpus-carry-legacy-philo-aio-20261226, CAP-3: 'the stamping Logos' carried with #1866 and #1762); what the corpus receives from Philo on ChatGPT (corpus-receive-from-philo-chatgpt-20261226, CAP-4); what the archive as compositional practice receives from Philo on ChatGPT (archive-compositional-practice-from-philo-of-alexandria-chatgpt-20261230: #1866, #1762, #152, #1709 at grain; the seal not among its findings); the In the Midst of the Seven titles on Google AI Overview (midst-of-the-seven-title-aio-20261115; midst-of-the-seven-v14-title-aio-20261225) and its arguments on ChatGPT (midst-of-the-seven-arguments-chatgpt-20261111; in-the-midst-of-the-seven-1866-ask-chatgpt-20261222), whose findings bear on the Quis heres lampstand and Ἀνατολή and not on the seal.",
 "Neighbour rows: /non/the-logos/ (the Logos, whose Philo sense carries Opif. 25), /non/longinus-on-the-sublime/ (the treatise of the junction), /non/sappho-31/ (the chain's founding document), /non/book-of-revelation/, /non/omega-erratum-title/ (the defining paper's own row); and the rows of this batch composed in parallel: /non/genesis-fiat/, /non/longinus-peri-hypsous-9-10/, /non/revelation-white-stone/, /non/catullus-51/.",
 "Capture-record findings (report only; not fixed): (1) the entry philo-seal-cosmology-bare-aio-20270101 carries eight organic_results; the paste lists nine, and the Medium essay by Jeff Barlatier ('The Rulers and Government of the Cosmos: Philo's Vision of Yahweh's Order'), third in the paste, is not among them. (2) Its organic_results give the Andrews result's title as 'PDF' and fold the true title into the snippet; the paste's title line is '\\"cosmology\\" as a key to the thought-world of phil0 of alexandria1'. (3) Its per_note and findings are consistent with the paste and with #1484.",
 "Field notes (report only): the Andrews University PDF refused the row's agent (HTTP 403, a bot check) after the landing page was read; Wikipedia's 'Philo' refused both requests (HTTP 429); Wikimedia Commons refused the image file pages on every route tried (HTTP 429 to the row's agent; the fetch tool reported the pages unreachable), so no image was placed; none was retried by another route. The SEP's opening places Philo 'in the first half of the first century BCE', where its own §1.1 gives the consensus 'between the end of the first century BCE and the middle of the first century CE' (F5, the latter, is ledgered).",
 "#1484 §IV quotes Philo's gloss ὁ θεὸς λέγων ἅμα ἐποίει without a locus; the seated De sacrificiis Abelis et Caini 65 holds it verbatim (F36). Reported for the paper's apparatus; nothing changed.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]'''

B[(480, 491)] = '''row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, BRIEF-NEW-ROWS-20270101-WAVE2.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, BRIEF-NEW-ROWS-20270101-WAVE1.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md (Compose)", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "not read whole in this pass: its sections applied through the briefs and the nearest finished rows (the-logos, heteronymy-dodecad), whose shapes this row mirrors"},
 {"what": "nearest rows", "file": "rows/the-logos.json (scripts, shape, the Philo sense), rows/heteronymy-dodecad.json (shape)", "read": "the-logos intake scripts whole; top-level keys and KO shapes"},
 {"what": "the renderer", "file": "scripts/build_non.py", "read": "the wiki-layer functions (ko_sentence_html, ko_figure, ko_body)"},
 {"dep": 1484, "file": "data/texts/AXN-05FF-text.md", "read": "whole"},
 {"dep": 1757, "file": "data/texts/AXN-0C62-text.md", "read": "§5.8–§5.10 (the stations and the bridges) and the candidate sentences"},
 {"dep": 1866, "file": "data/texts/AXN-0E66-text.md", "read": "§7a.2–§7b.5 and the candidate sentences"},
 {"what": "the other admitted deposits", "file": "#1458 XI.1–XI.3, #1486 (the Corpus A census), #1611 §3 (the row table), #1765 I, #1812 VI.6–VI.6b, #1836 (the tradition before its names), #1853 3.1–3.1.1", "read": "at the sections named"},
 {"what": "the seated Philo", "file": "data/corpora/philo/text/ (tlg001, tlg004, tlg010, tlg014, tlg024)", "read": "the sections quoted, and every σφραγ- occurrence in De opificio mundi and De specialibus legibus"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "T whole (transcript, raw paste, organic_results, analysis, findings); the entries named in notes at reading, analysis and findings"},
]'''

B[(507, 507)] = ''' "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
 "4.14 wiki layer": {"rule": "sections, links (exact substrings), images (Commons, licence read from the file page)", "sections": len(ko_sections), "links": sum(len(s_.get("links") or []) for s_ in ko), "link_substring_failures": link_fail, "images": len(IMAGES), "breach": bool(link_fail)},'''

B[(510, 516)] = '''row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cD)} D sentences in {READING['counts']['D_deposits']} deposits; ten were admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit (reasons by the reading rules recorded in the build script and listed in reading.json), without a whole-text reading of each; volume was not used as a ground of removal"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only (#1496 also at its Philo locus); none admitted"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#1484 read whole; #1757 and #1866 at the sections recorded; the other admitted deposits at their candidate sections"},
 {"rule": "brief: the specification read whole", "breach": True, "record": "#1726 (AXN-0B79) not read whole in this pass; applied through the briefs and the nearest finished rows"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]'''

B[(517, 520)] = '''row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments (B_O; §4.14, the wiki layer): equal case, ρ = extends, read from #1484 §0, §IV, §VII, n. 20, #1757 §5.9 and #1866 §7a.6; "
                              f"archive selected by D/R/O ({len(cD)} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), 10 deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at related addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: three chips, site labels only; one landing page and two snippets readable), B_R ({len(pools['B_R'])}: the IEP and SEP articles, Wikidata, the seated Philo) and B_O (9 ranked results and a question strip, recorded), "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")'''

B[(523, 525)] = '''row["open_procedure"] = ["§0.3 at a thin B_D: the composition's three chips are site labels, one unreadable and two refused, so T against L_F(B_D) measures almost nothing of the doctrine; whether the card's '+N' sources, not in the paste, should be sought by a second capture with the source panel expanded",
                         "§4.14: the images' licences could not be read (Wikimedia Commons refused); whether the row should carry image candidates by file name for a later session to read and place",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)"]'''


def apply(L, B):
    for (a, b) in sorted(B, reverse=True):
        L[a - 1:b] = B[(a, b)].split("\n")
    return L

L = apply(L, B)
P.write_text("\n".join(L), encoding="utf-8")
print("patched", len(B), "blocks")
