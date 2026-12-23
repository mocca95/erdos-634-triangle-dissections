# The other two placements at four lower indices

This uses the theta conventions, $e=f-1$, $f\ge3$, $t=b=L=e+f$, phase-zero signs, and opposite pairing away from zero as in [the central proof](four.md). All four lower indices occur. The phase-zero paths in units of $b$ follow §§1–2 of [the theta proof](theta.md). Write $H_j$ for the tiles at index $j$. Within each row of each path table all steps lie in an open semicircle, hence there is no cycle. The paths from $X,Y,O$ go to the common point $E$, ending either all in column $A$ or all in column $B$.

If there are four occupied lower indices under these sign conditions, they are consecutive. Indeed let $m$ and $M$ be the smallest and largest. At $m<-1$ the absence of exterior and $b$ edges at $m$ forces both hands and thus $m+1,m+2$ as non-$b$ directions by the signed argument at the end of [the current argument](current.md). They must be lower indices. Likewise $M>-2$ forces $M-1,M-2$. If both apply the conclusion follows at once. If $m=-1$ the upper argument applies, and the exterior exponents also require $0,1$ as lower indices, giving the conclusion. The case $M=-2$ follows by reflection. Thus up to reflection only the central placement and the two below need consideration.

## Common width rule

The same argument as in the central placement works in a band ending at $E$ and of height at least $ef$, with the following inputs. The two paths, read toward $E$, move horizontally inward in steps of $b/f$, or along their respective slants $(-e,f)$ and $(-f,e)$ in coordinates where one coordinate unit has physical length $f$. One path ends horizontally at $E$, the other with a slant. At generic levels the band is one interval between the two paths. The index in the band has no exposed boundary except horizontal pieces and the unpaired half-cell slants. Write $W$ for the limiting width at $E$. The top horizontal run has $r$ steps, so $W=br/f$. By the top integral strip, $r=fm$ with $m$ a positive integer.

Call the path with slant height $f$ the first path. It suffices to check that, if $m<e$, the final run of its slants has length at least $f$, ignoring the final horizontal segment if present. Indeed then neither path has horizontal shifts at depths $fi$, $1\le i\le m$, and the descending rectangle argument of §4 of [the theta proof](theta.md) applies in the band. It proves $W\ge eb$. That argument uses only the first $mf<ef$ units of depth. Every band below widens in this depth coordinate at rate $b/(ef)$ plus the nonnegative horizontal shifts, since the base coordinates of successive bands have the same unit length.

In each check below the first path's slant is incident on the other side to a **unique axis**, meaning that no other lower index has this non-$b$ direction. The total signed length along any fixed line of such an axis, divided by $f$, is integral, by summing the axis-parallel sides of its tiles. The exterior term, if any in that direction, is integral in these units whenever it is needed below. Therefore a slant run on its own line, away from such exterior lines, has a length in steps divisible by $f$. Even if two paths can have runs on parallel lines, it suffices to exclude a run of the other path on the same line. We do so using a transverse coordinate. Along both relevant paths the coordinate changes strictly monotonically with the same sense at each step outside the direction tested. If the first path ends with the run under test then the other path does not, so the line at $E$ has only one run. If it ends horizontally, the final run under test is at transverse distance $fr=f^2m$ from $E$. The other path changes that coordinate in steps of $e$, and $e\nmid f^2m$ when $0<m<e$. This again proves isolation.

## Placement $[-2,1]$

| Source | $A$ | $B$ |
|---|---|---|
| $X$ | $-w^2$ | $1$ |
| $Y$ | $-1,w^3$ | $-w$ |
| $O$ | $w$ | $-z,w^2$ |

Pair $Y$ with $O$ along their common side. For $H_{-2}$ use $p=-fw,q=fz^2$ from $Y$. The first path is $Y$, with slant $-1$, and the other is $O$, with slant $-z$. For $H_1$ use $p'=fw,q'=-fw^4$ from $O$. Here $O$ is first with slant $w^2$, and the other is $Y$ with slant $w^3$. In each system the listed slant vectors, multiplied by $b$, have coordinates $(-e,f)$ and $(-f,e)$ respectively. The two height coordinates coincide. The remaining steps of $Y,O$ are horizontal inward movements.

As in the central proof the indices are synchronized in bands. The nonshared axes of the two indices, of exponents $-2,4$, have no exposure. Hence their oriented crossing numbers force the two slants in each of the displayed pairs to occur over precisely the same heights. When a pair is active that index fills one interval, and outside its bands it has no positive area. Each band has height divisible by $ef$.

For a top band of index $-2$, test the $-1$ steps of $Y$ on the horizontal axis of $H_0$. In the coordinates $(-f,fw^3)$ the changes of the second coordinate are $f,b/f$ for $-w,w^3$ respectively, and $e$ for $-w^2$ on the $X$ path. At a terminal $Y$ step $-1$, $X$ ends with $-w^2$. The exterior horizontal term on $XY$ need not be integral since $teb/f$ need not be an integer. The run under test is not on $XY$: it either ends at $E$, or lies at the start of the final horizontal segment in the band coordinates, after an earlier $H_1$ band whose $w^3$ steps raised the physical height from $XY$.

For a top band of index $1$, test the $w^2$ steps of $O$ on the corresponding axis of $H_{-1}$. In the coordinates $(-fw^2,fz)$ the second-coordinate changes are $-f,-b/f$ for $w,-z$ respectively, and $-e$ for $1$ on the $X$ path. At a terminal $O$ step $w^2$, $X$ ends with $1$. Thus the common width rule applies in both cases.

Write $efs$ for the total band height. Both indices occur, so $s\ge2$. The number of their phase-zero $b$ edges is $Ls$, hence the equality population is $L^2s$. The area lower bound by integrating $eb+(b/ef)x$ from $0$ to $efs$ forces $s\le1$, a contradiction.

## Placement $[-1,2]$

| Source | $A$ | $B$ |
|---|---|---|
| $X$ | $-w^2$ | $1,-w^3$ |
| $Y$ | $w^3$ | $-w$ |
| $O$ | $w,-w^4$ | $w^2$ |

This time the shared axis is not an exterior side. Use $p=-fw^2,q=fz$ for $H_{-1}$, with origin $X$, and let $y$ denote the **negative** of the second coordinate. Thus $X$ has height zero and $O$ height $-bt$. For $H_2$ use $p'=-fw^2,q'=fw^5$, with height the ordinary second coordinate, giving exactly the same $y$. For $H_{-1}$, to apply the common width rule use the basis $-p,-q$ instead. In that basis the first path is $O$ with slant $w$, and the other is $X$ with slant $1$. For $H_2$ the first path is $X$ with slant $-w^3$ and the other is $O$ with slant $-w^4$. Again the pairs have coordinate changes $(-e,f),(-f,e)$ after multiplication by $b$.

Along both paths all other steps are horizontal, in the physical sense parallel to $p$. As $y$ increases, $X$ moves in the direction $+p$ and $O$ toward $-p$ on such steps. In the $H_{-1}$ coordinates $O$ is therefore on the left and $X$ on the right, whereas in the $H_2$ coordinates $X$ is on the left and $O$ on the right. To see the order without assuming noncrossing of the infinite lines, note that the directed graph has disjoint paths until they reach $E$. Each crosses each generic common level only once. At the first common level $X$ starts at the left endpoint in the $p$ orientation, since the ray $+p$ points inside the target from $X$.

The $H_2$ axis of exponent $5$ has no exposure, so the $H_2$ slants must be synchronized, and its bands lie above $y=0$. The $H_{-1}$ axis of exponent $-1$ is exposed only on $XO$, which has $y\le0$. Thus in the common region $y>0$ the two other slants are synchronized as well. At each generic level in this region exactly one index fills one interval between the $X,O$ paths. The index $2$ occurs and all its bands have height divisible by $ef$. The first $H_{-1}$ band at zero could have an incomplete period, but any final band of $H_{-1}$ must follow a whole $H_2$ band and has height divisible by $ef$.

For a top band of index $-1$, test the $w$ steps on the axis of $H_1$. In coordinates $(fw,-fw^4)$ the $O$ steps $w^2,-w^4$ change the second coordinate by $f,b/f$, and the $Y$ step $w^3$ changes it by $e$. When $O$ ends with $w$, $Y$ ends with $w^3$. On the exterior line $YO$ the normalized term is $tb$, integral.

For a top band of index $2$, test the $-w^3$ steps on the axis of $H_0$. In the coordinates $(-f,fw^3)$ the changes of the **first** coordinate on $X$ are $-f,-b/f$ for $-w^2,1$ respectively, and on $Y$ the change for $-w$ is $-e$. At a terminal $X$ step $-w^3$, $Y$ ends with $-w$.

The common width rule gives $W\ge eb$. Let $efl$ be the combined height of the $H_2$ bands. All the tiles of that index are in these bands. Their $Ll$ phase-zero sides give $n_2=L^2l$. Integrating the lower bound $eb+(b/ef)x$ **over these bands alone** gives
$$
 L^2l\ge bl(2e+l).
$$
Indeed the smallest possible integral over that much height is obtained by taking the topmost $efl$ units. Thus $l=1$ and equality is necessary. It follows that $H_2$ forms a single band ending at $E$, of height $ef$, with no horizontal shifts in its interior.

The $X$ path has exactly $e$ steps $-w^3$, consecutive except possibly for intervening horizontal steps, which were just excluded. It cannot end with this run, since the terminal run on that axis would have length divisible by $f$. Therefore it ends with $-w^2$. The $O$ path ends with its $f$ consecutive steps $-w^4$, and $Y$ ends with $w^3$. The terminal $Y$ run has length divisible by $f$ by the same isolated-line argument on the $H_0$ axis, since the $X$ path ends with $-w^2$.

Now use $H_1$ with origin $O$ and axes $fw,-fw^4$. Its $O$ path ascends in steps of height $f$ on $w^2$ and $b/f$ on $-w^4$, and $w$ steps are horizontal. Its $Y$ path ascends in steps of height $e$ on $w^3$, and $-w$ is horizontal. The $O$ and $Y$ chains are its only exposures besides the horizontal exterior. At the very top the $O$ path supplies the vertical wall of height $b$, and the $Y$ path ends with a slant run of height at least $ef>b$. The $O$ step before the wall might be horizontal. If so, its reversal **increases** the width at depth $b$, which must be addressed in the short-strip test.

**The shift at depth $b$.** Put $h=-J_1\ge1$. The upper extreme at $j=2$ has $f$ steps $-w^4$, so $A_2=f$, $B_2=-e$. In the boundary polynomial the axis $4$ receives only the upper terms of $H_1$ and the $f$ steps of $A_2$. Thus $(e A_1+f B_1)/b=-1$. Together with $A_1-B_1=-bh$ this gives
$$
 A_1=-fh-1,\qquad B_1=eh-1.
$$
Hence $H_1$ has total height $D=e(fh+1)$ and there is at least one $O$ slant $w^2$.

At depth $b$ let the $O$ horizontal run have length $fm$ in steps, with zero permitted initially. Integrality follows since $Y$ has no simultaneous horizontal shift ($e\nmid b$). The last run of $w^2$ before this horizontal run has length divisible by $f$ if $0<m<e$. Indeed test it on the common axis of $H_{-1}$ and $H_2$. It occurs at transverse distance $f^2m$ below the start of the $H_2$ band, and no $X$ horizontal step lies at that level. All $X$ vertical changes below the band are multiples of $e$. Each of these statements concerns the mixed coordinates with shared axis parallel to $w^2$. No other phase-zero $b$ edge lies on the tested line, and both indices on the common axis contribute integral signed lengths on it. Hence when $0<m<e$ there is no further $O$ shift at depths $b+fi$ for $1\le i<e$ within the region.

After removing the half-cells in $H_1$, its width for $0<u<b$ is $f\lfloor u/e\rfloor$ at generic depths. In particular at $u=e$ exactly one rectangle must start, of width $f$ and height $e$. None starts at $f$, since $e<f<2e$. Therefore no rectangle ends at $b=e+f$. The width jump at $b$ is $bm-e$, so $m>0$.

Suppose $m<e-1$. The width $bm-e$ of new rectangles at $b$ permits exactly $m-1$ of height $f$ and $m$ of height $e$. At each depth $b+fi$ with $1\le i\le m$, the width drops by $e$. There is no $O$ shift there by the preceding paragraph. The $Y$ wall still consists of slants since $b+f(e-2)=ef-1$, and $e\nmid b+fi$ because $1\le i+1\le e-1$. No height-$e$ rectangle ends at $b+fi$, since it would have to start at $f(i+1)<ef$. Indeed up to this point all width jumps are at positive multiples of $e$ or at $b+fj$, each in $e+e\mathbb N_0+f\mathbb N_0$. Every rectangle starts at a depth in this same set by induction over events, and it contains no positive multiple of $f$ below $ef$. Thus at the successive depths $b+fi$ the number of rectangles of height $f$ starting decreases by at least one, a contradiction at $i=m$. We conclude that $m\ge e-1$.

Before removal of the half-cells, the width from the top to depth $b$ is $(f/e)u$. After the shift it is bounded below by
$$
 b(m+f/e)+\frac b{ef}(u-b)
$$
since all further shifts widen the region. Put $s=(D-b)/(ef)=h-1/e$. The population of $H_1$ therefore satisfies
$$
 b^2h\ge \frac{b^2}{e^2}+2bs(m+f/e)+bs^2
 \ge b(h^2+2eh-2+2/e).
$$
Hence $h(h-1)\le 2-2/e<2$, so $h=1$. The total number of $O$ steps $w^2$ is now $e-1<f$. The isolated-line calculation therefore forces $m\ge e$. Inserting $h=1$, $m=e$ in the first inequality above already gives equality. There can be no further horizontal shift at any depth strictly between $b$ and $D$. In particular all $fh+1=f+1$ steps $w^3$ of $Y$ form its terminal run (there is also no such shift at $b$ or above it). But we proved that run length is divisible by $f$. This final contradiction excludes the placement.
