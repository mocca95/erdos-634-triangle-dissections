"""Compare the Sturm code with the known rational roots of products."""
from collections import Counter
from fractions import Fraction as Q
from random import Random

import ratios as R

rng = Random(62532233)


def pol():
    sign = rng.choice((-1, 1))
    roots = [Q(rng.randrange(-3, 6), rng.randrange(1, 6)) for _ in range(rng.randrange(4))]
    p = [sign]
    for x in roots:
        p = [-a*x.numerator + b*x.denominator for a, b in zip(p + [0], [0] + p)]
    return tuple(p), set(roots)


def evalp(g, x):
    return sum(c*x**i for i, c in enumerate(g[0]))


def one():
    equal, positive, forbidden = ([pol() for _ in range(rng.randrange(m))] for m in (3, 5, 4))
    a, b = sorted(rng.sample([Q(i,k) for k in (1, 2, 7) for i in range(-4, 7)], 2))
    if a == b:
        return "empty interval"
    if equal:
        p = set.intersection(*(g[1] for g in equal))
        y = sum(a < r < b and all(evalp(g,r)>0 for g in positive) and
                all(evalp(g,r) for g in forbidden) for r in p)
    else:
        p = sorted({a, b} | {r for g in positive for r in g[1] if a < r < b})
        y = R.INF if any(all(evalp(g, (l+r)/2) > 0 for g in positive)
                         for l, r in zip(p, p[1:])) else 0
    z = R.in_interval(*[{g[0] for g in lst} for lst in (equal, positive, forbidden)], a, b)
    assert y == z, (a, b, equal, positive, forbidden, y, z)
    return z


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    # Arbitrary cubics may admit three roots. Shape equations have extra restrictions.
    print(Counter(one() for _ in range(12000)))
    # Two distinct triangles occur in the same abstract system of rows.
    # This is a unit test, with no assertion of a corresponding map.
    angles = ((1,1,-1),)
    lengths = ((4,7,-8),)
    excluded = ((4,-3,0),(12,-5,0))
    for k in range(3):
        assert R.ratios(angles, lengths, excluded[:k], 0) == 2-k
    print("Two, one and zero surviving shape roots verified")
