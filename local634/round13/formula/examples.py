"""Extract a single integer from each explicit geometry and verify the word."""
import sys
from pathlib import Path
from collections import defaultdict
from math import gcd
import words
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from replay import f1_data, line, ccw, f1, strips


def convert(records,norm):
    records=iter(records)
    outer=ccw(next(records))
    outerlines=[line(outer[k],outer[(k+1)%3]) for k in range(3)]
    groups=defaultdict(lambda:{1:[],-1:[]})
    alpha={}
    labels={}
    marks=set()
    faces=[]
    for v in records:
        v=ccw(v)
        base=len(labels)
        faces.append(list(range(base,base+3)))
        for k in range(3):
            P,Q=v[k],v[(k+1)%3]
            key,sg,l,h=line(P,Q)
            groups[key][sg].append((l,h,base+k))
            labels[base+k]=norm(f1.sub(Q,P))
    def opposite(d):
        assert d not in alpha
        alpha[d]=-1-d
        alpha[-1-d]=d
        return -1-d
    # In a white face all directions are reversed relative to the black sides.
    cap=[]
    for key,sg,l,h in reversed(outerlines):
        part=groups.pop(key)
        paths=sorted(part[sg],reverse=sg>0)
        assert not part[-sg] and sum(y-x for x,y,_ in paths)==h-l
        marks.add(-1-paths[0][2])
        cap.extend(opposite(d) for _,_,d in paths)
    faces.append(cap)
    for part in groups.values():
        u,v=sorted(part[1]),sorted(part[-1])
        x=y=0
        while x<len(u):
            assert y<len(v) and u[x][0]==v[y][0]
            i,j=x+1,y+1
            while u[i-1][1]!=v[j-1][1]:
                if u[i-1][1]<v[j-1][1]:
                    assert u[i-1][1]==u[i][0]
                    i+=1
                else:
                    assert v[j-1][1]==v[j][0]
                    j+=1
            a=[opposite(d) for _,_,d in reversed(u[x:i])]
            b=[opposite(d) for _,_,d in v[y:j]]
            marks.update((a[0],b[0]))
            faces.append(a+b)
            x,y=i,j
        assert y==len(v)
    return words.encode(alpha,faces,cap[0],marks,labels)


def check(name,records,norm,expected):
    n,t=convert(records,norm)
    assert n==expected
    x=words.unpack(n,t,0)
    assert x==1
    assert words.unpack(n,t^1,0)==0
    assert words.unpack(n,t|(7<<(12*n)),0)==0    # invalid permutation digit
    assert words.unpack(n,t^(1<<(15*n)),0)==0   # erase first outer mark
    print(name,n,"bits",t.bit_length(),"ratios",x,"3 negative controls passed",flush=True)


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    for args,n in [((3,5,7),160),((7,8,13),480),((11,24,31),7560)]:
        check("F1",f1_data(*args),f1.norm,n)
    for r,n in [(7,9464),(9,16200)]:
        u,v=r-2,r+2
        def norm(P):
            x,y=P
            return u*(x*x+y*y)+v*x*y
        check("Double angle",strips.layout(r,strips.threshold(r)),norm,n)
