# The terminal corner in the right cut

In the long-bottom first eight rows of [the rows argument](rows.md), the case $d=19,A=0$ is impossible.

## The last eight short edges

By [the strict walk](strict.md), the only possibility is $k=8$ and the strict path
$$
 U\xrightarrow{C^2}V\xrightarrow{J} W\xrightarrow{C^8} T,
 \qquad C=-19z^2,\quad J=19z.
$$
Here $U=(1520,1862)$, $W=(1558,1846.8)$ and $T=(1710,1710)$ on $YO$. At every point $W+iC$ for $0\le i<8$ the only strict whole ray heads in direction $-z^2$.

At each of those eight points a tile edge **straddles the point along this same line**. Indeed the open semicircle from $w$ to $-w$ counterclockwise consists of the strictly decreasing directions toward $YO$. From $-z^2$ to $-w$ in that order is an angle $\pi-\beta$, larger than $\gamma$, the greatest tile angle. No true corner can start on the ray $-z^2$ and cover that angle, and any earlier end would give another strict ray. Thus the counterclockwise side of this ray is occupied by a flat sector. All eight points lie in the interior of the target. For instance their gaps to $YO$ are $(8-i)3.61$ and both coordinates are positive.

At $W$ the reverse $J$ ray is $-z$. The angle from $-z$ to $-z^2$ is $\delta=\alpha+\beta$, and it lies on the true-corner side of the straddler. The first length-19 edge of the final run therefore starts with $\alpha$, since an edge of this length can only have $\alpha$ or $\gamma$ at its ends. It ends with $\gamma$. At every ensuing junction the incoming and outgoing length-19 edges are on the same true bank beside the flat sector, so two $\gamma$ cannot meet. Thus each starts with $\alpha$ and ends with $\gamma$.

At the final point $T$ the target interior is the counterclockwise half-plane from $-w$ to $w$. The last edge runs back on $z^2$, making angle $\beta$ with $-w$. The last tile's $\gamma$ lies from $z^2$ to $-z$ and has an edge of length 90 on $-z$. This leaves exactly $\alpha$ from $-z$ to $w$. It must be one true corner by irrationality of $\alpha/\beta$. Thus the exterior word from $Y$ to $T$ ends with $\alpha$. If its terminal edge has length 100, the transverse 19 of this last corner on $-z$ faces the just established 90 there.

## A short exterior prefix cannot have this end

Use the letters, protection and short-run proof of [the wall argument](../round3/topword.md). Here the starting point $Y$ of the word has available angle $\delta=\alpha+\beta$. The bank lies on the exterior, and each raised segment of the run proof is parallel to $YO$, strictly on the inside, so it has an opposite cover.

We may use the short-run lemma through **nine** letters in this setting. Indeed a partition of $19j$ uses just 19s for $1\le j\le9$: after removing 19s any positive remaining multiple of 19 made of 90s and 100s would be a multiple of 190, exceeding 171. This gives protection through nine whenever the other side of a first 19 begins with a whole 90 or 100. The other protection criterion, an $\alpha$ or $\beta$ neighbor opposite the first transverse edge, then applies through nine by the same induction. The diagnostic diagonal of a run of length at most nine uses at most nine lengths 90. Such a sum $90j$ is pure: the number of short edges in any partition is a multiple of ten, so removing all 90s would leave $9r=19u+10v$ with $1\le r\le9$, whence $u\equiv r\pmod {10}$ and $u\ge r$, impossible. The raised cover in the proof needs purity only up to $100(j-1)\le800$, as proved in [the strict calculation](strict.md). The length 900 is not used for this cover. No straddled initial transverse edge is needed in the present application.

The prefix has length $YT=1710$. Write its counts of $90,19,100$ as $a',b',c'$. Then $b'=10n$ and
$$
 9a'+10c'=19(9-n).
$$
Putting $m=9-n$ gives $0\le m\le9$, $a'\equiv m\pmod {10}$, hence $a'\ge m$ and $c'\le m\le9$.

We spell out the word argument for this endpoint. A protected run of $C_1$ letters, read in either direction, cannot terminate with its $\beta$ at $Y$: the remaining angle is $\alpha$, so no matching slant of length 90 can start there. At an interior junction its next letter cannot start with $\gamma$ or $\beta$, since the angle left between that angle and the run's $\beta$ is respectively $\alpha$ or $3\alpha$. Neither admits a $\beta$ or $\gamma$ corner required by a matching 90. At all such ends the opposite side of the slant starts with a whole edge because the exterior prevents a straddle across the junction.

Read from $Y$ toward $T$. There is no first $A_2$ or $B_2$. Its starting $\gamma$ cannot occur at $Y$ or after another $\gamma$. After $C_1$ the preceding maximal $C_1$ run would be protected. It starts at $Y$ with a $\beta$ neighbor, or after a $\gamma$ leaving $\beta$, or after an $\alpha$ leaving $\alpha+2\beta<\gamma$. In each case the opposite neighbor at its first transverse edge gives protection. After $C_2$, read that maximal run backwards. The starting $\gamma$ of the proposed next letter leaves $\beta$ for protection. The reversed run cannot reach $Y$ or meet an earlier $A_1,B_1,C_1$ since these end with $\gamma$ or $\beta$.

The required terminal $\alpha$ at $T$ thus forces $C_2$. Read its maximal run backwards. Its initial 19 faces a whole 90 at $T$, so it is protected through nine letters. Again the run can neither reach $Y$ nor meet any earlier letter. This contradiction proves the claim.

## Consequence for the horizontal segment

The length $A$ lies in $S$ and $0\le A\le d\le38$. For $d=38$ the [right cut](drop.md) gives $A=38$. For $d=19$ the present result leaves $A=19$. For $d=0$ already $A=0$. Thus in every one of the first eight rows the long horizontal side must extend in tile edges all the way to $XO$.

At $h=19$ the [row bound](rows.md) forces $m=18$. If $d=38$, the remaining extension on the right would have length $18\cdot90-1501-38=81$, which is outside $S=\langle19,90,100\rangle$. This eliminates one of the [33 integer-height placements](ninth.md), leaving at most 32. The number of surviving heights alone does not count the possible bank configurations.
