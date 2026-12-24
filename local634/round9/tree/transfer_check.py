"""Finite regressions for the attachment identities. No tiling is inferred."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from phase_obstruction import profile


def polynomial(D, C, p):
    H = Counter()
    for j,c in C.items():
        for k,m in enumerate((D,19-D,D)):
            H[j+k] += c*m
    S = sum(C.values())
    h = sum(x for j,x in H.items() if (j-p)%3 == 0)
    W = h-D*S
    b = Counter()
    for j,x in H.items():
        k = (j-p)%3
        if k:
            b[j-k] -= x
    assert sum(b.values()) == W-19*S
    Z19 = sum((-1 if j%2 else 1)*x for j,x in b.items())
    z = -sum((-1 if j%2 else 1)*(C.get(j,0)+C.get(j+1,0))
             for j in range(-12,13) if (j-p)%3 == 0)
    assert Z19 == 19*z
    return h,W,z,{j:x for j,x in b.items() if x}


def phases():
    for j in [0,1]:
        for J,r,L in product(range(-3,4),range(1,19),range(-20,21)):
            Q = [100]
            d = [0]*19
            d[0] = 19*J-L
            d[(r if j==0 else -r)%19] = L
            for i in range(19):
                Q.append(Q[-1]+d[i]-J)
            assert Q.pop()==Q[0]
            P = [q+x for q,x in zip(Q,d)]
            assert min(P+Q)>=0
            assert sum(P+Q)==19*(P[0]+Q[0])-(2*r-19)*(-1)**j*L


def check():
    phases()
    for D,p in product((9,10),range(3)):
        for terms in product((-1,0,1), repeat=7):
            polynomial(D,dict(enumerate(terms,-3)),p)
        for M in range(1,37):
            for S in range(-(M//19),M//19+1):
                for W in range(-(10*M//19),10*M//19+1):
                    net = W-19*S
                    if net%19==0:
                        assert abs(W)+17*abs(net//19)<M
                    if M<19:
                        assert abs(net)<19
    profile(10,0)
    # Index -2 with U=1, V=-1, rho=1, tau=-1, J=0.
    h,W,Z,b = polynomial(10,{-2:1,-1:-1},0)
    assert (h,W,Z,b)==(1,1,1,{-3:-9,0:10})
    M,r = 2,10
    assert M==W+(2*r-19)*Z
    print('Phase recurrence, boundary coefficients, parity and the 38-tile test verified.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check()
