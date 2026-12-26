"""Finite part of families.md. Checks only exact integer conditions."""
from math import gcd, isqrt
from collections import Counter

LIMIT = 1_000_000

def end_parameters(a,b,c,k,u,v):
    # Round near the solution with p=q=0. Allow extra thirds when g=3.
    C=u*u+u*v+v*v
    ii=(k*b*(u+v)-(b-c)*v)//C
    jj=((b-c)*u+k*b*v)//C
    g=gcd(3,u-v)
    for j in range(g*(jj+1),g*(jj-5),-1):
        for i in range(g*(ii+1),g*(ii-4),-1):
            if (i+j)%g:
                continue
            p=b-c+(i*v-j*(u+v))//g
            q=k*b-(i*u+j*v)//g
            l=(i*v+j*u)//g
            if min(p,q,l)>=0:
                return p,q,l

def valid(a,b,c,h,n,k,cap,steps):
    if cap is None or min(cap)<0:
        return False
    p,q,l=cap
    if k*b*b-a*(c-b)!=a*p+b*q+c*l:
        return False
    for j in range(1,n):
        A=n*b-a
        B=(j+k)*b-(n-j)*a
        if min(A,B)<0 or A*a+B*b!=j*b*(a+b)+k*b*b-a*a:
            return False
    D=1
    x,y=h*b-c,0
    I,J=a,0
    ascending=h*(a+b)>=(k+n)*c
    for E,r,s,t in steps:
        if not (1<=E and 0<=r<=E*a and 0<=s<=D*b):
            return False
        if b*(r+(D-E)*a)-a*s!=c*t:
            return False
        dx,f=divmod(-r*c+t*b,a)
        dy,g=divmod(s*c+t*a,b)
        if f or g or min(x,x+dx)<0:
            return False
        if ascending:
            if dy<0:
                return False
        elif dy>0 or x>h*b+y+dy:
            return False
        D,x,y,I,J=E,x+dx,y+dy,I+r,J+s
    return (D,x,y,I,J)==(k,0,h*(a+b)-(k+n)*c,n*b,h*c-k*b-n*(a+b))

def find(a,b,c,h,n,k,u,v):
    cap=end_parameters(a,b,c,k,u,v)
    if cap is None:
        return False
    R,S=n*b-k*a,h*c-k*b-n*(a+b)
    if k==1:
        return valid(a,b,c,h,n,k,cap,[(1,R,S,n*c-h*a)])
    m=k-1
    C=u*u+u*v+v*v
    ii=(R*(u+v)+S*v)//(C*m)
    jj=(R*v-S*u)//(C*m)
    g=gcd(3,u-v)
    for i in range(g*(ii-2),g*(ii+4)):
        for j in range(g*(jj-2),g*(jj+4)):
            if (i+j)%g:
                continue
            r=a+(i*u+j*v)//g
            s=(i*v-j*(u+v))//g
            t=(b*(r-a)-a*s)//c
            steps=[(d+1,r,s,t) for d in range(1,m)]
            steps.append((k,n*b-a-(m-1)*r,S-(m-1)*s,n*c-h*a-(m-1)*t))
            if valid(a,b,c,h,n,k,cap,steps):
                return True
    return False

# Entries are h,n,k followed by (next depth, r, s, t) for each step.
EXTRA={
  (5,3):(4,2,3,[(3,1,3,-6)]),
  (8,7):(4,2,2,[(2,0,6,-8),(2,6,2,2)]),
  (77,40):(5,2,5,[(3,0,23,-77),(5,3,58,-102)]),
  (160,87):(5,2,4,[(2,9,82,-121),(4,5,161,-245)]),
  (155,144):(4,2,2,[(2,0,115,-155),(2,133,35,53)]),
  (304,161):(5,2,4,[(2,6,157,-234),(4,12,314,-468)]),
  (459,245):(5,2,4,[(2,3,234,-354),(4,28,473,-703)])}

def run():
    counts=Counter()
    for v in range(1,isqrt(LIMIT)+1):
        for u in range(2*v+1,6*v):
            if gcd(u,v)>1:
                continue
            g=gcd(3,u-v)
            a,b,c=(u*u-v*v)//g,v*(2*u+v)//g,(u*u+u*v+v*v)//g
            if b>=LIMIT or a<=b or 100*a>217*b:
                continue
            assert a*a+a*b+b*b==c*c and gcd(a,b)==1
            if (a,b) in EXTRA:
                h,n,k,steps=EXTRA[a,b]
                assert valid(a,b,c,h,n,k,end_parameters(a,b,c,k,u,v),steps)
            else:
                h,n,k=(3,2,1) if 10*a<=11*b else ((4,2,3) if 10*a<=19*b else (5,3,4))
                assert find(a,b,c,h,n,k,u,v),(a,b,c,h)
            threshold=3 if 100*a<=107*b else (4 if 100*a<=183*b else 5)
            assert h<=threshold and h*b>=a
            counts[threshold]+=1
    print("Primitive records below b =",LIMIT,sorted(counts.items()),"total",sum(counts.values()))

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    run()
