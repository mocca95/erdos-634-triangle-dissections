"""Finite experiment only. Count relaxed coefficient lists before splitting walks."""
from bisect import bisect_right
from collections import Counter
from projection import basis


def count(K):
    scale,t=basis(K)
    limit=2090*scale
    cap=limit//min(map(abs,t[1:K+1]))
    # 10*S + 9*S, where S=<19,90,100>.
    allowed=bytearray(cap+1)
    allowed[0]=1
    for g in (190,900,1000,171,810):
        for i in range(g,cap+1):
            allowed[i]|=allowed[i-g]
    values=[[n for n in range(r,cap+1,10) if allowed[n]] for r in range(10)]
    states=Counter({(0,0):1})
    for k in range(K,1,-1):
        next_states=Counter()
        sign=1 if t[k]>0 else -1
        for (p,q),mult in states.items():
            w=10*(p*t[k+1]-q*t[k])
            row=values[sign*p%10]
            end=bisect_right(row,(limit-w)//abs(t[k]))
            for n in row[:end]:
                v,r=divmod(sign*n+9*p,10)
                assert not r
                next_states[v-q,p]+=mult
        states=next_states
    answer=0
    for (p,q),mult in states.items():
        n=2090-9*p+10*q
        if 0<=n<=cap and allowed[n]:
            answer+=mult
    return answer


if __name__=='__main__':
    for k in (1,2,3,6,12,17,20):
        result=count(k)
        print('cutoff',k,'coefficient vectors',result)
    assert result==95618
    # Example with fractional height, gaps scaled by 100.
    # This is not a dissection.
    d,h,D=361,1710,19000
    assert 10*d+9*h+10*D==209000
    assert d==19*19 and h==90*19 and D==10*19*100
    print('relaxed fractional example: 100d 100h 100D',d,h,D)
