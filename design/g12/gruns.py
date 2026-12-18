# Groups: a counted repeat of a short sequence of runs, e.g. (00 10^3 11 10 11)^n, kept as ONE tape entry.
# Entry forms on a side:  [blk, n]   or   [('G', ((blk,cnt),...)), n]   (group given in left-to-right tape order)
from blk import M, macro, push, INF
from lin import big
class _Exit(Exception): pass
class _Fail(Exception): pass
class _Scratch(M):
    def pop(self,side):
        if not side:
            fr=self.R if self.d=='R' else self.L
            if side is fr and self.d==self.d0: raise _Exit()
            raise _Fail()
        return side.pop()
_cc={}
def cross(s,d,g):
    "cross one copy of group g (tape order) in state s moving d; returns (s2, out group in tape order) or None"
    k=(s,d,g)
    if k in _cc: return _cc[k]
    sc=_Scratch([],[],s,d); sc.d0=d
    if d=='L': sc.L=[list(x) for x in g]
    else: sc.R=[list(x) for x in g][::-1]
    res=None
    try:
        for _ in range(400):
            sc.step()
            if sc.halt: break
    except _Exit:
        if sc.d==d:
            out=sc.R[::-1] if d=='L' else sc.L
            res=(sc.s,tuple((b,n) for b,n in out))
    except _Fail: res=None
    except Exception: res=None
    _cc[k]=res; return res
def isg(e): return isinstance(e[0],tuple)
def fold_tape_order(items):
    "items in tape order; make/extend group entries"
    changed=True
    while changed:
        changed=False
        # absorb a plain copy next to an existing group, merge equal neighbours
        i=0
        while i<len(items):
            e=items[i]
            if isg(e):
                g=e[0][1]; k=len(g)
                nxt=items[i+1:i+1+k]
                if len(nxt)==k and all((not isg(x)) and not big(x[1]) and (x[0],x[1])==y for x,y in zip(nxt,g)):
                    e[1]+=1; del items[i+1:i+1+k]; changed=True; continue
                prv=items[i-k:i] if i>=k else []
                if len(prv)==k and all((not isg(x)) and not big(x[1]) and (x[0],x[1])==y for x,y in zip(prv,g)):
                    e[1]+=1; del items[i-k:i]; i-=k; changed=True; continue
                if i+1<len(items) and isg(items[i+1]) and items[i+1][0]==e[0]:
                    e[1]+=items[i+1][1]; del items[i+1]; changed=True; continue
            i+=1
        # create a group from three equal copies in a row
        made=False
        for k in (2,3,4,5,6):
            i=0
            while i+3*k<=len(items):
                grp=items[i:i+k]
                if all((not isg(x)) and (not big(x[1])) and x[1]!=INF for x in grp):
                    key=[(x[0],x[1]) for x in grp]
                    if [(x[0],x[1]) for x in items[i+k:i+2*k]]==key and [(x[0],x[1]) for x in items[i+2*k:i+3*k]]==key and not any(isg(x) for x in items[i+k:i+3*k]):
                        items[i:i+3*k]=[[('G',tuple(key)),3]]; made=True; changed=True; break
                i+=1
            if made: break
    return items
_cx={}
def cross_ctx(s,d,g,C):
    "cross one copy of g with the runs C (list order of the back side, nearest the head last) behind the head. Returns F (list order) such that back side C -> F + C, or None"
    k=(s,d,g,C)
    if k in _cx: return _cx[k]
    sc=_Scratch([],[],s,d); sc.d0=d
    if d=='L': sc.L=[list(x) for x in g]; sc.R=[list(x) for x in C]; back=sc.R
    else: sc.R=[list(x) for x in g][::-1]; sc.L=[list(x) for x in C]; back=sc.L
    res=None
    try:
        for _ in range(600):
            sc.step()
            if sc.halt: break
    except _Exit:
        if sc.d==d and sc.s==s:
            back=sc.R if d=='L' else sc.L
            bt=tuple((b,n) for b,n in back); j=len(C)
            if len(bt)>j and bt[-j:]==C: res=bt[:-j]
    except _Fail: res=None
    except Exception: res=None
    _cx[k]=res; return res
class M2(M):
    def fold(self):
        self.L=fold_tape_order(self.L)
        self.R=fold_tape_order(self.R[::-1])[::-1]
    def step(self):
        fr=self.R if self.d=='R' else self.L; bk=self.L if self.d=='R' else self.R
        if fr and isg(fr[-1]):
            e=fr[-1]; g=e[0][1]; n=e[1]
            r=cross(self.s,self.d,g)
            if r is not None and r[0]==self.s:
                fr.pop(); bk.append([('G',r[1]),n]); self.steps=None; self.macros+=1
                return
            # with a little context behind the head
            if n>=2:
                for j in range(1,9):
                    if j>len(bk): break
                    tail=bk[-j:]
                    if any(isg(x) or big(x[1]) or x[1]==INF for x in tail): break
                    C=tuple((b,c) for b,c in tail)
                    F=cross_ctx(self.s,self.d,g,C)
                    if F:
                        Ft=F if self.d=='R' else F[::-1]
                        del bk[-j:]
                        fr.pop()
                        bk.append([('G',tuple(Ft)),n])
                        for b,c in C: bk.append([b,c])
                        self.steps=None; self.macros+=1
                        return
            # unroll one copy
            fr.pop()
            if n>1: fr.append([e[0],n-1])
            runs=g if self.d=='L' else g[::-1]
            for b,c in runs: push(fr,b,c)
        M.step(self)
        if self.macros%64==0 and len(self.L)+len(self.R)>40: self.fold()
    def flat(self,side_tape_order):
        out=[]
        for e in side_tape_order:
            if isg(e):
                for _ in range(e[1] if not big(e[1]) else 1):
                    for b,c in e[0][1]: push(out,b,c)
            else: push(out,e[0],e[1])
        return out
    def show(self):
        # expanded view (only for small group counts)
        L=self.flat(self.L); R=self.flat(self.R[::-1])
        while L and L[0][0]=='00': L.pop(0)
        while R and R[-1][0]=='00': R.pop()
        g=lambda n: str(n) if isinstance(n,int) else '['+str(n)+']'
        f=lambda side: ' '.join((g(n) if b=='10' else ('_' if (b,n)==('00',1) else '%s^%s'%(b,g(n)) if n>1 else b)) for b,n in side)
        return f(L)+'  |G|  '+f(R)
    def ones(self):
        t=0
        for e in self.L+self.R:
            if isg(e): t+=e[1]*sum(c*(int(b[0])+int(b[1])) for b,c in e[0][1])
            else: t+=e[1]*(int(e[0][0])+int(e[0][1]))
        return t
def _at_event(self):
    if self.s!=6 or self.d!='R': return False
    if not self.R: return True
    e=self.R[-1]
    nb=e[0][1][0][0] if isg(e) else e[0]
    return nb[0]=='0'
M2.at_event=_at_event
