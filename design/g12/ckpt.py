# run the boot list with all layers until the writing phase starts, then save the machine
import re,sys,time,pickle
import lin
from blk2 import *
m=from_tokens("_ 5 _ 4 _ 4 _ 4 _ 4 _ 4 _ 2 T"); lp=Loops(); mt=Meta(); ev=0; lastev=0; t0=time.time()
while True:
    if m.at_event():
        if is_base(m) and m.L[2][1]==2: ev+=1; lastev=m.macros
        if mt.check(m): continue
        if layer3(m): continue
        if layer2(m): continue
        if layer1(m): continue
    m.step()
    if m.halt: print('HALT'); break
    lp.check(m)
    if m.macros-lastev>30000: break
print('events',ev,'macro',m.macros,'t',int(time.time()-t0),'meta',len(mt.jumps),'atoms',len(lin.ATOMS))
pickle.dump((m.L,m.R,m.s,m.d,lin.ATOMS,m.macros),open(sys.argv[1],'wb'))
