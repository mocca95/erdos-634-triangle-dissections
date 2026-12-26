"""Odd multipliers in the class 770. A remaining shape is not a negative answer."""
from pathlib import Path
from math import isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from local634.round11.class770.check import records

FIRST = 112233488256123
SECOND = 1037207964447886478712789733676464068887395


def classify(m):
    if m <= 0 or not m%2:
        raise ValueError("use a positive odd multiplier")
    if m%FIRST==0 and m//FIRST>=5:
        return 'attainable', ('I120 at index 3', m//FIRST)
    if m < SECOND and m%FIRST:
        return 'impossible', ()
    pending = []
    for n,s,A,B,kind in records(isqrt(m.bit_length())):
        if A<=B or m%s:
            continue
        a,b = (A-2*B,B) if A>2*B else (A-B,2*B-A)
        family = 'I120' if A>2*B else 'F4'
        h = m//s
        c = isqrt(a*a+a*b+b*b)
        assert c*c==a*a+a*b+b*b
        if n==3:
            cut = 5
        elif kind=='J+':
            cut = 1
        elif family=='F4' or a<b:
            cut = 3
        elif 100*a<=217*b:
            # The large b ranges apply since 770*s^2=b*(a+2*b).
            assert b>=10**6
            cut = 3 if 10*a<=11*b else 4 if 10*a<=19*b else 5
        else:
            cut = 3*((c+b-1)//b)
        case = (n,family,a,b,c,h,cut)
        if h>=cut:
            return 'attainable', case
        pending.append(case)
    if len(pending)>1:
        return 'attainable', ('two records',pending)
    if pending:
        return 'undecided', pending[0]
    return 'impossible', ()


def regression():
    r=list(records(11))
    assert r[1][1]==FIRST and r[2][1]==SECOND and r[3][-1]=='none'
    assert SECOND<10**43 and FIRST*5<SECOND
    for m in [1,FIRST-2,FIRST,FIRST+2,3*FIRST,5*FIRST,SECOND-2,SECOND,3*SECOND,15*SECOND]:
        print(m,*classify(m))
    assert [classify(i*FIRST)[0] for i in [1,3,5,7]]==['undecided']*2+['attainable']*2
    for n,s,A,B,kind in records(43):
        if n==11: assert classify(5*s)[0]=="attainable"
        if n==13: assert classify(21*s)[0]=="attainable"
        if kind.startswith('J') or (2*B<A<3*B):
            assert classify(3*s)[0]=='attainable'
    print('F4 and short-first I120 triple-scale decisions checked through index 43')


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    if len(sys.argv)==2:
        print(*classify(int(sys.argv[1])))
    else:
        regression()
