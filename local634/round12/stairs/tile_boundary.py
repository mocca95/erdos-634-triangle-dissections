from math import gcd
from collections import Counter
import sys

import check
from independent import V

finder={}
for v in range(1,32):
 for u in range(4*v+1, 200):
  if gcd(u,v)>1:continue
  a,b,c,g=check.data(u,v)
  if b<=2*a:continue
  for f in (True,False):
   if u>check.bound(v,g,1+2*f):continue
   j=1+g*((u-4*v+v*g-1)//(v*g))
   D=(v+(u+v)*j+g*a-1)//(g*a)
   rec=(4*(a+b)*(b+f*(a+b)),u,v)
   finder[f,D]=min(finder.get((f,D),rec),rec)
print(finder)
orig=check.expand
def push(p):
    p=[V(*x) for x in p]
    assert (p[1]-p[0])@(p[2]-p[0])>0
    for i in range(len(p)):
        delta=p[i]-p[i-1]; d=gcd(*delta)
        if delta<V(0,0): d=-d
        tangent=V(delta[0]//d,delta[1]//d)
        residual[(tangent,p[i])]+=1
        residual[(tangent,p[i-1])]-=1
def hooked(*args):
    for tri in orig(*args):
        push(tri)
        yield tri
check.expand=hooked
def run(u,v,h,f):
    global residual
    residual=Counter()
    a,b,c,g=check.data(u,v)
    check.geometry(u,v,h,f,True)
    rim=[(-h*a*(a+b)*f*c,0),(h*a*b*c,0),(0,h*b*(a+b)*c)]
    for i in range(3):
        q,p=V(*rim[i]),V(*rim[i-1])
        delta=q-p; d=gcd(*delta)
        if delta<V(0,0): d=-d
        tangent=V(delta[0]//d,delta[1]//d)
        residual[(tangent,q)]-=1
        residual[(tangent,p)]+=1
    assert not +residual and not -residual
    print('signed boundaries OK')
run(10,1,3,False)
for (f,D),(_,u,v) in finder.items():
    run(u,v,2,f)
