# Counting geometric dissections with the same four word recurrences

Use the notation and the two directions of the proof in [the fixed recurrence](recurrence.md). The following modification calculates the number of actual geometric dissections for every $n$ outside the classical set $C$. Its numerical state is still $(r,w,H)$, with the same finite alphabets and the same five integer coefficients.

Normalize the chosen side of the outer triangle to run from $(0,0)$ to $(1,0)$ with the interior above it. Let $D_n$ count pairs consisting of such a normalized triangle and an unordered collection of $n$ closed congruent triangles dissecting it. Thus we count tilings with a marked base up to orientation-preserving similarity. There are no artificial labels on the tiles. We allow reflected tiles and partial contacts. The upper vertex and the common shape may vary.

## Signed recurrence

Use integer weights on states and add contributions arriving at the same state. Start each prescribed initial word with weight one. A step is now a nonempty collection of $q$ replacements on pairwise disjoint blocks of the old word. The blocks may be consecutive. Apply them simultaneously and add their charges to the grade. Multiply the weight by $(-1)^{q+1}$. A collection has no order.

On each seam with old and new bank lengths $a,b$ in letters, independently choose a sequence of marks
$$
0<i_1<\cdots<i_l<a,\qquad 0<j_1<\cdots<j_l<b.
$$
The empty sequence is allowed. Multiply the weight by $(-1)^l$. For the update of $H$ split the two banks at these specified positions, and add the sum of the squares of the $l+1$ corresponding subbank differences. The replacement is still one move on the original entire block. In particular its charge and the number $q$ do not depend on these marks. This update includes each seam letter exactly once, so $\|H\|_1\le 9m^2$ remains valid.

At a readout require final descending code $i=0$. Count each distinct zero of $H$ in the row interval once. In rows 3 and 4 also require $v_1(x)<v_2(x)$, equivalently $x>0$ and $x>\sqrt3-1$ respectively. Multiply this number of zeros by the state weight.

**Theorem.** For $n\notin C$, the sum of these readout values over all four rows at grade $3n$ is exactly $D_n$, which is finite.

## Proof

First, every completed derivation at that grade has $H\ne0$, even with no marks. Otherwise every bank difference vanishes identically since the update is a sum of squares. The same derivation then realizes all shapes in the row by the reverse proof of the recurrence. In particular take the tile whose angles are exactly $p_i\pi/K$. It satisfies the row relation and so occurs on its interval. The commensurable-angle restriction would give $n\in C$. This contradiction applies before the extra order convention in rows 3 and 4. Every successful unmarked derivation therefore has at most two admissible real parameters. As there are finitely many choices of moves at each finite grade, all sums and all reorganizations below are finite.

Fix a history of unmarked simultaneous steps and a root of its unmarked polynomial. A compatible marking on a seam consists precisely of any subset of the common interior breakpoints of its two banks measured at that root. Strictly positive side lengths order the breakpoints on both banks in the same way. Indeed, the marked update vanishes exactly when the total lengths match and every marked pair of prefix lengths matches. Marking cannot introduce a new root. Thus summing over the compatible markings gives $(1-1)^s$ where $s$ is the total number of common interior breakpoints. Only histories whose seams are split at every common breakpoint survive. Call these seams minimal.

The resulting geometric dissection has a unique row and a unique parameter after the two extra inequalities. To see this, its tile angles are not all rational multiples of $\pi$. They admit just one independent rational homogeneous relation, since the row already supplies one. The four primitive coefficient vectors
$$
(2,1,-1),\quad(2,0,-1),\quad(1,1,-2),\quad(2,2,-1)
$$
are inequivalent up to permutation and overall sign. None is equivalent to an equality of two angles. The tile is scalene, the first two rows determine the order of its three angles, and the last two leave just the exchange removed by $v_1<v_2$. The side-ratio formulas recover $x$ uniquely in this order.

For such a fixed normalized dissection, use the canonical expansion into tiles and minimal seams. This disk is uniquely determined by the actual side partitions. In the forward proof assigning code zero to the final descending side determines all directed arguments modulo $2K$ by transport. Each edge has exactly one orientation with code in $[0,K-1]$. Thus the labelled disk and its directed dual are determined, with one lower and one upper path for each face.

Conversely, any surviving history giving this dissection uses exactly these faces. Every physical tile side is either an outer letter or occurs in exactly one seam bank. In a seam, one bank is formed by outgoing sides of earlier tiles and the other by incoming sides of later tiles. Both traverse the same oriented physical segment. The two sets of tiles lie on opposite sides since every tile is laid with the prescribed positive orientation. No positive-length part can belong to a second seam or an exterior side, as its two neighborhoods are already filled. At a common interior cut both banks would have side endpoints, which minimality excludes. At both ends both banks do have side endpoints. Hence these are exactly the canonical seams. The codes of the history obey the directed turns on every tile and seam in the physical disk. Since the final descending side has code zero, uniqueness of transport forces the same orientation and codes as in the forward proof. No embedding of intermediate paths is required.

It remains to count the orderings. At any stage the next possible faces for this fixed disk are precisely the minimal unprocessed faces in the directed dual order. Their lower paths are exposed consecutive intervals by the forward proof. Distinct minimal faces use disjoint sets of edges, since each exposed edge has just one next face. Conversely any simultaneous layer realizing this disk uses a nonempty subset of those minimal faces, since all its incoming letters existed before the step. The initial word and each transition for selected faces are fixed. Even if several histories reach the same numerical state, the signed recurrence adds all their contributions.

For a finite partially ordered set, the signed sum over all such layerings equals one. The empty set has weight one. If $a>0$ minimal elements remain, the induction hypothesis for the remainder gives the total
$$
\sum_{q=1}^a {a\choose q}(-1)^{q+1}=1.
$$
Every geometric dissection therefore contributes exactly one to the readout, proving the theorem.
