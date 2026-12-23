# The lower bank at height 171

Use the physical coordinates of [the projection test](../round4/projection.md), so a point is $x+zy$, $z=1/w=\exp(i\delta)$ and $2\cos\delta=0.9$. Consider a maximal horizontal interval of tile edges at $y=171$ for which one (hence every) breakpoint on a bank has integral $x$. This suffices for the long-bottom case at this height, after reflection if necessary. Indeed reflection in the symmetry axis sends $x$ to $3095.1-x$, and one of these two coordinates is integral at the left endpoint of the collar base. A breakpoint of the collar base can be provided by ordinary grid replacement.

**Claim.** Reading from left to right, the bank facing $XY$ has the form
$$
 \{A,C\}^*\{\varnothing,B,D\}
$$
where
$$
 A=(90;\gamma,\beta),\ C=(100;\alpha,\beta),\quad
 B=(19;\alpha,\gamma),\ D=(19;\gamma,\alpha).
$$
At any change $AC$ or $CA$ with breakpoint $(x,171)$ there is a straight line of tile edges from this point to $(x-810,0)$ in direction $z^3$. One bank consists of ten 90s, the other of nine 100s. In particular $x\ge810$ and $x-810\in\langle 19,90,100\rangle$.

## Directed projections

A whole edge descending toward $XY$ from an integral breakpoint can start a nonincreasing walk to that side. Write $t_i=\sin(i\delta)/\sin\delta$. For $k>0$, set $s=\operatorname{sign}(t_k)$. A strict step of length $n$ and exponent $j=k$ or $-k$ in the convention of $w^j$ changes $x$ by $snt_{k+1}$ or $snt_{k-1}$, respectively. Indeed $w^j=t_{j+1}-zt_j$. Both ends of the walk have integral $x$, and parallel steps give integral displacements.

The verifier [seam.py](seam.py) first uses the [unsigned computation](../round4/drop.md) with cutoff $\lfloor50\cdot171/19\rfloor=450$. At total 171, no summand has absolute index above 17. It then uses the integral recurrence with this smaller cutoff, without merging any paths, splitting each coefficient $n$ as a sum of two elements of the length monoid for exponents $-k$ and $k$. The final displacement must be integral. An individual length $l$ occurs in a part $a$ precisely when $a-l$ is in the length monoid. The resulting possible terms through index three are
$$
 \begin{array}{c|c}
 j&n\\\hline
 -3,-2 &19,90,100\\
 -1&19,90\\
 1&90\\
 2&100\\
 3&\varnothing
 \end{array}
$$
The unsigned computation also gives two auxiliary facts. At any height $17.1i$, $1\le i\le9$, the only possible pairs $(|j|,n)$ are $(2,19),(3,90)$. At height 90 a descending edge of absolute index three is impossible.

## Straight junctions

At either end of a horizontal edge, the incident descending side must pass the signed test. This excludes every $A$ or $C$ in reversed order, since a left $\beta$ uses exponent 3. At a junction the fan from $-1$ to $1$ counterclockwise has angle $3\alpha+2\beta$. The verifier uses the [fan enumeration](../round3/turned.py) with no flat sector, since this is a breakpoint of the lower bank. For both hands of each corner test each nonhorizontal ray by the directed projections. All survivors consist of three corners, the two bank tiles and one intervening tile. The two sides of the latter from the junction are as follows.
$$
 \begin{array}{c|c}
 AA,AD,CA,CD&(100z^3,-19z)\\
 AB,AC,CB,CC&(19z^3,-90z^2)\text{ or }(90z^3,-19z^2)\\
 BB,BC&(90w,-100z^2)\\
 DA,DD&(100w^2,-90z)
 \end{array}
$$
The last two rows supply a horizontal edge at [the forbidden height 81](../round4/parallel.md). This proves the claimed word restriction.

## A change of letters

First exclude the option $(19z^3,-90z^2)$ when followed by $C$. Let the junction be $V$. From $V$ along $-z^2$, the $C$ tile supplies a 19 opposite a 90. Both banks start there since the continuing horizontal interval forbids straddling at $V$. After $j$ consecutive 19s for $1\le j\le9$, the opposite bank must straddle the endpoint by [purity of $19j$](../round4/terminal.md). The true bank therefore continues with a whole edge along the ray. Its start has height $17.1(10-j)$, so only another 19 is possible. Thus ten 19s reach the exterior at $F=V-190z^2$. The opposite bank has length 190 and starts with 90, so the remaining edge is a single 100.

At $F$ the angle from $z^2$ to $-1$ is $\alpha$, necessarily a single corner. Hence this final 100 has angle $\alpha$ at $F$ and $\beta$ at $M=V-90z^2$. The first 90 has $\gamma$ at $V$ and $\beta$ at $M$. The 19 bank straddles $M$, so the true fan from $z^2$ to $-z^2$ there consists of $\beta$, three $\alpha$ and $\beta$, in that order. In particular a whole edge starts along $z^3$ at height 90, impossible.

At $AC$ the remaining option gives a 90 opposite the 100 of the previous $A$ along $z^3$. At $CA$ the intervening 100 faces the 90 of the previous $C$ on that ray. After $j$ consecutive 90s for $1\le j\le9$ the opposite bank must straddle by purity of $90j$. Once again only one length can continue from height $17.1(10-j)$, namely 90. Thus ten 90s reach $V+900z^3=(x-810,0)$. A partition of 900 starting with 100 has $10u$ short edges by reduction modulo ten, with $19u+9v+10r=90$ and $r>0$. Hence $u+r$ is a positive multiple of nine, and the equation forces $u=v=0,r=9$. This proves the claim.

## The leftmost column for an integral left gap

Assume now the actual long-bottom placement has $d\in\{0,19,38\}$, without reflecting it. Write $x_0$ for the leftmost coordinate of the maximal horizontal interval containing the collar base. Ordinary grid replacement makes the upper bank there a string of 79 whole short edges, so $d-x_0$ is in the length monoid and $x_0\in\{0,19,38\}$.

**The first run consists of at least nine $A$ letters. The segment $(x_0,0)$ to $(x_0,171)$ consists of nine whole edges of length 19.**

To see the starting letter, at $x_0=0$ the ray $-z$ is present along the exterior. At $x_0>0$ the [cuts test](../round4/cuts.md) toward $XO$ applies. A strict whole edge would have to be $100w^2$, since a horizontal edge to the left contradicts maximality. With no strict edge there is a straddling outward vertical edge and a whole edge along $-z$. Thus it suffices to inspect the two descending fans from $-z$ or $w^2$ to $1$, in the latter case requiring a first length 100. Their counts of $\alpha,\beta$ are $(2,1)$ and $(2,2)$. There is no intervening flat sector. In both cases the same signed tests force a final $\gamma$ (see the function `initial_angles`). The bank has length at least 1501, so it cannot start with $D$. This proves the first letter is $A$.

Let the first run have $r$ letters. If it is followed by $C$, the seam gives $x_0+90r\ge810$ and hence $r\ge9$. If no $C$ occurs then $90r+19\ge1501$, so $r\ge17$.

At each of the $r-1$ internal junctions the intervening tile matches both neighboring sides by the $AA$ entry. This supplies $r-1$ consecutive whole 90s at height 152 starting at $x_0$. The [row argument](../round4/rows.md) applies from there on.

When there is a seam, at level $j=1,\ldots,8$ the supplied interval of $r-j$ edges ends at $(x_0+90(r-j),171-19j)$ on the left bank of the seam. The opposite bank straddles it. Thus the interval cannot extend on the right, and any extension on the left would have to be a multiple of 90 by the lower bank and is at most 38. The angle below the interval at its right endpoint, from $-1$ to $z^3$, is $\beta$. Thus the entire lower row has $\gamma$ on the left by the row argument. This supplies the next shorter interval, and at every level the leftmost $19$ descends vertically, as claimed. At the final descent only the leftmost edge is needed even if $r=9$.

When there is no seam, the total possible extensions from level 152 down to the last positive level, in units of 90, are at most $17+8-(r-1)\le9$ by the 17-edge base bound. Both extension lengths on each level are in the length monoid. By purity through nine they are separately multiples of 90, so the shorter intervals can be followed as in the row argument. Their final left endpoint on the base has coordinate $x_0+107.1u$ where $u$ counts the rows with $\beta$ on the left after the initial row. Integrality forces $u=0$ since $0\le u\le8$. This again gives the claimed vertical segment.

## The gap 38

For $d=38$, in [the shift computation](../round4/shifts.md) with $k=9$ the one strict step from $U$ is $J$ or $R$. Modify the comparison chain to return from $(x_0,171)$ down the proved vertical column to $(x_0,0)$ and then to $X$. The total weight is unchanged, and the signed area decreases by $2\cdot171 x_0/1710=x_0/5$. Hence for a shift of length $s_1$ in the $w$ direction before the strict step,
$$
 s_1\equiv 90-10x_0\pmod {100}.
$$
If $x_0=0$ or $38$ this is nonzero and the [lower endpoints proof](wall.md) applies verbatim with $P=1$. The upper bound on the total length of its words is still 1900. That proof only needs nonvanishing of this residue. Thus $x_0=19$ is necessary here.
