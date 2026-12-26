"""Recompute the finite odd class-770 table by a different recurrence."""
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
from fractions import Fraction
from math import gcd,isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'local634'/'round12'))
from decide770 import classify,FIRST,SECOND,records

# Under x = X-770 the equation is y^2=x^3+770^3. Compute only x(nP),
# via x(Q+P)+x(Q-P), which is independent of the chosen signs of y.
K=770**3
t=Fraction(484-770)
x={1:t,2:(t**4-8*K*t)/(4*(t**3+K))}
for n in range(2,23):
    q=x[n]
    x[n+1]=2*((q**3+t**3+2*K)/(q-t)**2-q-t)-x[n-1]
terms={}
for n,s,A,B,kind in records(23):
    z=x[n]/770+1
    assert (z.numerator,z.denominator)==(A,B)
    assert 770*s*s==A*B
    assert s%2==1 and gcd(A,B)==1
    terms[n]=s,A>B
    if n<=11:print(n,s,A>B)
assert (terms[3][0],terms[5][0])==(FIRST,SECOND)
assert isqrt((SECOND-1).bit_length())==11
assert {i for i in terms if i<=11 and terms[i][0]<SECOND and terms[i][1]}=={3}
assert all(terms[i][0]>SECOND for i in (7,9,11))
for i in [1,3,5,7,9,11,13,15]:
    assert classify(i*FIRST)[0]==('undecided' if i<=3 else 'attainable')
assert classify(SECOND)[0]=='undecided'
assert classify(21*terms[13][0])[0]=='attainable'
print('Only index 3 possible below s5')
