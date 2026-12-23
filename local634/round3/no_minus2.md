# Eliminating a second side index throughout a short branch

Use the central theta assumptions of [the projected height lemma](../height.md), with $e=f-1\ge3$, $L=b=e+f$, $a=ef$, $c=f^2$, $H$ owning $XO$ with lower index $-1$. Use the coordinates $(fz,-fw^2)$ and denote the second one by $y$. Suppose the branch of $H$ has height span less than $e^2 f$. The only lower indices in the dissection are drawn from $[-3,0]$. There is no assumption here on identity signs.

**Proposition.** The branch of $H$ contains no tile of lower index $-2$.

## Cost and extreme phase

Suppose otherwise and take a deepest owner $D$ of index $-2$. Every owner at indices other than $-1$ in this branch has zero current at each index, and its own phase lifts without wrap to $[-e,e]$ by [the projected height lemma](../height.md). In particular for any forest $T$ of complete subtrees within the branch,
$$
 |T|\ge L^2 |S(T)| .
$$
Indeed use induction. At one-index heads use the exact cost and induction step of [the current estimate](../current.md). At mixed heads the currents are zero and the triangle inequality for the child estimates suffices.

Take the smallest occupied phase $r$ in $D$, reversing all vectors and negating phases by a half-turn if necessary to make $r<0$. There is a departure there by zero current. All departures are forward. As in [the one-index argument](../height_minus2.md) write $A_r\ge0,B_r\le0$ for the signed counts at $r$, with $A_r-B_r>0$. Let $T$ consist of all descendant branches through this label. Its lower indices lie in $\{-3,-1,0\}$. The totals of both hands at each of $-3,0$ vanish. Indeed the two totals at each index agree by zero current, while the extreme exponents $-3,3$ give zero signed axial length at that index since they can never be exposed.

Write $A,B$ for the signed totals at $-1$ in $T$ and $J=(A-B)/L$. Off the two axes of $D$ the same transmission as in the one-index argument gives
$$
 eA+fB=0,\qquad B_r=-f(fA+eB)/L,\qquad A_r=-B .
$$
Thus $A=fJ$, $B=-eJ$, $B_r=-fJ$, $A_r=eJ$, $J>0$ and $S(T)=-J$. In particular $|T|\ge L^2J$.

## Comparing the extra slants

The boundary of $T$ can use only exponents $-2,-1,0,1$. Orient it by the physical counterclockwise orientation, clockwise in our coordinates. At $-1$ it consists of upper horizontal edges, facing negative $B_r$ edges of $D$. At $0$ it consists of downward slants $(e,-f)$, facing positive $A_r$ edges of $D$, of total downward variation $efJ$. This description allows partial edges. In either direction, on a block owned inside $T$, terms outside $T$ can only be $b$ sides of $D$ at $r$, all with the specified sign. On $b$-only blocks the same follows by direct pairing. Neither exponent is an axis of $D$.

The difference from the earlier argument is that exponent $-2$ may also contribute. At each generic height $y$ let $n(y)$ be the number of downward crossings there minus upward crossings **on this exponent alone**. We claim
$$
 \int_{-\infty}^{y} n(s)\,ds\le0.                                  \tag{1}
$$

Every boundary contribution at $-2$ comes from a $b$ side of hand $B_{-3}$ in $T$. The only possible opposing axial owner there is $D$, since no index $-2$ occurs inside $T$. The $b$ sides on such blocks have label $r$. On a $b$-only block inside $T$ they pair individually and cancel. More precisely throughout this proof “label $r$” means the full label of the attachment in the coset of $D$.

For each owner $M$ containing index $-3$ in $T$, let $\phi_M$ be its projected phase, lifted to $[-e,e]$ with zero at its attachment. On its vertices use
$$
 Y=y+\lambda\phi_M,\qquad \lambda=ef^2/L.
$$
This agrees with $y$ at every $B_{-3}$ edge contributing on a block of $D$, because the projection of the attachment label $r$ is zero. On an internal matched $b$ pair of two different owners the two lifts with separate $\phi_M$ need not agree. To make cancellation literal, throughout the following comparison use the **same** function
$$
 Y=y+\lambda\sum_M\phi_M
$$
on the entire forest. Each changed axial increment still involves only one owner, internal matches have identical heights, and all summands vanish at $r$.

On every whole block at exponent $-3$, follow both banks in direction $+z^3$. Their endpoints have identical lifted heights. A $c$ step has ordinary loss $\lambda$ and phase gain one, so it leaves $Y$ unchanged. An $a$ step has ordinary loss $e^2 f/L$ and phase change $-1$, hence loses $ef$ in $Y$. Consequently the $a$ steps of the two banks pair in order with equal lifted intervals. These steps belong to opposite signs of $B_{-3}$. They need not be physically aligned. Every such tile in $T$ is accounted for, because that exponent is never exposed and a block is contained in a single owner.

For a matched lifted interval $[v-ef,v]$, the positive tile first goes down from $v$ to $v-ef$ along this $a$ edge, then rises by $f^2$ along its $c$ edge in direction $1$, then goes down by $f$ along the $b$ edge of exponent $-2$. The negative tile traverses the $a$ interval upwards, then descends $f^2$, then ascends $f$. Therefore the signed crossing function in lifted coordinates for this pair is
$$
 \mathbf1_{(v,v+f)}-\mathbf1_{(v-ef-f,v-ef)} .
$$
Its integral from below is never positive. Sum over all pairs. The resulting signed crossing function agrees with $n$ almost everywhere, since internal pairs cancel and the other $b$ sides at $-2$ have unchanged heights. This proves (1).

## Width

Let $W(y)$ be the total width at a generic height. Horizontal jumps going up are nonpositive. Subtract the slope $-f/e$ of the exponent-one slants from every endpoint slope. Right endpoints are descending and the number of right and left endpoints agrees. The slope differences are $L/(ef)$ on exponent zero and $L^2/(ef^3)$ on exponent $-2$, by $z+w=e/f$. In particular both coefficients are positive. Writing $n_0$ for the downward crossings on exponent zero gives
$$
 W'(y)=\frac{L}{ef} n_0(y)+\frac{L^2}{ef^3} n(y).
$$
Since $\int n_0=efJ$, integration from below and (1) imply $W(y)\le LJ$. Tile area in these coordinates is $ef/2$. Consequently
$$
 (ef/2)L^2J\le(ef/2)|T|\le LJ\,\operatorname{span}_y(T).
$$
This forces span at least $efL/2>e^2 f$, a contradiction.
