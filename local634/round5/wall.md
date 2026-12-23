# The lower endpoints of the parallel walls

In the long-bottom first eight rows of [the rows argument](../round4/rows.md), the case $d=38$ is impossible.

## Choosing the walk

Keep $P=10-k$ and $U=(1539,1900-19P)$ from [the shift calculation](../round4/shifts.md). All strict steps toward $YO$ from any vertex reached by a nonincreasing whole-edge walk from $U$ are
$$
 J=19z,\qquad R=-90z^2,
$$
by [the right cut](../round4/drop.md), since any such step can be followed by a walk to $YO$. Each decreases the gap by $17.1$. Call the gap divided by $17.1$ the level. Write $T=-w$ for the direction from $Y$ to $O$.

Start at $H_P=U$. At each $H_i$ of positive level, if the ray $w$ is present on a line of tile edges, follow that line in direction $w$ to its end $L_i$, using the **inner** bank, away from $YO$. Otherwise set $L_i=H_i$. The inner bank has a breakpoint at $H_i$: the reverse of the arriving strict step points into that half-plane, and at $U$ the collar provides the ray $-z$. This includes the case of a straddling edge on the other bank.

Take $J$ from $L_i$ if possible, otherwise $R$, and call the endpoint $H_{i-1}$. Indeed no ray $w$ continues past $L_i$, so there is a strict step by [the half-plane argument](../round4/projection.md). If $L_i\ne H_i$, a $J$ is available there: every edge on the bank toward $YO$ is a $c=100$ with strict sides $J,R$ from its lower and upper endpoints respectively, as in [the shift calculation](../round4/shifts.md). Every breakpoint of that bank is reachable by using a common end. Put $L_0=Y$.

Read the inner bank words $W_i$ from $L_i$ to $H_i$ in increasing $i$, starting with the exterior word $W_0$. Denote their lengths by $s_i$. If $n$ of the $P$ strict steps are $R$, comparison of the coordinate $y+19i$ gives
$$
 \sum_{i=0}^P s_i =1900-100n,\qquad
 \sum_{i=1}^P i s_i\equiv10k\pmod {100}.
$$
The second relation is the shift congruence. In particular at least one positive-level word has length not divisible by 100.

## The angles at the turns

Use the letters of [the short-run lemma](../round3/topword.md), with subscript 1 for the orders $A_1=(90;\beta,\gamma)$, $B_1=(19;\alpha,\gamma)$ and $C_1=(100;\alpha,\beta)$, subscript 2 for the reversals.

At the start of an $R$ step the only strict direction is $-z^2$, by our priority rule. This point is interior. On $XY$ the direction $1$ toward $Y$ would be a forbidden strict ray, and on $XO$ the direction $z$ is strict. The angle counterclockwise from $-z^2$ to $-w$ is $\pi-\beta>\gamma$. Thus a flat sector starts on the ray $-z^2$, since any intervening ray would be strict. The tile of the $R$ step lies clockwise of this ray. Its first angle must be $\gamma$, since $\beta$ would give the forbidden continuation $w$ at $L_i$. At the endpoint the reverse ray $z^2$ therefore has a $\beta$ immediately counterclockwise of it. This endpoint cannot be $Y$, as the angle from $-w$ to $z^2$ there would require another $\beta$ inside the available $\delta=\alpha+\beta$. Nor can $J$ end at $Y$ since it increases $y$. Thus $W_0$ is nonempty.

Every nonempty word ends with $\alpha$. Indeed at $U$ and after a $J$ the angle from $-z$ to $w$ is $\alpha$. After an $R$ the sector from $z^2$ to $w$ has angle $\pi-\beta$. The just established $\beta$ leaves exactly $3\alpha$, necessarily three separate $\alpha$ angles. All these assertions use the irrational ratio $\alpha/\beta$.

## How long the runs can be

In the concatenation of the nonempty words, any consecutive block of letters of length 100 has at most nine letters. Indeed the total length is a multiple of 100 at most 1900. There are some non-100 letters by the shift congruence. Their total is at least 900 by purity of $100j$ through $j=8$. If ten 100s occur altogether the other letters therefore total 900 and must be ten 90s. To check this, the number of short letters would be $10u$, giving $19u+9v=90$ with $v$ the number of 90s, hence $u=0$. Some positive-level word contains a 90 by the shift congruence. It ends with an $\alpha$, hence a 100 since there are no short letters. Also $W_0$ ends with a 100. Thus even in this case a 90 separates two of the 100s.

## Propagating the diagonal obstruction

Use [the short-run lemma](../round3/topword.md) through depth nine as in [the terminal argument](../round4/terminal.md). The same proof applies to our inner banks: raised segments parallel to $YO$ are strictly on its inside and have opposite covers. We recall the more precise form used here. For a run read as $C_1$ from its $\alpha$ end, consider the diagonal beginning at the final $\beta$ with the last slant of length 90. The obstruction is that every supplied prefix of consecutive slants on the run side, through the length of the run, ends at a point straddled on this diagonal by the opposite bank. A protected run cannot have this obstruction. In particular a first opposite length different from 90 gives the obstruction by purity of $90j$ through nine. The induction in the short-run proof rules out the obstruction itself, including when it is inherited from a previous segment.

Read from $Y$ up the nonempty words. We prove that no $A_2$ or $B_2$ occurs, and that each nonempty word has to be followed immediately by another nonempty word one level higher.

At $Y$ only $\delta$ is available, so no letter can start with $\gamma$. The following is the induction condition at the start of a subsequent word:

* The starting point $L_i$ is straddled on the line of $R$. In the inner bank only the angle $\beta$ from $-w$ to $z^2$ is available there.
* If the word starts with $C_2$, a run of such letters read backwards has the inherited diagonal obstruction at $L_i$.

Assuming these starting conditions, no first $A_2$ or $B_2$ is possible. Its starting $\gamma$ cannot follow another $\gamma$. After $C_1$ the preceding maximal run is protected, since at its first $\alpha$ the neighbor is $\beta$ at $Y$, or the previous letter ends in $\gamma$ or $\alpha$, leaving $\beta$ or $\alpha+2\beta<\gamma$. Its last slant cannot match a 90 against the $\alpha$ remaining before the proposed $\gamma$. After $C_2$, read that maximal run backwards. The proposed $\gamma$ leaves a $\beta$ neighbor giving protection. At the opposite end it cannot reach $Y$ or meet an earlier $A_1,B_1,C_1$ because its final $\beta$ leaves only $\alpha$ or $3\alpha$ for the neighbor. At an interior junction the continuing wall precludes a slant straddle there. If the run reaches the start of the word at positive level, use the inherited obstruction instead.

Consequently the terminal $\alpha$ must belong to $C_2$. The same backward argument proves that its terminal $C_2$ run **cannot be protected**. At $U$ it would be protected since the transverse 19 along $-z$ is opposed by the whole 90 of the collar. After $R$ it would be protected by the neighboring $\alpha$ in the three-angle sector. Hence the word is at a level $i<P$ and ends at $H_i=L_{i+1}+J$.

For this reverse run the first transverse edge goes from $H_i$ down to $L_{i+1}$. There is no $w$ continuation at $L_{i+1}$, so no straddle there parallel to $YO$. Nor can the down cell of the protection test occur, since it would supply such a continuation. The failure of protection therefore forces a straddle at $L_{i+1}$ along the slant of direction $z^2$. The true side contains the ray $z$ toward $H_i$, so the open flat sector runs from $z^2$ to $-z^2$ counterclockwise. If $W_{i+1}$ were empty this would be impossible: an incoming $J$ or the collar at $U$ would give $-z$ inside this flat, and an incoming $R$ would have its terminal $\beta$ inside it. Thus the next word is nonempty and its available initial angle is exactly $\beta$, as asserted.

Finally check inheritance. The last $C_2$ before this turn has a whole 90 from $H_i+100w=L_{i+1}+R$ to $L_{i+1}$. If its starting point is internal to the word, the continuing wall there forces the opposite bank to begin there too. Its first length cannot be 90 because of the straddle at $L_{i+1}$. The same holds at $Y$ if this is the only letter of $W_0$. If instead the whole preceding positive-level word is this single $C_2$, trace back through that word's own inherited diagonal. Thus a string of one or more supplied 90s leads to $L_{i+1}$ from a common end with a different first opposite length. All the supplied edges are on the same side: the slant is followed in direction $z^2$ with the $C_2$ tile clockwise of it. If the next word starts with $C_2$, its first slant continues this string, and all supplied prefixes of the reverse run's diagonal continue it as well. The number already supplied plus the new run length is at most nine by the concatenated block bound. Purity therefore forces the claimed obstruction at every such prefix.

Starting with $W_0$, the induction would require a further nonempty word even after level $P$, a contradiction.
