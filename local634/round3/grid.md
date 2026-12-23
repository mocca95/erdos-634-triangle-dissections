# Exact local rigidity of a scale-$L$ tile in both isosceles families

Use the counterclockwise hands and component labels of [the current estimate](../current.md). Take coprime $0<e<f$, put $d=f-e$, $L=e+f$, $b=dL$ and take $(u,v)=(e,f)$ for theta or $(f,e)$ for double angle, with $f<2e$ required in the latter case. Write $\epsilon=\operatorname{sgn}(v-u)$, $w=\exp(-i\epsilon\delta)$, $z=w^{-1}$, $2\cos\delta=u/v$. The tile has lengths $uv,v^2,b$.

**Claim.** A triangle similar to this tile at scale $L$ admits exactly two dissections into the original congruent tiles, allowing reflections and unrestricted T-junctions. They are the ordinary grid and a single rectangular replacement described below. This includes $L=19$ and the triangle of area 361 tiles.

Consequently, in any surrounding dissection the existence of this triangular region as a union of whole tiles is equivalent, up to changing the dissection in that region, to the existence of an ordinary $L$-grid. We make no assertion of existence in a particular surrounding triangle.

## Why only one index occurs

Treat the smaller triangle as a standalone target. After an isometry its positively oriented sides from corners $P,Q,R$ in cyclic order have vectors $Lb,\epsilon Luv z,\epsilon Lv^2w^2$. All side lengths are multiples of $L$, so integrating the free-product increments with one cyclic factor of order $L$ per owner gives identity at all three corners. As usual join the non-$b$ edges on each whole exterior side. A side consisting entirely of $b$ edges also causes no difficulty, since each step there is trivial.

We recall the summed jump estimate from [Paliy, W_REMAINDER §1–2](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/W_REMAINDER.md) in this setting. Write $A_j,B_j$ for signed hand totals at lower index $j$ in an owner $F$. Lower-edge endpoint measures balance separately there, by cancellation between indices $j$ and $j-3$ and finite support. Thus $A_j-B_j=LJ_j$ for integer $J_j$ and $P_{j,r}-Q_{j,r+1}=J_j$ with the usual forward and backward counts. For each index group its directed length polynomial in units of $b$ is
$$
Z_j=(v-uX+vX^2)X^j\epsilon\left(\frac{vA_j+uB_j}{b}+\frac{uA_j+vB_j}{b}X\right).
$$
The quotient evaluated at $X=-1$ gives $(-1)^jJ_j$. For the whole triangle the boundary polynomial is $(v-uX+vX^2)\epsilon(uX^{-1}+v)/d$. Therefore $\sum_{F,j}(-1)^jJ_j=1$.

Both fractions in $Z_j$ are integers for every **nonroot** owner. When $d=1$ this follows immediately from $A_j-B_j=LJ_j$. In general use the second coordinate of Paliy's argument only on the chosen nonroot owner, with trivial increments on every other owner. For axial exponent $j=i+3m$ and positive direction $w^j$ assign an edge of length $\ell$ the increment $(\ell/v)\mu^m$ modulo $b$, where $\mu=-u/v\bmod b$. Here $v$ and $\mu$ are units. All $b$ edges have zero increment. These increments close on the two hands by $v+u\mu\equiv u+v\mu\equiv0\bmod b$. They agree between banks by length. The chosen owner has no exterior axial edges, so exterior increments all vanish, even though a whole exterior side need not have length divisible by $b$.

Integrate as for the original labels. The lower-edge endpoint measures at $j$ and $j-3$ agree for these new labels as well. Finite support makes them zero. Their first moment at $j$ gives $\epsilon\mu^m(vA_j+uB_j)=0\bmod b$. The other numerator differs from the first by $(u-v)(A_j-B_j)$, also divisible by $b$.

For an owner with indices congruent to $i$ modulo three, sum $P_{j,r},Q_{j,r},J_j$ over its indices to obtain $P_r,Q_r,J$. At a nonzero local coordinate $r$, let $Z$ be the sum of the boundary polynomials of the descendant branches through that label. Transfers off the axes of $F$ are exactly the negatives of the signed $b$ terms of $F$ there. Indeed the branches beyond that label can transfer to the outside only through $F$. A $b$ edge of $F$ there cannot be on a side owned by a different exterior owner, nor on an all-$b$ exterior side at identity. Pairs internal to $F$ on a $b$-only block cancel. Hence
$$
P_r-Q_r=\sum_{h\equiv i+1\ (3)}[X^h]Z-\sum_{h\equiv i+2\ (3)}[X^h]Z.
$$
This is a multiple of $L$, since all owners in these descendant branches are nonroot and $v-uX+vX^2\equiv v(1+X+X^2)\pmod L$. The same congruence at zero follows by summing $P_r-Q_r$.

Some owner has $J\ne0$, since otherwise the signed sum of the $J_j$ would be even. In this owner reverse phases and arrows if needed to take $J>0$. Then $Q_{r+1}\equiv Q_r-J\bmod L$. The sum of the least nonnegative residues along this orbit, counted over all $L$ phases, is at least $L(L-\gcd(L,J))/2$. Consequently
$$
|F|=LJ+2\sum_rQ_r\ \ge\ L^2.
$$
Area gives exactly $L^2$ tiles in the triangle. Thus there is just one owner.

In theta the side $RP$ must have a non-$b$ edge. Neither endpoint accepts $\gamma=\pi-\delta$, each $b$ edge has one $\gamma$ endpoint, and an interior junction accepts at most one. In double angle the same argument applies to $QR$, with $\gamma=2\delta$. Indeed the other two corner angles are $\delta,\pi-3\delta$ and accept no $\gamma$ by irrationality of $\delta/\pi$. A straight sector has one $\pi-3\delta$ and the counts of $\delta,2\delta$ satisfy $p+2r=3$, so $r\le1$.

In either case the owner's axial exponents are $2$ modulo three. On the other two exponent classes only $b$ edges can appear. Interior $b$ edges therefore pair exactly with opposite tiles of the same hand and index, because the $b$ exponent determines both within this residue class. All exterior $b$ edges lie on $PQ$, which must consist entirely of $b$ edges and has identity label throughout.

At every occupied index $P_{j,r}=Q_{j,r}$ away from zero. The same recurrence now gives $n_j\ge L^2|J_j|$ separately. Since there is a nonzero current this leaves exactly one index, necessarily $-1$ by the two axial sides. In particular all $L$ slants of $PQ$ belong to positive $B_{-1}$ triangles.

## The one possible replacement

Use coordinates from $R$ along $-\epsilon vz,\epsilon vw^2$. Then $Q=(uL,0)$ and $P=(0,vL)$. Swap the axes in double angle so the intercepts are $eL,fL$ in that order. The exterior slants cut off their fixed half-cells with legs $e,f$. The remaining staircase has width $e(L-1-\lfloor y/f\rfloor)$ and height $f(L-1-\lfloor x/e\rfloor)$ on generic rows and columns. Each interior pair is a rectangle of size $e\times f$ or $f\times e$. Both are divided on the descending diagonal.

Call the $f\times e$ rectangles switched. In a generic row their number is a multiple of $e$ by the available width. In a generic column it is a multiple of $f$ by the available height. Thus every row meeting their interiors has width at least $ef$, forcing $y<ef$. Similarly $x<ef$. The switched rectangles are confined to $[0,ef]^2$. If there is even one switched rectangle, a generic row through it must fill the entire width $ef$ with them. Every generic column through this width must then fill the entire height $ef$. This forces precisely the square.

With the square either present or absent, the rectangles are forced. Along each horizontal or vertical slice the available endpoints are multiples of the corresponding cell size, and the intervals are split into equal lengths. The square does lie in the staircase and each filling is valid. For the $361$-tile case this is the $90\times90$ coordinate square, with $9$ by $10$ cells in place of $10$ by $9$.

## Sharp onset of a second filling

Every scale $n$ admitting any dissection is a positive integer. Its product with $b$ is an integer by the exterior side partitions, and $n^2$ is the number of tiles by area. For $n<L$ place any proposed filling in the $n$-fold corner at $P$ of the ordinary $L$-fold grid, leaving the complement unchanged. This leaves unchanged the tile at $R$, which the square replacement necessarily changes. Thus the whole filling and its chosen corner are ordinary grids. Conversely every integral scale $n\ge L$ permits the square replacement at $R$. In particular $L$ is the first scale admitting two different fillings.

## If the region is a strict owner subtree in theta with $d=1$

Here suppose the entire region occurs as a strict descendant subtree in a theta dissection with $d=1$, in the positive $B_{-1}$ orientation. Use “long sides” to denote $QR,RP$. No outside non-$b$ edge can meet either long side in a positive segment, since that would join its owner to a tile of the region. Neither long side can be exterior, as the subtree contains no root owner. Thus both long sides face only outside $b$ edges. All transfers across this cut use the attachment label. In particular the $L$ slants of $PQ$ have that label, including their endpoints $P,Q$. Their exponents are outside the axes of every tile inside the region.

Along either long side the scalar phase first returns to the starting phase at the other endpoint. For the ordinary grid this follows from $L$ steps of the same sign. For the switched filling the two runs have opposite steps, each run having length $e$ on $RQ$ and $f$ on $RP$. No earlier vertex attains the starting scalar phase in either case. An opposing $b$ edge cannot straddle a corner of the long side. Its endpoints and the corner would have the same scalar phase, yet their separation along the block would be strictly between zero and $b$. Here $R$ also has the same scalar phase by the side lengths.

It follows that each long side is a single block against exactly $ef$ or $f^2$ outside steps. In particular the exterior-side joins used in the standalone proof already hold in the ambient tiling. The subtree is a single terminal owner even if the attachment has other siblings. The two fillings are interchangeable in this statement: both have the same three corners and exterior slants, no common interior breakpoint with the opposing $b$ banks on either long side, and the same attachment label.

If there are no siblings at this label, the parent must supply both outside runs. At exponent $-1$ its choices are $A_{-3}$ or $B_{-2}$, and at exponent $2$ they are $A_0$ or $B_1$. Congruence of the parent's indices forces the two choices to be either both $A$ or both $B$, all with negative sign. In the first case its indices include $-3,0$. In the second they include $-2,1$, and the $L$ bottom slants must each meet a negative $A_{-2}$, since neither the parent nor the grid has an axis of exponent zero.
