"""Small independent check of the four word recurrences, with lazy seams.

At its first use every new seam is installed and lengths of its upper
letters are chosen only as they are consumed. The other moves can be
commuted past this seam because they have disjoint support. The test
keeps all seams simultaneously through to the end and tests for a
common real zero only then. It uses no partial angle restrictions.
"""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import permutations
from math import isqrt
from sys import argv

rows=(
    ((5,7,17),((0,1,0),(1,0,-1),(1,0,0)),(0,1)),
    ((3,7,6),((1,0,0),(-1,0,1),(0,1,0)),(1,2)),
    ((7,9,8),((1,0,-1),(1,2,0),(1,1,1)),(Q(-1,2),1)),
    ((7,8,30),((1,0,-1),(-1,2,0),(1,-1,1)),(Q(1,2),1)),
)
def add(a,b):
    return tuple(i+j for i,j in zip(a,b))
def sub(a,b):
    return tuple(i-j for i,j in zip(a,b))

@lru_cache(None)
def valid(polys,interval):
    nonzero=[z for z in polys if any(z)]
    if not nonzero:
        return True
    c,b,a=nonzero[0]
    L,U=interval
    if a==0:
        if b==0: return False
        candidates=[Q(-c,b)]
    else:
        d=b*b-4*a*c
        if d<0: return False
        r=isqrt(d)
        if r*r==d:
            candidates=[Q(-b+r,2*a),Q(-b-r,2*a)]
        else:
            if any((u*a,v*a)!=(c*w,b*w) for u,v,w in nonzero):
                return False
            # Irreducible quadratic, so no rational endpoint can be a root.
            t=Q(-b,2*a)
            def f(x): return c+x*(b+a*x)
            return L<t<U or f(L)*f(U)<0
    return any(L<x<U and all(u+x*(v+w*x)==0 for u,v,w in nonzero) for x in candidates)

def aggregate(polys):
    return tuple(sum(A[i]*A[k-i] for A in polys for i in range(3) if 0<=k-i<=2) for k in range(5))

def test(row,N):
    angles,sides,interval=row
    K=sum(angles)
    out=[set() for _ in range(N+1)]
    count=0
    # Tiles t counted directly, ignoring grade throughout.
    # Letters (code,index). Nonnegative index is the pending seam,
    # 0 is free initial bank. Negative index gives a spent side type.
    def place(t,r,w,S):
        nonlocal count
        count+=1
        left=N-t
        if all(z<0 for d,z in w):
            j=w[0][0]
            if j>r and w[-1][0]==0 and all(l>=q and l in (0,j) for (l,_),(q,_) in zip(w,w[1:])):
                if valid(S,interval):
                    out[t].add(aggregate(S))
        if left==0: return
        f=sum(z>=0 for d,z in w)
        if f>2*left: return

        # A first-use bank containing index i can be represented by
        # deleting one spent same-direction block [a,b) and leaving
        # k fresh slots on its left and h fresh slots on its right.
        def one(a,b,poly,k,h,needed):
            if poly is None:
                z=w[a][1]
                if z==0: return (),(),S
                return (),(),S[:z-1]+(sub(S[z-1],sides[needed]),)+S[z:]
            fresh=(w[a][0],len(S)+1)
            return (fresh,)*k,(fresh,)*h,S+(sub(poly,sides[needed]),)

        for i,(d,z) in enumerate(w):
            choices=[]
            if z>=0: choices.append((i+1,None))
            else:
                cost=(0,0,0)
                for j in range(i,len(w)):
                    e,y=w[j]
                    if e!=d or y>=0: break
                    cost=add(cost,sides[-y-1])
                    choices.append((j+1,cost))
            for j,cost in choices:
                for a,b,c in permutations(range(3)):
                    u=d-angles[b]
                    v=d+angles[a]
                    if 0<=u and v<K:
                        for k in range(left if cost is not None else 1):
                            for h in range(left-k if cost is not None else 1):
                                L,R,T=one(i,j,cost,k,h,c)
                                place(t+1,r,w[:i]+L+((v,-1-b),(u,-1-a))+R+w[j:],T)
                    if j==len(w) or w[j][0]!=d+angles[a]+angles[b]: continue
                    e,y=w[j]
                    for k in range(left if cost is not None else 1):
                        L,_,T=one(i,j,cost,k,0,a)
                        if y>=0:
                            U=T if y==0 else T[:y-1]+(sub(T[y-1],sides[b]),)+T[y:]
                            place(t+1,r,w[:i]+L+((d+angles[b],-1-c),)+w[j+1:],U)
                        else:
                            V=(0,0,0)
                            for q in range(j,len(w)):
                                e1,y1=w[q]
                                if e1!=e or y1>=0: break
                                V=add(V,sides[-1-y1])
                                for h in range(left):
                                    U=T+(sub(V,sides[b]),)
                                    R=((e,len(U)),)*h
                                    place(t+1,r,w[:i]+L+((d+angles[b],-1-c),)+R+w[q+1:],U)
    for r in range(1,K-1):
        for m in range(1,N+1): place(0,r,((r,0),)*m,())
    return count, [len(O) for O in out[1:]],out[1:]
if __name__=='__main__':
    for row in rows:
        print(row[0],*test(row,int(argv[1])),flush=True)
