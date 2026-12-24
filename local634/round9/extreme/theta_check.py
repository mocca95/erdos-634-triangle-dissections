"""Finite rational direction and area checks for theta, b=19."""
from fractions import Fraction as Q
from collections import Counter
from check import add, mul, det, maximum

# Theta directions in the basis (1, exp(i delta)).
d = {0:(1,0), 1:(-Q(9,10),1)}
for k in range(1,21):
    d[k+1] = add(mul(-Q(9,10),d[k]),mul(-1,d[k-1]))

def A(k):
    return mul(-1,d[k+2])

def B(k):
    return d[k+1]

def paths():
    L = [A(k) for k in range(0,19,3)]+[B(k) for k in range(2,19,3)]
    R = [B(k) for k in range(0,19,3)]+[A(k) for k in range(1,19,3)]
    T = [B(k) for k in range(1,19,3)]+[A(k) for k in range(2,19,3)]
    assert all(det(A(0),v)<0 for v in L[1:])
    assert all(det(A(0),v)>0 for v in R)
    assert all(det(d[3],v)<0 for v in T)
    assert all(det(d[3],v)>0 for v in R if v!=A(1))
    assert det(A(0),A(2))<0
    assert all(det(d[4],v)>0 for v in T if v!=A(2))
    assert det(d[2],A(2))==Q(9,10) and det(d[2],B(4))==-Q(19,100)
    print('Theta projections verified.')

def caps():
    counts = Counter()
    survivors = []
    def gen(r,vs,profile):
        k = len(profile)
        if k:
            n = sum(h for rho,h in profile)
            m = maximum(vs+[mul(-10*r,d[3*k])])
            counts[k]+=1
            if m>=1710*n:
                survivors.append((profile,m-1710*n))
        if k<6:
            for rho in range(1,r+1):
                for h in range(1,rho+1):
                    p,q=10*h-rho,9*h+rho
                    terms=[mul(10*(rho-r),d[3*k]),mul(p,d[3*k+1]),mul(q,d[3*k+2])]
                    gen(rho-h,vs+terms,profile+((rho,h),))
    gen(8,[(80,0)],())
    assert not survivors
    print('Theta cap profiles by length:',sorted(counts.items()))
    for u in range(191):
        m=maximum([mul(90,d[1]), mul(100,d[2]),(100+u,0),(-u,0)])
        assert m==9000+180*u
    print('Theta wedge maximum verified for 0 <= u <= 190.')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    paths()
    caps()
