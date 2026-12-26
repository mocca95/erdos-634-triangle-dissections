"""Revisión independiente de spectrum con el cociente inverso (a+c)/b."""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, sqrt, fsum, pi, sin, prod

X = 10**10

@lru_cache(maxsize=None)
def odd_support(n):
    if n==1: return frozenset()
    for p in range(2, isqrt(n)+1):
        if n%p==0:
            return odd_support(n//p) ^ {p}
    return frozenset((n,))

mult=Counter()
improvement={}
records=Counter()
def include(name,p,q,legs=None):
    D=p*q
    if D>X or D%8!=2: return
    support=odd_support(p)^odd_support(q)
    if not any(t%4==3 for t in support): return
    if not any(t%8 in (3,5) for t in support): return
    rem=prod(support)%9
    if rem in (2,3,5,8) and not any(t>3 and t%12 in (5,7) for t in support): return
    records[name]+=1
    for h in range(1,1+isqrt(X//D)):
        N=h*h*D
        if N%16 not in (2,10): continue
        mult[N]+=1
        if legs and 3<=h<1+(legs[1]+2*legs[0]-1)//(2*legs[0]):
            assert N not in improvement
            improvement[N]=name,h

# d=f-e, A>=d*f**3, S>A
for d in range(1,1+isqrt(isqrt(X))):
    f=d+1
    while d*f**3<=X:
        if gcd(f,d)==1:
            b=d*(2*f-d)
            Q=b+f*f
            include("A",b,Q)
            include("S",Q,Q+f*f)
        f+=1

# x/y=(a+c)/b; I>=2*y*x**3/9, J>I
for y in range(1,1+isqrt(isqrt(9*X//2))):
    x=y+1
    while 2*y*x**3<=9*X:
        if gcd(x,y)==1:
            aa=x*x-y*y
            bb=y*(2*x+y)
            g=gcd(aa,bb)
            a,b=aa//g,bb//g
            c=isqrt(a*a+b*b+a*b)
            assert c*c==a*a+b*b+a*b and y*(a+c)==x*b
            include("I",b,a+2*b,(a,b))
            include("J",a+b,a+2*b,(a,b))
        x+=1

print("Records",records)
print("All",Counter(n%16 for n in mult), "multiplicities",Counter(mult.values()))
print("Gain",len(improvement),Counter(a for a,h in improvement.values()),"multiplicities", Counter(mult[n] for n in improvement))
print("Gain by h",sorted(Counter(h for a,h in improvement.values()).items()))
print("First",sorted(improvement)[:4])

def simpson(f,n=4096,limit=1):
    w=limit/n
    return w/3*fsum((1 if j in (0,n) else 4 if j%2 else 2)*f(j*w) for j in range(n+1))

# x=sin(t), cancellation of sqrt(1-x**2) in the two singular integrands
a=simpson(lambda t:1/sqrt(2-sin(t)**2),limit=pi/2)
i=simpson(lambda t:1/sqrt(2+2*sin(t)-sin(t)**2),limit=pi/2)
s=simpson(lambda x:1/sqrt((2-x*x)*(3-x*x)))
j=simpson(lambda x:1/sqrt((1+2*x)*(2+2*x-x*x)))
for r in (2,10):
    print(r,((a+s)*(r==2)+s+1.5*(i+j))/(8*pi*pi))

def k_integral(h):
    x=1/(2*(h-1)+sqrt(4*h*h-6*h+3))
    return simpson(lambda t: ((1-t*t)**(-.5)+(1+2*t)**(-.5))/sqrt(2+2*t-t*t),n=128 if h<20 else 16,limit=x)/h

for cutoff in (4000,20000):
    main=fsum(k_integral(h) for h in range(3,cutoff,2))
    print("K truncated",cutoff,main*1.5/(pi*pi))

assert Counter(n%16 for n in mult)=={2:52293,10:40541}
assert len(improvement)==933 and all(mult[n]==1 for n in improvement)
assert Counter(a for a,h in improvement.values())=={'I':474,'J':459}
