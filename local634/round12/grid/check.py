"""Finite arithmetic for the shallow midpoint theorem. Python 3."""
from itertools import combinations_with_replacement
from typing import NamedTuple


class Child(NamedTuple):
    m: int
    current: int
    G: int
    positive: int
    matched: int


def children(D):
    for m in range(1, 33):
        for J in (-1, 0, 1):
            if 19*abs(J) > m or (m-J) % 2:
                continue
            B = (m-19*J)//2
            G = 10*B + (81 if D == 9 else 90)*J
            if G+9*J > 9*17:
                continue
            estimate = (D*(18*19-(m-2)-19*J)+37)//38
            yield Child(m,J,G,max(estimate,D*(B+9*J)),B)


def possible(group, I):
    G = sum(c.G for c in group)
    cap = 10*I - (G+8)//9
    required = sum(c.positive for c in group)
    if len(group) == 1:
        required += group[0].matched
    return G <= 9*I and required <= cap


def main():
    for D in (9,10):
        items = list(children(D))
        assert min(c.positive for c in items) >= 78
        singles = [c.m for c in items if possible([c],9-c.current)]
        assert all(not c.current for c in items if possible([c],9-c.current))
        assert singles == ([2,4,6,8] if D == 9 else [])
        assert not any(possible([c],8-c.current) for c in items)
        pairs = []
        for u,v in combinations_with_replacement(items,2):
            assert not possible([u,v],16-u.current-v.current)
            if possible([u,v],17-u.current-v.current):
                assert u.current == v.current == 0
                pairs.append((u.m,v.m))
        assert (len(pairs),max((sum(p) for p in pairs),default=0)) == (
            (20,18) if D == 9 else (0,0))
        print('D, sole m at branch current <=9, sibling pairs',D,singles,pairs)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
