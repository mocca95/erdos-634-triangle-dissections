from math import gcd,isqrt
from fractions import Fraction as Q
from collections import Counter

def split(n):
    for i in range(isqrt(n),0,-1):
        if n%(i*i)==0:return n//(i*i),i

def vp(n,p):
    assert n
    v=0
    while n%p==0:v+=1; n//=p
    return v

def vpq(x,p):
    return vp(x.numerator,p)-vp(x.denominator,p)

def triple(z,u,v,k):
    x=k*z
    f=x**3-u*x**2+v*x
    psi3=3*x**4-4*u*x**3+6*v*x*x-v*v
    psi4b=2*x**6-4*u*x**5+10*v*x**4-10*v*v*x*x+4*u*v*v*x-2*v**3
    return (x - 4*f*psi4b/psi3**2)/k

def dec(z,D):
    a,b=z.numerator,z.denominator
    s=isqrt(a*b//D)
    assert a*b==D*s*s
    return s

def local(z,D,s,u,v,k):
    x=k*D*z
    xT=v*D*D/x
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        if k==2 and p==2:
            assert s%2==1
            continue
        assert min(0,vpq(x,p),vpq(xT,p))==-2*vp(s,p)

def sample(u,v,k,lim=1500):
    cnt=Counter()
    for a in range(1,lim+1):
        for b in range(1,lim+1):
            if a%2==b%2 or gcd(a,b)>1:continue
            val=(k*a)**2-u*k*a*b+v*b*b
            if val<=0 or isqrt(k*val)**2!=k*val:continue
            D,t=split(a*b)
            if D%2 or D<=6:continue
            z=Q(a,b)
            local(z,D,t,u,v,k)
            z3=triple(z,u,v,k)
            t3=dec(z3,D)
            assert t3%t==0
            local(z3,D,t3,u,v,k)
            if k==1:
                z2=(z*z-v)**2/(4*z*(z*z-u*z+v))
                t2=dec(z2,D)
                assert t2%t==0 and t2%2==0
                local(z2,D,t2,u,v,k)
            cnt[(z<1,t%2)]+=1
    print((u,v,k),sum(cnt.values()),dict(cnt))

def torsion(u,v):
    counts=[]
    for p in (5,7):
        a=p-sum(1 for x in range(p) for y in range(p) if (x*(x*x-u*x+v)-y*y)%p==0)
        counts.append((p+1-a,(p+1)**2-a**2))
    print("counts",u,v,counts)

for u,v,k in ((3,2,1),(3,3,1),(5,6,2)):
    torsion(u,v)
    sample(u,v,k)
z=triple(Q(11,2),5,6,2)
print("class22",z,dec(z,22))
assert z==Q(1453991099,935108258)
for de in range(12):
    for df in range(12):
        e,f=4+1452*de,3+1452*df
        d=(3*f*f-e*e)*(2*f*f-e*e)
        assert d%16==6 and d%3==1 and d%121==22
print("fixed primes OK")
