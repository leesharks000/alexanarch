"""Seat repair, EA-CORPORA-46/05 (polycarp-and-martyrium), at the operator's word, 2026-12-18 15:30 EST: "yes, lets repair that".

Two defects, both in text/; original/ is not touched.
1. Lake's Latin (Phil. 10-12, 14 and the close of 13.2, which survive only in the Latin version) stands in the First1KGreek TEI
   as Latin OCR transliterated letter for letter into Greek ("εγο αυτεμ νιηιλ ταλε σενσι" for "ego autem nihil tale sensi").
   The map is one to one and is reversed here: #3 and θ -> q, ϝ -> v, Ω -> V, ξ -> c, χ -> x, ψ -> y, η -> h, φ -> f, the rest by letter.
   Case is lost upstream and is not restored; OCR residues are listed against Funk 1901, not corrected.
2. The reducer (tei_text, rebuild/corpora/ea-corpora-27/seat.py) took itertext() of each <p>, so Lake's footnotes and the <bibl>
   references inside <note> stood in the text, though the seat record says "notes and apparatus dropped". Here <note> is excluded,
   its tail kept, the seat's own line and heading rules otherwise unchanged.
"""
import sys, json, hashlib, pathlib, re, unicodedata
import xml.etree.ElementTree as ET
ROOT = pathlib.Path(__file__).resolve().parents[3]
D = ROOT / "data/corpora/polycarp-and-martyrium"
sys.path.insert(0, str(ROOT / "rebuild/corpora/ea-corpora-27"))
import seat as S27
T = "{http://www.tei-c.org/ns/1.0}"
GL = {"α": "a", "β": "b", "ξ": "c", "δ": "d", "ε": "e", "φ": "f", "γ": "g", "η": "h", "ι": "i", "κ": "k", "λ": "l", "μ": "m", "ν": "n",
      "ο": "o", "π": "p", "θ": "q", "ρ": "r", "σ": "s", "ς": "s", "τ": "t", "υ": "u", "ϝ": "v", "Ω": "V", "χ": "x", "ψ": "y", "ζ": "z", "ω": "w"}
LATIN_CH = {"10", "11", "12", "14"}

def gather(el):
    s = el.text or ""
    for c in el:
        s += (c.tail or "") if c.tag == T + "note" else gather(c) + (c.tail or "")
    return s

def accented(w):
    return any(unicodedata.combining(x) for x in unicodedata.normalize("NFD", w))

def decode(t):
    t = t.replace("#3", "q")
    out = "".join(GL.get(ch, ch) for ch in t)
    left = [ch for ch in out if "\u0370" <= ch <= "\u03ff"]
    assert not left, left
    return out

def latin_tail(t):
    """13.2: Greek, then the Latin close with no accent on any word; decode the run after the last accented word."""
    ws = t.split(" "); k = max(i for i, w in enumerate(ws) if accented(w))
    return " ".join(ws[:k + 1] + [decode(" ".join(ws[k + 1:]))])

def tei_text(path, latin=False):
    """tei_text of ea-corpora-27/seat.py with <note> excluded from line text (and, for Philippians, the Latin decoded)."""
    root = ET.parse(path).getroot(); out = []; chap = [None]
    def walk(el, depth):
        tag = el.tag.replace(T, "")
        if tag == "div" and el.get("type") == "textpart":
            if el.get("subtype") == "chapter": chap[0] = el.get("n")
            out.append(f"=== {el.get('subtype') or 'part'} {el.get('n') or el.get('{http://www.w3.org/XML/1998/namespace}id') or ''} ===".replace("  ", " "))
        if tag in ("l", "p") or (tag == "ab" and not el.findall(f"{T}l")):
            t = " ".join(gather(el).split())
            if latin and chap[0] in LATIN_CH: t = decode(t)
            elif latin and chap[0] == "13" and t.endswith("σιγνιφιξατε."): t = latin_tail(t)
            if t: out.append(f"{el.get('n')} {t}" if el.get("n") else t)
            return
        if tag in ("note", "label") and depth > 0:
            if tag == "label":
                t = " ".join("".join(el.itertext()).split())
                if t: out.append(f"[{t}]")
            return
        for c in el: walk(c, depth + 1)
    for d in [d for d in root.iter(f"{T}div") if d.get("type") == "edition"]:
        note = d.find(f"{T}note")
        out.append(f"##### edition {d.get('{http://www.w3.org/XML/1998/namespace}id') or ''} ({d.get('{http://www.w3.org/XML/1998/namespace}lang') or ''})"
                   + (f" — {' '.join(''.join(note.itertext()).split())}" if note is not None else ""))
        for c in d: walk(c, 1)
    return "\n".join(out) + "\n"

sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
src = json.loads((D / "source.json").read_text(encoding="utf-8"))
before = {w["text"]: sha(D / w["text"]) for w in src["works"]["list"]}
man_before = sha(D / "MANIFEST.sha256")
report = {}
for w in src["works"]["list"]:
    tp = D / w["text"]; xp = D / w["originals"][0]
    old = tp.read_text(encoding="utf-8")
    # the unrepaired reducer must reproduce the seated file exactly, or the repair is not of this file
    assert S27.tei_text(xp) == old, w["slug"]
    new = tei_text(xp, latin=(w["slug"] == "polycarp-philippians"))
    ol, nl = old.split("\n"), new.split("\n"); assert len(ol) == len(nl)
    changed = [(i, a, b) for i, (a, b) in enumerate(zip(ol, nl)) if a != b]
    report[w["slug"]] = {"lines": len(nl) - 1, "lines_changed": len(changed), "chars_before": len(old), "chars_after": len(new)}
    tp.write_text(new, encoding="utf-8"); w["lines"] = new.count("\n")
# MANIFEST rebuilt by the seat's own rule
files = sorted(l.split("  ", 1)[1] for l in (D / "MANIFEST.sha256").read_text().splitlines() if l.strip())
(D / "MANIFEST.sha256").write_text("".join(f"{sha(D / r)}  {r}\n" for r in files))
print(json.dumps({"before": before, "after": {k: sha(D / k) for k in before}, "manifest_before": man_before, "manifest_after": sha(D / "MANIFEST.sha256"), "report": report}, ensure_ascii=False, indent=1))
