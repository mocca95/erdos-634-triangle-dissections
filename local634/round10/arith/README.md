# Two sparse parts of the triangle dissection spectrum

We count **distinct positive integers** $N\le X$ for which some Euclidean triangle can be dissected into $N$ congruent triangles, with reflections and T-junctions allowed. Write $S_6(X)$ for this count in the full progression $6\bmod16$. Write $S_{14}^*(X)$ for the count in $14\bmod16$ subject to at least one prime $p\equiv3,5\bmod8$ having odd valuation. The prime 3 is allowed.

**Theorem 1.** In each of these two sets,
$$
 S(X)=\frac C4\sqrt X\log X+K\sqrt X+
 O\left(\frac{\sqrt X}{(\log X)^{1/1000}}\right).
$$
Here $K$ is given by the convergent formula in §5 and, writing $Z=\zeta(2)$,
$$
\begin{aligned}
 C_A&=\frac1{12Z}\int_0^1\frac{dx}{\sqrt{(1-x^2)(2-x^2)}},\\
 C_S&=\frac1{12Z}\int_0^1\frac{dx}{\sqrt{(2-x^2)(3-x^2)}},\\
 C_F&=\frac{\sqrt3}{24Z}\int_0^1\frac{dx}{\sqrt{(1+2x)(1+4x+x^2)}}.
\end{aligned}
$$
Use $C=C_A+C_S+C_F$ for $S_6$ and $C=C_F$ for $S_{14}^*$. Numerically the respective leading multipliers $C/4$ are about $0.02775229$ and $0.00498842$.

In either set, outside $O(\sqrt X)$ attainable integers, there is just one possible row, primitive parameter pair and scale in the lists below. This concerns the numerical records, with no assertion of a unique arrangement. In $S_6$ the three nonclassical rows have respective limiting shares $C_A/C,C_S/C,C_F/C$.

**Theorem 2.** In the full progression $6\bmod16$, the number of distinct integers up to $X$ for which the **only** listed possibility is a unit alpha record missed by both the notch and band constructions of §1 is
$$
 \frac{11}{60Z}\,2^{-7/11} X^{5/11}+O(X^{5/11-1/200}).
$$
This is also the leading asymptotic for the integers left between the necessary list and the specified constructions in this progression. See the [proof and precise tests](alpha.md). This counts the gap between tests. It does not decide the remaining alpha targets.

The [three-term result of D. Paliy](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/SPECTRUM.md) treats the much larger spectrum $2\bmod4$, with the sparse product rows absorbed in the error. The question here is whether the leading contribution of these rows survives coincidences between parametrizations and between different square scales. We control even coincidences of square classes with both primitive coefficients bounded. Compare the work of [Stewart and Xiao](https://arxiv.org/abs/1612.00487) on distinct power-free values of binary forms.

## 1. Input from the tiling problem

We use the [necessary shape and integral scale lists](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/uniform-reduction/PROOF.md) as in [Paliy's residue analysis, §1](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/f3-global-overlap.md). Write $N=D h^2$. Both progressions force $h$ odd and $D\equiv N\bmod16$. In $6\bmod16$ the classical counts leave only $6h^2$. Among Group 1 and double-angle forms only alpha and the other scalene row survive, and among the seven norm rows only F3 survives. In $14\bmod16$ only W and F3 survive, and the extra prime condition rules out W, since 2 is a nonsquare at such a prime. These are deductions from the **necessary** lists, independent of any proposed scale-one exclusion.

Thus for the first progression take a single record $D=6$ and the three types below restricted to $D\equiv6\bmod16$. For the second set take just F3, restricted to $D\equiv14\bmod16$ and the same prime condition as on $N$. The prime condition is invariant under square multiplication.

| Row | Primitive parameters | Coefficient $D$ |
|---|---|---|
| A, alpha | $0<e<f$ | $(f^2-e^2)(2f^2-e^2)$ |
| S, other scalene | $0<e<f$ | $(2f^2-e^2)(3f^2-e^2)$ |
| F, F3 | $0<v<u$ | $3u(u+2v)(u^2+4uv+v^2)/g^2$, $g=\gcd(3,u-v)$ |

Primitive means coprime. For F, the ordered legs and longest side of the primitive tile are
$$
 (a,b,c)=(u^2-v^2,v(2u+v),u^2+uv+v^2)/g .
$$
Indeed $c^2=a^2+ab+b^2$, and the inverse ratio is $(a+c)/b=u/v$. The gcd of the three numerators divides 3 by primitivity and equals 3 precisely when $u\equiv v\bmod3$. This follows also from $\gcd(u^2-v^2,v)=1$ and $4(u^2-v^2)=(2u-v)(2u+v)-3v^2$. The F3 coefficient is $3(a+b)(a+2b)$.

Conversely, apart from $O(X^{5/11})$ records including scales, all the listed values up to $X$ in the first progression have constructions. For the second set the error is $O(X^{3/8})$.

* The classical row and [other scalene construction](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/two-piece-construction.md) work at every scale.
* For A, use [Paliy's count of the parameters missed by Bonfioli's notch and band constructions](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/ALPHA_COUNTS.md). This bounds the misses by $O(X^{5/11})$ at $h=1$ and $O(X^{3/7})$ in total at $h\ge2$.
* For F use the [direct staircase and the cited small-leg construction](../../round9/arith/README.md). Only $h=1$, $u\gg v^2$ can remain. Since $u\ll X^{1/4}$, this costs $O(X^{3/8})$ pairs.

These are the geometric inputs. The arithmetic proof below counts the union of the necessary lists to a precision at which these possible misses are negligible.

## 2. Counting primitive records with multiplicity

Let $A(Y)$ be the number of records $D\le Y$ in the chosen list before adjoining scales, counting all primitive pairs even when their values agree. We prove
$$
 A(Y)=C\sqrt Y+
 \begin{cases}
 O(Y^{1/2-1/1000}) &\text{for the first list},\\
 O(\sqrt Y/(\log(2Y))^{3/2}) &\text{for the second list}.
 \end{cases} \tag{1}
$$

Put $B=Y^{1/4}$. First ignore the extra prime condition in the second list. With $x=e/f$ or $v/u$ the area for each homogeneous quartic $D=y^4 w(x)$ is
$$
 \frac{B^2}{2}\int_0^1 w(x)^{-1/2}\,dx ,
$$
where $y=f$ or $u$ and $g$ is fixed. For A the region is unbounded. Its portion with $f>T=B^{1+1/200}$ has area and integer point count $O(B^4/T^2)$, since $k=f-e>0$ satisfies $kf^3\le B^4$. For integers sum $\lfloor B^4/f^3\rfloor$ over $f>T$.

All truncated regions have perimeter $O(T)$, since the upper coordinate $y_{\max}(x)=\min(T,Bw(x)^{-1/4})$ is monotone. The other boundary coordinate $xy_{\max}(x)$ has total variation at most $\sup y_{\max}+\operatorname{Var}(y_{\max})\le2T$, and the two straight boundary rays have length $O(T)$. Fixed residue classes of primitive points thus have the usual area densities with error $O(T\log(2T))$. Indeed, for classes primitive at primes dividing the modulus, apply Möbius inversion over common divisors $m\ll T$ coprime to that modulus. Each residual lattice count has boundary error $O(T/m+1)$ by covering with fundamental squares. The omitted area tail costs $O(B^2/T)$.

The total primitive density is $1/Z$. Each of A, S, F has 32 of 192 primitive pairs modulo 16 giving 6, and F has 32 giving 14. For F one can count with $g=1$ since multiplication by 9 fixes either residue. The primitive pairs modulo 3 split into six with $g=1$ and two with $g=3$, independently of the classes modulo 16. The area factor for F relative to the quartic $u(u+2v)(u^2+4uv+v^2)$ is therefore the average $g/\sqrt3=\sqrt3/2$. This gives the three constants above and the first error bound, also valid before imposing the extra prime condition on F.

## 3. The prime restriction costs a summable error

Here we bound the F pairs with **no** prime as in $S_{14}^*$. Use the square $1\le u,v\le 2B$ and drop primitivity and all residue restrictions for an upper bound. For each prime $p\ge5$ congruent to 3 or 5 modulo 8, forbid the classes modulo $p^2$ where
$$
 p\parallel u(u+2v)(u^2+4uv+v^2).
$$
Such a prime would occur once in $D$. The fraction forbidden is
$$
 a_p=(3+(3/p))\frac{p(p-1)^2}{p^4},
$$
where $(3/p)$ is the Legendre symbol. In fact $v$ must be a unit, the slope $u/v$ has $3+(3/p)$ distinct simple roots modulo $p$, and at each root exactly one lift has divisibility by $p^2$. The coefficients of $1/p$ are $2,4,4,2$ on the classes $5,11,13,19\bmod24$. By the prime number theorem in fixed progressions and partial summation,
$$
 \sum_{p\le z} a_p=\tfrac32\log\log z+O(1),\qquad
 \sum_{p\le z} a_p\log p\ll\log z
$$
over these primes.

For clarity, the following elementary Selberg sieve calculation supplies the bound. All indices are squarefree products of the chosen primes, including 1. Extend $a_p$ and $b_p=a_p/(1-a_p)$ multiplicatively. Requiring all forbidden events at primes dividing $m$ counts
$$
 (2B)^2 a_m+O(Bm^2+m^4)
$$
pairs by the Chinese remainder theorem. Put $L=B^{1/16}$ and $G=\sum_{m\le L} b_m$. Choose real weights for $d\le L$ by
$$
 \sum_{\substack{d\le L\\m\mid d}}\lambda_d a_d=\mu(m)b_m/G\quad (m\le L).
$$
Inversion gives $\lambda_1=1$ and
$$
 |\lambda_d|=\frac{\prod_{p\mid d}(1+b_p)}{G}
 \sum_{\substack{j\le L/d\\(j,d)=1}} b_j\le1
$$
by expanding the product. For a pair escaping all events, the sum of $\lambda_d$ over satisfied simultaneous events is 1. Summing its square over the box gives an upper bound. The main quadratic form is
$$
 \sum_{d,e\le L}\lambda_d\lambda_e a_{[d,e]}
 =\sum_{m\le L} b_m^{-1}\left(\sum_{m\mid d,\ d\le L}\lambda_d a_d\right)^2=1/G ,
$$
using $1/a_{(d,e)}=\sum_{m\mid(d,e)}1/b_m$. The total error is $O(BL^6+L^{10})$.

Finally expand $\prod_{p\le L^\eta}(1+b_p)$ for a sufficiently small fixed $\eta>0$. With weights $b_m$ in this product the mean of $\log m$ is $\sum_{p\le L^\eta}a_p\log p\le\frac12\log L$ for large $L$. At least half the mass has $m\le L$, giving $G\gg(\log L)^{3/2}$. The resulting bound $O(B^2/(\log B)^{3/2})$ proves (1).

## 4. Distinct square classes

Write $D=d s^2$ with $d$ squarefree. Let $E(Y)$ be $A(Y)$ minus the number of different $d$ appearing for $D\le Y$. We claim
$$
 E(Y)\ll Y^{1/2-1/1000} . \tag{2}
$$
This bound works even if we drop all residue and prime restrictions on the three quartic rows. Adding the single classical record costs at most one.

**A square divisor estimate.** Each form before constant factors is a product of at most three integral linear or irreducible quadratic factors. At a primitive pair the pairwise gcds are bounded. For A the linear factors $f-e,f+e$ have gcd at most 2 and the quadratic is coprime to both. For S subtract the two quadratics. For F the first two factors have gcd at most 2, the first is coprime to the quadratic, and the second has gcd at most 3 with it by reduction modulo $u+2v$. Hence $s$ is at most an absolute constant times the product of the square parts of the factors, calling $\max\{k:k^2\mid n\}$ the square part of $n$.

In the coordinate box of size $T$, the number of primitive pairs where any fixed factor has square part $>R\ge1$ is
$$
 O_\varepsilon(T^2 R^{-1+\varepsilon}).
 \tag{3}
$$
For a linear factor, each $k^2$ up to $O(T)$ costs $O(T^2/k^2+T)$ points and larger squares cannot divide a nonzero value. For a quadratic factor, $k\ll T$. The condition $k^2\mid q$ forces the second coordinate to be invertible modulo $k$ by primitivity, writing the variables as $(e,f)$ or $(u,v)$. Up to a sign the form is monic in the first variable. The possible slopes modulo $k^2$ number $O_\varepsilon(k^\varepsilon)$, since completing the square gives $z^2\equiv2$ or $3\bmod k^2$. There are at most two roots per odd prime power in the unramified case by simple lifting, and none at the bad primes 2 or the odd prime dividing the radicand with exponent one, for moduli containing their squares. Each slope defines a lattice with shortest nonzero vector $\gg k$, since every vector has $q$ divisible by $k^2$ and the form has no nonzero rational zero. Packing gives $O((1+T/k)^2)$ points per slope. Summing proves (3).

As in §2 discard the cusp $f>T=B^{1+1/200}$. Also discard $s>B^{1/20}$, costing
$$
 O(T^2 B^{-(1-1/10)/60})=O(B^{2-1/200})
$$
by (3) with $\varepsilon=1/10$ and $R$ a sufficiently small constant times $B^{1/60}$. Discarding a record can reduce $E$ by at most one.

**Coincidences on the retained set.** For fixed square parts $s,t$ and fixed choices of rows and of the F denominators, an equality of squarefree parts has the form
$$
 a\,P(x,y)=b\,Q(z,w), \tag{4}
$$
with positive rational constants and quartics taken from the table, omitting their constant factors. All these projective surfaces are smooth. Indeed each binary quartic has distinct roots, so its gradient can vanish only at the origin, by Euler's identity. By [P. Salberger, *Counting rational points on projective varieties*, Theorem 0.5](https://doi.org/10.1112/plms.12508), the number of rational points of height $\le T$ off the lines is $O(T^{3/2}(\log(2T))^4)$, uniformly in the smooth quartic surface over $\mathbb Q$. Our positive tuples are primitive and yield distinct projective points for each fixed equation.

We check the lines, also for use in [Theorem 2](alpha.md). Over the algebraic closure, a projective line on (4) projects by two linear maps from a two-dimensional vector space to the two coordinate pairs. If one projection has rank at most one, the other cannot have rank two since the resulting polynomial on one side would be zero or a fourth power. Thus both have rank one with independent defining linear forms and both quartics vanish on the line. This supplies no admissible tuple. If both projections have full rank, the line is the graph of a linear isomorphism taking one quartic to a constant multiple of the other. There are at most $4!\cdot4$ such graphs, since the four roots are permuted and the scalar has at most four choices. A line with two rational points is rational, leaving just $O(1)$ points on nonrational lines.

A rational graph induces a rational projective transformation between root sets. The S form has no rational root. A and F each have two, but their remaining pairs generate $\mathbb Q(\sqrt2)$ and $\mathbb Q(\sqrt3)$, respectively. Thus no graph joins different rows.

* For A and S the roots are $\{\pm r,\pm R\}$ with $0<r<R$ and $r^2,R^2$ the two radicands. A rational transformation preserves each pair separately, by rationality for A and by the different quadratic fields for S. If it fixes one pair pointwise and swaps the other, writing it as $(az+b)/(cz+d)$ gives $a=d,\ b=cr^2$ from the fixed pair and $a=-d,\ b=-cR^2$ from the swapped pair, interchanging $r,R$ if necessary. This is impossible. The other transformations are the identity and negation. Only the identity preserves positive ratios.
* For F use $U=u,\ W=u+2v$. The quartic becomes $UW(-3U^2+6UW+W^2)/4$. Its rational roots force a diagonal or antidiagonal substitution. The diagonal must be scalar by comparing the quadratic coefficients. Under an antidiagonal map $(U,W)\mapsto(aW,bU)$ comparison gives $b=-3a$, impossible between positive pairs.

In every admissible case on a rational line the primitive pairs agree, giving the identical record. This proves that the number of distinct-record coincidences among retained records is
$$
 \ll B^{1/10}\big(1+T^{3/2}(\log(2T))^4\big)
$$
by summing over $s,t$. Together with the discarded records this gives (2).

## 5. Odd scales and the second term

First count with multiplicity,
$$
 R(X)=\sum_{h\ {\rm odd}} A(X/h^2).
$$
Use $H=X^{1/4}$, $Y=X^{1/2}$ and split the sum at $h=H$. Summing first over $D\le Y$ for the part with $h>H$, we get
$$
 R(X)=C\sqrt X\sum_{h\le H,\ h\ {\rm odd}}\frac1h+
 \frac{\sqrt X}{2}\sum_{D\le Y}\frac1{\sqrt D}
 -\frac H2 A(Y)+O(\sqrt X/\sqrt{\log X}).
$$
Indeed, the error from (1) on the first part is bounded by the stated error since $\log(X/h^2)\ge\tfrac12\log X$ there. Rounding in the second part costs $O(A(Y))$. Use
$$
 \sum_{D\le Y} D^{-1/2}=\frac{A(Y)}{\sqrt Y}+
 \frac12\int_1^Y A(t)t^{-3/2}dt
$$
with multiplicities, and the odd harmonic sum $\frac12(\log H+\gamma+\log2)+O(1/H)$, where $\gamma$ is Euler's constant. The boundary terms cancel. By (1) the integral after subtraction of the leading term has tail $O(1/\sqrt{\log Y})$.

To subtract repetitions, order the records $D_i=d_i s_i^2$ by increasing coefficient, breaking ties in any fixed way. Every $s_i$ is odd. For each earlier $j<i$ with $d_j=d_i$ form the modulus
$$
 m_{ij}=s_j/\gcd(s_i,s_j).
$$
An odd $h$ at record $i$ gives an already counted integer precisely when $m_{ij}\mid h$ for at least one such $j$. Denote by $\rho_i$ the relative density of this union among odd positive integers. Equivalently, use inclusion-exclusion with reciprocal least common multiples, and $\rho_i=0$ for an empty list. Then the constant in Theorem 1 is
$$
 \boxed{K=\frac{C(\gamma+\log2)}2+
 \frac14\int_1^\infty\frac{A(t)-C\sqrt t}{t^{3/2}}\,dt
 -\frac12\sum_i\frac{\rho_i}{\sqrt{D_i}} .}
$$

Indeed the indices with $\rho_i>0$ have counting function $E(Y)$. By (2) and partial summation their reciprocal square-root sum above $L$ is $O(L^{-1/1000})$. The same tail times $\sqrt X$ bounds the exact number of repetitions from those indices. Up to $L=\log X$, rounding the inclusion-exclusion counts to obtain the exact number of repeated records costs at most $O(A(L)2^{A(L)})=X^{o(1)}$, as all moduli are odd and the count per intersection is $\sqrt{X/D_i}/(2\,\mathrm{lcm})+O(1)$. This proves the claimed error after subtracting repeats. The construction errors in §1 are smaller still.

At most $O(\sqrt X)$ integers admit multiple records, since each costs at least one repetition. Counting the first-order contribution of each row separately now gives the limiting shares in Theorem 1. This finishes the proof.

## Reproduction

Run [check.py](check.py) with Python 3.10 or later. It checks the finite residue calculations, local sieve factors, the counting of duplicate records against direct sets and the alpha boundary tests. Its numerical quadratures and finite counts are checks only. The estimates above and in [alpha.md](alpha.md) do not use fitted constants.
