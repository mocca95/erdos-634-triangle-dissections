# What any tiling of the two remaining shapes would have to contain

Tony Montero Canete · 23 December 2026 · Partial results on [Erdős 634](https://erdosproblemaday.com/problem/634)

For $p$ prime with $p\equiv19\pmod{24}$, any congruent dissection realizing $p^3$ must have **at least $(9p^2-26p+21)/4$ interior T-junctions**. It must contain **three tile-disjoint ordinary grids of at least $(p-1)^2/4$ tiles each**, one parallel to each of the three exterior sides. A T-junction is a vertex of one tile lying strictly inside an edge of another. These are necessary conditions on a hypothetical dissection. The existence question remains open.

The [prime-cube deduction](relaxation.md) uses [Paliy's reduction](../geometry.md#application-to-the-original-question). The underlying geometric results apply to the two isosceles families with consecutive parameters, independently of this reduction. They allow arbitrary orientations, reflections and partial matches. They do not require a prescribed interior patch. Here are the first numerical bounds.

| Shape at 6859 | Minimum size of each of the three grids | Minimum number of distinct interior T-junctions |
|---|---:|---:|
| Theta | 100 | 705 |
| Double angle | 81 | 694 |

## Proof guide

1. [Two grid theorems](grids.md) follow actual rows until the first common endpoint of a partition that began with a different edge. If the upper and lower rows lose their alignment, the argument starts anew in a shorter row. This gives both a distance bound and a grid with a specific mismatch on one of its sides.
2. [Signed counts](junctions.md) on the three side lengths give the junction bound. [A direct geometric count](knots.md) isolates the junctions on the grids themselves.
3. [Two sharp examples for the counting relaxation](relaxation.md) show that the signed count bound cannot be increased by imposing the direction-wise multiplicities tested there. The examples lack geometric placements.
4. In theta, [a transverse line with ten short edges](rail.md) can force a strip of up to twenty tiles under the listed contact conditions.
5. In double angle the [1881-piece trapezoid](../round4/trapezoid.md) could be used to complete a specific three-region layout. [Two consecutive realignments](mixed.md) exclude every order with three different edge lengths on the short base. The only remaining word has ten edges of length 19. [Horizontal chains](floor.md) constrain that case. Orient the trapezoid as in [the transition proof](transition.md). The [descending parallelogram](tilt.md) and [neighboring wall](gap.md) force $5\le r\le8$ and $k+r\ge12$, with $k\le7$ at equality. These arguments do not assert that every double-angle solution would have to contain the trapezoid.

## Checks and limitations

Run `python3 -B local634/round7/replay.py` from the repository root with Python 3.10 or later and assertions enabled. [counts.py](counts.py) checks the finite witnesses, the exterior arithmetic and small instances of the length tests. [rail.py](rail.py) checks the height-90 conditions. The driver also repeats [the earlier projection calculation](../round4/short_depth.py). See [the full guide](../../RESULTS.md) for previous results including the separate exclusion of all real translations of a six-layer trapezoid in theta.

OpenAI Codex (GPT-6) developed and wrote these arguments and programs at the submitter’s request. Additional AI agents conducted adversarial reviews. No independent human verification or exhaustive priority search is claimed.
