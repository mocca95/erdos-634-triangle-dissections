#!/usr/bin/env python3
"""Finite arithmetic checks for the two sparse spectra. No tiling search."""
from collections import Counter, defaultdict
from functools import lru_cache
from math import fsum, gcd, isqrt, lcm, pi, sqrt


def F(u, v):
    return u * (u + 2 * v) * (u * u + 4 * u * v + v * v)


def A(e, f):
    return (f * f - e * e) * (2 * f * f - e * e)


def S(e, f):
    return (2 * f * f - e * e) * (3 * f * f - e * e)


def local_checks():
    pairs = [(i, j) for i in range(16) for j in range(16) if (i | j) % 2]
    assert len(pairs) == 192
    for form in (A, S, lambda i, j: 3 * F(i, j), lambda i, j: 27 * F(i, j)):
        c = Counter(form(*pair) % 16 for pair in pairs)
        assert c[6] == 32
        assert c[14] == (0 if form in (A, S) else 32)
    assert all((A(e, f) % 16 == 6) == (e % 4 == 2 and f % 2 == 1)
               for e, f in pairs)
    classes = [gcd(3, u - v) for u in range(3) for v in range(3) if u or v]
    assert Counter(classes) == {1: 6, 3: 2}

    for p, roots in [(5, 2), (11, 4), (13, 4), (19, 2), (29, 2)]:
        m = p * p
        assert sum(F(i, 1) % p == 0 for i in range(p)) == roots
        hits = sum(0 < F(u, v) % m and F(u, v) % p == 0
                   for u in range(m) for v in range(m))
        assert hits == roots * p * (p - 1) ** 2

    for u in range(2, 175):
        for v in range(1, u):
            if gcd(u, v) > 1:
                continue
            g = gcd(3, u - v)
            a, b, c = (z // g for z in (u*u-v*v, v*(2*u+v), u*u+u*v+v*v))
            assert gcd(a, b) == 1 and c*c == a*a+a*b+b*b
            assert v*(a+c) == u*b and F(u, v) == (a+b)*(a+2*b)*g*g


def up(a, b):
    return (a + b - 1) // b


def alpha_threshold(e, f):
    d, b = f - e, f * f - e * e
    n = up(e, d)
    U = f * up(e * n, b) + max(up(f * n, e), n + up(e * n, f))
    assert U > f
    m = max(up(f * n, e), e + n)
    h = n // 2
    j = up((h + 1) * e, d) - h if n % 2 else up(h * e, d)
    # First crossing in the integer condition of THETA_FRAME, eq. (2).
    def band(z):
        return d * z + f * (d * z // e) >= e * n
    assert band(j) and not band(j - 1)
    V = m + int(m % f == 0) + up(j * f, e)
    if d >= e >= 3:
        assert V <= f
    return up(min(U, V), f)


def f_threshold(u, v, g):
    if u*u - v*v < v*(2*u+v):
        return 1
    bound = 8*v*v + 2*v
    if g == 3:
        bound = 8*v*v - 2*v + 1 if v % 3 == 1 else bound - 1
    return 1 if u <= bound else 2


@lru_cache(maxsize=None)
def factor(n):
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                result.append(p)
                n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        result.append(n)
    return tuple(result)


def square_data(D, parts):
    counts = Counter(p for value in parts for p in factor(value))
    odd = [p for p, n in counts.items() if n % 2]
    d = 1
    for p in odd:
        d *= p
    s = isqrt(D // d)
    assert s % 2 and D == d * s * s
    return d, s, any(p % 8 in (3, 5) for p in odd)


def candidates(X):
    # Yield D, row name, parameters, first covered scale and factors.
    if X >= 6:
        yield 6, "C", 0, 0, 1, (6,)
    f = 2
    while f**3 <= X:
        for d in range(1, min(f - 1, X // f**3) + 1):
            e = f - d
            D = A(e, f)
            if D <= X and D % 16 == 6 and gcd(e, f) == 1:
                yield D, "A", e, f, alpha_threshold(e, f), (d, e+f, 2*f*f-e*e)
        f += 1
    for f in range(2, isqrt(isqrt(X)) + 1):
        for e in range(1, f):
            D = S(e, f)
            if D <= X and D % 16 == 6 and gcd(e, f) == 1:
                yield D, "S", e, f, 1, (2*f*f-e*e, 3*f*f-e*e)
    for u in range(2, isqrt(isqrt(3 * X)) + 1):
        for v in range(1, u):
            g = gcd(3, u - v)
            D = 3 * F(u, v) // (g * g)
            if D <= X and D % 16 in (6, 14) and gcd(u, v) == 1:
                # The g^2 denominator does not affect square classes.
                parts = (3, u, u+2*v, u*u+4*u*v+v*v)
                yield D, "F", u, v, f_threshold(u, v, g), parts


def odd_count(up_to):
    return (up_to + 1) // 2


def union_count(moduli, limit):
    # Inclusion-exclusion combined on equal least common multiples.
    signs = Counter()
    for m in set(moduli):
        delta = Counter({m: 1})
        for q, sign in signs.items():
            delta[lcm(q, m)] -= sign
        signs.update(delta)
    return sum(sign * odd_count(limit // q) for q, sign in signs.items())


def enumerate_sectors(X):
    records = {6: [], 14: []}
    removed = 0
    for D, row, x, y, h0, parts in candidates(X):
        d, s, inert = square_data(D, parts)
        if D % 16 == 14 and not inert:
            removed += 1
            continue
        records[D % 16].append((D, row, x, y, h0, d, s))
    print("X", X, "F3 primitive records removed by the prime condition", removed)
    for residue in (6, 14):
        seen = defaultdict(list)
        counts, covered = Counter(), set()
        alpha_unit = []
        total = repeats = 0
        for D, row, x, y, h0, d, s in sorted(records[residue]):
            H = isqrt(X // D)
            total += odd_count(H)
            moduli = [r // gcd(r, s) for r in seen[d]]
            repeats += union_count(moduli, H)
            seen[d].append(s)
            for h in range(1, H + 1, 2):
                N = D * h * h
                assert N % 16 == residue and N <= X
                counts[N] += 1
                if h >= h0:
                    covered.add(N)
                elif row == "A" and h == 1:
                    alpha_unit.append(N)
        assert total == sum(counts.values())
        assert repeats == total - len(counts)
        isolated = {N for N in alpha_unit if counts[N] == 1}
        assert not isolated.intersection(covered)
        print(" sector", residue, "primitive records", len(records[residue]),
              "square classes", len(seen), "scaled records", total,
              "repeats", repeats, "distinct candidates", len(counts),
              "constructed by listed tests", len(covered))
        if residue == 6:
            print(" unit alpha misses", len(alpha_unit),
                  "with no alternative record", len(isolated))


def quadrature():
    # Midpoint quadrature. The substitution x=1-t^2 removes the singularity.
    def midpoint(fun, n=100_000):
        return fsum(fun((i + 0.5) / n) for i in range(n)) / n
    a = midpoint(lambda t: 2 / sqrt((2-t*t)*(2-(1-t*t)**2)))
    s = midpoint(lambda t: 1 / sqrt((2-t*t)*(3-t*t)))
    f = midpoint(lambda t: sqrt(3)/2 / sqrt((1+2*t)*(1+4*t+t*t)))
    print("Leading multipliers", (a+s+f)/(8*pi*pi), f/(8*pi*pi),
          11*2**(-7/11)/(10*pi*pi))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions before running this verification.")
    local_checks()
    quadrature()
    for limit in (10**8, 10**10):
        enumerate_sectors(limit)
