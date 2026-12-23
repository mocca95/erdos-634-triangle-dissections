"""Possible terms of walks from U or L in the long-bottom rows case."""
from bisect import bisect_right
from projection import basis, generators

def signatures(M=192):
    K = 50*M//19
    z, t = basis(K)
    assert all(25*abs(t[i]) >= z*i for i in range(1,13))
    rows = generators(0, z*M//min(map(abs,t[1:K+1])))
    sides = 19,90,100
    bits = {n:sum(1<<l for l,x in enumerate(sides) if n-x in rows[(n-x)%10])
            for seq in rows for n in seq}
    states = {(0,0):0}
    for k in range(K,0,-1):
        nxt = {}
        s = 1 if t[k]>0 else -1
        for (p,q), mask in states.items():
            W = 10*(p*t[k+1]-q*t[k]) if k>1 else p*z//10
            for seq in ([rows[s*p%10]] if k>2 else rows):
                hi = bisect_right(seq,(M*z-W)//abs(t[k]))
                for n in seq[:hi]:
                    if k>2:
                        r = s*n+9*p
                        assert r%10 == 0
                        key = r//10-q,p
                    else:
                        val,rem = divmod(10*(W+abs(t[k])*n),z)
                        assert rem == 0
                        key = val,0
                    nxt[key] = nxt.get(key,0) | mask | (bits[n]<<(k*3))
        states = nxt
    return {d:{(k,x) for k in range(1,K+1) for i,x in enumerate(sides)
               if mask>>(k*3+i)&1} for (d,q),mask in states.items()}

if __name__ == '__main__':
    data = signatures()
    alone = {(2,19), (3,90)}
    both = alone | {(1,19),(3,19),(3,100)}
    for k in range(1,10):
        for j in range(3):
            D = 2090-171*k-190*j
            assert data[D] == (alone if j==2 else both)
    for k in range(1,10):
        assert data[2090-171*k] == both
    print('k=1,...,9. d=0,19:', sorted(both),'d=38:', sorted(alone))
