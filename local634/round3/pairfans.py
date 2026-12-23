"""Simultaneous endpoint fans including the actual whole tiles."""
from single import fans,partner
from collections import Counter
from functools import lru_cache

def checks(e):
    f=e+1
    scale=f**3
    lens={'a':e*f,'b':e+f,'c':f*f}
    rays={0:(scale,0),-1:(0,scale)}
    for j in (1,2,3,-2,-3):
        s=1 if j>0 else -1
        rays[j]=tuple(e*a//f-b for a,b in zip(rays[j-s],rays[j-2*s]))
    def add(p,ray,l):
        s,j=ray
        return tuple(a+s*lens[l]*b for a,b in zip(p,rays[j]))
    def tiles(p,path):
        return tuple(tuple(sorted([p,add(p,x.start,x.first),add(p,x.end,x.last)])) for x in path)
    @lru_cache(None)
    def overlap(t,u):
        if t==u:return False
        for a,b,c in ((t[0],t[1],t[2]),(t[1],t[2],t[0]),(t[2],t[0],t[1]),
                      (u[0],u[1],u[2]),(u[1],u[2],u[0]),(u[2],u[0],u[1])):
            form=lambda p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
            side=form(c)
            if all(form(p)*side<=0 for p in (u if a in t and b in t and c in t else t)):return False
        return True
    pairs={}
    for m,r,i,path in fans():
        x=path[i]
        role=partner(path,i,m==2)
        if x.angle==0 and role=='axis':continue
        pos=(0,0) if x.angle==0 else add((0,0),(x.sigma*(-1 if x.hand=='A' else 1),x.j+2-(x.hand=='B')),'b')
        pairs.setdefault((x.name,role=='cross'),[[],[]])[x.angle==2].append((m,r,path,tiles(pos,path)))
    tally=Counter()
    for key,(A,G) in pairs.items():
        for m,r,p,t in A:
            for n,s,v,u in G:
                if all(not overlap(a,b) for a in t for b in u):
                    tally[key,m,r,n,s]+=1
    return tally

if __name__=='__main__':
    tally=checks(9)
    for k in sorted(tally):print(k,tally[k])
