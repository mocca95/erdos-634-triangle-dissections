# None of the 32 translations extends

Tony Montero Canete · 23 December 2026 · Partial result on [Erdős 634](https://www.erdosproblems.com/634)

**Theorem.** Take the triangle $X=0$, $Y=3249$, $O=3610z$, where $z=\exp(i\delta)$ has positive imaginary part and $2\cos\delta=9/10$. Write $(x,y)$ for $x+zy$. Suppose this triangle is dissected into congruent copies of the triangle with sides $90,19,100$. There is no union of whole tiles having the following trapezoid as its region, **for any real $d$ and integer $h$**:
$$
(d,h),\quad(d+1501,h),\quad(d+1501,h+1710),\quad(d+361,h+1710).
$$

Reflections of individual tiles and partial edge matches are allowed. The area ratio of the target to a tile is 6859. The trapezoid has area 2641 in tile units. It is the six-layer version of [an exchange containing the 361-piece triangle](../round3/shell.md). We can always replace its filling by the ordinary grid of vertical 90s and horizontal 19s cut along the increasing diagonals, retaining every exterior tile. The proof thus excludes **all fillings** at these translations. It does not impose this trapezoid on an arbitrary tiling. The 361-piece triangle on its own, other placements at nonintegral heights and the other shape for 6859 require separate arguments.

## Proof by cases

The [previous tests](../../RESULTS.md) leave at most 32 translations. Follow the links in the last column for the proofs. The cases are disjoint.

| Height $h$ | Left gap $d$ | Count | Exclusion |
|---|---|---:|---|
| $38,57,76,95,114,133,152$ | 38 | 7 | [Lower endpoints of walls parallel to the right side](wall.md) |
| $19k$, $1\le k\le8$ | 19 | 8 | [The first eight heights](first.md) |
| 171 | 55.1 | 1 | [Exterior suffix](apex.md) |
| 171 | 38, 19 | 2 | [The ninth height](ninth.md) |
| 171 | 36.1 | 1 | [Two area computations](fractions.md) |
| 171 | 17.1 | 1 | [The last fractional gap](lastfraction.md) |
| $19k$, $1\le k\le9$ | 0 | 9 | [The vertical bank and two horizontal steps](zero.md) |
| 190 | 38 | 1 | [Exterior suffix](apex.md) |
| 190 | 0, 19 | 2 | [Forcing a ninth 90 when only eight fit](corner.md) |

Here $h$ is the distance from the base divided by $\sin\delta$. All finite decimals are exact. Write $w=1/z$. The angles opposite $90,19,100$ are $\alpha=\pi-2\delta$, $\beta=3\delta-\pi$, $\gamma=\pi-\delta=2\alpha+\beta$. The irrationality of $\delta/\pi$ follows since $z+1/z=9/10$ is not an algebraic integer. A bank is the ordered list of tile edges on one side of a straight interval. A straddling edge contains the specified vertex in its relative interior.

## Reading the argument

1. The [projection walk](../round4/projection.md), [right cut](../round4/drop.md), [group labels](../round3/parity.md) and [short-run lemma](../round3/topword.md) with its [ninth step](../round4/terminal.md) are used throughout. The short-run method draws on the work of Bonfioli and Paliy cited there.
2. [Lower words](wall.md) transfer an obstruction from one parallel interval to the next. [Vertical protection](vertical.md) handles the other end of the trapezoid. For $d=19$ the [short tilt](short.md) and [finite contact test](fan.md) supply the remaining local exclusions.
3. At height 171 the [lower bank](seam.md) and two signed cuts are decisive. The [column argument](stall.md) isolates the first possible misalignment, the [strong diagonal lemma](strong.md) rules out reflected matches, and the [first common point argument](common.md) handles an initial run filling a whole bank.
4. For $d=0$ the two horizontal steps use [lengths and area](cost.md), [the conditional argument](conditional.md), [the ten-letter bound](ten.md), [a local pair](ha.md) and [the reflected second match](two.md). An [alternative exclusion of the short tilt](c_zero.md) is unnecessary for the shorter proof in [zero.md](zero.md).
5. At height 190 [the lower interval](bottom.md) forces eight letters of each long length. The [corner induction](corner.md) forces at least nine of one length. This closes the last cases.

## Reproduction

Run from the root with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B local634/round3/replay.py
python3 -B local634/round4/replay.py
python3 -B local634/round5/replay.py
~~~

The fifth driver runs eleven checks. The proof links the finite tests where they are used. [areas.py](areas.py) checks the fractional cuts, [check.py](check.py) checks short lengths, and [cost_check.py](cost_check.py) samples 1200 reproducible walks as a check on the algebra. The last experiment is not a proof of the congruence. These programs do not enumerate entire tilings.

OpenAI Codex (GPT-6) developed and wrote the arguments and code at the submitter’s request. Additional AI agents reviewed the reasoning adversarially. Independent external review is pending.
