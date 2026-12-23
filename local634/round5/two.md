# The second horizontal step

Assume $1\le k\le9$, $d=0$, $h=19k$. Suppose there are two consecutive horizontal steps $H=19$ from $U$ to $V$ and then $W$, both with clockwise $\gamma$, and that $U,V$ have no ray $w$. We show this is impossible.

The same initial data apply at the ninth height by [the ninth-height proof](ninth.md). In particular $B=(1501,h)$ has a right extension beyond $B+H$ by the width test (the left end is on $XO$). From $W=(1539,1900-19P)$, $P=10-k$, the only possible strict steps are $J,R$ by [the right-cut counts](../round4/drop.md). In particular a ray $-w^2$ is impossible.

## Clamping the two slants

The first ordinary cell is supplied by [the direct horizontal calculation](first.md). Set $M=U-90z$, $M'=M+H$, and $N=M-90z$. On the right of $BM$ the word has terminal $\gamma$ at $M$ by [the column proof](stall.md). Thus $A_1$ or $B_1$ is last. In the second case the horizontal 90 continues across $M'$, so $M'$ is not straddled on the line $M'W$. In the first case that line continues to $N$, where there is no straddle since the vertical continues. At $W$ there can be no straddle on this line since $-w^2$ is forbidden. So the opposite partition of $M'W$ or $NM'W$ is pure 100s, in particular matching $M'W$.

Take the [lower walk](wall.md) from $W$. If the match is ordinary, $W$ has a whole 90 along $-z$, so any parallel word at $W$ ends with $\alpha$. We next exclude the terminal $\beta$ of an $A_2$ in the other case as well.

## A reflected match

With a reflection, $M'$ has two successive $\beta$ ending at the ray $z$, with the common ray $-w^2$. The first ray of these two angles is $w^5$. Thus a rightward horizontal continuation at $M'$ is impossible since only $\alpha-\beta$ would separate it from $w^5$. Consequently the terminal tile on $BM$ is $A_1$. Its slant $NM'$ has already been matched. As in the column proof, by the word on $BN$ the match is ordinary. There are now two complete cells down from $U$. On the right at $M'$ the angle from $-z$ to $w^5$ is $3\alpha$. Thus three separate true $\alpha$ corners are compulsory. The last starts on $-w^3$.

But the proposed $A_2$ has 90 on $w$ from $W$ and 100 on $-w^4$. It overlaps this last $\alpha$ tile in either orientation. In coordinates relative to $U$, $W=(38,0)$ and $M'=(19,-90)$. The other two vertices of the $A_2$ are $(115.39,-107.1)$ and $(119,-90)$. The last $\alpha$ uses either $(126.1,-109),(26.11531,-75.2959)$ or $(39.349,-93.61),(56.449,-12.61)$. [The determinant check](two.py) tests the two overlaps using the convex triangle test of [the local pair proof](ha.md).

## Conclusion

Take the ordinary lower walk after the two initial horizontal steps. The first shifts at $U,V$ were empty, and each $H$ had a true clockwise $\gamma$. At $W$ the terminal $A_2$ was just excluded. At every later arrival, by $J$ or $R$, a nonempty parallel word must end in $\alpha$. Thus the [ten-letter argument](ten.md) applies through the paragraph proving that all shifts at positive levels are multiples of 100. In detail the [conditional induction](conditional.md) requires ten consecutive 100s after the second $H$. If not every letter is a 100, the total length bound allows just ten 100s with the other letters all 90s. The exterior prefix ends in a 100, since the final strict step is $J$ or $R$. Every nonempty positive-level word also ends in a 100, since a 90 could only end in the excluded $\beta$ or in $\gamma$, which cannot fit. Thus a 90 at positive level would separate two of the ten 100s.

The [cost congruence](cost.md) now gives $2P\equiv P\pmod {10}$ since both $H$ precede all $P$ steps in $\{J,R\}$. This is impossible for $1\le P\le9$. No other cases of the ten-letter argument are needed here. These computations use the horizontal closure to $XO$, unchanged also at $k=9$.
