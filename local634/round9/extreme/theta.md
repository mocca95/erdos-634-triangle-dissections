# The theta case with all owners incident to the root

**Theorem (computer-assisted).** Consider the theta candidate for 6859, with tile sides 90, 19, 100, target equal sides 3610 and base 3249. A dissection requires at least one [owner](../../current.md) not incident to the root. There is no bound assumed on the number of directions or on the number of returns along a path.

This uses the geometric and counting principles in the [double-angle proof](README.md), hereafter DA. The left slants at the extreme index can now share their lines with the third path. A congruence for the two path tails will exclude the remaining compensations.

## 1. Signs and paths

Suppose all owners are incident to the root. Use [the component argument, §§2,5,6](../../round8/theta/README.md) exactly as in DA §1. Now $2\cos\delta=9/10$, $d_i=(-\exp(-i\delta))^i$. In units of 19 the identity short edges directed from $\alpha$ to $\gamma$ are
$$
 A_j=-d_{j+2},\qquad B_j=d_{j+1}.
$$
Their classes are $j+2,j$ modulo 3. The global counts are
$$
 \#A_j=9J_j+\rho_j,\qquad \#B_j=10J_j-\rho_j,\qquad
 \rho_j=19\mathbf1_{j\ge-1}-\sum_{k<j}J_k.
$$
The occupied lower indices are consecutive and have positive integer $J_j$ with sum 19. Index $j$ has $361J_j$ tiles. Every interior whole-edge block has a multiple of 10 identity steps. The [three-index](../../theta.md) and [central](../../four.md) and [other four-index](../../four_more.md) results exclude four or fewer lower indices. Reflecting if necessary we may take the minimum $s\le-4$, since reflection sends $j$ to $-3-j$.

Subtract $s$ from all indices, rotating by $d_{-s}$, and write $L,R,T$ for paths of relative classes $2,0,1$. List directions with $k\ge0$ and all relative hand indices at most 18:
$$
 L:\ A_{3k},B_{2+3k},\qquad
 R:\ B_{3k},A_{1+3k},\qquad
 T:\ B_{1+3k},A_{2+3k}.
$$
Call $p=d_3$ horizontal to the right, with positive height measured counterclockwise from it. Write $a_0=A_0=-d_2$ and $X(v)=-[a_0,v]$, using determinants divided by $\sin\delta$. Thus $X$ increases to the right along a horizontal. The direction tests in [theta_check.py](theta_check.py) give the following properties.

* On $L$, $X$ strictly increases except at $A_0$ steps, where it is constant.
* On $R$, $X$ strictly decreases. Height strictly increases except on horizontal $A_1$ steps.
* On $T$, height strictly decreases. The step $A_2$ increases $X$.

Thus there are no cycles. The identity graph consists of three simple paths from the exterior corners to their common sink, disjoint until then, as in DA §1. The last three hands agree.

For any cut region as in DA §3 confined to a single residue class, a relative index with $361H$ tiles has local counts
$$
 \#A=9H+\rho,\qquad \#B=10H-\rho
$$
and signed long lengths $10\rho,10(H-\rho)$ in 19-units at its lower and upper axes. These facts require all nonidentity short pairs to remain together and each straight boundary piece to have identity ends. We also use the line observation of DA §3, with all signed long lengths on each line divisible by 10 in physical units.

## 2. Bands and early shifts

Let $E$ be the union of tiles of relative index 0. Its long axes are $p,d_0$, the latter having no exposure. Its other exposed sides are its identity slants $A_0,B_0$ on $L,R$, with counts $9J_s,10J_s$ respectively. In staircase coordinates with basis $10p,10d_0$ in **physical** units their coordinates are $(-9,10),(-10,9)$ respectively.

The slicing argument of DA §2 applies. At generic heights where $E$ is present it fills one interval, bounded by an $A_0$ slant on the left and a $B_0$ slant on the right. Every maximal band has height divisible by 90. The left slants are ordered by height, since a subsequent recrossing of any generic level of a left slant would lie strictly inside the interval of $E$, by the $X$ signs. The height order on the right follows from monotonicity. Width grows downward at rate $19/90$ with nonnegative jumps within each band. Between bands it strictly increases in the downward sense by the two $X$ monotonicities. At the top of each band the width is a positive multiple of 19 in staircase coordinates. This follows by the whole horizontal bank between identity ends as in DA §2, with positivity also immediate from the half-cell correction below.

Write $90h$ for the height of the **uppermost** band and $19m$ for its limiting top width. Its average width is no larger than the overall average, which is $361/2$ since total height is $90J_s$, tile area 45 and the population $361J_s$. Thus
$$
 m+h/2\le19/2,\qquad m\le9.                                      \tag{1}
$$

If $m<9$, the last $A_0$ run has length at most $m$. Otherwise, in the first $10m$ units of depth there are no left shifts up to and including that depth. Indeed the uninterrupted slants rise by 10 each. The half-cell formula of DA §2, with no change in staircase coordinates, now gives the same contradiction as there. To spell it out, the rectangle width at generic depth $x$ is
$$
 19m+10\lfloor x/9\rfloor-9(1+\lfloor x/10\rfloor)+S(x)
$$
where $S$ records right-wall shifts, possible only at multiples of 9. There are $m-1$ rectangles of width 9 and $m$ of width 10 at the top. All starts are at depths in $9\mathbb N_0+10\mathbb N_0$ by induction over events. Hence at $10i$, $1\le i\le m$, no rectangle of height 9 can end, and the drop of width 9 forces the number of new height-10 rectangles to fall by at least one from the preceding depth $10(i-1)$. This is impossible.

## 3. The top must close horizontally

Let $l,r$ be the uppermost left and right endpoints. Thus $r=l+10m p$ in units of 19. Consider the region bounded by this segment and the remaining portions of $L,R$ to the sink. As in DA §3, $R$ stays at or above the top. So does $L$ since its $X$ stays between $X(l)$ and that of the sink, at most $X(r)$, and it cannot enter $E$. Even in the case of equality at $r$, a point strictly before the sink with $X=X(r)$ could only be followed by $A_0$ steps. There are no further $A_0$ slants above the uppermost band or out of height order. Beyond $l$ the path $L$ thus strictly increases in $X$. Its continuation followed by the reverse of the remaining $R$ is a graph over $[X(l),X(r)]$. Each open interval of positive height above the top gives one lobe with a nondegenerate base. Interior contacts with the top segment are at identity vertices or along horizontal path edges. Transverse crossings of edge interiors are impossible. The separation argument of DA §3 applies with these signs. The resulting region $F$ is a union of whole tiles in relative class 0, with no identity edges inside. On $L$ its exposed short edges are A steps and on $R$ they are B steps. The remaining path steps face negative long edges. The bottom has length a multiple of 10 after cancellation of any horizontal steps along it.

In any nonempty such region the first possible index is 3. As in DA §4 write $H_j,\rho_j'$ for local counts at relative index $3j$, $j=1,2,\ldots$. Put $r_0$ equal to the bottom length divided by 10 and $r_j=\rho'_j-H_j$. Nonpositive exposure away from the bottom gives
$$
 1\le H_j\le\rho'_j\le r_{j-1}
$$
on the occupied initial segment, by working backwards. In particular if $R$ has no remaining steps the region is empty, since otherwise the first index would need $10H_1-\rho_1'\ge1$ B steps since $r_0\le9$. If $R$ does continue, the [transition table](../../round8/short.md) forces its first step after $B_0$ to be $A_1$ since $B_{-3}$ and $A_{-2}$ are unavailable. Hence $r_0\le8$.

Apply the angular sorting test of DA §4 to a nonempty region with $r_0\le8$, padding to 80 units with an opposite pair and setting $r_0=8$ in the padded list. Rotate the first axis to $d_0$. Use $80d_0$ and, at step $j$ with $i=3(j-1)$,
$$
 10(\rho'_j-r_{j-1})d_i,\qquad
 (10H_j-\rho'_j)d_{i+1},\qquad(9H_j+\rho'_j)d_{i+2}
$$
and finish with $-10r_jd_{3j}$ at the last upper axis. The doubled area divided by $\sin\delta$ must be $1710\sum H_j$. The enumeration `caps()` in [theta_check.py](theta_check.py) tests $36,210,462,495,286,91$ lists at lengths 1 through 6. Every sorted maximum is too small.

Therefore $F$ is empty, the paths close horizontally, and their last hands agree. The two alternatives are
$$
 \begin{array}{c|c|c|c}
 &\text{sink}&L\text{ after }l&R\text{ after }r\\\hline
 \mathrm{I}&l&\text{empty}&10m\ A_1\\
 \mathrm{II}&r&10m\ B_2&\text{empty}.
 \end{array}                                                     \tag{4}
$$
In particular $T$ stays strictly above the top until the sink.

## 4. A long gap forced beside a short run

The final $A_0$ run has length less than 10. For $m<9$ this was proved in §2. For $m=9$, (1) gives $h=1$ and the top band has no shifts since its average width already equals $361/2$. The run then has length 9.

The line of this run is interior since $s+2<-1$. No other $A_0$ run lies there by strict increase of $X$ between runs. Hence it must share a whole-edge block with a $B_1$ run. Otherwise the total on all blocks containing these $A_0$ steps would be divisible by 10. Take the nearest such $B_1$ run above $l$, ending at $t=l+g a_0$. Indeed all $B_1$ steps are above the top until the sink, and if a $B_1$ step ended at $l$ the sink would be $l$ with incompatible last hands. Thus $g>0$. The entire gap from $l$ to $t$ is an interface with long edges on both banks in its interior. A nonidentity short pair would itself form a separate block.

We make explicit the geometry of these gaps. After ending a $B_1$ run the path $T$ must take $A_2$ by the transition table, provided it continues, so it leaves the line toward greater $X$. It cannot afterwards cross the open gap, by the straight-interval separation fact in DA §3. Since its height strictly decreases to the top level, it stays on the greater-$X$ side until the sink, possibly touching the gap without crossing. A positive-length overlap would be another identity edge on the gap and is impossible.

Consider the region between the gap, the remaining $T$ path and the horizontal part of $L$ in (4), if any. Traverse from $t$ to $l$ in the positive $d_2$ direction, along $L$ and then backwards along $T$. This bounds positively oriented lobes, since the right side is a graph in height and $X$ there is no smaller than on the gap. It has positive area by the first $A_2$ step. It consists of tiles of relative class 2. There are no other identity steps inside. The path $R$ stays below or on the top, earlier parts of $L$ have $X\le X(l)$, and $T$ approaches $t$ from above. The long bank on the gap then gives the class, and all boundary turns have identity labels. On $L$ the region supplies the B steps, on $T$ the A steps. All other path contributions are negative on its long axes. DA §3 therefore gives the local counts.

Only index 2 can occur, as the following count shows. If the local indices are $2,5,8,\ldots$, each after the first has $\rho_j=10H_j$ as there are no corresponding B steps on $L$. At index 2 we have $\rho_2=10H_2-b_*$ with $b_*=0$ or $10m$ from (4). Extend the local data by zeros at missing indices. Backward comparison of axial lengths gives
$$
 g\ge10\rho_2,\qquad \rho_2\ge H_2+\rho_5,\qquad
 \rho_j\ge H_j+\rho_{j+3}\quad(j\ge5).
$$
If $H_2=0$ then $\rho_2=0$ and all subsequent terms vanish, contradicting positive area. Thus $H_2>0$, and $\rho_2$ is a positive multiple of 10. Since the entire triangle has diameter 190 in these units, $\rho_2=10$. This precludes $\rho_5\ge10$ and any higher index. Consequently
$$
 g\ge100,\qquad H_2=1+b_*/10.                                  \tag{5}
$$

## 5. The two lowest coefficients

Set $n=b_*/10$, so $0\le n\le9$. In the part of $T$ strictly after $t$, (5) and the two axial lengths give exactly
$$
 19+9n\text{ steps }A_2,\qquad u=g-100\text{ steps }B_1,\qquad
 10(9-n)\text{ steps }B_4.
$$
No other direction occurs there. In fact only $A_2$ supplies short edges of this region on $T$, and the negative long contributions must use axes 2 and 5.

We first record that $J_s<10$. Otherwise
$9J_{s+2}-J_s-J_{s+1}\ge19+9n$ implies $J_{s+2}\ge n+4$. The positive entries at relative indices 1 and 3 then give $J_{s+4}\le3-n$. Yet
$$
 90-10n\le\#B_{s+4}\le 9J_{s+4}+19\le46-9n,
$$
which is impossible.

Every $B_1$ run after $t$ has length divisible by 10. Indeed two distinct such runs cannot be on the same line. For the displacement between them, the transverse components relative to $d_2$ are $9/10$ for $A_2$ and $-19/100$ for $B_4$, in normalized units. A return would require at least 19 intervening $A_2$ and 90 intervening $B_4$. This is impossible for $n>0$, and also at $n=0$ since the first step after $t$ is already an $A_2$. None of these runs can overlap the gap or lie on its line, by the strict height decrease and the choice of the gap. On any such line the only boundary contribution of the region is the negative of that run. Summing its signed whole long edges on that line proves the divisibility by 10 as in DA §3.

Each $A_2$ run after $t$ is isolated among the $A_2$ runs of the **entire** path, because $[d_4,v]>0$ for every other direction $v$ on $T$, checked in `paths()`. The line lies strictly between the two supporting lines parallel to it, since the path has already taken a $B_1$ step and ends in the interior.

Suppose that one of these runs shares a whole-edge block with a $B_3$ step on $R$. Take an endpoint from each step on this block and follow the two tails to the sink. Their initial separation along $d_4$ is integral in 19-units by the scalar phase rule along the block. The difference of the two tail sums, minus that separation, is zero. Write $z=-\exp(-i\delta)$, so $d_i=z^i$. Dividing this vector relation by $z$ gives an integer polynomial vanishing at $z$. Its constant coefficient up to sign is the number of remaining $B_0$ steps on $R$. Its linear coefficient up to sign is the remaining $B_1$ count on $T$, a multiple of 10. The separation affects only degree three.

By Gauss's lemma the polynomial is an integer multiple in $\mathbb Z[X]$ of $10+9X+10X^2$, which is primitive and irreducible. If the multiplier starts with $a+bX$, the two coefficients are $10a,9a+10b$. Hence $10\mid a$ and the remaining $B_0$ count is divisible by 100. But it is positive by (4), since the last $B_0$ run follows every $B_3$, and at most $10J_s<100$. This contradiction excludes a shared block.

Thus the $A_2$ runs after $t$ have lengths divisible by 10, by the interior block condition and the fact that only $A_2,B_3$ can supply identity short steps of that exponent. Consequently $10\mid 19+9n$, forcing $n=9$.

## 6. The maximum width

We have case II with $m=9$, $h=1$ and no shifts in the top band. Its average is the global average, so by strict width comparison there is no other band. Thus $J_s=1$.

After rotating $d_2$ to $d_0$, the grouped increments of the region in §4 are
$$
 (100+u)d_0,\qquad90d_1,\qquad100d_2,\qquad-ud_0.
$$
The angularly sorted maximum of doubled normalized area is $9000+180u$ by determinants. The required value is $1710\cdot10$, so $u\ge45$. Including the run ending at $t$ gives $10J_{s+1}+1=\#B_{s+1}\ge46$, hence $J_{s+1}\ge5$. Also $9J_{s+2}-1-J_{s+1}=\#A_{s+2}\ge100$, so $J_{s+2}\ge12$. Together with $J_s=1$ this leaves at most one unit for the at least two remaining indices, a contradiction.

Run `python3 -B local634/round9/extreme/theta_check.py` from the repository root. It imports the rational vector and sorted-area routines from [check.py](check.py).
