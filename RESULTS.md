# Congruent triangle dissections after the first two papers

Tony Montero Canete · 26 December 2026 · Follow-up on [Erdős problem 634](https://erdosproblemaday.com/problem/634)

**Partial results for review.** The problem asks for all positive integers that occur as the number of congruent triangular pieces of some nondegenerate triangle. Reflections and partial edge matches are allowed. The linked proofs leave both the full classification and the existence question for 6859 open. This guide covers the work following the [first two papers](README.md). File paths retain the original research directory names.

## Latest results

The [tenth-stage guide](local634/round10/README.md) gives [two-term asymptotic formulas](local634/round10/arith/README.md) for distinct attainable counts in the whole progression 6 modulo 16 and in a specified subset of 14 modulo 16. It [quantifies the counts left open by the stated constructions](local634/round10/arith/alpha.md).

At 6859 a realization would need [at least 835 interior T-junctions in theta or 814 in double angle](local634/round10/area/README.md). The [small-terminal bounds](local634/round10/small/README.md) are 919 and 890. [Position constraints](local634/round10/positions/README.md) and [depth bounds](local634/round10/positions/depth.md) restrict the remaining trees. The [area correction](local634/round10/README.md#correction-to-the-preceding-version) strengthens the previous double-angle exclusion.

## Ninth stage

The [ninth-stage guide](local634/round9/README.md) gives a [direct F3 construction](local634/round9/arith/README.md) covering every integral scale at least two and extending the unit bound to about $8v^2$. The [unit bound is sharp for the stated profiles](local634/round9/arith/limit.md). [An infinite sequence of counts](local634/round9/arith/counts.md) has unique primitive parameters under the cited reductions.

At 6859 the [double-angle](local634/round9/extreme/README.md) and [theta](local634/round9/extreme/theta.md) arguments exclude all configurations in which every owner meets the root, without a bound on returns to a direction. A realization would require [a mixed parent with unequal even and odd transfers](local634/round9/tree/transfer.md) and [at least 789 interior T-junctions in theta or 766 in double angle](local634/round9/consequences.md).

## Previous results

The [eighth-stage guide](local634/round8/README.md) links the [arithmetic decision intervals](local634/round8/arith/README.md), the [stronger junction theorem](local634/round8/theta/README.md), the [full exclusion of the 1881-piece trapezoid](local634/round8/trapezoid.md), the [path area test](local634/round8/paths.md) and a [conditional bound on repeated directions](local634/round8/short.md). The necessary bound for prime cubes in the indicated progression is $(9p^2-22p+17)/4$. The separate bounds of 723 and 712 at 6859 are superseded above. The trapezoid exclusion completes the earlier analysis of the mixed and all-short cases for the two standard upper stacks.

## Earlier geometry for prime cubes

For primes $p\equiv19\pmod{24}$ a dissection realizing $p^3$ would have at least $(9p^2-26p+21)/4$ distinct interior T-junctions and three tile-disjoint ordinary grids of at least $(p-1)^2/4$ tiles each. See the [proof guide](local634/round7/README.md), [grid theorems](local634/round7/grids.md), [junction count](local634/round7/junctions.md) and [prime-cube deduction](local634/round7/relaxation.md). At $6859$ the lower bounds are 705 in theta and 694 in double angle. The [examples](local634/round7/counts.py) saturate these bounds in the signed-count relaxation alone. The seventh stage also excludes the [mixed upper word of the 1881-piece trapezoid](local634/round7/mixed.md) in double angle and limits the [remaining all-short case](local634/round7/gap.md).

## A direction bound for a family of cubes

For a prime $p\equiv19\pmod{24}$ a dissection into $p^3$ pieces would require **at least seven unoriented edge directions**. Start with [the statement and proof map](local634/geometry.md). The arithmetic reduction to two isosceles families is due to [Paliy](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-19/nov19/powers/POWERS.md). The geometric argument uses [a bound on signed counts](local634/current.md) and separate equality arguments for [theta](local634/theta.md) and [double angle](local634/double.md). Directions on opposite rays count once. Further restrictions on a short interval of orientation indices are conditional on that interval.

## A vertex test without an orientation restriction

For $19^3=6859$ the two residual tests have the following lengths.

| Family | Equal sides | Base | Tile |
|---|---:|---:|---|
| Theta | 3610 | 3249 | 90, 19, 100 |
| Double angle | 3249 | 3610 | 81, 19, 90 |

[Follow whole edges toward an exterior side](local634/round4/projection.md). Dividing perpendicular distance by the sine of the base angle turns it into a sum of nonnegative contributions. The bound on consecutive turns makes the relevant direction range finite even at T-junctions. [The integral sums](local634/round4/monoids.md) and [a tangential bound](local634/round4/tangent.md) give necessary conditions in both families. The exact witnesses for the arithmetic relaxation do not supply tiles.

For instance, in theta write a point as $x+zy$, where $|z|=1$, $z+1/z=9/10$ and the imaginary part of $z$ is positive. The gap from the right side is $3249-x-0.9y$. The [test position for 361 pieces](local634/round4/core.md) forces a vertex at $(784,2160)$, with gap 521. Every allowed integral sum congruent to 521 modulo 19 is at least 540. The triangle is therefore impossible at that position, irrespective of how it or its complement is filled.

## Which partial tilings extend?

**Update.** [The theorem for real heights](local634/round6/README.md) excludes every translation of the six-layer trapezoid in the indicated orientation. This includes [all 32 positions at integral height](local634/round5/README.md) in the table below. For nonintegral heights, a joint projection test gives 4088 candidate placements, the two banks of the bottom edge reduce these to 40, and geometric arguments exclude the rest. The 361-piece triangle in other surroundings remains open.

[Local rigidity](local634/round3/grid.md) and [an exchange](local634/round3/shell.md) describe the two fillings of the enlarged tile and a way to surround it. The [seven-layer exclusion](local634/round3/margin.md) and [half-turn exclusion](local634/round3/turned.md) concern specified orientations.

For the six-layer theta trapezoid with long side below, the vertices are
$$
(d,h),\quad (d+1501,h),\quad (d+1501,h+1710),\quad(d+361,h+1710).
$$
It contains 2641 tiles. With **integral $h$** the original tests leave at most 32 translations. The horizontal offset $d$ can initially be real.

| $h$ | Remaining $d$ after those tests | Count |
|---|---|---:|
| 19 | 0, 19 | 2 |
| 38, 57, 76, 95, 114, 133, 152 | 0, 19, 38 | 21 |
| 171 | 0, 17.1, 19, 36.1, 38, 55.1 | 6 |
| 190 | 0, 19, 38 | 3 |

The proof runs through [parallel segments](local634/round4/parallel.md), [horizontal rows](local634/round4/rows.md), [the ninth height](local634/round4/ninth.md), [the right cut](local634/round4/drop.md), [a strictly decreasing walk](local634/round4/strict.md) and [the final angle on the exterior](local634/round4/terminal.md). This last argument also excludes [a 2886-piece patch](local634/round4/frontier.md). The [necessary shift congruence](local634/round4/shifts.md) illustrates the remaining compatibility problem. No hypothesis that an arbitrary tiling has to contain this trapezoid is justified here.

Other approaches include [the central orientation interval](local634/round3/central.md), [a single reversal](local634/round3/single.md) and its [horizontal](local634/round4/horizontal.md) and [oblique](local634/round4/oblique.md) shared-edge cases, as well as a [conditional obstruction for double angle](local634/round4/macro_general.md) and [a residual trapezoid](local634/round4/trapezoid.md).

## Decision methods and reproducibility

[Four recurrences](local634/recurrence.md) and [the weighted version](local634/weighted.md) use fixed direction alphabets and five integer coefficients. The decision method can be very large. [Earlier decision results](local634/README.md) and [limits of certain computational models](local634/limits.md) are discussed separately.

Use Python 3.10 or later with assertions enabled and a C99 compiler available as `cc`. From the repository root, the main geometric checks run with

```sh
python3 -B local634/round3/replay.py
python3 -B local634/round4/replay.py
python3 -B local634/round5/replay.py
python3 -B local634/round6/replay.py
python3 -B local634/round7/replay.py
python3 -B local634/round8/replay.py
```

The first two drivers compare 8 and 13 transcripts, respectively. The third runs 11 further checks. The fourth proves an index cutoff and checks the signed lists, local sectors and area conditions. The fifth checks the signed examples and local projection tests. The sixth additionally requires a C++17 compiler and verifies the new arithmetic and geometric calculations. See [the earlier checks](local634/README.md), [stage three](local634/round3/README.md), [stage four](local634/round4/README.md) and the [research log](RESEARCH.md) for the other programs, dependencies, failed approaches and limitations.

OpenAI Codex (GPT-6) developed and wrote these arguments and programs at the submitter’s request. Additional AI agents conducted adversarial reviews. No independent human verification, exhaustive novelty search or revalidation of all external results is claimed.
