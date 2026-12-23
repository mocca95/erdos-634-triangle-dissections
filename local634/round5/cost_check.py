from random import Random
from fractions import Fraction as F
rand=Random(272)
for _ in range(1200):
 k=rand.randint(1,8)
 P=10-k
 Q=rand.randint(1,2)
 w=list(rand.choices("HA",k=Q)+rand.choices("JR",k=P))
 rand.shuffle(w)
 shifts=[rand.randint(0,89) for i in w]
 x,y=1539-19*Q,1710+19*k
 points=[(0,0),(0,19*k),(x,19*k),(x,y)]
 alt=F(171*k,5)
 weight=190
 nj=nr=0
 for j,(s,d) in enumerate(zip(w,shifts)):
  D=F(171*(P-nj-nr),10)+19*(len(w)-j-(P-nj-nr))
  alt-=2*d*D/1710
  x+=d*F(9,10);y-=d
  points.append((x,y))
  if s=="R":
   nr+=1;x+=90;y-=81;weight-=1
  if s=="J":
   nj+=1;y+=19
  if s in 'HA':
   alt+=F(nj*19-81*nr,45)
   if s=="A":
    alt-=180*(D-19)/1710
    x+=100;y-=90;weight-=1
   else:x+=19
  points.append((x,y))
 points.extend([(3249,0),(0,0)])
 area=sum((b*c-a*d) for ((a,b),(c,d)) in zip(points,points[1:]))/1710
 assert (area-weight-alt)%2==0
print("OK")
