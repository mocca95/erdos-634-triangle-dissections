"""Exact shape count for a word. Polynomial tuples are in ascending order."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
from math import gcd

INF = float("inf")
TIES = ((False,False),(True,False),(False,True),(True,True))
GAPS = ((-1,1,0),(0,-1,1))
OPEN = ((1,0,0),(1,1,-1))
ROWS = {
 (1,-1,0): (((1,),(1,),(0,1)),0,2),
 (2,-1,0): (((1,),(0,1),(-1,0,1)),1,2),
 (1,1,-1): (((1,0,-1),(0,2),(1,0,1)),0,1),
 (1,1,-2): (((1,0,-1),(1,2),(1,1,1)),Q(-1,2),1),
 (2,1,-1): (((0,1),(1,0,-1),(1,)),0,1),
 (2,2,-1): (((1,0,-1),(-1,2),(1,-1,1)),Q(1,2),1),
 (2,1,-2): (((1,0,-1),(0,2,0,-1),(1,)),0,1)
}


def trim(p):
    p=list(p)
    while p and not p[-1]:
        p.pop()
    return tuple(p)


def divpoly(p,q):
    a=list(p)
    res=[0]*max(0,len(p)-len(q)+1)
    for i in reversed(range(len(res))):
        x=res[i]=Q(a[i+len(q)-1],q[-1])
        for j,c in enumerate(q):
            a[i+j]-=c*x
    return trim(res),trim(a)


def common(p,q):
    while q:
        p,q=q,divpoly(p,q)[1]
    return tuple(Q(c,p[-1]) for c in p)


def val(p,x):
    r=0
    for v in reversed(p):
        r=r*x+v
    return r


def deriv(f):
    return tuple(i*c for i,c in enumerate(f) if i)


def side(f,x,sense):
    factor=1
    while f:
        v=val(f,x)
        if v:
            return factor if v>0 else -factor
        f=deriv(f)
        factor*=sense
    return 0


@lru_cache(None)
def sturm(f):
    seq=[f,deriv(f)]
    while seq[-1]:
        seq.append(tuple(-x for x in divpoly(*seq[-2:])[1]))
    return tuple(seq[:-1])


def count(f,l,r):
    def variations(x,s):
        u=[side(g,x,s) for g in sturm(f)]
        return sum(a!=b for a,b in zip(u,u[1:]))
    return variations(l,1)-variations(r,-1)


def in_interval(equal,positive,forbidden,left,right):
    # Adaptive bisection implements the same root tests as the uniform grid.
    if () in positive or () in forbidden:
        return 0
    f=()
    for g in equal:
        if g:
            f=common(f,g)
    if f:
        for g in forbidden:
            while len(h:=common(f,g))>1:
                f=divpoly(f,h)[0]
        if len(f)<2:
            return 0
    else:
        # Only bounded-degree, fixed-list strict conditions remain.
        f=(1,)
        for g in positive:
            result=[0]*(len(f)+len(g)-1)
            for i,a in enumerate(f):
                for j,b in enumerate(g):
                    result[i+j]+=a*b
            f=trim(result)
        def open_test(l,r):
            if all(side(g,l,1)>0 for g in positive) or all(side(g,r,-1)>0 for g in positive):
                return INF
            if count(f,l,r)<=1:
                return 0
            x=(l+r)/2
            return open_test(l,x) or open_test(x,r)
        return open_test(Q(left),Q(right))

    def test(l,r):
        n=count(f,l,r)
        if not n:
            return 0
        if n==1:
            for g in positive:
                if count(common(f,g),l,r):
                    return 0
            if all(not count(g,l,r) for g in positive):
                return int(all(val(g,(l+r)/2)>0 for g in positive))
        mid=(l+r)/2
        ok=int(not val(f,mid) and all(val(g,mid)>0 for g in positive))
        return test(l,mid)+test(mid,r)+ok
    return test(Q(left),Q(right))


@lru_cache(None)
def cyclo(d):
    p=(-1,)+(0,)*(d-1)+(1,)
    for i in range(1,d):
        if d%i==0:
            p,r=divpoly(p,cyclo(i))
            assert not r
    return p


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def cross(x,y):
    a,b,c=x
    d,e,f=y
    return b*f-c*e,c*d-a*f,a*e-b*d


def primitive(p):
    g=gcd(*p)
    if not g:return (0,0,0)
    if next(c for c in p if c)<0:g=-g
    return tuple(c//g for c in p)


def cone(equal,positive,forbidden):
    # Scale strict inequalities to >=1, then eliminate using positive combinations.
    rows=[p+(0,) for q in equal for p in (q,tuple(-c for c in q))]
    rows.extend(p+(-1,) for p in positive)
    for _ in range(3):
        above=[p for p in rows if p[0]>0]
        below=[p for p in rows if p[0]<0]
        rows=[p[1:] for p in rows if not p[0]]+[
            tuple(a[0]*y-b[0]*x for x,y in zip(a[1:],b[1:]))
            for a in above for b in below]
        rows=list(set(rows))
    if any(p[0]<0 for p in rows):
        return 0
    if not equal:
        return INF
    x=next(iter(equal))
    normal=next((c for y in equal if any(c:=cross(x,y))),None)
    if normal:
        return int(all(dot(normal,p)!=0 for p in forbidden))
    return INF if all(any(cross(x,p)) for p in forbidden) else 0


@lru_cache(8000)
def ratios(angle,length,exclude,e):
    """Inputs are sorted tuples of primitive nonzero rows up to sign."""
    equal=set(length)
    positive=set(OPEN)
    for tie,p in zip(TIES[e],GAPS):
        (equal if tie else positive).add(primitive(p) if tie else p)
    if equal.intersection(exclude):
        return 0
    if not angle:
        return cone(equal,positive,exclude)
    x=angle[0]
    normal=next((primitive(c) for y in angle if any(c:=cross(x,y))),None)
    if normal:
        if min(normal)<=0 or any(dot(normal,p) for p in angle):
            return 0
        if any((normal[i]==normal[i+1])!=tie or normal[i]>normal[i+1]
               for i,tie in enumerate(TIES[e])):
            return 0
        d=2*sum(normal)
        if d>66:return 0
        def zero(l):
            poly=[0]*d
            for i,c in zip(normal,l):
                poly[i]+=c
                poly[d-i]-=c
            return not divpoly(trim(poly),cyclo(d))[1]
        return int(all(map(zero,equal)) and not any(map(zero,exclude)))
    for perm in permutations(range(3)):
        u=tuple(x[i] for i in perm)
        for v in (u,tuple(-c for c in u)):
            if v in ROWS:
                triple,l,r=ROWS[v]
                def form(p):
                    poly=[0]*4
                    for i,g in zip(perm,triple):
                        for j,c in enumerate(g):
                            poly[j]+=c*p[i]
                    return trim(poly)
                return in_interval(*[set(map(form,s)) for s in (equal,positive,exclude)],l,r)
    return 0
