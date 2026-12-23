# A finite list for all translations of the long-bottom six-layer collar

Assume a [theta collar](../round3/margin.md) with six layers and its long base below is a union of whole tiles. In physical coordinates $x+zy$ its lower left and upper right vertices are $L=(d,h)$ and $U=(d+1501,h+1710)$. Write $D=3249-(d+1501)-0.9(h+1710)$. Thus $h,d,D$ are nonnegative, with
$$
 9h+10d+10D=2090=M.
$$
No integrality or orientation bound is assumed. The calculation below proves that all placements belong to a set of 4169 triples $(h,d,D)$ of which 4088 have $h$ nonintegral. It proves an exponent cutoff of 20 for the three particular kinds of walks below. The list is an upper bound and does not guarantee that any of its walks are geometrically possible.

## The three walks

Replace the collar by its ordinary filling. The [base bound](../round3/anchor.md) rules out $h=0$ since $79>71$. A tile abutting the bottom side from below has normalized altitude at least $90\cdot19/100$, so $h\ge17.1$. As in the [decreasing walk](../round4/projection.md), follow whole tile edges nonincreasingly to a specified exterior side. Horizontal steps in the frame of that side are allowed. Every true tile vertex admits such a walk, including after any prescribed finite prefix of whole steps which has not yet reached that side. The estimate applies to any such completed walk, not just a chosen continuation rule. Zero distance allows the empty walk.

Use $X=0$, $Y=3249$, $O=3610z$, $z=\exp(i\delta)$, $w=1/z$, $2\cos\delta=0.9$. In each local frame express a point as the origin plus the first basis vector times its tangential coordinate plus the second times its normalized distance to the chosen side. The second frame is reflected. The starting points can be chosen independently.

| Starting point | Side | Origin and basis | Distance | Initial tangential coordinate |
|---|---|---|---:|---:|
| $L$ or any breakpoint of either bank on the same maximal straight horizontal segment | $XY$ | $X,(1,z)$ | $h$ | $d$ modulo 1 |
| $L$ | $XO$ | $X,(z,1)$ | $d$ | $h$ |
| $U$ | $YO$ | $Y,(-w,-1)$ | $D$ | $h+1710$ |

In the first row both banks consist of whole edges with common outer endpoints, so all their breakpoints differ by integers along the line. In all three rows the last point has integral tangential coordinate by the exterior edge partition. Use
$$
 t_k=\sin(k\delta)/\sin\delta,\qquad t_0=0,\quad t_1=1,\quad t_{k+1}=0.9t_k-t_{k-1}.
$$
Inside each frame viewed as $(1,z)$, label the line of a step by $j$ when parallel to $w^j=t_{j+1}-zt_j$. These labels are integers by propagation along each walk from its final exterior side. For $k>0$ the two lines $j=-k,+k$ give normalized decrease $|t_k|$ per unit of length, and respective tangential changes per unit of length
$$
 s t_{k-1},\quad s t_{k+1},\qquad s=\operatorname{sign}(t_k).
$$
Indeed $t_{-k}=-t_k$ and the strict decrease fixes the directed sign. Parallel steps have integral tangential change. For strict-step tangential totals $V_h,V_d,V_D$ we therefore require
$$
 d+V_h,\qquad h+V_d,\qquad h+V_D\qquad\text{all integral}.                 \tag{1}
$$

## Proving the cutoff

By the [fan turn bound](../round4/monoids.md), consecutive exponents differ by $i$ with $|i|\le12$ and $|i|\ne11$, including the last turn to the exterior line of index zero. The recurrence verifies $|i|\le18|t_i|$ for each such turn. Since $|t_{j-k}|\le|t_j|+|t_k|$, summing from any step to the last turn gives $|j|\le36g/19$ on a walk of gap $g$. Here $g\le M/9$, so $|j|\le440$.

Write $m_{g,k}$ for the aggregate length at indices $-k,+k$ in walk $g$, with the three walk labels distinguished even when their gaps coincide. All lengths are in $S=\langle19,90,100\rangle$ with nonnegative integral coefficients. Hence
$$
 M=\sum_{k=1}^{440} n_k|t_k|,\qquad n_k=9m_{h,k}+10m_{d,k}+10m_{D,k}\in N=\langle171,190,810,900,1000\rangle .
$$
We extend the [experiment through 20](../round4/frontier.md) by proving that no such sum uses any index above 20. This part uses only the scalar equality. We adapt the [compressed transfer](../round4/monoids.md) to $N$.

Before index $k$, encode the higher sum as $W=10(pt_{k+1}-qt_k)$. Adding $n|t_k|$ changes the pair to
$$
 (p',p),\qquad p'=(sn+9p)/10-q .
$$
For $k\ge2$ an integral final sum requires $p'$ integral. In fact $10^{k-1}t_k$ is an integer prime to ten by induction, whereas lower indices have denominators dividing $10^{k-2}$. With $r=sp\bmod10$ taken in $[0,9]$, the eligible $n$ are exactly
$$
 171r+10m,\qquad m\in\langle19,81,90\rangle .
$$
Indeed only 171 has nonzero residue among the generators, ten copies add $171=9\cdot19$ to $m$, and $100=19+81$. The monoid for $m$ is a union of 19 progressions of step 19. To find the minimum in each class it suffices to try $81a+90b$ with $0\le a,b<19$.

For fixed $p$ and fixed $q$ modulo 19 retain only the state maximizing $sq$. Every transition of a discarded state can be reproduced with the same $p'$ by increasing $m$ by the difference in $sq$, a nonnegative multiple of 19. At index one the sign is positive, and increasing $q$ by 19 can be compensated by increasing the final $n_1$ by 190 in $9p-10q+n_1=M$. Store the maximum $sq$ plus $P+1$ to distinguish absence. The next table uses the next sign and second coordinate $p$.

Start with no states. At each $440\ge k>20$ allow an additional start at $(0,0)$ requiring $n>0$, implemented by replacing the minimum zero in the progression of multiples of 19 by 19 for that start alone. Thus every represented history has a positive term at some index above 20, and every such possible history can enter at its highest index. After that start all coefficients may vanish. Require
$$
 sp'\le\frac M{10|t_k|}+p\frac{t_{k-1}}{|t_k|},
$$
which expresses the upper bound $M$ on the new sum. For speed [positions.py](positions.py) supplies an outward approximation in units $2^{-28}$, rounding the first coefficient up and the second up for $p\ge0$, down otherwise. This can only enlarge the search and depends on $p$, not $q$. [mixedfilter.c](mixedfilter.c) takes the floor after combination. It checks $|p'|\le P=200000$ on every transition and checks bounds $10^6$ and $4000$ on the absolute scaled coefficients after dividing out $2^{28}$. Thus the scaled sum is bounded by $(10^6+200000\cdot4000)2^{28}<2^{63}-1$, and its floor after division fits signed 32-bit arithmetic. All other state, loop and index operations fit signed 32-bit arithmetic. All phases of the verifier require assertions enabled.

At index one the program checks the residual $M-9p+10q$ for membership in $N$ by ordinary additive closure up to $M$. No terminal state passes. Hence the three walks cannot use any strict index of absolute value above 20.

## Signed endpoint transfer

Use $K=20$, $Q=10^{21}$ and exact integers $T_k=Qt_k$ through $k=K+1$. The upper coefficient bound is $\lfloor MQ/\min_{1\le k\le K}|T_k|\rfloor=23059$. The function `good` uses the scalar transfer with exact upper bounds and no compression, retaining every choice allowing a completion. The function `vectors` lists the resulting coefficient vectors. For each coefficient, `splits` enumerates the three nonnegative lengths in $S$ summing with weights $9,10,10$ to it. Individual lengths are at most the coefficient bound divided by nine. The generator routine in [projection.py](../round4/projection.py) uses the same minimal-residue calculation modulo 19 with $90,100$ in place of $81,90$. For each of the three lengths $m$, enumerate all pairs $(\ell,r)\in S^2$ summing to $m$. Their scaled tangential contribution is $s(\ell T_{k-1}+r T_{k+1})$ and their scaled radial contribution is $m|T_k|$.

In addition to $(k,p,q)$ keep the three partial sums in (1), scaled by $Q$, modulo $Q$. Include the corresponding radial contributions in those sums. After processing $k$ each partial sum must be divisible by $Q/10^{k-1}$, since lower indices have tangential and radial denominators dividing $10^{k-1}$. The functions `choices` and `local` use this test. At index one it is precisely (1). The function `valid` keeps the full residues modulo $Q$ for subsequent steps, and stores all arcs with a possible completion. Finally `full` accumulates all three gaps exactly and checks $h\ge17.1$. It yields a triple scaled by $Q$ and the length pairs in walk order $h,d,D$ at each index, from $K$ down through one. No restrictions on the ordering of steps along a walk have been used.

Run `python3 -B positions.py` with C99 available as `cc`. The output is

```
cutoff 21 to 440, max |p| 58905, terminal 8, feasible 0
weighted vectors 95618 at maximum 18600
signed vectors 269432 positions 4169
fractional positions 4088
```
