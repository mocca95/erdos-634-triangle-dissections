"""Finite exact predecessor checks for LONG_GENERAL. Not used in proof."""
def check(e):
    f=e+1
    L=e+f
    # In units of 1/f. Gamma stands for eta, k for f^2-eta.
    a,b,gamma=e*f,f*f,L
    k=f**3-L
    assert k==e*(a+gamma)
    bound=max(f*(e-1)*L,f*a)+1
    sem=bytearray(bound)
    sem[0]=1
    for step in (a,b,gamma):
        for i in range(step,bound):
            sem[i]|=sem[i-step]
    def insem(d):
        return d>=0 and sem[d]
    for s in range(1,f*(e-1)+1):
        m,r=divmod(s,f)
        d=s*L
        assert not insem(d-k)
        assert d%a
        assert [j for j in range(1+d//a) if insem(d-a*j)]==list(range(m+1))
    for j in range(e):
        assert not insem(j*a-b)
        assert not insem(j*a-gamma)
        assert not insem(j*a-k)
    for x in range(f+1):
        assert not insem(a*x-gamma)
    for p in range(e):
        for g in range(1,f-p+1):
            assert f*g+L*p<2*e*f
            if g+p<=e:
                for m in range(p+1):
                    assert e*g-p < f*(e-m)
                    assert all((L*m+f*n)%e for n in range(0,e*g-p+1,f) if n or m)
if __name__=="__main__":
    for e in range(3,41):
        check(e)
    print("LONG_GENERAL arithmetic checks passed for 3 <= e <= 40")
