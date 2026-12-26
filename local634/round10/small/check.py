"""Finite case of the 76-tile terminal-owner bound. Python 3, standard library."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from typing import NamedTuple


def add(p, q):
    return p[0] + q[0], p[1] + q[1]


def neg(p):
    return -p[0], -p[1]


def sub(p, q):
    return add(p, neg(q))


def axes(hand):
    return ((10, 0), (0, 9)) if hand == 1 else ((-9, 0), (0, -10))


def bounds(points):
    xs, ys = zip(*points)
    return min(xs), max(xs), min(ys), max(ys)


def box_overlap(a, b):
    return a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3]


def overlap(a, b):
    """Interior overlap of two coordinate rectangles or right triangles."""
    if not box_overlap(bounds(a), bounds(b)):
        return False
    for polygon in (a, b):
        if len(polygon) == 3:
            dx, dy = sub(polygon[2], polygon[1])
            s = [dx*y - dy*x for x, y in a]
            t = [dx*y - dy*x for x, y in b]
            if max(s) <= min(t) or max(t) <= min(s):
                return False
    return True


class Cell(NamedTuple):
    hand: int
    low: tuple

    def ends(self):
        return tuple(add(self.low, v) for v in axes(self.hand))

    def high(self):
        return add(self.low, add(*axes(self.hand)))

    def polygon(self):
        x, y = self.ends()
        return self.low, x, self.high(), y

    def box(self):
        return bounds((self.low, self.high()))


def ordered(it):
    return tuple(sorted(it))


def endpoints(level):
    return ordered(p for cell in level for p in cell.ends())


def difference(a, b):
    """Sorted multiset difference. Return None if b is not contained."""
    rest = list(a)
    for p in b:
        if p not in rest:
            return None
        rest.remove(p)
    return tuple(rest)


def normalize(levels):
    origin = levels[0][0].low
    return tuple(ordered(Cell(c.hand, sub(c.low, origin)) for c in level)
                 for level in levels)


def reverse(levels):
    return tuple(ordered(Cell(c.hand, neg(c.high())) for c in level)
                 for level in reversed(levels))


def disjoint(cells):
    boxes = [c.box() for c in cells]
    return not any(box_overlap(a, b) for a, b in combinations(boxes, 2))


def seeds():
    """Enumerate connected matchings of two consecutive ordered levels."""
    result = set()
    for hands in product((-1, 1), repeat=4):
        vectors = [axes(h) for h in hands]
        for x, y in product(permutations(range(4), 2), repeat=2):
            # Each equation (u,v,d) asks for L_v = L_u + d.
            eqs = []
            for i, k in enumerate(x):
                j = 2 + k//2
                eqs.append((i, j, sub(add(*vectors[i]), vectors[j][k % 2])))
            for j, k in enumerate(y, start=2):
                i = k//2
                eqs.append((i, j, vectors[i][k % 2]))
            loc = {0: (0, 0)}
            for _ in range(3):
                for i, j, d in eqs:
                    if i in loc:
                        loc.setdefault(j, add(loc[i], d))
                    if j in loc:
                        loc.setdefault(i, sub(loc[j], d))
            if len(loc) != 4 or any(sub(loc[j], loc[i]) != d for i, j, d in eqs):
                continue
            cells = [Cell(h, loc[i]) for i, h in enumerate(hands)]
            if disjoint(cells):
                result.add(normalize((ordered(cells[:2]), ordered(cells[2:]))))
    return result


@lru_cache(None)
def follow(a, b):
    lows = difference(endpoints(b), (cell.high() for cell in a))
    if lows is None:
        return ()
    result = set()
    for hands in product((-1, 1), repeat=2):
        c = ordered(Cell(h, p) for h, p in zip(hands, lows))
        if disjoint(b+c) and difference(endpoints(c), (v.high() for v in b)) is not None:
            result.add(c)
    return tuple(result)


def extend(seq, extra):
    if not extra:
        yield seq
        return
    for c in follow(*seq[-2:]):
        if all(not box_overlap(u.box(), v.box())
               for level in seq[:-1] for u in level for v in c):
            yield from extend(seq+(c,), extra-1)


def skeletons(initial):
    result = set()
    for pair in initial:
        for before in range(17):
            for right in extend(pair, 16-before):
                for both in extend(reverse(right), before):
                    result.add(normalize(reverse(both)))
    return result


def axial_edges(polygons):
    # k indexes the constant coordinate. Orient by coordinate traversal.
    for polygon in polygons:
        for u, v in zip(polygon, polygon[1:]+polygon[:1]):
            for k in (0, 1):
                if u[k] == v[k]:
                    a, b = u[1-k], v[1-k]
                    yield (k, u[k]), (1 if a < b else -1), min(a,b), max(a,b)


def runs(edges):
    net = Counter()
    for line, sign, a, b in edges:
        for i in range(a, b):
            net[line, i] += sign
    result = []
    for line, sign, i in sorted((line, s, i) for (line, i), s in net.items() if s):
        assert abs(sign) == 1
        if result and result[-1][:2] == (line, sign) and result[-1][3] == i:
            a = result.pop()[2]
        else:
            a = i
        result.append((line, sign, a, i+1))
    return result


def completions(seq, *, with_ends=False):
    highs = difference(endpoints(seq[0]), (v.low for v in seq[1]))
    lows = difference(endpoints(seq[-1]), (v.high() for v in seq[-2]))
    if highs is None or lows is None:
        return
    cells = tuple(v.polygon() for level in seq for v in level)
    seen = set()
    for hands in product((-1, 1), repeat=4):
        triangles = []
        for i, (p, h) in enumerate(zip(highs+lows, hands)):
            shift = sub if i < 2 else add
            triangles.append((p,) + tuple(shift(p, v) for v in axes(h)))
        key = ordered(triangles)
        if key in seen:
            continue
        seen.add(key)
        if any(overlap(a, b) for a, b in combinations(triangles, 2)):
            continue
        if any(overlap(a, b) for a in cells for b in triangles):
            continue
        edges = list(axial_edges(cells+key))
        banks = runs(edges)
        if all((b-a) % 19 == 0 for _, _, a, b in banks):
            yield (edges, banks, tuple(triangles), hands) if with_ends else (edges, banks)


def junctions(edges, banks, D):
    """Insert compulsory outside shorts. Cut blocks at common endpoints."""
    lines = defaultdict(list)
    for line, s, a, b in edges:
        lines[line].append((a*D, b*D, s))
    for line, s, a, b in banks:
        for i in range(a*D, b*D, 19):
            lines[line].append((i, i+19, -s))
    total = 0
    for row in lines.values():
        end = None
        counts = {-1: 0, 1: 0}
        for a, b, s in sorted(row):
            if end is None or a >= end:
                if end is not None:
                    assert counts[-1] == counts[1]
                total -= 2
                counts = {-1: 0, 1: 0}
            total += 1
            counts[s] += b-a
            end = b if end is None else max(b, end)
        assert counts[-1] == counts[1]
    return total


def main():
    initial = seeds()
    all_levels = skeletons(initial)
    print("Seeds and skeletons", len(initial), len(all_levels))
    assert (len(initial), len(all_levels)) == (48, 176)
    longest = Counter()
    costs = {9: Counter(), 10: Counter()}
    for seq in all_levels:
        for edges, banks in completions(seq):
            length = max((b-a)//19 for _, _, a, b in banks)
            longest[length] += 1
            for D in costs:
                cost = junctions(edges, banks, D)
                costs[D][cost] += 1
                if length == 7:
                    assert cost == 18*D+38
    print("Candidates", sum(longest.values()))
    print("Longest bank (multiples of 19D)", sorted(longest.items()))
    assert sum(longest.values()) == 1488 and min(longest) == 7 and longest[7] == 8
    for D, hist in costs.items():
        print("D, minimum, multiplicity", D, min(hist), hist[min(hist)])
        assert min(hist) == 18*D+34 and hist[min(hist)] == 8


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions before running this verification.")
    main()
