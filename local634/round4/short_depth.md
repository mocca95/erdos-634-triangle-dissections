# Short depth layers of the 1881-piece trapezoid

This is a supplementary computational observation. Use the trapezoid and the all-19 upper word of [the preceding note](trapezoid.md), with transition point $T$. Let $D$ be vertical distance below its upper line divided by $\sin\alpha$. Consider two lists of levels
$$
 D=19i\quad(1\le i\le8),\qquad
 D=(190/9)i\quad(1\le i\le7).
$$
**Claim.** One list has no true vertices anywhere. The other has a single vertex per level of an initial nonempty prefix, and no vertices after that prefix. All these vertices are on a straight run of sides of length 19 from $T$. No horizontal tile side can occur at any listed level. This does not exclude such a tiling.

## Arithmetic check

Use the [upward whole-edge walk](projection.md), now to the upper side of the trapezoid. A lower corner or leg vertex has an upward edge. From the interior of the lower side one can use the side to reach a corner if necessary. At an interior vertex without any whole upward step the true corners together fill precisely the lower half-plane, so one can proceed along whole horizontal steps until an ascent is possible. Finiteness ensures termination. The ascent may be started with any chosen upward edge.

With $W=\exp(i\alpha)$ write each step up to sign as $nW^j$ and put $t_j=\sin(j\alpha)/\sin\alpha$. The [turn estimate](monoids.md) gives $|j|\le28D/19$, since the two top angle counts are $(2,1)$ at each upper corner and hence still within $(6,2)$. In detail, the absolute integer change of index through a fan is at most 6, $|d|\le14|t_d|$ for $|d|\le6$, and $|t_{j-k}|\le|t_j|+|t_k|$. Sum to the final axis zero. Thus for $D\le152$ a necessary condition is
$$
 D=\sum_{k=1}^{224}n_k|t_k|,\qquad n_k\in S=\langle 19,81,90\rangle_{\mathbb N_0}.
$$
For each listed level the pairs $(|j|,n)$ that can occur as individual nonhorizontal terms of these sums are, respectively,
$$
 \{(1,19),(3,81)\},\qquad \{(2,19),(3,90)\}.
$$
Each term drops exactly one level within its list.

To reproduce the test run `python3 -B short_depth.py`. The [program](short_depth.py) uses the integer-state recurrence of the linked proof with a denominator of nine permitted in the total. Before processing $k$ a state $(p,q)$ represents the higher-index sum $9(pt_{k+1}-qt_k)$. Add $n|t_k|$ with $s=\operatorname{sgn}(t_k)$ to obtain the new state
$$
 ((sn+10p)/9-q,p).
$$
For $k\ge3$ require $9\mid sn+10p$. This is necessary because $9^{k-1}t_k$ is an integer prime to nine and every lower denominator divides $9^{k-2}$. The final two indices give $9D=19p-90q+10n_2+9n_1$. All sums are nonnegative, so discarding prefixes over 152 is safe. Each state carries the union of possible individual terms on paths to that state. All later transitions depend only on the state, so this union suffices. The resulting maximum state count is 93100 with 63 before index two.

## Local descent

At the top, within each run of 19s, adjacent angles $\alpha,\gamma$ leave precisely $\beta$. All rays there directed into the trapezoid thus have absolute index 1 or 2 and lengths 81 or 90. The same holds at both corners, by their terminal $C_1$ and first or last top tile. At $T$ the top angles are both $\alpha$, leaving $\alpha+\beta$. Reflect if necessary so the inserted $\alpha$ is beside the left top tile. Its two rays point along $-W,-W^2$. The inserted $\beta$ uses $-W^2,W^{-1}$. Hence exactly one eligible downward edge leaves the top, a 19 from this inserted $\alpha$. It selects which list is nonempty.

At each step where this ray has continued for $i$ short sides the opposite bank straddles the last endpoint. Indeed the facing edge at $T$ has length 81 or 90, while $19i$ for $i\le8$ can only be covered by $i$ edges of length 19. The arriving short edge ends in $\gamma$, leaving $\alpha+\beta$ beside that flat angle. If the run is along $-W$ the other ray of the arriving triangle is $W^{-1}$ and the intermediate ray in the remaining gap has absolute index 2. If the run is along $-W^2$ the other ray is $W^4$ and the intermediate ray has absolute index 1 or 5. Thus the only possible downward edge of the corresponding arithmetic list at this vertex is a continuation along the run, again length 19. Its initial corner must be $\alpha$ since only $\alpha,\beta$ are available, so it has the same orientation as the preceding tile.

For precision, proceed by induction over either list. From the previous level there is at most one possible downward edge to the level under consideration, as just shown, including the initial case from the top. A horizontal side at this new level would imply a horizontal side there with a triangle on its upper bank, by interior coverage. The two other sides of that triangle would both descend from the previous level by the arithmetic test, a contradiction. Every vertex on this level must therefore begin its upward walk with a strict edge. This gives exactly the assertion, including the absence of all subsequent levels once a level is missing.
