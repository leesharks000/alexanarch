"""Fetch the field sources of the /non row disciplinary-model-collapse (2027-01-01) with the brief's agent string. One request per
URL, no retry by another route. Saves the raw response (<= 2 MB) as sources/<id>.raw.<ext> and its text as
sources/<id>.txt (scripts and styles stripped; PDFs through pdftotext). Records in sources/fetch-records.json.
Adapted from intake/longinus-on-the-sublime-20261117/scripts/fetch.py.
   /tmp/py312/python3 -I fetch.py id=url [id=url ...]"""
import subprocess, json, hashlib, datetime, pathlib, re, sys
from html.parser import HTMLParser

INTAKE = pathlib.Path(__file__).resolve().parents[1]
OUT = INTAKE / "sources"; OUT.mkdir(exist_ok=True)
AGENT = "alexanarch-seating/1.0 (https://www.alexanarch.org)"
MAXB = 2_000_000


class T(HTMLParser):
    def __init__(self):
        super().__init__(); self.skip = 0; self.out = []
    def handle_starttag(self, t, a):
        if t in ("script", "style", "noscript", "svg"): self.skip += 1
        if t in ("p", "div", "br", "li", "h1", "h2", "h3", "h4", "h5", "tr", "td", "th", "section", "article", "header",
                 "footer", "blockquote", "dd", "dt", "table", "ul", "ol"): self.out.append("\n")
    def handle_endtag(self, t):
        if t in ("script", "style", "noscript", "svg") and self.skip: self.skip -= 1
        if t in ("p", "div", "li", "h1", "h2", "h3", "h4", "h5", "tr", "td", "th", "blockquote"): self.out.append("\n")
    def handle_data(self, d):
        if not self.skip: self.out.append(d)


def text_of(b, ctype):
    s = b.decode("utf-8", "replace")
    if "html" in (ctype or "") or "<html" in s[:400].lower() or "<!doctype" in s[:200].lower():
        p = T(); p.feed(s); s = "".join(p.out)
    lines = [re.sub(r"[ \t\r\f\v]+", " ", l).strip() for l in s.split("\n")]
    return "\n".join(l for l in lines if l)


def sha(b): return hashlib.sha256(b).hexdigest()


def run(jobs):
    p = OUT / "fetch-records.json"
    recs = json.loads(p.read_text()) if p.exists() else {}
    for sid, url in jobs:
        at = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        tmp = OUT / (sid + ".part")
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "60", "--max-filesize", str(MAXB), "-A", AGENT, "-o", str(tmp),
                            "-w", "%{http_code} %{url_effective} %{content_type}", url], capture_output=True, text=True)
        code, eff, ctype = (r.stdout.split(" ", 2) + ["", "", ""])[:3]
        rec = {"url": url, "at": at, "http": int(code) if code.isdigit() else None, "final_url": eff, "content_type": ctype,
               "agent": AGENT, "curl_err": r.stderr.strip() or None, "files": {},
               "kind": "one request with the brief's agent string, no retry by another route"}
        b = tmp.read_bytes() if tmp.exists() else b""
        rec["bytes"] = len(b); rec["raw_sha256"] = sha(b) if b else None
        ispdf = b[:5] == b"%PDF-" or "pdf" in (ctype or "")
        ext = "pdf" if ispdf else ("json" if "json" in (ctype or "") else "html")
        if b:
            raw = OUT / f"{sid}.raw.{ext}"; tmp.rename(raw); rec["files"][raw.name] = sha(b)
        else:
            tmp.unlink(missing_ok=True)
        if b and rec["http"] == 200:
            if ispdf:
                txt = subprocess.run(["pdftotext", "-layout", str(OUT / f"{sid}.raw.pdf"), "-"], capture_output=True).stdout
            else:
                txt = text_of(b, ctype).encode("utf-8")
            (OUT / (sid + ".txt")).write_bytes(txt); rec["files"][sid + ".txt"] = sha(txt)
            rec["text_bytes"] = len(txt)
        elif b:
            rec["body_head"] = text_of(b, ctype)[:300]
        recs[sid] = rec
        print(sid, rec["http"], rec["bytes"], eff[:110])
    p.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    run([tuple(a.split("=", 1)) for a in sys.argv[1:]])
