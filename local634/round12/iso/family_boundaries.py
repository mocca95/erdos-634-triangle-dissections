"""Reconstruct the physical polygons for the family certificates."""
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
from collections import Counter
import sys
from math import gcd,isqrt
from boundary import verify_region,boundary
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'local634'/'round12'/'iso'))
import families as f

def mul(n,P):
    return n*P[0],n*P[1]

def at(P,n,V,m=0,W=(0,0)):
    return P[0]+n*V[0]+m*W[0],P[1]+n*V[1]+m*W[1]

def reconstruct(a,b,c,h,n,k,cap,steps):
    p,q,l=cap
    X,Y=(c,0),(0,c)
    F,L,G,V=(b,a),(a,-a-b),(a+b,-b),(c,-c)
    O=(0,0)
    H,U,Z=mul(h*a*b,X),mul(h*b*(a+b),Y),mul(-h*b*b,Y)
    ev=boundary([Z,H,U])
    total=0
    def add(u,v,*vertices):
        nonlocal total
        if len(set(vertices))<3:
            return
        total+=verify_region(u,v,list(vertices),a,b,c,c)
        ev.subtract(boundary(list(vertices)))
    def rect(P,x,u,y,v):
        assert min(x,y)>=0
        if x*y:
            add(u,v,P,at(P,x,u),at(P,x,u,y,v),at(P,y,v))
    def band(P,D,r,E,W):
        assert 0<=r<=D
        if r:
            add(E,W,P,at(P,r,E),at(P,r,E,D-r,W),at(P,D,W))
    def strip(P,V,W,x,y):
        rect(P,a,mul(b,V),x,mul(a,W))
        rect(at(P,a*x,W),b,mul(a,V),y,mul(b,W))
    ax,by=mul(a,X),mul(b,Y)
    P=at(H,-a*c,X)
    I,J,D,w=a,0,1,a
    ascending=h*(a+b)>=(k+n)*c
    def ell(y):
        return a*(y//b+h*b*c),y
    for E,r,s,t in list(steps)+[(None,0,k*b,0)]:
        T=at(H,-I*a,G,-J*b,L)
        assert T==at(P,D*a*b,F)
        band(P,D*a,w,mul(c,X),mul(b,F))
        band(P,D*b,s,mul(c,Y),mul(a,F))
        if E is None:
            if ascending:
                add(ax,by,Z,H,O)
            else:
                add(ax,by,Z,P,ell(P[1]))
            break
        A=at(P,s*c,Y)
        B=at(A,t*a,Y)
        C=at(A,t*c,F)
        nextP=at(C,-r*c,X)
        add(mul(b,X),mul(a,Y),A,B,C)
        rect(T,I,mul(a,G),s,mul(-b,L))
        if ascending:
            rect((0,P[1]),P[0]//ax[0],ax,(nextP[1]-P[1])//by[1],by)
        else:
            D1=ell(nextP[1])
            D2=ell(P[1])
            rect((P[0],nextP[1]),(D1[0]-P[0])//ax[0],ax,(P[1]-nextP[1])//by[1],by)
            add(ax,by,D1,D2,(D1[0],P[1]))
        D,I,J,w,P=E,I+r,J+s,r,nextP
    Q=at(U,-n*b*c,Y)
    assert Q==at(P,k*b*c,Y)
    assert T==at(Q,k*b*b,L)
    d=a+b-c
    R=at(Q,l*c,L)
    K=at(R,d*b,V)
    N=at(K,a*a,V)
    M=at(K,a*b,Y)
    I=at(R,a*b,Y)
    J=at(I,a*(c-a),V)
    W=at(R,a*(c-b),L)
    W1=at(W,a*b,G)
    Z1=at(R,b*c,Y)
    A=at(Q,b*c,Y)
    av=mul(a,V)
    add(av,by,Q,R,Z1,A)
    add(av,by,I,J,Z1)
    rect(R,d,mul(b,V),b,mul(a,Y))
    add(av,by,K,N,M)
    add(mul(a,L),mul(b,G),R,W,N)
    add(mul(a,L),mul(b,G),N,W1,J,M)
    strip(W,G,L,p,q)
    for j in range(1,n):
        C=at(T,j*a*b,G)
        strip(C,G,mul(-1,L),n*b-a,(j+k)*b-(n-j)*a)
        B=at(A,a*a,L)
        D=at(B,a*b,G)
        A1=at(A,b*c,Y)
        add(mul(b,G),mul(-a,L),B,D,A)
        add(by,mul(-c,L),D,A,A1)
        A=A1
    assert A==U
    assert not any(ev.values())
    assert total==h*h*b*(a+2*b)
    return True

if __name__=='__main__':
    original=f.valid
    selected=Counter()
    def probe(*args):
        if not original(*args):
            return False
        a,b,c,h,n,k,cap,steps=args
        if len(sys.argv)>1 and b>int(sys.argv[1]) and (a,b) not in f.EXTRA:
            return True
        try:
            reconstruct(*args)
        except Exception:
            print('ERROR',args)
            raise
        selected[h]+=1
        if sum(selected.values())%10000==0:
            print(sum(selected.values()),'signed boundary checks',flush=True)
        return True
    f.valid=probe
    f.run()
    print('independently validated polygons',selected)
