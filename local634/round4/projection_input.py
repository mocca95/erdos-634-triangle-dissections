"""Generate conservative fixed-point upper bounds for the integer projection DP."""
import sys
SCALE=1<<28

def inputs(u,v,M):
    assert (u,v) in ((10,9),(9,10))
    K=max(12, M*(36 if u<v else 28)//19)
    scale=v**(K+1)
    t=[0,scale]
    while len(t)<=K:
        val,rem=divmod(t[-1]*u,v)
        assert not rem
        t.append(val-t[-2])
    if u<v:
        assert all(18*abs(t[i])>=i*scale for i in range(1,13) if i!=11)
    else:
        assert all(14*abs(t[i])>=i*scale for i in range(1,7))
    print(u,v,K,M)
    for k in range(K,1,-1):
        a,b=t[k],t[k-1]
        s=1 if a>0 else -1
        tail=1 if b>0 else -1
        upper=-((-SCALE*M*scale)//(v*abs(a)))
        lower=SCALE*b//abs(a)
        higher=-((-SCALE*b)//abs(a))
        print(s,tail,upper,lower,higher)

if __name__=='__main__':
    u,v,M=map(int,sys.argv[1:])
    inputs(u,v,M)
