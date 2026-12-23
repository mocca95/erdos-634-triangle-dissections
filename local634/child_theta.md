# Exact shape and heights of a two-unit theta child

Use the theta notation of [the current argument](current.md) with $f=e+1$, $e\ge2$, $L=b=e+f$, $2\cos\delta=e/f$, $z=\exp(i\delta)$ and $w=z^{-1}$. Suppose $G$ is a nonroot terminal owner with the one index $j=-2$, exactly $2L$ tiles and signed hand totals $A=B=1$. The argument below completes the forced-array reasoning in [Paliy, DOUBLE_FIVE_CUT §2](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/DOUBLE_FIVE_CUT.md) for this geometry and $d=1$.

## Coordinates and result

Use the two basis vectors
$$
 p=-fw^j=-fz^2,\qquad q=fw^{j+3}=fw.
$$
Both point strictly downwards. A positive tile, meaning sign $+1$ in the hand lists, has the two rays $p,q$ at its $\beta$ corner, where $\beta=3\delta-\pi$ is the angle opposite $b$. Its axial lengths in these coordinates are $(f,e)$ for hand $A$ and $(e,f)$ for hand $B$. A negative tile is a half-turn. The determinant of the ordered basis is negative.

The owner has a unique top vertex $V$. In coordinates based at $V$, in one of the two orders $(p,q)$ or $(q,p)$, its union is the pentagon
$$
 V=(0,0),\quad D=(Lr,0),\quad E=((L-1)r,h),
 \quad R=(h,h),\quad S=(0,L),\qquad \{r,h\}=\{e,f\}. \tag{1}
$$
In (1), $r$ is the width parameter, denoted separately from the complex unit $w$. The first basis vector in the chosen order is the long direction. The union consists of $L-1$ full rectangles of size $r\times h$ side by side from $V$, each split along the diagonal of physical length $b$, and two terminal half-rectangles, one at the end of the row and one on top of its beginning in the displayed coordinates.

## Proof of the classification

Take the attachment label to have local coordinate zero in the owner's cyclic factor of order $L$. At any other local label all true corners belong to $G$. A $b$ edge at a nonzero label has an exact opposite mate of the same hand and index. In fact no distinct owner can meet this label, the block therefore has no non-$b$ owner, and all its $b$ edges match individually.

For the lower-edge arrows, the current is $(A-B)/L=0$. Thus $P_s-Q_{s+1}=0$ at every label. Opposite pairing gives $P_s=Q_s$ at every nonzero label, so these two counts are constant everywhere. There are $2L$ tiles, giving $P_s=Q_s=1$. In particular there is exactly one opposite pair at each nonzero label. At zero the two $b$ edges are one of each hand, both positive by the signed totals.

Minimize a generic positive linear form in the $(p,q)$ coordinates over the owner. Its unique minimizer has attachment label, since the owner occupies strictly less than a half-plane there. Indeed, away from target corners, a true corner outside the owner is required even if one tile straddles the point. A target corner would have identity label, unavailable in a nonroot owner coset. A positive $b$ endpoint and a negative $\beta$ vertex cannot minimize this form by the signs of the axial directions. There is no negative $b$ endpoint at attachment. Thus the minimizer is a positive $\beta$ vertex. Put it at the origin. Its tile completes to a rectangle since its two $b$ endpoints have the same nonzero label. Write $r,h$ for its side lengths, leaving the choice of axis order open.

We justify the wall condition along the two outgoing axes. An opposite non-$b$ owner on the same block would belong to $G$. Such an edge cannot straddle the origin by minimality. Nor can an opposite $b$ edge straddle it. Back to the common block start both banks would consist of $b$ edges by minimality, and their breakpoints coincide. An opposite non-$b$ edge beginning at the origin or after a string of $b$ edges would start a negative tile at a $b$ endpoint of attachment label. Thus, for as long as a string of identical axial edges is supplied from the origin, the opposite bank starts with $b$ edges or is an exterior wall. At the end of $k$ such supplied edges, $1\le k<L$, it is still a wall or an opposite straddle, by coprimality of both possible axial lengths $ef,f^2$ with $L$. In particular the opposite bank cannot change type by an earlier common block end.

Normalize the local phase sign so that the two first axial steps both increase it by one. The two sites $(r,0),(0,h)$ have phase one. At each, the preceding rectangle fills the angle $\pi-\beta$ between the ray back toward the origin and the other positive axial ray. The opposite bank is straight there, leaving $\beta$. This must be one $\beta$ angle by irrationality of $\delta/\pi$. Its tile is in $G$ since the label is not the attachment. The two possible positive triangles place their $b$ edges at phase two for the initial hand, or phase zero for the other. The two sites cannot both use the first hand because only one pair is available at phase two. Nor can they both use the other because only one positive tile of that hand is available at zero.

Choose the order of the axes so that $(0,h)$ uses the other hand and $(r,0)$ continues the first hand. At each $(kr,0)$, $2\le k\le L-1$, the same wall condition and the preceding rectangle give exactly one positive triangle at the $\beta$ corner of phase $k$. The other hand would require phase $k-1$, already occupied by an opposite pair. The initial hand therefore continues the row. Its $b$ edge at phase $k+1$ pairs until $k=L-1$, when the attachment is reached. The $L-1$ rectangles and the two terminal triangles now account for $2L$ tiles. This proves (1), and since both axial directions point downwards, the origin is the unique top vertex $V$.

## Heights

Measure vertical loss from $V$ in units of $L\sin\delta$. Indeed $-\Im(p)=f\sin(2\delta)=e\sin\delta$ and $-\Im(q)=f\sin\delta$. Thus for coordinates $(x,y)$ in the fixed order $(p,q)$ the loss is $(ex+fy)/L$. For the reversed order replace it by $(fx+ey)/L$. The table lists every noninitial vertex from (1).

| Long direction | $r$ | $h$ | $D$ | $E$ | $R$ | $S$ | Maximum loss |
|---|---:|---:|---:|---:|---:|---:|---:|
| $p=-fz^2$ | $e$ | $f$ | $e^2$ | $e^2+1$ | $f$ | $f$ | $e^2+1$ |
| $p=-fz^2$ | $f$ | $e$ | $ef$ | $ef$ | $e$ | $f$ | $ef$ |
| $q=fw$ | $e$ | $f$ | $ef$ | $ef$ | $f$ | $e$ | $ef$ |
| $q=fw$ | $f$ | $e$ | $f^2$ | $f^2-1$ | $e$ | $e$ | $f^2$ |

In particular for $e=9,f=10$ these four maximum losses are $82,90,90,100$ in the stated units. The table gives necessary geometries of the child. No embedding in a complete tiling is assumed to exist.
