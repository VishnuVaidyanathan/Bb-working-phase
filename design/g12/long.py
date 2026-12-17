# long run of the real boot list with all layers; logs every change of the tail and a heartbeat
import re,sys,time,collections
import blk2
from blk2 import *
from lin import ATOMS
def shp(m):
    s=m.show().split('|G|')[1]
    s=re.sub(r'\[[^\]]*\]','B',s); s=re.sub(r'\d{7,}','B',s)
    return s.strip()
m=from_tokens("_ 5 _ 4 _ 4 _ 4 _ 4 _ 4 _ 2 T"); lp=Loops(); mt=Meta(); last=None; ev=0; t0=time.time(); beat=0
log=open(sys.argv[1],'w')
def note(tag):
    log.write('%s | t=%ds macro=%d events=%d meta=%d atoms=%d | %s\n'%(tag,time.time()-t0,m.macros,ev,len(mt.jumps),len(ATOMS),shp(m)[:400])); log.flush()
while time.time()-t0<float(sys.argv[2]):
    if m.at_event():
        base=is_base(m) and m.L[2][1]==2
        if base:
            ev+=1
            s=shp(m); tail=re.sub(r'^.*B','',s)[-70:]
            if tail!=last: note('TAIL'); last=tail
        if mt.check(m): continue
        if layer3(m): continue
        if layer2(m): continue
        if layer1(m): continue
    m.step()
    if m.halt: note('HALT'); log.write('ones: %s\n'%m.ones()); break
    lp.check(m)
    if m.macros-beat>=200000: beat=m.macros; note('beat')
note('END')
log.write(str(collections.Counter((f,j) for f,j,k in mt.jumps))+'\n')
for k,v in list(ATOMS.items())[-12:]: log.write('  %s = %s\n'%(k,v[:300]))
log.close()
