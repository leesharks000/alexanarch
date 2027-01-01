"""Verification helpers for the /non row plato-aristotle-authorship (2027-01-01; copied from intake/heteronymy-dodecad-20270101); adapted from longinus-on-the-sublime's vlib.py (observations nested in an entry are found by slug)."""
import json, re, pathlib, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[6]
import os
REG = pathlib.Path(os.environ["PAA_CAPTURES"]) if os.environ.get("PAA_CAPTURES") else ROOT / "data/EA-WG-CAPTURES-01.json"  # a slim extract of the entries the row reads, where memory is short
INTAKE = pathlib.Path(__file__).resolve().parents[1]


def norm(s):
    s = unicodedata.normalize("NFC", s)
    for a, b in ((" ", " "), (" ", " "), (" ", " "), ("​", ""), ("­", ""),
                 ("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("ʼ", "'"), ("᾽", "'"), ("᾿", "'")):
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def strip_md(s):
    s = re.sub(r"\*\*?|__", "", s)
    s = re.sub(r"(?<![A-Za-z0-9])_([^_]+)_(?![A-Za-z0-9])", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("`", "")
    return s


def parts(q):
    return [p for p in re.split(r"\s…\s|\s\.\.\.\s(?=\S)", q) if p.strip()]


def found(quote, hay):
    H = norm(hay)
    return all(norm(p) in H for p in parts(quote))


_reg = None


def registry():
    global _reg
    if _reg is None:
        _reg = json.loads(REG.read_text(encoding="utf-8"))
    return _reg


def entry(slug):
    for e in registry()["entries"]:
        if e["slug"] == slug:
            return e
    for e in registry()["entries"]:
        for o in e.get("observations") or []:
            if o.get("slug") == slug:
                return dict(o, _parent=e["slug"], addr_id=o.get("addr_id") or e.get("addr_id"))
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


_MAP = {" ": " ", " ": " ", " ": " ", "‘": "'", "’": "'", "“": '"', "”": '"', "ʼ": "'", "᾽": "'", "᾿": "'"}


def _normmap(s):
    """normalise character by character (NFC assumed; quotes straightened; '*' and '`' dropped; whitespace collapsed),
    keeping for each normalised character the index of the raw character it came from"""
    out, idx, prev_ws = [], [], False
    for i, ch in enumerate(s):
        ch = _MAP.get(ch, ch)
        if ch in ("​", "­", "*", "`"):
            continue
        if ch.isspace():
            if prev_ws or not out:
                continue
            out.append(" "); idx.append(i); prev_ws = True
        else:
            out.append(ch); idx.append(i); prev_ws = False
    return "".join(out), idx


def offsets(quote, raw):
    """raw character offsets [start, end) of each part of the quote in the raw text, or None for a part not found"""
    H, idx = _normmap(raw)
    res = []
    for p in parts(quote):
        q, _ = _normmap(strip_md(p).strip())
        q = q.strip()
        k = H.find(q)
        res.append(None if k < 0 else [idx[k], idx[k + len(q) - 1] + 1])
    return res
