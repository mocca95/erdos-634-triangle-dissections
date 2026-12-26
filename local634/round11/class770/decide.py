"""One-sided certificates and the remaining shape for 770*m^2 with m odd."""
from math import isqrt
from check import records
import sys


def classify(m):
    if m <= 0 or m % 2 == 0:
        raise ValueError("the theorem requires a positive odd multiplier")
    candidates = []
    for n,s,A,B,kind in records(isqrt(m.bit_length())):
        if A<=B or m%s:
            continue
        if A>2*B:
            a,b = A-2*B,B
        else:
            a,b = A-B,2*B-A
        c = isqrt(a*a+a*b+b*b)
        h = m//s
        cut = 1 if kind=='J+' else 3*(max(a,b)//min(a,b)+2)
        candidates.append((n,'I120' if A>2*B else 'F4',a,b,c,h,cut))
    if not candidates:
        return 'impossible', []
    if len(candidates)>1 and candidates[0][-2]<candidates[0][-1]:
        raise ArithmeticError("two-record theorem violated")
    return ('attainable' if candidates[0][-2]>=candidates[0][-1]
            else 'undecided'), candidates


if __name__ == '__main__':
    if len(sys.argv)!=2 or not __debug__:
        raise SystemExit('Run python3 -B local634/round11/class770/decide.py ODD_MULTIPLIER')
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    status, pairs = classify(int(sys.argv[1]))
    print(status)
    if pairs:
        print('index family a b c scale sufficient_scale')
        for pair in pairs:
            print(*pair)
