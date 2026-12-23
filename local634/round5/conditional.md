# The lower words with more than one type of strict drop

Assume the first eight integral rows, $A=d\in\{0,19\}$ in [the rows notation](../round4/rows.md). Keep $P=10-k$, $Q=2-d/19$, and use
$$
 J=19z,\quad R=-90z^2,\quad H=19,\quad A'=-100z^2,\quad C=-19z^2
$$
for the possible strict vectors of [the right cut](../round4/drop.md). The letters $A_1,B_1,C_1$ and their reversals always denote bank letters, not steps of this walk.

From $U$ at each stage go as far as possible along $+w$, using the bank on the inside, away from $YO$. This is a whole-edge walk as in [the lower endpoints proof](wall.md). In fact the reverse of every arriving strict step points into the inner half-plane. Then take a strict step. Use the following priority after each parallel stretch, including an empty stretch.

* Choose $J$ if available.
* Otherwise, if a true tile on the clockwise side of a ray $-z^2$ supplies a strict edge there, take this edge.
* Otherwise take $H$.

Indeed a strict edge must be available, since a further parallel ray $w$ is not. If a tilted ray $-z^2$ were the only strict direction, it would have a true corner on the clockwise side. The gap on the other side up to $-w$ is $\pi-\beta>\gamma$, forcing a flat on that side. At an exterior point on $XY$ the boundary provides $H$ toward $Y$ if a tilt might otherwise be considered, and on $XO$ the direction $z$ is strict. At $X$ the gap exceeds the initial bound.

Let $T=-w$. Read the inner bank words in direction $T$ in reverse order of the stretches, starting with the exterior prefix from $Y$. Denote these by $W_0,\ldots,W_m$ from $L_i$ to $E_i$, allowing empty words. Here $L_0=Y$, $E_m=U$, and a strict step goes from $L_{i+1}$ to $E_i$.

**Conditional obstruction.** At least one of the following must occur.

1. Ten consecutive length-100 letters in the concatenated words.
2. A $C$ whose chosen clockwise corner at its start is $\gamma$.
3. An $H$ with a flat clockwise side at its start, including a possible exterior half-plane.
4. An $H$ with a true clockwise $\alpha$ at its start. Here the starting point is straddled on the line of $-z^2$ and there is also a whole outgoing $A'$ on the opposite side of that line.

More precisely, if the first alternative fails, read from $Y$ and stop at the first nonempty word with a terminal $\gamma$, if any. Such a word must occur and must be reached by one of the exceptional steps 2–4, unless $W_0$ is empty and an exceptional step already reaches $Y$. No $A_2$ or $B_2$ occurs up to and including that word. For case 3 the terminal $\gamma$ requires $B_1$ and for case 4 it requires $A_1$.

## Local calculation

A chosen tilted edge has no clockwise $\beta$ at its starting point, since that would give a continuation along $w$. Thus $R$ starts with $\gamma$, $A'$ with $\alpha$, and both end with $\beta$ immediately counterclockwise of the reverse ray $z^2$. The remaining sector up to $w$ is $3\alpha$. A $C$ starting with $\alpha$ ends with $\gamma$, leaving $\alpha$ up to $w$; its transverse side on $-z$ is a whole 90. A $C$ starting with $\gamma$ ends with $\alpha$, with its transverse 100 on $-1$, leaving $\gamma$ up to $w$.

An $H$ with a true clockwise $\gamma$ starts with transverse 90 along $-z$. It ends with $\alpha$ after the reverse ray $-1$, leaving $\delta=\alpha+\beta$ up to $w$. A clockwise flat at its start has to be followed by a true $\gamma$ on the other side of $H$, as $\alpha$ would supply an unlisted strict direction. In this case the sector left counterclockwise from the incoming $-1$ up to $w$ has size $\gamma$. The clockwise $\alpha$ case supplies a 100 toward $-z^2$. By the priority rule the other side there must be flat, and the $H$ ends with its clockwise tile's $\gamma$, using the entire gap from $-1$ to $w$. Its transverse 90 along $w$ is the terminal $A_1$.

At any nonempty word where the available terminal sector is $3\alpha$, $\delta$, or $\gamma$, the last tile, unless it uses a whole $\gamma$, has a true neighbor showing $\alpha$ or $\beta$ immediately beside the terminal side of that tile transverse to the word. More explicitly, $3\alpha$ gives three $\alpha$ corners; $\delta$ gives one $\alpha$ and one $\beta$; a split $\gamma$ gives two $\alpha$ and one $\beta$. In these last two split cases a terminal $\beta$ has only $\alpha$ neighbors on its inner side. At a clockwise-flat $H$ a terminal $A_1$ with $\gamma$ is impossible, since its 19 on $-1$ would end exactly at the start of $H$, contrary to a straddle. A true $A_1$ in this position also precludes an exterior flat.

## Reading the words

Assume the ten-letter alternative fails. If $W_0$ is empty the final strict step reaches $Y$. A $J$ cannot do so since it increases height. The tilted steps ending $\beta$ or $\gamma$ cannot do so either: the angle $\delta$ at $Y$ already requires $\beta$ from $-w$ to $z^2$. An $H$ along the exterior base has the exterior flat. Thus only the stated exceptions remain in this case.

Start with $W_0$ nonempty. Use exactly the diagonal obstruction and depth-nine induction of [the lower endpoints proof](wall.md). At $Y$ the initial angle is $\delta$. At each subsequent start reached by the induction the available initial angle is $\beta$ with the inherited obstruction. Neither permits a first $A_2$ or $B_2$ by that proof. A terminal $\beta$ is impossible: it would end a protected $C_1$ run but the remaining $\alpha$ neighbor cannot provide the required side 90. A terminal $\alpha$ requires $C_2$, and the reverse run cannot be protected. All true $\alpha$ and $\beta$ neighbors at its first transverse edge give protection as before. So does the actual 90 opposite the 19 at $U$ or at a $C$ ending with $\gamma$.

Thus unless a terminal $\gamma$ has occurred, we must have arrived by $J$. The proof there applies without modification: the reverse run starts with a 19 from $E_i$ to $L_{i+1}$. There is no $w$ continuation at this latter point. Lack of protection forces a straddle along $z^2$ with its flat counterclockwise from $z^2$ to $-z^2$. This is incompatible with $W_{i+1}$ empty, since the incoming reversed $H$ or $J$ ray or the collar's $-z$ would be strictly inside the flat, and any chosen tilted step would have its terminal corner there. Consequently $W_{i+1}$ is nonempty and starts with available angle $\beta$ and the inherited diagonal obstruction. Its proof uses only the bound of nine consecutive 100s, not the available strict directions. The induction cannot run past $W_m$. This proves the claim.
