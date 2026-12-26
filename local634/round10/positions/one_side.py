"""One-sided charge for the remaining double-angle depth 20 case."""


def partitions(n, start=1):
    if n==0:
        yield ()
    for i in range(start,n+1):
        for other in partitions(n-i,i):
            yield (i,)+other


def check():
    budget=6859-4505
    seen=0
    best=10**9
    for gaps in partitions(19):
        k=len(gaps)
        if k<2:
            continue
        u=gaps.count(1)
        G=sum(x*(x-1) for x in gaps)
        base=199*k
        two=base+19*min(120,G)+160*max(0,k-2-2*u)
        if two>budget:
            continue
        seen+=1
        assert 0<G<120
        for A in range((budget-base)//G+1):
            bound=base+G*max(A,19)
            for x in gaps[u+2:]:
                bound+=max(0,141-2*x*(A//2))
            best=min(best,bound)
    print('Double angle, remaining gap partitions, least second bound:',seen,best)
    assert seen==10 and best>budget


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check()
