# The two exceptional positions with the reversed lower bank

In [the horizontal-bank list](bank.md), the two positions
$$
 h=17.1,\qquad (d,D)=(112.61,81)\quad\text{or}\quad(93.61,100)
$$
are impossible.

We use the ordinary filling, $B=(d+1501,h)$, $U=B+1710z$. The horizontal line at $B$ has a continuation to its right. Indeed its maximal length is at least 1700 by the bank count, with at most $d$ added to the left of the original 1501.

## The fan test

Use the frame $(-w,-1)$ at $Y$ from [the signed positions calculation](positions.md), with strict descent toward $YO$. In local coordinates a ray $s w^j$ is strictly descending precisely for $s t_j>0$, and its physical direction is $-s w^{j+1}$. In particular the physical rays $-z,-1,w$ have local descriptions $(1,-2),(1,-1),(-1,0)$ respectively. The horizontal step $H=19$ to the right has local exponent $-1$.

The [verifier](extra.py) collects the possible strict terms $(j,n)$ from all signed right-cut lists for each of the two placements, by testing whether the relevant coefficient minus $n$ belongs to the length monoid. The same collection after consuming $H$ in the second placement is contained in the collection for the first. In particular no positive length at $j=1$ remains after $H$.

At any reached point on a line of tile edges parallel to $YO$, both banks of the maximal line are reachable via a common end. For the upper endpoint of any edge of the outward bank test the corner extending counterclockwise from the physical ray $w$, using the two possible hands for each angle. Require only that every strictly descending edge at this corner belongs to the collection. At gap 81 there is no such corner, so no parallel line can occur. At gap 100 there is just one possible corner: $\beta$ with 90 on $w$ and 100 on $-z^2$. Thus the outward partition consists solely of 90s.

Also test the whole sector counterclockwise from physical $-z$ to $-1$ whenever these two rays are known. Its angle counts are $(5,3)$ in $\alpha,\beta$. Enumerate the ordered fans allowing at most one flat and trying either hand on every true corner. As above, require only the strict-step condition at every true corner. The results are:

* Gap 81 gives two possible fans. Both start with $\alpha$, which gives the forbidden ray $w$. Thus the two known rays cannot coexist in this case.
* Gap 100 gives thirteen fans. An initial $\alpha$ gives $w$. An initial $\beta$ is immediately followed by a true $\alpha$. The only other initial corner is $\gamma$, with a whole 90 on $-z$ and the whole step $H$.

## Applying the test

At $U$ we have both known rays from the collar. Hence $D=81$ is excluded at once. For $D=100$, the [vertical proof](../round5/vertical.md) excludes $w$. Its right bank on $BU$ has the required initial angle $\delta$ by the continuation at $B$, and its length 1710 permits at most nine 100s. At the first common point on any supplied terminal transverse chain, the opposing edge is a 90 giving a second $\gamma$, so no vertical extension in that proof is needed. An initial $\beta$ in our fan test is also impossible by the [terminal beta argument](../round5/zero.md): the adjacent $\alpha$ cannot supply the matching 90 of the protected final $C_1$ run. We must have the last alternative with $H$.

Write $V=U+H$ and $M=U-90z$. The slant from $V$ to $M$ is $100w^2$. It has a whole opposite match, exactly as in [the direct horizontal calculation](../round5/first.md). The continuing vertical clamps it at $M$. A straddle at $V$ would give a true ray $-w^2$, which is a strict step of local exponent $1$, excluded after $H$. The reflected match would put two $\beta$ angles at $M$, leaving three $\alpha$ on the right of $BM$. The word proof there excludes this by the same initial $\delta$ and the unchanged bank length 1620.

Thus the ordinary match gives a whole 90 along $-z$ at $V$, alongside the incoming $-1$ ray. The gap is 81 and the residual collection is a subset of the gap-81 collection. These two rays cannot coexist by the first part, proving the exclusion.
