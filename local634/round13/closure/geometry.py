"""Reconstruct the two-unit closing trapezoid using the L,G frame."""
from pathlib import Path
import sys
sys.path.insert(1,str(Path(__file__).resolve().parents[3]))
from f1_theorem import add, mul, norm, sub, partition, area, det, edges, convex
from check import closure, triples, cap_valid

def regions(a,b,c,k,cap):
    assert cap_valid(a,b,c,k,cap)
    # All coordinates have a common extra factor c.
    L,G,V,Y=(c,0),(0,c),(a,b),(-a-b,a)
    O=(0,0)
    t,w,m,ell,q=cap
    K=(c*t-a*w)//b
    D=(c*w-a*t)//b-a
    U=mul(2*b*c,Y)
    T=mul(k*b*b,L)
    R=add(T,mul(2*a*b,G))
    E=mul(ell*c,L)
    E1=add(E,mul(a*m,L))
    pieces=[]
    def rect(p,d,s,e,f):
        assert min(d,e)>=0
        if d and e:
            x,y=add(p,mul(d,s)),add(p,mul(e,f))
            pieces.append((s,f,[p,x,add(y,mul(d,s)),y]))
        return add(p,mul(d,s))
    rect(O,ell,mul(c,L),2*c,mul(b,Y))
    rect(E1,q,mul(b,L),2*b,mul(a,G))
    P=E
    for i,(r,s) in enumerate(((t,w),(a,2*a-w),(a-t,2*c-2*a))):
        W=add(P,mul(a*r,L))
        N=add(P,mul(c*r,V))
        M=sub(N,mul(c*s,L))
        Z=sub(N,mul(a*s,V))
        pieces.append((mul(a,L),mul(b,G),[P,W,N]))
        if s:
            pieces.append((mul(a,V),mul(b,Y),[Z,N,M]))
        if i==1:
            W=rect(W,D,mul(b,L),b,mul(a,G))
        d=(m-t,m-a+b,m-2*a+2*c)[i]
        rect(W,d,mul(a,L),r,mul(b,G))
        P=M
    assert P==add(E,U)
    Z=rect(E,K,mul(b,V),2*b,mul(a,Y))
    rect(add(Z,mul(w*b,Y)),c-2*a+w,mul(a,V),2*a-w,mul(b,Y))
    return [O,T,R,U],pieces

def check():
    seen=set()
    for u,v,a,b,c,h,n,k in triples(5000):
        cap=closure(u,v,a,b,c,k)
        if cap is None:
            continue
        key=h,tuple(x==0 for x in cap)
        if key in seen and b>300:
            continue
        board,pieces=regions(a,b,c,k,cap)
        polygons=[]
        for d,e,poly in pieces:
            if area(poly)<0:
                poly.reverse()
            assert convex(poly)
            diagonals=[f for f in (add(d,e),sub(d,e)) if
                       sorted(map(norm,[d,e,f]))==sorted((x*c)**2 for x in (a,b,c))]
            assert len(diagonals)==1
            for P,Q in edges(poly):
                z=sub(Q,P)
                assert any(det(z,t)==0 and not z[int(t[0]==0)]%t[int(t[0]==0)]
                           for t in (d,e,*diagonals))
            polygons.append(poly)
        partition(board,polygons)
        print("Trapezoid",a,b,c,"k",k,"parts",len(pieces))
        seen.add(key)
    assert {k[0] for k in seen}=={3,4,5}

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
