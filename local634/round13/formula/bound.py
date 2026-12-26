"""Rational certificates for the two tree majorants in bound.md."""
from fractions import Fraction as Q


def check(args, strict):
    x, y, z, u, v, rmax, rate = map(Q, args.split())
    a = x + u
    h = a*y + v*y*y/(x-y)
    assert y < x and h < 1 and y*(u+1/x) < 1
    # Value and the first two Taylor coefficients of L about y.
    h1 = a + v*y*(2*x-y)/(x-y)**2
    h2 = v*x**2/(x-y)**3
    L = 1/(1-h)
    D = h1*L**2
    H = h2*L**2 + h1*h1*L**3
    # W and W-E with seam weights one.
    w = y*y*(D+y*H)
    b = x*y*y*(L+2*y*D+y*y*H)
    if strict:
        factors = list(map(Q, (".694", ".420", ".498", ".764")))
        assert all(t**3 >= p for t,p in zip(factors, (Q(1,3),Q(2,27),Q(10,81),Q(4,9))))
        w *= factors[3]
        b *= factors[3]
        c = [1, a, a*a+v/x, a**3+2*a*v/x+v/x**2]
        for d in (2,3,4):
            correction = d*(d-1)//2 * y**d * (factors[d-2]-factors[3])
            w += correction*c[d-1]
            b += correction*x*c[d-2]
    e = w-b
    t = z*(x*x+2*x*w+w*w+e/x)
    eligible = z*(x*w+w*w+e/x)
    r = y**3*u*(u+1/x)**2/(1-y*(u+1/x))**3
    assert 0 < e <= w and t <= u and eligible <= v
    assert r < rmax and 6/(z*y**3) < rate
    assert min(u-t, v-eligible) > Q(1,1000)
    print("Strict" if strict else "Ties", "R <", rmax, "rate <", rate,
          "both slacks above 1/1000")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check(".54 .206 1 .52 .17 .192 687", True)
    check(".54 .19 .9 .56 .23 .141 972", False)
    assert 2*(Q(".192")+Q(".141")*(2*486+162)/687) < 1
