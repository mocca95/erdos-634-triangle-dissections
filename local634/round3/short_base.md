# A short base region has no intermediate index

Use the central theta convention of [the terminal-side calculation](../terminal.md), with $e=f-1\ge3$, $L=b=e+f$, and all lower indices in $[-3,0]$. Coordinates of the base region use $(f,-fz^3)$, based at $X$. Their second coordinate $y$ increases towards $O$. Equivalently a physical rise $b\sin\delta$ is $f$ height units. A branch includes its head and every descendant.

**Lemma.** Let $F$ be the root owner of the horizontal base, with only indices from $\{-3,0\}$. If its branch has height span less than $e^2 f$, every tile in that branch has lower index $-3$ or $0$. This lemma needs no sign restriction at the identity.

Suppose otherwise. Choose a deepest descendant $D$ whose lower index is $-1$ or $-2$. It has just one index. By reflection in the symmetry axis we may suppose that it is $-1$. The argument of [the projected height bound](../height.md) gives a lift to $[-e,e]$ for its factor. In fact its axial directions have exponents $-1,2$ and the absolute height changes per physical length $f$ are $f^2/L,ef/L$. Any transition from $e$ to $e+1$ modulo $L$ would therefore cost at least $Le^2 f/L$ in height. The projected phase is constant on horizontal sides. Ascending and descending along whole edges until the projection vanishes is justified exactly as in that proof, including horizontal T-junctions.

There is zero current in $D$. By a half-turn of the local picture and negation of the phase if necessary, take a negative minimum occupied phase $r$. There is an arrow out of $r$ by the zero-current recurrence. Every such arrow is forward. Hence the signed counts at $r$ satisfy
$$
 A_r\ge0,\qquad B_r\le0,\qquad A_r-B_r>0 .
$$
Let $T$ be the forest attached at $r$, excluding $D$. Only $-3,0$ are available in $T$. Its boundary is supported on the two axes and the two $b$ directions of $D$, hence in $[-1,2]$. Denote its signed hand totals by $A_j,B_j$. The coefficients at $-3,-2,3$ give
$$
 fA_{-3}+eB_{-3}=0,\qquad B_{-3}=0,\qquad eA_0+fB_0=0 .
$$
The remaining coefficients at $0,1$ are $-B_r,-A_r$. By [the boundary polynomial](../current.md) this forces
$$
 (A_0,B_0)=(fk,-ek),\qquad (A_r,B_r)=(ek,-fk),\qquad k>0.
$$
The forest is nonempty and has signed current $k$. The [gap estimate](../gaps.md), applied within the forest, gives $|T|\ge L^2 k$, since none of its indices is intermediate.

Let $W(y)$ be the total width of all intervals of the horizontal section of $T$, in units of $f$. Apart from horizontal jumps, its derivative is due only to the region of index $0$. Indeed the $-3$ part has no exposed edge along exponent $-3$ or $-2$, even against index $0$, and so all its nonhorizontal boundary edges are parallel to $z$. Its width is piecewise constant. For index $0$ the only nonhorizontal exposed edges have exponents $1,2$. On exponent $1$ the edges all run upwards along $-w$, opposite the positive $A_r$ edges. Neither incident owner class has an axis there. The $b$ sides match individually and internal pairs cancel. The other edges are parallel to $-w^2$. The upward crossings are right ends of intervals in physical horizontal order. Per unit of height the slope of $-w$ is less than that of $-w^2$ by $f/e-e/f=L/(ef)$ in these width units. This follows directly by subtracting their horizontal displacements per physical rise and then scaling by $b\sin\delta/f^2$. Since right and left endpoints are equinumerous, $W'(y)\le0$ at every generic height.

The total upward jump of $W$ is at most $fk\cdot b/f=Lk$. Indeed the only external horizontal sides after cancellation come from the negatives of the $B_r$ edges, all rightward. All exposed portions on a horizontal block face such edges, including when both banks have further contributions from $T$. Thus $W(y)\le Lk$. Integrating, with tile area $ef/2$ in these coordinates, gives
$$
 Lk\,\operatorname{span}_y(T)\ge (ef/2)L^2k,
 \qquad \operatorname{span}_y(T)\ge efL/2>e^2 f.
$$
This is impossible, proving the lemma.

## Obstruction to retileability of the terminal side

Take $t\le L$. Assume that all $b$ sides at the identity of the free product have the positive traversal direction $(-1)^iw^i$ at exponent $i$. Use [the three paths](../terminal.md), guaranteed by [the root-owner lemma](../cone.md), and reflect if necessary so the path from $X$ ends horizontally. Let $H$ have index $-1$ and own $XO$, and let $G$ have index $-2$ and own $YO$.

**Theorem.** The closed union of the branch of $H$ admits no dissection using only lower index $-1$. In particular the descendants in that branch cannot all be eliminated by disjoint exchanges of the trapezoids of [the layer construction](shell.md), even allowing arbitrary matched pairs at identity after the exchanges.

All path data below are fixed from the original dissection. The argument does not ask a new dissection to preserve owners, labels or signs. In units of $b$ the paths from $X,Y,O$ to their common endpoint $E$ have steps
$$
 X:\ z,-w^2,1,\qquad Y:\ -1,z^2,-w,\qquad O:\ w,-z.
$$
Their last steps are respectively $1$, one of $z^2,-w$, and $-z$. Put $N_x=\#1$ on $X$, $N_w=\#w$ and $N_z=\#(-z)$ on $O$. The terminal $1$ run has length $r\ge f$ by [the supporting-line argument](../terminal.md). The height of the base branch is
$$
 D_F=f(tf-N_w-N_z)>0 .
$$
Indeed $O$ is at height $tf^2$ and both types of steps down lose $f$. As in that argument the base branch fills the slices between the paths from $X,Y$ below $E$, and contains the nondegenerate tiles of the base owner.

In $H$ coordinates $(fz,-fw^2)$ the height of $E$ is $eN_w\ge fN_x$. Also $N_x+N_w=Lk$ for an integer $k$. In fact the two signed totals of $H$ at identity are $-N_w,N_x$. Their difference is divisible by $L$ by [transmission](../current.md) at the remaining phases and integrality of the current of $H$. Thus $N_x\le ek$ and $k\ge2$, whence $N_w\ge 2f$.

Suppose there is a dissection of this side branch entirely of index $-1$. In its coordinates the slanted boundary consists exactly of the $1,w$ steps, by the cut argument for the whole branch. The other boundary segments are axial. The retiling has exactly one unpaired half-cell on each of these steps. Indeed along either type of slant every tile edge there is of length $b$. On each line the difference between the two banks of the new tiling is the prescribed signed sum of intervals of length $b$. The representation as an integer combination of translates of such an interval is unique for finite sums, by considering the leftmost start. After cancellation the remaining slants are precisely the prescribed ones. Every canceled pair is a rectangle, since the index and exponent fix the hand.

Write $r_O$ for the final $-z$ run of $O$. The top width in $H$ is $W_H=br_O/f$. It is a multiple of $L$, since $W_H-e$ is integral by removing half-cells. The left wall runs along $1$ slants through depth $fr\ge f^2$. The other wall consists of $w$ slants of height $e$ and horizontal shifts. Thus [the descending rectangle argument](../theta.md) gives $W_H\ge eL$. For clarity, if $W_H=Lm$, $1\le m<e$, the initial remaining width $Lm-e$ allows just $m-1$ rectangles of height $f$. At each depth $fi$ for $1\le i\le m$ this width drops by $e$ and no rectangle of height $e$ can finish, since starts to that point belong to $e\mathbb N_0+f\mathbb N_0$. The numbers starting with height $f$ decrease by at least one at each drop, a contradiction. Consequently $N_z\ge r_O\ge ef$. In particular
$$
 D_F\le f(Lf-2f-ef)=f(f^2-2f)<e^2 f .
$$

By the lemma the entire base branch has only indices $-3,0$. The synchronization proof in [the central placement](../four.md) applies to that branch. Indeed every internal nonhorizontal slant pairs unless it lies on the prescribed paths, by the same interval uniqueness on each nonhorizontal slant line. The extreme axes admit no exposure. Hence near the top the two nonhorizontal path types, ignoring horizontal steps, are either $z,z^2$ or $-w^2,-w$. The top band is filled by one index and has height at least $ef$. The width $W_F=br/f$ is a positive multiple $Lm$ by the integral width after removing half-cells. We prove $m\ge e$.

* In the first case, suppose $m<e$. The last $z$ run on $X$ is at depth $fr=f^2m$ in the $H$ system. No $-z$ run on $O$ lies there since $e\nmid f^2m$. This line is not the bottom line $XO$, also at depth divisible by $e$. In the assumed retiling the signed axial length on that line is a multiple of $f$. No other $z$ run lies there since the height on $X$ strictly increases outside such runs. Therefore this run has at least $f$ steps.
* In the second case, the last $-w$ run on $Y$ has at least $f$ steps. Indeed in the reflected side coordinates of $G$ it is the horizontal top run, while $O$ ends in a slant. The supporting-line proof for $r$ applies verbatim to this branch. Its two paths are height monotone, the upper limiting interval is that run, and its partition by whole edges on the $G$ side cannot be solely $b$ edges because of the identity signs. Here one uses the original tiling of $G$, without any purity assumption.

In either case the wall with slant height $f$ persists through depth $ef$ without any interior shift. The other wall has shifts only at multiples of $e$ in the top band. The same descending rectangle proof gives $W_F\ge eL$, as claimed. Thus $N_x\ge r\ge ef$, $N_w\ge fN_x/e\ge f^2$. Together with $N_z\ge ef$ this gives $N_w+N_z\ge Lf$, contrary to $D_F>0$.

**Scope.** The theorem concerns the region specified by the original paths. A single embedded triangle or trapezoid does not imply the retiling hypothesis. Even an arbitrary number of successful replacements in a subregion need not eliminate all other indices from the side branch. The argument also allows no inference about the other choice of signs or arbitrary index sets.
