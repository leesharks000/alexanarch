"""scans_v4.py SESS — header inventory for an ATA session (as scans.py / scans0708.py; proxy setting passed to the reader)."""
import fsspec,h5py,json,re,urllib.request,concurrent.futures as cf,sys
D={"20250705":"2025-07-05-04%3A50%3A14","20250709":"2025-07-09-05%3A20%3A16","20250710":"2025-07-10-05%3A16%3A28"}
S=sys.argv[1]; B=f"https://bldata.berkeley.edu/ATLAS/ATA_ATLAS/{D[S]}/"
fs=fsspec.filesystem("https",client_kwargs={"trust_env":True})
scans=[h.strip("/") for h in re.findall(r'href="([^"]*)"',urllib.request.urlopen(B).read().decode()) if h.startswith("fil_")]
def hdr(sc,b):
    u=f"{B}{sc}/LoD.C1504/{sc}-beam000{b}.fbh5"
    with fs.open(u,block_size=2**16) as f:
        d=h5py.File(f,"r")["data"]; return {k:(v.item() if hasattr(v,"item") else str(v)) for k,v in d.attrs.items() if k!="DIMENSION_LABELS"}|{"shape":list(d.shape),"url":u}
with cf.ThreadPoolExecutor(8) as ex:
    R={(sc,b):ex.submit(hdr,sc,b) for sc in scans for b in (0,1)}
    out=[{"scan":sc,"beam":b,**R[(sc,b)].result()} for sc in scans for b in (0,1)]
json.dump(out,open(f"scans-{S}.json","w"),indent=1,default=lambda o:o.decode() if isinstance(o,bytes) else str(o))
for x in out: print(x["scan"][4:20],x["beam"],round(x["tstart"],6),x["src_raj"],round(x["src_dej"],4),x["shape"],x["source_name"] if isinstance(x["source_name"],str) else x["source_name"].decode())
