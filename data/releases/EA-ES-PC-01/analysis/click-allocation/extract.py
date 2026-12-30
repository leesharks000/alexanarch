import re, sys, json, pathlib
R = pathlib.Path('/home/claude/data-rhizome/private/held-captures/EA-ES-PC-01/battery-and-runs/runs/20261227')
PAIRS = [("PC-034","PC-034-conditioned-google.txt","PC-034-conditioned-quoted-google.txt","quotes"),
         ("PC-035","PC-035-conditioned-google.txt","PC-035-conditioned-quoted-google.txt","quotes"),
         ("PC-038","PC-038-conditioned-google.txt","PC-038-conditioned-quoted-google.txt","quotes"),
         ("PC-062","PC-062-conditioned-google.txt","PC-062-conditioned-quoted-google.txt","quotes"),
         ("PC-040","PC-040-bare-google.txt","PC-040-conditioned-google.txt","condition"),
         ("PC-054","PC-054-bare-google.txt","PC-054-conditioned-google.txt","condition"),
         ("PC-060","PC-060-bare-google.txt","PC-060-conditioned-google.txt","condition"),
         ("PC-061","PC-061-bare-google.txt","PC-061-conditioned-google.txt","condition")]
def panel(raw):
    a = raw.index("AI Overview\n")+12; b = raw.find("Ask anything"); return raw[a:b if b>0 else len(raw)]
SITE = re.compile(r"^[A-Za-z0-9][\w .()&'’:-]{1,45}$")
def chips(p):
    L=[l.rstrip() for l in p.split("\n")]; out=[]; last=""
    for i,l in enumerate(L):
        s=l.strip()
        if not s: continue
        prev_blank = i>0 and not L[i-1].strip()
        nxt=[x.strip() for x in L[i+1:i+4] if x.strip()]
        plus = nxt and re.fullmatch(r"\+\d+",nxt[0])
        if re.fullmatch(r"\+\d+",s): continue
        if prev_blank and SITE.match(s) and len(s)<46 and not s.endswith(':') and (plus or (i>1 and not L[i-2].strip())):
            out.append({"chip":s,"more":nxt[0] if plus else "","after":last[-160:]}); continue
        last=s
    return out
def organic(raw):
    b=raw.find("Ask anything"); tail=raw[b:].split("\n") if b>0 else []
    out=[]
    for i,l in enumerate(tail):
        if l.startswith("https://"):
            host=re.sub(r"^https://","",l).split("/")[0].split(" ")[0]
            ttl=""
            for x in tail[i+1:i+4]:
                x=x.strip()
                if x and not x.startswith("https://") and x!="PDF": ttl=x; break
            out.append((host,ttl[:90]))
    seen=[];res=[]
    for h,t in out:
        if (h,t) in seen: continue
        seen.append((h,t)); res.append((h,t))
    return res

if __name__=="__main__":
  for t,a,b,kind in PAIRS:
    for f in (a,b):
        raw=(R/f).read_text(); p=panel(raw)
        print(f"\n=== {f} ({kind} {'OFF' if f==a else 'ON'}) panel {len(p)} chars")
        for c in chips(p): print(f"  [{c['chip']}{' '+c['more'] if c['more'] else ''}] <- {c['after']}")

for t,a,b,kind in PAIRS:
    for f in (a,b):
        raw=(R/f).read_text()
        o=organic(raw)
        print(f"\n=== {f} ({kind} {'OFF' if f==a else 'ON'}) {len(o)} organic")
        for h,tt in o[:12]: print(f"  {h} | {tt}")
