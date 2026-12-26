# Many square classes with both answers in every coprime odd progression

Use $U_d=\{m\ge1:dm^2\in\mathcal S\}$ as in the [progression tests](README.md). Write $m_1(d)$ for the least **odd** member when one exists.

**Theorem.** For every fixed $0<\tau<1/14$ and all sufficiently large $X$ there are $\gg_\tau\sqrt X$ distinct squarefree $d\le X$, all $6\bmod16$, with the following simultaneous properties.

1. The least odd member satisfies $X^\tau<m_1(d)\ll d^4$.
2. On **every** progression $m\equiv r\bmod M$ with $M$ even and $r$ odd, members have positive relative density.
3. On every such progression with $\gcd(r,M)\le X^\tau$, nonmembers also have positive relative density. In particular no eventual period exists.

The densities need not be uniform in $d,M$. The theorem requires neither generators for any elliptic curve nor an effective abc estimate. It is a statement on actual triangle dissection counts, conditional only on the cited mathematical inputs, including the [geometric reduction and positive constructions](../../round11/kernel/README.md#2-arithmetic-inputs-and-test).

## 1. Starting on the same real component, outside the geometric interval

Consider positive integers $e,f$ with ratio $x=e/f$ in a small fixed open interval $J$ about $4/3$, whose closure is in $(1,\sqrt2)$. Put
$$
 A=3f^2-e^2,\qquad B=2f^2-e^2,\qquad d=S(e,f)=AB .
$$
Assume $d$ squarefree and
$$
 (e,f)\equiv(4,3)\pmod {12\cdot121}.
$$
Then $d\equiv6\bmod16$, since $4\mid e$ and $f$ is odd. Also $d\equiv1\bmod3$ and $d\equiv22\bmod121$. The prime 11 excludes the classical and W conditions, and the residue modulo 3 excludes the beta condition. Thus the nonsaturated reduction applies. We have $A,B$ coprime since $d$ is squarefree.

The row S of [§2](README.md#2-three-curves-for-five-rows) now supplies a point $P$ of square class 2 with $z=A/B>2$ and $s(P)=1$. It lies on the unbounded component of the real curve, just outside the required interval $3/2<z<2$. By the torsion proof it has infinite order. For every $M$ the point passes all the finite local tests of [Theorem 2](README.md#4-a-finite-progression-test-in-arbitrary-rank), regardless of the residue $r$. Equivalently, on an arithmetic progression of indices containing 1, all multiples of $P$ have odd $s$ prime to $M$, preserve the square class and are dense on that component. Thus property 2 follows without any rank computation.

The interval $J$ can also be chosen so that $3P$ itself has $3/2<z(3P)<2$. At $(e,f)=(4,3)$, $d=22$ and direct rational addition gives
$$
 z(P)=11/2,\qquad z(3P)=1453991099/935108258 .
$$
This gives $s(3P)=248599631$ and $(e',f')=(10132,22779)$, the [earlier class 22 example of Paliy][22]. The abscissa of tripling in coordinate $z$ is a fixed rational function independent of the twist. Indeed over the reals the change $(X,Y)\mapsto(X/d,Y/d^{3/2})$ sends the curve to the one at $d=1$, and $X/d=2z$. Thus continuity gives the desired interval, which we can take to have rational endpoints. The rational function has degree nine. The abscissa map has degree two and commutes with the tripling map of degree nine, which respects negation, so degrees multiply to give this claim. Equivalently one can use the division polynomials in [Silverman, Chapter III][sil].

Because $A,B\asymp\sqrt d$ on this interval, evaluating the fixed rational function on a reduced fraction gives
$$
 \max(A_3,B_3)\ll d^{9/2},\qquad s(3P)=\sqrt{A_3B_3/d}\ll d^4
$$
where $A_3/B_3=z(3P)$ in lowest terms. This point still has square class 2 and hence odd $s$. The [other scalene construction][scalene] works at scale one, giving the upper bound in property 1.

## 2. Squarefree parameters

Put $R=X^{1/4}$. Fix a bounded open region in the $(e/R,f/R)$ plane with piecewise smooth boundary and positive area, with the ratio in $J$, both coordinates bounded away from zero, and $0<S(e,f)\le X$ throughout. This is possible by homogeneity. We show that $\gg R^2$ pairs there satisfy the fixed congruences and give squarefree $d$.

The specified congruences exclude divisibility by $p^2$ for $p=2,3,11$. For every other prime, both coordinates divisible by $p$ have frequency $p^{-2}$. Otherwise the two quadratics cannot both vanish modulo $p$, and a square divisor $p^2$ requires $f$ a unit and $e/f$ one of at most four simple roots modulo $p^2$. Thus the excluded fraction is $O(p^{-2})$ and strictly less than one, as seen also from $(1,0)$. For any fixed cutoff $Z\ge11$, the Chinese remainder theorem and planar lattice counting give a limiting fraction after the finite tests bounded below independently of $Z$, by convergence of the product.

For $p>Z$ dividing both coordinates, there are $O(R^2/p^2)$ pairs in the positive box. Otherwise each possible root $u\bmod p^2$ defines a lattice $e\equiv uf\bmod p^2$ whose shortest nonzero vector has length $\gg p$. Indeed the corresponding nonzero integer $e^2-k f^2$ with $k=2$ or 3 is divisible by $p^2$, and the form has no nonzero rational zero. Packing bounds the number by $O((1+R/p)^2)$. Only $p\ll R$ arise since both quadratics are nonzero and $O(R^2)$. Thus the tail costs $O(R^2/Z)$, sufficient by fixing $Z$ large first. Every retained pair is primitive.

## 3. Distinct kernels and small odd multipliers

We remove repeated values and any $d$ with a record of multiplier $s\le X^\tau$ in [§1](README.md#1-a-criterion-for-infinitely-many-negative-answers). Since $d\equiv6\bmod16$, for odd $s$ the only possibilities are
$$
 s^2 S(e,f)=G(i,j),\quad
 G(i,j)=
 \begin{cases}
 (j^2-i^2)(2j^2-i^2) &\text{in A},\\
 S(i,j) &\text{in S},\\
 3j(j+2i)(j^2+4ij+i^2)/g_0^2 &\text{in F},
 \end{cases}
$$
where $0<i<j$ are coprime and $g_0=\gcd(3,j-i)$ in F by the [primitive parametrization](../../round10/arith/README.md#1-input-from-the-tiling-problem). To remove repeated exterior values use $s=1$, $G=S$ and $i/j\in J$, considering only distinct pairs.

Choose $\theta$ with
$$
 \tau/2<\theta,\qquad \tau+3\theta/2<1/8.
$$
This is possible exactly up to the stated open endpoint. Put $H=X^{1/4+\theta}$. For S and F the second pair has height $O((Xs^2)^{1/4})=O(H)$ because the forms are bounded below by a positive constant times $j^4$ on the required intervals. In A first restrict to $j\le H$.

Each of these equations, for fixed $s$ and $g_0$, is a smooth quartic surface in projective three-space. Both binary forms have four distinct projective roots, so the two partial derivatives on either block vanish together only at the zero pair. By [Salberger, Theorem 0.5](https://doi.org/10.1112/plms.12508), the number of rational points of height $O(H)$ off its lines is $O(H^{3/2}(\log H)^4)$ uniformly in the surface. The two positive primitive pairs determine the point without multiplicity.

For clarity, the line argument follows the [earlier separation proof, §4](../../round10/arith/README.md#4-distinct-square-classes). If either projection of a line to the two coordinate pairs has rank less than two, both must have rank at most one since a fourth power cannot equal a binary quartic with distinct roots under an invertible linear change. In that case the two linear forms giving these projections must be independent, forcing both quartics to vanish on the line. This supplies no admissible points. Otherwise the line is a graph of an invertible linear map. There are boundedly many graphs since a permutation of the roots fixes the projective map and there are at most four scalar choices. A line with two rational points is rational. No rational graph can identify S with A or F, since S has no rational projective root and both others do. A rational self-map of the roots of S must preserve $\{\pm\sqrt2\}$ and $\{\pm\sqrt3\}$ separately. Fixing both points of one pair and interchanging the other is impossible. Indeed for $(az+b)/(cz+d')$ the former condition gives $a=d', b=kc$ and the latter gives $a=-d', b=-k'c$ for $\{k,k'\}=\{2,3\}$. The only remaining maps are the identity and negation. Neither identifies distinct positive primitive slopes as required here. Thus the lines cost $O(1)$ per surface.

All these removals together cost
$$
 O(X^\tau H^{3/2}(\log H)^4)=o(\sqrt X).
$$

**Large $j$ in A.** A direct estimate without the divisibility $s^2\mid G$ would lose part of the exponent. On a dyadic block $F<j\le2F$ with $F\ge H$, write $l=j-i>0$. Then
$$
 G=l(2j-l)(j^2+2jl-l^2),\qquad l\le Xs^2/F^3=:L.
$$
For odd $s$ and $\gcd(j,l)=1$, the three factors are pairwise coprime at every prime dividing $s$. For example modulo a prime dividing $2j-l$ the last factor equals $j^2$. Write $s=s_1s_2$ with $s_1^2\mid l$ and $s_2$ coprime to $l$. For each of the at most $L/s_1^2$ choices of $l$ the remaining factors require $j$ to be in at most $3^{\omega(s_2)}$ classes modulo $s_2^2$. Indeed divide by powers of $l$ locally and use the linear factor and the quadratic with discriminant 8, which has simple roots at odd primes. Since $F\ge H\ge s^2$, each residue class costs $O(F/s_2^2)$ choices. Summing over the splits and using the elementary divisor bound gives, for every $\epsilon>0$,
$$
 O_\epsilon(s^\epsilon LF/s^2)=O_\epsilon(s^\epsilon X/F^2)
$$
pairs per block and $s$. Each gives at most one $d$. Summing first over dyadic blocks and then over $s\le X^\tau$ costs $O_\epsilon(X^{1+\tau(1+\epsilon)}/H^2)=o(\sqrt X)$ by taking $\epsilon$ small. Here repeated exterior values may be removed first as already proved.

There remain $\gg_\tau\sqrt X$ distinct squarefree $d$ with **no** odd record $s\le X^\tau$. Necessity gives the lower bound on $m_1(d)$, and [Theorem 1](README.md#1-a-criterion-for-infinitely-many-negative-answers) gives property 3. This finishes the proof.

[22]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/square-class-22.md
[scalene]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/two-piece-construction.md
[sil]: https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf
