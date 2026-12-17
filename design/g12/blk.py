# Exact block simulator of G12 (blocks of 2 cells, chain jumps), with optional layer shortcuts.
# Tape: left and right lists of [block, count], nearest block to the head at the END of each list.
import sys
T='1RB1RG_1RC0LB_1LD1LB_1RE0LC_1RZ0RF_0RG1RD_1RA1RF'.split('_')
INF=float('inf')
_mc={}
def macro(s,b,d):
    k=(s,b,d)
    if k in _mc: return _mc[k]
    cells=[int(b[0]),int(b[1])]; p=0 if d=='R' else 1; n=0
    while 0<=p<=1:
        c=cells[p]; w=T[s][3*c:3*c+3]; n+=1
        if w[2]=='Z': _mc[k]=('H',cells,p,n); return _mc[k]
        cells[p]=int(w[0]); p+=1 if w[1]=='R' else -1; s=ord(w[2])-65
        if n>200: _mc[k]=('LOOP',); return _mc[k]
    _mc[k]=(str(cells[0])+str(cells[1]), s, 'R' if p==2 else 'L', n); return _mc[k]
def push(side,b,n):
    if side and side[-1][0]==b: side[-1][1]+=n
    else: side.append([b,n])
class M:
    def __init__(self,left,right,s=6,d='R'):
        self.L=[list(x) for x in left]; self.R=[list(x) for x in right]; self.s=s; self.d=d; self.steps=0; self.halt=None; self.macros=0
    def pop(self,side):
        if not side: return ['00',INF]
        return side.pop()
    def step(self):
        fr=self.R if self.d=='R' else self.L; bk=self.L if self.d=='R' else self.R
        b,n=self.pop(fr)
        r=macro(self.s,b,self.d); self.macros+=1
        if r[0]=='H':
            self.steps=None if self.steps is None else self.steps+r[3]; cells=r[1]; cells[r[2]]=1   # halting transition writes 1
            if n>1 and n!=INF: fr.append([b,n-1])
            push(fr,str(cells[0])+str(cells[1]),1); self.halt=True; return
        if r[0]=='LOOP': raise Exception('macro loop')
        b2,s2,d2,k=r
        if d2==self.d and s2==self.s:
            if n==INF: raise Exception('runs off to infinity')
            push(bk,b2,n); self.steps=None if self.steps is None or isinstance(n,object) and not isinstance(n,int) else self.steps+k*n
        else:
            if n!=INF and n>1: fr.append([b,n-1])
            self.steps=None if self.steps is None else self.steps+k
            if d2==self.d: push(bk,b2,1)
            else: push(fr,b2,1)
            self.s=s2; self.d=d2
    def strip(self):
        while self.L and self.L[0][0]=='00': self.L.pop(0)
        while self.R and self.R[0][0]=='00': self.R.pop(0)
    def at_event(self):
        # G about to read a 0 moving right, at a block boundary
        if self.s!=6 or self.d!='R': return False
        nb=self.R[-1][0] if self.R else '00'
        return nb[0]=='0'
    def show(self):
        self.strip()
        g=lambda n: str(n) if isinstance(n,int) else '['+str(n)+']'
        f=lambda side: ' '.join((g(n) if b=='10' else ('_' if (b,n)==('00',1) else '%s^%s'%(b,g(n)) if n>1 else b)) for b,n in side)
        return f(self.L)+'  |G|  '+f(self.R[::-1])
    def ones(self):
        return sum(n*(int(b[0])+int(b[1])) for b,n in self.L+self.R)
def from_tokens(s):
    TAIL=[['00',2],['10',1],['11',1],['01',2],['10',2],['11',1],['01',1]]
    right=[]
    for k in s.split():
        if k=='_': push(right,'00',1)
        elif k=='M': push(right,'11',1); push(right,'01',1)
        elif k=='T':
            for b,n in TAIL: push(right,b,n)
        elif k.startswith('r'):
            c=k[1:]
            if len(c)%2: c+='0'
            for i in range(0,len(c),2): push(right,c[i:i+2],1)
        elif int(k)>0: push(right,'10',int(k))
    return M([['01',1],['00',1],['10',2]], right[::-1])
if __name__=='__main__':
    m=from_tokens(sys.argv[1]); n=int(sys.argv[2])
    print(0,m.show()); ev=0
    while ev<n and not m.halt:
        m.step()
        if m.halt: print('HALT step',m.steps,'ones',m.ones()); break
        if m.at_event(): ev+=1; print(m.steps,m.show())
