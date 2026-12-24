"""Finite tests for the direct F3 staircase. All coordinates use denominator c."""

from itertools import combinations
from math import gcd, isqrt


def require(ok, *data):
    if not ok:
        raise ValueError(data)


def limits(v, g):
    old = 4*v*v - (4*v if g == 3 and v % 3 == 2 else 0)
    extra = 2*v if g == 1 else (1-2*v if v % 3 == 1 else 2*v-1)
    return old, 8*v*v + extra


def profile(u, v, h):
    """Only for the additional parameter ranges proved in this note."""
    require(u > v > 0 and gcd(u, v) == 1, u, v)
    g = gcd(u-v, 3)
    a, b, c = (u*u-v*v)//g, v*(2*u+v)//g, (u*u+u*v+v*v)//g
    require(a > b and c*c == a*a+a*b+b*b and gcd(a, b) == 1, a, b, c)
    if h == 1:
        lo, hi = limits(v, g)
        require(lo < u <= hi, u, v)
        j2 = 4*v-1 - ((4*v-2) % g)
        j3 = 6*v-1 - ((6*v-2) % g)
        require(hi == 2*v*(j2+1)+j3-j2, u, v)
        if u <= 2*v*(j2+1):
            q, w = divmod((u-4*v)//g, 2*v)
            entries = [1+g*(q+(i < w)) for i in range(2*v)]
        else:
            entries = [j2+u-2*v*(j2+1)] + [j2]*(2*v-1)
    else:
        require(h == 2 and g == 3 and v == 1 and u >= 28, u, v, h)
        k = (u-7)//3
        entries = [4]*k+[1]*(u+4-k)
    require(sum(entries) == h*u-(h+1)*v, u, v, h)
    p, q = a+2*b, 2*a+b
    steps = []
    for j in entries:
        require(1 <= j and v*j < u and (j-1) % g == 0, u, v, j)
        R, s, t = (v+(u+v)*j)//g, (u-v*j)//g, (u*j-v)//g
        D = (R+b-1)//b
        steps.append((D, R, s, t))
    schedule = []
    x, y = b*(h*q-steps[0][0]*c), 0
    I, J = steps[0][0]*b, 0
    for i, (D, R, s, t) in enumerate(steps):
        E = steps[i+1][0] if i+1 < len(steps) else 1
        r = R+(E-D)*b
        require(1 <= E <= D <= 3 and 0 < r <= E*b, u, v, i)
        require(0 < s <= D*a and a*R-b*s == c*t and t >= 0, u, v, i)
        require(J+s <= I, u, v, i)
        X, Y = x-r*c+t*a, y+s*c+t*b
        require(X % b == Y % a == 0 and x >= b*(Y//a-h*p), u, v, i)
        schedule.append((D, r, s, t))
        x, y, I, J = X, Y, I+r, J+s
    require((x, y, I, J) == (0, a*(h*p-c), h*c, h*c-a), u, v, h)
    return (a, b, c), schedule


def add(P, Q):
    return P[0]+Q[0], P[1]+Q[1]


def mul(n, P):
    return n*P[0], n*P[1]


def sub(P, Q):
    return P[0]-Q[0], P[1]-Q[1]


def norm(P):
    x, y = P
    return x*x+x*y+y*y


def cross(P, Q):
    return P[0]*Q[1]-P[1]*Q[0]


def edges(poly):
    return zip(poly, poly[1:]+poly[:1])


def area2(poly):
    return sum(cross(P, Q) for P, Q in edges(poly))


def separated(A, B):
    """Do the two closed convex polygons have disjoint interiors?"""
    for P, Q in edges(A):
        d = sub(Q, P)
        if all(cross(d, sub(R, P)) <= 0 for R in B):
            return True
    return False


def geometry(u, v, h):
    (a, b, c), steps = profile(u, v, h)
    p, q = a+2*b, 2*a+b
    Z, H, V = (-h*b*p*c, 0), (h*b*q*c, 0), (0, h*a*p*c)
    target = Z, H, V
    expected = 3*h*h*(a+b)*p
    require([norm(sub(Q, P)) for P, Q in edges(target)] ==
            [(3*h*b*(a+b)*c)**2, (h*c**3)**2, (h*p*c*c)**2], target)
    tile = sorted([(a*c)**2, (b*c)**2, c**4])
    unit_area = a*b*c*c
    pieces = []

    def grid(O, E, F, coords, diag):
        # A cell is split along the difference diagonal (-1) or sum (+1).
        require(sorted([norm(E), norm(F), norm(add(E, mul(diag, F)))]) == tile,
                'wrong tile', E, F)
        require(abs(cross(E, F)) == unit_area, 'cell area')
        for P, Q in edges(coords):
            dx, dy = sub(Q, P)
            require(dx == 0 or dy == 0 or dy == diag*dx, 'cut grid edge')
        poly = [add(O, add(mul(i, E), mul(j, F))) for i, j in coords]
        if area2(poly) < 0:
            poly.reverse()
        require(area2(poly) > 0 and area2(poly) % unit_area == 0, 'bad area')
        for container in (poly, target):
            for P, Q in edges(container):
                require(all(cross(sub(Q, P), sub(R, P)) >= 0 for R in poly),
                        'outside or nonconvex', poly, container)
        pieces.append(poly)

    def band(O, E, F, n, k):
        require(0 < k <= n, n, k)
        coords = [(0, 0), (k, 0)]
        if k < n:
            coords.append((k, n-k))
        grid(O, E, F, coords+[(0, n)], -1)

    def rectangle(O, E, F, m, n):
        require(m >= 0 and n > 0, m, n)
        if m:
            grid(O, E, F, [(0, 0), (m, 0), (m, n), (0, n)], 1)

    # Positions and vectors are multiplied by c, including the oblique axes.
    U, W = (b*(a+b), -a*b), (a*b, -a*(a+b))
    A, B = (a*a, a*b), (a*b, b*b)
    ex, ey = (b*c, 0), (0, a*c)
    k = steps[0][0]*b
    P, I, J = sub(H, (k*c*c, 0)), k, 0
    for D, r, s, t in steps+[(1, 0, a, 0)]:
        band(P, (c*c, 0), A, D*b, k)
        band(P, (0, c*c), B, D*a, s)
        if t:
            band(add(P, (0, s*c*c)), (0, b*c), (a*c, b*c), t, t)
        upper = sub(H, mul(J, add(U, W)))
        band(upper, mul(-1, U), mul(-1, add(U, W)), s, s)
        rectangle(sub(upper, mul(s, U)), mul(-1, U), mul(-1, W), I-J-s, s)
        Q = add(P, ((t*a-r*c)*c, (s*c+t*b)*c))
        G, rem = divmod(Q[1]-P[1], a*c)
        require(rem == 0 and P[1] % (a*c) == 0, 'slice height')
        left = add(Z, mul(P[1]//(a*c), add(ex, ey)))
        band(left, ex, add(ex, ey), G, G)
        corner = add(left, mul(G, ex))
        width, rem = divmod(P[0]-corner[0], b*c)
        require(rem == 0, 'slice width')
        rectangle(corner, ex, ey, width, G)
        P, I, J, k = Q, I+r, J+s, r
    require(P == V and I == J == h*c, 'end')
    require(sum(map(area2, pieces)) == area2(target) == expected*unit_area, 'coverage')
    for A, B in combinations(pieces, 2):
        require(separated(A, B) or separated(B, A), 'overlap', A, B)
    print(f'u={u} v={v} h={h}  tile={(a,b,c)}  N={expected}  regions={len(pieces)}')


def prime_examples():
    seen = set()
    for p in range(19, 10001, 24):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        for v in range(1, isqrt(p)+1):
            if v % 24 not in (1, 7) or not 4*v*v < p <= 8*v*v-2*v+1:
                continue
            (a, b, _), _ = profile(p, v, 1)
            N = 3*(a+b)*(a+2*b)
            require(3*N == p*(p+2*v)*(p*p+4*p*v+v*v) < 2*p**4, p, v, N)
            require(N % 16 == 14 and N % (p*p) != 0 and N not in seen, p, v, N)
            seen.add(N)
    require(798814350 in seen, 'missing example')
    print('Distinct prime family examples for p <= 10000', len(seen))


def main():
    prime_examples()
    totals = [0, 0, 0]
    for v in range(1, 41):
        hi = 8*v*v+2*v
        for u in range(1+max(4*v, 4*v*v-4*v), hi+1):
            if gcd(u, v) > 1:
                continue
            g = gcd(u-v, 3)
            lo, stop = limits(v, g)
            if lo < u <= stop:
                _, steps = profile(u, v, 1)
                totals[0] += 1
                totals[1] += steps[0][0] == 3
    for u in range(28, 1001, 3):
        profile(u, 1, 2)
        totals[2] += 1
    print('Unit extensions for v <= 40, using depth 3, doubled cases for u <= 1000',
          *totals)
    for u, v in ((5, 1), (7, 1), (9, 1), (11, 2), (23, 2), (35, 2),
                 (211, 7), (379, 7)):
        geometry(u, v, 1)
    geometry(28, 1, 2)
    geometry(70, 1, 2)


if __name__ == '__main__':
    main()
