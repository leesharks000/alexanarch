"""Quote verification for the /non row mantle-object-king-of-aeo: every field quote in its saved text (or, for a card snippet, in T1), every archive quote in its deposit text (markdown stripped, whitespace and
quotation marks normalised, ' … ' parts each checked), every CAP quote in its registry entry or observation.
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


def field_hay(fid, src):
    S = {s[0]: s for s in C.SOURCES}[src]
    hay = []
    for f in S[5]:
        hay.append((C.SRC + f, (ROOT / C.SRC / f).read_text(encoding="utf-8")))
    hay.append((C.T1, (ROOT / C.T1).read_text(encoding="utf-8")))
    return hay


def check_field(F):
    out = {}
    for f in F:
        fid, src, q = f[0], f[1], f[3]
        where = None
        for path, h in field_hay(fid, src):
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
            # offset: character offset of the quote's first part in the raw deposit file where it stands there verbatim,
            # else in the markdown-stripped, whitespace-normalised text (recorded with its basis)
            p = vlib.parts(q)[0]
            ro = raw.find(p)
            if ro >= 0:
                off = {"offset": ro, "basis": "raw file, exact"}
            else:
                H = vlib.norm(txt); off = {"offset": H.find(vlib.norm(p)), "basis": "markdown-stripped, whitespace- and quotation-normalised text"}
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
