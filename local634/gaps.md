# A wider hypothesis for the current estimate

Keep the notation and the owner tree of [the current argument](current.md). The notion of a cut is from Paliy's [AXIS_CLUSTERS §1](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/AXIS_CLUSTERS.md), applied here to the tree with factor order $L$. In each owner $F$ the set of occupied lower indices is a full progression $m,m+3,\ldots,M$, since a join changes the index by zero or three.

**Proposition.** Suppose for each owner $F$ and each $j,j+3$ in its progression there is no lower index $j+1$ or $j+2$ among its strict descendants. Then $dt\ge L$. At equality there are exactly three owners, all incident to the root, and the zero-phase sign and tile counts of [the current argument](current.md) apply separately at every index. This does not assume that every owner has a single lower index.

The lower-edge arrows balance separately at each index: within the owner the endpoint measures at $j$ and $j-3$ agree by block cancellation, and finite support makes each zero. The same signed currents and boundary polynomial apply with summation over all indices of each owner. For any collection of tiles $V$ consisting of whole index groups of owners, write $S(V)$ for the sum of their signed currents and $H_V=(v-ux+vx^2)C_V$ for their boundary polynomial as in [the current argument](current.md). The identity $C_V(-1)=S(V)$ holds without requiring $V$ to be a whole subtree.

Cut the integer line at the midpoints of the gaps $(j,j+3)$ of $F$. Assign to each $j$ the interval $I_j$ containing it, including the two unbounded tails. The hypothesis means that indices of strict descendants are either at $m$ or below it, at $M$ or above it, or exactly one of the intervening owner indices. For the subtree rooted at $F$ let $V_j$ consist of its tiles of lower indices in $I_j$. Write $T(F)$ for the whole subtree. We prove by induction that
$$
 |T(F)|\ge L^2\sum_j|S(V_j)|.                                      \tag{1}
$$

At a nonzero phase $r$ of $F$ let $T_r$ be the descendant union, and put $T_{r,j}=T_r\cap V_j$. By the cut hypothesis $H_{T_{r,j}}$ is supported in $[j,j+3]$. Indeed an interior group has only lower index $j$. For the left tail its highest possible exponent is $m+3$ and no exponent below $m$ is possible after summation, since the total boundary of $T_r$ has none there and no other part contributes below $m$. The right tail is similar. In the case $m=M$ both restrictions follow from the ordinary branch boundary. The support statement for the total boundary holds by exactly the transfer argument in [the current argument](current.md), since the cut faces only $F$.

At $j+1,j+2$ only $T_{r,j}$ can contribute. Its coefficients there are the negatives of the signed $B,A$ counts of $F$ at $r$ and index $j$. Thus [the current argument](current.md)'s proof gives
$$
 (-1)^j(A^F_{j,r}-B^F_{j,r})=-L S(T_{r,j}).
$$

For an immediate child $G$ at $r$, let $m',M'$ be its index extremes. Group its signed currents by the intervals of its own progression, as on the right of (1). If $G$ spans both sides of some parent cut, it must have the same residue class and have both parent indices around that cut. Indeed it is a progression of step three and contains no index in the open gap. The parent cut is therefore also a child cut.

If all indices of $G$ lie on a single side of the parent cut $(j,j+3)$, then the total signed current of the child subtree on the other side is zero. To see it, the full boundary of a single child subtree is supported in $[m',M'+3]$, since every external interaction passes through $G$. No strict descendant of $G$ can interact with the complement except at its own parent label inside the subtree. If $M'\le j$, the right part of this subtree has lower indices at least $j+3$. Its boundary polynomial vanishes above $j+3$ because neither the full boundary nor the left part contributes above that point. It also vanishes below $j+3$. A polynomial divisible by $v-ux+vx^2$ supported at one exponent is zero. The opposite situation with $m'\ge j+3$ is symmetric.

Consequently, in assigning each child group to the parent interval containing its child index, the signed current accounted for in every parent interval is exactly the required one. This follows by considering cumulative sums up to each parent cut. The cuts within the child progression are child cuts, and the other parent cuts discard only zero total signed current. Summation over the children and the triangle inequality give
$$
 |T_r|\ge L^2\sum_j |S(T_{r,j})|.
$$

At each $j$ choose $\eta_j=\pm1$ with $\eta_j S(V_j)=|S(V_j)|$. Set $s_{r,j}=r$ if $\eta_j(-1)^j=1$ and $s_{r,j}=L-r$ otherwise. The cost identity of [the current argument](current.md) separately at each index gives
$$
 |F|\ge L^2\sum_j \eta_j(-1)^j J^F_j+
 2L\sum_{r\ne0}\sum_j\eta_j s_{r,j} S(T_{r,j}).
$$
Adding the descendant costs proves (1), since
$$
 L^2|S|+2L\eta s S\ge L^2\eta S\qquad(0<s<L).
$$
The inequality is strict if any such $S$ is nonzero. A nonempty descendant union with all grouped currents zero also gives strictness by its positive cost.

Summing the root branches gives $dt\ge L$. At equality all owners are incident to the root and every index is in the positive equality case of the cost bound. Each owner must therefore have an exterior side by summing $vdL|J^F_j|$ over its indices, exactly as with a single index. This leaves precisely three owners.
