"""All projection coefficient vectors of value 19 or 38, theta."""
from collections import Counter
from bisect import bisect_right

kmax = 100
scale = 10**(kmax+1)
t = [0,scale]
while len(t) <= kmax+1:
    v,r = divmod(9*t[-1],10)
    assert r == 0
    t.append(v-t[-2])
assert all(25*abs(t[i]) >= i*scale for i in range(1,13))
limit = 38*scale
cap = limit//min(map(abs,t[1:kmax+1]))
allowed = bytearray(cap+1)
allowed[0] = 1
for n in (19,90,100):
    for i in range(n,cap+1):
        allowed[i] |= allowed[i-n]
S = [i for i in range(cap+1) if allowed[i]]

states = Counter({(0,0):1})
for k in range(kmax,1,-1):
    new = Counter()
    sign = 1 if t[k]>0 else -1
    for (p,q),count in states.items():
        h = 10*(p*t[k+1]-q*t[k])
        assert 0 <= h <= limit
        top = (limit-h)//abs(t[k])
        for n in S[:bisect_right(S,top)]:
            v,r = divmod(sign*n+9*p,10)
            if r==0:
                new[v-q,p] += count
    states = new
print(sorted(states.items()))
assert states == Counter({(0,0):1,(-9,-10):1,(-18,-20):1})
assert [n for n in S if n <= 38] == [0,19,38]
