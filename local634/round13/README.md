# An arithmetic count for every n, progressions in square classes and small 120° dissections

Tony Montero Canete · 26 December 2026 · [Erdős 634](https://erdosproblemaday.com/problem/634) · [Previous stage](../round12/README.md)

For which positive integers $n$ does **some** nondegenerate triangle admit a partition into $n$ congruent triangles? The target and tile may both vary. Allow reflected tiles, disjoint interiors, and vertices inside other edges.

## 1. An exact criterion and a counting theorem

Normalize a chosen outer side to the unit segment with the triangle above it. Count distinct configurations of the outer triangle and unordered tiles. Only the normalized geometry matters, with no labelling of the pieces. Here is an arithmetic description in both directions for every $n$.

* The [numerical rule and bijection](formula/README.md) define two integer functions $F(n),I(n)$. The answer is yes exactly when $F(n)+I(n)>0$. The normalized count is $F(n)$ when $I(n)=0$ and continuum otherwise.
* The [arithmetic substitutions](formula/packing.md) specify fixed expressions in $n$ using addition, nonnegative subtraction, multiplication, integer quotient, powers of two and bitwise AND. Intermediate integers have at most $2^{18n}(n+1)^{O(1)}$ bits. The specification uses no calls to an oracle for a geometric existence question.
* A [weighted enumeration of trees](formula/bound.md) gives $F(n)+I(n)<687^n$, in particular a bound on every finite count. It uses the two ends of each straight interface and controls dependence between the three sides of a piece by Hölder's inequality. This is a bound on the successful contributions, not a time bound.
* At $n=3$ the normalized count is exactly seven. Two enumerations give the same values through $n=4$. The occupied terms at one, two and four include continua.

This is a formula for the whole set in the sense of an arithmetic membership test. Its intermediate integers preclude literal evaluation for interesting open cases such as $6859$. It leaves the structural classification by families and scales unresolved. We submit it for review as a partial contribution to that problem.

**Prior work.** Decidability and arithmetic support criteria were already available. See Paliy's [matrix formula](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/POLYNOMIAL.md), [separator method](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/SEPARATOR.md) and [whole-side maps](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/SHAPES.md). His [angle and shape results](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/INFINITE.md) include the seven rank-one relations, the 48-entry list, the minimum angle for rank two, the bound of two isolated shapes per map and the characterization of the continuum cases by $n=k^2,2k^2$. The [shape note](formula/angles.md) derives the facts needed for our tests. Our earlier [weighted recurrence](../weighted.md) applied outside a classical set. The aim here is one canonical exact count for all inputs with a controlled arithmetic expression, including the treatment of ties and minimal seams. We make no priority claim for the decision problem.

## 2. A limitation of congruence classifications

For squarefree $d$ put $U_d=\{m\ge1:dm^2\text{ is attainable}\}$. The [progression theorems](progressions/README.md) test when a progression contains infinitely many members, infinitely many nonmembers, or both. The negative test uses only divisors of the gcd of the residue and modulus on odd progressions. The positive test assumes generators for at most three specified Mordell–Weil groups in any rank. With ranks at most one we also test whether any eventual period exists and give divisors describing the periodic tail when it does.

[Many classes have no eventual period](progressions/many.md). For every fixed $0<\tau<1/14$ and all large $X$, at least $c_\tau\sqrt X$ squarefree $d\le X$, all $6\bmod16$, have the following properties simultaneously, for a constant $c_\tau>0$.

1. Their first odd member $m_1(d)$ satisfies $X^\tau<m_1(d)\ll d^4$.
2. On every progression $m\equiv r\bmod M$ with $r$ odd and $M$ even, members have positive relative density.
3. When $\gcd(r,M)\le X^\tau$, nonmembers also have positive relative density there.

This last theorem needs neither generators nor rank assumptions. The proofs use the geometric reduction and constructive tails cited in the [square-class inputs](../round11/kernel/README.md#2-arithmetic-inputs-and-test). These external inputs are separate from the direct proof of the counting formula.

## 3. A constructive advance at small scales

Take coprime integers $a>b>0$ with $c^2=a^2+ab+b^2$ a square. Set $z=a/b$. The [new closing trapezoid](closure/README.md) gives the I120 count $h^2b(a+2b)$ for each integer $h$ at or above the indicated threshold, omitting only the listed records from the guarantee.

| Range | Threshold | Omissions in this theorem |
|---|---:|---:|
| $1<z\le1.30$ | 3 | 15 |
| $1.83<z\le1.98$ | 4 | 2 |
| $2.17<z\le2.32$ | 5 | 3 |

The first row also gives F1 with count $h^2b(a+b)$. Combining with the [preceding ranges](../round12/iso/families.md), the uninterrupted I120 ranges from $z=1$ extend to $8/7,77/40,24/11$ respectively, with endpoints excluded. The same note gives larger intervals up to $O(X^{1/4})$ omitted records of starting count at most $X$, and shows why two particular closing rules cannot go farther. None of the twenty omitted pairs is ruled out for arbitrary dissections.

## 4. Reproduction, review and open questions

From the repository root, using recent Python 3 with assertions enabled and only the standard library, run

~~~sh
python3 -B local634/round13/replay.py
~~~

The [runner](replay.py) and [recorded output](checks.txt) cover the following checks.

* Two independent map enumerations through four tiles share the final shape tests. Rational factorizations test the root code separately. The packed operations are tested on small arrays. The five large single-word tests use actual layouts of 160, 480, 7560, 9464 and 16200 pieces. They do not enumerate all layouts at those sizes.
* The [curve checks](progressions/check.py) and [second calculation](progressions/recheck.py) test finite field counts and rational identities. The infinite statements follow from the proofs.
* The [finite construction certificates](closure/check.py) are part of the proof for small parameters. An [independent reconstruction](closure/independent.py) uses the same witness generator but a different enumeration and geometry check. It verifies all 52,931 successful I120 boards in the new finite ranges and also 27,684 F1 boards. Further tests include 2,797 deliberately corrupted witnesses and 2,721 large examples.

OpenAI Codex (GPT-6) developed the arguments and code. Separate AI agents reviewed the mathematics adversarially and independently repeated key computations. This is a preprint without human refereeing or a machine-checked formal proof. External formalizations have not been rebuilt.

A concrete next question is whether separator decompositions can count the normalized configurations without duplication, retaining only enough metric information to reject common interior cuts. This would address the cost of the general formula. For the three constructive intervals, a different terminal dissection is needed to pass the proved limits. The present results give no verdict at $6859$.
