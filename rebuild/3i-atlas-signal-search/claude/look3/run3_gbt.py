import json, urllib.request, urllib.parse, numpy as np, h5py, hdf5plugin, fsspec, concurrent.futures as cf
import look2_parkes_lib as L
C=299792.458; B="https://bldata.berkeley.edu/ATLAS/GB_ATLAS/"; FE=json.load(open("freq2.json"))["Femit"]
SC={"0013":("17226",""),"0014":("17543","_OFF"),"0015":("17861",""),"0016":("18179","_OFF"),"0017":("18497",""),"0018":("18814","_OFF")}
def H(q):
    q=dict(format="json",OBJ_DATA="NO",MAKE_EPHEM="YES",**q)
    t=json.load(urllib.request.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?"+urllib.parse.urlencode(q),timeout=120))["result"]
    return [[x.strip() for x in l.split(",") if x.strip()] for l in t.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()]
a,b="'JD 2461027.690'","'JD 2461027.730'"
o=H(dict(COMMAND="'C/2025 N1'",EPHEM_TYPE="OBSERVER",CENTER="'coord@399'",COORD_TYPE="GEODETIC",SITE_COORD="'280.1602,38.4331,0.807'",START_TIME=a,STOP_TIME=b,STEP_SIZE="'1 m'",QUANTITIES="'1,20'",CSV_FORMAT="YES",CAL_FORMAT="JD",ANG_FORMAT="DEG"))
v=H(dict(COMMAND="'C/2025 N1'",EPHEM_TYPE="VECTORS",CENTER="'@0'",REF_PLANE="FRAME",START_TIME=a,STOP_TIME=b,STEP_SIZE="'1 m'",VEC_TABLE="'2'",CSV_FORMAT="YES",OUT_UNITS="KM-S",TIME_TYPE="UT"))
tj=np.array([float(r[0])-2400000.5 for r in o]); ra=np.radians([float(r[-4]) for r in o]); de=np.radians([float(r[-3]) for r in o]); dd=np.array([float(r[-1]) for r in o])
V=np.array([[float(x) for x in r[5:8]] for r in v])[:len(tj)]; U=np.stack([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)],1)
rr=dd-(V*U).sum(1); fr=lambda t: np.interp(t,tj,rr)
D={}
for s,(m,off) in SC.items():
    d=h5py.File(fsspec.open(B+f"blc24_guppi_61027_{m}_DIAG_3I_ATLAS{off}_{s}.rawspec.0000.h5","rb",block_size=4<<20,client_kwargs={"trust_env":True}).open(),"r")["data"]; D[s]=(d,{k:float(d.attrs[k]) for k in ("fch1","foff","tsamp","tstart")})
foff=abs(D["0013"][1]["foff"]); HALF=int(round(6e-3/foff)); MID=int(round(1e-3/foff))
# one slab per scan covering every window of both frequencies (read once; the statistic is unchanged)
SL={}
for s,(d,h) in D.items():
    fs=[f*(1-fr(h["tstart"]+tt/86400)/C) for f in FE.values() for tt in (0,400)]; a=int((max(fs)+0.33-h["fch1"])/h["foff"])-HALF-50; b=int((min(fs)-0.33-h["fch1"])/h["foff"])+HALF+50
    SL[s]=(a,d[:,0,a:b].astype(np.float32)); print("slab",s,SL[s][1].shape,flush=True)
def win(s,f0):
    d,h=D[s]; a,blk=SL[s]; nt=blk.shape[0]; t=h["tstart"]+(np.arange(nt)+0.5)*h["tsamp"]/86400; ch=np.rint((f0*(1-fr(t)/C)-h["fch1"])/h["foff"]).astype(int)-a
    W=np.stack([blk[k,ch[k]-HALF:ch[k]+HALF+1] for k in range(nt)]); Z=L.zmap(W); return Z.mean(0)*np.sqrt(nt),int((Z>=5).sum())
res={"plan":"PLAN-look3-3.md","Femit":FE,"rr_kms":[float(fr(D["0013"][1]["tstart"])),float(np.interp(D["0013"][1]["tstart"],tj,dd))],"freq":{}}
ON,OFF=["0013","0015","0017"],["0014","0016","0018"]
for name,f in FE.items():
    ks=[0]+[s_*(15+15*k) for k in range(20) for s_ in (1,-1)]; pk={}
    for k in ks:
        f0=f+k*0.001; lS=[win(s,f0) for s in ON]; lR=[win(s,f0) for s in OFF]; st=lambda l: sum(a for a,_ in l)/np.sqrt(len(l)); Sx,Rx=st(lS),st(lR); mid=slice(HALF-MID,HALF+MID+1); j=int(np.argmax(Sx[mid]))
        pk[k]=(float(Sx[mid].max()),(j-MID)*foff*1e6,float(Rx[mid][j]),sum(p for _,p in lS),sum(p for _,p in lR))
    t0=pk[0]; ctrl=[pk[k][0] for k in ks[1:]]
    res["freq"][name]={"f_topo_first_MHz":float(f*(1-fr(D["0013"][1]["tstart"])/C)),"target":{"peak":t0[0],"offset_Hz":t0[1],"OFF_at_peak":t0[2],"pixON":t0[3],"pixOFF":t0[4]},"ctrl_peaks":ctrl,"rank":1+int(sum(c>=t0[0] for c in ctrl)),"lead":bool(t0[0]>max(ctrl) and t0[2]<3)}
    print("GBT",name,"peak %.2f at %+.0f Hz, OFF %.2f | ctrl median %.2f max %.2f | rank %d/41 | pix ON %d OFF %d"%(t0[0],t0[1],t0[2],np.median(ctrl),max(ctrl),res["freq"][name]["rank"],t0[3],t0[4]),flush=True)
json.dump(res,open("look3-3-gbt.json","w"),indent=1)
