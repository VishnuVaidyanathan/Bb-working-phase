import sys,subprocess
# one.py "tokens" [events] [seconds] : tokens: n -> (10)^n, _ -> 00, M -> 1101, T -> real tail, else raw cells
TAIL='00001011010110101101'
def build(s):
    out=''
    for k in s.split():
        if k=='_': out+='00'
        elif k=='M': out+='1101'
        elif k=='T': out+=TAIL
        elif k.startswith('r'): out+=k[1:]
        else: out+='10'*int(k)
    return out
def tok(R):
    pr=[R[j:j+2] for j in range(0,len(R),2)]; res=[]
    for x in pr:
        if res and res[-1][0]==x: res[-1][1]+=1
        else: res.append([x,1])
    return ' '.join(('%d'%b if a=='10' else ('_' if (a,b)==('00',1) else '%s^%d'%(a,b) if b>1 else a)) for a,b in res)
def run(s,ev=2,sec=5,mode=0):
    try: o=subprocess.run(['./h','100000000000','1001010',build(s),str(mode)],capture_output=True,text=True,timeout=sec).stdout
    except subprocess.TimeoutExpired as e: o=(e.stdout or b'').decode() if isinstance(e.stdout,bytes) else (e.stdout or '')
    res=[]
    for line in o.splitlines()[:ev]:
        f=line.split()
        res.append(line if f[0] in('HALT','EDGE','LIMIT') else f[1]+' '+tok(f[-1]))
    return res
if __name__=='__main__':
    for r in run(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2,float(sys.argv[3]) if len(sys.argv)>3 else 5): print(r)
