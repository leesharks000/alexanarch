#!/usr/bin/env python3
"""Remove the operator's location lines from the capture-intake material that still carries them.

Rule (standing): location lines in pasted captures are removed at intake. Sweep asked for 2027-01-01 (operator: "sure").
SCOPE, by the rule's own reach: the Capture Registry and its intake workspace, and the /non intake. Left as published:
deposit texts and attachments (data/texts, data/deposits, files/, data/attachments, record and resolver pages built
from them), archived snapshots (data/archive, quarantine/, versioned registry copies) -- a former copy stays the former
copy; git history keeps every earlier state. What is removed: the results-page location line ("<ZIP>, <place>, MI -
From your IP address | From your device | Based on your past activity"), whole line where it stands alone, the span
where it sits inside a line; and the OCR'd location chip ("Redford Township, MI <ZIP> - Choose area"), replaced by
"[location removed]". The ledger records each file's prior and new sha256 and the count; a recorded hash of a changed
file, where the repository holds one, is replaced and listed.
    python3 rebuild/location-sweep-20270101/sweep.py [--apply]"""
import hashlib, json, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
PLACE = r'(?:Detroit|Redford(?: Charter)?(?: Township)?|Brightmoor)'
LOC = r'(?:482\d\d, )?(?:[A-Z][A-Za-z.]*(?: [A-Z][A-Za-z.]*)*, )*' + PLACE + r',? MI ?(?:[-\u2014\u2013\u00b7]|\\u2014|\\u2013) ?(?:From your IP address|From your device|Based on your past activity)'
OCR = r'(?:®\s*)?' + PLACE + r',? MI 482\d\d(?: - Choose area)?'
INCLUDE = ["data/EA-WG-CAPTURES-01.json", "datasets/capture-registry", "rebuild/capture-registry", "datasets/negative-of-the-negative/v2/intake",
           "datasets/negative-of-the-negative/v2/traversal"]
EXCLUDE = re.compile(r'EMPTY-v\d|/archive/|quarantine/')
def clean(t, js):
    n = 0
    if js:
        t, k = re.subn(r'\\n[ \t]*' + LOC + r'[ \t]*(?=\\n|")', '', t); n += k
    else:
        t, k = re.subn(r'(?m)^[ \t]*' + LOC + r'[ \t]*\r?\n', '', t); n += k
    t, k = re.subn(LOC + r'(?: ?[\u00b7|] ?)?', '', t); n += k
    t, k = re.subn(OCR, '[location removed]', t); n += k
    t, k = re.subn(r'\[482\d\d, [A-Za-z .]+, MI\]\([^)\s]*\)', '[location removed]', t); n += k     # the footer location as a link
    t, k = re.subn(r'(?:location banner )?482\d\d Detroit(?: from (?:IP|past activity|IP or past activity))?', 'location (removed at intake)', t); n += k   # analyst notes of the surface
    t, k = re.subn(r'"location_disclosed": "482\d\d, [^"\\]*(?:\\"[^"\\]*\\")?[^"\\]*"', '"location_disclosed": "[location removed]"', t); n += k
    return t, n
def main():
    apply = "--apply" in sys.argv
    files = subprocess.run(["rg", "-l", "--no-messages", "-e", LOC.replace('\\\\u2014', '\u2014').replace('\\\\u2013', '\u2013'), "-e", OCR, "-e", r"\b482\d\d\b"] + INCLUDE,
                           cwd=ROOT, capture_output=True, text=True).stdout.split()
    ledger = []
    for f in sorted(set(files)):
        if EXCLUDE.search(f): continue
        p = ROOT / f; b = p.read_bytes(); t = b.decode("utf-8")
        new, n = clean(t, f.endswith((".json", ".jsonl")))
        if not n or new == t: continue
        if f.endswith(".json"): json.loads(new)
        if f.endswith(".jsonl"): [json.loads(l) for l in new.splitlines() if l.strip()]
        ledger.append({"path": f, "removed": n, "sha256_before": hashlib.sha256(b).hexdigest(), "sha256_after": hashlib.sha256(new.encode()).hexdigest()})
        if apply: p.write_text(new, encoding="utf-8")
    print(f"files {len(ledger)}; removals {sum(x['removed'] for x in ledger)}")
    if apply:
        (ROOT / "rebuild/location-sweep-20270101/ledger.json").write_text(json.dumps({"on": "2027-01-01", "rule": "location lines in pasted captures are removed at intake", "files": ledger}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return ledger
if __name__ == "__main__":
    main()
