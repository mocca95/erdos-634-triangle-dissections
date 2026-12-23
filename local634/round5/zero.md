# The first nine heights with zero left gap

**Theorem.** In the long-bottom configuration $d=0$ is impossible for $h=19k$, $1\le k\le9$.

Put $P=10-k$. Use the [right-cut list](../round4/drop.md) and its notation
$$
 J=19z,\quad H=19,\quad R=-90z^2,\quad A'=-100z^2,\quad C=-19z^2 .
$$
The [ninth-height calculation](ninth.md) supplies the same hypotheses at $k=9$. In every case $B=(1501,h)$, $U=B+1710z$. The horizontal line at $B$ reaches $XO$ and continues to the right past $B+H$. In fact at $k=9$ neither length 1501 nor 1520 is possible by the lower bank result.

## A terminal beta

At the end of a prefix $J^t$ from $U$, $0\le t\le P$, there is no ray $w$ by [vertical protection](vertical.md). The same holds for a prefix $J^t H J^i$, allowing $i=0$, $i+t\le P$, if $H$ began with clockwise $\gamma$, by [the first common point argument](common.md). In either case the gap is positive and the ray $-z$ is present, in the second case by the first ordinary cell when $i=0$.

Suppose there is a tilted ray $-z^2$. Its clockwise side is a true corner starting with $\alpha$: a flat or $\gamma$ would cover $-z$, while $\beta$ gives $w$. Thus the angle from $-z$ to $z^4$ is exactly $\beta$, followed by $\alpha$ up to $-z^2$. We show this is impossible.

For $J^t$, read the right bank from $B$ to this point. It starts with available angle $\delta$, admits at most nine letters 100 and cannot have a first $A_2$ or $B_2$ by the vertical word proof. Its terminal $\beta$ must therefore end a $C_1$ run. The start of this run is protected, either by the remaining $\beta$ at $B$ or by the preceding letter ending in $\alpha$ or $\gamma$. The last slant has a whole opposite start since the adjacent $\alpha$ is a true corner. It must match a 90, impossible against $\alpha$.

For $J^t H J^i$ use the [column proof](stall.md) with the modifications for $t$ in [the extended version](common.md). We give the changes for the new terminal condition. Measure from $U'=U+tJ$ and write $V_i=U'+H+iJ$. If $j$ cells are given, put $M=U'-90jz$ and $M'=M+H$. On $M'V_i$, of length $90j+19i$, any horizontal continuation right at $M'$ is impossible by exactly the preceding terminal-$\beta$ argument. The same count bound holds by removing $i$ short letters, as in the column proof. This includes $j=19$. The argument on $BM$ is unchanged. Hence at some $10\le j\le18$ there must be a straddler on the slant through $M'$: for $j\le9$ a straddler would leave an initial $\beta$ but no 100s in the bank, forcing $A_1$ first and then only $A_1$ or $B_1$, each ending with $\gamma$, impossible.

At that straddler the bank $M'V_i$ starts with available angle $\beta$. It cannot end in $\beta$ without a first $A_2$ or $B_2$, since a terminal $C_1$ run, necessarily starting after another letter, would still be protected. The only possible first $A_2$ or $B_2$ follows the initial $C_2$ run from $M'$ by the column proof. This gives a strong start in reverse (the adjacent $\beta$ supplies a 90 or 100). The [strong diagonal lemma](strong.md) then contradicts the opposite $\gamma$ forced by the mismatched diagonal count. This excludes every tilt.

## Finishing the walk

At either type of prefix there is a strict step since no $w$ occurs. Take $J$ as long as available. With the tilt excluded, the only other option is $H$ with clockwise $\gamma$: a flat would cover $-z$ and an $\alpha$ would give a tilt. Thus we obtain $J^t H J^i H$, since there are at most $P$ vertical steps.

By [the two-factor label](../round3/parity.md) we must have
$$
 q^{-k}p^{-2}q^{-t}p q^{-i}p\in\langle q\rangle,
$$
since all remaining steps are $J,R$ and parallel shifts. The reduced word requires both $t$ and $i$ divisible by nine. If either is positive, $t+i=P=9$ and the last horizontal reaches $YO$ at height 1900, excluded by [the suffix argument](apex.md). Otherwise the [second horizontal step proof](two.md) applies, giving the last contradiction.
