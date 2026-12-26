# Nested attachments force many indices

Tony Montero Canete · 26 December 2026 · [Erdős 634](https://erdosproblemaday.com/problem/634)

Use the [tree and direction conventions](../../round10/positions/depth.md) for a putative realization of 6859. On a single root-to-leaf path choose any $n$ attachments of cyclic distance nine, that is, coordinate 9 or 10 in their respective parent owners. Count the number of occupied lower indices in each of these $n$ parents, adding across owners even if the same index occurs in different owners.

**Theorem.** The sum is at least the following number. Other links may be present at arbitrary distances. There is no bound assumed on the global direction span.

| $n$ | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|
| Double angle | 7 | 17 | 27 | 37 |
| Theta | 10 | 22 | 35 | 47 |

In particular if all attachments have distance nine, the [concentration theorem](README.md) and its [strengthening](rounding.md) apply as soon as every nonterminal owner has at most three indices in double angle or four in theta. Indeed no two attachments can then be nested.

## Proof

Use short-side units. Write $D=9$ in double angle and $D=10$ in theta, $L=19-D$, $2\cos\delta=L/D$. The side lengths opposite coordinates $i=-1,0,1$ are $19a_i$ with $a_{-1}=a_1=D$, $a_0=L$. Let $\phi$ be the directed angle from $d_j$ to $d_{j+1}$, so $\cos\phi=-L/(2D)$ and $|\sin\phi|=\sin\delta$. The directions are indexed consecutively by these exponents.

An owner with $k$ occupied lower indices has $k+1$ axes, at exponents $j,j+3,\ldots,j+3k$. This follows from connectivity by axial blocks. For each of the selected ancestors define the lower-bound cost
$$
 c_D(k)=\frac{81}{361L}
 \min_{\theta\in\mathbb R}
 \sum_{i=-1}^1 a_i\min_{0\le q\le k}
 \frac{|\sin(\theta+(3q-i)\phi)|}{\sin\delta}.
$$
Here $q$ is integral. We allow arbitrary rotations separately in each factor. For the actual orientation take $\theta=j\phi$. By the [three side distances proof, §3](../../round10/positions/depth.md#3-distances-to-the-three-sides), all vertices of the final terminal owner have barycentric coordinates bounded below componentwise by the losses in the ancestors. More explicitly, on a descending edge walk for coordinate $i$ to a corner, the selected ancestor must contribute at least nine axial steps to reset that factor to zero. A step has length at least $9D/19$, and the absolute change per unit length is $a_i$ times the indicated sine ratio divided by $19DL$. Distinct ancestors pay on disjoint steps. Summing the resulting three lower bounds gives at least $\sum c_D(k)$.

Three simultaneous lower bounds on barycentric coordinates with sum $s$ leave a triangle of linear scale $1-s$. Its diameter is $190(1-s)$. On the other hand the [terminal chord](../../round10/positions/depth.md#3-distances-to-the-three-sides) joins two vertices of the terminal owner and has length at least $(172D/19)\cos(\beta/2)$ by projection on its bisector, with $\cos\beta=\cos(3\phi)$. Consequently
$$
 \sum c_D(k)+\frac{172D}{3610}\sqrt{(1+\cos(3\phi))/2}\le1.       \tag{1}
$$

To evaluate a cost, partition the circle at all angles where any sine vanishes. Between consecutive cuts each absolute sine is concave, since its second derivative is its negative. A pointwise minimum of concave functions is concave, as is a nonnegative linear combination. The minimum occurs at a cut, so only $\theta=(a-3b)\phi$ modulo $\pi$ with integers $a=-1,0,1$ and $0\le b\le k$ need be tested. The ratios $\sin(j\phi)/\sin\phi$ have initial values $0,1$ and recurrence $u_{j+2}=-(L/D)u_{j+1}-u_j$. All these tests use rational arithmetic.

The [finite check](depth.py) minimizes $\sum c_D(k)$ over $n$ positive widths of prescribed sum by separating the first width and using the same calculation on the remainder. For each entry it checks that every smaller possible sum violates (1), squaring only after checking the sign. Run `python3 -B local634/round12/grid/depth.py` from the repository root. Passing this necessary test gives no construction.
