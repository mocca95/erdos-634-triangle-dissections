"""Generate exact witnesses for the finite part of the closing construction."""
from collections import Counter
from math import gcd,isqrt

LIMIT=1_000_000
# Endpoints are expressed in hundredths and the left endpoint is open.
ROWS=((107,130,3,2,1),(183,198,4,2,3),(217,232,5,3,4))

def triples(bound=LIMIT):
    for v in range(1,isqrt(bound)+1):
        for u in range(2*v+1,6*v):
            if gcd(u,v)>1:
                continue
            g=gcd(3,u-v)
            a,b,c=(u*u-v*v)//g,v*(2*u+v)//g,(u*u+u*v+v*v)//g
            if b>=bound:
                continue
            for low,high,h,n,k in ROWS:
                if low*b<100*a<=high*b:
                    yield u,v,a,b,c,h,n,k

def closure(u,v,a,b,c,k):
    g=gcd(3,u-v)
    # First lattice, minimize t. Try the full lattice, including thirds.
    start=(a+u)*g//(u+2*v)
    pairs=[]
    for i in range(start-8,start+15):
        for j in range((-i*v//u)-1,(-i*v//u)+5):
            if (i+j)%g:
                continue
            t=(i*u+j*v)//g
            w=(i*(u+v)-j*v)//g
            if (0<t<a and 0<w<=a and c*t>=a*w and c*w-a*t>=a*b):
                pairs.append((t,w))
    if not pairs:
        return
    t,w=min(pairs)
    # Second lattice. Any sufficiently large m will do.
    i0=k*b*u//a
    j0=-k*b*v//a
    for i in range(i0+2,i0-12,-1):
        for j in range(j0-2,j0+15):
            if (i+j)%g:
                continue
            ell=(i*v+j*u)//g
            q=k*b-(i*u+j*v)//g
            m=(i*v-j*(u+v))//g
            if min(ell,q,m-t)>=0:
                return t,w,m,ell,q

def cap_valid(a,b,c,k,cap):
    if cap is None:
        return False
    t,w,m,ell,q=cap
    return (0<t<a and 0<w<=a and min(ell,q,m-t)>=0
            and k*b*b==a*m+q*b+ell*c
            and c*t>=a*w and c*w-a*t>=a*b
            and (c*t-a*w)%b==0 and (c*w-a*t)%b==0)

def moves_valid(a,b,c,h,n,k,seq):
    if seq is None:
        return False
    x,y,D=h*b-c,0,1
    I,J=a,0
    for E,r,s,t in seq:
        if E<1 or not (0<=r<=E*a and 0<=s<=D*b and b*(r+(D-E)*a)-a*s==c*t):
            return False
        dx,f=divmod(-r*c+t*b,a)
        dy,g=divmod(s*c+t*a,b)
        if f or g or min(x,x+dx)<0:
            return False
        if h==3:
            if dy<0:
                return False
        elif dy>0 or x>h*b+y+dy:
            return False
        x,y,D,I,J=x+dx,y+dy,E,I+r,J+s
    return (D,x,y,I,J)==(k,0,h*(a+b)-(k+n)*c,n*b,h*c-k*b-n*(a+b))

def moves(u,v,a,b,c,h,n,k):
    R,S=n*b-k*a,h*c-k*b-n*(a+b)
    if k==1:
        return [(1,R,S,n*c-h*a)]
    C=u*u+u*v+v*v
    g=gcd(3,u-v)
    ii=g*(R*(u+v)+S*v)//(C*(k-1))
    jj=g*(R*v-S*u)//(C*(k-1))
    for i in range(ii-5,ii+7):
        for j in range(jj-5,jj+7):
            if (i+j)%g:
                continue
            r=a+(i*u+j*v)//g
            s=(i*v-j*(u+v))//g
            t=(b*(r-a)-a*s)//c
            seq=[(d+1,r,s,t) for d in range(1,k-1)]
            seq.append((k,n*b-a-(k-2)*r,S-(k-2)*s,n*c-h*a-(k-2)*t))
            if moves_valid(a,b,c,h,n,k,seq):
                return seq

def excluded(a,b,c,h,n,k):
    """No monotone program of this type, even changing the terminal n,k."""
    assert n==(a+b-1)//b
    def kmax(N):
        return min((h*c-N*(a+b))//b,h*(a+2*b)//c-N)
    assert kmax(n)<=(4 if h==4 else k)
    assert k*b*b-a*(c-b)<0 or 0<k*b*b-a*(c-b)<b
    # Maximize m over (1), then test every t against that maximum.
    invb=pow(b,-1,a)
    inva=pow(a,-1,b)
    M=max((R-b*((R*invb)%a))//a for R in range(k*b*b,-1,-c))
    for t in range(1,min(M,a-1)+1):
        cap=min(a,c*t//a)
        d=cap-(cap-c*t*inva)%b
        assert d<=0 or c*d-a*t<a*b
    if h!=4:
        return
    assert kmax(n+1)<=k
    # Possible exception k=4. The last nonempty move must descend.
    y=h*(a+b)-(n+4)*c
    assert y<0 and c*(h*b+y)<b*b

def check():
    count=Counter()
    bad=[]
    for u,v,a,b,c,h,n,k in triples():
        assert a*a+a*b+b*b==c*c and gcd(a,b)==1 and h*b>=a
        cap=closure(u,v,a,b,c,k)
        seq=moves(u,v,a,b,c,h,n,k)
        if not (cap and seq):
            excluded(a,b,c,h,n,k)
            bad.append((h,a,b,'cap' if not cap else 'moves'))
            continue
        assert cap_valid(a,b,c,k,cap) and moves_valid(a,b,c,h,n,k,seq)
        if n==3:
            assert 0<3*b-a and 0<(k+2)*b-a
        count[h]+=1
    print("New closing rule, b below",LIMIT,sorted(count.items()),"total",sum(count.values()))
    print("Omitted records",len(bad),sorted(bad))

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
