"""Strict displacement lists and fractional determinant for reflected.md."""
from fractions import Fraction as F
from positions import Q,full


def main():
    seen=set()
    keys={(171*i*Q//10,361*i*Q//100+19*r*Q):(i,r)
          for i in range(2,10) for r in (0,1)}
    for (h,d,D),steps in full():
        if (h,d) not in keys:
            continue
        i,r=keys[h,d]
        seen.add((i,r))
        assert D==19*(11-i-r)*Q
        assert all(not sum(row[2]) for row in steps[:-3])
        a,b=steps[-1][2]
        c,e=steps[-3][2]
        assert a%19==b%19==c%100==e%100==0
        assert a//19+c//100==1-r
        assert b//19+e//100==10-i
        # The strict total for positive index three is at most 800,
        # so a multiple of 100 here can only use 100s.
        assert not sum(steps[-2][2])
        if r==0:
            assert steps[-3][1]==(19*i,0)
            assert all(not sum(row[1]) for row in steps[:-3]+steps[-2:])
    assert seen==set(keys.values())
    for i in range(2,10):
        d,h=F(361*i,100),F(171*i,10)
        C=[(0,0),(d,h),(d+1501,h),(d+1501,h+1710),
           (d+1520,h+1710),(F('1556.1'),1881),(3249,0)]
        det=sum(u*y-v*x for (u,v),(x,y) in zip(C,C[1:]))
        assert (det/38+F(i,10))%1==0
    print('16 signed cut tests and 8 fractional areas checked.')


if __name__=='__main__':
    main()
