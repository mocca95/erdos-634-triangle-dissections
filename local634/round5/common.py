"""Possible angles before a vertical cover starting with beta."""
from pathlib import Path
import sys
lib = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(lib/"round3"))
from turned import sectors, geometry, FLAT, BETA, ALPHA

strict = {(1,-1,19),(1,0,19),(-1,-2,19),(-1,-2,90),(-1,-2,100)}
def allowed(c):
    if c[2] == FLAT:
        return True
    return any(all(d <= 0 or (s,j,n) in strict
                   for s,j,n,d in geometry(*c,h))
               for h in (0,1))

for counts in [(3,2),(4,3)]:
    fans = [f for f in sectors(-1,-1,*counts,True)
            if f[0][2] == BETA and all(map(allowed,f))]
    seconds = {(f[1],f[2][:2]) for f in fans}
    assert seconds == {((1,-4,ALPHA),(-1,-2))}
    print(counts,len(fans),'possible fans, second corner and next ray',seconds)
