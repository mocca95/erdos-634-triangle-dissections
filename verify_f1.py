"""Independent finite boundary checks for the F1 construction.

Run with Python 3.8 or later. No local modules or external packages are used.
The coordinates below are multiplied by c in the 60-degree basis X,Y.
The checker verifies strict convexity, the oriented boundaries of the seed,
the extension and both attachments, plus the metric of the added triangles.
The separate f1_theorem.py checks the subdivision of the seed into tiles.
These tests supplement the symbolic argument in f1.md.
"""

from collections import Counter
from math import gcd, isqrt


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


class Point(tuple):
    def __new__(cls, x, y):
        return tuple.__new__(cls, (x, y))

    def __add__(u, v):
        return Point(u[0] + v[0], u[1] + v[1])

    def __sub__(u, v):
        return Point(u[0] - v[0], u[1] - v[1])

    def __rmul__(u, n):
        return Point(n * u[0], n * u[1])

    def cross(u, v):
        return u[0] * v[1] - u[1] * v[0]

    def norm(u):
        x, y = u
        return x*x + x*y + y*y


def check_boundary(target, pieces):
    """Compare signed chains, including intervals split at T-junctions.

    Every segment changes signed multiplicity at its two endpoints on
    the supporting line. The key (unoriented direction, point) identifies
    the line and location. A zero change everywhere means multiplicity
    is zero, since there are only finitely many bounded segments.
    """
    events = Counter()
    for i, poly in enumerate([target] + pieces):
        sign = -1 if i == 0 else 1
        for j, end in enumerate(poly):
            start = poly[j-1]
            vec = end - start
            for other in poly:
                if other != start and other != end:
                    require(vec.cross(other - start) > 0, ("orientation", poly))
            divisor = gcd(*vec)
            require(divisor > 0, ("empty edge", poly))
            direction = (vec[0] // divisor, vec[1] // divisor)
            if direction < (0, 0):
                direction = (-direction[0], -direction[1])
            events[direction, start] += sign
            events[direction, end] -= sign
    if any(events.values()):
        raise ArithmeticError(("boundary", [e for e in events if events[e]][:4]))


def check(a, b, c):
    k = (b-1) // (2*a) + 1
    m = k + 1
    X, Y = Point(c, 0), Point(0, c)
    V, L, F = X-Y, Point(a, -a-b), Point(b, a)
    G = L + F
    r = c-b
    d, x, z, h, t = a-r, m*b-k*c, c-m*a, m*r-a, b-k*a
    require(a < 2*r < 2*a and 0 < h < k*a and x > 0 and 0 < t < k*a and z != 0,
            ("parameters", a, b, c))
    O, H, U = Point(0, 0), m*a*b*X, m*b*(a+b)*Y
    A = a*x*X
    B, D = A + h*c*Y, m*b*d*Y
    C, Z, T = D + A, D + t*c*X, A + k*a*b*F
    S, R, P = T - h*b*L, H - h*b*L, D + k*a*b*F
    Q = D + k*b*c*Y
    I = Q + a*b*Y
    J, K = I + a*(c-a)*V, Q + d*b*V
    M, N = K + a*b*Y, K + a*a*V
    W = Q + a*r*L
    Wp = W + a*b*G
    require(P-W == ((2*b-c)*a + (k*b-a)*b)*L, "strip widths")
    parts = [(O,A,C,D), (B,Z,C), (A,H,T), (A,T,S,B), (T,H,R,S), (D,Z,S,P),
             (D,P,Q), (Q,W,N), (N,Wp,J,M), (Q,K,M,I), (K,N,M), (I,J,U),
             (W,P,R,Wp)]
    check_boundary((O,H,U), parts)

    def check_lengths(tri, lengths):
        actual = sorted((tri[i] - tri[i-1]).norm() for i in range(3))
        require(actual == sorted((c*n)**2 for n in lengths), ("lengths", tri))

    def scaled_tile(tri, scale):
        check_lengths(tri, [scale*n for n in (a, b, c)])

    for s in (m, m+1, m+20):
        B0 = s*b*(a+b)
        y, q = B0 - a*a, a*b*X
        top1 = (y*Y, q + y*Y, q + B0*Y)
        top2 = (y*Y, q + B0*Y, (B0+b*(a+b))*Y)
        target = (O, (s+1)*a*b*X, (B0+b*(a+b))*Y)
        shifted = (q, target[1], q + B0*Y)
        check_boundary(target, [shifted, (O,q,q+y*Y,y*Y), top1, top2])
        scaled_tile(top1, a)
        scaled_tile(top2, c)

        base = (O, s*q, B0*Y)
        check_lengths(base, [s*a*b, s*b*c, B0])
        below, left = -(s*b*b)*Y, -(s*a*(a+b))*X
        iso_tile = (below, s*q, O)
        f4_tile = (left, O, B0*Y)
        scaled_tile(iso_tile, s*b)
        scaled_tile(f4_tile, s*(a+b))
        check_boundary((below, s*q, B0*Y), [base, iso_tile])
        check_boundary((left, s*q, B0*Y), [base, f4_tile])
    return z > 0, k


def main():
    cases = set()
    for b in range(2, 2201):
        for a in range(1, b):
            n = a*a + a*b + b*b
            c = isqrt(n)
            if c*c == n:
                cases.add((a, b, c))
    print(len(cases), "integral triples with 0 < a < b <= 2200")
    for n in (10**5+1, 10**12+4, 10**40-1):
        for j in (1, n-1, 2, n-2, n//2, (n*73)//100, (n*37)//100):
            a, b = n*n-j*j, j*(2*n+j)
            cases.add((min(a,b), max(a,b), n*n+n*j+j*j))
    results = [check(*abc) for abc in sorted(cases)]
    positive = sum(sign for sign, k in results)
    print(len(results), "passed,", positive, "positive z,", len(results)-positive, "negative z")
    print("Maximum k tested", max(k for _, k in results))

    # Duplicate a triangle while keeping the summed area unchanged.
    origin, right, up, mid = Point(0,0), Point(2,0), Point(0,2), Point(1,1)
    try:
        check_boundary((origin,right,up), [(origin,right,mid)] * 2)
    except ArithmeticError as error:
        require(error.args[0][0] == "boundary", "wrong fault detected")
        print("Rejected duplicate piece")
    else:
        raise ArithmeticError("damaged control passed")


if __name__ == "__main__":
    main()
