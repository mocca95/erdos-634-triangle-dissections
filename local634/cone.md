# Which root owners must own an exterior side?

Use the theta conventions and free-product tree of [the current argument](current.md). Write $\gamma=\pi-\delta$, $\beta=3\delta-\pi$, and $d_i=(-1)^i w^i=\exp(i\gamma i)$. Thus $\pi/3<\delta<\pi/2$ and $0<\beta<\delta$. An owner is a root owner if its coset contains the identity label. It owns an exterior side if some non-$b$ edge of one of its tiles is on that side. Merely touching the exterior with $b$ edges need not imply ownership.

**Lemma.** Assume every $b$ edge with identity label is traversed by its tile in direction $+d_i$ at its exponent $i$. Let $F$ be any root owner with smallest and largest lower indices $m$ and $m+3(q-1)$. If
$$
(q-1)\beta<\delta ,
$$
then $F$ owns an exterior side. No restrictions on its strict descendants are required.

**Proof.** Write $T$ for $F$ and all its descendants. Distinct root branches share only the identity label. Indeed, deleting the root from the incidence tree separates the branches, and a label of a true tile corner is adjacent to its owner's coset. Among owners in $T$, only $F$ can have a true corner with identity label.

Sum the actual counterclockwise boundary vectors of all tiles in $T$. The sum is zero. Suppose $F$ owns no exterior side. No other owner in $T$ can own an exterior side either, because every exterior owner is a root owner. We group terms by whole-edge blocks as follows.

* On an internal block whose non-$b$ owner belongs to $T$, replace the entire contribution from $T$ by the negative of all outside terms on that block. These outside terms, if present, are whole $b$ edges. Their endpoints lie in the block owner's coset and also in a different root branch. Thus they have identity label, and the block owner is $F$. Each resulting vector has direction $-d_i$ for an axis exponent $i=j$ or $j+3$ of $F$. This replacement is valid even if $T$ contributes $b$ edges as well, since the two complete banks cancel by length.
* On a block whose non-$b$ owner is outside $T$, including every exterior side, retain the actual terms from $T$. These are whole $b$ edges with endpoints in the outside owner's coset. They have identity label, hence belong to $F$, and each contributes in direction $+d_i$ with $i=j+1$ or $j+2$.
* On an internal block having only $b$ edges, the two banks agree edge by edge. Pairs both in $T$ cancel. A pair with one member in $T$ and one outside would have the same endpoints and thus identity label. Their counterclockwise traversals must be opposite, contradicting the sign hypothesis. This leaves no contribution from such blocks.

There must be at least one retained vector. Every exterior side has an owner, so $T$ is a proper nonempty set of tiles. The graph joining tiles with positive-length common boundary is connected, as a generic path between tile interiors avoids the finitely many vertices. Hence some internal block has tiles on opposite sides of the cut sharing positive length. The third case forbids a $b$-only block there, and either of the first two cases supplies at least one vector.

For $j=m+3l$ with $0\le l\le q-1$, measure arguments relative to $d_m$. Since $3\gamma=2\pi-\beta$, representatives of the possible directions are
$$
 \gamma-l\beta,\quad 2\gamma-l\beta,\quad
 \pi-l\beta,\quad \pi-(l+1)\beta.
$$
They lie in $[\gamma-(q-1)\beta,2\gamma]$, by $\beta<\delta$ and $2\gamma>\pi$. Its length $\gamma+(q-1)\beta$ is strictly less than $\pi$. Projection on the midpoint direction is positive for every retained vector, contradicting their zero sum. This proves the lemma.

**Consequence.** The condition holds automatically for $q\le2$. Thus if every root owner has at most two lower indices, there are exactly three root owners under the identity sign hypothesis. Indeed a join changes the index by zero or three, so an owner's lower indices are a full progression of step three. The three exterior sides have owners in three distinct residue classes, and the lemma rules out any additional root owner. This applies in particular when all lower indices are in $[-3,0]$, with no restrictions on the size or depth of the descendant branches.

## Double angle

For the double-angle notation put $z=\exp(i\delta)$ and $d_i=(-1)^iz^i$, with $\beta=\pi-3\delta$. Under the same identity sign hypothesis, for $\beta<\delta$ the same conclusion holds when $(q-1)\beta<\delta$. Indeed $3(\pi+\delta)=4\pi-\beta$, and the four arguments of the transfer vectors relative to $d_m$ can be taken to be
$$
 \pi+\delta-l\beta,\quad 2\delta-l\beta,\quad \pi-l\beta,\quad \pi-(l+1)\beta .
$$
They lie in $[2\delta-(q-1)\beta,\pi+\delta]$, an interval of length $\pi-\delta+(q-1)\beta<\pi$. The block argument is unchanged.
