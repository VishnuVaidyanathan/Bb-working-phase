# Wall-and-fuel model of Pavel Kropitz's Nov 2026 champion, read from the tape at the start of each doubling.
# State: walls W[0..j] (widths of 11-runs) and fuel blocks X[0..j-1] (lengths of 01-runs):  11 01 W0 X0 W1 X1 ... X(j-1) Wj 01 11 A>
def step(W,X):
    W=W[:];X=X[:]
    if W[-1]>=3:                      # lay a new fuel block of 8
        if X[-1]<=4: return None
        X[-1]-=4; k=W[-1]; W[-1]=2; X.append(8); W.append(k-2); return W,X
    if len(X)<2: return None
    S=W[-2]; X[-2]-=4; X[-1]=2*X[-1]+8; W[-2]=2; W[-1]=S-1
    if X[-2]==0:
        del X[-2]; w=W.pop(-2); W[-2]+=w
    elif X[-2]<0: return None
    return W,X
def show(W,X):
    return " ".join("w%d %d"%(W[i],X[i]) for i in range(len(X)))+" w%d"%W[-1]
if __name__=="__main__":
    import sys,re
    real=[]
    for l in sys.stdin:
        t=l.split(': ',1)[1].split()
        if t[:2]!=['11','01'] or t[-3:]!=['01','11','A>']: continue
        out=[]
        for x in t[2:-3]:
            m=re.match(r'(11|01)(?:\^(\d+))?$',x); out.append(('w' if m.group(1)=='11' else '')+(m.group(2) or '1'))
        real.append(" ".join(out))
    real=real[real.index("w2 8 w7"):]
    W,X=[2,7],[8]; ok=0
    for r in real:
        if show(W,X)!=r: print("MISMATCH",show(W,X),"|",r); break
        ok+=1; n=step(W,X)
        if n is None: print("model stops at",show(W,X)); break
        W,X=n
    print("lines matched:",ok,"of",len(real))
