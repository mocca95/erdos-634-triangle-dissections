# The central four consecutive indices for double angle

Use the notation of [the double-angle argument](double.md). Suppose all four indices $-4,-3,-2,-1$ occur and $dg\le L$. Assume that all $b$ edges at nonzero scalar phase pair with opposite tiles of the same hand and lower index. Then the tiling does not exist. Equivalently, the argument below applies once the equality facts in §1 of [the double-angle argument](double.md) have been obtained for these four indices.

Indeed scalar lower-edge measures balance at each index, since the total lower and upper measures at exponent $j$ cancel and the upper measure equals the negative of the lower one at $j-3$. This equality together with finite support makes each measure zero. Pairing and the recurrence as in [the current argument](current.md) give $n_j\ge L^2|J_j|$. The signed polynomial identity gives $\sum(-1)^jJ_j=g$, so $dLg^2\ge L^2g$ and all the equality signs and counts follow.

The graph and path-class proof in §2 of [the double-angle argument](double.md) now gives the following oriented zero-edge steps, in units of $b$. Write $I=z^{-2},J=z^{-1}$.

| Source | Hand A | Hand B |
|---|---|---|
| $X$ | $1$ | $-I$ |
| $Y$ | $-J$ | $z^{-3},-1$ |
| $O$ | $I,-z$ | $J$ |

No cycle is possible. In the first row the directions are nonparallel. In each other row the nonhorizontal steps ascend strictly in the coordinates below, and the horizontal steps go only one way. The paths end at a common point with the same hand there. Exactly one of $Y,O$ ends horizontally.

Take the exterior side $YO$ as horizontal with positive direction $K=-J$. The staircase coordinates for index $-4$ are those of §3 with sources $Y,O$, namely $p=uK,q=-uKz^{-3}$. Its slants are $z^{-3}$ from $Y$ and $I$ from $O$, respectively. For index $-1$ use the reflected basis with sources $O,Y$ obtained by sending each vector $w$ to $-I\bar w$. Its slants are $-z$ from $O$ and $-1$ from $Y$. Both bases have identical height coordinate and horizontal scale. The slant rises are $v,u$ in the indicated orders.

Each extreme index has no exposure along its nonhorizontal axis, since the two such axes have exponents $-4,2$. Hence its two slant types occur at exactly the same generic heights by oriented boundary cancellation on slices. No cancellation removes any of these slants, since a parallel $b$ edge of the index is paired or has the same traversal sign. A generic horizontal slice between the height of $YO$ and the common path endpoint contains one interval of one extreme index, with the other absent. No extreme tile has positive area outside that height range. Indeed each of the two paths crosses a generic height exactly once, and the active index has its two opposite oriented jumps there.

Thus the height range breaks into maximal bands of one or the other index. Every band has height divisible by $uv$, since a change requires completed slants of both rises. Write the total height as $uvh$. The two extreme indices use $Lh$ zero edges, hence $L^2h$ tiles. Both indices occur, so $h\ge2$.

The left slants of each band are isolated on their own lines. For the index $-4$ they are the $z^{-3}$ runs of the $Y$ path. The other steps $-J,-1$ on that path have strictly same-sense transverse projections relative to $z^{-3}$, since $0<2\alpha<3\alpha<\pi$. No other path uses that exponent. Index $-3$ is the only one with that axis. For the index $-1$ use the reflected argument on the $-z$ runs from $O$, testing on the axis of index $-2$. The possible exterior contribution on the line $XO$ is $gb$ in units of $u$. In both cases the signed length on the tested line in these units is integral, forcing the run length to be divisible by $u$.

The top band therefore satisfies all the local hypotheses for the width argument in §3 of [the double-angle argument](double.md). Its height is at least $uv$, so the limiting top width obeys $W\ge b\lceil u/d\rceil$. At every band the widening rate downward between horizontal steps is $v/u-u/v=b/(uv)$, and horizontal shifts widen. Integrating across the full height gives
$$
 L^2h\ge 2Wh+bh^2\ge bh(2\lceil u/d\rceil+h).
$$
But $L/d=2u/d+1$ and $h\ge2$, a contradiction.

## Other placements sharing an exterior axis

For $-2,-1,0,1$ reflect the preceding proof across the symmetry axis of the target. For $-3,-2,-1,0$ the table instead reads

| Source | Hand A | Hand B |
|---|---|---|
| $X$ | $1$ | $-I,z$ |
| $Y$ | $-J,z^2$ | $-1$ |
| $O$ | $-z$ | $J$ |

Use $XY$ as the common horizontal side, $K=1$. The first extreme index $-3$ has source pair $X,Y$ and slants $-I,-J$. The second, index $0$, uses $Y,X$ and the reflected slants $z^2,z$, under $w\mapsto-\bar w$. Each extreme has an unexposed nonhorizontal axis, of exponent $-3$ or $3$, so the same band argument applies. The left slants are $-I$ on $X$ and $z^2$ on $Y$, tested on the unique axes of indices $-2,-1$ respectively. Intervening steps $1,z$ on $X$ have strictly same-sense transverse projections relative to $-I$ since $\alpha<\pi-2\alpha$, and the reflected statement holds for $Y$. Thus the width and area contradiction applies without change.

## The remaining placement

For $-5,-4,-3,-2$ the table reads

| Source | Hand A | Hand B |
|---|---|---|
| $X$ | $1,-z^{-3}$ | $-I$ |
| $Y$ | $-J$ | $z^{-3}$ |
| $O$ | $I$ | $J,-z^{-4}$ |

Use $K=I$ and $p=uI,q=-uz^{-5}$ based at $X$. Call the common path endpoint $C$. Index $-5$ has first and second paths $O,X$ with slants $-z^{-4},-z^{-3}$. Its other axis, exponent $-5$, has no exposure. The reflected system for index $-2$ is obtained on vectors by $w\mapsto-I^2\bar w$. Its first and second paths are $X,O$ with slants $1,J$. The height coordinates agree, and the only exposure of the other axis, exponent $1$, lies on $XO$. The remaining $X,O$ steps are horizontal, inward in the respective coordinates. The two paths have monotone height, and the $Y$ path has only two nonparallel steps, so again there are no cycles.

In these coordinates $O$ has height $gb$, since $z^3=2\cos(3\alpha)-z^{-3}$. The whole exterior $XO$ therefore lies at heights at most $gb$. Index $-5$ can only have its two slant types at the same generic heights, necessarily above $gb$ because they include steps on $O$. Above $gb$ both extreme indices thus obey the band argument. In the first system $O$ is the left path. The orientation of the active slants forces this order on every interval of generic heights by the oriented crossing count, with $X$ the left path in the reflected system.

Some band of index $-5$ must occur, since the index occurs and has positive area. Every such band has height divisible by $uv$. Any band of index $-2$ that follows a band of $-5$ also has height divisible by $uv$. At the common endpoint exactly one terminal step on $X,O$ is horizontal. Thus the top band lasts at least $uv$.

At the top the left slant run is again isolated. In index $-5$ test the $-z^{-4}$ runs of $O$ on the axis of index $-4$. Intervening $I,J$ steps have the same strict transverse sign since their ratios to $-z^{-4}$ are $-z^2,-z^3$. For index $-2$ test the $1$ runs of $X$ on the axis of $-3$. The intervening $-I,-z^{-3}$ steps both increase ordinary physical height. When the top band is of index $-2$, the tested $1$ runs there are not on $XY$, since this band necessarily follows a $-5$ band with $-z^{-3}$ steps. No other path uses either of these tested directions. The limiting top width therefore satisfies $W\ge b\lceil u/d\rceil$.

Let the combined height of all $-5$ bands be $uvh$. Their $Lh$ zero edges give a total of $L^2h$ tiles of this index. The widening estimate applies throughout the common height range above $gb$. Integration over the $-5$ bands alone gives
$$
 L^2h\ge 2Wh+bh^2\ge bh(2\lceil u/d\rceil+h).
$$
Indeed the smallest integral of the strictly increasing lower width profile over these bands is attained if all of them occupy the topmost $uvh$ units. As in the three-index estimate this forces $h=1$, $W=ub$ and equality throughout. The $-5$ band is a single band ending at $C$, and there are no horizontal shifts in its interior.

Consequently all $v$ steps $-z^{-3}$ of $X$ are consecutive. They are either terminal or followed by precisely $u^2$ steps $-I$. Return to the ordinary coordinates $p'=u,q'=-uz^{-3}$ of index $-3$. Relative to the abscissa of $C$, this single $-z^{-3}$ run has abscissa zero if terminal and $u^3$ otherwise, since $-bI=-up'+vq'$. A $z^{-3}$ run on $Y$ has relative abscissa $v k$ for some nonnegative integer $k$, since the only other step is $-bJ=-vp'+uq'$. In the first case $X$ ends in hand $A$, so $Y$ ends in $-J$ and every such $k$ is positive. In the second case $v\nmid u^3$. Hence there is no opposing run on the line in either case. The integral signed lengths on this axis of index $-3$ require $u\mid v$, impossible. Reflection also covers $-1,0,1,2$.

## Scope

At most four lower indices under the phase-pairing hypothesis therefore cannot suffice when $dg\le L$. To see that the list is exhaustive in the case of four indices, first obtain equality and the signed counts at each index as above. If the minimum $m<-1$, the lower extreme forces the two next lower indices $m+1,m+2$ by the signed argument of [the current argument](current.md). If the maximum $M>-2$, it forces $M-1,M-2$ by reflection. When both conditions hold and four indices occur this requires consecutiveness. If $m=-1$, the three exterior powers require $-1,0,1$ among the lower indices, and the upper argument gives $M=2$. Reflect the case $M=-2$. Finally the exterior powers exclude $m>-1$ or $M<-2$.
