import sys,subprocess,re
from one import build,tok
def ltok(L):
    # left side read from its left end: 1 00 then units
    assert L.startswith('100'),L
    s=L[3:]; out=[]; i=0
    while i<len(s):
        if s.startswith('111011',i): out.append('X'); i+=6
        elif s.startswith('10',i):
            n=0
            while s.startswith('10',i) and not s.startswith('111011',i): n+=1; i+=2
            out.append(str(n))
        elif s.startswith('00',i): out.append('_'); i+=2
        else: out.append('?'+s[i:]); break
    return ' '.join(out)
def rounds(s,n,sec=20):
    try: o=subprocess.run(['./h','100000000000','1001010',build(s),'1'],capture_output=True,text=True,timeout=sec).stdout
    except subprocess.TimeoutExpired as e: o=e.stdout.decode() if isinstance(e.stdout,bytes) else (e.stdout or '')
    res=[]
    for line in o.splitlines()[:n]:
        f=line.split()
        if f[0] in('HALT','EDGE','LIMIT'): res.append(line);continue
        L=f[2] if len(f)>3 else ''; R=f[-1]
        res.append('%9s  %s  |G|  %s'%(f[1],ltok(L),tok(R)))
    return res
if __name__=='__main__':
    skip=int(sys.argv[3]) if len(sys.argv)>3 else 0
    prev=None
    for r in rounds(sys.argv[1],int(sys.argv[2]))[skip:]: print(r)
