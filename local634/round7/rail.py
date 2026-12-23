"""Directed lines at height 90. Run from any working directory."""
import sys
from itertools import product
from pathlib import Path
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src/'round4'))
sys.path.insert(0,str(src/'round3'))
from turned import ALPHA,BETA,GAMMA,sectors,geometry
from drop import signatures

def main():
    permitted=signatures(90)[900]
    print('strict',sorted(permitted))
    assert {n for i,n in permitted if i==5}=={90}
    seen=set()
    for f in sectors(-1,0,3,2,False):
        for hs in product((0,1), repeat=len(f)):
            p=[tuple(geometry(*c,h)) for c,h in zip(f,hs)]
            if any(j and (abs(j),n) not in permitted for r in p for _,j,n,_ in r):
                continue
            assert len(p)==3
            x,y,z=p
            assert x[0][2]==z[1][2]==19
            assert x[1][:3]==y[0][:3] and y[1][:3]==z[0][:3]
            seen.add(tuple(t for s,j,t in f))
    assert seen=={(ALPHA,BETA,GAMMA),(GAMMA,BETA,ALPHA)}
    print('junctions',sorted(seen))

if __name__=='__main__':main()
