# Which arithmetic progressions in a square class contain both answers?

Tony Montero Canete · [Stage 13](../README.md)

Let $\mathcal S$ be the set in [Erdős 634](https://erdosproblemaday.com/problem/634). For fixed positive squarefree $d$ consider the set
$$
 U_d=\{m\ge1:dm^2\in\mathcal S\}.
$$
The question here is whether a given arithmetic progression contains infinitely many members, infinitely many nonmembers, or both. The tests below use no geometric decisions at small scales.

* In **arbitrary rank**, the three alternatives are determined by finite calculations given Mordell–Weil generators of at most three explicit elliptic curves. The same holds for testing whether any specified integer is an eventual period. A positive answer about infinitely many nonmembers requires only the divisor test in §1.
* If all the relevant curves have **rank at most one**, we give a finite criterion for whether **any** eventual period exists and, when it does, a list of at most three divisors determining membership beyond finitely many exceptions. Here too we use generators as input.
* For every $0<\tau<1/14$ [at least $c_\tau\sqrt X$ squarefree integers](many.md) $d\le X$ have **no** odd member $m\le X^\tau$ while **every** progression of odd integers $m\equiv r\bmod M$ with $\gcd(r,M)\le X^\tau$ has positive relative density of each answer. This last result requires no generators or rank hypotheses.

These statements are about the original existence question. They leave individual small scales open. The progression tests apply to the nonsaturated classes of the [earlier reduction](../../round11/kernel/README.md#2-arithmetic-inputs-and-test). Its other cases have a positive tail. Paliy already proved [nonperiodicity for class 38][audit], [density results][density] including [effective density for every fixed class][october] and [a general arithmetic test][fixed]. The [earlier class 770 calculation](../../round11/class770/README.md) used a divisibility sequence. Here the local tests also use rational points **outside** the real intervals defining suitable tiles.

## 1. A criterion for infinitely many negative answers

Take $M>0$ even, $r$ odd and $g=\gcd(r,M)$. This describes any progression of odd integers, by adjoining the parity restriction if necessary. Even multipliers are eventually positive for any fixed $d$. For odd multipliers first apply the [saturation test](../../round11/kernel/README.md#2-arithmetic-inputs-and-test). Assume hereafter it fails. In particular $d$ is even and $d\ne 2,6$.

Make a set $\mathcal D$ of odd positive integers $s$ for which $ds^2$ is a primitive coefficient in one of the following rows. We include all primitive parameters, with no restriction on the scale at which construction becomes possible.

| Row | Coefficient | Parameters |
|---|---|---|
| A | $(f^2-e^2)(2f^2-e^2)$ | $0<e<f$, coprime |
| S | $(2f^2-e^2)(3f^2-e^2)$ | same |
| F | $3(a+2b)(a+b)$ | $a,b>0$ coprime, $c^2=a^2+ab+b^2$ an integer square |
| I | $(a+2b)b$ | same |
| J | $(2a+b)(a+b)$ | same |

By the cited reduction, with its external geometric and construction inputs, all odd members are multiples of some $s\in\mathcal D$, and for each such $s$ every sufficiently large odd multiple is a member. For any specified $s$ the test is finite by factoring $ds^2$ or using the bounded parameters. For instance $f^2\le ds^2$ and $a,b\le ds^2$. No effective abc estimate is needed.

**Theorem 1.** On $m\equiv r\bmod M$ the relative density of members exists.

1. If some $s\in\mathcal D$ divides $g$, only finitely many nonmembers occur.
2. If no such $s$ divides $g$, the relative density of nonmembers is positive.
3. Members have positive relative density exactly when some $s\in\mathcal D$ satisfies $\gcd(s,M)\mid g$. If this fails there are no members at all.

In particular the test for infinitely many nonmembers always involves just the divisors of $g$. Sections 2–4 give the other finite test.

**Proof.** By [Paliy's count of primitive witnesses, §3][fixed], for fixed $d$ there are at most $O_d((1+\log Y)^{C_d})$ elements $s\le Y$. Thus $\sum_{s\in\mathcal D}1/s<\infty$. In the progression the union of multiples for a finite set of $s$ has a density, unchanged if for each $s$ we keep only sufficiently large multiples. The upper relative density of the remaining union is at most $M\sum_{s>Y}1/s$ by counting all multiples through a variable bound. This proves existence of the density and equality with the density of the union. Assertions 1 and 3 follow from the sufficient tails and the Chinese remainder theorem.

For assertion 2 the relative probability of $s\mid m$ is $u_s=\gcd(s,M)/s$ when compatible, zero otherwise. For any finite list the probability of avoiding all these divisibilities is at least $\prod_s(1-u_s)$. Indeed the prime valuations truncated at the relevant exponents are independent under the uniform distribution on the progression modulo the common multiple of all moduli. Each avoidance indicator is decreasing in those coordinates. Two decreasing functions of one independent coordinate have nonnegative covariance by averaging the product of their differences on two independent copies. Induct on the number of coordinates by conditioning and then on the number of indicators, whose products are also decreasing. Under the hypothesis of assertion 2 all $u_s<1$ and their sum is finite. Thus the product stays positive in the limit.

## 2. Three curves for five rows

Write $E(D;u,v)$ for the curve
$$
 Y^2=X(X^2-uDX+vD^2).
$$
Use the following table, with a square class condition on $X$ in $\mathbb Q^*/\mathbb Q^{*2}$. Put $h=3/\gcd(3,d)$ and $D_F=3d/\gcd(3,d)^2$. Omit F for $d\equiv2\bmod8$ and I,J for $d\equiv6\bmod8$ by the [residue calculation](../../round11/kernel/README.md#2-arithmetic-inputs-and-test). In particular there are at most three curves.

| Row | $D$ | $(u,v)$ | $k$ | class of $X$ | interval for $z=X/(kD)$ | $w$ |
|---|---|---|---|---|---|---|
| A | $d$ | $(3,2)$ | 1 | 1 | $(2,\infty)$ | 1 |
| S | $d$ | $(5,6)$ | 2 | 2 | $(3/2,2)$ | 1 |
| F | $D_F$ | $(3,3)$ | 1 | 1 | $(1,2)$ | $h$ |
| I | $d$ | $(3,3)$ | 1 | 1 | $(2,\infty)$ | 1 |
| J | $d$ | $(3,3)$ | 1 | 1 | $(1,2)$ | 1 |

For an ordinary point of the prescribed class write $z=A/B$ in positive lowest terms and put
$$
 t(P)=\sqrt{AB/D},\qquad s(P)=w t(P).
$$
All $D$ in the table are even squarefree integers greater than 2. Since $DA/B=X/k$ is a rational square, $AB=Dt(P)^2$ with integral $t(P)$. We require $t(P)$ odd.

**Parametrization.** The values $s(P)$ with the indicated real intervals and parity are exactly $\mathcal D$. For A and S write $k=1,2$ respectively. The equation gives
$$
 \frac{Y^2}{X/k}=(kD/B)^2(A-B)(kA-(k+1)B).
$$
In the intervals these last two integer factors are positive and coprime, hence respectively $f^2,e^2$. Then $A=(k+1)f^2-e^2$, $B=kf^2-e^2$ and the strict interval gives $0<e<f$ for S. For A it gives $e>0$ and $e^2=f^2-B<f^2$. Conversely a primitive pair gives coprime $A,B$ and the same identity supplies $Y$.

In the last three rows the square condition is
$$
 (YB/D)^2/X=A^2-3AB+3B^2=c^2 .
$$
For F use $(a,b)=(2B-A,A-B)$, for I use $(A-2B,B)$, and for J use $(A-B,2B-A)$. Each transformation preserves coprimality. In F the coefficient is $3AB=d(ht(P))^2$, in I and J it is $AB$. Conversely the coefficient and the norm give the point by the same equality. In F, $3AB=ds^2$ forces $h\mid s$. This proves both directions.

### Torsion and components

We use standard facts on reduction, formal groups, Mordell–Weil and the descent homomorphism in [Silverman, Chapters IV, VII, VIII and X.4][sil]. The map $P\mapsto [X]$ extends to a homomorphism by assigning the identity $O$ class 1 and $T=(0,0)$ class $v$. Every rational torsion point on these curves is killed by 2. Here is a verification.

Over $\mathbb Q(\sqrt D)$ each curve is isomorphic to its fixed curve with $D=1$. At primes above 5 and 7 the fixed curve has good reduction. Its groups over the degree-two residue fields have the following orders, including any degree-one group as a subgroup.

| $(u,v)$ | $\#E(\mathbb F_5)$ | $\#E(\mathbb F_7)$ | $\#E(\mathbb F_{25})$ | $\#E(\mathbb F_{49})$ |
|---|---:|---:|---:|---:|
| $(3,2)$ | 8 | 8 | 32 | 64 |
| $(5,6)$ | 4 | 12 | 32 | 48 |
| $(3,3)$ | 6 | 12 | 36 | 48 |

The [short check](check.py) counts directly. Prime-to-residue-characteristic torsion injects under reduction. Only 2 and, in the last case, 3 can occur as prime factors of the torsion order. In the last case put $x=X-D$, giving $Y^2=x^3+D^3$. For order 3 equality of the abscissae of $2P$ and $P$ would give $x(x^3+4D^3)=0$ by the tangent formula. Neither alternative gives a rational point since $D$ is nonsquare and 4 is not a rational cube. The nonidentity points killed by 2 have respective square classes $2,D,2D$ in A, $6,2D,3D$ in S, and $3$ on the last curve. In each list the entries are distinct and nontrivial. Thus no such point can be twice a rational point. This proves the assertion and shows that none of the required ordinary points is torsion. In S none of the listed classes equals 2.

For A and S we need the real component containing $O$, respectively $X\ge2D$ or $X\ge3D$, with $O$ included. The last curve is connected over the reals. Each desired interval has nonempty open preimage in the component of $O$. This component is a circle group by the real Lie group structure of an elliptic curve. Every nontorsion rational point in it has dense multiples there.

## 3. Local tests at every prime

For each prime $p$ and $j\ge1$ put
$$
 F_{p,j}=\{O\}\cup\{P\in E(\mathbb Q_p):v_p(X(P))\le-2j\},
 \qquad K_{p,j}=F_{p,j}+\{O,T\}.
$$
The first is the open formal group subgroup of parameter valuation at least $j$ on this integral equation, even at bad primes. Indeed when $v_p(X)<0$ the equation forces $3v_p(X)=2v_p(Y)$, so $q=-X/Y$ has valuation $-v_p(X)/2$. Conversely the expansions at $O$ start with $X=q^{-2}+\cdots$, $Y=-q^{-3}+\cdots$. They and the formal addition law have integral coefficients by [Silverman, Chapter IV][sil], giving the subgroup without any minimality assumption. The second group is also open and has finite index by compactness.

For any ordinary point in the required square class, the following equivalence holds for all odd primes, and also at 2 in A and in the last three rows.
$$
 p^j\mid t(P)\quad\Longleftrightarrow\quad P\in K_{p,j}. \tag{1}
$$
In S the integer $t(P)$ is always odd.

Indeed $X(P)=kDA/B$ and $X(P+T)=vD B/(kA)$. For $p\nmid kv$, the two valuations in some order are $-2v_p(t)$ and $2v_p(D)+2v_p(t)$. At 3 in S or in the last three rows the factor $v$ contributes an extra unit of valuation in the second coordinate. In the last three rows $3\nmid A$ since otherwise the norm square has valuation one. In S one has $9\nmid A$, since $(A-B)(2A-3B)$ would have valuation one. Thus at 3 a positive $v_3(t)$ can only occur from $B$, and the criterion holds also when $v_3(t)=0$.

At 2 in A the product $(A-B)(A-2B)$ is a square. If $A$ is even, $4\mid A$ would give valuation one, so $v_2(A)=1$ and $t$ is odd. If $B$ is even the first coordinate has valuation $-2v_2(t)$ and the other has positive valuation. This proves (1) in A. In S, $AB$ is even so $A-B$ is odd. On the required real component the relatively prime factors $A-B$ and $2A-3B$ are squares, say $f^2,e^2$. With $f$ odd, $A=3f^2-e^2$ and $B=2f^2-e^2$ have product of valuation one whether $e$ is even or odd. On the other component the two factors are both negatives of squares and the same valuation argument applies.

## 4. A finite progression test in arbitrary rank

Suppose generators for each required $E(\mathbb Q)$, including torsion, are available. For each row apply the following tests on the group.

* Impose the square class in §2 and the real component of $O$.
* Impose $P\notin K_{2,1}$ in all rows except S.
* For every odd $p\mid M$ with $v_p(g)<v_p(M)$ set $j=1+v_p(g)-v_p(w)$. Reject the entire row when $j\le0$. Otherwise impose $P\notin K_{p,j}$.

**Theorem 2.** There are infinitely many members on the progression if and only if at least one row of positive rank passes all these tests simultaneously on some coset of a finite-index subgroup. The tests are finite given the generators. No algorithm to find such generators in every case is assumed.

Indeed all imposed conditions come from finite quotients. The real component and square class maps have exponent two. For each generator and each $K_{p,j}$ find a positive multiple in that subgroup by exact rational enumeration, which terminates by finite index. Membership is tested by the valuations of $X$ at a point and its translate, treating $O,T$ separately. Take a common multiple of all these indices and 2, then enumerate the coefficients of the generators modulo this common multiple. This tests exactly the stated constraints. If the rank is positive, a surviving coset contains a translate of the integer multiples of a nontorsion point in the real component of $O$. Density on that circle supplies the actual strict interval, keeping every finite condition. By (1) these give exactly $\gcd(s(P),M)\mid g$. Conversely any eligible record passes the finite tests. Rank zero supplies no records by the torsion calculation. Theorem 1 finishes the proof.

In particular to test an even proposed eventual period it suffices to check all odd residues for absence of a mixture. For an odd proposed period use twice that modulus and require the eventual answers to agree on the two lifts. In any rank, existence of *some* eventual period is equivalent to the multiples of $\mathcal D$ on odd integers being the union of the multiples of a finite subset. Indeed for an even eventual period $M$ every eventually positive residue has a witness dividing $M$ by Theorem 1. Each $s\in\mathcal D$ has infinitely many large multiples congruent to $s$ modulo $M$, so one of those finitely many witnesses divides $s$. Conversely a finite list has a common scale cutoff for its tails. This equivalence alone supplies no bound on a possible period in high rank.

## 5. Removing the search for a period in ranks zero and one

For each positive-rank row now suppose the group has rank one. In A and the last three rows the subgroup of square class 1 is infinite cyclic, by the homomorphism and torsion calculation. Choose its generator $P$. In S first test the existence of square class 2. When present all its points are odd multiples of a single $P$ in that class. In fact write $Q$ for a generator modulo torsion. Even coefficients of $Q$ give only torsion classes. For an odd coefficient the required torsion adjustment is unique because the map on torsion is injective. Absorb that adjustment into $P$ and use the fact that all torsion is killed by 2.

In A and the last three rows, if $t(P)$ is even every multiple has even $t$ by (1). If $t(P)$ is odd, $t(2P)$ is even. For the last three rows this follows from
$$
 z(2P)=\frac{(A^2-3B^2)^2}{4AB(A^2-3AB+3B^2)}.
$$
The numerator is odd, and the denominator divisible by 8. In A, odd $t$ forces $A$ even and $B$ odd. Indeed if $v_2(B)=1$ then $(A-B)(A-2B)\equiv3$ or $7\bmod8$. Use
$$
 z(2P)=\frac{(A^2-2B^2)^2}{4AB(A-B)(A-2B)}.
$$
Here $v_2(A)=1$, the numerator has valuation two, and $A-2B$ has valuation at least two by the square condition. Thus the reduced denominator is divisible by 8. In both cases the subgroup in (1) pulls back to precisely the even indices. Consequently only odd multiples enter in all rows, preserving the real component of $P$.

Discard all rank-zero rows and any row where the indicated $P$ is absent, belongs to the wrong real component or has even $t(P)$. For every remaining row write $b=w t(P)$, retaining the value even if $P$ lies outside the strict interval. Combine I and J into one entry when present. This gives a list $\mathcal B$ of at most three odd integers.

**Theorem 3.** In Theorem 1, assertion 3 can now be tested by
$$
 \exists b\in\mathcal B:\quad \gcd(b,M)\mid g .
$$
Moreover $U_d$ is eventually periodic if and only if every $b\in\mathcal B$ is divisible by some $s\in\mathcal D$. This is a finite divisor test. If it passes, the odd members beyond finitely many exceptions are exactly the multiples of some $b\in\mathcal B$.

Indeed (1) shows that $b$ divides every eligible $s$ in its row. Conversely all the finite conditions on an eligible $b$ persist on indices congruent to 1 modulo a suitable even integer, and those multiples are dense on the circle. Equivalently apply Theorem 2 to the coset containing $P$. This proves the progression test. If a $b$ has no record dividing it, for every even $M$ the progression $r=b$ has both answers with positive relative density by Theorem 1. If every $b$ has a record dividing it, all sufficiently large multiples of each $b$ work by the corresponding tail. This proves the assertions.

**Finite exceptions in the periodic case.** For each $b$ choose a witnessing $s_b\mid b$ and a sufficient scale threshold $H_b$ for that record, as in [the earlier construction bounds](../../round11/kernel/README.md#4-effective-bounds-for-the-a-and-f-rows). For example one can take $f+1$ for A, one for S and $3(\lfloor\max(a,b')/\min(a,b')\rfloor+2)$ for a norm tile of legs $a,b'$. Only odd multiples of the listed $b$ below $\max_b s_b H_b$ could then need individual decisions. If $b/s_b\ge H_b$ for each entry, the divisibility criterion is exact for all odd multipliers. With an empty list no odd multiplier works.

For instance in [class 770](../../round11/class770/README.md) only the common I,J curve is needed and the generator has $z=22/35$, $b=1$. No record has $s=1$. Every progression of odd integers contains a positive density of members, and has positive density of nonmembers precisely when none of its gcd's divisors is a record. In particular **every coprime progression of odd integers has both answers with positive density**.

[audit]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/final-synthesis-oct7/STRUCTURAL_AUDIT.md
[density]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/final-synthesis-oct7/DENSITY_AUDIT.md
[fixed]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/FIXED.md
[sil]: https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf

[october]: https://github.com/DenisUkranian/erdos-634-tilings/tree/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/updates-2026-10-10/expanded/erdos634_effective_density_2026-10-09
