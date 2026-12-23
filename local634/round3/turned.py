"""Finite local checks for the half-turned seven-layer trapezoid."""
from fractions import Fraction as F
from offset import SECTORS, ALPHA, BETA, GAMMA, FLAT, projection

GAP = F(361, 100)

def sectors(s, j, a, b, allow_flat):
    if a == b == 0:
        yield ()
        return
    for t, (x, y, k, _, _) in enumerate(SECTORS):
        if x > a or y > b or (t == FLAT and not allow_flat):
            continue
        for tail in sectors(-s, j + k, a-x, b-y, allow_flat and t != FLAT):
            yield ((s, j, t),) + tail

def geometry(s, j, t, i):
    _, _, k, f, g = SECTORS[t]
    if i:
        f, g = g, f
    for sign, index, length in ((s, j, f), (-s, j+k, g)):
        yield sign, index, length, sign * length * projection(index)

def legal(drop):
    return drop == 19 or drop <= 19 - GAP

def local_check():
    start = (1, 2, 5, 4, True)
    fans = list(sectors(*start))
    contact, flats, types = set(), set(), set()
    for fan in fans:
        possible = []
        for p in fan:
            choices = [tuple(geometry(*p, i)) for i in [0,1]]
            choices = [c for c in choices if all(legal(r[-1]) for r in c)]
            possible.append(choices)
        if not all(possible):
            continue
        contact.update(ray[:3] for choices in possible for c in choices
                       for ray in c if ray[-1] == 19)
        cut = {(s,j) for s,j,t in fan if t == FLAT}
        flats.update(cut)
        if all(any(all(r[-1] != 19 for r in c) for c in choices)
               for choices in possible):
            assert cut
            types.update(cut)
            if cut & {(1,6), (1,-4)}:
                assert any(all(any(r[-1] == F(147041,10000) and r[1] in (6,-4) for r in c)
                               for c in choices if all(r[-1] != 19 for r in c))
                           for choices in possible)
    print("sector words", len(fans))
    print("possible wall rays", sorted(contact))
    print("possible flats", sorted(flats))
    print("flats without a wall ray", sorted(types))
    assert contact == {(1,0,19),(-1,2,19),(1,4,100),(-1,-2,100)}
    assert (1,-2) not in flats
    assert types <= {(1,6),(1,-4),(1,1),(-1,4),(-1,-2)}

def low_check():
    for j in range(-17,19):
        for n in (19,90,100):
            step = abs(n*projection(j))
            if step:
                assert step > F(43,10)-GAP
                assert not GAP < step <= F(43,10)

def flat_check():
    # A crossing edge starts at C - k*s*w^j. Its other end has offset n-k.
    for s, j in [(-1,4), (-1,-2), (1,1)]:
        results = set()
        for t in (ALPHA, BETA, GAMMA):
            for i in range(2):
                (_, _, n, u), (_, _, _, v) = geometry(s,j,t,i)
                for k in range(1,n):
                    d = 19 + k*s*projection(j)
                    gaps = (d, d-u, d-v)
                    if any(0 != h < GAP for h in gaps):
                        continue
                    if any(0 < h < 19 and h != F(171,10) and gaps.count(h)>1 for h in gaps):
                        continue
                    if any(GAP < h <= F(43,10) for h in gaps):
                        assert -5 <= j <= 6 and -5 <= j+SECTORS[t][2] <= 6
                        continue
                    results.add((n,t,i, k if j!=1 else None))
        print("flat", s,j,sorted(results))
        if j == 4:
            assert results == {(90,BETA,0,10), (100,BETA,1,10)}
        elif j == -2:
            assert results == {(90,GAMMA,1,80), (100,ALPHA,0,90)}
        else:
            assert all(n == 90 for n,t,i,_ in results)

def forward_banks():
    lengths={0}
    for _ in range(6):
        lengths |= {x+n for x in lengths for n in (19,90,100) if x+n<=100}
    ends=lengths & {x+10 for x in lengths}
    print("common downstream distances",sorted(ends))
    assert ends=={100}
if __name__ == '__main__':
    low_check()
    local_check()
    flat_check()
    forward_banks()
