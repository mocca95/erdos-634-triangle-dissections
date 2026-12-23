# New restrictions on congruent triangle counts

Tony Montero Canete · 23 December 2026 UTC · Partial results on [Erdős problem 634](https://erdosproblemaday.com/problem/634)

Which positive integers are the numbers of pieces in some triangle dissected into congruent triangles? Both shapes may vary, with reflections and T-junctions allowed. **The classification and the status of 6859 remain open.**

## 1. An arithmetic decision interval and a sharp minimum

[The arithmetic paper](arith/README.md) considers $N\equiv6\pmod8$ with some prime $p\equiv19\pmod{24}$ occurring to odd exponent. Let $C$ be the full part of $N$ supported on primes congruent to 3 or 5 modulo 8, and let $D$ be its least positive multiple congruent to 5 modulo 8. Write
$$
 K_p=(p^2+42p+49)/4,\qquad H_p(v)=p(p+2v)(p^2+4pv+v^2)/3.
$$
If $N<DK_p$ or no prime 7 modulo 8 occurs to odd exponent, membership requires $N\ge H_p(1)>p^4/3$. In the interval $H_p(\sqrt p/2)\le N<2p^4/3$ under the same restriction, membership is equivalent to $N=H_p(v)$ for an integer $v>0$ congruent to 1 modulo 6. The least count with $N<DK_p$ in this domain is asymptotic to $p^4/3$. The proof uses Paliy's reductions and staircase construction. The new steps are the arithmetic restrictions, the converse over this interval and the sharpness argument.

The paper also gives an exact higher-valuation test and the stronger necessary bound $2pm^2\ge H_p(43)$ for odd multipliers. For example **21,029,694 occurs**, while **20,865,078 and 21,194,310 do not**, using the cited geometric inputs. These criteria concern a different residue class from 6859.

## 2. More T-junctions are necessary

For prime $p\equiv19\pmod{24}$ a dissection realizing $p^3$ would have at least
$$
 (9p^2-22p+17)/4
$$
distinct interior T-junctions. This improves the [previous bound](../round7/relaxation.md) by $p-1$. The corollary uses Paliy's reduction to two geometric cases. The [proof for the two families](theta/README.md) is independent of that reduction. If the junction count is too small, a perimeter argument rules out components away from the identity label. The remaining directed paths cannot visit the required portions of the exterior sides. At $p=19$ the bounds are **723** in theta and **712** in double angle.

## 3. Exclusion of the 1881-piece trapezoid

The [trapezoid theorem](trapezoid.md) excludes every filling of the isosceles trapezoid with bases 190 and 1900 and legs 1539 by the tile $(81,19,90)$. This rules out the [two standard upper stacks](../round4/trapezoid.md) for the double-angle candidate at 6859. It completes the [earlier analysis](../round7/README.md) of both words on the short base. The new [row lemma](rows.md) follows the two possible orientations below a row of short edges. At a reversal it reads a shorter row backwards, retaining the protection provided by the earlier mismatches. An [independent leg argument](trap/leg.md) further restricts the words before each upper run and is not needed for the exclusion.

## 4. How much does placing the paths determine?

Under the root and path hypotheses the [signed area identity](paths.md) fixes the three area shares. Two explicit triples of paths pass this test in the actual plane, but neither can be realized by tiles. A divisibility condition has to hold separately on every supporting line. A [finite proof for five lower indices](short.md) shows that in this setting at least one path must use two or more runs beyond its number of distinct directions. This test assumes all components meet the root label. No such restriction is required in parts 1–3.

## Verification

Run the following command at the repository root with Python 3.10 or later and a C++17 compiler.

~~~sh
python3 -B local634/round8/replay.py
~~~

[The driver](replay.py) repeats the [arithmetic checks](arith/check.py), [junction estimates](theta/check.py), [row calculations](rows.py), [path witnesses](paths.py), [short projection test](../round4/short_depth.py) and [word enumeration](short.cpp). The projection test and conditional word exclusion use finite computations as part of their proofs. The other bounded parameter checks are regressions. They do not prove statements over infinite ranges.

The [research record](../../RESEARCH.md) describes the remaining obstacles. Earlier results and dependencies are indexed [here](../../RESULTS.md). OpenAI Codex (GPT-6) developed and wrote the arguments and code at the submitter's request. Separate AI agents reviewed the arguments adversarially. No independent human verification, complete check of the cited manuscripts or exhaustive priority search is claimed.
