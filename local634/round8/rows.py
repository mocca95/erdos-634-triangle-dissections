"""Check the row coordinates, purity, projection signs and history budgets."""
from fractions import Fraction as Q
from itertools import product


def Wtimes(p):
    u,v = p
    return -v,u+Q(10,9)*v


def Jtimes(p):
    u,v = p
    return v+Q(10,9)*u,-u


def diff(a,b):
    return a[0]-b[0], a[1]-b[1]


def sq(p,q):
    u,v = diff(p,q)
    return u*u+v*v+Q(10,9)*u*v


def tile(p,q,r,angles):
    lengths=dict(A=81,B=19,G=90)
    assert (sq(q,r),sq(r,p),sq(p,q))==tuple(lengths[s]**2 for s in angles)


def geometry():
    z=(0,0)
    assert Wtimes(Wtimes((-81,0))) == (81,-90)
    assert Jtimes(Jtimes((-81,0))) == (-19,90)
    assert Jtimes((90,0)) == (100,-90)
    p=(1,0)
    for i in range(1,5):
        p=Jtimes(p)
        if i>=3:
            assert p[0]<0 and p not in [(-1,0),Jtimes(Jtimes((-1,0)))]
    for i in range(8):
        s,t=(-19*i,0),(-19*(i+1),0)
        u,v=(s[0]+81,-90),(t[0]+81,-90)
        tile(s,t,u,"GAB")
        tile(t,u,v,"BAG")
        tile(s,t,(s[0]-19,90),"GAB")
    assert sq(z,Jtimes(Jtimes((19,0))))==19**2


def partitions(size):
    for x in range(size//81+1):
        for y in range((size-81*x)//19+1):
            z,rem=divmod(size-81*x-19*y,90)
            if rem==0:
                yield (x,y,z)


def purity():
    for t in range(1,9):
        assert list(partitions(t*19))==[(0,t,0)]
        assert list(partitions(t*90))==[(0,0,t)]
    for h in range(1,10):
        for t in range(9):
            assert list(partitions(h*81+t*19))==[(h,t,0)]


def budgets():
    # m decreases strictly. Check the worst allowed t for the two endings.
    for m,h,q in product(range(2,9),range(1,10),range(1,9)):
        if h+m-1>9:
            continue
        assert h+1+(m-1)-1<=9
        if q+m-1<=8:
            assert q+1+(m-1)-1<=8
        t=q+m-2
        if t<=8:
            assert t>=q and t>=(q+1)+(m-1)-2
            for ell in range(1,m):
                assert t-q+1>=ell
                assert m-1>=1+ell-2
    for k in range(3,9):
        for n in range(1,k-1):
            for i in range(1,9):
                for j in range(i):
                    if j+k-n>8:
                        assert i-j<=7-n<9-n


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    geometry()
    purity()
    budgets()
    print("Row geometry, length partitions and induction budgets checked.")
