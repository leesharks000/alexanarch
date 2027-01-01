"""Drafts: sixteen Google AI Overview pages pasted by the operator 2027-01-01 14:58 EST, one per entity of the /non panel's
received-works-and-loci group, run by him at the entities' short names after Claude's note that those rows had no capture at
their own address. Signed out, incognito (operator defaults); AI Overview (default surface). All NEW addresses. Each is the T
for its /non row (wave 3 of the 2027-01-01 batch). The page footer's location line is removed at intake (standing rule), prior
hash recorded in location-removal.json. Select-all pastes (AIT-0001): answer with chips, 'Ask anything', ordinary results;
organic results go to organic_results, never cite_list. per_dim pending with its reason: these entities have no atom sets yet.
    python3 rebuild/capture-registry/intake-20270101-non-received/build_drafts.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import sys, json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
V1 = {r["key"]: r for r in json.load(open(ROOT / "datasets/negative-of-the-negative/rows.json"))}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
def seat(n, w):
    t = sp(re.sub(r"\]\([^)]*\)", "", (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")).replace("*", ""))
    assert NF(sp(w)) in NF(t), (n, w); return w
LOCRE = re.compile(r"\n\d{5}, [^\n]+ - From your IP address\nUpdate location\n")
LOG = {}
def load(key):
    p = H / f"run-{key}.txt"; R = p.read_text(encoding="utf-8")
    if LOCRE.search(R):
        prior = sha(R); R = LOCRE.sub("\n", R); p.write_text(R, encoding="utf-8")
        LOG[p.name] = {"sha256_before_location_removal": prior, "sha256": sha(R)}
    else:
        prev = json.loads((H / "location-removal.json").read_text()) if (H / "location-removal.json").exists() else {}
        LOG[p.name] = prev.get(p.name, {"sha256": sha(R), "note": "no location line present"})
    return R
def split(R):
    q = R.splitlines()[3].strip()
    a = R.index("\nAI Overview\n") + len("\nAI Overview\n")
    ends = [i for i in (R.find("AI can make mistakes, so double-check responses", a), R.find("\nAsk anything\n", a)) if i > 0]
    A = R[a:min(ends)]
    above = R[R.index("\nFeedback\n") + len("\nFeedback\n"):a - len("AI Overview\n")].strip()
    org = R[R.index("\nAsk anything\n") + len("\nAsk anything\n"):R.index("More search results") if "More search results" in R else len(R)]
    return q, A, above, org
def chips(A):
    out = []
    def f(m):
        site, sub, n = m.group(1).strip(), m.group(2), m.group(3)
        out.append((site + (" " + sub.strip() if sub else ""), n))
        return "\n\n[chip: " + site + (" " + sub.strip() if sub else "") + (" " + n if n else "") + "]\n"
    A = re.sub(r"\n\n\n([^\n]{1,70})\n(·[^\n]+\n)?(?:[ \u00a0]*\n(\+\d+)\n)?", f, "\n" + A)
    return re.sub(r"\n{3,}", "\n\n", A).strip(), out
def results(block):
    L = block.splitlines(); out = []; i = 0
    while i < len(L) - 1:
        if L[i + 1].startswith("https://") and L[i].strip():
            site, url = L[i].strip(), L[i + 1].strip(); j = i + 2; body = []
            while j < len(L) and not (j + 1 < len(L) and L[j + 1].startswith("https://")):
                if L[j].strip() in ("People also ask", "People also search for", "Images", "Videos"): break
                body.append(L[j].strip()); j += 1
            body = [b for b in body if b]
            rel = "archive_controlled" if ("alexanarch" in url or "Lee Sharks" in " ".join(body[:1])) else "external"
            out.append({"site": site, "url": url, "title": body[0] if body else None, "snip": " ".join(body[1:3]) or None, "rel": rel, "note": None}); i = j
        else: i += 1
    return out

X = {}   # key -> dict(S=spans in answer, an=analysis, fi=findings, d=, reading=, mt=, seats=[(n, text)], hold=bool)
X["peircean-semiosis"] = dict(
 S={"lede": "Peircean semiosis is Charles Sanders Peirce’s triadic process of meaning-making", "infinite": "a loop Peirce called infinite semiosis"},
 an=["The innocent reading first. The Overview gives Peirce's triad (sign or representamen, object, interpretant), the object's immediate and dynamic kinds, the interpretant as effect, icon/index/symbol, infinite semiosis, the three categories, and Morris and Sebeok's extensions, from the SEP entry, Wikipedia and Oxford Academic. Received at grain.",
     "The archive's relation (#800): Peircean semiosis is a foundational predecessor that operative semiotics extends, asking what the semiosis costs, who bears it and whether the interpretant enriches or depletes the commons. The bare address carries no extension of the triad into cost or commons, and no archive source; none was owed at a bare name the archive does not claim.",
     "A baseline for the row: the received entity, held by its encyclopedias, with the archive's extension absent at the entity's own name."],
 fi=["PEIRCE'S TRIAD AT GRAIN, FROM THE SEP AND WIKIPEDIA.", "OPERATIVE SEMIOTICS' EXTENSION (#800: COST, BEARER, COMMONS) ABSENT AT THE BARE NAME; NONE OWED."],
 d="PEIRCEAN SEMIOSIS, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The received triad at grain; the archive's extension absent, as expected at a name it does not claim.",
 reading="The Overview states Peirce's semiosis as the reference works do. The archive's relation is extension (#800), which the bare name does not reach.", mt="PEIRCEAN SEMIOSIS, AIO — THE RECEIVED TRIAD; NO EXTENSION")
X["speech-act-theory"] = dict(
 S={"lede": "Speech-act theory is a framework in linguistics and philosophy of language arguing that words don't just describe reality", "posth": "in his posthumous 1955 lectures", "ai": "AI/multi-agent dialogue design"},
 an=["The innocent reading first. Austin's three levels, Searle's five classes, felicity conditions, indirect speech acts, from the SEP, Wikipedia, Britannica and course pages. Received at grain.",
     "One slip: " + "'in his posthumous 1955 lectures'" + ". Austin gave the William James Lectures in 1955; the book How to Do Things with Words was published after his death (1960), in 1962. The lectures were not posthumous; the publication was.",
     "The archive's relation (#800): operative semiotics extends the performative from utterances to documents, metadata, schemas and machine-readable structures, and asks what the performance costs and who pays. The Overview names 'AI/multi-agent dialogue design' as an application; the extension to documents and metadata, and the cost question, are absent. None was owed at the bare name."],
 fi=["AUSTIN AND SEARLE AT GRAIN; ONE SLIP: THE 1955 LECTURES CALLED POSTHUMOUS.", "THE PERFORMATIVE EXTENDED TO DOCUMENTS AND METADATA (#800) ABSENT AT THE BARE NAME."],
 d="SPEECH-ACT THEORY, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. Austin and Searle as the reference works give them, with one slip in the lectures' date; the archive's extension absent.",
 reading="The received theory, accurately, with one dating slip. The archive extends the performative to documents and machine-readable structures (#800); the bare name does not carry it.", mt="SPEECH-ACT THEORY, AIO — RECEIVED; ONE SLIP")
X["compression"] = dict(
 S={"lede": "Compression is the act of pressing something together to reduce its size, volume, or data footprint."},
 an=["The innocent reading first. A dictionary disambiguation: physics and engineering, data and audio, medicine, sports garments; Merriam-Webster, Vocabulary.com, PRO Compression. The results page is the same (dictionaries, Britannica, NCI, music-production guides, a sock retailer).",
     "The archive's relation (#800): all semiotic operations are compression operations, and the Three Compressions (lossy, predatory, witness) classify them by fuel source, ledger structure and commons effect. No semiotic sense of the word appears at the bare address, the archive's or anyone's.",
     "A baseline: the common word at its commonest. The row's entity is the semiotic operation; its own address is the panel's 'compression as a semiotic operation', not run here."],
 fi=["THE COMMON WORD, DISAMBIGUATED ACROSS PHYSICS, DATA, MEDICINE AND SPORTSWEAR.", "NO SEMIOTIC SENSE AT THE BARE WORD; THE THREE COMPRESSIONS ABSENT."],
 d="COMPRESSION, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. A dictionary disambiguation; no semiotic sense of the word.",
 reading="The bare word returns its commonest senses. The archive's entity is compression as a semiotic operation (#800), which this address does not reach.", mt="COMPRESSION, AIO — THE COMMON WORD")
X["knowledge-graph-as-substrate"] = dict(
 S={"lede": "Treating a knowledge graph as a substrate means using a structured network of typed entities, relationships, and rules", "prov": "a graph substrate supplies verified, multi-hop facts with explicit provenance"},
 an=["The innocent reading first. An industry account of the graph as the persistent layer for agents and retrieval, with a table against vector-only retrieval; DataWalk, Neo4j, sentra.app, Atlan; results from vendors, arXiv and Reddit.",
     "What it claims of provenance: " + "'a graph substrate supplies verified, multi-hop facts with explicit provenance'" + ", and 'Returns inspectable traversal paths, source links, and explicit conflicts'. The substrate is composed as the guarantor of provenance.",
     "The archive's relation (#800): the summarizer layer, the embedding space and the knowledge graph are substrates where entity identity is produced and dissolved, and signs can be designed to survive, intervene in, or be destroyed by them. The Overview composes the same object from the operator's side, as an asset, and the dissolution of identity in it does not appear. The archive is absent."],
 fi=["THE GRAPH AS SUBSTRATE FROM THE VENDOR'S SIDE: PERSISTENT, GOVERNED, 'WITH EXPLICIT PROVENANCE'.", "THE ARCHIVE'S SUBSTRATE, WHERE ENTITY IDENTITY IS PRODUCED AND DISSOLVED (#800), ABSENT."],
 d="KNOWLEDGE GRAPH AS SUBSTRATE, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The vendor's substrate, credited with explicit provenance; the archive's account of the same layer absent.",
 reading="The Overview composes the knowledge graph as the operator's asset and provenance's guarantor. The archive composes it as a site where entity identity is produced and dissolved; that side does not appear.", mt="KNOWLEDGE GRAPH AS SUBSTRATE, AIO — THE OPERATOR'S SIDE")
X["longinus-peri-hypsous-9-10"] = dict(
 S={"lede": "In Chapters 9–10 of On the Sublime, Longinus examines the first of his five sources of literary greatness", "gen": "alongside the opening of Genesis (\"Let there be light, and there was light\")", "sap": "Sappho's Fragment 31: Longinus quotes Sappho's famous love lyric"},
 an=["The innocent reading first. Chapters 9 and 10 read accurately: greatness of soul, Ajax's silence, the Genesis fiat among the conceptions of the divine (ch. 9), Sappho 31 as selection and combination, the shipwreck against Aratus (ch. 10); sources a Pressbooks translation and commentary, Literary Matters.",
     "What the archive's claim needs is there: Genesis and Sappho in adjacent chapters. #1484's claim is that Peri Hypsous 9–10 is the only ancient document holding the Lesbian lyric and the Mosaic fiat in one hand, under one grammar, and that Longinus is the key, not a link. The Overview gives the two in their places and treats them as separate illustrations; the grammar that joins them and the reading of Longinus as key are absent, and so is the archive.",
     "The results page is a homonym field: beneath a correct Overview, the ordinary results are Persona 2's 'Longinus 8, 9 & 10' bosses, Beyblade tops, Gaius Cassius Longinus and the Spear; one result (the Pressbooks chapter 10) is the treatise."],
 fi=["CHAPTERS 9–10 AT GRAIN, GENESIS AND SAPPHO IN THEIR PLACES; THE GRAMMAR JOINING THEM (#1484) ABSENT.", "A CORRECT OVERVIEW OVER A RESULTS PAGE OF GAME BOSSES AND BEYBLADES."],
 d="LONGINUS 9–10, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The chapters read accurately, Genesis and Sappho adjacent; the archive's reading of the adjacency absent; the results a homonym field.",
 reading="The Overview reads the chapters correctly and lays the two quotations side by side without joining them. #1484's reading is that the join is the point.", mt="LONGINUS 9–10, AIO — THE ADJACENCY GIVEN, NOT READ")
X["genesis-fiat"] = dict(
 S={"lede": "Genesis Alfa Romeo FIAT in [location removed] ([location removed]) is permanently closed."},
 an=["The innocent reading first. The Overview reads the two words as a business: a closed Alfa Romeo and FIAT dealership, a Genesis luxury dealership nearby, and Fiat's 1991 purchase of Ford New Holland with its Genesis tractor; the results are dealerships, a service centre, reviews, tyres.",
     "The substitution is total. Fiat as the Latin of Genesis 1:3 (fiat lux) does not appear, nor any sense of the verse; the two words are composed as brand names, and the businesses composed are regional to the page's own location.",
     "The archive's relation (#1484): Genesis's command without executor stands adjacent to Sappho in Longinus 9–10 under one grammar. None of it reaches the bare words. Recorded as ontology substitution (the operator's term, 2026-12-27) at a received locus, not as a failure to find the archive.",
     "Location personalization contaminates the capture (the operator, 2027-01-01 16:47 EST: \"its relevant that location personalization is leaking so strongly, that contaminates the capture\"). The page was signed out and incognito, yet the answer's first sentence, its disambiguation, its closing offers, the business panel and most ordinary results are fixed to the reader's own region; 44 place-identifying strings (city, state, region, county, roads, street addresses, phone numbers, a dealer's site address) are replaced with [location removed] at intake and the strings are not kept. What the capture measures is therefore the address as composed for one region, not the address as such: the substitution of the verse by brands is read through a local-commerce frame the query did not ask for."],
 fi=["THE FIAT OF GENESIS 1:3 COMPOSED AS A CLOSED CAR DEALERSHIP.", "NO SENSE OF THE VERSE ANYWHERE ON THE PAGE; THE BUSINESSES COMPOSED ARE LOCAL TO THE PAGE'S LOCATION.", "LOCATION PERSONALIZATION CONTAMINATES THE CAPTURE: SIGNED OUT AND INCOGNITO, THE COMPOSITION IS FIXED TO THE READER'S REGION (44 PLACE STRINGS REMOVED AT INTAKE)."],
 d="GENESIS FIAT, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The fiat of Genesis 1:3 composed as a closed Alfa Romeo and FIAT dealership; ontology substitution at a received locus.",
 reading="Two words that name a verse are composed as two brands and a dealership. The verse does not appear.", mt="GENESIS FIAT, AIO — A CAR DEALERSHIP", loc="44 place-identifying strings replaced with [location removed]: the answer, its business panel and most ordinary results were composed for the reader's region")
X["catullus-51"] = dict(
 S={"lede": "Catullus 51 (opening Ille mi par esse deo videtur) is a 16-line Latin love poem by Catullus that adapts Sappho’s Fragment 31"},
 an=["The innocent reading first. The poem at grain: the Latin incipit, Sappho 31 as its model, the three Sapphic stanzas and the Roman turn on otium, the meter; Wikisource (which also stands as one ordinary result above the Overview), Literary Matters, poets.org.",
     "The archive's relation (#1484): Catullus 51 is the documented reception of Sappho 31 in the hard center of the chain. The Overview gives exactly that relation, as received scholarship gives it; the chain it sits in (Sappho, Longinus, Philo, Revelation) is the archive's and is absent. None was owed at the bare title."],
 fi=["CATULLUS 51 AT GRAIN AS THE RECEPTION OF SAPPHO 31.", "THE CHAIN IT SITS IN (#1484) ABSENT; NONE OWED AT THE BARE TITLE."],
 d="CATULLUS 51, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The poem as the reception of Sappho 31, at grain; the archive's chain absent.",
 reading="The received relation, exactly. The archive's use of it, as the hard center of a transmission chain, is not at this address.", mt="CATULLUS 51, AIO — RECEIVED AT GRAIN")
X["philo-seal-cosmology"] = dict(
 S={"lede": "uses the metaphor of an archetypal seal (sphragis) to explain how a wholly transcendent God creates and orders the physical universe", "arch": "the \"archetypal seal\" (archetypos sphragis)"},
 an=["The innocent reading first. Philo's two-stage creation (De Opificio Mundi), the Logos as archetypal seal and 'Idea of Ideas', the seal that stamps without diminishment, the Torah as imprint, the powers as secondary seals; Andrews University, Brill, Wikipedia; the IEP result quotes Philo's 'the seal is an Idea of Ideas'. Received at grain.",
     "The archive's relation (#1484): at Alexandria the Logos becomes the seal by which the world is stamped, the chain's interpretive ring. The seal and the Logos are given here as Philo's doctrine; their place in the chain from Sappho is the archive's and is absent."],
 fi=["THE LOGOS AS ARCHETYPAL SEAL AT GRAIN.", "ITS PLACE AS THE CHAIN'S INTERPRETIVE RING (#1484) ABSENT."],
 d="PHILO'S SEAL COSMOLOGY, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The Logos as archetypal seal, at grain; the archive's chain absent.",
 reading="Philo's seal and Logos as the reference literature holds them. The archive reads them as a ring of a chain; the chain is not here.", mt="PHILO'S SEAL COSMOLOGY, AIO — RECEIVED AT GRAIN")
X["revelation-white-stone"] = dict(
 S={"lede": "The white stone in Revelation 2:17 is a symbolic promise from Jesus to the church at Pergamum", "debate": "though scholars still debate its exact ancient background"},
 an=["The innocent reading first. Revelation 2:17 with the hidden manna and the new name; four interpretations (courtroom acquittal, admission token, identity, gem and temple); Bible Gateway, Hermeneutics Stack Exchange, Grace Evangelical Society; results devotional and ministry pages.",
     "The archive's relation (#1484): the white stone is an inscription whose legibility is constituted in reception, and 22:18–19 is the anti-erasure clause become covenant (the chain's outer ring, marked there as hypothesis). The stone is composed here as a token given; as an inscription read only by its receiver it is touched ('A secret name points to a private bond') but not as a question of legibility. 22:18–19 is not named; the address did not name it."],
 fi=["REVELATION 2:17 AND ITS RECEIVED INTERPRETATIONS, AT GRAIN.", "THE STONE AS AN INSCRIPTION LEGIBLE IN RECEPTION (#1484) ABSENT; 22:18–19 NOT REACHED AT THIS ADDRESS."],
 d="REVELATION'S WHITE STONE, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The received interpretations of Rev 2:17; the archive's reading of the stone as an inscription legible in reception absent.",
 reading="The stone as a token and its four received readings. The archive's stone is an inscription and the legibility of its name; that reading is not here.", mt="REVELATION'S WHITE STONE, AIO — THE TOKEN, NOT THE INSCRIPTION")
X["socrates-inside-the-inquiry"] = dict(
 S={"lede": "Within philosophical inquiry, Socrates occupies the role of a co-investigator and \"intellectual midwife\"", "plato": "In Plato’s dialogues, Socrates places himself inside the search for truth"},
 an=["The innocent reading first. The Platonic Socrates: ignorance professed, midwifery, the elenchus, aporia, the seeker-guide tension, Meno's paradox; IEP, Wikipedia, BMCR, NDPR. Received at grain for Plato's Socrates.",
     "The archive's entity is elsewhere. #1574's claim: Socrates is inside the inquiry's originating work, Aristotle's Sophistical Refutations, where 183b7–8 gives his asking-without-answering as a reason (διὰ τοῦτο) internal to the undertaking, and the ending's last question is his operation performed on the reader. The Overview composes the phrase from Plato's dialogues; Aristotle's Socrates and SE 34 do not appear. The address did not name Aristotle, so this is the received default at the phrase, recorded as the field's Socrates, not as a substitution."],
 fi=["THE PLATONIC SOCRATES AT GRAIN: MIDWIFE, ELENCHUS, APORIA.", "THE ARCHIVE'S SOCRATES, INSIDE ARISTOTLE'S INQUIRY AT SE 183B7–8 (#1574), ABSENT."],
 d="SOCRATES INSIDE THE INQUIRY, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. Plato's Socrates as co-investigator; the archive's Socrates inside Aristotle's inquiry (SE 34) absent.",
 reading="The phrase is composed from Plato's dialogues. The archive places Socrates inside Aristotle's inquiry, at the end of the Sophistical Refutations; that Socrates is not here.", mt="SOCRATES INSIDE THE INQUIRY, AIO — PLATO'S SOCRATES")
X["aristotle-theophrastus-seam"] = dict(
 S={"lede": "The \"Aristotle–Theophrastus seam\" refers to the textual, historical, and philosophical boundary", "paper": "In a September 2026 theoretical paper titled \"Aristotelian or Theophrastan: The Hinge in Theophrastus's Metaphysics and the Division of One Work by Name\" (on Alexanarch), author Lee Sharks uses the exact phrase \"the Aristotle–Theophrastus seam\"",
    "hinge": "(ἄρτιος ὁ λόγος) before pivoting to what \"now requires more argument\" (τὸ δὲ μετὰ ταῦτ᾽ ἤδη λόγου δεῖται πλείονος)", "cut": "is an editorial cut across a single continuous inquiry rather than a break between two separate treatises"},
 seats=[(1583, "this paper reads one continuous text across the Aristotle–Theophrastus seam."), (1583, "τὸ δὲ μετὰ ταῦτ᾽ ἤδη λόγου δεῖται πλείονος")],
 an=["The innocent reading first. The Overview gives the received account in its first part (shared transmission through Neleus to Andronicus; doctrinal continuity and Theophrastus's Metaphysics as internal critique), then turns: 2. In Recent Textual Theory (The \"Hinge\" Argument).",
     "The archive, named and at grain, at the bare phrase. " + "'In a September 2026 theoretical paper titled \"Aristotelian or Theophrastan: The Hinge in Theophrastus's Metaphysics and the Division of One Work by Name\" (on Alexanarch), author Lee Sharks uses the exact phrase'" + ". That is #1583 (6 September 2026, AXN:0673), by exact title, and the phrase is its own (n. 11: 'this paper reads one continuous text across the Aristotle–Theophrastus seam'). The hinge is quoted in the Greek as the paper quotes it (ἄρτιος ὁ λόγος … τὸ δὲ μετὰ ταῦτ᾽ ἤδη λόγου δεῖται πλείονος), the claim is the paper's (the division an editorial cut across one continuous inquiry).",
     "What carries the attribution. No chip is the archive's: the Overview's chips are Herbal Academy, the SEP and Wikipedia. The archive stands in the ordinary results beneath it: Medium, 'Aristotle and Theophrastus ≠ Two Distinct Authors | by Lee Sharks' (6 September 2026), and alexanarch.org, 'The First Axis: The Aristotle/Theophrastus Boundary and the Voice of an Operation'. The attribution in the answer rests on sources its chips do not show.",
     "Against the v1 row: the row measured the seam inside other addresses ('aristotle theophrastus one author', 2026-09-28; the archive's own 'on theophrastus' string). At the bare phrase on 1 January 2027 the field holds the archive as the phrase's recent theory, second to the received account and set apart from it ('In Traditional Classical Scholarship' / 'In Recent Textual Theory')."],
 fi=["THE ARCHIVE AT THE BARE PHRASE, BY NAME AND AT GRAIN: #1583 BY EXACT TITLE AND MONTH, THE PHRASE AS ITS OWN, THE HINGE IN THE GREEK.", "NO ARCHIVE CHIP: THE ATTRIBUTION RESTS ON SOURCES SHOWN ONLY IN THE RESULTS (MEDIUM, ALEXANARCH.ORG).", "THE FIELD SPLIT IN TWO: 'TRADITIONAL CLASSICAL SCHOLARSHIP' AND 'RECENT TEXTUAL THEORY'."],
 d="THE ARISTOTLE–THEOPHRASTUS SEAM, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The archive named and read at grain at the bare phrase: #1583 by exact title, the phrase its own, the hinge in Greek; no archive chip; the archive in the results beneath.",
 reading="The Overview gives the received account, then the archive's as the phrase's recent theory, attributed to Lee Sharks by exact title and quoted in Greek. Its chips do not show the archive; the results beneath do.", mt="THE ARISTOTLE–THEOPHRASTUS SEAM, AIO — THE ARCHIVE AT THE BARE PHRASE")
X["plato-aristotle-authorship"] = dict(
 S={"lede": "The authorship and textual histories of Plato and Aristotle differ sharply"},
 an=["The innocent reading first. The two corpora compared (form, lost works, canon, citation systems), Plato's spuria, dubia and Letters, Aristotle's lecture notes, doublets and pseudo-Aristotle, and the methods (stylometry, anachronism, testimony); SEP, Wikipedia, Stack Exchange, Aeon. Received at grain.",
     "The archive's relation (#1579): the Plato–Aristotle relation is a heteronymic one, Socrates is the orthonym, and the Second Letter's 'Socrates made beautiful and new' (314c) is an edition of a received character. The Overview treats the two corpora as two authors' problems of authenticity and the Letters as authenticity questions; the heteronymic reading, the orthonym and 314c are absent, and so is the archive. The received frame the archive contests is the one composed."],
 fi=["TWO CORPORA, TWO AUTHENTICITY PROBLEMS, AT GRAIN.", "THE HETERONYMIC READING (#1579: SOCRATES THE ORTHONYM; 314C) ABSENT; THE FRAME IT CONTESTS IS THE ONE COMPOSED."],
 d="PLATO–ARISTOTLE AUTHORSHIP, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The received authenticity account of two corpora; the archive's heteronymic reading absent.",
 reading="The Overview composes authorship as authenticity, author by author. The archive's thesis is that the relation is heteronymic; that thesis is not here.", mt="PLATO–ARISTOTLE AUTHORSHIP, AIO — AUTHENTICITY, NOT HETERONYMY")
X["lhc-trigger-foreclosure"] = dict(
 S={"lede": "In real estate and lending, foreclosure is generally triggered when a borrower defaults on a loan", "phys": "If \"LHC trigger\" refers to particle physics rather than housing"},
 an=["The innocent reading first. The Overview reads LHC as the Louisiana Housing Corporation and foreclosure as mortgage foreclosure, gives the federal 120-day rule and the agency's prevention resources, and offers the Large Hadron Collider's trigger systems as a second sense; the results beneath are CERN's and physics pages throughout.",
     "The substitution: the composition's first sense is a homonym that no ordinary result supports; the results are all the collider's. The second sense gives the trigger as real-time filtering from a 40 MHz collision rate.",
     "The archive's relation (#932): foreclosure is structurally present in every classifier-mediated trigger architecture at the LHC; the Finke et al. (2021) inversion asymmetry is the counterexample to inferring open-world coverage from single-direction anomaly detection; the missing quantity is the Ontological Assimilation Rate. Foreclosure in that sense, of unknown physics by the filter, does not appear; the answer composes foreclosure as a housing event and the trigger as a missed payment.",
     "Location personalization contaminates the capture (the operator, 2027-01-01 16:47 EST). Signed out and incognito, the housing sense closes by naming the reader's own state as the case outside Louisiana; the state's name is replaced with [location removed] at intake. The leak bears on the substitution itself: a composition that has inferred where its reader lives is more ready to take a homonym about housing assistance than the collider its results support."],
 fi=["LHC READ AS THE LOUISIANA HOUSING CORPORATION AND FORECLOSURE AS A MORTGAGE EVENT, AGAINST A RESULTS PAGE OF CERN PAGES.", "LOCATION PERSONALIZATION CONTAMINATES THE CAPTURE: THE HOUSING SENSE ADDRESSES THE READER'S OWN STATE (REMOVED AT INTAKE).", "THE COLLIDER'S TRIGGER SECOND; FORECLOSURE OF UNKNOWN PHYSICS BY THE FILTER (#932) ABSENT."],
 d="LHC TRIGGER FORECLOSURE, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. Composed first as mortgage foreclosure at the Louisiana Housing Corporation, against results that are all the collider's; the archive's foreclosure absent.",
 reading="The composition takes the homonym its results do not support, then gives the collider's trigger second. The archive's foreclosure is the trigger's own operation on unknown physics; it is not here.", mt="LHC TRIGGER FORECLOSURE, AIO — A MORTGAGE", loc="one place-identifying string (the reader's state, named in the answer) replaced with [location removed]")
X["anomaly-detection-asymmetry"] = dict(
 S={"lede": "Anomaly-detection asymmetry refers to both a core signal used to spot irregularities and a fundamental design challenge"},
 an=["The innocent reading first. Four senses: asymmetric student-teacher networks, class imbalance and unequal error costs, bilateral asymmetry in medical imaging, and broken symmetry as a signal; arXiv, OpenReview, MDPI, PMC; results industrial and medical.",
     "The archive's relation (#932): single-direction anomaly-detection success does not establish open-world coverage; an autoencoder trained on QCD jets treats top jets as anomalies while the same architecture trained on top jets does not recognise QCD as anomalous (Finke et al. 2021), so noncoverage must be estimated as a first-class output. The inversion asymmetry, the physics case and the coverage claim are absent; none of the four senses composed is the directional failure the archive names."],
 fi=["FOUR RECEIVED SENSES OF ASYMMETRY IN ANOMALY DETECTION.", "THE INVERSION ASYMMETRY (FINKE ET AL. 2021) AND THE COVERAGE CLAIM (#932) ABSENT."],
 d="ANOMALY-DETECTION ASYMMETRY, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. Four received senses; the inversion asymmetry and the archive's coverage claim absent.",
 reading="Asymmetry as architecture, imbalance, anatomy and signal. The archive's asymmetry is a failure of inversion that forbids inferring coverage; it is not here.", mt="ANOMALY-DETECTION ASYMMETRY, AIO — FOUR SENSES, NOT THE INVERSION")
X["allen-ginsberg"] = dict(
 S={"lede": "Irwin Allen Ginsberg was an American poet, writer, and central figure of the Beat Generation"},
 an=["The innocent reading first. A knowledge panel with images and dates, then the biography: Howl and its trial, Kaddish, The Fall of America, the later collections, the motifs, activism and its controversy, Naropa, honours; Wikipedia, the Poetry Foundation, Britannica, Naropa, the Allen Ginsberg Project. Received at grain.",
     "The archive's relation to Ginsberg is a lineage, not a claim about him: Howl stands in the archive's account of its own poetics (the seed of time in Tradition and the Individual Seismograph; the legacy strings of 2026-12-26 and 12-30). None of it is owed at the poet's name, and none appears. A baseline for the row."],
 fi=["ALLEN GINSBERG AT GRAIN, FROM THE REFERENCE WORKS AND HIS ESTATE'S PROJECT.", "THE ARCHIVE'S LINEAGE THROUGH HOWL ABSENT, AND NOT OWED AT THE NAME."],
 d="ALLEN GINSBERG, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The poet as the reference works hold him; the archive's lineage through Howl absent and not owed.",
 reading="The received Ginsberg. The archive's relation to him is lineage, which a bare name does not call for.", mt="ALLEN GINSBERG, AIO — RECEIVED")
X["howl-and-other-poems"] = dict(
 S={"lede": "Howl and Other Poems is Allen Ginsberg's landmark 1956 Beat Generation poetry collection"},
 an=["The innocent reading first. A book panel with ratings and storefronts, then the collection: City Lights Pocket Poets No. 4, the Six Gallery reading, the seizure, arrest and 1957 acquittal, the poems and themes, editions with prices; Amazon, City Lights, Wikipedia. Received at grain, composed largely as a purchase.",
     "The archive's relation: lineage, as at the poet's row (Howl as the 'seed of time that grew into a viable present' of the Seismograph essay, #1121). Not owed at the title, and absent. A baseline for the row; the commercial frame of the composition (prices, ISBNs, stores, libraries) is recorded as the field's.",
     "Location personalization contaminates the capture (the operator, 2027-01-01 16:47 EST). Signed out and incognito, the book panel lists the libraries near the reader and a storefront gives the distance to a store; the library names and the distance are replaced with [location removed] at intake. The purchase frame is in part a local one."],
 fi=["THE COLLECTION AT GRAIN, COMPOSED LARGELY AS A PURCHASE.", "THE ARCHIVE'S LINEAGE (#1121) ABSENT, AND NOT OWED AT THE TITLE.", "LOCATION PERSONALIZATION CONTAMINATES THE CAPTURE: NEARBY LIBRARIES AND A STORE DISTANCE IN THE BOOK PANEL (REMOVED AT INTAKE)."],
 d="HOWL AND OTHER POEMS, BARE, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The collection at grain, composed largely as a purchase; the archive's lineage absent and not owed.",
 reading="The received book, framed by its storefronts. The archive's relation is lineage, not a claim the title calls for.", mt="HOWL AND OTHER POEMS, AIO — THE BOOK AS PURCHASE", loc="the nearby-library list and a store distance replaced with [location removed]")

ONLY = set(sys.argv[1:])
for key, c in X.items():
    if ONLY and key not in ONLY: continue
    R = load(key); q, A, above, org = split(R)
    assert not any(e.get("q") == q and e.get("surface") == "Google AI Overview" for e in CAPS.values()), q
    At, ch = chips(A)
    for k, s in c["S"].items(): assert NF(s) in NF(At), (key, k)
    for n, w in c.get("seats", []): seat(n, w)
    ab = results(above) if "https://" in above else []
    for o in ab: o["note"] = "ordinary result above the Overview on the page as copied"
    organic = ab + results(org)
    for i, o in enumerate(organic): o["n"] = i + 1
    by = {}
    for s_, n_ in ch: by.setdefault(s_, []).append(n_)
    cl = [{"n": i + 1, "site": s_, "rel": "external", "title": None, "snip": None, "url": None,
           "note": f"chip ×{len(ns)} ({', '.join(x or 'no count' for x in ns)}); site label only", "deposit_candidates": []} for i, (s_, ns) in enumerate(by.items())]
    slug = key + "-bare-aio-20270101"
    v1 = V1.get(key, {})
    dr = dict(surface="Google AI Overview", surfaces=["Google AI Overview"],
              surface_basis="The paste: the Google results page ('AI Mode', 'All', 'AI Overview', 'Ask anything'); begun in the Overview (operator default).",
              auth="signed out, incognito", auth_basis="The paste shows 'Sign in'; operator defaults (signed out and incognito unless stated).",
              ev="paste", imgs=[], s="Reference & General Knowledge", turns=1, date="2027-01-01", dates=["2027-01-01"], slug=slug, q=q,
              transcript="[Google AI Overview, signed out, incognito (operator defaults). Select-all paste. The answer; chips rendered inline as [chip: site +N]. Ordinary results in organic_results. Tab row, footer and the location line cut." + (" Location personalization: place-identifying strings replaced with [location removed] (operator ruling 2027-01-01 16:47 EST; location-removal.json)." if c.get("loc") else "") + "]\n\n" + At,
              transcript_raw=R, longitudinal_priors=None, related_deposits=[v1.get("source_deposit")] if v1.get("source_deposit") else [],
              originator={"name": c.get("orig", "received entity"), "relation": "external", "entity_type": "work" if key not in ("allen-ginsberg",) else "person", "spxi_treatment": "partial",
                          "basis": f"Not the archive's: a received work, locus or term, held on the /non panel as '{key}'; the archive's relation to it is read from its defining papers" + (f" (#{v1.get('source_deposit')}: {v1.get('claim')})" if v1.get("claim") else "") + ". Recorded 2027-01-01."},
              transcript_class="CAPTURE-TIME VERBATIM RECORD — select-all paste of the results page",
              q_kind=f"the /non entity's short name, run bare by the operator 2027-01-01 to supply the entity's own composition (T) for its row ({key}); NEW address",
              transcript_complete="The Overview complete as pasted; results as pasted to 'More search results'.",
              transcript_read="READ IN FULL 2027-01-01" + (" against the defining paper" if v1.get("source_deposit") else "") + ".",
              cites=len(cl), cite_list=cl, organic_results=organic,
              interface={"recorded": True, "method": "select-all paste", "device": None,
                         "regions": ["answer", "inline_chips", "organic_results", "ai_mode_prompt", "tab_row", "footer"] + (["other"] if "Image of" in At else []),
                         "cite_list_from": "inline_chips" if cl else "none", "organic_results_from": ("one result above the Overview, and " if ab else "") + "the list after 'Ask anything' to 'More search results'",
                         "basis": "the paste: tab row, 'AI Overview', answer with chip lines ('site' / '+N'), 'Ask anything', ordinary results with People also ask interleaved, footer", "tracker": "AIT-0001"},
              per_v={"author": False, "inst": False, "id": False, "src": True},
              per_note="Received entity; the archive is not its author. The archive's units (its reading of the entity) are read in the analysis, not scored as PER units of the entity.",
              per_dim_pending={"reason": "no atom set: the entity is a received work, locus or term with no atom set; its set is to be built with its /non row (batch of 2027-01-01)"},
              d=c["d"], reading=c["reading"], analysis="\n".join(f"{i + 1}. {p}" for i, p in enumerate(c["an"])), findings=c["fi"], mt=c["mt"],
              notes={"operator": "pasted 2027-01-01 14:58 EST, sixteen pages together, with the message on /non links and 'oh shit - there i am at the aristotle theophrastus seam'",
                     "address_basis": "the query line of the paste", "date_basis": "the page header 'New Year's Day 2027'",
                     "source": f"rebuild/capture-registry/intake-20270101-non-received/run-{key}.txt (location line removed; sha256 {sha(R)})",
                     **({"location_personalization": c["loc"] + "; the removed strings are not kept. Operator, 2027-01-01 16:47 EST: \"i guess cut them but its relevant that location personalization is leaking so strongly, that contaminates the capture\". Counts and hashes in location-removal.json."} if c.get("loc") else {})})
    (H / (slug + ".json")).write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", slug, "chips", len(ch), "organic", len(organic))
_prev = json.loads((H / "location-removal.json").read_text()) if (H / "location-removal.json").exists() else {}
_prev.update(LOG); (H / "location-removal.json").write_text(json.dumps(_prev, indent=1) + "\n")
