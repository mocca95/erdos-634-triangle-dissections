# The two short gaps at height 190

Consider the remaining long-bottom integral translations in [parallel.md](parallel.md). Use physical coordinates $x+zy$, with $z=\exp(i\delta)$, $w=z^{-1}$ and $z+w=0.9$. Write the three successive corners of the collar as
$$
 L=(d,190),\quad B=(d+1501,190),\quad U=(d+1501,1900).
$$
The gaps from $L$ to $XO$ and from $U$ to $YO$ are $d,D\in\{0,19,38\}$, with $d+D=38$. Here a gap is perpendicular distance divided by $\sin\delta$. There is a restriction on how the two corners can connect to their respective target sides. This argument alone does not exclude any of the translations.

## Exactly two strict drops

Use the [projection walk](projection.md) to either target side from a true vertex of gap 19 or 38. It can start with **any** strictly decreasing whole edge there, and continue by the usual rule. Every strict drop must be 19, realized by a $b=19$ edge of absolute relative index 1 or a $c=100$ edge of absolute relative index 3.

Indeed the angular bound gives $K=100$ for the entire walk. [cuts.py](cuts.py) repeats the integer certificate through index 2 with bound 38, counting coefficient vectors rather than merging their multiplicities. It prints
```
[((-18, -20), 1), ((-9, -10), 1), ((0, 0), 1)]
```
The three vectors have $n_3=200,100,0$ respectively, with all other $n_k=0$ for $k\ge2$, as substitution verifies using $t_3=-0.19$. The only possible $n_1$ are $0,19,38$. The only partitions of 100 or 200 by $19,90,100$ use 100 alone. Thus the claim follows.

With $y$ integral initially, the possible directions and changes in $y$ for a strict drop are
$$
\begin{array}{c|c|c|r}
\text{length}&\text{toward }XO&\text{toward }YO&\Delta y\\\hline
19&-1&1&0\\
19&z^2&-w^2&17.1\\
100&w^2&-z^2&-90\\
100&-z^4&w^4&107.1
\end{array}
$$
The table follows from $z^2=-1+0.9z$ and reflection exchanging the target sides. Any parallel whole edge changes $y$ by an integer. The endpoint on the target side has integral $y$ by the exterior edge partition. Since there are at most two strict drops, the entries with fractional part $0.1$ cannot occur.

## A congruence valid for any pair of cuts

Take such a path from $L$ toward $XO$ and one from $U$ toward $YO$, empty if the gap vanishes. We may also move along a subsegment of a parallel tile edge between true vertices with integral $y$. Across the two paths there are exactly two strict drops. For drop $i$ let $Y_i$ be the signed change of $y$ from the starting corner of its path to the **start** of this drop. Put $\varepsilon_i=1$ for a $c$ drop, $0$ for a $b$ drop. Then
$$
 Y_1+Y_2\equiv0\pmod {90}.
$$

Take the closed chain $X\to Y$, along $YO$ to the end of the right path, backwards on that path to $U$, then $U\to B\to L$, along the left path and back along $XO$ to $X$. Every part runs on tile edges. Even if parts overlap, the chain is the integral sum of positively oriented whole tile boundaries with coefficients given by the winding numbers on their interiors. This follows by subdividing at all vertices and taking differences of the two adjacent winding numbers across each open piece, with the exterior number zero.

For comparison only, take horizontal cuts from $L$ and $U$ straight to the corresponding sides. The signed area in tile units for that chain is
$$
 \frac2{1710}\left(\int_0^{190}(3249-0.9y)\,dy+
 \int_{190}^{1900}(3249-0.9y-d-1501)\,dy\right)=2318-2d.
$$
The physical factor $\sin\delta$ cancels. In changing the left cut use $-\int y\,dx$ for the area difference. On the right use $-\int y\,d(x+0.9y)$, which gives the same area on closed differences. The parallel parts contribute zero and each drop is traversed over a decreasing interval of length 19 in the corresponding coordinate. Its mean height changes by $Y_i-45\varepsilon_i$. The actual signed tile count is therefore
$$
 2318-2d+\sum_i(Y_i/45-\varepsilon_i).
$$

As in [the turned collar](../round3/turned.md), give a directed segment of length $n$ on ray $s w^j$ the weight $s(-1)^j n$, $s=\pm1$. Each counterclockwise tile contributes $\pm29$ by [the two hand lists](../current.md). The comparison chain has weight
$$
 3249+1900-38+1710-1501+190=5510=190\cdot29.
$$
Parallel shifts cancel against the corresponding exterior changes. In the chain direction the two possible $c$ displacements are $100w^2,100z^2$. Each changes the weight by $100+19-90=29$, including the 90 lost from the exterior. Hence the signed tile count has the parity of $\sum_i\varepsilon_i$, proving the congruence.

## A local consequence

At either gap 19 or 38 a maximal wall parallel to the corresponding side has only $a=90$ edges on the outward bank, the one toward the side. Indeed a $b$ there would require altitude 90, while a $c$ supplies a descending $a$ at its $\beta$ endpoint giving a forbidden drop $90|t_3|=17.1$. The argument uses the first paragraph even at nonintegral $y$. Both banks partition the wall in whole edges from a common end, so if one breakpoint has integral $y$ then all do. Every outward $a$ then has a horizontal outward $b$ at its lower endpoint and a tilted outward $c$ at its upper endpoint, by the table. Both reach the same point one gap unit of 19 closer to the side.

At a true vertex of integral $y$ without a strictly decreasing whole ray the half-plane argument for the projection walk gives a parallel outward edge straddling the vertex. Thus we can start by a signed shift $k$ to its lower endpoint, $-90<k<0$, and take the horizontal drop. Such straddling demands a wall of at least ten outward $a$ edges. For $1\le m<10$, the only partition of $90m$ by $19,90,100$ uses $a$ alone. Indeed after removing all $a$ terms any positive remainder $90r$ has $9r=19u+10v$ with $u$ counting groups of ten short edges and $v$ counting 100s, requiring $u\equiv r\pmod {10}$ and $u\ge r$.

For $d=D=19$ either **both corners admit an immediate strict drop or neither does**. Otherwise choose the immediate one and the shift just described at the other, contradicting $Y_1+Y_2\equiv0\pmod {90}$. When neither does, the two lower-end shifts sum to $-90$. When there is one gap of 38, let $k_0,k_1$ denote the parallel shifts before the first drop and between drops. The restriction becomes $2k_0+k_1\equiv0\pmod {90}$ since the first drop changes $y$ by a multiple of 90.

## The two-factor word

There is a second restriction. Choose a strict outward whole edge if possible. Otherwise shift to the lower endpoint of the straddling $a$ and take its horizontal $b$. Repeat at the second drop if there are two on that path. Denote each of the two initial or intervening shifts by $k$, including zero. Then
$$
 k\equiv0\pmod9.
$$

Use [the two-factor invariant](../round3/parity.md) $\langle p,q\mid p^9=q^9=1\rangle$. In chain order each strict drop has letter $p^{-1}$, irrespective of whether the slanted $c$ occurs, since in that case the exponent is $\pm2$ and $100\equiv19\equiv1\pmod9$. The shift letters can be computed by their actual lengths even on subedges by comparing cumulative lengths of the two banks on a maximal wall. The other contributions from the collar are $1$ on $UB$ and $p^{-7}$ on $BL$. There are thus three negative $p$ powers with total exponent $-9$. Between the first and second and the second and third lie exactly the two shift powers $q^{\pm k}$. The remaining letters, up to cyclic order, are all powers of $q$ from the exterior. No proper nonempty subset of the three $p$ powers adds to zero modulo nine. Hence both intervening shift powers must vanish by free-product normal form. Together with the preceding section, this leaves the following cases.

* At $d=D=19$, if both starts are straddled the shifts must be $-81$ at $L$ and $-9$ at $U$. Indeed their sum is $-90$ and the exterior height $190+k_L$ lies in $\langle19,90,100\rangle$. Of $190-9r$ for $1\le r\le9$, only $109$ is in that semigroup. In this case the wall at $x=19$ starts at $y=19$. The outward $a$ from $109$ to $199$ cannot start the wall since the other bank has a breakpoint at $190$ and $81$ is impossible. The previous outward edge then goes down to 19 and no farther one fits. The inner bank from 19 to 190 consists of nine $b$ edges, the only partition of 171.
* At $d=38,D=0$, **both drops are immediate**. Suppose the shifts are $-9r,-9s$, with $0\le r,s\le9$. Then $2r+s\equiv0\pmod{10}$. If $r=0$ then $s=0$. Otherwise the first drop is horizontal, and $190-9(r+s)-90\varepsilon_2$ must be a nonnegative member of the exterior semigroup. These tests leave only $(r,s)=(1,8)$, with exterior height 109. To check the short enumeration, the members of the semigroup less than 190 congruent to 1 modulo nine are $19,100,109$. A tilted second drop has $s=0$, hence $r=5$, which gives none of them. A horizontal second drop requires $r+s=9,10$ or $19$.

  For $(1,8)$, the outward edge of the $x=38$ wall containing $L$ starts at $y=181$. Its predecessor from $91$ to $181$ is necessary since an initial offset of 9 is impossible. At the $181$ junction the two adjacent triangles give a horizontal $b$ toward $(19,181)$ and a tilted $c$ toward $(19,91)$. The angle remaining on that bank is $\alpha$, forcing a single triangle. The swapped lengths would put a horizontal $c$ through $XO$, so the triangle has an $a$ edge along $x=19$ from 91 to 181. But the second shift comes from an outward $a$ on this latter wall from 109 to 199. The wall thus extends below 109, so starts at 19 by its outward partition. Its inward bank would have to cover $91-19=72$ in whole edges, impossible.
* At $d=0,D=38$, write the shifts as $-9r,-9s$ in the same range. Again $2r+s\equiv0\pmod{10}$ and an immediate first drop implies an immediate second drop. The short exterior prefix argument for $d=38$ does not apply on this side.
