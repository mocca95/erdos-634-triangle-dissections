# Repeated directions in a five-index arrangement

Work at 6859, in either family. Suppose **all owners are incident to the root and exactly five lower indices occur**, with the notation of [the component argument](theta/README.md). Count a run as a maximal consecutive string of steps with the same exponent on a directed path.

**Proposition (computer assisted).** Some path must have at least two more runs than the number of different directions it uses. This permits returning twice to one direction, or once each to two directions. It does not exclude arbitrary five-index arrangements.

## Reduction to three short words

As in §§2,5 of the component argument the support consists of five consecutive indices $m,\ldots,m+4$, the positive integers $J_j$ sum to 19, and the step counts follow from $\rho_j=19\,\mathbf1_{j\ge-1}-\sum_{k<j}J_k$. Each exterior side needs a long edge, so $m\le-1$ and $m+7\ge1$. Thus $-6\le m\le-1$. There are no cycles. In the semicircle proof in §6, indices in $[-6,3]$ now differ from the two reference indices of the same hand and class by at most six. Hence all the steps lie in an angular range of width less than $\pi/2+4\beta<\pi$.

An A step at lower index $j$ has exponent $j+2$ and belongs to class $j+2$ modulo three, a B step has exponent $j+1$ and class $j$. Within a class the exponent determines the hand and lower index. In the following table the entries are the possible changes of exponent from one step to the next. We need only inclusion.

| Hands | Theta | Double angle |
|---|---|---|
| A to A | 0,3 | 0,−3 |
| B to B | 0,−3 | 0,3 |
| A to B | 1,−2 | 1,−2 |
| B to A | −1,2 | −1,2 |

To obtain the table place the three true corners in a straight sector in any of their six orders. Going counterclockwise the exponent changes through $\alpha,\beta,\gamma$ are $2,-3,1$ in theta and $1,-3,2$ in double angle. The incoming exponent is that of the $b$ ray of the $\gamma$ corner, the outgoing one that of the $\alpha$ corner. In theta for A take the initial ray at $\gamma$ and the final one at $\alpha$, for B the other rays. In double angle interchange A and B. These are precisely the phase-zero conventions of the earlier path proof. At the common sink all three incoming hands agree.

## Integer enumeration

[short.cpp](short.cpp) loops over the six placements and compositions into five positive parts. It drops negative hand counts and missing paths. Each path is generated from its prescribed source. Choose any available direction allowed by the table and consume a positive number of its steps. Using fewer than all that remain commits to one further run of that direction. There is a budget of one such choice **per path**, resetting for each path. When there is only one active direction its length must be consumed in full. This covers the negation of the proposition. Every intermediate endpoint must be in the closed triangle by convexity, the last point strictly inside.

Use the coordinates of [the area test](paths.md), multiplied by $D^5$. Directions have indices from $-5$ to 5. Their integer coordinates follow from $d_{j+1}+d_{j-1}=-(19-D)d_j/D$. Let $a_i$ be the sum of determinants of successive vertices on path $i$ and $T$ the determinant of the ordered triangle $C_0,C_1,C_2$ (twice signed coordinate area). By the area test we need
$$
 a_i-a_{i-1}=T\left(\sum_{j\equiv i\ (3)}J_j\right)/19-\det(C_{i-1},C_i).
$$
Hence we group words by the last hand and by $a_i$ minus the cumulative right side for indices 1 through $i$. Only triples with the same key can work. Finally for every supporting line, identified by exponent $j$ and $\det(d_j,P)$ at any point $P$ of the line, sum the run lengths in steps and subtract the target length in steps if exterior. This must be divisible by $D$ by signed length cancellation. We may omit additional requirements such as checking intersections or independently checking that the endpoints coincide, since we are proving an exclusion.

All signed integer operations fit in 64 bits. In scaled units the components of an individual step have absolute value at most $2\cdot10^5$ by the sine rule in the oblique basis. Points in the target have coordinates at most $190\cdot10^5$, and even testing a rejected 361-step displacement uses coordinates below $10^8$. Thus a tested determinant has magnitude below $2\cdot10^{16}$. Accumulated determinants use only points inside, at most eleven runs per path and two area offsets, well within $2^{63}-1$. There are at most four distinct directions per path (two possible hands, each with at most two indices in its class). Even allowing all orderings, the number of words is at most $4!+(5!/2)361=21684$ since a repeated direction has at most 361 ways to split its total. Thus the counters are bounded by $6\binom{18}{4}(21684)^3<2^{63}$.

| Family | Profiles reaching path generation | Triples before the line test | Remaining |
|---|---:|---:|---:|
| Theta | 13240 | 21302 | 0 |
| Double angle | 13240 | 15878 | 0 |

This proves the conditional proposition. With no bound on returns the program gives no decision. Already the two [area examples](paths.md) show that eliminating the separate line tests would admit paths.
