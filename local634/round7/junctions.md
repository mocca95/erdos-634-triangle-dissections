# Counting interior T-junctions in both isosceles families

Tony Montero Canete · 23 December 2026 · Partial result on [Erdős 634](https://erdosproblemaday.com/problem/634)

Use the two families of [the grid theorem](grids.md), with integers $e\ge2$, $f=e+1$, $b=e+f$, $a=eD$ and $c=fD$. In theta $D=f$, and in double angle $D=e$. The equal sides of the target have length $tbD$ and its base has length $tb(b-D)$. A T-junction is a point that is a vertex of one tile and lies strictly inside an edge of another.

**Theorem.** For positive integral $t$, the number $T$ of distinct interior T-junctions satisfies
$$
 T\ \ge\ (2b-4-D)t+3(Df-b+2).
$$
At $e=9$, $t=19$ this gives **705 in theta** and **694 in double angle**. Equality requires each exterior side to have exactly $b$ edges of length $c$ and none of length $a$.

## Direction signs

Put the base along the positive real axis, with the target above it. Let $\delta$ be the base angle and $z=\exp(i\delta)$. Give the directed unit vector $\sigma z^j$ the sign $\chi=\sigma(-1)^j$, where $\sigma=\pm1$ and $j$ is an integer. This is well defined since $\delta/\pi$ is irrational, and signs multiply under composition of rotations.

Traverse every boundary counterclockwise. The target directions $1,-z^{-1},-z$ all have positive sign. For a tile the signs of its turns at $\alpha,\beta,\gamma$ are respectively $+,-,-$. Indeed the turns are $\pi-\alpha,\pi-\beta,\pi-\gamma$, which are
$$
 (2\delta,\,2\pi-3\delta,\,\delta)
 \quad\text{or}\quad
 (\pi-\delta,\,3\delta,\,\pi-2\delta)
$$
in theta or double angle. These formulas also show that all tile directions have the stated form. One can propagate from a boundary edge across shared segments of positive length, reaching any tile by a generic path avoiding vertices.

Thus on each tile the $b,c$ edges have the same sign $\lambda$ and the $a$ edge has sign $-\lambda$. Summing lengths with these signs cancels all interior contributions, even across partial matches, since reversing direction reverses sign. Hence
$$
 (c+b-a)\sum_{\rm tiles}\lambda=tb(D+b),
 \qquad \sum_{\rm tiles}\lambda=tb .
$$

## Counting on a straight interval

Cut each maximal straight interior interface at all common breakpoints of its two banks, as in [the current argument](../current.md). Each resulting block has whole edges on both banks and no common internal breakpoint. The ends of a maximal interval are common endpoints since a tile edge continuing beyond one would extend the interface. An open segment of an interior interface cannot lie on the exterior of the convex target.

On one block let $A,B,C$ be the signed counts of the $a,b,c$ edges. One bank is positive, the other negative. Equality of lengths gives
$$
 aA+bB+cC=0,\qquad
 (A,B,C)=(-x+fy,\,Dx,\,-x-ey)
$$
for integers $x,y$. Indeed $\gcd(D,b)=1$ gives $B=Dx$, and then $e(A+x)+f(C+x)=0$.

If there are $n$ edges on the two banks together, the block gives precisely $n-2$ T-junctions. Every internal breakpoint lies strictly inside an opposite edge. A T-junction has a unique straddling edge, since two such edges would either cross or leave no room for a true corner. Its line and the nearest common endpoints on either side determine its block. Thus the counts for different blocks are disjoint.

For $y\ne0$ the block contributes at least
$$
 |A|+|B|+|C|-2\ \ge\ D|x|+b|y|-2
 \ \ge\ D|x|+(b-2)|y|
$$
by $A-C=by$. If $y=0$ and $x\ne0$, the same estimate follows from $(D+2)|x|-2\ge D|x|$. It also holds when both vanish. In particular
$$
 T\ \ge\ D\sum x-(b-2)\sum y
$$
with sums over interior blocks.

## The exterior contribution

Let $A_s,B_s,C_s$ be the unsigned counts on an exterior side $s$ and put $r_s=(C_s-A_s)/b$. The signed totals over all tiles are $-tb,tb,tb$ for the three lengths. Subtracting the exterior contributions gives
$$
 D\sum x=tb-\sum_s B_s,\qquad
 \sum y=-2t+\sum_s r_s .
$$
The length of side $s$ is $b[B_s+D(A_s+fr_s)]$. Summing these lengths and using the target perimeter gives
$$
 T\ \ge\ (2b-4-D)t+\sum_s\big[D A_s+(Df-b+2)r_s\big].
$$

Write $K=Df-b+2$. We have $0<K<D^2<Db$, since $D^2-K=b-2-D(f-D)>0$. For integral $t$ each side length is divisible by $b$. Reducing $aA_s+bB_s+cC_s$ modulo $b$ and using $\gcd(eD,b)=1$ shows $r_s$ is integral.

If $r_s\ge1$ the bracket is at least $K$, with equality only if $r_s=1$ and $A_s=0$. If $r_s\le0$, Theorem 2 of [the grid proof](grids.md) gives $C_s\ge D$ on this side. Thus the bracket is
$$
 D C_s+(K-Db)r_s\ \ge\ D^2>K .
$$
This proves the theorem.

For arbitrary positive real $t$ the same argument before the integrality step gives $T\ge(2b-4-D)t+3KD/b$, since each bracket equals $(D-K/b)A_s+(K/b)C_s$.
