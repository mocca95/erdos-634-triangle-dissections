"""Small exact checks for the two cubes, word growth and the leaf obstruction."""
from fractions import Fraction as Q
from math import comb, gcd, isqrt

from recurrence import ROWS, gates, letter


def check(ok, *info):
    if not ok:
        raise ArithmeticError(info)


def square(x):
    return isqrt(x)**2 == x


def audit(n):
    # Enumerate just the coefficient rows in ../paper.md, section 2.
    check(not any(square(n-x*x) for x in range(isqrt(n)+1)))
    check(not any(n % k == 0 and square(n//k) for k in (3,6)))
    survivors = []
    def test(D, name, x, y):
        if n % D or not square(n//D):
            return
        t = isqrt(n//D)
        if name in ('theta','double') and t*(y-x)<y:
            return
        survivors.append((name,x,y,t))

    for f in range(2, (n+1)//2+1):
        # f^2-e^2 <= n. Every coefficient in these rows dominates it.
        for e in range(f-1,0,-1):
            b=f*f-e*e
            if b>n:
                break
            if gcd(e,f)!=1:
                continue
            q,p=b+f*f,b+2*f*f
            for D,name in ((b,'theta'),(q,'W'),(p,'beta'),(b*q,'bQ'),(q*p,'QP')):
                test(D,name,e,f)
            if f<2*e:
                test(b,'double',e,f)
    for a in range(1,isqrt(n)+1):
        for b in range(a,n//a+1):
            if gcd(a,b)!=1:
                continue
            if square(a*a-a*b+b*b):
                test(a*b,'60',a,b)
            if square(a*a+a*b+b*b):
                for x,y in {(a,b),(b,a)}:
                    for i,D in enumerate((x*y,y*(x+y),y*(x+2*y),
                            (x+2*y)*(2*x+y),3*(x+2*y)*(x+y),(2*x+y)*(x+y))):
                        test(D,'120-'+str(i),x,y)
    print(n, sorted(survivors))
    return survivors


def area_check(e):
    f=e+1
    L=e+f
    # In the coordinates whose vertical unit is L sin(delta)/f.
    spans=[]
    for a in (e,f):
        c=L-a
        for x,y in ((e,f),(f,e)):
            heights=[Q(f*(x*i+y*j),L) for i,j in
                     ((0,0),(L*a,0),((L-1)*a,c),(c,c),(0,L))]
            D=max(heights)
            check(D>=e*e*f and (D>=e*f*f or (x,a)==(e,e)))
            if x==f:
                check(heights[1]>=heights[2]>=heights[3]>=e*f)
                check(heights[1]-heights[2]+heights[3]==f*f)
            spans.append(D)
    # Check the only small-height upper bound and the worst large-height one.
    upper1=L*L-L*(f-Q(1,e))+Q(L*L,e*f-1)
    upper2=L*e+Q(L*L,4*f)
    check(max(upper1,upper2)<2*(e*e+f))
    if e==9:
        print("f=10, spans",spans)
        print("2W lower bound",2*(e*e+f),"upper bounds",upper1,upper2)


def growth():
    # r=p_2, c=3, i=0, j=p_1+p_2 is itself the one-tile split.
    for p,*_ in ROWS:
        split,_=gates(p)
        check((-letter(p[0]+p[1],1),-letter(0,0)) in split[letter(p[1],2)])
    print("minimum initial states at N=6859, per row, decimal digits",
          len(str(3**6859-2**6859)))
    for k in (10,50,100):
        print("N",480*k*k,"refined successful states >=",comb(k,k//2))


if __name__=='__main__':
    for p,q,e,f,t in [(19,19,9,10,19),(38,19,17,21,19)]:
        check(set(audit(p**3))=={(s,e,f,t) for s in ('theta','double')},q)
    growth()
    for e in range(8,10001):
        area_check(e)
    print("Leaf height and width bounds checked for e=8..10000")
    # Local homothetic obstruction in height_minus2.md and a one-line extension.
    from itertools import accumulate
    for f in range(4,201):
        e,L=f-1,2*f-1
        check(f*L<e*e*f and 2*e*(L//2)+f==e*L+1)
        check(e*f+f*f==f*L)
    a,b,c=90,19,100
    left=[b]*19+[a,b]
    right=[a]*3+[c]*2
    step={b:0,a:-1,c:1}
    check(set(accumulate(left)) & set(accumulate(right))=={470})
    for bank in (left,right):
        phases=list(accumulate((step[x] for x in bank),initial=0))
        check(max(phases)==0 and phases[-1]==-1)
    print("Both 470-unit banks have no common internal cuts and phase offset -1.")
