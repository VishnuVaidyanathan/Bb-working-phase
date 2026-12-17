# Number model of G12 at "drain start" events. State: list [c1, x2, x3, ...], items are ints or 'M'. Tail not modelled (returns None when it would be touched).
def tick(lst,i):
    # tick the pair (lst[i], lst[i+1]); returns False if outside the list
    if i+1>=len(lst): return False
    u,v=lst[i],lst[i+1]
    if v=='M' or u=='M': return False
    if v>=1: lst[i+1]=v-1
    else:
        lst[i]=u-1; lst[i+1]='M'
    return True
def step(st):
    st=list(st); c1=st[0]
    if len(st)<3: return None
    x3=st[2]
    if x3!='M':
        if st[1]=='M': return None
        st[0]=2*c1+5
        if not tick(st,1): return None
        return st
    # x3 is M: count the run of (number, M) pairs
    i=1; ps=[]
    while i+1<len(st) and st[i]!='M' and st[i+1]=='M':
        ps.append(st[i]); i+=2
    rest=st[i:]
    if not tick(rest,0): return None
    return [5]+[4]*(len(ps)-1)+[2*c1+4]+[p-1 for p in ps]+rest
def show(st): return ' '.join('M' if x=='M' else str(x) for x in st)
