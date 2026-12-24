# An imbalance forced at a mixed parent

Use the [owner tree and orientation rules](../../current.md) at $e=9$, $f=10$, $b=t=19$ and $D=10,9$ for theta and double angle. Call an owner mixed if it has at least two lower indices. These indices are all in one class modulo three. Here we retain the **parity** of the index within that class.

Take an attachment label $\lambda$ other than the identity, with parent owner $P$ and at least one child. Use the local phase $r\in\{1,\ldots,18\}$ of this label measured from the attachment of $P$ as in the owner tree. Use the original local coordinate, before any reversal at odd indices. Along a positive $d_i$ edge of length $\ell$ the scalar phase increment is $(-1)^i\ell/(10D)$ modulo 19. Indeed $10D$ is the long side $c$, and this rule agrees with the factor increments in both families.

* Let $M$ be the number of tiles in the entire forest beyond $\lambda$, divided by 19. Let $S$ be the sum of signs on all their short edges divided by 19. A positive traversal follows $d_i$, and all tile boundaries run counterclockwise.
* Let $h$ be the signed number of short edges at $\lambda$ belonging to its immediate child owners and having exponent in the axial residue class of $P$. Set $W=h-DS$.
* For each lower index $j$ of $P$, let $b_j$ be the signed number of its short edges at $\lambda$. Set $19Z=\sum_j(-1)^j b_j$.

**Theorem.** A realization of 6859 requires an attachment with a mixed parent and
$$
 19|S|\le M,\qquad |W|\le 10M/19,\qquad
 M\le |W|+(2r-19)Z.                                          \tag{1}
$$
In particular $Z$ is a **nonzero integer** there, with $(2r-19)Z>0$. The parent must supply at least
$$
 19\left\lceil\frac{9M}{19|2r-19|}\right\rceil
$$
short edges at this label even after cancellation in each index. If the forest has fewer than $19\cdot37$ tiles, the even and odd signed totals are both nonzero. Below $19^2$ tiles they have opposite signs.

## Two exact identities

All quantities have the same definitions in any descendant forest. For one of them let $K$ count the short edges of its top owners at their attachment, and $B$ their signed count. Use $\mu$ to index the next forests, through nonzero coordinates of the top owners. Then
$$
 M=K+\sum_\mu\big(M_\mu-(2r_\mu-19)Z_\mu\big),\qquad
 19S=B+\sum_\mu W_\mu.                                           \tag{2}
$$
This applies also to the full tree rooted at the identity, with $M=19S=361$.

For the first identity fix a top owner and an index $j$. Reverse phase for odd $j$, so the arrow along the lower edge from the short endpoint to the opposite corner moves forward for positive traversal on the short side. Write $P_i,Q_i$ for the positive and negative departures at the resulting phase $i$. By [endpoint conservation](../../round8/theta/README.md#2-component-counts), $P_i-Q_{i+1}=J$ is constant, and $19J=\sum_i(P_i-Q_i)$. This calculation needs no terminality. Writing $d_i'=P_i-Q_i$, summing the recurrence gives
$$
 \frac1{19}\sum_i(P_i+Q_i)
 =P_0+Q_0-\frac1{19}\sum_{i=1}^{18}(2i-19)d_i'.
$$
Indeed $Q_i=Q_0+(19-i)J-\sum_{k=i}^{18}d_k'$ for $i>0$. The coefficient $2i-19$ changes sign at an odd index. At a nonzero label with no child, all short sides pair within the parent at fixed hand and index, so the signed count vanishes. Summing proves the first formula.

For a cut at $\lambda$ form the Laurent polynomial $H$ of total oriented boundary lengths in the descendant forest, in 19-units, with exponent given by direction and sign given by traversal against $d_i$. Its coefficients are integers. Indeed, at each lower index in each owner, the signed long lengths are $D\rho_j,D\tau_j$ and the short coefficients are signed counts, by the same endpoint argument. We have
$$
 H(X)=(D+(19-D)X+DX^2)C(X),\qquad C\in\mathbb Z[X,X^{-1}].
$$
The vector sum vanishes at $-w$, whose minimal polynomial up to scalar is the displayed primitive quadratic. Apply Gauss's lemma after clearing negative powers. Each owner and index contributes $(19+D)J$ to $H(1)$, so $C(1)=S$.

On the axial residue class of the parent the coefficients of $H$ are exactly the signed child counts in $h$, separated by exponent. On the other two classes the coefficients are negatives of the parent short counts at this label. This is the [block cut argument](../../current.md) with all parent indices allowed. Across the cut only the parent and top children can contribute, since only their cosets meet the attachment. On an owned block use its entire two-bank cancellation when the owner is in the forest, or keep just the inside short edges when it is outside. On a short-only block two inside terms cancel. Across the cut the inside term is the negative of the outside one. There are no parent short sides in its axial class, and the parent can have no long side off that class. In particular
$$
 h-\sum b_j=(19+D)S,\qquad \sum b_j=W-19S.                       \tag{3}
$$
Summing the latter over next forests gives the second identity of (2).

Writing $c_i=[X^i]C$ and $p$ for the parent residue, we have for every $j\equiv p\pmod3$
$$
 -b_j=[X^{j+1}]H+[X^{j+2}]H
 =19(c_j+c_{j+1})+D(c_{j-1}+c_{j+2}).
$$
Use zeros at unoccupied indices. The last terms cancel after summing with $(-1)^j$, proving $Z$ integral. This also proves integrality of $M$ by induction from (2).

## Finding the attachment

The [theta](../extreme/theta.md) and [double-angle](../extreme/README.md) exclusions guarantee at least one nonidentity attachment. Some such attachment must have $M\le |W|+(2r-19)Z$, since otherwise (2) at the root gives $M_{\rm full}>19S_{\rm full}$ by $K\ge B$. Choose a deepest one. For each of its next forests the strict opposite inequality holds. Thus
$$
 M\ge K+\sum_\mu |W_\mu|\ge |19S|.
$$
Also $h$ selects a subset of the signed count $B$. Therefore
$$
 |W|=\left|h-\frac{D}{19}B-\frac D{19}\sum_\mu W_\mu\right|
 \le \frac{10}{19}\left(K+\sum_\mu |W_\mu|\right)\le\frac{10M}{19}.
$$
Indeed each of the $K$ signs has coefficient of absolute value $D/19$ or $(19-D)/19$. This proves (1). More precisely,
$$
 |2W+(2D-19)S|=|2h-B-\sum_\mu W_\mu|\le M
$$
since $|2h-B|\le K$. Thus when $S=0$ we even have $|W|\le M/2$.

If the parent has just one index $j$, then $H$ is supported in $[j,j+3]$ and $C$ in $[j,j+1]$ by the two end coefficients. Thus $b_j=-19S$, $W=0$ and $|Z|=|S|$. This contradicts (1) since $M>0$ and $|2r-19|\le17$. Finally, if $M<37$ then $|W|<20$. If only one parity contributes to the sum, (3) implies $19\mid W$, allowing $W=0,\pm19$. For $|W|=19$ we would need $M\ge37$ since $19^2/10=36.1$. For $W=0$ we again have $|Z|=|S|$. Both parities must therefore contribute. For $M<19$ we have $S=0$ and $|\sum b_j|=|W|<10$, whereas $|\sum (-1)^j b_j|\ge19$. This proves the final assertion.

## Test of the bound

The [earlier theta data](../../phase_obstruction.md) at $t=19$ have a 38-tile child at $r=10$. Its current is zero and $h=1$. The child boundary coefficients in the $d_i$ convention are $(10,-1,1,-10)$ at $-2,-1,0,1$. The parent at indices $-3,0$ gives $b_{-3}=-9$ and $b_0=10$. Thus $M=2$, $W=1$, $Z=1$, and the necessary inequality is attained. The child's two long parallel banks require opposite signs on many more parent edges than the signed totals alone suggest. These are counts of a relaxation. The [geometric exclusion](../../positive_leaves.md) applies to that particular arrangement. The cut test by itself does not decide the other forests.

Run `python3 -B local634/round9/tree/transfer_check.py` for finite tests of the phase and coefficient calculations, the small-population deduction and this example.
