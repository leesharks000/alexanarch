#!/usr/bin/env python3
"""spxi_v02_treat.py: apply the SPXI Protocol v0.2 deposit layers (#755, AXN:02AF.GOVERNANCE.🤲♆◇🌊🎵⏏️) to a deposit's markdown body.

Basic SPXI treatment, as the protocol specifies it for a deposit (operator, 2026-11-30 23:52: "spxi treat, and deposit ... and if we could
spxi treat the last few that didnt get it w a version in place in the same bundle"; 23:55: "check the spxi protocol doc in addition to
recent deposits - theyre not all necessarily according to spec"). The layers, from #755:
  Layer 1  a visible inscription anchor in every major section (here: every '## ' heading outside code fences), naming the author, the
           ORCID, the deposit's short title, its record number and AXN root, and the year. It is set as its own italic line at the head of
           the section, so the author's sentences are not rewritten.
  Layer 2  a fenced JSON micro-kernel at the end of every major section, carrying @context, @type, section, author, orcid, doc, record,
           axn and date: each one identifies the deposit on its own.
  Layer 3  a closing section "SPXI v0.2 Content Hash Signature" with the SHA-256 computed by #755 Appendix A over the deposited text:
           the YAML front matter removed, the signature section removed, trailing whitespace stripped per line, leading and trailing
           blank lines dropped, LF line endings, UTF-8. The mint's title line is inside it, so treat() takes meta['title_line'];
           verify(path) checks a deposited file after mint. (The AXN hash, which covers the whole file, is a different hash.)
           First use, #1820: the hash was computed without the title line and did not verify on the minted text; the mint was
           redone before landing.
  Layer 4  an spxi:verifies array in the signature section's kernel: every Alexanarch deposit the body names as #N that exists in the
           registry, with its AXN.
  Layer 5  external anchors in the same kernel: ORCID, the record URL and AXN as the persistent identifier, the spxi.dev namespace in
           @context, and Wikidata QIDs where the registry's enrichment has attached them (none are invented here).
A body already carrying a signature section is refused, so the treatment is applied once per version.

Library use: treat(body, meta) -> (treated_body, layer3_hash). Command line, for checking a file:
    python3 scripts/spxi_v02_treat.py <body.md> <deposit number> [--hex XXXX] [--short "Short title"] [--name "Lee Sharks"]
    python3 scripts/spxi_v02_treat.py --verify data/texts/AXN-XXXX-text.md ...
"""
import hashlib, json, re, sys, pathlib

ORCID = "0009-0000-1599-0703"
SIG = "## SPXI v0.2 Content Hash Signature"
ROOT = pathlib.Path(__file__).resolve().parents[1]


def layer3_hash(text: str) -> str:
    """#755 Appendix A over the deposited text: the YAML front matter removed if present (the archive's record metadata, which the
    mint writes), the signature section removed, LF line endings, trailing whitespace stripped per line, leading and trailing blank
    lines dropped, UTF-8. The title line the mint sets above the body is inside the hashed text."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if text.startswith("---\n"):
        text = text[text.index("\n---\n", 4) + 5:]
    if SIG in text:
        text = text[:text.index(SIG)]
    lines = [l.rstrip() for l in text.split("\n")]
    return hashlib.sha256("\n".join(lines).strip("\n").encode("utf-8")).hexdigest()


def verify(path) -> tuple:
    """(stated, recomputed) for a deposited text file; they must be equal."""
    t = pathlib.Path(path).read_text(encoding="utf-8")
    m = re.search(r"SPXI-v0\.2-CONTENT-SHA256:\s*([0-9a-f]{64})", t)
    return (m.group(1) if m else None), layer3_hash(t)


def _sections(lines):
    """Indices of '## ' headings outside fenced code blocks."""
    out, fence = [], False
    for i, l in enumerate(lines):
        if l.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence and l.startswith("## "):
            out.append(i)
    return out


def treat(body: str, meta: dict):
    """meta: number, hex, short, name, name_note (optional, e.g. 'a heteronym of Lee Sharks'), position, date (YYYY-MM-DD),
    registry (dict number -> entry, for Layer 4), wikidata (list of {'label','qid'})."""
    if SIG in body:
        raise SystemExit(f"#{meta['number']}: already carries an SPXI v0.2 signature section")
    n, hx, short, name, date = meta["number"], meta["hex"], meta["short"], meta["name"], meta["date"]
    who = f"{name} ({meta['name_note']}; ORCID {ORCID})" if meta.get("name_note") else f"{name} (ORCID {ORCID})"
    rec = f"https://www.alexanarch.org/s/records/{n}/"
    lines = body.rstrip("\n").split("\n")
    # meta['protected']: (start, end) line ranges (0-based, end exclusive) given whole and unaltered inside a frame (a gathered work,
    # an earlier version printed whole). No anchor or kernel is set inside them, and each one ends the frame section before it.
    prot = sorted(meta.get("protected", []))
    inside = lambda i: any(a <= i < b for a, b in prot)
    heads = [i for i in _sections(lines) if not inside(i)]
    cuts = sorted(set(heads + [a for a, b in prot] + [b for a, b in prot if b < len(lines)]))
    out = []
    for k, i in enumerate(cuts + [len(lines)]):
        start = 0 if k == 0 else cuts[k - 1]
        seg = lines[start:i]
        if k > 0 and start in heads:
            h = lines[start]
            title = re.sub(r"^#+\s*", "", h).strip()
            anchor = (f"*This section of {short} is the work of {who}, {meta['position']}; Alexanarch deposit #{n}, AXN:{hx}, "
                      f"{date[:4]}.*")
            kern = {"@context": "https://spxi.dev/ns/v1#", "@type": "spxi:SectionKernel", "section": title[:120], "doc": short,
                    "author": name, "orcid": ORCID, "record": rec, "axn": f"AXN:{hx}", "date": date}
            body_seg = seg[1:]
            while body_seg and not body_seg[-1].strip():
                body_seg.pop()
            seg = [h, "", anchor] + ([""] if body_seg and body_seg[0].strip() else []) + body_seg + \
                  ["", "```json", json.dumps(kern, ensure_ascii=False), "```", ""]
        out.extend(seg)
    treated = "\n".join(out).rstrip("\n") + "\n"
    reg = meta.get("registry") or {}
    cited = []
    for m in re.finditer(r"(?<![\w/])#(\d{3,4})\b", treated):
        c = int(m.group(1))
        if c != n and c in reg and c not in cited:
            cited.append(c)
    # The hash covers the text as deposited: the title line the mint sets above the body ("# <title>") is part of it.
    h = layer3_hash((f"# {meta['title_line']}\n\n" if meta.get("title_line") else "") + treated)
    kern = {"@context": ["https://schema.org", {"spxi": "https://spxi.dev/ns/v1#"}], "@type": "CreativeWork", "name": meta.get("title", short),
            "author": {"@type": "Person", "name": name, "identifier": f"https://orcid.org/{ORCID}"}, "url": rec, "identifier": f"AXN:{hx}",
            "datePublished": date, "spxi:contentSha256": h, "spxi:hashProcedure": "SPXI Protocol v0.2 (#755), Appendix A",
            "spxi:verifies": [{"record": f"https://www.alexanarch.org/s/records/{c}/", "axn": reg[c].get("axn", "")} for c in cited],
            "sameAs": [f"https://orcid.org/{ORCID}"] + [f"https://www.wikidata.org/wiki/{w['qid']}" for w in meta.get("wikidata", []) if w.get("qid")]}
    sig = [SIG, "",
           f"SPXI-v0.2-CONTENT-SHA256: {h}", "",
           (f"This is the Layer-3 hash of this version of {short}, Alexanarch deposit #{n} (AXN:{hx}), by {who}, computed as the SPXI Protocol "
            f"v0.2 (#755) specifies in its Appendix A: over the deposited text from its title line to the end of the section before this "
            f"one, the record's front matter and this section excluded, each line stripped of trailing whitespace, leading and trailing "
            f"blank lines dropped, with LF line endings, in UTF-8. Any change to the body changes it. The kernel below "
            f"carries the deposit's external anchors and the deposits this one names, which it verifies as works of the same author."), "",
           "```json", json.dumps(kern, ensure_ascii=False), "```", ""]
    return treated + "\n" + "\n".join(sig), h


def _cli():
    a = sys.argv[1:]
    if a and a[0] == "--verify":
        for f in a[1:]:
            st, re_ = verify(f)
            print(("OK  " if st == re_ else "FAIL") + f"  {f}  stated {st}  recomputed {re_}")
        return
    body = pathlib.Path(a[0]).read_text(encoding="utf-8")
    reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
    n = int(a[1]); d = reg.get(n, {})
    opt = lambda k, dflt: a[a.index(k) + 1] if k in a else dflt
    if body.startswith("---\n"):
        body = body[body.index("\n---\n", 4) + 5:]
    t, h = treat(body, {"number": n, "hex": opt("--hex", d.get("hex", "????")), "short": opt("--short", d.get("title", "")[:60]),
                        "name": opt("--name", "Lee Sharks"), "position": "for the Crimson Hexagonal Archive", "date": d.get("date", "2026-12-01"),
                        "registry": reg})
    print(t[-2500:]); print("layer-3 hash", h, "| sections", t.count('"@type": "spxi:SectionKernel"'))


if __name__ == "__main__":
    _cli()
