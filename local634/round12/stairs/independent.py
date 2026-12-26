from math import gcd,isqrt
from collections import Counter
import random

class V(tuple):
    def __new__(cls,x,y): return tuple.__new__(cls,(x,y))
    def __add__(self,q): return V(self[0]+q[0],self[1]+q[1])
    def __sub__(self,q): return V(self[0]-q[0],self[1]-q[1])
    def __rmul__(self,k): return V(self[0]*k,self[1]*k)
    def __matmul__(self,q): return self[0]*q[1]-self[1]*q[0]
    def norm(self): return self[0]**2+self[0]*self[1]+self[1]**2

def make(a,b,c,h,f4):
    assert 0<a<b and a*a+a*b+b*b==c*c
    d=gcd(a,b+c); u=(b+c)//d; v=a//d; g=gcd(u-v,3)
    assert a*g==v*(2*u+v) and b*g==u*u-v*v and g*c==u*u+u*v+v*v
    if h==3:
        pairs=[(1,1)]*(u-6*v)+[(4,1)]*(2*v)
        random.Random(u+v).shuffle(pairs)
    else:
        raw=[1]*v
        for i in range((u-4*v)//g):
            raw[i%v]+=g
        assert sum(raw)==u-3*v
        pairs=[(1,j) for j in raw]
    motions=[]
    for n,j in pairs:
        R,s,t=(v*n+(u+v)*j)//g,(u*n-v*j)//g,(u*j-v*n)//g
        assert R*b==a*s+c*t
        motions.append((1+(R-1)//a,R,s,t))
    assert 1<=motions[0][0]<=(3 if f4 else 1)
    motions.append((1,0,b,0))
    O=V(0,0); X=V(c,0); Y=V(0,c); Z=-h*a*(a+b)*f4*X
    H=h*a*b*X; U=h*b*(a+b)*Y
    L=V(a,-a-b); F=V(b,a); G=L+F; W=X-Y
    residual=Counter(); count=0
    def poly(A,B,diag,*p):
        nonlocal count
        # exact grid, convexity, tile lengths, and orientation
        assert sorted([A.norm(),B.norm(),(A+diag*B).norm()])==[(k*c)**2 for k in [a,b,c]]
        assert A@B
        for i in range(len(p)):
            delta=p[i]-p[i-1]
            assert ((p[i-1]-p[i-2])@delta)>0
            x,y=delta@B,A@delta
            assert not x%(A@B) and not y%(A@B) and (not x or not y or x==diag*y)
            count+=p[i-1]@p[i]
        push(p)
    def push(p):
        for i in range(len(p)):
            delta=p[i]-p[i-1]; d=gcd(*delta)
            if delta<V(0,0): d=-d
            tangent=V(delta[0]//d,delta[1]//d)
            residual[(tangent,p[i])]+=1
            residual[(tangent,p[i-1])]-=1
    push([H,Z,U])
    D=motions[0][0]
    P=H-D*a*c*X
    I=prev=D*a; J=0
    def left(P):
        assert not P[1]%(b*c)
        return Z+(P[1]//(b*c))*(f4*a*X+b*Y)
    old=left(P)
    for i,(D,R,s,t) in enumerate(motions):
        T=P+D*a*b*F
        assert T==H-I*a*G-J*b*L
        A=P+s*c*Y; B=A+t*a*Y; C=A+t*c*F
        E=motions[i+1][0] if t else 1
        r=R-(D-E)*a
        assert 0<=r<=E*a and 0<s<=D*b
        if prev==D*a: poly(c*X,b*F,-1,P,P+prev*c*X,T)
        else: poly(c*X,b*F,-1,P,P+prev*c*X,T+prev*a*G,T)
        if s==D*b: poly(c*Y,a*F,-1,P,T,A)
        else: poly(c*Y,a*F,-1,P,T,T-s*b*L,A)
        if t:
            poly(a*Y,c*F,-1,A,C,B)
            poly(a*G,b*L,1,T,T+I*a*G,T+I*a*G-s*b*L,T-s*b*L)
        new=left(B)
        assert P[0]>=new[0]
        foot=V(new[0],P[1])
        if f4: poly(a*X,b*Y,1,old,foot,new)
        if P[0]>new[0]: poly(a*X,b*Y,1,foot,P,B,new)
        P=C-r*c*X; prev=r; I+=r; J+=s; old=new
    Q=P
    assert Q==U-b*c*Y and T==Q+b*b*L
    if f4: poly(a*X,b*Y,1,old,Q,U)
    r=c-b; d=a-r
    I=Q+a*b*Y; J=I+a*(c-a)*W; K=Q+d*b*W
    M=K+a*b*Y; N=K+a*a*W; W0=Q+a*r*L; W1=W0+a*b*G
    T1=T+a*b*G
    poly(a*L,b*G,1,Q,W0,N)
    poly(a*L,b*G,1,N,W1,J,M)
    poly(b*W,a*Y,-1,Q,K,M,I)
    poly(a*W,b*Y,-1,K,N,M)
    poly(a*W,b*Y,-1,I,J,U)
    S=W0+(2*b-c)*a*L
    poly(a*L,b*G,1,W0,S,S+a*b*G,W1)
    poly(b*L,a*G,1,S,T,T1,S+a*b*G)
    assert not +residual and not -residual
    assert count==h*h*(a+b)*(b+f4*(a+b))*a*b*c*c
    return motions[0][0]
if __name__=='__main__':
    tested=Counter()
    for b in range(1,2101):
        for a in range(1,b//2+1):
            c=isqrt(a*a+a*b+b*b)
            if c*c!=a*a+a*b+b*b or gcd(a,b)>1:continue
            u,v=(b+c)//gcd(a,b+c),a//gcd(a,b+c); g=gcd(u-v,3)
            if b>4*a:
                tested[3,False,make(a,b,c,3,False)]+=1
            for extra in [False,True]:
                limit=max(range(1,2*(1+2*extra)*v,g))
                if u<=v*(limit+3):
                    tested[2,extra,make(a,b,c,2,extra)]+=1
    print(tested, sum(tested.values()))
    rng=random.Random(137)
    for v in range(1,160):
        for extra in [False,True]:
            D=3 if extra else 1
            for g in [1,3]:
                B=v*(max(range(1,2*D*v,g))+3)
                for u in (B,B-1,B-2,B-3,rng.randint(1,B)):
                    if gcd(u,v)>1 or gcd(3,u-v)!=g: continue
                    a,b,c=(v*(2*u+v))//g,(u*u-v*v)//g,(u*u+u*v+v*v)//g
                    if b>2*a:
                        tested[2,extra,make(a,b,c,2,extra)]+=1
    print(tested, sum(tested.values()))
