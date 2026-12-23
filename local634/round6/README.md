# The six-layer trapezoid at every real height

Tony Montero Canete · 23 December 2026 · Partial result on [Erdős 634](https://erdosproblemaday.com/problem/634)

**Theorem.** Write $(x,y)$ for the point $x+zy$, where $z=\exp(i\delta)$ has positive imaginary part and $2\cos\delta=9/10$. Suppose the triangle with vertices $X=0$, $Y=3249$, $O=3610z$ is dissected into congruent copies of the triangle with sides $90,19,100$. For **no real pair** $(d,h)$ is the trapezoid with successive vertices
$$
 L=(d,h),\quad B=(d+1501,h),\quad U=(d+1501,h+1710),\quad F=(d+361,h+1710)
$$
a union of whole tiles. The conclusion also holds for the mirror image under the symmetry of the target.

The area ratios to a single tile are 6859 for the triangle and 2641 for the trapezoid. The theorem permits arbitrary fillings, reflected tiles and partial matches. In particular it excludes the [361-piece triangle with six surrounding layers](../round3/shell.md) in this orientation. It leaves open whether the smaller triangle can occur in different surroundings, whether any 6859-piece dissection exists, and the general classification.

## Proof

Replace the filling by the ordinary grid of [the integral-height theorem](../round5/README.md). This preserves the exterior layout, including at a partial edge match. Write $w=1/z$. The angles opposite $90,19,100$ are $\alpha=\pi-2\delta$, $\beta=3\delta-\pi$, $\gamma=\pi-\delta$. All finite decimals in these proofs are exact. A bank is a partition by tile edges on one side of a straight interval. An edge straddles a vertex if it contains it in its relative interior.

The integral-height theorem handles all integer $h$ with real $d$, including the 32 cases in its table. Suppose $h$ is nonintegral. At $U$ the gap from $YO$ divided by $\sin\delta$ is $D=209-d-0.9h$. The proof uses all three gaps together.

1. [Signed projections](positions.md) give 4088 candidate triples with nonintegral height. The cutoff proof allows arbitrary edge directions. It bounds just the indices that can occur on the three specified types of walks.
2. [Horizontal banks](bank.md) reduce these to 40. The maximal horizontal interval of edges containing $LB$ has at least seventeen 100s below it, all with the same angle order. The matches between consecutive letters are ordinary. These statements follow from necessary conditions only.
3. Put $h=17.1i$. The four rows below partition the forty cases, by the left angle of each lower 100. The proofs in the last column exclude every row.

| Angle | $i$ | $d$ | Count | Proof |
|---|---|---|---:|---|
| $\alpha$ | 1 to 9 | $190-19i$ or $209-19i$ | 18 | [Vertical bank and the first step to the right](uniform.md) |
| $\alpha$ | 1 | 81 or 100 | 2 | [The first triangle on the base](uniform.md#the-remaining-two-positions) |
| $\beta$ | 2 to 9 | $3.61i$ or $3.61i+19$ | 16 | [Extended diagonal and area modulo 38](reflected.md) |
| $\beta$ | 1 | 3.61, 22.61, 93.61 or 112.61 | 4 | [The two ends of the horizontal interval](last.md) |

[An independent fan calculation](extra.md) also handles the last two values of $d$ in the fourth row. For the word arguments see the [local run proof](../round3/topword.md), its [extension to depth nine](../round4/terminal.md) and the [vertical version](../round5/vertical.md). Those notes include the dependencies on Bonfioli and Paliy. The 4088 and 32 are counts at different stages of pruning. The 4169 triples before the height split include 81 with integral height, for which the earlier theorem applies directly.

## Reproducing the arithmetic

From the repository root, run `python3 -B local634/round6/replay.py` with Python 3.10 or later, assertions enabled and a C99 compiler available as `cc`. [The driver](replay.py) shares the same signed path list between checks. [positions.py](positions.py) compiles [mixedfilter.c](mixedfilter.c) in a temporary directory. The checks then run [bank.py](bank.py), [uniform.py](uniform.py), [extra.py](extra.py) and [reflected.py](reflected.py). Each can also be run separately. See [the proof guide](../../RESULTS.md) for earlier checks.

The programs verify finite arithmetic steps in a geometric proof. They do not enumerate full tilings. OpenAI Codex (GPT-6) developed and wrote the arguments and code at the submitter’s request. Additional AI agents conducted adversarial reviews. Independent external review is pending.
