"""Cross-check the residue decomposition on the finite transition data."""
from collections import Counter, defaultdict
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'small'))
import check as cells


def verify(seq):
    # The first low has residue sum 0. The virtual lows at level zero
    # are one unit down each axis from H_0 in the residue coordinates.
    highs = cells.difference(cells.endpoints(seq[0]), (v.low for v in seq[1]))
    lows = cells.difference(cells.endpoints(seq[-1]), (v.high() for v in seq[-2]))
    pos = [[(2*x-1,-2*y-1) for x,y in highs]]
    pos.extend([[(2*x,-2*y) for x,y in (c.low for c in level)] for level in seq])
    pos.append([(2*x,-2*y) for x,y in lows])
    base = sum(pos[0][0]) % 19
    assert all((x+y-i)%19 == base for i,line in enumerate(pos) for x,y in line)
    n = [Counter(x % 19 for x,y in line) for line in pos]
    for i in range(1,19):
        for x in range(19):
            assert n[i+1][x]-n[i][x] == n[i][x-1 if x else 18]-n[i-1][x-1 if x else 18]
    assert n[0]==n[19]
    a = [min(layer[x] for layer in n) for x in range(19)]
    b = [n[0][x]-a[x] for x in range(19)]
    assert all(n[i][x]==a[x]+b[(x-i)%19] for i in range(20) for x in range(19))
    return sorted([sum(a),sum(b)])[0]


def staircase(p, j):
    # Test the general current identity on scaled staircase data.
    n = [Counter((u+i)%p for u in range(p-i) for _ in range(j)) for i in range(p+1)]
    for i in range(1,p):
        for x in range(p):
            y=(x-1)%p
            assert n[i+1][x]-n[i][x]==n[i][y]-n[i-1][y]
    assert all(n[0][x]-n[p][x]==j for x in range(p))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for p in (5,7,19,43,67):
        for j in (1,2,7):
            staircase(p,j)
    kinds=Counter()
    records=defaultdict(set)
    for seq in cells.skeletons(cells.seeds()):
        k=verify(seq)
        core=tuple(tuple(sorted((v.low[0]%19,v.low[1]%19,v.hand) for v in level))
                   for level in seq)
        for edges,banks,ends,hands in cells.completions(seq,with_ends=True):
            kinds[k]+=1
            tips=tuple(sorted((i//2,t[0][0]%19,t[0][1]%19,hands[i])
                              for i,t in enumerate(ends)))
            records[core,tips].add((max((b-a)//19 for _,_,a,b in banks),
                                    cells.junctions(edges,banks,9),
                                    cells.junctions(edges,banks,10)))
    counts=Counter(map(len,records.values()))
    print('Numbers of distinct (longest run, DA cost, theta cost) triples:',counts)
    assert len(records)==818 and counts[18]==6
    for group in records.values():
        if len(group)==18:
            for length in {t[0] for t in group}:
                for i in (1,2):
                    assert len({t[i] for t in group if t[0]==length})==9
    print('Parallel and crossed residue lines (counts by smaller multiplicity):',kinds)
    assert sum(kinds.values()) == 1488
