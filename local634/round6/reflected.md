# The reversed bank when the height is at least 34.2

In the long-bottom configuration let $2\le i\le9$, $h=17.1i$, $d=3.61i+19r$, $r\in\{0,1\}$. This is the reversed order of the horizontal letters in [the bank calculation](bank.md). **None of these sixteen translations is possible.**

As usual let $L=(d,h)$, $B=(d+1501,h)$, $U=B+1710z$. The horizontal at $B$ continues to the right since its full width is at least 1700 and $d<52$. The right gap at $U$ is $D=19(11-i-r)$. By [the signed positions](positions.md), [this check](reflected.py) gives the following strict vectors toward $YO$ from $U$ on any nonincreasing whole-edge walk:
$$
 H'= -19w^2,\qquad A''=100w^4,\qquad H=19,\qquad A'=-100z^2 .
$$
Precisely $10-i$ steps are in the first two types combined, and $1-r$ in the last two. They all decrease the gap by 19. At any reached vertex we may test any strictly decreasing whole edge, since it can be followed by a walk to $YO$. Every outward bank of a wall parallel to $YO$ on the way consists of 90s. Indeed the two slants from its ends are both strict and cannot have length 90. Its lower endpoint supplies either $H$ with $\gamma$ or $A''$ with $\beta$. All these endpoints can be reached using a common end of the parallel wall.

## A straddler on the last slant

We prove there is no ray $w$ at $U$. Suppose otherwise. Read the right bank on $BU$. As in [the vertical calculation](../round5/vertical.md) it is clamped at both ends, with initial sector $\delta$, terminal angle $\alpha$, and at most nine 100s. There is no first $A_2$ or $B_2$ in its notation. This part of the proof uses only ordinary protection at internal starts. The last letter must therefore be $C_2$. Read its maximal terminal run in reverse, putting
$$
 p=-100z,\quad q=19w,\quad Z_j=U+(k-j)p+jq
$$
for a run of $k\le9$ such letters. The first opposite edge on the last slant at $Z_0$ is a 19 or 100 starting with $\alpha$. Indeed the run cannot reach $B$ by length. The preceding letter ends in $\beta$ or $\gamma$, leaving respectively $3\alpha$ or $\alpha$ after accounting for the $\beta$ of this slant. Thus every supplied prefix of the 90s along $Z_0Z_1\cdots Z_k$ ends at a straddler, by purity through nine.

We show all $k$ slants must be supplied. The following argument keeps the same diagonal even when the transverse starts do not have the ordinary protection in [the short-run proof](../round3/topword.md). At an internal junction in the row the two consecutive cells leave $\gamma$ between their $\beta$ and $\alpha$. If this angle splits, there are two $\alpha$ and one $\beta$, so the next up cell has ordinary protection. If it is a single $\gamma$ in the other orientation than the ordinary down cell, it supplies 90 against the 19 of the next up cell, again giving protection. Either way a shorter protected suffix would inherit the diagonal obstruction, contrary to [the depth-nine lemma](../round4/terminal.md). Thus the internal matches are all ordinary down cells.

When the remaining length of the row is $a>1$, these cells give a raised vertical of length $100(a-1)$ starting at the next transverse point $E=U+(k-a+1)q$ and ending at $Z_{k-a+1}$. Its far end is straddled on the diagonal. Its start cannot be vertically straddled since that would supply the unlisted strict direction $z$ on the true bank. The raised line is internal since it is to the right of $BU$. Its opposite cover is all 100s by purity through eight. The cover ends with $\beta$, since only that angle is available next to the diagonal straddler. If the terminal run read downwards does not fill the cover, its preceding $\alpha$ leaves $\alpha+2\beta$ beside its first $\alpha$, giving protection and the same contradiction. Thus the whole cover gives the next row. This proves the assertion by iteration, down to one cell.

At $Z_k=U+kq$ we therefore have a straddler along the diagonal. From this point follow the direction $-w^2$ of the diagonal until reaching the first nonstraddled endpoint after $Z_k$. At each step until then the true bank must supply a whole edge, necessarily $H'$ since the direction is strict and $Z_k$ was reached by parallel steps. Write $j$ for the number of these edges. Then $1\le j\le10-i\le8$. The opposite bank from $Z_0$ to this end has length $90k+19j$. Its number of short letters is $j$ modulo ten, hence at least $j$. Removing $j$ of them leaves $90k$, pure through nine. Thus this partition consists of $k$ lengths 90 and $j$ lengths 19. It starts with a 19 and angle $\alpha$ as proved above. Every letter must end in $\gamma$, since two $\gamma$ cannot meet. At the final endpoint this last $\gamma$ from $w^2$ to $-w^3$ gives an edge on $-w^3$, strictly decreasing and absent from the list. At zero gap it would leave the target. This excludes $w$ at $U$.

## The first strict edge

At least one strict edge exists at $U$ by the projection walk. A ray $-z^2$ is impossible by [the terminal beta argument](../round5/zero.md): the clockwise tile would have to start with $\alpha$ since $-z$ is present and $w$ absent, giving a terminal $\beta$ next to that $\alpha$ on the right of $BU$.

On $-w^2$ a clockwise flat would cover $-z$, a clockwise $\gamma$ gives $w$, and a clockwise $\alpha$ requires a strict horizontal 100. On $w^4$ a clockwise flat leaves the impossible angle $\alpha-\beta$ after $-z$. A clockwise $\alpha$ gives the excluded $-w^2$, and a clockwise $\beta$ gives an unlisted strict 90 along $-w^7$. Thus the first step must be $H$. This already excludes $r=1$.

## A fractional area for an immediate horizontal step

Suppose $r=0$. On the cut from $L$ to $XO$ the only strict steps are $19w^2$, exactly $i$ of them by the signed lists. No parallel wall exists at positive gap on this walk since its outward triangle needs two different strict directions. Hence the straight line $LX$ lies on tile edges. Take the chain from $X$ to $L,B,U$, then via $H$ and a whole-edge walk to $YO$, down to $Y$ and back to $X$. Its determinant sum divided by 1710 is an integer by [the winding argument](../round4/cuts.md). Consequently the determinant sum divided by 38 must be an integer as well.

After $H$ the remaining $10-i$ strict steps are $H'$ or $A''$. For this integrality test replace $A''$ by $H'$ followed by $-90w$. The change in determinant sum is $\pm1710$, divisible by 38. Delete each parallel shift of integral length, adjusting the final interval on $YO$. This changes the determinant sum by twice the signed shift times the remaining gap, which is an integral multiple of 19. So compare simply with the polygon
$$
 X,L,B,U,U+19,(1556.1,1881),Y .
$$
Here $(1556.1,1881)=U+19+(10-i)H'$. By [direct substitution](reflected.py) the determinant sum divided by 38 is $-i/10$ modulo one. This is impossible for $2\le i\le9$.
