"""Finite exact algebra checks for UNIFIED, TRIPOD, FOUR_MORE and CHILD.
No numerical comparisons of trigonometric functions. This is not a tiling search.
"""
from fractions import Fraction as R
from math import gcd


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(a,k):
    return tuple(x*k for x in a)


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def check_vectors(f):
    e=f-1
    L=f+e
    # Basis 1,w with w = exp(-i delta), w+1/w=e/f.
    w={0:(R(1),R(0)),1:(R(0),R(1))}
    for j in range(2,7):
        w[j]=add(scale(w[j-1],R(e,f)),scale(w[j-2],-1))
    for j in range(-1,-6,-1):
        w[j]=add(scale(w[j+1],R(e,f)),scale(w[j+2],-1))

    def vec(p):
        s,k=p
        return scale(w[k],s)

    def coordinates(axes,direction):
        p,q=[scale(vec(d),f) for d in axes]
        t=scale(vec(direction),L)
        return det(t,q)/det(p,q),det(p,t)/det(p,q)

    # Each row has a pair of axes and the two steps with positive heights f,e.
    rows=[
        (((1,0),(-1,-3)),(1,-1),(1,-2)),    # X → Y, j = -3
        (((-1,0),(1,3)),(-1,1),(-1,2)),     # Y → X, j = 0
        (((1,-1),(-1,2)),(1,0),(1,1)),      # X → O, j = -1
        (((-1,1),(1,-2)),(-1,0),(-1,-1)),  # Y → O, j = -2
        (((1,1),(-1,4)),(1,2),(1,3)),      # O → Y, j = 1
        (((1,2),(-1,-1)),(1,1),(1,0)),     # E bands, j = -1
        (((-1,2),(1,5)),(-1,3),(-1,4)),    # E bands, j = 2
    ]
    for axes,left,right in rows:
        assert coordinates(axes,left)==(-e,f)
        assert coordinates(axes,right)==(-f,e)
    for i,j in [(0,1),(3,4),(5,6)]:
        for direction in [(1,k) for k in range(-3,6)]:
            assert coordinates(rows[i][0],direction)[1]==coordinates(rows[j][0],direction)[1]
    # The normalized terminal H1 strip area used in FOUR_MORE.
    for h in range(1,L):
        s=R(h)-R(1,e)
        n=R(L*L,e*e)+2*L*s*(e-1+R(f,e))+L*s*s
        assert n==L*(h*h+2*e*h-2+R(2,e))
        assert (n<=L*L*h)==(h==1)
        if h==1:
            assert n+2*L*s==L*L*h
    for m in range(1,e):
        assert [(a,b) for a in range(L+1) for b in range(L+1) if e*a+f*b==L*m-e]==[(m-1,m)]
        assert (f*m)%e
        assert f*(e-2)+L==e*f-1
    # CHILD, both extremal pentagons.
    for a,c in ((e,f),(f,e)):
        vertices=[(0,0),(0,L),(c,c),((L-1)*a,c),(L*a,0)]
        assert sum(det(p,q) for p,q in zip(vertices,vertices[1:]+vertices[:1]))==-2*L*e*f
        assert (L+(L-1)*a-c+L*a)*f==L*2*f*a
        assert {(c,c-L),(a,-c)}=={(f,-e),(e,-f)}
    # All nearest possible displacement residues.
    assert min(abs(k)+abs(2-k) for k in range(-2*L,2*L) if (k-1-f)%L==0)==2*e


def check_polynomial(e,f):
    L=e+f
    for u,v,eps in [(e,f,1)]+([(f,e,-1)] if f<2*e else []):
        def coeffs(a,b):
            return v*a,v*b-u*a,v*a-u*b,v*b
        b=f*f-e*e
        assert coeffs(eps*v,eps*u)==(eps*v*v,0,b,eps*u*v)
        assert coeffs(eps*u,eps*v)==(eps*u*v,b,0,eps*v*v)
        for p,q in [(1,-2),(-2,1),(0,1)]:
            H=coeffs(p,q)
            assert H[1]-H[2]==L*(q-p)
        assert (u*pow(v,-1,L))%L==L-1


if __name__=="__main__":
    for f in range(3,55):
        check_vectors(f)
    for f in range(2,201):
        for e in range(1,f):
            if gcd(e,f)==1:
                check_polynomial(e,f)
    print("Exact algebra passed: theta f=3..54, both current polynomials for coprime e<f<=200.")
