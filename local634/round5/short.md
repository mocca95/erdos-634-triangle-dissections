# No initial small diagonal drop at d=19

In the long-bottom first eight rows of [the rows argument](../round4/rows.md) assume $d=A=19$ and $h=19k$, $1\le k\le8$. Write $P=10-k$, $U=(1520,1710+19k)$ and use the strict vectors of [the right cut](../round4/drop.md). In particular $C=-19z^2$, $J=19z$, $R=-90z^2$.

**Claim.** An initial $C$ step from $U$ is impossible. The same holds after an initial string of $J$ steps.

## Choosing the clockwise triangle

In a whole-edge walk of nonincreasing gap to $YO$, the first $C$ consumes the sole packet of ten such steps. In detail the counts are now exactly ten $C$ steps and $9-k$ steps in $\{J,R\}$ in any completion, by the right cut. From just after the first $C$ to the tenth $C$ we can insist on strict steps using [the wall propagation](../round4/strict.md). The argument there uses only these counts and the list $\{C,J,R\}$ after the first $C$. At positive gap before the tenth $C$, every parallel outward bank consists solely of 100s, propagating by one fewer per layer while another $C$ is still owed. The length in 100s is at most $9-k\le8$, making both banks agree, so a strict step exists.

Suppose first that the walk starts with $i\ge1$ copies of $J$ followed by $C$. By [the right cut](../round4/drop.md) the two-factor label at $U$ is $q^{-k}p^{-1}$ and $J,C,R$ contribute $q^{-1},p,1$, respectively. After the tenth $C$, all available moves give only powers of $q$, so the label must then lie in $\langle q\rangle$. But the first $p^{-1}$ after the initial $q^{-k}$ cannot be canceled unless at least nine negative $q$ letters following it disappear as a power of nine, starting with the $i$ already present. At most $9-k$ occur. Thus such a walk is impossible.

Now suppose there is a $C$ at $U$. Its counterclockwise side cannot supply this short edge. An $\alpha$ or $\gamma$ there would require a true 100 along $1$ or 90 along $z$, respectively, both forbidden by the right cut. Hence its triangle lies clockwise and begins with $\alpha$, since the angle between the known $-z$ ray of the collar and $-z^2$ is only $\alpha+\beta$. It ends in $\gamma$, on the sector from $z^2$ to $-z$, supplying a whole 90 along $-z$.

In the strict continuation through the tenth $C$, whenever taking a step along $-z^2$ take the copy at the clockwise side. Such a corner exists, since a flat sector there would contain the previous $-z$ ray. Indeed after a $J$ this is its reverse, and after the preceding clockwise diagonal it is an incident ray as shown below. The chosen whole side can be either $R$ or $C$ and is legal since one may always continue from the new endpoint. Its initial corner cannot be $\gamma$ because of that previous $-z$ ray. Thus it ends with $\gamma$ again, since either length has $\gamma$ at one end. The other ray from the endpoint is $-z$, of length 19 for $R$ and 90 for $C$. This proves the induction. In particular at the endpoint $V$ of the tenth $C$ there is a whole 90 along $-z$, in the sector counterclockwise of the arriving reverse $z^2$.

## The remaining wall calculation

After this step only $J,R$ and parallel steps remain. Finish by [the lower-endpoint procedure](wall.md) with $V$ in place of its starting point. At this new start the required 90 along $-z$ has just been proved. Terminal protection and all later propagation for the inner bank words are therefore unchanged. If the gap at $V$ is already zero, there is just the exterior word. The arrival cannot be at $Y$ since it carries a $\gamma$.

Here the length bound is simpler and no moment congruence is needed. If $s_i$ count the lengths of those words, including the exterior one, and $r$ counts all $R$ steps from $U$ to $YO$, then
$$
 \sum_i s_i
 =1710+19k-171+19(9-k)-100r=1710-100r.
$$
This follows by taking the final $y$ coordinate. Each $J$ adds 19, each $R$ subtracts 81, the ten $C$ subtract 171 together, and each inner shift decreases $y$ by its length. Writing $a,b,c$ for the letter counts over all words gives $b=10n$ and
$$
 9a+19n+10c+10r=171.
$$
Thus $n+c+r$ is a multiple of nine no larger than 17. In particular $c\le9$. Every concatenated block of 100s now satisfies the required bound of the lower-endpoint proof. Its contradiction excludes this case too.
