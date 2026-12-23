# Strict inequality in the three-index double-angle case

Local working proof. We use the three-index phase argument in the companion note and adapt the two-staircase idea from the theta case. The component and signed-direction framework comes from [Paliy, DOUBLE_THREE](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/DOUBLE_THREE.md).

Take coprime $u<v<2u$ and write $d=v-u$, $L=u+v$, $a=u^2$, $c=uv$, $b=dL=v^2-u^2$. The target of positive integral scale $g$ has vertices
$$
 X=0,\qquad Y=gvb,\qquad O=gubz,\qquad z=\exp(i\alpha),\quad 2\cos\alpha=v/u.
$$
Write $J=z^{-1}$ and $I=z^{-2}$. The tile has sides $a,b,c$, with opposite angles $\alpha,\beta=\pi-3\alpha,\gamma=2\alpha$. Use the following counterclockwise lists, where $\sigma=\pm1$.
$$
 A_j:\ \sigma(bz^{j+2},-az^j,-cz^{j+3}),\qquad
 B_j:\ \sigma(bz^{j+1},-cz^j,-az^{j+3}).
$$
The integer $j$ is the lower index. In the unified three-index notation, the present $u,v$ correspond to its $v,u$ respectively. All coordinates in the argument below are physical unless a basis is specified.

**Theorem.** If the tiles use at most three distinct lower indices, then
$$
 g>\frac{u+v}{v-u}.
$$
For the double-angle candidate for $19^3$, this excludes every tiling with at most three lower indices. There is no assumption of edge-to-edge incidence.

## 1. Input from phase conservation

The three-index estimate gives $g\ge L/d$. Suppose equality. For clarity we list the exact equality facts used here. On a whole edge of length $\ell$ along $\epsilon z^i$, the additive phase changes by $-\epsilon\ell/u^2$ modulo $L$, starting at phase zero at $X$. Call an edge of length $b$ a zero edge if its endpoints have phase zero.

* The three exterior corners have phase zero. Every nonzero-phase $b$ edge is paired exactly with the same hand and lower index in a half-turn, making a parallelogram.
* For zero edges the corresponding tile has $\sigma=(-1)^j$ for $A_j$ and $\sigma=-(-1)^j$ for $B_j$. If $D_i=(-1)^iz^i$, the $b,c$ sides of that tile are traversed in positive $D$ directions and its $a$ side in a negative $D$ direction.
* If $r_j$ tiles at index $j$ have zero edges, the total number of tiles there is $L r_j$. Indeed the phase recurrence at equality gives $r_j=L|J_j|$ and $n_j=L^2|J_j|$.
* The total count of true $\alpha$ corners at phase zero equals the count of true $\beta$ corners there. This is the lower-edge endpoint balance summed across indices at zero. The initial points of the lower arcs are $b$ endpoints, one per tile, and their terminal points are the $\beta$ corners.

These are the only global phase facts required below. Equality entails $d\mid L$, so coprimality implies $d=1$ or $2$.

## 2. Three paths

Color each outward ray by its sign relative to $D_i$. In counterclockwise order at a phase-zero vertex, a true $\alpha$ angle changes $+$ to $-$, and each true $\gamma$ or $\beta$ preserves the sign. For $\beta$ this holds even if the $b$ edge of that tile has nonzero phase, since the traversal signs on $a,c$ are opposite.

Thus an interior full vertex at phase zero has no $\alpha$, and a straight sector of true corners on a side or at a T-junction has at most one. Since $\alpha/\pi$ is irrational, a sector of size $m\pi$ has $m$ angles $\beta$ and satisfies $\#\alpha+2\#\gamma=3m$. Each straight sector therefore has one of each angle. Each full interior vertex has three $\gamma$ and two $\beta$. The target angles at $X,Y,O$ are filled by $\alpha,\alpha,\alpha+\beta$, respectively. By the last count in §1 there is exactly one interior full vertex of phase zero, denoted $P$.

Direct each zero edge from its $\alpha$ to its $\gamma$ endpoint. Use just its actual endpoints for the graph, even if a vertex of other tiles lies strictly inside the edge. Then $X,Y,O$ have one outgoing edge each, $P$ has three incoming edges, and each remaining vertex of the graph has one entering and one leaving edge. All three tiles at the sink supplying $\gamma$ have the same hand, as the rays around it have one sign. In fact at $\gamma$ the outgoing boundary ray is the negative $a$ ray for $A$ and the positive $b$ ray for $B$.

For a zero edge of exponent $i$, assign class $i\pmod3$ for hand $A$ or $i-1\pmod3$ for hand $B$. The class is constant along paths. Through the three angles $\alpha,\beta,\gamma$ in counterclockwise order the ray exponents change by $1,-3,2$ respectively, ignoring ray signs. At an $\alpha$ angle starting at exponent $s$, the $b$ exponent is $s$ for $A$ and $s+1$ for $B$, giving class $s$. At $\gamma$ it is $s+2$ for $A$ and $s$ for $B$, giving class $s+2$. These classes agree at a straight sector containing one of each, regardless of the position of $\beta$. The source classes at $X,Y,O$ are respectively $0,-1,1$.

Each exterior side has a $c$ edge, by the usual count of $\gamma$ endpoints. Each edge other than $c$ contributes one, neither end of the side can receive one, and no junction receives two. Consequently the three active indices consist of one from each pair
$$
 \{-4,-1\},\qquad\{-3,0\},\qquad\{-2,1\},
$$
using the exterior exponents $-1,0,1$. Reflection exchanging $X,Y$ replaces $j$ by $-j-3$. Up to reflection, the two nonconsecutive triples are $(-4,-3,1)$ and $(-4,-2,0)$. At $X$ the outgoing edge is either $A_{-2}$ or $B_0$ since it is on a side in direction $1$ or $z$. At $Y$ the outgoing edge is either $A_{-3}$ or $B_{-1}$, on a side in direction $-J$ or $-1$. These requirements exclude the two triples, respectively.

The table gives the two remaining cases, up to reflection. Entries are directed steps in units of $b$. For $A_j$ the step is $D_{j+2}$, for $B_j$ it is $-D_{j+1}$.

| Lower indices | Source | $A$ step | $B$ step |
|---|---|---|---|
| $-3,-2,-1$ | $X$ | $1$ | $-I$ |
| | $Y$ | $-J$ | $-1$ |
| | $O$ | $-z$ | $J$ |
| $-4,-3,-2$ | $X$ | $1$ | $-I$ |
| | $Y$ | $-J$ | $z^{-3}$ |
| | $O$ | $I$ | $J$ |

Each class has two nonparallel step directions, so there is no cycle. The zero edges therefore consist of exactly three paths from the indicated corners to $P$. The common hand at $P$ implies that the three final steps belong to the same column.

## 3. A staircase estimate

We isolate the calculation used for an extreme lower index. Let $K$ be a unit direction, and suppose two sources, left and right in that order, lie on a line parallel to $K$. Their paths to $P$ have steps
$$
 \text{left}:\quad bK,\ -bIK,\qquad
 \text{right}:\quad -bK,\ -bJK.
$$
A reflected copy of this setup is also allowed. Exactly one of the final steps is horizontal, meaning parallel to $K$. Suppose all the slanted steps are precisely the zero edges of one index $F$, and its other exposed edges are horizontal. Work in the basis $p=uK, q=-uKz^{-3}$ based at the left source. Then
$$
 -bIK=-up+vq,\qquad -bJK=-vp+uq.
$$
All $a,c$ edges of $F$ are parallel to these axes. Paired tiles form rectangles $u\times v$ or $v\times u$. The unpaired tiles are the corresponding half-rectangles with their hypotenuses on the two paths. These hypotenuses are completely exposed in the union of the $F$ tiles. The only other parallel edges of this index are $b$ edges, and on the opposite bank a paired one is already matched while a zero-phase one would have the wrong traversal sign. Write $H$ for the vertical coordinate of $P$. The two slant counts are $uh,vh$ with integer $h>0$ since $H=uvh$, the sources have equal initial height, and $P$ is interior. Thus §1 gives
$$
 n_F=L^2h.
$$

At generic heights between $0$ and $H$ the union of the $F$ tiles is one interval from the left to the right path. Indeed the only nonhorizontal exposed sides are the slants, one crossing from each path. The orientation of the $F$ boundaries is downward on the left slants and upward on the right, with reversal if the basis is reflected. Outside this height range there are no crossings and hence no area. Write $W$ for the limiting width from below at $H$. If the last horizontal run contains $r$ steps, then $W=br/u$.

Remove the two sets of unpaired half-rectangles. At a noninteger depth $x$ down from $H$ the total width of the remaining rectangles equals
$$
 R(x)=W+v\lfloor x/u\rfloor-u(1+\lfloor x/v\rfloor)+(b/u)C(x). \tag{1}
$$
Here $C(x)$ counts horizontal steps of the paths strictly between heights $H-x$ and $H$. This follows by cutting off each slant triangle at its vertical side. The left cutoff is at the lower end of that slant, the right at the upper end. The width increases by each horizontal displacement when read from the top down. In particular $W-u$ is an integer, so $u\mid r$ and $W=bm$ for an integer $m>0$.

Assume additionally that each run of left slant steps has length divisible by $u$. This precludes horizontal steps of the left path at depths $vi$ for $1\le i<u$. Horizontal steps of the right path occur only at depths divisible by $u$, hence never at those depths either.

We claim $dm\ge u$. Otherwise the numbers $V,B$ of rectangles of widths $u,v$ at depth zero satisfy
$$
 uV+vB=bm-u=u(dm-1)+vdm.
$$
The only nonnegative solution is $V=dm-1,B=dm$, since $dm<u<v$. Every rectangle starts at a depth in the semigroup $u\mathbb N_0+v\mathbb N_0$, by induction over the event depths. Indeed a start without any end is a jump of (1), and every end lies one height $u$ or $v$ after an earlier start. At depth $vi$ with $1\le i<u$ a rectangle of height $u$ cannot end, since $vi$ has no expression in that semigroup with a positive $u$ coefficient. At each $vi$, $1\le i\le dm$, formula (1) drops by $u$. Hence the number of new rectangles of height $v$ is at most the number ending minus one. The number ending is exactly the number starting at $v(i-1)$. Iterating from $dm-1$ gives a negative count, impossible.

Before removing the half-rectangles the width at depth $x$ is at least $W+(v/u-u/v)x$. Integrating to $uvh$, with tile area $uv/2$ in these coordinates, gives
$$
 L^2h=n_F\ge 2Wh+bh^2\ge bh(2\lceil u/d\rceil+h).
$$
For $d=2$, $u$ is odd and $L/d=u+1$, which makes the inequality impossible. For $d=1$ we have $L=2u+1$. The only possibility is
$$
 h=1,\quad W=ub,\quad r=u^2. \tag{2}
$$
Equality in the integral also implies that neither path makes any horizontal step at a height strictly between $0$ and $H$.

## 4. A width observation for the other indices

For an index $D$, take axes parallel to its two directions $z^j,z^{j+3}$ of its $a,c$ sides in units of $u$. For any axis direction in this basis, the total signed length of exposed axis-parallel segments of $D$ on each fixed line, measured in these coordinates, is integral. Indeed all paired tiles are rectangles of integral sides $u,v$, and the remaining single tiles have integral horizontal and vertical legs. Cancellation of internal edges preserves the signed length on every line separately.

To identify these lengths, sum the oriented boundaries in the index. On one of its axes no other index has an $a,c$ edge. Thus, by total boundary cancellation, the signed length is the corresponding exterior length minus the signed sum of the zero edges of other indices on this line. All paired $b$ edges cancel on the line. In particular, if a run of $r$ steps is the sole such run on a nonexterior line, then $br/u$ is integral and $u\mid r$.

## 5. Middle triple

For $(-3,-2,-1)$ use §3 first with sources $X,Y$, $K=1$, and $F=-3$. The index has no exposure parallel to $z^{-3}$ since no other tile has a $b$ edge of that exponent and no exterior side is parallel. Its zero edges are precisely the $-I$ and $-J$ steps. The left $-I$ runs are on distinct lines parallel to $I$, since the intervening $1$ steps move strictly across these lines. They are the only zero edges in that direction. Apply §4 to $D=-2$ to conclude each such run has length divisible by $u$.

For $F=-1$ use the reflected setup with sources $O,Y$ and horizontal direction $J$. The isometry on vectors $w\mapsto J\bar w$ sends the first staircase directions to these. The left slants are $-z$, the right slants $-1$. There is no exposure at exponent $2$. The $-z$ runs are on distinct lines and the only zero edges of this direction. Apply §4 again with $D=-2$. The possible exterior contribution on the line $XO$ is $gub/u=gb$, integral, so the same divisibility holds there.

By (2) both staircases have right slant count $v$, and both require a final horizontal run of $u^2$ steps. The $Y$ path has exactly $v$ steps of each type, since each type is a right slant in one staircase. Its last run is the top horizontal run in the other. This is impossible since $v<2u\le u^2$.

## 6. Outer triple

For $(-4,-3,-2)$ take sources $Y,O$, $K=-J$, $F=-4$. The slants are $z^{-3},I$ respectively and the missing exposure is at exponent $-4$. The $z^{-3}$ runs of $Y$ are on distinct lines and no other zero edges have that direction. Apply §4 with $D=-3$ to obtain the run divisibility required by §3.

By (2) the $O$ path has precisely $v$ steps of type $I$. They form a single run because no horizontal steps occur at intermediate heights. If the run is not terminal, it is followed by precisely $u^2$ steps of type $J$, the top run.

Use §4 with $D=-2$ in the basis $p=-uI,q=uz$. In these coordinates
$$
 b=-up+vq,\qquad bJ=-vp+uq.
$$
The horizontal line of the $I$ run of $O$ lies at depth zero below $P$ if that run is terminal, and otherwise at depth $u^3$. In the second case it cannot contain a $-I$ run from $X$, since all their depths are divisible by $v$ and $v\nmid u^3$. In the first case $O$ ends in hand $A$ and $X$ ends with the hand-$A$ step $1$ of positive height, so no $-I$ run occurs at depth zero either. No exterior line is parallel to $I$. Consequently §4 forces $u\mid v$, contradicting coprimality. This concludes the proof.
