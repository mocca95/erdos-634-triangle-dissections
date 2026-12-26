# Distinct counts in the nonsaturated part of 2 modulo 8

Tony Montero Canete · 26 December 2026

Write $\mathcal S$ for the set in [Erdős 634](https://erdosproblemaday.com/problem/634). Write $N=dm^2$ with $d$ squarefree. For $r=2,10$ let $S_r^*(X)$ count the distinct $N\le X$ in $\mathcal S$ with $N\equiv r\bmod16$ for which **none** of the following holds.

* Every odd prime of $d$ is 1 modulo 4.
* Every odd prime of $d$ is 1 or 7 modulo 8.
* All primes above 3 dividing $d$ are 1 or 11 modulo 12 and $d$ satisfies at least one of $d\equiv2\bmod3$, $d\equiv3\bmod9$.

We call the part left after these exclusions *nonsaturated*, as in the [arithmetic reduction](../../round11/kernel/README.md#2-arithmetic-inputs-and-test). Here $m$ is automatically odd, and $d=2$ is already excluded.

**Theorem 1.** With natural logarithms,
$$
 S_r^*(X)=C_r\sqrt X\log X+O(\sqrt{X\log X}).
$$
Outside $O(\sqrt X)$ integers there is just one possible primitive record and scale in the reduction below. Uniqueness concerns parameters, allowing different arrangements of the pieces. This extends the [sparse progression analysis](../../round10/arith/README.md) to the two residues in which both I120 and F4 occur. A complication is that their quartics are rationally equivalent.

Use the forms
$$
\begin{aligned}
 A(e,f)&=(f^2-e^2)(2f^2-e^2),\quad
 S(e,f)=(2f^2-e^2)(3f^2-e^2),\\
 Q(u,v)&=2u^2+2uv-v^2,\\
 I(u,v)&=(u^2-v^2)Q(u,v),\quad
 J(u,v)=u(u+2v)Q(u,v).
\end{aligned}
$$
Write $w_A(x)=A(x,1), w_S(x)=S(x,1), w_I(x)=I(1,x), w_J(x)=J(1,x)$ and $Z=\zeta(2)$. In the order $A,S,I,J$, set
$$
 \mu_2=(1,2,3/2,3/2),\qquad \mu_{10}=(0,1,3/2,3/2).
$$
Then
$$
 C_r=\frac1{48Z}\sum_i\mu_{r,i}\int_0^1\frac{dx}{\sqrt{w_i(x)}}.
$$
Numerically $C_2\approx0.055562$, $C_{10}\approx0.032798$.

**Theorem 2.** Count the nonsaturated integers in the two residues together which have a unique possible record and scale, in I or J, satisfying
$$
 h\ge3,\qquad b>2(h-1)a, \qquad
 (a,b,c)=\frac{(v(2u+v),u^2-v^2,u^2+uv+v^2)}{g},\qquad
 g=\gcd(3,u-v).
$$
Every such integer is attainable by the [new staircase](../stairs/README.md). These scales are strictly below the [previous F1 threshold](../../../f1.md), including for its two attachments. The number through $X$ is
$$
 K\sqrt X+O\left(\frac{\sqrt X\log\log X}{\log X}\right),\qquad
 K=\frac1{4Z}\sum_{\substack{h\ge3\\ h\ {\rm odd}}}\frac1h
 \int_0^{x_h}\left(\frac1{\sqrt{w_I(x)}}+\frac1{\sqrt{w_J(x)}}\right)dx,
$$
where $x_h=1/(t+\sqrt{t^2+t+1})$ and $t=2(h-1)$. The series is positive and converges by $x_h\ll1/h$. This measures the improvement relative to that specific threshold. We make no priority claim for every count included.

## 1. Arithmetic and positive inputs

By the [necessary reduction](../../round11/kernel/README.md#2-arithmetic-inputs-and-test), using the sources cited there, the complete list of candidates here is $N=h^2D$ for odd $h$ with
$$
 D=A(e,f),\ S(e,f),\ I(u,v)/g^2,\ J(u,v)/g^2
$$
and coprime positive parameters $e<f$ or $v<u$. Indeed F3 requires $6\bmod8$. For I use the ordered legs $(a,b)$ above and coefficient $b(a+2b)$, for J use the reversed legs $(b,a)$ in F4 and coefficient $(a+b)(a+2b)$. These substitutions include both orders as $u,v$ vary. The common parametrization is bijective by $u/v=(b+c)/a$. In all four rows impose the residue and nonsaturation tests.

The [other scalene construction][scalene] covers S. The [alpha estimates][alpha] leave $O(X^{5/11})$ records of A at all scales combined. For I and J the [general construction][norm] leaves $O(\sqrt X)$ records. Here is a direct count for the last assertion. A failure at $h$ requires
$$
 h<3(\lfloor \max(a,b)/\min(a,b)\rfloor+2).
$$
Let $B_h=(X/h^2)^{1/4}$. For either form $u-v=k$ satisfies $ku^3\le9B_h^4$. Thus at fixed bounded $h$ the number is $O(B_h^2)$, by summing $O(u)$ below $B_h$ and $O(B_h^4/u^3)$ above it. At large $h$, $a/b=x(2+x)/(1-x^2)$ with $x=v/u$ implies either $v\ll u/h$ or $k\ll u/h$. In the first case $u\ll B_h$, giving $O(B_h^2/h)$ pairs. In the second sum
$$
 \sum_{u\ge1}\min(O(u/h),9 B_h^4/u^3)\ll B_h^2/\sqrt h
$$
by splitting at $u=B_h h^{1/4}$. Both estimates are summable over $h$ after extracting $\sqrt X$. This controls the difference between the list and actual existence.

## 2. Counting primitive parameters

Let $Y=B^4$ bound $D$. At first drop the nonsaturation test. The primitive density is $1/Z$. Of the 192 pairs modulo 16 not both even, the numbers giving residues 2 and 10 respectively are
$$
 A:(32,0),\qquad S:(64,32),\qquad I:(32,32),\qquad J:(32,32).
$$
The factor $g^2$ leaves these even residues invariant. Of eight primitive pairs modulo 3, six have $g=1$ and two have $g=3$. Their mean $g$ is $3/2$. Integrating in the slope $x$ gives area $\tfrac12 B^2 \int_0^1 w_i(x)^{-1/2}dx$ multiplied by $g$ for I,J. Hence the number of records at residue $r$ before nonsaturation is $4C_r B^2+O(B^{2-1/200})$.

For detail, truncate the long coordinate $y=f$ or $u$ at $T=B^{1+1/200}$. In the A and I cusps the removed area and number of pairs are $O(B^4/T^2)$ by $(1-x)y^4\ll B^4$ and summation over $y$. For S,J there is no such tail for large $B$. Each truncated region has boundary length $O(T)$, since the four fixed polynomials have boundedly many monotonicity intervals and the other coordinate is $xy$. Counting any fixed primitive residue classes by the planar lattice estimate and Möbius inversion gives error $O(T\log(2T))$ as in [the earlier count, §2](../../round10/arith/README.md#2-counting-primitive-records-with-multiplicity).

**Cost of saturation.** For $p\ge5$ write $\chi_j(p)=(j/p)$. Each saturated category forbids primes with $\chi_j(p)=-1$ from occurring exactly once in $D$, for $j=-1,2,3$ respectively. Ignoring the extra condition at 3 only increases the bound. The numbers of distinct simple projective roots modulo $p$ are
$$
 A:3+\chi_2(p),\quad S:2+\chi_2(p)+\chi_3(p),\quad
 I,J:3+\chi_3(p).
$$
Indeed the quadratic $Q$ has discriminant 12 in the slope $v/u$ and is relatively prime to the indicated linear factors modulo every such $p$. A root with the unit coordinate normalized to one has exactly one lift modulo $p^2$ that stays a root. Thus the forbidden fraction is the root count times $p(p-1)^2/p^4$. By averaging over the eight reduced classes modulo 24, the minimum sieve dimensions over the three choices of $j$ are $1,1/2,1,1$, respectively. Here dimension $\kappa$ means that the sum of forbidden fractions up to $z$ is $\kappa\log\log z+O(1)$ and their log-weighted sum is $\kappa\log z+O(1)$, by the prime number theorem in fixed progressions.

Omit primes with zero forbidden fraction (possible for S) before forming the weights. This leaves both the conditions and the sieve sums unchanged. In each truncated region of area $O(B^2)$ apply the [elementary upper sieve calculation, §3](../../round10/arith/README.md#3-the-prime-restriction-costs-a-summable-error) with cutoff $B^{1/16}$. For a squarefree product $l$ of the sieving primes there are at most $l^4$ forbidden residue pairs modulo $l^2$ for the simultaneous conditions. Each pair costs a boundary error $O(T/l^2+1)$ by the same perimeter estimate. The main term is area times the product of the fractions. Thus exactly the same squared weights there give total boundary error $O(T B^{6/16}+B^{10/16})$, and main term $O(B^2/(\log B)^\kappa)$. The omitted cusp is smaller. This argument bounds the saturated primitive parameters by allowing nonprimitive points when applying the sieve.

Consequently the primitive number after all restrictions is
$$
 4C_r\sqrt Y+O(\sqrt Y/\sqrt{\log(2Y)}).
$$
Sum over odd $h\le\sqrt X$ at $Y=X/h^2$. The harmonic sum over these scales is $\tfrac14\log X+O(1)$, and the sum of $1/(h\sqrt{\log(2X/h^2)})$ is $O(\sqrt{\log X})$ by grouping in dyadic intervals from $\sqrt X$. This gives the main formula with multiplicity.

## 3. Separating the two equivalent quartics

Among all primitive records $D\le Y$ even without congruence restrictions, the number belonging to a squarefree part with at least two records in this range is $O(Y^{1/2-1/1000})$.

We give the changes needed in [the square-class argument, §4](../../round10/arith/README.md#4-distinct-square-classes). Discard the same cusps above $T$, and write $D=d s^2$, $d$ squarefree. For I and J the linear factors have gcd at most 2, and their gcds with $Q$ divide 3 or 2 by substitution. For the quadratic square divisor bound use $Q=3u^2-(v-u)^2$ and the slope $v/u$, so that $u$ must be a unit at every prime in that square divisor. The shortest-vector and root estimates of that argument therefore apply. As there, discarding $s>B^{1/20}$ costs $O(B^{2-1/200})$ records. Dividing by $g^2$ can only reduce the square part. Each discard reduces the number of participating records by at most two.

For any pair of remaining square parts and fixed rows and $g$ values the coincidence gives a smooth quartic surface $c_1 F(x,y)=c_2 G(z,w)$ in projective three-space. Both forms have distinct roots. [Salberger, Theorem 0.5](https://doi.org/10.1112/plms.12508) gives $O(T^{3/2}(\log(2T))^4)$ points off lines, uniformly in the surface. There are $O(B^{1/10})$ choices of constants. As in the cited argument any line contributing two admissible rational points is a rational graph of an invertible linear change between the forms, and the other lines contribute $O(1)$ per surface. The two primitive pairs determine the projective point without multiplicity.

A and S have already been separated, including their self-maps. S has no rational projective root and the nonrational A roots generate $\mathbb Q(\sqrt2)$. Both new forms have two rational roots with remaining roots over $\mathbb Q(\sqrt3)$. For these last two put
$$
 P(U,W)=UW(-3U^2+6UW+W^2).
$$
Direct substitution gives
$$
 36I=P(u-v,3(u+v)),\qquad 36J=P(u+2v,3u).
$$
The first ratio $U/W$ lies in $(0,1/3)$ and the second in $(1/3,1)$. Any rational projective symmetry of $P$ preserves the two rational roots as a set, hence is diagonal or antidiagonal. Comparing coefficients gives a scalar in the diagonal case and $(U,W)\mapsto(kW,-3kU)$ in the second, impossible between positive ratios. Thus a rational graph cannot identify distinct admissible pairs or rows. This proves the claimed bound.

To bound **repetitions**, order by $D$ with ties broken arbitrarily and charge each repeated occurrence only to its later record. Each such record gives at most $\sqrt{X/D}$ scales. Its counting function through $Y$ has the bound just proved, so the sum of its reciprocal square roots converges. Thus all repetitions cost $O(\sqrt X)$ and so do the integers having more than one possibility. Together with §1 this proves Theorem 1.

## 4. Gain at scales below the old seed

In Theorem 2 the extra restriction is $v/u<x_h$. This interval stays away from the cusp at 1. At every odd $h\ge3$, $N\equiv2\bmod8$ occurs for exactly one third of the primitive pairs (equivalently $v$ is even). Averaging $g$ gives the factor $(1/2)(1/3)(3/2)/Z=1/(4Z)$ in the area. For $h\le\log X$ the perimeter and Möbius errors are $O(B_h\log(2B_h))$ uniformly, and the removed saturated records cost $O(B_h^2/\log X)$ per scale by §2. Summing gives the displayed error in Theorem 2. The tail beyond $\log X$ costs $O(\sqrt X/\log X)$ both for the integral series and the actual records, since $u\ll B_h$ and $v\ll u/h$ in this interval. Finally any record here with a rival must share its squarefree part with another record of coefficient at most $X$. For the scales through $\log X$ we may discard *all* such records by §3 at cost $O(X^{1/2-1/1000}\log X)$. This proves Theorem 2.

[check.py](check.py) tests the fixed residue tables, the common quartic and local root counts. The finite counts and numerical integrations are controls only. It reports 933 records in Theorem 2's range through $10^{10}$, all unique in these lists. This does not claim that every one was unknown before.

[scalene]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/two-piece-construction.md
[alpha]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/ALPHA_COUNTS.md
[norm]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/square-class-tails.md#appendix-a-every-integer-tails-for-all-norm-rows

The [independent replay](independent.py) uses the inverse ratio $(a+c)/b$, factors the two parts of each coefficient separately, and uses a different quadrature. Its estimates for $K$ truncate the defining series and have no bearing on the proof.
