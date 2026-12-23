# An area test for three directed paths

Suppose all owners are incident to the root at scale $t=b$, in the [two families](theta/README.md) with $e\ge9$. Use the notation of §§2 and 5–6 there. Assume the graph has just three directed paths, without cycles, for example when all lower indices are in $[-5,2]$. Here we do **not** assume an upper bound on the number of T-junctions.

Index the directed paths by classes $i\in\mathbb Z/3$. Path $P_i$ starts at the target corner $C_i$ between the exterior sides with classes $i,i+1$, and ends at the common sink. Put $\sigma=1$ for theta and $\sigma=-1$ for double angle. For a closed polygonal walk let $A$ denote signed area, positive for counterclockwise orientation.

**Claim.** With paths concatenated in the displayed order, and with $A_*$ the target area,
$$
 \frac{\sigma}{A_*} A\big([C_{i-1},C_i]+P_i-P_{i-1}\big)
 =\frac{1}{b}\sum_{j\equiv i\ (3)} J_j .
$$

Indeed equations (2) and (5) of the cited proof still apply. The $b^3$ tiles saturate (2), so each index has $b^2 J_j$ tiles, all identity $b$ edges are positive and other $b$ edges pair internally with the same hand and index. Sum the counterclockwise tile boundaries of the residue class $i$, splitting at all breakpoints. For lines of class $i$, these tiles account for all non-$b$ contributions and no $b$ contributions. Their sum is therefore the exterior side of this class, traversed counterclockwise, minus the traversals of the identity $b$ edges parallel to any direction in the class. For the other lines the only remaining contributions are this residue's own identity $b$ edges.

On $P_i$ the A steps have exponent in class $i$ and the B steps come from tiles of class $i$. Relative to their path directions, the tile traversal factors are $-\sigma$ for A and $\sigma$ for B. Hence both kinds contribute with coefficient $\sigma$. On $P_{i-1}$ the roles switch, giving $-\sigma$, and the third path has coefficient zero. The oriented exterior side is $\sigma[C_{i-1},C_i]$. Integrating $(x\,dy-y\,dx)/2$ on the chains proves the claim without any simplicity assumption on a region boundary.

## What survives this test at 6859

There exist three actual polygonal paths satisfying this area test, hand counts, directions, endpoint and exterior length tests in **each** family. These are witnesses for a relaxation only. In units of $b$, use the basis $1,\exp(i\delta)$.

| Family | $J_{-4},\ldots,J_0$ | Common endpoint | Numerators of the three area fractions over 19 |
|---|---|---|---|
| Theta | 2,3,2,2,10 | $(45,594/5)$ | 13,2,4 |
| Double angle | 1,4,3,2,9 | $(2170/81,1160/9)$ | 13,3,3 |

The exact words are the data in [paths.py](paths.py). It checks by determinants that each path starts by following a single exterior side, then stays inside, that the paths are simple and meet only at the sink, that all terminate with hand B and that the areas, positive step counts and exterior lengths agree. This test places no tiles at their vertices.

In fact neither example comes from such a tiling. On any fixed nonexterior line the total number of identity steps must be divisible by $D$. This follows by cancellation of the other $b$ pairs, since all long lengths are divisible by $D$, all identity traversals on the line are positive and $\gcd(b,D)=1$. In theta the two different lines of exponent $-2$ carry 18 and 32 steps, and in double angle 10 and 35. Only their sums pass the divisibility test. This is an obstruction to using global area and direction totals alone. The examples give no conclusion for other path words, let alone tilings with deeper owners.
