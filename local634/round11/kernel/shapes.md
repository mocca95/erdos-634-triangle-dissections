# How many geometric questions remain in one square class?

This proves [Theorem 2](README.md). We give the bound $O(64^{\omega(d)})$ for the number of primitive shape pairs. It concerns nonsaturated even $d\equiv6\bmod8$ and **all** odd multipliers together. We use $d$ squarefree.

## 1. Which pairs to store

Use the primitive coefficients and notation of [the effective bounds](README.md), with $\rho=1/200$. Construct a table as follows.

* Enumerate coprime $0<e<f\le 1000 L^3$ for A. Keep $D=ds^2$ with $s$ odd and unit scale missed by both tests.
* For F enumerate the primitive norm pairs with $a+2b\le 1000 L^2$. Keep $D=ds^2$ with $s$ odd and unit scale missed by the direct staircase.

Thresholds can be compared after clearing rational exponents. The bounds in §§3–4 of the effective proof imply completeness. For A the tests work for every $h$ with $hf$ at least the smaller seed, so a miss at any $h$ implies a miss at 1. S never needs a decision. For F we need just one yes/no question per retained pair. For A use [Paliy's alpha interval theorem](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/GROUP1.md) to find the first feasible scale by binary search. Scale $f+1$ works by the higher-scale test, so this takes $O(1+\log d)$ queries. The implicit additive constant is huge.

A query here concerns a **specified** outer triangle and tile. It can in principle be answered by real closed field decision. Existentially quantify three vertices per tile and impose the three squared side lengths, in fixed local order. Put all vertices in the closed target and forbid a point strictly inside any two tiles by the signed area tests. All side lengths and target coordinates are algebraic. The total area is the target area by the record definition. A nonempty uncovered set would be relatively open in the target and have positive area. This makes the test exact even with reflections and T-junctions. See also [Paliy's decision methods](https://github.com/DenisUkranian/erdos-634-tilings).

Once tabulated, test each $s\mid m$ and its records. Unlisted pairs work at all scales, as does S. For a listed pair compare $m/s$ to the stored first scale, which for F is 1 or 2. Accept when any record works. The argument bounds the number of distinct shape pairs needing further geometric decisions. It does not bound the number of arithmetic records examined in producing the table by the same quantity.

## 2. The two fixed curves

Here and below $h_{\rm abs}$ is absolute logarithmic height on the projective line, with $h_{\rm abs}(\infty)=0$. Both retained lists map into rational points on curves
$$
 E_d:\quad dY^2=F(X)
$$
with the following choices.

| Row | $X$ | $Y$ | $F(X)$ |
|---|---|---|---|
| A | $e/f$ | $s/f^2$ | $(1-X^2)(2-X^2)$ |
| F | $v/u$ | $gs/u^2$ | $3(1+2X)(1+4X+X^2)$ |

Here $u,v,g$ are the F parameters from §4, uniquely determined by $u/v=(a+c)/b$ in lowest terms. In either row $X$ recovers the primitive data uniquely. Take smooth projective models, with origin the branch point at 1 in A and infinity in F. The roots are distinct. In A one can pass to a cubic by the substitution $(Z,W)=(1/(X-1),Y/(X-1)^2)$. In both cases the involution negating $Y$ is negation and $X$ has degree two.

For the following standard facts see [Silverman, The Arithmetic of Elliptic Curves, 2nd edition](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf), Chapters VIII §§1, 4–6 and 9. On identifying all twists with the fixed curve $E_1$ over the algebraic closure via $(X,Y)\mapsto (X,\sqrt d\,Y)$, the canonical height obeys
$$
 2\widehat h(P)=h_{\rm abs}(X(P))+O(1)
$$
uniformly in $d$. Indeed $X$ is an even degree-two function on the same fixed curve, or a fixed fractional linear transformation of its cubic coordinate.

Every rational point on $E_d$ other than a branch point or a point above infinity satisfies $d\le C_0\exp(4h_{\rm abs}(X))$. In lowest terms $X=i/j$, the nonzero integer $j^4F(i/j)$ equals $d$ times a rational square and hence is divisible by $d$. Its absolute value is at most $C_0\max(|i|,j)^4$. A branch point is torsion. For a rational point above infinity in A the leading coefficient requires $d=1$, and in F the point at infinity is the origin. Consequently for $d>1$ every nontorsion rational point has
$$
 2\widehat h(P)\ge\tfrac14\log d-O(1). \tag{4}
$$
This is the usual elementary lower bound for heights on quadratic twists, compare [Le Boudec, §2](https://arxiv.org/abs/1404.7738).

For retained pairs we have $f\le1000 L^3$ or $u^2\le3(a+2b)\le3000L^2$. Therefore
$$
 2\widehat h(P)\le (600/197)\log d+O(1)
$$
since $3/(1-3/200)=600/197$. If two retained points in one row are equal modulo $8E_d(\mathbb Q)$, write their difference as $8R$. By the parallelogram law and nonnegativity,
$$
 64\cdot2\widehat h(R)\le4(600/197)\log d+O(1).
$$
Since $2400/197<16$, (4) makes $R$ torsion for all sufficiently large $d$. The torsion has uniformly bounded order as a group. Indeed its image on $E_1$ has degree at most two and bounded height, so Northcott finiteness applies. Thus a coset contributes $O(1)$ retained points. The finitely many smaller $d$ contribute only a change in the absolute constant by the finite enumeration bounds of §1.

## 3. Bounding the number of cosets

For both fixed curves the branch set contains at least two rational points, so $E_d[2]$ has a rational subgroup of order two. Its quotient also has order two with trivial Galois action. Let $S_d$ consist of 2, the primes of bad reduction of the fixed cubic, and all prime divisors of $d$. The twists have good reduction outside this set, since locally at odd primes outside it the twist becomes trivial over an unramified extension, or by the cubic discriminant formula.

For clarity, the following is the weak Mordell–Weil argument with the dependence on $d$ retained. The Kummer map injects $E_d(\mathbb Q)/2E_d(\mathbb Q)$ into first cohomology with coefficients in $E_d[2]$ over the maximal extension unramified outside $S_d$ and infinity. Indeed adjoining the halves of rational points and the 2-torsion is unramified elsewhere by the argument of [Silverman, VIII.1, Proposition 1.5(b)](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf). If $2Q$ is rational and $\sigma$ is in inertia at a good odd prime, then $\sigma Q-Q$ is 2-torsion reducing to zero. Reduction is injective on 2-torsion over finite extensions by VIII.1.4, so $\sigma Q=Q$. This also treats $2Q=0$ without assuming rational 2-torsion throughout. The cocycle of a half is a coboundary exactly when the point has a rational half. Projecting the cocycle to the order-two quotient leaves in the kernel only classes coming from the rational order-two subgroup, by the cohomology exact sequence. Each of these outer first cohomology groups consists of quadratic characters, of dimension at most $1+|S_d|$ over $\mathbb F_2$, since the square class is supported on $-1$ and those primes.

It follows that the dimension modulo 2 is at most $2\omega(d)+O(1)$. Each successive factor in the filtration modulo 8 is a quotient of the group modulo 2 via multiplication by a power of 2. Thus the index modulo 8 is $O(2^{6\omega(d)})$ as claimed. This count needs no computed ranks, generators or conjectures on their distribution.
