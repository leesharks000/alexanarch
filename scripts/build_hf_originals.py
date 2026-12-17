#!/usr/bin/env python3
"""build_hf_originals.py — the Originals library of the Crimson Hexagonal Archive as a Hugging Face dataset (2026-12-17).

The operator, 2026-12-17 10:36: "the originals library needs a hugging face dataset".

A projection, never a second canon. The canonical shelf is data/corpora/<corpus>/ on alexanarch (source.json, MANIFEST.sha256,
text/, original/), indexed in data/api/corpora.json, with a card per seat on traininglayerliterature.org/originals/. This script
reads them and writes two configs:

  seats  one row per seat: identity, edition, origin, licence as stated, seating, loci, AXN, the seat's own source.json whole.
  texts  one row per normalized text file (text/** and the files a seat's `works` names), split into parts of at most
         PART_CHARS characters on line boundaries; each row carries its seat, licence, file sha256 and source_uri.

Licence: every row carries its seat's licence exactly as source.json states it (payload, record, note), with a derived
`license_class` for filtering. Nothing is relicensed; the card's licence is `other`. original/ (the files as fetched: TEI, scans,
DjVu text) stays on alexanarch and is linked from each seat row. gth-lex.json is never read or emitted.

    python3 scripts/build_hf_originals.py --out hf-originals [--only corpus,corpus] [--check]
"""
import argparse, datetime, glob, hashlib, json, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.alexanarch.org/"
TLL = "https://traininglayerliterature.org/originals/"
PART_CHARS = 1_000_000
SHARD_CHARS = 200_000_000
NEVER = {"gth-lex.json"}


def js(v):
    return None if v is None else (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))


def lic_parts(lic):
    if isinstance(lic, dict):
        return js(lic.get("payload")), js(lic.get("record")), js(lic.get("note"))
    return js(lic), None, None


def lic_class(payload):
    p = (payload or "").lower()
    if not p: return "unstated"
    if re.search(r"none (declared|stated)", p): return "none declared (held as published, exempt from the archive's CC BY 4.0)"
    if re.search(r"\bnc\b|non-?commercial", p): return "includes a non-commercial term or request (see the statement)"
    if "apache" in p: return "Apache 2.0"
    if "declaration is the archive's own" in p: return "declaration only (the works named are not carried)"
    if re.search(r"cc-by-4\.0, by the author", p): return "the author's CC BY 4.0"
    if "cc by-sa" in p or "cc-by-sa" in p: return "CC BY-SA (packaging); underlying text public domain"
    if "cc by" in p or "cc-by" in p or "cc0" in p: return "open (CC BY / CC0)"
    if "public domain" in p or re.search(r"\bpd\b|\bpd-us\b", p): return "public domain"
    return "as stated"


def seating_map():
    m = {}
    for d in json.load(open(ROOT / "data/registry.json"))["deposits"]:
        for k in set(re.findall(r"EA-CORPORA-(\d+)", d.get("title") or "")):
            m.setdefault(k.zfill(2), d["deposit_number"])
    return m


def text_files(seat_dir, src):
    files = set()
    for p in glob.glob(str(seat_dir / "text" / "**" / "*"), recursive=True):
        if os.path.isfile(p): files.add(pathlib.Path(p).relative_to(seat_dir).as_posix())
    works = src.get("works")
    titles = {}
    if isinstance(works, dict):
        for title, rel in works.items():
            for r in (rel if isinstance(rel, list) else [rel]):
                if isinstance(r, str) and (seat_dir / r).is_file():
                    files.add(r); titles.setdefault(r, title)
    files = {f for f in files if pathlib.Path(f).name not in NEVER and not f.startswith("original/")}
    return sorted(files), titles


def parts(text):
    if len(text) <= PART_CHARS: return [text]
    out, buf, n = [], [], 0
    for line in text.splitlines(keepends=True):
        if n + len(line) > PART_CHARS and buf:
            out.append("".join(buf)); buf, n = [], 0
        buf.append(line); n += len(line)
    if buf: out.append("".join(buf))
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="hf-originals"); ap.add_argument("--only"); ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    import pyarrow as pa, pyarrow.parquet as pq
    index = json.load(open(ROOT / "data/api/corpora.json"))
    entries = index["corpora"]
    only = set(a.only.split(",")) if a.only else None
    smap = seating_map()
    out = pathlib.Path(a.out); (out / "data/seats").mkdir(parents=True, exist_ok=True); (out / "data/texts").mkdir(parents=True, exist_ok=True)
    seats, shard, shard_chars, shard_no = [], [], 0, 0
    totals = {"files": 0, "rows": 0, "chars": 0, "lines": 0, "seats_with_text": 0}
    langs, classes = {}, {}

    def flush():
        nonlocal shard, shard_chars, shard_no
        if not shard: return
        pq.write_table(pa.Table.from_pylist(shard), out / f"data/texts/train-{shard_no:05d}.parquet", compression="zstd")
        shard, shard_chars, shard_no = [], 0, shard_no + 1

    for e in entries:
        corpus = e["corpus"]
        if only and corpus not in only: continue
        sd = ROOT / "data/corpora" / corpus
        sp = sd / "source.json"
        if not sp.is_file(): continue
        src = json.load(open(sp, encoding="utf-8"))
        pay, rec, note = lic_parts(src.get("license"))
        cls = lic_class(pay); classes[cls] = classes.get(cls, 0) + 1
        seat_id = src.get("seat") or e.get("seat")
        m = re.match(r"EA-CORPORA-(\d+)", seat_id or "")
        seating = f"EA-CORPORA-{m.group(1).zfill(2)}" if m else None
        dep = smap.get(m.group(1).zfill(2)) if m else None
        lang = src.get("language") if src.get("language") is not None else e.get("language")
        lang_s = js(lang)
        if lang_s: langs[lang_s] = langs.get(lang_s, 0) + 1
        files, titles = text_files(sd, src)
        mf = sd / "MANIFEST.sha256"
        seats.append({
            "seat": seat_id, "corpus": corpus, "title": js(src.get("title")), "author": js(src.get("author")), "edition": js(src.get("edition")),
            "language": lang_s, "license_payload": pay, "license_record": rec, "license_note": note, "license_class": cls,
            "origin": js(src.get("origin")), "fetched": js(src.get("fetched")), "seated": js(src.get("seated")),
            "normalization": js(src.get("normalization")), "scope": js(src.get("scope")), "why_seated": js(src.get("why_seated")),
            "research": js(src.get("research")), "ruling": js(src.get("ruling")), "status": js(src.get("status")),
            "verified_loci": [js(x) for x in (src.get("verified_loci") or [])] if isinstance(src.get("verified_loci"), list) else ([js(src.get("verified_loci"))] if src.get("verified_loci") else []),
            "lines_total": src.get("lines_total") if isinstance(src.get("lines_total"), int) else e.get("lines"),
            "works": sorted(src["works"].keys()) if isinstance(src.get("works"), dict) else [],
            "text_files": len(files), "axn": src.get("axn") or e.get("axn"),
            "manifest_sha256": hashlib.sha256(mf.read_bytes()).hexdigest() if mf.is_file() else None,
            "seating": seating, "seating_record": f"{SITE}s/records/{dep}/" if dep else None,
            "source_uri": f"{SITE}data/corpora/{corpus}/source.json", "seat_uri": f"{SITE}data/corpora/{corpus}/",
            "original_uri": f"{SITE}data/corpora/{corpus}/original/" if (sd / "original").is_dir() else None,
            "shelf_card": f"{TLL}{corpus}/", "source_json": json.dumps(src, ensure_ascii=False)})
        if files: totals["seats_with_text"] += 1
        for rel in files:
            raw = (sd / rel).read_bytes()
            text = raw.decode("utf-8", errors="replace")
            ps = parts(text); fsha = hashlib.sha256(raw).hexdigest()
            totals["files"] += 1; totals["chars"] += len(text); totals["lines"] += text.count("\n")
            for i, t in enumerate(ps):
                shard.append({"seat": seat_id, "corpus": corpus, "work": titles.get(rel) or pathlib.Path(rel).stem, "path": rel,
                              "part": i + 1, "parts": len(ps), "language": lang_s, "text": t, "chars": len(t), "lines": t.count("\n") + (0 if t.endswith("\n") else 1),
                              "file_sha256": fsha, "license_class": cls, "license_payload": pay, "axn": seats[-1]["axn"],
                              "source_uri": f"{SITE}data/corpora/{corpus}/{rel}", "seat_uri": f"{SITE}data/corpora/{corpus}/"})
                shard_chars += len(t); totals["rows"] += 1
                if shard_chars >= SHARD_CHARS: flush()
    flush()
    pq.write_table(pa.Table.from_pylist(seats), out / "data/seats/train-00000.parquet", compression="zstd")
    totals["seats"] = len(seats)
    (out / "README.md").write_text(card(totals, langs, classes, index), encoding="utf-8")
    (out / "stats.json").write_text(json.dumps({"totals": totals, "license_classes": classes, "built": datetime.datetime.now(datetime.timezone.utc).isoformat()}, indent=1), encoding="utf-8")
    print(json.dumps(totals), json.dumps(classes, ensure_ascii=False))
    if a.check:
        assert totals["seats"] > 0 and (only or totals["seats"] == len(entries)), "every indexed seat must have a row"
    return 0


def card(t, langs, classes, index):
    cls = "\n".join(f"| {k} | {v} |" for k, v in sorted(classes.items(), key=lambda x: -x[1]))
    return f"""---
license: other
license_name: per-row
license_details: "Each row carries its seat's licence as the seat states it (license_payload, license_record, license_note). The archive asserts no licence over third-party payloads; works by the archive's author are CC BY 4.0; some seats include non-commercial terms (CC BY-NC family) or hold a text whose publisher declares no licence. Filter on license_class."
pretty_name: "The Originals — the originals library of the Crimson Hexagonal Archive"
tags:
- crimson-hexagonal-archive
- alexanarch
- originals
- primary-sources
- original-language
- multilingual
- classics
- philology
configs:
- config_name: seats
  data_files: data/seats/*.parquet
- config_name: texts
  data_files: data/texts/*.parquet
  default: true
---

# The Originals

The originals library of the Crimson Hexagonal Archive: {t['seats']} seats of primary texts, each seated in the language it was written in, from a named source at a named version, normalized to plain lines, fixed by a SHA-256 manifest and an AXN identifier. {t['seats_with_text']} seats carry text here: {t['files']:,} files, {t['lines']:,} lines, {t['chars']:,} characters, in {t['rows']:,} rows. The rest are declarations (a work named and held out, with the reason) or keep their payload in other forms on the archive.

This dataset is a projection. The canonical shelf is at [alexanarch.org/data/corpora/](https://www.alexanarch.org/data/corpora/) (each seat's `source.json`, `MANIFEST.sha256`, `text/`, and `original/`, the files as fetched), indexed at [alexanarch.org/data/api/corpora.json](https://www.alexanarch.org/data/api/corpora.json), with a card per seat at [traininglayerliterature.org/originals/](https://traininglayerliterature.org/originals/). Seats are deposited in batches as EA-CORPORA records (the `seating` and `seating_record` columns). The corpus as a whole, deposits and graph, is [leesharks/crimson-hexagonal-archive](https://huggingface.co/datasets/leesharks/crimson-hexagonal-archive).

## How to read it

A row is one half of a token; its `source_uri` is the other. Read a text row with its seat row (`seat`, `corpus`), and the seat row with its `source_json`, which carries everything the seat states: edition, origin (repository, commit, paths or archive item), normalization, scope, the research it was seated for, the rulings that governed it, and the loci verified at seating. Large files are split into `parts` on line boundaries; `file_sha256` identifies the whole file as served.

For programmatic reading, the datasets-server `/rows` endpoint answers at once; `/search` and `/filter` rebuild their index after every push and can return 500 while it loads.

## Configs

- `texts` (default): `seat, corpus, work, path, part, parts, language, text, chars, lines, file_sha256, license_class, license_payload, axn, source_uri, seat_uri`
- `seats`: `seat, corpus, title, author, edition, language, license_payload, license_record, license_note, license_class, origin, fetched, seated, normalization, scope, why_seated, research, ruling, status, verified_loci, lines_total, works, text_files, axn, manifest_sha256, seating, seating_record, source_uri, seat_uri, original_uri, shelf_card, source_json`

## Licences

Nothing here is relicensed. Each seat's licence is carried as stated; `license_class` is derived from it for filtering and the statement governs.

| license_class | seats |
| --- | --- |
{cls}

## What the shelf holds

Original-language texts across Greek, Latin, Hebrew and Aramaic, Syriac, Coptic, Sanskrit and Pali, Arabic and Persian, Chinese and Tibetan, Ge'ez, Old Russian, the European languages, and others; editions, commentaries and scholarship that the archive's research has used, each seat naming the study it was seated for; and some of the archive's own works, marked as what they are. Built from alexanarch at {index.get('_generated') or 'the current commit'}.
"""


if __name__ == "__main__":
    sys.exit(main())
