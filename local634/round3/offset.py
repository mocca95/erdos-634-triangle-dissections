"""Finite lower bounds on YO gap at marked tile vertices. See offset.md."""
from fractions import Fraction
from functools import lru_cache

RADIUS = 42
ROUNDS = 44
CAP = 30000  # integer hundredths, 300 < gap at X
# name      alpha, beta, exponent change, first and last lengths in hand 0
ALPHA, BETA, GAMMA, FLAT = range(4)
SECTORS = ((1, 0, 2, 100, 19), (0, 1, -3, 90, 100),
           (2, 1, 1, 19, 90), (3, 2, 0, 0, 0))


@lru_cache(None)
def projection(j):
    """Gap decrease per unit of +w^j, exactly."""
    if j in (0, 1):
        return Fraction(1 - j)
    step = 1 if j < 0 else -1
    return Fraction(9, 10) * projection(j + step) - projection(j + 2 * step)


def wall_marks(s, j, a, b):
    """All marks in a straight fan from -w through the inward half-plane."""
    for t, (x, y, k, _, _) in enumerate(SECTORS[:3]):
        if a >= x and b >= y:
            yield s, j, t
            yield from wall_marks(-s, j + k, a - x, b - y)


WALL = set(wall_marks(-1, 1, 3, 2))


@lru_cache(None)
def rises(s, j):
    return s * projection(j) > 0


@lru_cache(None)
def successor(s, j, t, hand, side):
    """A positive step to an endpoint, in the same counterclockwise triangle."""
    _, _, k, f, g = SECTORS[t]
    if hand:
        f, g = g, f
    turn = 1 if hand == 0 else -1
    if side == 0:  # follow the first ray, now the last ray in reverse
        n = f
        u = (t + turn) % 3
        mark = s, j - SECTORS[u][2], u, hand
    else:  # follow the last ray, now the first ray in reverse
        n = g
        s, j = -s, j + k
        u = (t - turn) % 3
        mark = -s, j, u, hand
    if rises(s, j):
        height = (100 * s * n * projection(j)) // 1
        charge = int(n != 19 and j % 3 != 1)
        return height, charge, mark


def update(old, level):
    """One synchronous update for the lower bound at a fixed charge threshold."""

    @lru_cache(None)
    def cost(s, j, t, hand):
        value = 0
        for side in (0, 1):
            item = successor(s, j, t, hand, side)
            if item is not None:
                height, charge, mark = item
                key = (max(0, level - charge), *mark)
                value = max(value, height + old.get(key, 0))
        return value

    @lru_cache(None)
    def fan(s, j, a, b, allow_flat, need_rise):
        if a == b == 0:
            return CAP if need_rise else 0
        best = CAP
        for t, (x, y, k, _, _) in enumerate(SECTORS):
            if a < x or b < y or (t == FLAT and not allow_flat):
                continue
            if t == FLAT:
                local, up = 0, False
            else:
                local = min(cost(s, j, t, 0), cost(s, j, t, 1))
                up = rises(s, j) or rises(-s, j + k)
            if local >= best:
                continue
            tail = fan(-s, j + k, a - x, b - y,
                       allow_flat and t != FLAT, need_rise and not up)
            best = min(best, max(local, tail))
        return best

    end = min(fan(s, 1, 6, 4, True, True) for s in (-1, 1))
    new = {}
    for j in range(-RADIUS, RADIUS + 1):
        for s in (-1, 1):
            for t, (x, y, k, _, _) in enumerate(SECTORS[:3]):
                on_wall = (s, j, t) in WALL
                up = rises(s, j) or rises(-s, j + k)
                tail = fan(-s, j + k, 6 - x, 4 - y, True, not up)
                if on_wall:
                    tail = min(tail, end)
                for hand in (0, 1):
                    value = min(CAP, max(cost(s, j, t, hand), tail))
                    if on_wall and level == 0:
                        value = 0
                    new[level, s, j, t, hand] = value
    fan.cache_clear()
    cost.cache_clear()
    return new


def main():
    bounds = {}
    for i in range(1, ROUNDS + 1):
        row = {}
        for level in range(3):
            row.update(update(bounds, level))
        bounds = row
        if i in (1, 10, 20, 30, 38, ROUNDS):
            print(i, bounds[2, -1, 0, ALPHA, 1], bounds[2, 1, 2, BETA, 1])
    for label, mark, expected in (
        ("d", (1,-2,ALPHA,0), (8100,10738)),
        ("h", (-1,1,ALPHA,1), (9000,12431)),
        ("D", (-1,0,ALPHA,1), (8100,10738))):
        pair = tuple(bounds[(h,*mark)] for h in (1,2))
        print(label, *pair)
        assert pair == expected
    if bounds[2, -1, 0, ALPHA, 1] <= 9900:
        raise ArithmeticError("insufficient gap bound")


if __name__ == "__main__":
    main()
