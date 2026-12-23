# A forbidden vertex distance and a test at every orientation

Use the theta target with vertices $X=0$, $Y=3249$, $O=3610z$, where $z=\exp(i\delta)$ and $2\cos\delta=9/10$. The tile has sides $90,19,100$. Use physical coordinates $x+zy$, not the unit cell coordinates of [the patch](../round3/anchor.md). The distances to the three sides, divided by $\sin\delta$, are $x,y,3249-x-0.9y$. Write $D$ for any one of these normalized distances.

**Claim.** If $D$ at a true tile vertex is an integer at most 340 then it belongs to
$$
 \mathcal M=\langle 19,81,90,100\rangle_{\mathbb N_0}.
$$
In particular the value 331 is impossible. No assumption is made on the orientations, junctions or signs. The claim is a necessary condition, not a realization theorem for these distances.

**Application.** The [1302-piece test rectangle](../round3/anchor.md) has upper right vertex $47\cdot19+25\cdot90z$. Its distance from $YO$ in this normalization is $3249-893-2025=331$. A polygonal corner of a union of whole tiles has to be a true tile vertex. Alternatively replace the rectangle by the ordinary grid before applying the test. Consequently the complementary region of area 5557 in tile units cannot be filled with congruent copies of this tile.

## A bounded walk

Use the selected side as the horizontal direction. At each true vertex above it choose a whole tile edge leading strictly closer to the side whenever possible. On an open side of the target other than the selected side, one of the boundary edges leads closer. The opposite target vertex also permits such a step. At an interior vertex the true corners have total angle $2\pi$ or $\pi$. In the latter case another tile edge straddles the vertex. If no ray of the true corners leads closer then these corners fill the half-plane facing away from the selected side, since each angle is strictly less than $\pi$. There are whole horizontal edges on both bounding rays. Go along one horizontal direction on consecutive whole edges, until a strict decrease becomes possible. This must occur by finiteness and the same two-ray argument. A whole step parallel to the side has no change of distance. There are finitely many distinct vertex distances, so this procedure terminates at the selected side. It never uses just part of an edge.

Relative to the chosen horizontal line label the unoriented edges of this walk by integer exponents $j$, meaning directions $\exp(ij\delta)$ up to sign. Indeed the angles are $\alpha=\pi-2\delta,\ \beta=3\delta-\pi,\ \gamma=\pi-\delta$, and one can propagate the exponents backwards from the last vertex on the side. The selected side gives an extra final ray of exponent zero there. Consecutive rays of our walk at any vertex belong to the same fan of true angles. This includes an endpoint of a T where the straddling edge does not belong to the walk. Since $\pi=3\alpha+2\beta,\ \gamma=2\alpha+\beta$, and $\alpha/\beta$ is irrational, a subfan uses at most six $\alpha$ and four $\beta$ after expansion. A target corner has smaller counts still. Hence consecutive exponents differ by at most 12, by summing changes $-2$ and $3$ in angular order. This also applies to the extra final ray.

Put $t_j=\sin(j\delta)/\sin\delta$. Then $t_0=0$, $t_1=1$, $t_{j+1}=0.9t_j-t_{j-1}$, and $t_{-j}=-t_j$. A step of length $n$ contributes $n|t_j|$ to the decrease. For $1\le i\le12$ exact recurrence gives $|t_i|\ge i/25$. For consecutive exponents $j,k$ the sine subtraction formula gives
$$
 |j-k|\le25|t_{j-k}|\le25(|t_j|+|t_k|).
$$
All edge lengths are at least 19. Sum from any step to the extra final zero exponent. We obtain $|j|\le 50D/19$, even with arbitrarily many horizontal moves. Thus for $D\le M$ there is an exact representation
$$
 D=\sum_{k=1}^{K} n_k |t_k|,\qquad
 n_k\in S=\langle19,90,100\rangle_{\mathbb N_0},\qquad K=\max(12,\lfloor 50M/19\rfloor).
$$
This step is what allows an exclusion with no global bound on the orientation indices.

## Integer certificate

The verifier [projection.py](projection.py) computes every integral sum in this last relaxation up to $M$. It uses integers only. Before index $k$ a state $(p,q)$ represents the higher-index sum $W=10(pt_{k+1}-qt_k)$. Start at $(0,0)$ and process indices in decreasing order. With $s=\operatorname{sign}(t_k)$, adding $n|t_k|$ gives
$$
 W+n|t_k|=(sn+9p-10q)t_k-10p t_{k-1}.
$$
For $k\ge2$, $10^{k-1}t_k$ is an integer coprime to ten, by the recurrence. The smaller indices have denominator dividing $10^{k-2}$. An integral total therefore requires $sn+9p\equiv0\pmod {10}$. The new state is
$$
 ((sn+9p)/10-q,\ p).
$$
Keep every such transition for $n\in S$ with $W+n|t_k|\le M$. At $k=1$ the final totals are $9p-10q+n$ with $n\in S$. All lower-index choices are independent of how the state was reached. The only omitted sums already exceed the bound or cannot have an integral completion. The program precomputes the least member of $S$ in each class modulo 19 by taking fewer than 19 copies of 90 and 100 each. All larger members in the class are obtained by adding 19s.

At $M=340$ the computation uses $K=894$, at most 80635 simultaneous states, 276 states before the last index and 76 integral totals. The resulting set agrees exactly with $\mathcal M\cap[0,340]$. The reverse inclusion for the relaxation is also immediate since $90t_2=81$. The certificate does not assert that every accepted sum is realized by a vertex in a dissection.

The [full calculation for both types](monoids.md) extends this argument beyond 340. See [the smaller triangle](core.md) for a stronger obstruction at the same location.
