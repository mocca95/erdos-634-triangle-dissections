"""Simultaneous endpoint and strip constraints in the theta triangle."""
from bisect import bisect_right
from functools import lru_cache
from projection import basis, generators, simple


def heights(bound=233):
    # Mark any coefficient decomposition using a strict drop other than
    # 19 at absolute index 1 or 100 at absolute index 3.
    K = 50*bound//19
    scale,t = basis(K)
    assert all(25*abs(t[i]) >= i*scale for i in range(1,13))
    limit = scale*bound
    a = generators(0,limit//min(map(abs,t[1:K+1])))
    states = {(0,0):False}
    for k in range(K,1,-1):
        next_states = {}
        sign = 1 if t[k]>0 else -1
        for (p,q),bad in states.items():
            w = 10*(p*t[k+1]-q*t[k])
            assert 0<=w<=limit
            row = a[sign*p%10]
            end = bisect_right(row,(limit-w)//abs(t[k]))
            for n in row[:end]:
                v,r = divmod(sign*n+9*p,10)
                assert r==0
                other = n!=0 and (k!=3 or n%100!=0 or
                    any(n-g in a[(n-g)%10] for g in (19,90)))
                key = v-q,p
                next_states[key] = bad or other or next_states.get(key,False)
        if k==2:
            tenths = {10*(p*t[3]-q*t[2])//(scale//10) for p,q in states}
        states = next_states
    # Contributions of n2 and n1 to ten times the height.
    for factor in (9,10):
        for g in (19,90,100):
            step = factor*g
            for d in range(step,10*bound+1):
                if d-step in tenths:
                    tenths.add(d)
    integral = {}
    for (p,q),bad in states.items():
        w = 9*p-10*q
        for row in a:
            for n in row:
                if n+w>bound:
                    break
                other = any(n-g in a[(n-g)%10] for g in (90,100))
                integral[n+w] = bad or other or integral.get(n+w,False)
    assert set(integral)==simple(bound)=={d//10 for d in tenths if d%10==0}
    assert not any(integral[19*i] for i in range(1,9))
    return tenths


@lru_cache(None)
def counts(length):
    return [(i,(length-90*i-100*j)//19,j) for i in range(1+length//90)
            for j in range(1+(length-90*i)//100) if (length-90*i-100*j)%19==0]


def strip(k,tenths):
    remaining = 2090-171*k
    result = set()
    for d in range(remaining+1):  # ten times physical d
        if d not in tenths or remaining-d not in tenths:
            continue
        for m in range(18,18+k):
            for left in range(d//10+1):
                if not counts(left) or not counts(90*m-1501-left):
                    continue
                for r in range(k+1):
                    prefix = d-10*left+1071*r
                    if prefix%10:
                        continue
                    x = prefix//10
                    suffix = 3249-x-90*(m-k)
                    if any(c+f>=10 for a,b,c in counts(x)
                           for i,j,f in counts(suffix)):
                        result.add((d,m,left,r))
    assert {d for d,m,left,r in result}=={0,190,380}
    assert {r for d,m,left,r in result}=={0}
    print('height',19*k,'surviving tuples',len(result),'d 0 19 38, r 0')


if __name__=='__main__':
    tenths = heights()
    print('admissible tenths through 233',len(tenths))
    options = sorted(h for h in simple(233) if 2090-9*h in tenths)
    print('possible integral h by sum',options)
    assert options==[0,19,38,57,76,81,90,95,100,114,133,152,171,190]
    assert all(i<=17 for i,j,k in counts(3249) if k>=10)
    assert all(not counts(90*i-1501) for i in range(18))
    assert all(counts(90*i)==[(i,0,0)] for i in range(10))
    for k in range(1,9):
        strip(k,tenths)
