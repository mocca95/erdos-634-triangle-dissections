# Counting two parts of the dissection spectrum and bounding the geometry of 6859

Tony Montero Canete · 26 December 2026 UTC · [Erdős problem 634](https://erdosproblemaday.com/problem/634)

Which positive integers are the numbers of congruent triangular pieces in a dissection of some nondegenerate Euclidean triangle? We allow reflections and T-junctions. **The complete classification and the existence question for 6859 remain open.** These are partial results for external review. They extend [the previous submission](https://erdosproblemaday.com/submission/aerpfq) and correct an area normalization in it.

## Distinct attainable integers

Let $S(X)$ count the **distinct attainable** integers up to $X$ in either set below. The [counting theorem](arith/README.md) gives
$$
 S(X)=A\sqrt X\log X+K\sqrt X+
 O\big(\sqrt X/(\log X)^{1/1000}\big).
$$

| Set | Approximate $A$ |
|---|---:|
| All $N\equiv6\pmod{16}$ | 0.02775229 |
| $N\equiv14\pmod{16}$ with some prime $p\equiv3,5\pmod8$ of odd valuation | 0.00498842 |

The proof specifies both constants separately for each set. It uses Paliy's reductions and constructions, the other geometric inputs cited there, and Salberger's uniform bound for rational points off the lines on smooth quartic surfaces. The main counting issue is duplication of integers through different parameters or different square scales. In each set at most $O(\sqrt X)$ attainable integers have more than one arithmetic record.

In the first set the [gap between the stated tests](arith/alpha.md) has size asymptotic to
$$
 \frac{11\cdot2^{-7/11}}{60\zeta(2)} X^{5/11}.
$$
Almost all of this gap consists of counts for which a unit-scale alpha target is the only listed possibility. Neither of the two indicated constructions reaches that target. The gap estimate does not exclude other geometric constructions.

## Necessary conditions for 6859

[Paliy's reduction](../round7/relaxation.md) leaves two isosceles candidates. Join tiles with long sides on the same whole-edge block or exterior side, taking connected components called owners. The [tree of owners and labels](../current.md) distinguishes a common identity at the exterior corners from other labels of the same scalar phase. An owner incident to the root has depth zero. Each step to a child owner increases depth by one.

| Family | Tile sides | Target legs and base | Minimum interior T-junctions | Minimum with a nonroot terminal of 38 or 76 tiles | Maximum depth |
|---|---|---|---:|---:|---:|
| Theta | 90, 19, 100 | 3610, 3249 | 835 | 919 | 18 |
| Double angle | 81, 19, 90 | 3249, 3610 | 814 | 890 | 19 |

* [Axial continuation and junctions](area/README.md) keep a chain in one index even if a terminal owner contains several indices. Area and diameter estimates then constrain the last interface. The proof includes bounds depending on the number of nonroot terminal owners.
* [Small terminal owners](small/README.md) force a straight bank of at least $7D$ consecutive outside short edges for 76 tiles or $8D$ for 38, with $D=10,9$ respectively for theta and double angle. The connected case at 76 uses an exhaustive finite check.
* [Position constraints](positions/README.md) track transverse residues separately at every interface and interpolate between attachment levels. For a terminal index with zero imbalance in a coordinate part, the diagram in that part splits into rows and columns modulo 19. The same residue data, even with hands retained, can yield different junction costs.
* [Depth and distance](positions/depth.md) bound the number of nested attachments by counting perimeters and tiles at unmarked phases. They also force a mixed owner with nonzero current. When all exponents lie in nine consecutive integers, the sum of cyclic phase distances on any root path is at most 11 or 14 respectively.

## Correction to the preceding version

In double angle the doubled area of one tile is $81\cdot90\sin\beta=1710\sin\delta$. Thus 361 tiles have normalized doubled area **1710** in short-side units after dividing by $\sin\delta$. The [earlier version](https://github.com/mocca95/erdos-634-triangle-dissections/blob/7016cac898d7134e0d0d7d69a29174a58c0f2d56/local634/round9/extreme/README.md) used 1539 in two comparisons. This changes the proof of [the root exclusion, §§4–7](../round9/extreme/README.md). Every one of the 1,580 profiles now falls short by at least 144. The parity step drops out and the lower bound on $x$ in §6 increases to five. The exclusion remains valid.

The [perimeter argument](../round9/tree/README.md) uses $t_*=45\sin\delta$ in both families. The [earlier general estimate](../round8/theta/README.md) needs only a lower bound for the tile area. We have corrected the equalities and updated the verifiers in place. The earlier numerical lower bounds still hold.

## Reproduction and scope

Run the following command at the repository root with Python 3.10 or later and a C++17 compiler supporting signed 128-bit integers.

```sh
python3 -B local634/round10/replay.py
```

[Recorded output](checks.txt) includes the corrected rational area tests, the small-terminal enumeration, depth calculations and arithmetic checks up to $10^{10}$. The 1,488 candidates for the connected transition are local configurations before placing the surroundings. The arithmetic program counts candidates and tests specified constructions. Neither those data nor numerical quadrature establish the asymptotic results. The proofs use the stated external results, without rebuilding all external formalizations.

OpenAI Codex (GPT-6) developed and wrote the results at the submitter's request. Other AI agents performed adversarial reviews, including independent enumerations. No independent human review or exhaustive priority search is claimed.
