# The lower run budget when $d\in\{0,19\}$

Assume $A=d$ in the notation of [the rows argument](../round4/rows.md). Put $P=10-k$, $Q=2-d/19$. Thus $U=(1539-19Q,1900-19P)$. Use $w=1/z$. Denote the five possible strict vectors from [the right cut](../round4/drop.md) by
$$
 J=19z,\quad R=-90z^2,\quad H=19,\quad A'=-100z^2,\quad C=-19z^2.
$$
This note concerns a walk that takes every available parallel shift along $+w$ to its lower endpoint, then one strict step. Read its lower words in reverse order starting with the $YO$ prefix from $Y$ as in [the lower endpoints proof](wall.md). In this note $n,a$ count strict steps $R,A'$, respectively, and $s$ is the number of $C$ steps divided by ten.

## Counting the long letters

The walk contains $P-s-n$ copies of $J$, $Q-s-a$ copies of $H$, and $10s$ copies of $C$. Its shifts together with its terminal height on $YO$ give total length of the lower words
$$
 D_* =1900-190s-100n-90a.
$$
Indeed $J,R,H,A',C$ change the height by $19,-81,0,-90,-17.1$, respectively, and a shift subtracts its length. Write $u,b_*,v$ for the total counts of $90,19,100$ in all words. Then $b_*=10b$ and
$$
 9u+19b+10v=190-19s-10n-9a,\qquad
 u+b\equiv-(s+a)\pmod {10}.
$$
If the words are not entirely 100s, $u+b\ge 10-s-a$, since $s+a\le2$. Thus
$$
 v\le 10-s-n-b.
$$
In particular the depth-nine proof applies to the concatenated block lengths unless $s=n=b=0$. In the equality case $v=10$ we have $u=10-a$. Ten consecutive 100s can occur only if no 90 lies between them. For example, if the exterior prefix and every nonempty later word have terminal angle $\alpha$, there must be a terminal 100 in each such word. Thus a single positive-level word containing a 90 breaks the block of ten. If every letter in the lower words has length 100, then $s=a=0$ by the same congruence.

## A modular restriction when $s=0$

For a shift of length $l$ along $+w$, let $r,q$ be the numbers of remaining $J,R$ and $H,A'$ steps respectively. In computing area parity one may replace each $A'$ by $H$ followed immediately by an additional shift of length 90, using $A'=H+90w$. This changes the signed area by one tile up to sign and the weight by 29 up to sign. Count all the resulting shifts, including the additional ones, in the next formula. Write $N_J,N_R$ for the numbers of ordered pairs in which a $J$ or $R$ respectively precedes an $H$ in this replacement word. Then
$$
 \frac{171k}{5}+\frac{19N_J-81N_R}{45}-
 \sum l\left(\frac r{50}+\frac q{45}\right)\equiv0\pmod2.
$$
Here congruence modulo two means that the entire left side is an even integer. For comparison use $H^Q J^P$ with no shifts in the chain of [the shift calculation](../round4/shifts.md). Relative to $Q=0$ the additional area is $2\cdot19Q\cdot1710/1710=38Q$, with the same weight. Interchanging $J,R$ alters area by two, and changing a final $J$ to $R$ preserves the difference of area and weight divided by 29 modulo two. Putting a $J$ before an $H$ in place of $HJ$ increases area by $2\cdot19^2/1710=19/45$. Putting $R$ before $H$ in place of $HR$ decreases it by $2\cdot19\cdot81/1710=81/45$. As before, each shift moves the rest of the walk down by $l$, with remaining normalized gap $17.1r+19q$.

Suppose **all actual shifts are multiples of 100**, allowing zero. Multiply by 45 and reduce modulo ten. An actual shift then contributes a multiple of ten, while an additional 90 contributes $-81r-90q$. The result is
$$
 \sum_{\text{original }H} r_H\equiv (Q-1)P\pmod {10},
$$
where $r_H$ counts strict $J,R$ steps after the indicated $H$. Indeed $N_J+N_R=PQ-\sum_{H,A'}r_H$. Thus if $Q=1$ a sole $H$ must follow all $J,R$, while an $A'$ alone is not ruled out. For $Q=2$ two $A'$ are excluded, one $H$ with one $A'$ requires the $H$ to precede every $J,R$, and two $H$ require their remaining counts to sum to $P$.

This restriction and the count above do not by themselves exclude all length-ten blocks or prove any tiling.
