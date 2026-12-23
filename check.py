"""Finite regression tests for paper.md. No network, floating point or CAS."""

from math import gcd, isqrt

from strips import layout, require, threshold, verify


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def square(n):
    return n >= 0 and isqrt(n)**2 == n


def prime_power(r):
    if r % 4 != 3 or r % 3 == 0:
        return False
    for p in range(2, isqrt(r)+1):
        if r % p == 0:
            while r % p == 0:
                r //= p
            return r == 1
    return True


def products(limit):
    hits = set()

    def examine(factors):
        for d in factors:
            if d % 4 == 2 and prime_power(d//2):
                raise ArithmeticError(("h=2", d))
            if d % 16 == 8 and prime_power(d//8):
                hits.add(d//8)

    for a in range(1, limit+1):
        for b in range(1, limit+1):
            if gcd(a, b) != 1:
                continue
            if a < b:
                Q = 2*b*b-a*a
                examine([(b*b-a*a)*Q, Q*(Q+b*b)])
            if square(a*a+a*b+b*b):
                examine([a*b, b*(a+b), b*(a+2*b), (a+2*b)*(2*a+b),
                         3*(a+2*b)*(a+b), (2*a+b)*(a+b)])
            if square(a*a-a*b+b*b):
                examine([a*b])
    require(hits == {7, 11, 23}, hits)
    print("Nine product rows with parameters up to", limit, "give R =", sorted(hits))


def differences(r):
    """Enumerate all primitive pairs giving f^2-e^2 = 8r."""
    for x in range(1, isqrt(2*r)+1):
        y, z = divmod(2*r, x)
        if z == 0 and y > x and gcd(y-x, y+x) == 1:
            yield y-x, y+x


def primes(limit):
    splits, norms = 0, 0
    for p in range(7, limit+1):
        if not prime(p):
            continue
        T = threshold(p)
        require(T == 3*p+(3 if p % 4 == 1 else 5) and T <= 4*p, p)
        pairs = list(differences(p))
        require(pairs == [(2*p-1, 2*p+1), (p-2, p+2)], p)
        require([(e, f) for e, f in pairs if p*(f-e) >= f] == [pairs[1]], p)
        require(2*p+1 - p*(pairs[0][1]-pairs[0][0]) == 1, p)
        splits += 1
        if p % 8 == 7:
            candidates = [(isqrt(2*f*f-2*p), f)
                          for f in range(isqrt(p)+1, isqrt(2*p)+1)
                          if square(2*f*f-2*p)]
            require(any(0 < e < f < p and gcd(e, f) == 1 for e, f in candidates), p)
            norms += 1
    print(splits, "prime splits checked and", norms, "positive W representations through", limit)


def powerful(limit):
    """Check coverage by sufficient criteria. Residual means undecided by these tests."""
    seen, residual = set(), []
    d = 0
    while (d+1)**3 <= limit:
        d += 1
        if any(d % (i*i) == 0 for i in range(2, isqrt(d)+1)):
            continue
        for m in range(1, isqrt(limit//(d**3))+1):
            n = d**3*m*m
            require(n not in seen, n)
            seen.add(n)
            if d in (1, 2, 3, 6, 10):
                continue
            if d % 2:
                if d*m >= (3*d-1)//2 or not prime(d) or d % 24 != 19:
                    continue
            else:
                r = d//2
                if d*m >= threshold(r) or not prime(r) or r % 4 == 1 or r % 8 == 7 or r == 11:
                    continue
            residual.append(n)
    expected = []
    for p in range(2, d+1):
        if prime(p):
            if p % 24 == 19:
                expected.append(p**3)
            if p >= 19 and p % 8 == 3 and (2*p)**3 <= limit:
                expected.append((2*p)**3)
    require(residual == sorted(expected), residual)
    print(len(seen), "powerful integers through", limit, "with theorem candidates", residual)


def witnesses():
    for r, extra in [(7, 0), (7, 2), (9, 0), (19, 0)]:
        t = threshold(r)+extra
        count = verify(r, t, layout(r, t))
        print("r =", r, "t =", t, "verified", count, "tiles")
    altered = list(layout(7, 26))
    altered[1] = altered[2]
    try:
        verify(7, 26, altered)
    except ValueError as exc:
        require(str(exc) == "uncancelled directed edge", exc)
    else:
        raise ArithmeticError("accepted one missing tile and one duplicate")
    print("Rejected duplicate replacing a different tile with the same area")


if __name__ == "__main__":
    products(500)
    primes(10000)
    powerful(10**7)
    witnesses()
