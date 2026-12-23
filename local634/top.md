# An unavoidable contact near the top

Use the central theta placement, $b=L=e+f$, $e=f-1\ge8$, $t\le L$. Assume the three root owners are $F,G,H$ of index sets $\{-3,0\},\{-2\},\{-1\}$, and $G,H$ have no descendants. At the identity label assume every $b$ edge has the equality sign as in [the current estimate](current.md). In this note the descendants of $F$ are **arbitrary**, including their lower indices, branching, sizes and signs.

**Proposition.** The union of the strict descendants of $F$ has positive area in the open horizontal strip of depth $ef$ immediately below the common path endpoint $E$, in the coordinates $p=f,q=-fz^3$ of [four.md](four.md).

## An exact area inequality

The [root path proof](positive_leaves.md) still works because it concerns the label at the root and the axes of its incident owners. In particular the union of $F$ and its descendants is one interval per generic horizontal slice between the two paths starting at $X,Y$. For clarity, an exterior block owned by $G$ or $H$ cannot meet a descendant of $F$. The coset of that root owner contains none of its labels. A transfer across an interior block is likewise through the root. Outside the horizontal axis, the only possible transfers are the $b$ edges of $F$ at identity. The same applies to the exposed nonhorizontal boundary on the exterior. Thus all other nonhorizontal edges cancel in the union. Neither the slices nor the isolated $z,-w$ run divisibility requires restrictions on the descendant indices.

Let $D$ be the height of $E$, $v=D/(ef)$, $W$ the limiting top width and $s$ the signed current of the whole subtree of $F$. This is an integer. At normalized depth $x$ below $E$ (physical coordinate depth $efx$) write
$$
 \eta(x)=\mathbf1_{X\text{ uses }-w^2}-\mathbf1_{Y\text{ uses }-w}.
$$
The values are $-1,0,1$ apart from the finite set of events. Then
$$
 s=v+\frac{1}{f}\int_0^v\eta(x)\,dx,\qquad
 2W\le L^2-Lv+\frac{L^2}{fv}\int_0^v\left(1-\frac{2(v-x)}{f}\right)\eta(x)\,dx.       \tag{1}
$$

To see the first identity let $a,c$ count the $z,-w^2$ steps on $X$ and $d,r$ the $z^2,-w$ steps on $Y$. Then $D=fa+ec=ed+fr$. The subtree's signed boundary in units of $b$ has coefficients $d,-a,*, -r,c$ at $-2,-1,0,1,2$ and no other contributions. Divide by $f-eX+fX^2$ with $X$ here an indeterminate. The quotient has coefficients $d/f,-a/f+ed/f^2,c/f$ at $-2,-1,0$. Evaluation at $-1$ gives $s=(d+a+c)/f-ed/f^2$. Subtracting $v$ gives $(ed-fa)/(ef^2)$, as required.

The signed currents of $G,H$ sum to $t-s$, so their populations sum to $L^2(t-s)$ by the terminal recurrence. The remaining population is $Lt^2-L^2(t-s)\le L^2s$. The horizontal width grows per unit of unnormalized depth at rate $L/(ef)+L^2\eta/(ef^3)$ between horizontal steps, by the vectors of [the area argument](positive_leaves.md). The horizontal jumps are all nonnegative. Integration, using area $ef/2$ per tile, gives
$$
 L^2s\ge2Wv+Lv^2+\frac{2L^2}{f^2}\int_0^v(v-x)\eta(x)\,dx.
$$
This proves (1).

## The first strip

Suppose no descendant meets this strip in positive area. There is synchronization $\eta=0$ there by the separate oriented crossings at indices $-3,0$. Every nonidentity $b$ edge of $F$ there pairs across a whole $b$ edge of the same hand, as there is no other incident owner there. On a block owned by a descendant one must be slightly more careful. A bank edge of a descendant can be absent on a particular subinterval of its block. If neither bank there has any descendant tile, both banks at a nonhorizontal exposed $b$ edge of $F$ must consist locally of $b$ edges of $F$, and only that hand and index can occur. The argument below addresses this point.

For such a block, mark the intervals in the strip on which its two banks consist entirely of $b$ edges of $F$. If two such edges overlap without coinciding, the offset of their endpoints is an integer strictly between $0$ and $b$. Both edges have the same full label, since the nonidentity attachment is the only intersection of the owner's coset with that of $F$. On the block the phase at endpoints equals signed displacement divided by $f^2$ modulo $b$, so the offset is a multiple of $b$, impossible. If the block is solely made of $b$ edges, they align by definition. Thus any paired edge encountered here is paired in full. An edge crossing the strip boundary cannot have an exterior interval on the other side of a partial pairing. The same reasoning applies to slants incident to the identity, with the appropriate root owner. Identity edges of $F$ all have the positive direction sign and cannot pair with one another.

The top synchronized band cannot change before depth $ef$. A change requires completed slants of both rises $e$ and $f$ so its depth is a multiple of $ef$. For the same reason $v\ge1$. The upper-width argument of [four.md](four.md) applies entirely within this first strip, using only the two terminal owners $G,H$ for the test of $z,-w$ runs. Hence $W\ge eL$.

If $v\ge f$ the integrand in (1) has absolute value at most $2v/f$. Since $2eL=L^2-L$, this gives $v(1-2L/f^2)\le1$, impossible for $f\ge9$. If $1<v<f$ the integrand has absolute value at most one and vanishes on $(0,1)$. Now
$$
 v-1\le \frac{L}{fv}(v-1),\qquad v\le L/f.
$$
Consequently $s\le v+(v-1)/f\le2-1/f^2$ and $s\ge v-(v-1)/f>1$, impossible for an integer. This leaves $v=1$. The entire subtree is then in the strip up to a set of area zero. There are no descendants and [the central proof](four.md) gives the final contradiction.
