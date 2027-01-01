"""Read the Wikimedia Commons file pages saved for the /non row revelation-white-stone's images (v0.11 draft §4.14) and
write sources/images.json: for each planned file, the page URL, the original file's upload.wikimedia.org URL, the author
and licence as the file page states them, the page's sha256 and the fetch record. A page that was not read (HTTP 429 or
any refusal) is recorded as not read, and build_row.py leaves its image out.
   /tmp/py312/python3 -I images.py"""
import json, re, html, hashlib, pathlib

INTAKE = pathlib.Path(__file__).resolve().parents[1]
SRC = INTAKE / "sources"
AGENT = "alexanarch-seating/1.0 (https://www.alexanarch.org)"

# earlier requests for each page answered HTTP 429 (Wikimedia's rate limit) and were repeated after a wait with the same
# agent string and the same URL (no other route); the times below are those of the reads that returned the page.
# file name -> (saved page, fetch time UTC, http, reading of author and licence from the page, as stated there)
PAGES = {
 "Bamberg Apocalypse - To the Church in Pergamum and Thyatira.jpg": {
   "saved": "IMG1-commons-bamberg-pergamum.raw.html", "at": "2027-01-01T22:31:06Z", "http": 200,
   "author": "Anonymous (unknown author)", "author_basis": "the file page's Author field ('Anonymous / Unknown author') and Date ('11th century'); Source: the Bamberg State Library (Msc.Bibl.140)",
   "license": "Public domain (Public Domain Mark 1.0)", "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
   "author_pat": r"Author\s*\n\s*Anonymous", "license_pat": r"publicdomain/mark/1\.0"},
 "ErasmusText LastPage Rev22 8 21.jpg": {
   "saved": "IMG2-commons-erasmus-rev22.raw.html", "at": "2027-01-01T22:32:36Z", "http": 200,
   "author": "Pvasiliadis (uploader); Erasmus, 1516", "author_basis": "the file page gives no Author field; its description names the work ('Erasmus Text of the New Testament, last page (Revelation 22:8-21), 1516.') and its file history the uploader, who licensed it",
   "license": "CC BY-SA 3.0 / GFDL", "license_basis": "the file page tags the photograph GFDL 1.2 and CC BY-SA 3.0 Unported, and the printed page public domain", "license_url": "http://creativecommons.org/licenses/by-sa/3.0/",
   "author_pat": r"Pvasiliadis", "license_pat": r"creativecommons\.org/licenses/by-sa/3\.0"},
 "AGMA Jetons vote.jpg": {
   "saved": "IMG3-commons-agma-psephoi.raw.html", "at": "2027-01-01T22:37:54Z", "http": 200,
   "author": "Marsyas", "author_basis": "the file page: 'No machine-readable author provided. Marsyas assumed (based on copyright claims).'",
   "license": "CC BY-SA 2.5", "license_url": "https://creativecommons.org/licenses/by-sa/2.5",
   "author_pat": r"Marsyas", "license_pat": r"creativecommons\.org/licenses/by-sa/2\.5"},
}


def text_of(s):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", s, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", "\n", t))
    return re.sub(r"\n\s*\n+", "\n", t)


out = {}
for fname, P in PAGES.items():
    page = "https://commons.wikimedia.org/wiki/File:" + fname.replace(" ", "_")
    rec = {"file": fname, "page": page, "agent": AGENT, "at": P["at"], "http": P["http"], "read": False}
    p = SRC / P["saved"]
    if not p.exists() or P["http"] != 200:
        rec["result"] = ("the Commons file page answered HTTP 429 (Wikimedia's rate limit) on each request with the brief's agent string, "
                         "2027-01-01; not read, so the image is left out (§4.14: 'if it cannot be read, leave the image out')")
        out[fname] = rec; continue
    b = p.read_bytes(); s = b.decode("utf-8", "replace"); t = text_of(s)
    (SRC / (p.stem.replace(".raw", "") + ".txt")).write_text(t, encoding="utf-8")
    m = re.search(r'href="(https://upload\.wikimedia\.org/wikipedia/commons/[^"?]+)[^"]*"[^>]*>Original file', s)
    ok_a = bool(re.search(P["author_pat"], t if "\\n" in P["author_pat"] else s))
    ok_l = bool(re.search(P["license_pat"], s))
    rec.update({"saved": f"sources/{P['saved']}", "sha256": hashlib.sha256(b).hexdigest(), "src": m.group(1) if m else None,
                "title": fname.rsplit(".", 1)[0], "author": P["author"], "author_basis": P.get("author_basis"), "license_basis": P.get("license_basis"), "license": P["license"], "license_url": P["license_url"],
                "author_found_on_page": ok_a, "license_found_on_page": ok_l,
                "read": bool(m and ok_a and ok_l),
                "result": "read: the file page's summary and licensing sections, saved (raw and text)"})
    out[fname] = rec
(SRC / "images.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: (v["read"], v.get("src")) for k, v in out.items()}, ensure_ascii=False, indent=1))
