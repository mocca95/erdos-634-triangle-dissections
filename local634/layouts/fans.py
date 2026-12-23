"""Finite stars, allowing one shared central seam or inner triangle and T junctions there."""
from wheel import *
flat=-99
def complete(A):
    return sum(i for i in A if i!=flat)==0 and sum(i<0 for i in A)==2
def rings(split=2):
    for A,B,C in product((q for q in Q if q[0]==1),(q for q in Q if q[0]==1),(q for q in Q if q[0]==-2)):
        qs=(A,B,C)
        for mask in product((0,1),repeat=3):
            if sum(mask)>split:continue
            for gs in product(*(bridge(q[1],qs[(i+1)%3][-1],mask[i]) for i,q in enumerate(qs))):
                words=[]
                for i,(q,(pre,z,post)) in enumerate(zip(qs,gs)):
                    words.append((q[-1:]+q[:-1],3,i))
                    for f in pre:words.append((f,2,i))
                    if z:words.append((z,len(z)-2,i))
                    for f in post:words.append((f,2,i))
                if split:
                    indices=[i for i,(q,n,t) in enumerate(words) if len(q)-n==1]
                    alts=combinations(indices,split-sum(mask))
                else:alts=[()]
                for ix in alts:
                    for side in product((0,1),repeat=len(ix)):
                        W=words.copy()
                        for i,j in zip(ix,side):
                            q,n,t=W[i]
                            W[i]=q[:n+j]+(flat,)+q[n+j:],n,t
                        by=[[] for i in range(max(split,1))]
                        cur=0
                        for q,n,t in W:
                            by[cur].append(q[-1])
                            if len(q)-n==2:
                                cur=(cur+1)%split
                                by[cur].append(q[-2])
                        if split<=2 and all(complete(A) for A in by):
                            yield tuple(W),None
                        if split==3:
                            r=tuple(-sum(x for x in A if x!=flat) for A in by)
                            if r in T and all(complete(A+[x]) for A,x in zip(by,r)):
                                yield tuple(W),r
if __name__=="__main__":
    for split in (0,2,3):
        data=list(rings(split))
        print(split,len(data))
        print(data[0])
def equations(u,v,g,pattern):
    words,cent=pattern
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
    centered=[None,None]
    if cent: centered=shape(cent)
    elif any(len(q)>n+1 for q,n,t in words): centered=[None]*2
    new=[]
    starts=[]
    outgoing=[]
    for q,n,t in words:
        new.append(shape(tuple(i for i in q if i!=flat)))
    k=0
    for (q,n,t),edges in zip(words,new):
        if len(q)==n+2:
            if flat not in q:
                if cent: eqs.append(add(edges[-2],neg(centered[k])))
                elif centered[0] is not None:eqs.append(add(edges[-2],neg(centered[0])))
                else:centered=[edges[-2]]*2
            k+=1
    if k==2 and centered[0] is None:centered=[term(1,1)]*2
    bd=[[] for i in range(3)]
    k=0
    for (q,n,t),edges in zip(words,new):
        e,f=edges[-1],edges[n-1]
        if len(q)==n+2:
            if q[-1]==flat:e=add(e,neg(centered[k]))
            if q[-2]==flat:f=add(f,neg(centered[k]))
            k+=1
        starts.append(e)
        outgoing.append(f)
        if n==3:
            bd[t-1].append(edges[0]);bd[t].append(edges[1])
        elif n==2:bd[t].append(edges[0])
    for i,L in enumerate(bd):
        eqs.append(add(*L,Counter({-1:-g*b*(u if i else v)})))
    for i,E in enumerate(starts):
        eqs.append(add(E,neg(outgoing[i-1])))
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
