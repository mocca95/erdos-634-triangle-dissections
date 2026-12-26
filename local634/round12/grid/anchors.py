"""End support on the 1,488 connected terminal candidates. Standard library."""
from collections import Counter
import importlib.util
from pathlib import Path
import sys

banks_path = Path(__file__).resolve().parents[2] / 'round11' / 'banks'
sys.path.insert(0,str(banks_path))
spec = importlib.util.spec_from_file_location('upper_fit',banks_path/'check.py')
fit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fit)
cells = fit.cells
add,sub = cells.add,cells.sub


def mul(k,v):
    return k*v[0], k*v[1]


def same(u,v):
    """Two nonzero vectors on the same ray."""
    return u[0]*v[1]==u[1]*v[0] and u[0]*v[0]+u[1]*v[1]>0


def outside(bank,D,h):
    (l,v),s,a,b = bank
    a,b = 19*D*a,19*D*b
    if s<0:
        a,b = b,a
    for i,tip in enumerate(fit.layer(bank,D,h,1)):
        x = b-s*361 if i else a
        base = ((19*D*v,x),(19*D*v,x+s*361))
        if l:
            base = tuple(p[::-1] for p in base)
        yield base+(tip,)


def augmented(ends,banks,D,h):
    ext = [t for bank in banks for t in outside(bank,D,h)]
    cnt = Counter(frozenset(t[1:]) for t in ends)
    extra,shorts = [],[]
    for t in ends:
        if cnt[frozenset(t[1:])]>1:
            continue
        o,p,q = (mul(19*D,v) for v in t)
        if (abs(t[0][0]-t[1][0])==10)==(h==1):
            shorts.append((p,q))
        else:
            f = 361-h*19*D*D
            x,y = sub(q,p)
            assert x*f%361==y*f%361==0
            tip = sub(add(mul(2,p),(x*f//361,y*f//361)),o)
            extra.append((p,q,tip))
    rays = {}
    for p,q in shorts:
        rays.setdefault(p,[]).append(sub(q,p))
        rays.setdefault(q,[]).append(sub(p,q))
    for a,b,o in ext+extra:
        for p in (a,b):
            rays.setdefault(p,[]).append(sub(o,p))

    # From a bank end, q is the first slant. The exterior beta gap
    # would use q and p. Record long rays forced in either direction.
    forced = set()
    anchors = set()
    for i,(a,b,o) in enumerate(ext):
        if i%2:
            a,b = b,a
        p,q = sub(o,b),sub(o,a)
        forced.add((a,q))
        if any(same(q,v) and q!=v for v in rays[a]):
            anchors.add(i)
        if any(same(p,v) and p!=v for v in rays[a]):
            anchors.add(i)
            forced.add((a,p))
    for i,(a,b,o) in enumerate(ext):
        if i%2:
            a,b = b,a
        p = sub(o,b)
        if any(same(p,sub(a,z)) and any(x==z and same(v,p) for x,v in forced)
               for sh in shorts if a in sh for z in sh if z!=a):
            anchors.add(i)
    return ext+extra,anchors


def passes(ends,banks,D,h):
    tris,anchors = augmented(ends,banks,D,h)
    pts = [x for t in tris for x in t]
    for i,bank in enumerate(banks):
        n = (bank[3]-bank[2])//19*D
        for e in (0,1):
            idx = 2*i+e
            a,b,o = tris[idx]
            if e:
                a,b = b,a
            q = sub(o,a)
            for k in range(1,10):
                if n>=2*k-1 and idx in anchors:
                    pts.append(add(a,mul(k,q)))
                elif n>=3*k-2:
                    pts.append(add(add(a,mul(k,q)),mul(k-1,sub(b,a))))
    return fit.fits(D,fit.normalized(fit.hull(pts)))


def main():
    stats = Counter()
    count = 0
    for seq in cells.skeletons(cells.seeds()):
        for _,banks,ends,_ in cells.completions(seq,with_ends=True):
            count += 1
            for D in (9,10):
                _,uniform = fit.options(seq,banks,ends,D,fit.layer)
                stats[D] += any(passes(ends,banks,D,h) for h in uniform)
    assert (count,stats[9],stats[10]) == (1488,422,294)
    print('Candidates and passes at D=9,10',count,stats[9],stats[10])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
