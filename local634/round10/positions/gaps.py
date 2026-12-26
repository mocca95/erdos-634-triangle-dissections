"""Minimum charge for the number of child labels and unit gaps."""
def reserve(p):
    candidates = []
    for c in range(1,19):
        for u in range(c+2):
            k = c+1-u
            if k == 0:
                if u != 19:
                    continue
                G = 0
            else:
                q,r = divmod(19-u,k)
                if q<2:
                    continue
                G = k*q*(q-1)+2*q*r
            cost = (19*min(120,G) + (p+36)*(c-1) + 2*(min(p,171)+36)
                    + (p-3)*max(0,c-1-2*u))
            candidates.append((cost,c,u,G))
    return min(candidates)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    assert reserve(163)==(2258,5,2,56)
    assert reserve(181)==(2346,5,2,56)
    print('Minimum reserves (cost, child labels, unit gaps, G):',reserve(163),reserve(181))
