# Three intervals for I120 with the larger leg opposite the base angle

Tony Montero Canete · 26 December 2026 · [Erdős 634](https://erdosproblemaday.com/problem/634)

**Theorem.** Suppose $a>b>0$ are coprime integers and $c^2=a^2+ab+b^2$ is a square. The triangle with sides $h(bc,bc,b(a+2b))$ can be tiled by $h^2 b(a+2b)$ copies of $(a,b,c)$ for all integer $h$ in the following ranges.

| Ratio $a/b$ | Sufficient scale |
|---|---|
| $(1,1.07]$ | $h\ge3$ |
| $(1.07,1.83]$ | $h\ge4$ |
| $(1.83,2.17]$ | $h\ge5$ |

All decimals represent exact rationals. A [separate small polygon certificate](README.md) handles the motivating example in the third interval without the parameter enumeration below. For comparison [Paliy's equilateral method](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/group2-trapezoids/PROOF.md) gives $3\lceil c/b\rceil$ by two attachments. No sharpness is asserted.

## 1. Sufficient conditions for a program

We use the bands of [the accompanying staircase](../stairs/README.md#2-bands-and-the-two-outside-boundaries) with its definitions of $X,Y,V,F,G,L,H,U$, also [used here](README.md#2-how-the-certificates-are-constructed). The present third vertex is $Z=-hb^2Y$. Starting at $P=H-acX$ with depth $D=1$ and counters $I=a,J=0$, a step to positive integer depth $E$ has integer data $r,s,t$. Require
$$
 0\le r\le Ea,\quad 0\le s\le Db,\quad b(r+(D-E)a)-as=ct.
$$
Write $P=axX+byY$. The new anchor and counters are
$$
 P'=P+(-rc+tb)X+(sc+ta)Y=ax'X+by'Y,\qquad (I',J')=(I+r,J+s).
$$
Both $x',y'$ are integral by the norm and coprimality, as in the cited staircase. Require $x,x'\ge0$ and choose one of the following rules throughout.

* Ascending has $y'\ge y$.
* Descending has $y'\le y$ and $x\le h b+y'$.

For positive integers $n,k$ require terminal values
$$
 D=k,\quad x=0,\quad y=h(a+b)-(n+k)c,\quad I=nb,\quad J=hc-kb-n(a+b).
$$
Equivalently, given final depth $k$, use the indicated totals of $r,s$ from the counters. The equation for $t$ gives $\sum t=nc-ha$ and hence the indicated $x,y$.

**Closing conditions.** Require
$$
 kb^2-a(c-b)=pa+qb+lc,\qquad p,q,l\text{ nonnegative integers},\tag{1}
$$
and for $1\le j<n$ require $(j+k)b-(n-j)a\ge0$.

### Why these conditions suffice

Use the two bands at each anchor, upper parallelograms and bridges as in [the band proof](../stairs/README.md#2-bands-and-the-two-outside-boundaries). The sizes are $Da,Db$, the first width is the previous $r$ or initially $a$, and the second is $s$ or finally $kb$. A zero width contributes no area, and a zero bridge is omitted. For a strip of zero height keep the two opposite horizontal segments formally in the cancellation. In particular with $T=P+DabF=H-IaG-JbL$ the upper parallelogram spans $IaG,-sbL$ from $T$. It ends on $HU$ since the upper counters are monotone and $J_f b<hbc$. At a bridge take
$$
 A=P+scY,\quad B=A+taY,\quad C=A+tcF=P'+rcX.
$$
For $t<0$ the bridge is rotated through $180^\circ$. The positive order is $A,C,B$ for either sign of nonzero $t$. Its edge along $F$ cancels by the signed identity $(Db-s)aF=tcF+(Ea-r)bF$. This works at the level of directed segments, including backtracking. The same cancellation on $X,Y$ uses $C=B+tbX$ and $B=P+ (sc+ta)Y$. The two bands, after cancelling their common diagonal, have the top path on $G,L$ used in the band proof. The paired edge along $G$ at the final anchor has length $nab$.

In the ascending case use the parallelograms from the $Y$ axis to $P$'s abscissa between anchor heights, and add $ZHO$ where $O=0$. In the descending case use $aX,bY$ grids between the anchor heights with abscissae from $ax$ to $a(hb+\eta)$ at ordinate $b\eta$. Cut at $a(hb+y')$, giving a parallelogram and a triangle. At the final anchor fill the remaining triangle below it down to $Z$ by the same grid. The rule ensures all dimensions are nonnegative. At any intermediate height the ascending strip ends on its upper horizontal edge directed leftwards, while the descending strip ends on its lower horizontal edge directed rightwards. Both edges run **from** the previous anchor abscissa **toward** the outside boundary. Thus their signed cancellation with the bridge, the next strip and the next band's base is identical. Initially the outside end in the descending case is $H$ and finally the last triangle completes the side $ZH$. This proves the claimed boundary identities in both cases.

At the end $Q=U-nbcY$ is the far endpoint of the last vertical band and $T_f=Q+kb^2L$. The remaining quadrilateral is
$$
 Q,\quad T_f,\quad T_f+nabG,\quad U.
$$
First use the part with $n=1$, keeping $Q$ fixed. The [seed's upper end](../../../f1.md#seed-at-scale-m) is modified as follows. Start its construction at $E_0=Q+lcL$ instead of $Q$. Put $A_0=Q+bcY$, $A_1=E_0+bcY$, $I_0=E_0+abY$, $J_0=I_0+a(c-a)V$. Insert the parallelogram $QE_0A_1A_0$ and triangle $I_0J_0A_1$ on $aV,bY$ steps, as $cL=aV-bY$. Use the four rows $QWN,NW'JM,QKMI,KNM$ of the seed table translated to start at $E_0$ with their $I,J$ now $I_0,J_0$. These rows require only $0<a+b-c<\min(a,b)$ and $c>b$, by their listed step coordinates. In particular $W=E_0+a(c-b)L$, and $T_f-W=(pa+qb)L$ by (1). Extend from $W$ by the parallelogram on $abG,(pa+qb)L$ with two grid orientations. These pieces close the first part because $A_0,A_1,J_0$ lie in order on one $L$ line. No bound on $l$ beyond (1) is needed.

Increasing $j$ to $j+1$ in this quadrilateral adds [Bonfioli's strip](../../../f1.md#extension-and-the-other-counts) with axes $-G,-L$ and the extra strip width $kb^2$. Indeed $bcY=abG-b(a+b)L$, so with origin $Q+jabG$ the old region is the F1 triangle of scale $j$ plus the parallelogram of width $jab$ extending to ordinate $-kb^2$. In the new coordinates the old region translates by $ab$ along the first axis. The two triangles in the strip are unchanged. The parallelogram now has width
$$
 jb(a+b)+kb^2-a^2=(nb-a)a+((j+k)b-(n-j)a)b
$$
and other length $ab$. Use the two grid orientations, since $nb\ge a$ by the counters and the other coefficient is nonnegative by assumption.

All regions are positively oriented with internal directed sides cancelling. Taking winding numbers off the edges and then closure proves that the pieces partition $ZHU$. By [the scale extension](README.md#3-increasing-the-scale) each success used below propagates to all larger scales.

## 2. Large primitive triples

Take $b\ge10^6$ and put $z=a/b$, $w=c/b=\sqrt{z^2+z+1}$. We use the following slightly wider ranges for the large triples.

| $z$ | $h$ | $n$ | $k$ |
|---|---:|---:|---:|
| $(1,1.10]$ | 3 | 2 | 1 |
| $(1.10,1.90]$ | 4 | 2 | 3 |
| $(1.90,2.17]$ | 5 | 3 | 4 |

In all three rows the strip inequalities hold at $j=1$ and hence throughout. In (1) the left side is at least $0.05b^2$ by evaluating $k-z(w-1)$ at each upper endpoint.

Use the primitive parameters $u/v=(a+c)/b$ in lowest terms, $g=\gcd(3,u-v)$, $C=u^2+uv+v^2$. Then
$$
 a=(u^2-v^2)/g,\quad b=v(2u+v)/g,\quad c=C/g.
$$
Indeed, solving the ratio gives the displayed proportions and the gcd of the three numerators is $g$ by coprimality, with at most a single factor of three since $u-v$ and $2u+v$ cannot both be divisible by nine. Here $u<3\sqrt b$ by $C=gc$, and $v<1.2\sqrt b$ by $u/v=z+w>2.7$.

To achieve (1), put
$$
 p=b-c+iv-j(u+v),\qquad q=kb-iu-jv,\qquad l=iv+ju.
$$
This gives the identity by $v(a+c)=ub$, $uc=(u+v)a+vb$. Solve $p=q=0$ over the reals for $i_0,j_0$, and choose $i=\lfloor i_0\rfloor-1$, $j=\lfloor j_0\rfloor-2$. Then $0<p<3(u+v)$ and $0<q<2u+3v$. Hence $pa+qb<38 b^{3/2}<0.05b^2$, which forces $l>0$.

For the first row take a single step with $E=D=1$ and
$$
 r=2b-a,\quad s=3c-3b-2a,\quad t=2c-3a.
$$
Here $0<r<a$, $0<s<b$ and $t>0$. It is an ascending step.

For the other rows use $m=k-1$ steps raising the depth by one each. First choose equal real advances
$$
 \bar r=(nb-a)/m,\qquad \bar s=(hc-kb-n(a+b))/m.
$$
In units of $b$ the initial $x$ is $h-w$, the final $y$ is $Y_*=h(z+1)-(n+k)w$, and both coordinates interpolate linearly. The following bounds follow at the endpoints by monotonicity, since $0.86<w'(z)<1$.

| $h$ | $w$ | $\bar r/b$ | $\bar s/b$ | $Y_*$ |
|---|---|---|---|---|
| 4 | $(1.81,2.56)$ | $[0.05,0.46)$ | $(0.035,0.71)$ | $(-1.17,-0.68)$ |
| 5 | $(2.55,2.81)$ | $(0.27,0.37)$ | $(0.018,0.18)$ | $(-3.81,-3.35)$ |

For $Y_*$ at four use $w'>0.86>4/5$. All real steps descend. The least margin in the inequality $x/b\le h+y'/b$ occurs at the first or the last step. Its value
$$
 \min\{w+Y_*/m,\ h+Y_*-(h-w)/m\}
$$
exceeds $0.35$ in both rows.

To make integral steps solve over the reals for $i,j$ in
$$
 \bar r-a=iu+jv,\qquad \bar s=iv-j(u+v).
$$
Round each scalar to a nearest integer and take the resulting $r,s$ for the first $m-1$ moves. Then $b(r-a)-as=c(iv+ju)$ with the rounded scalars. The last step takes the residual sums for $r,s$ and is integral also in $t$ since the total is $nc-ha$. In any step either advance differs from its real value by at most $(m-1)(u+2v)/2<0.006 b$. Thus all width bounds persist. Each coordinate increment has error at most $0.012b$, since
$$
 c(y'-y)=(a+b)s+a(r-a),\qquad c(x-x')=(a+b)r+bs+b^2
$$
and $2a+b, a+2b<2c$. The $x$ coordinates decrease to zero, all moves still descend, and the margin in the strip inequality loses at most $2m\cdot0.012<0.08$ in units of $b$. This completes the large case.

## 3. Finite remainder

Run `python3 -B local634/round12/iso/families.py` from the repository root. The [integer certificate generator and verifier](families.py) tests the §1 conditions directly. It enumerates the coprime pairs $2v<u<6v$, $1\le v\le1000$ in the three ranges with $b<10^6$. These bounds follow from $u/v=z+w$ and $b>v^2$. The search near the rounded parameters, including extra thirds for $g=3$, is only a way to find witnesses. Seven special programs are recorded explicitly. Every tested triple must have a successful program at or below its claimed scale and satisfy $hb\ge a$ for propagation.

The check covers 9,058, 81,847 and 29,336 primitive records respectively in the three intervals of the theorem, 120,241 in total. The finite part is a computer-assisted proof by exhaustive enumeration of this parameter range. No search for all combinatorial tilings is required.
