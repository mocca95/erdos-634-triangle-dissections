# The right cut in the first eight rows

Take the long-bottom six-layer case of [the rows argument](rows.md) with $h=19k$, $1\le k\le8$. Here $d\in\{0,19,38\}$, $A$ is the upper-bank left extension and $x_0=d-A$. Thus $A$ and $x_0$ are multiples of 19. Let
$$
 B=(d+1501,h),\qquad U=(d+1501,h+1710)
$$
in the physical coordinates $x+zy$.

**Claims.** When $d=38$, necessarily $A=38$. When $d=19$ and $A=0$, every whole-edge descent from $U$ to $YO$ uses exactly ten strict drops of size $3.61$. If there is such a descent with no parallel steps and no steps of length 90, then $k=8$. In this last case the order of the strict drops is forced. No existence of any of these descents with prescribed extra properties is asserted.

## All strict drops

Put $P=10-k$, $Q=2-d/19$. The normalized gap at $U$ is $D=17.1P+19Q$. Consider a [projection walk](projection.md) to $YO$, made of whole edges with this gap nonincreasing. The [verifier](drop.py) uses exactly the tenths transfer of the rows argument, keeping for each state the union of possible pairs (absolute index, individual length). A length $n$ can occur in a coefficient $N$ precisely if $N-n$ belongs to the length monoid. No compression is used. The tenths totals are formed at indices 2 and 1, with the divisibility test at every larger index. The bound 192 covers every distance needed here. Running `python3 -B drop.py` gives the following possibilities:
$$
 \begin{array}{c|c}
 d & (|j|,n)\\\hline
 0,19 & (1,19),(2,19),(3,19),(3,90),(3,100)\\
 38 & (2,19),(3,90)
 \end{array}
$$
The strict displacement table follows from $z+1/z=0.9$, $w=1/z$:
$$
 \begin{array}{c|r|c|c|c}
 (|j|,n) & \text{drop} & \text{first vector} & \text{second vector}
 & \text{changes in }y\\\hline
 (1,19)&19&19&-19w^2&0,17.1\\
 (3,100)&19&-100z^2&100w^4&-90,107.1\\
 (2,19)&17.1&19z&-19w^3&19,-3.61\\
 (3,90)&17.1&-90z^2&90w^4&-81,96.39\\
 (3,19)&3.61&-19z^2&19w^4&-17.1,20.349
 \end{array}
$$

If the counts of $17.1,19,3.61$ are $p,q,r$ respectively, then
$$
 90p+100q+19r=90P+100Q .
$$
Thus $r=10s$ and $9(p+s)+10(q+s)=9P+10Q$. Since $0\le P\le9$, $0\le Q\le2$, another solution would require a change by ten in $P$ and minus nine in $Q$, or the opposite, impossible. Therefore $p=P-s$, $q=Q-s$, $0\le s\le Q$.

Let $i,j,l$ be the numbers of second vectors used for the drops $19,17.1,3.61$, respectively. Both endpoints have integral $y$, and parallel whole-edge steps change $y$ by integers. The first vectors of the last row have total change $-171s$ before replacements. Consequently
$$
 100i+390j+449l\equiv0\pmod {1000}.
$$
Reduction modulo ten gives $l=10v$. Divide by ten and reduce modulo ten again to get $j+v\equiv0\pmod{10}$. But $j+v\le P\le9$, hence $j=v=0$. Since $i\le2$, it too vanishes. Thus only first vectors occur.

## Word constraint

Use the [two-factor labels](../round3/parity.md), with generators denoted by $p_0,q_0$ of order nine. From $X$ to $U$ the label is
$$
 p_0^{x_0}q_0^{-k}p_0^{A+7}.
$$
Indeed the rows give a vertical chain of $k$ whole $19z$ edges from $(x_0,0)$ to $(x_0,h)$. All rows have $\gamma$ at the left. When following the original row down, any intermediate left extension is a multiple of 90 and cannot fit since $x_0\le38$. From this point go horizontally to $B$ and up to $U$. The horizontal length is $1501+A$ and $1501\equiv7\pmod9$. The vertical length $1710$ gives no letter.

Every terminal point on $YO$ has label in $\langle q_0\rangle$. In the table each first vector dropping 19 or 3.61 contributes $p_0$, either vector in the first-vector column dropping 17.1 gives $q_0^{-1}$ or the identity, and all parallel displacements give powers of $q_0$.

For $d=38$ only powers of $q_0$ can be appended. Since $1\le k\le8$, reduced word form therefore requires $x_0=0$ and $A=38$. For $d=19,A=0$, the initial label is $p_0 q_0^{-k}p_0^7$. Appending just one $p_0$ with arbitrary intervening odd-generator powers cannot leave a pure odd-generator power. Hence $s=1$ is necessary. In particular every walk in this case has ten displacements $-19z^2$, precisely $9-k$ displacements of the two allowed types dropping $17.1$, and possibly parallel steps.

## A special walk with no shifts or 90s

Suppose now that $d=19,A=0$ and one such walk has only the steps $C=-19z^2$ and $J=19z$. The total number of negative $q_0$ letters including the initial label is $k+(9-k)=9$. The initial nontrivial $q_0^{-k}$ syllable has to disappear in normal form to clear the initial $p_0$. Thus all nine negative letters must merge. Every intervening block of $C$ steps after the first $J$ and before the last $J$ must have length divisible by nine. Before the first $J$ the initial $p_0^7$ must be completed to a multiple of nine, requiring two of the ten $C$ steps. The other eight cannot form a group of nine. This forces
$$
 C^2 J^{9-k} C^8.
$$
The endpoint is $(1710,1710)$.

Take the chain from $(19,0)$ along the base to $Y$, along $YO$ to this endpoint, back along the walk to $U$, down to $B$, left to $(19,h)$ and down to $(19,0)$. All portions are on tile edges. As in [the cuts argument](cuts.md) its signed area in tile units must be an integer with the same parity as the total oriented weight divided by 29, by winding numbers on individual tiles. The weight is
$$
 3230+1710+190+19(9-k)+1710-1501+19k=5510=190\cdot29.
$$
For the signed area, the intermediate points of the outward walk after its first two blocks are
$$
 (1558,1710+19k-34.2),\qquad (1558,1846.8).
$$
Summing $x_i y_{i+1}-y_i x_{i+1}$ around the stated chain, reversing the walk, and dividing by 1710 gives $(9652+171k)/5$. This is an even integer only for $k=8$.

This last argument gives no restriction of this form if the descent requires parallel steps or 90s. The ten small drops have not been excluded.
