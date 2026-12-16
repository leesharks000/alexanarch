#!/usr/bin/env python3
"""EA-CORPORA-48, the performance and ritual seating with the Jewish literature shelf: build the seats.

    python3 -I build_seats48.py <stage-dir> <seats-dir> [corpus ...]

<stage-dir> holds
  sefaria/raw/<key>/{index.json,text.json}  each fetched in session from the Sefaria API (v2 raw index; v3 texts, one
                                            Hebrew version named per title, complex schemas walked node by node);
  ia/<identifier>/<file>_djvu.txt           each fetched in session from https://archive.org/download/<id>/<file>;
  tei/<file>.xml                            fetched from PerseusDL/canonical-greekLit at the pinned commit.
<seats-dir> is a staging folder while the seating is assembled, data/corpora/ when the operator says seat.
Every seat verifies the loci named in LOCI; a locus not found is recorded, never an error. The form of build_seats47.py.
"""
import hashlib, html, json, pathlib, re, shutil, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
ST = pathlib.Path(sys.argv[1]); SEATS = pathlib.Path(sys.argv[2]); ONLY = sys.argv[3:]
META = json.loads((H / "ia-metadata.json").read_text(encoding="utf-8"))
PICKS = json.loads((H / "sefaria-picks.json").read_text(encoding="utf-8"))
TODAY = "2026-12-16"
TRANSPORT = "in-session fetch (Transport D); No-Double-Draw"
RULING = ("Lee Sharks, 2026-12-16 EST: 13:39 \"yes, altho lets do a broader sweep on performance and ritual research and "
          "primaries available for seating, and scan for primary weve neglected to seat but made use of since the last ea-corpora\"; "
          "14:04 \"yes lets gather those up w a broader jewish lit seating, i dont believe we have the mishnah yet\", answering the "
          "question whether to seat them as EA-CORPORA-48 and build the deposit under Rebekah Cranes, in Alexanarch; the standing "
          "rule for originals-library seatings, 2026-10-18: \"original language where available always\".")
RESEARCH = {"study": "The Circuit (Sparrow Wells, working draft, revelationfirst.com), the theory of communal dramaturgy opened 2026-12-16; "
                     "and the primaries used since EA-CORPORA-47 (#1828) without a seat: deposits #1829–#1854 and the revelationfirst working files",
            "for": "attested contexts of performance and ritual around Revelation and the letters (gathered hearing, scripted response, "
                   "reader and translator, speaking in turn, church orders, hymnody, the arena and the triumph, the passion staged), "
                   "and the Jewish literature the archive had not seated: Mishnah, Tosefta, both Talmuds, the targums, midrash, early mystical texts"}
SPINE = "EA-CORPORA-48 (assembled 2026-12-16, not seated, not deposited)"
SEAT_REC = "CC-BY-4.0 applies to this seat record only."
NORM_IA = ("The Internet Archive's own text layer (_djvu.txt) as served, under original/<identifier>/, copied to text/<slug>.ocr.txt "
           "with line endings normalized. The scan is held by reference at its Archive URL and not copied. No text was corrected "
           "by hand; the loci keep the OCR's readings.")
NORM_SEF = ("The Sefaria responses as served, under original/<slug>/ (text.json: the v3 text of the named version, node by node; "
            "index.json: the v2 raw index). text/<slug>.txt flattens each title in order, one segment per line, headed by its "
            "reference ([Title chapter:segment], a Talmud page as daf and side, 2a, 2b), with Sefaria's inline footnotes "
            "(<i class=\"footnote\">) and their markers removed, other markup stripped, HTML entities decoded and whitespace "
            "collapsed. No text was corrected by hand.")
NORM_TEI = "TEI reduced to plain text with the edition's section numbers kept, notes dropped. No text corrected by hand."

PD = lambda who: f"{who}; published before 1931, public domain."

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def norm(s):
    return " ".join(unicodedata.normalize("NFC", s).split())

def plain(name):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-")

slug = lambda t: re.sub(r"[^A-Za-z0-9]+", "-", t).strip("-").lower()

# ---------------------------------------------------------------- Sefaria
def pick(title, vt=None):
    for p, t, (v, lic, src) in PICKS:
        if t == title and (vt is None or v == vt):
            return p, t, v, lic, src
    raise KeyError((title, vt))

def rawdir(t, vt):
    return ST / "sefaria/raw" / (slug(t) + "--" + slug(vt)[:40])

FN = re.compile(r'<sup[^>]*class="footnote-marker"[^>]*>.*?</sup>|<i[^>]*class="footnote"[^>]*>.*?</i>', re.S)
def clean(s):
    s = FN.sub("", s)
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"<[^>]+>", "", s)
    return " ".join(html.unescape(s).split())

def lab(at, i):
    return f"{i // 2 + 1}{'ab'[i % 2]}" if at == "Talmud" else str(i + 1)

def walk(x, ats, path=()):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, list):
        at = ats[len(path)] if ats and len(path) < len(ats) else "Integer"
        for i, y in enumerate(x):
            yield from walk(y, ats, path + (lab(at, i),))

def flatten(t, vt, lic):
    d = json.loads((rawdir(t, vt) / "text.json").read_text(encoding="utf-8"))
    lines = [f"[{t} · {vt} · {lic}]"]
    empty = []
    for part in d["parts"]:
        if part.get("text") in (None, [], ""):
            empty.append(part["ref"] + (f" ({part['error']})" if part.get("error") else ""))
            continue
        for path, seg in walk(part["text"], part.get("addressTypes") or []):
            c = clean(seg)
            if c:
                lines.append(f"[{part['ref']} {':'.join(path)}] {c}" if path else f"[{part['ref']}] {c}")
    return "\n".join(lines) + "\n", empty, d

def seat_sefaria(n, name, language, author, items, scope, why):
    """items: [(title, versionTitle or None)]"""
    d = SEATS / name
    if d.exists():
        shutil.rmtree(d)
    (d / "text").mkdir(parents=True)
    works, files, reqs, vers = [], [], [], {}
    for title, vt0 in items:
        p, t, vt, lic, src = pick(title, vt0)
        s = slug(t) if vt0 is None else slug(t) + "--" + slug(vt)[:24]
        txt, empty, raw = flatten(t, vt, lic)
        od = d / "original" / s; od.mkdir(parents=True)
        for f in ("text.json", "index.json"):
            shutil.copyfile(rawdir(t, vt) / f, od / f)
            files.append(f"original/{s}/{f}")
        (d / f"text/{s}.txt").write_text(txt, encoding="utf-8"); files.append(f"text/{s}.txt")
        w = {"slug": s, "work": t, "category": "/".join(x for x in p if x), "version": vt, "license_as_stated": lic,
             "version_source": src, "text": f"text/{s}.txt", "originals": [f"original/{s}/text.json", f"original/{s}/index.json"],
             "lines": txt.count("\n") - 1, "parts": len(raw["parts"])}
        if empty:
            w["parts_without_text"] = empty
        works.append(w)
        reqs.append(f"https://www.sefaria.org/api/v3/texts/{t.replace(' ', '_')}?version=hebrew|{vt}")
        vers.setdefault((vt, lic, src), []).append(t)
    (d / "MANIFEST.sha256").write_text("".join(f"{sha(d / r)}  {r}\n" for r in sorted(files)))
    lic_lines = []
    for (vt, lic, src), ts in vers.items():
        lic_lines.append(f"{vt}: {lic or 'none stated'}, as Sefaria states the version" + (f" (source: {src})" if src else "") +
                         f" [{len(ts)} title{'s' if len(ts) > 1 else ''}]")
    nc = any((lic or "").upper().startswith("CC-BY-NC") for (_, lic, _) in vers)
    unk = any((lic or "").lower() in ("unknown", "") for (_, lic, _) in vers)
    payload = "; ".join(lic_lines) + "."
    if nc:
        payload += (" The NC versions are redistributed under their own non-commercial terms, attributed; the payload/record split "
                    "is carried as for the DSS (EA-CORPORA-02/01) and the Talmud route seat (02/16).")
    if unk:
        payload += (" Where Sefaria states the licence as unknown, the printed edition named is the version's source and its date "
                    "is recorded; the archive makes no claim on the digital text and asserts nothing beyond what Sefaria states.")
    payload += " The archive asserts no licence over the payload."
    return finish(n, d, name, language, author, scope, why, works,
                  {"source": "Sefaria API (v3 texts; v2 raw index)", "requests": reqs, "transport": TRANSPORT}, payload, NORM_SEF,
                  "; ".join(dict.fromkeys(v for (v, _, _) in vers)))

# ---------------------------------------------------------------- Internet Archive
def seat_ia(n, name, language, author, items, scope, pd, why, flag=None):
    d = SEATS / name
    if d.exists():
        shutil.rmtree(d)
    (d / "text").mkdir(parents=True)
    works, origin, files = [], [], []
    for ident in items:
        m = META[ident]
        for fn, _ in m["djvu"]:
            pfn = plain(fn)
            rel = f"original/{ident}/{pfn}"
            (d / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ST / "ia" / ident / fn, d / rel)
            sl = ident if len(m["djvu"]) == 1 else plain(fn[:-len("_djvu.txt")])
            trel = f"text/{sl}.ocr.txt"
            (d / trel).write_text((d / rel).read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n"), encoding="utf-8")
            files += [rel, trel]
            w = {"slug": sl, "work": str(m.get("title")), "volume": m.get("volume"), "date": m.get("date"), "text": trel,
                 "originals": [rel], "lines": (d / trel).read_text(encoding="utf-8").count("\n")}
            if pfn != fn:
                w["served_as"] = fn
            works.append(w)
        origin.append({"source": "Internet Archive", "identifier": ident, "url": f"https://archive.org/details/{ident}",
                       "files": [f for f, _ in m["djvu"]], "catalogue": {k: m.get(k) for k in ("title", "date", "creator", "volume")}})
    (d / "MANIFEST.sha256").write_text("".join(f"{sha(d / r)}  {r}\n" for r in sorted(files)))
    ed = "; ".join(dict.fromkeys(str(META[i].get("title")) + (f", {META[i].get('volume')}" if META[i].get("volume") else "") +
                                 (f" ({str(META[i].get('date'))[:4]})" if META[i].get("date") else "") for i in items))
    return finish(n, d, name, language, author, scope, why, works, {"items": origin, "transport": TRANSPORT},
                  pd + " The archive asserts no licence over the payload.", NORM_IA, ed, flag)

# ---------------------------------------------------------------- Perseus TEI
PERSEUS_COMMIT = "a0ba24d352ce6fdd1c356ae1e6fdce3bf31221d0"
def tei_text(x):
    x = re.sub(r"<teiHeader.*?</teiHeader>", "", x, flags=re.S)
    x = re.sub(r"<note\b.*?</note>", "", x, flags=re.S)
    x = re.sub(r'<div[^>]*subtype="section"[^>]*n="([^"]+)"[^>]*>', r"\n[§\1] ", x)
    x = re.sub(r'<milestone[^>]*unit="section"[^>]*n="([^"]+)"[^>]*/>', r"\n[§\1] ", x)
    x = re.sub(r"<[^>]+>", " ", x)
    x = html.unescape(x)
    return "\n".join(" ".join(l.split()) for l in x.split("\n") if l.strip()) + "\n"

def seat_tei(n, name, language, author, fn, path, scope, why):
    d = SEATS / name
    if d.exists():
        shutil.rmtree(d)
    (d / "text").mkdir(parents=True)
    (d / "original/perseus").mkdir(parents=True)
    shutil.copyfile(ST / "tei" / fn, d / "original/perseus" / fn)
    hdr = (ST / "tei" / fn).read_text(encoding="utf-8")
    t = tei_text(hdr)
    stem = fn[:-4]
    (d / f"text/{stem}.txt").write_text(t, encoding="utf-8")
    files = [f"original/perseus/{fn}", f"text/{stem}.txt"]
    (d / "MANIFEST.sha256").write_text("".join(f"{sha(d / r)}  {r}\n" for r in sorted(files)))
    lic = re.search(r"<licence[^>]*>(.*?)</licence>", hdr, re.S)
    lic = " ".join(re.sub(r"<[^>]+>", " ", lic.group(1)).split()) if lic else "as stated in the teiHeader"
    works = [{"slug": stem, "work": scope, "text": f"text/{stem}.txt", "originals": files[:1], "lines": t.count("\n")}]
    return finish(n, d, name, language, author, scope, why, works,
                  {"items": [{"source": "Perseus Digital Library, canonical-greekLit", "repository": "https://github.com/PerseusDL/canonical-greekLit",
                              "commit": PERSEUS_COMMIT, "file": path}], "transport": TRANSPORT},
                  f"The TEI is the Perseus Digital Library's ({lic}), redistributed under the same licence and attributed; the underlying edition is public domain. The archive asserts no licence over the payload.",
                  NORM_TEI, scope)

# ---------------------------------------------------------------- record
def finish(n, d, name, language, author, scope, why, works, origin, payload, normalization, edition, flag=None):
    found, missing = [], []
    for label, fs, needle in LOCI.get(name, []):
        texts = [w["text"] for w in works] if fs == "*" else [w["text"] for w in works if w["slug"] == fs]
        hit = [t for t in texts if norm(needle) in norm((d / t).read_text(encoding="utf-8"))]
        (found if hit else missing).append(f"{label} — '{needle}' ({', '.join(hit[:3] or texts[:3])}{' …' if len(hit or texts) > 3 else ''})")
    meta = {"corpus": name, "seat": f"EA-CORPORA-48/{n:02d}", "title": scope, "author": author, "language": language,
            "edition": edition, "license": {"payload": payload, "record": SEAT_REC}, "origin": origin,
            "works": {"count": len(works), "units": "one text file per title, volume or file", "list": works},
            "normalization": normalization, "scope": scope, "why_seated": why, "fetched": TODAY,
            "verified_loci": found, "loci_not_found": missing, "loci_note": None if LOCI.get(name) else "No locus read in this seat yet.",
            "lines_total": sum(w["lines"] for w in works), "ruling": RULING, "research": RESEARCH, "spine": SPINE, "axn": None,
            "axn_note": "assigned at deposit, derived from MANIFEST.sha256 as for every seat"}
    if flag:
        meta["text_layer_flag"] = flag
    (d / "source.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{meta['seat']} {name:44} works {len(works):4}  lines {meta['lines_total']:>8}  loci {len(found)}  missing {len(missing)}")
    for m in missing:
        print("   MISSING", m)
    return meta

# ---------------------------------------------------------------- the seats
def titles(cat_test):
    return [(t, None) for p, t, _ in PICKS if cat_test(p, t)]

MISH_V, MISH_K = "Mishnah, ed. Romm, Vilna 1913", "Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri"
TOS_V = lambda p, t: p[:2] == ["Tosefta", "Vilna Edition"]
TOS_L = lambda p, t: p[:2] == ["Tosefta", "Lieberman Edition"]
BAVLI = lambda p, t: p[:2] == ["Talmud", "Bavli"] and p[2] != "Minor Tractates"
MINOR = lambda p, t: p[:3] == ["Talmud", "Bavli", "Minor Tractates"]
YERU = lambda p, t: p[:2] == ["Talmud", "Yerushalmi"]
ONK = lambda p, t: p[:3] == ["Tanakh", "Targum", "Onkelos"]
TJ_PROPH = lambda p, t: p[:3] == ["Tanakh", "Targum", "Targum Jonathan"] and not any(b in t for b in ("Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy"))
TJ_TORAH = lambda p, t: (p[:3] == ["Tanakh", "Targum", "Targum Jonathan"] and any(b in t for b in ("Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy"))) or p[:3] == ["Tanakh", "Targum", "Targum Jerusalem"]
TWRIT = lambda p, t: p[:3] == ["Tanakh", "Targum", "Aramaic Targum"] or t in ("Targum of I Chronicles", "Targum of II Chronicles", "Targum Sheni on Esther")
MHAL = lambda p, t: p == ["Midrash", "Halakhah"]
MRAB = lambda p, t: p == ["Midrash", "Aggadah", "Midrash Rabbah"]
MAGG = lambda p, t: (p == ["Midrash", "Aggadah"] and t != "Otzar Midrashim") or p == ["Midrash", "Aggadah", "Seder Olam Rabbah"] or t == "Megillat Antiochus"
MYST = lambda p, t: p[0] == "Kabbalah"

SEF = [
 ("mishnah-vilna-1913", "heb", "The Mishnah", [(t, MISH_V) for p, t, (v, _, _) in PICKS if v == MISH_V],
  "The Mishnah, the sixty-three tractates, in the text of the Romm edition (Vilna, 1913), as Sefaria serves it: with Megillah 4 (the reader and the translator) and Sukkah 3–5 (the Hallel answered, the water-drawing)"),
 ("mishnah-kaufmann", "heb", "The Mishnah", [(t, MISH_K) for p, t, (v, _, _) in PICKS if v == MISH_K],
  "The Mishnah in the text of the Kaufmann manuscript (Budapest, Kaufmann A 50), edited by Dan Be'eri, as Sefaria serves it: the witness beside the printed text"),
 ("tosefta-vilna", "heb", "The Tosefta", titles(TOS_V),
  "The Tosefta in the Vilna edition, the six orders, as Sefaria serves it: with Sukkah 4 (the great synagogue of Alexandria, the scarf waved for the Amen, the assembly seated by trade)"),
 ("tosefta-lieberman", "heb", "The Tosefta; Saul Lieberman (ed.)", titles(TOS_L),
  "The Tosefta in Lieberman's edition, Zeraim, Moed, Nashim and the Bavot, as Sefaria serves it"),
 ("talmud-bavli-wikisource", "heb, arc", "The Babylonian Talmud", titles(BAVLI),
  "The Babylonian Talmud, the thirty-seven tractates with gemara, in the Wikisource text as Sefaria serves it: the harvest the route seat (EA-CORPORA-02/16) queued, with Megillah 9a (the seventy-two elders) and Sukkah 51b (the basilica of Alexandria)"),
 ("talmud-bavli-minor-tractates", "heb, arc", "The minor tractates", titles(MINOR),
  "The minor tractates printed with the Babylonian Talmud (Vilna, 1883), with Avot de-Rabbi Natan in both recensions and Soferim (the reading of scripture in the assembly)"),
 ("talmud-yerushalmi-guggenheimer", "heb, arc", "The Jerusalem Talmud; Heinrich W. Guggenheimer (ed.)", titles(YERU),
  "The Jerusalem Talmud, the thirty-nine tractates, in Guggenheimer's text (Berlin, 1999–2015) as Sefaria serves it under CC-BY, with Megillah 4 (the translator beside the reader)"),
 ("targum-onkelos", "arc", "Targum Onkelos", titles(ONK),
  "Targum Onkelos to the five books, vocalized after the Yemenite Taj, as Sefaria serves it"),
 ("targum-jonathan-prophets", "arc", "Targum Jonathan", titles(TJ_PROPH),
  "Targum Jonathan to the Prophets, the Former and the Latter, in the Mikraot Gedolot text as Sefaria serves it"),
 ("targum-pseudo-jonathan-jerusalem", "arc", "Targum Pseudo-Jonathan; the Jerusalem Targum", titles(TJ_TORAH),
  "The Palestinian targums to the Torah: Targum Jonathan (Pseudo-Jonathan) to the five books, and the Jerusalem Targum (the Fragment Targum), as Sefaria serves them"),
 ("targum-writings", "arc", "The targums to the Writings", titles(TWRIT),
  "The targums to the Writings: Psalms, Proverbs, Job, the five scrolls, Chronicles, and the Second Targum to Esther, as Sefaria serves them"),
 ("midrash-halakhah", "heb", "The halakhic midrashim", titles(MHAL),
  "The halakhic midrashim: the Mekhilta of Rabbi Ishmael and of Rabbi Simeon ben Yohai, the Sifra, the Sifre to Numbers and to Deuteronomy, Sifre Zuta, Midrash Tannaim, as Sefaria serves them"),
 ("midrash-rabbah", "heb, arc", "Midrash Rabbah", titles(MRAB),
  "Midrash Rabbah, the ten: Bereshit, Shemot, Vayikra, Bamidbar, Devarim Rabbah and the five scrolls, as Sefaria serves them (Eikhah Rabbah on the destruction)"),
 ("midrash-aggadah", "heb, arc", "The aggadic midrashim", titles(MAGG),
  "The aggadic midrashim beside the Rabbah: the Tanhuma and Buber's Tanhuma, the two Pesiqtas, Pirqe de-Rabbi Eliezer, Tanna de-Be Eliyahu, Seder Olam, Midrash Tehillim, Mishle and Shemuel, and others, with the Aramaic Megillat Antiochus, as Sefaria serves them"),
 ("otzar-midrashim-1915", "heb, arc", "J. D. Eisenstein (ed.)", [("Otzar Midrashim", None)],
  "Eisenstein's Otzar Midrashim (New York, 1915), the gathering of the small midrashim, the hekhalot and the apocalyptic pieces among them, as Sefaria serves it"),
 ("sefer-yetzirah-heikhalot-rabbati", "heb", "Sefer Yetzirah; Heikhalot Rabbati", titles(MYST),
  "Sefer Yetzirah in two recensions (Warsaw, 1884) and Heikhalot Rabbati in Wertheimer's edition, as Sefaria serves them: the throne-hymns sung before the glory"),
]
WHY_SEF = "The Jewish literature the archive had not seated (\"i dont believe we have the mishnah yet\"), gathered around the performance contexts of The Circuit: the reader and the translator, the answered Hallel, the assembly at Alexandria, the throne-hymn."

PERF = "A performance or ritual context for The Circuit (Sparrow Wells, 2026-12-16)."
USED = "A primary used since EA-CORPORA-47 without a seat."
IA = [
 ("church-orders-hauler-funk", "lat, grc", "E. Hauler (ed.); F. X. Funk (ed.)", ["didascaliaeapos00haulgoog", "didascaliaetcons00funk"],
  "The church orders: the Latin fragments of Verona, the Didascalia, the Apostolic Tradition and the canons (Hauler, Leipzig, 1900), and Funk's Didascalia et Constitutiones Apostolorum, vol. I (Paderborn, 1905), with the Apostolic Constitutions 2.57 (the reader on a raised place, the people answering the endings) and book 8",
  PD("Hauler died 1941, Funk 1907; published 1900 and 1905"), PERF, None),
 ("odes-of-solomon-harris-mingana-1916", "syc, eng", "J. Rendel Harris; J. Rendel Harris and A. Mingana (eds)", ["bwb_KU-773-127", "1916odespsalmsof01harruoft"],
  "The Odes and Psalms of Solomon: Harris's first edition, from the Syriac, with translation (Cambridge, 1909), and Harris and Mingana, vol. I, the Syriac text in facsimile and print (Manchester, 1916)",
  PD("Harris died 1941, Mingana 1937; published 1909 and 1916"), PERF,
  "The 1909 layer reads Harris's English and introduction. The Syriac of both volumes is in the page images; the 1916 layer's Syriac is OCR noise, carried as served and not a reading text."),
 ("passion-of-perpetua-robinson-1891", "lat, grc, eng", "J. Armitage Robinson (ed.)", ["MN5140ucmf_2"],
  "The Passion of S. Perpetua, the Latin and the Greek (Texts and Studies I.2, Cambridge, 1891): the arena, and the robes of Saturn and Ceres refused", PD("Robinson died 1933; published 1891"), PERF, None),
 ("ascension-of-isaiah-charles-1900", "lat, grc, eng", "R. H. Charles (ed.)", ["ascensionofisaia00unse"],
  "Charles, The Ascension of Isaiah (London, 1900): the Ethiopic translated, with the Greek fragment, the Latin versions and the Slavonic in Latin: the seven heavens and their praise",
  PD("Charles died 1931; published 1900"), PERF,
  "The text layer reads Charles's English and Latin; the Greek fragment and the Ethiopic are in the page images and not machine-readable in the layer."),
 ("greek-enoch-flemming-radermacher-1901", "grc, deu", "J. Flemming and L. Radermacher (eds)", ["dasbuchhenoc00flem"],
  "Das Buch Henoch (GCS 5, Leipzig, 1901): the Greek of Panopolis and Syncellus, with the Ethiopic in German", PD("Flemming died 1914, Radermacher 1952; published 1901"), USED, None),
 ("petronius-buecheler-1904", "lat", "F. Buecheler (ed.)", ["petroniisaturae00varrgoog"],
  "Petronius, Saturae, with the Liber Priapeorum, ed. F. Buecheler, the fourth edition revised by W. Heraeus (Berlin, 1904): Trimalchio's Homeristae (59)", PD("Buecheler died 1908, Heraeus 1938; published 1904"), PERF, None),
 ("apuleius-metamorphoses-helm-1907", "lat", "R. Helm (ed.)", ["apuleiplatonici01helmgoog"],
  "Apuleius, Metamorphoses, ed. R. Helm (Teubner, Leipzig, 1907): book 11, the procession of Isis and the staged initiation", PD("Published 1907 (Helm died 1966)"), PERF, None),
 ("romanos-pitra-analecta-sacra-1876", "grc, lat", "J. B. Pitra (ed.)", ["analectasacraspicilegiosolesmensipar"],
  "Pitra, Analecta sacra spicilegio Solesmensi parata, vol. I (Paris, 1876): the kontakia of Romanos the Melode, sung with their refrains", PD("Pitra died 1889"), PERF, None),
 ("christus-patiens-brambs-1885", "grc", "J. G. Brambs (ed.)", ["christuspatienst00greguoft"],
  "Christus patiens, the Byzantine passion drama under Gregory Nazianzen's name, ed. J. G. Brambs (Teubner, Leipzig, 1885)", PD("Published 1885; the editor's death date is not established here"), PERF, "The Greek of this layer is legible only in part; much is read as Latin letters."),
 ("field-hexapla-1875", "grc, heb, lat", "F. Field (ed.)", ["origenis-hexaplorum-t.-1-1875", "origenis-hexaplorum-t.-2-1875"],
  "Field, Origenis Hexaplorum quae supersunt (Oxford, 1875), both volumes: Theodotion's ἐξεκέντησαν at Zech 12:10 (#1851)", PD("Field died 1885"), USED, None),
 ("nauck-tgf-1889", "grc, lat", "A. Nauck (ed.)", ["tragicorumgraeco00naucuoft"],
  "Nauck, Tragicorum Graecorum fragmenta, second edition (Leipzig, 1889): Euripides' fragments (#1853)", PD("Nauck died 1892"), USED, "The Greek is legible through heavy OCR noise, and parts of the Latin apparatus are read as Greek letters."),
 ("synoptic-lachmann-wilke-holtzmann", "deu, lat", "K. Lachmann; C. G. Wilke; H. J. Holtzmann", ["bub_gb_lkYEAAAAQAAJ", "derurevangelisto0000wilk", "lehrbuchderhisto00holtuoft"],
  "The Markan priority's founding papers as read for #1829: Lachmann, \"De ordine narrationum in evangeliis synopticis\", in Theologische Studien und Kritiken 8 (1835); Wilke, Der Urevangelist (Dresden and Leipzig, 1838); Holtzmann, Lehrbuch der historisch-kritischen Einleitung in das Neue Testament (Freiburg, 1886)",
  PD("Lachmann died 1851, Wilke 1854, Holtzmann 1910"), USED, "Wilke is carried in the copy whose layer passes the Fraktur test; two other Archive copies fail it."),
 ("swete-introduction-1900", "eng, grc", "H. B. Swete", ["introductiontool00swet"],
  "Swete, An Introduction to the Old Testament in Greek (Cambridge, 1900), with the Letter of Aristeas in Thackeray's text", PD("Swete died 1917"), USED, None),
 ("patrologia-graeca-37", "grc, lat", "J.-P. Migne (ed.)", ["patrologiaecursu37mignuoft"],
  "Patrologia Graeca 37 (Paris, 1857): Gregory Nazianzen's letters and poems, with the Iambi ad Seleucum (Amphilochius's canon: some say seven catholic letters, others three; Revelation counted spurious by most)",
  PD("Migne died 1875"), USED, None),
 ("augustine-epistulae-csel-34-2", "lat", "A. Goldbacher (ed.)", ["corpusscriptoru06wissgoog"],
  "Augustine, Epistulae 31–123, ed. A. Goldbacher (CSEL 34.2, Vienna, 1898), with Ep. 93 to Vincentius", PD("Goldbacher died 1924"), USED, None),
 ("aesop-fabulae-1868", "grc", "Aesop", ["aesopicaefabula00aesogoog"],
  "Aesopicae fabulae ad optimorum librorum fidem accurate editae (Leipzig: Holtze, 1868)", PD("Published 1868"), USED,
  "The Greek of this layer is legible but read through heavy OCR noise."),
 ("horner-sahidic-nt-1911-1924", "cop, eng", "G. W. Horner (ed.)",
  ["copticversionofn01unse", "copticversionofn02hornuoft", "copticversionofn03hornuoft", "copticversionofn04hornuoft",
   "copticversionofn05hornuoft", "copticversionofn06hornuoft", "copticversionofn07hornuoft"],
  "Horner, The Coptic Version of the New Testament in the Southern Dialect, otherwise called Sahidic and Thebaic (Oxford, 1911–1924), the seven volumes",
  PD("Horner died 1930; published 1911–1924"), USED,
  "The text layer reads Horner's English translation and apparatus; the Sahidic is in the page images and not machine-readable in the layer. The Sahidica New Testament of Coptic SCRIPTORIUM is under its own licence and is not seated."),
]

LOCI = {}
_L = H / "loci48.json"
if _L.exists():
    LOCI = {k: [tuple(x) for x in v] for k, v in json.loads(_L.read_text(encoding="utf-8")).items()}

ORDER = [x[0] for x in SEF] + ["lycurgus-leocrates"] + [x[0] for x in IA]

if __name__ == "__main__":
    n = 0
    for name, lang, author, items, scope in SEF:
        n += 1
        if not ONLY or name in ONLY:
            seat_sefaria(n, name, lang, author, items, scope, WHY_SEF)
    n += 1
    if not ONLY or "lycurgus-leocrates" in ONLY:
        seat_tei(n, "lycurgus-leocrates", "grc", "Lycurgus", "tlg0034.tlg001.perseus-grc2.xml",
                 "data/tlg0034/tlg001/tlg0034.tlg001.perseus-grc2.xml",
                 "Lycurgus, Against Leocrates (Perseus canonical-greekLit, perseus-grc2): 102, the law that Homer alone be recited at the Panathenaia", PERF)
    for name, lang, author, items, scope, pd, why, flag in IA:
        n += 1
        if not ONLY or name in ONLY:
            seat_ia(n, name, lang, author, items, scope, pd, why, flag)
