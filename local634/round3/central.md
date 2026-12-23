# A compulsory reversed unpaired side

Let $f=e+1$, $e\ge3$, $L=b=e+f$, $1\le t\le L$. Take the theta triangle of sides $tfb,tfb,teb$ and tiles of sides $ef,b,f^2$. Use the [orientation and owner conventions](../current.md). Assume all lower indices are in $[-3,0]$. Put $d_i=(-1)^iw^i$. A pair is a whole $b$ side matched exactly by another of the same hand and index with opposite sign. Its tiles form a parallelogram. Edges not in such pairs will be called unpaired.

**Theorem.** In any such dissection some unpaired $b$ side at the identity of the owner labels must be traversed in direction $-d_i$ at its exponent $i$. In particular such an unpaired side also exists at additive scalar phase zero.

For $e=9$, $t=19$ this is a restriction on the theta candidate for $6859$. It permits arbitrary T-junctions and all phase behavior in nonroot branches. The assertion is conditional on the interval of indices. It does not exclude tilings with a reversed unpaired side.

## 1. Reduction to three paths, allowing paired sides at the identity

Assume the contrary. We explain why the path and branch geometry used in the proof still applies even though paired sides at the identity are allowed.

Group the root owners by their residue of lower index modulo three. Equivalently identify the generators of root owners in each group in the free product of [the current calculation](../current.md), leaving all strict-descendant generators unchanged. No formerly nonidentity vertex label becomes identity. Indeed along the reduced path from the root, only the first owner can be a root owner. The rest are all distinct strict descendants. Two strict descendants through different root owners can now attach at the same coordinate, which is allowed. All their original factors still occur separately. The resulting three head groups and their descendants satisfy the same endpoint balances and block rules. In particular every whole block with axial sides still belongs to just one group or one strict descendant. Different groups with their descendants meet only at identity labels. Each exterior side has an axial owner and the three sides represent different residues, so the groups have nonempty heads $F,G,H$ with index sets contained in $\{-3,0\},\{-2\},\{-1\}$ respectively. No geometric connectivity of a head is used.

At an identity vertex consider the true tile sectors, excluding a straddling side at a T. As in [the angle calculation](../theta.md), for an angle of $m\pi$ the counts of $\alpha,\beta,\gamma$ are $3m-2r,2m-r,r$. A ray has color determined by its sign against $d_i$. A $\beta$ or $\gamma$ preserves this color in counterclockwise order, while an $\alpha$ reverses it. A positive traversal of the $b$ side in the $d_i$ convention gives the change $+\to-$ at $\alpha$, a negative traversal the reverse. The $\alpha$ changes thus alternate. Each negative $\alpha$ belongs to a removed pair and has a $\gamma$ next to it in that pair. At either endpoint such a pair uses one $\alpha$ and one $\gamma$.

* On a straight sector $r=0$ would require three $\alpha$ and no $\gamma$, impossible. Thus $r=1$.
* On a full vertex $r=0,1$ are impossible since at least two negative $\alpha$ would require at least two $\gamma$. At $r=2$ there is exactly one negative $\alpha$ and at least one pair. Removing pairs leaves either one $\alpha$ and one $\gamma$, or neither. At $r=3$ there is a $\beta$ and three $\gamma$, all three unpaired.
* The base corners have $\alpha+\beta$, and the apex has $\alpha$, with no pairs there.

Summing the lower-edge endpoint balances at identity over all indices gives equal totals of $\alpha$ and $\beta$: each $b$ edge there has one $\alpha$ end and one $\gamma$ end, and one lower-edge arrow begins there. The other end of the arrow is at $\beta$. Thus there is exactly one full vertex $E$ with $r=3$, by the listed counts.

Direct the remaining identity $b$ sides from $\alpha$ to $\gamma$. Their only sources are $X,Y,O$, and their only sink is $E$. They cannot straddle an identity endpoint, since any two such endpoints on the same block are separated by a multiple of $b$. At a through vertex the class rule of [the path proof](../theta.md) still works. In traversing the fan, a removed adjacent pair contributes an exponent change of $2+1=3$, and a $\beta$ contributes $-3$. Hence the unpaired incoming and outgoing edges have the same class. The same three path lists result, in units of $b$,
$$
 X:\ z,-w^2,1,\qquad Y:\ -1,z^2,-w,\qquad O:\ w,-z .
$$
Each list is in an open semicircle, so there is no cycle. Reflect to make the last steps $1$ on $X$, $-z$ on $O$, and one of $z^2,-w$ on $Y$. This uses the common hand at the sink, where all three $\gamma$ rays have the same color.

In taking branch boundaries, removed pairs lie in one group and cancel. Every remaining edge on a cut between groups uses an unpaired identity side on one bank, by the whole-block argument of [the terminal-side calculation](../terminal.md). On a $b$-only block the two signs would be opposite, so a cross-group match is excluded by assumption. In particular the supporting-line proof still forces at least $f$ steps on the last $1$ run of $X$ and on the last $-z$ run of $O$: a shorter run would align edge by edge with a $b$-only opposite bank in another group. The two single-index head imbalances are unchanged by canceling pairs. The cost formula for terminal root owners with zero opposite departures is **not** used.

One detail for the [lifted ascent](lift.md) is that an identity vertex might now be entirely internal to a group. To ascend from a true corner, stop at a path endpoint or on the exterior. At any remaining true corner all true sectors belong to the same group. Indeed if consecutive true sectors from different groups shared a ray, their common positive-length interface would be on a cross-group block. At least one of the two edges along the ray is then a $b$ side at identity, unpaired and starting at the vertex. At a T the true fan is connected, so the same reasoning applies. For $H$, a path point where two groups meet in the fan is on $X$ or $O$. Its own unpaired sides lie on those paths, and its axial exponents $-1,2$ can face only the $z,-w^2$ steps of $X$ or the $-z$ steps of $O$. A through vertex with just the $Y$ path cannot involve $H$: the unpaired corners use no ray of exponent $-1,2$, and each intervening paired sector or $\beta$ preserves the axial residue modulo three. Reflect this argument for $G$. The ascent can therefore continue as at a nonidentity vertex wherever it has not yet reached one of the specified paths. On the exterior the side branch can have true corners off its own exterior side only at path points, by the same block rule (a branch meeting such a side along a tile edge contributes an unpaired $b$ edge). At the target corners $H$ can occur only at $X,O$, and symmetrically for $G$. Consequently the semigroup and ascent arguments also hold with the grouped heads. All projections to strict-descendant factors are unchanged.

## 2. Heights and the two boundary counts

Let $W,Z$ count respectively $w,-z$ on the $O$ path. Denote by $D_H,D_G,D_F$ the height spans in the three local systems of [the short base proof](short_base.md), with reflection at $G$. The one-interval slice descriptions give
$$
 D_H=eW,\qquad D_G=eZ,\qquad D_F=f(tf-W-Z)>0.
$$
Only actual path steps enter these counts. The equations follow by projecting the paths from $O$ in the three systems. In particular $W+Z<tf$.

**The terminal branch must be tall.** Put $B=f(e^2+1)$. If $D_H<B$, the [strengthened projection](sharp_height.md) and [the elimination of index $-2$](no_minus2.md) show that the entire branch of $H$ has no index $-2$. These proofs concern strict descendants only. The earlier height hypothesis in [the lifted width argument](deform.md) is used only to obtain a lift without wrap. The sharpened bound supplies that lift here. The width argument now forces the last $-z$ run to have at least $ef$ steps. It also gives divisibility by $f$ for any isolated $z$ run. The concluding argument of [the short base proof](short_base.md) applies: $Z\ge ef$, the $X$ path has at least $f$ terminal $1$ steps and hence $W\ge2f$ by the imbalance. This forces $D_F<e^2 f$. The base branch is pure in indices $-3,0$, and its top band forces at least $ef$ terminal $1$ steps. Thus $W\ge f^2$, contradicting $W+Z<tf$. We conclude
$$
 eW\ge B,\qquad W\ge ef+2.
$$

**The opposite branch cannot be small.** If $Z\le L$, [the opposite-side count](opposite.md) gives $W\le tf-f^2\le ef$, impossible. It uses no restriction on the number of paired identity edges. In particular in the terminal group the remaining paired edges simply give whole rectangles.

**The remaining case.** Now $Z\ge L+1$ and
$$
 D_F/f=tf-W-Z\le Lf-(ef+2)-(L+1)=e^2-3.
$$
By [the short base lemma](short_base.md) the branch of $F$ uses only $-3,0$. Its synchronized bands have positive total height at least $ef$, giving
$$
 Z\le Lf-(ef+2)-e=ef-1 .
$$
Thus $D_G<e^2 f$ and the [elimination lemma](no_minus2.md) after reflection removes index $-1$ from the branch of $G$. These are exactly the hypotheses of [the long-side argument](long_general.md), which gives the final contradiction.

The three cases are exhaustive under the assumption on the unpaired identity edges. This proves the theorem.
