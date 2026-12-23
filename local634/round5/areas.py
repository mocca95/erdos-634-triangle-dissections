"""Signed area and boundary weights at the two fractional gaps. See fractions.md."""
from fractions import Fraction as F
from check import counts


def area(points):
    return sum(a*d-b*c for (a,b),(c,d) in
               zip(points,points[1:]+points[:1]))/F(1710)


def cuts(d,r,x,y,s):
    b = 1501+d
    m = {F('17.1'):2,F('36.1'):1}[d]
    foot = b-r+F('963.9')
    X,Y = (0,0),(3249,0)
    B,U = (b,171),(b,1881)
    right = [U]
    for shift in (x,y)[:m]:
        u,v = right[-1]
        u,v = u+F(9*shift,10),v-shift
        right.extend([(u,v),(u+19,v)])
    u,v = right[-1]
    assert u+F(9*v,10)==3249
    weight = -900+r-1710+19*m-x-y-v+foot-3249
    assert weight == -5220
    a = area([(foot,0),(b-r,171),B]+right+[Y])
    assert a == F(-9247 if m==2 else -9038,5)-F(r,5)+F(m*x+y,45)
    if m == 2:
        chain = [X,Y]+right[::-1]+[B,(d,171),(d,171-s),(0,190-s)]
        assert area(chain)==F(11248,5)-F(2*x+y,45)-F(s,50)
        assert 3249+v+x+y-38+1710-1501+s+19+190-s==5510
    return a


def main():
    for m,d in ((1,F('36.1')),(2,F('17.1'))):
        for r in (0,90,100,190):
            for x in range(90):
                for y in range(90 if m==2 else 1):
                    a = cuts(d,r,x,y,(x+y)%100)
                    assert (a%2==0)==((m*x+y)%90==(63 if m==2 else 72))
    assert all(cuts(F('17.1'),r,0,81,90)%2 for r in range(-19,1502,10))
    S = {v for v in range(901) if list(counts(v))}
    assert 10 not in S and 110 not in S
    shifts = [s for s in range(0,100,10) if 190-s in S and
              any(s+100*j in S for j in range(2) if s+100*j<=171)]
    assert shifts==[0,90]
    assert [(s,y) for s in shifts for y in range(90)
            if (10*y+9*s-720)%900==0]==[(0,72),(90,81)]
    assert all(90*j-72 not in S for j in range(1,9))
    assert not any(a>=8 and c>=10 for a,b,c in counts(1801))
    print("Both fractional cuts checked. Second offsets at d=17.1:",72,81)


if __name__ == '__main__':
    main()
