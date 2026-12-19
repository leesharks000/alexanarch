#!/usr/bin/env python3
"""EA-CORPORA-49, the sound seating: musicology ancient and modern, and the recording and aural archive, gathered for the Listening Room write-up
(A Life in Sound, frame v0.3, §8). Build the seats.

    python3 -I build_seats49.py <stage-dir> <seats-dir> [corpus ...]

<stage-dir> holds
  ia/<identifier>/<file>_djvu.txt   each fetched in session from https://archive.org/download/<id>/<file>, with ia/<identifier>/metadata.json;
  tei/<file>.xml                    from OpenGreekAndLatin/First1KGreek at the commit in tei-commits.txt;
  gut/pg<n>.txt                     Project Gutenberg plain text, https://www.gutenberg.org/ebooks/<n>.txt.utf-8.
<seats-dir> is a staging folder while the seating is assembled, data/corpora/ when the operator says seat.
Every seat verifies the loci named in LOCI; a locus not found is recorded, never an error. The form of build_seats48.py."""
import hashlib, html, json, pathlib, re, shutil, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
ST = pathlib.Path(sys.argv[1]); SEATS = pathlib.Path(sys.argv[2]); ONLY = sys.argv[3:]
META = json.loads((H / "ia-metadata.json").read_text(encoding="utf-8"))
F1K = re.search(r"f1k (\w+)", (H / "tei-commits.txt").read_text()).group(1)
TODAY = "2026-12-19"
TRANSPORT = "in-session fetch (Transport D); No-Double-Draw"
RULING = ("Lee Sharks, 2026-12-19 13:28 EST: \"in preparation for the listening room write up lets assemble a big ea-corpora seating of musicology "
          "ancient and modern, aural archives, and so on - review a life in sound draft and assemble whatever is available to seat\"; the standing "
          "rule for originals-library seatings, 2026-10-18: \"original language where available always\".")
RESEARCH = {"study": "A Life in Sound: Alice Thornburgh's Listening Room, and the Regathering of an Aural Being (frame draft v0.3, 2026-12-13, Lee Sharks with TACHYON; "
                     "not circulated), its §8 (where it stands historically) and §7 (the machine reader); with Computational Audial Criticism (#296)",
            "for": "the theory of music from the Greek harmonicists to the founding of Musikwissenschaft; the invention of sound recording and what it was "
                   "said to be for (the family record, the voice of the dead, memory as a phonograph); the first phonograph field recordings and the first "
                   "sound archives (Vienna, Berlin), and the ethnographic transcription of recorded song"}
SPINE = "EA-CORPORA-49 (assembled 2026-12-19, not seated, not deposited)"
SEAT_REC = "CC-BY-4.0 applies to this seat record only."
NORM_IA = ("The Internet Archive's own text layer (_djvu.txt) as served, under original/<identifier>/, copied to text/<slug>.ocr.txt "
           "with line endings normalized. The scan is held by reference at its Archive URL and not copied. No text was corrected "
           "by hand; the loci keep the OCR's readings.")
NORM_TEI = "TEI reduced to plain text with the edition's section numbers kept, notes dropped. No text corrected by hand."
NORM_GUT = ("Project Gutenberg's plain text as served, under original/; text/<slug>.txt is the book between Gutenberg's START and END markers, "
            "line endings normalized. Gutenberg's licence header and footer are kept in the original file. No text was corrected by hand.")
PD = lambda who: f"{who}; published before 1931, public domain."

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()
norm = lambda s: " ".join(unicodedata.normalize("NFC", s).split())
plain = lambda name: re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-")

def fresh(name):
    d = SEATS / name
    if d.exists():
        shutil.rmtree(d)
    (d / "text").mkdir(parents=True)
    return d

# ---------------------------------------------------------------- Internet Archive
def seat_ia(n, name, language, author, items, scope, pd, why, flag=None):
    d = fresh(name); works, origin, files = [], [], []
    for ident in items:
        m = META[ident]
        for fn, _ in m["djvu"]:
            pfn = plain(fn); rel = f"original/{ident}/{pfn}"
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
                       "files": [f for f, _ in m["djvu"]], "catalogue": {k: m.get(k) for k in ("title", "date", "creator", "volume")},
                       "rights_as_catalogued": m.get("rights")})
    (d / "MANIFEST.sha256").write_text("".join(f"{sha(d / r)}  {r}\n" for r in sorted(files)))
    ed = "; ".join(dict.fromkeys(str(META[i].get("title")) + (f", {META[i].get('volume')}" if META[i].get("volume") else "") +
                                 (f" ({str(META[i].get('date'))[:4]})" if META[i].get("date") else "") for i in items))
    return finish(n, d, name, language, author, scope, why, works, {"items": origin, "transport": TRANSPORT},
                  pd + " The archive asserts no licence over the payload.", NORM_IA, ed, flag)

# ---------------------------------------------------------------- First1KGreek TEI
def tei_text(x):
    x = re.sub(r"<teiHeader.*?</teiHeader>", "", x, flags=re.S)
    x = re.sub(r"<note\b.*?</note>", "", x, flags=re.S)
    x = re.sub(r'<div[^>]*subtype="(?:section|chapter|book)"[^>]*n="([^"]+)"[^>]*>', r"\n[§\1] ", x)
    x = re.sub(r'<milestone[^>]*unit="(?:section|page)"[^>]*n="([^"]+)"[^>]*/>', r"\n[§\1] ", x)
    x = re.sub(r"<[^>]+>", " ", x)
    x = html.unescape(x)
    return "\n".join(" ".join(l.split()) for l in x.split("\n") if l.strip()) + "\n"
def seat_tei(n, name, language, author, fns, scope, why):
    d = fresh(name); (d / "original/first1k").mkdir(parents=True); works, files, srcs = [], [], []
    for fn in fns:
        shutil.copyfile(ST / "tei" / fn, d / "original/first1k" / fn)
        hdr = (ST / "tei" / fn).read_text(encoding="utf-8"); t = tei_text(hdr); stem = fn[:-4]
        (d / f"text/{stem}.txt").write_text(t, encoding="utf-8")
        files += [f"original/first1k/{fn}", f"text/{stem}.txt"]
        src = re.search(r"<sourceDesc>(.*?)</sourceDesc>", hdr, re.S); src = " ".join(re.sub(r"<[^>]+>", " ", src.group(1)).split()) if src else None
        lic = re.search(r"<licence[^>]*>(.*?)</licence>", hdr, re.S); lic = " ".join(re.sub(r"<[^>]+>", " ", lic.group(1)).split()) if lic else "as stated in the teiHeader"
        grp, wk = fn.split(".")[:2]
        works.append({"slug": stem, "work": scope, "edition_as_encoded": src, "text": f"text/{stem}.txt", "originals": [f"original/first1k/{fn}"], "lines": t.count("\n")})
        srcs.append({"source": "First1KGreek (Open Greek and Latin)", "repository": "https://github.com/OpenGreekAndLatin/First1KGreek",
                     "commit": F1K, "file": f"data/{grp}/{wk}/{fn}", "licence": lic})
    (d / "MANIFEST.sha256").write_text("".join(f"{sha(d / r)}  {r}\n" for r in sorted(files)))
    return finish(n, d, name, language, author, scope, why, works, {"items": srcs, "transport": TRANSPORT},
                  f"The TEI is the First1KGreek project's ({srcs[0]['licence']}), redistributed under the same licence and attributed; the underlying editions are public domain. "
                  "The archive asserts no licence over the payload.", NORM_TEI, "; ".join(w["edition_as_encoded"] or "" for w in works))

# ---------------------------------------------------------------- Project Gutenberg
def seat_gut(n, name, language, author, num, scope, pd, why, edition, flag=None):
    d = fresh(name); (d / "original/gutenberg").mkdir(parents=True)
    raw = (ST / "gut" / f"pg{num}.txt").read_text(encoding="utf-8")
    shutil.copyfile(ST / "gut" / f"pg{num}.txt", d / f"original/gutenberg/pg{num}.txt")
    s = raw.replace("\r\n", "\n"); a = s.index("\n", s.index("*** START OF THE PROJECT GUTENBERG EBOOK")) + 1; b = s.index("*** END OF THE PROJECT GUTENBERG EBOOK")
    t = s[a:b].strip("\n") + "\n"; (d / f"text/{name}.txt").write_text(t, encoding="utf-8")
    files = [f"original/gutenberg/pg{num}.txt", f"text/{name}.txt"]
    (d / "MANIFEST.sha256").write_text("".join(f"{sha(d / r)}  {r}\n" for r in sorted(files)))
    works = [{"slug": name, "work": scope, "text": f"text/{name}.txt", "originals": files[:1], "lines": t.count("\n")}]
    return finish(n, d, name, language, author, scope, why, works,
                  {"items": [{"source": "Project Gutenberg", "ebook": num, "url": f"https://www.gutenberg.org/ebooks/{num}"}], "transport": TRANSPORT},
                  pd + " Project Gutenberg's text is used under its licence, whose header and footer stay in the original file; the archive asserts no licence over the payload.",
                  NORM_GUT, edition, flag)

# ---------------------------------------------------------------- record
def finish(n, d, name, language, author, scope, why, works, origin, payload, normalization, edition, flag=None):
    found, missing = [], []
    for label, needle in LOCI.get(name, []):
        texts = [w["text"] for w in works]
        hit = [t for t in texts if norm(needle) in norm((d / t).read_text(encoding="utf-8"))]
        (found if hit else missing).append(f"{label} — '{needle}' ({', '.join(hit[:3] or texts[:3])})")
    meta = {"corpus": name, "seat": f"EA-CORPORA-49/{n:02d}", "title": scope, "author": author, "language": language,
            "edition": edition, "license": {"payload": payload, "record": SEAT_REC}, "origin": origin,
            "works": {"count": len(works), "units": "one text file per title, volume or file", "list": works},
            "normalization": normalization, "scope": scope, "why_seated": why, "fetched": TODAY,
            "verified_loci": found, "loci_not_found": missing, "loci_note": None if LOCI.get(name) else "No locus read in this seat yet.",
            "lines_total": sum(w["lines"] for w in works), "ruling": RULING, "research": RESEARCH, "spine": SPINE, "axn": None,
            "axn_note": "assigned at deposit, derived from MANIFEST.sha256 as for every seat"}
    if flag:
        meta["text_layer_flag"] = flag
    (d / "source.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{meta['seat']} {name:46} works {len(works):3}  lines {meta['lines_total']:>8}  loci {len(found)}  missing {len(missing)}")
    for m in missing:
        print("   MISSING", m)
    return meta

# ---------------------------------------------------------------- the seats
ANC = "The Greek and Latin theory of music, the ancient layer of the musicology the write-up stands against (A Life in Sound §8)."
MOD = "The founding of musicology as a discipline, from the dictionaries and general histories to Musikwissenschaft, psychology of tone and the aesthetics of the moving form."
REC = "The invention of sound recording and what it was said to be for: the family record, the voices of the dying, memory as a phonograph (A Life in Sound §§2–3, 8)."
ARC = "The first phonograph field recordings and sound archives, and the transcription of recorded song (A Life in Sound §8: personal sound archives, how they were found and kept)."
TEI = [
 ("aristoxenus-harmonica-macran-1902", "grc", "Aristoxenus", ["tlg0088.tlg001.1st1K-grc1.xml"],
  "Aristoxenus, Ἁρμονικὰ στοιχεῖα (Elementa harmonica), in Macran's edition (The Harmonics of Aristoxenus, Oxford, 1902), as First1KGreek encodes it"),
 ("nicomachus-harmonica-jan-1895", "grc", "Nicomachus of Gerasa", ["tlg0358.tlg002.1st1K-grc1.xml", "tlg0358.tlg004.1st1K-grc1.xml"],
  "Nicomachus of Gerasa, Harmonicum enchiridion and the Excerpta, in Jan's Musici scriptores Graeci (Leipzig, 1895), as First1KGreek encodes them"),
 ("ptolemy-musica-excerpt-jan-1895", "grc", "Claudius Ptolemaeus", ["tlg0363.tlg011.1st1K-grc1.xml"],
  "Ptolemy, the 'Musica' excerpt in Jan's Musici scriptores Graeci (Leipzig, 1895), as First1KGreek encodes it; the Harmonica whole is in Wallis (49/10)"),
 ("euclid-sectio-canonis-menge-jan", "grc", "Euclid (attributed)", ["tlg1799.tlg015.1st1K-grc1.xml", "tlg1799.tlg015.1st1K-grc2.xml"],
  "The Sectio canonis attributed to Euclid (Κατατομὴ κανόνος), in Menge's Euclidis Opera VIII (Leipzig, 1916) and in Jan (1895), as First1KGreek encodes them"),
]
IA = [
 ("jan-musici-scriptores-graeci-1895", "grc, lat", "K. von Jan (ed.)", ["musiciscriptoresjank"],
  "Jan, Musici scriptores Graeci (Teubner, Leipzig, 1895): Aristotle (the musical Problems), Euclid, Nicomachus, Bacchius, Gaudentius, Alypius, with the Cleonidean Isagoge",
  PD("Jan died 1899; published 1895"), ANC, "The Greek reads in the layer with OCR noise."),
 ("jan-melodiarum-reliquiae-1899", "grc, lat", "K. von Jan (ed.)", ["musiciscriptores00jank"],
  "Jan, Musici scriptores Graeci, Supplementum: melodiarum reliquiae (Leipzig, 1899): the surviving notated melodies, the Delphic hymns and the epitaph of Seikilos among them",
  PD("Jan died 1899; published 1899"), ANC, "The musical notation is in the page images; the layer reads the Latin and some Greek."),
 ("aristides-quintilianus-jahn-1882", "grc, lat", "Aristides Quintilianus; A. Jahn (ed.)", ["demusicanuncpri00quingoog"],
  "Aristides Quintilianus, Περὶ μουσικῆς (De musica), ed. A. Jahn (Berlin, 1882)", PD("Jahn died 1900; published 1882"), ANC, "The Greek reads in the layer with OCR noise."),
 ("philodemus-de-musica-kemke-1884", "grc, lat", "Philodemus; J. Kemke (ed.)", ["philodemidemusic00phil"],
  "Philodemus, De musica, the Herculaneum fragments, ed. J. Kemke (Teubner, Leipzig, 1884)", PD("Published 1884"), ANC,
  "Much of the Latin apparatus is read as Greek letters, and the papyrus Greek reads through heavy OCR noise; three Archive copies were compared and none reads better."),
 ("pseudo-plutarch-de-musica-weil-reinach-1900", "grc, fra", "[Plutarch]; H. Weil and Th. Reinach (eds)", ["plutarquedelamu00plutgoog"],
  "Plutarque, De la musique (Περὶ μουσικῆς), ed. H. Weil and Th. Reinach, Greek text with French translation and commentary (Paris, 1900)",
  PD("Weil died 1909, Reinach 1928; published 1900"), ANC, None),
 ("wallis-opera-mathematica-iii-1699", "grc, lat", "J. Wallis (ed.)", ["bub_gb_QQjv6qFa-QoC"],
  "Wallis, Opera mathematica, vol. III (Oxford, 1699): Ptolemy's Harmonica in three books, Porphyry's commentary on it, first edited here, and Manuel Bryennius's Harmonica, Greek with Latin",
  PD("Wallis died 1703"), ANC, "The Greek reads in the layer through the noise of a seventeenth-century fount."),
 ("boethius-de-institutione-musica-friedlein-1867", "lat", "Boethius; G. Friedlein (ed.)", ["aniciimanliitor00friegoog"],
  "Boethius, De institutione arithmetica and De institutione musica, ed. G. Friedlein (Teubner, Leipzig, 1867)", PD("Friedlein died 1875; published 1867"), ANC, None),
 ("martianus-capella-eyssenhardt-1866", "lat", "Martianus Capella; F. Eyssenhardt (ed.)", ["martianuscapella00mart"],
  "Martianus Capella, De nuptiis Philologiae et Mercurii, ed. F. Eyssenhardt (Teubner, Leipzig, 1866): book IX, Harmonia", PD("Eyssenhardt died 1901; published 1866"), ANC, None),
 ("isidore-etymologiae-lindsay-1911-i", "lat", "Isidore of Seville; W. M. Lindsay (ed.)", ["isidorihispalensisetymololindsay1"],
  "Isidore, Etymologiae, ed. W. M. Lindsay (Oxford, 1911), vol. I: book III, De musica, with the dictum that sounds perish unless held in memory, since they cannot be written",
  PD("Published 1911"), ANC, None),
 ("guido-micrologus-hermesdorff-1876", "lat, deu", "Guido of Arezzo; M. Hermesdorff (ed.)", ["micrologusguido00hermgoog"],
  "Micrologus Guidonis de disciplina artis musicae, Latin with German translation, ed. M. Hermesdorff (Trier, 1876)", PD("Published 1876"), ANC,
  "The German is in Fraktur and reads through OCR noise; the Latin reads."),
 ("gerbert-scriptores-iii-1784", "lat", "M. Gerbert (ed.)", ["bub_gb_nGRYgiavOJMC"],
  "Gerbert, Scriptores ecclesiastici de musica sacra potissimum, vol. III (St. Blasien, 1784): Franco of Cologne and the theory of measured music", PD("Gerbert died 1793"), ANC, None),
 ("coussemaker-scriptores-ii-1867", "lat, fra", "E. de Coussemaker (ed.)", ["bub_gb_0EgoAAAAYAAJ"],
  "Coussemaker, Scriptorum de musica medii aevi nova series, vol. II (Paris, 1867)", PD("Coussemaker died 1876"), ANC, None),
 ("rousseau-dictionnaire-de-musique-1768", "fra", "Jean-Jacques Rousseau", ["dictionmusique1768rousuoft"],
  "Rousseau, Dictionnaire de musique (Paris, 1768)", PD("Rousseau died 1778"), MOD, None),
 ("burney-general-history-i-1776", "eng", "Charles Burney", ["generalhistoryofburn"],
  "Burney, A General History of Music, from the Earliest Ages to the Present Period, vol. I (London, 1776)", PD("Burney died 1814"), MOD, None),
 ("forkel-allgemeine-geschichte-i-1788", "deu", "Johann Nikolaus Forkel", ["allgemeinegeschi00fork"],
  "Forkel, Allgemeine Geschichte der Musik, vol. I (Leipzig, 1788)", PD("Forkel died 1818"), MOD, "The Fraktur reads through OCR noise."),
 ("helmholtz-tonempfindungen-1865", "deu", "Hermann von Helmholtz", ["b21717114"],
  "Helmholtz, Die Lehre von den Tonempfindungen als physiologische Grundlage für die Theorie der Musik, second edition (Braunschweig, 1865)", PD("Helmholtz died 1894"), MOD, None),
 ("gevaert-musique-antiquite-i-1875", "fra", "F.-A. Gevaert", ["histoireettheori00geva"],
  "Gevaert, Histoire et théorie de la musique de l'antiquité, vol. I (Ghent, 1875)", PD("Gevaert died 1908"), MOD, None),
 ("westphal-musik-griechischen-alterthumes-1883", "deu, grc", "Rudolf Westphal", ["diemusikdesgriec00west"],
  "Westphal, Die Musik des griechischen Alterthumes (Leipzig, 1883)", PD("Westphal died 1892"), MOD, None),
 ("stumpf-tonpsychologie-1883-1890", "deu", "Carl Stumpf", ["tonpsychologie01stumgoog", "tonpsychologie00stumgoog"],
  "Stumpf, Tonpsychologie, vol. I (Leipzig, 1883) and vol. II (1890)", PD("Published 1883 and 1890"), MOD, None),
 ("vierteljahrsschrift-musikwissenschaft-i-1885", "deu", "F. Chrysander, Ph. Spitta and G. Adler (eds)", ["vierteljahrssch23unkngoog"],
  "Vierteljahrsschrift für Musikwissenschaft, vol. I (Leipzig, 1885): Guido Adler, \"Umfang, Methode und Ziel der Musikwissenschaft\", the founding programme of the discipline",
  PD("Published 1885"), MOD, None),
 ("stumpf-anfaenge-der-musik-1911", "deu", "Carl Stumpf", ["dieanfngedermu00stum"],
  "Stumpf, Die Anfänge der Musik (Leipzig, 1911), with recorded and transcribed melodies", PD("Published 1911"), MOD, None),
 ("edison-phonograph-and-its-future-1878", "eng", "Thomas A. Edison", ["jstor-25110210"],
  "Edison, \"The Phonograph and Its Future\", The North American Review 126 (May 1878), 527–536: the family record, \"the sayings, the voices, and the last words of the dying\"",
  PD("Published 1878"), REC, None),
 ("du-moncel-telephone-microphone-phonographe-1878", "fra", "Th. du Moncel", ["letlphonelemicr00moncgoog"],
  "Du Moncel, Le téléphone, le microphone et le phonographe (Paris, 1878), with the history of the phonautograph and of Charles Cros's sealed letter", PD("Du Moncel died 1884"), REC, None),
 ("guyau-memoire-et-phonographe-1880", "fra", "J.-M. Guyau", ["revuephilosophiq09pariuoft"],
  "Revue philosophique de la France et de l'étranger, vol. IX (Paris, 1880), carried for Guyau, \"La mémoire et le phonographe\" (pp. 319–322): the brain as a phonograph that hears itself",
  PD("Guyau died 1888; published 1880"), REC, None),
 ("fewkes-passamaquoddy-1890", "eng", "J. Walter Fewkes", ["jstor-534065"],
  "Fewkes, \"A Contribution to Passamaquoddy Folk-Lore\", Journal of American Folk-Lore 3 (1890): the first phonograph recordings made in the field", PD("Published 1890"), ARC, None),
 ("fewkes-phonograph-zuni-1890", "eng", "J. Walter Fewkes", ["sim_american-naturalist_1890-07_24_283"],
  "The American Naturalist 24, no. 283 (July 1890), carried for Fewkes, \"On the Use of the Phonograph Among the Zuni Indians\"", PD("Published 1890"), ARC, None),
 ("fletcher-omaha-indian-music-1893", "eng", "Alice C. Fletcher, with Francis La Flesche and J. C. Fillmore", ["studyofomahaindi00flet"],
  "Fletcher, A Study of Omaha Indian Music (Peabody Museum, Cambridge, Mass., 1893)", PD("Fletcher died 1923; published 1893"), ARC, None),
 ("abraham-hornbostel-phonographierte-indische-melodien-1904", "deu", "Otto Abraham and Erich M. von Hornbostel", ["phonographierte00horngoog"],
  "Abraham and Hornbostel, \"Phonographierte indische Melodien\", Sammelbände der Internationalen Musikgesellschaft 5 (1904): the Berlin Phonogramm-Archiv at work",
  PD("Published 1904"), ARC, None),
 ("vienna-phonogramm-archiv-bericht-ix-1906", "deu", "Rudolf Trebitsch", ["sbaww_115_1677-1693"],
  "Bericht Nr. IX der Phonogramm-Archivs-Kommission der kaiserlichen Akademie der Wissenschaften in Wien (Sitzungsberichte 115, 1906), Trebitsch's recordings", PD("Trebitsch died 1918; published 1906"), ARC, None),
 ("densmore-chippewa-music-1910-1913", "eng", "Frances Densmore", ["chippewamusic00dens", "chippewamusic02densuoft"],
  "Densmore, Chippewa Music, vols I and II (Bureau of American Ethnology Bulletins 45 and 53, Washington, 1910 and 1913): songs recorded by phonograph and transcribed",
  PD("A work of the United States government; published 1910 and 1913"), ARC, None),
 ("densmore-teton-sioux-music-1918", "eng", "Frances Densmore", ["tetonsioux00densmore"],
  "Densmore, Teton Sioux Music (Bureau of American Ethnology Bulletin 61, Washington, 1918)", PD("A work of the United States government; published 1918"), ARC, None),
]
GUT = [
 ("hanslick-vom-musikalisch-schoenen", "deu", "Eduard Hanslick", 26949,
  "Hanslick, Vom Musikalisch-Schönen: Ein Beitrag zur Revision der Ästhetik der Tonkunst (first published Leipzig, 1854), in the text of the 13th–15th printing (Leipzig, 1922) as Project Gutenberg serves it",
  PD("Hanslick died 1904; first published 1854, this printing 1922"), MOD, "13.–15. Auflage, Leipzig 1922 (Gutenberg eBook 26949)",
  "The first edition (Leipzig, 1854) is on the Archive as VomMusikalischSchnen1tea1854, but its Fraktur layer does not read; the 1922 printing is carried instead."),
 ("busoni-entwurf-aesthetik-tonkunst-1916", "deu", "Ferruccio Busoni", 24677,
  "Busoni, Entwurf einer neuen Ästhetik der Tonkunst (Trieste, 1907; enlarged edition, Insel-Verlag, Leipzig, 1916), as Project Gutenberg serves it",
  PD("Busoni died 1924; published 1916"), MOD, "Insel-Verlag, Leipzig 1916 (Gutenberg eBook 24677)", None),
]
LOCI = {
 "aristoxenus-harmonica-macran-1902": [("the opening", "τῆς ἁρμονικῆς πραγματείας")],
 "jan-musici-scriptores-graeci-1895": [("Gaudentius", "Gaudent")],
 "jan-melodiarum-reliquiae-1899": [("the epitaph of Seikilos, as the layer reads it", "Sicili epitap")],
 "aristides-quintilianus-jahn-1882": [("the running head", "ΑΡΙΣΤΕΙΔΟΥ")],
 "pseudo-plutarch-de-musica-weil-reinach-1900": [("the running head", "ΠΕΡΙ ΜΟΥΣΙΚΗΣ")],
 "wallis-opera-mathematica-iii-1699": [("Porphyry's commentary", "PORPHYRII, in Harmonica")],
 "nicomachus-harmonica-jan-1895": [("the title", "ἐγχειρίδιον ὑπαγορευθὲν")],
 "ptolemy-musica-excerpt-jan-1895": [("the title", "ΠΤΟΛΕΜΑΙΟΥ ΜΟΥΣΙΚΑ")],
 "euclid-sectio-canonis-menge-jan": [("the canon", "κανόνος")],
 "rousseau-dictionnaire-de-musique-1768": [("the title", "DICTIONNAIRE")],
 "stumpf-tonpsychologie-1883-1890": [("the title", "Tonpsychologie")],
 "stumpf-anfaenge-der-musik-1911": [("the phonograph", "Phonographen")],
 "du-moncel-telephone-microphone-phonographe-1878": [("the phonograph", "PHONOGRAPHE")],
 "fletcher-omaha-indian-music-1893": [("the phonograph", "phonograph")],
 "densmore-teton-sioux-music-1918": [("the method", "phonograph, and a transcription was")],
 "boethius-de-institutione-musica-friedlein-1867": [("the title", "institutione musica")],
 "martianus-capella-eyssenhardt-1866": [("book IX", "harmonia")],
 "isidore-etymologiae-lindsay-1911-i": [("book III", "DE MVSICA")],
 "guido-micrologus-hermesdorff-1876": [("the title", "Micrologus")],
 "gerbert-scriptores-iii-1784": [("the volume", "T O M U S III")],
 "coussemaker-scriptores-ii-1867": [("the editor", "COUSSEMAKER")],
 "helmholtz-tonempfindungen-1865": [("the chapter", "Obertöne und Klangfarben")],
 "vierteljahrsschrift-musikwissenschaft-i-1885": [("Adler's programme", "Umfang, Methode und Ziel der Musikwissenschaft")],
 "edison-phonograph-and-its-future-1878": [("the title", "THE PHONOGRAPH AND ITS FUTURE"), ("the family record", "Family Record. — For the purpose of preserving the sayings,")],
 "guyau-memoire-et-phonographe-1880": [("the article", "LA MÉMOIRE ET LE PHONOGRAPHE")],
 "fewkes-phonograph-zuni-1890": [("the article", "On the Use of the Phonograph Among the Zuni Indians")],
 "fewkes-passamaquoddy-1890": [("the phonograph in the field", "employment of the phonograph")],
 "densmore-chippewa-music-1910-1913": [("the method", "phonograph it is possible to obtain an accurate record of Indian song")],
 "hanslick-vom-musikalisch-schoenen": [("the thesis", "Der Inhalt der Musik sind _tönend bewegte Formen_.")],
 "vienna-phonogramm-archiv-bericht-ix-1906": [("the series", "Phonogramm")],
 "abraham-hornbostel-phonographierte-indische-melodien-1904": [("the title", "Phonographierte indische Melodie")],
}
ORDER = [x[0] for x in TEI] + [x[0] for x in IA] + [x[0] for x in GUT]
if __name__ == "__main__":
    n = 0; out = []
    for name, lang, author, fns, scope in TEI:
        n += 1
        if not ONLY or name in ONLY: out.append(seat_tei(n, name, lang, author, fns, scope, ANC))
    for name, lang, author, items, scope, pd, why, flag in IA:
        n += 1
        if not ONLY or name in ONLY: out.append(seat_ia(n, name, lang, author, items, scope, pd, why, flag))
    for name, lang, author, num, scope, pd, why, ed, flag in GUT:
        n += 1
        if not ONLY or name in ONLY: out.append(seat_gut(n, name, lang, author, num, scope, pd, why, ed, flag))
    print(n, "seats;", sum(m["lines_total"] for m in out), "lines")
