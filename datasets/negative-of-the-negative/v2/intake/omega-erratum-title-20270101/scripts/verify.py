"""Quote verification for the /non row omega-erratum-title (2027-01-01): every field quote in its saved text (the fetched
page's text, the seated original, or the fetch record for a refused or absent page), every archive quote in its deposit
text (markdown stripped, whitespace and quotation marks normalised, ' … ' parts each checked; the offset is the
character position of the quote's first part in the normalised text), every CAP quote in its registry entry.
After intake/crystalline-semiosis-20261231/scripts/verify.py.
   /tmp/py312/python3 -I verify.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import vlib, claims as C

ROOT = vlib.ROOT
REG = vlib.registry()
DEPS = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}


def dep_file(n):
    return "data/texts/AXN-%s-text.md" % DEPS[n]["hex"]


def observation(slug):
    for e in REG["entries"]:
        if e["slug"] == slug:
            return e
        for o in e.get("observations") or []:
            if o.get("slug") == slug:
                return o
    raise KeyError(slug)


def obs_text(slug):
    return json.dumps(observation(slug), ensure_ascii=False).replace("\\n", "\n").replace('\\"', '"')


def src_path(f):
    return (ROOT / f) if f.startswith("data/") else (ROOT / C.SRC / f)


def field_hay(src):
    S = {s[0]: s for s in C.SOURCES}[src]
    hay = []
    for f in S[5]:
        p = src_path(f)
        t = p.read_text(encoding="utf-8")
        if f == C.FETCHREC:
            t = obs = json.dumps(json.loads(t), ensure_ascii=False)
        hay.append((str(p.relative_to(ROOT)), t))
    return hay


def check_field(F):
    out = {}
    for f in F:
        fid, src, q = f[0], f[1], f[3]
        where = None
        for path, h in field_hay(src):
            if vlib.found(q, h):
                where = path; break
        out[fid] = where
    return out


def check_arch(A):
    out = {}
    for a in A:
        aid, dep, q = a[0], a[1], a[3]
        raw = (ROOT / dep_file(dep)).read_text(encoding="utf-8")
        txt = vlib.deposit_text(dep_file(dep))
        ok = vlib.found(q, txt)
        if not ok and vlib.found(q, raw):
            ok, txt = True, raw
        off = None
        if ok:
            H = vlib.norm(txt); p = vlib.parts(q)[0]
            off = H.find(vlib.norm(p))
        out[aid] = (ok, dep_file(dep), off)
    return out


def check_cap(CP):
    out = {}
    for c in CP:
        cid, slug, q = c[0], c[1], c[3]
        out[cid] = vlib.found(q, obs_text(slug))
    return out


if __name__ == "__main__":
    f = check_field(C.FIELD); a = check_arch(C.ARCH); c = check_cap(C.CAP)
    bad = [k for k, v in f.items() if not v] + [k for k, v in a.items() if not v[0]] + [k for k, v in c.items() if not v]
    print("field %d/%d, archive %d/%d, CAP %d/%d" % (sum(1 for v in f.values() if v), len(f), sum(1 for v in a.values() if v[0]), len(a), sum(1 for v in c.values() if v), len(c)))
    print("failing:", bad)
