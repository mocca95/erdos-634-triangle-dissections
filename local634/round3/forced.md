# Forced straight strips for a one-sided mixed owner

Use the central theta conventions in [deep.md](../deep.md). Thus $f=e+1$, $e\ge2$, $L=b=e+f$, $a=ef$, $c=f^2$, $2\cos\delta=e/f$, $w=\exp(-i\delta)$ and $z=w^{-1}$. A mixed owner $D$ of indices $-3,0$ lies strictly below the side owner $H$ and all strict descendants of $D$ have index $-1$. The phase coordinate of $D$, zero at its attachment, lifts to $[-e,e]$ without any transition across the cut, by [the projected height bound](../height.md). For $s\ne0$ write $U_s$ for the whole forest descended through coordinate $s$.

## Statement

Suppose, after a possible common half-turn and change of sign of the phases, that each nonempty $U_s$ is a triangle of scale $L$ in the orientation of a positive $B_{-1}$, or a disjoint-interior union of such triangles, each a union of whole tiles.

Then **every** one of these triangles at $s=m$ is the core of the two straight strips in [SHELL.md](shell.md) with $n=1$. Both strips have exactly $m$ layers, measured down to phase zero. Distinct cores and their strips have disjoint interiors, and together they account for every tile of $D$ and its descendants. Each resulting trapezoid can be replaced independently by the ordinary $B_{-1}$ grid on that trapezoid.

The main case is a single nonempty forest at the highest phase $m$, consisting of the 361-tile triangle for $e=9$. No assumptions concern the other owners at the attachment of $D$, or the partitions opposing the outer boundaries of the strips. Both core fillings in [GRID.md](grid.md) are allowed. The same proof allows positive ordinary grids of scale $nL$ with any integer $n\ge1$. In the proof $n=1$ unless that larger ordinary grid is specified.

## No tips of the other hand

The total signed counts of both hands in $D$ vanish separately at each index. Indeed the current vanishes there because of the unused transition. Hence $A_j=B_j$. On the extreme exponents $-3,3$ no $b$ edges or exterior can intervene, and the two banks of each block belong entirely to $D$. Thus $cA_{-3}+aB_{-3}=0$ and $aA_0+cB_0=0$.

The phase support of $D$ is automatically one-sided. Otherwise the least occupied phase $s$ is negative. At least one arrow leaves it and all departures are forward, since each used transition has equal counts in both senses at each index. If $U_s$ is empty, the $b$ edges there pair in whole opposite pairs within $D$, impossible. If it is nonempty, every core contributes a positive coefficient at exponent $-1$ to the boundary polynomial. Only negative $A_{-3}$ edges of $D$ can cancel this net coefficient on the cut, by the same transmission as in [deep.md](../deep.md). These give backward departures, again impossible.

At any nonzero coordinate every $B$ edge of length $b$ in $D$ has a whole opposite mate in $D$ of the same hand and index. Its exponent is $-2$ or $1$. A non-$b$ owner on such a block would have to contain this label in its coset. Only $D$ and immediate children through that label can do so, and none has the indicated axis. Hence these edges match individually. At exponent $-2$ the only available hand is $B_{-3}$. At exponent $1$ the other possibility is $A_{-1}$, but no such edge is exposed on a core. Indeed the cores have boundary exponents $-1,2,0$ only. The same argument excludes exterior transfer at this nonzero coordinate. Thus all the nonzero-coordinate contributions to each signed $B$ count cancel.

At coordinate zero there are only forward departures since the support lies in $[0,e]$ with no wrap. Consequently every $B$ there has negative sign. Its signed total at zero was just shown to vanish, so no $B$ occurs there.

For completeness apply the following [extreme-axis transport](transport.md). On a whole extreme block the counts of each axial length agree between banks, since their differences $d_a,d_c$ satisfy
$$
 a d_a+c d_c=0,\qquad -d_a+d_c=0.
$$
The second equality compares the lifted endpoint increments in the direction of the positive power of $w$ along the two banks. At a fixed extreme exponent, axial length determines hand. If there were any $B$ tile, each such tile at this index would lie in an opposite pair along its $b$ edge, forming a parallelogram. Maximize a coordinate perpendicular to the extreme axis on this finite family of parallelograms. At the outer side achieving the maximum, block balance supplies a $B$ tile on the other bank of this same line, even if it is offset. Its own parallelogram reaches strictly farther. This contradiction eliminates $B$ throughout $D$.

In particular no $B$ tile can substitute for the $A$ tip at either end of a run. Every extreme block now consists entirely of equal-length sides. Its two partitions coincide edge for edge. Thus each triangle of $D$ is paired across its extreme side with a unique $A$ tile of the opposite sign. This addresses possible long-edge mismatches without assuming that T-junctions are absent.

## The two translations

Every core has its two axial sides of lengths $nLa$ and $nLc$ traversed in directions $z,w^2$ respectively. All their tiles are of index $-1$ and have non-$b$ sides on these axes, by [GRID.md](grid.md) for a scale-$L$ core, or directly for the ordinary grid. A second core at the same coordinate cannot be across a positive part of either side since all have the same directed axial orientations. At different coordinates the corresponding forests share no label or block on either of these axial sides. Hence all opposing contributions are $b$ sides of $D$ based at the specified label. Indeed a block with axial owner in the forest can have no exterior bank or other outside terms, since this is a strict branch and all transfers use its attachment.

These $b$ edges start and end exactly at the extremes of the run. To see the endpoint issue, the core corners have the scalar phase of the attachment. For the two slant endpoints this follows directly from the incident slants, which must transfer outside the forest because all cores have the same slant direction. On a $b$-only block the opposite edges align. On a block owned outside the forest the owner at this label must be $D$. The third corner has the same scalar phase by the axial length. Along a block a directed distance $d$ between true endpoints gives scalar phase difference $\pm d/c\pmod L$, by integration along their banks from a common end. A $b$ edge straddling a corner would therefore have an endpoint at a positive integer distance less than $L$ that is divisible by $L$, impossible. The $n a$ and $n c$ edges thus partition the two full sides exactly. They belong respectively to negative $A_{-3}$ and negative $A_0$ tiles of $D$.

Take any negative $A$ edge of this kind at coordinate $s>0$. The pair across the extreme side is a parallelogram. Its other $b$ side is positive, at coordinate $s-1$. The translation from the first $b$ segment to the second is
$$
 +a\quad(j=-3),\qquad -c\quad(j=0).
$$
Indeed the $A_{-3}$ negative list is $(-cz^3,-a,-bz)$, so the common diagonal $-cz^3=a+bz$ joins the inner to the outer line. The $A_0$ negative list is $(-c,-aw^3,-bw^2)$, with $-aw^3=c+bw^2$. The coordinate change along $+a$ or $-c$ is $-1$. The paired triangles are uniquely determined by the oriented inner segment.

If $s-1>0$, the positive outer edge must have a whole matching negative $A$ edge in $D$. In fact it cannot face a core since the relevant core side has the same positive orientation. Every opposing portion therefore comes from $D$. In a $b$-only block the matching is immediate. Otherwise all the $D$ edges in that block have the same label, the unique intersection of the two owners' cosets. Two such edges that overlap in positive length cannot have distinct starting positions measured along the line, since the nonzero offset would be strictly less than $L$ and divisible by $L$. This proves whole matching also on a block containing axial edges elsewhere.

Starting with each complete bank of a core at $m$, these translations iterate independently until zero. Within one layer every segment on a given side undergoes the same translation. The elementary parallelograms on consecutive segments share their full transverse sides. In the next layer each segment starts precisely at the preceding translated segment and has the same hand and orientation. Neither a gap, a change in direction, nor an early end is possible. At zero there is no further negative $A$ departure. Conversely any such parallelogram has a negative side at positive coordinate. Following that side inward either reaches a core or a whole positive $A$ mate at the same coordinate, whose paired negative side is one level higher. The alternatives exhaust the run by the same block argument, since any overlapping $D$ mate matches the entire edge. Finiteness forces arrival at a core. The inward predecessor is unique, so distinct chains cannot reuse a tile.

## Support and replacement

Use coordinates in the basis $(-az,cw^2)$, put $R=(1,-1)$, $N=nL$, $h=mf$, and translate the core corner to $C=(mc/L,ma/L)$. Then $R$ represents the physical vector $+b$, and $C_u+C_v=h$. The core is $C+\{u,v\ge0,\ u+v\le N\}$. Its two strips, just proved compulsory, are
$$
 C+[0,N](1,0)+[0,ma/L]R,\qquad C+[0,N](0,1)-[0,mc/L]R.
$$
Their union with the core is exactly
$$
 Q=\{u,v\ge0,\quad h\le u+v\le h+N\}.
$$
Indeed at $u+v=h+x$ for $0\le x\le N$ the intervals of $u$ are $[0,C_u]$, $[C_u,C_u+x]$, $[C_u+x,h+x]$. Distinct such trapezoids have disjoint interiors since they were obtained from disjoint sets of whole tiles.

The ordinary $B_{-1}$ grid in $Q$ uses $(h+N)^2-h^2=N^2+2mfN$ tiles, equal to the core and its $2m n(a+c)$ additional tiles. It gives the same closed polygon, without requiring the same subdivisions of its boundary. In particular at $f=10,n=1$ the counts are $361+380m$ and the two strips use $90,100$ parallelograms per layer respectively. The exact height span in the coordinates $fz,-fw^2$ is $f(N+h)$, since the second coordinate is $-fv$ up to translation.

This replacement removes all the mixed tiles of $D$ and uses only index $-1$ on their support. It need not preserve the owner tree or identity signs of the original tiling. The argument does not handle arbitrary forests with other exposed slants, where both signs may occur.
