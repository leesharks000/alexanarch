#!/usr/bin/env python3
"""Add the 'in its time' link to the 'Ask ChatGPT otherwise' row of every record page already rendered, and carry the corrected
byline (wire_deposit.author_of, 2027-01-01) into the ask links of the records whose byline it changes, by replacing those strings
with the generator's own output and nothing else on the page (method of rebuild/ask-cost-gain/inject_cost_gain.py).
The generator before this change is read from git (OLD_REV), so a row is replaced only where the page holds the generator's output.
    python3 rebuild/ask-in-its-time/inject_in_its_time.py [OLD_REV]"""
import json, pathlib, re, subprocess, sys, types, html
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import wire_deposit as W
rev = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
O = types.ModuleType("wire_deposit_old"); O.__file__ = str(ROOT / "wire_deposit.py")
exec(compile(subprocess.run(["git", "-C", str(ROOT), "show", f"{rev}:wire_deposit.py"], capture_output=True, text=True, check=True).stdout, "wire_deposit_old", "exec"), O.__dict__)
row = re.compile(r'<div class="ask-otherwise"[^>]*>.*?</div>', re.S)
done = same = norow = mismatch = byl = byl_miss = 0; left = []
for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]:
    n = d["deposit_number"]; p = ROOT / f"s/records/{n}/index.html"
    if not p.exists(): continue
    s = p.read_text(encoding="utf-8"); t = s
    m = row.search(t)
    if not m: norow += 1
    else:
        new = W.ask_otherwise_html(d)
        if m.group(0) == new: same += 1
        elif m.group(0) == O.ask_otherwise_html(d):
            t = t[:m.start()] + new + t[m.end():]; done += 1
        else: mismatch += 1; left.append(n)
    if O.author_of(d) != W.author_of(d):
        for f in ("chatgpt_url_of", "perplexity_url_of", "duckai_url_of"):
            a, b = html.escape(getattr(O, f)(d), quote=True), html.escape(getattr(W, f)(d), quote=True)
            a2, b2 = W._html_escape(getattr(O, f)(d)), W._html_escape(getattr(W, f)(d))
            if a2 in t: t = t.replace(a2, b2); byl += 1
            elif a in t: t = t.replace(a, b); byl += 1
            else: byl_miss += 1
    if t != s: p.write_text(t, encoding="utf-8")
print(f"rows replaced {done}; already current {same}; pages without the row {norow}; rows not the generator's output, left alone {mismatch} {left[:20]}")
print(f"byline ask links replaced {byl}; not found {byl_miss}")
