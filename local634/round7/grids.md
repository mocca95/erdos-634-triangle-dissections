# Ordinary grids forced by the exterior sides

Tony Montero Canete · 23 December 2026 · Partial result on [Erdős 634](https://erdosproblemaday.com/problem/634)

Take integers $e\ge2$, $f=e+1$, $b=e+f$. Consider either row of the table, with a positive scale $t$. Write $a=eD$, $c=fD$. The tile has sides $a,b,c$ opposite $\alpha,\beta,\gamma$. The target is isosceles, with base angles $\delta$. Assume a finite dissection into congruent copies of this tile. Individual triangles can be reflected and edges need not match in full.

| Family | $D$ | Equal sides | Base | $2\cos\delta$ | $\alpha$ | $\beta$ | $\gamma$ |
|---|---:|---|---|---|---|---|---|
| Theta | $f$ | $tfb$ | $teb$ | $e/f$ | $\pi-2\delta$ | $3\delta-\pi$ | $\pi-\delta$ |
| Double angle | $e$ | $teb$ | $tfb$ | $f/e$ | $\delta$ | $\pi-3\delta$ | $2\delta$ |

Fix any one exterior side. Let $m$ count its tile edges of length $c$. Let $H=ab\sin(\gamma)/c$ be the altitude of the tile to $c$. An ordinary grid of scale $k$ is a similar copy of the tile divided into $k^2$ triangles in the usual array by lines parallel to its sides. Below, its $kc$ side is parallel to the chosen exterior side, at perpendicular distance $jH$ for an integer $j\ge0$. The opposite vertex points farther into the interior.

**Theorem 1.** There is such a grid in the actual tiling with $k=D$. One can take $j=0$ or $j\le m-f-D$. In double angle there is a stronger alternative. Either one can take $k=f$ with $j=0$ or $j\le m-2f$, or there is a grid with $k=e$ and the stated bound for which the opposite bank along the $eb$ side consists of one $a$ and one $c$.

**Theorem 2.** There is also a grid, possibly different, with $j+k\le m$ and a side of length $kb$ or $ka$ facing a different partition by whole edges. The partitions have common ends and no common internal breakpoint. In the first case $k\ge D$, and at equality the opposing lengths are $a,c$ in either order. In the second case $k\ge f$, and at equality the opposite bank consists of $e$ edges of length $c$.

These statements apply to all three target sides. Choosing one grid per exterior side in either theorem gives three tile-disjoint grids, because the $c$ side of each small tile in an ordinary grid is parallel to the chosen exterior side. At $e=9$, $t=19$ they force at least three grids of 100 tiles in theta or three of 81 tiles in double angle. Neither statement requires the interior 361-piece configuration. They leave the existence of these tilings open.

## The two length tests

Call a length pure if the stated partition is unique as a multiset. The lengths $hb$ are pure for $1\le h<D$, since the number of edges of length $b$ is $h$ modulo $D$. At $h=D$ the only other option satisfies $ex+fy=b$, forcing $x=y=1$. The lengths $ha$ are pure for $1\le h<f$. Indeed the number of edges of length $b$ is $Dn$, so after removing all $a$ terms any positive remainder gives $eu=bn+fv$ with $1\le u\le h$. Reduction modulo $f$ gives $n\equiv u\pmod f$, impossible for $u<f$ since $b>e$. At $h=f$ the only other partition has $u=f$, $n=0$, $v=e$.

A bank means the partition on one side of a straight interval of tile edges. A straddling edge contains a specified vertex in its relative interior. If the opposite bank begins with a different length and the supplied edges are all equal, a breakpoint at the far end of any pure prefix is impossible. A common endpoint would give a partition of the prefix contradicting purity. In particular that end is straddled on this same line. We will continue beyond the pure lengths by stopping at the first actual common endpoint.

## Rows and angles

Use the notation from [the local word argument](../round3/topword.md) and [the double-angle version](../round4/double_stacks.md), which build on the run method of Bonfioli and Paliy. The proof here includes the required selection and descent.

In theta $\pi=3\alpha+2\beta$, $\gamma=2\alpha+\beta$. In double angle $\pi=3\alpha+\beta$, $\gamma=2\alpha$. The angle counts in $\alpha,\beta$ are unique since $2\cos\delta$ is rational and nonintegral, so $\delta/\pi$ is irrational. In either row two $\gamma$ cannot meet in a straight angle. In double angle two $\beta$ cannot meet there either.

Fix one side and call its line horizontal. The inward side is called above even when the horizontal reading direction is reversed. Every horizontal line of tile edges strictly above the exterior has a covering bank on each side, since no other exterior side is horizontal. The ends of a maximal such interval are common endpoints of the banks. To use a shorter interval it suffices to rule out straddles on the bank in question at its two ends.

Read the upper bank of a horizontal interval. Write
$$
 A_1=(a;\beta,\gamma),\quad B_1=(b;\alpha,\gamma),\quad C_1=(c;\alpha,\beta),
$$
with subscript 2 for the reversals. In a row of $C_1$ tiles let $p$ be the horizontal vector of length $c$ in the reading direction and $q$ the vector of length $b$ at angle $\alpha$ above it. Its perpendicular component is $H$ by the sine rule. A tile with vertices $S,S+p,S+q$ has angles $\alpha,\beta,\gamma$, respectively. Call it an up cell. Its slant goes from $S+p$ to $S+q$ with vector $q-p$ of length $a$. The ordinary down cell completes the parallelogram. A reflected match along the slant puts a second $\beta$ at $S+p$ and a second $\gamma$ at $S+q$.

## Choosing a run

The first transverse line will either be exterior, or carry $s$ earlier consecutive steps $q$ up to the start $S$, beginning opposite a whole edge of length $a$ or $c$. On this second type of line all $s$ previous steps have ended at straddlers. For a fresh internal start take $s=0$, with a whole opposite start at $S$ itself. An exterior start always has count zero.

Initially take the entire exterior side. Its available angles at the two ends are each $\alpha+\beta$ or $\alpha$. Later we shall apply the same selection to a horizontal upper bank with available angle $\alpha$ on the left and $\beta$ or $\alpha+2\beta$ on the right, with left and right taken in the current reading direction. The raised left $\alpha$ comes from the exterior or a straddling edge on the line of $q$. The right $\beta$ comes from a straddle on the incoming diagonal. When the right angle is $\alpha+2\beta$ (theta only) there are already two $\gamma$ angles at that endpoint. None of the available angles can contain a $\gamma$ by the angle counts.

Stop just before the first $A_2$ or $B_2$, or at the end if there is none. Start just after the last $A_1$ or $B_1$ before that stop, or at the beginning if there is none. The resulting block consists of $C$ letters and is nonempty. Otherwise a $\gamma$ would be required at one of the endpoints, or two successive $\gamma$ would meet. A bank consisting only of $A$ and $B$ is thereby excluded.

Select a maximal run within the block, reading it as $C_1$ in one of the two directions, as follows.

* If the block starts with $C_1$, choose its first run.
* Otherwise, if the block ends with $C_2$, choose the last run in reverse.
* Otherwise there is a $C_2,C_1$ junction inside the block. The two $\alpha$ leave $\alpha+2\beta$ in theta or $\alpha+\beta$ in double angle between them. At least one of the immediate neighbors in this gap must be $\beta$. Select the corresponding run, reading away from this junction.

In every case there is a transverse start of the required kind. Indeed a neighboring $\beta$ across the first transverse edge supplies $a$ or $c$. This applies beside an adjacent $\gamma$ at the block boundary, since the remaining angle is $\beta$. It also applies at an initial exterior angle $\alpha+\beta$, or at an available $\alpha+2\beta$ since only two $\beta$ remain after the starting $\alpha$. At an exterior angle $\alpha$ the transverse line is itself exterior. At the left $\alpha$ of a raised interval we use the inherited transverse line.

At the selected run's last $\beta$ point, an adjacent $\gamma$ or $\beta$ leaves $\alpha$ or $3\alpha$, respectively in theta. In double angle a neighboring $\gamma$ leaves $\alpha$, while a second $\beta$ is impossible. At an exterior end only $\alpha+\beta$ can contain the $\beta$, leaving $\alpha$. In all these cases a whole opposite start on the slant is required by the continuing bank or exterior, and it cannot match $a$. For the raised right end there are two further cases. At the available $\beta$ the slant continues the straddled diagonal. At the available $\alpha+2\beta$ a whole opposite start is required by the two $\gamma$ already present. If it matches $a$, it must start with $\beta$ since $\alpha+\beta$ remains, giving a reflected match. Thus in every case an ordinary match fails at the last slant.

There is a useful preference in a raised bank. If its word has no $B$ letters, it must start with $C_1$ by the initial $\alpha$. We can always select this first $C_1$ run. Indeed the next letter, if any, must start with $\beta$ or $\gamma$, so the last slant fails as above. If there is no next letter the raised right endpoint gives the same failure.

Shorten the selected run to the first failure of an ordinary match if necessary. At an internal junction this means either a different whole opposite length, or a reflected match. Indeed a match with $\gamma$ uses the entire gap from this $\beta$ to the next $\alpha$ and gives the ordinary down triangle. All earlier matches are now ordinary.

## The descent and its alignment

At a selected, shortened run of length $r$ carry the following data.

1. There are $d$ previous ordinary rows below it, aligned with it. More precisely, for $0\le i\le d$ the row starting at $S-iq$ has at least $r+i$ consecutive up cells and the intervening ordinary down cells. Here and below only these specific cells of the earlier rows are required.
2. The transverse start has $s\le d$ earlier steps as above.
3. At the last slant there is a reflected match, a different whole opposite length, or an inherited diagonal straddle. In this last case there are $n\le d$ earlier consecutive slants on the same bank leading to $Z_0$, starting opposite a whole length different from $a$. Each of these earlier steps has ended at a straddler on this diagonal. For a different whole opposite start at $Z_0$ itself take $n=0$.

Initially $d=s=n=0$. Write
$$
 E=S+q,\qquad Z_0=S+rp,\qquad Z_1=Z_0+(q-p).
$$
First test the next transverse step, ending at $E$, unless that line is exterior. If it ends at a common point, stop with $k=s+1$. The first up cell with the first $i+1$ up cells and $i$ intervening down cells in each preceding row $1\le i\le s$ gives precisely an ordinary scale-$k$ grid. Its vertices are $E,S-sq,S-sq+kp$. Its $kb$ side has the claimed different partition. All internal breakpoints were straddled by construction.

Next, unless the last match was reflected, test the next diagonal step, ending at $Z_1$. If it ends at a common point, stop with $k=n+1$. Take the last up cell and the last $i+1$ up cells with $i$ intervening down cells of the specified $r+i$ cells in row $i$, for $1\le i\le n$. They form an ordinary scale-$k$ grid with vertices $Z_1,Z_0-n(q-p),Z_0-n(q-p)-kp$. Its $ka$ side has the different partition, again without intermediate common points.

If neither test stops the process, $E$ is exterior or straddled transversely. At $Z_1$ there is either a second $\gamma$ or a diagonal straddle. Thus $r\ge2$. Otherwise $E=Z_1$, and the exterior or the transverse straddler allows neither a straddler on a different line nor two $\gamma$ in the available half-plane. In theta two $\gamma$ exceed $\pi$. In double angle a reflected match cannot arise.

The down cells now supply the raised interval $EZ_1$ of length $(r-1)c$. Neither endpoint allows a horizontal straddle, by the same angle and line conditions. The available upper angle at $E$ is $\alpha$. At $Z_1$ the old $\gamma$ and the down cell's $\alpha$ leave exactly $\beta$ beside a diagonal straddler or $\alpha+2\beta$ beside the second $\gamma$. The first identity uses $\alpha+\beta+\gamma=\pi$ and the second is only needed in theta.

Apply the selection to this cover, with no purity assumption on its partition. Write $r'$ for the new length after shortening.

* If the new run reads forward and starts at $E$ or ends at $Z_1$, use $d'=d+1$. The new $c$ edges agree with the subdivision into $r-1$ equal lengths $c$ from the down cells, since at least one endpoint is shared. In detail the new start is $E+up$ for an integer $0\le u\le r-1-r'$. The row below from $S+up$ has $r'+1$ cells, and each required earlier row has the corresponding additional cell. The transverse count is inherited with at most $s+1$ steps at $E$, and is zero for a fresh start. An inherited diagonal at $Z_1$ has $n+1$ earlier slants, since the last up cell of the previous row supplies the additional slant on the same side. Any new mismatch starts with zero earlier slants.
* Otherwise use $d'=0$. Both histories are fresh. A reverse run cannot end with $\beta$ at $E$, and if it starts at $Z_1$ it uses an $\alpha$ with a true $\beta$ neighbor. A forward run with both endpoints internal also has a fresh start and no inherited diagonal. Shortening at an earlier failed match only discards diagonal history.

At every step $r'\le r-1$, so a test must eventually stop the process. At the $h$th raised level we have $r\le m-h$, $d\le h$. The stopping grid has $k\le d+1$ and $j=h-k+1$, so $j+k=h+1\le m$. The length tests give the minimum scales and the partitions at equality. This proves Theorem 2.

## The distance bound

To prove Theorem 1, use the same process, looking at $d$ before the stopping tests at each level. If $d=f-1$ is reached, the first up cell with its $d$ supporting rows gives an ordinary grid of scale $f$. In double angle one may also take its scale-$e$ subgrid along the same bottom edge. If a stopping test succeeds earlier, then $k\le d+1<f$. The length tests force double angle and $k=D=e$, hence $s=d=e-1$ and the opposite partition is $a+c$. Thus in either case the grid is based at the level where $d$ was most recently zero.

A reset to $d'=0$ requires at least one $b$ edge, by the preference for the first run when the cover has no $B$ letters. The non-$c$ edges then have total length $wc=xa+yb$ with $y>0$. Reduction modulo $D$ gives $y=Dl$ with $l\ge1$, so $fw=ex+bl$ or $f(w-l)=e(x+l)$. The right side is positive and $\gcd(e,f)=1$, so $w\ge e+l\ge f$. At such a step $r'\le r-1-f$.

With no reset, $j=0$. Otherwise after the last reset, at level $j$, the width is at most $m-j-f$. It is at least the scale of the grid since the width drops by at least one per step. This proves all bounds in Theorem 1.
