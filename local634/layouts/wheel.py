"""Finite two-centre layouts for double-angle tilings."""
from itertools import permutations,product,combinations
def rotations(L):return [L[i:]+L[:i] for i in range(len(L))]
S=rotations((1,-1,2,-2))+rotations((1,-2,2,-1))
P=[(i,-i,i,-i) for i in (-3,-2,-1,1,2,3)]
T=list(permutations((1,2,-3)))
Q=P+S
def half(A):
    return sum(A)==0 and sum(i<0 for i in A)==1
def whole(A):
    return sum(A)==0 and sum(i<0 for i in A)==2
def singles(q):
    """transition to next boundary spoke via one triangle"""
    yield (),q
    for t in T:
        if t[0]==-q:yield (t,),t[1]
def bridge(r,l,split):
    """yield sequence of face words. separated as pre, transition, post."""
    for pre,s in singles(r):
        if not split:
            if s==-l:yield pre,(),()
            continue
        for post,t in singles(l):
            post=tuple((y,x,z) for x,y,z in post)
            for q in Q:
                if q[0]==-s and q[1]==-t:yield pre,q,post
            for z in T:
                if half((s,t,z[0])):yield pre,z,post
def patterns():
    for A,B,C in product((q for q in Q if q[0]==1),(q for q in Q if q[0]==1),(q for q in Q if q[0]==-2)):
        for mask in ((1,1,0),(1,0,1),(0,1,1)):
            qs=(A,B,C)
            for gs in product(*(bridge(q[1],qs[(i+1)%3][-1],mask[i]) for i,q in enumerate(qs))):
                ang=[[],[]]
                layer=0
                for q,(pre,z,post) in zip(qs,gs):
                    ang[layer].append(q[2])
                    if pre:ang[layer].append(pre[0][2])
                    if z:
                        ang[layer].append(z[-1])
                        layer=1-layer
                        ang[layer].append(z[-2])
                    if post:ang[layer].append(post[0][2])
                if all(whole(U) for U in ang):yield qs,gs
if __name__=="__main__":
    for qs,gs in patterns():print(qs,gs)
from fractions import Fraction as F
import math
def rank(forms):
    return sum(len(x) for x in forms)
def equations(u,v,g,pattern):
    qs,gs,*others=pattern
    a,b,c=u*u,v*v-u*u,u*v
    span=g*v*b
    adj={1:(b,c),2:(a,b),3:(a,c)}
    opp={1:a,2:c,-3:b}
    vars={}
    checks=[]
    def term(f,d):
        name=len(vars)
        vars[name]=range(1,span//d+1)
        return Counter({name:f})
    def add(*terms):
        return Counter({i:sum(t[i] for t in terms) for i in set().union(*(t.keys() for t in terms))})
    def neg(t):return Counter({i:-x for i,x in t.items()})
    def shape(q):
        if q in P:
            x,y=adj[abs(q[0])]
            i=len(vars)
            t=term(1,1)
            vars[i]=sorted(set(range(x,span+1,x))|set(range(y,span+1,y)))
            s=term(1,1)
            vars[i+1]=vars[i]
            checks.append((i,x,y))
            return t,s,t,s
        elif q in S:
            k=term(1,v*b)
            i=len(vars)
            z=term(1,1)
            vars[i]=sorted({u*a+x*a+y*c for x in range(span//a+1) for y in range(span//c+1) if u*a+x*a+y*c<span})
            d=Counter({i-1:u*b})
            e=Counter({i-1:v*b})
            edges={frozenset((1,-1)):e,frozenset((2,-2)):d,frozenset((2,-1)):z,frozenset((1,-2)):add(z,d)}
            return tuple(edges[frozenset((q[k],q[(k+1)%4]))] for k in range(4))
        elif q in T:
            k=len(vars)
            term(1,max(a,b,c))
            return tuple(Counter({k:opp[q[(j+2)%3]]}) for j in range(3))
        else: raise ValueError(q)
    from collections import Counter
    eqs=[]
    centered=[]
    shapes=[shape(q) for q in qs]
    for i,(pre,z,post) in enumerate(gs):
        bd=[shapes[i][0],shapes[(i+1)%3][3]]
        start=shapes[i][1]
        for face,mid in [(q,False) for q in pre]+([(z,True)] if z else [])+[(q,False) for q in post]:
            edges=shape(face)
            eqs.append(add(start,neg(edges[-1])))
            if not mid or len(face)==4:
                bd.append(edges[0])
                start=edges[1]
            else:start=edges[0]
            if mid:centered.append(edges[-2])
        eqs.append(add(start,neg(shapes[(i+1)%3][2])))
        eqs.append(add(*bd,Counter({-1:-g*b*(u if i else v)})))
    if others:
        Z=shape(others[0])
        for i,E in enumerate(centered):eqs.append(add(E,neg(Z[i])))
    elif centered:
        assert len(centered)==2
        eqs.append(add(centered[0],neg(centered[1])))
    return vars,checks,eqs
def solve(u,v,g,pattern,debug=False):
    vars,checks,eqs=equations(u,v,g,pattern)
    A=[[F(eq[i]) for i in range(-1,len(vars))] for eq in eqs]
    r=0
    free=set(vars)
    pivots=[]
    for i in sorted(vars,key=lambda i:-len(vars[i])):
        j=next((k for k in range(r,len(A)) if A[k][i+1]),None)
        if j==None:continue
        row=[x/A[j][i+1] for x in A[j]]
        A[j]=A[r]
        A[r]=row
        for h,R in enumerate(A):
            if h!=r and R[i+1]:
                A[h]=[x-y*R[i+1] for x,y in zip(R,row)]
        r+=1;pivots.append(i);free.remove(i)
    if any(R[0] for R in A[r:]):return
    free=sorted(free,key=lambda i:len(vars[i]))
    data=[None]*len(vars)
    tests=[[] for i in range(len(free)+1)]
    for i,row in zip(pivots,A):
        k=max([0]+[l+1 for l,j in enumerate(free) if row[j+1]])
        d=math.lcm(*(x.denominator for x in row))
        tests[k].append((i,-int(d*row[0]),[(j,-int(row[j+1]*d)) for j in free if row[j+1]],{d*x:x for x in vars[i]}))
    if debug:print(free,[len(vars[k]) for k in free])
    def dfs(k):
        for i,c,terms,vals in tests[k]:
            x=c
            for j,f in terms:x+=f*data[j]
            if x not in vals:return
            data[i]=vals[x]
        if k==len(free):
            for i,x,y in checks:
                t,s=data[i:i+2]
                if (t%x or s%y) and (t%y or s%x):return
            yield tuple(data)
        else:
            i=free[k]
            for z in vars[i]:
                data[i]=z
                yield from dfs(k+1)
    yield from dfs(0)

def wheels():
    for A,B,C in product((q for q in Q if q[0]==1),(q for q in Q if q[0]==1),(q for q in Q if q[0]==-2)):
        qs=(A,B,C)
        for gs in product(*(bridge(q[1],qs[(i+1)%3][-1],True) for i,q in enumerate(qs))):
            a=[]
            for i,(q,(pre,z,post)) in enumerate(zip(qs,gs)):
                before=gs[i-1]
                ind=[q[2],z[-1],before[1][-2]]
                if pre:ind.append(pre[0][2])
                if before[2]:ind.append(before[2][0][2])
                rem=-sum(ind)
                if rem==0 or not whole(ind+[rem]):break
                a.append(rem)
            if tuple(a) in T:yield qs,gs,tuple(a)
