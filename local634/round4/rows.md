# Integer heights even with fractional side gaps

In the long-bottom six-layer case of [the parallel cuts](parallel.md), assume only that $h$ is integral. Keep the notation $d+0.9h+D=209$. Then
$$
 h\in\{19,38,57,76,95,114,133,152,171,190\}.
$$
For each of the first eight heights and for 190 one must have $d\in\{0,19,38\}$. This result does not assume $d$ or $D$ integral.

## Allowing tenths in the projection calculation

At an integral height the sum $d+D$ is in tenths, and is a sum of the same kind as a single descent by adding coefficients in the projection representation. Neither summand needs to be in tenths. Use $M=233$ for all walks here. A height in tenths requires the [usual divisibility test](projection.md) at indices $k\ge3$, and none at 2 or 1. Before index 2 the accumulated sum is $10(pt_3-qt_2)$, already in tenths. Add the possible remaining contributions $0.9S+S$, with $S=\langle19,90,100\rangle$. [The verifier](rows.py) computes 191 possible tenths including zero. Testing $209-0.9h$ and the ordinary integral constraint on $h$ gives the [first list in the output](rows.txt). Heights 0, 81, 90, 100 are excluded by the base count or the parallel cuts. For $h=190$, $d+D=38$. Apply [the two-drop calculation](cuts.md) to the concatenated lists of contributions, whose exponents are individually within its bound. Each summand is a multiple of 19.

## A row at height $19j$ for $1\le j\le8$

In the integral transfer the verifier also checks an existential flag. It marks any decomposition involving a term other than $19|t_1|$ or $100|t_3|$. For each index it suffices to subtract each forbidden side length from the chosen coefficient and test membership in $S$. At other indices any nonzero coefficient sets the flag. The result is negative for each of the eight heights. Thus every strictly descending ray of a true tile corner there has one of the two indicated lengths and orientations in absolute index. Any such ray can be used to start the walk.

A maximal horizontal segment at such a height has only $a=90$ edges in its lower bank. In fact both other lengths require a descending 90 on a slant. Each $a$ has endpoints $\gamma,\beta$. Two $\gamma$ cannot meet. Two $\beta$ leave exactly $3\alpha$, necessarily three separate $\alpha$ angles. The two internal rays of these three sectors make angles $\beta+\alpha=\delta$ and $\pi-\delta$ with the horizontal. Both sides of the middle tile there must have length 19 by the descent constraint. This is impossible. At a mixed junction the unique $\alpha$ must match the two existing lengths because reversing them would give a forbidden descending ray.

Consequently the $m$ lower edges all have the same ordering and their successive opposite vertices are joined by $m-1$ ordinary $a$ edges one level down. In physical coordinates the new left endpoint differs in $x$ from the previous one by 0 if the leftmost angle is $\gamma$, or $90+0.9\cdot19=107.1$ if it is $\beta$. Indeed the first drop vector is $-19z$ or $90+19/z$, respectively.

## Following the rows to the base

Put $h=19k$ with $1\le k\le8$. Replace the polygon by the ordinary grid, giving a whole upper bank of length $1501=79\cdot19$ starting at $x=d$. Extend its line maximally. Let $A$ be the length added on the left. The full length is $90m$ by the lower bank. Thus $A$ and $90m-1501-A$ belong to $S$, with $0\le A\le d$. This forces $m\ge18$.

After each descent to a positive height extend the new segment maximally and repeat. Each step loses at most one edge. The final segment on the base consists of whole edges of length 90, so it has at most 17 edges by the [base counts](../round3/anchor.md). Hence $m\le17+k$. In total at most $17+k-m\le7$ extra length units of 90 could have been added during the intermediate extensions. At any one stage both added lengths sum to a multiple of 90 and each lies in $S$, since they complete a known bank of whole edges. For $0\le i\le7$ the only way to partition $90i$ uses 90 alone. Thus each left or right extension is separately a multiple of 90, and the next lower bank is aligned with the supplied segment.

In particular the base contains $m-k$ consecutive edges of length 90 starting at
$$
 x_* = d-A+107.1r,
$$
where $0\le r\le k$ counts the rows with $\beta$ on the left. This follows also by following the original row inside the extended rows, dropping its last edge at every step. Since $x_*$ is a base breakpoint, it is integral, forcing $d$ and then $D$ to be in tenths.

Enumerate these two gaps in tenths by the transfer above. For each $m,A,r$ in the stated ranges, the base prefix of length $x_*$ and suffix of length $3249-x_*-90(m-k)$ must together contain at least ten edges of length 100 by the cited base bound. The verifier checks all representations of both lengths. In all eight cases only $d=0,19,38$ survive, and $r=0$ in every surviving tuple. This is a necessary condition. It does not construct an extension of the rows into the target.
