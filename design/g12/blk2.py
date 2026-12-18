# Block simulator + layer shortcuts.  LAYERS = how many layers are compressed (0 = none).
import sys
from blk import M,from_tokens,push,INF
from lin import Lin,atom,big,ATOMS,divfloor
LIMIT_BITS=4000
def Dq(c,q):
    "D applied q times to c, D(x)=2x+5:  2^q (c+5) - 5"
    if not big(c) and not big(q) and q<=LIMIT_BITS: return (c+5)*2**q-5
    return 2*atom('half of (D^[%s](%s) + 5)'%(q,c))-5
def is_base(m):  # left side is 1 00 (10)^a
    L=m.L
    return len(L)==3 and L[0]==['01',1] and L[1]==['00',1] and L[2][0]=='10'
def layer1(m):
    "drain: a | n, rest  ->  a+2n | 0, rest"
    R=m.R
    if not is_base(m) or len(R)<3: return False
    if R[-1]!=['00',1] or R[-2][0]!='10' or R[-3][0]!='00': return False
    n=R[-2][1]; a=m.L[2][1]
    m.L[2][1]=a+2*n
    R.pop(); R.pop(); R[-1][1]+=1
    if m.steps is not None and not big(n) and not big(a): m.steps+=n*(6*a+18)+6*n*(n-1)
    else: m.steps=None
    return True
def layer2(m):
    "pour repeated: 2 | c1, p, q, rest -> 2 | D^q(c1), p, 0, rest   (q>=1, p>=2)"
    R=m.R
    if not is_base(m) or m.L[2][1]!=2 or len(R)<7: return False
    pat=[R[-i][0] for i in range(1,8)]
    if pat!=['00','10','00','10','00','10','00']: return False
    if R[-1][1]!=1 or R[-3][1]!=1 or R[-5][1]!=1: return False
    c1,p,q=R[-2][1],R[-4][1],R[-6][1]
    if not p>=2: return False
    R[-2][1]=Dq(c1,q)
    w=R[-7]; del R[-6]; del R[-5]      # remove q and its wall
    w[1]+=1                             # p 00 q 00^k -> p 00^(k+1)
    m.steps=None
    return True
def E(p,q):
    "one reset: (p,q) -> (2*D^(q+1)(5)+4, p-2) = (40*2^q-6, p-2)"
    return 2*Dq(5,q+1)+4, p-2
def layer3(m):
    "reset repeated: 2 | 5, p, q, u, v, rest -> 2 | 5, E^(v-1)(p,q), u, 1, rest   (q>=1, v>=2)"
    R=m.R
    if not is_base(m) or m.L[2][1]!=2 or len(R)<11: return False
    pat=[R[-i][0] for i in range(1,12)]
    if pat!=['00','10','00','10','00','10','00','10','00','10','00']: return False
    if any(R[-i][1]!=1 for i in (1,3,5,7,9)): return False
    c1,p,q,u,v=R[-2][1],R[-4][1],R[-6][1],R[-8][1],R[-10][1]
    if c1!=5 or not v>=2 or not p>=4 or not q>=1: return False
    k=v-1
    if not big(k) and k<=50:
        for _ in range(k): p,q=E(p,q)
    else:
        P=2*atom('half of (first of E^[%s](%s, %s) + 6)'%(k,p,q))-6; Q=2*atom('half of (second of E^[%s](%s, %s) + 8)'%(k,p,q))-8; p,q=P,Q
    R[-4][1]=p; R[-6][1]=q; R[-10][1]=1
    m.steps=None
    return True
class Loops:
    "generic linear loop jump: same state/direction/tape shape seen three times with the same change in the counts"
    def __init__(self): self.seen={}; self.jumps=0
    def check(self,m):
        sig=(m.s,m.d,tuple(b for b,_ in m.L),tuple(b for b,_ in m.R))
        cnt=[n for _,n in m.L]+[n for _,n in m.R]
        old=self.seen.get(sig)
        if old is None:
            if len(self.seen)>300000: self.seen.clear()
            self.seen[sig]=(cnt,None); return False
        pc,pd=old
        d=[x-y for x,y in zip(cnt,pc)]
        if pd is not None and d==pd and any((not isinstance(x,int)) or x!=0 for x in d):
            neg=[(c,x) for c,x in zip(cnt,d) if isinstance(x,int) and x<0]
            if neg and all(isinstance(x,int) for x in d):
                ks=[]
                for c,x in neg:
                    if big(c):
                        if (-x)&(-x-1)==0: ks.append(divfloor(c-6,-x))
                        else: ks=[]; break
                    else: ks.append((c-6)//(-x))
                if ks:
                    k=ks[0]
                    for z in ks[1:]:
                        if z<k: k=z
                else:
                    k=None   # every shrinking count is beyond writing: cannot jump by a plain number
                if k is not None and k>=2:
                    runs=m.L+m.R
                    for r,x in zip(runs,d):
                        if x!=0: r[1]=r[1]+k*x
                    m.steps=None; self.jumps+=1; return True
        self.seen[sig]=(cnt,d); return False
SMALL=10**6
def par(n):
    if big(n):
        return 'e' if n.c%2==0 else 'o'
    return 'e' if n%2==0 else 'o'
def shape(m):
    "tape shape at a drain start: small counts exact, huge counts as B with parity"
    out=[]
    for b,n in m.R[::-1]:
        if (b=='10' or isinstance(b,tuple)) and (big(n) or n>SMALL): out.append((b,'B'+par(n)))
        else: out.append((b,n))
    return out
class Meta:
    "layer k in general: same shape three times, one count going down by 1, everything to its right unchanged"
    def __init__(self): self.h={}; self.jumps=[]; self.fn={}
    def check(self,m):
        if not (is_base(m) and m.L[2][1]==2): return False
        R=m.R[::-1]
        if len(R)<4 or R[1][0]!='10' or R[1][1]!=5: return False
        sh=shape(m); hit=None
        for j in range(3,len(R)):
            if R[j][0]!='10' and not isinstance(R[j][0],tuple): continue
            v=R[j][1]
            key=(j,tuple(sh[:j]),tuple((b,str(n)) for b,n in R[j+1:]))
            old=self.h.get(key)
            streak=0
            if old is not None and old[0]-v==1: streak=old[1]+1
            self.h[key]=(v,streak)
            if streak>=2 and hit is None and v>=5 and any(isinstance(x[1],str) for x in sh[:j]): hit=(j,key)
        if hit is None: return False
        j,key=hit; v=R[j][1]; keep=3 if isinstance(R[j][0],tuple) else 1; k=v-keep
        fid=self.fn.setdefault((j,tuple(sh[:j])),len(self.fn)+1)
        args=[str(R[i][1]) for i in range(j) if isinstance(sh[i][1],str)]
        ren={}
        for i in range(j):
            if isinstance(sh[i][1],str):
                n=R[i][1]
                if big(n):
                    a={}
                    for nm,cf in n.a.items():
                        if nm not in ren: ren[nm]=list(atom('what %s becomes after BLOCK%d^[%s]'%(nm,fid,k)).a)[0]
                        a[ren[nm]]=cf
                    R[i][1]=Lin(a,n.c)
                else:
                    R[i][1]=2*atom('part %d of BLOCK%d^[%s]'%(i,fid,k))+(n%2)
        R[j][1]=keep
        m.R=R[::-1]; m.steps=None
        for kk in [kk for kk in self.h if kk[0]<=j]: del self.h[kk]
        self.jumps.append((fid,j,str(k)))
        return True
def run(tokens,nev,layers=2,maxmac=2000000,only_base2=True,quiet=False):
    m=from_tokens(tokens); out=[]; ev=0; lp=Loops(); mt=Meta(); run.meta=mt
    def rec():
        if not only_base2 or (is_base(m) and m.L[2][1]==2): out.append(m.show())
    rec()
    while len(out)<nev and m.macros<maxmac:
        if m.at_event():
            if layers>=4 and mt.check(m): rec(); continue
            if layers>=3 and layer3(m): rec(); continue
            if layers>=2 and layer2(m): rec(); continue
            if layers>=1 and layer1(m): continue
        m.step()
        if m.halt: out.append('HALT ones %s'%m.ones()); break
        if layers>=1: lp.check(m)
        if m.at_event(): rec()
    return out,m
if __name__=='__main__':
    out,m=run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 2)
    for o in out: print(o[:int(sys.argv[4]) if len(sys.argv)>4 else 400])
    for k,v in ATOMS.items(): print('  ',k,'=',v)
