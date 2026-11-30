import subprocess,re,sys
from model import step,show
P="1RB0LC_1LC1RA_1RE0LD_0RB0LG_1RF0RC_1LG1RZ_0LC1RB"
def tape(W,X):
    t=["11","01"]
    for i in range(len(X)): t+=["11^%d"%W[i],"01^%d"%X[i]]
    t+=["11^%d"%W[-1],"01","11"]; return " ".join(t)
def real(W,X,lim=20000000):
    o=subprocess.run(["./fold2",P,"0",str(lim),"1","99999999",tape(W,X)],capture_output=True,text=True).stdout.split("\n")
    seq=[];last=o[-2]
    for l in o:
        if not l.endswith("A> "): continue
        t=l.split(': ',1)[1].split()
        if t[:2]!=['11','01'] or t[-3:]!=['01','11','A>']: seq.append("? "+l[:80]); continue
        out=[]
        for x in t[2:-3]:
            m=re.match(r'(11|01)(?:\^(\d+))?$',x); out.append(('w' if m.group(1)=='11' else '')+(m.group(2) or '1'))
        s=" ".join(out)
        if not seq or seq[-1]!=s: seq.append(s)
    return seq,last
tests=[([2,3],[8]),([2,5],[12]),([2,1],[8]),([2,2,1],[8,8]),([4,2,1],[8,8]),([2,3],[4]),([2,2,1],[4,8]),([2,4,1],[8,8]),([6,1],[8]),([2,7],[16])]
for W,X in tests:
    seq,last=real(W,X)
    w,x=W,X;n=0;stop=None
    while n<len(seq):
        nx=step(w,x)
        if nx is None: stop=show(w,x);break
        w,x=nx
        if n>=len(seq) or show(w,x)!=seq[n]: 
            print("  DIFF at",n,"model",show(w,x),"| real",seq[n] if n<len(seq) else None);break
        n+=1
    print(show(W,X),"-> matched",n,"real lines",len(seq),"| model stop:",stop,"| real next:",seq[n:n+2],"|",last[:60])
