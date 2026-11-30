import subprocess,re,hashlib,sys
P="1RB0LC_1LC1RA_1RE0LD_0RB0LG_1RF0RC_1LG1RZ_0LC1RB"; D="0123456789abcd"
LIM=int(sys.argv[1]); ONLY=int(sys.argv[2]) if len(sys.argv)>2 else None
def canon(l):
    bits=[]
    for tok in l.split(": ",1)[1].split():
        m=re.match(r"([01]{2})(?:\^(\d+))?$",tok)
        if m: bits.append(m.group(1)*int(m.group(2) or 1))
    return hashlib.md5("".join(bits).strip("0").encode()).hexdigest()
def run(t):
    try: o=subprocess.run(["timeout","60","./fold2",t,"1",str(LIM),"-100","0"],capture_output=True,text=True).stdout.split("\n")
    except Exception as e: return [],"ERR",0
    seq=[]
    for l in o:
        if ": " in l and l[0].isdigit():
            c=canon(l)
            if not seq or seq[-1]!=c: seq.append(c)
    last=[x.split() for x in o if x and x[0].isupper()]
    if not last: return seq,"TIMEOUT",0
    f=last[-1]; return seq,f[0],float(f[f.index("log10")+2])
base,br,bl=run(P); N=len(base); print("base: doublings",N,br,"log10 steps",bl,flush=True)
out=[]
for w in range(14):
    if w==11 or (ONLY is not None and w!=ONLY): continue
    i=(w//2)*7+(w%2)*3; same=[];alive=[];res={}
    for b in "01":
        for m in "LR":
            for s in "ABCDEFG":
                v=b+m+s
                if P[i:i+3]==v: continue
                seq,r,lg=run(P[:i]+v+P[i+3:]); res[r]=res.get(r,0)+1
                if seq[:N]==base and len(seq)>=N: same.append(v)
                elif r=="END" and lg>=bl-2: alive.append((v,lg))
    print("digit",D[w],"orig",P[i:i+3],"| same:",same,"| other but fast:",alive,"|",res,flush=True)
