"""Finite rational checks for the double-angle extreme-index proof, b=19."""
from fractions import Fraction as Q
from functools import cmp_to_key
from collections import Counter

def add(a,b):
    return a[0]+b[0], a[1]+b[1]

def mul(n,a):
    return n*a[0], n*a[1]

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

# Coordinates with respect to 1, exp(i delta). All determinants are divided by sin(delta).
d = {0:(1,0), 1:(0,-1), -1:(-Q(10,9),1)}
for sign in [-1,1]:
    for k in range(1,21):
        d[sign*(k+1)] = add(mul(-Q(10,9),d[sign*k]),mul(-1,d[sign*(k-1)]))

def A(k):
    return d[k+2]

def B(k):
    return mul(-1,d[k+1])

def paths():
    L = [B(k) for k in range(0,19,3)]+[A(k) for k in range(1,19,3)]
    R = [A(k) for k in range(0,19,3)]+[B(k) for k in range(2,19,3)]
    T = [B(k) for k in range(1,19,3)]+[A(k) for k in range(2,19,3)]
    # Strictly clockwise from B_0 on L and from B_1 on T.
    assert all(det(B(0),v)<0 for v in L[1:])
    assert all(det(B(1),v)<0 for v in T[1:])
    assert all(det(d[3],v)<0 for v in T)
    assert all(det(d[3],v)>0 for v in R if v!=B(2))
    assert all(det(B(0),v)>0 for v in R if v!=A(18))
    assert det(B(0),A(18))<0
    assert det(B(0),add(add(B(2),B(5)),mul(9,A(18))))>0
    # In the five-index finish.
    assert all(det(A(4),v)>0 for v in [B(0),B(3),A(1)])
    assert [9*det(d[4],v) for v in [B(0),B(3),A(1),A(4),B(1),B(4)]] == [-Q(19,9),0,9,10,10,9]
    print('Path signs and projections verified.')

def cmp(a,b):
    def half(w):
        return w[1]<0 or (w[1]==0 and w[0]<0)
    if half(a)!=half(b):
        return int(half(a))-int(half(b))
    return -det(a,b)

def maximum(vectors):
    p = (0,0)
    area = 0
    for v in sorted((v for v in vectors if v!=(0,0)),key=cmp_to_key(cmp)):
        area += det(p,v)
        p = add(p,v)
    assert p==(0,0)
    return area # twice area, still in units of sin(delta)

BLOCK = 81*90*abs(det(d[0],d[3]))
assert BLOCK == 1710 == Q(190*171,19)

def caps():
    counts = Counter()
    gaps = []
    # The incoming supply r is the new bound on rho. Use all remaining
    # supply for axial path steps when no higher index is occupied.
    def gen(r,vs,profile):
        k = len(profile)
        if k:
            n = sum(h for rho,h in profile)
            m = maximum(vs+[mul(-9*r,d[3*k])])
            counts[k]+=1
            gaps.append((m-BLOCK*n,profile))
        if k<6:
            for rho in range(1,r+1):
                for h in range(1,rho+1):
                    p,q=9*h+rho,10*h-rho
                    terms=[mul(9*(rho-r),d[3*k]),mul(p,d[3*k+1]),mul(q,d[3*k+2])]
                    gen(rho-h,vs+terms,profile+((rho,h),))
    gen(8,[(72,0)],())
    assert list(counts.values())==[36,210,462,495,286,91]
    assert max(gaps)[0]==-144
    assert [p for g,p in gaps if g==-144]==[((4,1),),((5,1),)]
    print('Cap profiles by number of indices:', sorted(counts.items()))
    print('Largest maximum minus required doubled area:',max(gaps)[0])

def wedge():
    T=[(0,0),(190,0),(0,171)]
    for i in range(-10,-1):
        h=[det(d[i],v) for v in T]
        assert Q(190*171)/(max(h)-min(h))<=171
    bounds=[]
    for x in range(5):
        m=maximum([mul(81,d[1]), mul(71,d[2]),mul(-9,d[3]),(81+9*x,0),(-9*x,0)])
        assert m<BLOCK*8
        bounds.append(m)
    assert bounds==[7200,8658,10116,11574,13032]
    print('Chord bound verified. Wedge maxima:',bounds)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    paths()
    caps()
    wedge()
