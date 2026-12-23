# A limitation of the current bound with four lower indices

This note specifies which information is lost if one attempts to extend [the component argument](current.md) just by balancing counts. It gives **no tiling of the target**. Every attached small polygon in the example can itself be tiled exactly. [The width and area obstruction](positive_leaves.md) proves that none of the basic arrays can be installed in the target.

## The projection

Use the theta convention of [the geometric argument](theta.md) with $e=f-1$, $L=b=e+f$, $f\ge9$. Retain the following tests.

1. For each owner and lower index, keep the numbers of each sign and hand at every local phase modulo $L$. These counts must be nonnegative integers. With signed hand differences $A_r,B_r$ and totals $A,B$, require
   $$
   P_r-Q_r=A_r-B_r,\qquad P_r-Q_{r+1}=J,\qquad A-B=LJ,
   $$
   where $P$ counts positive $A$ and negative $B$, and $Q$ the other two. Indeed the endpoint measures for the lower arcs at $j$ and $j-3$ agree within the owner by bank cancellation. Finite support makes them all zero.
2. Keep the sum of currents $\sum(-1)^jJ=t$, total population $Lt^2$, and the requirement that the population in each owner divided by $L$ be integral of the same parity as its signed current. The signed boundary polynomial in units of $b$ for an entry must be
   $$
   Z_j=X^j\left(f(fA+eB)/L+B X+A X^2+f(eA+fB)X^3/L\right)
   $$
   and these sum to $-tfX^{-1}+te-tfX$. Keep the full coefficient transmission off the axes of a parent. At each nonzero phase, the children's total boundary plus the parent's signed $b$ terms at that phase must vanish away from the parent's axes.
3. At a nonzero phase without an attachment require opposite pairing. At an attachment even provide enough individual $b$ edges in the parent to face the designated runs of the child's boundary, allowing the other transfers on the parent's axes. Require that the phase-zero edges of the root owners have the signs of the equality case, and that their three source inventories sum as vectors to an interior point.

We impose no relative positions on the different pieces. In particular these conditions do not impose collinearity of individual runs, missing angles, lengths of the opposing long-edge banks or disjointness of regions.

## Arrays

Take $t=L$ or $L-1$. For $t=L$ let $R=\{f\}$ and $\ell=2$. For $t=L-1$ put
$$
 r=\lfloor(3e+1)/2\rfloor,\quad R=\{r,3e+2-r\},\qquad \ell=6.
$$
Write $m=|R|$, $h=1+\lfloor ef/\min R\rfloor$, $g=2$, $k=t-h-g-\ell$. In the second case $h\le e-1$, since $\min R\ge3e/2$ and $e\ge8$. Thus $k\ge1$ in both cases. The three root owners are $F,G,H$ and one leaf $D_i$ is attached to $F$ at each $i\in R$. Use the following totals. The last column is repeated at each attachment phase in the parent. Every other nonzero local phase has zero signed counts.

| Owner | $j$ | $J$ | $A$ | $B$ | $(A_i,B_i)$ away from the root |
|---|---:|---:|---:|---:|---|
| $F$ | $-3$ | $-h$ | $-eh$ | $fh$ | $(-1,-f)$ |
| $F$ | $0$ | $\ell$ | $f\ell$ | $-e\ell$ | $(0,-f)$ |
| $G$ | $-2$ | $g$ | $eg-h-m$ | $-fg-h-m$ | $(0,0)$ |
| $H$ | $-1$ | $-k$ | $-fk-\ell$ | $ek-\ell$ | $(0,0)$ |
| $D_i$ | $-2$ | $0$ | $1$ | $1$ | $(0,0)$ |

At phase zero take the balance of each column. Each child has boundary coefficients $f,1,1,f$ in exponents $-2,-1,0,1$. Adding the parent's $b$ terms at $i$ leaves just one unit at exponent 0, an axis of $F$. The whole polynomial has the required value by substitution. The child's signed current is zero, yet the parent's two signed jumps, after multiplying by $(-1)^j$, are $-e,f$. This is precisely where (1) of [the current argument](current.md) fails if applied per index.

Here are the raw counts. Reverse the phase order and swap forward and backward for odd $j$, using primes for the resulting coordinates, and write $D_s'=P_s'-Q_s'=(-1)^j(A_{(-1)^js}-B_{(-1)^js})$. For root entries take $Q'_0=0$ and
$$
 Q_s'=(L-s)|J|-\sum_{a\ge s}D_a',\qquad P_s'=Q_s'+D_s'\qquad(0<s<L),
$$
with $P'_0=D'_0$. For the children take $P=Q=1$ throughout. These arrays have the prescribed constant currents. At zero all root signs use only forward steps, as is checked directly from the table. At $j=-3$ we have
$$
 Q'_s=(L-s)h+e\#\{i\in R:L-i\ge s\}.
$$
At $s=L-i$ this leaves $P'_s\ge ih\ge ef+1$, $Q'_s\ge f^2$. Use one negative $A$, $ef$ positive $B$ and $f^2$ negative $B$ before filling the equal remaining amounts with opposite pairs. At $j=0$ we have
$$
 Q_s=(L-s)\ell-f\#\{i\in R:i\ge s\}\ge0.
$$
For two phases the inequality follows from $L-\max R\ge(e-2)/2$ and $3(e-2)\ge2f$. For one it is immediate. At $s=i$ use $f$ negative $B$ before filling the remainder with opposite pairs. All inactive phases require only such pairs.

The population for the two entries of $F$ together is
$$
 L^2(h+\ell)-2L\sum_{i\in R}(i-e),
$$
by summing the displayed formulas. The other roots contribute $L^2(g+k)$ and each child $2L$. This proves the parity tests and gives total population
$$
 L^2t-2L\sum_{i\in R}(i-e-1)=Lt^2.
$$

## A realizable leaf

Use coordinates in the two vectors $-fw^{-2},fw$ with $w=\exp(-i\delta)$, $2\cos\delta=e/f$. Take the pentagon
$$
 (0,0),\ (0,L),\ (e,e),\ ((L-1)f,e),\ (Lf,0).
$$
Use $L-1$ rectangles of width $f$ and height $e$ along the bottom, each split along its descending diagonal. Add the right half-cell with legs $f,e$ at the right and the upper half-cell with legs $e,f$ at the left. Here “half-cell” means a right triangle in these coordinate axes. Their actual Euclidean images have exactly the prescribed tile sides. The oblique basis reverses orientation. The directed exposed diagonals have signs $+A_{-2},+B_{-2}$. The rectangle diagonals run through the $L-1$ nonzero phases once each, since advancing by width $f$ changes phase by $-1$. The two exposed diagonals are at phase zero in the local coordinate starting at $(0,0)$.

The base, return and short side have lengths $f^2,ef,f$ in units of $b$. The opposite signs needed from the parent are respectively negative and positive $B_{-3}$, and negative $B_0$. The $B_{-2}$ diagonal has an available opposite $A_{-3}$, and the $A_{-2}$ diagonal is the one remaining transfer on the parent's horizontal axis. This verifies availability by numbers and directions only. The analogous forced arrays and obstruction for $d>1$ in double angle appear in [Paliy, DOUBLE_FIVE_CUT §2](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/DOUBLE_FIVE_CUT.md).

The displayed version already fails a local angle test. At $(e,e)$ the bottom rectangle fills a straight angle and the upper triangle contributes $\gamma=\pi-\delta$. The opposing $A_{-3}$ would have to begin its $b$ edge there with another $\gamma>\delta$. Indeed neither owner incident to that label has an axis parallel to this diagonal, so the two whole $b$ edges must match. Interchanging $e,f$ in the pentagon's vertices gives the [shorter perimeter](child.md) and removes this particular corner contradiction. The more general width obstruction treats both versions.

## Endpoints

Use units of $b$ and basis $(1,z)$ with $z=w^{-1}$. With the convention of [the theta paths](theta.md), the following vector inventories start at the three corners.

| Source | Steps with multiplicity |
|---|---|
| $X$ | $(eh-m)z,\ (ek-\ell)1,\ f\ell(-w^2)$ |
| $Y$ | $(eg-h-m)(-1),\ f(h+m)z^2,\ (e\ell-fm)(-w)$ |
| $O$ | $(fk+\ell)w,\ (fg+h+m)(-z)$ |

Using $w=e/f-z$ and $z^2=(e/f)z-1$, the common endpoint is
$$
 (ek+e\ell/f,\ e(h+\ell)-m).
$$
Both coordinates are positive. Their ratios to $te,tf$ respectively sum to $1-(g+(h+m)/f)/t<1$. This tests displacement, without any assertion about the existence of the intervening paths.

[The script](phase_obstruction.py) checks the numerical inventories, run capacities and endpoints by exact recurrence for $9\le f\le200$ and prints the two arrays at $f=10$ in [phase_output.txt](phase_output.txt). The case $t=19$ has 6,859 tiles in the projection. The case $t=18$ has 6,156. Neither total is decided by these arrays.

## Two obstructions to dropping hypotheses by the same counts

For $f=10$, $t=19$, move the child at $F$ to coordinate 11 and take $(h,g,\ell,k)=(9,2,2,6)$. This lowers the total by $2L=38$. We can spend these 38 tiles in two different ways. The last two records of [the output](phase_output.txt) refer to the following complete profiles. We retain the raw inventories, currents, prescribed total area, parity, signed polynomials, cut coefficients, and net vector displacements. The modified trees need not satisfy the hypotheses of [the terminal side argument](terminal.md).

* In the first profile use $Q'_0=1$ at $H$ instead of zero, adding one forward and one reverse departure at every phase, with no change of signed hand counts. This permits an oppositely signed pair in the same hand at identity. The counts alone say nothing about whether those two edges match geometrically. The vector test applies after formal cancellation of the pair.
* In the second profile replace $H$ by a parent of index $-1$ and a terminal child $T$ of index 0 at local coordinate 18 of $H$, keeping the identity signs. The parent has $(J,A,B)=(-5,-53,42)$, with $(A_{18},B_{18})=(9,-10)$ and identity values $(-62,52)$. The child has $(J,A,B)=(1,10,-9)$ entirely at its local attachment as signed counts. The child's polynomial is $10-9X+10X^2$. The new terms of the parent at exponents 0 and 1 cancel the first two coefficients on this cut. The remaining term is on its axis. The population of the parent is $5L^2+2L$ and that of the child $L^2$. In reversed coordinates the parent's active phase has $P'_1=90$ and $Q'_1=109$. Thus the owner supplying the terminal horizontal run can be nonterminal in these numeric data if the run is assigned to $X$.

To check the capacities in the second profile, a possible *isolated polygon* for the child is the trapezoid in axes $-f,fw^3$ with top edge from $(0,0)$ to $(eL,0)$. At depth $s$, in coordinates $(x,-s)$ for $0<s<ef$, its horizontal interval is
$$
 [(e/f)s,\ eL+(f/e)s].
$$
The sloping edges consist of $e$ steps on the left and $f$ on the right, with signed hands $-B_0,+A_0$. Cut off their triangular half-cells. The interval left at generic depth is
$$
 [e(1+\lfloor s/f\rfloor),\ eL+f\lfloor s/e\rfloor].
$$
Tile the part to the left of $eL$ by rows of rectangles of height $f$ and width $e$, and the right part by rows of height $e$ and width $f$. Split along the diagonals of physical length $b$. The diagonal phases in the left rows are $j-i$ for row $0\le i<e$ and column $i+1\le j<L$. Those in the right rows are $i-j$ for $0\le i<f$, $0\le j<i$. Hence none is zero and the total multiplicity at phase $r$, $0<r<L$, is $L-r$. The long and short bases require 100 negative and 90 positive $B_{-1}$ steps opposite them, and the nine $-B_0$ steps require nine positive $A_{-1}$ steps opposite them. These are exactly the available inventories. The remaining slants face an axis.

There is a further geometric test even for this second example. The particular trapezoid cannot be installed in this $H$ branch. In the coordinates $fz,-fw^2$ of [the terminal argument](terminal.md), its 100-step base alone spans 1,000 height units. The whole $H$ branch has available height $e\cdot62=558$ from the $O$ steps. The branch boundary calculation uses only transfers at identity and remains valid for the whole branch even with descendants. This excludes that placement of that polygon. It gives no classification of all positive-current children of population $L^2$.

The subsequent [height cost lemma](span.md) excludes this numeric profile for **every** shape of the isolated child. It uses the area and total projected variation, so the shape need not be a trapezoid.
