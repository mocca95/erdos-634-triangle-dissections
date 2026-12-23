# The lower bank of 100s with left angle alpha

Use the long-bottom configuration and physical coordinates $x+zy$. Write
$$
 L=(d,h),\quad B=(d+1501,h),\quad U=B+1710z,
 \qquad h=17.1i,\quad 1\le i\le9.
$$
Assume the maximal horizontal interval of tile edges containing $LB$ has only 100s on its lower bank, each with $\alpha$ on the left and $\beta$ on the right. We exclude the following twenty positions under this assumption:
$$
 d=190-19i\ \text{or}\ 209-19i,\qquad
 \text{and also }d=81,100\text{ if }i=1.
$$

Replace the polygon by the ordinary grid. Let $A$ be the extension to the left of $L$, and $R$ the extension to the right of $B$. Both belong to $S=\langle19,90,100\rangle$ by the whole upper bank. Since $h$ is nonintegral, the interval cannot reach $XO$, so $A<d$. The total length $1501+A+R$ is a multiple of 100 and at least 1700 because $99\notin S$.

## The eighteen small right gaps

Take $d=190-19i+19b$ with $b=0,1$. Then $R\ge199-A>199-d\ge9$, so there is a horizontal continuation past $B$. When $b=0$ it also continues past $B+19$, since then $d\le171$. The gap at $U$ is $D=3.61i+19(1-b)$.

In the signed projection calculation, the right cut in each of these positions uses only negative signed indices. Index $-1$ has length sum $u=0$ or 19, with $u=0$ compulsory when $b=1$. Index $-3$ has length sum $19i+100(1-b-u/19)$. All other sums are zero. The [verifier](uniform.py) checks every signed vector and tests individual lengths by subtracting them from these sums. Thus any nonincreasing whole-edge walk from $U$ toward $YO$ uses only strict steps
$$
 C=-19z^2,\quad H=19,\quad A'=-100z^2.
$$
For $b=1$ only $C$ occurs. The same restriction to $C$ holds after an initial $H$ if $b=0$. As usual any strict edge at a reached point can be taken, since one can complete the walk to the target side.

On any reachable parallel wall the outward bank toward $YO$ has only 90s. Indeed both slants of an outward tile must be strict steps, and the difference of those steps has to be parallel to $YO$. Only $H$ and $A'$ can give such a pair, with difference of length 90. Both banks are accessible by way of a common end. When only $C$ is available there can therefore be no parallel wall.

We apply the [vertical proof](../round5/vertical.md) at $U$. Its bank on the right of $BU$ has the required initial angle $\delta$, length 1710 and hence at most nine 100s. If the ray $w$ were present at $U$, the terminal angle would be $\alpha$ and the transverse test would give protection through depth nine. In fact at the first common point of the transverse chain the opposite arriving side can only be a 90, so the two $\gamma$ give protection without any vertical extension. This excludes $w$.

Now the [terminal beta argument](../round5/zero.md) excludes a tilted ray $-z^2$: a flat or $\gamma$ on its clockwise side would cover the grid ray $-z$, while $\beta$ gives $w$. Thus $\alpha$ would be necessary, leaving a terminal $\beta$ between $-z$ and $z^4$ on the bank from $B$. Its protected run cannot match the required 90 against this $\alpha$.

A strict edge must be available since there is no $w$. This already excludes $b=1$. For $b=0$ the first step is $H$ with clockwise $\gamma$. At $V=U+H$ the remaining gap $3.61i$ is positive, only $C$ is available and no parallel wall is possible. The second terminal-$\beta$ argument of [the same proof](../round5/zero.md) now applies with no intermediate vertical steps. To specify its inputs, the first diagonal from $U-90z$ to $V$ is clamped by the vertical line at its lower end and by the absence of the strict direction $-w^2$ at $V$. The alternative double $\beta$ at its lower end is excluded by the bank of length 1620. Thus the first ordinary cell supplies $-z$ at $V$. The overhang extends past $B+19$, as required to exclude nineteen completed cells. At an earlier stall the same bank lengths $90j$ and $90(19-j)$ and the same terminal $\beta$ apply. The contradiction by the [strong diagonal lemma](../round5/strong.md) uses only these bank conditions and the forced intervening angles. Thus the sole possible strict step $C$ is excluded at $V$ as well.

## The remaining two positions

Take $h=17.1$ and $d=81$ or $100$. Let $P=(d-A,h)$, the left endpoint of the horizontal interval. Its first lower 100 supplies a 19 along $-z^2$ ending at $F=(d-A+19,0)$. Thus $d-A+19$ belongs to $S$ by the base partition. The two length tests on $A$ give $A=0$ at $d=81$ and $A=0,19$ at $d=100$.

Suppose first $d-A=81$. The base interval $XF$ is a single 100. At $F$ the angle from $z^2$ to $-1$ is $\alpha$. Its tile therefore uses $FP$ and $FX$, giving a 90 on $-z^3$ from $X$ to $P$. The remaining angle at $X$ is $\alpha$ and cannot match this 90. By purity the opposite bank straddles $P$ along $XP$. When $P=L$ this is impossible because the continuation $-z^3$ lies strictly inside the ordinary collar tile between $1$ and $-w^2$. When $PL=19$, the upper side of $PL$ belongs to a whole horizontal 19. At $P$ only the angle $\beta$ is available between $1$ and $-z^3$, impossible for a 19.

Finally let $P=L=(100,17.1)$. Now $XF$ has length 119, with one 19 and one 100. If the edge ending at $F$ is 100, the same $\alpha$ at $F$ joins $F$ to $T=(19,0)$ and to $L$. This supplies a 90 on $-z^3$ from $T$ to $L$. But $XT$ must have $\alpha$ at $X$, since $\gamma$ exceeds the available $\delta$. Its $\gamma$ at $T$ runs from $z$ to $-1$, leaving only $\alpha$ next to that 90. Again the mismatch forces a straddle at $L$ through the collar tile.

If the edge ending at $F$ is 19, the $\alpha$ at $F$ supplies a 100 on $z^2$ straddling $L$. Its other bank has a breakpoint at $L$ since the first lower 100 starts there. Hence a whole edge from $L$ on $z^2$ is available to start a nonincreasing walk toward $XO$. It strictly decreases the gap and has signed index $+1$ for this cut (the height change per unit length is $+0.9$). But the [verifier](uniform.py) checks that the left cut here has zero length sum at $+1$ in every signed vector. This last contradiction proves the assertion.
