# The semigroup for all actual vertices

Use the central theta short-branch setting of [DEFORM.md](deform.md), now allowing the full index range $[-3,0]$ inside $\mathcal H$, both hands everywhere, and completely arbitrary mismatches. Write $h=L/f$, $\lambda=ef^2/L$, $\mu=e^2f/L$, and
$$
 Y=y+\lambda\sum_D\phi_D+\mu\sum_M\phi_M,\qquad d=y(E)-Y
$$
at each true corner. The first sum runs over owners of $\mathcal H$ containing $-3$ or $0$, the second over those of index $-2$. Their coordinates lift without wrap by [the projected height bound](../height.md). All these owners are strict descendants of $H$.

**Lemma.** Every true corner of a tile in $\mathcal H$ has
$$
 d\in\langle e,f,h,f^2-h\rangle_{\mathbb N_0}.
$$
In particular all depths below $ef$ belong to $\langle e,f,h\rangle_{\mathbb N_0}$. These assertions are about the actual whole-edge endpoints, regardless of partial contacts. They also apply to formal points obtained by adding any nonnegative multiple of $f$ to such a depth.

## Calculation

Orient each nonhorizontal whole edge toward strictly greater ordinary height $y$. Its increase of $Y$ is nonnegative, with values as follows.

| exponent | edge length | lifted increase |
|---:|:---:|---:|
| $-3$ | $a,c$ respectively | $ef,0$ respectively |
| $-2$ | $a,b,c$ respectively | $ef,f,f$ respectively |
| $0$ | $a,b,c$ respectively | $0,f,f^2$ respectively |
| $1$ | $a,b,c$ respectively | $0,e,ef$ respectively |
| $2$ | $b$ | $h$ |
| $2$ | $a,c$ respectively | $e,f$ respectively |
| $3$ | $a,c$ respectively | $f^2-h,e$ respectively |

Indeed the ascents along $1$ have ordinary gains $\lambda,f,f^3/L$ respectively for $a,b,c$, corrected by $-\lambda,0,\lambda$. On exponent $-3$ a positive $z^3$ step descends. Its lifted loss is $\mu+\lambda=ef$ for $a$ and $\lambda-\lambda=0$ for $c$. On exponent $-2$ a positive $z^2$ step descends. Its lifted loss is $\lambda+\mu=ef$ for $a$, $f$ for $b$ and $f^3/L-\mu=f$ for $c$. On exponent $1$ a positive $w$ step ascends with lifted gain $\mu-\mu=0$ for $a$, $e$ for $b$ and $\lambda+\mu=ef$ for $c$. On exponent $2$ the projected phases in the sums are unchanged. A positive exponent-three edge $w^3$ descends, and its lifted loss follows by closing each of $A_0,B_0$ with their two other entries in the table. The horizontal exponent $-1$ has no lifted change either. There are no other cases.

## Ascent

At every true corner of $\mathcal H$ carrying the identity label, $d$ is in the asserted semigroup. Indeed the only owner of the branch incident to this label is $H$. An $\alpha$ or $\gamma$ corner of $H$ here gives a $b$ step of $X$ or $O$. At a $\beta$ corner, an interior full vertex is $E$ by the root graph. A straight or T sector has one $\alpha$, one $\beta$ and one $\gamma$. At least one of the other two corners shares a ray with $\beta$, whose rays have exponents $-1,2$. Neither $F$ nor $G$ has an axial ray of these exponents, so either that corner is again in $H$ or the shared ray is its $b$ edge of exponent $-1$ or $2$. Either way it gives a step on $X$ or $O$. At target corners the only possibilities for $H$ are $X,O$, since $Y$ has no incident ray of exponent $-1$ or $2$ available to $H$ in its occupied sectors. In more detail, at $Y$ the $\alpha$ is the source of the $Y$ path, and the $\beta$ would need one axial edge parallel to one of the boundary exponents $0,1$. At all $X,O$ path endpoints $Y=y$, and the depth back from $E$ is a sum of the allowed rises $0,h,e,f$.

A nonidentity true corner of $\mathcal H$ on the target boundary must lie on $XO$. The two other sides are owned by root owners in different branches and share no other label with $\mathcal H$. On $XO$ the relevant lifts all vanish, and the depth is that of $X$.

From any other true corner of $\mathcal H$ not already covered, take a whole edge going strictly up if present. All true sectors at this point are from $\mathcal H$, since its label is not identity. At a full vertex an upward ray exists since every angle is strictly less than $\pi$. At a T junction the two bounding rays of the true fan are genuine whole edges starting at the vertex. If nonhorizontal, one goes up. If horizontal, one goes right along the horizontal line, preserving $Y$. In this case take that rightward whole edge. This procedure never requires a partial move along a straddling edge. Each move increases the lexicographic pair consisting of ordinary height and horizontal coordinate. By finiteness it stops at a previously covered corner. Add the lifted increases in the table to its depth to get the starting depth. Finally $f^2-h>ef$ since $f\ge3$.

**Corollary.** For $0\le i<e$ the only expression of $fi$ in this semigroup uses $i$ copies of $f$. Indeed the number of copies of $h$ is divisible by $f$, and $fh=e+f$. Substitution and reduction modulo $e$ prove the claim. In particular at any actual vertex at this depth, a true ray going upward can have lifted rise only $0$ or $f$.

**Corollary on signs.** At each such true vertex of depth $fi$ all coordinates in both sums are nonnegative. Repeat the ascent. Each ordinary ascent of lifted gain zero or $f$ that changes a projected coordinate decreases that coordinate by one: it is $-cz^3$, $+a$, $+aw$ or $-cz^2$. The remaining moves change none of them. The final coordinates all vanish.
