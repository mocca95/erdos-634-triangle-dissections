# The ten-letter threshold for $d=0$

Take the walk and words of [the conditional proof](conditional.md) for $Q=2$, $P=10-k$, $1\le k\le8$. Suppose every $H$ used starts with a true clockwise $\gamma$, and no $C$ starts with a clockwise $\gamma$.

**Proposition.** Suppose also that no positive-level word ends in $A_2$ (a 90 ending with $\beta$). Then all the letters of all lower words have length 100. The first strict step is $H$ at $U$, and the second $H$ is the final strict step, meeting $YO$ at height $1900-100P$. The exterior prefix from $Y$ thus consists of $19-P$ consecutive lengths 100. This is a necessary configuration only.

In particular the extra assumption holds if at each endpoint reached by $H$ with a nonempty parallel stretch the ray $-z$ is present, since it leaves precisely $\alpha$ to the direction $w$.

## Where the count is needed

With the two assumptions on strict steps, [the conditional proof](conditional.md) has only the ten-letter exception. More precisely at least ten letters of length 100 must occur **after the last strict step other than $J$**, counting in forward walk order and including the exterior prefix in this final portion.

Indeed start the lower-word induction at the exterior word. Unless one of the exceptional strict steps intervenes, it goes only across $J$ steps. At a different arriving step it gives a contradiction in the current word, before going on to the next word. If the total count in this portion were at most nine, every run and every inherited diagonal used in this induction would be within the bound. The same applies if this portion has no consecutive block of ten 100s. This is just the diagonal propagation in [the wall proof](wall.md) and its use in [the conditional proof](conditional.md), stopped at the first non-$J$ arrival.

## When some letter is not a 100

Use $s,n,a$ from [the cost calculation](cost.md). The bound there gives $s=n=0$, no length-19 letters, and exactly ten 100s. All ten must occur in the indicated portion, consecutively. No nonempty positive-level word can end in a 90. Its terminal angle cannot be $\gamma$ by the arrival angles, and a 90 ending with $\beta$ was excluded in the hypothesis. If there is a positive-level word containing a 100, then the exterior word must end in a 100 too. Indeed in this case at least one $J$ followed the last non-$J$ step, so the nonempty exterior word ends with $\alpha$. Any 90 at positive level would separate this exterior 100 from the final 100 of the same word as the 90, impossible. If there are no 100s at positive levels, those words must all be empty. Thus all positive shifts are multiples of 100. There is no positive shift before either of the two steps in $\{H,A'\}$ since each such shift would spend a 100 outside the final portion.

By [the cost congruence](cost.md), the sum of the numbers of remaining $J$ steps after the original $H$ steps is $P$ modulo ten. So two $A'$ are impossible. With one $H$ it must precede all $J$ steps; with two $H$ the two remaining counts sum to $P$ exactly, since $P\le9$.

By [the two-factor word](../round3/parity.md) the label at $U$ is $q^{-k}p^{-2}$, as in [the right cut](../round4/drop.md). Each $H$ or $A'$ appends $p$, and $J$ appends $q^{-1}$. All later shifts are powers of $q$. The number of $J$ steps preceding the first $p$ and the number between the two $p$ steps must each be divisible by nine. Indeed both positive $p$ letters must merge with the initial $p^{-2}$ before the label can lie in $\langle q\rangle$.

The two possible initial orders $H,A'$ and $A',H$ are excluded by [the local pair test](ha.md). In the second order the tilted step starts with $\alpha$ by the priority rule, just as in the first. The only other possibilities require $P=9$ and begin with $H,J^9$ followed by $H$ or $A'$. In the horizontal case this last $H$ reaches $YO$ at height 1900, contrary to [the exterior suffix bound](apex.md). In the tilted case the last nine $J$ supply 171 units of a vertical wall before $A'$. Its endpoint is on $YO$, providing the $w$ ray forbidden by [the finite-side lemma](fan.md), which needs only 133 units of vertical side. At this translated origin the other exterior sides are still well beyond its test neighborhood. This disposes of every case with a non-100 letter.

## When every letter has length 100

The [cost congruence](cost.md) gives $s=a=0$. Hence exactly two $H$ occur. Up to the first $H$, consecutive $J$ steps from $U$ allow no $w$ ray by [the vertical-side proposition](vertical.md). Nor can the priority rule choose $R$ there: its clockwise $\gamma$ would contain the known $-z$ ray, while $\beta$ would give $w$. Thus only $J$ can occur before the first $H$. Their number must be divisible by nine by the two-factor argument just given, regardless of parallel shifts after the first $H$. Nine would exhaust $P$, impossible since the remaining counts of steps in $\{J,R\}$ after the two $H$ must sum to $P$. The first $H$ is therefore immediate and the second is last.

Suppose $n$ copies of $R$ occur, and the total parallel length between the two $H$ is $100u$. There is no parallel shift before the first $H$. At least ten 100s are needed after the second $H$, so $n+u\le9$. Between these two $H$ the net exponent of $q$ is $100u-(P-n)$, hence $n+u\equiv P\pmod9$. The only alternative to $n+u=P$ is $n+u=0$ at $P=9$. Then the final $H$ reaches height 1900, again impossible. Thus the terminal height is $1900-100P$, as claimed.
