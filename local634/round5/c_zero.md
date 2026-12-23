# Excluding a short first tilt when the left gap is zero

Use the [right cut](../round4/drop.md), with $d=A=0$, $h=19k$, $1\le k\le9$. At $k=9$ use the overhang and list of [the ninth height](ninth.md), which give the same vertical calculation. Denote the strict steps as in [the conditional proof](conditional.md), by
$$
 J=19z,\quad R=-90z^2,\quad H=19,\quad A'=-100z^2,\quad C=-19z^2 .
$$
**Claim.** There cannot be a $C$ after any initial $i\ge0$ steps $J$ from $U$, allowing $i=0$.

## A local test for two consecutive steps

A true clockwise $A'$ starting with $\alpha$ cannot have the following two properties together:

1. At its starting point $V$ there is a whole 19 or 90 along $-z$ on either bank of this vertical line.
2. At $W=V+A'$ the ray $z^3$ is present.

In the physical coordinates $x+zy$ translate $V$ to the origin. As in [the local pair test](ha.md), the $\beta$ at $W=(100,-90)$ is followed by a single $\alpha$ between $-z^5$ and $z^3$. Putting 100 on $-z^5$ would cross the given vertical edge at $y=-19000/1071$, strictly between $-19$ and zero. Thus we get the other triangle $M$, with 100 on $z^3$. At $V$ the gap between $-z$ and the $z^4$ ray of the $A'$ tile is $\beta$. A 100 on $z^4$ would overlap $M$. Hence this tile has a 100 along $-z$ and its $\gamma$ at $T=(17.1,-96.39)$.

The straight vertical bank now extends at least 109 below $V$. Indeed the 100 and the given 19 or 90 lie on opposite banks. The latter cannot complete to 100 since neither 81 nor 10 is a sum of the three lengths. Its first partial sum exceeding 100 is at least 109. The point $T$ does not belong to $M$, as can also be checked by the three oriented determinants. The point $T$ is interior: its height is positive by this extension, its gap is larger than that at $V$, and its first coordinate is larger than that at $V$. The point $T$ does not lie on $M$. Test the next sector counterclockwise from $z^3$ there. Exactly as in the local pair test the 418 contacts all give an overlap with $M$ or a crossing of the **109** units of vertical line. [The exact verifier](short_pair.py) reuses the orientation and overlap calculations there. This proves the test.

## Until the tenth short tilt

Every completed walk uses $10s$ steps $C$ with $s=1$ or 2. Hence **at most nine letters 100** occur in the lower words by [the cost bound](cost.md). This count uses only the coordinate identity and holds also if a walk sometimes omits an available parallel shift, provided all shifts taken are in direction $w$. Whenever we use the lower-word induction itself, all its shifts in the portion being read are maximal in that direction.

The specified first $C$ lies clockwise of its ray, since on the counterclockwise side it would supply a forbidden strict 100 along $1$ or 90 along $z$. It starts with $\alpha$ by the known $-z$ ray. Call such a step an ordinary $C$. Its endpoint has $\gamma$ on the sector from $z^2$ to $-z$ and supplies a whole 90 along $-z$. The initial points of the walk through this $C$ have no $w$ continuation by [the vertical calculation](vertical.md).

Use maximal downward shifts as in the conditional proof. So long as every strict step to date is $J$ or an ordinary $C$, there are two useful observations.

* A clockwise-flat $H$ at a lower endpoint is impossible. The immediately preceding shift must be nonempty since a direct arrival supplies $-z$, inside the proposed flat. Read the inner word of this shift from the lower endpoint. Its available starting angle is $\delta$ between $-w$ and $-1$ by the flat. Start the [ordinary lower-word induction](wall.md) here instead of at $Y$. The initial slant of a $C_2$ starts strictly inside this sector and has a whole opposite edge. The terminal angle of every such word is $\alpha$ by arrival along $J$ or ordinary $C$, or at $U$. An ordinary $C$ provides the same terminal protection as $U$ by its actual 90 along $-z$. Thus the induction would propagate through $J$ steps forever, impossible.
* At the end of a nonempty shift the outer bank facing $YO$ supplies $J$ or $H$ from its lower endpoint. Indeed its final edge is a 100 or 90 respectively as in the vertical calculation.

Suppose at least one but fewer than ten $C$ have occurred. If we take $H$ or $A'$ now, all remaining strict steps are $J,R,C$ and the total number of $C$ must be ten. By [the strict continuation proof](../round4/strict.md), after this step and before the tenth $C$, every maximal parallel wall has both banks 100s only. The proof uses just the strict list, at most $9-k\le8$ remaining drops of size 17.1, and at least one $C$ still owed. Thus:

* A clockwise-$\alpha$ $H$ is impossible, since at its endpoint the triangle supplies a 90 along $w$.
* A clockwise-$\gamma$ $H$ is impossible as well. Insist on strict steps until the tenth $C$, choosing clockwise tiles on all tilted rays used. At the endpoint of $H$ the sector between $-1$ and $w^2$ is occupied by $\alpha$, ruling out both a clockwise flat at $-z^2$ and a clockwise $\gamma$ there (the latter would give the ray $z^3$). Thus the first tilted step if immediate ends with $\gamma$ and supplies the ray $-z$. After a $J$ or such a tilted step the ray $-z$ again precludes a clockwise flat or $\gamma$ at the next tilt. This is the propagation in [the short-step argument](short.md). The tenth $C$ therefore ends with a whole 90 along $-z$. From there resume maximal shifts. Only $J,R$ remain, and the same terminal word contradiction in that argument applies, since the total count of 100s, including earlier shifts, is at most nine.
* An unshifted clockwise $A'$ is impossible. It would start with $\alpha$, since a $\beta$ would give $w$. The incoming $J$ or ordinary $C$ supplies a 19 or 90 along $-z$. Again insist on strict steps until the tenth $C$. At the endpoint of $A'$ a clockwise flat on the next tilt would contain the existing $\beta$ and a clockwise $\gamma$ would require the just excluded $z^3$ ray. This gives the same propagation and contradiction.

Consequently after a nonempty shift take $J$, since $H$ is impossible. Without a shift take $J$ if available, otherwise take the clockwise tilted step. A flat or $\gamma$ there contains $-z$, and $\beta$ would supply $w$, so the step is an ordinary $C$. This proves that we reach the tenth $C$ using just $J$ and ordinary $C$.

## The remaining choices

Continue with maximal downward shifts and prefer $J$. At an unshifted point still preceded just by $J$ and ordinary $C$, the previous $-z$ ray precludes a clockwise $\gamma$ or flat at a tilt. Prefer any such true clockwise tilt, then $H$. Thus if $H$ is taken it starts with $\gamma$: a clockwise $\alpha$ would provide a tilted ray whose other bank would have to be flat, covering $-z$. At a shifted point with no $J$, the outer bank supplies $H$. If its clockwise side has $\alpha$ and the other tile on its tilted side starts with $\alpha$, take that other tilted step. Otherwise take $H$ itself.

If an eleventh $C$ occurs, no $H$ or $A'$ can occur and all twenty $C$ are ordinary: a nonempty shift has to supply $J$, and a tilt without a shift again starts with $\alpha$. If instead $H$ or $A'$ occurs, only $J,R$ remain afterwards and we return to the ordinary lower-endpoint procedure. In either case [the conditional proof](conditional.md) gives a contradiction unless there was an $H$ starting with clockwise $\alpha$. In particular no clockwise-flat $H$ can occur by the earlier observation. The changed priority at a simultaneous tilted $\gamma$ and $H$ only affects the exceptional $\alpha$ case. No use of the conditional proof at that step is needed.

Write $L$ for the starting point of this exceptional $H$ and $G=L+H$. By our choices the word of the immediately preceding shift ending at $L$ (in forward walk order) is nonempty. The step supplies the inner letter $A_1$ from $V=G+90w$ to $G$, with slant from $V$ to $L$ of length 100 in direction $z^2$. The available starting angle at $L$ of the preceding shift word, read in reverse as usual, is either

* $\beta$ from $-w$ to $z^2$ if $L$ is straddled on the slant, or
* $\alpha+2\beta$ from $-w$ to $z^3$ if the clockwise side of the tilted ray at $L$ has $\gamma$.

Indeed a clockwise $\beta$ would give a continuation along $w$. We next give the needed induction for these starts.

## The slant reaching the exceptional step

Read the words from $Y$ up to the one ending in this $A_1$. Everything before reaching the $A_1$ is governed by the ordinary induction. We only need the following calculation when $L$ is straddled and the word starting at $L$ begins with $C_2$. In particular there is at least one 100 letter still to come in the concatenated words.

If the $A_1$ occupies its whole word, either $V=Y$ or the preceding induction has given a string of $r\ge1$ consecutive 90s along $z^2$ from some common endpoint $D$ to $V$, with $V$ straddled and the opposite bank starting differently at $D$. Otherwise $V$ is internal to its word. In this last case or when $V=Y$ set $r=0$, $D=V$. Thus a bank of $90r+100$ has been supplied from $D$ through $V$ to $L$, with the 100 on the same side as the supplied 90s.

We claim the following property at $L$. Follow any supplied continuation along $z^2$ on the same side by $q\ge1$ more sides of length 90, up to its first nonstraddled endpoint, if there is one. Assume $q$ is at most nine minus the number of earlier 100 letters in the concatenated words. Thus $r+q\le9$. Then **the opposite bank ends there in $\gamma$**. On this whole diagonal its length is $100+90(r+q)$. If it started with 100, the rest would all be 90s by purity through nine. This would give a breakpoint at $L$, impossible. If it started with 19, let the counts of $19,90,100$ be $10n,u,v$, respectively. Then $n\ge1$ and
$$
 19n+9u+10v=10+9(r+q),\qquad n+v\equiv1\pmod9 .
$$
Since $19n+10v\le91$, we get $n=1,v=0$. The first angle of this 19 is $\alpha$. Indeed the first supplied slant next to it begins with $\beta$. At $Y$ only $\alpha$ is left. At an interior junction in a word a $\gamma$ across the first slant could only fit if the preceding letter ended with $\alpha$, necessarily $C_2$ by the ordinary induction. Then the $\gamma$ would supply a whole 90 along $-z$ opposite the transverse 19 of this preceding $C_2$. Truncating that word at $D$ gives a protected terminal $C_2$ run, a contradiction. Thus the first 19 begins with $\alpha$, so every one of these 19s and 90s ends with $\gamma$, as two $\gamma$ angles cannot meet on a straight bank.

### The possibility of an initial 90

It remains to exclude an opposite bank starting with 90. Then $r=0$ and $D=V$ is internal to its word: a start at $Y$ with only $\alpha$ left, or a mismatch when $r>0$, would already exclude this length. Put $Z_i=V+90iz^2$. If the opposite bank begins with $l\ge1$ such 90s, each $Z_i$, $1\le i\le l$, is straddled by the supplied bank. Indeed the supplied breakpoints after $V$ are at distances $100+90j$, not multiples of 90. We prove that following an initial string of 90s the next opposite length must again be 90. This is impossible by the total length.

At $Z_0=V$ consider the part of its word strictly before the $A_1$, ending at $V$. At $Z_i$ for $i\ge1$ we will have a nonempty raised word ending there with all letters of length 100. In both cases the word direction is $-w$ and the ordinary start condition of the lower-word induction holds, either the original angle at $Y$, or $\beta$ with an inherited string of 90s whose first opposite length differs. Write $b$ for the number of inherited 90s, zero at $Y$. Maintain
$$
 b+\#\{\text{100 letters in this word}\}\le9-q+i,\qquad \#\{\text{100 letters in this word}\}\le8.
$$
This holds initially by the budget for $q\ge1$. Moreover $l\le q$ since $90(q+1)$ would leave just 10, so the first bound never exceeds nine during the required $l$ raisings. The raised banks remain parallel to $YO$ and strictly to its interior side, as each raising increases the gap by 17.1.

At $Z_i$ the available bank sector from $z^2$ to $w$ has size $3\alpha+\beta$. At $V$ the $\beta$ immediately before it is in $LGV$. At a raised endpoint the flat occupies the sector from $-z^2$ to $z^2$, and the arriving 90 has $\beta$ from $w$ to $-z^2$, as shown below. The next tile on the opposite diagonal bank, starting on $z^2$, occupies the first corner in this sector. At $i=0$ we are considering an initial 90, so this corner has angle $\beta$ or $\gamma$. At $i>0$ the next length is unrestricted. In all cases:

* A $\beta$ leaves $3\alpha$, giving a protected terminal $\alpha$, impossible by the ordinary word argument.
* An $\alpha$ (only to be considered when $i>0$) leaves $\gamma$. The word is then all 100s so no terminal $\gamma$ can occur. The split into two $\alpha$ and one $\beta$ gives the ordinary contradiction: a terminal $\beta$ cannot have the required matching 90 against its $\alpha$ neighbor, and a terminal $\alpha$ is protected in reverse.
* A $\gamma$ leaves exactly $\alpha$, forcing the terminal $C_2$ by the ordinary argument. The $\gamma$ must use 19 along $-z$, since 90 would protect the terminal run. Thus its length along $z^2$ is 90, ending with $\beta$ at $Z_{i+1}$.

We detail the raising used here. Starting at $Z_i$, read the terminal $C_2$ run backwards as up cells with $p=100w$, $t=-19z$. Put $S_j=Z_i+jp$ and $F_j=S_{j-1}+t$, so the $j$th slant goes from $S_j$ to $F_j$ by $90z^2$. The new $\gamma$ just forced at $Z_i$ supplies the whole edge $Z_{i+1}F_1$ of vector $p$.

There must be a first one of these slants without the ordinary down cell. At the end of the run the slant starts at a point with either the inherited mismatch, the angle $\alpha$ left at $Y$, or $\alpha$ or $3\alpha$ left by the preceding letter, excluding that match. Take this first index $j$. At $F_j$ the slant is straddled by the opposite bank. Indeed a 90 match other than the down cell would be reflected and could only arise before the end of the run. The two $\beta$ angles of that match at $S_j$ and the next $\alpha$ leave $2\alpha$, protecting the remaining reverse run. This contradicts the ordinary argument at its far end. A different opposite length forces the straddle at $F_j$ and gives an inherited mismatch for the next word. If $S_j$ itself is straddled, it is the very start of the word and the inherited mismatch continues through this slant.

The ordinary down cells up to $j-1$ now give the line $Z_{i+1},F_1,\ldots,F_j$ of length $100j$. Both ends are straddled on the diagonal, so neither can be straddled parallel to the line itself. Thus its other bank is all 100s by purity through eight. Read this bank from $F_j$ to $Z_{i+1}$. Its starting angle is $\beta$ as required. Its inherited count is one if the mismatch starts at $S_j$, or $b+1$ if the mismatch is inherited through that point. For the next use of the bound the new word has $j$ letters. Thus a raising increases their sum by at most one, and does not increase the count of 100s in the word itself. This proves both bounds and justifies the induction. In particular at the endpoint $Z_l$ of a maximal initial string the next letter would have to be 90 again, as claimed. This excludes the last alternative and proves the property at $L$.

## Strengthened induction

Continue from the nonempty word starting at $L$ back toward $U$. Every strict arrival now is by $J$ or an ordinary $C$. Use either of the following starting conditions at the bottom of the current nonempty word.

1. The available angle is $\alpha+2\beta$ between $-w$ and $z^3$.
2. The available angle is $\beta$ between $-w$ and $z^2$. The point is straddled along $z^2$ and, if its word begins with $C_2$, has the property just proved: for each supplied continuation of 90s along $z^2$ on the word side, the first nonstraddled endpoint, if any within the remaining budget, has an opposite $\gamma$. The budget is nine less the number of earlier 100 letters in the concatenated words. It is also permissible for every supplied endpoint within this budget to be straddled.

These conditions hold initially by the slant calculation. In condition 1, if the word starts with $C_2$, its diagonal also has the same property. The opposite bank starts with a whole edge since its ray $z^2$ is strictly inside the available angle. A length different from 90 forces straddles through the budget by purity. A 90 would start with $\beta$ since only $\alpha+\beta$ remains after the initial $\beta$ of $C_2$. Hence it would end with $\gamma$ at the first endpoint.

**No first $A_2$ or $B_2$ can occur.** The ordinary argument excludes its initial $\gamma$ at the start, after another $\gamma$, or after $C_1$. Indeed the only new potential protection of an initial $C_1$ is in condition 1, where its $\alpha$ leaves $2\beta$, giving protection. After $C_2$, the last run of those letters read backwards starts protected by the proposed $\gamma$, leaving an adjacent $\beta$ and thus a whole 90 or 100 along the first transverse 19. If this run does not reach the beginning of the word, the ordinary argument again applies. If it does, apply [the stronger diagonal lemma](strong.md) to this reversed run. A first nonstraddled diagonal endpoint must occur within its length and cannot have the opposite $\gamma$. This contradicts the starting property, since the total count of 100s is at most nine.

The terminal angle is $\alpha$ and therefore supplied by $C_2$. If this is at $U$ or at an ordinary $C$ arrival, a whole 90 opposes its transverse 19. As above, the reversed run cannot stop in the word by ordinary protection and cannot reach the beginning by the stronger diagonal lemma. Thus we must have a $J$ arrival from some point $K$.

The final $C_2$ has a slant of length 90 from a point $D'$ to $K$ along $z^2$. If $D'$ is internal to the word, the opposite bank starts with a whole edge there. If that first edge is 90, it ends with $\gamma$ at $K$: the other possibility is the ordinary down cell, which would give $w$ at $K$, impossible by maximality of the shift. If it is different, every supplied chain of 90s starting with this one has straddles through nine by purity. If $D'$ is the start of the word, we use the starting property directly instead. Thus either

* $K$ is straddled along $z^2$, and the property for continuing the 90s passes to $K$ with budget reduced by the number of 100s in this word, or
* a second $\gamma$ is present at $K$ on the other side of the slant.

In the first case the flat sector from $z^2$ to $-z^2$ leaves precisely $\beta$ between $-w$ and $z^2$. In the second the opposite $\gamma$ occupies the sector from $z^3$ to $-z^2$, leaving $\alpha+2\beta$ between $-w$ and $z^3$. Both exclude the ray $-z$ at $K$. Thus the preceding shift is nonempty, since otherwise the incoming $J$, ordinary $C$, or collar would give this ray. Its word has exactly one of the two allowed starting conditions. This induction cannot continue beyond the beginning of the walk. The exceptional $H$ is impossible, proving the claim.
