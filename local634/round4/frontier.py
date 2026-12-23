"""One compatible local patch and a trial chain. No claim about its exterior."""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'round3'))
from shell import exchange, chain, cross, sub

sides=90,19,100
r,s,_,ordinary,changed=exchange(sides,19,6,6)
assert r==60 and len(changed)==2641
def pt(x,y):
    return s*x,s*y
def grid(t):
    return tuple((1520*s-19*v,90*(79*s-u-v)+152*s) for u,v in t)
def check(tiles,poly):
    sides2=sorted((s*l)**2 for l in sides)
    net=Counter()
    chain(net,poly,-1)
    for tri in tiles:
        p,q,r=tri
        area=cross(sub(q,p),sub(r,p))
        assert abs(area)==1710*s*s
        lengths=[]
        for a,b in zip(tri,tri[1:]+tri[:1]):
            x,y=sub(a,b)
            lengths.append(x*x+y*y+9*x*y//10)
            assert x*y%10==0
        assert sorted(lengths)==sides2
        for x,y in tri:
            assert x>=0 and y>=0 and 10*x+9*y<=32490*s
        chain(net,tri,1 if area>0 else -1)
    assert not any(net.values())
    assert sum(cross(a,b) for a,b in zip(poly,poly[1:]+poly[:1]))==1710*s*s*len(tiles)


def patch():
    extra=[]
    for j in range(8):
        for i in range(11+j):
            x,y=19+90*i,19*j
            a,b,c,d=pt(x,y),pt(x+90,y),pt(x+90,y+19),pt(x,y+19)
            extra.append((a,c,d))
            if i<10+j:
                extra.append((a,b,c))
    assert len(extra)==224
    for j in range(11):
        y=90*j
        a,b,c,d=pt(0,y),pt(19,y),pt(19,y+90),pt(0,y+90)
        extra.append((a,b,c))
        if j<10:
            extra.append((a,c,d))
    poly=[pt(x,y) for x,y in [(0,0),(919,0),(1639,152),(1520,152),
            (1520,1862),(380,1862),(19,152),(19,990),(0,900)]]
    for version in (ordinary,changed):
        cells=[grid(t) for t in version]+extra
        check(cells,poly)
    print('both patches checked',len(cells),'remainder',6859-len(cells))


def trial():
    # Coordinates multiplied by ten, to include the nonintegral cut vertices.
    points=[(190,0),(32490,0),(17100,17100),(15580,18468),
            (15580,18278),(15200,18620),(15200,1520),(190,1520)]
    assert sum(cross(a,b) for a,b in zip(points,points[1:]+points[:1]))==1710*100*2204
    assert 3230+1710+190+19+1710-1501+19*8==29*190
    assert 19+10*90+70*19+10*100==3249
    print('trial chain signed count',2204,'weight',29*190)


if __name__=='__main__':
    patch()
    trial()
