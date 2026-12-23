"""Positions in physical coordinates. Run verify.py for the monoid certificate."""
from fractions import Fraction
from pathlib import Path
import sys
from verify import WITNESSES, monoid

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'round3'))
from anchor import test
from shell import exchange

r,s,poly,old,new=exchange((90,19,100),19,1,1)
assert r==10 and len(new)==741
T=monoid([19,81,90,*WITNESSES[9,10]],3610)
assert min(x for x in T if x%19==8)==540


def gaps(p):
    x,y=p
    return (x,y,3249-x-9*y/10)


def analyze(left):
    test(1,1,1,1,31,21,left,4)
    def xy(p):
        u,v=(Fraction(c,s) for c in p)
        return (19*(left+30-v),90*(34-u-v))
    core=set(xy(p) for tile in new[:361] for p in tile)
    assert len(core)==210
    origin=19*(left+1)
    corners={(origin+100,450),(origin+461,450),(origin+461,2160)}
    assert corners<=core
    assert all(450<=y<=2160 and origin+100+(y-450)*19/90<=x<=origin+461
               for x,y in core)
    rectangle={(Fraction(x*19),Fraction(y*90)) for x in range(left,left+32)
               for y in range(4,26)}
    for label,pts in [('core',core),('trapezoid',{xy(p) for p in poly}),('rectangle',rectangle),
                      ('grid and exchange',rectangle|{xy(p) for t in new for p in t})]:
        d=[gaps(p) for p in pts]
        assert min(map(min,d))>=0
        mins=[int(min(v)) for v in zip(*d)]
        assert all(m==min(v) for m,v in zip(mins,zip(*d)))
        bad=sorted({int(g) for row in d for g in row if g.denominator==1 and g not in T})
        print(label,'minima',*mins,'forbidden integers',bad)
        if left==16 and label!='grid and exchange':
            assert mins[2]=={'core':521,'trapezoid':431,'rectangle':331}[label] and mins[2] in bad
        if left==5:
            assert not bad


if __name__=='__main__':
    analyze(16)
    analyze(5)
