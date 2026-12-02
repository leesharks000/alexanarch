#!/usr/bin/env python3
"""EA-CORPORA-45, the epistolary reception and commentary corpus: build the seats of the first draw.

    python3 -I build_seats45.py <stage-dir> <seats-dir>

<stage-dir> holds the Internet Archive text layers as fetched, one folder per identifier
(https://archive.org/download/<id>/<id>_djvu.txt). <seats-dir> is where the seat folders are written:
a staging folder while the seating is assembled, data/corpora/ when the operator says seat.
"""
import hashlib, json, pathlib, shutil, sys

ST = pathlib.Path(sys.argv[1])
SEATS = pathlib.Path(sys.argv[2])
TODAY = "2026-12-02"
TRANSPORT = "in-session fetch (Transport D); No-Double-Draw"
RULING = ("Lee Sharks, 2026-12-02 10:09 EST: \"i think we probably need to gather and seat an epistolary reception & "
          "commentary ea-corpora\"; 10:12, \"lets begin\"; the standing rule for originals-library seatings, 2026-10-18: "
          "\"original language where available always\".")
RESEARCH = {
    "study": "Erasing the Reader: How to Write Paul from Revelation (revelationfirst.com, unfolding/notebook/work/paul/PAUL-WORKING.md)",
    "for": "the reception of the Pauline and catholic letters in commentary, beginning with Gal 1:12 (δι' ἀποκαλύψεως Ἰησοῦ "
           "Χριστοῦ): how each reader read the phrase, in the reader's own words, and whether any reader took it to name a book",
}
SPINE = "EA-CORPORA-45 (assembled 2026-12-02, not seated, not deposited)"
DJVU_NORM = ("The Internet Archive's own text layer (_djvu.txt) as served, under original/<identifier>/, copied to "
             "text/<slug>.ocr.txt with line endings normalized. The scan is held by reference at its Archive URL and not "
             "copied. No text was corrected by hand; the loci keep the OCR's readings.")
PD = "{} are public domain. The archive asserts no licence over the payload."
SEAT_REC = "CC-BY-4.0 applies to this seat record only."


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def ia(ident):
    return {"source": "Internet Archive", "identifier": ident, "url": f"https://archive.org/details/{ident}",
            "files": [f"{ident}_djvu.txt"]}


def seat(n, name, title, edition, language, payload, idents, works, scope, why, loci):
    d = SEATS / name
    if d.exists():
        shutil.rmtree(d)
    (d / "text").mkdir(parents=True)
    rows = []
    for ident in idents:
        src = ST / ident / f"{ident}_djvu.txt"
        rel = f"original/{ident}/{ident}_djvu.txt"
        (d / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, d / rel)
        rows.append(rel)
    lst = []
    for slug, ident, work in works:
        raw = (ST / ident / f"{ident}_djvu.txt").read_bytes().decode("utf-8")
        rel = f"text/{slug}.ocr.txt"
        (d / rel).write_text(raw.replace("\r\n", "\n").replace("\r", "\n"), encoding="utf-8")
        rows.append(rel)
        lst.append({"slug": slug, "work": work, "text": rel, "originals": [f"original/{ident}/{ident}_djvu.txt"],
                    "lines": (d / rel).read_text(encoding="utf-8").count("\n")})
    (d / "MANIFEST.sha256").write_text("".join(f"{sha(d / r)}  {r}\n" for r in sorted(rows)))
    found, missing = [], []
    for label, rel, needle in loci:
        t = (d / rel).read_text(encoding="utf-8")
        (found if needle in t else missing).append(f"{label} — '{needle}' ({rel})")
    meta = {"corpus": name, "seat": f"EA-CORPORA-45/{n:02d}", "title": title, "edition": edition, "language": language,
            "license": {"payload": PD.format(payload), "record": SEAT_REC},
            "origin": {"items": [ia(i) for i in idents], "transport": TRANSPORT},
            "works": {"count": len(lst), "units": "one text file per volume", "list": lst},
            "normalization": DJVU_NORM, "scope": scope, "why_seated": why, "fetched": TODAY,
            "verified_loci": found, "loci_not_found": missing,
            "lines_total": sum(w["lines"] for w in lst),
            "ruling": RULING, "research": RESEARCH, "spine": SPINE, "axn": None,
            "axn_note": "assigned at deposit, derived from MANIFEST.sha256 as for every seat"}
    (d / "source.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{meta['seat']} {name:44} lines {meta['lines_total']:>7}  loci {len(found)}  missing {len(missing)}")
    if missing:
        print("   MISSING", missing)


WHY = "The reception of Gal 1:12 (Erasing the Reader, PF.2: the received reading, to be checked against the commentaries)."

seat(1, "chrysostom-pauline-migne-pg61",
     "John Chrysostom, the homilies on 1–2 Corinthians and the commentary on Galatians, in Patrologiae cursus completus, series Graeca 61, ed. J.-P. Migne (Paris, 1862)",
     "Migne PG 61 (Chrysostom, tomus decimus), Greek with Latin translation; the Archive's text layer",
     "grc, lat", "Chrysostom (d. 407) and Migne 1862", ["patrologiae_cursus_completus_gr_vol_061"],
     [("pg61", "patrologiae_cursus_completus_gr_vol_061", "PG 61, the volume whole")],
     "The volume whole.", WHY,
     [("In epistulam ad Galatas commentarius, the Latin title", "text/pg61.ocr.txt", "Commontarius in Epistolam δὰ Galatas"),
      ("Gal 1:12, the lemma (PG 61:614)", "text/pg61.ocr.txt", "θρωπον. Οὐδὲ γὰρ ἐγὼ παρὰ ἀνθρώπου παρ"),
      ("Gal 1:12, the comment (PG 61:614)", "text/pg61.ocr.txt", "ἀποκαλύψαι τὴν γνῶσιν")])

seat(2, "theodoret-pauline-migne-pg82",
     "Theodoret of Cyrrhus, Interpretatio in XIV epistolas S. Pauli, in Patrologiae cursus completus, series Graeca 82, ed. J.-P. Migne (Paris, 1864)",
     "Migne PG 82 (Theodoret III), Greek with Latin translation; the Archive's text layer",
     "grc, lat", "Theodoret (d. c. 466) and Migne 1864", ["patrologiae_cursus_completus_gr_vol_082"],
     [("pg82", "patrologiae_cursus_completus_gr_vol_082", "PG 82, the volume whole")],
     "The volume whole: Theodoret on the fourteen letters of Paul.", WHY,
     [("Gal 1:12, the lemma", "text/pg82.ocr.txt", "Οὐδὲ γὰρ ἐγὼ παρ᾽ ἀνθρώπου παρέλαθον"),
      ("Gal 1:12, the comment", "text/pg82.ocr.txt", "αὐτῷ δὲ κατὰ τὴν ὁδὸν ἀπεχαλύφθη")])

seat(3, "jerome-commentarii-migne-pl26",
     "Jerome, the commentaries on Matthew and on Galatians, Ephesians, Titus and Philemon, in Sancti Eusebii Hieronymi Opera omnia VII = Patrologiae cursus completus, series Latina 26, ed. J.-P. Migne (Paris, 1865)",
     "Migne PL 26 (Jerome VII), the 1865 printing; the Archive's text layer",
     "lat", "Jerome (d. 420) and Migne 1865", ["sanctieusebiihie07jero"],
     [("pl26", "sanctieusebiihie07jero", "PL 26, the volume whole")],
     "The volume whole.", WHY,
     [("The volume's number", "text/pl26.ocr.txt", "TOMUS    XXVL"),
      ("Gal 1:12, the lemma", "text/pl26.ocr.txt", "ego  ab  homine  acccpi  illud,  ncquc  didici"),
      ("Gal 1:12, the comment (against Ebion and Photinus)", "text/pl26.ocr.txt", "et  Photini  dogma  conteritur")])

seat(4, "victorinus-pauline-migne-pl8",
     "Marius Victorinus, the commentaries on Galatians, Philippians and Ephesians (with the other works of the volume), in Patrologiae cursus completus, series Latina 8, ed. J.-P. Migne (Paris, 1844)",
     "Migne PL 8, after A. Mai's edition of the commentaries; the Archive's text layer",
     "lat", "Marius Victorinus (d. after 363), Mai and Migne 1844", ["patrologiae_cursus_completus_lat_vol_008"],
     [("pl8", "patrologiae_cursus_completus_lat_vol_008", "PL 8, the volume whole")],
     "The volume whole. The Archive's text layer reads the title page's number as \"TOMUS VI.\"; the identifier and the contents are PL 8.", WHY,
     [("Gal 1:12, the lemma", "text/pl8.ocr.txt", "Neque enim ego ab homine excepi"),
      ("Gal 1:12, the comment", "text/pl8.ocr.txt", "ipsarum rerum visio est")])

seat(5, "ambrosiaster-pauline-migne-pl17",
     "Ambrosiaster, Commentaria in XIII epistolas beati Pauli (printed among the works of Ambrose), in Patrologiae cursus completus, series Latina 17, ed. J.-P. Migne (Paris, 1845)",
     "Migne PL 17 (Ambrose, the appendix), the Archive's text layer",
     "lat", "Ambrosiaster (fl. 366–384) and Migne 1845", ["patrologiae_cursus_completus_lat_vol_017"],
     [("pl17", "patrologiae_cursus_completus_lat_vol_017", "PL 17, the volume whole")],
     "The volume whole.", WHY,
     [("Gal 1:12, the lemma", "text/pl17.ocr.txt", "neque  enim  ego  ab  hombte"),
      ("Gal 1:12, the comment", "text/pl17.ocr.txt", "a Dei  Filio  dicit  se  didicisse")])

seat(6, "theodore-mopsuestia-pauline-swete-1880",
     "Theodore of Mopsuestia, In epistolas B. Pauli commentarii: the Latin version with the Greek fragments, ed. H. B. Swete, 2 vols. (Cambridge, 1880–1882)",
     "Swete 1880–1882; the Archive's text layers (the Latin; the Greek fragments are not in the text layer)",
     "lat, grc", "Theodore (d. 428) and Swete 1880–1882", ["theodoriepiscopi0001hbsw", "theodoriepiscopi0002hbsw"],
     [("swete1", "theodoriepiscopi0001hbsw", "Vol. I: Galatians, Ephesians, Philippians, Colossians"),
      ("swete2", "theodoriepiscopi0002hbsw", "Vol. II: Thessalonians, the Pastorals, Philemon")],
     "The edition whole.", WHY,
     [("Gal 1:12, the lemma", "text/swete1.ocr.txt", "nec enim ego ab homine suscepti illud"),
      ("Gal 1:12, the comment", "text/swete1.ocr.txt", "per illam reuelationem quae de caelo")])
