"""Finite witness. Integer coordinates carry an extra factor of c."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from f1_theorem import mul, sub, add, det, area, norm, convex, partition, edges

a,b,c = 3304565253164512, 1525901731742115, 4276794295943443
n,k = 3,4
programs = {5: [
    (732432820059291,442511531651083,-1259618581766677),
    (396734426330646,259403326829017,-1237908337021258),
    (143972695671896,87048739548774,-1194916459204296)],
7: [
    (1190203330250093,1495383707249606,-1909818661743299),
    (22888457188974,2746623166599347,-3293100114549938),
    (30517970075309,2899213328324874,-3408280369993731),
    (29530184547457,2201331987741933,-1690374738034287)]}
l,p,q = 52141223547553, 594294385, 750736251
X,Y = (c,0),(0,c)
V=sub(X,Y)
L,F,G=(a,-a-b),(b,a),(a+b,-b)
O=(0,0)

def at(P,i,A,j=0,B=O):
    return add(P,add(mul(i,A),mul(j,B)))

parts=[]
def piece(E,D,poly):
    # A polygon on the E,D grid, cells split along E-D or E+D.
    poly = list(dict.fromkeys(poly))
    assert len(poly)>=3
    if area(poly)<0:
        poly.reverse()
    assert convex(poly)
    for sign in (-1,1):
        if sorted([norm(E),norm(D),norm(at(E,sign,D))]) == sorted([a*a*c*c,b*b*c*c,c**4]):
            break
    else:
        raise AssertionError((E,D))
    for P,Q in edges(poly):
        R=sub(Q,P)
        i,u=divmod(det(R,D),det(E,D))
        j,v=divmod(det(E,R),det(E,D))
        assert not (u or v) and (i==0 or j==0 or i==sign*j)
    parts.append(poly)

def rect(P,x,A,y,B):
    assert x>0 and y>0
    piece(A,B,[P,at(P,x,A),at(P,x,A,y,B),at(P,y,B)])

def band(P,E,D,m,w):
    assert 0<w<=m
    piece(E,D,[P,at(P,w,E),at(P,w,E,m-w,D),at(P,m,D)])

def strip(P,A,B,u,v):
    # Length ab on A, length ua+vb on B.
    assert min(u,v)>=0
    if u:
        rect(P,a,mul(b,A),u,mul(a,B))
    if v:
        rect(at(P,u*a,B),b,mul(a,A),v,mul(b,B))

def staircase():
    assert c*c==a*a+a*b+b*b
    I,J,d=a,0,1
    w=a
    P=at(H,-a*c,X)
    for idx in range(len(steps)+1):
        Z=at(P,d*a*b,F)
        assert Z==at(H,-I*a,G,-J*b,L)
        band(P,mul(c,X),mul(b,F),d*a,w)
        if idx==len(steps):
            band(P,mul(c,Y),mul(a,F),d*b,d*b)
            assert I==n*b and d==k
            Q=at(P,k*b*c,Y)
            assert Q==at(U,-n*b*c,Y)
            assert at(Q,k*b*b,L)==Z
            if h==5:
                piece(mul(a,X),mul(b,Y),[mul(-h*b*b,Y),P,at(P,(P[1]//(b*c)+h*b)*a,X)])
            return Q
        r,s,t=steps[idx]
        e=min(d+1,k)
        assert b*(r-(e-d)*a)-a*s==c*t
        band(P,mul(c,Y),mul(a,F),d*b,s)
        rect(Z,I,mul(a,G),s,mul(-b,L))
        P1=at(P,-r*c+t*b,X,s*c+t*a,Y)
        assert P[0]%(c*a)==0 and (P1[1]-P[1])%(b*c)==0
        if h==7:
            rect((0,P[1]),P[0]//(c*a),mul(a,X),(P1[1]-P[1])//(b*c),mul(b,Y))
        else:
            low=P1[1]//(c*b)+h*b
            dy=(P[1]-P1[1])//(b*c)
            rect((P[0],P1[1]),low-P[0]//(a*c),mul(a,X),dy,mul(b,Y))
            piece(mul(a,X),mul(b,Y),[(low*a*c,P1[1]),(low*a*c,P[1]),((low+dy)*a*c,P[1])])
        T=at(P,s*c,Y)
        piece(mul(b,X),mul(a,Y),[T,at(T,t*a,Y),at(P1,r*c,X)])
        P,I,J,w,d=P1,I+r,J+s,r,e

def cap(Q):
    d,r=a+b-c,c-b
    assert k*b*b-a*r==p*a+q*b+l*c
    E=at(Q,l*c,L)
    I=at(E,a*b,Y)
    J=at(I,a*(c-a),V)
    A=at(Q,b*c,Y)
    Z=at(E,c*b,Y)
    piece(mul(a,V),mul(b,Y),[Q,E,Z,A])
    piece(mul(a,V),mul(b,Y),[I,J,Z])
    K=at(E,d*b,V)
    M=at(K,a*b,Y)
    N=at(K,a*a,V)
    W=at(E,a*r,L)
    W1=at(W,a*b,G)
    rect(E,d,mul(b,V),b,mul(a,Y))
    piece(mul(a,V),mul(b,Y),[K,N,M])
    piece(mul(a,L),mul(b,G),[E,W,N])
    piece(mul(a,L),mul(b,G),[N,W1,J,M])
    strip(W,G,L,p,q)
    for j in range(1,n):
        C=at(Q,k*b*b,L,j*a*b,G)
        y=j*b*(a+b)+k*b*b-a*a
        u,v=(3*b-a,(j+k)*b-(3-j)*a)
        assert y==u*a+v*b
        strip(C,G,mul(-1,L),u,v)
        B=at(C,-y,L)
        D=at(B,a*b,G)
        E1=at(D,-a*a,L)
        A1=at(A,b*c,Y)
        assert A==at(B,-a*a,L) and A1==at(E1,-b*(a+b),L)
        piece(mul(b,G),mul(-a,L),[B,D,A])
        piece(mul(b,Y),mul(-c,L),[D,A,A1])
        A=A1
    assert A==U

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    for h,steps in programs.items():
        H,U=mul(h*a*b,X),mul(h*b*(a+b),Y)
        parts.clear()
        cap(staircase())
        Z=mul(-h*b*b,Y)
        if h==7:
            partition([O,H,U],parts)
            print("F1",h,"polygons",len(parts),"tiles",h*h*b*(a+b))
            piece(mul(a,X),mul(b,Y),[Z,H,O])
        partition([Z,H,U],parts)
        assert h*h*b*(a+2*b)==770*(h*112233488256123)**2
        print("I120",h,"polygons",len(parts),"tiles",h*h*b*(a+2*b))
