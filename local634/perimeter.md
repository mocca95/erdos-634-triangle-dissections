# A projected perimeter bound for terminal owners

Use the notation of [the current argument](current.md). Thus $L=e+f$, $d=f-e$, $b=dL$, $0<e<f$ coprime. The two non-$b$ lengths are $v^2,uv$, where $(u,v)$ is $(e,f)$ for theta and $(f,e)$ for double angle. Use the same free-product labels as [Paliy's component construction](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/DOUBLE_THREE.md), with one factor of order $L$ per owner.

**Proposition.** Let $F$ be any terminal owner of a single lower index $j$. Other owners may use multiple indices. Count as $P$ all $b$ edges on blocks owned by $F$, with both banks included. On owned exterior sides, include the fictitious exterior bank of whole $b$ steps in this count. Let $M$ be the number of tiles of $F$ whose $b$ side has the attachment label. Then
$$
 M=|F|/L,\qquad
 \boxed{\displaystyle P\ge \frac{2ev}{d}-\frac{v(M-2)}{L}}.       \tag{1}
$$
This applies also to nonzero current and is independent of the signs at attachment. For a nonroot owner the fictitious bank is unnecessary. When that owner is the only branch at its nonroot attachment label, all $P$ edges belong to its parent, at that one label.

In particular, at $d=1$ and $|F|=2qL$ the bound is $2ev-2v(q-1)/L$. For $q=1$ this gives $2ef$ for theta and $2e^2$ for double angle. In both cases the corresponding pentagon from the cost-two array attains this as a boundary count. Attainment of the count does not establish an embedding.

## Proof

Choose the local coordinate in the factor of $F$ with zero at the attachment. At any other label every true corner belongs to $F$. Every $b$ side there is paired exactly across its whole length by the opposite tile of the same hand and index. In fact no distinct owner can meet this label. Thus a block along such a $b$ side has no non-$b$ owner, and $b$ edges match individually. The $b$ exponent within the index determines the hand.

Write $P_r,Q_r$ for the lower-edge departures at phase $r$ in the two senses, as in [the current argument](current.md). The endpoint balance gives $P_r-Q_{r+1}=J$ for a constant $J$, and opposite pairing gives $P_r=Q_r$ away from zero. Hence $P_0-Q_0=LJ$ and
$$
 P_r=Q_r=Q_0+(L-r)J \quad (0<r<L).
$$
Summing yields $|F|=L(P_0+Q_0)=LM$. Every nonzero phase occurs as the phase of a paired $b$ side. Indeed when $J\ge0$ the displayed formula is positive unless $J=Q_0=0$, which would make $F$ empty. When $J<0$, it equals $P_0-rJ>0$.

Take the two rays emanating from the angle opposite $b$ in one hand of the tile as coordinate axes, in units of $v$. More explicitly, in the notation of [the current argument](current.md) a suitable ordered basis is
$$
 p=-\epsilon v w^j,\qquad q=\epsilon v w^{j+3}.
$$
The two possible signs of the tiles give translates of triangles in opposite quadrants. Each has axial coordinate lengths $e,f$ in one order. A paired $b$ edge is a diagonal of an axis-parallel rectangle of sides $e,f$. Let $s=x+y$ be the sum of these coordinates. Each axial tile edge changes $s$ by $e$ or $f$ in absolute value, and each $b$ edge of $F$ changes it by $d$.

At any true vertex with nonzero local phase there is both an incident axial tile edge increasing $s$ and one decreasing $s$. To see this, every angle incident to a $b$ side at this vertex has its opposite-bank partner. The two triangles together give an increasing and a decreasing axial edge at the common diagonal endpoint. If there are no such sides, all true corners would have to be angles opposite $b$. Such angles are equal to one another and irrational multiples of $\pi$. They cannot fill a straight or full sector. No target corner has nonzero local phase.

Follow increasing whole axial edges until reaching phase zero, which must happen by finiteness. Do the same decreasing from any prescribed nonzero-phase vertex. The phase changes by $\pm1$ along every such edge. Each path starting at phase $r$ therefore changes $s$ in absolute value by at least $e\min(r,L-r)$.

Put $h=\lfloor L/2\rfloor$ and take a paired $b$ edge at phase $h$. If $L$ is odd, one of the opposite corners of the rectangle has phase $h+1$. Indeed the two lower-edge arrows in this pair have opposite senses. Take this corner and the farther diagonal endpoint in the $s$ projection. Their phases are both at distance $h$ from zero and their projections differ by $f$. If $L$ is even, take the two diagonal endpoints themselves, again at distance $h$, with projection difference $d$. From the higher point follow the increasing path, and from the lower the decreasing path. This gives a connected subset of the union of the $F$ tiles whose $s$ projection has length at least
$$
 \begin{cases}
 2eh+f,&L\text{ odd},\\
 2eh+d,&L\text{ even}
 \end{cases}
 \ = eL+d.
$$

The total variation of $s$ along the exposed boundary of that union is at least $2(eL+d)$. Indeed at each generic value in this interval the level line intersects a positive-length slice of the union, with at least two boundary crossings. Integrate the crossing count, ignoring the finitely many vertex levels.

The exposed $b$ edges of $F$ are among the $M$ slants at phase zero, contributing at most $dM$. The exposed axial portions have total projected variation at most $bP/v$. Every such portion on an internal block must face $b$ edges of another owner since $F$ owns the block. On a target side use the fictitious bank. Each outside or fictitious $b$ step on these axes projects to length $b/v$, whereas a slant of $F$ projects to length $d$. Therefore
$$
 2(eL+d)\le dM+bP/v,
$$
which is (1).

Finally an outside $b$ edge on a nonexterior block owned by $F$ has its label in the coset of $F$. That label must be the attachment. In the isolated case the only other incident owner there is the parent, proving the last assertion. $\square$

**Parity at $d=1$.** The total signed axial displacements on the two axes are canceled by the slants at the attachment. In particular, reduced modulo two, the total number of axial steps equals the sum of their signed counts with one sign reversed. In the given axes, the difference between the two coordinates of each slant equals $\pm(e+f)=\pm L$. Thus the difference of the signed axis counts is $v$ times a signed sum of $M$ ones. Consequently $P\equiv vM\pmod2$; in particular this is even when $M$ is even.
