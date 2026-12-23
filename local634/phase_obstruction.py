"""Small exact countermodels to extending a component-current lower bound.

These arrays are NOT geometric witnesses. They check only the relaxation
listed in phase_obstruction.md. No imported software is needed.
"""

from collections import Counter
from fractions import Fraction


def check(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def sgn(j):
    return -1 if j % 2 else 1


def profile(f, gap, show=False, variant="basic"):
    e=f-1
    L=e+f
    t=L-gap
    check(gap in (0,1) and e>=8)
    # Choose the active phase(s). At gap 1 require their sum to be 3e+2.
    r=(3*e+1)//2
    phases=[f] if gap==0 else [r,3*e+2-r]
    check(variant in ("basic","reverse","branch"))
    if variant!="basic":
        check((f,gap)==(10,0))
        phases=[f+1]
    count=len(phases)
    # Allow a whole f^2-by-fe pair of opposed runs for each child.
    h=(f*e)//min(phases)+1
    g,l=2,(2 if not gap else 6)
    k=t-h-g-l
    check(0<min(phases)<L and max(phases)<L and len(set(phases))==count)
    # Entries are j, target current in the original cyclic orientation,
    # total signed hand counts and the deviations away from 0.
    records=[
        ("F",-3,-h,-e*h,f*h,{i:(-1,-f) for i in phases}),
        ("F", 0, l, f*l,-e*l,{i:(0,-f) for i in phases}),
        ("G",-2, g, e*g-h-count,-f*g-h-count,{}),
        ("H",-1,-k,-f*k-l,e*k-l,{}),
    ]
    for i in phases:
        records.append((str(i),-2,0,1,1,{}))
    if variant=="branch":
        # The child has a nonzero current and is at the reversed phase 1.
        records[3]=("H",-1,1-k,-f*k-l+e,e*k-l-f,{L-1:(e,-f)})
        records.append(("T",0,1,f,-e,{}))
    mass=Counter()
    Z=Counter()
    cuts={i:Counter() for i in phases}
    currents=Counter()
    side_cut=Counter()
    for node,j,J,A,B,away in records:
        check(A-B==L*J)
        orient=sgn(j)
        signedJ=J*orient
        currents[node]+=signedJ
        # Reverse phases and step direction for odd j, to orient currents alike.
        a=[0]*L
        b=[0]*L
        for i,(A_i,B_i) in away.items():
            a[i],b[i]=A_i,B_i
        a[0],b[0]=A-sum(a),B-sum(b)
        for i in phases:
            if node=='F':
                cuts[i][j+2]+=a[i]
                cuts[i][j+1]+=b[i]
        if variant=="branch" and node=="H":
            side_cut[j+2]+=a[L-1]
            side_cut[j+1]+=b[L-1]
        D=[orient*(a[(orient*i)%L]-b[(orient*i)%L]) for i in range(L)]
        Q=[int(node.isdigit() or (node=="H" and variant=="reverse"))]
        for i in range(L):
            Q.append(Q[-1]+D[i]-signedJ)
        check(Q[0]==Q.pop(),"cyclic")
        size=0
        for i in range(L):
            P=Q[i]+D[i]
            check(P-Q[(i+1)%L]==signedJ)
            # Signed A,B at phase r require these many forward/backward arcs.
            u=orient*a[(orient*i)%L]
            v=orient*b[(orient*i)%L]
            extra1=P-max(0,u)-max(0,-v)
            extra2=Q[i]-max(0,-u)-max(0,v)
            check(extra1==extra2 and extra1>=0,"raw hand counts",f,node,i,extra1)
            if node=='F' and (orient*i)%L in phases:
                if j==-3:
                    check(P>=f*e+1 and Q[i]>=f*f,"pentagon long side")
                else:
                    check(P>=f,"pentagon short side")
            if node=="H" and variant=="branch" and i==1:
                check(P>=e*f and Q[i]>=f*f+e, "two bases and a slant")
            if node=="H" and variant=="reverse" and i==0:
                check(extra1==1, "opposite pair at identity")
            size+=P+Q[i]
        mass[node]+=size
        check((f*A+e*B)%L==(e*A+f*B)%L==0)
        terms={j:f*(f*A+e*B)//L, j+1:B,j+2:A,j+3:f*(e*A+f*B)//L}
        Z.update(terms)
        if node=="T":
            side_cut.update(terms)
        if node.isdigit():
            cuts[int(node)].update(terms)
        if show: print(node,j,J,A,B,a[0],b[0],size)
    for i,H in cuts.items():
        check(all(j in (-3,0,3) or x==0 for j,x in H.items()),"transmission",i,H)
    check(all(j in (-1,2) or x==0 for j,x in side_cut.items()),"side transmission")
    for node,n in mass.items():
        check(n>0 and (n-L*currents[node])%(2*L)==0,"parity",node,n)
    check(sum(currents.values())==t)
    target=Counter({-1:-t*f,0:t*e,1:-t*f})
    check(all(Z[j]==target[j] for j in set(Z)|set(target)),"boundary")
    check(sum(mass.values())==L*t*t,"area")
    # The root endpoint equations in the basis (1,z), in units of b.
    d=Fraction(e,f)
    X=(e*k-l+f*l*(1-d*d), e*h-count+e*l)
    Y=(t*e-(e*g-h-count)-f*(h+count)-d*(e*l-f*count),
       d*f*(h+count)+e*l-f*count)
    O=(d*(f*k+l),t*f-(f*k+l)-(f*g+h+count))
    check(X==Y==O and min(X)>0 and X[0]/(t*e)+Fraction(X[1],t*f)<1)
    check(min(e*k-l,e*h-count,e*g-h-count,e*l-f*count)>0)
    if show:
        print("intersection",X)
        print("f, t, phases, tile total", f,t,phases,sum(mass.values()))


if __name__=="__main__":
    for gap in (0,1):
        print("owner j J A B A(0) B(0) size")
        profile(10,gap,True)
    for f in range(9,201):
        for gap in (0,1):
            profile(f,gap)
    print("All projected conditions passed for f=9..200, t=L,L-1")
    for variant in ("reverse","branch"):
        print("Additional 6859 profile",variant)
        profile(10,0,True,variant)
