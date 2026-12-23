"""Generate finite cyclic arrangements of elementary tiled regions."""
from fans import *
from collections import Counter
from functools import lru_cache
def wedgeq(u,v):
    """d=1 only"""
    if v!=u+1:return {}
    a=u*u;c=u*v;b=u+v
    options={}
    for q,r in [((-3,2,-2,101,2),(a,1,a-u,1,u)),((-3,1,-1,102,1),(c,1,c-u,1,u))]:
        for qs,es in [(q,r),(q[:1]+q[:0:-1],r[::-1])]:
            for x,y in zip(rotations(qs),rotations(es)):
                options[x]=tuple(h*b for h in y)
    return options
def ax(i):
    return i if -5<i<=5 else 0 if i==flat else i-100
def mult(i):
    return int(i<0 or i>100)
def addang(A):return sum(map(ax,A)),sum(map(mult,A))
def rem(A):
    i,j=addang(A)
    return (-i,2-j)
def val(pair):
    i,j=pair
    if j==1:return i if i<0 else flat if i==0 else i+100
    if j==0 and i>0:return i
def isext(target,A):return addang(A)==addang((target,))
def generate(u,v,split,outer=(1,1,-2),wedges=True,forced=()):
    shapes=T+Q+list(wedgeq(u,v) if wedges else {})
    words=[]
    C=len(outer)
    for q in shapes:
        for i in (1,2):
            if i>=len(q): continue
            n=len(q)-i
            if any(k>100 for k in q[:n]):continue
            if not all(x in outer for x in q[1:n-1]):continue
            words.append((q,n))
            if i==1:
                words.append((q+(flat,),n))
                words.append((q[:-1]+(flat,)+q[-1:],n))
    def seq(i,q,n):
        ext=q[1:n-1]
        if i+len(ext)>C or outer[i:i+len(ext)]!=ext:return
        return i+len(ext)
    cache={}
    def dfs(W,corner,used,A,by):
        # A = pending endpoint angles on boundary
        if used==split and False:
            fin=by[0]+by[-1] if split else by[0]
            if split<=2 and rem(fin)!=(0,0):return
            if split>=3 and val(rem(fin)) not in (1,2,-3,-1,-2,3):return
        idx=(corner,used,A)
        if idx not in cache:
            cand=[]
            for q,n in words:
                if used+len(q)-n-1>split:continue
                if n==1:
                    if addang(A+(q[0],))[1]<=1:cand.append((q,n,corner,corner))
                else:
                    for j in (corner,corner+1):
                        if j>C:continue
                        ang=flat if j==corner else outer[corner]
                        if isext(ang,A+(q[0],)):
                            r=seq(j,q,n)
                            if r is not None:cand.append((q,n,j,r))
            cache[idx]=cand
        if corner==C and used==split and isext(flat,A+(W[0][0][0],)):
            fin=by[0]+by[-1] if split else by[0]
            if split<=2 and rem(fin)!=(0,0):return
            if split>=3:
                cent=tuple(val(rem(X)) for X in [by[0]+by[-1]]+by[1:-1])
                if forced:
                    if cent!=forced:return
                elif cent not in (T if split==3 else Q):return
            else:cent=None
            yield tuple(W),cent
        for q,n,j,r in cache[idx]:
            nxt=used+len(q)-n-1
            X=by[-1]+[q[-1]]
            if nxt>used:
                if used and ((split<=2 and rem(X)!=(0,0)) or (split>=3 and val(rem(X)) not in (-1,1,-2,2,-3,3,101,102))):continue
                if forced and used and val(rem(X))!=forced[used]:continue
                chain=by[:-1]+[X,[q[-2]]]
            else:chain=by[:-1]+[X]
            if addang(chain[-1])[1]>2:continue
            yield from dfs(W+[(q,n,j)],r,nxt,A+(q[0],) if n==1 else (q[n-1],),chain)
    for q,n in words:
        if n<3 or len(q)-n-1>split:continue
        r=seq(0,q,n)
        if r is not None:yield from dfs([(q,n,0)],r,len(q)-n-1,(q[n-1],),[[x] for x in q[n:][::-1]])
if __name__=="__main__":
    for d in (1,4):
        for outer in [(1,1,-2),(1,1,-1,-1)]:
            for split in (0,2,3):
                L=list(generate(9,9+d,split,outer))
                print(d,outer,split,len(L),sum(any(any(j>100 for j in q) for q,n,i in p[0]) for p in L))
def equations(u,v,g,pattern):
    words,cent,*misc=pattern
    trap=bool(misc)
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
        if q in wedgeq(u,v):
            return tuple(Counter({-1:width}) for width in wedgeq(u,v)[q])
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
    bd=[[] for i in range(4 if trap else 3)]
    k=0
    for (q,n,t),edges in zip(words,new):
        e,f=edges[-1],edges[n-1]
        if len(q)==n+2:
            if q[-1]==flat:e=add(e,neg(centered[k]))
            if q[-2]==flat:f=add(f,neg(centered[k]))
            k+=1
        starts.append(e)
        outgoing.append(f)
        for j in range(n-1):bd[t+j-1].append(edges[j])
    if trap:
        m=(v-1)//(v-u)
        x=len(vars)
        vars[x]=range(m,g+1)
        vars[x+1]=range(1,g-m+1)
        for i,L in enumerate(bd):
            target=[Counter({x:v*b,x+1:v*b}),Counter({x:u*b}),Counter({x+1:v*b}),Counter({x:u*b})][i]
            eqs.append(add(*L,neg(target)))
    else:
        for i,L in enumerate(bd):
            eqs.append(add(*L,Counter({-1:-g*b*(u if i else v)})))
    for i,E in enumerate(starts):
        eqs.append(add(E,neg(outgoing[i-1])))
    return vars,checks,eqs
def solve(u,v,g,pattern,debug=False):
    vars,checks,eqs=equations(u,v,g,pattern)
    for _ in range(2):
        for eq in eqs:
            t=eq[-1]
            U=[(k,w) for k,w in eq.items() if k>=0 and w]
            if not U and t:return
            if len(U)==1:
                k,w=U[0]
                if t%w or -t//w not in vars[k]:return
                vars[k]=[-t//w]
            elif len(U)==2:
                (i,c),(j,d)=U
                z={d*x:x for x in vars[j]}
                h=[x for x in vars[i] if -t-c*x in z]
                if not h:return
                vars[i]=h
                vars[j]=sorted(z[-t-c*x] for x in h)
            else:
                lo=t+sum(min(vars[k][0]*w,vars[k][-1]*w) for k,w in U)
                hi=t+sum(max(vars[k][0]*w,vars[k][-1]*w) for k,w in U)
                if lo>0 or hi<0:return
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
            if len(pattern)==2 or data[-1]+data[-2]<=g:yield tuple(data)
        else:
            i=free[k]
            for z in vars[i]:
                data[i]=z
                yield from dfs(k+1)
    yield from dfs(0)
