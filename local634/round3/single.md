# The three graphs with one reversed unpaired side

Take the assumptions and definitions of [the central theorem](central.md), now supposing there is **exactly one** unpaired $b$ side at identity with negative traversal sign against $d_i=(-1)^i w^i$. Denote this side by $J$ and its endpoints by $V$ at $\alpha$ and $E$ at $\gamma$. The word pair below always means a whole match of the same hand and index with opposite signs. Keep every other identity $b$ side, including a whole match of different hands. Direct each retained side from $\alpha$ to $\gamma$.

The following are necessary graph restrictions. Taken alone, they leave all three alternatives open. Subsequent work eliminates the two-in, two-out alternative for [horizontal](../round4/horizontal.md) and [oblique](../round4/oblique.md) shared edges.

## The opposite bank

An exterior $b$ side is positive, by the three counterclockwise directions of the target. Neither $V$ nor $E$ can be a target corner. For $E$ this follows from the size of $\gamma$. At $V$, both base fans have first ray positive in the $d$ convention, and $\beta$ preserves color. Thus $\alpha$ would have to be positive. The apex has only a positive $\alpha$.

At $E$ some whole opposite edge begins on $J$. Otherwise the true fan at $E$ is straight, with $J$ one bounding ray. It has exactly one each of $\alpha,\beta,\gamma$, and its $\alpha$ must be positive, since there is no second $\gamma$ available to pair a negative $\alpha$. For hand $A$ the reversed $\gamma$ starts at the bounding ray colored negative, and the intervening $\beta$, if any, preserves that color. The positive $\alpha$ could not follow it. For hand $B$ the reversed $\gamma$ ends on a positive ray, and the positive $\alpha$ could not precede it.

The opposite edge from $E$ either has length $a$ or $c$, in which case it straddles $V$ because both exceed $b$, or it has length $b$. In the second case the two $b$ edges coincide exactly and have different hands. They have opposite traversal signs and both are directed from $V$ to $E$ in the graph.

## Endpoint fans

An exact enumeration is in [single.py](single.py), with [its output](single.txt). The angles have multiplicities $(3m-2r,2m-r,r)$ on a straight or full fan of size $m\pi$, where $m=1,2$ and $r$ counts $\gamma$. Generate all oriented sectors from the two hand lists, both signs, four indices, and three choices of corner. A sector begins on its outgoing edge ray and ends on the negative of its incoming edge ray. Extend a fan by matching rays exactly as pairs (sign, exponent), until the prescribed multiplicities are exhausted. The final ray must be the opposite of the first for a straight fan and the same for a full one. For a full fan the distinguished negative sector is fixed at the start to remove cyclic repetitions. At a shared ray with two $b$ sides the whole edges coincide, so the pair test is exact. A bounding $b$ ray of a true straight fan has no pair at the vertex. Discard fans unless the distinguished side is the only negative unpaired one there. This uses no numerical tests of angles.

For an opposing **axial** edge the straight fan at $V$ has one of each corner, and $E$ has either one of each corner or $2\alpha+2\beta+2\gamma$ with one removed pair. Each endpoint has exactly one additional unpaired side in the same path class. The following table lists their possibilities.

| Reversed tile | Arrives at $V$ | Leaves $E$ |
|---|---|---|
| $A_{-3}$ | $B_{-1}$ | $A_0,B_{-1}$ |
| $A_{-2}$ | $B_{-3},B_0$ | $B_{-3},B_0$ |
| $A_{-1}$ | $B_{-2}$ | $B_{-2}$ |
| $A_0$ | $B_{-1}$ | $B_{-1}$ |
| $B_{-3}$ | $A_{-2}$ | $A_{-2}$ |
| $B_{-2}$ | $A_{-1}$ | $A_{-1}$ |
| $B_{-1}$ | $A_{-3},A_0$ | $A_{-3},A_0$ |
| $B_0$ | $A_{-2}$ | $A_{-2},B_{-3}$ |

For a whole match of **different hands**, $E$ is a full $3\gamma+\beta$ sink. At $V$ the two coincident $b$ edges leave in two distinct classes. There are two possibilities.

1. The fan is full with $2\alpha+2\beta+2\gamma$ and no removed pair. The two arriving edges have exactly the two departing classes.
2. Either the fan is straight with $3\alpha+2\beta$, or it is full with $4\alpha+3\beta+\gamma$ including one removed pair. Exactly three retained edges leave $V$, one in each class, and none enters.

## Global paths

Every other through vertex has one entering and one leaving edge of the same class, by the positive-sign proof with paired edges allowed. At ordinary sinks there is one of each class. In the axis case the same statement applies at both exceptional endpoints, except for the reversed direction of $J$ as a step in its class. In the two-in, two-out case continue in each of the two indicated classes separately.

There is no directed cycle in these continuations. All positive steps within one class have unit length in $b$ units and their arguments lie in an arc of length at most $\delta<\pi/2$, by the step table. Two or more positive steps have vector sum of length greater than one by projecting onto the bisector. A single positive step cannot cancel the reversed step without being its exact opposite in the same class, which would be a removed pair. The only possible sources besides the target corners are the three additional outgoing edges in the last alternative at $V$. Consequently the possibilities are as follows.

* In the axis case there are three paths to a single sink, with one internal step of one path reversed.
* In the two-in, two-out case there are three paths to $E$, two sharing the same last segment from $V$ to $E$. One copy of that segment is reversed in its class.
* In the three-out case there are exactly two sinks. Two paths from $V$ end immediately at $E$. The third cannot end at $E$, since its displacement would have length one, requiring a single step, and its distinct class does not admit that same positive direction. Hence the third path from $V$ goes to the other sink. The paths from the original three corners must supply the complementary classes at both sinks.

## Remaining local obstruction

For $(e,f)=(9,10)$, [pairfans.py](pairfans.py) tests the two endpoint fans simultaneously. Coordinates are integral in the basis $(1,z)$ after multiplication by $f^3$, using $z+w=e/f$. It combines the two fans at the prescribed relative displacement and checks all resulting triangles for positive-area overlaps by the separating axes of the two triangles. Coincident copies are counted only once. The [surviving counts](pairfans.txt) include all three graph types. These are endpoint tests only. In particular a straight sector can require a further tile crossing the vertex, the rest of the two edge banks is not installed, and there is no assertion that these neighborhoods extend to a tiling.

The next missing constraint is the continuation of the opposing bank beyond the forced T-junction in the first case, or the compatibility of the ordinary paths with the double terminal segment in the last two cases. The single negative side is **not excluded** by these calculations.
