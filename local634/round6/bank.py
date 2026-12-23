"""Forced horizontal rows in the nonintegral-height case. See bank.md."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
lib = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(lib/"round3"))
from turned import ALPHA, BETA, GAMMA, geometry, sectors
from positions import AS, Q, T, full

# The angle at the left endpoint determines the order. Reversal swaps case.
name = {(90,GAMMA):'A', (90,BETA):'a',
        (19,ALPHA):'B', (19,GAMMA):'b',
        (100,ALPHA):'C', (100,BETA):'c'}
length = {w:n for (n,t),w in name.items()}
rays = {'A':((-1,19),(-3,100)),
        'B':((-2,100),(1,90)),
        'C':((-2,19),(-3,90))}
for w in tuple(rays):
    rays[w.lower()] = tuple((-j,n) for j,n in reversed(rays[w]))


def layouts():
    """Group all signed coefficient lists of the base descent by position."""
    out = defaultdict(set)
    for position,steps in full():
        if position[0]%Q:
            row = tuple((j,n) for k,((u,v),_,_) in enumerate(reversed(steps),1)
                        for j,n in ((-k,u),(k,v)) if n)
            out[position].add(row)
    return {p:frozenset(rows) for p,rows in out.items()}


def consume(rows,ray):
    """Residual lists after a prescribed first strict step."""
    j,n = ray
    result = set()
    for row in rows:
        d = dict(row)
        if d.get(j,0)-n in AS:
            d[j] -= n
            result.add(tuple((k,m) for k,m in d.items() if m))
    return frozenset(result)


def candidates():
    """All full fans below an interior junction in a lower bank."""
    for fan in sectors(-1,0,3,2,False):
        for hands in product((0,1), repeat=len(fan)):
            pairs = [tuple((j,n) for s,j,n,_ in geometry(*c,h))
                     for c,h in zip(fan,hands)]
            a = name[pairs[0][0][1],fan[0][2]].swapcase()
            b = name[pairs[-1][1][1],fan[-1][2]]
            assert pairs[0][1]==rays[a][1] and pairs[-1][0]==rays[b][0]
            strict = frozenset((j,n) for p in pairs for j,n in p if j)
            lowered = []
            for (j,m),(k,n) in pairs[1:-1]:
                h = m*abs(T[abs(j)])
                if h == n*abs(T[abs(k)]):
                    assert h>0
                    lowered.append(((j,m),h,209-m-n))
            right_a = pairs[0][1] != pairs[1][0]
            left_b = pairs[-2][1] != pairs[-1][0]
            yield a,b,strict,tuple(lowered),right_a,left_b


FANS = tuple(candidates())


@lru_cache(None)
def options(y,rows):
    """Surviving letters and junctions. No horizontal moves are charged."""
    mask = {(j,n) for row in rows for j,m in row
                    for n in (19,90,100) if m-n in AS}
    letters = frozenset(w for w in rays if all(r in mask for r in rays[w]))
    junctions = set()
    for a,b,strict,lowered,right_a,left_b in FANS:
        if a not in letters or b not in letters or not strict<=mask:
            continue
        if all(possible(y-dy,consume(rows,ray),n) for ray,dy,n in lowered):
            junctions.add((a,b,right_a,left_b))
    return letters, junctions


def triple(junctions):
    return any(b==c and not (left_b and right_c)
               for a,b,right_a,left_b in junctions
               for c,d,right_c,left_d in junctions)


def possible(y,rows,upper):
    if y<=0:
        return y==0
    letters,junctions = options(y,rows)
    sizes = {length[w] for w in letters}
    if not sizes:
        return False
    if len(sizes)>1 or upper in sizes:
        return True
    return triple(junctions)


def main():
    positions = layouts()
    assert len(positions)==4088
    survivors = set()
    count = 0
    for (h,d,D),rows in positions.items():
        letters,junctions = options(h,rows)
        count += bool(letters)
        if not triple(junctions):
            continue
        hand = 'C' if 'C' in letters else 'c'
        y = h
        while y>0:
            letters,junctions = options(y,rows)
            assert letters=={hand}
            assert junctions=={(hand,hand,False,False)}
            mask = {(j,n) for row in rows for j,m in row
                          for n in (19,90,100) if m-n in AS}
            matches = [z for z in FANS if z[:2]==(hand,hand) and z[2]<=mask
                       and not any(z[-2:])]
            assert len(matches)==1
            (ray,dy,n), = matches[0][3]
            assert dy==171*Q//10 and n==100
            rows = consume(rows,ray)
            y -= dy
        assert y==0
        survivors.add((h,d,D,hand))

    expected = set()
    for i in range(1,10):
        h = i*171*Q//10
        for x in [190-19*i,209-19*i]+([81,100] if i==1 else []):
            d = x*Q
            D = 209*Q-9*h//10-d
            expected.add((h,d,D,'C'))
            expected.add((h,D,d,'c'))
    assert survivors==expected
    print('nonintegral',len(positions),'at least one letter',count,
          'triple',len(survivors),'per order',len(survivors)//2)


if __name__=="__main__":
    main()
