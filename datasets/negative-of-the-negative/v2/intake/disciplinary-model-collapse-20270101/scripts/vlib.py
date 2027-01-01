"""Verification helpers for the /non row disciplinary-model-collapse (2027-01-01); adapted from
intake/longinus-on-the-sublime-20261117/scripts/vlib.py. Adds: line-end hyphenation joined for PDF text, and
registry text read from an entry or from one of its observations (by observation slug)."""
import json, re, pathlib, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[6]
REG = ROOT / "data/EA-WG-CAPTURES-01.json"
INTAKE = pathlib.Path(__file__).resolve().parents[1]


def norm(s):
    s = unicodedata.normalize("NFC", s)
    for a, b in (("\u00a0", " "), ("\u2009", " "), ("\u202f", " "), ("\u200b", ""), ("\u00ad", ""),
                 ("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u02bc", "'")):
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def dehyphen(s):
    return re.sub(r"(?<=[A-Za-z])-\n(?=[a-z])", "", s)


def strip_md(s):
    s = re.sub(r"\*\*?|__", "", s)
    s = re.sub(r"(?<![A-Za-z0-9])_([^_]+)_(?![A-Za-z0-9])", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("`", "")
    return s


def parts(q):
    return [p for p in re.split(r"\s…\s", q) if p.strip()]


def found(quote, hay):
    for h in (hay, dehyphen(hay)):
        H = norm(h)
        if all(norm(p) in H for p in parts(quote)):
            return True
    return False


def offset(quote, hay):
    H = norm(hay)
    p = norm(parts(quote)[0])
    i = H.find(p)
    if i < 0:
        H = norm(dehyphen(hay)); i = H.find(p)
    return i


_reg = None


def registry():
    global _reg
    if _reg is None:
        _reg = json.loads(REG.read_text(encoding="utf-8"))
    return _reg


def entry(slug):
    """An entry by slug, or an observation by its slug (returned with its parent entry's slug)."""
    for e in registry()["entries"]:
        if e["slug"] == slug:
            return e
    for e in registry()["entries"]:
        for o in e.get("observations") or []:
            if o.get("slug") == slug:
                o = dict(o); o["_parent"] = e["slug"]; o.setdefault("addr_id", e.get("addr_id"))
                return o
    raise KeyError(slug)


def entry_text(slug):
    e = entry(slug)
    bits = []
    for k in ("reading", "analysis", "q", "q_kind", "mt", "d", "surface_basis", "per_note"):
        v = e.get(k)
        if isinstance(v, str):
            bits.append(v)
    for f in e.get("findings") or []:
        bits.append(f if isinstance(f, str) else json.dumps(f, ensure_ascii=False))
    for k in ("originator", "per_dim"):
        v = e.get(k)
        if isinstance(v, dict):
            bits.append(v.get("basis") or "")
    return "\n".join(bits)


def deposit_text(path):
    return strip_md((ROOT / path).read_text(encoding="utf-8"))
