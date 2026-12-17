import random,sys,re
from one import run
from model import step,show
random.seed(int(sys.argv[1])); n=int(sys.argv[2]); bad=0; tot=0; unk=0
def totok(st):
    return '_ '+' _ '.join(str(x) for x in st).replace(' _ M',' M').replace('M _ ','M ')+' T'
def parse(line):
    s=line.split(' ',1)[1]
    tail=' 1 11 01^2 2 11 01'
    if not s.endswith(tail): return ('TAIL',s)
    s=s[:-len(tail)].replace('11 01','M')
    ex=[]
    for t in s.split():
        m=re.fullmatch(r'00\^(\d+)',t)
        if m: ex+=['_']*int(m.group(1))
        elif t in('M','_') or t.isdigit(): ex.append(t)
        else: return ('TAIL',s)
    if ex[-1]!='_' or ex[-2] not in('_','M'): return ('TAIL',s)
    ex=ex[:-1]          # the tail's own wall
    res=[];last='start'
    for t in ex:
        if t=='_':
            if last in('_','M'): res.append(0)
            last='_'
        elif t=='M': res.append('M'); last='M'
        else: res.append(int(t)); last='n'
    return res
for it in range(n):
    npairs=random.randint(1,4)
    st=[5]
    for _ in range(npairs): st+=[random.choice([2,4,4,6]),random.choice([0,0,1,1,2,3])]
    ev=run(totok(st),40,3)
    cur=st
    for k in range(1,len(ev)):
        if ev[k].startswith(('HALT','EDGE','LIMIT')): break
        real=parse(ev[k]); pred=step(cur); tot+=1
        if pred is None: unk+=1; break
        if real!=pred:
            bad+=1
            if bad<=int(sys.argv[3]) : print('DIFF from',show(cur),'\n   real',real if real[0]=='TAIL' else show(real),'\n   pred',show(pred))
            break
        cur=real
print('checked',tot,'bad',bad,'model silent',unk)
