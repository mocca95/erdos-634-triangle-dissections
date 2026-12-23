"""Verify signed restrictions for the twenty ordinary C-row placements."""
from pathlib import Path
import sys
from positions import Q, AS, full


def restrictions():
    which={(171*i*Q//10,(190-19*i+19*r)*Q):r for i in range(1,10) for r in range(2)}
    seen=set()
    for (h,d,D),steps in full():
        if (h,d) in which:
            b=which[h,d]
            seen.add((h,d))
            i=10*h//(171*Q)
            assert D==(361*i+1900*(1-b))*Q//100
            for k,(_,_,(u,v)) in enumerate(reversed(steps),1):
                assert not v
                if k==1:
                    assert u in (0,19) and not (b and u)
                    first=u
                elif k==3:
                    assert u==19*i+100*(1-b-first//19)
                    for n in (19,90,100):
                        if u-n in AS:
                            assert n==19 or (not b and n==100)
                else:
                    assert not u
        elif (h,d)==(171*Q//10,100*Q):
            seen.add((h,d))
            assert steps[-1][1][1]==0
    assert seen==set(which)|{(171*Q//10,100*Q)}
    print('Right cut verified in 18 positions; left signed +1 absent at d=100.')


def lengths():
    for d in (81,100):
        possible=[a for a in range(d) if a in AS and d-a+19 in AS]
        assert possible==([0] if d==81 else [0,19])
    assert 99 not in AS
    print('Left extensions at d=81 and d=100 verified.')


if __name__=="__main__":
    lengths()
    restrictions()
