# The area obstruction for positive minimal leaves

Use the theta notation of [the phase bound](current.md) and [the four-index argument](four.md), with $e=f-1\ge8$ and $L=b=e+f$. Here is an obstruction that uses a geometric inequality lost by the current projection.

**Theorem.** Suppose $t\le L$. Assume that the three root owners are $F,G,H$ with lower-index sets $\{-3,0\},\{-2\},\{-1\}$ respectively. Every other owner is an isolated immediate child of $F$ at a nonzero coordinate, with index $-2$, population $2L$ and totals $A=B=1$. Isolated means that these attachment coordinates are distinct. At the identity label assume that every tile with its $b$ edge there has sign $(-1)^j$ for hand $A$ and $-(-1)^j$ for hand $B$. Then no tiling exists.

The sign assumption is at the identity of the free product only. The hypotheses allow arbitrary placement of whole-edge blocks and arbitrary contact subdivisions. In particular **neither array in [the phase examples](phase_obstruction.md) can be realized**, even after changing any leaf to another admissible pentagon, if the indicated root and child data are retained.

## Root paths and slice coordinates

Let $m$ be the number of children. The case $m=0$ follows from [four.md](four.md), since all nonidentity $b$ edges would pair. Assume $m\ge1$. All nonidentity $b$ edges of the root owners pair exactly except at the indicated attachments in $F$. This follows from the coset tree. The child cosets do not contain the identity. At the identity the proof of [theta §2](theta.md) applies unchanged. The balance of lower arcs at this label holds separately at each index, including in $F$, by finite support. Thus the numbers of $\alpha$ and $\beta$ there agree. No $b$ edge based at the identity can straddle another vertex of that label on a straight block, by its scalar phase. We obtain the same three paths to an interior point $E$ as in [four.md](four.md), with the same directions, and exactly one of the first two paths ending horizontally.

Any $z$ run on $X$ without a collinear $-z$ run on $O$ has length divisible by $f$, and symmetrically for $-w$ runs on $Y$. Indeed $H$ owns direction $-1$. On each line of this direction its signed long-edge lengths are multiples of $f$. On its blocks the only other contributions are identity $b$ edges from the $X,O$ paths, since $H$ has no descendants, and the exterior contribution on $XO$ is also a multiple of $f$. Conversely each such $b$ edge must be on an $H$ block or exterior side, since identity signs exclude opposite $b$ pairing, and other owners incident to the identity have no such axis. Each successive $z$ run lies on a different parallel line by strict transverse motion of the intervening steps. This proves divisibility. The same proof uses $G$ at exponent 1. No run divisibility for $-w^2$ or $z^2$ is needed.

Use the coordinates $p=f,q=-fz^3$ from $X$ as in [four.md](four.md). Let $D$ be the height of $E$. Use units of $b$ only when naming steps. Write $V$ for the step $-w^2$ and $Z$ for $z^2$. The population $N$ of $F$ and its children fills precisely the slices between the $X$ and $Y$ paths at generic heights in $(0,D)$. Indeed there are no other nonhorizontal uncancelled edges. Outside interactions across nonhorizontal axes of $F$ would require exponents $-3$ or 3, unavailable to any outside $b$ edge or exterior side. The children interact only with $F$. Thus the remaining nonhorizontal sides are exactly the indicated identity slants. Their oriented crossings give the assertion.

## Each child forces a disjoint interval of heights

Use [the leaf classification](child_theta.md). A child is an array originating at its highest vertex $U$, with coordinate axes $-fz^2,fw$. Its two initial sides are on these axes, each with at least $f$ opposite $b$ steps. Each step of physical length $b$ down the first or second axis decreases our height by $e$ or $f$ respectively. The child coordinate units have length $f$, so their losses are $ef/L$ and $f^2/L$. In particular each child has vertical span at least $e^2 f$. Unless the long side is on the first axis with width $e$ per cell, the span is at least $ef^2$.

Let $F_0$ denote the tiles in $F$ of lower index 0. Only its slants can contribute nonhorizontal exposed sides, since the axis of exponent 3 is unavailable outside. The $V$ steps of $X$ and the $-w$ steps of $Y$ contribute with opposite signs. At a child the only other slants for $F_0$ are the parent $b$ edges against the child's axis parallel to $w$. They are oppositely directed to that child's boundary on the axis. The other child slants have exponents $-1,0$ and neither is a nonhorizontal exposed side of $F_0$.

If the $w$ axis is short, it runs downward from $U$ through height $f^2$. Its opposite parent edges are traversed upward, like the $-w$ steps on $Y$. If it is long, the parallel return goes in the opposite direction. Its height interval is contained in the long side's interval, since the opposite vertices of the array lie between the extreme heights of this side. To check the last point explicitly, write $a\in\{e,f\}$ for the long cell width and $c=L-a$ for the other. The long-axis endpoint has height loss $f^2a$. The return endpoints have losses $fc$ and $f(f(L-1)a+ec)/L$. The latter does not exceed $f^2a$ since $ec\le fa$. The return cancels all but $f^2$ units of height, as its length in steps is $f(a-1)$ instead of $fa$. Thus for each child its net crossing is one upwards on a set $B_i$ of heights of measure $f^2$ and zero otherwise.

At generic heights the oriented crossing number of $F_0$ is zero, giving
$$
 \mathbf1_{X\text{ uses }V}=\mathbf1_{Y\text{ uses }-w}+\sum_i\mathbf1_{B_i}.
$$
Hence the $B_i$ are disjoint up to endpoints. On them the paths use $V,Z$. Elsewhere they use either $z,Z$ or $V,-w$. Put $v_*=D/(ef)$. We have
$$
 v_*\ge e,\qquad m\ge2\ \Longrightarrow\ v_*\ge f.
$$
Indeed if all leaves have the short $w$ side, their top vertices are separated in height by at least $f^2$. With two of them the span is at least $e^2 f+f^2>ef^2$. All other cases follow from individual spans.

## The top width

Write $W$ for the width immediately below $E$. We show $W\ge e^2+f$. Consider first the case where every $U$ is below $E$. Above the highest $U$ only a synchronized pair of slants can occur. Near the top the interval is tiled by the corresponding single index and the width just after removing its half-cells is $W-e$, integral. Thus the terminal horizontal run is of length $fm'$ with $W=bm'$. If $m'\ge e$ we are done. Otherwise the proof of [four.md](four.md) gives at least $f$ consecutive steps on the side with rise $f$, at the top after ignoring the terminal horizontal run. More explicitly, in the $z,Z$ case the $z$ run is isolated on its line in the axes of $H$, either at the top or at depth $f^2m'$ not divisible by $e$. In the $V,-w$ case use the reflected argument in $G$. No leaf can begin within the first $ef$ units of depth since just below its top the required slants are $V,Z$, incompatible with that continuing run. The rectangle argument in the top band of [four.md](four.md) now gives the same contradiction to $m'<e$. The bound $be\ge e^2+f$ holds for $e\ge8$.

Otherwise exactly one child begins at the top because its residual crossing is positive just below $U$. The two initial sides of that child descend at least $ef$ in height, and its upward net crossing on the $w$ side persists throughout these first $ef$ units. Indeed in the long case the first return endpoint has depth $fc\ge ef$. Hence no further child can begin in this depth range, and the crossing identity requires the slants $V,Z$ there. Horizontal steps in the two paths are still allowed. The child splits the width into two intervals at the top. On the $X$ side the index 0 region has the usual two slants in the reflected coordinates, with a straight sequence of $-w$ steps on the child and possible horizontal shifts of $X$ only at multiples of $e$, since $V$ rises by $e$. On the $Y$ side the index $-3$ region has two parallel $Z$ slants. These assertions also follow by taking the individual crossing numbers on each slice.

Let the limiting widths on the two sides be $W_0,W_3$, so $W=W_0+W_3$. On the parallel side a $Z$ step in the original coordinates has vector $(-f,e)$. Its bounding half-cells place the cutoffs at the lower end on the left and the upper end on the right. Their removal leaves limiting width $W_3-f\ge0$. On the other side write the remaining width $W_0-e=eA+fB$ as a sum of rectangle widths. At all depths $fi$, $1\le i<e$, the width drops by $e$ and no rectangle of height $e$ can end. This is the semigroup argument of [four.md](four.md). The possible additional jumps occur at multiples of $e$, so all starts still have depths in the semigroup and none of these additional jumps occurs at $fi$ for $1\le i<e$. Hence at least $e-1$ rectangles of width $e$ must start at zero. Thus $W_0\ge e^2$ and the claimed bound follows.

## Area

Put $s=-J_{-3}^F+J_0^F$. Each child's boundary is $(f,1,1,f)$ at exponents $-2,-1,0,1$. Therefore by transmission the signed counts at its phase in $F$ are $(-1,-f)$ at index $-3$ and $(0,-f)$ at index 0. At identity the number of $z$ steps is $-A_{-3}^F-m$ and the number of $V$ steps is $A_0^F$. The absent extreme directions $-3,3$ give $fA_{-3}^F+eB_{-3}^F=0$, $eA_0^F+fB_0^F=0$. Hence $D=efs-fm$, giving $s=v_*+m/e$. The combined cost of $G,H$ is $L^2(t-s)$ by the terminal phase recurrence and identity signs. Thus
$$
 N=Lt^2-L^2(t-s)\le L^2(v_*+m/e).
$$
In the original coordinates, moving downwards, the horizontal displacements per unit depth on $X$ are $e/f$ for $z$ and $e/f-b^2/(ef^3)$ for $V$. On $Y$ they are $f/e$ for $Z$ and $f/e-b^2/(ef^3)$ for $-w$. These follow from $z+w=e/f$. Thus the widening rate is $b/(ef)$ plus an extra $b^2/(ef^3)$ on the $B_i$. All horizontal jumps widen. In the integral of the width the smallest extra contribution is obtained by placing all $mf^2$ units of extra widening at the bottom. Since the tile area in these coordinates is $ef/2$, we obtain
$$
 N\ge 2Wv_*+b v_*^2 + b^2 m^2/e^2.
$$
Consequently
$$
 2W\le L^2-Lv_*+\frac{L^2}{v_*}\frac me\left(1-\frac me\right).
$$
For $v_*\ge f$ the right side is at most $Le+L^2/(4f)=2e^2+2e+1/(4f)<2(e^2+f)$. Otherwise $m=1$, and $v_*+1/e$ is an integer, so $v_*\ge f-1/e$. The bound becomes at most
$$
 Le+L/e+L^2/(e(f-1/e))<Le+8<2(e^2+f)
$$
for $e\ge8$. Both cases contradict the top width bound.
