"""Generate and validate the tilings used in Theorem 2, using integer arithmetic.

One JSON record per line with --export. First record is the outer triangle.
A point (x,y) means (xE+yW)/u, where E,W are unit vectors, 2 cos(E,W)=v/u.
Layout after Ahraz Arifuddin, Three directions for the same strip, Dec 2026.
"""

import argparse
from collections import Counter
import json
from math import gcd


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(point, n, direction):
    return point[0] + n * direction[0], point[1] + n * direction[1]


def minus(point):
    return -point[0], -point[1]


def cells(start, x, y, cols, rows=None):
    """Integer grid, in a parallelogram or a triangular array."""
    for i in range(cols):
        base = step(start, i, x)
        for j in range(rows if rows is not None else cols - i):
            p = step(base, j, y)
            q, r = step(p, 1, x), step(p, 1, y)
            yield p, q, r
            if rows is not None or i+j+1 < cols:
                yield q, step(q, 1, y), r


def subdivide(p, q, r, n):
    def unit(end):
        dx, dy = step(end, -1, p)
        require(dx % n == dy % n == 0, "nonintegral grid")
        return dx // n, dy // n
    yield from cells(p, unit(q), unit(r), n)


def threshold(r):
    require(r >= 7 and r % 2, "expected odd r >= 7")
    return 2*r + 4 + 4*((r+1)//4)


def layout(r, t):
    require(t >= threshold(r) and t % 2 == 0, "expected even t >= T(r)")
    u, v, g = r-2, r+2, t//2
    a, b, c = u*u, v*v-u*u, u*v
    m = (u+3)//4
    h, j = g-v-m, m
    O = (0, 0)
    E, W, J, H = (u, 0), (0, u), (v, -u), (-u, v)

    def scale(n, direction):
        return step(O, n, direction)

    def stack(p, axis, centre, side, index, depth):
        for s in range(index, index+depth):
            left, right = 4*s-u, 4*s
            require(left >= 0, "negative width")
            yield from cells(p, scale(a, axis), scale(b, side), left, u)
            q = step(p, left*a, axis)
            U, V = step(q, u*b, side), step(q, u*a, axis)
            Z = step(V, v*b, centre)
            yield from subdivide(q, U, V, u)
            yield from subdivide(U, V, Z, v)
            yield from cells(V, scale(c, axis), scale(b, centre), right, v)
            p = step(p, u*b, side)

    S, Y, R = scale(b*c, J), scale(h*u*b, W), scale(-a*b, H)
    A = step(scale(-j*v*b, E), -b*c, W)
    B, C = step(S, h*v*b, E), step(Y, -j*u*b, J)
    yield A, B, C
    yield from stack(O, J, E, W, v, h)
    yield from stack(Y, minus(W), minus(E), minus(J), h, j)
    yield from stack(O, minus(E), minus(W), minus(H), m, u)
    yield from cells(A, scale(b, E), scale(c, W), j*v-m*u, b)
    yield from subdivide(O, R, S, b)


def verify(r, t, records):
    """Verify metric, area, count and the entire oriented boundary chain."""
    u, v = r-2, r+2
    b = 8*r
    require(0 < u < v < 2*u and t > 0 and t % 2 == 0, "invalid target")
    events = Counter()

    def triangle(vertices, sides, sign):
        p, q, z = vertices
        det = (q[0]-p[0])*(z[1]-p[1]) - (z[0]-p[0])*(q[1]-p[1])
        require(det != 0, "zero area")
        if det < 0:
            q, z = z, q
        lengths = []
        for x, y in ((p, q), (q, z), (z, p)):
            dx, dy = step(y, -1, x)
            lengths.append(u*(dx*dx+dy*dy)+v*dx*dy)
            d = gcd(dx, dy)
            if dx < 0 or (dx == 0 and dy < 0):
                d = -d
            direction = dx//d, dy//d
            events[direction, x] += sign
            events[direction, y] -= sign
        require(sorted(lengths) == sides, "side lengths")
        return abs(det)

    records = iter(records)
    expected = sorted(u**3 * (t//2 * b * s)**2 for s in (u, u, v))
    area = triangle(next(records), expected, -1)
    tile = sorted(u**3 * s**2 for s in (u*u, b, u*v))
    count = 0
    for vertices in records:
        area -= triangle(vertices, tile, 1)
        count += 1
    require(count == 2*r*t*t, "tile count")
    require(area == 0, "area balance")
    require(not any(events.values()), "uncancelled directed edge")
    return count


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("r", type=int)
    cli.add_argument("t", type=int, nargs="?")
    cli.add_argument("--export", action="store_true")
    args = cli.parse_args()
    t = threshold(args.r) if args.t is None else args.t
    triangles = layout(args.r, t)
    if args.export:
        for record in triangles:
            print(json.dumps(record))
    else:
        print(verify(args.r, t, triangles), "tiles verified")
