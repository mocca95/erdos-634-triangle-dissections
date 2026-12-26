"""Rational checks for the axial-chain perimeter and junction estimates."""

from fractions import Fraction as Q
from itertools import permutations


def fan_test():
    # Represent angles by (pi coefficient modulo 2, beta coefficient).
    # At a true corner each unoriented axis is fixed by the second entry.
    cases = 0
    for turns in (1, 2):
        for fan in set(permutations((1, -1) * turns)):
            # +1 angle beta, -1 angle pi-beta.
            rays = [(0, 0)]
            corners = []
            for delta in fan:
                i, j = rays[-1]
                rays.append(((i + (delta < 0)) % 2, j + delta))
                corners.append((i, j, min(j, j + delta)))
                corners.append((*rays[-1], min(j, j + delta)))
            assert rays[-1] == (turns % 2, 0)
            for i, j, index in corners:
                # The outgoing direction must have opposite pi parity to
                # the ray pointing back along the incoming edge.
                assert any(
                    o != i and k == index and abs(l - j) <= 1
                    for o, l, k in corners
                )
                cases += 1
    assert cases == 56


def atan_inv(n, terms):
    return sum(Q((-1) ** i, (2 * i + 1) * n ** (2 * i + 1)) for i in range(terms))


def perimeter_test():
    # Alternating sums and Machin's identity bound pi.
    lower = 16 * atan_inv(5, 6) - 4 * atan_inv(239, 3)
    upper = 16 * atan_inv(5, 7) - 4 * atan_inv(239, 2)
    for d, minimum, maximum, small, medium, charge in (
        (9, Q("117.5"), 118, 100, 107, 94),
        (10, Q("126.2489"), Q("126.25"), 118, 113, 108),
    ):
        cos_delta = Q(19 - d, 2 * d)
        t2 = 45**2 * (1 - cos_delta**2)
        assert lower**2 * t2 > minimum**2
        assert upper**2 * t2 < maximum**2
        cos_beta = 3 * cos_delta - 4 * cos_delta**3
        assert Q(344 * d, 19) ** 2 * (1 + cos_beta) / 2 > (60 + small) ** 2
        assert 4 * 60 * minimum > (60 + medium) ** 2
        assert min(small, medium) > charge - 2
        qmax = Q((19 + d) ** 2, 4) - minimum
        uniform = 19 * d - qmax
        assert uniform + min(d, 68 - d) > charge - 2
        # Diameter inequality, and the two transfer cases.
        cap, hmin = (118, 47) if d == 9 else (128, 54)
        ell2 = Q(172 * d, 19) ** 2 * (1 + cos_beta) / 2
        ell = Q("81.08") if d == 9 else Q("90.19")
        t = Q("37.416") if d == 9 else Q("40.186")
        assert ell**2 < ell2 and t**2 < t2
        assert ell**2 > 4 * t2 and (lower * ell**2) ** 2 > (480**2) * t2
        assert lower * ell / 2 + 120 * (2 * t / ell - 1) > cap
        assert uniform + min(3 * d, 68 - d) > cap
        assert charge == 2 * hmin
        for m in (120, 128):
            assert 4 * minimum * m > (cap + m - d) ** 2
        for m in (120, 361):
            rhs = cap - (2 - Q(17, d)) * hmin + Q(17 * m, 38)
            assert 4 * minimum * m > rhs**2
            assert 38**2 * minimum > (rhs + 361 - m) ** 2
        if d == 9:
            assert uniform > charge - 2
            continue
        for first, last, z in ((128, 276, Q(201, 200)), (278, 360, Q(199, 200))):
            assert z * 19 * (19 + d) < 722
            assert z**2 * maximum <= first
            for m in range(first, last + 1, 2):
                assert 19 * (19 + d) - m - (361 - m) / z - qmax * z > charge - 2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions before running this verification.")
    fan_test()
    perimeter_test()
    for j, bound in enumerate((120, 127, 128)):
        assert max(
            min(2 * a * z + j, 19 * j + (19 - a) * (19 - j - z))
            for a in range(1, 19, 2)
            for z in range(1, 20)
        ) == bound
    print("All 56 corner incidences, rational perimeter bounds and transfer checks passed.")
