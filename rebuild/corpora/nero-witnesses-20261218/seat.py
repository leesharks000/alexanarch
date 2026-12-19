"""Seat four witnesses to the Nero tradition, for the philological note on the raised Nero (at Lee's word, 2026-12-18 21:58 EST:
"philological note. further research."), from Internet Archive items (djvu text, fetched 2026-12-18, each matching the sha1 the
Archive lists). Seated, not deposited. Original language. One script for the four, on the pattern of rebuild/corpora/orosius-csel-5/seat.py.
    python3 rebuild/corpora/nero-witnesses-20261218/seat.py /home/claude/stage-nero"""
import sys, json, hashlib, pathlib, shutil, datetime
ROOT = pathlib.Path(__file__).resolve().parents[3]; ST = pathlib.Path(sys.argv[1])
RULING = ("Lee Sharks, 2026-12-18 21:58 EST: \"philological note. further research. currently, the traceably identifiable source of the idea nero will return "
          "is victorious' reading of revelation.\"; the standing rule for originals-library seatings, 2026-10-18: \"original language where available always\".")
WHY = "The philological note on the raised Nero (revelationfirst.com, unfolding/notebook/work/priority/), and the Pauline Priority Ledger row C2: "
SEATS = [
 dict(NAME="sulpicius-severus-csel-1", IDENT="sulpiciiseverili0000seve", TX="sulpicius", lang="lat",
      title="Sulpicius Severus, Opera, ed. C. Halm, CSEL 1 (1866)", author="Sulpicius Severus (c. 363-c. 425)",
      edition="Sulpicii Severi libri qui supersunt, rec. Carolus Halm, Corpus Scriptorum Ecclesiasticorum Latinorum 1 (Vienna: Gerold, 1866)",
      cat="Sulpicii Severi libri qui supersunt", date="1866", vol="1",
      scope="Sulpicius Severus in Latin: the Chronica, the Vita Martini, the Epistulae and the Dialogi, with Halm's apparatus",
      why="Chron. 2.29.5-6, Nero's death 'incertum', the body 'non repertum', and the belief that he is kept and sent at the end, warranted by the quotation of Rev 13:3; Dial. 2.14 (Halm's Dialogus I), Martin on Nero and the Antichrist.",
      loci=[("unde creditur, etiam si se gladio ipse transfixerit, curato uulnere", "Chron. 2.29.6: 'unde creditur'"),
            ("eius seruatus, secundum illud, quod de eo scriptum est: et", "Chron. 2.29.6: 'secundum illud, quod de eo scriptum est'"),
            ("plaga mortis eius curata est, sub saeculi fine mittendus,", "Chron. 2.29.6: Rev 13:3 quoted as the warrant"),
            ("ipse sibi mortem consciuerit: certe corpus illius non repertum.", "Chron. 2.29.5: 'corpus illius non repertum'"),
            ("ronem et Antichristum prius esse uenturos: Neronem in occiden-", "Dial. 2.14.1 (Halm's Dialogus I): Martin, Nero and the Antichrist")]),
 dict(NAME="commodian-csel-15", IDENT="commodianicarmin15comm", TX="commodian", lang="lat",
      title="Commodian, Carmina, ed. B. Dombart, CSEL 15 (1887)", author="Commodianus (date disputed)",
      edition="Commodiani Carmina, rec. Bernhardus Dombart, Corpus Scriptorum Ecclesiasticorum Latinorum 15 (Vienna: Gerold, 1887)",
      cat="Commodiani carmina", date="1887", vol="15",
      scope="Commodian in Latin: the Instructiones and the Carmen apologeticum, with Dombart's apparatus and indices",
      why="Instr. 1.41.7, 'Nero de inferno leuatus'; Carm. apol. 825-830 (Dombart's count; 818-823 in the bracketed older count), Nero 'Ex infero redit' and 'diu seruatus'.",
      loci=[("Cum  fuerit  autem  Nero  de  inferno  leuatus,", "Instr. 1.41.7: 'Nero de inferno leuatus'"),
            ("Tunc  Babylon  meretrix  (erit)  incinefacta  fauilla;", "Instr. 1.41.12: 'Babylon meretrix'"),
            ("825  Ex  infero  redit,  qui  fuerat  regno  praeceptus", "Carm. apol. 825: 'Ex infero redit'"),
            ("Et  diu  seruatus  cum  pristino  corpore  notus.", "Carm. apol. 826: 'diu seruatus'"),
            ("(820)  Dicimus  hunc  autem  Neronem  esse  uetustum,", "Carm. apol. 827: 'Neronem esse uetustum'"),
            ("830  Ex  locis  apocryphis,  qui  fuit  reseruatus  in  ista.", "Carm. apol. 830: 'reseruatus'")]),
 dict(NAME="augustine-civitate-dei-dombart-ii", IDENT="sanctiaureliiaug02auguuoft", TX="civitate-dei-ii", lang="lat",
      title="Augustine, De civitate Dei XIV-XXII, ed. B. Dombart, 2nd ed., vol. II (Teubner, 1892)", author="Augustine of Hippo (354-430)",
      edition="Sancti Aurelii Augustini episcopi De civitate Dei libri XXII, iterum recognovit B. Dombart, vol. II, libri XIV-XXII (Leipzig: Teubner, 1892)",
      cat="Sancti Aurelii Augustini episcopi De civitate Dei libri 22. Iterum recognovit B. Dombart", date="1892", vol="II",
      scope="Augustine in Latin: De civitate Dei, books XIV-XXII (Dombart's second recension)",
      why="CD 20.19.3, the readings of 2 Thess 2:7 that make Nero the 'mysterium iniquitatis': 'Unde nonnulli ipsum resurrecturum' beside 'alii vero nec occisum putant'.",
      loci=[("Neronem    voluerit   intellegi,    cuius  iam   facta  velut  Anti-", "CD 20.19.3: the 'mysterium iniquitatis' read as Nero"),
            ("christi  videbantur.  Unde  nonnuUi  ipsum  resurrecturum", "CD 20.19.3: 'Unde nonnulli ipsum resurrecturum' (OCR 'nonnuUi')"),
            ("et  futurum  Antichristum  suspicantur;  alii  vero  nec  oc-", "CD 20.19.3: 'alii vero nec occisum putant'"),
            ("et  vivum  occultari  in  vigore  ipsius  aetatis,  in  qua  fuit,", "CD 20.19.3: 'vivum occultari'")]),
 dict(NAME="dio-chrysostom-arnim-ii", IDENT="dionisprusaensis02diocuoft", TX="dio-chrysostom-ii", lang="grc",
      title="Dio Chrysostom, Quae exstant omnia, ed. J. von Arnim, vol. II (1896)", author="Dio of Prusa, called Chrysostom (c. 40-after 112)",
      edition="Dionis Prusaensis quem vocant Chrysostomum quae exstant omnia, ed. J. de Arnim, vol. II (Berlin: Weidmann, 1896)",
      cat="Dionis Prusaensis quem vocant Chrysostomum quae extant omnia, editit apparatu critico instruxit J. de Arnim", date="1893-96", vol="II",
      scope="Dio Chrysostom in Greek: the orations of von Arnim's second volume, with his apparatus",
      why="Or. 21.10, on Nero: 'καὶ νῦν ἔτι πάντες ἐπιθυμοῦσι ζῆν. οἱ δὲ πλεῖστοι καὶ οἴονται' (alive), the pretenders' deaths as his.",
      loci=[("xal νῦν ἔτι πάντες ἐπιϑυμοῦσι ζῆν. οἱ δὲ πλεῖστοι καὶ οἴονται,", "Or. 21.10: 'πάντες ἐπιθυμοῦσι ζῆν. οἱ δὲ πλεῖστοι καὶ οἴονται' (OCR ϑ, 'xal')"),
            ("χαίπερ τρόπον τινὰ οὐχ ἅπαξ αὐτοῦ τεϑνηχότος, ἀλλὰ πολλάχις", "Or. 21.10: 'οὐχ ἅπαξ αὐτοῦ τεθνηκότος, ἀλλὰ πολλάκις'"),
            ("μετὰ τῶν σφόδρα οἰηϑέντων αὐτὸν ζῆν.", "Or. 21.10: 'μετὰ τῶν σφόδρα οἰηθέντων αὐτὸν ζῆν'"),
            ("10 οὐδέπω γὰρ xol νῦν τοῦτό ys δῆλόν ἐστιν", "Or. 21.10: how he died 'οὐδέπω … δῆλον'")])]
PI = ROOT / "data/api/corpora.json"; PM = ROOT / "datasets/corpora/corpora.json"
I = json.loads(PI.read_text(encoding="utf-8")); M = json.loads(PM.read_text(encoding="utf-8"))
for c in SEATS:
    NAME, IDENT, TX = c["NAME"], c["IDENT"], c["TX"]; FN = f"{IDENT}_djvu.txt"
    D = ROOT / "data/corpora" / NAME
    if D.exists(): shutil.rmtree(D)
    (D / "text").mkdir(parents=True); (D / f"original/{IDENT}").mkdir(parents=True)
    shutil.copyfile(ST / IDENT / FN, D / f"original/{IDENT}/{FN}")
    txt = (D / f"original/{IDENT}/{FN}").read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    (D / f"text/{TX}.ocr.txt").write_text(txt, encoding="utf-8"); L = txt.split("\n")
    def locus(needle, label):
        i = next(k for k, l in enumerate(L) if needle in l); return f"{label} — '{needle}' (text/{TX}.ocr.txt l. {i + 1})"
    loci = [locus(n, l) for n, l in c["loci"]]
    files = [f"original/{IDENT}/{FN}", f"text/{TX}.ocr.txt"]
    sha = lambda p: hashlib.sha256((D / p).read_bytes()).hexdigest()
    (D / "MANIFEST.sha256").write_text("".join(f"{sha(r)}  {r}\n" for r in sorted(files)))
    s1 = hashlib.sha1((D / f"original/{IDENT}/{FN}").read_bytes()).hexdigest()
    s = {"corpus": NAME, "seat": "EA-CORPORA (next seating; card number pending deposit)", "title": c["title"], "author": c["author"], "language": c["lang"], "edition": c["edition"],
         "license": {"payload": f"The edition ({c['date']}) is public domain. The archive asserts no licence over the payload.", "record": "CC-BY-4.0 applies to this seat record only."},
         "origin": {"items": [{"source": "Internet Archive", "identifier": IDENT, "url": f"https://archive.org/details/{IDENT}", "files": [FN],
                               "catalogue": {"title": c["cat"], "date": c["date"], "sha1_as_listed": s1}}],
                    "transport": "in-session fetch from archive.org/download, 2026-12-18; the file's sha1 matched the Archive's listing; sha256 in MANIFEST.sha256"},
         "works": {"count": 1, "units": "one text file per Archive volume", "list": [{"slug": TX, "work": c["title"], "volume": c["vol"], "date": c["date"], "text": f"text/{TX}.ocr.txt", "originals": [f"original/{IDENT}/{FN}"], "lines": txt.count("\n")}]},
         "normalization": "Originals as fetched under original/<identifier>/. text/<text>.ocr.txt is the djvu text with line ends normalized to \\n. The OCR is the Internet Archive's; no text was corrected by hand.",
         "scope": c["scope"], "why_seated": WHY + c["why"], "fetched": "2026-12-18", "verified_loci": loci, "loci_not_found": [], "loci_note": None, "lines_total": txt.count("\n"),
         "ruling": RULING, "research": {"study": "The raised Nero, a philological note (working file, not deposited)", "for": "the witnesses to Nero's return, living or raised"},
         "axn": None, "axn_note": "assigned at deposit, derived from MANIFEST.sha256 as for every seat", "seated": "2026-12-18", "status": "seated, not deposited"}
    (D / "source.json").write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    allf = [p for p in D.rglob("*") if p.is_file()]
    row_i = {"seat": s["seat"], "corpus": NAME, "edition": s["edition"], "license": s["license"], "origin": s["origin"], "language": c["lang"], "lines": s["lines_total"],
             "verified_loci": loci, "why_seated": s["why_seated"], "scope": s["scope"], "data": f"https://www.alexanarch.org/data/corpora/{NAME}/", "axn": None}
    row_m = {"corpus": NAME, "seat": s["seat"], "title": s["title"], "edition": s["edition"], "origin": json.dumps(s["origin"], ensure_ascii=False), "language": c["lang"],
             "license_verbatim": s["license"]["payload"], "license_class": "public-domain", "fetched": s["fetched"], "normalization": s["normalization"], "scope": s["scope"],
             "status": "seated, not deposited", "verified_loci": json.dumps(loci, ensure_ascii=False), "works": json.dumps({"count": 1, "units": s["works"]["units"]}, ensure_ascii=False),
             "why_seated": s["why_seated"], "manifest_sha256": hashlib.sha256((D / "MANIFEST.sha256").read_bytes()).hexdigest(), "file_count": len(allf),
             "bytes": sum(p.stat().st_size for p in allf), "axn": None}
    new = not any(x["corpus"] == NAME for x in M["seats"])
    I["corpora"] = [x for x in I["corpora"] if x["corpus"] != NAME] + [row_i]
    M["seats"] = [x for x in M["seats"] if x["corpus"] != NAME] + [row_m]
    if new:
        M["counts"]["seats"] += 1; M["counts"]["with_manifest_sha"] += 1; M["counts"]["files"] += row_m["file_count"]; M["counts"]["bytes"] += row_m["bytes"]; M["counts"]["with_verified_loci"] += 1
        M["by_license_class"]["public-domain"] = M["by_license_class"].get("public-domain", 0) + 1
    print(NAME); print("  " + "\n  ".join(loci))
I["seats"] = I["count"] = len(I["corpora"]); I["lines_total"] = sum(x.get("lines") or 0 for x in I["corpora"])
I["_generated"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ"); M["generated"] = datetime.date.today().isoformat()
PI.write_text(json.dumps(I, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); PM.write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
