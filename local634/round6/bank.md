# Horizontal banks at nonintegral heights

Use the long-bottom configuration and [signed position calculation](positions.md), with the ordinary filling of the trapezoid. Suppose the height $h$ is **not an integer**.

**Proposition.** There are forty necessary cases. The first twenty are
$$
 h=17.1i,\qquad 1\le i\le9,\qquad
 d\in\{190-19i,209-19i\},
$$
with two additional possibilities $d=81,100$ at $i=1$. Here $D=209-d-0.9h$. The bank below the horizontal interval containing the bottom of the trapezoid consists solely of edges of length 100, every one having $\alpha$ on the left and $\beta$ on the right. At every junction the intermediate triangle matches both sides. The same description holds on each successive horizontal interval supplied at positive height by these matches, including its maximal extensions.

The other twenty cases are obtained by interchanging $d,D$ and reversing the two angles on every lower 100. This is an involution of the numerical list. It does not identify the two physical placements: reflecting the polygon places the vertical side at its other end.

In either group, if the first lower bank contains $m$ such edges then $m\ge17$. Its matched triangles supply $m-1$ consecutive horizontal 100s at height $h-17.1$, with the new left endpoint shifted by 19 in the first group or 96.39 in the second, both to the right. At each subsequent step extend the new segment maximally if it is above the base and repeat. At least $m-i$ consecutive whole 100s are supplied on the exterior base.

## Allowed strict steps after partial walks

For each placement take all lists of signed coefficients of the descent to $XY$ given by the position calculation. A list records the total length at each nonzero exponent $j$ in the $w^j$ convention. The sign of the physical direction is fixed by descent. Use $S=\langle19,90,100\rangle$.

For a prescribed descending step of length $n$ at exponent $j$, retain those lists whose coefficient at $j$ minus $n$ belongs to $S$, and subtract $n$ there. Call this operation consumption. A necessary condition for a step is that consumption leaves at least one list.

Start on the horizontal line of tile edges containing the trapezoid bottom. Its left trapezoid corner is a breakpoint of the upper bank. Every breakpoint on either bank of this maximal line is reachable by horizontal whole steps, by going along one bank to a common end and back on the desired bank. Thus **each** downward side starting there must pass the test for the original lists. We test separate choices separately, since they may occur on different walks. If a prescribed descent reaches another horizontal line, apply this rule to every breakpoint of its maximal interval using the residual lists. In every case the chosen prefix can be completed by the [projection walk](../round4/projection.md). Horizontal steps do not change any of these coefficients.

## Local tests

Read the lower bank from left to right. A letter specifies length and angle order:
$$
 A=(90;\gamma,\beta),\qquad B=(19;\alpha,\gamma),\qquad C=(100;\alpha,\beta).
$$
Use lower-case letters for reversals. The downward sides at the left and right endpoints must both pass the strict-step test. Their pairs $(j,n)$ are
$$
\begin{array}{c|cc}
 &\text{left}&\text{right}\\\hline
 A&(-1,19)&(-3,100)\\
 B&(-2,100)&(1,90)\\
 C&(-2,19)&(-3,90)
\end{array}
$$
For the reversal exchange the columns and negate both exponents.

At an interior junction in this bank the lower half-plane has only true corners. Enumerate all ordered fans from $-1$ to $1$ counterclockwise, trying both hands for every corner. The angle counts are $(3,2)$ in $\alpha,\beta$, with $\gamma=(2,1)$. Test every downward side, including those of intermediate triangles. The first and last triangles must correspond to allowed letters.

There are two further tests.

1. If an intermediate triangle has its other two vertices at equal height, it supplies a horizontal side on the upper bank of a lower interval. Use consumption on its first incident side to reach that interval. If its height is positive, repeat the tests there as described below. An interval on $XY$ passes without further testing.
2. At a junction mark each of the two neighboring bank letters for which the opposite side along its slant has a different length. For any three consecutive bank letters it is impossible to have the middle one marked at both junctions. Indeed the slant's opposite bank starts there, and cannot end an edge at the tip of this triangle if its first length differs. Each of 19, 90, 100 has only its trivial partition by these lengths. Thus the tip would be straddled on two distinct lines. The two incident sides at the tip lie at an angle strictly between zero and $\pi$, and the two straddlers would cross.

For the initial interval require some triple of allowed consecutive letters, since its length is at least 1501. At a recursive call require at least one allowed letter. If every allowed letter has the same length and the supplied upper side has a different length, also require a triple. Indeed one or two lower lengths of that common size would force an identical upper partition, by purity of $19j,90j,100j$ for $j=1,2$. When searching for a triple, try all pairs of admitted junctions sharing their middle letter and reject those marking the middle letter twice. These are necessary tests only. In particular there is no assumption that two neighboring individually admissible fans can be realized together.

## Exact verification

[bank.py](bank.py) uses the signed coefficient lists and the rational corner enumeration in [turned.py](../round3/turned.py). The recursion only calls strictly smaller heights. An intermediate side is horizontal exactly when the two lower endpoint drops are equal, and its length is 209 minus the two incident lengths. The output is
```
nonintegral 4088 at least one letter 1412 triple 40 per order 20
```
The verifier compares the survivors with exactly the two groups in the proposition. For every survivor it checks through all positive heights that the only letter is $C$ (respectively its reversal), and the unique admitted junction uses a single intermediate triangle matched on both sides. In the $C$ orientation the common drop is $90|t_3|=19|t_2|=17.1$. The first opposite vertex is obtained by adding $-19z^2=19-17.1z$. In the other order it is obtained by adding $-90w^3=96.39-17.1z$. This proves both displacements.

Finally the initial upper bank contains the 1501 units of whole horizontal edges supplied by the grid. Thus $100m-1501\in S$. The only smaller candidate with $m<17$ gives 99, which is not in $S$. At later stages the next maximal lower bank covers at least the supplied length and consists entirely of 100s, losing at most one edge per step. Hence every intermediate row used in the verification is nonempty.
