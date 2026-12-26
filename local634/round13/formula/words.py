"""Direct unpacked integer rule. Colors start at zero in the Python code."""
from itertools import permutations, product, combinations
from collections import Counter
from ratios import INF, TIES, ratios, primitive

PERM=tuple(permutations(range(3)))
ROOT=-1


def valid(p):
    if not p:
        raise ValueError("Rejected word")


def parse(br):
    length=len(br)
    n=length//6
    valid(n>0 and length==6*n)
    tree,squares=[],[]
    nodes={ROOT:[]}
    at=[]
    alpha=[-1]*length
    black=[]
    for i,c in enumerate(br):
        v=tree[-1] if tree else ROOT
        at.append(v)
        nodes[v].append(i)
        if c==0:
            tree.append(i)
            nodes[i]=[]
            if len(tree)%2:
                black.append(i)
        elif c==2:
            squares.append(i)
        else:
            group=tree if c==1 else squares
            valid(group)
            j=group.pop()
            alpha[i]=j
            alpha[j]=i
            if c==3:
                valid(v!=at[j] and (v==ROOT or v<at[j]))
                # v is still open, so if earlier it contains the other endpoint's node.
    valid(not tree and not squares and len(black)==n)
    valid(all(len(nodes[v])==3 for v in black))
    dark=set(black)
    white=[i for i in range(length) if at[i] not in dark]
    valid(all((at[i] in dark)!=(at[j] in dark) for i,j in enumerate(alpha)))
    sigma=[((alpha[i] if c<2 else i)+1)%length for i,c in enumerate(br)]
    site=[-1]*length
    sites=[]
    for i in range(length):
        if site[i]>=0:
            continue
        j=i
        sites.append([])
        while site[j]<0:
            site[j]=len(sites)-1
            if at[j] in dark:
                sites[-1].append(sigma[j])
            j=sigma[alpha[j]]
        valid(j==i and 0<len(sites[-1])<=42)
    valid(all(len(set(site[i] for i in a))==len(a) for a in nodes.values()))
    return n,nodes,black,white,alpha,site,sites


def skeleton(data,marks):
    n,nodes,black,white,alpha,site,sites=data
    seams=[]
    flat=set()
    corners=[]
    outer=set()
    dark=set(black)
    for v in nodes:
        if v in dark:
            continue
        ds=nodes[v]
        ids=[j for j,i in enumerate(ds) if i in marks]
        if v==ROOT:
            valid(len(ids)==3 and ids[0]==0)
            for i in ds:
                a=site[i]
                outer.add(a)
                if i in marks:
                    corners+=sites[a]
        else:
            valid(len(ids)==2)
            a,b=ids
            u=[alpha[i] for i in ds[a:b]]
            w=[alpha[i] for i in reversed(ds[b:]+ds[:a])]
            seams.append((u,w))
            for i in ds:
                if i not in marks:
                    valid(site[i] not in flat)
                    flat.add(site[i])
    valid(not (flat & outer) and len(corners)<=42)
    corner_ids={site[i] for i in nodes[ROOT] if i in marks}
    records=[(corners,1)]+[(s,1 if j in outer or j in flat else 2)
                           for j,s in enumerate(sites) if j not in corner_ids]
    valid(sum(k for s,k in records)==n)
    valid(all(len(s)>k for s,k in records))
    return records,seams


def labels_ok(letters,e):
    return all(not tie or letters.index(i)<letters.index(i+1) for i,tie in enumerate(TIES[e]))


def tally(skel,values,e):
    records,seams=skel
    angle=set()
    length=set()
    forbidden=set()
    for ds,k in records:
        a=[values[i] for i in ds]
        p=primitive(tuple(a.count(x)-k for x in range(3)))
        if any(p):
            if min(p)>=0 or max(p)<=0:
                return 0
            angle.add(p)
    for u,v in seams:
        def sums(ds):
            x=[0,0,0]
            a=[]
            for i in ds:
                x[values[i]]+=1
                a.append(tuple(x))
            return a
        A,B=sums(u),sums(v)
        def delta(a,b):
            return primitive(tuple(x-y for x,y in zip(a,b)))
        p=delta(A[-1],B[-1])
        if any(p):
            if min(p)>=0 or max(p)<=0:
                return 0
            length.add(p)
        for a,b in product(A[:-1],B[:-1]):
            p=delta(a,b)
            if not any(p):
                return 0
            forbidden.add(p)
    return ratios(*[tuple(sorted(s)) for s in (angle,length,forbidden)],e)


def unpack(n,t,e):
    """Output at one word and type. INF stands for a continuum."""
    if n<1 or t<0 or t.bit_length()>18*n or not 0<=e<4:
        return 0
    br=[(t>>(2*i))&3 for i in range(6*n)]
    try:
        data=parse(br)
        _,nodes,black,white,*_=data
        marks={d for i,d in enumerate(white) if (t>>(15*n+i))&1}
        skel=skeleton(data,marks)
        values={}
        for i,v in enumerate(black):
            x=(t>>(12*n+3*i))&7
            valid(x<6 and labels_ok(PERM[x],e))
            values.update(zip(nodes[v],PERM[x]))
        return tally(skel,values,e)
    except ValueError:
        return 0


def encode(alpha,faces,start,marks,labels):
    """A rooted rotation system to one integer. Faces are in boundary order."""
    where={d:v for v,ds in enumerate(faces) for d in ds}
    seen=set()
    emitted={}
    todo=[start]
    darts=[]
    br=[]
    while todo:
        d=todo.pop()
        v=where[d]
        if v not in seen:
            seen.add(v)
            a=faces[v]
            i=a.index(d)
            order=a[i:]+a[:i]
            todo.extend(reversed(order if not darts else order[1:]+order[:1]))
            continue
        other=alpha[d]
        if other in emitted:
            c=br[emitted[other]]+1
        elif where[other] not in seen:
            c=0
            todo.append(other)
        else:
            c=2
        emitted[d]=len(br)
        br.append(c)
        darts.append(d)
    assert len(darts)==len(alpha)
    n,nodes,black,white,*_=parse(br)
    t=sum(c<<(2*i) for i,c in enumerate(br))
    for j,v in enumerate(black):
        a=[labels[darts[i]] for i in nodes[v]]
        order=sorted(range(3),key=lambda k:(a[k],k))
        x=PERM.index(tuple(order.index(k) for k in range(3)))
        t+=x<<(12*n+3*j)
    t+=sum(1<<(15*n+j) for j,d in enumerate(white) if darts[d] in marks)
    return n,t


if __name__=="__main__":
    import sys
    if len(sys.argv)!=4:
        raise SystemExit("use words.py n t e")
    print(unpack(*map(int,sys.argv[1:])))
