"""Test prescribed rounding for large integers. Decimals select inputs only."""
from independent import candidate, board
from collections import Counter
from math import gcd
from fractions import Fraction as F
from decimal import Decimal as DD,getcontext
getcontext().prec=60

def large(u,v,a,b,c,h,n,k):
    i=(a+u+u+2*v-1)//(u+2*v)
    j=-(i*v//u)
    t,d=i*u+j*v,i*(u+v)-j*v
    I=k*b*u//(u*u-v*v)-1
    J=-(k*b*v//(u*u-v*v))+1
    m,ell,q=I*v-J*(u+v),I*v+J*u,k*b-I*u-J*v
    cap=t,d,m,ell,q
    assert candidate.cap_valid(a,b,c,k,cap)
    if k==1:
        seq=[(1,2*b-a,3*c-3*b-2*a,2*c-3*a)]
    else:
        p=k-1
        R,S=n*b-k*a,h*c-k*b-n*(a+b)
        C=u*u+u*v+v*v
        i,j=round(F(R*(u+v)+S*v,p*C)),round(F(R*v-S*u,p*C))
        r,s,t=a+i*u+j*v,i*v-j*(u+v),i*v+j*u
        seq=[(d,r,s,t) for d in range(2,k)]
        seq.append((k,n*b-a-(k-2)*r,S-(k-2)*s,n*c-h*a-(k-2)*t))
    assert candidate.moves_valid(a,b,c,h,n,k,seq)
    return board(a,b,c,h,n,k,seq,cap)

def run():
    many=Counter()
    for h,n,k,points in [(3,2,1,['1.00001','1.07','1.30','1.324717957244746025960908854478097340734']), (4,2,3,['1.83001','1.98','1.99','2']), (5,3,4,['2.17001','2.32','2.38','2.38297576790623749412270853645'])]:
        if h!=4:
            z=DD(points[-1])
            for i in range(7):
                z-=(z**3-k*(z+1))/(3*z*z-k)
            points[-1]=str(z)
        for v in [350,501,800,1024,1133,1447,10**6+1,10**10+7,10**40+9]:
            for point in points:
                z=DD(point)
                center=int(v*(z+(z*z+z+1).sqrt()))
                for u in range(center-40,center+5):
                    if gcd(u,v)>1: continue
                    g=gcd(3,u-v)
                    a,b,c=(u*u-v*v)//g,v*(2*u+v)//g,(u*u+u*v+v*v)//g
                    if a<=b or b<10**6: continue
                    if h==4 and (a>=2*b or (2*b-a)**2<100*b): continue
                    ratio=F(k*b,a)-F(a*a,b*(a+b))
                    if ratio<0 or ratio**2< F(21*21,b): continue
                    if (h==4 and 100*a<=183*b) or (h==5 and 100*a<=217*b): continue
                    large(u,v,a,b,c,h,n,k)
                    many[h]+=1
    print("Large boards",sorted(many.items()))
    assert sum(many.values()) > 2600

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    run()
