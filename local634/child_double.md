# Classification of a minimal isolated child for double angle

Let $v=u+1$, $u\ge2$, $L=b=u+v$, $a=u^2$, $c=uv$. Use the counterclockwise hands and phase convention of [the double-angle argument](double.md). Use a separate cyclic factor of order $L$ per owner as in [Paliy's component method](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/DOUBLE_THREE.md). The argument is the $d=1$ completion of [Paliy's forced array](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/DOUBLE_FIVE_CUT.md), where the last cell at layer $L-1$ is now permitted.

Suppose a nonroot single-index owner $G$ has exactly $2L$ tiles, no descendants and nonzero signed boundary polynomial. Write $j$ for its index. We claim its union is a pentagon in the following list, with the tile arrangement specified below. In coordinates measured along the two rays of a suitable $\beta$ corner, in units of $u$, the vertices are
$$
 (0,0),\ (Lw,0),\ ((L-1)w,h),\ (h,h),\ (0,L),
 \qquad \{w,h\}=\{u,v\}.                                     \tag{1}
$$
Either axis can be the longer one. At the end we impose isolation to obtain stronger raw perimeter and reflex-angle tests.

## Array

The current of $G$ vanishes. Indeed at nonattachment labels all $b$ edges pair exactly with opposite triangles of this owner and the same hand, as no other owner is incident to such a label. Thus $P_r=Q_r$ away from coordinate zero. The phase recurrence then gives at least $L^2$ tiles for nonzero current, exceeding $2L$. Hence $P_r=Q_r=1$ everywhere. The nonzero signed polynomial forces the two tiles whose $b$ sides have attachment label to consist of one of each hand with the same sign $\sigma$, since the signed totals agree. Take coordinate rays $\sigma z^j,-\sigma z^{j+3}$ in either order. The triangles of sign $\sigma$, called positive here, have a $\beta$ corner followed by sides in the two positive axial directions, of coordinate lengths $u,v$ in either order. The negative triangles are their half-turns.

Minimize a generic positive linear form on the owner. Its unique minimizer has attachment label. Indeed the owner occupies strictly less than a half-plane there. Away from the target corners there must be a true corner outside the owner, even if a tile straddles the point. A target corner would have identity label, unavailable in this coset. The minimum cannot be a negative $\beta$ corner or a positive $b$ endpoint by the axial directions, and there is no negative $b$ endpoint of attachment label. Thus it is a positive $\beta$ corner. Set it at the origin. Call the lengths of its two axial sides $w,h$. At this first cell the hypotenuse label is nonattachment, so the opposite cell completes the rectangle.

Here is the wall condition on the two axes. On the other bank opposite either initial edge there is either the exterior or an initial string of $b$ edges. A non-$b$ owner belongs to $G$. No such opposite edge can straddle the origin by minimality. Nor can a $b$ edge straddle it. Back to the common block start both banks would consist of $b$ edges by minimality, and their breakpoints coincide. An opposite non-$b$ edge starting at the origin or after any number of $b$ edges would begin a negative tile at a $b$ endpoint with attachment label, impossible. Therefore after an initial string of $k$ identical supplied axis edges for $1\le k<L$, the endpoint is on a wall or straddled by the other bank. Indeed each of $a,c$ is coprime to $L$.

At a site $(iw,j'h)$ of layer $t=i+j'$ in the first array, the propagated phase is $t$ or $-t$ depending on which rectangle comes first. Choose the local sign to call it $t$. A positive triangle of the first hand there has $b$ phase $t+1$ and the other hand has $b$ phase $t-1$. At each of the two sites of layer one the preceding rectangle and the wall condition leave angle $\beta$. Indeed the preceding rectangle occupies the angle $\pi-\beta$ between the ray back toward the origin and the other positive axial ray. The opposite bank is straight there, leaving $\beta$. This forces a single $\beta$ corner by irrationality. Its nonzero phase makes it a tile of $G$. The two sites cannot both choose the first hand, since only one opposite pair is available at phase two. They cannot both choose the other hand, since only one positive tile of that hand is available at the attachment.

Exchange axes if needed so that $(0,h)$ uses the other hand and $(w,0)$ continues the first hand. For each successive site $(tw,0)$ with $2\le t\le L-1$, the same wall condition and the preceding rectangle force the $\beta$ corner. The other hand is impossible, as its phase $t-1$ already contains an opposite pair. Until $t=L-1$ the first hand pairs to complete a new rectangle. At $t=L-1$ its $b$ edge has attachment label. Thus there are $L-1$ full rectangles of size $w\times h$, side by side from the origin, and the two terminal triangles at $(0,h)$ and $((L-1)w,0)$. These exhaust all $2L$ tiles, giving (1).

## Parent counts and the reflex corner

Assume in addition that $G$ is the only branch at its nonroot attachment label in the parent owner. On all its exposed axis segments the opposite bank then consists of whole $b$ edges of the parent. More explicitly, on a block owned by $G$ the other tiles contribute only $b$ edges. They belong to the parent by isolation and have the common attachment label. There is no exterior axis segment. The axis portions exposed by (1) are covered exactly. Along either axis the argument at the origin starts the opposite bank, which consists of whole $b$ edges up to the other endpoint since the axis length is a multiple of $b$. At the reflex point the terminal triangle's axial leg ends in the bank opposite the underlying rectangles. A parent edge on that bank cannot straddle the point. The remaining exposed length of the upper return is again a multiple of $b$. The lengths and the forced numbers of parent edges are

| Exposed segment | Physical length | Parent $b$ edges |
|---|---:|---:|
| Long bottom | $uLw$ | $uw$ |
| Upper return | $u((L-1)w-h)$ | $u(w-1)$ |
| Short axis | $uL$ | $u$ |

In particular the raw parent count on these axes is exactly $2uw\ge2u^2$. The long banks have opposite directions, and the smaller of the two counts is at least $u(u-1)$. Their signed difference alone is just $u$. This lower bound concerns actual edges at one label.

For the four consecutive lower indices $-4,-3,-2,-1$, suppose that the parent uses only $-4,-1$ and that $j=-3$ or $-2$. Call the child's lower axis the axis of exponent $j$, the upper that of exponent $j+3$. For $w=v$ the reflex corner at $(h,h)$ has remaining gap $\pi-2\alpha=\alpha+\beta$. Indeed the terminal triangle at $(0,h)$ has angle $2\alpha$ at the reflex point, in addition to the straight underlying bank. Hence the adjoining parent $b$ edge on the upper return of (1) cannot show $\gamma=2\alpha$ there. An equivalent local obstruction uses the angle coefficients $\pi-4\alpha=\beta-\alpha$, which is not an allowed nonnegative sum.

If the long direction is the child's lower axis, the opposing $b$ edge is traversed by its parent toward the reflex point. If it is the upper axis, the opposing traversal is away from this point. This follows from the sign of the determinant of the ordered coordinate axes. The parent hand at exponent $-3$ is $B_{-4}$, at $-2$ it is $A_{-4}$, at $0$ it is $B_{-1}$, and at $1$ it is $A_{-1}$. A hand-$A$ edge is traversed from $\alpha$ to $\gamma$, a hand-$B$ edge from $\gamma$ to $\alpha$. Thus the following two cases with $w=v$ are impossible.

* Index $-3$ and long upper axis.
* Index $-2$ and long lower axis.

For $w=u$ the remaining angle is $\pi-\alpha$, which can accommodate $\gamma+\beta$. This test does not exclude that case. No existence of an embedding for any of the other local profiles is asserted.
