"""Necessary angle and side conditions at a single negative unpaired b edge.
All rays are (+/-1, exponent). Angles use exact multiplicities.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import product


def opposite(r):
    return -r[0], r[1]


@dataclass(frozen=True)
class Sector:
    start: tuple
    end: tuple
    first: str
    last: str
    angle: int
    hand: str
    j: int
    sigma: int

    @property
    def negative(self):
        return self.angle != 1 and (self.sigma < 0) != bool((self.j+(self.hand == 'B')) % 2)

    @property
    def name(self):
        return self.hand + str(self.j)

    @property
    def kind(self):
        return {('A', -3): 'X', ('A', 0): 'X', ('B', -1): 'X',
                ('A', -2): 'Y', ('B', 0): 'Y', ('B', -3): 'Y',
                ('A', -1): 'O', ('B', -2): 'O'}[self.hand,self.j]


def corners():
    for j,h,s in product(range(-3,1), 'AB', [-1,1]):
        sides = [(s,j), (s,j+3), (s,j+2-(h=='B'))]
        lengths = 'cab' if h=='A' else 'acb'
        for i,k in enumerate((0,1,2) if h=='A' else (2,1,0)):
            yield Sector(sides[i],opposite(sides[i-1]),lengths[i],lengths[i-1],k,h,j,s)


sectors = tuple(corners())


def extend(ray, goal, counts, path=()):
    if sum(counts) == 0:
        if ray == goal:
            yield path
        return
    for s in sectors:
        if s.start == ray and counts[s.angle] > 0:
            rest = list(counts)
            rest[s.angle] -= 1
            yield from extend(s.end,goal,rest,path+(s,))


def partner(path,i,full):
    x=path[i]
    if x.angle==1:
        return 'beta'
    k=i-1 if x.first=='b' else i+1
    if not full and not 0<=k<len(path):
        return 'end'
    y=path[k%len(path)]
    if (y.last if x.first=='b' else y.first)!='b':
        return 'axis'
    if (y.hand,y.j,y.sigma)==(x.hand,x.j,-x.sigma):
        return 'paired'
    return 'cross'


def through(path,full):
    return [i for i,x in enumerate(path) if x.negative and partner(path,i,full)!='paired']


def fans():
    for m in (1,2):
        for r in range(3*m//2+1):
            counts=(3*m-2*r,2*m-r,r)
            for x in sectors:
                if not counts[x.angle] or (m==2 and not x.negative):
                    continue
                rest=list(counts)
                rest[x.angle]-=1
                goal=x.start if m==2 else opposite(x.start)
                for path in extend(x.end,goal,rest,(x,)):
                    hits=through(path,m==2)
                    if len(hits)!=1 or (m==2 and hits[0]!=0):
                        continue
                    yield m,r,hits[0],path
    for a,b,n in [((1,0),(1,-1),(1,1,0)),((-1,1),(-1,0),(1,1,0)),
                  ((-1,-1),(1,1),(1,0,0))]:
        for path in extend(a,b,n):
            assert not through(path,False)


def audit():
    totals=Counter()
    turns={}
    for m,r,i,path in fans():
        x=path[i]
        role=partner(path,i,m==2)
        totals['ag'[x.angle==2],role,m,r]+=1
        if x.angle==2:
            assert role!='end'
            if role=='cross':
                assert (m,r)==(2,3)
            else:
                assert (m,r) in ((1,1),(2,2))
        if role=='end' and x.angle==0:
            assert (m,r)==(1,1)
        if role=='cross' and x.angle==0:
            assert (m,r) in ((1,0),(2,1),(2,2))
        if role=='cross':
            classes = [''.join(sorted(y.kind for k,y in enumerate(path)
                        if y.angle==a and partner(path,k,m==2)!='paired'))
                       for a in (0,2)]
            if x.angle==2:
                assert classes==['','OXY']
            elif (m,r)==(2,2):
                assert classes[0]==classes[1] and classes[0] in ('OX','OY','XY')
            else:
                assert classes==['OXY','']
        if (role=='end' and x.angle==0) or (role=='axis' and x.angle==2):
            unpaired=[y for k,y in enumerate(path) if k!=i and partner(path,k,m==2) not in ('beta','paired')]
            assert len(unpaired)==1
            y=unpaired[0]
            assert x.kind==y.kind and x.name!=y.name
            turns.setdefault(x.name,[set(),set()])[x.angle==2].add(y.name)
    for k in sorted(totals):
        print(k,totals[k])
    for name in sorted(turns):
        print(name, *(sorted(z) for z in turns[name]))


if __name__=='__main__':
    audit()
