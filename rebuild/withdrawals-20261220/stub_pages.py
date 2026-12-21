"""Give the two tombstone record pages the WITHDRAWN banner and robots noindex (the lifecycle protocol's ui_treatment; the mechanics of
scripts/retire.py, with a withdrawal banner in place of the metadata-capture one). Run after the record stage renders the pages.
    python3 rebuild/withdrawals-20261220/stub_pages.py"""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
BANNER = """<div style="border:1px solid #d8a9a9;background:#fdf4f4;padding:14px 18px;
margin:0 0 18px;border-radius:4px;font-size:.92em;line-height:1.6">
<div style="font-family:ui-monospace,monospace;font-size:.78em;letter-spacing:.12em;
text-transform:uppercase;color:#a41623;margin-bottom:6px">Withdrawn record — not the work</div>
This deposit was withdrawn on 20 December 2026, under protest. Its attribution and content are not kept in public;
its title, the position and its identifiers are kept, because removing them would hide the withdrawal. Not to be cited as the work.
<div style="margin-top:8px"><a href="/removals/" style="color:#1a3a5c">The notice of removal</a></div>
</div>"""
for n in (1539, 1568):
    p = ROOT / f"s/records/{n}/index.html"; s = p.read_text(encoding="utf-8")
    if 'content="noindex' not in s:
        s = s.replace("</head>", '<meta name="robots" content="noindex, follow">\n<meta name="axn:retired" content="withdrawn">\n</head>', 1)
    if "Withdrawn record — not the work" not in s:
        m = re.search(r'<div class="wrap">', s)
        s = s[:m.end()] + "\n" + BANNER + s[m.end():] if m else s.replace("<body>", "<body>" + BANNER, 1)
    p.write_text(s, encoding="utf-8"); print(n, "noindex" in s, "banner" if "Withdrawn record — not the work" in s else "NO BANNER")
