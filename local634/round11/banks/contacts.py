"""One-layer disjointness filter for a terminal, with or without siblings."""
from itertools import combinations
from functools import lru_cache


@lru_cache(maxsize=16384)
def box(p):
    xs,ys = zip(*p)
    return min(xs),max(xs),min(ys),max(ys)


def overlap(a,b):
    # Strict overlap in separating-axis tests. Boundary contacts are allowed.
    x,X,y,Y = box(a)
    u,U,v,V = box(b)
    if x>=U or X<=u or y>=V or Y<=v:
        return False
    for polygon in (a,b):
        for (x,y),(X,Y) in zip(polygon,polygon[1:]+polygon[:1]):
            dx,dy = X-x,Y-y
            if not dx or not dy:
                continue
            p = [dx*t-dy*s for s,t in a]
            q = [dx*t-dy*s for s,t in b]
            if max(p)<=min(q) or max(q)<=min(p):
                return False
    return True


def options(seq,banks,ends,D,layer):
    """Return whether a mixed assignment exists and the uniform choices."""
    polygons = tuple(v.polygon() for row in seq for v in row)+ends
    F = [tuple((19*D*x,19*D*y) for x,y in p) for p in polygons]
    choices = []
    for bank in banks:
        (l,v),s,a,b = bank
        a,b = 19*D*a,19*D*b
        if s<0:
            a,b = b,a
        edge = {}
        for h in (1,-1):
            for i,tip in enumerate(layer(bank,D,h,1)):
                x = b-s*361 if i else a
                base = ((19*D*v,x),(19*D*v,x+s*361))
                if l:
                    base = tuple(p[::-1] for p in base)
                tri = base+(tip,)
                if not any(overlap(tri,p) for p in F):
                    edge[i,h] = tri
        row = []
        for h,g in ((1,1),(-1,-1),(-1,1)):
            if (0,h) in edge and (1,g) in edge:
                u,v = edge[0,h],edge[1,g]
                if not overlap(u,v):
                    row.append((h,g,u,v))
        if not row:
            return False, ()
        choices.append(row)
    choices.sort(key=len)

    def visit(i,used,hand):
        if i==len(choices):
            return True
        for h,g,p,q in choices[i]:
            if hand and (h!=hand or g!=hand):
                continue
            if not any(overlap(t,p) or overlap(t,q) for t in used):
                if visit(i+1,used+(p,q),hand):
                    return True
        return False
    uniform = tuple(h for h in (1,-1) if visit(0,(),h))
    return bool(uniform) or visit(0,(),0), uniform
