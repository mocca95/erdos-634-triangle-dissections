"""Exact outer-bank tests for the connected 76-tile case. Python 3."""
from collections import Counter, defaultdict
from functools import lru_cache
from contacts import options
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "round10" / "small"))
import check as cells


def layer(bank, D, hand, k):
    """First and last support probes for a forced grid at depth k.
    Coordinates are in the acute basis in physical units times 19.
    """
    (l, v), s, a, b = bank
    if (b-a)*D < 19*(3*k-2):
        return ()
    z = 19*D*v
    normal = (2*l-1)*s
    along = (19*(19+hand*D*D)*s + (181*D*D-361)*normal)//2
    a, b = 19*D*a, 19*D*b
    if s < 0:
        a, b = b, a
    points = [(z-normal*90*D*D*k, t+along*k)
              for t in (a+(k-1)*s*361, b-(2*k-1)*s*361)]
    return points if not l else [p[::-1] for p in points]


def det(u, v, w):
    return (v[0]-u[0])*(w[1]-u[1]) - (v[1]-u[1])*(w[0]-u[0])


def hull(points):
    def chain(seq):
        stack = []
        for p in seq:
            while len(stack) >= 2 and det(stack[-2],stack[-1],p) <= 0:
                stack.pop()
            stack.append(p)
        return stack[:-1]
    pts = sorted(set(points))
    return tuple(chain(pts)+chain(reversed(pts)))


def normalized(points):
    """Quotient translations, half turns and axis interchanges."""
    variants = []
    for sign in (-1, 1):
        for swap in (False, True):
            pts = sorted((sign*y, sign*x) if swap else (sign*x, sign*y)
                         for x,y in points)
            x0,y0 = pts[0]
            variants.append(tuple((x-x0,y-y0) for x,y in pts))
    return min(variants)


@lru_cache(None)
def fits(D, points):
    # Represent a physical point as (x+i sqrt(H)y)/L.
    E = 19-D
    H = 4*D*D-E*E
    L = 19*180*D*D*2*D
    P = [(2*D*(180*D*D*x+(181*D*D-361)*y), 180*19*y)
         for x,y in hull(points)]
    for (x,y),(X,Y) in zip(P,P[1:]+P[:1]):
        u,v = X-x, Y-y
        N = u*u+H*v*v
        for a,b in ((2*D,0),(E,1),(E,-1)):
            # Rotate edge (u,v) to (a,b), both senses below.
            r,t = u*a+H*v*b, u*b-v*a
            rotated = [(r*x-H*t*y,t*x+r*y) for x,y in P]
            for sign in (1,-1):
                width = (2*E*max(-sign*y for x,y in rotated)
                         + max(sign*(E*y+x) for x,y in rotated)
                         + max(sign*(E*y-x) for x,y in rotated))
                if width**2 <= (361*E*L*(2*D))**2*N:
                    return True
    return False


def initial(banks,ends,D):
    pts = set(p for t in ends for p in t)
    for (l,v),s,a,b in banks:
        for i in (a,b):
            pts.add((v,i) if not l else (i,v))
    return hull((19*x*D,19*y*D) for x,y in pts)


def possibilities(banks,ends,D,hand,long_side):
    pts = initial(banks,ends,D)
    if long_side:
        pts = hull(list(pts)+[p for bank in banks
                              if bank[1]*(2*bank[0][0]-1)==long_side
                              for k in range(1,10) for p in layer(bank,D,hand,k)])
    yield fits(D,normalized(pts))
    for k in range(1,10):
        pts = hull(list(pts)+[p for bank in banks for p in layer(bank,D,hand,k)])
        yield fits(D,normalized(pts))


def main():
    stats = Counter()
    groups = defaultdict(list)
    for seq in cells.skeletons(cells.seeds()):
        core = tuple(tuple(sorted((v.low[0]%19,v.low[1]%19,v.hand) for v in level))
                     for level in seq)
        for edges,banks,ends,hands in cells.completions(seq,with_ends=True):
            tips = tuple(sorted((i//2,t[0][0]%19,t[0][1]%19,hands[i])
                                for i,t in enumerate(ends)))
            groups[core,tips].append((seq,edges,banks,ends))
    for rec,group in groups.items():
        ambiguous = len(set((max((b-a)//19 for _,_,a,b in banks),
                             cells.junctions(edges,banks,9),cells.junctions(edges,banks,10))
                            for seq,edges,banks,ends in group))==18
        for seq,edges,banks,ends in group:
            for D in (9,10):
                mixed,uniform = options(seq,banks,ends,D,layer)
                stats[D, -1, False] += mixed
                if ambiguous:
                    stats[D, -1, True] += mixed
                for tag,signs in ((0,(0,)),(10,(-1,1))):
                    tests = [list(possibilities(banks,ends,D,h,d))
                             for h in uniform for d in signs]
                    for k,ok in enumerate(map(any,zip(*tests))):
                        if ok:
                            stats[D,tag+k,False]+=1
                            if ambiguous:
                                stats[D,tag+k,True]+=1
    expected = {
        (9,False): [1456,1158,1158,1070,990,854,766,662,550,462,910,862,774,774,662,610,550,486,462],
        (9,True): [372,312,312,296,276,244,216,180,144,108,264,240,216,216,180,168,144,116,108],
        (10,False): [1456,1050,946,866,758,646,550,438,398,314,722,662,626,550,550,462,438,398,314],
        (10,True): [372,288,268,248,216,180,144,108,88,64,196,180,160,144,144,108,108,88,64]
    }
    assert len(groups) == 818
    assert sum(map(len,groups.values())) == 1488
    print("D, ambiguous subset only, contact count, symmetric m=1..9, asymmetric m=1..9")
    for D in (9,10):
        for amb in (False,True):
            values = [stats[D,k,amb] for k in (-1,*range(1,10),*range(11,20))]
            print(D,amb,values[0],values[1:10],values[10:])
            assert values == expected[D,amb]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
