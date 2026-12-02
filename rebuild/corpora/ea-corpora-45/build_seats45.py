#!/usr/bin/env python3
"""EA-CORPORA-45, the epistolary reception and commentary corpus: build the seats.

    python3 -I build_seats45.py <stage-dir> <seats-dir> [corpus ...]

<stage-dir> holds the Internet Archive text layers as fetched, one folder per identifier, each file saved as
<id>/<id>_djvu.txt (from https://archive.org/download/<id>/<file>, where <file> is the item's _djvu.txt as named in
ia-metadata.json). <seats-dir> is where the seat folders are written: a staging folder while the seating is
assembled, data/corpora/ when the operator says seat.

seats45.tsv is the table of seats: number | corpus | language | author | identifiers | scope.
ia-metadata.json is the Archive's catalogue record of each identifier, fetched in session, kept as provenance.
LOCI below are the places verified in each seat: Gal 1:12, read for Erasing the Reader (P23–P24).
"""
import hashlib, json, pathlib, re, shutil, sys

H = pathlib.Path(__file__).resolve().parent
ST = pathlib.Path(sys.argv[1])
SEATS = pathlib.Path(sys.argv[2])
META = json.loads((H / "ia-metadata.json").read_text(encoding="utf-8"))
TODAY = "2026-12-02"
TRANSPORT = "in-session fetch (Transport D); No-Double-Draw"
RULING = ("Lee Sharks, 2026-12-02 10:09 EST: \"i think we probably need to gather and seat an epistolary reception & "
          "commentary ea-corpora\"; 10:12, \"lets begin\"; 10:36, \"lets look for more commentaries, and on the other "
          "epistles as well - this should be a solid sweep, and contemporary and 19th cent material too where available\"; "
          "the standing rule for originals-library seatings, 2026-10-18: \"original language where available always\".")
RESEARCH = {
    "study": "Erasing the Reader: How to Write Paul from Revelation (revelationfirst.com, unfolding/notebook/work/paul/PAUL-WORKING.md)",
    "for": "the reception of the Pauline and catholic letters in commentary, beginning with Gal 1:12 (δι' ἀποκαλύψεως Ἰησοῦ "
           "Χριστοῦ): how each reader read the phrase, in the reader's own words, and whether any reader took it to name a book",
}
SPINE = "EA-CORPORA-45 (assembled 2026-12-02, not seated, not deposited)"
DJVU_NORM = ("The Internet Archive's own text layer (_djvu.txt) as served, under original/<identifier>/, copied to "
             "text/<slug>.ocr.txt with line endings normalized. The scan is held by reference at its Archive URL and not "
             "copied. No text was corrected by hand; the loci keep the OCR's readings.")
SEAT_REC = "CC-BY-4.0 applies to this seat record only."

LOCI = {  # corpus: [(label, identifier, needle)]
    "chrysostom-pauline-migne-pg60-63": [
        ("In epistulam ad Galatas commentarius, the Latin title", "patrologiae_cursus_completus_gr_vol_061", "Commontarius in Epistolam δὰ Galatas"),
        ("Gal 1:12, the lemma (PG 61:614)", "patrologiae_cursus_completus_gr_vol_061", "θρωπον. Οὐδὲ γὰρ ἐγὼ παρὰ ἀνθρώπου παρ"),
        ("Gal 1:12, the comment (PG 61:614)", "patrologiae_cursus_completus_gr_vol_061", "ἀποκαλύψαι τὴν γνῶσιν")],
    "theodoret-pauline-migne-pg82": [
        ("Gal 1:12, the lemma", "patrologiae_cursus_completus_gr_vol_082", "Οὐδὲ γὰρ ἐγὼ παρ᾽ ἀνθρώπου παρέλαθον"),
        ("Gal 1:12, the comment", "patrologiae_cursus_completus_gr_vol_082", "αὐτῷ δὲ κατὰ τὴν ὁδὸν ἀπεχαλύφθη")],
    "jerome-commentarii-migne-pl26": [
        ("The volume's number", "sanctieusebiihie07jero", "TOMUS    XXVL"),
        ("Gal 1:12, the lemma", "sanctieusebiihie07jero", "ego  ab  homine  acccpi  illud,  ncquc  didici"),
        ("Gal 1:12, the comment (against Ebion and Photinus)", "sanctieusebiihie07jero", "et  Photini  dogma  conteritur"),
        ("Gal 1:12, on the word (PL 26:387)", "sanctieusebiihie07jero", "Scripturarum  est,  et  a  nullo  sapientum"),
        ("Gal 1:12, the editor's note naming John's Apocalypse", "sanctieusebiihie07jero", "relegatum  scripsisse  Apocalypsin")],
    "victorinus-pauline-migne-pl8": [
        ("Gal 1:12, the lemma", "patrologiae_cursus_completus_lat_vol_008", "Neque enim ego ab homine excepi"),
        ("Gal 1:12, the comment", "patrologiae_cursus_completus_lat_vol_008", "ipsarum rerum visio est")],
    "ambrosiaster-pauline-migne-pl17": [
        ("Gal 1:12, the lemma", "patrologiae_cursus_completus_lat_vol_017", "neque  enim  ego  ab  hombte"),
        ("Gal 1:12, the comment", "patrologiae_cursus_completus_lat_vol_017", "a Dei  Filio  dicit  se  didicisse")],
    "theodore-mopsuestia-pauline-swete-1880": [
        ("Gal 1:12, the lemma", "theodoriepiscopi0001hbsw", "nec enim ego ab homine suscepti illud"),
        ("Gal 1:12, the comment", "theodoriepiscopi0001hbsw", "per illam reuelationem quae de caelo")],
    "augustine-exegetica-migne-pl35": [
        ("Gal 1:11–12, the comment (Expositio)", "patrologiaecurs07saingoog", "Evangelium  quod  secundum  homioem  est,  menda-")],
    "pelagius-pauline-migne-pl30": [
        ("Gal 1:12, the comment", "patrologiae_cursus_completus_lat_vol_030", "Neque  a me  confluxi")],
    "oecumenius-migne-pg118-119": [
        ("Gal 1:11–12, the comment", "patrologicursus21migngoog", "τουτέστι, χατὰ Θεοῦ ἀποχάλυψιν")],
    "theophylact-pauline-migne-pg124": [
        ("Gal 1:12, the comment", "patrologicursus37migngoog", "Φησὶν οὖν, ὅτι Αὐτὸς ἐχεῖνος ἀπε-")],
    "luther-galatians-weimar": [
        ("The 1535 commentary on Gal 2:7–8, 'immediate'", "werkekritischege40luthuoft", "accepi  a  Deo,  idque  immediate")],
    "grotius-annotationes-nt-1826-1834": [
        ("Gal 1:12, the annotation", "hugonisgrotiian07grotgoog", "Non hoc me Gamaliel docuit")],
    "winer-galatas-1828": [
        ("Gal 1:12, the genitive", "pauliadgalatasep00wine", "esse.genitivüm subiecti")],
    "usteri-galater-1833": [
        ("Gal 1:12, the genitive", "commentarberdenb00uste", "ist Genitivus subjectivus")],
    "schott-thessalonicenses-galatas-1834": [
        ("Gal 1:12, the genitive", "epistolaepaulia00schogoog", "atque genit. obiecti, Theodoreto praeeunte")],
    "meyer-galater-1841": [
        ("Gal 1:12, the genitive", "10271631bsb", "nicht Genit. odjecti (Theodoret., Malthies, Schott)")],
    "sieffert-galater-1899": [
        ("Gal 1:12, the genitive, with Apk 1:1", "derbriefdiegalat00sief", "als gen. obj. zu erklären (Theodoret, Matthies, Schott")],
    "eadie-greek-text-1859-1883": [
        ("Gal 1:12, the genitive", "commentaryontheg00eadiuoft", "the genitive being that of author")],
    "zahn-kommentar-1907-1922": [
        ("Gal 1:12, the comment", "derbriefdespaul00zahngoog", "eine Selbstoffenbarung Christi das Ev bekommen habe")],
    "burton-galatians-icc-1920": [
        ("Gal 1:12, the comment", "criticalexegetic0035burt", "but of a personal experience")],
}


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def years(ids):
    ys = sorted({str(META[i].get("date") or "")[:4] for i in ids if META[i].get("date")})
    return ys


def payload(author, ids):
    ys = years(ids)
    late = [y for y in ys if y.isdigit() and int(y) >= 1900]
    base = f"{author}; the printing(s) of {', '.join(ys) if ys else 'the dates the Archive records'}."
    if late:
        return (base + " Every volume was published before 1931 and is public domain in the United States; outside the "
                "United States the author's term may run longer. The archive asserts no licence over the payload.")
    return base + " Public domain. The archive asserts no licence over the payload."


def ia(ident):
    m = META[ident]
    return {"source": "Internet Archive", "identifier": ident, "url": f"https://archive.org/details/{ident}",
            "files": [m.get("djvu") or f"{ident}_djvu.txt"], "catalogue": {k: m.get(k) for k in ("title", "date", "creator", "volume")}}


def seat(n, name, language, author, idents, scope):
    d = SEATS / name
    if d.exists():
        shutil.rmtree(d)
    (d / "text").mkdir(parents=True)
    rows, lst = [], []
    for ident in idents:
        src = ST / ident / f"{ident}_djvu.txt"
        fname = META[ident].get("djvu") or f"{ident}_djvu.txt"
        rel = f"original/{ident}/{fname}"
        (d / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, d / rel)
        rows.append(rel)
        raw = src.read_bytes().decode("utf-8")
        trel = f"text/{ident}.ocr.txt"
        (d / trel).write_text(raw.replace("\r\n", "\n").replace("\r", "\n"), encoding="utf-8")
        rows.append(trel)
        m = META[ident]
        lst.append({"slug": ident, "work": str(m.get("title")), "volume": m.get("volume"), "date": m.get("date"),
                    "text": trel, "originals": [rel], "lines": (d / trel).read_text(encoding="utf-8").count("\n")})
    (d / "MANIFEST.sha256").write_text("".join(f"{sha(d / r)}  {r}\n" for r in sorted(rows)))
    found, missing = [], []
    for label, ident, needle in LOCI.get(name, []):
        rel = f"text/{ident}.ocr.txt"
        t = (d / rel).read_text(encoding="utf-8")
        (found if needle in t else missing).append(f"{label} — '{needle}' ({rel})")
    meta = {"corpus": name, "seat": f"EA-CORPORA-45/{n:02d}", "title": scope, "author": author, "language": language,
            "edition": "; ".join(f"{w['work']}" + (f", {w['volume']}" if w['volume'] else "") + (f" ({str(w['date'])[:4]})" if w['date'] else "") for w in lst)
                       + " — the Archive's text layers",
            "license": {"payload": payload(author, idents), "record": SEAT_REC},
            "origin": {"items": [ia(i) for i in idents], "transport": TRANSPORT},
            "works": {"count": len(lst), "units": "one text file per volume", "list": lst},
            "normalization": DJVU_NORM, "scope": scope,
            "why_seated": "The reception of the Pauline and catholic letters in commentary, for Erasing the Reader (P23–P24).",
            "fetched": TODAY, "verified_loci": found, "loci_not_found": missing,
            "loci_note": None if LOCI.get(name) else "No locus read in this seat yet.",
            "lines_total": sum(w["lines"] for w in lst),
            "ruling": RULING, "research": RESEARCH, "spine": SPINE, "axn": None,
            "axn_note": "assigned at deposit, derived from MANIFEST.sha256 as for every seat"}
    (d / "source.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{meta['seat']} {name:42} vols {len(lst):2}  lines {meta['lines_total']:>8}  loci {len(found)}  missing {len(missing)}")
    if missing:
        print("   MISSING", missing)


ONLY = sys.argv[3:]  # optional: build only the named corpora
for line in (H / "seats45.tsv").read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    n, name, language, author, ids, scope = line.split("|")
    if ONLY and name not in ONLY:
        continue
    seat(int(n), name, language, author, ids.split(), scope)
