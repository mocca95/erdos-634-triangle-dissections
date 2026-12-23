"""Finite contacts near the beginning of a horizontal, tilted pair."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"round3"))
from turned import geometry, projection, ALPHA, BETA, GAMMA


def move(p,s,j,n):
    return p[0]+s*n*projection(-j), p[1]+s*n*projection(j+1)


def triangle(p,s,j,t,h):
    return p, *(move(p,u,k,m) for u,k,m,_ in geometry(s,j,t,h))


def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def overlap(P,Q):
    # For convex triangles, a separating line if present can be taken
    # along one of the six sides. Both triples are counterclockwise.
    for X,Y in ((P,Q),(Q,P)):
        assert cross(*X)>0
        for a,b in zip(X,X[1:]+X[:1]):
            if all(cross(a,b,q)<=0 for q in Y):
                return False
    return True


def crosses(p,q):
    # All queried segments start at a positive first coordinate.
    assert p[0]>0
    return q[0]<0 and -1710<(q[0]*p[1]-p[0]*q[1])/(q[0]-p[0])<0


def main():
    V = F(19),F(0)
    W = move(V,-1,-2,100)
    assert W==(119,-90)
    H = ((0,0),(0,-90),V)
    assert overlap(H,triangle(W,-1,-5,ALPHA,0))
    M = triangle(W,-1,-5,ALPHA,1)
    G = M[2]
    assert G==(29,-109)
    assert overlap(M,triangle(V,-1,-1,BETA,0))
    T = triangle(V,-1,-1,BETA,1)[2]
    assert T==(F('36.1'),F('-96.39'))
    count = 0
    for t in (ALPHA,BETA,GAMMA):
        for h in (0,1):
            n = next(geometry(1,-3,t,h))[2]
            # a=0 is a true corner. The rest are flat sectors.
            for a in range(n):
                start=move(T,-1,-3,a)
                tile=triangle(start,1,-3,t,h)
                assert any(crosses(T,q) for q in tile) or overlap(M,tile)
                count+=1
    assert count==418
    print('H,A pair: all',count,'contacts at T excluded')


if __name__=='__main__':
    main()
