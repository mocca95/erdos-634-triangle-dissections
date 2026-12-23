# A rigidity obstruction for the theta target

Working proof for review. The phase method adapts Paliy's [FIBERS](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/FIBERS.md) and [THETA_LEAF](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/THETA_LEAF.md). The argument below proves a necessary condition, not an unrestricted nonexistence theorem.

Let $f\ge3$ and $t\ge1$ be integers, and put $e=f-1$, $b=f^2-e^2=e+f$, $a=ef$, $c=f^2$. Put $z=\exp(i\delta)$ with $2\cos\delta=e/f$, $w=z^{-1}$. The theta triangle at scale $t$ has vertices
$$
 X=0,\qquad Y=teb,\qquad O=tfbz.
$$
It requires $bt^2$ tiles of sides $a,b,c$, with angles $\alpha=\pi-2\delta,\ \beta=3\delta-\pi,\ \gamma=\pi-\delta$ opposite those sides. The boundary of each tile, traversed counterclockwise, is up to cyclic shift of one of the forms
$$
 A_j:\ \sigma(cw^j,aw^{j+3},bw^{j+2}),\qquad
 B_j:\ \sigma(aw^j,cw^{j+3},bw^{j+1})
$$
for $\sigma=\pm1$. Indeed the directions propagate across common segments, and these two forms describe the two hands. The exponents are unique since $2\cos\delta$ is rational and nonintegral and hence $\delta/\pi$ is irrational.

## Hypotheses and result

Use one additive phase modulo $b$, setting the phase at $X$ to zero. A whole edge of length $\ell$ along $\sigma w^j$ adds $\sigma\ell/f^2$ modulo $b$. Thus the positive steps are $+1,-1,0$ for $c,a,b$, respectively. Call a $b$ edge paired if the opposite tile has the very same whole $b$ edge and the same hand, so they make a parallelogram. Consider the following two restrictions.

1. Every unpaired $b$ edge has phase zero. Reflection in the symmetry axis preserves this condition, since it sends each oriented edge vector $v$ to $-\bar v$, negating its phase increment, and exchanges the zero-phase corners $X,Y$.
2. All lower exponents $j$ are in $\{-3,-2,-1\}$, or this holds after reflection of the target.

**Theorem.** Under restriction 1, $t\ge b$. If the lower exponents belong to any three consecutive indices, then $t>b$ without restriction 1. In particular restriction 2 alone suffices.

A way to guarantee restriction 1 is to require all component cosets in Paliy's free-product tree to be terminal at the common exterior label, with the three side owners kept separate. The proof only needs the single-phase condition stated above. For $19^3$, the parameters $e=9,f=10,t=19$ are covered by the obstruction if at most six consecutive exponents occur among all undirected edge directions.

## 1. Phase conservation and the equality case

The phase rule is consistent on every face by the two lists. On an internal maximal straight block both whole-edge banks give equal total steps by equality of directed length. Give each breakpoint the cumulative step on its bank, which agrees at common breakpoints, and subdivide edges by differences. The boundary of every tile still sums to zero, so integration in the disk gives consistent phases. All target corners have phase zero since each side length is divisible by $b$.

For each fixed $j$, draw an arrow for every tile at that lower exponent, from the common phase of its $b$ endpoints to its $\beta$ phase along its lower edge. The upper edge has the reverse endpoint measure. At each physical exponent $j$ the total endpoint measure vanishes, by cancellation between banks and the zero measures of the exterior and of every $b$ edge. Thus if $D_j$ is the endpoint measure of the arrows, $D_j-D_{j-3}=0$. Finite support gives $D_j=0$.

Write $P_r,Q_r$ for the numbers of arrows starting at phase $r$ and stepping by $+1,-1$ at index $j$. Under restriction 1, $P_r=Q_r$ for $r\ne0$, by pairing. Also $P_r-Q_{r+1}=J_j$ is constant by $D_j=0$. Consequently the number $n_j$ of tiles of this index satisfies
$$
 n_j=b^2|J_j|+2b\min(P_0,Q_0).
$$
For $J_j\ge0$, one has $P_0=Q_0+bJ_j$ and $Q_r=P_r=Q_0+(b-r)J_j$ for $1\le r<b$. The negative case exchanges the steps and reverses the phases.

Let $A_j,B_j$ also denote the signed numbers of those hands at $j$, summed with weight $\sigma$. Thus $A_j-B_j=bJ_j$. For an indeterminate $x$ sum the oriented boundary lengths signed according to $w^k$ and weighted by $x^k$. Cancellation on every internal line gives
$$
 (f-ex+fx^2)\sum_j x^j[(f+ex)A_j+(e+fx)B_j]
 =-tb x^{-1}(f-ex+fx^2).
$$
The right side comes from the three exterior vectors $teb,-tfbw,-tfbw^{-1}$. Cancel and put $x=-1$ to get $\sum_j(-1)^jJ_j=t$. Thus $bt^2\ge b^2t$, proving the first assertion.

Now take $t=b$. Equality forces $(-1)^jJ_j\ge0$ at every index and $\min(P_0,Q_0)=0$. Write $d_i=(-1)^iw^i$. Every $b$ edge at phase zero is traversed in direction $+d_i$ by its tile. In the same tile the $c$ edge is traversed along its positive $d$ direction and the $a$ edge along its negative $d$ direction. This follows directly by checking the two lists, since at zero the lower step has sign $(-1)^j$. In particular two phase-zero $b$ edges cannot pair. Every nonzero-phase $b$ edge pairs by restriction 1.

## 1a. Eliminating the phase assumption for three consecutive lower indices

Assume only that the lower exponents all belong to an interval $[m,m+2]$ of integers. In this section we shall derive $t\ge b$ and prove that equality implies restriction 1. This will allow §§2–5 to be applied with only restriction 2.

As in Paliy, join all tiles with an $a$ or $c$ edge on the same straight internal block (both banks included), and separately join those with such an edge on each whole exterior side. These joins preserve the lower index modulo three and therefore preserve the index exactly in the present interval. Call the resulting connected components owners. Each exterior side has an owner. Otherwise its entire word would consist of $b$ edges, each contributing a $\gamma$ corner. No such corner fits at the ends and no two fit at a straight junction.

Replace the additive phase by the free product of cyclic factors of order $b$, one factor per owner. The $a,c$ increments are as before in their owner's factor, by right multiplication. The $b$ increment is trivial. On a given block all increments are in one factor, so the same integration argument applies. The exterior corners have identity label, denoted $1$. All true corners of tiles of one owner lie in one left coset of its factor, including all breakpoints on its owned blocks.

The bipartite graph of labels and factor cosets with membership edges is a tree by free-product normal form. Its subgraph on occupied cosets and labels of true corners is connected. Each whole edge joins its endpoint labels through its tile coset, and the graph of whole edges is connected since along either bank every endpoint connects to a common block end. Root this subtree at $1$. Each owner has an attachment label toward the root. Give the labels in that owner's coset coordinates $0,\ldots,b-1$ starting at this attachment. At any coordinate $r\ne0$ take the union $T_r$ of all descendant owners attached through that label, including their descendants, and write $S_r$ for the sum in that union of the signed currents $(-1)^jJ$ defined below. Empty unions have current zero.

Fix an owner $F$ of lower index $j$. For this owner alone the lower-side arrows of §1 have zero endpoint measure, by cancellation on the blocks of exponent $j$ that it owns. A $b$ side on the block has equal endpoint labels, and no upper edge of another lower index is parallel to a lower edge under the three-index restriction. Thus the local counts satisfy $P_r-Q_{r+1}=J$ and the signed hand counts on all of $F$ satisfy $A-B=bJ$. Write $A_r,B_r$ for those signed counts restricted to $b$ edges at coordinate $r$, so $P_r-Q_r=A_r-B_r$.

**Transmission identity.** At every $r\ne0$,
$$
 (-1)^j(A_r-B_r)=-b S_r.                                      \tag{2}
$$

To see this sum the oriented boundaries in $T_r$, recording signed lengths in the $w$ directions and dividing lengths by $b$. Call the polynomial $H$ and its coefficients $H_i$. The only uncancelled terms are at exponents $j,j+1,j+2,j+3$. Moreover
$$
 H_{j+1}=-B_r,\qquad H_{j+2}=-A_r .
$$
Here are details of this boundary assertion. If a block has an $a,c$ owner, every $b$ edge there has its endpoint label in that owner's coset. If an internal block has only $b$ edges, they align one by one. Thus any transfer across the cut separating $T_r$ from its complement takes place at the attachment label through $F$; any other component incident to that label is in $T_r$. The descendants have no exterior $a,c$ side. Treat an exterior bank as a formal word of oppositely directed $b$ steps based at label $1$; in particular this word is outside the cut. For a block owned by $F$, the resulting transfers can only be in its axis directions $j,j+3$. For a block owned inside $T_r$, any outside real contribution is a $b$ edge of $F$ based at $r$. For a block with only $b$ edges the same conclusion follows by pairing across the two banks. If two edges of $F$ at $r$ pair with each other, they transfer nothing and cancel in $A_r$ or $B_r$ because the lower index and $b$ exponent fix the hand. Conversely every $b$ edge of $F$ at $r$ is accounted for in these identities, since it lies on a line of class different from its own. It cannot be on an exterior side owned outside the cut: the only outside owner incident to $r$ is $F$.

By the two lists $H=(f-ex+fx^2)C$, with $C(-1)=S_r$ since $f-e=1$. The extremal exponents of this product show $C=x^j(u+vx)$ for some $u,v$, allowing both to vanish. Consequently $H_{j+1}-H_{j+2}=b(v-u)$, proving (2).

To bound the cost fix $\epsilon=\pm1$. Reverse local phase and interchange arrow directions if $\epsilon(-1)^j=-1$, so that in the new coordinates $J'=\epsilon(-1)^j J$. Write $P',Q'$ and $S'_s$ in the resulting order. Explicitly, in the reversed case $P'_s=Q_{-s}$, $Q'_s=P_{-s}$, $S'_s=S_{-s}$, with indices modulo $b$. For $s\ne0$ we have $P'_s-Q'_s=-\epsilon b S'_s$. Summing the recurrence $P'_s-Q'_{s+1}=J'$ gives the exact identity
$$
 |F|=b^2 J'+2b Q'_0+2\epsilon b\sum_{s=1}^{b-1}s S'_s.
$$
Indeed $Q'_s=Q'_0+(b-s)J'-\sum_{i=s}^{b-1}(P'_i-Q'_i)$ for $s\ge1$.

Induct on the tree. Each nonempty descendant union $T_s$ has cost at least $b^2 |S'_s|$, using the two choices of $\epsilon$ and summing over its immediate owner subtrees. Since $0<s<b$, this implies
$$
 |T_s|+2\epsilon b s S'_s \ge \epsilon b^2 S'_s,
$$
strictly if $T_s$ is nonempty, including when $S'_s=0$. Hence the complete owner subtree has cost at least $\epsilon b^2$ times its signed current, strictly if it has descendants. The signed current summed over the root branches is $t$ by §1's exterior polynomial identity, which used no phase assumption. This proves $t\ge b$.

Equality makes every occupied coset incident to $1$. At any other label a $b$ edge has neither an exterior bank nor a block owner of another class. Its opposite edge must therefore be an exactly matching $b$ edge of the same owner, and hence the same hand. Projecting the factors back to the single additive phase proves restriction 1.

## 2. A directed graph of phase-zero edges

At a phase-zero vertex every $\alpha$ or $\gamma$ angle has the signs just found. Color the outward rays by the signs of $d_i$. In counterclockwise order through a tile angle an $\alpha$ changes $+$ to $-$, a $\gamma$ preserves the sign, and a $\beta$ preserves the sign even for a tile with nonzero $b$ phase. The last assertion holds because in either list the $a,c$ traversal signs with respect to the $d$ directions are opposite.

Thus an interior full vertex at phase zero contains no $\alpha$. A straight vertex, on the exterior or at a T, contains at most one. For a sector of angle $m\pi$, irrationality implies that the angle counts $(p,q,r)$ in the order $\alpha,\beta,\gamma$ satisfy
$$
 (p,q,r)=(3m-2r,2m-r,r).
$$
Hence every phase-zero straight sector has one of each, and a full vertex has $3\gamma+\beta$. A base corner has $\alpha+\beta$, and the apex one $\alpha$. Summing $D_j=0$ at zero gives exactly as many $\alpha$ as $\beta$ corners at that phase. Consequently there is precisely one interior full vertex at phase zero, say $E$.

Draw all zero-phase $b$ edges, directed from their $\alpha$ endpoint to their $\gamma$ endpoint. No such edge straddles a zero-phase vertex in its relative interior. Indeed positions of true endpoints on a fixed block measure the phase by directed distance divided by $f^2$ from the common start, and two positions of phase zero differ by a multiple of $b$. The graph has three sources at $X,Y,O$, one sink with three incoming edges at $E$, and every other vertex has one entering and one leaving edge. At $E$ all three $\gamma$ corners have the same hand since the rays have a common sign there.

For an edge of hand $A$ with $b$ exponent $i$ attach the class $i\bmod 3$. For hand $B$ of exponent $i$ attach the class $i-1\bmod3$. This class is constant along each directed path. To verify it, count exponents of the rays through $\alpha,\beta,\gamma$ in counterclockwise order. They increase by $2,-3,1$ respectively. For instance at $\alpha$ with starting ray of exponent $n$, the $b$ ray has exponent $n+2$ in hand $A$ and $n$ in hand $B$, hence the same class $n-1$ either way. At $\gamma$ starting at $n$, the $b$ exponent is $n$ in hand $A$ and $n+1$ in hand $B$, giving class $n$. Between the starts of $\alpha$ and $\gamma$ in a straight sector the possible $\beta$ contributes zero modulo three, so the two classes agree.

The three source classes are $-1,0,1$ for $X,Y,O$ respectively. Indeed the starting rays through the target sectors are $1,-w,-w^{-1}$ and $\beta$ contributes zero modulo three.

## 3. Two staircases

Apply restriction 2, choosing the indicated reflection first. In units of $b$ the directed graph has the following steps. Subscripts in this table are lower exponents.

| Source class | Hand $A$ step | Hand $B$ step |
|---|---|---|
| $X$ | $z$ from $A_{-3}$ | $1$ from $B_{-1}$ |
| $Y$ | $-1$ from $A_{-2}$ | $z^2$ from $B_{-3}$ |
| $O$ | $w$ from $A_{-1}$ | $-z$ from $B_{-2}$ |

Each pair of steps is nonparallel, so there is no directed cycle. There are exactly three paths, one from each corner to $E$. Use coordinates $(x,y)$ for $b(x+yz)$. Since $z^2=-1+(e/f)z$ and $w=e/f-z$, equating the coordinates of $E$ in the three paths gives
$$
 E=(ek,eh),\qquad
 \#(z)=eh,\quad \#(z^2)=fh,\quad
 \#(1)=ek,\quad \#(w)=fk
$$
for positive integers $h,k$. Positivity follows because $E$ is interior. The steps at the sink are either all in the $A$ column or all in the $B$ column.

Let $F$ comprise all tiles of index $-3$. Its phase-zero $b$ edges are the $eh$ steps $z$ and $fh$ steps $z^2$. Therefore $n_{-3}=b^2h$ by the equality formulas in §1. Similarly the tiles $G$ of index $-1$ number $b^2k$.

For $F$, change to the oblique coordinate basis $p=f,\ q=-fz^3$, with origin $X$. Its two positively upward slants are
$$
 bz=-ep+fq,\qquad bz^2=-fp+eq.
$$
All $a,c$ sides are parallel to these coordinate axes. The only possible exposed sides of $F$ other than the two chains of slants are horizontal. Indeed no other index has an $a,c$ direction in common with $F$, no $b$ edge has exponent $-3$, and no exterior side has that exponent. Paired $b$ edges are internal to $F$. No zero-phase $b$ edge can be internal to $F$, even on a proper subinterval. Indeed a tile of that index across it could only contribute another $b$ edge. A nonzero-phase one is already paired, while two zero-phase edges overlapping in positive length cannot straddle a zero-phase endpoint and cannot coincide with opposite orientations.

Consequently, in these coordinates $F$ at each generic height $0<y<H=efh$ is a single interval from the $X$ slant chain to the $Y$ slant chain. The first is traversed downward on the oriented tile boundary, the second upward. These are the only two boundary crossings. No part of positive area is outside this height range. Horizontal steps of the $X$ and $Y$ paths move their respective ends inward as the height increases. Write $W$ for the width between the limiting points at the top. Exactly one of these two paths ends horizontally at $E$ by the two columns of the table. If that final run has length $r$ in steps, then $W=br/f$.

All paired tiles of $F$ form axis-parallel rectangles of sizes $e\times f$ or $f\times e$. Remove the unpaired half-cells along the slants. For depth $u$ measured down from the top, the remaining width, away from integer depths, is
$$
 R(u)=W+f\lfloor u/e\rfloor-e(1+\lfloor u/f\rfloor)
          + (b/f)\,C(u).                                      \tag{1}
$$
Here $C(u)$ counts the horizontal steps at heights strictly between $H-u$ and $H$, excluding steps at the very top. To see the formula, each left slant has coordinate change $(-e,f)$ upward, with the half-cell on its right. Removing that triangle places the vertical cutoff at the lower endpoint's horizontal coordinate. For the right slants $(-f,e)$, the cutoff is at the upper endpoint's coordinate. This gives (1), including the $-e$ term at the top. Jumps in $C$ from the $X$ path occur at multiples of $f$, and those from the $Y$ path at multiples of $e$.

Exactly the same argument applies to $G$ with $h$ replaced by $k$, the path $Y$ replaced by $O$, and horizontal steps $1,-1$ replaced by $z,-z$. Indeed reflection $v\mapsto z\bar v$ exchanges $1$ and $z$, and $w$ and $z^2$. After reflection the outer horizontal length is $tfb$ instead of $teb$, which does not enter (1).

## 4. The width at the top

We show that $W\ge eb$ for $F$, and likewise for $G$. Formula (1) gives $W-e$ as a width tiled by rectangles of integral width at the top, hence $W$ is integral. Thus $f\mid r$ and $W=bm$ for some positive integer $m=r/f$.

Suppose $m<e$. We first show there is no horizontal step on the $X$ path at depth $fi$ with $1\le i<e$ in $F$. If the $X$ path ends with $z$, its last run is the top horizontal run of $G$. The length of that run is divisible by $f$ by the same integrality argument in $G$. Thus the first inward shift going down in $F$ is at depth at least $f^2$.

Otherwise the $X$ path ends with $1$, in a run of $r=fm$ steps. The preceding $z$ run, if present, has length divisible by $f$. In fact it is a horizontal shift in $G$ at depth $fr$. This lies below the top, and $e\nmid fr$ since $m<e$. It cannot be the bottom, whose depth is a multiple of $e$. No simultaneous shift from the $O$ path is possible there. Hence the jump of the last term of (1) in $G$ is integral, forcing the run length to be divisible by $f$. Again there is no shift of the indicated kind. This argument is symmetric for the two regions.

Now $R(u)$ is a sum of widths of rectangles active at depth $u$. Every rectangle starts at a depth in the semigroup $e\mathbb N_0+f\mathbb N_0$. Indeed at a new start either the width jumps, at a multiple of $e$ or $f$, or another rectangle must end there. Induction over the finitely many events proves the assertion. At depth $fi$ for $1\le i<e$, no rectangle of height $e$ can end, since $fi$ has no expression in that semigroup using any $e$ term.

At depth zero the counts $V,H'$ of rectangles of sizes $e\times f$ and $f\times e$ obey
$$
 eV+fH'=bm-e=e(m-1)+fm.
$$
Since $m<e$ the only nonnegative solution is $V=m-1,H'=m$. At each depth $fi$, $1\le i\le m$, the width drops by $e$ by (1) and the absence of the shifts just proved. Only rectangles of height $f$ can end there. The number of new rectangles of height $f$ is therefore at most the number ending minus one. The number ending at $fi$ is precisely the number starting at $f(i-1)$. Iterating from $m-1$ yields a negative count at $fm$, a contradiction. This proves the claimed width bound.

## 5. Contradiction

Before removing the half-cells, the width in $F$ at depth $u$ is at least
$$
 W+(f/e-e/f)u.
$$
Indeed the two slants contribute the indicated linear change and every horizontal shift widens the interval on going down. In these coordinates the tile area is $ef/2$. Integrating the bound to $H=efh$ yields
$$
 b^2h=n_{-3}\ge 2Wh+bh^2\ge bh(2e+h).
$$
Since $b=2e+1$ we get $h=1$. The argument in $G$ gives $k=1$. But the $X$ path then contains just $e$ steps of each type, while its last run is a top run in one of the two regions and must have length divisible by $f>e$. This contradiction proves the theorem.

## 6. The outer placement of three indices

It remains to consider $j\in\{-1,0,1\}$. This will prove strict $t>b$ for **any** three consecutive lower indices. Indeed the three exterior exponents $-1,0,1$ must belong to the six available directions since every exterior side has an $a,c$ owner. The four possible placements are the two just considered and their reflections, since reflection across the symmetry axis sends a lower index $j$ to $-j-3$.

Use §§1a–2. The new path table is

| Source | Hand $A$ step | Hand $B$ step |
|---|---|---|
| $X$ | $-w^2$ from $A_0$ | $1$ from $B_{-1}$ |
| $Y$ | $w^3$ from $A_1$ | $-w$ from $B_0$ |
| $O$ | $w$ from $A_{-1}$ | $w^2$ from $B_1$ |

There are again no cycles. In what follows the symbol $H_j$ denotes the region covered by index $j$. All three are nonempty because the exterior directions must have owners. The positive integer $h=-J_1$ gives $n_1=b^2 h$. Since exponent $4$ is exposed neither to $b$ edges nor to the exterior, $e A_1+f B_1=0$. Thus the $Y$ path has $fh$ steps $w^3$ and the $O$ path has $eh$ steps $w^2$. The $X$ path has at least one step $1$. Indeed the coefficient of $x^{-1}$ in the cancelled polynomial identity in §1 gives $f A_{-1}+e B_{-1}=-tb$. With $J_{-1}=-k$ this yields $B_{-1}=fk-t\ge0$, which cannot vanish since $t=2f-1$. These signed counts represent the indicated numbers of steps because at nonzero phase the hands cancel, and at zero all signs in one hand agree.

**The first width estimate.** In $H_1$ take origin $O$ and axes $p=fw, q=-fw^4$. Its $O$ and $Y$ paths have respective slants $bw^2=-ep+fq$ and $bw^3=-fp+eq$, while the other steps are horizontal inward movements. The only other boundary is horizontal, by the absence of exponent $4$ among the $b$ and exterior directions. Thus the exact width formula (1) holds, with the $O$ path playing the role of the $X$ path. Its top horizontal run has length $r=fm$ by integrality.

Here we verify the auxiliary integrality needed to repeat §4. Use $p'=-fw^2,q'=fz$ with origin $E$ for $H_{-1}$ and **reverse** the $X$ and $O$ paths. The two slants are respectively
$$
 -b=-fp'+eq',\qquad -bw=-ep'+fq'.
$$
The remaining steps move horizontally left on the reversed $X$ path and right on the reversed $O$ path. The only possible exposed direction besides these paths is the $q'$ direction on the exterior $XO$, since no $b$ edge has exponent $-1$. In particular exposed internal intervals parallel to $p'$ are opposite unpaired $b$ edges of exponent $2$, precisely the steps $-w^2$ and $w^2$ on the $X$ and $O$ paths. The reversed $X$ path reaches $X$ at a positive height $D$ which is a multiple of $e$. Above this height the left wall is the straight side $XO$. The reversed $O$ path rises to height $D+bt$, since $O-X=btq'$. Therefore $H_{-1}$ has a single interval on every generic slice between height zero and $D+bt$. At the bottom exactly one of the two reversed paths starts horizontally. This run's length is divisible by $f$: after removing the first half-cells the limiting strip width is the physical run length in $p'$ units minus $e$, hence integral. Also any horizontal run of the reversed $O$ path at height $y$ with $0<y<D+bt$ and $e\nmid y$ has length divisible by $f$. Indeed there is no horizontal shift of the other path there, and the half-cell corrections jump by integers only. The width change after removal must be integral.

If the $O$ path ends with $w^2$, its last run is the preceding bottom run in $H_{-1}$, so it has length at least $f$. Otherwise it ends with $w$ of length $r=fm$. For $m<e$ the preceding $w^2$ run lies at height $fr$ in $H_{-1}$, not divisible by $e$. In particular this is below $D+bt$ if positive and such a run exists, since the total rise of the reversed $O$ path is itself $D+bt$ and any terminal horizontal run at the outer corner $O$ would go along $w^2$, which is not an exterior ray there. More directly, at $O$ the single $\alpha$ tile uses a $b$ side on one of the exterior rays and only $w$ is available in its path. Thus again the $w^2$ run has length at least $f$. This proves the absence of $O$ horizontal shifts at depths $fi$, $1\le i<e$, in (1) for $H_1$ when $m<e$. The rest of §§4–5 now gives $m\ge e$ and $h=1$.

**The short final strip.** The $O$ path has only $e$ steps $w^2$ and so cannot end with that type, since its last run would have length divisible by $f$. Consequently all three paths end in column $A$. The final run on $X$ has at least $f$ steps $-w^2$, by the bottom integrality in $H_{-1}$. On $Y$ there are exactly $f$ steps $w^3$. They form one final run because any horizontal shift at intermediate height would have made the area inequality in §5 strict for $H_1$. There is at least one step $-w$ before this run.

In fact the number of $-w$ steps equals $e(t-k)-fh$. To see this compare the constant and linear coefficients in the cancelled identity of §1, obtaining $(f A_0+e B_0)/b=t-k$ and $(e A_0+f B_0)/b=h$, hence $B_0=fh-e(t-k)$. At $h=1$ this cannot vanish since $e\nmid f$.

Finally use $p''=-f, q''=fw^3$ with origin $Y$ for $H_0$. The $X$ slants are $-bw^2=-fp''+eq''$ and the $Y$ slants are $-bw=-ep''+fq''$. All its other boundary segments are horizontal or on the final $Y$ run, which is parallel to $q''$ and has height $b$. Thus at the top the two chains meet at $E$ with no horizontal segment. Measure depth $u$ down from $E$. Up to depth just past $b=e+f$ there is no horizontal shift, since the final $X$ run has height at least $ef>b$. The left wall remains vertical for the first $b$ units, then the first left half-cell begins. Removing all half-cells, the width near the top is therefore
$$
 R_0(u)=f\lfloor u/e\rfloor-e\,\mathbf 1_{u>b}
$$
for nonintegral $0<u<b+\varepsilon$ with sufficiently small $\varepsilon>0$. This is impossible. The width at depths below $e$ is zero. At $e$ one rectangle of width $f$ and height $e$ must start, since $e\nmid f$. No rectangle starts at $f$ since $e<f<2e$ and the first rectangle continues there. No rectangle of height $f$ or $e$ can therefore end at $b$, as the respective start depths would be $e$ and $f$. This contradicts the downward jump there, and completes the proof.

## 7. Counting actual directions

**Corollary.** For $f\ge3$ and $t\le 2f-1$, every tiling of the prescribed theta triangle requires at least seven distinct undirected edge directions.

Let $J$ be the set of occupied lower indices. Every exterior side requires a $c$ edge. Otherwise all edges on that side have one $\gamma$ corner, impossible since the ends exclude $\gamma$ and each junction accommodates at most one. Thus $J$ meets all three classes modulo three. The $a,c$ directions alone are $J\cup(J+3)$, of size at least $|J|+3$ by considering the largest index in each class. If there are at most six directions, $J$ has exactly one member in each class and there are no other directions outside that union. Hence
$$
 J=\{-1-s_{-1},-s_0,1-s_1\},\qquad s_i\in\{0,3\}.
$$
If $s_i=0$, a $c$ edge on exterior direction $i$ requires the $b$ direction $i+2$, and if $s_i=3$ it requires $i-2$. In particular $s_{-1}=3$ requires $-3$ present, forcing $s_0=3$, and $s_0=3$ requires $-2$ present, forcing $s_1=3$. Thus $s_{-1}\le s_0\le s_1$, so $J$ is consecutive. Sections 1–6 give the contradiction.
