# The lower interval when the height is 190

Let $h=190$, $d=0$ or $19$ and use the physical coordinates and the long-bottom polygon of [the short cuts](../round4/cuts.md). Thus $L=(d,190)$, $B=(1501+d,190)$, $U=(1501+d,1900)$. Replace the polygon by the ordinary grid. Assume the horizontal interval containing $LB$ does not extend beyond $x=1520$ on the right. When $d=19$ this follows automatically: a ray $w$ is compulsory at $U$ by [the finite-side lemma](fan.md), so a right extension would contradict the [vertical proof](vertical.md). Indeed its terminal angle is $\alpha$, the bank length 1710 permits at most nine 100s, and every opposing edge on a parallel wall at $U$'s gap of 19 is 90, which supplies the same protection in that proof.

**Claim.** This horizontal interval runs from $F=(0,190)$ to $(1520,190)$, and its lower bank consists of eight 90s and eight 100s.

## A label test at two heights

Use the [two-factor labels](../round3/parity.md). Every true vertex at normalized height 90 above the base has label in $\langle p\rangle$. Indeed [the verifier](bottom.py) uses the [projection calculation](../round4/drop.md) to check that each possible descending edge of odd exponent on a whole nonincreasing walk from such a vertex to the base has length 90. Such edges contribute the identity. Even exponents and horizontal shifts contribute only powers of $p$, and the terminal point on the base has label in this subgroup.

There is no horizontal whole edge of length 19 or 100 at height 100. By [the parallel bound](../round4/parallel.md) every maximal interval there consists of one or two 90s on its lower bank. The opposite bank has the same lengths by purity.

When $d=19$, the [apex argument](apex.md) gives an immediate step to $XO$ from $L$. Its possible vectors are $-19$ and $100w^2$. The endpoint has height 190 or 100. In both cases its label is $q^{-1}$ and the return step contributes $p$. When $d=0$ we start instead at $F$ with label $q^{-190}=q^{-1}$. Thus in both cases the label of any breakpoint $(x,190)$ on the horizontal line under consideration is $q^{-1}p^x$. Here $x$ is integral by the common ends of the banks. If $x$ is not divisible by nine, a whole edge $100w$ or $-100z$ at this point would reach height 90 with label $q^{-1}p^xq$, impossible.

## The extension to the left

Take $d=19$. Suppose there is no horizontal continuation to the left at $L$. The step $100w^2$ lies on the counterclockwise bank of its ray. A clockwise $\alpha$ would provide the excluded continuation, and a clockwise $\beta$ would put the other endpoint of the incident 90 at $x=19-90\cdot0.37449<0$.

The available angle from $w^2$ to $1$ is $2\alpha+2\beta$. Enumerate the true fans in this sector with 100 on the first ray, rejecting descending edges absent at height 190 from the right-cut calculation toward the base, and the two newly forbidden lengths 100 in directions $w,-z$. The only remaining angles are $\beta,\gamma$ by [the verifier](bottom.py), with a 90 along $-z$ in the first triangle. But this triangle has a horizontal side of length 19 at height 100. This proves the extension.

## A short side ending in $\gamma$

Suppose a horizontal 19 on the lower bank has $\gamma$ at an interior junction $P=(x,190)$ where $9\nmid x$. Assume the 19 points left from $P$. The rightward case is the reflection of this local argument, which excludes both directions $100w,-100z$ symmetrically. The triangle's 90 goes from $P$ to $Q=P+90w$. Its opposite bank begins at $P$ since the horizontal interval continues through $P$.

If the opposite bank has a breakpoint at $Q$, it consists of one 90. Its angle at $P$ must be $\beta$, since two $\gamma$ cannot meet on this bank. Then the opposite tile has a horizontal 19 at height 100, impossible.

Otherwise $Q$ is straddled on this line. Its label is still $q^{-1}p^x$, so no descending whole 100 in direction $w$ or $-z$ there can reach $XY$. Enumerate the true half-plane fan from $-w$ to $w$ at $Q$. Its first angle is $\beta$ with first side 90. Forbid the just excluded drops, the descending steps absent in the height-100 projection test, and horizontal lengths other than 90. [The same verifier](bottom.py) gives no possible fan. In both finite tests the two possible hands of every corner are tried, and a ray $s w^j$ is descending exactly when $s\sin(-j\delta)<0$.

## Counting the bank

The only possible full lengths are 1501 and 1520, since any extension has length in $\langle 19,90,100\rangle$. Write $a,b,c$ for counts of 90,19,100 respectively. At length 1520 we have $b=10m$ and $9a+19m+10c=152$, so $0\le m\le8$ and $a=c=8-m$ by reduction modulo ten. Similarly at length 1501 the counts are $a=c=7-m$, $b=9+10m$ with $0\le m\le7$. In the subsequence of lengths 19 and 100 each side advances $x$ by one modulo nine. Thus among every nine of those sides at most two can have either endpoint with $x$ divisible by nine. Every length 19 requires such an endpoint for its $\gamma$, with at most one exception at the rightmost endpoint. Therefore $b\le 2\lceil(b+c)/9\rceil+1$. At length 1501 this gives $9+10m\le2m+5$, impossible. At length 1520 it gives $10m\le2m+3$, forcing $m=0$ as claimed.

## A wall capped on the right

More generally let $F'=(u,190)$, $u$ integral, be a breakpoint on a horizontal line of tile edges continuing at least $22$ to the right, with a vertical line of tile edges down from $F'$ to $X'=(u,0)$. Read the right bank of that vertical from $F'$. The first angle must be $\gamma$ and the first edge either a 19 or a 90. When the lower bank on the horizontal line does not start with a 19, the first vertical edge is therefore 19 and the horizontal is 90, with $\gamma$ at $F'$. In particular this applies at $F$.

Indeed this bank has a breakpoint at each end, by the rightward continuation and the exterior. The available angles at $F'$ and $X'$ are $\gamma$ and $\delta$, respectively. Its partition is ten 19s or one 90 and one 100.

* A first 90 with $\beta$ gives a 100 along $z^4$, forbidden by the height-190 test.
* If the first edge is 19 and starts with $\alpha$, it ends with $\gamma$ at $(u,171)$. The next edge must begin with $\alpha$ and hence gives a 100 along $w$. This is forbidden by the [signed test at 171](seam.md), since $u$ is integral.
* Suppose it starts with 100 and put $P=(u,90)$. The remaining 90 has $\beta$ at $X'$ since $\gamma$ is too large, and therefore $\gamma$ at $P$.

  If the 100 starts with $\beta$, its 90 along $z^4$ ends at $R=(u+17.1,93.61)$. The remaining $2\alpha$ at $F'$ gives a 19 opposite this 90 since 100 on $z^4$ is impossible. By purity the opposite bank straddles $R$ along this line. Thus the original bank must continue with a whole 19 since a 90 would cross the base. The old $\gamma$ from $-z^4$ to $z^3$ leaves $\delta$ from $z^3$ to $z^4$. The new 19 must start with $\alpha$, putting a 100 on $-z^6$. This is impossible by the same height-190 test: the two consecutive descending steps from $F'$ to $R$ and along $-z^6$ would include the excluded pair $(6,100)$.

  If the 100 starts with $\alpha$, the other vertex of the triangle is $Q=(u+17.1,171)$, and $PQ$ has vector $-90w^2$. The available angle at $P$ between $1$ and $-w^2$ is $\alpha$ since the remaining 90 uses $\gamma$. Thus the opposite bank on $PQ$ starts with a 19 or a 100. The line from $P$ can continue for at most $1000/9$ units until it reaches height 190 at $x=u+190/9$. This point cannot be a breakpoint on the horizontal cap, all of whose breakpoints are integral from a common end, so the two lines cannot cross there. A 100 cannot realign with the 90 in this distance. Starting with 19, alignment requires $19+90=90+19$, the only possible common length. Thus at $Q$ the next 19 on $-w^2$ starts within the angle $\delta$ from $-w^2$ to $-w$, beside the existing $\gamma$. It must start with $\alpha$ and give a 100 along $w^4$. This ray rises to height 190 at horizontal offset $17.1-19\cdot0.7739/1.071$ from $F'$, strictly between 3 and 4, again impossible.

Consequently the first angle is $\gamma$. The only use of 22 units of cap is to cover the intersections in the last paragraph. Any length strictly greater than $190/9$ suffices.
