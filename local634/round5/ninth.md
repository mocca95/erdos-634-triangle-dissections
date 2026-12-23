# The ninth height at integral left gaps

Let the long-bottom six-layer collar have $h=171$, $d\in\{0,19,38\}$. Use the [lower bank notation](seam.md), and put $B=(1501+d,171)$, $U=B+1710z$. **The two cases $d=38$ and $d=19$ are impossible.** The overhang and vertical-side observations below apply also to $d=0$.

## The overhang

The lower bank extends strictly to the right of $B$. Indeed otherwise its length would be $1501,1520$ or $1539$, according to the extension on the left. The lower bank has at most one 19 and at least nine 90s by the lower bank result. The first length is then impossible modulo ten. Either remaining length would give $9u+10v=152$ for counts of 90s and 100s, giving $u\equiv8\pmod {10}$ and $u\le16$, impossible.

The [right-cut list](../round4/drop.md) holds for $k=9$ since its computation and residue proof include $P=10-k=1$. The [vertical-side proposition](vertical.md) thus applies unchanged at positive gap, including after any initial $J=19z$ steps. It needs only the overhang just proved, the list and at most nine $J$ steps. Furthermore a vertical run from $U$ of such steps cannot end on $YO$. At that endpoint there would be the exterior ray $w$, again giving the obstruction on the right bank from $B$. This time the terminal transverse edge is on the exterior itself, so the ordinary protection through nine applies. Neither a slant nor a vertical line can straddle there, or at any point in the recursive test along that exterior side.

## The left gap 38

Here only $J,R=-90z^2$ can strictly decrease the gap. A strict edge exists at $U$, since otherwise a straddling parallel edge gives the forbidden $w$ ray. A tilted ray has a true clockwise edge since a flat sector there would cover the grid ray $-z$. Its initial $\gamma$ would also cover that ray, and $\beta$ would give $w$. Thus $R$ is impossible, and $J$ would reach $YO$, just excluded.

## The left gap 19

As in [the proof at the first eight heights](first.md), there is no ray along $-z^2$ at $U$. To verify the inputs, the clockwise edge cannot start with $\gamma$ or $\beta$ for the same reasons. The short choice $C=-19z^2$ would consume one of a packet of ten, leaving only nine $C$ steps and possible shifts. At positive gap before the tenth, no parallel wall is possible since its outward triangles require a second strict direction. Thus the clockwise propagation of [the short-step argument](short.md) gives ten consecutive $C$ and the same terminal obstruction at height 1710. A clockwise $A'=-100z^2$ is impossible by [the finite-side lemma](fan.md), whose argument after this step needs just the positive remaining gap $17.1$ and the list $J,R$.

An initial $J$ would leave the gap 19 and require an immediate $H$ or $A'$, by the vertical-side proposition. The [two-factor label](../round3/parity.md) at $U$ is $p^{-1}$: the route via the proved vertical column at $x_0$ has label
$$
 p^{x_0}q^{-171}p^{1520-x_0}q^{-1710}=p^{-1}.
$$
After $J$ and either step this is $p^{-1}q^{-1}p$, impossible at $YO$. Thus $H$ is compulsory.

Write $V=U+H=(1539,1881)$. The direct horizontal argument of [the first eight heights](first.md) applies through the forced 100 match at $V$ and exclusion of its reflected orientation: its inputs are the absence of the tilt at $U$, the overhang, the same strict list and the same vertical lengths. In particular there is a whole 90 along $-z$ at $V$. At $V$ the only strict steps are $J,R$. For $x_0=0$ the same comparison chain as in that proof applies, since the base line reaches $XO$ and the vertical column closes the chain. Its shift residue is $10k=90$ modulo 100, so the [lower endpoints contradiction](wall.md) applies. This leaves $x_0=19$.

For $x_0=19$, the modified shift computation of [the lower bank test](seam.md) instead gives $90-10x_0\equiv0\pmod{100}$, since the extra detour $VU$ followed by $UB$ again adds 38 units of area with no change of weight. Thus $V$ admits an immediate $J$ or $R$: a straddling parallel outward wall in the absence of both would have an outward breakpoint there, since all its edges are 100s and the distance to the lower common end must be a multiple of 100.

## Extending the vertical column

In fact $d=19$ is impossible also in this last case. We give the briefer specialization of [the column argument](stall.md), using [the stronger diagonal lemma](strong.md).

If there is a $J$ at $V$, write $i=1$ and $E=V+J$ on $YO$. Otherwise put $i=0$ and $E=V$. In the second case the immediate $R$ has a flat sector on the counterclockwise side, since $J$ is absent and the angle from $-z^2$ to $-w$ is $\pi-\beta>\gamma$. The clockwise angle is $\beta$, forced by the known $-z$ ray at $V$. Thus in both cases $E$ has a ray $w$, and a vertical bank ending at $E$ on its right has the available terminal angle $\alpha$. A terminal $C_2$ run read backwards is protected through nine letters. This follows by the exterior when $i=1$. When $i=0$ the transverse edge of the run cannot face a straddling edge at its start, because $R$ points into the opposite half-plane. The opposing edge there is a whole 100 by the $J,R$ list and [the wall calculation](wall.md).

One ordinary cell of width 19 and height 90 is already supplied by the two triangles at $V$. After $j$ such consecutive cells from the top, $1\le j\le19$, put
$$
 M=U-90jz,\quad M'=M+H.
$$
The right bank from $M'$ to $E$ has length $90j+19i$. If it is clamped at $M'$ by a rightward horizontal ray, this is impossible by the vertical word argument. Indeed the starting angle is $\delta$, and the terminal $\alpha$ is protected as just shown. The word has at most nine 100s: the number of short letters is $i+10n$ with $n\ge0$, and after removing $i$ short letters the count equation becomes $9u+19n+10r=9j$. Thus $n+r$ is divisible by nine and at most 17. In particular $j=19$ is impossible: the bottom interval must continue to the right of $B+H$ since it starts at $x_0=19$ and cannot have length 1520.

Suppose $j<19$ and write $N=M-90z$. The bank on the right of $BM$ starts with available angle $\delta$ and ends with $\gamma$ between $-z$ and the supplied horizontal $H$. Its length $90(19-j)$ likewise gives at most nine 100s. No first $A_2$ or $B_2$ is possible by the vertical word argument. If the end sector splits into two $\alpha$ and one $\beta$, a terminal $\beta$ cannot have the required 90 opposite the slant of the protected run, while a terminal $\alpha$ would be protected by the adjacent $\alpha$ or $\beta$. Thus the last tile has the entire $\gamma$. It cannot be $B_1$, whose horizontal 90 would extend rightward past $M'$. Thus it is $A_1$, with slant from $N$ to $M'$ of length 100. At $N$ there is no straddle on this line since the vertical continues or $N=B$ with the horizontal cut.

If there is no straddler on this slant at $M'$, its opposite bank is a single 100. A reflected match would give two $\beta$ at $N$, leaving three $\alpha$ toward the lower vertical bank. This is impossible by the same protected terminal-$\alpha$ argument on $BN$, or by the available $\delta$ at $B$ if $N=B$. Thus the ordinary next cell is supplied. Continue to the first straddle, which must occur since $j=19$ is impossible.

At that first straddle, $M'E$ has available initial angle $\beta$ between $-w^2$ and $z$. Its first letter must be $C_2$, since starting with $A_1$ allows the same vertical word contradiction. Moreover the initial maximal $C_2$ run either fills the entire bank or is followed by $A_2$ or $B_2$: the proof ruling out a first $A_2$ or $B_2$ applies except when the reversed preceding $C_2$ run reaches the first point. If neither such letter occurs then the protected terminal run must itself reach that point.

In either case the reversed initial run has the strong start of the diagonal lemma. If followed by $A_2$ or $B_2$, the neighbor at the first transverse edge shows $\beta$ and supplies a whole 90 or 100. If the run fills the entire bank then $i=0$ by length modulo ten, and we have the whole opposing 100 at $E$. Hence at the first nonstraddled endpoint of its successive supplied slants on the line from $M'$ in direction $-w^2$, at distance $90l$ with $1\le l\le9$, the opposite bank cannot end with $\gamma$.

But the presence of a 100 requires $j\ge10$ by purity of $90j$ through nine, after removing $i$ short edges. Thus $BM$ has length at most 810 and consists entirely of $A_1$. At $N$ only $\alpha$ remains opposite the first slant of length 100. The opposing edge at $N$ on the line to $M'$ must be 19 since a 100 would match. Therefore the opposite partition of the combined length $100+90l$ starts with 19. Its number of short edges is a positive multiple $10n$ of ten. Its counts satisfy
$$
 19n+9u+10r=10+9l,
$$
so $n+r\equiv1\pmod9$ and $n+r\le9$. It has ten 19s and $l-1$ lengths 90. Its first edge starts with $\alpha$, and all edges end in $\gamma$ since two $\gamma$ cannot meet. This contradicts the stronger diagonal lemma and completes the exclusion.
