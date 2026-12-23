"""Finite side counts used in apex.md and wall.md. Proofs are in the notes."""
from itertools import product


def counts(n):
    for a, c in product(range(1+n//90), range(1+n//100)):
        b, r = divmod(n-90*a-100*c, 19)
        if b >= 0 and not r:
            yield a, b, c


def check():
    for n, maximum in ((1710,9), (1729,9), (1629,8)):
        assert max(c for a,b,c in counts(n)) == maximum
    assert [row for row in counts(1719) if row[2]>=10] == [(0, 1, 17)]
    for j in range(1,10):
        assert list(counts(19*j)) == [(0, j, 0)]
        assert list(counts(90*j)) == [(j, 0, 0)]
        if j<9:
            assert list(counts(100*j)) == [(0, 0, j)]
    assert [(n,a,b,c) for n in range(10)
            for a,b,c in counts(1900-100*n) if a+b and c>=10] == [(0,10,0,10)]
    print("Side counts, purity and the length-ten exception checked.")


if __name__ == "__main__":
    check()
