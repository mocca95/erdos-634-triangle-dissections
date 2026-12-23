# The shift 81 and the last fractional gap

Let $h=171$, $d=17.1$ in the [fractional calculation](fractions.md). Use the same coordinates, with $U=(1518.1,1881)$. **This translation is impossible.**

The right extension has been proved. As the gap at $U$ is 38, the list of [short cuts](../round4/cuts.md) contains only $H=19$ and $A'=-100z^2$. The [vertical argument](vertical.md) excludes $w$ there. Thus the first offset $x$ is zero. In the whole-chain parity calculation the right cut must satisfy
$$
 10y+9s\equiv720\pmod {900},
$$
where $y$ is the second offset, positive for a downward shift. Consequently $s$ is a multiple of ten. For $0\le s<100$, the conditions $190-s\in S$ and $s+100j\in S$ for some nonnegative $j$ with $s+100j\le171$ leave only 0 and 90. The first is the partition on $XO$ after a step $-19w$ from the lower wall endpoint when $s>0$. The second is the inner bank to the lower common end. For $s=0$ both numerical tests hold automatically, including the case of the alternative immediate step.

Thus $y$ is 72 or 81. A tilted first step must have a clockwise angle $\alpha$ since $-z$ is present and $w$ absent at $U$. Its endpoint would have a $w$ ray because the second offset is positive. This violates [the finite-side lemma](fan.md). Hence there is no such ray of tilt and the first step is $H$ with a clockwise $\gamma$. At $V=U+H$ the upper comparison of [the fractional calculation](fractions.md) excludes $y=72$ exactly as there. This leaves 81.

The bottom extension in fact goes strictly past $B+H$. Otherwise the total bottom length is 1520, since no addition fits to the left of the collar. The reflected bank then has eight 90s and eight 100s as before. Its diagonal cut now has $r\equiv-19\pmod {10}$ since the first endpoint in reflected order is $B+H$. The same right-hand determinant calculation gives
$$
 -9247/5-r/5+81/45\equiv0\pmod2,
$$
impossible by that residue of $r$.

## The column beside the trapezoid

Use [the column argument](stall.md) with $i=0$. Its hypotheses here are the horizontal continuation past $B+H$, the whole vertical side $BU$, a clockwise $\gamma$ at the first step, and the ray $w$ at $V$. At $V$ the only strict options are $H,A'$, so $-w^2$ is forbidden and the first diagonal must match as before. On the wall at $V$ the outward edges are all 90s. The proof of [vertical protection](vertical.md) needs no upward extensions at all in this case. Thus the same column argument gives the mismatched diagonal, with a $\gamma$ on the opposite bank at its first common endpoint.

By [the stronger diagonal lemma](strong.md) the only case to consider is a bank consisting entirely of $C_2$ letters, starting at the first failure to complete a cell in the column and ending at $V$. Its length $90j=100r$ with $1\le r\le9$ forces $j=10$, $r=9$.

In the notation of the stronger lemma, the transverse chain goes from $V$ along $w$. The first breakpoint of the opposing partition in that direction is 81 units away. As long as the chain continues all subsequent opposing breakpoints are 90 apart. Hence the first eight supplied transverse endpoints are straddled. The ninth, if supplied, is $E=V+171w$ and is a common endpoint.

The proof of the stronger lemma uses the transverse straddles through depth eight to force every proper prefix match to be ordinary. Its endpoint argument applies unchanged until the last possible one-cell row, where the ninth transverse endpoint might be used. To check the base case there, the old cell supplies a $\gamma$ from $-w$ to $w^2$ counterclockwise at $E$. The arriving outward 90 supplies a $\gamma$ from $1$ to $-w$. A $\gamma$ on the opposite diagonal bank immediately after $w^2$ would leave exactly $\beta$ before $1$. This requires a whole 90 or 100 on $1$, impossible at gap 19. Thus even this last case has no opposite $\gamma$. The contradiction with the required mismatch completes the proof.
