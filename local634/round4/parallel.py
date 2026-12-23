"""Possible heights for the lower tile at a wall parallel to the base."""
from bisect import bisect_right
from projection import basis, generators, simple


def marked(bound):
    kmax=max(12, 50*bound//19)
    scale,t=basis(kmax)
    assert all(25*abs(t[i])>=i*scale for i in range(1,13))
    limit=scale*bound
    a=generators(0,limit//min(map(abs,t[1:kmax+1])))
    # Bit 1 = some representation, bit 2 = one has a 90 term at index 3.
    states={(0,0):1}
    for k in range(kmax,1,-1):
        next_states={}
        u,v=t[k],t[k+1]
        sign=1 if u>0 else -1
        for (p,q),flags in states.items():
            height=10*(p*v-q*u)
            assert 0<=height<=limit
            allowed=a[sign*p%10]
            end=bisect_right(allowed,(limit-height)//abs(u))
            for n in allowed[:end]:
                r=sign*n+9*p
                assert r%10==0
                key=(r//10-q,p)
                has90=k==3 and n-90 in allowed
                next_states[key]=next_states.get(key,0)|flags|(2 if has90 else 0)
        states=next_states
    out=[0]*(bound+1)
    for (p,q),flags in states.items():
        previous=9*p-10*q
        for row in a:
            for n in row:
                if n+previous>bound:
                    break
                out[n+previous]|=flags
    return out


if __name__=='__main__':
    out=marked(200)
    assert {i for i,f in enumerate(out) if f}==simple(200)
    for h in (19,38,81,90,100,109,119,128,171,180,190,200):
        allowed=[]
        if h>=19 and out[h-19]:
            allowed.append(90)
        if h>=90 and out[h-90]:
            allowed.append(19)
        if out[h]&2:
            allowed.append(100)
        print(h,sorted(allowed))
        if h in (81,90,100,180,200):
            assert allowed=={81:[],90:[19],100:[90],180:[19],200:[90]}[h]
    small=simple(233)
    for h in range(0,233,10):
        if h in small:
            choices=sorted(x for x in small if 209-x-9*h//10 in small)
            if choices:
                print("six layers, integral h d D",h,choices)
