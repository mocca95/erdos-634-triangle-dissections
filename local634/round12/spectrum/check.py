"""Finite tests for distinct nonsaturated counts. Standard library only."""
from collections import Counter, defaultdict
from functools import lru_cache
from math import gcd, isqrt, pi, sqrt, fsum, log
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round10'/'arith'))
from check import A, S

def Q(u,v):
    return 2*u*u+2*u*v-v*v

def I(u,v):
    return Q(u,v)*(u*u-v*v)

def J(u,v):
    return Q(u,v)*u*(u+2*v)

def P(U,W):
    return U*W*(-3*U*U+6*U*W+W*W)

def local():
    pairs=[(u,v) for u in range(16) for v in range(16) if (u|v)%2]
    for f,expected in [(A,(32,0)),(S,(64,32)),(I,(32,32)),(J,(32,32))]:
        c=Counter(f(*p)%16 for p in pairs)
        assert tuple(c[i] for i in [2,10])==expected
    for u,v in pairs:
        assert (I(u,v)%8==2)==(J(u,v)%8==2)==(v%2==0)
        assert P(u-v,3*(u+v))==36*I(u,v)
        assert P(u+2*v,3*u)==36*J(u,v)
    for p in (5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73):
        ch2=1 if p%8 in (1,7) else -1
        ch3=1 if p%12 in (1,11) else -1
        for f,r in [(A,3+ch2),(S,2+ch2+ch3),(I,3+ch3),(J,3+ch3)]:
            roots=[u for u in range(p) if f(u,1)%p==0]
            assert len(roots)==r and f(1,0)%p
            assert all(sum(f(u+i*p,1)%(p*p)==0 for i in range(p))==1 for u in roots)

@lru_cache(None)
def kernel(x):
    d=1
    primes=[]
    p=2
    while p*p<=x:
        odd=False
        while x%p==0:
            odd=not odd
            x//=p
        if odd:
            d*=p
            primes.append(p)
        p=3 if p==2 else p+2
    if x>1:
        d*=x
        primes.append(x)
    return d,primes

def allowed(D):
    if D%8!=2:
        return False
    d,ps=kernel(D)
    return not (d in (2,6) or all(p==2 or p%4==1 for p in ps)
        or all(p==2 or p%8 in (1,7) for p in ps)
        or (all(p<=3 or p%12 in (1,11) for p in ps)
            and (d%3==2 or d%9==3)))

def scan(X):
    records=defaultdict(list)
    for f in range(2,2+isqrt(X)):
        if (2*f-1)*f*f>X:break
        for e in range(f-1,0,-1):
            D=A(e,f)
            if D>X:break
            if gcd(e,f)!=1:continue
            for name,D in [('A',D),('S',S(e,f))]:
                if D<=X and allowed(D):
                    for h in range(1,isqrt(X//D)+1,2):
                        records[D*h*h].append((name,e,f,h,False))
    for u in range(2,2+isqrt(X)):
        if (2*u-1)*2*u*u>9*X:break
        for v in range(u-1,0,-1):
            if (u-v)*u**3>9*X:break
            if v%2 or gcd(u,v)!=1:continue
            g=gcd(3,u-v)
            a,b,c=v*(2*u+v)//g,(u*u-v*v)//g,(u*u+u*v+v*v)//g
            assert a*a+a*b+b*b==c*c and gcd(a,b)==1
            for name,D in [('I',b*(a+2*b)),('J',(a+b)*(a+2*b))]:
                if D<=X and allowed(D):
                    assert D*g*g==(I if name=='I' else J)(u,v)
                    for h in range(1,isqrt(X//D)+1,2):
                        records[D*h*h].append((name,u,v,h,h>=3 and b>2*(h-1)*a))
    direct=sum(t[-1] for lst in records.values() for t in lst)
    single={N:lst[0] for N,lst in records.items() if len(lst)==1 and lst[0][-1]}
    assert len(single)<=direct
    print('X',X,'arithmetic envelope by residue',sorted(Counter(n%16 for n in records).items()),
          'extra records',direct,'unique',len(single),sorted(Counter(t[0] for t in single.values()).items()))
    if single:
        print('first examples',sorted(single.items())[:4])
    return single

def quadrature(n=20000):
    zeta=pi*pi/6
    def integral(f,limit=1,n=n):
        # x=limit*(1-y^2) removes the possible endpoint singularity.
        def term(y):
            x=limit*(1-y*y)
            return 2*limit*y/sqrt(f(1,x))
        return fsum(term((k+.5)/n) for k in range(n))/n
    vals=[integral(lambda u,v:f(v,u)) for f in [A,S]]+[integral(I),integral(J)]
    for i,mu in [(2,[1,2,1.5,1.5]),(10,[0,1,1.5,1.5])]:
        print('leading coefficient for',i,sum(x*y for x,y in zip(mu,vals))/(48*zeta))
    # Rationalized positive root of (1-x^2)=2(h-1)x(2+x).
    gain=0.
    for h in range(3,4000,2):
        r=2*(h-1)
        limit=1/(r+sqrt(r*r+r+1))
        gain+=sum(integral(f,limit,128) for f in (I,J))/(4*zeta*h)
    print('extra leading coefficient, truncated after 3999',gain)

if __name__=='__main__':
    local()
    for X in (10**7,10**9,10**10):
        scan(X)
    quadrature()
