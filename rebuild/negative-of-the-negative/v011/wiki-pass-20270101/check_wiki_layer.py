"""Check one or more /non rows' wiki layer (v0.11 draft §4.14) against HEAD: presentation only.
    python3 check_wiki_layer.py <row-key> [<row-key> ...]
Fails if any sentence's text, para, n or claims changed; if a section's para has no sentences; if a link's text is not an
exact substring of its sentence or its href is not http(s); if an image lacks a field, is not on upload.wikimedia.org, or
its file page wikitext is not saved beside the row's intake."""
import json, sys, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[4]; V2 = ROOT / "datasets/negative-of-the-negative/v2"
IMGF = ("src", "page", "title", "author", "license", "license_url", "caption", "after_para")
bad = 0
for k in sys.argv[1:]:
    p = V2 / f"rows/{k}.json"; cur = json.loads(p.read_text(encoding="utf-8"))
    old = json.loads(subprocess.run(["git", "show", f"HEAD:{p.relative_to(ROOT)}"], cwd=ROOT, capture_output=True, text=True).stdout)
    ko, ko0 = cur["objects"]["KO"], old["objects"]["KO"]; err = []
    s, s0 = ko["sentences"], ko0["sentences"]
    if len(s) != len(s0): err.append("sentence count changed")
    for a, b in zip(s, s0):
        for f in ("text", "para", "n", "claims"):
            if a.get(f) != b.get(f): err.append(f"sentence {b.get('n')}: {f} changed")
    paras = {x["para"] for x in s}
    secs = ko.get("sections") or []
    for x in secs:
        if x.get("para") not in paras: err.append(f"section para {x.get('para')} has no sentences")
        if not x.get("head"): err.append(f"section {x.get('para')}: no head")
        if x.get("form", "prose") not in ("prose", "list"): err.append(f"section {x.get('para')}: form")
    if secs and {x['para'] for x in secs} != paras: err.append(f"paras without a section: {sorted(paras - {x['para'] for x in secs})}")
    nl = 0
    for x in s:
        for l in x.get("links") or []:
            nl += 1
            if l.get("text") not in x["text"]: err.append(f"sentence {x.get('n')}: link text not a substring: {l.get('text')!r}")
            if not str(l.get("href", "")).startswith(("https://", "http://", "/")): err.append(f"sentence {x.get('n')}: href")
    imgs = ko.get("images") or []
    for im in imgs:
        for f in IMGF:
            if f == "license_url" and "public domain" in str(im.get("license", "")).lower(): continue
            if im.get(f) in (None, ""): err.append(f"image {im.get('title')}: {f} missing")
        if not str(im.get("src", "")).startswith("https://upload.wikimedia.org/"): err.append(f"image {im.get('title')}: src host")
        if im.get("after_para") not in paras: err.append(f"image {im.get('title')}: after_para")
        name = str(im.get("page", "")).split("File:")[-1]
        if str(im.get("read", "")).startswith("not re-read"): continue  # seated before the pass; its refusal is recorded on the image
        if not list(V2.glob(f"intake/{k}-*/sources/IMG-{name}.wikitext.txt")): err.append(f"image {name}: file page wikitext not saved")
    for kk in set(cur) - set(old): err.append(f"new top-level field {kk}")
    for kk in set(cur["objects"]) - set(old["objects"]): err.append(f"new object {kk}")
    print(("FAIL " if err else "ok   ") + f"{k}: {len(secs)} sections, {nl} links, {len(imgs)} images" + ("".join("\n   - " + e for e in err)))
    bad += bool(err)
sys.exit(1 if bad else 0)
