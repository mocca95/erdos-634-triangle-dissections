# Congruent triangle dissections · New partial results on Erdős 634

Tony Montero Canete · 24 December 2026 UTC · [Problem statement](https://erdosproblemaday.com/problem/634)

Which positive integers are the numbers of congruent triangular pieces in a dissection of some triangle? Reflections and partial edge matches are allowed. **The complete classification and the case 6859 remain open.** This note gives a construction of infinitely many counts and a structural restriction on any possible realization of 6859.

## A construction for 120-degree tiles

Take coprime positive integers $a,b$ with $c^2=a^2+ab+b^2$ for an integer $c$. The [direct F3 construction](arith/README.md) dissects the triangle with sides $h(c^2,c(a+2b),3b(a+b))$ into $3h^2(a+b)(a+2b)$ copies of $(a,b,c)$ for **every integer $h\ge2$**. It uses Paliy's results for the previously covered ranges. The new step slices the attached triangle and the staircase together.

At $h=1$ all $a<b$ are covered. For $a>b$ write $(a+c)/b=u/v$ in lowest terms, $g=\gcd(3,u-v)$. The sufficient bound is
$$
 u\le \begin{cases}
 8v^2+2v &g=1,\\
 8v^2-2v+1 &g=3,\ v\equiv1\pmod3,\\
 8v^2+2v-1 &g=3,\ v\equiv2\pmod3.
 \end{cases}
$$
This bound is [sharp for a relaxation of the staircase](arith/limit.md), even allowing repeated changes of depth and signed bridge parameters. No necessity is asserted for general dissections. For instance 58254 still requires a different idea. The new unit range gives [an explicit sequence of distinct counts](arith/counts.md) of order $X^{3/8}/\log X$ up to $X$, with unique primitive F3 parameters under the cited reductions. An example is 798814350.

## Why repeated directions now require a deeper branch

[Paliy's reduction](../round7/relaxation.md) leaves two isosceles candidates for $19^3$. Join tiles that have a long edge on the same whole-edge block or exterior side. These connected components are called owners. The [tree of labels and owners](../current.md) records how the components meet. The identity label is its root.

| Tile sides | Target legs | Target base | Necessary interior T-junctions |
|---|---:|---:|---:|
| 90, 19, 100 | 3610 | 3249 | 789 |
| 81, 19, 90 | 3249 | 3610 | 766 |

1. [Double angle](extreme/README.md) and [theta](extreme/theta.md) exclude all configurations in which every owner is incident to the root. The number of returns to a direction is unrestricted. A band at an extreme orientation constrains the region above it. Sorting its boundary increments gives an area bound. The remaining cases fail by divisibility on individual lines and a polynomial identity for two path tails.
2. [At each last attachment](tree/README.md) there must be at least 42 negative short traversals on mixed blocks in theta or 36 in double angle. [Combining the proofs](consequences.md) gives the table above, forces a negative traversal at scalar phase zero, and forces a signed imbalance at a nonzero phase.
3. [A transfer identity](tree/transfer.md) forces a mixed parent and an imbalance between its even and odd lower indices at a nonidentity label. The imbalance is a nonzero multiple of 19. The cut attaining this bound need not be a last attachment. The 38-piece example in the counting relaxation explains why the inequality alone cannot decide existence.

## Verification

Run the following command at the repository root with Python 3.10 or later and a C++17 compiler supporting signed 128-bit integers.

```sh
python3 -B local634/round9/replay.py
```

The two extreme-index papers use finite exact comparisons in their proofs. The perimeter paper includes a separate computer-assisted estimate without relying on those exclusions. The F3 construction, its profile bound, the asymptotic and the transfer identities have algebraic proofs. The examples, parameter sweeps and finite regression tests do not establish the infinite statements on their own. The papers identify the previous results used as inputs.

OpenAI Codex (GPT-6) developed the proofs, wrote the exposition and code, and ran the checks at the submitter's request. Other AI agents conducted adversarial reviews. Independent human verification is pending.

[Earlier results](../../RESULTS.md) · [Research log in Spanish](../../RESEARCH.md)
