# The walk also has a bounded tangential displacement

For the double-angle triangle with sides $3249,3249,3610$ and tile $81,19,90$, every integral normalized distance $D\le348$ at a true tile vertex lies in $\langle 19,81,90\rangle$. In particular 331 is impossible in both 6859-tile families. This improves the [independent projection test](monoids.md), whose double-angle sums admit 331.

## The second component of the state

For a fixed target side take the first axis parallel to it and take the positive second direction toward it. Along the decreasing walk let a step have exponent $j$ relative to the first axis. Thus it has direction $\exp(ij\delta)$ up to sign, where $2\cos\delta=10/9$. For a strict decrease that sign is $\operatorname{sgn}(t_j)$ with $t_j=\sin(j\delta)/\sin\delta$. Its first coordinate change is $n\operatorname{sgn}(t_j)\cos(j\delta)$ for length $n$.

Group all steps by $k=|j|>0$, summing lengths to $n_k$. For an integral total, let $(p,q)$ be the transfer state before taking the final coefficient $n_1$. Then
$$
 9p=\sum_{k\ge1} n_k\operatorname{sgn}(t_k)t_{k-1}
    = D\cos\delta-
      \sum_{k\ge1} n_k\operatorname{sgn}(t_k)\cos(k\delta).
$$
Indeed, a contribution at index $k\ge2$ enters the first state coordinate as $n_k\operatorname{sgn}(t_k)/9$. The successive multipliers to index one satisfy the same recurrence as $t_j$, beginning $1,10/9$, giving $t_{k-1}$. The term for $k=1$ is zero. The second equality is the sine subtraction identity.

Split the walk into maximal consecutive blocks of positive exponents and of negative exponents. Zero exponents break blocks and contribute nothing to the formula. The final sum on any one block is its actual displacement parallel to the side, up to a single overall sign. Its absolute value is therefore at most the diameter 3610.

## How many large exponents can occur?

Call a block high if it contains $|j|\ge16$. At a junction of consecutive decreasing steps with exponents $i,j$, the incoming ray must be reversed to read both rays at the vertex. If the intervening fan contains $a$ copies of $\delta$ after expansion and $b$ copies of $\pi-3\delta$, we have
$$
 j-i=a-3b,\qquad (-1)^b=-\operatorname{sgn}(t_i)\operatorname{sgn}(t_j),
 \qquad 0\le a\le6,\quad 0\le b\le2.
$$
This uses the counterclockwise fan including a flat sector if necessary. It follows by uniqueness of the direction up to the integral exponent and sign. In particular $|i-j|\le6$, and if $|i-j|\ge4$ then $b$ is even and $t_i,t_j$ have opposite signs.

Except possibly at the very start, a sign block begins with $|j|\le6$. It ends with $|j|\le6$ in all cases by the final wall ray. Passing within a block from $|j|\le6$ to $|j|\ge16$, or conversely, requires an index from each of
$$
 [4,6],\qquad[7,9],\qquad[10,12],\qquad[13,15].
$$
Indeed the signs of $t_k$ for $1\le k\le18$ alternate in groups of three. Skipping any displayed group with a jump of length at most six requires equal signs on both sides, contradicting the preceding condition on jumps of length at least four.

Such a passage consumes more than $34.6$ of the total distance, by summing the minima of $19|t_k|$ over the four groups. The entrance and exit estimates count disjoint steps, since all four groups lie below 16. Thus $r\ge1$ high blocks cost more than $34.6(2r-1)$, giving $r\le5$ for $D\le348$. For $1\le k\le15$ one has $|t_k|>0.23$. Hence the total length of all steps in low blocks is at most $348/0.23$. The state identity now gives
$$
 9|p|\le348+5\cdot3610+348/0.23<9\cdot2300.
$$

## Computation

The [verifier](tangent.py) checks the finite sine inequalities by the exact recurrence. It calls [the same filter](projection_filter.c) with the option `-DTANGENT`, retaining the smallest $|p|$ for each terminal total $10p-9q$. The last step takes minima over additions of elements of $S$. The state compression preserves $p$ at each merger, with any necessary compensation in the remaining lengths. At the final merger $n_1$ can absorb the compensation without changing $p$. Earlier mergers can reproduce exactly the next pair and therefore the eventual $p$. Consequently the reported minima are lower bounds on what is required for actual walks.

Running `python3 -B tangent.py` lists all additional totals admitted through 348 and their required $|p|$. Each exceeds the geometric bound.

```
282 13110
301 13100
303 3639
310 3857
320 13090
322 3629
329 3847
331 19010
339 13080
341 3619
348 3837
```
