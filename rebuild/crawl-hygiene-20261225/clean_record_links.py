"""Crawl hygiene, 2026-12-25 (operator 20:23: 'yup, lets make the cheap changes').
BELIEF: internal links in the form /records/?id=N (a JavaScript redirect page) put query-string variants of record URLs in
front of Google; 38 indexed URLs in the 2026-12-25 Search Console export carry query parameters. The legacy /wiki/ built
its record links from issue_number, which 4 of 1,868 deposits carry, so every other 'Full record' link there went to
?id=undefined (the browse page). CHANGE: those links point at the canonical /s/records/N/. KEPT: the two in a capture
transcript (machine text, verbatim), the manifest's prose naming the /records/ surface, the datasets chip demonstrating it,
and the redirect page itself (it still resolves old and external links, including hex AXN ids)."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
R = [
 ("wiki/index.html", "recordLinks[d.title]='/records/?id='+d.issue_number;", "recordLinks[d.title]='/s/records/'+d.deposit_number+'/';", 1),
 ("wiki/index.html", "recordLinks[d.axn]='/records/?id='+d.issue_number;", "recordLinks[d.axn]='/s/records/'+d.deposit_number+'/';", 1),
 ("wiki/index.html", "<a href=\"/records/?id='+d.issue_number+'\"", "<a href=\"/s/records/'+d.deposit_number+'/\"", 2),
 ("citations/index.html", "var srcLink = srcInfo.issue_number ? '/records/?id='+srcInfo.issue_number : '/records/?id='+g.src;", "var srcLink = '/s/records/'+g.src+'/';", 1),
 ("citations/index.html", "var tgtLink = tgtInfo.issue_number ? '/records/?id='+tgtInfo.issue_number : '/records/?id='+e.target_deposit;", "var tgtLink = '/s/records/'+e.target_deposit+'/';", 1),
 ("graph/index.html", "<a href=\"/records/?id='+e.defined_in_deposit+'\">", "<a href=\"/s/records/'+e.defined_in_deposit+'/\">", 2),
 ("lexical/index.html", "'<a href=\"/records/?id='+dn+'\">#'+dn+'</a>'", "'<a href=\"/s/records/'+dn+'/\">#'+dn+'</a>'", 1),
 ("resolve/index.html", '<a href="/records/?id=868">', '<a href="/s/records/868/">', 2),
 ("resolve/index.html", '<a href="/records/?id=1">', '<a href="/s/records/1/">', 1),
 ("manifest/index.html", '<a href="/records/?id=1"><em>', '<a href="/s/records/1/"><em>', 1),
 ("datasets/index.html", '<a href="/records/?id=3">Deposit #3 record</a>', '<a href="/s/records/3/">Deposit #3 record</a>', 1),
 ("datasets/index.html", '<a href="/records/?id=4">Deposit #4 (Resolution Index)</a>', '<a href="/s/records/4/">Deposit #4 (Resolution Index)</a>', 1),
 ("datasets/index.html", '<a href="/records/?id=868">Deposit #868 record</a>', '<a href="/s/records/868/">Deposit #868 record</a>', 1),
 ("scripts/build_capture_gallery.py", "<a href=\"/records/?id=3\">deposit #3</a>): version ", "<a href=\"/s/records/3/\">deposit #3</a>): version ", 1),
]
for f, old, new, n in R:
    p = ROOT / f; s = p.read_text(encoding="utf-8"); c = s.count(old)
    assert c == n, (f, c, n, old[:60]); p.write_text(s.replace(old, new), encoding="utf-8"); print(f"{f}: {c} replaced")
