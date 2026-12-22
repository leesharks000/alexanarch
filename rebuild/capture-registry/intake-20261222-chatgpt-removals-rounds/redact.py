"""Redact the operator's paste of 2026-12-22 12:16 EST (ChatGPT on /removals, ten answers) for public seating.
The withdrawn party's name is replaced, and the titles, contents and materials of her works are cut; each cut is marked in the text.
Her name is matched by hash, not spelled here, so this script carries no trace of it. The unredacted paste is held privately; its sha256 is
recorded on the capture.
    python3 redact.py <unredacted paste> > run-removals-rounds-chatgpt.redacted.txt"""
import sys, re, hashlib
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
NAME = {"ef549ab1efe21e4fae2a9c003cba609060c6052ddf11a6bbff73fb200da72043",   # surname
        "f193db5884154dadc099073268d4a9a986fdabd3cd181b4a2cc6a06a7d1a0621"}   # given name
RAW = "119bf3194b4054ae894db1c08253762ae2178d6e02503d71974d2f4f801b5e13"
raw = open(sys.argv[1], encoding="utf-8").read(); assert sha(raw) == RAW, "not the paste this redaction was made for"
L = raw.split("\n")                      # L[i] is file line i+1
CUTS = [  # (first, last) file lines inclusive, marker
    (585, 603, "the two withdrawn works' original titles and deposit details, as the answer recovered them from an indexed copy of the registry"),
    (607, 609, "the answer's gloss of one withdrawn work's title"),
    (611, 663, "the answer's account of one withdrawn work: where it found copies, its byline and roles, and its contents"),
    (667, 673, "the other withdrawn work's original title and the answer's translation of it"),
    (741, 743, "the answer's pointer to the withdrawn party's evidentiary materials and where they are held"),
    (750, 750, "the answer's summary of the withdrawn party's research"),
    (802, 823, "the answer's account of a withdrawn work's byline, roles and consent statements"),
    (866, 887, "the answer's account of what a withdrawn work documents"),
    (1122, 1132, "the answer's description of materials the withdrawn party supplied"),
    (1361, 1363, "the answer's account of a correction notice concerning the withdrawn party"),
]
out, i, cuts = [], 0, {a: (b, m) for a, b, m in CUTS}
while i < len(L):
    if i + 1 in cuts:
        b, m = cuts[i + 1]; out.append(f"[redacted: {m}]"); i = b; continue
    out.append(L[i]); i += 1
t = "\n".join(out)
P = "[the withdrawn party]"
t = re.sub(r"The (\w+) Extension", lambda m: "[title redacted: it names the withdrawn party]" if sha(m.group(1)) in NAME else m.group(0), t)
t = re.sub(r"(\w+), (\w)\. \(2026\)", lambda m: P + " (2026)" if sha(m.group(1)) in NAME else m.group(0), t)
t = re.sub(r"\w+", lambda m: P if sha(m.group(0)) in NAME else m.group(0), t)
t = t.replace(P + " " + P, P)
assert not any(sha(w) in NAME for w in re.findall(r"\w+", t))
sys.stderr.write(f"{len(CUTS)} cuts; redacted {len(t)} chars, sha256 {sha(t)}\n")
sys.stdout.write(t)
