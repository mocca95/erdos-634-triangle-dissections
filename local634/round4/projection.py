"""Exact positive projections with an integral total. See projection.md."""
from bisect import bisect_right


def basis(k):
    # Entry i is sin(i delta)/sin(delta), multiplied by 10**(k+1).
    scale = 10**(k+1)
    t = [0, scale]
    while len(t) <= k+1:
        v, r = divmod(9*t[-1], 10)
        assert not r
        t.append(v-t[-2])
    return scale, t


def generators(start, stop):
    # S = <19,90,100>. The minimal member in every class mod 19
    # uses fewer than 19 copies of 90 and fewer than 19 of 100.
    assert start == 0
    low = [10000]*19
    for i in range(19):
        for j in range(19):
            v = i*90 + j*100
            low[v%19] = min(low[v%19], v)
    return [[n for n in range(r,stop+1,10) if n >= low[n%19]] for r in range(10)]


def integral(bound, show=False):
    kmax = max(12, 50*bound//19)
    scale,t = basis(kmax)
    assert all(25*abs(t[i]) >= i*scale for i in range(1,13))
    limit = scale*bound
    a = generators(0, limit//min(map(abs,t[1:kmax+1])))
    states = {(0,0)}
    peak = 1
    for k in range(kmax,1,-1):
        next_states = set()
        u, v = t[k], t[k+1]
        sign = 1 if u>0 else -1
        for p,q in states:
            height = 10*(p*v-q*u)
            assert 0 <= height <= limit
            allowed = a[sign*p % 10]
            end = bisect_right(allowed,(limit-height)//abs(u))
            for n in allowed[:end]:
                r = sign*n + 9*p
                assert r%10 == 0
                next_states.add((r//10-q,p))
        states = next_states
        peak = max(peak,len(states))
    totals = set()
    for p,q in states:
        previous = 9*p-10*q
        assert 0 <= previous <= bound
        for row in a:
            for n in row:
                if n+previous > bound:
                    break
                totals.add(previous+n)
    if show:
        print("bound",bound,"directions",kmax,"peak",peak,"terminal",len(states))
    return totals


def simple(bound):
    s = {0}
    for i in range(1,bound+1):
        if any(i-g in s for g in (19,81,90,100)):
            s.add(i)
    return s


if __name__ == '__main__':
    s = integral(340,True)
    base = simple(340)
    print("integral totals",len(s))
    print("extra",sorted(s-base))
    print("omitted",sorted(base-s))
    print("331 admitted",331 in s)
    print("last 15 gaps", sorted(set(range(341))-s)[-15:])
