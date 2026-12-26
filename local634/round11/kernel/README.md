# An effective last-exception bound for triangle dissections

Tony Montero Canete · 26 December 2026

Write $\mathcal S$ for the set of numbers of congruent triangular pieces in dissections of some nondegenerate Euclidean triangle. We permit reflections and T-junctions. Write $N=dm^2$ uniquely with $d$ squarefree. Let $\operatorname{rad}(n)$ denote the product of the distinct primes dividing $n$.

## 1. What the tests decide

Use the arithmetic test $\mathcal T$ of [Paliy, Fixed square classes, §3][fixed]. Section 2 below spells out an equivalent version. His result bounds the number of discrepancies for $m\le X$ by $O_{d,\epsilon}(X^\epsilon)$, without a last-exception bound. He also proves finiteness for F2 and F3 using Siegel approximation. Here we give **effective bounds uniform in the kernel**, including the alpha row. We use the [effective abc inequality][abc] as an external input. The constants are computable but extremely large.

**Theorem 1.** A negative test always proves nonexistence. For every rational $\epsilon>0$ the test is also sufficient in the following ranges, with effective absolute constants depending only on $\epsilon$.

* For $d\equiv6\bmod16$, it suffices that $m>C_\epsilon d^{5+\epsilon}$.
* For $d\equiv14\bmod16$, it suffices that $m>C_\epsilon d^{3/2+\epsilon}$.
* For **all** squarefree $d$ it suffices that $m>C_\epsilon\operatorname{rad}(N)N^\epsilon$.

The last assertion gives a finite range for each fixed $d$ even on unrestricted prime supports if, for example, $m$ is powerful, since then $\operatorname{rad}(N)\le d\sqrt m$. In that case $m>C'_\epsilon d^{2+\epsilon}$ suffices. More generally the same argument works if $\operatorname{rad}(m)\le m^{1-\gamma}$ with fixed positive $\gamma$.

Here is a version with explicit constants. Choose rational $0<\rho<1/100$. Set
$$
 E(t)=2^{(2^{(2^{\lceil 64000/t\rceil})^{50}})^3},
 \qquad K=10^6\,3^{2E(\rho/12)},\qquad
 L=(1000Kd)^{1/(1-3\rho)}.
$$
In the three bullets one can use, respectively, the cutoffs
$$
 1000 L^{11/2}/\sqrt d,\qquad
 1000 L^2/\sqrt d,\qquad
 10K\operatorname{rad}(N) N^\rho. \tag{1}
$$
In the first bullet an alpha candidate at scale **at least two** already suffices when $m>1000 L^{7/2}/\sqrt d$, of order $O_\epsilon(d^{3+\epsilon})$ for sufficiently small $\rho$. An F3 candidate in either progression has the second cutoff. We say a candidate suffices if its presence guarantees a dissection, possibly via another row.

**Theorem 2.** At each even squarefree $d\equiv6\bmod8$ consider the odd multipliers in the nonsaturated case of §2. To resolve **all** of them by the arithmetic test plus a table of fixed-shape decisions, one needs at most $O(C^{1+\omega(d)})$ primitive shape pairs, where $\omega(d)$ counts the prime factors and $C$ is an absolute constant. Each pair needs at most $O(1+\log d)$ yes/no tiling queries. These are counts of geometric questions, with no bound of this size asserted on search time. See [the proof and the algorithm](shapes.md).

We do not decide all small multipliers. In particular these results do not settle $19^3$. For nonsaturated $d\equiv2\bmod8$ the remaining geometric tests at large odd multipliers have just two forms and are subject to §5.

## 2. Arithmetic inputs and test

We use [Paliy's thirteen families and integral scales][rows], his [square-class conditions][tails] and the positive constructions cited below. These are external geometric inputs, including recent manuscript results.

Accept immediately if $d$ is odd, $m$ is even, or any of the following holds.

1. $d\in\{1,2,3,6\}$ or all its odd prime factors are $1\bmod4$.
2. All its odd prime factors are $1,7\bmod8$.
3. All its prime factors above 3 are $1,11\bmod12$ and either $d\equiv2\bmod3$ or $3\mid d$ and $d/3\equiv1\bmod3$.

Call these cases saturated here. Every such acceptance works for $m\ge 4d$. Indeed condition 1 is classical, and the W and beta constructions for 2 and 3 apply by [the saturation theorem][sat] for $m\ge2d$. For odd $d\ge5$ the difference pair $((d-1)/2,(d+1)/2)$ gives the result by [the strip construction, (2)][power]. For even $m$ and $d=2r$, $r$ odd, use [the even tail][power] for $r\ge7$ and the classical cases for $r=1,3,5$.

Otherwise $d$ is even and $m$ odd. Accept exactly if some $s\mid m$ gives a primitive record of coefficient $D=ds^2$ below. Write $h=m/s$ for the residual scale.

| Record | Coefficient | Parameters |
|---|---|---|
| A (alpha) | $(f^2-e^2)(2f^2-e^2)$ | $0<e<f$, coprime |
| S (other scalene) | $(2f^2-e^2)(3f^2-e^2)$ | same |
| F (F3) | $3(a+2b)(a+b)$ | $a,b>0$ coprime, $c^2=a^2+ab+b^2$ an integer square |
| I (I120) | $(a+2b)b$ | same |
| J (F4) | $(2a+b)(a+b)$ | same |

The [finite divisor inversions][tails] suffice. To check completeness, the classical, W and beta rows would give one of conditions 1–3. The two difference rows cannot have 2-adic valuation one. In either primitive norm an even leg must be divisible by 8, by reduction modulo 8, and for two odd legs the plus norm requires $8\mid a+b$. This excludes the two equilateral rows and F1. For F2, $D=(a+2b)(2a+b)$ is $-1\bmod3$ since $a\equiv b\bmod3$ would force $c^2\equiv3\bmod9$. At any prime above 3 in either factor, 3 is a square by reducing the norm. Thus F2 forces condition 3. This proves equivalence to the indicated arithmetic test and necessity for every count.

For odd $h$ the residue $D\bmod16$ equals $N\bmod16$ since $D$ is even. By the same leg parities, I and J can only give $2\bmod8$, and F only $6\bmod8$. For A to be even of valuation one requires $e$ even and $f$ odd. If $e\equiv2\bmod4$ then $D\equiv6\bmod16$ and otherwise $D\equiv2\bmod16$. S is [constructive at all scales][scalene].

## 3. Two radical inequalities

Put $r=ds/\operatorname{rad}(D)\ge1$. This is an integer since $\operatorname{rad}(D)$ divides $ds$. In particular
$$
 \frac{dm}{\operatorname{rad}(N)}\le hr.
$$
For each record use a size $H$ and write $Z=KdH^\rho$.

The external input is [OpenAI's effective abc, log_radical_bound][abc] with [threshold definitions][constants]. For coprime positive $i+j=k$ (meaning $\gcd(i,j)=1$) it gives
$$
 k^{1-t}\le 3^{E(t)}\operatorname{rad}(ijk),\qquad 0<t<1/2.
$$
Indeed above the log-height threshold one may omit the constant and below it $k<\exp(E(t))$. [Sutherland's checks][mit] report the effective challenge verified. We use this theorem as stated and have not rebuilt the external formalization. Put $t=\rho/12$.

**A.** Let $H=f$, $\ell=f-e$, $B=f^2-e^2$, $Q=2f^2-e^2$. The coprime identity
$$
 B^2+e^2Q=f^4
$$
gives $f^{4-4t}\le3^{E(t)}ef\operatorname{rad}(D)$. Using $D\le4\ell f^3$ we obtain
$$
 r^2\le Z(e/f)^2(\ell/f). \tag{2}
$$

**F, I, J.** Use $(A,B)=(a+2b,a+b),(a+2b,b),(2a+b,a+b)$ respectively. Put $x=A-B$, $y=B$ and $H=A=x+y$. Then $\gcd(x,y)=1$, $c^2=x^2-xy+y^2$ and $x\ne y$. The common identity is
$$
 |x^6-y^6|=|x-y| A c^2 (x^2+xy+y^2).
$$
Apply the inequality to the smaller sixth power plus this difference equalling the larger sixth power. The larger is at least $(A/2)^6$. The radical of the triple is at most
$\operatorname{rad}(D)x|x-y| A^3$, since $Ay\mid D$, $c\le A$ and $x^2+xy+y^2\le A^2$. As $D\le3Ay$ this yields
$$
 r^2\le Z\,(x/A)^2 ((x-y)/A)^2 (y/A). \tag{3}
$$
Here $3\cdot 2^{12}<10^6$, explaining the slack in $K$.

## 4. Effective bounds for the A and F rows

**A.** We use the notch and band bounds [as given here][alpha], with $\ell$ in place of that note's $d$. For $h\ge2$ a missed record satisfies $h\le f/\ell^2$ by [Paliy's exact higher-scale test][miss]. Indeed at $\ell\ge2$ one needs $e>2(h-1)\ell^2$, and at $\ell=1$ the bound follows from $h\le\lceil e/2\rceil+1$. Thus
$$
 f\le Z\ell,\quad \ell\le Z,\quad f\le Z^2,\quad
 hr\le \sqrt{Z f/\ell^3}\le Z,\qquad
 m\le 2f^{5/2}/(\ell^{3/2}\sqrt d)\le2Z^{7/2}/\sqrt d .
$$

At $h=1$ we have $hr\le\sqrt Z$. When $\ell\ge e$ a miss requires $e\le2$ by the band test, so (2) gives $f\le2\sqrt Z$ and $m\le 2 f^2/\sqrt d$. Otherwise put $z=e/\ell>1$. In the band formula $n=\lceil z\rceil\le2z$, $M\le e+n+1$, $j\le n z+1\le 3z^2$ and $f/e<2$. Thus a miss implies $\ell<10z^2$, so $\ell^3\le10f^2$. Since $f\le Z\ell$,
$$
 f\le10Z^3,\quad\ell\le10Z^2,\quad m\le2\sqrt{\ell f^3/d}\le200 Z^{11/2}/\sqrt d .
$$

**F.** By [the direct staircase][f3] only $h=1$, $a>b$ and $u>2v^2$ can fail, where
$$
 a=(u^2-v^2)/g,\quad b=v(2u+v)/g,\quad g=\gcd(3,u-v),\quad 0<v<u.
$$
In this case $x=b$, $A\le6u^2$ and $x/A\le3v/u$. Hence $1\le r^2\le9Z/u$, so $A\le486 Z^2$, $m\le\sqrt3 A/\sqrt d$ and $hr\le\sqrt Z$.

In every miss of A or F, $H\le1000 Z^3$. Substitution gives $Z\le L$. Thus the first two bounds of (1) follow from the row restrictions and saturation. To see the exponents let $\rho$ decrease to zero, for example $\rho=\min(1/200,\epsilon/100)$.

## 5. Residual scales and the radical test

For I and J put $q=\min(x,y,|x-y|)/A$. This equals $\min(a,b)/A$ in either case. By the [general scale construction][tails] a miss requires
$$
 h<3(\lfloor\max(a,b)/\min(a,b)\rfloor+2)\le9/q .
$$
If the minimum is $x$ or $|x-y|$, (3) gives $hr\le9\sqrt Z$. If it is $y$, then $r^2\le Z q$, so $q\ge1/Z$ and $hr\le9\sqrt{Z/q}\le9Z$. In particular a candidate with $h>9KdN^\rho$ works, since $H\le D\le N$. Combining all cases, any missed candidate in a nonsaturated class forces
$$
 dm/\operatorname{rad}(N)\le9KdN^\rho.
$$
In a saturated class the only possible failures have $m<4d\le4\operatorname{rad}(N)$. This proves the last assertion of Theorem 1, including the powerful-multiplier corollary by solving $m\le10Kd\sqrt m (dm^2)^\rho$ and choosing $\rho$ sufficiently small.

For a fixed $d$ the remaining issue in I and J is genuine. The last inequality allows squarefree multipliers coprime to $d$ of arbitrary size, and these estimates do not force the proportion $q$ to tend to zero at a missed unit scale. It would take an additional geometric or arithmetic argument to eliminate that case.

[fixed]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/FIXED.md
[rows]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/uniform-reduction/PROOF.md
[tails]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/square-class-tails.md
[sat]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/square-class-saturation/PROOF.md
[scalene]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/two-piece-construction.md
[alpha]: ../../round10/arith/alpha.md
[miss]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/ALPHA_COUNTS.md
[power]: ../../../paper.md
[f3]: ../../round9/arith/README.md
[abc]: https://github.com/openai/math/blob/d8a83e95f278/lean/OAI/NumberTheory/ABC/Effective/Main.lean
[constants]: https://github.com/openai/math/blob/d8a83e95f278/lean/OAI/NumberTheory/ABC/Effective/Statement.lean
[mit]: https://math.mit.edu/~drew/abc/
