"""Derive a plain-text reading of a saved Wikipedia raw wikitext file (the rendered page was refused, HTTP 429, and
not retried): links [[a|b]] -> b, [[a]] -> a; bold/italic quotes removed; <ref>…</ref> and {{…}} templates removed
(langx and lang keep their text argument; Script/Hebrew keeps its Hebrew); HTML comments removed. Deterministic; the derived file's sha256 and the raw
file's sha256 are recorded by build_row.py.   /tmp/py312/python3 -I derive_wikitext.py in.txt out.txt"""
import re, sys, pathlib
s = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
s = re.sub(r"<ref[^>/]*/>", "", s)
s = re.sub(r"<ref[^>]*>.*?</ref>", "", s, flags=re.S)
s = re.sub(r"\{\{langx\|[a-z]+\|([^|}]*)(\|[^}]*)?\}\}", r"\1", s)
s = re.sub(r"\{\{lang\|[a-z]+\|([^|}]*)\}\}", r"\1", s)
s = re.sub(r"\{\{Script/Hebrew *\|([^|}]*)\}\}", r"\1", s)
s = re.sub(r"\{\{lang *\|([a-z]+)\|([^|}]*)\}\}", r"\2", s)
for _ in range(4):
    s = re.sub(r"\{\{[^{}]*\}\}", "", s)
s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
s = re.sub(r"'''?", "", s)
s = re.sub(r"[ \t]+", " ", s)
pathlib.Path(sys.argv[2]).write_text("\n".join(l.strip() for l in s.splitlines() if l.strip()) + "\n", encoding="utf-8")
