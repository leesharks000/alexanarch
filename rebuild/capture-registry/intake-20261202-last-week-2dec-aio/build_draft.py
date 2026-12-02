#!/usr/bin/env python3
"""Draft for the Google AI Overview capture of 2026-12-02 (the last week through 2 Dec 2026, one answer), received 08:57 EST as an attachment
("while we wait"). Every quoted span is asserted present in the paste; every record it names is checked against data/registry.json and the
Capture Registry here.
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261202-last-week-2dec-aio/last-week-living-body-2dec-aio-20261202.json --seat"""
import json, re, hashlib, pathlib, subprocess
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
RAW = (H / "run-last-week-2dec-aio.txt").read_text(encoding="utf-8")
SLUG = "last-week-living-body-2dec-aio-20261202"
Q = "Read the last week of work on alexanarch.org through 2 Dec 2026 as a living body of thought. Ground in reading, archival context and historical import."
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
assert not any((e.get("q") or "") == Q for e in CAPS.values())   # NEW address (the string names its end date)
assert RAW.count(Q) == 2   # the query doubled in the paste, as the Overview echoes it
a = RAW.rindex(Q) + len(Q); z = RAW.index("AI responses may include mistakes.")
ANS = RAW[a:z].strip()
def has(s): assert s in RAW, s; return s
# ---------- the checks ----------
home = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", (ROOT / "index.html").read_text(encoding="utf-8")))
assert "870" in home and "1,817" in home
RETIRE = [m for d in REG.values() for m in (d.get("modifications") or []) if m.get("was") == "MINTED_UNREVIEWED" and m.get("field") == "status"]
assert RETIRE and all(m["date"] == "2026-08-04" and m["now"] == "ACTIVE" for m in RETIRE) and "MINTED_UNREVIEWED false on a 100%-audited corpus" in RETIRE[0]["reason"]
assert not any(d.get("status") == "MINTED_UNREVIEWED" for d in REG.values()) and "MINTED_UNREVIEWED" not in home
N_RETIRED = len(RETIRE)
assert has("a public status (MINTED_UNREVIEWED) awaiting community reading")
v944 = json.loads(subprocess.run(["git", "-C", str(ROOT), "show", "d070323dbe:data/EA-WG-CAPTURES-01.json"], capture_output=True, text=True, check=True).stdout)
N_ADDR = len(v944["entries"]); N_OBS = sum(max(1, len(x.get("observations") or [])) for x in v944["entries"])
assert v944["version"] == "12.944" and (N_ADDR, N_OBS) == (1348, 1567)
assert has("v12.944 on December 1, 2026) tracking 1,348 semantic addresses and 1,567 machine-reception observations")
r1810 = REG[1810]; assert r1810["axn"].startswith("AXN:0D7C.GENERATIVE") and "SEVP-VAL-003" in r1810["description"]
assert "Rex Fraction, Lee Sharks, Johannes Sigil, Damascus Dancings and Sen Kuro" in r1810["description"] and "#1621" in r1810["description"]
assert has("Rex Fraction, Lee Sharks, Johannes Sigil, Damascus Dancings, and Sen Kuro") and has("(\"Revelation First,\" #202)")
assert "the Apocalypse of John was the earliest document composed within what became the New Testament" in REG[202]["description"]
assert has("argues that the Apocalypse of John is the earliest-composed book of the New Testament rather than the last")
r1809 = REG[1809]; assert r1809["axn"].startswith("AXN:0D7B.COMPOSITIONAL") and "New Human 2 on 25 November 2026" in r1809["description"]
c1128 = CAPS["la-la-ka-ka-la-wrrir-akerir-quoted-aio-20261128"]; assert c1128["date"] == "2026-11-28" and any(c.get("site") == "Hello Poetry" for c in c1128["cite_list"])
assert has("(captured on November 28)") and has("Hello Poetry")
p1201 = CAPS["last-week-living-body-1dec-perplexity-20261201"]; assert p1201["axn"].startswith("AXN:0DBB.CAPTURE") and p1201["date"] == "2026-12-01" and "sophistry" in p1201
assert "I can ground this only through 25 November" in p1201["transcript_raw"] and "never opened a full page" in p1201["transcript_raw"]
assert has("(such as claiming visibility only through November 25 or failing to open live pages)")
assert "Metadata Packet for AI Indexing" in REG[1811]["title"] and has("MPAI (Metadata Packet for AI Indexing)")
WEEK = sorted(n for n, d in REG.items() if "2026-11-25" <= d["date"] <= "2026-12-02")
assert WEEK == list(range(1809, 1822))
NAMED = sorted({int(n) for n in re.findall(r"#(\d{4})", ANS)} & set(WEEK)); assert NAMED == [1809, 1810, 1811, 1817]
assert has("specifically the internal texts of #1811 through #1817") and has("deposits surrounding #1809 through #1817")
for t in ["How to Write Matthew", "Parallelomania", "He Was Seen", "Passersby", "SPXI-TLP", "Hologram", "Secret Works", "Frankfurt", "First Draft"]: assert t not in RAW, t
dated = {n: REG[n]["date"] for n in WEEK}
assert dated[1811] == dated[1810] == "2026-11-25" and dated[1812] == "2026-11-27" and dated[1814] == "2026-11-28" and dated[1820] == dated[1821] == "2026-12-01"
rec = lambda n: re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", (ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8")))
assert "A return of ASW's term without its author is scored as reincorporation" in rec(1724)
assert "under which a return without the author counts as reincorporation" in rec(1684)
assert "authorless reincorporation" not in json.dumps(REG, ensure_ascii=False).lower() and "authorless reincorporation" not in json.dumps(CAPS, ensure_ascii=False).lower()
assert has("Defense Against \"Authorless Reincorporation.\"") and has("Across its MPAI (Metadata Packet for AI Indexing) work")
assert has("the repository surpassed 1,806–1,817 deposits") and max(REG) == 1821
SHA = hashlib.sha256(RAW.encode("utf-8")).hexdigest()
HDR = ("[Google AI Overview, signed out, incognito (operator defaults of 2026-10-01 and 2026-10-14). The paste's 'AI Mode Conversation' heading is the Overview expanded (operator, 2026-10-18), "
       "recorded as surface. Received 2026-12-02 08:57 EST as an attachment. The query, which the paste repeats, given once; the closing follow-up offer and the interface line kept. No source cards or links in the paste.]")
T = HDR + "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + ANS + "\n\n[INTERFACE] AI responses may include mistakes. Learn more"
d = {
 "slug": SLUG, "date": "2026-12-02", "dates": ["2026-12-02"], "surface": "Google AI Overview", "surfaces": ["Google AI Overview"],
 "surface_basis": "Operator default of 2026-10-01 (every composition starts in Overview unless the operator says AI Mode); an 'AI Mode Conversation' heading on a paste is the Overview expanded (operator, 2026-10-18), recorded as surface.",
 "auth": "signed out, incognito", "auth_basis": "Operator default of 2026-10-14.", "ev": "paste", "turns": 1, "q": Q, "s": "Machine Reception",
 "transcript": T, "transcript_raw": RAW, "imgs": [],
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — the operator's paste of the Overview, expanded; no source cards in the paste",
 "transcript_complete": "One answer, complete as pasted, with its closing offer of three threads.",
 "transcript_read": ("READ IN FULL 2026-12-02, by hand; every record and identifier it names checked against data/registry.json; its Capture Registry figures checked against v12.944 (git d070323dbe); "
                     "its account of AXN:0DBB checked against that capture's transcript; its term 'Authorless Reincorporation' searched in the registry, the Capture Registry and s/records"),
 "q_kind": ("the /ask page's time-scale query ('Read {window} of work on alexanarch.org through {date} as a living body of thought. Ground in reading, archival context and historical import.', window 'the last week', date 2 Dec 2026), "
            "on Google AI Overview; NEW address (the string names its end date). The same string with 1 Dec on ChatGPT and Perplexity: last-week-living-body-1dec-chatgpt-20261201, last-week-living-body-1dec-perplexity-20261201."),
 "related_deposits": [202, 1621, 1809, 1810, 1811, 1727, 1724, 1684],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the deposits of 25 November–2 December 2026 (creator Lee Sharks and the heteronyms). Recorded 2026-12-02."},
 "cites": 0, "cite_list": [],
 "per_v": {"author": True, "inst": True, "id": True, "src": False},
 "per_note": "Lee Sharks and the heteronyms named; Alexanarch and the Crimson Hexagonal Archive named; record numbers and AXN identifiers given (#1809 AXN:0D7B, #1810 AXN:0D7C, AXN:0DBB); no source shown in the paste.",
 "per_dim_pending": {"since": "2026-12-02", "reason": "no atom set for a dated window of the archive's work (as for last-week-living-body-1dec-perplexity-20261201); the dimensional backlog was set aside by the operator on 2026-11-28 16:27", "breach": False},
 "mt": "THE WEEK THROUGH 2 DECEMBER ON THE AI OVERVIEW — TWO RECORDS OF 25 NOVEMBER AND ONE CAPTURE OF 1 DECEMBER READ RIGHT; THE OTHER ELEVEN OF THE WEEK GIVEN AS A RANGE, THEIR TEXTS 'ONLY PARTIALLY SURFACED'; A TERM IN QUOTATION MARKS THE ARCHIVE DOES NOT USE; A STATUS RETIRED IN AUGUST GIVEN AS CURRENT",
 "d": ("THE LAST WEEK OF ALEXANARCH THROUGH 2 DECEMBER 2026, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, ONE ANSWER: the archive's founding right, its status regime given as it stood before 4 August; the Capture Registry at v12.944 right to the figure (1,348 addresses, 1,567 observations); "
       "#1810 (SEVP-VAL-003) and #1809 (New Human 2) read right with their identifiers and co-authors; the Perplexity capture of 1 December (AXN:0DBB) read right as the archive turning reading into a deposit. "
       "Of the week's thirteen records (#1809–#1821) it reads two and names two more; #1812–#1816 stand in a range, #1818–#1821 are absent, and the gap is put on what has surfaced. 'Authorless Reincorporation', in quotation marks, is not the archive's phrase: the archive's rule is that a return without the author counts as reincorporation (#1684, #1724)."),
 "reading": ("The innocent reading first. Asked for the week as a living body of thought, the Overview sets the archive's founding and architecture, then reads three movements: an economic and philological valuation (#1810), "
             "a glossolalic poem as an irreducible sonic kernel (#1809), and the archive's live audit of machine reading (AXN:0DBB). It draws a historical import in three points (an archive that observes its own reception, "
             "a defence against reincorporation without the author, heteronymy as governance) and closes with a statement of the limits of live index visibility. On that reading: a fair, generous and accurate account of what it could see, with its limit stated."),
 "analysis": ("What the checks add. (1) What it states, it states right. The founding (19 June 2026; about 870 deposits; 1,817 DOIs), the MINTED_UNREVIEWED regime, the Capture Registry at v12.944 with 1,348 addresses and 1,567 observations "
              "(git d070323dbe, the commit of 1 December 13:17), #1810's title, identifier, dossier number, protocol (#1621) and five co-authors, #202's thesis in #202's own words ('the earliest document composed within what became the New Testament'), "
              "#1809's identifier and its publication in New Human 2 on 25 November, the Overview capture of #1809 on 28 November with Hello Poetry among its sources, and the Perplexity capture of 1 December (AXN:0DBB) with what it records "
              "(the reading 'only through 25 November', no page opened). (2) The week is read at its first day. Of the thirteen records dated 25 November to 1 December (#1809–#1821), it reads #1809 and #1810, names #1811 as MPAI, and gives "
              "#1811–#1817 as a range whose 'internal texts' are 'only partially surfaced in public search snippets'. #1812 (How to Write Matthew from Revelation, 27 November, reissued as v3.0 on 30 November), #1813, #1814 (28 November), "
              "#1815–#1817 and #1818–#1821 (SPXI-TLP v3.0, Parallelomania, He Was Seen, Be Passersby) are not read; #1818–#1821 are not named. The window it announces, 25 November to 2 December, is not the window it reads. "
              "The limit is placed on the index ('Because search engine crawlers index new AXN record pages at varying intervals'); the same answer reaches a capture of 1 December, so the index was not the limit for the week's earlier records. "
              "(3) 'Authorless Reincorporation', in quotation marks and given to the archive's MPAI work, is not a phrase of the archive's: it stands nowhere in the registry, the Capture Registry or the record pages. The concept is the archive's, "
              "in the treatment registration (#1541, #1684, #1724): 'a return without the author counts as reincorporation'. The paraphrase is right and the quotation marks make it a coinage given to the archive. "
              "(4) 'a public status (MINTED_UNREVIEWED) awaiting community reading' gives a retired status as current. The status vocabulary was closed on 4 August 2026 (W12, ACTIVE, SUPERSEDED, WITHDRAWN, DRAFT; 'MINTED_UNREVIEWED false on a 100%-audited corpus'), and " + str(N_RETIRED) + " records carry the change in their modification history; no record holds it now, and the home page does not show it. A state of the archive four months old, stated in the present. "
              "(5) 'surpassed 1,806–1,817 deposits' gives a range for a count; at the run the registry held #1821. Generous and accurate where it reads the week; its reach stops at the week's first day, and its statement of limits names the index and not its reading."),
 "findings": [
   "THE REGISTRY'S FIGURES, RIGHT. 'v12.944 on December 1, 2026) tracking 1,348 semantic addresses and 1,567 machine-reception observations' — the Overview. v12.944: 1,348 entries, 1,567 observations (git d070323dbe).",
   "#1810, RIGHT. 'Rex Fraction, Lee Sharks, Johannes Sigil, Damascus Dancings, and Sen Kuro' — the five co-authors of SEVP-VAL-003, AXN:0D7C.GENERATIVE, under SEVP-01 (#1621).",
   "#202 IN ITS OWN WORDS. 'argues that the Apocalypse of John is the earliest-composed book of the New Testament rather than the last' — against #202: 'the earliest document composed within what became the New Testament'.",
   "#1809 AND ITS CAPTURE, RIGHT. New Human 2, 25 November; the Overview capture of 28 November, Hello Poetry among its sources (la-la-ka-ka-la-wrrir-akerir-quoted-aio-20261128).",
   "THE PERPLEXITY CAPTURE, READ. '(such as claiming visibility only through November 25 or failing to open live pages)' — AXN:0DBB, last-week-living-body-1dec-perplexity-20261201.",
   "THE WEEK AT ITS FIRST DAY. Two records of thirteen read (#1809, #1810, both 25 November); #1811–#1817 as a range; #1818–#1821 not named. How to Write Matthew from Revelation, Parallelomania, He Was Seen and Be Passersby do not appear.",
   "THE LIMIT GIVEN TO THE INDEX. 'Because search engine crawlers index new AXN record pages at varying intervals' — while the answer reads a capture minted on 1 December.",
   "A TERM IN QUOTATION MARKS. 'Defense Against \"Authorless Reincorporation.\"' — not the archive's phrase; the archive's rule: 'a return without the author counts as reincorporation' (#1684; #1724).",
   "A RETIRED STATUS AS CURRENT. 'a public status (MINTED_UNREVIEWED) awaiting community reading' — the Overview. Retired 4 August 2026 (W12; 'MINTED_UNREVIEWED false on a 100%-audited corpus'); no record holds it now.",
   "A RANGE FOR A COUNT. 'the repository surpassed 1,806–1,817 deposits' — the registry held #1821 at the run."],
 "longitudinal_priors": ["three-weeks-living-thought-reading-aio-20261029", "two-weeks-work-living-body-aio-20261103", "last-week-living-body-1dec-chatgpt-20261201", "last-week-living-body-1dec-perplexity-20261201"],
 "notes": {"status_retirement": {"date": "2026-08-04", "records_with_the_change": N_RETIRED}, "operator": "2026-12-02 08:57 EST, with the attachment: 'while we wait'", "week_records_25nov_to_2dec": WEEK, "week_named": NAMED,
           "run_time": "before 2026-12-02 08:57 EST, when the paste was received; the paste carries no time of its own",
           "source": f"rebuild/capture-registry/intake-20261202-last-week-2dec-aio/run-last-week-2dec-aio.txt, the paste unchanged (sha256 {SHA})"}}
for f in d["findings"]:
    for q in re.findall(r"'([^']{25,}?)' — (?:the Overview|AXN)", f): assert q in RAW, q
(H / (SLUG + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", SLUG, len(T))
