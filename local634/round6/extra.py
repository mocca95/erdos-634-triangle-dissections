"""Initial fans for the two exceptional positions of extra.md."""
from pathlib import Path
import sys
lib = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(lib/"round3"))
from turned import ALPHA, BETA, GAMMA, FLAT, geometry, projection, sectors
from positions import Q, AS, full


def masks():
    out = {81:set(),100:set(),'after':set()}
    for (h,d,D),steps in full():
        if h!=171*Q//10 or D not in (81*Q,100*Q):
            continue
        row = {j:n for k,(_,_,(u,v)) in enumerate(reversed(steps),1)
                   for j,n in ((-k,u),(k,v)) if n}
        def add(key):
            out[key].update((j,n) for j,m in row.items()
                            for n in (19,90,100) if m-n in AS)
        add(D//Q)
        if D==100*Q and row.get(-1,0)-19 in AS:
            row[-1]-=19
            add('after')
    return out


def allowed(c,h,mask):
    return c[2]==FLAT or all(s*projection(j+1)>=0 or (j,n) in mask
        for s,j,n,_ in geometry(*c,h))


def main():
    m = masks()
    assert m['after'] and m['after']<=m[81]
    assert (1,19) not in m[81] and (1,90) not in m[81] and (1,100) not in m[81]
    for g in (81,100):
        outside = {(t,h) for t in (ALPHA,BETA,GAMMA) for h in (0,1)
                   if allowed((-1,0,t),h,m[g])}
        assert outside == (set() if g==81 else {(BETA,0)})
        fans = [f for f in sectors(1,-2,5,3,True)
                if all(any(allowed(c,h,m[g]) for h in (0,1)) for c in f)]
        print(g, 'outward corners',outside,'possible fans',len(fans))
        assert len(fans)==(2 if g==81 else 13)
        for f in fans:
            if f[0][2]==ALPHA:
                assert f[1][:2]==(-1,0)
            else:
                assert g==100
                if f[0][2]==BETA:
                    assert f[1][2]==ALPHA
                else:
                    assert f[0][2]==GAMMA
                    assert f[1][:2]==(-1,-1)
                    assert not allowed(f[0],0,m[g])
                    assert list(geometry(*f[0],1))[1][:3]==(-1,-1,19)


if __name__=="__main__":
    main()
