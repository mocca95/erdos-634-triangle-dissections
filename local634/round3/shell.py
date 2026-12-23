"""Generate and validate the exchange on a rational triangle in an oblique basis."""
from collections import Counter
from math import gcd, lcm

def add(p,q):
    return p[0]+q[0],p[1]+q[1]

def sub(p,q):
    return p[0]-q[0],p[1]-q[1]

def mul(t,p):
    return t*p[0],t*p[1]

def cross(p,q):
    return p[0]*q[1]-q[0]*p[1]

def chain(terms,poly,weight):
    """Distributional derivative along every canonically oriented supporting line."""
    for p,q in zip(poly,poly[1:]+poly[:1]):
        x,y=sub(q,p)
        d=gcd(x,y)
        assert d
        if x<0 or (x==0 and y<0):
            d=-d
        k=x//d,y//d
        line=k,cross(k,p)
        # p and q retain the original orientation even if the line was reversed.
        terms[line,p]+=weight
        terms[line,q]-=weight

def check(tiles,poly,sides,scale):
    a,b,c=sides
    def norm2(p):
        x,y=p
        return a*a*x*x+c*c*y*y+(a*a+c*c-b*b)*x*y
    expected=sorted((scale*x)**2 for x in sides)
    terms=Counter()
    chain(terms,poly,-1)
    for t in tiles:
        p,q,r=t
        area=cross(sub(q,p),sub(r,p))
        assert abs(area)==scale**2
        assert sorted(norm2(sub(x,y)) for x,y in ((p,q),(q,r),(r,p)))==expected
        chain(terms,t,1 if area>0 else -1)
    assert not any(terms.values())
    assert sum(cross(p,q) for p,q in zip(poly,poly[1:]+poly[:1]))==len(tiles)*scale**2

def grid(p,n,s,d=0):
    for i in range(n):
        for j in range(max(0,d-i-1),n-i):
            x=add(p,(i*s,j*s))
            y,z=add(x,(s,0)),add(x,(0,s))
            if i+j>=d:
                yield x,y,z
            if i+j+2<=n:
                yield y,add(x,(s,s)),z

def band(p,h,w,n,k):
    for i in range(n):
        for j in range(k):
            x=add(p,add(mul(i,h),mul(j,w)))
            y,z=add(x,h),add(x,w)
            yield x,y,z
            yield y,add(x,add(h,w)),z

def exchange(sides,m,i,j,cap=False):
    a,b,c=sides
    assert min(a,b,c,m,i,j)>0 and 2*max(sides)<sum(sides)
    assert (i*c+j*a)%b==m*a%b==m*c%b==0
    s=lcm(a,b,c)
    r=(i*c+j*a)//b
    n=r+m
    p=i*c*s//b,j*a*s//b
    poly=[(0,0)] if cap else [(0,r*s),(r*s,0)]
    poly.extend([(n*s,0),(0,n*s)])
    ordinary=list(grid((0,0),n,s,0 if cap else r))
    alternate=list(grid(p,m,s))
    alternate.extend(band(p,(b*s//a,0),(a*s//b,-(a*s//b)),m*a//b,j))
    alternate.extend(band(p,(0,b*s//c),(-(c*s//b),c*s//b),m*c//b,i))
    if cap:
        alternate.extend(grid((0,0),r,s))
    assert len(ordinary)==len(alternate)==m*m+2*m*r+int(cap)*r*r
    for tiles in (ordinary,alternate):
        check(tiles,poly,sides,s)
    return r,s,poly,ordinary,alternate

if __name__=='__main__':
    for sides,m,i,j in [((90,19,100),19,1,1),((81,19,90),19,1,1),
                         ((90,19,100),19,7,7),((3,4,5),4,1,1),
                         ((5,6,7),6,1,7),((21,40,49),40,4,4)]:
        for cap in (False,True):
            r,s,poly,old,new=exchange(sides,m,i,j,cap)
            print(sides, 'm',m,'layers',i,j,'r',r,'cap',int(cap),
                  'core',m*m,'total',len(new),'both fillings OK')
