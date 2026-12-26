"""Recheck the arrays using a signed sum of collinear boundary intervals.

The certificate emits the polygons and their grid generators. This code
does not call its piece(), partition(), convex() or norm() functions.
"""
from collections import Counter
import importlib.util
from math import gcd, isqrt
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")

def minus(p,q):
    return p[0]-q[0],p[1]-q[1]

def det(p,q):
    return p[0]*q[1]-q[0]*p[1]

def size(p):
    x,y=p
    return ((2*x+y)**2+3*y*y)//4

def along(d,v):
    if det(v,d):
        return False
    i=0 if v[0] else 1
    return not d[i]%v[i]

def oriented(poly):
    seq=[p for p,q in zip(poly,poly[1:]+poly[:1]) if p!=q]
    assert 3<=len(seq)<=4
    turns=[det(minus(seq[i-1],seq[i-2]),minus(seq[i],seq[i-1])) for i in range(len(seq))]
    if all(t<0 for t in turns):
        return seq[::-1]
    assert min(turns)>0
    return seq

def boundary(poly):
    events=Counter()
    seq=oriented(poly)
    for p,q in zip(seq,seq[1:]+seq[:1]):
        d=minus(q,p)
        g=gcd(*d)
        if p>q:
            g=-g
        v=d[0]//g,d[1]//g
        # The canonical line is given by v and det(v,p).
        # Each endpoint is an event where signed multiplicity changes.
        events[(v,p)]+=1
        events[(v,q)]-=1
    return events

def verify_region(u,v,poly,a,b,c,mag=1):
    lengths=sorted((mag*i)**2 for i in (a,b,c))
    diag=[p for p in (minus(u,v),minus(u,(-v[0],-v[1]))) if sorted(map(size,[u,v,p]))==lengths]
    assert len(diag)==1
    assert abs(det(u,v))==mag**2*a*b
    seq=oriented(poly)
    for p,q in zip(seq,seq[1:]+seq[:1]):
        assert any(along(minus(p,q),w) for w in [u,v,*diag])
    area=sum(det(minus(seq[i-1],seq[0]),minus(seq[i],seq[0])) for i in range(2,len(seq)))
    count,rem=divmod(area,abs(det(u,v)))
    assert not rem and count>0
    return count

def check_certificate():
    path=Path(__file__).resolve().parents[3]/'local634'/'round12'/'iso'/'check.py'
    spec=importlib.util.spec_from_file_location('certificate',path)
    cert=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cert)
    a,b,c=cert.a,cert.b,cert.c
    assert c*c==a*a+a*b+b*b
    assert b*(a+2*b)==770*112233488256123**2
    for h,steps in cert.programs.items():
        cert.h,cert.steps=h,steps
        cert.H=H=(h*a*b*c,0)
        cert.U=U=(0,h*b*(a+b)*c)
        Z=(0,-h*b*b*c)
        assert tuple(size(minus(p,q)) for p,q in [(Z,H),(H,U),(Z,U)])==tuple((h*c*b*i)**2 for i in (c,c,a+2*b))
        regions=[]
        cert.piece=lambda u,v,p:regions.append((u,v,p))
        cert.cap(cert.staircase())
        n=cert.n
        k=cert.k
        assert tuple(map(sum,zip(*steps)))==(n*b-a,h*c-k*b-n*(a+b),n*c-h*a)
        assert all(t<0 and r>0 and s>0 and (s*c+t*a)*(h-6)>0 for r,s,t in steps)
        for family in (['F1','I120'] if h==7 else ['I120']):
            if family=='I120' and h==7:
                regions.append(((a*c,0),(0,b*c),[Z,H,(0,0)]))
            board=[(0,0) if family=='F1' else Z,H,U]
            ev=boundary(board)
            total=0
            for u,v,p in regions:
                total+=verify_region(u,v,p,a,b,c,c)
                ev.subtract(boundary(p))
            assert not any(ev.values())
            assert total==h*h*b*(a+(1 if family=='F1' else 2)*b)
            print(family,h,len(regions),total,'signed boundary OK')
            # Perturb one polygon by a whole grid step, preserving areas and lengths.
            u,v,p=regions[0]
            moved=[minus(x,u) for x in p]
            assert verify_region(u,v,moved,a,b,c,c)==verify_region(u,v,p,a,b,c,c)
            ev.update(boundary(p))
            ev.subtract(boundary(moved))
            assert any(ev.values())

def extension(a,b,c,h):
    assert h*b>=a
    t=a*b
    w=h*b*(a+2*b)
    w0=a*a+b*b
    U=(0,(h+1)*b*(a+b))
    H=((h+1)*t,0)
    Z=(0,-(h+1)*b*b)
    ev=boundary([Z,H,U])
    ev.subtract(boundary([(t,-h*b*b),H,(t,h*b*(a+b))]))
    def rev(u,v):
        return v,u-h*b*b
    C=rev(0,0)
    D=rev(0,t)
    E=rev(w,t)
    A=rev(w+t,0)
    B=rev(w0,t)
    J=rev(w0+t,0)
    K=rev(b*b,t)
    total=0
    for p,q,r,scale in [(Z,C,D,b),(U,A,E,b),(C,D,K,b),(C,K,J,c),(J,B,K,a)]:
        assert sorted(size(minus(x,y)) for x,y in [(p,q),(p,r),(q,r)])==sorted((i*scale)**2 for i in (a,b,c))
        ev.subtract(boundary([p,q,r]))
        total+=scale**2
    x=w0
    for v,n in [(a,h*b-a),(b,(2*h-1)*b)]:
        if n:
            strip=[rev(x,t),rev(x+t,0),rev(x+t+n*v,0),rev(x+n*v,t)]
            total+=verify_region((0,v),(t//v,-t//v),strip,a,b,c)
            ev.subtract(boundary(strip))
            x+=n*v
    assert x==w and not any(ev.values())
    assert total==(2*h+1)*b*(a+2*b)

if __name__=='__main__':
    check_certificate()
    samples=0
    for a in range(1,151):
        for b in range(1,151):
            s=a*a+a*b+b*b
            c=isqrt(s)
            if c*c!=s:continue
            for h in range((a+b-1)//b,(a+b-1)//b+5):
                extension(a,b,c,h)
                samples+=1
    for h in (5,6,7,100):
        extension(3304565253164512,1525901731742115,4276794295943443,h)
        samples+=1
    print(samples,'extension checks OK')
