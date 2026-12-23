# Completing the integer-height filter

For the long bottom of [the six-layer polygon](rows.md) the only integral height still lacking a finite list for $d$ is 171. Here the two corner heights are $171,1881$ and the sum of the side gaps $d+D$ is $55.1$. The decimal in this note is exact.

**Claim.** Necessarily $d\in\{0,17.1,19,36.1,38,55.1\}$. This gives at most $9\cdot3+6=33$ translations with integral height, counting the nine other rows of [the preceding result](rows.md). No integrality of $d,D$ is assumed.

Add the coefficients of the two descending walks from the corners toward $XO,YO$ respectively. The [verifier](ninth.py) uses the bound $K=145$ from [the walk](projection.md). It counts coefficient vectors by the exact divisibility test down to index 3, since the total is in tenths. At indices 1 and 2, both remaining coefficients must be at most 62 since $|t_1|=1,|t_2|=0.9$. There are exactly six vectors, exhausted by the distinct witnesses
$$
 (n_1,n_2,n_3)=(19(2-i),19(1-j),100i+90j),
 \qquad 0\le i\le2,\quad 0\le j\le1,
$$
with higher coefficients zero. This counts sums of lengths, so it remains necessary to consider, for example, ten lengths 19 in a coefficient of 190.

Resolve each coefficient into all possible edge counts and distribute those edges between the two walks. For each strict drop of length $n$ and absolute index $k=1,2,3$ the two possibilities for $1000\Delta y/n$ are respectively
$$
 (0,900),\quad(1000,-190),\quad(-900,1071).
$$
Indeed the decreases toward $XO$ at index two have directions $-w,z^3$, with $w=1/z$. The other two indices are in [the cut table](cuts.md). Reflection gives the same changes in $y$ for $YO$. Parallel whole edges have integral changes. Both initial and terminal $y$ coordinates are integers, the latter by the boundary partitions. Retain the sum of drops toward $XO$ and the two changes in $1000y$ modulo 1000. The [six calculations](ninth.txt) leave just the stated possibilities when both residues vanish. All checks concern necessary conditions only.
