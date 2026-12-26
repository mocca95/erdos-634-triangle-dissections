"""Check complete I120 boards and the F1 boards at scale three.

Run with --all for b < 10**6. The default tests b < 5000. The independent
enumeration is compared with check.py, which also supplies the witnesses.
The reconstruction and the verification of polygons use no other code.
"""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, isqrt

import check as candidate


def triples(limit):
    # For 1 < a/b <= 2.32 we have c < 3b and
    # 1/2 < f/e = (c-a)/b = 1/(c/b+a/b)*(a/b+1) < 3/4.
    # In fact c > a+b/2, and c < a+3b/4 by squaring.
    # Substitution gives (a,b,c) in the proportions below.
    # The common divisor of e²-f²,e(2f-e) equals gcd(e+f,2f-e)
    # because f/e is reduced, hence is at most 3. Thus c>=e²/4.
    for e in range(2,1+isqrt(12*limit)):
        for f in range(e//2+1,(3*e+3)//4):
            if gcd(f,e)!=1: continue
            A,B=e*e-f*f,e*(2*f-e)
            g=gcd(A,B)
            a,b,c=A//g,B//g,(e*e-e*f+f*f)//g
            if b>=limit: continue
            if 107*b<100*a<=130*b: h,n,k=3,2,1
            elif 183*b<100*a<=198*b: h,n,k=4,2,3
            elif 217*b<100*a<=232*b: h,n,k=5,3,4
            else: continue
            assert g in (1,3) and c*c==a*a+a*b+b*b
            s=gcd(a+c,b)
            yield (a+c)//s,b//s,a,b,c,h,n,k

def shift(P,D,m=1):
    return P[0]+m*D[0], P[1]+m*D[1]
def vec(m,D):
    return m*D[0],m*D[1]
def det(A,B):
    return A[0]*B[1]-A[1]*B[0]
def norm(P):
    return P[0]**2+P[0]*P[1]+P[1]**2

def board(a,b,c,h,n,k,seq,cap):
    # In integer X,Y coordinates scaled by c.
    X,Y=(c,0),(0,c)
    F,L,G,V=(b,a),(a,-a-b),(a+b,-b),(c,-c)
    O,H,U,Z=(0,0),vec(h*a*b,X),vec(h*b*(a+b),Y),vec(-h*b*b,Y)
    events=Counter()
    target=sorted([a*a*c*c,b*b*c*c,c**4])
    total=0
    count=0

    def add(P,Q,sgn=1):
        # Record the signed change in edge multiplicity at each endpoint.
        # Its position and the unoriented primitive direction fix the line.
        # Vanishing at all endpoints also covers partial contacts.

        dx,dy=Q[0]-P[0],Q[1]-P[1]
        g=gcd(dx,dy)
        assert g
        if dx<0 or (dx==0 and dy<0): g=-g
        d=dx//g,dy//g
        events[d,P]+=sgn
        events[d,Q]-=sgn
        return dx,dy

    def poly(A,B,*points):
        # Choose the unique grid diagonal giving the prescribed tile.
        # Each edge must be an integral multiple of A, B or the diagonal.

        nonlocal total,count
        P=list(dict.fromkeys(points))
        assert len(P)>=3
        signs=[s for s in (1,-1) if sorted([norm(A),norm(B),norm(shift(A,B,s))])==target]
        assert len(signs)==1
        sign=signs[0]
        area=sum(det(p,q) for p,q in zip(P,P[1:]+P[:1]))
        assert area
        if area<0: P.reverse()
        total+=abs(area)
        count+=1
        div=det(A,B)
        for p,q in zip(P,P[1:]+P[:1]):
            edge=add(p,q)
            assert all(det(edge,shift(r,p,-1))>=0 for r in P)
            i,u=divmod(det(edge,B),div)
            j,v=divmod(det(A,edge),div)
            assert not (u or v) and (not i or not j or i==sign*j)

    def rect(P,D,m,E,l):
        assert min(m,l)>=0
        Q=shift(P,D,m)
        if m and l: poly(D,E,P,Q,shift(Q,E,l),shift(P,E,l))
        return Q

    def band(P,D,E,width,size):
        assert 0<=width<=size
        Q=shift(P,D,width)
        if width: poly(D,E,P,Q,shift(Q,E,size-width),shift(P,E,size))

    def close(A):
        assert not any(events.values())
        assert total==A*a*b*c*c

    # Two bands and the rest of the board.
    aX,bX,aY,bY=vec(a,X),vec(b,X),vec(a,Y),vec(b,Y)
    cX,cY=vec(c,X),vec(c,Y)
    P=shift(H,cX,-a)
    I,width,D=a,a,1
    for E,r,s,t in seq:
        band(P,cX,vec(b,F),width,D*a)
        band(P,cY,vec(a,F),s,D*b)
        T=shift(P,F,D*a*b)
        rect(T,vec(a,G),I,vec(-b,L),s)
        A=shift(P,cY,s)
        B=shift(A,aY,t)
        C=shift(B,bX,t)
        if t: poly(bX,aY,A,B,C)
        R=shift(C,cX,-r)
        assert P[0]%(a*c)==P[1]%(b*c)==R[0]%(a*c)==R[1]%(b*c)==0
        if h==3:
            rect((0,P[1]),aX,P[0]//(a*c),bY,(R[1]-P[1])//(b*c))
        else:
            d=(P[1]-R[1])//(b*c)
            l=h*b+R[1]//(b*c)-P[0]//(a*c)
            B=rect((P[0],R[1]),aX,l,bY,d)
            C=shift(B,bY,d)
            if d: poly(aX,bY,B,C,shift(C,aX,d))
        I,width,P,D=I+r,r,R,E
    band(P,cX,vec(b,F),width,D*a)
    band(P,cY,vec(a,F),D*b,D*b)
    if h!=3: poly(aX,bY,P,Z,shift(P,aX,h*b+P[1]//(b*c)))
    Q=shift(P,cY,D*b)
    assert Q==shift(U,cY,-n*b)

    # Remove the two outside parallelograms. Calculate right-hand
    # rectangle widths by measuring displacements along L.

    t,d,m,l,q=cap
    assert (c*t-a*d)%b==(c*d-a*t)%b==0
    K=(c*t-a*d)//b
    W=(c*d-a*t)//b-a
    aL,bL=vec(a,L),vec(b,L)
    aG,bG=vec(a,G),vec(b,G)
    aV,bV=vec(a,V),vec(b,V)
    E=rect(Q,vec(c,L),l,bY,2*c)
    R=shift(E,aL,m)
    T=rect(R,bL,q,aG,2*b)
    assert T==shift(Q,bL,k*b)
    P=E
    for idx,(r,s) in enumerate(((t,d),(a,2*a-d),(a-t,2*c-2*a))):
        assert min(r,s)>0
        A=shift(P,aL,r)
        N=shift(A,bG,r)
        M=shift(N,L,-s*c)
        B=shift(M,bY,-s)
        poly(aL,bG,P,A,N)
        poly(aV,bY,B,N,M)
        if idx==1: A=rect(A,bL,W,aG,b)
        assert det(shift(A,R,-1),L)==0
        width,rem=divmod(det(shift(R,A,-1),G),det(aL,G))
        assert not rem
        rect(A,aL,width,bG,r)
        R=shift(R,bG,r)
        P=M
    B=rect(E,bV,K,aY,2*b)
    rect(shift(B,bY,d),aV,c-2*a+d,bY,2*a-d)
    if n==3:
        # Extend n=2 by a strip and two triangles.
        R=shift(T,G,2*a*b)
        W=rect(R,vec(-a,L),3*b-a,bG,a)
        B=rect(W,vec(-b,L),(k+2)*b-a,aG,b)
        A=shift(Q,cY,2*b)
        D=shift(B,G,a*b)
        poly(bG,aL,A,B,D)
        poly(bY,vec(c,L),D,A,U)

    # Check F1 separately before adding the lower triangle.
    if h==3:
        for A,B in ((O,H),(H,U),(U,O)): add(A,B,-1)
        close(h*h*b*(a+b))
        for A,B in ((O,H),(H,U),(U,O)): add(A,B)
        poly(aX,bY,O,Z,H)
    for A,B in ((Z,H),(H,U),(U,Z)): add(A,B,-1)
    close(h*h*b*(a+2*b))
    return count


def run(limit):
    mine=set(triples(limit))
    assert mine==set(candidate.triples(limit))
    ok,bad,counts=Counter(),[],Counter()
    for u,v,a,b,c,h,n,k in sorted(mine):
        cap=candidate.closure(u,v,a,b,c,k)
        seq=candidate.moves(u,v,a,b,c,h,n,k)
        if cap is None or seq is None:
            bad.append((h,a,b))
            continue
        try:
            count=board(a,b,c,h,n,k,seq,cap)
        except AssertionError:
            print("Failed for",a,b,c,h,n,k,seq,cap)
            raise
        ok[h]+=1
        counts[h]+=count
    if limit==10**6:
        assert ok=={3:27684,4:13379,5:11868}
    assert set(ok)=={3,4,5} and len(bad)==20
    print("b below",limit,"I120 boards",sorted(ok.items()),"F1 boards",ok[3])
    print("Polygons by scale",sorted(counts.items()),"total",sum(counts.values()))
    print("Omitted records",len(bad),sorted(bad))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--all",action="store_true",help="test the full finite range")
    run(10**6 if parser.parse_args().all else 5000)
