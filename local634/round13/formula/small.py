"""Enumerate the nonzero terms by rejecting impossible prefixes first."""
from itertools import product,combinations
from collections import Counter
import words as w


def maps(n):
    # Each active depth stores darts already used there. At positive depths
    # reserve the last dart for the return. Pending square openings are
    # represented by the depths of their first endpoints.
    def generate(active,pending,black,whites):
        h=len(active)-1
        d=active[-1]
        l=len(br)
        if l==6*n:
            if h==0 and d>=3 and not pending and black==n:
                yield tuple(br)
            return
        if d>=3 and h%2:
            return
        # A square end must be attached at a strictly shallower level.
        if pending and pending[-1]>h and (pending[-1]-h)%2 and (h%2==0 or d<2):
            br.append(3)
            yield from generate(active[:-1]+(d+1,),pending[:-1],black,whites)
            br.pop()
        if h and (d==2 if h%2 else d>=1):
            # Do not let a pending square survive past its last possible ancestor.
            if not (h==1 and any(x%2==0 for x in pending)):
                br.append(1)
                yield from generate(active[:-1],pending,black,whites)
                br.pop()
        if h%2 and d==2:
            return
        if l+h+len(pending)+2>6*n:
            return
        if (h%2 and 2*(whites+1)<=3*n-3) or (not h%2 and black<n):
            br.append(0)
            yield from generate(active[:-1]+(d+1,0),pending,black+(h%2==0),whites+h%2)
            br.pop()
        if h:
            br.append(2)
            yield from generate(active[:-1]+(d+1,),pending+(h,),black,whites)
            br.pop()
    br=[]
    yield from generate((0,),(),0,0)


def table(n):
    stats=Counter()
    accepted=Counter()
    examples={}
    for br in maps(n):
        stats["brackets"]+=1
        try:
            data=w.parse(br)
        except ValueError:
            continue
        _,nodes,black,white,*_=data
        dark=set(black)
        stats["maps"]+=1
        mark_options=[[(0,)+ab for ab in combinations(nodes[-1][1:],2)]]
        for v in nodes:
            if v!=-1 and v not in dark:
                mark_options.append(combinations(nodes[v],2))
        for choice in product(*mark_options):
            marks=set().union(*choice)
            try:
                skel=w.skeleton(data,marks)
            except ValueError:
                continue
            stats["marked"]+=1
            base=sum(c<<(2*i) for i,c in enumerate(br))
            base+=sum(1<<(15*n+j) for j,d in enumerate(white) if d in marks)
            for e in range(4):
                opts=[i for i,p in enumerate(w.PERM) if w.labels_ok(p,e)]
                for digits in product(opts,repeat=n):
                    labels={}
                    for v,d in zip(black,digits):
                        labels.update(zip(nodes[v],w.PERM[d]))
                    x=w.tally(skel,labels,e)
                    if x:
                        t=base+sum(d<<(12*n+3*j) for j,d in enumerate(digits))
                        accepted[x]+=1
                        examples.setdefault(x,(t,e))
                        assert w.unpack(n,t,e)==x
    print(n,dict(stats),dict(accepted),examples,flush=True)
    infinite=accepted[w.INF]
    finite=sum(k*v for k,v in accepted.items() if k!=w.INF)
    return finite,infinite


if __name__=="__main__":
    import sys
    if not __debug__: raise RuntimeError("Enable assertions")
    expected={1:(1,12),2:(3,6),3:(7,0),4:(16,18)}
    for n in range(1,1+(int(sys.argv[1]) if len(sys.argv)>1 else 3)):
        f,i=table(n)
        if n in expected: assert (f,i)==expected[n]
        print("F, I",f,i,"normalized count",w.INF if i else f,flush=True)
