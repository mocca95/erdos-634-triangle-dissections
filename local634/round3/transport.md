# Hand balance on the two extreme axes

Use the setting of [the short branch argument](../deep.md). The mixed owner $D$ has indices $-3,0$. The projection to its own factor lifts all its phase transitions to the integer interval $[-e,e]$ by [the projected height bound](../height.md). No wrap is used.

**Lemma.** On each whole block of exponent $-3$ or $3$ owned by $D$, the numbers of $A$ tiles on the two banks agree, and the same is true separately for $B$. Fix one of the two lower indices of $D$ and one hand at that index. If every tile in that hand has a whole opposite $b$ mate of the same hand in $D$, the hand is absent.

**Proof.** Neither extreme exponent can occur on a $b$ side or the exterior. In any block owned by $D$ at that exponent, all sides thus belong to $D$ and are axial edges at the same lower index. In the direction of the positive power of $w$ the length-$c$ sides give unit phase steps and the length-$a$ sides give negative unit phase steps. The endpoint labels agree between banks. Because the lift is a single integer attached to each label, the two phase sums agree over the integers. Writing $\Delta_c,\Delta_a$ for the differences of counts, the length and phase equations are
$$
 c\Delta_c+a\Delta_a=0,\qquad \Delta_c-\Delta_a=0.
$$
Both differences vanish. Within a fixed index and exponent, axial length determines the hand.

Now a whole opposite pair of the given hand is a parallelogram with one side direction the extreme exponent. Take the linear coordinate perpendicular to these sides. If there are any such parallelograms, take one whose upper extreme in this coordinate is maximal. The block at this extreme must also have a tile of the same hand on the opposite bank by the separate balance. Its own parallelogram extends to strictly greater coordinate, impossible. $\square$

**Application to $B_{-3}$.** Suppose no other owner incident to the attachment label of $D$ has index $-2$ or $-3$. Then $B_{-3}$ is absent from $D$. Indeed its $b$ exponent is $-2$. At a nonattachment label, the only other incident owners have lower index $-1$ and neither an axis nor a $b$ direction at $-2$. At attachment the hypothesis excludes the only possible competing axial index. Thus the relevant blocks consist solely of $b$ edges, matching individually. The only possible hand and index at this exponent are $B_{-3}$. At attachment an opposite mate in another owner of this index is excluded by hypothesis. All mates are therefore in $D$, and the lemma applies. In particular the hypothesis holds if every other owner there has index $-1$.

When $B_{-3}$ is absent, every extreme block of exponent $-3$ consists of $c$ edges on both banks, and these match individually. The two triangles across each such edge have opposite signs and form a parallelogram spanned by $a$ and $bz$. Thus the entire $-3$ part of $D$ is tiled by the elementary parallelograms of [the removable layer](shell.md). This conclusion applies at arbitrary phase range and independently of the shape or number of the forests at its other labels.

**Grouping.** The same maximal-coordinate proof works for a union of owners containing index $-3$, including those of index $-3$ alone, since block balance holds in each one separately. Indeed [the height argument](../height.md) gives the same integer lift for every such owner in the short branch. In particular if there is no owner of index $-2$ anywhere in the short branch of $H$, then every tile of hand $B_{-3}$ in the branch would have a whole mate of this hand in the same branch. Indeed this exponent cannot be exterior and any interaction outside the branch would require an identity label, unavailable in a strict descendant. Thus all these owners lack $B_{-3}$, even if several meet one attachment. It suffices locally to group any set of siblings with index $-3$ at a label when the parent and all remaining siblings there have index $-1$ and the grouped owners have only $-1$ descendants.

**Blocks with $b$ terms.** On either axial exponent of any owner with the same integer lift, the whole-bank phase comparison also works in the presence of $b$ edges. Each such edge has equal labels at its ends. The equations become
$$
 \Delta_c-\Delta_a=0,\qquad c\Delta_c+a\Delta_a+b\Delta_b=0.
$$
Hence $\Delta_b=-f\Delta_c=-f\Delta_a$ on each interior owned block. In particular the difference between numbers of $b$ steps is a multiple of $f$. This includes the mixed layers, whose two slanted block words have differences $-mf$ in the convention of [the construction](shell.md).
