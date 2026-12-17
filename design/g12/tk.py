import sys,re
for line in sys.stdin:
    f=line.split()
    if len(f)<3: print(line.strip()); continue
    R=f[2]; pr=[R[j:j+2] for j in range(0,len(R),2)]; res=[]
    for x in pr:
        if res and res[-1][0]==x: res[-1][1]+=1
        else: res.append([x,1])
    print(f[0],f[1],' '.join(('%d'%b if a=='10' else ('_' if (a,b)==('00',1) else '%s^%d'%(a,b) if b>1 else a)) for a,b in res))
