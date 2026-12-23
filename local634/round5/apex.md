# A suffix obstruction at heights 1881 and 1900

Use the notation of [the short cuts](../round4/cuts.md) in the theta triangle, in physical coordinates $x+zy$. Take $h=171$ or $190$, with $L=(d,h)$, $U=(d+1501,h+1710)$ and $d+D=209-0.9h$.

**Proposition.** The translations $D=0$, i.e. $d=55.1$ or $38$ respectively, are impossible. In the case $h=190,d=D=19$ both $L$ and $U$ admit an immediate strict drop toward their respective target sides. Every such drop from $U$ is the tilted vector $-100z^2$. No chain of tile edges, even a single subsegment of a longer edge, can give a horizontal cut from $U$ to $YO$ in any of these placements.

## A suffix of an exterior side

Suppose $T$ on $YO$ has a horizontal ray to the left along tile edges. Then the exterior word on $TO$ contains at least ten edges of length 100. Indeed the available angle at $T$ for the word from $T$ to $O$ is $\delta=\alpha+\beta$, from $-w$ to $-1$. The apex angle at $O$ is $\alpha$. The nine-letter proof of [the terminal obstruction](../round4/terminal.md) applies, with $Y,T$ there replaced by $T,O$ respectively. In detail the raised covers are parallel to $YO$ and strictly to its interior side. A slant at $T$ pointing strictly inside the available angle must have its opposite bank starting there, since $T$ is on the exterior. If the last letter is $C_2$, its transverse short edge at $O$ is along $OX$. This gives protection of every depth: at each successive point of that chain on $OX$, neither a slant nor a raised edge parallel to $YO$ can straddle because each such line crosses the exterior. These are precisely the start and end conditions for the word proof. All purities through nine are unchanged.

In particular, at heights 1881 and 1900 no such $T$ exists. The suffix length is 1729 or 1710. A partition of 1729 has at least one 19 by reduction modulo ten. Removing that 19 leaves 1710, for which the same count computation gives at most nine edges of length 100. Consequently the horizontal cut from $U$ is impossible. If $D=0$, $U$ itself gives the forbidden ray on the upper side of the collar. This proves the claimed exclusion.

## Two gaps of 19

For $d=D=19$, if either initial corner has no strictly decreasing ray, the two-factor argument of the short cuts forces both to have straddling outward sides. The straddler at $U$ is the length-90 edge of the parallel wall at gap 19 from height 1891 to 1981. That wall must continue above 1981: otherwise the inward bank has two breakpoints at heights 1900 and 1981, whereas 81 is not a sum of the three lengths. The next outward edge is again a 90.

The two outward sides give at their junction a tilted length 100 down to $T$ on $YO$ at height 1891, and a horizontal length 19 to the point $T'$ there at height 1981. Their intervening angle is $\alpha$, necessarily a single corner. A 100 on the horizontal would leave the target, so the two sides match exactly. Thus $TT'$ is an exterior edge of length 90, while the first outward tile also gives the horizontal ray at $T$. The suffix $TO$ has length 1719 and includes this 90. Its remaining 1629 cannot include ten edges of length 100. Indeed $90a+19b+100c=1629$ implies $b=1+10n$, hence $9a+10c=161-19n$. If $c\ge10$ then $0\le n\le3$, and reduction modulo nine gives $c\equiv 8-n\pmod9$. The least such $c\ge10$ is $17-n$, exceeding $(161-19n)/10$. This contradicts the suffix obstruction.

Hence both corners admit an immediate drop. The short cuts leave only $19$ or $-100z^2$ for the first step from $U$. The former is a horizontal cut at 1900 and has already been excluded.
