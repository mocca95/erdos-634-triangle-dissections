# The offset rectangle cannot occur

Use the coordinates of [the patch calculation](anchor.md). A **marked vertex** is a point with one specified tile corner there. Adjacent edges may be subdivided on the opposite bank. The claim below allows arbitrary indices, reflections and T-junctions.

**Gap test.** Put $w=1/z$ and $d=3249-19x-81y$. At a marked vertex suppose $d\in\mathbb Z[1/10]$ and $d\bmod 19\notin\{0,5,-5\}$. If the specified corner, in counterclockwise order, has rays $-1,w^2$ of lengths $19,100$, respectively, then $d\ge107.38$.

Consequently **no tiling contains the whole rectangle $[1,72]\times[1,22]$ as a union of tiles**. Replace any filling of this rectangle by the ordinary increasing-diagonal grid. Since $-B-A=100w^2$, the indicated corner occurs at $(72,22)$, where $d=99\equiv4\pmod {19}$. The replacement can introduce T-junctions without affecting the proof. This rules out this particular position of the patch. It gives no general exclusion of the 361-grid.

## Geometry and residue

As a real linear functional on physical vectors, $S=19x+81y$ takes the value $1$ at $1$ and $0$ at $w$. Thus a step of length $n$ on the ray $s w^j$, $s\in\{1,-1\}$, decreases $d$ by $snr_j$, where
$$
r_0=1,\qquad r_1=0,\qquad r_{j+1}=\tfrac9{10}r_j-r_{j-1}.
$$
We call a strict decrease a rise. The recurrence follows from $w+w^{-1}=9/10$. The angle $\delta$ is irrational in units of $\pi$ since the rational number $2\cos\delta=9/10$ is not an algebraic integer. In particular only $j=1$ has $r_j=0$. All rays at a marked vertex or reached by the procedure below have the indicated form. This follows by adding tile angles or straight angles to a known ray.

Modulo $19$, the sequence $r_j$ cycles through $1,0,-1$ because $9/10\equiv-1$. Define the level of $d$ to be $0$ for residue zero, $1$ for residues $\pm5$, and $2$ otherwise. On a whole tile edge the change in residue is zero if $n=19$ or $j\equiv 1\pmod3$, and $\pm5$ otherwise. Call these two cases charge $q=0,1$, respectively. If the starting level is at least $h$, the ending level is at least $\max(0,h-q)$. No lattice hypothesis is needed at other vertices. A whole step preserves membership in $\mathbb Z[1/10]$, and a move along a line parallel to $YO$ preserves $d$ itself.

## Fans

The tile angles opposite $90,19,100$ are
$$
 \alpha=\pi-2\delta,\qquad \beta=3\delta-\pi,\qquad \gamma=\pi-\delta.
$$
Thus $\pi=3\alpha+2\beta$ and $\gamma=2\alpha+\beta$. Since $\alpha,\beta$ are rationally independent, the pair of their coefficients specifies any sum of sectors uniquely. The table gives this pair, the change in exponent, and the lengths on the first and last rays in hand zero. Every sector in the table changes sign. A flat sector carries no edge constraints.

| Sector | Coefficients | Change $k$ | Lengths |
|---|---|---:|---|
| $\alpha$ | $(1,0)$ | $2$ | $100,19$ |
| $\beta$ | $(0,1)$ | $-3$ | $90,100$ |
| $\gamma$ | $(2,1)$ | $1$ | $19,90$ |
| flat | $(3,2)$ | $0$ | |

Hand one reverses the lengths. A mark $m=(s,j,t,i)$ specifies first ray $s w^j$, sector $t$ and hand $i$. The last ray is $-s w^{j+k_t}$. Number $\alpha,\beta,\gamma$ by $0,1,2$ and let $v=1-2i$. Along the first ray the other endpoint has mark $(s,j-k_u,u,i)$ with $u=t+v\pmod3$. Indeed its last ray is the original first ray reversed. Along the last ray the endpoint has mark $(s,j+k_t,u,i)$ with $u=t-v\pmod3$, since its first ray is the original last ray reversed. These are the corner transitions for a single physical triangle, irrespective of how its sides meet neighboring tiles.

At an interior marked vertex the full fan has pair $(6,4)$ and at most one flat sector, for a tile whose edge straddles the vertex. At an interior point of $XY$ or $XO$ append a flat exterior sector. The point $X$ has $d=3249$, above the bound cap of $300$. At $d=0$ the true sectors lie in a straight fan from $-w$ to $w$ counterclockwise through the target half-plane. This includes the endpoints. At $Y$ extend its sector of angle $\alpha+\beta$ by $\gamma$, and at $O$ prepend $\beta,\gamma$ to its angle $\alpha$. Write $W$ for all triples $(s,j,t)$ appearing in such straight fans, with no flats. The code enumerates them by taking successive true sectors with total pair $(3,2)$.

If $0<d<300$ and there is no rising ray belonging to a true corner, all the true sectors lie in the closed half-plane of non-rising vectors. Each has angle less than $\pi$, so this follows from its boundary rays. They must fill that half-plane exactly, with a flat sector opposite. In particular every mark there has triple in $W$. **There is a marked vertex at this same gap, incident to a ray parallel to $YO$, with a rising whole edge.** Follow the connected component of the line of parallel tile edges to an endpoint. This is a finite closed segment, and its endpoint is a true corner. If no ray rose there, the same half-plane argument would give true rays along the line in both directions, contradicting maximality. This accounts for a possibly long row of horizontal T-junctions without assuming the two banks agree at any intervening point.

## Lower bound iteration

The self-contained verifier [offset.py](offset.py) works in integer hundredths. At stage $l$, $H_l(h,m)$ is a lower bound for $100d$ whenever the mark is $m$ and the level is **at least** $h$. Start with zero, and retain only $|j|\le42$, using zero elsewhere. Rounding down, capping at $30000$ and forgetting marks outside this range all preserve lower bounds.

To compute stage $l+1$, use stage $l$ throughout. For a proposed true corner at threshold $h$, take the maximum of zero and the following quantities over its rising rays, using the corresponding endpoint mark $m'$:
$$
 \lfloor100snr_j\rfloor+ H_l(\max(0,h-q),m').
$$
Here $s,j$ are for the ray in question. This is a lower bound by the whole-edge step and the level rule. Set the cost of a flat sector to zero.

For a prescribed starting ray and remaining pair, the function `fan` minimizes the maximum cost over sector sequences with that pair, allowing at most one flat. The two hands are tried independently. The flag `need_rise` requires at least one rising ray from a true sector when set. With empty remainder the result is zero if the requirement has been met, and the cap otherwise. These computations use only necessary conditions on local sectors. In particular a flat sector places no constraint on the position of its straddling edge.

For a fixed mark, require a rise in the complementary fan if the mark itself supplies none. For marks with triple in $W$, also allow the equal-gap endpoint above, taking the smaller bound between that complementary fan and a full fan beginning at $\pm w$ and supplying a rise. Combine with the marked corner's own cost by taking the maximum. Finally set the entry to zero for triples in $W$ if $h=0$, allowing $d=0$. This proves the claimed lower-bound property by induction, including arbitrary flat sectors and exterior boundary vertices.

Running `python3 -B offset.py` prints the stage and the two bounds for threshold $2$ at the ordinary upper-right grid corner. Its two marks are $(-1,0,\alpha,1)$ and $(1,2,\beta,1)$. Either bound suffices.

```
1 361 361
10 3610 3610
20 6810 6810
30 8530 8530
38 9906 9906
44 10738 10738
```

## The three gaps of a six-layer collar

This test still gives information one layer below the exclusion in [the margin proof](margin.md) and [the half-turn proof](turned.md). Take $m=6$, in either of those placements and at an arbitrary translation. In physical coordinates let $d,h$ be the lower left coordinates and let $D$ be the gap at the upper right. In either case
$$
 d+0.9h+D=209.
$$

**Necessary condition.** Either all three gaps vanish modulo 19, or precisely two have nonzero residue and both of these are in $\{5,-5\}$.

Every tile vertex has coordinates in $\mathbb Z[1/10]$ in the basis $1,z$. One way to see this is to follow whole edges and the subdivisions they induce, starting at $X$. Every offset between breakpoints on a maximal straight block is an integer, measured by both whole-edge partitions from its common start, and the powers of $w$ have both coordinates in the indicated ring. Alternatively, only paths of whole edges are needed since each true corner can be connected along a bank to a common endpoint. Thus reduction modulo 19 is legitimate for all three gaps.

Use the ordinary filling for the collar. At its upper right it has the same first mark as in the rectangle test. At its lower left the ordinary grid supplies an $\alpha$ from $1$ to $-w^2$ of lengths 19 and 100. To measure distance from the left side use the isometry of direction vectors $v\mapsto-\bar v$, since $S(-\bar v)=-x$ for $v=x+zy$. Reflection reverses the order of the rays and the hand. For the base use $v\mapsto-wv$, since $S(-wv)=-y$. These isometries send the inward half-plane of each side to that in the iteration. At target corners on the chosen side the angle $\alpha+\beta$ can be padded to a straight angle by $\gamma$, and $\alpha$ by $\beta,\gamma$ on the unoccupied side. The opposite vertex in each case lies beyond the cap. Thus the same table applies without any global symmetry assumption.

The final iteration gives the following lower bounds (in unscaled gap units).

| Gap | Mark | Level at least one | Level two |
|---|---|---:|---:|
| $d$ | $(1,-2,\alpha,0)$ | 81 | 107.38 |
| $h$ | $(-1,1,\alpha,1)$ | 90 | 124.31 |
| $D$ | $(-1,0,\alpha,1)$ | 81 | 107.38 |

Modulo 19 the displayed equation says $d-h+D=0$. One nonzero residue alone is impossible. Three require at least $81+0.9\cdot90+81=243$. In a pair of nonzero residues, either both are in $\{5,-5\}$ or both have level two. In the latter case the weighted sum is at least $2\cdot107.38>209$. This proves the restriction. For example $d=19,h=90,D=109$ satisfies this test, so it leaves the six-layer problem open.
