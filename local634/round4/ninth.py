"""When h=171 the two small side gaps add to 55.1."""
from collections import Counter
from bisect import bisect_right
from projection import basis, generators


def coefficients():
    kmax=145   # floor(50*55.1/19)
    scale,t=basis(kmax)
    assert 50*551//190==kmax
    limit=551*scale//10
    a=generators(0,limit//min(map(abs,t[1:kmax+1])))
    states=Counter({(0,0):1})
    for k in range(kmax,2,-1):
        next_states=Counter()
        sign=1 if t[k]>0 else -1
        for (p,q),count in states.items():
            w=10*(p*t[k+1]-q*t[k])
            row=a[sign*p%10]
            end=bisect_right(row,(limit-w)//abs(t[k]))
            for n in row[:end]:
                v,r=divmod(sign*n+9*p,10)
                assert not r
                next_states[v-q,p]+=count
        states=next_states
    S=[j for row in a for j in row if j<=62]
    count=0
    for (p,q),c in states.items():
        w=10*(p*t[3]-q*t[2])
        for n in S:
            for m in S:
                if w+n*t[1]+m*t[2]==limit:
                    count+=c
    example=[(19*(2-i),19*(1-j),100*i+90*j)
             for i in range(3) for j in range(2)]
    assert count==len(set(example))==6
    for row in example:
        assert sum(abs(t[k])*n for k,n in enumerate(row,1))==limit
    return example


def partitions(n):
    for i in range(1+n//19):
        for j in range(1+(n-19*i)//90):
            r,k=divmod(n-19*i-90*j,100)
            if not k:
                yield i,j,r


def gaps(seq):
    # All lengths in thousandths. Each step is assigned to one walk.
    choices=((0,900),(1000,-190),(-900,1071))
    states={(0,0,0)}
    for k,n in enumerate(seq):
        result=set()
        for parts in partitions(n):
            z=states.copy()
            for count,length in zip(parts,(19,90,100)):
                drop=(1000,900,190)[k]*length
                for _ in range(count):
                    z={(d+drop*b,(x+t*length*b)%1000,(y+t*length*(1-b))%1000)
                       for d,x,y in z for t in choices[k] for b in (0,1)}
            result.update(z)
        states=result
    return sorted({d for d,x,y in states if x==y==0})


if __name__=='__main__':
    for seq in coefficients():
        values=gaps(seq)
        assert values==[0,17100,19000,36100,38000,55100]
        print(seq,'1000d',*values)
