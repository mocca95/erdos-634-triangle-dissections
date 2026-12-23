"""Minimum |p| at terminal states of the double-angle transfer."""
from verify import *


def terminal(exe, limit):
    data = StringIO()
    with redirect_stdout(data):
        inputs(10,9,limit)
    rows = check_output([exe],input=data.getvalue(),text=True).splitlines()
    return dict(tuple(map(int,line.split())) for line in rows)


def test(exe):
    scale = 9**19
    t = [0,scale]
    while len(t) <= 18:
        t.append(10*t[-1]//9-t[-2])
    assert all(100*abs(t[i]) > 23*scale for i in range(1,16))
    assert all(t[i]*(-1)**((i-1)//3)>0 for i in range(1,19))
    cost = sum(19*min(abs(t[i]) for i in range(l,l+3)) for l in (4,7,10,13))
    assert 5*cost>173*scale
    bound = 348
    assert 11*173>5*bound
    assert 9*(23*2300)>23*(5*3610)+bound*(100+23)
    pmin = terminal(exe,bound)
    ordinary = monoid((19,81,90),bound)
    assert ordinary <= pmin.keys()
    for d in sorted(pmin.keys()-ordinary):
        print(d,pmin[d])
        assert pmin[d]>2300


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        exe = Path(temp)/"tangent"
        source = Path(__file__).with_name("projection_filter.c")
        run(["cc","-O3","-std=c99","-DTANGENT",source,"-o",exe],check=True)
        test(exe)
