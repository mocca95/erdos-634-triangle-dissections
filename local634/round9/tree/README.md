# A local cost at the last attachment and a junction bound at 6859

Tony Montero Canete · Partial result on [Erdős 634](https://erdosproblemaday.com/problem/634)

Use the two [isosceles families and direction conventions](../../round8/theta/README.md) at $e=9$, $f=10$, $b=t=19$. The tile sides are $9D,19,10D$ with $D=10$ in theta and $D=9$ in double angle. The target has equal sides $361D$ and base $361(19-D)$. Reflections and partial matches are allowed.

In the [owner tree](../../current.md) call a nonidentity label a **last attachment** if it has at least one child owner and all its child owners are terminal. Count a negative $b$ edge at a label when its endpoints have that label, its tile traverses it in the negative $d_i$ direction, and its interior block carries at least one non-$b$ edge. Write $H_\lambda$ for this count and $T$ for the number of distinct interior T-junctions.

| Family | Lower bound on $H_\lambda$ at **each** last attachment | Lower bound on $T$ |
|---|---:|---:|
| theta | 42 | 785 |
| double angle | 36 | 766 |

The first result is local and assumes no upper bound on $T$. It allows several siblings, multiple indices in a terminal owner, and both signs of the net transfer on any block. Its proof uses a perimeter bound inside the target and a separate charge for cancellations between siblings. The second result also uses a finite enumeration in the case where every owner meets the root. By [Paliy's reduction as applied to prime cubes](../../round7/relaxation.md), a dissection realizing 6859 would require at least 766 interior T-junctions. Existence remains undecided.

Run `python3 -B local634/round9/tree/check.py` from the repository root to verify the numerical inequalities and repeat the complete exterior enumeration.

## 1. Terminal owners

Use the [phase and orientation formulas](../../round8/theta/README.md#2-component-counts). In a fixed terminal owner $F$ at a last attachment $\lambda$, let $U_j,V_j$ count tiles with the $c=10D$ side on the lower or upper axis respectively, signed according to $d_i=(-w)^i$ on the $c$ side. The $b$ side has the same sign. The lower index is $j$, the upper index $j+3$. Put
$$
 J_j=(U_j+V_j)/19,\quad \rho_j=U_j-9J_j,\quad
 \tau_j=V_j-9J_j,\quad \rho_j+\tau_j=J_j.
$$
Write $J=\sum_jJ_j$. All $J_j$ are integers. At labels other than $\lambda$, $b$ edges of $F$ pair exactly in opposite tiles of the same hand and index. In particular $U_j,V_j$ are also the signed counts at $\lambda$ alone. The terminal phase formula gives
$$
 |F|=19M,\qquad M=\sum_j(19|J_j|+2q_j),
$$
where $M$ counts the $b$ edges at $\lambda$ in $F$, and $q_j$ is the smaller of the two unsigned multiplicities of opposite signs at this label and index. The occupied indices form a progression with difference three, since each join in the owner changes the lower index by zero or three. If their number is $k$, then
$$
 M\ge 17|J|+2k,\qquad M\ge19|J|,\qquad M\equiv J\pmod2.                 \tag{1}
$$

Let $h_F$ count negative $b$ edges on blocks owned by $F$. All $b$ edges on these blocks are at $\lambda$. Indeed their owners have another residue class and can meet the terminal coset only at its attachment. There is no exterior block owned by $F$. The signed number of $b$ edges on its blocks of exponent $i$ is
$$
 -D(\rho_i+\tau_{i-3}),
$$
by summing the non-$b$ lengths of $F$ on that axis. Subscripts outside the support contribute zero. Therefore
$$
 D\sum_i(\rho_i+\tau_{i-3})_+\le h_F,\qquad
 \#\{b\text{ edges on blocks of }F\}=-DJ+2h_F.                       \tag{2}
$$

From now on measure lengths in units of $b$. With $P$ the exposed perimeter of the union of the tiles in $F$,
$$
 P\le M-DJ+2h_F.                                                      \tag{3}
$$
The only possibly exposed $b$ sides are among the $M$, and every exposed axial portion faces a counted $b$ side in (2).

This union is connected. In fact on any owned interior block two $b$ sides on opposite banks cannot overlap in positive length. Their endpoints on the block have the common label $\lambda$, so distances between these endpoints are multiples of $b$ in physical units, by [the scalar phase](../../current.md). An overlap would be an entire match, incompatible with a mixed block cut at common endpoints. Thus the whole block lies in the union. All joins defining $F$ preserve connectivity.

## 2. A perimeter estimate inside the target

In the chosen units write
$$
 t_*=45\sin\delta,\quad A=361t_*,\quad P_*=19(19+D).
$$
The area factor here corrects the earlier double-angle expression. It follows from $|\sin(3\delta)|=19\sin\delta/D^2$, which cancels both powers of $D$ in $9D\cdot10D$. The weaker numerical lower bounds used below still hold. Here $2\cos\delta=(19-D)/D$, the target has area $A$ and perimeter $P_*$, and $F$ has area $Mt_*$. We will use the following bounds.

| | All $M$ | $J\ne0$ |
|---|---:|---:|
| $D=9$ | $P-M>71$ | $P-M>80.75$ |
| $D=10$ | $P-M>83$ | $P-M>97$ |

Additionally $P-M>88.75$ for $D=9$, $38\le M\le165$.

**Small populations.** The axial projection in [the one-index perimeter argument](../../perimeter.md) also has a useful mixed-index version. Put $\beta=|3\delta-\pi|$. The $k+1$ positive axial directions of $F$ have consecutive angular differences $-\beta$. If $k\beta<\pi$, project onto their middle direction. Every whole axial edge changes this coordinate in absolute value by at least $9D\cos(k\beta/2)/19$.

At any true vertex of nonattachment phase there are both increasing and decreasing whole axial edges. Indeed all true corners there belong to $F$. There must be a $b$ endpoint since a straight or full fan cannot consist only of the irrational angle opposite $b$. Its paired parallelogram supplies the two edges, one in each sense. On following increasing edges until reaching the attachment phase, a vertex at local phase 9 or 10 therefore gives at least nine steps. The same holds in the decreasing direction.

Take a paired $b$ edge at phase 9, which exists by the terminal phase formula at every occupied index. The opposite corner on one of its sides has phase 10. Its length-$10D$ edge to a diagonal endpoint has projection at least $10D\cos(k\beta/2)/19$. Ascend from the higher and descend from the lower of these two points. The resulting connected path spans at least $(2\cdot9^2+10)D\cos(k\beta/2)/19$. Integrating the two or more boundary crossings on generic perpendicular slices gives
$$
 P\ge (344D/19)\cos(k\beta/2).                                       \tag{4}
$$
The triple-angle formula gives $\cos\beta=715/729$ at $D=9$ and $0.9855$ at $D=10$, so $\beta<0.20,0.18$ respectively by $\cos x\le1-x^2/2+x^4/24$. For $D=9$ use (4) at $M\le18$ with $k\le9$, and for $J\ne0$ at $M\le28$ with $k\le5$. For $D=10$ use it at $M\le20$ with $k\le10$, and for $J\ne0$ at $M\le34$ with $k\le8$. These index bounds follow from (1). In the four cases the cosines are bounded below by $0.62,0.87,0.62,0.75$ respectively, by truncating the cosine series after the negative term of degree six.

**Larger populations.** The isoperimetric inequality gives
$$
 P-M\ge 2\sqrt{\pi t_* M}-M.                                        \tag{5}
$$
For $M\ge\pi t_*$ we claim the stronger uniform lower bound
$$
 P-M\ge 19D-\frac{(19+D)^2}{4}+\pi t_*.                              \tag{6}
$$
Take the convex hull $K$ of the union with perimeter $p\le P$. To see this inequality, in every direction the projection of the connected union fills the projection of the hull. The total projected variation of the exposed boundary is at least twice this width and hence at least the projected variation for the convex hull. Integrate over directions, using that the integral of the absolute projection of a segment over a half-circle equals twice its length.

For a convex polygon write $K_s$ for the part remaining at distance at least $s$ from the boundary. Up to the inradius,
$$
 |K|-|K_s|\le sp-\pi s^2
$$
where bars denote area. Indeed the area decreases at the perimeter rate between the finitely many changes of sides. The perimeter at distance $x$ is at most $p-2\pi x$ because adding the radius-$x$ disk to $K_x$ gives a subset of $K$ whose perimeter is that of $K_x$ plus $2\pi x$. The latter formula follows by adding the circular arcs of total turning $2\pi$, and perimeter monotonicity follows by the same projection integral. This area inequality is still valid at $s=t_*$ if the inradius is smaller, using zero remaining area. In fact $p\ge 2\sqrt{\pi M t_*}\ge2\pi t_*$, so the right side is increasing up to $t_*$.

The target's inradius is $2A/P_*>t_*$. Its remaining area at $t_*$ is $A(1-t_*P_*/(2A))^2$ by similarity. Since it contains $K_{t_*}$, substitution of $|K|\ge Mt_*$ gives (6).

For explicit checks, $\pi t_*>105.75$ at $D=9$ and $\pi t_*>126$ at $D=10$, using $\pi>3.141$. Formula (6) suffices above $\pi t_*$. Below it the right side of (5) increases. For the all-$M$ column after (4) use (5) from $M=20,22$ respectively when $J=0$ by parity. For the nonzero column start at $29,35$ respectively. The additional estimate on $[38,165]$ follows from (5) at its two endpoints and concavity.

## 3. Accounting for several children at one label

Suppose $H_\lambda\le35$ at $D=9$, or $H_\lambda\le41$ at $D=10$. Fix any terminal child $F$ there. By (3) and §2 its current is negative. Write $J=-j$ with $j\ge1$. For all children combined let $s=\sum j$. The sum of the signed counts of all tiles in the target is $361$ by [signed boundary cancellation](../../round7/junctions.md#direction-signs). The remaining tiles have signed sum $361+19s$, so
$$
 \sum M\le342-s,\qquad s\le17.                                       \tag{7}
$$
The latter inequality uses $M\ge19j$. There are at most two children. Otherwise (3) and §2 yield
$$
 2H_\lambda\ge 2\sum h_F >
 \begin{cases}
 3(80.75)-9\cdot17,&D=9,\\
 3(97)-10\cdot17,&D=10,
 \end{cases}
$$
a contradiction.

Let the parent of $\lambda$ have axial residue class $r$ modulo three. If every child has class $r$, none of the owners at $\lambda$ can supply a $b$ edge on a child-owned block. This contradicts (2) and $J<0$. For any child of another class choose $U$ or $V$ whose $b$ exponents are in class $r$. Write $L_F$ for the sum of the negative parts of its chosen signed counts, separately at each index. We have
$$
 L_F\ge \sum_{a=0}^{j-1}(9-\lfloor h_F/D\rfloor-a)_+.                \tag{8}
$$
For $U$, read the indices in increasing order. From (2) and $\tau_i=J_i-\rho_i$,
$$
 \rho_i\le \lfloor h_F/D\rfloor-\sum_{k<i}J_k.
$$
Every occurrence of $J_i=-n<0$ therefore contributes at least $(9n-\lfloor h_F/D\rfloor-a)_+$ to $L_F$, where $a$ counts preceding negative units of current. This dominates the next $n$ terms of (8), and there are at least $j$ negative units. For $V$ read from the right and exchange $\rho,\tau$.

Here are explicit lower bounds for $h_F+L_F$ by (3), §2 and (8).

| $j$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 through 17 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $D=9$ | 41 | 43 | 42 | 45 | 43 | 45 | 44 | 45 | 45 | 45 |
| $D=10$ | 49 | 49 | 49 | 48 | 49 | 47 | 48 | 46 | 46 | 45 |

To reproduce the table, put $C=80$ or $97$ respectively. Take $h=\max(0,1+\lfloor(C-Dj)/2\rfloor)$, and minimize $x+\sum_{a=0}^{j-1}(9-\lfloor x/D\rfloor-a)_+$ over $x=h$ and the multiples of $D$ between $h$ and $9D$. Between multiples the expression increases.

If just one child $F$ has class different from $r$, then $H_\lambda\ge h_F+L_F$. Indeed, on the selected $b$ directions only $F$ can supply $b$ sides at $\lambda$. Pairs on $b$-only blocks cancel in the chosen hand and index, so the negative remainder must occur on mixed blocks distinct from the ones owned by $F$. Exterior edges are positive. This contradicts the table.

It remains to consider two children $F,G$ both of class different from $r$. The sum of their positive $b$ counts at the attachment is
$$
 Q=(M_F+M_G-19s)/2\le171-10s.
$$
The total charge obeys
$$
 H_\lambda\ge(h_F+L_F)+(h_G+L_G)-Q.                                 \tag{9}
$$
Indeed the class-$r$ directions do not occur on either child's owned blocks. Of their negative $b$ sides in these directions, numbering at least $L_F+L_G$, at most $Q$ can be canceled on $b$-only blocks. No $b$ side from the parent has that class.

For $s\ge13$, (9) gives at least $2\cdot41-41=41$ for $D=9$ and $2\cdot45-41=49$ for $D=10$. A child with $j=1$ is impossible since it would require $2h_F>80.75-9$ or $2h_F>97-10$ respectively. For $s=12$, summing the two table entries over partitions of 12 into two integers at least two gives at least 87 or 94 respectively, before subtracting at most 51. Thus $s\le11$. In double angle, if $s=11$ both populations $M$ are at least 38, and one is at most 165 by (7). The additional estimate of §2 gives $2H_\lambda>88.75+80.75-99>70$. For $s\le10$ use $2H_\lambda>2(80.75)-90$. In theta $s\le11$ gives $2H_\lambda>2(97)-110>82$. This proves both local bounds.

## 4. Exterior cost when all owners meet the root

Use [the earlier accounting](../../round8/theta/README.md#1-consequences-of-a-small-excess). On an exterior side of exponent $i\in\{-1,0,1\}$ count the three lengths by $A_i^*,B_i^*,C_i^*$. Put
$$
 r_i=(C_i^*-A_i^*)/19,\quad
 E_i=DA_i^*+(10D-17)(r_i-1),\quad
 E=\sum_i E_i.
$$
The $r_i$ are integral and $C_i^*\ge D$ by [the grid theorem](../../round7/grids.md). Put $T_0=705$ in theta and $694$ in double angle. Then
$$
 T\ge T_0+ E + 2\sum_\lambda H_\lambda,\qquad E_i\ge0.               \tag{10}
$$
Here the sum can run over all labels. This inequality does not require the small-excess hypothesis. On each mixed block with parameters $x,y$ in the earlier proof there are $Dx+2h$ short sides, where $h$ counts the negative ones. There are at least $19|y|$ other edges if $y\ne0$, and at least two if $y=0$, since the two signed long-edge counts then both equal $-x$. This gives the block inequality for either sign of $x$.

A nonroot owner implies at least one last attachment, so (10) already suffices then. We prove $E\ge8D$ if all owners meet the root. By [the terminal count and boundary polynomial](../../round8/theta/README.md#5-the-remaining-indices), summing at each index over all owners gives
$$
 \sum J_j=19,\quad J_j\ge0,\quad
 \rho_j=19\,\mathbf1_{j\ge-1}-\sum_{i<j}J_i,\quad
 U_j=9J_j+\rho_j,\quad V_j=10J_j-\rho_j.
$$
Indeed the terminal population inequality is saturated. All identity $b$ edges are positive, and all other $b$ edges pair. An index is occupied exactly when $J_j>0$. Missing indices have $\rho_j=0$, so the support is consecutive, with minimum at most $-1$ and maximum at least $-2$. In particular the minimum is at least $-20$ and the maximum at most 17.

The [directed path construction](../../round8/theta/README.md#6-mandatory-exterior-portions-of-the-three-paths) now works on the full support. Path $i$ starts between side $i$ and its cyclic successor $r$. The A steps at index $j$ have exponent $j+2$ and class $j+2$ modulo three. The B steps have exponent $j+1$ and class $j$. Their counts are $(U_j,V_j)$ in theta and $(V_j,U_j)$ in double angle. The reference indices for class $i$ are $i-2$ in A and $r-1$ in B. In these directions the steps point from the source along side $i$ and side $r$ respectively. Their angular separation $\omega$ is $\delta$ for $i=-1,0$ and $\pi-2\delta$ for $i=1$.

There are no cycles. The reference indices differ by at most two, and any two actual indices by at most 18. Hence their shifts from the respective references, in integer multiples of three, differ by at most six. Increasing a shift by one rotates a step by $-\beta$. Representatives of all step arguments in one class therefore have range at most $\omega+6\beta<\pi$, since $\omega<\pi/2$, $\beta<1/5$. All steps in the class lie on its one path.

Let $a_i,c_i$ be the counts of A and B steps at the reference indices for path $i$. Use units of $b$ as before. Let $L_{i,r}$ be the sum of the magnitudes of all negative inward projections of its steps relative to side $r$, and define $L_{i,i}$ likewise. If $x_i,y_i$ count the path's actual exterior steps on sides $i,r$ respectively, then
$$
 x_i\le a_i,\quad y_i\le c_i,\quad
 x_i\sin\omega\le L_{i,r}\quad\text{or}\quad y_i\sin\omega\le L_{i,i}. \tag{11}
$$
If both exterior sets are nonempty compare the last visits to the two sides. All steps of the earlier set project away from the later side with component $\sin\omega$, which must be compensated before reaching that side. The only possible contributions to side $i$ are $x_i$ and $y_{i-1}$ with cyclic subscripts.

## 5. Finite check and the last four profiles

[check.cpp](check.cpp) enumerates positive compositions of 19 on all the indicated supports. It discards negative hand counts. For each profile it tests the eight choices of one limiting inequality in (11) per path. Use the resulting upper bounds on $x_i,y_i$ to bound $B_i^*\le x_i^{\max}+y_{i-1}^{\max}$. On each side independently minimize $E_i$ over the length equation with this cap and $C_i^*\ge D$. This relaxation can only reduce the required exterior cost.

The inward projection divided by $\sin\delta$ is $(-1)^k\sin(k\delta)/\sin\delta$ in hand A and its negative in hand B, with $k$ the exponent minus the side index. This follows by the path step signs in the cited construction. Also $\sin\omega/\sin\delta$ is 1 or $(19-D)/D$. The code uses integer arithmetic scaled by $D^{20}$, since $|k|\le20$ and the sine recurrence divides by $D$ once per step. Individual projections are bounded by $2D^{20}$ and sums by $722D^{20}$, well within signed 128-bit arithmetic. Compile with a C++17 compiler supporting `__int128`, for example `c++ -O3 -std=c++17 check.cpp -o check`, and run `./check`.

| $D$ | Profiles with nonnegative counts | Minimum relaxed $E$ | At this minimum | Below $8D$ |
|---|---:|---:|---:|---:|
| 10 | 957440 | 80 | 358 | 0 |
| 9 | 957440 | 63 | 4 | 4 |

For $D=9$ the four profiles below 72 are, up to reflection $j\mapsto-j-3$, the following two at indices $-7,\dots,-1$.
$$
 (4,1,1,2,1,1,9),\qquad (5,1,1,1,1,1,9).
$$
Suppose $E<72$. The only possible individual costs below 72 have $r_i\le1$, since $r_i=2$ already costs 73. Thus $W_i=A_i^*+10r_i\le17$ by $E_i=9(W_i-10)+17(1-r_i)$. Side $-1$ requires $B_{-1}^*=171-9W_{-1}\ge18$. The other path that could supply this side has no B steps of exponent $-1$, since $U_{-2}=0$. Hence all 18 A steps of index $-3$ in path $-1$ are exterior. This requires $W_{-1}=17$ and costs at least 63. Consequently $E_0<9$, forcing $W_0\le10$. The base needs at least $190-90=100$ exterior steps. At most 19 come from A at $-2$, so path $-1$ has an exterior B step of exponent zero.

Path $-1$ uses only A exponents $-1,-4$ and B exponents $0,-3,-6$. All steps except those of exponent $-1$ have strictly positive inward projection relative to side $-1$, by the same sine formula. Thus all 18 exterior A steps precede the exterior B step on the base. The prefix reaching that B step has zero transverse displacement from the base. Reduce the transverse projections divided by $\sin\delta$ modulo 19, legal since their denominators are powers of 9. Their signed sine recurrence is $s_{n+1}=-(10/9)s_n-s_{n-1}$, so $s_{n+3}\equiv-s_n$. The B terms vanish. The A terms require $18-q\equiv0\pmod {19}$ where $q$ counts A steps of exponent $-4$ in the prefix. Their entire inventory is 14 or 15, impossible. This proves $E\ge8D$. Together with (10) and §3 it proves the claimed junction bounds.
