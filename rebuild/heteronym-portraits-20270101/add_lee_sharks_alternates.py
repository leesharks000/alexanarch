"""Add two further Lee Sharks portraits (received 2027-01-01) to the heteronyms dataset as alternates.
Operator, 2027-01-01 15:59 EST: "the images are just to add to heteronyms data with the other photos";
16:18 EST: "yes those are both lee sharks". Numbered by the C2PA creation time of each image."""
import hashlib, json, re, shutil, struct, sys, pathlib
from PIL import Image
R = pathlib.Path(__file__).resolve().parents[2]
H = R / "datasets/heteronyms"; P = H / "portraits/2027-01"
IN = [  # (received path, alt number, operator's words)
    (sys.argv[1], 1), (sys.argv[2], 2)]
def c2pa(b):
    i=8; chunks=[]
    while i < len(b):
        n,=struct.unpack('>I',b[i:i+4]); chunks.append(b[i+4:i+8]); i+=12+n
    assert b'caBX' in chunks
    ts = re.findall(rb'c2pa\.created.{0,80}?(20\d\d-\d\d-\d\dT[\d:.]+Z)', b, re.S)
    allts = sorted(re.findall(rb'20\d\d-\d\d-\d\dT[\d:.]+Z', b))
    return {"claim_generator": "ChatGPT" if b"ChatGPT" in b else None,
            "model": "gpt-image" if b"gpt-image" in b else None,
            "digital_source_type": "http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia" if b"trainedAlgorithmicMedia" in b else None,
            "created": allts[0].decode(),
            "actions": ["c2pa.created", "c2pa.converted"] + (["c2pa.watermarked (the manifest records a watermark action)"] if b"watermarked" in b else []),
            "signer": None}
rec_path = H / "records/lee-sharks.json"; rec = json.loads(rec_path.read_text())
po = rec["portraits_2027_01"]; alts = po.setdefault("alternates", [])
have = {a.get("sha256_received") for a in alts}
for src, n in IN:
    b = open(src, 'rb').read(); sh = hashlib.sha256(b).hexdigest()
    if sh in have: continue
    name = f"lee-sharks-alt-{n}"
    (P/"received"/f"{name}.png").write_bytes(b)
    im = Image.open(src).convert("RGB"); im.save(P/"src"/f"{name}.png", optimize=True)
    for s in (480, 240, 120):
        im.resize((s, s), Image.LANCZOS).save(P/str(s)/f"{name}.webp", quality=85, method=6)
    alts.append({"src": f"portraits/2027-01/src/{name}.png", "480": f"portraits/2027-01/480/{name}.webp",
        "240": f"portraits/2027-01/240/{name}.webp", "120": f"portraits/2027-01/120/{name}.webp",
        "sha256_src": hashlib.sha256((P/"src"/f"{name}.png").read_bytes()).hexdigest(),
        "received": f"portraits/2027-01/received/{name}.png",
        "from": "the operator, in session, 2027-01-01 (\"the images are just to add to heteronyms data with the other photos\"; \"yes those are both lee sharks\")",
        "placed": [], "sha256_received": sh, "bytes": len(b), "c2pa": c2pa(b),
        "note_derivatives": po.get("note_derivatives")})
alts.sort(key=lambda a: a["received"])
rec_path.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
print(json.dumps([{k: a[k] for k in ("received", "sha256_received")} | {"created": a["c2pa"]["created"]} for a in alts], indent=1))
