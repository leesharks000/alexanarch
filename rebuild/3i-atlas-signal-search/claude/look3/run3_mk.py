"""Look 3.3, MeerKAT: target-beam hits within +-1 kHz of the Wow's Sun-frame frequency, per scan, against 40 control offsets.
Uses the 713 hits between 1419.5 and 1421.5 MHz stored by wow-guide/look2_meerkat.py (every hit of the four public lists in that range)."""
import json, urllib.request, urllib.parse, numpy as np
C=299792.458; FE=json.load(open("freq2.json"))["Femit"]; Hh=json.load(open("../wow-guide/look2_meerkat_hits.json"))
def H(q):
    q=dict(format="json",OBJ_DATA="NO",MAKE_EPHEM="YES",**q)
    t=json.load(urllib.request.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?"+urllib.parse.urlencode(q),timeout=120))["result"]
    return [[x.strip() for x in l.split(",") if x.strip()] for l in t.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()]
def rr_at(t):
    a=f"'JD {t+2400000.5-0.002:.6f}'"; b=f"'JD {t+2400000.5+0.004:.6f}'"
    o=H(dict(COMMAND="'C/2025 N1'",EPHEM_TYPE="OBSERVER",CENTER="'coord@399'",COORD_TYPE="GEODETIC",SITE_COORD="'21.4430,-30.7110,1.038'",START_TIME=a,STOP_TIME=b,STEP_SIZE="'1 m'",QUANTITIES="'1,20'",CSV_FORMAT="YES",CAL_FORMAT="JD",ANG_FORMAT="DEG"))
    v=H(dict(COMMAND="'C/2025 N1'",EPHEM_TYPE="VECTORS",CENTER="'@0'",REF_PLANE="FRAME",START_TIME=a,STOP_TIME=b,STEP_SIZE="'1 m'",VEC_TABLE="'2'",CSV_FORMAT="YES",OUT_UNITS="KM-S",TIME_TYPE="UT"))
    tj=np.array([float(r[0])-2400000.5 for r in o]); ra=np.radians([float(r[-4]) for r in o]); de=np.radians([float(r[-3]) for r in o]); dd=np.array([float(r[-1]) for r in o])
    V=np.array([[float(x) for x in r[5:8]] for r in v])[:len(tj)]; U=np.stack([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)],1)
    return float(np.interp(t,tj,dd-(V*U).sum(1)))
scans={}
for h in Hh:
    if h["target"]: scans.setdefault(round(h["tstart"],6),[]).append(h)
allscans=sorted({round(h["tstart"],6) for h in Hh}); ks=[0]+[s_*(15+15*k) for k in range(20) for s_ in (1,-1)]; out={"n_scans_with_any_hit":len(allscans),"scans":[]}
for ts in allscans:
    hs=scans.get(ts,[]); tmid=[h["tmid"] for h in Hh if round(h["tstart"],6)==ts][0]; rr=rr_at(tmid); fq=np.array([h["frequency"] for h in hs]); rec={"tstart":ts,"rr_kms":rr,"n_target_hits":len(hs),"freq":{}}
    for name,f in FE.items():
        cnt={k:int((np.abs(fq-(f+k*0.001)*(1-rr/C))<=0.001).sum()) for k in ks}
        rec["freq"][name]={"f_pred_MHz":f*(1-rr/C),"target":cnt[0],"ctrl":[cnt[k] for k in ks[1:]],"nearest_hit_kHz":(float(np.min(np.abs(fq-f*(1-rr/C)))*1e3) if len(fq) else None)}
    out["scans"].append(rec); print(ts,"target-beam hits",len(hs),{n:(v["target"],max(v["ctrl"]),round(v["f_pred_MHz"],4),None if v["nearest_hit_kHz"] is None else round(v["nearest_hit_kHz"],1)) for n,v in rec["freq"].items()},flush=True)
json.dump(out,open("look3-3-mk.json","w"),indent=1)
