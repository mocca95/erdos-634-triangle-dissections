"""Recheck the rank-two sieve from Paliy, INFINITE.md, section 1.
See angles.md for the source, derivation and use of the list.
"""
from math import gcd
from fractions import Fraction as Q
def span(a,b,c):
 d=a+b+c
 p=[]
 for i in range(-2,2*d//a-1):
  for j in range(-2,2*d//b-1):
   k,r=divmod(-i*a-j*b,c)
   if not r and k>=-2 and (i or j):p.append((i,j,k))
 return p if p and all(min(x*v-y*u for u,v,w in p)<0<max(x*v-y*u for u,v,w in p) for x,y,z in p) else []
ok=[]
for a in range(1,12):
 for b in range(a,(33-a)//2+1):
  for c in range(b,34-a-b):
   if gcd(a,b,c)==1 and (p:=span(a,b,c)):
    ok.append((a+b+c,a,b,c))
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    assert len(ok)==48 and max(ok)[0]==33
    assert min(Q(a,d) for d,a,b,c in ok)==Q(1,21)
    print("Primitive rank two list",len(ok),"minimum",min(Q(a,d) for d,a,b,c in ok))
    print("d, A, B, C",sorted(ok))
