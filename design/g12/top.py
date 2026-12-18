# watch the row of fresh 4s being used: log each time its count changes
import sys,time,pickle,re
import lin
from blk2 import *
from gruns import M2,isg
from go import load,view
m=load(sys.argv[1]); lp=Loops(); lpE=Loops(); mt=Meta(); t0=time.time(); T=float(sys.argv[2]); ev=0
def rowcount():
    for e in m.R:
        if isg(e) and e[0][1]==(('00',1),('10',4)): return e[1]
    return None
n0=rowcount(); last=n0; out=open(sys.argv[3],'w')
out.write('start row=%s\n'%n0)
while time.time()-t0<T:
    if m.at_event():
        m.fold(); ev+=1
        r=rowcount()
        if r is not None and last is not None and not (r==last):
            v=view(m); out.write('t=%d macro=%d ev=%d meta=%d used=%s entriesR=%d | %s\n'%(time.time()-t0,m.macros,ev,len(mt.jumps),n0-r,len(m.R),v[:330])); out.flush(); last=r
        if lpE.check(m): continue
        if mt.check(m):
            if isinstance(m.R[::-1][mt.jumps[-1][1]][0],tuple): out.write('ROWJUMP t=%d macro=%d k=%s | %s\n'%(time.time()-t0,m.macros,mt.jumps[-1][2],view(m)[:500])); out.flush()
            continue
        if layer3(m): continue
        if layer2(m): continue
        if layer1(m): continue
    m.step()
    if m.halt: out.write('HALT\n'); break
    lp.check(m)
out.write('END t=%d macro=%d ev=%d meta=%d | %s\n'%(time.time()-t0,m.macros,ev,len(mt.jumps),view(m)[:400])); out.close()
pickle.dump((m.L,m.R,m.s,m.d,lin.ATOMS,m.macros),open('ck_top.pkl','wb'))
