# Exclusion of the 1881-piece trapezoid

Tony Montero Canete · 23 December 2026 · Partial result on Erdős problem 634

**Theorem.** The isosceles trapezoid of bases 190 and 1900 and legs 1539 cannot be dissected into congruent copies of the triangle of sides 81, 19, 90. Reflections, arbitrary orientations and partial matches are allowed.

This eliminates the [two standard upper stacks](../round4/trapezoid.md) as a way to tile the double-angle target at 6859. It leaves the unrestricted target open. We give the proof without needing the additional preceding-letter restrictions on the legs.

## Initial data

Use $W=\exp(i\alpha)$, $J=W^{-1}$ and $M+x-dW$ as in the [floor argument](../round7/floor.md). The left leg is $x=0$, the upper edge $d=0$ runs from $M$ to $M+190$, and $0\le d\le1539$. We use the [upper word proof](../round4/trapezoid.md), [mixed exclusion](../round7/mixed.md) and [transition bounds](../round7/gap.md). After reflection the top has word $B_2^r B_1^{10-r}$, $5\le r\le8$, with the inserted $\alpha$ beside the left letter. The left leg read upwards ends in $k\le8$ consecutive $C_1$ letters. At depth $90k$ the floor consists of nine horizontal 19s from the leg, with the first eight endpoints straddled horizontally.

Put $V(i,u)=M+19i-90uW$. For $1\le i\le8$ the following properties are from the projection and purity argument in the floor proof.

* At integral depth on $x=19i$ the only whole strictly decreasing vectors in $x$ are $-19$ and $-81J^2$.
* Any wall (maximal straight interval of tile edges) along $W$ above the floor on this line has only 90s on both banks. Indeed its length is at most $90k$ by the floor straddler. Thus both banks agree at every breakpoint. On the bank toward the leg a 90 with integral endpoints has a horizontal 19 to the left from its upper endpoint and an 81 along $-J^2$ from its lower endpoint. Its upper angle is $\alpha$ and its lower angle $\beta$.
* At $V(i,k)$ there is at least one such upward step. Its right bank starts with $\alpha$ when read upwards.

Here and below the leg itself supplies the same upward $C_1$ letters on its right.

## The triangle of cells above the floor

For $0\le i<r$ there are at least $\min(k,8-i)$ successive upward $C_1$ on the right of $x=19i$ from the floor. All their slants have ordinary down triangles.

Indeed column zero is given, and the floor's 19s begin opposite a length different from 19. At column $i$, every prefix of the indicated length is protected by the remaining $8-i$ steps from the floor. A slant starts opposite a whole edge at an internal junction, and also at the top if reached. There is a spare step whenever the indicated height stops short of the top. In fact column $i-1$, if $i>0$, supplies by induction the outward 90s of column $i$ to height $\min(k,9-i)$. By purity the right bank matches them, and all are $C_1$ from the initial $\alpha$ since $C_1 C_2$ is impossible. This gives a continuing bank at every tested junction short of the top. The [run fact](../round4/double_stacks.md) forces every tested slant to match, ordinarily at an internal junction. At the top for $i<r$ the top $B_2$ itself gives the ordinary down triangle. We use this induction only for $i<r$ and make the assertion in this range.

In particular, at depth $90n$ with $1\le n<k$, a column $i<r$ with $i+k-n\le8$ has the 90 just below $V(i,n)$ and the ordinary down triangle on its slant. On the right these give $\beta$ next to $-W$ and $\gamma$ between $J^2$ and $1$. Thus a triangle with $\alpha$ between $J$ and $1$ is impossible there.

## A descending run

The [floor argument](../round7/floor.md) gives a wall starting at $V(r,0)$ and descending along $-W$ with $\alpha$ initially on its right. Its first transverse 19 along $-W^2$ faces a long edge. More generally consider such a run starting at $V(i,u)$, $1\le i\le r$, $u\ge0$, with a whole 81 or 90 opposite the first transverse. All letters are $C_1$ read downwards by purity and the first angle. Let its lower end be $D=V(i,n)$, length in steps $v=n-u\ge1$. It cannot meet the upward wall from the floor since the right bank would start and end with incompatible orientations. The breakpoints are at multiples of 90, so $n\le k-2$.

The [fan and column argument](../round7/tilt.md) gives
$$
 X=D-19,\qquad F=D-81W^2=X+90J
$$
and the actual triangle $DXF$. From $D$ along $-W^2$ opposite the 81 there are at least $9-v$ successive 19s. To check the general starting height, both 90s end with $\beta$ at $D$, hence no flat is possible there. The run fact forces ordinary down triangles, including the last by this pair of $\beta$. The outward 81 along $-J^2$ must be followed by $\gamma$ up to $-1$ since a further $\beta$ is impossible and $\alpha$ would give a forbidden strictly decreasing vector. The remaining sector up to $-W^2$ cannot split into two $\alpha$ by maximality of the downward wall. This forces $DXF$ as in the cited proof. The first transverse and the last thus both face long edges. The parallel column induction in that proof applies up to column $8-v$ unchanged. Each new column has both ends clamped by the previous 19s and enough protection for all $v$ slants. This gives $9-v$ transverse steps without using the extra column in that note.

## Moving the obstruction to the left

Start a [row](rows.md) with $Z_0=D$, $Z_1=X$, $L_0=F$. At any stage let $m\ge1$ be its size. At $Y=Z_m=V(i-m,n)$ there is an $\alpha$ in the sector from $J$ to $1$, and an upward 90 on the line of $W$. The latter holds initially from the triangle just above $DX$, and will be maintained as we extend the row.

Write $j=i-m$. We never need to pass the leg. Indeed the triangle above the floor excludes $j+k-n\le8$, including $j=0$. Thus
$$
 1\le j,\qquad m\le i+k-n-9\le7-n .
$$
The initial $9-v$ opposite 19s are more than sufficient for the row lemma, with $h=1$.

At $Y$ the outward 90 above gives $\beta$ and a ray $-J^2$. The sector between $1$ and $W$ is the $\alpha$ of the triangle just above the arriving 19. There cannot be a straddle at $Y$ on $YL_{m-1}$, since that would require filling the angle $\alpha$ from $-J^2$ to $-J$, impossible with a whole 81 which is mandatory on the first ray. The opposite start on $YL_{m-1}$ must therefore be 90 by ending (1) of the row lemma.

### A possible diagonal straddle

If a straddler occurs at $Y$ along $J^2$, the remaining angle between $J^2$ and $J$ is $\alpha$. The opposite 90 just obtained therefore supplies a 19 along $J^2$. We verify protection for this transverse.

Trace the consecutive whole 81s backwards from $Y$ along $-J^2$ on the supplied side, stopping at the first common point. While straddled, each next backward step is a whole edge and must be 81 by strict decrease. At step $a$ the point is $V(j-a,n-a)$, so $1\le a\le\min(j,n)$ at the stop. A straddle could not continue across either supporting line. An opposite 19 there in direction $J^2$ is impossible. The other ray of that triangle on the opposite bank would be $J^3$ or $J^4$, both strictly decreasing in $x$ and forbidden by the projection (or by the leg itself).

If a common point occurs after continuing from $Y$ by $z$ short steps, $0\le z\le8$, the opposite bank partitions $81a+19z$. Reduction modulo nine and purity of $81a$ imply it has precisely $z$ short steps and $a$ lengths 81. Its first edge would have to be 19 since an initial 81 would have given a nearer common point or equality at $Y$. This is impossible. Hence there is protection through eight steps, contradicting ending (2) of the row lemma with $q=1$. The diagonal straddle is excluded.

### Extension or restart

The next corner from $-J^2$ counterclockwise must now be $\gamma$ with a 19 along $-1$. Indeed the first ray has to carry 81 for any whole edge there. A $\beta$ would put a 90 strictly toward the leg. If the opposite 90 on $YL_{m-1}$ has $\alpha$ at $Y$, its 19 points along $J^2$. The remaining $\alpha+\beta$ between $-1$ and $J^2$ has to start with $\alpha$ because of the mandatory 19 on $-1$. The $\beta$ then protects the new transverse through eight steps. This contradicts ending (2) with $q=1$. So the 90 has $\beta$ at $Y$, providing the join to the next position $L_m$.

There are exactly $2\alpha$ between $-1$ and $-W^2$ left. If this is a single $\gamma$, the 19 toward the leg forces $Z_m Z_{m+1}L_m$. The triangle just above that 19 has its other vertices at $Y-19$ and $Y-81J^2=Y-19+90W$, giving the next upward 90 and the required $\alpha$. This extends the row.

Otherwise the two $\alpha$ give a downward wall at $Y$. By purity it starts with a 90, so the $\alpha$ next to $-W^2$ gives a 19 on that ray opposite the 81 from the join. This is precisely a new descending run, at a strictly smaller positive column index.

The row cannot extend indefinitely by the displayed bound. Each restart decreases the index, which is also impossible indefinitely. This proves the theorem.
