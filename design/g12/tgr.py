import random,sys
import blk
from gruns import M2
def run(tokens,nev,groups,maxmac):
    m0=blk.from_tokens(tokens); m=M2(m0.L,m0.R,m0.s,m0.d) if groups else m0
    out=[m.show()]
    while len(out)<nev and m.macros<maxmac:
        if groups and m.at_event(): m.fold()
        m.step()
        if m.halt: out.append('HALT ones %s'%m.ones()); break
        if m.at_event(): out.append(m.show())
    return out,m
random.seed(3); bad=0; tot=0
tapes=["_ 5 _ 4 _ r0000101101000000","_ 1 _ 4 _ r0000101101000000","_ 3 _ 4 _ 1 r0000101101000000","_ 5 _ 4 _ T","_ 5 _ 4 _ _ 4 _ T","_ 1 _ 3 M 4 M r0101 _ r0101101","_ 1 _ 3 M 7 M r0101 _ r0101101"]
for it in range(12):
    st=[random.choice([1,3,5])]
    for _ in range(random.randint(1,3)): st+=[random.choice([2,4,6]),random.choice([0,1,2])]
    tapes.append('_ '+' _ '.join(map(str,st))+' T')
for tk in tapes:
    a,ma=run(tk,2500,False,3000000); b,mb=run(tk,2500,True,3000000)
    n=min(len(a),len(b)); tot+=n
    if a[:n]!=b[:n]:
        bad+=1; i=[x==y for x,y in zip(a,b)].index(False); print('DIFF',tk,'at event',i); print('  exact',a[i][:200]); print('  group',b[i][:200])
    print(tk[:44].ljust(44),'events',n,'macro exact',ma.macros,'macro grouped',mb.macros)
print('events compared',tot,'bad',bad)
