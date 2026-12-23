# Short parallel cuts in theta

Consider any straight segment of tile edges parallel to the base $XY$ of the theta target at normalized height $h>0$, in the [physical coordinates](projection.md). Reflections and partial matches are allowed. The following bounds refer to the full length of that segment.

| Height | Bound |
|---:|---:|
| 81 | no such segment |
| 90 | $73\cdot19=1387$ |
| 100 | $2\cdot90=180$ |

## Edge filter

Extend the segment maximally on its line. Each bank consists of whole edges with common outer endpoints. Indeed at any interior point away from the finite vertex set the line separates two abutting edges, and an edge extending past an endpoint would prolong the segment. Call the side toward $XY$ the lower bank. Use $a=90,b=19,c=100$.

* An $a$ on the lower bank has opposite vertex at $h-19$. A $b$ requires a vertex at $h-90$. Both are subject to the [integral projection test](monoids.md) whenever the height is integral.
* A $c$ on that bank has angle $\beta$ at one end and a descending $a$ from that end, of absolute index 3 since $\beta=3\delta-\pi$. Start the [decreasing walk](projection.md) with that step. This requires a positive projection sum for $h$ with a summand $90|t_3|$.

[The computation](parallel.py) repeats the exact uncompressed transfer for $h\le200$, retaining two existential flags per state. One means any representation exists, the other that one exists with a 90 term at index three. This second flag is set at the transition for $k=3$ if $n-90\in S$. This is tested in the same list as $n$ since they have equal residues modulo ten. Both flags propagate by union through all remaining transitions. The [output](parallel.txt) excludes all lengths at 81, leaves only $b$ at 90 and only $a$ at 100. This edge filter works relative to any exterior side.

## Height 90

Suppose there are $N$ lower edges, all of length $b$. Each supplies a $\gamma$ at one end, and these endpoints are distinct since $2\gamma>\pi$. At least $N-2$ occur strictly between the two outer endpoints. At each such point the descending $a$ reaches the base. Its opposite bank begins there with a whole edge, since an extension backwards would cross the continuing horizontal cut. Its far endpoint on the base cannot be straddled either. The only representation of 90 by the three lengths is 90, so the mate is a single tile. It cannot have $\gamma$ at the upper end, and hence has $\gamma$ at the base. Its $b$ there must run on the base. Indeed the rising edge makes angle $\delta$ with one base direction, and $\gamma=\pi-\delta$ fits only toward the opposite direction.

The mates are distinct since each has just one $a$. They supply at least $N-2$ distinct $b$ sides on the base, which has [at most 71](../round3/anchor.md). Thus $N\le73$.

## Height 100

All lower edges have length $a$ with angles $\beta,\gamma$ at the ends. At a mixed junction those angles leave exactly $\alpha$, forcing a single tile since $\alpha/\beta$ is irrational. The rays bounding that angle already carry a $b$ and a $c$ reaching height 81. If matched in those lengths, the filling tile gives an $a$ on the forbidden parallel at 81. In the other order its $c$ runs along the existing $b$ ray. That ray descends by one unit of normalized height per unit length, so the $c$ reaches $XY$. Both endpoints are clamped as in the preceding proof. The opposite bank would partition 100 starting with 19, which is impossible. The argument works in either order of the adjacent angles.

Two $\gamma$ angles cannot fit at a junction either. All internal junctions must therefore be $\beta,\beta$, impossible at both ends of a single $a$. At most two edges occur.

## Six layers

In the orientation with the long side below, the [six-layer polygon](../round3/margin.md) has bottom length $79\cdot19=1501$. For the [half-turn](../round3/turned.md) it is $60\cdot19=1140$. In both cases $d+0.9h+D=209$. If all three gaps are integers, $h$ is a multiple of ten. Enumerating triples satisfying the gap equation in $\langle19,81,90\rangle$ through 232 gives $h\in\{0,90,100,190\}$. Height 100 is excluded for both, and height 90 for the long bottom. In particular $(19,90,109)$ with long bottom fails, despite passing the earlier [residue test](../round3/offset.md). Height zero for a long bottom fails the 71-edge bound by ordinary grid replacement. This leaves only
$$
 h=190,\quad d\in\{0,19,38\},\quad D=38-d
$$
for that orientation under the integrality hypothesis. This conclusion by itself does not cover nonintegral translations or prove existence for any placement.
