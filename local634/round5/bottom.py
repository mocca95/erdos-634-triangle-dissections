"""Finite tests for the lower interval at normalized height 190."""
from itertools import product
from pathlib import Path
import sys
lib = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(lib/"round4"))
sys.path.insert(0,str(lib/"round3"))
from drop import signatures
from turned import ALPHA,BETA,GAMMA,sectors,geometry,projection

def checks(s,j,a,b):
    for fan in sectors(s,j,a,b,False):
        for hands in product((0,1),repeat=len(fan)):
            pairs = [tuple(geometry(*c,h)) for c,h in zip(fan,hands)]
            yield tuple(c[2] for c in fan),pairs

def possible(pairs,raw,level):
    for pair in pairs:
        for s,j,n,_ in pair:
            if j==0 and level==100 and n!=90:
                return False
            if s*projection(j+1)>=0:
                continue
            if (abs(j),n) not in raw[10*level]:
                return False
            if abs(j)==1 and n==100:
                return False
    return True


def main():
    raw=signatures(190)
    assert all(n==90 for j,n in raw[900] if j%2)
    assert len(raw[900])
    assert (4,100) not in raw[1900] and (6,100) not in raw[1900]
    choices=[]
    for angles,pairs in checks(1,2,2,2):
        if pairs[0][0][2]==100 and possible(pairs,raw,190):
            choices.append((angles,pairs[0][1][:3]))
    assert set(choices)=={((BETA,GAMMA),(-1,-1,90))}
    print('Left fan with 100 on w^2:',len(choices),'hands, all beta gamma')
    choices=[]
    for angles,pairs in checks(-1,1,3,2):
        if angles[0]==BETA and pairs[0][0][2]==90 and possible(pairs,raw,100):
            choices.append((angles,pairs))
    print('Straddled 90 tip at height 100:',len(choices),'hands')
    assert not choices

if __name__=='__main__':
    main()
