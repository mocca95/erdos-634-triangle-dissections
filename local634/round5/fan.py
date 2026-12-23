"""Small exact fan certificate next to the finite side BU. See fan.md."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "round3"))
from turned import SECTORS, FLAT, BETA, geometry, projection, sectors


def move(p, s, j, length):
    """Add s * length * w**j in the physical basis 1,z."""
    return (p[0] + s*length*projection(-j),
            p[1] + s*length*projection(j+1))


def clear(p, q):
    """A segment based at p with positive x must not cross the open wall."""
    if q[0] >= 0:
        return True
    y = (p[0]*q[1] - q[0]*p[1])/(p[0]-q[0])
    return not -133 < y < 0


@lru_cache(None)
def flat(p,s,j):
    for t in range(3):
        for hand in (0,1):
            (_,_,n,_),(u,k,m,_) = geometry(s,j,t,hand)
            for a in range(1,n):
                start = move(p,-s,j,a)
                end = move(p,s,j,n-a)
                tip = move(start,u,k,m)
                if all(clear(p,q) for q in (start,end,tip)):
                    return True
    return False


@lru_cache(None)
def allowed(p,s,j,t,hand,depth):
    if t == FLAT:
        return p[1] >= -12 or flat(p,s,j)
    for side,(u,k,n,_) in enumerate(geometry(s,j,t,hand)):
        q = move(p,u,k,n)
        if not clear(p,q):
            return False
        if depth <= 1 or not 0 < q[0] < p[0]:
            continue
        # The corner at q must be of the very same triangle. Recover its
        # first ray, and verify both its other vertices independently.
        a = (t + (1-2*side)*(1-2*hand)) % 3
        first = (s,j-SECTORS[a][2]) if side == 0 else (s,k)
        other = {move(p,*v[:3]) for v in geometry(s,j,t,hand)} - {q}
        assert {move(q,*v[:3]) for v in geometry(*first,a,hand)} == {p}|other
        if not possible(q,*first,a,hand,depth-1):
            return False
    return True


@lru_cache(None)
def possible(p,s,j,t,hand,depth):
    assert p[0] > 0
    x,y,k,_,_ = SECTORS[t]
    if not allowed(p,s,j,t,hand,depth):
        return False
    for fan in sectors(-s,j+k,6-x,4-y,True):
        if all(any(allowed(p,*corner,h,depth) for h in (0,1)) for corner in fan):
            return True
    return False


if __name__ == "__main__":
    G = F(10), F(-109)
    assert move(G,-1,-3,100) == (100,-90)
    result = [possible(G,-1,-3,BETA,1,d) for d in (1,2,3)]
    print("G, possible with depths one through three:",result)
    assert result == [True,True,False]
