"""Finite field counts and exact checks for the progression results.
Only standard-library arithmetic is needed. Run with assertions enabled.
"""

from collections import Counter
from fractions import Fraction as Q
from math import gcd, isqrt

ROWS = {"A": (3, 2, 1), "S": (5, 6, 2), "F": (3, 3, 1),
        "I": (3, 3, 1), "J": (3, 3, 1)}


def field_count(u, v, p, degree):
    # Pair (a,b) represents a+b*t where t^2 is a nonsquare.
    q = next(a for a in range(2, p) if pow(a, (p-1)//2, p) == p-1)

    def mul(x, y):
        a, b = x
        c, d = y
        return (a*c + b*d*q) % p, (a*d + b*c) % p

    elements = [(a, b) for a in range(p) for b in range(p**(degree-1))]
    roots = Counter(mul(x, x) for x in elements)
    result = 1
    for x in elements:
        a, b = x
        c, d = mul(x, x)
        rhs = mul(x, ((c-u*a+v) % p, (d-u*b) % p))
        result += roots[rhs]
    return result


def torsion_table():
    expected = {(3, 2): (8, 8, 32, 64), (5, 6): (4, 12, 32, 48),
                (3, 3): (6, 12, 36, 48)}
    for (u, v), target in expected.items():
        counts = tuple(field_count(u, v, p, deg) for deg in (1, 2) for p in (5, 7))
        assert counts == target
        print("orders", (u, v), counts)


def split(n):
    d, t = 1, 1
    i = 2
    while i*i <= n:
        while n % (i*i) == 0:
            t *= i
            n //= i*i
        if n % i == 0:
            d *= i
            n //= i
        i += 1
    return d*n, t


def check_point(row, A, B, l):
    """Use l=ef for A and S, l=c otherwise. Return the tripled coordinate."""
    assert gcd(A, B) == 1
    u, v, k = ROWS[row]
    D, t = split(A*B)
    assert D > 2 and D % 2 == 0 and t % 2 == 1
    p0 = Q(k*D*A, B), Q(k*D*D*t*l, B*B)
    a, b = -u*D, v*D*D

    def add(p, q):
        x, y = p
        X, Y = q
        if p == q:
            slope = (3*x*x+2*a*x+b)/(2*y)
        else:
            slope = (y-Y)/(x-X)
        xx = slope*slope-a-x-X
        yy = slope*(x-xx)-y
        return xx, yy

    def ratio(p):
        return p[0]/(k*D)

    vals = {}
    p = p0
    for n in range(1, 10):
        x, y = p
        assert y*y == x*(x*x+a*x+b)
        if n % 2 or row != "S":
            z = ratio(p)
            aa, bb = z.numerator, z.denominator
            tn = isqrt(aa*bb//D)
            assert D*tn*tn == aa*bb
            assert tn % 2 == n % 2
            assert tn % t == 0
            vals[n] = tn
            if row in ("A", "S"):
                assert aa > bb and k*aa > (k+1)*bb
                assert isqrt(aa-bb)**2 == aa-bb
                assert isqrt(k*aa-(k+1)*bb)**2 == k*aa-(k+1)*bb
            else:
                cc = aa*aa - 3*aa*bb + 3*bb*bb
                assert isqrt(cc)**2 == cc
            if n == 3:
                third = z, tn
        if n < 9:
            p = add(p, p0)
    for i, s in vals.items():
        for j, r in vals.items():
            assert gcd(s, r) == vals[gcd(i, j)]
    return third


def samples():
    for j in range(2, 26):
        for i in range(1, j):
            if gcd(i, j) != 1:
                continue
            yield "A", 2*j*j-i*i, j*j-i*i, i*j
            yield "S", 3*j*j-i*i, 2*j*j-i*i, i*j
            g = gcd(3, j-i)
            a, b, c = (j*j-i*i)//g, i*(2*j+i)//g, (j*j+i*j+i*i)//g
            yield "F", a+2*b, a+b, c
            yield "I", a+2*b, b, c
            yield "J", 2*a+b, a+b, c


def regressions():
    totals = Counter()
    for row, A, B, l in samples():
        if A*B % 4 != 2:
            continue
        D, t = split(A*B)
        d, w = split(D*(3 if row == "F" else 1))
        if D == 2 or d in (2, 6):
            continue
        assert w == (3//gcd(3, d) if row == "F" else 1)
        assert d*(w*t)**2 == (3 if row == "F" else 1)*A*B
        check_point(row, A, B, l)
        totals[row] += 1
    assert set(totals) == set(ROWS)
    print("regression counts by row", dict(sorted(totals.items())))


def exterior():
    z3, s3 = check_point("S", 11, 2, 12)
    assert z3 == Q(1453991099, 935108258)
    A, B = z3.numerator, z3.denominator
    assert A-B == 22779**2 and 2*A-3*B == 10132**2
    assert A*B == 22*s3**2 and s3 == 248599631
    print("d = 22, z(3P) =", z3, "s(3P) =", s3)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    torsion_table()
    exterior()
    regressions()
