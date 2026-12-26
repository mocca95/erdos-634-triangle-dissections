# Three is a uniform sufficient scale for three ordered targets

Tony Montero Canete · 26 December 2026 · [Erdős 634](https://erdosproblemaday.com/problem/634)

Let $0<a<b$ be coprime integers with $c^2=a^2+ab+b^2$ an integer square. We allow T-junctions and reflections. The tile has sides $(a,b,c)$.

**Theorem.** Every integer scale $h\ge3$ works in **each** row below. Multiply each of the three target lengths by $h$ and the count by $h^2$.

| Row | Target lengths before scaling | Count before scaling |
|---|---|---|
| F1 | $ab,bc,b(a+b)$ | $b(a+b)$ |
| I120 | $bc,bc,b(a+2b)$ | $b(a+2b)$ |
| F4 with the parameters reversed | $bc,a(a+2b),c(a+b)$ | $(a+b)(a+2b)$ |

Write $u/v=(b+c)/a$ in lowest terms, $g=\gcd(3,u-v)$. Put
$$
 B_D=v\left(3+2Dv-1-((2Dv-2)\bmod g)\right)
$$
using least nonnegative residues. Scale **two** works in every row when $b\le2a$ or $u\le B_1$, and in the last row also when $u\le B_3$. Thus $B_1\ge 2v^2$, $B_3\ge 6v^2$. No minimality is asserted.

The other orientation of [F4 is already known at scale one][easy]. Consequently **every** ordered F4 works for every integer $h\ge3$. At scale two F4 can now miss at most $O(X^{3/8})$ primitive ordered records of count at most $X$. Indeed $b>2a$ implies $u>4v$ and $b=(u^2-v^2)/g>u^2/4$, so $u\ll X^{1/4}$, and $u>B_3$ leaves $v\ll\sqrt u$. This count concerns possible failures of the indicated constructions.

## 1. Strategy and prior work

The [earlier F1 seed](../../../f1.md) gives every $h\ge 1+\lceil b/(2a)\rceil$ and a one-step extension from any tiled F1 scale. It grew out of Bonfioli's explicit dissections. We keep its upper end and replace the initial two bands by a sequence with varying widths. We use the changing depths of [Paliy's F2 staircase][f2] and the [whole-target slicing method for F3](../../round9/arith/README.md). Here the outside edge runs parallel to one of the step directions. This allows simple parallelograms along that edge and changes the totals of the steps.

By the earlier bound we need only construct F1 at $h=3$ for $b>4a$, and at $h=2$ for the indicated $b>2a$. Its extension gives the higher scales. The standard [Harries–Zhang attachments][attach] give the other rows at the same scale. In the additional range for reversed F4 at two we construct the whole triangle directly.

## 2. Bands and the two outside boundaries

Write $(x,y)=xX+yY$ for unit vectors meeting counterclockwise at $60^\circ$. Put
$$
 V=X-Y,\quad L=(a,-a-b)/c,\quad F=(b,a)/c,\quad G=L+F.
$$
They are unit vectors, with $cX=bF+aG$, $cY=aF-bL$ and $cV=aL+bG$. Set
$$
 H=habX,\quad U=hb(a+b)Y,\quad
 Z=0\ \text{in F1},\qquad Z=-ha(a+b)X\ \text{in reversed F4}.
$$
The target is $ZHU$. In either case $U=H-hbcL$. Let $\ell(y)$ be zero in F1 and $a(y/b-h(a+b))$ in reversed F4. The left edge is $x=\ell(y)$.

Begin at positive integral depth $D$ with anchor $P=H-DacX$ and counters $(I,J)=(Da,0)$. For a step to depth $E$ take positive integers $r,s,t$ satisfying
$$
 R=r+(D-E)a,\qquad bR-as=ct,\qquad r\le Ea,\quad s\le Db .
$$
Advance to
$$
 P'=P+(-rc+tb,sc+ta),\qquad (I',J')=(I+r,J+s).
$$
We will use schedules with final depth one, totals
$$
 \sum R=b-a,\qquad \sum s=hc-2b-a,\qquad \sum t=c-ha, \tag{1}
$$
and $P_x\ge\ell(P'_y)$ at each step. The invariant
$$
 T=P+DabF=H-IaG-JbL
$$
follows by substitution. The anchor coordinates are multiples of $a,b$ respectively. Indeed $c(Rc-tb)=a((a+b)R+bs)$ and $c(sc+ta)=b((a+b)s+aR)$, and $\gcd(ab,c)=1$. At the final anchor (1) gives
$$
 P_f=(0,b(h(a+b)-2c)),\quad I_f=b,\quad J_f=hc-2b-a.
$$

A band with vectors $E_1,E_2$, size $n$ and width $w$ is the part of the ordinary grid triangle in coordinates $i,j\ge0$, $i+j\le n$, with $i\le w$. It consists of whole tiles when the step vectors and their difference have the three tile lengths. At each anchor insert the following two bands based at $P$.

* On $cX,bF$ use size $Da$ and width the previous $r$, initially $Da$.
* On $cY,aF$ use size $Db$ and width $s$, finally the full size $b$.

The bands share $PT$. At a nonfinal anchor put
$$
 A=P+scY,\quad B=A+taY,\quad C=A+tcF=P'+rcX.
$$
Add the ordinary triangle $ABC$ of scale $t$. The far edge of the second band from $A$ to $T-sbL$ consists of $AC$ followed by the remaining side of the next first band, since
$$
 (Db-s)aF=tcF+(Ea-r)bF .
$$

Between heights $P_y,P'_y$ fill the strip $\ell(y)\le x\le P_x$. For F1 use a grid of $aX,bY$ cells divided along the sum diagonal. For F4 first cut at $x=\ell(P'_y)$. The left triangle has steps $aX,c_0$ with $c_0=aX+bY$ and scale $(P'_y-P_y)/b$. The rest uses the same rectangular grid. All dimensions in steps are integral by the anchor divisibilities. The top of this strip followed by $BC$ runs to $C$, as does the bottom of the next strip followed by the base of its first band. At the final anchor use the same strip rule up to $Q=P_f+bcY=U-bcY$. Its top endpoints are $(\ell(Q_y),Q_y)$ and $Q$. For F4 fill the triangle from those endpoints to $U$ by the same left grid of scale $c$. Omit zero-width rectangles, including the final one in F1. The final widths are nonnegative since $\ell(Q_y)\le0$.

On the opposite side the bands trace the path from $H$ taking the initial step $-Da^2G$, then $-sbL,-raG$ for each move, ending at $T_f=P_f+abF$. At each move insert the parallelogram from $T$ on $IaG,-sbL$. This is an $I$ by $s$ array with lengths $a,b$ and short grid angle $60^\circ$ after reversing the second direction. Its far side is on $HU$. The strips meet along the $G$ direction up to the intervening band, since $I'=I+r$. The last open segment in that direction is from $T_f$ to $R_*=T_f+abG=H-J_fbL$. The far edge of the last vertical band runs from $Q$ to $T_f=Q+b^2L$.

## 3. Closing the upper end

The remaining boundary is $Q,T_f,R_*,U$. It is a translate of the upper end of the [F1 seed](../../../f1.md#seed-at-scale-m) with $k=1$. The upper end works without the old condition $b\le 2a$. For clarity put $r_0=c-b$, $d=a-r_0$ and
$$
 I_0=Q+abY,\quad J_0=I_0+a(c-a)V,\quad K=Q+dbV,\quad
 M=K+abY,\quad N=K+a^2 V,\quad W=Q+ar_0L,\quad W'=W+abG.
$$
The following rows give grid coordinates after the initial point of each polygon, which has coordinates $(0,0)$.

| Polygon | Steps | Remaining coordinates |
|---|---|---|
| $QWN$ | $aL,bG$ | $(r_0,0),(r_0,r_0)$ |
| $NW'J_0M$ | $aL,bG$ | $(0,d),(d-c,d),(-c,0)$ |
| $QKMI_0$ | $bV,aY$ | $(d,0),(d,b),(0,b)$ |
| $KNM$ | $aV,bY$ | $(a,0),(0,a)$ |
| $I_0J_0U$ | $aV,bY$ | $(c-a,0),(0,c-a)$ |

Add $WT_fR_*W'$. Its length along $L$ is $b^2-ar_0=(2b-c)a+(b-a)b$ with both coefficients positive. Its length along $G$ is $ab$. Use the two orientations of the short-leg grid in the corresponding strips. These formulas follow from the three vector identities in §2. In particular $U-J_0=-c(c-a)L$ and $R_*-J_0=(b^2+a(c-a))L$. All row polygons have positive area and their edges follow the indicated grid including its tile diagonals. Their directed boundaries together with the parallelogram sum to the required boundary, using the collinearities $Q,W,T_f$, $W,N,W'$, $Q,K,N$, $J_0,M,I_0$ and $R_*,W',J_0,U$.

Orienting all pieces counterclockwise, the segment cancellations in §§2–3 give exactly the target boundary. Taking winding numbers off the edges shows multiplicity one inside and zero outside. Closure gives coverage, with disjoint interiors. The area ratio gives the count in the theorem.

## 4. Finding the steps

Use the usual parametrization with the larger leg listed second here,
$$
 (a,b,c)=(v(2u+v),u^2-v^2,u^2+uv+v^2)/g .
$$
This follows by substituting the reduced ratio $(b+c)/a=u/v$ in the norm equation and removing the common factor $g$. For positive $n,j$ with $n\equiv j\bmod g$ let
$$
 (R,s,t)=\big(vn+(u+v)j,\ un-vj,\ uj-vn\big)/g .
$$
These are integers satisfying $bR-as=ct$. The totals (1) follow by linearity from the following sums.

| $h$ | $\sum n$ | $\sum j$ |
|---|---|---|
| 3 | $u+2v$ | $u-4v$ |
| 2 | $v$ | $u-3v$ |

**At three**, $b>4a$ forces $u>8v$. Use $2v$ copies of $(4,1)$ and $u-6v$ of $(1,1)$. Both give positive $s,t$ with $s\le b$ and $R\le a$ since $4u-v\le u^2-v^2$ and $u+5v\le 2uv+v^2$. All depths are one.

**At two**, $b>2a$ gives $u>4v$. Use $v$ pairs with $n=1$. Choose $j$ in nonincreasing order, congruent to 1 modulo $g$, distributed as equally as possible with the required total. This works since $g\mid(u-4v)$ and the mean $u/v-3$ is greater than one. The largest $j$ is strictly less than $u/v$ since the spread is at most three. Hence $0<s\le b$ and $t>0$.

Use $D_{\max}=1$ for F1, 3 for the direct F4 construction. The assumption $u\le B_{D_{\max}}$ ensures $j\le 2D_{\max}v-1$ by the mean and rounding in the prescribed residue. If $u\ge D_{\max}v^2$, then
$$
 v+(u+v)(2D_{\max}v-1)\le D_{\max}v(2u+v).
$$
Otherwise $j<u/v<D_{\max}v$ gives the same upper bound on $v+(u+v)j$. Thus $R\le D_{\max}a$. For each move use starting depth $D=\lceil R/a\rceil$, taking the next such depth for $E$, and $E=1$ on the last move. The depths are nonincreasing, so $0<r=R-(D-E)a\le Ea$.

**Room for the strips.** In both schedules the decrement of $P_x$ with the change in depth removed is $Rc-tb>0$. The sum of these decrements equals $a(hb-c)$ by (1). Hence at any depth $D$ one has $P_x\ge -(D-1)ac$. This suffices for F1. For the direct F4 case $P'_y\le P_{f,y}$ gives $\ell(P'_y)\le-2ac$, which allows all three depths. This finishes the construction.

## 5. What stops the unit extension

The same end and a terminal depth $D_f\ge1$ would need the final anchor at height $b(h(a+b)-(1+D_f)c)$. At $h=1$ this is strictly negative. Changing the number of moves or their widths while keeping nondecreasing heights cannot repair this obstruction. Other ends or differently oriented layouts are still possible.

[check.py](check.py) constructs exact integer-coordinate polygons after multiplying positions by $c$. It checks lengths, grid edges, containment, separating axes and total area on the examples. The schedule sweep and the expansion of the 11,880-tile example are checks of the general formulas.

[easy]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/group2-f4/PROOF.md
[f2]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/F2.md
[attach]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/square-class-tails.md#appendix-a-every-integer-tails-for-all-norm-rows

Two further controls from the adversarial review are included. [independent.py](independent.py) reconstructs the formulas separately and checks cancellation of the directed boundaries, also shuffling the steps at scale three. [tile_boundary.py](tile_boundary.py) checks this cancellation at the individual tile level for five finite examples. All three scripts should be run with assertions enabled.
