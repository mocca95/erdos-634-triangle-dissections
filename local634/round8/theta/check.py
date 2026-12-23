"""Exact finite regressions for the perimeter and path estimates (Python 3.10+)."""
from fractions import Fraction as Q
from itertools import product


def projections(e, double):
    """sin(k arg(w))/sin(arg(w)), using the second-order recurrence."""
    D = e if double else e + 1
    b = 2*e + 1
    s = {0: Q(0), 1: Q(1)}
    for k in range(2, 10):
        s[k] = Q(b-D, D)*s[k-1]-s[k-2]
    s.update({-k: -x for k,x in s.items()})

    expected = ([['A0','B-4'],['A1','B-3'],['A2','B-5']] if double
                else [[None,'B2'],['A-5',None],['A-4','B1']])
    for i, row in zip((-1,0,1), expected):
        for axis, target in zip((i,(i+2)%3-1), row):
            found = []
            for j, hand in product(range(-5,3), 'AB'):
                A = hand == 'A'
                if (j + 2*A-i) % 3:
                    continue
                k = j+1+A-axis
                # Both the reversal of w and the reversal of path signs
                # for theta enter, so these two signs cancel.
                proj = s[k] * (-1 if k%2 else 1) * (1 if A else -1)
                if proj < 0:
                    assert proj == -Q(b,D*D)
                    found.append(hand+str(j))
            assert found == ([target] if target else [])


def check(e, double):
    D = e if double else e+1
    b = 2*e + 1
    cmin = Q(108 if double else 113, 100)
    qmax = Q(1519 if double else 1571, 1000)
    # 3.14 is a strict lower bound on pi.
    assert (2*Q(314,100)*e*D/(b*b))**2*(1-Q(b-D,2*D)**2) > cmin**4
    q = 1+Q(D,b)
    r = Q(b-3,b*b)
    assert q+r < qmax
    for z in (Q(2,b*b),Q(2,5)):
        assert cmin**2*z > (q*z+r)**2
    assert cmin > 1+r
    for s in (Q(4,5),Q(1)):
        # (sqrt(2/5)+sqrt(3/5))^2 = 1 + 2 sqrt(6)/5
        assert cmin**2*s*(1+2*Q(2449,1000)/5) > (qmax*s+r*(1-s))**2
    assert 2449**2 < 6*1000**2
    assert 2*(e+1)*b < (5 if double else 4)*D*D
    assert e*(e+2)*b < 3*e**3
    assert 3*e-7 > b
    projections(e,double)


def exterior(D):
    e,f,b = 9,10,19
    for L in (D,b-D):
        for A in range(b*b*L//(e*D)+1):
            for C in range(D,b*b*L//(f*D)+1):
                rest = b*b*L - e*D*A - f*D*C
                if rest < 0 or rest%b:
                    continue
                assert (C-A)%b == 0
                r = (C-A)//b
                cost = D*A + (D*f-b+2)*(r-1)
                assert cost >= 2*e or cost >= D*max(0,A+f*r-f)
    return (2*b-4-D)*b+3*(D*f-b+2)+2*e


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for e, dbl in product(range(9,201),(False,True)):
        check(e,dbl)
    print("Perimeter constants and directed projections checked for 9 <= e <= 200.")
    print("Junction bounds at 6859 after exterior checks (theta, double):",
          exterior(10),exterior(9))
