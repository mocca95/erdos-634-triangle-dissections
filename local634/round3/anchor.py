"""Exact partial dissections in the actual 6859-tile triangle. No external files."""
from collections import Counter
from shell import exchange,check,chain

sides=(90,19,100)
a,b,c=sides
def test(i,j,x,y,width,rows,dx=0,dy=0):
    r,s,_,old,new=exchange(sides,19,i,j)
    n=19+r
    # In the oblique basis U=-az,V=cw², x*B+y*az=(x-y,-x).
    def vertex(x,y):
        x,y=x+dx,y+dy
        return ((x-y)*s,-x*s)
    # Bottom-left corner (x,y) of the trapezoid, beta vertex (x+n,y+n).
    u,v=vertex(x+n,y+n)
    def shift(t):
        return tuple((p+u,q+v) for p,q in t)
    def key(t):
        return tuple(sorted(t))
    plain={key(shift(t)) for t in old}
    cells=[]
    for h in range(width):
        for k in range(rows):
            p,q,r1,t=vertex(h,k),vertex(h+1,k),vertex(h+1,k+1),vertex(h,k+1)
            for cell in ((p,q,r1),(p,r1,t)):
                if key(cell) in plain:
                    plain.remove(key(cell))
                else:
                    cells.append(cell)
    assert not plain
    cells.extend(map(shift,new))
    poly=[vertex(0,0),vertex(0,rows),vertex(width,rows),vertex(width,0)]
    check(cells,poly,sides,s)
    # Target vertices on the B,az axes. Verify containment, up to boundary.
    assert dx>=0 and dy>=0 and 19*(width+dx)+81*(rows+dy) <= 19*171
    if (width,rows)==(90,19):
        # The outer apex has coordinate 190*b/a on the second axis.
        X,Y,O=vertex(0,0),vertex(171,0),( -190*b*s//a,0 )
        assert (190*b*s)%a==0
        C=vertex(width,rows)
        small=[vertex(width,0),C,Y]
        large=[vertex(0,rows),O,C]
        from shell import cross,sub
        def count(t):
            p,q,r1=t
            area=cross(sub(q,p),sub(r1,p))
            assert area>0 and area%s**2==0
            return area//s**2
        measures=[len(cells),count(small),count(large)]
        assert measures==[3420,19*9**2,19*10**2]
        terms=Counter()
        for polygon in (poly,small,large):
            chain(terms,polygon,1)
        chain(terms,[X,O,Y],-1)
        assert not any(terms.values())
        print('anchor',i,j,'offset',x,y,'filled, gaps',measures,'total',sum(measures))
    else:
        print('interior',i,j,'offset',x+dx,y+dy,'filled',len(cells),'complement',6859-len(cells))

if __name__=='__main__':
    test(1,1,7,0,90,19)
    test(7,7,1,0,90,19)
    test(1,1,7,1,71,21,1,1)
    # Test the limit of the single-corner gap filter. No claim of completion.
    test(1,1,1,1,31,21,16,4)
    margins=(19*16,90*4,3249-19*47-81*25)
    assert margins==(304,360,331)
    print("minimum normalized gaps",margins)
    # A base word has 90*x + 19*y + 100*z = 3249 and z>=10.
    words=[(x,y,z) for x in range(37) for z in range(10,33)
           for y,q in [divmod(3249-90*x-100*z,19)] if q==0 and y>=0]
    assert max(y for x,y,z in words)==71
    print('base words by counts',len(words),'max b count',max(y for x,y,z in words))
