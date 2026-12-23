# Prime cubes and the limit of signed counting

**Corollary.** For a prime $p\equiv19\pmod {24}$, any congruent dissection realizing $p^3$ requires at least
$$
 \frac{9p^2-26p+21}{4}
$$
distinct interior T-junctions and, in each of the three side directions, an ordinary grid containing at least $(p-1)^2/4$ tiles. The grids can be taken pairwise tile-disjoint.

Indeed [Paliy's reduction as used here](../geometry.md#application-to-the-original-question) leaves only the rows of [the grid theorem](grids.md) with $t=b=p$, $e=(p-1)/2$, $f=e+1$. That theorem gives the grids. The [T-junction bound](junctions.md) increases with $D$ since $3f-p>0$. Substituting $D=e$ gives the displayed expression. This corollary depends on the external reduction, whereas the geometric theorems for the specified shapes are independent of it.

## A finite obstruction to the counting strategy

We can saturate the junction bound for each of the two shapes at $p=19$ in the following relaxation. Record tiles by their orientation and sign, exterior edges by length and direction, and internal blocks by their two lists of lengths, direction and signs. Require that every edge is accounted for, with multiplicities. Forget positions and compatibility at the vertices. Even retaining eight distinct undirected edge directions this permits the following records. They are **not tilings**.

Use $w$ from [the oriented lists](../current.md) and the sign of a directed edge from [the junction argument](junctions.md). All edges in direction $\pm w^i$ have index $i$. Use $U_i$ for the orientation with $c$ at $i$, $a$ at $i+3$ and $V_i$ for their interchange. The $b$ index for $U_i,V_i$ is respectively $i+2,i+1$ in theta and $i+1,i+2$ in double angle. Each orientation permits both signs on $c$ by a half-turn. Take the following nonnegative excesses on $c$.

| $i$ | −3 | −2 | −1 | 0 | 1 |
|---|---:|---:|---:|---:|---:|
| $U_i$ | 45 | 40 | 90 | 0 | 0 |
| $V_i$ | 50 | 55 | 81 | 0 | 0 |

Add 325 pairs of opposite signs at each entry except $V_1$, where we add 324 pairs. This gives $361+2\cdot3249=6859$ tiles. On each exterior side take 19 edges of length $c$, the rest of length $b$. With indices in increasing order from $-3$ to $2$ take $5,5,8,4,4,9$ blocks respectively of ten negative $a$ against nine positive $c$. With indices from $-2$ to $0$ take $5,1,5$ blocks respectively of $D$ positive $b$ against one negative $a$ and one negative $c$. Both kinds have no intermediate common endpoint by the length tests. The remaining edges pair by equal length and direction index with opposite signs in 9736 whole matches. The total is $35\cdot17+11D$ junctions, the respective lower bounds 705 and 694.

The [exact check](counts.py) verifies the supply of both signs by length and index, the whole matches and all possible exterior count triples with at least $D$ occurrences of $c$. Here are the numerical implications of Theorem 1 for the distance $jH$ to a compulsory grid of scale $D$.

| Shape and side | Maximum number $m$ of $c$ edges | Upper bound on $j$ |
|---|---:|---:|
| Theta base | 26 | 6 |
| Theta leg | 28 | 8 |
| Double-angle base | 39 | 20 |
| Double-angle leg | 28 | 9 |

The additional checks of purity through $e=40$ are regressions only. The proof for all $e$ is in the grid theorem. Neither these records nor the equality of signed counts addresses how to embed a block in the plane. In particular we do not claim that the records meet the component or vertex restrictions of a tiling.
