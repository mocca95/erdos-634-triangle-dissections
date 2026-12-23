"""Possible nonhorizontal edges on upward paths in the 1881-tile trapezoid.

The keys are nine times normalized depths. A bit 3*k+l records that there
is a sum at that depth with a term of absolute index k and length LENGTHS[l].
All sums are relaxed, ignoring incidence. See short_depth.md for the proof.
"""
from bisect import bisect_right

LENGTHS = 19, 81, 90


def signatures(M=152):
    K = max(6, 28*M//19)
    z = 9**K
    t = [0, z]
    for _ in range(K):
        assert t[-1] % 9 == 0
        t.append(10*t[-1]//9 - t[-2])
    assert all(14*abs(t[i]) >= z*i for i in range(1, 7))

    # The monoid and the single-length memberships at every coefficient.
    nmax = M*z//min(map(abs, t[1:]))
    rows = [[] for _ in range(9)]
    add = {}
    for n in range(nmax+1):
        m = sum(1 << l for l, x in enumerate(LENGTHS) if n-x in add)
        if m or n == 0:
            rows[n % 9].append(n)
            add[n] = m

    # Process indices down to three. Require denominator dividing nine.
    states = {(0, 0): 0}
    peak = 0
    for k in range(K, 2, -1):
        nxt = {}
        s = 1 if t[k] > 0 else -1
        for (p, q), mask in states.items():
            W = 9*(p*t[k+1] - q*t[k])
            arr = rows[-s*p % 9]
            hi = bisect_right(arr, (M*z-W)//abs(t[k]))
            for n in arr[:hi]:
                r = s*n + 10*p
                assert r % 9 == 0
                key = (r//9 - q, p)
                nxt[key] = nxt.get(key, 0) | mask | (add[n] << (k*3))
        states = nxt
        peak = max(peak, len(states))
    print('K peak final', K, peak, len(states))

    # Index two and one choices are independent of prior appearances.
    out = {}
    sm = sorted(add)
    for (p, q), mask in states.items():
        w = 19*p - 90*q
        for n in sm:
            if w + 10*n > 9*M:
                break
            for u in sm:
                a = w + 10*n + 9*u
                if a > 9*M:
                    break
                out[a] = out.get(a, 0) | mask | (add[n] << 6) | (add[u] << 3)
    return {
        a: {(i, n) for i in range(1, K+1) for l, n in enumerate(LENGTHS)
            if mask >> (i*3+l) & 1}
        for a, mask in out.items()
    }


if __name__ == "__main__":
    sig = signatures()
    for step, limit, terms in [(171, 8, {(3, 81), (1, 19)}),
                               (190, 7, {(3, 90), (2, 19)})]:
        for i in range(1, limit+1):
            assert sig[i*step] == terms
        print("9*depth =", step, "* i up through", limit, sorted(terms))
