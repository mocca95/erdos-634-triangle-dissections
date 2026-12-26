# Axial chains without a bound on the number of indices

Tony Montero Canete · Partial result on [Erdős 634](https://erdosproblemaday.com/problem/634)

Take a putative 6859-tile dissection in either of the two remaining isosceles families. Use the [owner tree](../../current.md), [terminal counts](../../round9/tree/README.md#1-terminal-owners) and [junction accounting](../../round7/junctions.md). Lengths below are in units of the short side. The two long sides have lengths $9D/19,10D/19$ where $D=9$ for double angle, $D=10$ for theta. Set
$$
 2\cos\delta=(19-D)/D,\qquad \beta=|3\delta-\pi|,\qquad
 t_*=45\sin\delta.
$$
Indeed the tile area is $(9D)(10D)\sin\beta/(2\cdot19^2)=t_*/19$ since $\sin\beta=19\sin\delta/D^2$. The target has area $361t_*$ and perimeter $19(19+D)$. The directions $d_i=(-w)^i$ are as in [the component formulas](../../round8/theta/README.md#2-component-counts). A tile of lower index $j$ has axes $d_j,d_{j+3}$ separated by $\beta$. A positive side means a counterclockwise boundary traversal in its $d_i$ direction.

Let $n$ count terminal owners not incident to the root, and $T$ count distinct interior T-junctions. Then
$$
 T\ge\begin{cases}
 694+\max(120,94n) & (D=9),\\
 705+\max(130,108n) & (D=10).
 \end{cases}                                                     \tag{1}
$$
In particular $n\ge1$ by the exclusions of the case where all owners meet the root in [double angle](../../round9/extreme/README.md) and [theta](../../round9/extreme/theta.md). The resulting universal bounds are **814 in double angle and 835 in theta**. The additive terms apply even when some siblings of the terminal owner have children of their own.

## 1. Continuing an axial edge

Fix one such terminal owner $F$, with attachment label $\lambda$. At any true vertex of $F$ with label different from $\lambda$, all true corners belong to $F$. This cannot be a target corner. Every incident short side starting at the vertex pairs with its exact opposite of the same hand and index. View each pair as a parallelogram. Each corner of the resulting fan of true corners is now of angle $\beta$ or $\pi-\beta$, with both incident rays supported by whole long sides of one index. We include the latter angles only at short-side endpoints. The former angles are the original acute corners opposite short sides, whether or not those sides were paired. The true fan totals $\pi$ at a straight wall or a T-junction and $2\pi$ otherwise. By irrationality of $\beta/\pi$, a half fan has one of each corner, a full fan two of each.

**Continuation lemma.** Arrive at this vertex along a whole long side of a tile of index $j$, moving in the positive direction of one of its axes. There is a whole long side starting at the vertex, belonging to a tile of the same index $j$, that continues in one of $d_j,d_{j+3}$.

To see this, designate the corner of the incoming tile in the fan after pairing. If the straight continuation ray exists, consider the semicircle between the incoming and continuation rays on the side of this designated corner. It consists of two complementary true corners. Indeed at a straight fan the two opposite rays must be its walls. The second corner has the same two unoriented axes as the first, so the same index. Its edge along the forward ray suffices.

Otherwise at a half fan the incoming ray must be the middle ray. At a full fan the two corners abutting that ray must be different. If they were equal, the next corner in cyclic order would be their complement, giving a straight continuation. Thus in either case take the $\pi-\beta$ corner at the incoming ray. Its other ray lies on the other axis of the designated pair, since the corners are supplementary. Its direction is positive because it makes angle $\beta$ with the direction of travel. This proves the lemma. The assertion for travel in the two negative directions follows by rotating the choice of positive vectors by $\pi$.

Write $|F|=19M$ in tiles. At each occupied index there is a paired short side at phase 9 by the terminal counts. The two opposite acute corners are at phases 8 and 10. Take a long side of length $10D/19$ from a diagonal endpoint to the phase-10 corner and orient it positively, reversing its endpoint order if necessary regardless of the tile traversal. Continue forward at one end and backward at the other by the lemma, until reaching $\lambda$. This terminates because the projection along the bisector of $d_j,d_{j+3}$ increases strictly along the oriented chain and the dissection is finite. Each long step changes phase by one in absolute value modulo 19. Thus at least nine additional whole sides occur at each end. In particular for **every** occupied index the convex hull of $F$ contains a chord with bisector projection at least $172D\cos(\beta/2)/19$. Its perimeter, hence also the perimeter $P$ of the connected union $F$, is at least
$$
 P\ge (344D/19)\cos(\beta/2).                                  \tag{2}
$$
Connectivity and the perimeter comparison follow from [the block argument and projection formula](../../round9/tree/README.md#2-a-perimeter-estimate-inside-the-target), which only use terminality of $F$ itself.

## 2. A perimeter deficit with parity

Put $u=\pi t_*$, $q=(19+D)^2/4-u$. For $M\le60$, (2) gives $P-M>100$ in double angle and $P-M>118$ in theta. On $60\le M\le u$, isoperimetry gives $P-M\ge2\sqrt{uM}-M$, increasing there and greater than 107 and 113 respectively. For larger $M$, [the inner parallel polygon argument](../../round9/tree/README.md#2-a-perimeter-estimate-inside-the-target) gives
$$
 P-M\ge 19D-q.                                                   \tag{3}
$$
Here $u>117.5$ or $126.2489$, respectively. In theta we also need the strict inequality $P-M>106$ for **even** $M$. To see this, use the same erosion argument at radius $s=t_*z$, where $0<z\le 722/[19(19+D)]$ and $z\le\sqrt{M/u}$. The first bound keeps $s$ within the target inradius, the second ensures $2\pi s\le P$ and also bounds this quantity by the perimeter of the convex hull, by its area. Thus even when erosion empties the hull before $s$, the same argument applies. The inequality for the areas gives
$$
 M\le 361\left(1-\frac{19(19+D)z}{722}\right)^2+zP-u z^2,
 \quad P-M\ge 19(19+D)-M-(361-M)/z-qz.                         \tag{4}
$$
When $D=10$, take $z=201/200$ for $128\le M\le276$, and $z=199/200$ for $M\ge278$. The right side in each range is minimized at the endpoint nearer 277. Both values are greater than 106. This covers the remaining even integers as $126<u<126.25$.

## 3. Charging positive block imbalances

On every interior block with a long side let $A,B,C$ be the signed counts of the shorter long side, the short side and the longer long side respectively, so
$$
 A=-x+10y,\qquad B=Dx,\qquad C=-x-9y.
$$
Let $h$ count negative short sides there, and $m$ count all tile sides on both banks. There are $Dx+2h$ short sides and at least $19|y|$ long sides if $y\ne0$, at least two otherwise. In the zero case $A=C=-x$, so one long side alone is impossible. Consequently
$$
 m-2\ge Dx-17y+2h+34(y)_+.
$$
A short-only block is an exact pair and gives zero. Summing and applying the [exterior estimate](../../round7/junctions.md#the-exterior-contribution) gives $T\ge T_0+\sum(2h+34(y)_+)$ with $T_0=694,705$ respectively.

For an owner $F$ as above write $19J$ for the signed count of its short sides. Then $J$ is integral and $M\equiv J\pmod2$. On its owned blocks, $\sum y=-2J$ because the signed counts of the two long sides are $-19J$ and $19J$ and none is exterior. Write $h_F$ for the sum of $h$ on these blocks. The exposed perimeter satisfies $P\le M-DJ+2h_F$ by [the terminal count](../../round9/tree/README.md#1-terminal-owners). Thus the charge on these blocks alone is at least
$$
 2h_F+68(-J)_+\ge P-M+DJ+68(-J)_+.
$$
In double angle this exceeds $92.5$. In theta it exceeds $106$ for $J=0$ by parity and (4), and for $J\ne0$ by (3) and the additional current term, using the small-population bounds below $u$. Each charge is even and the owned blocks are disjoint between owners. This proves the terms depending on $n$ in (1).

## 4. A diameter bound for a single terminal owner

For a contradiction suppose the total block charge $\sum(2h+34(y)_+)$ is at most $C=118$ in double angle or $C=128$ in theta. By §3 there is exactly one nonroot terminal owner $F$. All nonroot owners thus form a single chain. Equations (3), (4) and the charge estimate imply $0\le J\le2$, and $h_F\ge47,54$ respectively. In fact for negative $J$ the additional charge would be at least $68-D$, and for $J\ge3$ at least $3D$.

Set $L=172D\cos(\beta/2)/19$. The hull of $F$ has diameter $d\ge L$ by §1. Put a diameter on the interval $[-R,R]$ on the horizontal axis, with $2R=d$. Every point of the hull projects onto that interval. Along its counterclockwise boundary the Cauchy inequality gives
$$
 x\,dy+\sqrt{R^2-x^2}\,|dx|\le R\,ds.
$$
The first integral is the area of the hull. The second is at least twice the area of a semicircle, since both arcs between diameter endpoints traverse the full horizontal interval. Consequently
$$
 P\ge\pi d/2+2Mt_*/d.
$$
For $M\le120$ the right side is increasing in $d\ge L$ since $4\cdot120t_*<\pi L^2$. As $L>2t_*$, this yields
$$
 P-M\ge\pi L/2+120(2t_*/L-1)>C.                                 \tag{5}
$$
This contradicts $2h_F\le C$. Thus $M>120$. Also if $J\ge1$ then $M>128$, since on $[120,128]$ the concave function $2\sqrt{uM}-M+D$ exceeds $C$ at both ends.

## 5. The parent meets the root

Call the parent of the attachment $G$. Use the [two exact transfer identities](../../round9/tree/transfer.md#two-exact-identities), with phase $r$ of the attachment in $G$, and $W,Z$ for the forest consisting of $F$. Put
$$
 a=|2r-19|,\qquad R=(19-a)/2,\qquad z=\operatorname{sgn}(2r-19)Z.
$$
Here $R\in\{1,\ldots,9\}$ and $z$ is integral. First suppose $G$ meets the root. Let $Q$ count negative short sides at the root across all owners there. With just one nonroot attachment the identities give
$$
 M=W+az-2Q,\qquad |2W+(2D-19)J|\le M.
$$
The second inequality follows by splitting the $M$ signed contributions at the attachment between the axial class of $G$ and its complement. Thus $M\le 2az+J$ and $z>0$.

For each index $j$ of $G$, write $I_j$ for its current, $b_j$ for the signed short count at the attachment, and $Q_i^{(j)}$ for negative departures at local phase $i$ after reversing phase at odd indices. Its attachment phase $r_j$ is either $19-R$ (high) or $R$ (low). At a high index [the departure recurrence](../../round9/tree/transfer.md#two-exact-identities) gives
$$
 Q_{19-R}^{(j)}=Q_0^{(j)}+R I_j-b_j\ge0.
$$
At a low index use $Q_{R+1}^{(j)}=Q_0^{(j)}+(18-R) I_j\ge0$. This gives $Q_0^{(j)}\ge-R I_j$ because $18-R\ge R$ and $Q_0^{(j)}\ge0$. The same lower bound holds for every index of every other root owner by terminality. Summing and using total root-owner current $19-J$ gives
$$
 2Q\ge2\sum_{\rm high} b_j-2R(19-J)=W-19J+19z-2R(19-J),
$$
since $\sum b_j=W-19J$ and the high-minus-low signed count is $19z$. Hence
$$
 M\le\min\{2az+J,\ 19J+(19-a)(19-J-z)\}.                         \tag{6}
$$
For $M>120$ the second bound forces $z<19-J$. Maximizing the right side over odd $a=1,3,\ldots,17$ and integers $1\le z\le19$ gives $120,127,128$ for $J=0,1,2$ respectively. All contradict §4.

## 6. The parent does not meet the root

Write $X$ for the number of tiles in $G$ divided by 19, and $K$ for the number of its short sides at its own attachment toward the root. Then $X=K-(2r-19)Z$ by the first transfer identity, applied one level up. Let $J_G$ be the current of $G$ and $h_G$ count negative short sides on its owned blocks. We have $J_G\ge0$ since otherwise the positive imbalances on those blocks would contribute at least 68 in addition to the charge on $F$.

The union of $G$ and $F$ has area $(M+X)t_*$. Its exposed perimeter is at most $K-DJ_G+2h_G$. Indeed all blocks owned by either are interior. At the common attachment only $G$ and $F$ are incident, and this label cannot be on an exterior side, as its cosets do not meet the root. Thus a short edge of either at this attachment has no exposed part. At every other label except the upper attachment of $G$, short edges pair within the owner. All short sides on blocks owned by $F$ are from $G$. Hence the remaining exposed long portions occur only on blocks owned by $G$, and their total length is bounded by the count of short sides on these blocks, namely $-DJ_G+2h_G$. By isoperimetry,
$$
 2\sqrt{u(M+X)}-X\le 17|Z|+2h_G.                                \tag{7}
$$

To bound $Z$, let $p$ be the axial residue of $G$. It differs from that of $F$, since $h_F>0$ requires short sides from $G$ on blocks owned by $F$. With the [signed hand counts](../../round9/tree/README.md#1-terminal-owners) of $F$, use $\rho_j=U_j-9J_j$, $\tau_j=V_j-9J_j$ and $\rho_j+\tau_j=J_j$. Put $L_j=\rho_j+\tau_{j-3}$. Then
$$
 \sum |L_j|\le 2h_F/D-J,\qquad \sum |J_j|\le M/19,
$$
since $D L_j$ is the signed axial length at exponent $j$ and the terminal count applies separately to every index.

If $j+2\equiv p\pmod3$ on the support, the two nonparent classes at exponents $j,j+1$ give
$$
 -b_{j-1}=D L_j + D J_j+(19-2D)\rho_j.
$$
The first term comes from the long sides at $j$, the other two give the signed short count at $j+1$, namely $V_j$ in theta and $U_j$ in double angle. The parent contributes just the two hands at $j-1$, by the [cut argument](../../round9/tree/transfer.md#two-exact-identities). Use zero extensions to sum over the full residue class. Writing $\mathcal A(v)=\sum_j(-1)^j v_j$, we get $|Z|=|\mathcal A(\rho)|$ since $\mathcal A(L)=\mathcal A(\rho)-\mathcal A(\tau)$. If $j+1\equiv p\pmod3$, use exponents $j+2,j+3$ and
$$
 -b_{j+2}=D L_{j+3}+D J_j+(19-2D)\tau_j,
$$
which gives $|Z|=|\mathcal A(\tau)|$ instead. In both cases
$$
 |Z|\le\tfrac12\left(\sum|L_j|+\sum |J_j|\right)
 \le h_F/D-J/2+M/38.
$$
Since $2h_F+2h_G\le C$, the right side of (7) is at most
$$
 C-(2-17/D)h_F+17M/38\le C-(2-17/D)h_{\min}+17M/38,               \tag{8}
$$
where $h_{\min}=47,54$ respectively. The left side of (7) is concave in $X\in[0,361-M]$, hence at least the minimum of $2\sqrt{uM}$ and $38\sqrt u-361+M$. Both exceed (8) on $120\le M\le361$, by checking the endpoints and using concavity again. This contradiction proves (1), since all block charges are even.

Run `python3 -B local634/round10/area/check.py` from the repository root for the exact inequality checks and a finite test of the continuation rule.
