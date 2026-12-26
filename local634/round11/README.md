# Square classes, forced grids and the limits of two geometric constructions

Tony Montero Canete · 26 December 2026 · [Erdős problem 634](https://erdosproblemaday.com/problem/634)

Determine all positive integers $N$ for which some nondegenerate Euclidean triangle can be dissected into $N$ congruent triangles. The interiors are disjoint, reflections are allowed and there may be T-junctions. **The complete problem and the case $N=6859$ remain open.** These are partial results for external review. The [preceding paper and correction](../round10/README.md) are part of the same follow-up to [AERPFQ](https://erdosproblemaday.com/submission/aerpfq).

## The first candidate for odd multipliers in square class 770

The [class 770 theorem](class770/README.md) excludes every $770m^2$ with $m$ odd and
$$
 1\le m<112233488256123.
$$
This interval is proved using a rank-one elliptic curve and divisibility. It was not enumerated. The endpoint leaves a single specified isosceles problem with a $120^\circ$ tile. An [explicit pair of conflicting requirements](class770/count.md#why-the-first-candidate-resists-one-known-geometric-approach) prevents the cited strip argument from deciding that case.

The procedure uses at most $\sqrt{\log m}$ positive indices, allowing the empty list when $m=1$. No eligible index proves impossibility. Two eligible indices already guarantee a construction. For one index the test either constructs a dissection or gives just one fixed pair of shapes and the scale still to decide. There are infinite sequences of both positive and negative decisions. The [counting result](class770/count.md) gives the density to absolute error below $10^{-92}$ and a convergence estimate. Neither result for 770 requires abc.

## How close the arithmetic test is to a classification

Write $N=dm^2$ with $d$ squarefree. We use [Paliy's test and geometric inputs](kernel/README.md#2-arithmetic-inputs-and-test).

* For **every** fixed $d$, among $m\le X$ the test can disagree with existence at most $O_d((1+\log X)^{C_d})$ times. The [proof using elliptic logarithms](kernel/remaining.md) also bounds simultaneous I120 and F4 candidates left by the scale test in nonsaturated classes by $O(9^{\omega(d)})$, independently of $m$. At rank at most one, at most one such candidate remains. These results do not require abc.
* The [effective last-exception theorem](kernel/README.md) gives cutoffs $O_\epsilon(d^{5+\epsilon})$ on $m$ for $d\equiv6\bmod16$ and $O_\epsilon(d^{3/2+\epsilon})$ for $d\equiv14\bmod16$. For arbitrary $d$ the test is exact when $m>C_\epsilon\operatorname{rad}(N)N^\epsilon$. This part invokes the external effective abc theorem. The constants are impractical.
* For nonsaturated $d\equiv6\bmod8$, [one table for all odd multipliers](kernel/shapes.md) needs at most $O(64^{\omega(d)})$ primitive shape pairs and $O(1+\log d)$ geometric queries per pair. This bounds the number of questions, leaving the cost of each decision separate.

## What the geometric arguments exclude

* [The theta frame](alpha/README.md) has an exact test under the stated cuts and direction hypotheses. A vertical boundary integral restricts the lower pentagon even after rearrangement. At unit alpha scale these rearrangements cannot improve the band bound.
* [Outside banks at 6859](banks/README.md) can force triangular grids with scale up to nine. Among the 1,488 connected local transitions with a 76-tile terminal, the first contact test rejects 32 in each family, allowing siblings. These are unrelated to the 32 trapezoid positions from [stage five](../round5/README.md). With a sole child at the attachment and eight isolated phases on each side, at most 462 candidates in double angle and 314 in theta pass. The tests do not supply a surrounding tiling.

## Reproduction

Run at the repository root using Python 3.10 or later with assertions enabled. No packages or downloads are needed.

~~~sh
python3 -B local634/round11/replay.py
python3 -B local634/round11/class770/decide.py 112233488256123
~~~

[Recorded output](checks.txt) · [Class 770 certificate](class770/check.py) · [Arithmetic checks](kernel/check.py) · [Frame checks](alpha/check.py) · [Grid and contact checks](banks/check.py)

The descent and the finite contact exclusions use exhaustive integer tests in the proofs. The other parameter sweeps are checks of formulas. The second command takes a positive odd multiplier and reports the decision or remaining shape. In that example it reports an undecided I120 problem.

OpenAI Codex (GPT-6) developed and wrote the results at the submitter's request. Other AI agents reviewed the arguments adversarially and independently repeated key computations. No human peer review, exhaustive priority search or fresh build of the external formalizations is claimed.
