import sys,subprocess
from one import build,tok
s=sys.argv[1]; n=int(sys.argv[2])
o=subprocess.run(['./h','3000000','1001010',build(s),'1'],capture_output=True,text=True).stdout
for line in o.splitlines()[:n]:
    f=line.split()
    if f[0] in('HALT','EDGE','LIMIT'): print(line);continue
    L=f[2] if len(f)>3 else ''; R=f[-1]
    # left side: tokenise from the head outward (reverse), pairs
    Lr=L[::-1]; lt=tok(Lr)
    print('%7s | %s   [G]   %s'%(f[1], L if len(L)<40 else '...'+L[-36:], tok(R)))
