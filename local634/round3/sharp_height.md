# Height from both sides of a central transition

Use the central theta conventions of [the projected height lemma](../height.md), with $e=f-1\ge2$ and $L=e+f=b$. Consider either

* the side branch $\mathcal H$, measuring height in the second coordinate of $(fz,-fw^2)$ and projecting to a strict descendant owner $D$ with no lower index $-1$, or
* the base branch $\mathcal F$, using the second coordinate of $(f,-fz^3)$ as in [the short base lemma](short_base.md) and projecting to a strict descendant $D$ of index $-1$ or $-2$.

The reflected version holds for the other side. All lower indices are in $[-3,0]$. No identity signs are required.

**Claim.** If the phase arrows of $D$ use the transition $e\leftrightarrow e+1\bmod L$, the span of the indicated branch is at least
$$
 f(e^2+1).
$$
In particular spans up to and including $819$ exclude this transition when $(e,f)=(9,10)$.

Put
$$
\nu=\frac{e^2 f}{L},\qquad \lambda=\frac{ef^2}{L},\qquad
\mu=\frac{f^3}{L}=\nu+f,\qquad \eta=2-\frac{e^2}{f^2}>1 .
$$
Call a step positive or negative according to the change in the projected factor when the edge is followed **upwards**. These signs do not denote the counterclockwise hand signs. In the following table the entries record the sign and the ordinary height gain. The exponent column concerns axial edges of $D$ only.

| Branch | Indices of $D$ | Exponent | $a=ef$ | $c=f^2$ |
|---|---|---:|---|---|
| $\mathcal H$ | among $-3,0$ | $-3$ | $+\nu$ | $-\lambda$ |
| $\mathcal H$ | among $-3,0$ | $0$ | $-\lambda$ | $+\mu$ |
| $\mathcal H$ | among $-3,0$ | $3$ | $+\eta\nu$ | $-\eta\lambda$ |
| $\mathcal H$ | $-2$ | $-2$ | $+\lambda$ | $-\mu$ |
| $\mathcal H$ | $-2$ | $1$ | $-\nu$ | $+\lambda$ |
| $\mathcal F$ | $-1$ | $-1$ | $-\lambda$ | $+\mu$ |
| $\mathcal F$ | $-1$ | $2$ | $+\nu$ | $-\lambda$ |
| $\mathcal F$ | $-2$ | $-2$ | $-\nu$ | $+\lambda$ |
| $\mathcal F$ | $-2$ | $1$ | $+\lambda$ | $-\mu$ |

Indeed relative to the direction $+w^j$, the increments for $a,c$ are $-1,+1$. In $\mathcal H$ the directions $+w^j$ with $j=-3,-2,3$ point downwards and those with $j=0,1$ point upwards. In $\mathcal F$ the directions with $j=-2,-1$ point upwards and those with $j=1,2$ downwards. The absolute gains for length $f$ are $|\sin((j+1)\delta)/\sin(3\delta)|$ for $\mathcal H$ and $|\sin(j\delta)/\sin(3\delta)|$ for $\mathcal F$. This gives the table.

Both axial edges of the tile exhibiting the transition connect the same two projected phases because the $b$ edge has trivial step. Use its $c$ edge. Descend from its lower endpoint to projection zero and ascend from its higher endpoint to projection zero as in the projected height lemma. Both walks stay in the indicated branch, and horizontal moves have unchanged projection. Reverse the descending walk, traverse the $c$ edge upwards, and append the ascending walk. This gives a height-nondecreasing walk from projection zero to projection zero. The number $n$ of steps of nonzero projection is at least $2e+1=L$, since both $e,e+1$ have distance $e$ from zero.

Every projected step costs at least $\nu$, and the selected $c$ edge costs at least $\lambda$. If $n>L$, the span is at least $L\nu+\lambda\ge L\nu+f$ because $ef\ge L$. If $n=L$, the sum of the $L$ steps $\pm1$ is a multiple of $L$, and is odd. Thus all steps have one sign. In each fixed branch and owner type the table has this property: either the selected $c$ costs at least $\mu$, or all steps of its sign cost at least $\lambda$. The former gives $L\nu+f$ and the latter gives $L\lambda=ef^2\ge L\nu+f$. Since $L\nu=e^2f$, this proves the claim.

In particular the projection arguments use no transition when the span is strictly below $f(e^2+1)$. The later independent area lower bounds $efL/2$ in [the base argument](short_base.md) and [the side argument](no_minus2.md) are at least this threshold, since $eL/2=e^2+e/2$. Thus the corresponding short-branch exclusions still apply throughout this enlarged range.
