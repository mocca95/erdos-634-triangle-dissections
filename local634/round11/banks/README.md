# From an outside bank to actual grid tips at 6859

Tony Montero Canete · [Erdős 634](https://erdosproblemaday.com/problem/634)

Use either isosceles candidate, with tile sides $a=9D,b=19,c=10D$ opposite $\alpha,\beta,\gamma$ respectively. Here $D=9$ in double angle and $10$ in theta. Use the [owner and label tree](../../current.md) and [phase conventions](../../round8/theta/README.md#2-component-counts). Call a label isolated in an owner if no other owner meets it.

## A bank lemma

Consider an interval of consecutive whole $b$ sides in a bank on a straight line. Assume the tiles on this side are translates along the line. Let $\lambda$ be the common label of the bank vertices, and let $P$ be their owner. The tiles do have a common owner as shown below. In its cyclic factor of order 19, let $d=\pm1$ be the step from the short side to the opposite tip of such a tile.

**Grid theorem.** Suppose $1\le k\le9$ and the labels at steps $1,\ldots,k-1$ from $\lambda$ in direction $d$ are isolated in $P$. Every consecutive $2k-1$ tiles of this bank contain the base of an ordinary scale-$k$ grid in the dissection. The base covers the middle tile's short side. The $k^2$ tiles in the grid all belong to $P$. No assumption on label $\lambda$ itself or on the tiles facing the bank is needed.

An ordinary grid is a triangular array obtained by the usual parallel subdivisions of a copy of the tile scaled by $k$. The tile tips on a translated row are on a line parallel to the bank. At an interior joint two bank tiles leave exactly $\beta$ between their axial edges. This is the least tile angle and so the joint has one intervening triangle. It shares a positive length of each axial edge, proving common ownership. Its two lengths either match those edges, forming the usual join of the grid, or interchange them. In the first case its short side connects successive tips and has label $\lambda+d$ in cyclic notation. When isolated, that short side is exactly paired by half-turn in the same hand and index, by the [pairing rule](../../round10/positions/README.md#2-interpolation-between-two-labels). The opposite tile therefore starts the next translated row, in the same orientation. The same step $d$ applies again.

Here is why interchanged joins do not invalidate the theorem. Call an end of a row constrained if the outward slant there is a continuation of equal whole sides on that bank of the slant, beginning opposite a whole side of *different* length at a common start. The history $h$ counts earlier sides in this string, excluding the current one. In particular an interchanged join constrains both subrows at their new ends with history zero. Use histories $h\le9-k$ at a row with remaining scale $k$. For $k\ge2$ its end tip is straddled on this slant by the opposite partition, since all lengths $ia,ic$ for $1\le i\le8$ are pure. Indeed the number of short sides in a partition is a multiple of $D$. After dividing by $D$, a competing partition of $9i$ would give $9u=19n+10v$ with $1\le u\le8$, impossible modulo 10 and by size. For $10i$ one gets $10u=19n+9v$, impossible modulo 9 and by size. When the usual join beside the end supplies a next row via pairing, that row inherits the constraint with $h+1$ on this same straight line. The slant of the new end tile continues the old slant on the same side of the line.

First, a nonempty translated row constrained at both ends has length at least $k$. Induct on $k$, the assertion being immediate at one. If necessary truncate at the first interchanged join, keeping the prefix and its new right constraint. A single tile cannot have its tip straddled on two distinct lines. Otherwise all joins of the prefix are usual, producing a row shorter by one with both constraints and remaining scale $k-1$. This proves the claim. Consequently a row of length at least $k$ constrained at one end has an ordinary scale-$k$ grid at that end. Its first $k$ tiles read from the constraint have only usual joins, since an interchange earlier would give a doubly constrained shorter row. Pair across the joins and induct with the inherited constraint.

Finally in a window of $2k-1$ tiles an interchange leaves a subrow of length at least $k$ on one side of it. The grid at its new constrained end covers the middle tile. If all joins are usual and $k>1$, pair them and apply induction in the first $2k-3$ of the $2k-2$ new tiles. Supporting the resulting grid by its $k$ original tiles and their $k-1$ joins gives the desired grid covering the original middle tile. This proves the theorem.

## A geometric filter for a sole child

Consider the [1,488 connected-transition candidates](../../round10/small/README.md#3-connected-transition-at-one-index) for a terminal owner $F$ of 76 tiles not incident to the root. Assume $F$ is the **only child at its attachment label** $\lambda$, with parent $P$. Other attachments in $P$ are allowed. Every exposed axial bank of $F$ is faced by consecutive whole short sides at $\lambda$ from $P$. Indeed these sides must come from owners at $\lambda$, and $F$ itself cannot supply them since its axis exponents have a different residue modulo three from its short sides.

The two axes of $F$ have exponents $j,j+3$. For a short side of exponent $i$ the lower index is $i-1$ or $i-2$, determined by the common residue class of $P$. Hence all outside bank tiles have **one common hand**, even across the two axis directions. In particular a given bank has translates only. Orient the physical picture so the acute basis of the [enumeration](../../round10/small/README.md) is positively oriented, allowing a reflection. For runs traversed with $F$ on the left the outside tiles have one common choice of their first side to the tip, either $c$ or $a$.

Suppose the first $m-1$ labels on *each* side of $\lambda$ are isolated in $P$, where $1\le m\le9$. Use all $1\le k\le m$. For a bank of $n\ge3k-2$ short sides take the first and last windows of $2k-1$. The first grid starts at an edge of index at most $k-1$ and the last at an index at least $n-2k+1$, starting from zero. The tip depends affinely on this index. By convexity the hypothetical target contains both tip positions obtained by substituting **exactly** $k-1$ and $n-2k+1$. The positions are test points, possibly between actual tips.

In physical coordinates times 19 in a unit acute basis, let $s=\pm1$ be the sign of traversal along a bank and $z=s$ for the first axis or $-s$ for the second. Take $h=1$ for $c$ first, $-1$ for $a$ first. The displacement of a scale-one tip from its first vertex, in the running and transverse coordinates respectively, is
$$
 \left(\frac{19(19+hD^2)s+(181D^2-361)z}{2},\ -90D^2z\right).
$$
Indeed the projection along traversal before scaling is $(19+hD^2)/2$ by the cosine rule, and the perpendicular height is $90\sin\delta$. Use $\cos\beta=(181D^2-361)/(180D^2)$ and $\sin\beta=19\sin\delta/D^2$. The grid multiplies this displacement by $k$.

## Exact fitting in a triangle

Write $E=19-D$, $C=\cos\delta=E/(2D)$ and $S=\sin\delta$. A finite set of Cartesian points $(x,y)$ fits by translation in the target with horizontal base and apex above if and only if
$$
 2C\max(-y)+\max(Cy+Sx)+\max(Cy-Sx)\le361 E S .
$$
Indeed place the lowest point on the base line, and the two upper side inequalities give the interval of possible horizontal translations. Moving higher cannot help. In minimizing the left side over rotations, some hull edge is parallel to a target side. Between successive such orientations the maximizing vertices stay fixed, and the positive left side has second derivative equal to its negative. Both reflection choices are covered since the target is isosceles.

In [check.py](check.py) put $H=4D^2-E^2$ and $L=19\cdot180D^2\cdot2D$. A test point $(x,y)$ in scaled acute coordinates represents
$$
 (2D(180D^2x+(181D^2-361)y)+i\sqrt H\cdot180\cdot19y)/L .
$$
To send a hull edge with numerator $u+i\sqrt H v$ to a target direction, multiply by $(u-i\sqrt H v)(a'+i\sqrt H b')$ with $(a',b')$ one of $(2D,0),(E,1),(E,-1)$, allowing both overall signs. Divide by $2D\sqrt{u^2+Hv^2}$ to normalize. Thus the fit comparison can be squared with integer operands. The hull is computed before this linear coordinate change.

## Contacts and the two directions of propagation

We also apply a test **without assuming a sole child**. Place the two outside triangles on the first and last short side of every exposed bank. Each bank has at least $D$ short edges by its length divisibility by both 19 and $D$, so the first and last are distinct. At an interior junction in a bank the left and right triangles cannot both have $\gamma$ at the junction, since $2\gamma>\pi$. Consequently the letter $h=1$ (starting with $\alpha$, ending in $\gamma$) cannot be followed by $h=-1$ (starting with $\gamma$, ending in $\alpha$). Thus the first and last hands on a bank allow just three choices. The [contact check](contacts.py) tries them, rejecting interior overlaps with the original terminal cells and with the other placed triangles. Separating-axis tests compare projection intervals on each polygon edge normal, allowing equality at endpoints. The coordinate axes need only the bounding-box test. All calculations have integer coordinates since the tip formula has even numerator. This rejects **32 of 1,488** connected-transition candidates even allowing siblings, in each family. These are counts of the enumeration, with its normalization and multiplicities.

For a sole child retain only the uniform choices passing the same contact test. In addition to the symmetric test with both gaps at least $m$, one can ask for one gap at least 9 and the other at least $m$. A gap is the distance from $\lambda$ to the next nonisolated label in that cyclic direction. The asymmetric hypothesis applies for $m=1$ whenever $\lambda$ is the only outgoing attachment of $P$, since the two gaps then sum to 19. The bank group with $z=1$ goes in one cyclic direction and the group with $z=-1$ in the other. Indeed the oriented traversal signs on consecutive positive axes $d_j,d_{j+3}$ compare to the two acute basis vectors by the same overall sign. The outside short traversals reverse the bank traversal. Meanwhile the two outside lower indices differ by three, so the step from the short side to the tip, given by its traversal sign times $(-1)^{\text{lower index}}$, picks up a relative minus sign. A global reflection only reverses the overall convention. We try either assignment of the longer gap to the two groups.

## Results and limitations

Run `python3 -B local634/round11/banks/check.py` from the repository root. Here are counts left by the contact and fit tests together, **under the sole-child assumption**. In the symmetric columns both gaps are at least $m$. In the asymmetric columns one is also at least 9.

| $m$ | Double angle, symmetric | Theta, symmetric | Double angle, asymmetric | Theta, asymmetric |
|---:|---:|---:|---:|---:|
| 1 | 1158 | 1050 | 910 | 722 |
| 2 | 1158 | 946 | 862 | 662 |
| 3 | 1070 | 866 | 774 | 626 |
| 4 | 990 | 758 | 774 | 550 |
| 5 | 854 | 646 | 662 | 550 |
| 6 | 766 | 550 | 610 | 462 |
| 7 | 662 | 438 | 550 | 438 |
| 8 | 550 | 398 | 486 | 398 |
| 9 | 462 | 314 | 462 | 314 |

The code separately identifies the six [residue records with 18 different triples](../../round10/positions/README.md#4-verification-and-limit). They comprise 372 entries. All pass the unrestricted contact test. With a sole child, 312 in double angle and 288 in theta survive at $m=1$ in the symmetric test, falling to 108 and 64 at $m=9$.

Fit allows arbitrary rotations and translations and uses only some necessary positions. It does not impose the full relative order of adjacent banks, actual tiling of the surrounding area or compatibility with all other owners. These results do not settle the other terminal configurations or the existence of a 6859-tile dissection.
