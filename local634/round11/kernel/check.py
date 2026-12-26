"""Finite checks for the last-exception proof. No evaluation of the abc cutoff."""
from collections import Counter
from math import gcd, isqrt


def ceil_ratio(x, y):
    return -(-x//y)


def seeds(e, f):
    b = f*f-e*e
    l = f-e
    n = ceil_ratio(e, l)
    U = f*ceil_ratio(e*n, b) + max(ceil_ratio(f*n, e), n+ceil_ratio(e*n, f))
    M = max(ceil_ratio(f*n, e), e+n)
    M += int(M%f == 0)
    j = ceil_ratio(((n+1)//2)*e, l) - (n//2 if n%2 else 0)
    V = M + ceil_ratio(j*f, e)
    return U, V


def alpha(limit):
    tests = Counter()
    for f in range(2,limit+1):
        for e in range(1,f):
            if gcd(e,f)!=1:
                continue
            l = f-e
            B,Q = f*f-e*e,2*f*f-e*e
            assert B*B + e*e*Q == f**4 and gcd(B,f)==1
            D = B*Q
            assert D <= 4*l*f**3
            if D%4==2:
                assert e%2 == 0 and D%16 == (6 if e%4 else 2)
            tests['primitive'] += 1
            U,V = seeds(e,f)
            last = (min(U,V)-1)//f
            if last:
                tests['unit misses'] += 1
                assert (e<=2 if l>=e else l**3<=10*f*f)
            if last>=2:
                tests['higher misses'] += last-1
                assert last*l*l<=f
                if l>1:
                    assert 2*(last-1)*l*l < e
    print('alpha through f =',limit,dict(tests))


def norm(limit):
    tests = Counter()
    for u in range(2,limit+1):
        for v in range(1,u):
            if gcd(u,v)!=1:
                continue
            g = gcd(3,u-v)
            a,b,c = (u*u-v*v)//g,v*(2*u+v)//g,(u*u+u*v+v*v)//g
            assert gcd(a,b)==1 and c*c==a*a+a*b+b*b
            tests['primitive'] += 1
            assert (a+2*b)*(2*a+b)%3 == 2
            for name,A,B in (('F',a+2*b,a+b),('I',a+2*b,b),('J',2*a+b,a+b)):
                x,y = A-B,B
                D = A*B*(3 if name=='F' else 1)
                assert gcd(x,y)==1 and x!=y and x*x-x*y+y*y==c*c
                assert abs(x**6-y**6)==abs(x-y)*A*c*c*(x*x+x*y+y*y)
                if D%4==2:
                    assert D%8 == (6 if name=='F' else 2)
                    tests[name+' mod '+str(D%16)] += 1
                if name=='F':
                    assert A<=6*u*u and b*u<=3*v*A
                else:
                    l,M = sorted((a,b))
                    assert l == min(x,y,abs(x-y))
                    assert (2*c-2*M-l)*(2*c+2*M+l)==3*l*l>4*M
                    assert 9*B*B>4*A
                    assert (3*(M//l+2))**2<=81*A
                    # Alternative parametrization by the elliptic twist.
                    assert isqrt(A*A-3*A*B+3*B*B)==c
    print('plus norm through u =',limit,dict(tests))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    small = [(a,b) for a in range(1,17) for b in range(1,17)
             if gcd(a,b)==1 and (a*b)%8==2
             and isqrt(a*a-3*a*b+3*b*b)**2 == a*a-3*a*b+3*b*b]
    assert small==[(2,1),(2,5)]
    assert 17**36 > 4**9 * 144**11 * 18**12
    print('rank one, small heights',small)
    alpha(1000)
    norm(500)
