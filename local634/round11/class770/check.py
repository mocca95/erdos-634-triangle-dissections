"""Descent certificate, sample records and divisibility checks for kernel 770."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd, isqrt, prod

D = 770
P = Q(484), Q(20812)
PRIMES = (2, 3, 5, 7, 11)


def survives(a, b, u, p, k):
    n = p**k
    sq = {x*x % n for x in range(n)}

    def test(x, y):
        return (u*x**4 + a*x*x*y*y + (b//u)*y**4) % n in sq

    # In a primitive pair one entry is a unit. Scale that entry to 1.
    return (any(test(x, 1) for x in range(n)) or
            any(test(1, y) for y in range(0, n, p)))


def descent():
    for a, b, expected in ((-3*D, 3*D**2, [1, 3]), (6*D, -3*D**2, [-66, -3, 1, 22])):
        candidates = sorted(sign*prod(f) for f in product(*[(1,p) for p in PRIMES])
                            for sign in ([1] if b > 0 else [1, -1]))
        print('descent', a, b, 'initial', len(candidates))
        for p, k in zip(PRIMES, (7, 5, 3, 3, 3)):
            candidates = [u for u in candidates if survives(a, b, u, p, k)]
            print('mod', p**k, len(candidates), *([candidates] if len(candidates) <= 8 else []))
        assert candidates == expected


def advance(point):
    if point is None:
        return P
    x, y = point
    u, v = P
    if x == u:
        assert y == v
        slope = (3*x*x - 6*D*x + 3*D**2)/(2*y)
    else:
        slope = (v-y)/(u-x)
    t = slope*slope + 3*D-x-u
    return t, slope*(x-t)-y


def records(limit):
    point = None
    for n in range(1, limit+1):
        point = advance(point)
        x, y = point
        assert y*y == x*(x*x-3*D*x+3*D**2)
        z = x/D
        A, B = z.numerator, z.denominator
        s = isqrt(A*B//D)
        c = isqrt(A*A-3*A*B+3*B*B)
        assert s*s*D == A*B and c*c == A*A-3*A*B+3*B*B
        assert s%2 == n%2
        if n == 2:
            assert (A,B) == (10182481,5694920)
        if n%2 == 0:
            continue
        if A < B:
            kind = 'none'
        elif A > 2*B:
            kind = 'I'
        else:
            kind = 'J+' if 2*A < 3*B else 'J?'
        yield n, s, A, B, kind


def run(limit=51):
    descent()
    seq = list(records(limit))
    _,s,A,B,_ = seq[1]
    a,b = A-2*B,B
    c = isqrt(a*a+a*b+b*b)
    assert (s,a,b,c)==(112233488256123,3304565253164512,1525901731742115,4276794295943443)
    ratio = Q(a+c,b)
    u,v = ratio.numerator,ratio.denominator
    Z = v*(a//u)
    assert (u,v,Z,a%u)==(58686319,11811807,665110497019878,16164186)
    assert Z>u and b*a==Z*(a+c)+(a%u)*b
    assert u*c==(u+v)*a+v*b and (u+2*v)*a==(u-v)*(b+c) and u+2*v<Z
    print('strip test',u,v,Z,a%u)
    for n,s,A,B,kind in seq:
        if n <= 11 or all(n%p for p in range(2,isqrt(n)+1)):
            print(n, kind, 'bits(s)', s.bit_length(), 'floor(1000 A/B)', 1000*A//B)
        if n<=5:
            print('  s,A,B',s,A,B)
    for (i,u,A,B,_),(j,v,_,_,_) in combinations(seq,2):
        assert gcd(u,v) == seq[(gcd(i,j)-1)//2][1]
        assert (v//gcd(u,v))**2 > 18**2*max(A,B)
    print('gcd and scale checks',len(seq)*(len(seq)-1)//2)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    run()
