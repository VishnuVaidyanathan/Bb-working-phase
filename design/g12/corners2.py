import sys,re
import corners
def fold2(w):
    out=[];i=0
    units=[('47525332','L'),('ad','R'),('b69','J'),('47','s')]
    while i<len(w):
        for u,nm in units:
            n=0
            while w.startswith(u,i+n*len(u)): n+=1
            if n>=1:
                out.append('%s^%d'%(nm,n) if n>1 else nm); i+=n*len(u); break
        else:
            out.append(w[i]); i+=1
    return ' '.join(out)
corners.fold=lambda w:w
seen={}
for tk in sys.argv[2:]:
    for cur,w in corners.run(tk,int(sys.argv[1])):
        f=fold2(w.replace(' ','')); key=re.sub(r'\^\d+','^n',f)
        if key not in seen: seen[key]=(cur,f,1)
        else: seen[key]=(seen[key][0],seen[key][1],seen[key][2]+1)
for key,(cur,f,n) in seen.items():
    print('%4d x  %-70s first at: %s'%(n,key,cur[:70]))
