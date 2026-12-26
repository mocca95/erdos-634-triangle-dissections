"""Finite exact checks for the two rearranged regions of the theta frame."""
from fractions import Fraction as F
from math import gcd


def ceildiv(x, y):
    return -(-x // y)


def band(e, f):
    n = ceildiv(e, f - e)
    m = max(e + n, ceildiv(f * n, e))
    j = ceildiv(((n + 1) // 2) * e, f - e) - (n % 2) * (n // 2)
    return m + (m % f == 0) + ceildiv(j * f, e)


def represent(a, b, c, maximum):
    """Literal semigroup membership, with predecessor data for the columns."""
    words = {0: (0, 0, 0)}
    for size in range(1, maximum + 1):
        for i, step in enumerate((a, b, c)):
            if size - step in words:
                vec = list(words[size - step])
                vec[i] += 1
                words[size] = tuple(vec)
                break
    return words


def geometry(e, f, k, n, w, word):
    d, a, b, c = f-e, e*f, f*f-e*e, f*f
    M = f-k
    A = F(e, f)

    def norm(x, y):
        return x*x + y*y + F(c+b, c)*x*y

    def rn(x, y):
        return norm(-b*x+c*y, -c*y)

    assert norm(-b, c) == a*a
    assert norm(-c, b) == a*a
    assert rn(1, -1) == rn(F(a, b), -F(b, a)) == c*c
    assert rn(-A, A) == a*a
    assert rn(0, 1/A) == c*c
    assert rn(-A, A-1/A) == b*b

    # Endpoints relative to T. Verify the inserted triangle and both charts.
    P = (-F(b*c*n, e), F(b*c*n, e))
    U, V = (-b*e*n, 0), (c*e*n, -c*e*n)
    for (x, y), (z, t), edge in [(U, V, a), (U, P, b), (V, P, c)]:
        assert norm(x-z, y-t) == (f*n*edge)**2
    rho = e*M - f*n
    L = f*M-e*n
    D = F(b*M, f)
    r = rho/A
    assert D == L-A*rho and P == (b*r-M*f*b, c*(L-r))

    # Count upper grid triangles layer by layer.
    count = 0
    q = L
    for i in range(ceildiv(rho, f)):
        B = f * ceildiv(rho-i*f, e)
        assert 0 < B <= q-e and B*A == int(B*A)
        grid_steps = max(0, rho-(i+1)*f)
        grid_top = rho-i*f
        assert B*A >= grid_top
        count += 2*B*e - (grid_top**2-grid_steps**2)
        count += (q-B)**2-(q-e-B)**2
        q -= e
    count += q*q
    assert count == L*L-rho*rho

    # Count lower columns and red pairs.
    x, red, green = word
    p, H = w*f, F(k*b, f)
    assert e*n+x+red*F(b, a)+green/A == H
    assert p*b % a == 0
    lower = 2*red*(p*b//a)
    for i, width in enumerate([e*n]+[e]*(p//e-n)):
        lower += (1 + bool(i))*width**2
        lower += 2*green*(width*f//e)
        lower += 2*width*(e*n+x-width)
    assert lower == 2*p*H-(e*n)**2

    strips = 0
    for u in range(M-w, f-w):
        j = (u+1)*d
        assert j >= f and j*(a+c) == (u+1)*f*b
        assert (j-f)*c+(j+e)*a == u*f*b
        strips += j*j-(j-f)**2+(j+e)**2-j*j
    assert strips + count + lower + (f*n)**2 == b*f*f


def check(limit):
    pairs = positive = frames = 0
    for f in range(2, limit+1):
        for e in range(1, f):
            if gcd(e, f) != 1:
                continue
            pairs += 1
            d, a, b, c = f-e, e*f, f*f-e*e, f*f
            words = represent(a, b, c, e*(f-1)*b)
            hit = False
            for k in range(1, f):
                M = f-k
                for n in range(1, e*M//f+1):
                    wall = e*k*b-a*e*n
                    if d*n < e or wall not in words:
                        continue
                    for w in range(1, M):
                        if d*(M-w) < e or w*f < e*n or w % e:
                            continue
                        frames += 1
                        if not hit:
                            geometry(e, f, k, n, w, words[wall])
                        hit = True
            assert hit == (band(e, f) <= f), (e, f)
            positive += hit
    print(f"f <= {limit}: {pairs} primitive pairs, {positive} unit alpha frames realizable by the test, {frames} parameter choices")


if __name__ == "__main__":
    check(24)
