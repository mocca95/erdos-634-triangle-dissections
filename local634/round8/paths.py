"""Exact path witnesses. Coordinates in units of b in the basis (1, exp(i delta))."""
from collections import Counter
from fractions import Fraction as Q

# Class order 0,1,2. Index order -4,...,0. Entries are (hand, lower index, length).
examples = {
    10: ([2,3,2,2,10], [
        [('A',-2,11), ('B',0,90), ('A',-2,2), ('B',-3,32)],
        [('A',-1,30), ('B',-2,5), ('A',-4,18), ('B',-2,20)],
        [('A',-3,10), ('A',0,100), ('B',-1,8), ('A',-3,15), ('B',-4,20)]]),
    9: ([1,4,3,2,9], [
        [('A',-2,10), ('B',0,90), ('A',-2,25), ('B',-3,35)],
        [('A',-1,9), ('B',-2,13), ('A',-4,10), ('B',-2,9)],
        [('A',-3,9), ('B',-1,29), ('A',0,81), ('A',-3,32), ('B',-4,9)]])
}


def add(a,b):
    return a[0]+b[0], a[1]+b[1]


def mul(n,a):
    return n*a[0], n*a[1]


def det(a,b):
    return a[0]*b[1] - a[1]*b[0]


def side(a,b,c):
    return det(a,b)+det(b,c)+det(c,a)


def separate(a,b,c,d):
    for p,q,r,s in [(a,b,c,d),(c,d,a,b)]:
        if side(p,q,r)*side(p,q,s)>0:
            return True
    return any(max(a[i],b[i]) < min(c[i],d[i]) or max(c[i],d[i]) < min(a[i],b[i]) for i in [0,1])


def verify(D):
    b = 19
    J, words = examples[D]
    assert sum(J)==b and min(J)>0
    base = (b*(b-D),0)
    top = (0,b*D)
    origin = (0,0)
    cc = [base,top,origin] if D==10 else [origin,top,base]
    sense = 1 if D==10 else -1
    d = {0:(1,0), 1:(0,-1), -1:(-Q(b-D,D),1)}
    for t in (1,-1):
        for j in (1,2):
            d[(j+1)*t] = add(mul(-Q(b-D,D),d[j*t]),mul(-1,d[(j-1)*t]))
    if D==10:
        d = {-i:v for i,v in d.items()}
    wanted = Counter()
    for j,value in enumerate(J,-4):
        rho = b*(j>=-1)-sum(J[:j+4])
        u,v = 9*value+rho, 10*value-rho
        wanted['A',j],wanted['B',j] = (u,v) if D==10 else (v,u)
    used = Counter()
    paths = []
    lines = Counter()
    ext = {}
    segments = []
    for i,word in enumerate(words):
        p = [cc[i]]
        for k,(hand,j,n) in enumerate(word):
            assert n>0 and (j+2*(hand=='A'))%3==i
            used[hand,j]+=n
            idx = j+1+(hand=='A')
            v = mul(sense*(1 if hand=='B' else -1),d[idx])
            q = add(p[-1],mul(n,v))
            if k==0:
                assert idx in (-1,0,1) and idx%3==i and hand=='A'
                assert side(cc[i-1],cc[i],q)==0
                assert all(sense*side(cc[h-1],cc[h],q)>0 for h in range(3) if h!=i)
                length = b*(D if idx else b-D)
                c,r = divmod(length-n,D)
                assert r==0 and c>=D
                ext[idx]=(c,n,c)
            else:
                assert all(sense*side(cc[h-1],cc[h],q)>0 for h in range(3))
                lines[idx,det(d[idx],p[-1])] += n
            segments.append((p[-1],q))
            p.append(q)
        assert hand=='B'
        paths.append(p)
    assert used==wanted and sum(used.values())==361
    assert paths[0][-1]==paths[1][-1]==paths[2][-1]
    vertices = [p for path in paths for p in path[:-1]] + [paths[0][-1]]
    assert len(set(vertices)) == len(vertices)
    for i,(a,b1) in enumerate(segments):
        for c,d1 in segments[:i]:
            if {a,b1} & {c,d1}:
                assert side(a,b1,c) or side(a,b1,d1)
            else:
                assert separate(a,b1,c,d1)
    shares=[]
    for i in range(3):
        ring = paths[i]+paths[i-1][::-1]
        area = sense*sum(det(p,q) for p,q in zip(ring,ring[1:]+ring[:1]))
        share = sum(v for j,v in enumerate(J,-4) if j%3==i)
        assert area*b == share*abs(det(base,top))
        shares.append(share)
    bad = sorted((idx,v) for (idx,_),v in lines.items() if v%D)
    assert bad == ([(-2,18),(-2,32),(0,2),(0,8)] if D==10 else [(-2,10),(-2,35),(0,25),(0,29)])
    assert all(sum(n for (idx,_),n in lines.items() if idx==j)%D==0 for j in range(-3,3))
    print('D =',D,'shares',shares,'exterior (a,b,c)',ext)
    print('Common endpoint',paths[0][-1], 'failing interior lines (index, count)',bad)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for D in (10,9):
        verify(D)
