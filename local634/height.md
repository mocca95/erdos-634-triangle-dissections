# Height from a single projected owner factor

Take the central theta setting of the terminal-side argument, with $f=e+1$, $L=b=e+f$, $e\ge2$. All lower indices here are in $[-3,0]$. Measure height in the second coordinate of the basis $fz,-fw^2$. In particular the horizontal direction has exponent $-1$. Consider the entire root branch of the owner $H$ of index $-1$. Let $D$ be any strict descendant of $H$ with no lower index $-1$. It may have arbitrary siblings, descendants, or both indices $-3,0$ in one owner.

**Proposition.** If the phase arrows of $D$ use the transition $e\leftrightarrow e+1$ at any index, the height span of the entire branch of $H$ is at least $e^2 f$. This holds in particular if any current $J_j^D$ is nonzero, or if $D$ is terminal. Identity signs are not needed for this implication.

Project the free product of cyclic factors of order $L$ to the factor of $D$ alone. The attachment of $D$ projects to zero, since the path in the incidence tree from the root to this attachment does not yet use its factor. Every exterior vertex projects to zero since it lies on a whole side owned by a root owner. Any true vertex of nonzero projection belongs to the branch of $H$, as does each tile with a true corner there. Indeed the unique reduced path to such a vertex uses the coset for $D$, which lies in this branch.

Every whole edge whose projected endpoints differ is necessarily an axial edge of $D$. Its projected change is $\pm1$. Such an edge changes height in absolute value by at least $e^2f/L$. To see this, one coordinate unit of length $f$ in the possible axis directions $j=-3,-2,0,1,3$ changes height by
$$
 \frac{ef}{L},\quad\frac{f^2}{L},\quad\frac{f^2}{L},\quad
 \frac{ef}{L},\quad\frac{ef}{L}(2-e^2/f^2)
$$
respectively. These are the absolute ratios $|\sin((j+1)\delta)/\sin(3\delta)|$, using $w=\exp(-i\delta)$ and $2\cos\delta=e/f$. Each axial edge has length $ef$ or $f^2$.

At any true vertex of nonzero projection one can proceed strictly upwards along a whole tile edge, possibly after first moving horizontally with unchanged projection. Indeed an interior full vertex has an upward and a downward ray since every true sector angle is strictly less than $\pi$. At a T junction the true sectors fill the half-plane opposite the straddling edge. Both bounding rays of that fan are actual whole edges starting at the junction, so one goes up and the other down if the supporting line is nonhorizontal. This argument uses no partial step on the straddler.

For a horizontal T, all true endpoints on the entire maximal connected interval of horizontal edges have equal projection. Each whole horizontal edge has zero change, since no axis of $D$ is horizontal. Along each block both banks give this same constant and consecutive blocks agree at their endpoints. Move to an interval endpoint. It is still of nonzero projection and therefore not exterior. It cannot be straddled horizontally by maximality, so the preceding arguments provide both directions. The horizontal move is within the branch of $H$ because all whole horizontal edges on this interval have nonzero-projection endpoints.

Thus from any such vertex one can ascend until reaching projection zero, by finiteness of the set of whole-edge endpoints and strict ascent after each optional horizontal move. One can likewise descend. If a whole axial edge goes between phases $e,e+1$, descend from its lower endpoint and ascend from its higher. Both phases have distance $e$ from zero. The complete height gain between the two stopping points is therefore at least
$$
 (2e+1)e^2f/L=e^2f.
$$

Finally $P_e-Q_{e+1}=J_j^D$ at each index, so a nonzero current forces such a transition. At a terminal owner with zero current at an occupied index the opposite pairing away from zero and phase recurrence make all departure counts at that index equal and positive, again giving the transition. $\square$

The argument does not guarantee a central transition for a nonterminal owner with all currents zero. Owners of index $-1$ have a horizontal axis and cannot be substituted for $D$.
