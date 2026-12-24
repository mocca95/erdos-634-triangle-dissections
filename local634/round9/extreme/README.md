# The double-angle case with all owners incident to the root

**Theorem (computer-assisted).** Consider the double-angle candidate for 6859, with tile sides 81, 19, 90, target equal sides 3249 and base 3610. If a dissection exists, its [owner tree](../../current.md) has an owner not incident to the root. There is no bound assumed on the number of directions or on the number of returns along a path.

This result concerns one candidate and one condition on its tree. The verifier [check.py](check.py) uses rational arithmetic.

## 1. Conventions and directions

Assume all owners are incident to the root. Take the equality facts of [the component argument, §§2,5,6](../../round8/theta/README.md). To clarify the dependencies, (2) there applies directly by terminality, and (5) there uses only the exterior boundary. Since $\sum J_j=19$, the population 6859 saturates (2). We use no hypothesis about an excess of junctions.

Write $2\cos\delta=10/9$, $d_i=(-\exp(i\delta))^i$. Measure distances in units of 19 unless otherwise specified. The directed identity edges from $\alpha$ to $\gamma$ are steps
$$
 A_j=d_{j+2},\qquad B_j=-d_{j+1}.
$$
Their classes are $j+2,j$ modulo 3, respectively. All other short edges pair in full within their index and hand, giving parallelograms. Identity short edges are traversed by their tiles in the positive $d_i$ direction. Their counts are
$$
 \#B_j=9J_j+\rho_j,\qquad \#A_j=10J_j-\rho_j,
 \qquad \rho_j=19\mathbf1_{j\ge-1}-\sum_{k<j}J_k.
$$
The occupied lower indices are consecutive and have positive integer $J_j$ with sum 19. Index $j$ has $361J_j$ tiles. The number of identity steps on each interior line and even on each whole-edge block there is divisible by 9, since opposite nonidentity pairs cancel, long lengths are divisible by 9 and $(9,19)=1$. On an exterior line subtract the exterior length in our units before testing divisibility.

Up to four indices are excluded by [the four-index argument](../../four_double.md) and [the three-index argument](../../double.md). Write $s,M$ for the least and greatest indices. Reflection interchanges hands and sends $j$ to $-3-j$, preserving the pairing and identity conditions. Thus we can arrange $s\le-4$ when there are at least five indices. In fact our argument up to the end of §5 works for **either** placement with $s\le-4$.

Temporarily subtract $s$ from all direction and hand indices, rotating by $d_{-s}$. Write $L,R,T$ for paths of relative classes $0,2,1$ respectively. In this relative notation the possible directions, with $h\ge0$ and all hand indices at most 18, are
$$
 L:\ B_{3h},A_{1+3h},\qquad
 R:\ A_{3h},B_{2+3h},\qquad
 T:\ B_{1+3h},A_{2+3h}.
$$
Put $p=d_3$, $q=d_2$. Call $p$ horizontal to the right, with positive height measured counterclockwise from it. Let $[u,v]$ denote the determinant divided by $\sin\delta$. We need the following signs, verified in `paths()`.

* $[B_0,v]<0$ for every other $L$ direction, and $[B_1,v]<0$ for every other $T$ direction. Every $T$ step has strictly negative height change.
* Every $R$ step increases height strictly except $B_2=-p$. Also $[B_0,v]>0$ on $R$ except for $A_{18}$, and $[B_0,B_2+B_5+9A_{18}]>0$.

Each class therefore has no directed cycle. The [identity graph](../../double.md) consists of the three paths from the exterior corners to their common sink. They are simple and disjoint before the sink. Indeed two edges cannot cross in their interiors, nor can a vertex of the graph lie strictly inside a different identity short edge. At a nonsource, nonsink vertex the true corners on a straight sector include one $\gamma$ and one $\alpha$, and the incoming and outgoing short edges both have endpoints there. A straddling identity edge would have to be on the line of the straight sector. Its two endpoints and the intervening vertex would all have phase zero. Along either bank of its block the distances in physical units from the common start to vertices of phase zero are congruent modulo 19. Indeed the phase increment per unit of signed length is fixed and invertible on the line. No integer in that residue class is strictly between the two endpoints, which are 19 apart. Positive-length coincidence of different identity edges is excluded by their traversal signs.

## 2. A forced trapezoid at the least index

Let $H$ be the union of the tiles at relative index 0. Its long axes are $p,d_0$, the latter having no exposure, since it is neither an exterior nor a short-edge direction and is shared with no other index. Its other exposed sides are its identity slants $B_0,A_0$, on $L,R$. They are fully exposed because no opposite short edge can match even a positive-length subinterval there. The lower index formula gives $9J_s$ and $10J_s$ such slants respectively.

Use [staircase coordinates](../../double.md) with basis $9p,9d_0$ in **physical** units. A $B_0$ step has coordinates $(-9,10)$, an $A_0$ step $(-10,9)$. The right path is monotone in height. At any generic level crossed by an $A_0$ slant, there must be exactly one $B_0$ slant by the oriented crossing number. The former is the right endpoint and the latter the left endpoint of the single interval of $H$ there. At all other generic levels $H$ is absent. Thus $H$ occurs in maximal bands, each of height a multiple of 90. Both banks finish whole slants at a band end.

A $B_0$ run is alone on its supporting line, by the first sign in §1 and the absence of another hand supplying that exponent. It is interior since $s+1<-1$. Its length is a multiple of 9, so its rise is a multiple of 90. In particular at the top of each band the first 90 units of depth have one uninterrupted left slant run.

Here is why widths can only increase as we read **downward**, allowing arbitrarily many returns to other directions. Put $X(v)=-[B_0,v]$, increasing along a horizontal line to the right. On $L$ this coordinate is nondecreasing, strictly so off the $B_0$ slants. For at most 18 occupied indices $X$ strictly decreases on $R$. At every active generic height, the left and right slants thus have $X$ coordinates bracketing that of the sink. After a $B_0$ crossing, $L$ cannot recross that generic height. A later crossing would be strictly to the right of the left slant and still to the left of the right slant, in the interior of $H$, where no identity edge occurs. If a higher slant preceded a lower one on $L$, the path would have to recross a generic level of the higher slant later. Hence the $B_0$ slants are ordered by height. Between successive slants on the left the transverse coordinate can only increase, and on the right any shifts within a band are horizontally to the left. The staircase width therefore grows downward at rate $10/9-9/10=19/90$, plus nonnegative jumps. If there are 19 indices, $J_s=1$ and the left has just one run. The same conclusion within its sole band is immediate.

Let $W$ denote the limiting top width of any band. The full top bank of $H$ consists of whole horizontal long edges with identity endpoints at the two ends of the bank. Indeed each end is a slant endpoint and no horizontal edge of $H$ can extend beyond the limiting interval with a gap in heights above it. Consequently $W$ is an integer multiple of 19 by the scalar phase and coprimality with 9. In fact $W\ge171$. To recall the strip argument, remove the unpaired half-cells. At a generic depth $x$ in the first 90 units the remaining rectangles have total width
$$
 W+10\lfloor x/9\rfloor-9(1+\lfloor x/10\rfloor)+S(x)
$$
where $S$ records right-wall horizontal shifts, possible only at multiples of 9. This follows by cutting off each slant at the vertical leg of its half-cell, as in [§3 here](../../double.md). Thus $W=19m$ with $m>0$. If $m<9$, the top strip has precisely $m-1$ rectangles of width 9 and $m$ of width 10 by nonnegative integer decomposition. Every rectangle start has depth in $9\mathbb N_0+10\mathbb N_0$, by induction on events since a start without an end requires a width jump. At depths $10i$, $1\le i\le m$, no rectangle of height 9 can end. The width drops by 9 there, so the count of new height-10 rectangles falls by at least one from the preceding depth $10(i-1)$. This is impossible.

Each height-$90h$ band therefore costs at least $2Wh+19h^2\ge361h$ tiles in area, since the coordinate tile area is 45. The sum of the $h$ is $J_s$, and there are exactly $361J_s$ tiles. Thus every band has $h=1$, $W=171$ and no interior shift. There cannot be two bands. With at most 18 indices, at matched heights the width in the upper band would be strictly smaller than in the lower one, by monotonicity of $X$ and strict decrease on $R$. The 19-index case already has one band.

Returning to units of 19, $J_s=1$ and $H$ is a trapezoid of bottom length 90, top length 81, left run $9B_0$ and right run $10A_0$. Write $l,r$ for its top left and right endpoints. Thus $r=l+81p$.

## 3. The region above the trapezoid

The $10A_0$ run is on an interior line which needs a $B_1$ run there, by divisibility by 9. There is at most one such run since $[B_1,v]<0$ for all other $T$ steps. The right path cannot terminate at $r$. Otherwise its last hand is A and $T$ ends in hand A as well. Since $[q,v]>0$ on all $T$ steps except $B_1=-q$, no $B_1$ run could then lie on the $q$ line through the sink. By the [transition table](../../round8/short.md), $R$ must next take a $B_2$ step.

After $r$, $R$ is horizontal to the left or strictly ascending. After $l$, $L$ stays at or above the top line. Indeed its $X$ coordinate is between $X(l)$ and that of the sink, which is strictly below $X(r)$. For 19 indices this last strict inequality still holds. In the 19-index case all $J_j=1$. At most ten indices precede $-1$ by the B counts, and at least nine by the A counts, so $s=-11$ or $-10$. Thus $\rho_M=1$ and there are nine $A_{18}$. Reaching any one of them after $r$ requires both $B_2$ and $B_5$ by the transition table. Use the last sign in §1. A descent below the top would now enter the interior of the trapezoid, whose left slant has constant $X$.

Consider the contour from $l$ to $r$, up $R$ to the sink and back along $L$ to $l$. Cancel any retraced horizontal portions. Its remaining lobes bound a union $F$ of whole tiles above the top, oriented counterclockwise. To see the orientation, the initial horizontal part of $R$ runs left, after which it cannot meet the top line. All contacts of $L$ with the line are in increasing horizontal order by $X$, to the left of the end of that initial part except for possible coincidence at the sink. The paths are simple and do not cross. The bottom intervals are thus traversed to the right. The contour follows only tile interfaces.

The lobes contain no other identity steps in their interiors. Earlier parts of $R$ lie below, earlier parts of $L$ cannot cross the bottom segment by their $X$ coordinates, and $T$ descends strictly to the sink and cannot enter through the bottom. No path can cross a bounding path. Equivalently, one can use the following local separation fact, also useful below. A continuous straight interval of tile edges cannot be crossed from one side to the other by an identity path at an interior point other than the sink. A transverse interior crossing of edges is impossible. At a path vertex the true corners occupy a straight sector, so the only line through the vertex present on both rays is its bounding line, with both path edges in that closed sector. Following the interval itself for a positive distance requires an identity edge there.

Every tile of $F$ is in relative class 0. On its bottom intervals the adjacent long edges are parallel to $p$, and any change of class across a positive-length interface requires an identity short edge. Indeed nonidentity short edges are paired and long edges in the same direction have the same class. The same class assignment follows by inspecting the two path boundaries. On $R$ the A steps are short edges of $F$ and B steps face long edges of $F$. On $L$ the roles switch. All identity short edges of $F$ are accounted for in this way.

### Counting in a cut region

We detail the count used for $F$ and again in §6. The regions in question are unions of whole tiles in one class, with no identity short edge in their interiors. On their boundaries each straight piece is between identity vertices. Nonidentity short pairs stay together. For path boundaries this follows because each short path edge itself is an identity edge, while on a cut along the axes of the region's class there cannot be a short edge of that class.

The index counts apply **locally**, with new $J,\rho$. At any fixed exponent the total endpoint measure on scalar phases of directed tile edges cancels internally and vanishes on the boundary, since every straight piece has identity ends. Subdividing edges at breakpoints preserves endpoint measures by telescoping. Short edges have zero endpoint measure. Thus the measures of the lower arrows at indices $j$ and $j-3$ agree and vanish by finite support. The phase calculation in [§2 of the component proof](../../round8/theta/README.md) applies with full pairing away from zero and no negative identity tile. Hence an index has $361h$ tiles for an integer $h\ge0$ and short-edge counts $9h+\rho,10h-\rho$ for B,A respectively. Its signed long lengths on its lower and upper axes in units of 19 are $9\rho,9(h-\rho)$. In particular $h=0$ implies $\rho=0$. On a **single line** the signed long length is a multiple of 9 in physical units by summing whole edges of the region there, even if a terminal point of an exposed segment is a straddle.

## 4. Small area test above the trapezoid

The total bottom length of $F$ in 19-units is an integer, since we cancelled whole horizontal steps from 81. It is a multiple of 9 by the last observation, and at most 72 since $R$ starts with a horizontal step. Suppose $F$ is nonempty. Its possible indices are $3,6,\ldots,18$ relative to $s$. Write $h_k,\rho_k$ for their local data, starting at $k=1$ for relative index 3. Let $r_0$ now denote the bottom length divided by 9, and $r_k=\rho_k-h_k$. At the axis of index $3k$ the net long length is $9(\rho_k-r_{k-1})$ when $k>1$. It is nonpositive as all its exposed terms face positive short edges. At the first axis the same inequality holds after subtracting the bottom. At the last upper axis we have $r_k\ge0$. Working backwards gives
$$
 1\le h_k\le\rho_k\le r_{k-1},\qquad r_0\le8
$$
for the occupied indices, which must be an initial segment since zero population forces zero $\rho_k$.

Use doubled area divided by $\sin\delta$ in 19-units. The required value is $1539\sum h_k$. For an upper bound we may pad a shorter bottom to length 72 by adding two opposite horizontal displacements consecutively. Rotate the first axis to $d_0$. With $r_0=8$ the boundary increments, grouped by direction, are then:
* $72d_0$ for the bottom,
* for each $k$ with $j=3(k-1)$, the vectors
$$
 9(\rho_k-r_{k-1})d_j,\quad(9h_k+\rho_k)d_{j+1},\quad(10h_k-\rho_k)d_{j+2},
$$
* $-9r_kd_{3k}$ at the last upper axis.

The maximum area for a closed list of increments is achieved by sorting them in angular order. Indeed at a maximizing ordering any two adjacent subchains with displacements $u,v$ must have $[u,v]\ge0$, since interchanging them changes doubled normalized area by $-2[u,v]$. Thus all triples of vertices in cyclic order are weakly counterclockwise. In the noncollinear case each edge supports the convex hull with the other vertices to its left and the hull is traced once. Multiple traversals would reverse some triple. The collinear case has zero area. Hence one may group parallel increments of the same sense for this maximum. Multiple lobes can first be concatenated at a common origin, translating them without area change.

The exact enumeration `caps()` in [check.py](check.py) tries $36,210,462,495,286,91$ lists at lengths 1 through 6. Only $((\rho_1,h_1))=((4,1))$ and $((5,1))$ reach the required area. Both maxima exceed it by **27**. Neither can attain it exactly. Each lobe is a closed walk of unit path steps and one horizontal base. In the rotated coordinates the base is the negative sum of its path displacements. Since $d_{i+1}+d_{i-1}=-(10/9)d_i$, all increments thus have coordinates with odd denominators in the basis $1,\exp(i\delta)$. The same holds for any padding pair. The normalized determinants also have odd denominators, so permutations can change doubled normalized area only by a rational with even numerator over an odd denominator. The difference 27 is impossible.

## 5. The forced last steps

Thus $F$ is empty. The two paths from $l,r$ must stay on the top and move toward one another since they are disjoint until the sink and any excursion would give positive area. The right one has a $B_2$ step, while a nonempty horizontal left part would have hand A. Their last hands must agree. Hence the sink is $l$, $L$ ends with $9B_0$, and $R$ ends with $10A_0$ followed by $81B_2$.

In the original indexing,
$$
 81\le \#B_{s+2}=9J_{s+2}-1-J_{s+1},
 \qquad J_{s+2}\ge10.                                      \tag{1}
$$
This holds for either placement with minimum at most $-4$, as claimed. In particular there are at most ten indices, since $J_s=1$. The upper extreme must have $M\ge-2$ since exterior exponent 1 requires a long edge. Thus $-10\le s+2\le-2$ (a loose interval). If $M\ge1$, reflection gives $J_{M-2}\ge10$ as well, impossible for six or more indices.

## 6. The other side of the right slant

Return to relative notation. The $10A_0$ run and the unique collinear $B_1$ run of §3 must share at least one block. Otherwise the total on all blocks containing $A_0$ would be divisible by 9. The $B_1$ run has length $8\bmod9$ by line divisibility. Since $T$ descends strictly to $l$, it lies above the top until its end. Thus the $B_1$ run ends at $t=r+gq$ for some $g>0$. It cannot touch $r$, where $R$ already passes. The segment from $r$ to $t$ is a continuous interface, with long edges on both banks in its interior, by the common block. A nonidentity short pair would form a separate whole-edge block. In particular it uses the positive long bank measured from $r$ to $t$.

Consider the wedge bounded by $r$ to $t$, the remaining $T$ path to $l$, then the horizontal segment back to $r$. It is simple, since $T$ descends and moves strictly to the left of the oriented $q$ line after leaving it. The wedge contains no identity steps in its interior. Indeed $R$ is below or on the top line, and $L$ cannot cross the long-edge gap by the local separation fact of §3. It cannot enter at its ends, and approaches $l$ from below. Earlier $T$ steps lie above $t$. All tiles are in relative class 2 by the long gap and internal pairing. The counting observation of §3 applies.

All B edges of this region are the $81B_2$ steps on its horizontal boundary. The remainder of $T$ supplies A edges and negative long-axis terms. The least possible index is 2. Any higher occupied index would have $\rho\ge h>0$ at the highest one by nonpositive upper exposure, and so would need B edges. Consequently only relative index 2 occurs. With its local $h,\rho$,
$$
 9h+\rho=81,\qquad \rho\ge h,\qquad
 g=9\rho+u
$$
where $u$ counts the remaining $B_1$ steps on $T$. Since the initial collinear run has already ended, each further $B_1$ run is alone on its line. Thus $u=9x$ for a nonnegative integer $x$.

No chord at exponent $s+2$ has length greater than 171. In fact the maximum chord of a triangle in direction $d_i$ equals its doubled area divided by its perpendicular width. The length function on parallel sections is linear on either side of a maximum at the middle vertex height. For $-10\le i\le-2$ the exact bounds are checked in `wedge()`. If $h\le7$, then $g\ge162$, but the line contains also the 10 and at least 8 short steps, impossible. Therefore $h=8,\rho=9$. There are 71 steps $A_2$ and 9 steps $B_4$ after $t$, in addition to the $9x$ steps $B_1$.

Rotate the wedge so $q$ becomes $d_0$. Its directed increments grouped by direction are
$$
 (81+9x)d_0,\quad 81d_1,\quad71d_2,\quad-9d_3,\quad-9xd_0.
$$
For $x=0,1,2,3$ the angularly sorted maxima of doubled normalized area are $7200,8658,10116,11574$, below $1539\cdot8=12312$. Therefore $x\ge4$. Counting also the run ending at $t$ gives
$$
 9J_{s+1}-1=\#B_{s+1}\ge8+36,\qquad J_{s+1}\ge5.             \tag{2}
$$

## 7. A final residue conflict

By (1),(2) the first three indices consume at least 16 of the 19 units. There are at most six indices. With six, $M\le0$ by §5, so $s\le-5$. But then $9J_{s+3}\ge16$ by nonnegativity of the B count, leaving fewer than two units for the last two indices. With five, $s\le-6$ is impossible for the same reason applied to **both** $s+3,s+4$. Thus $s=-5$ or $-4$.

The $A_4$ runs on $L$ are isolated on their lines. Indeed the remaining $L$ directions are $B_0,B_3,A_1$, all strictly on the same transverse side relative to $A_4$. There is no other hand for its exponent and the possible exterior exponent $s+6=1$ has length 171 divisible by 9. Thus every $A_4$ run has length divisible by 9.

Consider the transverse progress **to the sink** at a point $v$, namely $9[d_4,l-v]$. Its changes contributed by future steps are
$$
 \begin{array}{c|rrrrrr}
 & B_0&B_3&A_1&A_4&B_1&B_4\\ \hline
 9[d_4,\text{step}] &-19/9&0&9&10&10&9 .
 \end{array}
$$
On every $B_3$ run this progress is $-19\bmod9$, since $9B_0$ is terminal and all subsequent $A_4$ runs are whole. On every $A_2$ run after $t$ it is $0\bmod9$, since the subsequent $B_1$ runs have lengths divisible by 9. Hence none of these $A_2$ runs can share a line with a $B_3$ run. The only other steps of $T$ are $B_1,B_4$, both with strictly positive transverse progress, so distinct $A_2$ runs cannot share a line either. These runs after $t$ are on interior lines since they follow at least one $B_1$ step and precede the interior sink, with monotone transverse coordinate. Each must therefore have length divisible by 9. Their sum 71 contradicts this, proving the theorem.

Run `python3 -B local634/round9/extreme/check.py` from the repository root. The computation checks the finite direction, area and chord comparisons. The geometric reductions are proved in the text.
