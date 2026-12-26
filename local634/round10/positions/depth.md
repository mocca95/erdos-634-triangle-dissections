# How far can a branch go at 6859?

Tony Montero Canete · Partial result on [Erdős 634](https://erdosproblemaday.com/problem/634)

Use the [tree of labels and owners](../../current.md) for either candidate at 6859. An owner incident to the root has depth zero. On the way to an owner of depth $h$ there are $h$ intervening nonidentity attachment labels. Write $r_i\in\{1,\ldots,18\}$ for each such label's coordinate in its **parent** owner, with zero at the parent's own attachment. Define
$$
 R=\sum_{i=1}^h\min(r_i,19-r_i).
$$
The *span* $w$ of the directions is the number of integers in the shortest interval containing every exponent of the edges, including any gaps.

**Theorem.** A realization has a nonterminal owner with at least two lower indices, nonzero total current $J$ and at most $361|J|$ tiles. The maximum depth is at least one. Its upper bound is **18 in theta and 19 in double angle**, regardless of the number of directions. With a span bound, the following limits on $R$ hold for every owner.

| Upper limit on $w$ | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Theta | 11 | 11 | 11 | 13 | 13 | 13 | 14 | 14 | 15 | 17 |
| Double angle | 14 | 14 | 14 | 16 | 17 | 17 | 18 | 20 | 20 | 23 |

For example at span at most nine, no chain contains two attachments both at cyclic distance at least eight. The bounds allow negative traversals at identity, multiple children and both hands.

## 1. A mixed owner with nonzero current

Measure populations in units of 19 tiles. Write $M$ for the population of a whole subtree and $S$ for the sum of currents in it. The current of an owner is the signed count of its short sides divided by 19, summing over all its indices. Use the [transfer identities](../../round9/tree/transfer.md). For the entire tree $M=19S=361$, and at least one nonterminal owner exists by the [root exclusions](../../round9/consequences.md). Every terminal subtree satisfies $M\ge19|S|$.

Choose a deepest nonterminal owner whose subtree satisfies $M\le19|S|$. There must be one, since otherwise summing over root owners gives strict inequality the other way. At every next forest through a nonzero label $i$ we have $M_i\ge19|S_i|$ by the choice and the triangle inequality. If $J$ is the owner's own current and $X$ its population alone, then
$$
 0<X=M-\sum M_i\le19|J|.
$$
If the owner has only one lower index, the transfer identities give $X=K-\sum(2r_i-19)Z_i$, $19S=B$ and $|Z_i|=|S_i|$. Here $K$ counts its short sides at its own attachment and $B$ counts them with signs. Hence $M\ge |B|+\sum (M_i-17|S_i|)>19|S|$, a contradiction. This proves the first assertion. In particular at least one of the indices of this mixed owner uses the transition between phases 9 and 10 by the endpoint recurrence.

## 2. A perimeter cost for each level

Work in units of the short length 19. Put $D=10$ in theta and $D=9$ in double angle, $2\cos\delta=(19-D)/D$, $t=45\sin\delta$. Each tile has area $t/19$. The target has area $361t$ and perimeter $P_*=19(19+D)$.

Extend the branch to a terminal owner. For each of the $h$ nonidentity labels on this path take the union $U$ of **all** the tiles in the forest beyond that label. These regions are nested. The number of short sides at this particular label is at least the perimeter of $U$. Indeed on any interior block with an axial owner the only exposed portions are covered by shorts from the opposite side of the tree cut. On an exterior side the axial owner is a root owner, so any exposed portions of the forest must again be shorts. On a short-only block an exposed side is itself a short. In all cases a transfer across the cut belongs to this label, by the coset tree. The counts at these different labels use disjoint tiles. Moreover **all** short sides counted at a deeper label belong to tiles of the present forest.

Here are explicit perimeter estimates for such a union of area $Mt$. Its population $M$ is an integer by transfer. It contains the connected terminal owner at the end of the branch. By [axial continuation](../area/README.md#1-continuing-an-axial-edge) this owner's hull has diameter at least
$$
 L=172D\cos(\beta/2)/19,\qquad \beta=|3\delta-\pi|.
$$
We can replace $L$ by any smaller positive lower bound. We may convexify each connected component of $U$, and merge and convexify intersecting hulls until they are disjoint. The total perimeter never increases, by the projection formula for connected unions. The total area never decreases, since the current union only grows. One hull still contains the specified terminal. Thus for the original perimeter $P$,
$$
 P\ge 2L,\qquad P\ge2\sqrt{\pi Mt}.
$$

For any lower bound $A\le Mt$ with $4A\le\pi L^2$, two further lower bounds are
$$
 P\ge\pi L/2+2A/L,\qquad
 P\ge\sqrt 2\big[(\pi/4+1/2)L+A/L\big].                     \tag{1}
$$
Indeed, place the diameter $d\ge L$ of the distinguished hull horizontally on $[-d/2,d/2]$. It has area $A_1$. For $s=d/2$ or $d/\sqrt 2$ integrate
$$
 x\,dy+\sqrt{s^2-x^2}\,|dx|\le s\,d\ell
$$
on its counterclockwise boundary. The first term integrates to $A_1$, and the second integrates to at least twice the integral of the square root over $[-d/2,d/2]$. This gives the two expressions in (1) with $d,A_1$. If $A_1<A$, the other hulls supply perimeter at least $2\sqrt{\pi(A-A_1)}\ge2(A-A_1)/d$. In both cases one may therefore use $A$ in place of $A_1$. Both expressions are increasing for $d\ge L$ under the stated condition.

We also use the [inner parallel polygon inequality](../area/README.md#2-a-perimeter-deficit-with-parity), in the form
$$
 P\ge P_*-(361-M)/z-\big((19+D)^2/4-\pi t\big)z,             \tag{2}
$$
for $z>0$, $zP_*\le722$, $z^2\pi t\le M$. For disjoint convex hulls this follows just as for one hull. At distance $x$ before the last hull disappears, the sum of remaining perimeters is at most the initial sum minus $2\pi x$, by the disk addition argument on any surviving hull. The remaining area decreases at the remaining perimeter rate. If the last hull disappears before $zt$, the integrated upper bound on area lost still applies since the initial sum is at least $2\sqrt{\pi Mt}\ge 2\pi zt$. The surviving inner polygons are disjoint inside the target eroded by $zt$. Comparing areas yields (2).

Start a counter at $b=36$ and work up the path from the deepest label. Indeed a terminal owner of $19M_F$ tiles has just $M_F$ short sides at its attachment. The other $18M_F\ge36$ tiles lie in every forest in the chain and contribute to none of the attachment counts. At each step $M\ge m=\max(2,\lceil b/19\rceil)$ by the deeper counts and the terminal lower bound of 38 tiles. Add to $b$ the ceiling of the best perimeter lower bound just proved, using $m$ in place of $M$ and the rational roundings in [depth.py](depth.py). For (2) try $z=k/100$ for $1\le k<140$ satisfying the tests.

### Budget for the other tiles

Let $p=163$ or $181$ in double angle or theta respectively. This is the lower bound $\lceil 2L\rceil$ from the rounded chord in the verifier. Any nonidentity attachment can therefore be charged at least $p$ short sides. We will count such charges outside the main path, and also tiles whose short side is away from **all** attachments.

In every owner mark its own attachment and each distinct outgoing label with children. At all unmarked phases the shorts pair. For a nonterminal owner $A$ put $G_A=\sum l(l-1)$ over the cyclic gaps of length $l$ between marks. Choose a nonterminal $F$ minimizing $G_A$. Write $G=G_F$, $g=\min(G,120)$. We allocate $g|J_A|$ unmarked tiles in every owner, where $J_A$ is its total signed current. These costs sum to at least $19g$ by the global current. The following details justify this allocation and account for the additional costs.

At a nonterminal, fix an index $j$ and use the orientation in the [departure recurrence](../../round9/tree/transfer.md). For consecutive marks $a,b'$ at forward distance $l$, the recurrence $P_i-Q_{i+1}=J_j$ and equality $P_i=Q_i$ inside the gap give
$$
 P_a=lJ_j+Q_{b'},\qquad
 \text{unmarked tiles in gap}=l(l-1)|J_j|+2(l-1)\min(P_a,Q_{b'}).
$$
Indeed the intermediate counts are an arithmetic progression. Reversing the phase order at odd indices preserves the gap multiset, giving the required allocation.

At $F$ call an outgoing label good if **both** adjacent gaps have length at least two. If $J_F<0$ interchange $P,Q$ and reverse the cyclic order at every index, negating all currents in this calculation. For any chosen subset of good labels we can allocate **another** $2\sum Q_{b'}$ unmarked tiles of $F$, summing over those labels and over indices in the resulting orders. To see this, at each index take the preceding gap of each chosen label. There
$$
 Q_{b'}=\min(P_a,Q_{b'})+l(-J_j)_+.
$$
The gap excess pays twice the first term. For fixed $j$, the chosen preceding gaps are distinct, and the sum of their lengths is at most $G$ since $l\le l(l-1)$ for $l\ge2$. The difference $G(\sum_j|J_j|-|J_F|)=2G\sum_j(-J_j)_+$ pays the rest.

At a terminal owner $A$ of $19M_A$ tiles, the unmarked supply is $18M_A\ge\max(36,342|J_A|)$ by terminality. This covers $36+g|J_A|$, so the 36 in the path counter are kept separately. For nonzero current the terminal also has at least $342-36-120=186$ tiles left over.

Let $F$ have $c$ outgoing labels, $1\le c\le18$. Make the following disjoint reservations beyond the current allocation and the counter.

* Choose two exterior root owners outside the main root branch. Three different exterior owners exist since the three exterior exponents represent different residues modulo three. Reserve $36+\min(171,p)$ for each of the two branches. For a nonterminal root owner use any nonidentity attachment in its branch, contributing $p$ short sides, and 36 unmarked tiles of a terminal beyond. For a terminal root owner of nonzero current use the 36 and the remaining 186 above. For a terminal exterior owner of zero current use 36 plus the following identity sides. Its total signed axial length is zero by $D\sum_j(\rho_j+\tau_j)=0$. Sum length cancellation over the blocks it owns, including its whole exterior side. The signed short count on these blocks is consequently the exterior length, at least 171. Every such short side is at identity since its owner differs from the terminal owner and must share the label. Different exterior owners use disjoint owned blocks.
* Reserve $p+36$ for each of $c-1$ outgoing labels of $F$, using the label and a terminal beyond it. If $F$ is on the path, omit the outgoing label on the path. If $F$ is in one of the two other chosen branches, make that branch's reservation using the omitted label and a terminal beyond it. Otherwise omit any one. Thus the $c-1$ labels are off the path with disjoint downward forests, and use no previously reserved attachment or terminal.
* For each good label among those $c-1$ reserve an additional $p-3$. If there is a further nonidentity attachment below the label, its charge alone suffices. If all children are terminal but one has nonzero current, use its remaining 186. Otherwise the children are terminal with current zero. Their combined population in units of 19 is $2q$ with $q\ge1$, so they supply $36q$ unmarked tiles in place of the reserved 36. They have $2q$ short sides at this label with total signed count zero. By the [cut identity (3)](../../round9/tree/transfer.md) the signed short count of $F$ at this label has absolute value at most $q$. Indeed it equals the signed count of the subset of child shorts whose exponent belongs to the axial residue class of $F$. The parent supplies at least $p-2q$ shorts there, so either sign supplies at least $(p-3q)/2$. The extra allocation from the preceding gaps at $F$ therefore pays at least $p-3q$. Adding $36(q-1)$ proves the claimed reserve.

These counts use only the unique short side of each tile. In particular identity sides, different nonidentity attachments and unmarked tiles do not overlap. The counter bounds the number of tiles charged along the path from below. Extra unmarked tiles count separately even if physically inside one of the nested regions.

If $u$ of the $c+1$ gaps at $F$ have length one, at least $(c-1-2u)_+$ of the reserved outgoing labels are good. Consequently
$$
 6859-b\ge19\min(120,G)+2(36+\min(171,p))+(p+36)(c-1)
                  +(p-3)(c-1-2u)_+ .
$$
For fixed $c,u$, balance the remaining $c+1-u$ gaps with sum $19-u$ as equally as possible to minimize $G$. Moving a unit from the larger to the smaller of two lengths differing by at least two decreases the sum. The [finite check](gaps.py) gives minima 2258 in double angle and 2346 in theta, both at $c=5,u=2,G=56$. Thus in double angle $b\le4601$ but step 21 reaches 4841. In theta $b\le4513$ but step 19 reaches 4576. This proves the theta bound and leaves one double-angle depth to check.

### A one-sided test for double angle

Suppose depth 20 occurs in double angle. The counter at step 20 is 4505, leaving at most 2354 beyond it. Of all unordered partitions of 19 into at least two gap lengths, only ten survive the preceding inequality. Each has $0<G<120$. Write $A=\sum_j |J_j^F|$. The $c+1$ reservations including the two other exterior branches cost $199(c+1)$. Unmarked tiles supply **at least** $G\max(19,A)$ beyond these and the counter, since we can use $G$ times the sum of absolute index currents at each owner. For a terminal with a nonzero index current, the inequality $18M\ge342\sum_j |J_j|$ still leaves 186 after reserving 36 and that current contribution.

Now replace the good-label addition by a different one. Choose a common cyclic sense in the factor of $F$. For each of the $c-1$ reserved outgoing labels with following gap length $x\ge2$ in this sense, count departures toward this gap. At each index this is either $P_a$ or $Q_{b'}$ from the preceding gap formula, according as the chosen sense agrees or disagrees with that index's recurrence orientation. The number of these departures is
$$
 E+xS,\qquad E=\sum_j\min(P_a,Q_{b'}),
$$
where for each index we use the gap in its own recurrence order. Here $S$ sums $(J_j)_+$ for agreeing indices and $(-J_j)_+$ for the others. Reversing the chosen sense changes $S$ to $A-S$, so use the sense with $S\le\lfloor A/2\rfloor$. The gap excess pays $2E$ since $x\ge2$. The selected gaps are distinct in each index.

If the forest through the label contains a further attachment or a terminal with nonzero index current, we can reserve at least 163 more tiles as before. Otherwise all children are terminal with zero current **at every index**. For combined population $2q$ in units of 19 they have $2q$ attachment shorts. The boundary polynomial $H$ of this forest has coefficient absolute sum at most $20q$. Indeed at each child index, the two signed hand counts are $U=-V$ and its axial contributions in short units are $9U,9V$. Its two short contributions are $U,V$ in some order. Pairing off the attachment gives $\sum |U|\le q$. Thus the signed parent counts $b_j$ at this label satisfy $\sum |b_j|\le20q$ by the cut formula $-b_j=[X^{j+1}]H+[X^{j+2}]H$ with disjoint exponent pairs. Among at least $163-2q$ parent shorts we may therefore choose either departure sense independently at each index and still get at least $(163-22q)/2$ in total.

Combining $2E$ with the $36(q-1)$ extra terminal tiles gives an additional charge of at least
$$
 \max(0,141-2x\lfloor A/2\rfloor).
$$
This charge is also valid in the earlier case with 163 more tiles. At most two nonunit gaps are unavailable, one at the attachment toward the root and one at the omitted child label. Discarding the two smallest nonunit gaps, or all if fewer, minimizes the remaining bound. The [check](one_side.py) tries $0\le A\le\lfloor(2354-199(c+1))/G\rfloor$ for the ten surviving partitions. The least resulting bound is 2378, which exceeds 2354. Thus the double-angle depth is at most 19.

## 3. Distances to the three sides

Let $g_i$ be the three barycentric coordinates, indexed by **opposite side exponent** $i=-1,0,1$. Use $L_0=19-D$. With $[u,v]$ denoting determinant divided by $\sin\delta$, the changes in the three coordinates per unit vector $d_j$ are
$$
 \frac{N_i(j)}{19D L_0},\qquad N_i(j)=a_i[d_i,d_j],\quad
 a_{-1}=a_1=D,\quad a_0=L_0 .
$$
This follows by taking signed areas relative to the three positively oriented target sides.

Fix an ancestor with axial exponent set $I$. For each $i$ consider the possible whole axial steps of this owner that decrease $g_i$ weakly. Let $c_i^+$ and $c_i^-$ be the minimum losses in $g_i$ for steps increasing or decreasing the local phase by one respectively. It suffices to allow both lengths in both directions for every axis. In the label convention a step of length $10D/19$ along $d_j$ has increment $(-1)^j$, and one of length $9D/19$ has the opposite increment. Thus for each $j\in I$ the two losses are $9|N_i(j)|/(361L_0)$ and $10|N_i(j)|/(361L_0)$, ordered by direction. A parallel axis permits both minima to be zero.

For every true vertex $v$ of a terminal owner, one has
$$
 g_i(v)\ge\sum_{\text{ancestors}}\min\{r c_i^-,(19-r)c_i^+\}.      \tag{3}
$$
Here $r$ is the phase of the outgoing attachment in that ancestor. To prove this, follow a generic linear functional close to $g_i$ strictly downhill from $v$ on whole tile edges until reaching a target corner. At an interior full vertex the angular gaps are less than $\pi$. At a T-junction the two opposite bounding rays of the true fan are whole outgoing edges. At an exterior noncorner the exterior bank supplies both directions. Thus the walk can continue to a corner, by finiteness. Take the perturbation so small that $g_i$ itself never increases on the walk. Its final value is nonnegative. In the projection of the free product to each ancestor factor the walk goes from $r$ to zero. Only that ancestor's axial steps contribute, and the walk needs at least $r$ negative steps or $19-r$ positive steps in the factor. The different factors use disjoint steps. This proves (3).

For a terminal index $j$ the continuation lemma gives a chord between two true vertices with displacement
$$
 (D/19)(x d_j+y d_{j+3}),\qquad x,y\ge0,\qquad x+y\ge172 .
$$
Indeed the whole chain is in these two positive directions. For any two points in the simplex whose coordinates each dominate the right side of (3), the sum of positive coordinate differences cannot exceed one minus the sum of the three lower bounds. Consequently
$$
 1\ge\sum_{\text{ancestors}}\sum_i\min\{r c_i^-,(19-r)c_i^+\}
 +\frac{172}{361L_0}\min_{0\le u\le1}
 \sum_i\big(uN_i(j)+(1-u)N_i(j+3)\big)_+.                    \tag{4}
$$
The minimum occurs at an endpoint or a zero of a summand.

The table follows from (4). For a span bound $w$ try all containing intervals $[s,s+w-1]$ with $2-w\le s\le-1$. Use all axes in any one residue class for an ancestor, taking the least cost over the three classes. The ratio of its cost to $\min(r,19-r)$ is minimized at 9 or 10, by monotonicity on either side. Use the least chord cost over $s\le j\le s+w-4$. In [the verifier](depth.py) coordinates are in the basis $1,w_{\rm rot}$ with $d_j=(-w_{\rm rot})^j$. A common sign change in the determinants interchanges the two phases in the first minimum and preserves the second since the coordinates of each change sum to zero. All computations use rational arithmetic. The theorem limits depth and distance, leaving the branching and the placements unresolved.
