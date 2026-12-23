# A current bound for both isosceles families

The component construction comes from Denis Paliy's [BRANCH §1](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/BRANCH.md), [AXIS_CLUSTERS §1](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/AXIS_CLUSTERS.md), [FIBERS](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/FIBERS.md), [DOUBLE_THREE](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/DOUBLE_THREE.md) and [THETA_LEAF](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/THETA_LEAF.md). The additional step here relates a subtree's current to its parent's local imbalance.

## Conventions

Let $0<e<f$ be coprime integers, and $t$ a positive integer. Put $L=e+f$, $d=f-e$, $b=f^2-e^2=dL$. Use $(u,v)=(e,f)$ for theta and $(u,v)=(f,e)$ for double angle, with $f<2e$ required in the latter case. Write $\epsilon=\operatorname{sgn}(v-u)$, $2\cos\delta=u/v$ with $0<\delta<\pi/2$, and $w=\exp(-i\epsilon\delta)$. The target has vertices
$$
 X=0,\qquad Y=tbu,\qquad O=tbv\exp(i\delta).
$$
The tile has lengths $uv,v^2,b$. The area ratio is $bt^2$, by the determinants below. Since $u/v$ is rational and nonintegral, $\delta/\pi$ is irrational.

Every counterclockwise tile boundary is, up to cyclic order, of one of the forms
$$
 A_j:\ \sigma(\epsilon v^2w^j,\epsilon uvw^{j+3},bw^{j+2}),\qquad
 B_j:\ \sigma(\epsilon uvw^j,\epsilon v^2w^{j+3},bw^{j+1})
$$
with $\sigma=\pm1$. Indeed the lists close by $w+w^{-1}=u/v$. Their first two vectors have positive determinant $uvb\sin\delta$, since $\sin(3\delta)=-\epsilon b\sin(\delta)/v^2$. They give the two hands. Propagation across positive common edge segments from the boundary proves the asserted direction convention. The integer $j$ is the lower index, the smaller of the two exponents on the non-$b$ edges. A direction means an unoriented line, so it corresponds to an exponent, independently of the sign.

Every exterior side has a non-$b$ edge. In the theta case each $b$ edge has a corner $\pi-\delta$ which fits neither at the target corners nor twice in a straight angle. In the double-angle case each $b$ edge has one corner $2\delta$. Tile angles are $\delta,\pi-3\delta,2\delta$. In any straight sector their counts $(p,q,r)$ satisfy $q=1,p+2r=3$ by irrationality. Hence at most one $2\delta$ occurs. The two base corners $\delta$ and apex $\pi-2\delta$ permit none. Thus in either case an exterior side made entirely of $b$ edges would have more of these corners than junctions.

## Owners and statement

Cut every interior straight interface into whole-edge blocks at the endpoints common to its two banks. A block has two partitions into whole edges, possibly unequal. On each block join all tiles with a non-$b$ edge there, including tiles on the same bank. On each exterior side join the tiles having non-$b$ edges on that side. Call the resulting connected components owners. In one owner every lower index is congruent modulo three.

**Proposition.** Suppose each owner has just one lower index. Then
$$
 dt\ge L.
$$
At equality every unpaired $b$ edge has zero phase in the scalar convention below. For each lower index $j$ let $A_j,B_j$ denote the sums of signs in the respective hands and put $J_j=(A_j-B_j)/L$. Then
$$
 (-1)^jJ_j\ge0,\qquad n_j=L^2|J_j|,
$$
where $n_j$ is the number of tiles there. All zero-phase $b$ edges of hand $A_j$ have $\sigma=(-1)^j$, and those of $B_j$ have $\sigma=-(-1)^j$. A paired $b$ edge here means an exact whole-edge match of the same hand and opposite sign.

In particular the proposition applies if at most three lower indices occur. They must represent all three residue classes because of the three exterior exponents $-1,0,1$. At equality there must be exactly three owners and their lower indices must be consecutive, even without assuming three lower indices beforehand.

## Proof

Use the free product of cyclic factors of order $L$, one factor per owner. A whole directed edge of length $\ell$ along $\sigma w^i$ has step $\epsilon\sigma\ell/v^2$ modulo $L$ in its owner's factor, applied by right multiplication. This is well defined since $(v,L)=1$. Thus the $b$ edge has trivial step, and the steps in the displayed tile lists are $\sigma,-\sigma,0$, in the order $A_j$. They are $-\sigma,\sigma,0$ for $B_j$.

The steps close on every tile. On a given block all increments are in one factor and the bank totals agree by equality of directed length. Give each breakpoint the cumulative step on its bank from the common start, and subdivide edges by differences. The new steps still telescope on each whole edge, so integration in the disk gives consistent labels. The exterior corners have identity label $1$ because each whole side has length divisible by $L$. Projection to a single additive factor, identifying the generators, gives the scalar phase.

All tiles of one owner have their labels in one left coset of its factor. Every breakpoint on an owned block is in that coset as well. The graph of labels and factor cosets with membership edges is a tree by free-product normal form. Its subgraph on occupied cosets and labels of true corners is connected. Each whole edge joins its endpoint labels through its tile coset, and along either bank every endpoint connects to a common block end. In particular crossing a T-junction does not require the two banks to have identical subdivisions.

Root this subtree at $1$. Give each owner's coset coordinates $0,\dots,L-1$ with its attachment label toward the root at $0$. For an owner $F$ at index $j$, let $P_r,Q_r$ count the tiles of $F$ whose lower edge, followed counterclockwise from the $b$ phase to the opposite corner, steps forward or backward from coordinate $r$. Write $A_r^F,B_r^F$ for the signed hand counts at that coordinate, and $A^F,B^F$ for the respective totals. Then $P_r-Q_r=A_r^F-B_r^F$.

These lower-edge arrows have zero endpoint measure. Indeed the blocks of exponent $j$ carrying them have only $b$ edges and lower edges of $F$, by the one-index assumption on $F$. The whole banks telescope on labels, $b$ edges contribute zero, and an exterior side has equal endpoint labels. Hence $P_r-Q_{r+1}=J^F$ is constant and $A^F-B^F=LJ^F$. Call $(-1)^jJ^F$ the signed current of $F$.

For a union $T$ of owners let $H_T(x)$ sum the counterclockwise boundary lengths signed according to $w^i$, weighted by $x^i$ and divided by $b$. With $j(F)$ the index, the two lists give
$$
 H_T=(v-ux+vx^2)C_T,\qquad
 C_T=\frac{\epsilon}{b}\sum_{F\subset T}x^{j(F)}
 [(v+ux)A^F+(u+vx)B^F].
$$
Thus $C_T(-1)$ is exactly the total signed current $S(T)$, since $\epsilon(v-u)=d$. For the whole tiling the exterior gives $H=-tx^{-1}(v-ux+vx^2)$, so $S=t$.

### Transmission at a nonzero coordinate

At $r\ne0$ in the coset of $F$, take $T_r$ to be the union of all branches farther from the root through that label, excluding $F$, and put $S_r=S(T_r)$. Then
$$
 (-1)^j(A_r^F-B_r^F)=-L S_r.                               \tag{1}
$$

To see this, the only uncancelled terms of $H_{T_r}$ have exponents $j,j+1,j+2,j+3$. Its coefficients at $j+1,j+2$ are respectively $-B_r^F,-A_r^F$. Indeed any transfer between $T_r$ and its complement must occur at that attachment label through $F$. On a block with non-$b$ owner, all $b$ labels on it belong to the owner's coset, so if the owner is $F$ the transfers are along $j,j+3$. If the owner lies inside $T_r$ the outside contribution can only be $b$ edges of $F$ at $r$. On a block consisting of $b$ edges the edges align, and any pair both in $F$ cancels in $A_r^F$ or $B_r^F$ since $j$ and the $b$ exponent fix the hand. Conversely every $b$ edge of $F$ at $r$ is accounted for, since it is in a class different from the axes of $F$. A descendant owner cannot own an exterior side, and a $b$ edge of $F$ at $r$ cannot be on an exterior owned by another root branch since such a coset cannot contain $r$.

The extreme exponents of the product show $C_{T_r}=x^j(p+qx)$, allowing both coefficients to vanish. Consequently $A_r^F-B_r^F=L(q-p)$, proving (1).

### Summing the cost

Choose $\eta=\pm1$. Reverse local phase and interchange arrow directions if $\eta(-1)^j=-1$, so $J'=\eta(-1)^j J^F$. Write $P',Q',S',T'$ in the new order. Explicitly, in the reversed case $P'_s=Q_{-s}$, $Q'_s=P_{-s}$, $T'_s=T_{-s}$ and $S'_s=S_{-s}$ modulo $L$. At every $s\ne0$ the difference is $P'_s-Q'_s=-\eta L S'_s$. The recurrence $P'_s-Q'_{s+1}=J'$ yields the exact identity
$$
 |F|=L^2 J'+2L Q'_0+2\eta L\sum_{s=1}^{L-1}s S'_s.
$$
Indeed $Q'_s=Q'_0+(L-s)J'-\sum_{i=s}^{L-1}(P'_i-Q'_i)$ for $s\ge1$.

Induct on the tree. Each descendant union has cost at least $L^2|S'_s|$, using the two choices of $\eta$ and summing over its immediate owner subtrees. Since $0<s<L$, this implies
$$
 |T'_s|+2\eta Ls S'_s\ge \eta L^2 S'_s,
$$
strictly if $T'_s$ is nonempty, including when $S'_s=0$. Hence each full owner subtree costs at least $\eta L^2$ times its signed current, strictly if it has descendants. The signed current summed over the root branches is $t$, whence $bt^2\ge L^2t$, or $dt\ge L$.

At equality every occupied coset is incident to $1$, and $Q'_0=0$ in the formula for $\eta=1$. At a label other than $1$ a $b$ edge has neither an exterior bank nor a block owner of another class. Its opposite edge must therefore be an exactly matching $b$ edge of the same owner, and hence the same hand. Each occupied coset maps bijectively to the scalar phase, so the claimed zero-phase condition and signs follow. The cost and sign assertions for each index follow by summation over owners of that index.

### Three lower indices

At equality set $d_i=(-1)^iw^i$. Every phase-zero $b$ edge is traversed by its tile in the positive $d_i$ direction, and every other $b$ edge cancels with its exact opposite. For any one owner $F$, sum its signed non-$b$ lengths relative to the $d_i$ convention. The result is
$$
 \epsilon v(v-u)(-1)^j(A^F-B^F)=vdL|J^F|>0,
$$
where strict positivity follows from $|F|=L^2|J^F|$ at equality. But each internal block contributes nonpositively, since its non-$b$ edges all belong to this same owner and their sum is the negative of its $b$ terms. Thus every owner must own an exterior side. Since all three exterior sides require owners in different classes, there are exactly three owners.

There are at least three indices by exterior ownership. Suppose there are exactly three, with minimum $m$. Every non-$b$ direction is among those three indices and their translates by three. If $m=-1$ they must be $-1,0,1$. Otherwise $m<-1$ and the signed coefficient at $m$ in the total boundary vanishes, giving $vA_m+uB_m=0$. At equality $n_m=L^2|J_m|>0$, so both signed hand counts are nonzero. Their $b$ edges force non-$b$ directions $m+1,m+2$. Indeed at either exponent, if there were no non-$b$ edges then it could not be exterior. Interior $b$ edges cancel on that line; the two hands that could supply a given exponent from different indices would both have the same directed sign at phase zero, while nonzero-phase pairs cancel. This contradicts the nonzero signed contribution. Thus both $m+1$ and $m+2$ occur among non-$b$ directions, necessarily as lower indices. This proves consecutiveness.

Finally if $I$ is the set of occupied lower indices, the number of undirected edge directions is at least $|I\cup(I+3)|\ge |I|+3$, by the largest index in each residue class. Thus six or fewer edge directions suffice for the three-index conclusions.
