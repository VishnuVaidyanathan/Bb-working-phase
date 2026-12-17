import sys,re
from one import build,tok
from rounds import ltok
T='1RB1RG_1RC0LB_1LD1LB_1RE0LC_1RZ0RF_0RG1RD_1RA1RF'.split('_')
D='0123456789abcd'
def fold(w):
    # drags as counted units; everything else is a corner
    out=[];i=0
    units=['47','ad','b69','532','3']
    while i<len(w):
        for u in units:
            n=0
            while w.startswith(u,i+n*len(u)): n+=1
            if n>=2 or (n==1 and u in('47','ad')):
                out.append('(%s)^%d'%(u,n) if n>1 else '(%s)'%u); i+=n*len(u); break
        else:
            out.append(w[i]); i+=1
    return ' '.join(out)
def run(tokens,nev):
    R=build(tokens); L='1001010'
    tape={}; 
    for k,ch in enumerate(L): tape[k-len(L)]=int(ch)
    for k,ch in enumerate(R): tape[k]=int(ch)
    p=0;s=6;w='';ev=0;res=[]
    def snap():
        nz=[x for x in tape if tape[x]]; lo=min(nz); hi=max(nz+[p])
        Ls=''.join(str(tape.get(x,0)) for x in range(lo,p)); Rs=''.join(str(tape.get(x,0)) for x in range(p,hi+1))
        return ltok(Ls)+' | '+tok(Rs)
    cur=snap()
    for i in range(3000000):
        c=tape.get(p,0)
        if s==6 and c==0 and w:
            res.append((cur,fold(w))); w=''; cur=snap(); ev+=1
            if ev>=nev: break
        w+=D[2*s+c]; x=T[s][3*c:3*c+3]
        if x[2]=='Z': res.append((cur,fold(w)+' HALT')); break
        tape[p]=int(x[0]); p+=1 if x[1]=='R' else -1; s=ord(x[2])-65
    return res
if __name__=='__main__':
    for cur,w in run(sys.argv[1],int(sys.argv[2])):
        print(cur[:int(sys.argv[3]) if len(sys.argv)>3 else 60]); print('      ',w)
