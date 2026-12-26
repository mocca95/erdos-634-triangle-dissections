"""Enumerate the finite cases from the ratio (b+c)/a, and compare with the true set."""
from math import gcd,isqrt
from collections import Counter
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'local634'/'round12'/'iso'))
import families as f

# 1 < a/b <= 2.17 implies 3/2 < u/v=(b+c)/a < 3.
# b=(u^2-v^2)/g > 5 v^2/12, g=1 or 3.
def alternative():
    counts=Counter()
    target=set()
    for v in range(1,isqrt(12*f.LIMIT//5)+1):
        for u in range(3*v//2+1,3*v):
            if gcd(u,v)>1:continue
            g=3 if (u-v)%3==0 else 1
            a,b,c=v*(2*u+v)//g,(u*u-v*v)//g,(u*u+u*v+v*v)//g
            if b>=f.LIMIT or not b<a or a*100>b*217:continue
            assert a*a+a*b+b*b==c*c and gcd(a,b)==1
            assert (a,b) not in target
            target.add((a,b))
            counts[3+(a*100>107*b)+(a*100>183*b)]+=1
    print('Alternative parameter total',len(target),counts)
    return target

if __name__=='__main__':
    expected=alternative()
    old_valid=f.valid
    def test(*args):
        if not old_valid(*args):
            return False
        expected.remove(args[:2])
        return True
    f.valid=test
    f.run()
    assert not expected
    print('Sets of triples coincide')
