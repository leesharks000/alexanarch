#!/usr/bin/env python3
"""build_snapshot_pointers.py — the living surfaces point back to their frozen snapshots.

2026-12-11, at the author's word (15:24: the inspection deposits "are frozen snapshots and most of which
present themselves as the thing itself"; 15:27: "adopted on all, 1 2 3"). Layer 1 is the record's own
`snapshot_of` field (wire_deposit.py renders it as a banner and as JSON-LD); layer 2 is the dated
remediation note; this script is layer 3, the pointer back from each living surface.

It reads `snapshot_of` from data/registry.json and
  1. writes data/api/snapshots.json (served at /api/snapshots.json): every snapshot, grouped by surface;
  2. writes a marked block, SNAPSHOTS-BEGIN … SNAPSHOTS-END, into each living page this repository holds,
     listing that surface's snapshots by date. A page is matched by the snapshot's living URLs (PAGES below).
     The block is replaced in place when present; otherwise it is inserted at the first anchor found.

build_dataset_pages.py and build_cross_indexes.py call patch_file() after they write, so a regeneration
keeps the block. Surfaces held in other repositories (operativesemiotics.org, traininglayerliterature.org,
crimsonhexagonal.org, revelationfirst.com, huggingface.co) carry their own pointers; this script lists them
in snapshots.json only.

    python3 scripts/build_snapshot_pointers.py          # write
    python3 scripts/build_snapshot_pointers.py --check  # exit 1 if any file would change
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
A = 'https://www.alexanarch.org'
BEGIN, END = '<!-- SNAPSHOTS-BEGIN -->', '<!-- SNAPSHOTS-END -->'
# living URL (as given in snapshot_of) -> page file in this repository
PAGES = {
    A + '/': 'index.html',
    A + '/captures/': 'captures/index.html',
    A + '/fleet/': 'fleet/index.html',
    A + '/datasets/prediction-index/': 'datasets/prediction-index/index.html',
    A + '/s/rooms/': 's/rooms/index.html',
}
# the first anchor found takes the block, inserted before its last occurrence
ANCHORS = ['<div class="footer">', '<div class="idx" style="margin-top:28px;border-top',
           '<p class="sub" style="margin-top:2rem">', '</main>', '</div></body>', '</body>']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September',
          'October', 'November', 'December']


def _date(iso):
    y, m, d = iso.split('-')
    return f'{int(d)} {MONTHS[int(m) - 1]} {y}'


def snapshots():
    reg = json.load(open(ROOT / 'data/registry.json', encoding='utf-8'))
    out = []
    for r in reg['deposits']:
        s = r.get('snapshot_of')
        if not isinstance(s, dict):
            continue
        out.append({'deposit_number': r['deposit_number'], 'axn': r.get('axn'), 'title': r.get('title'),
                    'status': r.get('status') or r.get('version_status'), 'record': f"{A}/s/records/{r['deposit_number']}/",
                    'surface': s['surface'], 'date': s['date'], 'living': s.get('living') or [], 'machine': s.get('machine') or []})
    out.sort(key=lambda x: (x['surface'], x['date'], x['deposit_number']))
    return out


def by_page(snaps):
    pages = {}
    for x in snaps:
        for lv in x['living']:
            f = PAGES.get(lv.get('url'))
            if f:
                pages.setdefault(f, [])
                if x not in pages[f]:
                    pages[f].append(x)
    return pages


def block(rows):
    rows = sorted(rows, key=lambda x: (x['date'], x['deposit_number']))
    items = ''.join(
        f'<li style="margin:2px 0"><a href="/s/records/{x["deposit_number"]}/" style="color:inherit;font-weight:600">#{x["deposit_number"]}</a> '
        f'{html.escape(_date(x["date"]))} &middot; {html.escape(str(x["title"])[:140])}'
        + (' <span style="opacity:.7">(superseded)</span>' if str(x.get('status') or '').upper() == 'SUPERSEDED' else '')
        + '</li>' for x in rows)
    return (f'{BEGIN}<section id="snapshots" style="margin:1.6rem 0;padding:.8rem 1rem;border-left:3px solid #8a8a80;font-size:.9em;line-height:1.5">'
            '<div style="font-weight:600;margin-bottom:.3rem">Frozen snapshots of this surface, by date</div>'
            f'<ul style="margin:0;padding-left:1.1rem">{items}</ul>'
            '<div style="opacity:.7;margin-top:.4rem">Each record gives this surface as it stood on its date, and stays as deposited; '
            'this page is the living surface. Its figures against today\'s are in each record\'s remediation note. '
            f'As data: <a href="/api/snapshots.json" style="color:inherit">/api/snapshots.json</a>.</div></section>{END}')


def patch_text(s, blk):
    if BEGIN in s and END in s:
        return re.sub(re.escape(BEGIN) + r'.*?' + re.escape(END), lambda _: blk, s, count=1, flags=re.S)
    for a in ANCHORS:
        i = s.rfind(a)
        if i >= 0:
            return s[:i] + blk + '\n' + s[i:]
    return s


def patch_file(path, snaps=None):
    """Write this page's block, if any snapshot names it. Returns True if the file changed."""
    p = pathlib.Path(path)
    rel = p.resolve().relative_to(ROOT).as_posix()
    rows = by_page(snaps if snaps is not None else snapshots()).get(rel)
    if not rows or not p.exists():
        return False
    s = p.read_text(encoding='utf-8')
    n = patch_text(s, block(rows))
    if n != s:
        p.write_text(n, encoding='utf-8')
        return True
    return False


def main():
    check = '--check' in sys.argv
    snaps = snapshots()
    surfaces = {}
    for x in snaps:
        surfaces.setdefault(x['surface'], []).append(x)
    data = {'_note': ('Frozen snapshots: records that give a living surface as it stood on a date. Each record carries '
                      '`snapshot_of` (surface, date, living and machine URLs) and a dated remediation note setting its '
                      'figures against later ones; the living surface is where the data goes on accruing. Generated by '
                      'scripts/build_snapshot_pointers.py from data/registry.json; never hand-edit.'),
            '_source': A + '/api/snapshots.json', '_generator': 'scripts/build_snapshot_pointers.py',
            'snapshots': len(snaps), 'surfaces': [
                {'surface': k, 'living': v[-1]['living'], 'machine': v[-1]['machine'],
                 'snapshots': [{kk: x[kk] for kk in ('deposit_number', 'axn', 'date', 'title', 'status', 'record')} for x in v]}
                for k, v in sorted(surfaces.items())]}
    out = json.dumps(data, indent=1, ensure_ascii=False) + '\n'
    dp = ROOT / 'data/api/snapshots.json'
    changed = []
    if not dp.exists() or dp.read_text(encoding='utf-8') != out:
        changed.append(dp.relative_to(ROOT).as_posix())
        if not check:
            dp.write_text(out, encoding='utf-8')
    for rel, rows in by_page(snaps).items():
        p = ROOT / rel
        s = p.read_text(encoding='utf-8')
        n = patch_text(s, block(rows))
        if n == s:
            continue
        if n.count(BEGIN) != 1:
            print(f'FAIL: no anchor in {rel}', file=sys.stderr)
            return 1
        changed.append(rel)
        if not check:
            p.write_text(n, encoding='utf-8')
    print(f'{len(snaps)} snapshots; ' + (('would change: ' if check else 'wrote: ') + ', '.join(changed) if changed else 'nothing to change'))
    return 1 if (check and changed) else 0


if __name__ == '__main__':
    sys.exit(main())
