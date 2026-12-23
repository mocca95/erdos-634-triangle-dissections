"""Simultaneous sharp projection cutoff and integral endpoint tests."""
from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

lib = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(lib/"round4"))
from projection import basis, generators

M = 2090
K = 20
Q,T = basis(K)
COEF = M*Q//min(map(abs,T[1:K+1]))


def cutoff():
    max_k = M*36//(9*19)
    assert max_k == 440
    S = 1<<28
    scale,t = basis(max_k)
    assert all(18*abs(t[i])>=i*scale for i in range(1,13) if i!=11)
    lines = []
    for k in range(max_k,1,-1):
        a,b = t[k],t[k-1]
        s = 1 if a>0 else -1
        tail = 1 if b>0 else -1
        upper = -((-S*M*scale)//(10*abs(a)))
        lower = S*b//abs(a)
        higher = -((-S*b)//abs(a))
        lines.append(f'{s} {tail} {upper} {lower} {higher}')
    with TemporaryDirectory() as tmp:
        binary = Path(tmp)/"mixedfilter"
        source = Path(__file__).with_name("mixedfilter.c")
        run(["cc","-O3","-std=c99",source,"-o",binary],check=True)
        run([binary],input="\n".join(lines),text=True,check=True)


def mixed():
    b=bytearray(COEF+1)
    b[0]=1
    for i in range(COEF+1):
        if b[i]:
            for g in (171,190,810,900,1000):
                if i+g<=COEF:
                    b[i+g]=1
    return [[i for i in range(r,COEF+1,10) if b[i]] for r in range(10)]


N=mixed()


@lru_cache(None)
def good(k,p,q):
    """Eligible weighted coefficients allowing exact completion."""
    v=M*Q-10*(p*T[k+1]-q*T[k])
    assert v>=0
    if k==1:
        m,r=divmod(v,Q)
        assert not r
        return ((m,None,None),) if m in N[m%10] else ()
    s=1 if T[k]>0 else -1
    a=N[s*p%10]
    return tuple((n,x,p)
                 for n in a[:bisect_right(a,v//abs(T[k]))]
                 for x in [(s*n+9*p)//10-q] if good(k-1,x,p))


def vectors(k=K,p=0,q=0):
    for n,x,y in good(k,p,q):
        if k==1:
            yield (n,)
        else:
            for row in vectors(k-1,x,y):
                yield row+(n,)


A=sorted(i for row in generators(0,COEF//9) for i in row)
AS=set(A)


@lru_cache(None)
def parts(n):
    return tuple((r,n-r) for r in A[:bisect_right(A,n)] if n-r in AS)


@lru_cache(None)
def splits(n):
    """All triples of unsigned lengths with the stated weighted sum."""
    return tuple((u,v,w) for u in A[:bisect_right(A,n//9)]
                 if (n-9*u)%10==0 for v,w in parts((n-9*u)//10))


@lru_cache(None)
def local(k,m,r):
    """Signed splits compatible with one pending tangential residue."""
    unit=Q//10**(k-1)
    sgn=1 if T[k]>0 else -1
    return tuple((v,i,j) for i,j in parts(m)
                 for v in [sgn*(T[k-1]*i+T[k+1]*j)] if v%unit==r)


@lru_cache(None)
def choices(k,n,r1,r2,r3):
    unit=Q//10**(k-1)
    step=abs(T[k])
    rows=[]
    for h,d,D in splits(n):
        rhs=(-r1-d*step)%unit,(-r2-h*step)%unit,(-r3-h*step)%unit
        arr=[local(k,m,r) for m,r in zip((h,d,D),rhs)]
        if all(arr):
            for a,b,c in product(*arr):
                rows.append((a[0]+d*step,b[0]+h*step,c[0]+h*step,
                             h*step,d*step,D*step,a[1:],b[1:],c[1:]))
    return rows


@lru_cache(None)
def valid(k,p,q,X,Y,Z):
    """Retain the full fractional endpoint vector, not just its next digits."""
    unit=Q//10**(k-1)
    out=[]
    for n,p2,q2 in good(k,p,q):
        for x,y,z,hh,dd,DD,a,b,c in choices(k,n,X%unit,Y%unit,Z%unit):
            if k==1:
                assert not (X+x)%Q and not (Y+y)%Q and not (Z+z)%Q
                key=None
            else:
                key=k-1,p2,q2,(X+x)%Q,(Y+y)%Q,(Z+z)%Q
                if not valid(*key):
                    continue
            out.append((hh,dd,DD,key,(a,b,c)))
    return out


def full(h=0,d=0,D=0,key=(K,0,0,0,0,0),steps=()):
    """Yield the scaled triple and the three signed length pairs per index, descending."""
    for hh,dd,DD,b,ss in valid(*key):
        if b is not None:
            yield from full(h+hh,d+dd,D+DD,b,steps+(ss,))
        elif h+hh>=171*Q//10:
            yield ((h+hh,d+dd,D+DD),steps+(ss,))


def main():
    cutoff()
    top=Counter(max(k for k,n in enumerate(v,1) if n) for v in vectors())
    print('weighted vectors',sum(top.values()),'at maximum',top[K])
    assert sum(top.values())==95618
    vals=Counter(V for V,steps in full())
    print('signed vectors',sum(vals.values()),'positions',len(vals))
    assert sum(vals.values())==269432 and len(vals)==4169
    print('fractional positions',sum(bool(h%Q) for h,d,D in vals))
    assert all(9*h+10*d+10*D==M*Q for h,d,D in vals)
    assert all((h,D,d) in vals for h,d,D in vals)


if __name__=="__main__":
    main()
