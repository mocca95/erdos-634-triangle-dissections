# The integral projection sums of both 6859-tile families

In [the vertex walk](projection.md) take $(u,v)=(9,10)$ in theta and $(u,v)=(10,9)$ in double angle. In each case $2\cos\delta=u/v$. Put $t_j=\sin(j\delta)/\sin\delta$ and $S=\langle 19,uv,v^2\rangle$ with nonnegative integral coefficients.

**Proposition.** Every integral normalized distance of a true tile vertex from a side belongs to the corresponding additive monoid below. The displayed generators are minimal for the projection sum calculation. Membership alone does not establish that a vertex is possible.

| Type | Generators | Conductor |
|---|---|---:|
| theta | $19,81,90,511,520,573,582,591$ | 573 |
| double angle | $19,81,90,282,303,310,331,349,355,364,392$ | 436 |

Here is the exact scope. For $19\le K\le1498$ in theta and $16\le K\le1165$ in double angle, the corresponding monoid is exactly
$$
 \mathbb Z\cap\left\{\sum_{k=1}^K n_k |t_k|:n_k\in S\right\}.
$$
The equality concerns a relaxation in which each coefficient is independent. For instance, 331 is excluded by theta even in this relaxation. Double angle admits 331 as a sum, with a witness in [verify.py](verify.py) involving $n_{16}=171315$. This sum does not give a geometric construction.

## Direction cutoff

The same decreasing walk applies in either type. In theta the allowed turns within a single full fan are congruent modulo $\pi$ to $i\delta$ with $i=3b-2a$ for $0\le a\le6$, $0\le b\le4$, by expanding $\gamma$ and, if necessary, a flat angle. In particular $|i|\le12$ and $|i|\ne11$. In double angle the true angles are $\delta,2\delta,\pi-3\delta$. They count as $(1,0),(2,0),(0,1)$ in the basis $\delta,\pi-3\delta$. The full fan has counts $(6,2)$, so $|i|\le6$ in this case. A straight or corner fan has no larger counts, since a half-plane has counts $(3,1)$ and the two target angles have counts $(1,0),(1,1)$.

For the indicated finite turn sets, [projection_input.py](projection_input.py) checks $|i|\le C|t_i|$ with $C=18,14$, respectively. Applying the sine subtraction estimate along the walk from any edge to the final exponent zero gives $|j|\le 2CD/19$ for every exponent encountered, since every edge has length at least 19. The common submonoid $\langle19,81,90\rangle$ has conductor 792. Indeed the three generators occur in the sums from $k=1,2$ since $90t_2=u^2$, and the verifier checks that $792,\ldots,810$ are present, while 791 is absent. Thus $D\le791$ suffices for the exclusion, giving $K=1498,1165$ respectively.

## Transfer and compression

Use $M=791$. Before index $k$ a state $(p,q)$ represents the higher-index sum $v(pt_{k+1}-qt_k)$. Start at $(0,0)$ and descend from $K$. Write $s=\operatorname{sign}(t_k)$, so that adding $n|t_k|$ changes the state to
$$
 (p',p),\qquad p'=\frac{sn+up}{v}-q.
$$
This follows by the recurrence $v(t_{k+1}+t_{k-1})=ut_k$. For $k\ge2$ integrality of $p'$ is necessary for an integral total. Indeed $v^{k-1}t_k$ is an integer coprime to $v$ by induction, whereas the denominators at smaller indices divide $v^{k-2}$. The final totals at index one are $up-vq+n_1$, $n_1\in S$.

Since $19=u+v$, the allowed nonnegative lengths satisfying $sn+up\equiv0\pmod v$ are exactly
$$
 n=19r+v m,\qquad r=(-sp\bmod v)\in[0,v-1],\qquad m\in\langle u,v\rangle.
$$
The number of 19s is $r$ modulo $v$, and adding $v$ copies of 19 changes $m$ by $19=u+v$. The monoid for $m$ is the union of the $u$ progressions $iv+u\mathbb N_0$ for $0\le i<u$. Thus $sp'$ ranges over these progressions shifted by $s((19sr+up)/v-q)$.

For equal $p$ and equal $q$ modulo $u$, keep only the state maximizing $sq$. Every transition of a discarded state remains available by adding a nonnegative multiple of $u$ to $m$ in the retained state. This gives the *same* next state. At the final index keep the largest $q$ in its class, since adding a multiple of $uv$ to $n_1$ preserves the total. The C table stores the maximum $sq$ plus a fixed offset $P+1$ to distinguish absence. In the next table the new sign is $\operatorname{sign}(t_{k-1})$ and the new second coordinate is $p$.

The admissible upper bound for $sp'$ is
$$
 \frac{M}{v|t_k|}+p\frac{t_{k-1}}{|t_k|}.
$$
The verifier rounds this bound outwards by integer arithmetic. It forms the ceiling of the first coefficient times $2^{28}$ and the floor and ceiling of the second coefficient times $2^{28}$. It uses the latter ceiling when $p\ge0$, the floor otherwise, before taking the floor of the resulting upper bound. This can only add to the possible transitions. [projection_filter.c](projection_filter.c) checks its state range $|p|,|q|\le450000$ on every transition and checks the coefficient bounds $10^6$ and 4000 in these units before scaling. The absolute value of the scaled upper bound is at most $(10^6+450000\cdot4000)2^{28}<2^{63}-1$, and its floor after division fits a signed 32-bit integer. No transition is removed by a storage cutoff.

## Reproduction and equality

Run `python3 -B verify.py` with a C99 compiler available as `cc`. [The driver](verify.py) checks the computed set up to 791 against the listed generators and verifies positive integer witnesses for each extra generator using the original exact recurrence and the original $S$. Those witnesses use indices at most 19 in theta and 16 in double angle, giving inclusion of the entire displayed monoid for any indicated $K$. The upper bound check works at the largest $K$, and larger integer distances are already in the common submonoid. This proves equality throughout the stated cutoff ranges.

```
u 9 v 10 M 791 K 1498 peak 215140 span 45662 terminal 2062 totals 436
generators 19 81 90 511 520 573 582 591
conductor 573
u 10 v 9 M 791 K 1165 peak 1661141 span 301821 terminal 172313 totals 526
generators 19 81 90 282 303 310 331 349 355 364 392
conductor 436
```
