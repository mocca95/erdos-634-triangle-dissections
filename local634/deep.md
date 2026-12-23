# A compulsory mixed component in a short side branch

Use the hypotheses of [the terminal-side calculation](terminal.md), all lower indices in $[-3,0]$, with $H$ supplying the terminal horizontal run. Let the branch of $H$ have height span less than $e^2 f$ in the basis $fz,-fw^2$. No restriction is needed on $t$.

**Claim.** There is an owner in this branch with indices other than $-1$. Any such owner $D$ with no further such owner among its descendants has **both** indices $-3,0$. It has zero current at each of them. At its greatest occupied phase after the normalization below, its descending forest has the nonzero horizontal contribution specified in (1).

Indeed $H$ must have children. If every immediate child were of index $-1$ and the whole branch used only $-1$, a terminal descendant would have neither axis exposed, since no $b$ edge at its attachment has an axis of that class. The last line of [the height table](span.md) would already contradict the height assumption. Thus choose $D$ as stated. By [projection to its factor](height.md) its currents vanish and there is no transition between $e$ and $e+1$ modulo $L$. The case of index $-2$ is excluded by [the separate argument](height_minus2.md).

It remains to consider a subset of $\{-3,0\}$. Write the phases in $[-e,e]$. Choose the largest occupied positive endpoint $r$ of a phase arrow, negating this owner's phase coordinate and all directed vectors by a half-turn if necessary. This last operation just reverses signs in the edge lists and preserves the height span. The coordinates $[-e,e]$ have no wraparound among used transitions. Since currents vanish, at least one arrow leaves $r$ and all departures there are backward. Thus $A_{j,r}\le0$, $B_{j,r}\ge0$, with some nonzero entry.

Let $U$ be the whole forest descended through label $r$. Its owners have only index $-1$. Write $A,B$ for their total signed hand counts and $-k=(A-B)/L$. Put $\rho=A+ek$. By transmission off the two possible parent axes and their common axis, the signed parent terms are
$$
 A_{-3,r}=-f\rho,\quad B_{-3,r}=0,\quad
 A_{0,r}=-f(\rho+k),\quad B_{0,r}=ek-\rho.                 \tag{1}
$$
In fact the four child boundary coefficients, normalized by $b$ with $B=A+Lk$, at exponents $-1,0,1,2$ are $f\rho,B,A,f(\rho+k)$. Entries of absent indices in (1) are zero. Since $0\le\rho\le ek$ and some departure occurs, $k>0$. By [the current estimate](current.md) applied within this forest, $|U|\ge L^2 k$. In particular index 0 must occur.

Suppose $\rho=0$. No horizontal axis of the forest is then exposed since no $A_{-3}$ edge of $D$ is available there. At exponent 2 every exposed vertical segment of $U$ runs downwards, facing the negative $A_0$ terms. The $f k$ opposite steps have coordinate length $L/f$ each, so this variation is $Lk$. At exponent 1 only $b$ steps can meet, so all exposed $A_{-1}$ slants in the forest face positive $B_0$ steps. They descend to the right in direction $(f,-e)$. The other slants have slope $dx/dy=-e/f$ for either sign.

Let $W(y)$ be the sum of widths at generic height $y$. There is no horizontal jump. Since the coordinate system reverses orientation, a descending side lies on the right of a slice. Subtract the slope $-e/f$ from every left and right endpoint in differentiating $W$, which leaves $W'$ unchanged. The vertical edges then contribute $e/f$ times their crossing count and the $A$ slants contribute negatively. Thus $W(y)\le(e/f)Lk$ by integration from below. The area of $U$ in these coordinates is at least $efL^2k/2$. Consequently its vertical span is at least $f^2 L/2>e^2f$, a contradiction.

We conclude $\rho>0$, so $D$ also uses index $-3$. The [local triangle example](height_minus2.md) at $k=1,\rho=e$ shows why the same argument for $\rho=0$ does not suffice in the mixed case.
