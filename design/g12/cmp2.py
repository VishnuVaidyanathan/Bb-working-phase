# compare the list model (model.py) with the exact compressed run, snapshot by snapshot
import random,sys,re,collections
from blk2 import run
from model import step,show
TAILS={' 1 11 01^2 2 11 01':2,' 1 11 01^2 1 1':1,' 1 11 01':0}
def parse(line):
    s=line.split('|G|')[1].strip()
    if '[' in s: return ('BIG',s)
    for tail in TAILS:
        if s.endswith(tail): s=s[:-len(tail)]; break
    else: return ('TAIL',s)
    s=s.replace('11 01','M'); ex=[]
    for t in s.split():
        m=re.fullmatch(r'00\^(\d+)',t)
        if m: ex+=['_']*int(m.group(1))
        elif t in('M','_') or t.isdigit(): ex.append(t)
        else: return ('TAIL',s)
    if not ex or ex[-1]!='_' or (len(ex)>1 and ex[-2] not in('_','M')): return ('TAIL',s)
    ex=ex[:-1]; res=[]; last='start'
    for t in ex:
        if t=='_':
            if last in('_','M'): res.append(0)
            last='_'
        elif t=='M': res.append('M'); last='M'
        else: res.append(int(t)); last='n'
    return res
def step2(cur):
    if len(cur)>=3 and cur[2]!='M' and cur[1]!='M' and cur[2]>=1 and cur[1]>=2 and (len(cur)==3 or cur[3]!='M'):
        q=cur[2]; return [(cur[0]+5)*2**q-5,cur[1],0]+cur[3:]
    return step(cur)
ALL=[]
if __name__=='__main__':
    random.seed(int(sys.argv[1])); n=int(sys.argv[2]); tot=0; cats=collections.Counter(); ex={}
    for it in range(n):
        st=[5]
        for _ in range(random.randint(1,4)): st+=[random.choice([2,4,4,4,6]),random.choice([0,0,1,1,2,3])]
        tk='_ '+' _ '.join(map(str,st))+' T'
        ev,_=run(tk,80,2,maxmac=150000)
        cur=parse(ev[0])
        for k in range(1,len(ev)):
            if ev[k].startswith('HALT'): cats['halt']+=1; break
            real=parse(ev[k])
            if real and real[0] in('TAIL','BIG'): cats['stop:'+real[0]]+=1; break
            pred=step2(cur); tot+=1
            if pred!=real:
                c='silent' if pred is None else ('1M' if any(cur[i]==1 and cur[i+1]=='M' for i in range(len(cur)-1)) else 'zero-u' if 0 in cur else 'other')
                cats['diff:'+c]+=1; ex.setdefault(c,(show(cur),show(real),show(pred) if pred else None)); ALL.append((show(cur),show(real)))
                cur=real; continue
            cur=real
    print('snapshots',tot,dict(cats))
    for c,(a,b,p) in ex.items(): print(' ',c,'\n    from',a,'\n    real',b,'\n    pred',p)

    import re
    sh=lambda t: re.sub(r'\d{12,}','C',t)
    seen=set()
    for a,b in ALL:
        k=sh(a)
        if k not in seen: seen.add(k); print('  ',sh(a).ljust(44),'->',sh(b))
