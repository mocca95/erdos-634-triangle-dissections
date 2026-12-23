"""Remaining turns on a row in corner.md. See also seam.py and bottom.py."""
from bottom import checks, projection, GAMMA
from seam import directed_steps
from check import counts

signed = directed_steps()
possible = set()
for angles,pairs in checks(1,-3,2,1):
    if all((j,n) in signed for pair in pairs for s,j,n,_ in pair
           if s*projection(j+1)<0):
        possible.add((angles,pairs[0][0][2],pairs[-1][1][2]))
print('Sector at E:', sorted(possible))
assert possible == {((GAMMA,),19,90),((GAMMA,),90,19)}
for width in (1501,1520):
    allowed = []
    for a,b,c in counts(width):
        if b<=2*((b+c+8)//9)+1:
            allowed.append((a,b,c))
    print(width,allowed)
    assert allowed == ([] if width==1501 else [(8,0,8)])
