import re,sys,unicodedata
M={'α':'a','β':'b','γ':'g','δ':'d','ε':'e','ζ':'z','η':'h','θ':'q','ι':'i','κ':'k','λ':'l','μ':'m','ν':'n','ξ':'c','ο':'o','π':'p','ρ':'r','σ':'s','ς':'s','τ':'t','υ':'u','φ':'f','χ':'x','ψ':'y','ω':'w','ϝ':'v','Ω':'V'}
PLAIN=set(M)
def is_plain(w):
    core=w.replace('#3','')
    letters=[ch for ch in core if ch.isalpha()]
    return bool(letters) and all(ch in PLAIN for ch in letters)
def is_greek(w):
    return any(unicodedata.combining(c) for c in unicodedata.normalize('NFD',w)) and any('Ͱ'<=c<='῿' for c in w)
def dec(w):
    w=w.replace('#3','q')
    return ''.join(M.get(c,c) for c in w)
def line(l):
    if l.startswith('==='): return l
    toks=re.split(r'(\s+)',l)
    words=[i for i,t in enumerate(toks) if t.strip()]
    out=list(toks)
    for k,i in enumerate(words):
        t=toks[i]
        if not is_plain(t): continue
        prev=toks[words[k-1]] if k>0 else None
        nxt=toks[words[k+1]] if k+1<len(words) else None
        if (prev and is_greek(prev)) and (nxt is None or is_greek(nxt)): continue
        if (nxt and is_greek(nxt)) and prev is None: continue
        out[i]=dec(t)
    return ''.join(out)
src=open(sys.argv[1]).read().split('\n')
a,b=int(sys.argv[2]),int(sys.argv[3])
for n in range(a-1,b): src[n]=line(src[n])
open(sys.argv[4],'w').write('\n'.join(src))
