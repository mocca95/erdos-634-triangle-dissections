# A stronger junction bound from component perimeters and directed paths

Tony Montero Canete · 23 December 2026 · Partial result on [Erdős 634](https://erdosproblemaday.com/problem/634)

Take integers $e\ge9$, $f=e+1$, $b=e+f$, $D=f$ in theta and $D=e$ in double angle. The target has equal sides $b^2D$ and base $b^2(b-D)$. The tiles have sides $a=eD,b,c=fD$. There would be $b^3$ tiles. Use the angles and signs in [the earlier bound](../../round7/junctions.md). A T-junction is a vertex of a tile strictly inside an edge of another tile.

**Theorem.** In either family, the number $T$ of distinct interior T-junctions satisfies
$$
 T\ge T_0+2e,\qquad T_0=(2b-4-D)b+3(Df-b+2).
$$
In particular this gives **723** in theta and **712** in double angle at $b=19$. By [the same reduction of Paliy](../../round7/relaxation.md), any dissection realizing $p^3$ for prime $p\equiv19\pmod {24}$ requires at least $(9p^2-22p+17)/4$ such junctions. This is a necessary condition, not an existence decision.

## 1. Consequences of a small excess

Suppose $T-T_0<2e$. Use the [block convention and length decomposition](../../round7/junctions.md). The traversal of each tile is counterclockwise. On every interior block write the signed numbers of edges as
$$
 (A,B,C)=(-x+fy,Dx,-x-ey).
$$
The contribution of a block with $n$ total edges to $T$ is $n-2$. Its excess over $Dx-(b-2)y$ is nonnegative. In particular $x\ge0$ on every block since $x<0$ would cost at least $2D$. On a block carrying a non-$b$ edge let $h$ count its negative $b$ edges. Then
$$
 n-2\ge Dx-(b-2)y+2h.
$$
Indeed the number of $b$ edges is $Dx+2h$. The number of other edges is at least $b|y|$ if $y\ne0$, at least $2x$ if $y=0,x>0$, and at least two if $x=y=0$. Hence the sum of $h$ over all these blocks is at most $e-1$.

For an exterior side of direction index $i=-1,0,1$, let $A_i^*,C_i^*$ count edges of the indicated lengths. Put
$$
 r_i=(C_i^*-A_i^*)/b,\qquad W_i=A_i^*+fr_i,\qquad K=Df-b+2 .
$$
Thus the non-$b$ length on the side is $bD W_i$. Its excess contribution is $DA_i^*+K(r_i-1)$ by [the earlier proof](../../round7/junctions.md), which also shows this is nonnegative. If $r_i\ge2$ then $K\ge2e$, impossible. If $r_i=1$ the cost is $D(W_i-f)$. If $r_i\le0$ it is $D(W_i-f)+(b-2)(1-r_i)$. Thus
$$
 W_i\le f+\eta_i,\qquad \eta_i\in\{0,1\},\qquad
 \sum_{i=-1}^1\eta_i\le1.                                           \tag{1}
$$
Indeed the sum of all the indicated exterior and block excesses is $T-T_0$.

## 2. Component counts

Use [the owner and label tree](../../current.md), developed from Paliy's component method. The unoriented directions are indexed by powers of $w$ in that note, with $2\cos\delta=(b-D)/D$ and $w=\exp(-i\delta)$ in theta, $w=\exp(i\delta)$ in double angle. Positive directed vectors point along $d_i=(-w)^i$. The lower index $j$ of a tile means that its two non-$b$ sides have indices $j,j+3$.

An owner joins all tiles with non-$b$ edges on the same interior block or the same exterior side, taking connected components. Thus an owner has one residue class of lower indices modulo three. Recall the following facts from the tree construction.

* All true tile vertices of an owner lie in its factor coset of order $b$. Every $b$ edge has equal labels at both ends. On a block with non-$b$ edges all true breakpoints lie in the owning coset. Exterior owners have cosets through the root, the identity label.
* A terminal owner $F$ meets the rest of the tree only at its attachment label. Use local coordinates modulo $b$, with that label at zero. At other labels every $b$ edge pairs across its full length with a tile of the same hand and index after a half-turn. Indeed a different non-$b$ owner or a different partner owner there would contradict terminality. Among indices in one residue class the $b$ direction fixes both hand and index.

For a fixed owner let $U_j$ denote the signed count of tiles at index $j$ with $c$ at $j$, and $V_j$ the signed count with $c$ at $j+3$. Use the sign on $c$, also the sign on $b$. Define
$$
 J_j=(U_j+V_j)/b,\qquad \rho_j=U_j-eJ_j,\qquad \tau_j=V_j-eJ_j.
$$
Thus $\rho_j+\tau_j=J_j$. The signed length contributions on the lower and upper axes, divided by $bD$, are $\rho_j,\tau_j$ respectively, by $fU_j-eV_j=b\rho_j$ and $fV_j-eU_j=b\tau_j$.

Here are details on the use of phase conservation with **several** indices in a single owner. At each $j$ take the arrows on the lower edges, traversed from their $b$ endpoint to the opposite angle. Their net endpoint measure (on labels) equals that for $j-3$, by bank cancellation along exponent $j$ and the zero endpoint measure of every $b$ edge. The exterior side contributes zero because its ends have the same label. By finite support these measures all vanish. Thus with $P_s,Q_s$ the counts of positive and negative departures at phase $s$ at this index, one has $P_s-Q_{s+1}$ constant. Here phase is reversed for odd $j$, making the positive step correspond to the positive traversal sign on $c$ by the two lists in [the current proof](../../current.md). Consequently the constant is $J_j\in\mathbb Z$.

When the owner is terminal, $P_s=Q_s$ away from zero by pairing. Thus $P_0-Q_0=bJ_j$, and $P_s=Q_s=Q_0+(b-s)J_j$ for $0<s<b$. In particular, if $N_j$ counts tiles at this index and $M_j$ counts those with $b$ endpoints at the attachment, then
$$
 N_j=b M_j=b^2|J_j|+2b\min(P_0,Q_0).                              \tag{2}
$$

## 3. No two terminal owners away from the root

Let $F$ be any terminal owner not incident to the root, possibly with several lower indices. On blocks with non-$b$ owner $F$, count all $b$ edges, and let $h_F$ count the negative ones. All these blocks are interior. Signed length cancellation gives
$$
 \rho_i+\tau_{i-3}=-x_i^F,\qquad x_i^F\ge0,                         \tag{3}
$$
where $x_i^F$ is the sum of the block values $x$ on this axis. Write $N=\sum_j N_j$, $J=\sum_jJ_j$. Then $\sum_i x_i^F=-J\le N/b^2$ by (2). The number of $b$ edges on these blocks is $-DJ+2h_F$.

The perimeter of the union of the $N$ tiles is at most
$$
 N+b(-DJ+2h_F)\le N(1+D/b)+2bh_F.
$$
Indeed exposed $b$ edges of the owner occur only at the attachment and contribute at most $b\sum M_j=N$. Every exposed piece of a non-$b$ side faces part of one of the counted $b$ edges on owned blocks.

The tile area is $efb\sin\delta/2\ge ebD\sin\delta/2$ (correcting the earlier equality for double angle), by the sine rule or the determinant in [the orientation lists](../../current.md). The plane isoperimetric inequality, also valid for finite polygonal unions, therefore gives
$$
 \sqrt{Cz}\le qz+2h_F/b^2,
 \quad z=N/b^3,\quad C=2\pi eD\sin\delta/b^2,\quad q=1+D/b .          \tag{4}
$$
We have $2/b^2\le z\le1$ by (2) and $2h_F\le b-3$. The following loose constants will be useful.

| | Lower bound on $\sqrt C$ | Upper bound on $q+(b-3)/b^2$ |
|---|---:|---:|
| theta | 1.13 | 1.571 |
| double angle | 1.08 | 1.519 |

For the first column use $\pi>3.14$, $e/b\ge9/19$, and in theta $D/b>1/2$, $\sin\delta>\sqrt3/2$, in double angle $\sin\delta\ge\sqrt{56}/9$. For the second, the expressions $3/2+3/(2b)-3/b^2$ and $3/2+1/(2b)-3/b^2$ decrease for $b\ge19$.

Every such owner has $z>2/5$. Indeed the strict reverse of (4) holds at $z=2/b^2$ since $1.08\sqrt2\,b>2q+b-3$, and at $z=2/5$ since $1.08\sqrt{2/5}>(1+10/19)(2/5)+1/19$. Use concavity between them.

If two such owners existed, write $z_1,z_2$ for the two fractions and $s=z_1+z_2\le1$. Both $z_i/s$ are in $[2/5,3/5]$. Hence
$$
 \sqrt C\,(\sqrt{2/5}+\sqrt{3/5})\sqrt{s}\le qs+(b-3)/b^2
$$
by summing (4) and using the single total budget for $h_F$. This fails at $s=1$ by the table, and also at $s=4/5$ by the same bounds. Concavity excludes the whole range.

## 4. Excluding a sole terminal descendant

If any nonroot owner exists, take one farthest from the root. At its attachment only it and its parent occur, since there cannot be two nonroot terminal owners. If both owners have the same residue class, there are no $b$ edges on the child's owned blocks since the parent has none in that class. Hence $J=0$ by (3).

For different residue classes choose the one of $U,V$ whose $b$ directions have the residue class of the parent's axes. For this choice the signed count at each index is at least $-(e-1)$. Indeed away from the attachment there is exact pairing. At the attachment, in the chosen directions the parent cannot supply $b$ edges. Pairs in blocks with only $b$ edges therefore cancel within the child, since the exponent specifies both the hand and the index in that owner. Exterior signs are positive. All remaining negative contributions together number at most $e-1$ by §1. We do not infer a sign at a single label from the net sign of an entire block.

Suppose $U_j\ge-(e-1)$ for every $j$. Starting from the left in (3) we get $\rho_j\le0$, hence $eJ_j=U_j-\rho_j\ge-(e-1)$. Since $J_j$ is integral, $J_j\ge0$. This gives $\tau_j=J_j-\rho_j\ge0$ and continues the induction. For $V_j\ge-(e-1)$ work from the right, interchanging $\rho$ and $\tau$. Thus $J=0$ by (3) here as well. In either case the first perimeter estimate now gives $\sqrt{Cz}\le z+(b-3)/b^2$, impossible on $[2/b^2,1]$ by concavity and the endpoint bounds. This proves that every owner is incident to the root.

## 5. The remaining indices

All owners are terminal with attachment at the identity. Sum $U_j,V_j,J_j,\rho_j,\tau_j$ over owners at each lower index. The [boundary polynomial](../../current.md) yields
$$
 \rho_i+\tau_{i-1}=b\,\mathbf1_{i=-1}.                            \tag{5}
$$
In detail, in that proof $C_T(X)=-bX^{-1}$ for the whole tiling at this scale. Its coefficient at $i$, multiplied by $(-1)^i$, equals the left side in (5). Indeed in theta the signs give $A_j=(-1)^jU_j$, $B_j=-(-1)^j V_j$ in the hand notation there. For double angle interchange $U,V$ in those formulas and use $\epsilon=-1$.

Thus $\sum J_j=b$. The total population $b^3$ in (2) forces equality in the absolute value and minimum estimates for each owner and each index. Every tile with its $b$ endpoints at the identity has positive traversal sign on $b$. Every other $b$ edge pairs in full with a half-turn of the same hand and index. In particular $U_j,V_j$ count precisely the two types of $b$ edges at the identity, and $J_j>0$ exactly on occupied indices. An edge of scalar phase zero is an identity edge since every coset through the root maps bijectively to the scalar phase.

Let $x_i$ be the sum of the values $x$ on all interior blocks at exponent $i$. Comparing the non-$b$ lengths on each line direction and then using (5) gives, for the three exterior exponents,
$$
 0\le x_i=W_i-\rho_i-\tau_{i-3}
 =W_i-b+J_{i-2}+J_{i-1}
 \le J_{i-2}+J_{i-1}-e+\eta_i.                                 \tag{6}
$$
Indeed $\rho_i-\rho_{i-1}=b\mathbf1_{i=-1}-J_{i-1}$. In particular
$$
 \rho_i=b\mathbf1_{i\ge-1}-\sum_{j<i}J_j.
$$
Since $J_i=0$ implies $\rho_i=0$, the occupied indices are consecutive. Write
$$
 (h,g,k,l)=(J_{-3},J_{-2},J_{-1},J_0),\qquad
 n=\sum_{j<-3}J_j,\quad m=\sum_{j>0}J_j .
$$
Here $h$ is a new variable. From (6),
$$
 h+g\ge e-1,\qquad k+l\ge e-1,\qquad n+m\le2.                   \tag{7}
$$
Thus the support lies in $[-5,2]$, and $h,l\le e+2$.

## 6. Mandatory exterior portions of the three paths

We use the directed graph of [theta §2](../../theta.md) and [double angle §2](../../double.md). The hypotheses just proved give its angle counts. Briefly, at phase zero each straight sector of true corners has one $\alpha,\beta,\gamma$ each. Every full vertex there has three $\gamma$, no $\alpha$, and one or two $\beta$ respectively. Balancing the total $\alpha$ and $\beta$ counts by the lower-edge endpoint measures gives a single full vertex. Direct each phase-zero $b$ edge from its $\alpha$ end to its $\gamma$ end. There are three sources at the corners, the unique full vertex as sink, and indegree and outdegree one everywhere else.

Classify these edges by hand A or B of the orientation lists. Let $a_j',b_j'$ denote their counts at index $j$. For clarity the directed steps below are expressed in units of $b$.

| | $(a_j',b_j')$ | A step | B step |
|---|---|---|---|
| theta | $(U_j,V_j)$ | $-d_{j+2}$ | $d_{j+1}$ |
| double angle | $(V_j,U_j)$ | $d_{j+2}$ | $-d_{j+1}$ |

Give an A step class $j+2$ modulo three and a B step class $j$ modulo three. The class is constant along each directed path by the angle check in those proofs. For $i=-1,0,1$ let $r$ be the next element in cyclic order $-1,0,1,-1$. The source of class $i$ is the common corner of the sides of exponents $i,r$. The two directions available along those sides, pointing away from this source, are A at $j=i-2$ and B at $j=r-1$. Their angular separation is $\delta$ for $i=-1,0$ and $\pi-2\delta$ for $i=1$.

All steps within each class lie in an open semicircle, precluding cycles. To see this and keep track of the signs, set $\beta=|3\delta-\pi|$. Steps of the same hand at indices differing by three differ by a rotation of $-\beta$ when the index increases. The two directions from the source just specified are at relative angle $\delta$ for $i=-1,0$, with B counterclockwise from A in double angle and clockwise in theta. For $i=1$ the separation is instead $\pi-2\delta$ with the same sense. In the support $[-5,2]$ each of the two reference directions can be shifted by at most $\beta$ either way within its class and hand. Here $\pi/4<\delta<2\pi/5$ by the cosine bounds. Therefore $\beta<\pi/2$, and in fact $\beta<\pi/12$ since $\sin\beta=(b/D^2)\sin\delta\le19/81$. Both source angles are between $\pi/5$ and $\pi/2$. Thus all steps of each class belong to its single path.

In exponent $i$ exactly $Dx_i$ identity $b$ edges are interior. Indeed nonidentity edges cancel in pairs and identity edges all have positive sign. Consequently the class $i$ path has at least
$$
 M=a'_{i-2}-Dx_i,\qquad N=b'_{r-1}-Dx_r                            \tag{8}
$$
exterior steps on the two indicated sides, respectively.

For a supporting line of the target the inward component of a step $v$ is $\operatorname{Im}(v/d_j)$ when the line has exponent $j$. Negative components can occur only from the entries in the next table. Each such step has negative component of absolute value $\sin\beta$. A dash means no such step.

| family | class $i$ | negative toward line $i$ | negative toward line $r$ |
|---|---:|---|---|
| theta | $-1$ | — | B at 2 |
| theta | $0$ | A at $-5$ | — |
| theta | $1$ | A at $-4$ | B at 1 |
| double angle | $-1$ | A at 0 | B at $-4$ |
| double angle | $0$ | A at 1 | B at $-3$ |
| double angle | $1$ | A at 2 | B at $-5$ |

Indeed relative to its own line a step must rotate outward by $\beta$ to give a negative entry, and even a rotation by $\beta$ toward the other side cannot pass that other side. The table follows by shifting each reference index by three as permitted in $[-5,2]$.

Write $L_i,L_r$ for the sums of the magnitudes of the negative components along this path toward these lines. Let $\omega$ be the angle between the two directions from the source. **It is impossible** to have both $M\sin\omega>L_r$ and $N\sin\omega>L_i$. Otherwise both exterior sets are nonempty. If the last exterior step on side $i$ precedes the last on side $r$, the path would have advanced at least $M\sin\omega$ away from line $r$ from steps on side $i$ alone, too far to return to that line. Reverse the roles for the other order.

## 7. Applying the restriction

Associate to classes $-1,0,1$ the numbers $g,k,\max(h,l)$, respectively. Suppose the number for a class is at most $e-4$. In theta (8) gives $M,N\ge3f-b=e+2$. In double angle the bounds are $M,N\ge3e$ for classes $-1,0$ and $M,N\ge3e-b=e-1$ for class 1. To verify these statements, substitute the upper bound (6) in (8). For example in class $-1$ one gets
$$
 \begin{array}{c|cc}
 & M\text{ at least}& N\text{ at least}\\ \hline
 \text{theta} & f(e-g-\eta_{-1})-h-n & f(e-g-\eta_0)-k-l-m\\
 \text{double} & e(e-g-\eta_{-1})+h+n & e(e-g-\eta_0)+k+l+m .
 \end{array}
$$
Class 0 exchanges left and right, interchanging $h,l$ and $g,k$ and $n,m$, swapping $\eta_{-1},\eta_1$ and reversing the two columns. For class 1 the two lower bounds in theta are $f(e-l-\eta_1)+l+m$ and $f(e-h-\eta_{-1})+h+n$. In double angle they are $e(e-l-\eta_1)-l-m$ and $e(e-h-\eta_{-1})-h-n$.

Every negative entry of §6 at an index outside $[-3,0]$ has multiplicity at most $2f$, by (7) and the formulas for $U,V,\rho$. Thus it costs at most $2fb/D^2$ in units of $\sin\delta$. For theta this is less than 4, whereas $\sin\omega/\sin\delta\ge e/f$. For double angle in class 1 it is less than 5, whereas $\sin\omega/\sin\delta=f/e$. In the other two double-angle classes, A at 0 and B at $-3$ have counts $V_0=el-m$ and $U_{-3}=eh-n$ respectively. Hence every negative entry in either class costs at most
$$
 e(e+2)b/e^2 < 3e,
$$
and $\sin\omega=\sin\delta$. In every case the two strict inequalities ruled out in §6 now hold.

Therefore $g,k,\max(h,l)$ are all at least $e-3$. If $h\ge e-3$ then $h+g\ge2e-6$ while $k+l\ge e-1$ by (7). Otherwise $k+l\ge2e-6$ and $h+g\ge e-1$. Both contradict $h+g+k+l\le2e+1$ for $e\ge9$. This proves the theorem.

## Finite checks

Run `python3 -B local634/round8/theta/check.py` from the repository root. The program checks the two tables of perimeter constants and adverse directions for $9\le e\le200$ by rational arithmetic, and exterior count triples at $e=9$. These regressions are auxiliary. The argument for unbounded $e$ is in the text.
