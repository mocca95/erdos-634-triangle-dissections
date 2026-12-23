# A height cost for isolated terminal branches

Use the central theta conventions of [the terminal-side argument](terminal.md). The root owner $H$ has index $-1$. Measure height in the second coordinate of the basis $fz,-fw^2$. Suppose a nonidentity label of $H$ is incident to just one further owner $D$, which has no descendants. All lower indices here, including those of $D$, belong to $[-3,0]$. The following height bounds do not require a sign choice at the identity.

| Lower indices in $D$ | Minimum span in the height of $H$ |
|---|---:|
| A nonempty subset of $\{-3,0\}$ | $ef^2$ |
| $-2$ | $e^2 f$ |
| $-1$ | $Lef$ |

**Proof.** Write $N=|D|$. At each lower index the terminal phase recurrence gives $P_r=Q_r$ away from the attachment, $P_r-Q_{r+1}=J$ everywhere. Summing this arithmetic progression gives $N_j=L(P_0+Q_0)$ there. Thus exactly $M=N/L$ edges of length $b$ have the attachment label. Other $b$ edges cancel in exact pairs. On blocks with non-$b$ edges of $D$ the only possible outside edges are $b$ edges of $H$, by isolation at this label. A direction that does not occur among the $b$ edges of $H$ therefore contributes no exposed axis length, even after subdivision.

In the first row, the only potentially exposed axis is horizontal. In the coordinates $f,-fz^3$ the area of the union is $Nef/2$. Each of its $M$ remaining slants has absolute height change at most $f$, using the rises $e,f$ computed in [four.md](four.md). If $I(y)$ is the number of intervals on a generic horizontal slice, the two endpoints of each interval give actual boundary crossings. Hence
$$
 2\int I(y)\,dy\le fM.
$$
This inequality uses the sum of absolute projected lengths of the original slants, so any cancellations only strengthen it. Comparing with the area, the supremum of the width of an individual interval is at least $Nef/(fM)=eL$. A unit of width has physical length $f$ in the direction of the real unit vector (exponent 0), so it spans $f^2/L$ units in the height of $H$. This proves the first bound.

For the second row, the only potentially exposed axis is parallel to $w$. Use coordinates $-fw,fz^2$ as in [the other placements](four_more.md). The area is unchanged and the two slants again have rises $e,f$ in absolute value. A parallel interval again has supremal width at least $eL$. A unit along the first coordinate now spans $ef/L$ in the height of $H$, proving the second bound.

In the last row neither axis can be exposed. In the $H$ coordinates $(x,y)$ each remaining slant has $|\Delta(x+y)|=1$, since its coordinate changes are $\pm(-e,f)$ or $\pm(-f,e)$. Slice using the coordinates $(x+y,y)$, which preserve area. The projected variation is at most $M$, so the supremal interval length in $y$ is at least $Nef/M=Lef$.

For example, the last profile in [the phase experiment](phase_obstruction.md) has an isolated terminal child of index 0 on $H$. Its height must be at least $9\cdot10^2=900$. The entire branch is confined to height 558, since the $O$ path has 62 steps $w$ with rise 9 and all its other steps are horizontal. This branch confinement follows by the same crossing proof as in [the terminal-side argument](terminal.md), taking the union of $H$ with all its descendants. Its only nonhorizontal exposed segments come from the paths $X,O$, including the possible vertical $-w^2$ steps transferred on its axis. In particular **no shape of that isolated child** can realize this numerical profile.

## Several children through the same label

The lower bound $e^2 f$ still holds for the whole branch of $H$ if at one nonzero coordinate it meets a nonempty collection of immediate children that are all terminal. Continue to require every lower index in $[-3,0]$. If some such child has indices in $\{-3,0\}$, then the first calculation applies to it alone. Neither $-3$ nor 3 is available as a $b$ exponent anywhere. If there is no such child but there is one of index $-2$, no other owner incident to this label can supply a $b$ edge at exponent $-2$. That would require index $-3$ or $-4$. The second calculation applies. If all children at this label have index $-1$, neither axis is available from the $b$ edges of the incident owners. Use the last calculation. In each case at a nonattachment label of the selected child the only incident owner is itself, so no additional axes can be exposed there.

Thus, in the configuration of [the terminal-side argument](terminal.md), if $H$ supplies the final horizontal run and the available height is less than $e^2f$, its branch must contain an owner at least two generations below $H$. Indeed $H$ cannot itself be terminal, and no nonempty set of children at a single attachment can consist solely of terminal owners. A reflected version holds for $G$.

## Terminal owners deeper in the tree

Still restricting the indices to $[-3,0]$, suppose the entire branch of $H$ has available height below $e^2 f$. Every terminal descendant at any depth must have index $-1$. Indeed the first line of the table applies to owners with indices among $-3,0$ regardless of depth, since neither extreme axis can ever be exposed. A terminal owner of index $-2$ has the increasing and decreasing axial paths in [the perimeter estimate](perimeter.md). In its local coordinates with basis $-fz^2,fw$, the height of $H$ increases by $f^2/L,ef/L$ per unit respectively. The two paths, joined by the axial side in the central phase pair, have total coordinate sum increase at least $eL+1$. Hence the height range is at least $(ef/L)(eL+1)>e^2f$. This leaves index $-1$. Such a terminal descendant can have exposed axes against its own parent, so the last line of the table cannot simply be reused at arbitrary depth.
