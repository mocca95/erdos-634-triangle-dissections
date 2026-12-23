"""Finite audit of the arithmetic in LONG_GENERAL. No geometric assumptions tested."""
from itertools import product


def audit(e):
    f = e + 1
    L = e + f
    counts = dict(projections=0, predecessors=0, forbidden_depths=0, interlocks=0)
    # Depths multiplied by f.  All tests below are exact.
    smallest_large = f * f * f - L
    top = e * f * f
    elements = [False] * (top + 1)
    elements[0] = True
    for i in range(1, top + 1):
        elements[i] = any(i >= n and elements[i - n] for n in (e*f, f*f, L))

    for p, g in product(range(e),range(1,e)):
        if p + g > f:
            continue
        assert L*(f*g+p) < (g+1)*2*e*f
        counts["projections"] += 1
        if p + g <= e:
            for m in range(p+1):
                for n in range(0,e*g-p+1,f):
                    if m+n:
                        assert (L*m + f*n) % e
                        counts["interlocks"] += 1

    for j in range(e):
        assert [(u,t) for u in range(f+1) for t in range(e+1)
                if e*u + f*t == f*j] == [(0,j)]
    for j in range(f+1):
        v = j*e*f - L
        assert v < 0 or not elements[v]
        counts["forbidden_depths"] += 1

    # A number s of final vertical steps is preceded immediately by a slant.
    # D = s*L lies below the bottom e*N_z*f whenever N_y > 0.
    # Restrict predecessors to all such D up to the largest vertical run.
    maxD = (e-1)*f*L
    elements += [False] * max(0, maxD-top)
    for i in range(top+1,maxD+1):
        elements[i] = any(i >= n and elements[i-n] for n in (e*f,f*f,L))
    values = [i for i in range(maxD+1) if elements[i]]
    for s in range(1,(e-1)*f+1):
        D = s*L
        m = s//f
        assert D % (e*f)
        for i in values:
            if i>D:
                break
            if not elements[D-i]:
                continue
            assert i<smallest_large or not elements[i-smallest_large]
            if i % (e*f) == 0:
                assert i//(e*f) <= m
                assert i < f*f or not elements[i-f*f]
            counts["predecessors"] += 1
    return counts


if __name__ == "__main__":
    total = {}
    for e in range(3,25):
        counts = audit(e)
        if e==9:
            print("e=9",counts)
        for name,value in counts.items():
            total[name] = total.get(name,0) + value
    print("e=3..24",total)
