"""Finite directed-step and lower-bank tests at height 171 in theta."""
from bisect import bisect_right
from itertools import product
from pathlib import Path
import sys
lib = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(lib/"round4"))
sys.path.insert(0,str(lib/"round3"))
from projection import basis, generators
from drop import signatures
from turned import sectors, geometry


def directed_steps():
    K = 17
    z,t = basis(K)
    M = 171*z
    coins = generators(0,M//min(map(abs,t[1:K+1])))
    semigroup = {v for row in coins for v in row}
    lengths = (19,90,100)
    steps = set()

    def rec(k,p,q,x,seen):
        nonlocal steps
        current = 10*(p*t[k+1]-q*t[k])
        sign = 1 if t[k] > 0 else -1
        if k==1:
            n, rem = divmod(M-current,z)
            assert rem == 0
            choices = [n] if n in semigroup else []
        else:
            row = coins[sign*p % 10]
            choices = row[:bisect_right(row,(M-current)//abs(t[k]))]
        for n in choices:
            for a in range(n+1):
                if a not in semigroup or n-a not in semigroup:
                    continue
                xx = x+sign*(a*t[k-1]+(n-a)*t[k+1])
                now = seen | {(i,l) for i,m in [(-k,a),(k,n-a)]
                              for l in lengths if m-l in semigroup}
                if k==1:
                    if xx%z==0:
                        steps |= now
                else:
                    v,r = divmod(sign*n+9*p,10)
                    assert r == 0
                    rec(k-1,v-q,p,xx,now)
    rec(K,0,0,0,set())
    return steps


def junctions(steps):
    # For each bank edge identify its letter from its length and endpoint angle.
    left_end = {(90,1):'A', (19,2):'B', (19,0):'D', (100,1):'C'}
    right_start = {(90,2):'A', (19,0):'B', (19,2):'D', (100,0):'C'}
    found = set()
    for fan in sectors(-1,0,3,2,False):
        for hands in product((0,1), repeat=len(fan)):
            pairs = [list(geometry(*c,h)) for c,h in zip(fan,hands)]
            if not all(j==0 or (j,n) in steps for edge in pairs for _,j,n,_ in edge):
                continue
            assert len(fan)==3
            uv = (left_end[pairs[0][0][2],fan[0][2]] +
                  right_start[pairs[-1][1][2],fan[-1][2]])
            found.add((uv,tuple((s,j,n) for s,j,n,_ in pairs[1])))
    return sorted(found)


def initial_angles(steps):
    for start in [(-1,-1,2,1),(1,2,2,2)]:
        for fan in sectors(*start,False):
            for hands in product((0,1), repeat=len(fan)):
                pairs = [list(geometry(*c,h)) for c,h in zip(fan,hands)]
                if not all(j==0 or (j,n) in steps for edge in pairs for _,j,n,_ in edge):
                    continue
                if start[0]==1 and pairs[0][0][2]!=100:
                    continue
                assert fan[-1][2]==2


def main():
    raw = signatures(171)
    assert max(k for k,n in raw[1710])==17
    assert all(raw[171*i]=={(2,19),(3,90)} for i in range(1,10))
    assert all(k!=3 for k,n in raw[900])
    good = directed_steps()
    initial_angles(good)
    print('signed steps through absolute index three')
    print(sorted(s for s in good if abs(s[0])<=3))
    print('left/right bank letters, ordered rays of the intervening tile')
    for word,pair in junctions(good):
        print(word,*pair)


if __name__=="__main__":
    main()
