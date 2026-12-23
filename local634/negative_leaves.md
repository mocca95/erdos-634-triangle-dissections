# Negative minimal leaves in the central four-index theta configuration

Draft companion to [the positive case](positive_leaves.md). Make exactly the hypotheses there, except that every isolated child has signed totals $A=B=-1$. We use its root paths, isolated-run divisibility for $z,-w$, slicing argument, and its notation $V=-w^2,Z=z^2$. Heights are coordinates in the basis $p=f,q=-fz^3$ of that paper, so physical vertical distance $L\sin\delta$ corresponds to height $f$. As there, $e=f-1\ge8$, $L=b=e+f$, $t\le L$. Assume there is at least one child, the other case being covered by the four-index theorem for zero-phase pairing.

## Negative child intervals

A negative child's array is the half-turn of the positive array. In the fixed order of the child axes $P=fz^2,Q=-fw$, the origin is its lowest point. The height gains per coordinate unit on these axes are $ef/L,f^2/L$. Call the two parent indices $F_{-3}$ and $F_0$. An exposed $P$ bank meets $F_{-3}$ edges and a $Q$ bank meets $F_0$ edges by isolation. On subintervals of a child-owned bank where both sides are parent $b$ edges these match exactly, since endpoints of both have the same attachment label and their offset must be a multiple of $b$. On any given nonhorizontal slant direction only one hand of the parent is possible. The two terminal slants of the child are of exponents $-1,0$. The former meets an $F_{-3}$ edge, by the available hands and the cut. In particular every exposed nonhorizontal slant has its indicated opposite index.

The long-$P$ array of width $f$ is impossible. The terminal triangle at the reflex point of the array has angle $\gamma=\pi-\delta$ there. Along the upper return of the long bank its opposite parent $b$ edge is of hand $B_{-3}$ and is traversed toward the reflex point. This follows from the negative determinant of the ordered child axes. Hence it also presents $\gamma$, which cannot fit beside the terminal angle and the underlying straight bank.

For the other types define $B_i$ by the uncancelled crossing of parent $b$ edges opposite the $Q$ banks, as in the positive argument but with reversed direction. In the table $h$ denotes height above the child's lowest point, and $H$ its full height.

| Long axis | Cell width | $H$ | $B_i$ up to endpoints |
|---|---:|---:|---|
| $P$ | $e$ | $f(e^2+1)$ | $0<h<f^2$ |
| $Q$ | $e$ | $ef^2$ | $0<h<f^2$ |
| $Q$ | $f$ | $f^3$ | $0<h<ef$ or $H-f<h<H$ |

These entries follow by projecting the pentagon. For a long $Q$ side of cell width $r$, the return runs from height $f(L-r)$ to $f[f(L-1)r+e(L-r)]/L$. The initial $Q$ bank runs from $0$ to $f^2r$. For a short $Q$ bank it runs from $0$ to $f^2$. Each $B_i$ has measure $f^2$.

At almost every height, the oriented crossing identity of $F_0$ becomes
$$
 \mathbf1_{Y\text{ uses }-w}=\mathbf1_{X\text{ uses }V}+\sum_i\mathbf1_{B_i}.
$$
Hence these intervals are disjoint, and the only unsynchronized slants are $z,-w$, on their union. In particular the top heights of any two children of the same type in the table are separated by at least $ef$, by the disjoint lower intervals. In the first $ef$ units of depth below the top $E$ of the whole slice region, only the upper intervals of the last type can occur. Indeed every lower interval ends at least $ef$ below the top of its own child. Each upper interval has length $f$ and their top heights are separated by at least $ef$.

## Area

Put $v_*=D/(ef)$ with $D$ the height of $E$, and $x=m/e$ where $m$ is the number of children. We have $v_*\ge e$, with $v_*\ge f$ if there is any long-$Q$ child. The sign reversal in the degree count gives $D=ef s+fm$ where $s=-J_{-3}^F+J_0^F$, and
$$
 N=Lt^2-L^2(t-s)\le L^2(v_*-x).
$$
The widening rate moving down is $L/(ef)$, reduced by $L^2/(ef^3)$ on the $B_i$. The largest possible loss in the integral occurs when all $mf^2$ units of reduction are at the top. Horizontal jumps widen. In units of tile area this gives
$$
 N\ge 2Wv_*+Lv_*^2-2L^2xv_*/f+L^2x^2.
$$
Consequently
$$
 2W\le L^2-Lv_*+L^2\left(2x/f-x(1+x)/v_*\right)
 \le \Psi(v_*),\qquad
 \Psi(v)=L^2-Lv+L^2(v/f-1/2)^2/v .
$$
The second bound maximizes the quadratic over real $x$. This function is decreasing for $v>0$ since $L<f^2$. We have
$$
 \Psi(e)<Lf+L^2/(4e)<2L(e-1),\qquad
 \Psi(f)=Le+L^2/(4f)<2(e^2+f).
$$

## Slants within the first $ef$ units of depth

Write $r$ for the final horizontal run in $b$ steps, so $W=Lr/f$. Let $k$ count the long-$Q$, width-$e$ children reaching $E$'s height. These are the only surviving type with a horizontal top edge, a single $b$ step. The separation proved above gives $k=0$ or $1$. Thus
$$
 W-kL/f\in\mathbb Z,\qquad r\equiv k\pmod f.
$$
Indeed immediately below the top all nonchild intervals consist of horizontal-axis rectangles and slant half-cells of the extreme indices in their corresponding bases. Their limiting horizontal widths are integral. For an alternative justification, the sum of horizontal exposed lengths at the top of the extreme-index tiles is a multiple of $f$ by their integral axial side lengths. The children contribute $k$ horizontal $b$ sides there. The whole region has no area above this line.

If $e\mid r$ then $r\ge e^2$. For $k=0$ use coprimality. For $k=1$ write $r=ea$ so $a\equiv-1\pmod f$. In either case $W\ge Le^2/f>L(e-1)$, impossible by area.

Hence $e\nmid r$. An initial slant run of $z$ or $-w$ contains at least $f$ steps. Indeed the four-index argument applies because either the run is terminal, or its depth in the transverse coordinates of the other owner is $fr$, not divisible by $e$. Thus each such run persists for at least $f^2$ in height. No divisibility of $V$ or $Z$ runs is required.

The initial pair cannot be $z,-w$. This would require unsynchronized slants throughout depth $f^2$, yet only upper intervals of length $f$ separated in starting depth by at least $ef$ can occur there. All other residuals end at least $fe(e-1)>f^2$ below the top of their own child. Hence the initial slants are $z,Z$ or $V,-w$.

There cannot be a change of slant type before depth $ef$. The slant of rise $f$ continues. A change on the path of rise $e$ would occur after $k$ initial $V$ or $Z$ steps, $1\le k<f$, possibly interspersed with horizontal steps. The new $z$ or $-w$ run has transverse depth, in the coordinates of the other root owner, equal to $kb/f$ plus an integer from horizontal steps. This is nonintegral. It cannot be collinear with any opposing run on the $O$ path, whose transverse depths are integral. Thus the new run again has at least $f$ steps. The two paths would then be unsynchronized between depths $ke$ and $f^2$, for length at least $2f-1>f$, impossible by the same separation. This proves synchronization through depth $ef$, allowing the $V$ or $Z$ path to shift horizontally at multiples of $e$. No long-$Q$, width-$f$ child touches this band.

In this open band children therefore cut ordinary gaps in the synchronized slice. A long-$P$ gap has $F_{-3}$ on both flanks, and a long-$Q$ gap has $F_0$ on both flanks. Indeed immediately below its highest point the former is bounded by the terminal slant $z$ and the $P$ return $Z$, then by two $P$ banks. The latter is bounded by two $Q$ banks. Each description continues for at least $ef$ depth from its own top. The uncovered intervals cannot change extreme index within a generic slice, since the common axis is horizontal and the only exposed nonhorizontal sides are on the two paths and the child boundaries. Thus only the matching type can meet the band, with at most one child there by separation.

## Rectangle widths

Without a child gap the usual rectangle argument gives $W\ge eL$, a contradiction. Each horizontal shift on the $V$ or $Z$ path increases the width by a nonnegative multiple of $L/f$ at a depth divisible by $e$. Such a depth cannot equal $fi$ for $1\le i<e$.

In the $V,-w$ case a long-$Q$ gap removes a constant width $L/f$ during this band plus a total cutoff $e$ for the two new parallel half-cells. This latter width is constant since the slants start together and have the same shape. If the gap opens at a positive depth, the sudden loss $L/f+e$ is nonintegral. Rectangle widths sum to integers at every generic depth, so there must be a simultaneous horizontal shift, and the gap starts at a multiple of $e$. The rectangle argument is unchanged. All adjustments are at semigroup depths, the $e-1$ drops of $e$ at $fi$ persist, and the initial width for rectangles is $W-e$ with $W$ a multiple of $L$. This forces $W\ge eL$.

If the gap starts at the top, the initial width for rectangles is $W-L/f-2e$. The $e-1$ drops still force at least $e-1$ initial rectangles of width $e$. Thus $W\ge e^2+e+L/f>e^2+f$, contradicting the second area bound.

In the $z,Z$ case the possible long-$P$ gap starts at depth $t_0\ge0$. Use $s$ for depth below $E$. Without the gap the width for rectangles is
$$
 R_0(s)=W-e-e\lfloor s/f\rfloor+f\lfloor s/e\rfloor+(L/f)C_Y(s),
$$
where $C_Y$ counts horizontal steps of the $Y$ path strictly between the top and the given depth. For $s>t_0$ subtract the following amount at generic $y=s-t_0$.
$$
 C(y)=f+f\lfloor y/e\rfloor-
 \begin{cases}
 0,&0<y<f,\\
 e+f\lfloor(y-f)/e\rfloor,&y>f.
 \end{cases}
$$
Indeed the right side of the gap is a $Z$ slant with the rectangle cutoff at its lower end, at horizontal displacement $f(1+\lfloor y/e\rfloor)$ from the gap's initial point. The left side first goes down the single $z$ slant, then follows $Z$ from displacement $e$. Its cutoff is at the upper end of each step. This gives exactly the second term.

All rectangle starts in this band have depths in $\langle e,f\rangle$. Before the gap this is the usual induction. A positive birth depth $t_0$ must itself lie in the semigroup since the sudden loss $f$ requires an end unless simultaneous with a jump of $R_0$. Afterwards every adjustment is also at a semigroup depth. At a depth $fi$, $1\le i<e$, no rectangle of height $e$ can end. Each ordinary drop of $e$ therefore reduces the number of rectangles of height $f$ starting there by at least one relative to the number starting at $f(i-1)$. A drop of $e+f$ costs at least two such starts.

If $t_0>0$, any positive adjustment at some $fi$ from the gap must be the $+e$ at $t_0+f$. An adjustment at $t_0+f+je$ with $j>0$ would represent $fi$ with an $e$ summand, impossible. The possible $+e$ is already paid by the extra loss $f$ at $t_0=f(i-1)>0$. Thus the original number of width-$e$ rectangles is at least $e-1$. Since $W=Lm'$ and $W-e=e(m'-1)+fm'$, the only possible nonnegative counts when $m'<e$ would be $m'-1,m'$, a contradiction.

If $t_0=0$ the first loss of $e$ may be canceled, leaving at least $e-2$ rectangles of width $e$ starting at zero. The initial available width is $W-e-f$. Therefore
$$
 W-(e^2+1)\in\langle e,f\rangle.
$$
With $W=Lm'$ this requires $m'\ge e-1$, by reducing $e(m'-e+1)+f(m'-1)$ modulo $e$. This contradicts the first area bound, proving the proposed exclusion.

## Limitation of the argument

With mixed signs the indicator identity contains the difference of the two residual sums. Intervals of opposite signs may overlap, cancel, and conceal a child high in the top band. Disjointness for children of a single type, the unique horizontal gap argument, and the restriction on unsynchronized intervals then no longer follow from the identity. More generally, without the identity signs the three paths need not carry the full exposed crossing count.
