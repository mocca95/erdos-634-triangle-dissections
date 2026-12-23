"""Finite contacts after a vertical of 19 or 90 preceding a clockwise A'."""
from fractions import Fraction as F
from ha import move, triangle, overlap, ALPHA, BETA, GAMMA, geometry


def crosses(p,q,length):
    assert p[0]>0
    return q[0]<0 and -length<(q[0]*p[1]-p[0]*q[1])/(q[0]-p[0])<0


def main():
    V = F(0),F(0)
    W = move(V,-1,-2,100)
    assert W==(100,-90)
    q = triangle(W,-1,-5,ALPHA,0)[1]
    assert crosses(W,q,19)
    assert (q[0]*W[1]-W[0]*q[1])/(q[0]-W[0])==F(-19000,1071)
    M = triangle(W,-1,-5,ALPHA,1)
    assert overlap(M,triangle(V,-1,-1,BETA,0))
    T = triangle(V,-1,-1,BETA,1)[2]
    assert T==(F('17.1'),F('-96.39'))
    count = 0
    for t in (ALPHA,BETA,GAMMA):
        for h in (0,1):
            n = next(geometry(1,-3,t,h))[2]
            for a in range(n):
                start=move(T,-1,-3,a)
                tile=triangle(start,1,-3,t,h)
                assert any(crosses(T,q,109) for q in tile) or overlap(M,tile)
                count+=1
    assert count==418
    print('Short incoming vertical: all',count,'contacts at T excluded')


if __name__=='__main__':
    main()
