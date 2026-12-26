"""Width budgets for nested attachments. All comparisons are rational."""
from fractions import Fraction as Q
from functools import lru_cache


def costs(D):
    L = 19-D
    sine = {0: Q(0), 1: Q(1)}
    for j in range(2, 182):
        sine[j] = -Q(L,D)*sine[j-1]-sine[j-2]
    for j in range(1,182):
        sine[-j] = -sine[j]

    @lru_cache(None)
    def cost(k):
        # Rotate until axis b is parallel to target side a.
        return Q(81,361*L)*min(
            sum((D if i else L)*min(abs(sine[a-i+3*(j-b)]) for j in range(k+1))
                for i in (-1,0,1))
            for a in (-1,0,1) for b in range(k+1))

    @lru_cache(None)
    def total(n,budget):
        if n==1:
            return cost(budget)
        return min(cost(k)+total(n-1,budget-k) for k in range(1,budget-n+2))

    # cos(beta) = Re((-exp(i delta))^3)
    t = Q(L,2*D)
    cosine = 3*t-4*t**3
    chord_sq = Q(172*D,3610)**2*(1+cosine)/2
    def allowed(x):
        return x<1 and (1-x)**2>=chord_sq
    bounds = []
    for n in range(2,6):
        k = next(k for k in range(n,60) if allowed(total(n,k)))
        assert all(not allowed(total(n,i)) for i in range(n,k))
        bounds.append(k)
    print("D, minimum total indices for 2 to 5 nested midpoint links",D,bounds)
    return bounds


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert costs(9)==[7,17,27,37]
    assert costs(10)==[10,22,35,47]
