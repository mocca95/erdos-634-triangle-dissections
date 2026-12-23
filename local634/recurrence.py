"""Finite-direction recurrences for triangle counts. No external dependencies.

Python 3.10+. Polynomials have ascending coefficients. Positive letters
are fresh and negative letters are spent. See recurrence.md.
"""
from argparse import ArgumentParser
from itertools import permutations, product
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter

ROWS = [
    ((5,7,17), (2,1,-1), ((0,1,0),(1,0,-1),(1,0,0)), (Q(0),Q(1))),
    ((3,7,6), (2,0,-1), ((1,0,0),(-1,0,1),(0,1,0)), (Q(1),Q(2))),
    ((7,9,8), (1,1,-2), ((1,0,-1),(1,2,0),(1,1,1)), (Q(-1,2),Q(1))),
    ((7,8,30), (2,2,-1), ((1,0,-1),(-1,2,0),(1,-1,1)), (Q(1,2),Q(1))),
]
ZERO = (0,0,0,0,0)


def verify_angles(p, relation):
    K=sum(p)
    check=sum(x*y for x,y in zip(p,relation))
    if check: raise ValueError("relation fails")
    solutions=[]
    for i in range(2*K//p[0]+1):
        for j in range((2*K-p[0]*i)//p[1]+1):
            k,r=divmod(2*K-p[0]*i-p[1]*j,p[2])
            if r: continue
            u,v,w=i-2,j-2,k-2
            a,b,c=relation
            if (u*b,u*c,v*c)!=(v*a,w*a,w*b):
                raise ValueError(("extra angle solution", p,i,j,k))
            solutions.append((i,j,k))
    return solutions


def trim(poly):
    n=len(poly)
    while n and not poly[n-1]: n-=1
    return tuple(poly[:n])


def remainder(left, right):
    left=list(left)
    while len(left)>=len(right):
        d=Q(left[-1],right[-1])
        for i,x in enumerate(reversed(right),1):
            left[-i]-=x*d
        while left and not left[-1]: left.pop()
    return tuple(left)


@lru_cache(maxsize=50000)
def has_root_in(H, interval):
    """For sums of squares of quadratics. Test strict bounds even at repeated roots."""
    f=trim(H)
    if not f: return True
    h=tuple(i*f[i] for i in range(1,len(f)))
    while h:
        f,h=h,remainder(f,h)
    lo,hi=interval
    if len(f)==1: return False
    if len(f)==4:
        return lo < -Q(f[-2],3*f[-1]) < hi
    if len(f)==2:
        return lo < -Q(f[0],f[1]) < hi
    c,b,a=f
    # Compare both roots h +- sqrt(s) to each open endpoint.
    h=-Q(b,2*a)
    s=h*h-Q(c,a)
    if s<0: return False
    def greater(x): return x<0 or s>x*x
    def smaller(x): return x>0 and s<x*x
    return ((greater(lo-h) and smaller(hi-h)) or
            (greater(h-hi) and smaller(h-lo)))


def letter(i,a):
    return 3*i+a+1


def direction(z):
    return (abs(z)-1)//3


def kind(z):
    return (abs(z)-1)%3


def weight(word, sides):
    return tuple(sum(sides[kind(z)][t] for z in word) for t in range(3))


@lru_cache(maxsize=50000)
def error(w1,w2,sides):
    x,y,z=(a-b for a,b in zip(weight(w1,sides),weight(w2,sides)))
    return (x*x,2*x*y,y*y+2*x*z,2*y*z,z*z)


def gates(p):
    split,merge={},{}
    for a,b,c in permutations(range(3)):
        for i in range(sum(p)-p[a]-p[b]):
            h=i+p[b]
            j=h+p[a]
            u,v,w=letter(i,a),letter(j,b),letter(h,c)
            split.setdefault(w,[]).append((-v,-u))
            merge.setdefault((u,v),[]).append((-w,))
    return split,merge


def transitions(w,H,row,ops,budget,remain,fcounts):
    split,merge=ops
    _,_,sides,_=row
    for i,u in enumerate(w):
        if u>0:
            if budget>=2:
                for out in split.get(u,()):
                    yield w[:i]+out+w[i+1:], H, 2
            for out in merge.get(w[i:i+2],()):
                yield w[:i]+out+w[i+2:], H, 1
        else:
            d=direction(u)
            letters=tuple(letter(d,a) for a in range(3))
            for j in range(i+1,len(w)+1):
                if w[j-1]>0 or direction(w[j-1])!=d: break
                for k in range(1,min(budget,remain-fcounts[d])+1):
                    for out in product(letters,repeat=k):
                        delta=error(w[i:j],out,sides)
                        yield w[:i]+out+w[j:],tuple(x+y for x,y in zip(H,delta)),k


def reads(r,w):
    if any(u>0 for u in w) or len(w)<2: return False
    j=direction(w[0])
    if not j>r: return False
    i=1
    while i<len(w) and direction(w[i])==j: i+=1
    return i<len(w) and all(direction(u)==0 for u in w[i:])


def run(row,N):
    """Generate the support through N. Only prune by rigorous lower bounds.

    All fresh symbols at the same direction require distinct future tile
    steps, since every merge uses two distinct direction codes. A direction
    that is neither 0 nor the final peak must be consumed completely.
    """
    p,_,_,interval=row
    ops=gates(p)
    limit=3*N
    outputs=[set() for _ in range(N+1)]
    sizes=[0]*(limit+1)
    # All three outer corner weights are nonzero sums of tile weights.
    attainable={0}
    K=sum(p)
    for i in range(K):
        if i in attainable:
            attainable.update(i+a for a in p if i+a<K)
    for r in range(1,sum(p)-1):
        possible_j={j for j in range(r+1,K) if K-j in attainable and j-r in attainable}
        if r not in attainable or not possible_j: continue
        letters=tuple(letter(r,a) for a in range(3))
        if not any(z in ops[0] for z in letters): continue
        layers=[set() for _ in range(limit+1)]
        for m in range(1,N+1):
            for word in product(letters, repeat=m):
                if any(z in ops[0] for z in word):
                    layers[m].add((word,ZERO))
        for m in range(1,limit+1):
            sizes[m]+=len(layers[m])
            for w,H in layers[m]:
                if reads(r,w):
                    if m%3: raise ArithmeticError("grading")
                    outputs[m//3].add(H)
                # F letters require >= ceil(#F/2) future output letters.
                fcounts=Counter(direction(u) for u in w if u>0)
                fresh=sum(fcounts.values())
                remain=N-(m-fresh)//3
                if remain==0 or fresh>2*remain or any(x>remain for x in fcounts.values()):
                    continue
                # A G can disappear only by becoming F of the same direction.
                # A strict run of G in the interior is not necessarily final.
                # Each bend needs enough remaining turns at its exposed vertex.
                ds=tuple(map(direction,w))
                if ds[0]-r not in attainable or r-ds[-1] not in attainable: continue
                possible=[j for j in possible_j if j-ds[0] in attainable]
                if not possible or ds[-1] not in attainable: continue
                # Every internal vertex either disappears at a completed turn,
                # persists flat or is the apex of code K-j on completion.
                bends=[b-a for a,b in zip(ds,ds[1:])]
                if any(K-d not in attainable and d>0 for d in bends): continue
                # Any G not at a possible final angle must be recycled.
                bad=set(direction(u) for u in w if u<0 and 0<direction(u)<=r)
                if m+len(bad)+(fresh+len(bad)+1)//2>limit: continue
                budget=limit-m
                if not budget: continue
                # A bank of k new F's requires ceil((k+fresh)/2) G's.
                # Always allow the two tile rules.
                budget=min(budget,max(2,(2*budget-fresh)//3))
                for v,J,inc in transitions(w,H,row,ops,budget,remain,fcounts):
                    fresh2=sum(x>0 for x in v)
                    if m+inc+(fresh2+1)//2>limit: continue
                    rem2=N-(m+inc-fresh2)//3
                    if rem2==0 and not reads(r,v): continue
                    if rem2==1 and fresh2>=2 and len({direction(x) for x in v if x>0})<2: continue
                    if m+inc==limit and not reads(r,v): continue
                    if J!=H and not has_root_in(J,interval): continue
                    layers[m+inc].add((v,J))
            layers[m].clear()
    return [len(out) for out in outputs[1:]],sizes[1:]


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("-n",type=int,default=0,help="small count cutoff for exhaustive recurrence")
    cli.add_argument("--row",type=int,choices=[1,2,3,4])
    args=cli.parse_args()
    for i,row in enumerate(ROWS,1):
        if args.row and i!=args.row: continue
        print("Row",i,"full turns",verify_angles(*row[:2]),flush=True)
        if args.n:
            outputs,sizes=run(row,args.n)
            print("Distinct accepted quartics",outputs,"states",sum(sizes),flush=True)
