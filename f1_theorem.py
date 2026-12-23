"""Finite, exact checks for f1.md using integer coordinates only.

All positions have an extra factor c. Macro-polygons are verified by
containment, pairwise separating axes and area, without edge cancellation.
For the smaller cases the checker also constructs and verifies every tile.
"""

from collections import Counter
from itertools import combinations
from math import gcd


def require(condition, *details):
    if not condition:
        raise ArithmeticError(details)


def sub(p, q):
    return p[0] - q[0], p[1] - q[1]


def add(p, q):
    return p[0] + q[0], p[1] + q[1]


def mul(n, p):
    return n * p[0], n * p[1]


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


def norm(p):
    x, y = p
    return x * x + x * y + y * y


def edges(polygon):
    return zip(polygon[-1:] + polygon[:-1], polygon)


def side(p, q, r):
    return det(sub(q, p), sub(r, p))


def inside(polygon, pt):
    return all(side(p, q, pt) >= 0 for p, q in edges(polygon))


def area(polygon):
    return sum(det(p, q) for p, q in edges(polygon))


def convex(polygon):
    return all(inside(polygon, v) for v in polygon) and area(polygon) > 0


def separated(A, B):
    for X, Y in ((A, B), (B, A)):
        for p, q in edges(X):
            if p != q and all(side(p, q, r) <= 0 for r in Y):
                return True
    return False


def partition(board, parts):
    require(convex(board), board)
    for p in parts:
        require(convex(p) and all(inside(board, v) for v in p), p)
    for p, q in combinations(parts, 2):
        require(separated(p, q), "overlap", p, q)
    require(sum(map(area, parts)) == area(board), "area mismatch")


def seed(a, b, c):
    require(0 < a < b and c*c == a*a + a*b + b*b)
    k = (b + 2*a - 1) // (2*a)
    m = k + 1
    r = c - b
    d = a - r
    x = m*b - k*c
    z = c - m*a
    h = m*r - a
    t = b - k*a

    X, Y = (c, 0), (0, c)
    V = sub(X, Y)
    L, F, G = (a, -a-b), (b, a), (a+b, -b)
    O, H, U = (0, 0), mul(m*a*b, X), mul(m*b*(a+b), Y)
    A = mul(a*x, X)
    B = add(A, mul(h*c, Y))
    D = mul(m*b*d, Y)
    C = add(D, A)
    Z = add(D, mul(t*c, X))
    T = add(A, mul(k*a*b, F))
    S = sub(T, mul(h*b, L))
    R = sub(H, mul(h*b, L))
    P = add(D, mul(k*a*b, F))
    Q = add(D, mul(k*b*c, Y))
    I = add(Q, mul(a*b, Y))
    J = add(I, mul(a*(c-a), V))
    K = add(Q, mul(d*b, V))
    M = add(K, mul(a*b, Y))
    N = add(K, mul(a*a, V))
    W = add(Q, mul(a*r, L))
    Wp = add(W, mul(a*b, G))
    W1 = add(W, mul(a*(2*b-c), L))
    W2 = add(W1, mul(a*b, G))

    # Each tuple contains two steps, the physical polygon, and the
    # coordinates of all but its first point from the grid table.
    pieces = [
        (a,X,b,Y, [O,A,C,D], [(x,0),(x,m*d),(0,m*d)]),
        (b,X,a,Y, [B,Z,C], [(z,z),(0,z)]),
        (c,X,b,F, [A,H,T], [(k*a,0),(0,k*a)]),
        (c,Y,a,F, [A,T,S,B], [(0,k*b),(h,k*b-h),(h,0)]),
        (a,G,b,L, [T,H,R,S], [(k*a,0),(k*a,-h),(0,-h)]),
        (c,X,b,F, [D,Z,S,P], [(t,0),(t,k*a-t),(0,k*a)]),
        (c,Y,a,F, [D,P,Q], [(0,k*b),(k*b,0)]),
        (a,L,b,G, [Q,W,N], [(r,0),(r,r)]),
        (a,L,b,G, [N,Wp,J,M], [(0,d),(d-c,d),(-c,0)]),
        (b,V,a,Y, [Q,K,M,I], [(d,0),(d,b),(0,b)]),
        (a,V,b,Y, [K,N,M], [(a,0),(0,a)]),
        (a,V,b,Y, [I,J,U], [(c-a,0),(0,c-a)]),
        (a,L,b,G, [W,W1,W2,Wp], [(2*b-c,0),(2*b-c,a),(0,a)]),
        (b,L,a,G, [W1,P,R,W2], [(k*b-a,0),(k*b-a,b),(0,b)]),
    ]
    return m, [O,H,U], pieces


def point(origin, u, v, ij):
    i, j = ij
    return add(origin, add(mul(i, u), mul(j, v)))


def expand(polygon, u, v, grid, diagonal):
    # Enumerate both triangles of each lattice cell in the bounding box.
    # Convexity reduces containment to the three vertices.
    ii, jj = zip(*grid)
    for i in range(min(ii), max(ii)):
        for j in range(min(jj), max(jj)):
            A = point(polygon[0], u, v, (i, j))
            B, D = add(A, u), add(A, v)
            C = add(B, v)
            triangles = ([[A,B,C], [A,C,D]] if diagonal == 1
                         else [[A,B,D], [B,C,D]])
            for tri in triangles:
                if all(inside(polygon, p) for p in tri):
                    yield tri if area(tri) > 0 else tri[::-1]


def verify(a, b, c, full=False):
    m, board, pieces = seed(a, b, c)
    expected = sorted((length*c)**2 for length in (a, b, c))
    active, tiles = [], []
    for i, X, j, Y, polygon, coords in pieces:
        u, v = mul(i,X), mul(j,Y)
        grid = [(0,0)] + coords
        require(polygon == [point(polygon[0], u, v, ij) for ij in grid],
                "grid table", polygon)
        diagonal = 1 if c not in (i, j) and norm(add(u,v)) == (c*c)**2 else -1
        require(sorted((norm(u),norm(v),norm(add(u,mul(diagonal,v)))))
                == expected, "wrong cell", i, X, j, Y)
        for p, q in edges(grid):
            dx, dy = sub(p, q)
            require(dx == 0 or dy == 0 or dx == diagonal*dy, p, q)
        if area(polygon) == 0:
            require(all(side(p, q, r) == 0 for p,q in edges(polygon)
                        for r in polygon))
            continue
        active.append(polygon)
        if full:
            local = list(expand(polygon, u, v, grid, diagonal))
            require(sum(map(area, local)) == area(polygon))
            tiles.extend(local)
    partition(board, active)
    N = m*m*b*(a+b)
    require(area(board) == N*a*b*c*c)
    if full:
        require(len(tiles) == N)
        for ti in tiles:
            require(sorted(norm(sub(p, q)) for p, q in edges(ti)) == expected)
        partition(board, tiles)
    return N


def triples(n):
    for j in range(1, n+1):
        for i in range(1, j):
            if gcd(i,j) == 1:
                g = gcd(3,j-i)
                a, b = (j*j-i*i)//g, i*(2*j+i)//g
                yield min(a,b), max(a,b), (j*j+j*i+i*i)//g


def run():
    for abc in [(3,5,7), (7,8,13), (11,24,31), (32,45,67),
                (16,39,49), (55,57,97), (104,105,181)]:
        full = abc[0] <= 7
        print(abc, verify(*abc, full=full), "full" if full else "regions")
    tested = set(triples(100))
    signs = Counter()
    for a,b,c in sorted(tested):
        verify(a, b, c)
        m = 1 + (b + 2*a - 1)//(2*a)
        signs[(c > m*a) - (c < m*a)] += 1
    print(len(tested), "distinct triples, signs of z", sorted(signs.items()))
    # Damage a control while preserving the number and total area of pieces.
    _, board, pieces = seed(3,5,7)
    polygons = [p for _,_,_,_,p,_ in pieces]
    polygons[0] = [add(v,(1,0)) for v in polygons[0]]
    try:
        partition(board, polygons)
    except ArithmeticError:
        print("Rejected a shifted piece")
    else:
        raise ArithmeticError("damaged control passed")


if __name__ == "__main__":
    run()
