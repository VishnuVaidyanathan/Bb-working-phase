from fractions import Fraction
# Numbers that may be too big to write: integer + sum of coeff*atom, atoms are named huge positive numbers.
ATOMS={}   # name -> definition text
def atom(defn):
    name='N%d'%(len(ATOMS)+1); ATOMS[name]=defn; return Lin({name:1},0)
class Lin:
    __slots__=('a','c')
    def __init__(self,a,c): self.a=a; self.c=c
    @staticmethod
    def mk(a,c):
        a={k:v for k,v in a.items() if v!=0}
        return Lin(a,c) if a else c
    def __add__(self,o):
        if isinstance(o,Lin):
            a=dict(self.a)
            for k,v in o.a.items(): a[k]=a.get(k,0)+v
            return Lin.mk(a,self.c+o.c)
        return Lin.mk(self.a,self.c+o)
    __radd__=__add__
    def __neg__(self): return Lin.mk({k:-v for k,v in self.a.items()},-self.c)
    def __sub__(self,o): return self+(-o)
    def __rsub__(self,o): return (-self)+o
    def __mul__(self,o):
        return Lin.mk({k:v*o for k,v in self.a.items()},self.c*o)
    __rmul__=__mul__
    def _pos(self):
        # sign decided by the newest atom (each new atom dwarfs all earlier ones)
        k=max(self.a,key=lambda n:int(n[1:])); return self.a[k]>0
    def __gt__(self,o): d=self-o; return d>0 if isinstance(d,int) else d._pos()
    def __ge__(self,o): d=self-o; return d>=0 if isinstance(d,int) else d._pos()
    def __lt__(self,o): return not self>=o
    def __le__(self,o): return not self>o
    def __eq__(self,o):
        d=self-o; return isinstance(d,int) and d==0
    def __ne__(self,o): return not self==o
    def __hash__(self): return hash((tuple(sorted(self.a.items())),self.c))
    def __repr__(self):
        s=' + '.join(('%s*'%v if v!=1 else '')+k for k,v in sorted(self.a.items(),key=lambda kv:int(kv[0][1:])))
        return s+(' + %d'%self.c if self.c>0 else ' - %d'%-self.c if self.c<0 else '')
def big(x): return isinstance(x,Lin)

def divfloor(x,d):
    "floor(x/d) for d a small power of two, ASSUMING every atom is divisible by d (atoms are of the kind 5*2^q with q huge)"
    if not isinstance(x,Lin): return x//d
    return Lin.mk({k:Fraction(v,d) if Fraction(v,d).denominator!=1 else int(Fraction(v,d)) for k,v in x.a.items()}, x.c//d)
