"""Cross-check the small sums with no brackets, DFS or words.py.

Number triangles in order of first encounter, with local dart zero for
each such encounter. The first cycle is rooted at the marked white dart
paired with triangle zero's dart zero. Each subsequent cycle starts from
the first unused dart of the already-discovered triangles. Connectedness
makes this ordering possible. This code shares only the final shape tests
with the word enumeration.
"""
from collections import Counter
from itertools import product, permutations, combinations
import sys

import ratios as R


def genmaps(n):
    def go(cycles, cur, t, available):
        if len(cur) >= 2 + (not cycles):
            if available:
                d = min(available)
                yield from go(cycles + [cur], [d], t, available - {d})
            elif t == n:
                yield cycles + [cur]
        if t < n:
            yield from go(cycles, cur + [3*t], t + 1, available | {3*t+1, 3*t+2})
        for d in available:
            yield from go(cycles, cur + [d], t, available - {d})
    yield from go([], [0], 1, {1, 2})


def sub(x, y):
    return R.primitive(tuple(a-b for a, b in zip(x, y)))


def ordered_labels(v):
    order = sorted(range(3), key=lambda j: (v[j], j))
    return tuple(order.index(i) for i in range(3))


def test(n):
    stats = Counter()
    accepted = Counter()
    L = 3*n
    r = [i+1 if i%3 != 2 else i-2 for i in range(L)]
    black = [list(range(3*t, 3*t+3)) for t in range(n)]
    opts = [set(permutations(k)) for k in ((0,1,2), (0,0,2), (0,1,1), (0,0,0))]
    for whites in genmaps(n):
        stats["connected"] += 1
        w = [None]*L
        for f in whites:
            for i, j in zip(f, f[1:] + f[:1]):
                w[i] = j
        a = [None]*L
        V = 0
        for i in range(L):
            if a[i] is not None:
                continue
            u = i
            while a[u] is None:
                a[u] = V
                u = r[w[u]]
            V += 1
        if V != 2 + 2*n - len(whites):
            continue
        stats["planar"] += 1
        if any(len({a[i] for i in f}) < len(f) for f in whites + black):
            continue
        stats["maps"] += 1
        b = [a[r[i]] for i in range(L)]  # start corners on the white banks
        corners = [[] for _ in range(V)]
        for i in range(L):
            corners[a[i]].append(r[i])
        if max(map(len, corners)) > 42:
            continue
        outer = {b[i] for i in whites[0]}
        for p, q in combinations(whites[0][1:], 2):
            end = {b[0], b[p], b[q]}
            for marks in product(*(combinations(f, 2) for f in whites[1:])):
                mask = {0, p, q}.union(*marks)
                flat = [b[i] for f in whites[1:] for i in f if i not in mask]
                if len(set(flat)) != len(flat) or set(flat) & outer:
                    continue
                h = [1 if j in flat or j in outer else 2 for j in range(V)]
                rows = [(sum((corners[j] for j in end), []), 1)]
                rows += [(corners[j], h[j]) for j in range(V) if j not in end]
                if sum(t for f, t in rows) != n or any(not t < len(f) <= 42 for f, t in rows):
                    continue
                stats["marked"] += 1
                banks = []
                for f, (x, y) in zip(whites[1:], marks):
                    i, j = map(f.index, (x, y))
                    banks.append((f[i:j], (f[j:] + f[:i])[::-1]))

                def hist(ds):
                    return tuple(sum(labels[d] == i for d in ds) for i in range(3))

                for e in range(4):
                    for z in product(opts[e], repeat=n):
                        # Resolve ties using local order rather than word positions.
                        labels = sum((ordered_labels(v) for v in z), ())
                        angle = {sub(hist(f), (t,t,t)) for f, t in rows} - {(0,0,0)}
                        if any(min(g) >= 0 or max(g) <= 0 for g in angle):
                            continue
                        eq = {sub(hist(u), hist(v)) for u, v in banks} - {(0,0,0)}
                        if any(min(g) >= 0 or max(g) <= 0 for g in eq):
                            continue
                        neq = {sub(hist(u[:i]), hist(v[:j])) for u, v in banks
                               for i in range(1, len(u)) for j in range(1, len(v))}
                        if (0,0,0) in neq:
                            continue
                        k = R.ratios(tuple(sorted(angle)), tuple(sorted(eq)), tuple(sorted(neq)), e)
                        if k:
                            accepted[k] += 1
    print(n, dict(stats), dict(accepted), flush=True)
    return stats["maps"], stats["marked"], accepted


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    expected = [(1, 1, {1: 1, R.INF: 12}), (5, 3, {1: 3, R.INF: 6}),
                (61, 19, {1: 7}), (985, 162, {1: 16, R.INF: 18})]
    for n in range(1, 1 + (int(sys.argv[1]) if len(sys.argv) > 1 else 3)):
        result = test(n)
        if n <= len(expected):
            assert result == expected[n-1]
