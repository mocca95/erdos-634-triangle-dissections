# A zero-current descendant of index −2

Use the central theta assumptions and the height coordinate of [the projected height bound](height.md), in the basis $p=fz,q=-fw^2$. Let $D$ be a strict descendant of $H$, of index $-2$, all of whose strict descendants have index $-1$. There is no condition on the siblings of $D$. Then the $H$ branch has height span at least $e^2 f$.

If a central transition occurs in $D$, apply the projected height bound. Otherwise $J^D=0$. Represent phases by $-e,\ldots,e$ so no arrow crosses the omitted transition. There must be a nonzero phase incident to an arrow. Take the smallest such phase $r$, arranging $r<0$ by reversing all vectors by a half-turn and negating phases if necessary. At $r$ all departures are forward, and at least one exists since each used transition has equal counts in the two senses. Consequently the signed local hand counts at $D$ satisfy
$$
A_r\ge0,\qquad B_r\le0,\qquad A_r-B_r>0.
$$

Let $U$ be the entire forest attached through this label, excluding $D$. Write $A,B$ for the sum of its signed hand counts and $J=(A-B)/L$. All its indices are $-1$. Transmission away from the axes $-2,1$ of $D$ gives
$$
eA+fB=0,\qquad B_r=-f(fA+eB)/L,\qquad A_r=-B.
$$
Thus $A=fJ$, $B=-eJ$, $B_r=-fJ$, $A_r=eJ$, and $J>0$. In particular the forest is nonempty. The one-index subtree estimate from the current bound, summed over its root owners, gives $|U|\ge L^2J$.

In the displayed basis the determinant is negative. The boundary of $U$ is clockwise in these coordinates. All uncancelled sides transfer across the label at $r$. Its boundary has the following directions.

* Horizontal edges on exponent $-1$ all run to the right, since they face negative $B_{-2}$ edges of $D$. They are upper edges.
* There are no vertical edges, since exponent $2$ cannot transfer.
* The $B_{-1}$ slants all descend to the right, with vector $(e,-f)$, since they face positive $A_{-2}$ edges of $D$. Their total downward variation is $efJ$.
* Slants $A_{-1}$ in direction $(-f,e)$ may have either sign.

These are statements about the exposed portions after subdivision. They follow by cancellation on the entire straight blocks, allowing internal pairs of slants. On exponent $0$ neither incident owner type has an axis, so the bank edges match individually. At exponent $-1$ every exterior contribution to the boundary of $U$ comes from $D$ and has the indicated common sign.

Let $W(y)$ be the sum of interval lengths of the generic horizontal slice of $U$. Its jumps as $y$ increases can only be downward, due to the upper horizontal edges. If $b_-(y)$ counts descending $B$ slants crossing a generic level, then
$$
W'(y)=\left(\frac fe-\frac ef\right)b_-(y)=\frac{L}{ef}b_-(y).
$$
Indeed left endpoints correspond to ascending boundary and right endpoints to descending boundary. All slopes $dx/dy$ equal $-f/e$ except on the descending $B$ slants where the slope is $-e/f$. There are equally many left and right endpoints. Since $W$ starts at zero and $\int b_-(y)\,dy=efJ$, one has $W(y)\le LJ$. Measuring area in these coordinates now gives
$$
\frac{ef}{2}L^2J\le\frac{ef}{2}|U|\le LJ\,\operatorname{span}_y(U).
$$
It follows that the height span of $U$ alone is at least $efL/2>e^2f$ in the case without a central transition.

## Why the same signs do not settle the mixed case

Instead suppose that the parent indices are $-3,0$. Again take only descendants of index $-1$ and consider an extremal phase with purely backward parent departures. At this phase the formal local data
$$
(A_{-3,r},B_{-3,r})=(-ef,0),\qquad (A_{0,r},B_{0,r})=(-f^2,0)
$$
are compatible with child totals $(A,B)=(0,L)$ and $J=-1$. Indeed the child polynomial is $efX^{-1}+L+f^2X^2$. Both nonconstant coefficients are canceled by the parent $b$ terms, and the constant is on a parent axis.

An isolated polygon attaining these child data is the homothetic $L$-fold enlargement of one positive $B_{-1}$ triangle. Its vertices in the height coordinates, in physical counterclockwise order, are
$$
(0,0),\quad(-eL,fL),\quad(0,fL).
$$
The upper side points right, and the vertical side points down. Their physical lengths permit respectively $ef$ and $f^2$ opposite $b$ steps of precisely the indicated signs. Along the remaining side there are $L$ positive $B_{-1}$ slants. The ordinary parallel subdivision gives $L(L+1)/2$ positive and $L(L-1)/2$ negative copies. More explicitly take grid points
$$
(-eL+ei,\ fL-fj),\qquad 0\le j\le i\le L.
$$
The grid phase is $j-i$ modulo $L$ with zero at the corners. The $b$ diagonals join $(i,j)$ to $(i+1,j+1)$ in grid indices. Those with $i=j$ are precisely the exposed slants, while every other one is paired. Thus even the one-index population bound is attained.

Here the height span is $fL$, less than $e^2f$ for $e\ge3$. Consequently these local boundary signs and the population bound alone cannot provide the same conclusion for mixed parents. There is no claim that the opposing banks can be installed simultaneously or that the polygon embeds in any target tiling.

Even a whole straight block considered separately need not give an arithmetic contradiction. For $e=9$, $f=10$ write $a=90$, $b=19$, $c=100$. One bank consisting of the 19 slants of this triangle would have length 361. With only axial edges on the opposite bank, its length would have to be divisible by 10. But the longer pair of words, both read left to right,
$$
 b^{19} a b\qquad\text{and}\qquad a^3 c^2
$$
has length 470 on each bank. There is no common interior breakpoint. The first bank has breakpoints at positive multiples of 19 up to 361, and at 451. The second has them at 90, 180, 270, 370. Starting at the maximal coordinate $r$, the axial increments in this direction are $-1$ on $a$, $+1$ on $c$, and zero on $b$. Both words end at $r-1$ and neither exceeds $r$ in the integer lift. Thus length, the phase endpoint and the upper barrier alone do not rule out a continuation. This calculation does not supply the extra tile at $r-1$ or the sectors at any junction. It imposes no claim about a planar neighborhood.
