"""Finite regressions and two witnesses for the signed-count relaxation."""
from collections import Counter


def partitions(size, a, b, c):
    for x in range(size//a+1):
        for z in range((size-a*x)//c+1):
            y, r = divmod(size-a*x-c*z, b)
            if r == 0:
                yield x,y,z


def check_purity(e,D):
    f,b = e+1, 2*e+1
    a,c = e*D, f*D
    for m in range(1, D+1):
        want = {(0,m,0)}
        if m == D:
            want.add((1,0,1))
        assert set(partitions(m*b,a,b,c)) == want
    for m in range(1, f+1):
        want = {(m,0,0)}
        if m == f:
            want.add((0,0,e))
        assert set(partitions(m*a,a,b,c)) == want


def witness(D):
    # Signed counts indexed by (exponent, length, sign).
    e,f,t,b = 9,10,19,19
    a,c = e*D,f*D
    tile = Counter()
    # U has c at i, a at i+3. V interchanges them.
    U = [45,40,90,0,0]
    V = [50,55,81,0,0]
    assert sum(U)+sum(V) == 361
    for i,(u,v) in enumerate(zip(U,V),-3):
        for reverse,n in enumerate([u,v]):
            ic,ia = (i+3,i) if reverse else (i,i+3)
            ib = i+(2-reverse if D==10 else 1+reverse)
            pairs = 324 + (2*(i+3)+reverse < 9)
            for sign,copies in [(1,n+pairs),(-1,pairs)]:
                tile[ic,c,sign] += copies
                tile[ia,a,-sign] += copies
                tile[ib,b,sign] += copies
    assert sum(tile.values()) == 3*6859
    assert len({i for i,length,sign in tile if tile[i,length,sign]})==8

    # Exterior signs are positive.
    use = Counter()
    K=D*f-b+2
    for i in [-1,0,1]:
        size = t*b*(D if i else b-D)
        parts = [p for p in partitions(size,a,b,c) if p[2]>=D]
        cost = lambda p:D*p[0]+K*(p[2]-p[0])//b
        assert all((z-x)%b==0 for x,y,z in parts)
        assert min(map(cost,parts)) == K
        best=[p for p in parts if cost(p)==K]
        assert best==[(0,size//b-c,b)]
        print('side',i,'maximum c',max(z for x,y,z in parts),'minimizer',best[0])
        use[i,b,1] += size//b-c
        use[i,c,1] += b

    # Two families of primitive blocks. Check signed supplies individually.
    T=0
    for i,num in enumerate([5,5,8,4,4,9],-3):
        assert f*a == e*c
        use[i,a,-1] += f*num
        use[i,c,1] += e*num
        T += (f+e-2)*num
    for i,num in enumerate([5,1,5],-2):
        assert D*b == a+c
        use[i,b,1] += D*num
        use[i,a,-1] += num
        use[i,c,-1] += num
        T += D*num
    assert T==t*(2*b-4-D)+3*K
    assert not use-tile
    rest=tile-use
    assert sum(rest.values()) == 2*9736
    for (i,length,sign),n in rest.items():
        assert rest[i,length,-sign]==n
    print('D',D,'T',T,'whole matches',sum(rest.values())//2)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for e in range(2,41):
        for D in (e,e+1):
            check_purity(e,D)
    print("Both purity thresholds verified for 2 <= e <= 40")
    for D in (10,9):
        witness(D)
