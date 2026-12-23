"""Compile existing certificates into recurrence trajectories and replay them.

Run from any directory. The only geometric inputs are the two constructions
in the parent directory. No geometric predicate is used by replay().
"""
from collections import defaultdict, Counter, deque
from fractions import Fraction
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import f1_theorem as f1
import strips
from recurrence import ROWS, ZERO, direction, letter, error, gates, reads, has_root_in


def test(condition,*detail):
    if not condition:
        raise ArithmeticError(detail)


def f1_data(a,b,c):
    _,board,parts=f1.seed(a,b,c)
    yield board
    for i,X,j,Y,poly,coords in parts:
        if not f1.area(poly):
            continue
        u,v=f1.mul(i,X),f1.mul(j,Y)
        diagonal=1 if c not in (i,j) and f1.norm(f1.add(u,v))==c**4 else -1
        yield from f1.expand(poly,u,v,[(0,0)]+coords,diagonal)


def line(P,Q):
    x,y=f1.sub(Q,P)
    d=gcd(x,y)
    sign=1 if x>0 or x==0 and y>0 else -1
    x,y=x//(sign*d),y//(sign*d)
    lo,hi=sorted((x*P[0]+y*P[1],x*Q[0]+y*Q[1]))
    return (x,y,x*P[1]-y*P[0]),sign,lo,hi


def ccw(v):
    a,b,c=v
    return (a,b,c) if f1.area(v)>0 else (a,c,b)


def parse(records,row,norm,values):
    p=ROWS[row-1][0]
    K=sum(p)
    records=iter(records)
    outer=ccw(next(records))
    outerlines=[line(outer[k],outer[(k+1)%3]) for k in range(3)]
    groups=defaultdict(lambda:{1:[],-1:[]})
    # One directed edge per tile side, indexed by three times the tile plus side.
    kinds=[]
    joins=defaultdict(list)
    def join(e,f,delta):
        joins[e].append((f,delta))
        joins[f].append((e,-delta))
    for v in records:
        v=ccw(v)
        base=len(kinds)
        for k in range(3):
            P,Q=v[k],v[(k+1)%3]
            key,sg,l,h=line(P,Q)
            groups[key][sg].append((l,h,base+k))
            kinds.append(values.index(norm(f1.sub(Q,P))))
        for k in range(3):
            join(base+k,base+(k+1)%3,K-p[kinds[base+(k+2)%3]])
    outerids=[]
    for key,sg,l,h in outerlines:
        part=groups.pop(key)
        paths=sorted(part[sg],reverse=sg<0)
        test(not part[-sg] and sum(y-x for x,y,_ in paths)==h-l,"outer")
        ids=[t for _,_,t in paths]
        for u in ids[1:]:
            join(ids[0],u,0)
        outerids.append(ids)
    seams=[]
    for key,part in groups.items():
        P,Q=sorted(part[1]),sorted(part[-1])
        a=b=0
        while a<len(P):
            test(b<len(Q) and P[a][0]==Q[b][0],"line start",key)
            i,j=a+1,b+1
            while P[i-1][1]!=Q[j-1][1]:
                if P[i-1][1]<Q[j-1][1]:
                    test(P[i-1][1]==P[i][0],"gap")
                    i+=1
                else:
                    test(Q[j-1][1]==Q[j][0],"gap")
                    j+=1
            X=[t for _,_,t in P[a:i]]
            Y=[t for _,_,t in Q[b:j]]
            for t in X[1:]: join(X[0],t,0)
            for t in Y: join(X[0],t,K)
            seams.append((X,Y))
            a,b=i,j
        test(b==len(Q),"line end")
    anchor=outerids[1][0]
    codes={anchor:K}
    stack=[anchor]
    while stack:
        u=stack.pop()
        for v,d in joins[u]:
            wanted=(codes[u]+d)%(2*K)
            if v in codes:
                test(codes[v]==wanted,"holonomy")
            else:
                codes[v]=wanted
                stack.append(v)
    test(len(codes)==len(kinds),"connectivity")
    def symbol(e):
        return letter(codes[e]%K,kinds[e])*(1 if codes[e]<K else -1)
    events=[]
    for a in range(0,len(kinds),3):
        order=[a,a+1,a+2]
        for _ in range(3):
            if codes[order[0]]<K and codes[order[-1]]>=K: break
            order=order[1:]+order[:1]
        cut=1 if codes[order[1]]>=K else 2
        events.append((order[:cut],order[cut:][::-1]))
    for X,Y in seams:
        if codes[X[0]]<K:
            events.append((Y,X))
        else:
            events.append((X[::-1],Y[::-1]))
    owner={}
    incoming=[]
    for i,(before,after) in enumerate(events):
        incoming.append(len(before))
        for t in before:
            test(t not in owner,"overused",t)
            owner[t]=i
    ready=deque()
    def release(ids):
        for t in ids:
            if t not in owner: continue
            u=owner[t]
            incoming[u]-=1
            if not incoming[u]: ready.append(u)
    ids=outerids[0][:]
    initial=tuple(map(symbol,ids))
    release(ids)
    moves=[]
    while ready:
        u=ready.popleft()
        before,after=events[u]
        j=ids.index(before[0])
        test(ids[j:j+len(before)]==before,"not contiguous",u)
        moves.append((j,len(before),tuple(map(symbol,after))))
        ids[j:j+len(before)]=after
        release(after)
    test(len(moves)==len(events),"cycle")
    test(ids==outerids[2][::-1]+outerids[1][::-1],"top path")
    return initial,moves


def replay(row,initial,moves):
    data=ROWS[row-1]
    split,merge=gates(data[0])
    w=list(initial)
    r=direction(w[0])
    test(0<r<sum(data[0])-1 and all(z>0 and direction(z)==r for z in w),"initial")
    m=len(w)
    H=ZERO
    tiles=0
    nonzero=0
    width=m
    for j,length,out in moves:
        src=tuple(w[j:j+length])
        test(0<=j and len(src)==length and length and out,"range")
        if src[0]>0:
            valid=split.get(src[0],[]) if length==1 else merge.get(src,[])
            test(out in valid,"tile",src,out)
            tiles+=1
        else:
            d=direction(src[0])
            test(all(z<0 and direction(z)==d for z in src),"bottom")
            test(all(z>0 and direction(z)==d for z in out),"upper")
            delta=error(src,out,data[2])
            nonzero+=int(delta!=ZERO)
            H=tuple(x+y for x,y in zip(H,delta))
        w[j:j+length]=out
        m+=len(out)
        width=max(width,len(w))
    test(m==3*tiles and reads(r,w),"grade or top")
    test(has_root_in(H,data[-1]),"rejected",H)
    return tiles,nonzero,width,H


def run():
    for a,b,c in [(3,5,7),(7,8,13),(11,24,31)]:
        row=4
        initial,moves=parse(f1_data(a,b,c),row,f1.norm,[(s*c)**2 for s in (a,b,c)])
        print("F1",a,b,c,replay(row,initial,moves),flush=True)
    for r in (7,9):
        u,v=r-2,r+2
        def norm(P):
            x,y=P
            return u*(x*x+y*y)+v*x*y
        values=[s*s*u**3 for s in (u*u,8*r,u*v)]
        initial,moves=parse(strips.layout(r,strips.threshold(r)),2,norm,values)
        print("double",u,v,replay(2,initial,moves),flush=True)


if __name__=="__main__":
    run()
