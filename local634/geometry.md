# Mixed orientations in isosceles dissections

Local mathematical note for external scrutiny • 23 December 2026

This note collects the geometric consequences of the linked proofs. These are restrictions on dissections, leaving a gap for the unrestricted question.

## Statement

Let $0<e<f$ be coprime integers, $t$ a positive integer, $d=f-e$, $L=e+f$ and $b=f^2-e^2$. The dissection has $bt^2$ tiles. The two rows under consideration have the following lengths.

| Row | Outer legs | Outer base | Tile | Restriction |
|---|---:|---:|---|---|
| Theta | $tfb$ | $teb$ | $ef,b,f^2$ | |
| Double angle | $teb$ | $tfb$ | $e^2,b,ef$ | $f<2e$ |

Measure unoriented edge directions in multiples of the base angle, with a sign convention depending on the row. The [orientation lists](current.md) specify these coordinates exactly. In every tile the two sides other than $b$ have exponents $j,j+3$. Call $j$ its lower index. On each straight internal interface cut at common endpoints of the two partitions into whole tile sides. Join all tiles having a non-$b$ edge on the same resulting block, and likewise on each whole exterior side. We call each connected component an owner. Every owner has its lower indices in one residue class modulo three, forming a progression of step three. Contacts at T-junctions are allowed throughout.

**Theorem 1.** If every owner has a single lower index, then $dt\ge L$. The inequality is strict for double angle, and for theta when $d=1$, $f\ge3$.

**Theorem 2.** Assume $dt\le L$ in double angle, or $e=f-1$, $f\ge3$, $t\le L$ in theta. Suppose at most four distinct lower indices occur. Then there is an owner with consecutive members $j,j+3$ of its progression and a strict descendant using $j+1$ or $j+2$ in the [rooted component tree](current.md). In particular at least four lower indices are necessary within that range. This conclusion distinguishes a descendant in the label tree from an arbitrary tile with intermediate index.

**Theorem 3.** Use theta with $e=f-1$, $f\ge3$, any $t$, and all lower indices in $[-3,0]$. Suppose every $b$ edge at the identity of the free product has the positive traversal direction $(-1)^iw^i$ at its exponent $i$. There are exactly three root owners. The one supplying the last horizontal run into the common path endpoint must have a strict descendant. In its own height coordinates, if its branch spans less than $e^2f$, the branch must extend at least two generations below that owner, and all terminal descendants have the same lower index as that owner. Under this same height bound, the branch itself must contain a mixed owner with **zero current at both lower indices**.

**Special case studied independently.** In the central placement $[-3,0]$ of Theorem 2 for theta, suppose $e\ge8$. One cannot have all the following at once.

* Three root owners, of lower-index sets $\{-3,0\},\{-2\},\{-1\}$.
* Each other owner attached directly to the first, at distinct nonidentity labels, each of index $-2$ with $2L$ tiles and signed hand totals $A=B=1$.
* Every tile with a $b$ edge at the identity has the signs of the equality case of Theorem 1.

## Proof and dependencies

For Theorem 1 the [component-current bound](current.md) uses the increments and component tree developed by Denis Paliy. The extra identity (1) there relates the current in a union of branches to the parent hand counts at an individual label. Summing its exact cost over the tree proves the weak inequality. At equality the signed lengths on the two non-$b$ axes force every owner to meet the exterior. Hence there are three owners and three consecutive lower indices. The [theta proof](theta.md), §§2–6, excludes equality for its stated parameters by slicing two regions into rectangles and half-rectangles. The [double-angle proof](double.md) does the corresponding calculation for that row, where the letters $u,v$ stand for $e,f$ respectively. The separate theta argument in §1a of its note is a specialization of the common argument and can be skipped.

For Theorem 2 suppose no such gap has an intermediate descendant. The [extended tree estimate](gaps.md) forces $dt=L$, with every unpaired $b$ edge at phase zero. Theorem 1 applies with at most three indices, since an exterior owner is required in each residue class. For double angle the [four-index calculation](four_double.md) excludes all placements by width estimates. In theta with four indices the proof of [the placement reduction](four_more.md) forces four consecutive indices, up to reflection in one of $[-3,0]$, $[-2,1]$, $[-1,2]$. In each placement the two extreme regions share an axis. Slicing transversally synchronizes the intervals where their slants occur. The [central placement](four.md) and [remaining placements](four_more.md) exclude all three possibilities under the equality conditions. This proves Theorem 2.

For Theorem 3, the [open semicircle calculation](cone.md) implies there are exactly three root owners, one on each exterior side. These have index sets contained in $\{-3,0\},\{-2\},\{-1\}$ respectively. The [terminal-side proof](terminal.md) gives the length of the last horizontal run and the impossibility of a terminal owner supplying it. The [height bound](span.md) then gives the assertions about depth and final indices. For the other side reflect in the axis of symmetry. In particular this argument never needs to assume signs at descendant labels.

For the last assertion of Theorem 3, project the free product onto [one component at a time](height.md). In a short branch every owner with index different from the root of that branch must avoid the transition between the two phases farthest from the attachment. Hence it has zero current at each index. A deepest such owner cannot have [index $-2$](height_minus2.md) in the coordinates for $H$. The [remaining two-index calculation](deep.md) forces both $-3$ and 0, with a nonzero horizontal contribution at an extreme occupied phase. The reflected statement holds for $G$.

For the special case above the [classification of the small leaves](child_theta.md) gives four possible pentagons. [The width and area proof](positive_leaves.md) shows that each forces a set of heights of measure $f^2$ with prescribed unequal slants. These sets are disjoint up to endpoints. [Negative leaves](negative_leaves.md) admit a different width calculation. Both exclusions also follow from the shorter Theorem 3. A lower bound for the top width and an upper bound obtained by integration contradict one another. The [numerical profiles](phase_obstruction.md) demonstrate that the phase and boundary counts alone miss this obstruction.

Additional results include the [projected perimeter inequality](perimeter.md) for a terminal owner at one index in either family, the [integer displacement argument](child.md) at the smallest theta cost, and the [double-angle pentagons](child_double.md). Neither the general current identity nor the perimeter bound assumes an edge-to-edge dissection.

## Application to the original question

For a prime $p\equiv19\pmod{24}$, the [arithmetic reduction in the earlier manuscript, §5](../paper.md) leaves only these two rows for $p^3$, with $e=(p-1)/2$, $f=(p+1)/2$, $t=p$. In particular $dt=L$. The reduction for this odd cube is due to [Paliy](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-19/nov19/powers/POWERS.md). Theorem 1 proves that **every such dissection would require a mixed owner and at least seven unoriented edge directions**. Indeed the three exterior directions require all three residue classes. The set $I$ of lower indices therefore has size at least four, and $I\cup(I+3)$ has at least $|I|+3$ elements, using the largest member of each residue class.

The first instance $19^3=6859$ would require either the outer triangle $(3610,3610,3249)$ with tiles $(90,19,100)$ or the outer triangle $(3249,3249,3610)$ with tiles $(81,19,90)$. For the particular positive-leaf configuration of the special case with at least one child at these parameters, twice the upper-slice width must be at least 182 and at most $7201/40$ or $141911/801$, both strictly smaller. These bounds refer only to that configuration. For $38^3=54872$, the residual pair is $(17,21)$ at scale 19. Then $dt=76>38=L$ and the threshold exclusion does not apply.

There is no proof here that mixed owners are impossible. Theorem 3 requires the identity signs and permits deeper descendants. Theorem 2 requires a descendant in a gap whenever there are at most four indices. Neither controls all sign patterns or all larger index sets. These possibilities cannot be discarded by choosing the smallest numerical solution to the balance equations. The projected arrays already show that feasibility of those equations is strictly weaker than geometric feasibility with specified owner data.
