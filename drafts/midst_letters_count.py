#!/usr/bin/env python3
"""EA-MIDST-01 v1.4, 11.6(b) and (c): the seven letters counted on the seated Nestle 1904 text.

For each letter: its words, the verse of the call to hear ("Ὁ ἔχων οὖς"), the verse of the promise to the one who
conquers, and which comes first. Asserts the figures the paper states; exits non-zero if the seat disagrees."""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = [l.split('\t', 1) for l in (ROOT / 'data/corpora/gnt-nestle1904/text/Rev.txt').read_text(encoding='utf-8').splitlines() if l.strip()]
V = {a.split(' ', 1)[1]: b.strip() for a, b in rows}
keys = list(V)
LETTERS = [('Ephesus', '2:1', '2:7'), ('Smyrna', '2:8', '2:11'), ('Pergamum', '2:12', '2:17'), ('Thyatira', '2:18', '2:29'),
           ('Sardis', '3:1', '3:6'), ('Philadelphia', '3:7', '3:13'), ('Laodicea', '3:14', '3:22')]
STATED = {'Ephesus': (147, 'hear'), 'Smyrna': (98, 'hear'), 'Pergamum': (147, 'hear'), 'Thyatira': (230, 'promise'),
          'Sardis': (142, 'promise'), 'Philadelphia': (194, 'promise'), 'Laodicea': (187, 'promise')}
CONQ = re.compile(r'Ὁ νικῶν|Τῷ νικῶντι|Καὶ ὁ νικῶν')
ok = True
for name, a, b in LETTERS:
    ks = keys[keys.index(a):keys.index(b) + 1]
    text = ' '.join(V[k] for k in ks)
    words = len(text.split())
    hear = [k for k in ks if 'Ὁ ἔχων οὖς' in V[k]][0]
    conq = [k for k in ks if CONQ.search(V[k])][0]
    first = 'hear' if text.index('Ὁ ἔχων οὖς') < CONQ.search(text).start() else 'promise'
    good = (words, first) == STATED[name]
    ok &= good
    print(f'{name:13s} {a}–{b:5s} {words:4d} words  call {hear:5s} promise {conq:5s} first: {first:8s} {"ok" if good else "DIFFERS FROM THE PAPER"}')
sys.exit(0 if ok else 1)
