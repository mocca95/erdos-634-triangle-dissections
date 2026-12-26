# Partial results on Erdős problem 634

Tony Montero Canete · 26 December 2026

[Problem 634](https://www.erdosproblems.com/634) asks which positive integers can occur as the number of congruent pieces in a dissection of some triangle into triangles. We allow reflections and T-junctions. **The general classification remains open.** These preprints are offered for external review.

## Latest results

The [thirteenth-stage guide](local634/round13/README.md) gives an [arithmetic membership criterion and exact count](local634/round13/formula/README.md) for all $n$. The count of normalized dissections, when finite, is [less than $687^n$](local634/round13/formula/bound.md). The [fixed arithmetic expression](local634/round13/formula/packing.md) has exponential bit cost. This leaves the classification by scales and $6859$ unresolved.

[Progression tests](local634/round13/progressions/README.md) give an obstruction to eventual periodicity in [many square classes](local634/round13/progressions/many.md). A [two-unit closing trapezoid](local634/round13/closure/README.md) extends the I120 and F1 constructions at small scales. [Reproduction and scope](local634/round13/README.md#4-reproduction-review-and-open-questions).

## Twelfth stage

The [twelfth-stage guide](local634/round12/README.md) proves that scale three suffices for [three ordered targets](local634/round12/stairs/README.md) and gives [three more ranges for I120](local634/round12/iso/families.md). A [37-region dissection](local634/round12/iso/README.md) yields a decision for every odd multiplier below the second eligible index of class 770 except 112233488256123 and 336700464768369. The [counting results](local634/round12/spectrum/README.md) give asymptotics in specified parts of 2 and 10 modulo 16.

At 6859 the [branch restriction](local634/round12/grid/rounding.md) applies to terminal attachments at cyclic distance nine. The [nested attachment bound](local634/round12/grid/depth.md) allows arbitrary depths. A separate [placement test](local634/round12/grid/contacts.md) excludes more of the 76-tile candidates under isolation hypotheses.

## Eleventh stage

The [eleventh-stage guide](local634/round11/README.md) gives a [divisibility criterion for class 770](local634/round11/class770/README.md), excluding every odd multiplier below 112233488256123. It proves [polylogarithmic error in each fixed square class](local634/round11/kernel/remaining.md) and [effective cutoffs in two progressions](local634/round11/kernel/README.md). The [theta frame obstruction](local634/round11/alpha/README.md) and [forced grids at 6859](local634/round11/banks/README.md) treat specific geometric configurations.

## Tenth stage

The [tenth-stage guide](local634/round10/README.md) gives [two-term asymptotic formulas](local634/round10/arith/README.md) for distinct attainable counts in the whole progression 6 modulo 16 and in a specified subset of 14 modulo 16. It [quantifies the counts left open by the stated constructions](local634/round10/arith/alpha.md).

At 6859 a realization would need [at least 835 interior T-junctions in theta or 814 in double angle](local634/round10/area/README.md). The [small-terminal bounds](local634/round10/small/README.md) are 919 and 890. [Position constraints](local634/round10/positions/README.md) and [depth bounds](local634/round10/positions/depth.md) restrict the remaining trees. The [area correction](local634/round10/README.md#correction-to-the-preceding-version) strengthens the previous double-angle exclusion.

## Ninth stage

The [ninth-stage guide](local634/round9/README.md) gives a [direct F3 construction](local634/round9/arith/README.md) covering every integral scale at least two and extending the unit bound to about $8v^2$. The [unit bound is sharp for the stated profiles](local634/round9/arith/limit.md). [An infinite sequence of counts](local634/round9/arith/counts.md) has unique primitive parameters under the cited reductions.

At 6859 the [double-angle](local634/round9/extreme/README.md) and [theta](local634/round9/extreme/theta.md) arguments exclude all configurations in which every owner meets the root, without a bound on returns to a direction. A realization would require [a mixed parent with unequal even and odd transfers](local634/round9/tree/transfer.md) and [at least 789 interior T-junctions in theta or 766 in double angle](local634/round9/consequences.md).

## Previous results

[Read the eighth-stage proofs and checks](local634/round8/README.md). The [arithmetic paper](local634/round8/arith/README.md) gives a sharp asymptotic minimum and exact membership tests in parts of the class 6 modulo 8. The [1881-piece trapezoid](local634/round8/trapezoid.md) in a proposed construction of 6859 is impossible.

For any prime p congruent to 19 modulo 24, a dissection into p³ congruent triangles would have at least [(9p²−22p+17)/4 interior T-junctions](local634/round8/theta/README.md). It would contain [three tile-disjoint triangular grids](local634/round7/grids.md), each having at least (p−1)²/4 tiles. The earlier bounds of 723 and 712 at 6859 are superseded above.

## Follow-up results on mixed orientations and 6859

[Proof guide and table of excluded placements](RESULTS.md) · [Research log](RESEARCH.md)

[The six-layer trapezoid is excluded at every real height in the specified orientation](local634/round6/README.md), including [all 32 remaining integral-height positions](local634/round5/README.md).

The follow-up gives a seven-direction lower bound for certain prime cubes, an exact test for projected vertex distances, local rigidity and conditional exclusions in the two candidate shapes for 6859. The proof guide also links the recurrences and their verification programs. These results leave 6859 open.

## A uniform starting scale for a family of 120-degree tilings

[Read the proof](f1.md) · [PDF with diagrams](output/pdf/f1.pdf)

For positive integers a < b with c² = a²+ab+b² an integer square, we give an explicit dissection for every integer s ≥ 1+⌈b/(2a)⌉. Its target has sides sab, sbc, sb(a+b). The tiles have sides a,b,c. The resulting counts, including two standard attachments, are

> s² b(a+b),  s² b(a+2b),  s²(a+b)(a+2b).

The main step is a construction at the first stated scale. Two grid orientations in the same parallelogram remove an alignment constraint. The construction was developed from Bonfioli’s finite witnesses. The formula is a sufficient bound. We claim neither minimality nor priority for particular numerical examples.

![The 160-piece and 480-piece examples, showing the regions and their grids](f1.svg)

## Powerful integers in the triangle dissection problem

[Read the proof](paper.md) · [PDF](output/pdf/powerful.pdf)

Every integer in which all prime divisors occur at least twice is attainable, with two families of possible exceptions. With p prime these are p³ for p ≡ 19 modulo 24, and (2p)³ for p ≥ 19 congruent to 3 modulo 8. For each such integer only two specified geometric tests remain. In particular every powerful noncube occurs. Neither 19³ nor 38³ is decided here.

The deduction uses a second factorization of 8r in Arifuddin’s construction. It gives 2r·t² for every odd r ≥ 7 and even t ≥ 2r+4+4⌈(r−2)/4⌉. Section 6 also gives exact criteria for 2·3ᵏ·pʲ for primes in two congruence classes. Paliy’s reduction, Bonfioli’s geometric restrictions and the other external inputs are listed in the paper. Some are recent manuscripts or computer-assisted results. We did not rebuild the external Lean developments.

## Reproduce the checks

Use Python 3.10 or later in this directory. The checks for the first two papers require only the standard library. The follow-up also uses a C99 compiler. No downloaded data are needed.

```sh
python3 -B -O f1_theorem.py
python3 -B -O verify_f1.py
python3 -B -O check.py
python3 -B f1_diagram.py
```

* [f1_theorem.py](f1_theorem.py) uses a separating-axis test, containment and exact areas for the convex regions of 2,289 parameter triples. It also checks each tile in two small examples. See [output](f1_checks.txt).
* [verify_f1.py](verify_f1.py) independently verifies oriented boundaries, the extension and the two attachments on 2,522 cases. See [output](boundary_checks.txt).
* [check.py](check.py) runs finite arithmetic regressions, including both splits of 8p, and checks four complete tilings. The coverage test for powerful numbers uses the cited results as inputs. Its residual list is a list of candidates under the theorem. See [output](checks.txt).
* [strips.py](strips.py) generates and checks the tilings in the even-scale bound. For instance, `python3 strips.py 7 26` checks 9,464 tiles. Append `--export` to print the target and then every tile as JSON lines. The module docstring specifies the metric.
* [render.py](render.py) rebuilds the two PDFs with `python3 render.py` using ReportLab 4.4.10, DejaVu Sans and DejaVu Serif. Set `DEJAVU_DIR` to the folder containing the TTF files if necessary.

The boundary checks orient all pieces positively and subtract the target. Each directed edge contributes opposite events at its two endpoints keyed by its unoriented primitive direction. An endpoint together with that direction determines its supporting line. Zero events everywhere imply zero net multiplicity on each open subsegment between consecutive endpoints. This permits T-junctions. Winding numbers then give multiplicity one inside and zero outside away from all edges. Overlap of interiors would persist away from the edges. Closure gives coverage. The tests also include deliberately damaged partitions.

These computations are finite checks. The universal claims rest on the arguments in the two manuscripts. The [research log in Spanish](RESEARCH.md) records failed approaches, references and concrete open cases.

OpenAI Codex (GPT-6) developed and wrote these results at the submitter’s request, with internal adversarial checks by additional AI agents. No independent human review or exhaustive priority search is claimed.
