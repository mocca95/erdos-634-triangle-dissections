# A walk without parallel steps

In the [right cut](drop.md) with $d=19$, $A=0$, necessarily **$k=8$**. In fact there is a strictly decreasing walk from $U$ to $YO$, and every strictly decreasing walk has the special form
$$
 C^2 J C^8,\qquad C=-19z^2,\quad J=19z.
$$
This does not prove that the case $k=8$ can occur.

## The length of a parallel wall

Call a true vertex reachable if a whole-edge walk from $U$ to it stays at positive nonincreasing gap from $YO$ and uses **fewer than ten** steps of vector $C$. At a reachable vertex any strictly decreasing whole edge can be followed by a continuation to $YO$ using [the projection walk](projection.md). Thus by [the right cut](drop.md) its vector is one of
$$
 C,\quad J,\quad R=-90z^2.
$$
Every completed walk uses exactly ten $C$ steps and $m=9-k$ steps in $\{J,R\}$ altogether. Here parallel steps are allowed. Earlier parallel moves, even with reversals, do not change the calculation. The angular bound only uses the nonnegative decreases summing to the original gap and the local fan between consecutive whole rays.

Take any maximal straight segment of tile edges parallel to $YO$ containing a reachable vertex. It is at positive gap, with two banks of whole edges. **Every breakpoint on either bank is reachable.** The given vertex is a breakpoint of at least one bank, since two edges cannot both straddle a true vertex on this line. Follow that bank to a common end, then the desired bank to the desired point.

All edges of the bank facing $YO$ have length $c=100$. Indeed either of the other lengths would supply a strict $c$ edge, which is not on the list. Read a $c$ edge from its lower to its upper endpoint in the direction $-w$. Its two strict edges to the opposite vertex must be $J$ from the lower endpoint and $R$ from the upper. This is the unique pairing with the required lengths and difference $J-R=-100w$. Thus consecutive $c$ edges supply at their junction the rays $R,J$ making angle $\gamma$ in the outward half-plane. Every ray strictly between them would also be strictly decreasing, impossible by the list of directions. A single $\gamma$ corner fills the angle. Its side on $J$ must have length 19, as a length 90 in this direction is forbidden. Thus it matches both supplied edges and joins their tips by a whole $c$ parallel to $YO$.

Consequently $M$ consecutive edges on the outward bank give $M-1$ consecutive whole edges at gap smaller by $17.1$. The tips are reachable, since these steps use no $C$ and cannot reach gap zero while a $C$ is still owed. This is the reason for the restriction in the definition of reachability. If $M>1$, extend the new segment maximally and repeat. Starting at the original wall, we can make at least $M$ drops in $\{J,R\}$, using parallel moves on each new wall as required to reach a suitable outward edge. At the final single edge just take either strict drop to its tip. Complete this walk to $YO$. Hence $M\le m\le8$.

For $1\le M\le8$, a partition of $100M$ by the three lengths uses $c$ alone. The number of 19s is a multiple of ten. After removing any 100s, a nonzero remainder would give $10r=19u+9v$ for $1\le r\le8$, where $u,v$ count tens of 19s and individual 90s. Reduction modulo nine requires $u\ge r$, impossible. Thus the two banks agree at every breakpoint.

## Forcing the ten drops

At a reachable vertex without a strict whole edge the half-plane argument of [the projection walk](projection.md) would give a straddling edge parallel to $YO$. This contradicts the preceding bank agreement. Starting at $U$, take strictly decreasing whole steps until the tenth $C$, which must occur by finiteness and the completed-walk counts. Complete the walk arbitrarily if necessary.

Use the word of [the right cut](drop.md). Immediately after the tenth $C$ its label must already belong to $\langle q_0\rangle$, since all remaining steps contribute powers of $q_0$ alone. Up to that moment the initial word $p_0q_0^{-k}p_0^7$ has acquired ten letters $p_0$ and at most $9-k$ letters $q_0^{-1}$, with $R$ contributing nothing. The initial $p_0$ cannot be removed unless the intervening $q_0^{-k}$ disappears. All negative $q_0$ letters must therefore be present and merge to a ninth power. In particular all $9-k$ remaining strict drops were $J$ steps taken before the tenth $C$. No $R$ occurred and the walk has ended on $YO$. The special-walk argument in [the right cut](drop.md) now gives $k=8$ and the asserted order.

As an immediate strengthening, at any vertex along this strict path before its end **every** strictly decreasing whole edge has the prescribed next vector. Otherwise choosing it and continuing strictly through the tenth $C$ would contradict the forced order.
