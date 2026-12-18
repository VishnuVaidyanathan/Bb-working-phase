# continue from a saved machine with groups + all layers; log compactly
import re,sys,time,pickle,collections
import lin
from blk2 import *
from gruns import M2,isg
def load(f):
    L,R,s,d,at,mac=pickle.load(open(f,'rb')); lin.ATOMS.clear(); lin.ATOMS.update(at)
    m=M2(L,R,s,d); m.steps=None; m.macros=mac; return m
def comp(side):
    out=[]
    for e in side:
        if isg(e): out.append('('+' '.join(('%s' if b=='10' else b+'^%s')%c if b!='00' or c>1 else '_' for b,c in e[0][1])+')^%s'%(e[1] if not big(e[1]) and e[1]<10**7 else 'B'))
        else:
            b,n=e; nn=n if not big(n) and n<10**7 else 'B'
            out.append(str(nn) if b=='10' else ('_' if (b,n)==('00',1) else '%s^%s'%(b,nn)))
    return ' '.join(out)
def view(m): return comp(m.L)+'  |%s%s|  '%('ABCDEFG'[m.s],m.d)+comp(m.R[::-1])
if __name__=='__main__':
    m=load(sys.argv[1]); lp=Loops(); lpE=Loops(); mt=Meta(); t0=time.time(); T=float(sys.argv[2]); W=int(sys.argv[3]); beat=m.macros; ev=0; lastlen=None
    log=open(sys.argv[4],'w') if len(sys.argv)>4 else sys.stdout
    def note(tag):
        v=view(m); log.write('%s t=%d macro=%d ev=%d loops=%d meta=%d | %s\n'%(tag,time.time()-t0,m.macros,ev,lp.jumps,len(mt.jumps),v if len(v)<=W else v[:W//2]+' ... '+v[-W//2:])); log.flush()
    note('start')
    while time.time()-t0<T:
        if m.at_event():
            m.fold(); ev+=1
            if lpE.check(m): note('EVENTJUMP'); continue
            if mt.check(m): continue
            if layer3(m): continue
            if layer2(m): continue
            if layer1(m): continue
        m.step()
        if m.halt: note('HALT'); log.write('ones: %s\n'%str(m.ones())[:2000]); break
        lp.check(m)
        if m.macros-beat>=int(sys.argv[5]) if len(sys.argv)>5 else 200000: beat=m.macros; note('beat')
    note('END')
    pickle.dump((m.L,m.R,m.s,m.d,lin.ATOMS,m.macros),open('ck_end.pkl','wb'))
