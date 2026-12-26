# Descending bands in the first eligible class 770 example

Tony Montero Canete · 26 December 2026 · [Erdős 634](https://erdosproblemaday.com/problem/634)

Let $s=112233488256123$. For **every integer $h\ge5$** a triangle can be dissected into
$$
 770(sh)^2
$$
congruent triangles. Use the tile with sides
$$
 a=3304565253164512,\quad b=1525901731742115,\quad c=4276794295943443
$$
and the I120 triangle with sides $h(bc,bc,b(a+2b))$. In particular the scale five example uses **242479850808143012673204579233250** tiles. The related F1 triangle with sides $h(ab,bc,b(a+b))$ works with this tile for every integer $h\ge7$.

The [rank-one calculation](../../round11/class770/README.md) excludes every smaller odd multiplier than $s$ and leaves exactly this ordered tile and I120 at multiplier $s$. For odd multiples of $s$ only $s,3s$ are left to decide. These results do not give a dissection for either one. The multiples at scale at least 12 followed from the cited general theorem, and scale at least nine also follows here from [Paliy's equilateral bound](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/group2-trapezoids/PROOF.md) by attaching two standard caps.

## 1. Two finite proofs

Run the following command at the repository root with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B local634/round12/iso/check.py
~~~

[The certificate and checker](check.py) store two lists of integer steps, for $h=5$ and $7$, together with the parameters of an end region. The verifier uses [these integer routines](../../../f1_theorem.py) for convex polygons. Here we explain the certificate format and prove why the finite tests suffice.

Write $X,Y$ for two unit vectors at $60^\circ$ in positive order. The program multiplies coordinates by $c$ to clear denominators. Before this multiplication put
$$
 H=habX,\quad U=hb(a+b)Y,\quad Z=-hb^2Y,\quad O=0.
$$
Thus $OHU$ is F1 and $ZHU$ is I120 by $c^2=a^2+ab+b^2$. The extra triangle $ZHO$ is an ordinary grid of scale $hb$.

Each call to `piece` gives two step vectors $B,D$ and an ordered convex polygon. The program verifies that $B,D,B+\sigma D$ have the three tile lengths in some order, for one choice $\sigma=\pm1$, and that every edge displacement in the polygon is an integral combination $iB+jD$ with $ij=0$ or $i=\sigma j$. Hence its edges are unions of edges of a single triangular grid translated to start at a polygon vertex. Indeed a parallelogram on $B,D$ is split along its $B+\sigma D$ diagonal. Every cell triangle has the specified three lengths. The polygon is a union of whole cell triangles because no cell triangle interior meets the polygon boundary. Repeated coincident corners of degenerate bands are listed only once. The polygon tests require positive area and verify that each edge supports the polygon with all vertices on its left after orienting counterclockwise.

The verifier checks containment in the target by its three half-planes, disjoint interiors for every pair by a separating line along a side, and equality of the sum of determinant areas with the target determinant area. These tests are exact, and coverage follows because a missing point of the closed union would leave a relatively open area gap. Thus this is a finite proof using polygons, even though no list of individual triangles is generated. There are 37 polygons for I120 at five, 38 for F1 at seven, and 39 after the extra triangle at seven. Area division gives the counts as $h^2b(a+2b)$ and $h^2 b(a+b)$ respectively. The equality $b(a+2b)=770s^2$ is checked in the code.

## 2. How the certificates are constructed

This section gives the design of the two finite tests. It uses the vectors and bands of [the accompanying staircase](../stairs/README.md#2-bands-and-the-two-outside-boundaries), which adapts [Paliy's F2 staircase](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/F2.md). Here $a>b$. All bridge parameters $t$ in our two lists are **negative**. The bridge triangle is rotated by $180^\circ$ and uses scale $|t|$. Its directed edge identities hold with signed $t$. The last band has depth $k=4$ and the closing region has width $nab$ with $n=3$. The choice of such a width makes it possible to start with depth one despite $a>b$.

Write
$$
 V=X-Y,\qquad L=(a,-a-b)/c,\qquad F=(b,a)/c,\qquad G=L+F .
$$
With $D$ the depth before a step, $E$ the next depth, and $P$ the running anchor, use
$$
 b(r-(E-D)a)-as=ct,\qquad P'=P+(-rc+tb,sc+ta).
$$
Start at $P=H-acX$ with $D=1$. The successive depths are $1,2,3,4$ at five and $1,2,3,4,4$ at seven. The sums of $r,s,t$ are respectively
$$
 nb-a,\qquad hc-kb-n(a+b),\qquad nc-ha .
$$
The path on the upper side is $H-IaG-JbL$ with $(I,J)$ starting at $(a,0)$ and increasing by $(r,s)$. The two bands at each anchor use sizes $Da,Db$, the first on $cX,bF$ and the second on $cY,aF$. The rest of the upper side uses parallelograms as in the cited construction.

At seven the anchors ascend and the region to their left uses arrays. At five the anchors **descend**, so we use the I120 boundary
$$
 x=\ell(y)=a(y/b+hb)
$$
on $ZH$. At each step fill $P'_y\le y\le P_y$ between $x=P_x$ and $x=\ell(y)$, cutting at $x=\ell(P'_y)$ into a parallelogram and a triangle. At the end fill the remaining triangle below the final anchor. The grid steps are $aX,bY$ and the cut is integral in these steps. This change uses the part of I120 below $OH$.

For either program the final band reaches
$$
 Q=U-nbcY,\qquad B=Q+kb^2L.
$$
The remaining trapezoid has vertices $Q,B,B+nabG,U$. First put in the portion with $n$ replaced by one and $Q,B$ fixed. The previous [upper end construction](../../../f1.md#seed-at-scale-m) would require a remainder $kb^2-a(c-b)$ representable by $a,b$. We insert an extra displacement $\ell_0 c L$ from $Q$ before using the end construction. The width identity used is
$$
 kb^2-a(c-b)=\ell_0c+pa+qb,\quad
 (\ell_0,p,q)=(52141223547553,594294385,750736251).
$$
The displacement is absorbed in the grid on $aV,bY$ because $cL=aV-bY$. The strip of width $pa+qb$ and length $ab$ splits into two ordinary arrays with interchanged leg directions. The two remaining additions to the trapezoid are instances of Bonfioli's strip extension with extra width $kb^2$. At stages $j=1,2$ their strip widths are
$$
 jb(a+b)+kb^2-a^2=(3b-a)a+((j+k)b-(3-j)a)b.
$$
The two coefficients are nonnegative. The exact coordinates of every polygon, including the end strips, are generated in `cap`. The finite checks in §1 apply directly to those polygons without any hypothesis about the order of the endpoints on a supporting line.

## 3. Increasing the scale

For **any** integer triple with $c^2=a^2+ab+b^2$, an I120 tiling at scale $h$ with $hb\ge a$ gives one at $h+1$ using the same tile. Translate the triangle at $h$ by $abX$. Its apex $H$ is now the next apex. Its two other vertices are at $x=ab$, $y=-hb^2,hb(a+b)$. In the gap to $x=0$, remove the bottom triangle on the vertices
$$
 (0,-(h+1)b^2),\quad(0,-hb^2),\quad(ab,-hb^2)
$$
and the top triangle on
$$
 (0,(h+1)b(a+b)),\quad (0,hb(a+b)+ab),\quad(ab,hb(a+b)).
$$
Both are ordinary grids of scale $b$. With origin $(0,-hb^2)$ and axes $Y,X$ the remaining part has vertices
$$
 (0,0),\quad(w+ab,0),\quad(w,ab),\quad(0,ab),\quad w=hb(a+2b).
$$
This is the standard ideal trapezoid. For $w_0=a^2+b^2$ join the point $(b^2,ab)$ to the two endpoints of the long base in the trapezoid at $w_0$. The three triangles are ordinary grids of scales $b,c,a$ by the norm identity. To extend to $w$, attach along the slant a parallelogram with one side $ab$ and width
$$
 w-w_0=(hb-a)a+(2h-1)b^2 .
$$
Each width $a$ or $b$ gives a grid using the other length along the side $ab$. This is the [standard trapezoid and strip operation](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/closure-position-oct8/equilateral-small/CONSTRUCTIONS.md). It proves the required propagation from five. For F1 at seven use the [Bonfioli extension](../../../f1.md#extension-and-the-other-counts) with $(hb-a)a+hb^2\ge0$ and both coefficients nonnegative.

## 4. A limitation of this approach

For this tile the method of §2 cannot reach $h=3$ or $1$ with nonnegative band advances and the stated upper end, even allowing signed bridges. To see the limitation with general positive integer depths $D_0,k$ and a positive integer width parameter $n$, the path would require
$$
 nb\ge D_0a,\qquad hc\ge kb+n(a+b)
$$
by $I_f=nb$, $J_f=hc-kb-n(a+b)$. But $a>2b$ gives $n\ge3$ while $c<a+b$. These inequalities contradict $h\le3$. The same obstruction applies to every such triple with $a>2b$. It leaves open other dissections, including paths that do not advance monotonically in both counters.
