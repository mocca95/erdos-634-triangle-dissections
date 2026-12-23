# The first common point on a transverse chain

Assume $1\le k\le9$, $d=0$ and $h=19k$. Put $P=10-k$. For $k=9$ use the overhang and list of [the ninth height](ninth.md); for smaller heights use [the first eight rows](../round4/rows.md). In each case there is a horizontal overhang beyond $B+19$ (width 1520 is impossible at $k=9$). Assume a first step $H=19$ from $U$ to $V$ with a clockwise $\gamma$ at $U$.

**Proposition.** No run of $i\ge0$ steps $J=19z$ from $V$, including an empty run, ends at a point $V_i$ with a ray $w$.

By [the column argument](stall.md) and [the strong diagonal lemma](strong.md) only one case needs checking. The whole right bank there from $M'$ to $V_i$ is $C_2$ letters. Its length $90j+19i$ with $0\le i\le9$ and $10\le j\le18$ is a multiple of 100 only when $i=0,j=10$. Thus read this row downwards from $V$, as nine $C_1$ with $p=-100z$ and transverse step $q=19w$. Every supplied prefix on the transverse line has endpoint $E_s=V+sq$. We show the strong diagonal lemma still holds for this row. Its resulting first common point along the diagonal then contradicts the opposite $\gamma$ in the column argument, as before.

## Restrictions at a prefix

Any strict ray at a supplied point $E_s$ must have one of the vectors
$$
 J,\ H,\ R=-90z^2,\ A'=-100z^2,\ C=-19z^2
$$
by [the right cut](../round4/drop.md), since the initial $H$ used one drop of 19. These restrictions continue to apply after further whole vertical $J$ steps. The [two-factor label](../round3/parity.md) at $E_s$ is $q_0^{-k}p_0^{-1}q_0^s$, with $p_0,q_0$ denoting the even and odd generators of order nine. This follows by going straight up $XO$ to height $h$, then across to $B$ and up to $U$ before the initial $H$ and $s$ transverse steps. In particular at $E_s$ with $1\le s\le8$ an immediate $H$ or $A'$ is impossible. It would append $p_0$, and all later steps would give only powers of $q_0$ since both 19 drops had been used.

A clockwise $C$ beginning with $\alpha$ is also impossible there. Repeat [the clockwise continuation](short.md) from that first $C$. Until the tenth $C$, the positive parallel walls contain at most $P-1\le8$ lengths 100 on their outer banks. Thus a strict continuation exists, using the clockwise side when tilted. The tenth $C$ again ends with $\gamma$ supplying 90 on $-z$. Finish by the lower-endpoint procedure there. The only change in that proof is that the total length of its words is $1710-19s-100n$, with $n$ the count of $R$ steps. If $u,b,r$ count the 90s, 19s and 100s in those words then $b=10m-s$ for $m\ge1$ and
$$
 9u+19m+10r+10n=171.
$$
Hence $m+r+n$ is divisible by nine and at most 17. In particular $r\le8$, giving the same contradiction.

## Raising the row

Use the induction of the strong diagonal lemma with the following additional starts. At the start of a row at $E_{s-1}$ of length $a$ letters, assume $s-1+a\le9$, that the $s-1$ initial transverse steps along $w$ have been supplied, and that each intermediate endpoint through $E_{s-1}$ is straddled along $w$ (except $V$). These starts are admissible through the remaining depth: while the transverse points are straddled the start test holds directly, and at the first common point the [vertical admissibility proof](vertical.md) applies, including its possible extension. Thus the original short-run matches for proper prefixes remain available. Induct on $a$, proving both conclusions of the strong lemma, including for all shorter prefixes of this same row. The proof of ordinary down cells at internal junctions is unchanged.

At $a=1$ the diagonal ends at $E_s$. A straddler along the diagonal there would supply a strict ray $-w^2$, not on the list. A second $\gamma$ opposite the incoming slant there, counterclockwise from $w^2$, would supply the strict ray $-w^3$, also impossible. This proves the base.

For $a>1$, consider the raised segment starting at $E_s$ provided by the down cells. Here $1\le s\le8$. If $E_s$ is straddled along $w$, use the previous proof unchanged with the new start at $E_s$. Otherwise we have reached the first common point, where the edge facing $YO$ arriving along $w$ has length 90 or 100 as in the vertical proof. A 90 would give the forbidden $H$. A 100 supplies a $J$, with corner $\alpha$ from $z$ to $-w$.

Suppose, as in the endpoint step of the strong proof, that $Z_1$ at the other end of the raised segment is straddled diagonally or has a second $\gamma$ on the arriving diagonal. It cannot then be straddled vertically. If $E_s$ is straddled vertically, follow the consecutive whole $J$ edges on the bank toward $-w$ to the first nonstraddled endpoint $T=E_s+lJ$, $l\le P$. If not, take $l=0$ and $T=E_s$. For positive $l$ all these edges begin with $\alpha$ and end with $\gamma$ since the first does and two $\gamma$ cannot meet. The cover from $T$ to $Z_1$ has $l$ short letters and $a-1$ letters of length 100, by the vertical proof. No 90 occurs. For positive $l$ this cover cannot start with a short letter, since $T-J$ would already be a common point, or $E_s$ would not have been straddled.

A cover starting with $C_2$ must have an adjacent $\alpha$ after its $\beta$, between $z^4$ and $-z^2$. To check this, for $l=0$ the remaining full sector for the cover is from $-z$ to $z$, with counts $(3,2)$ in $\alpha,\beta$. For $l>0$ the last $J$ gives an adjacent $\gamma$ from $z^2$ to $-z$, leaving the sector from $-z$ to $z^2$, counts $(4,3)$. [The short fan check](common.py) enumerates both sectors, allowing a flat and either hand at every true corner, requiring only that rays toward $YO$ belong to the five-vector list. With first $\beta$ it leaves respectively one and three possible angle words, all with the stated second corner.

When $l=0$ this second corner would supply a clockwise $A'$ or $C$ at $E_s$, just excluded. Thus the starting letter is $C_1$. Its transverse edge now faces a whole 90 or 100 at $E_s$, so this is a strong start. As in the previous proof the entire raised cover consists of $C_1$.

## The extended cover

It remains to consider $l>0$. We claim that the cover ends in a $C_1$ run preceded by $B_1$, hence with a strong start. We give the word details.

* There is no first $B_2$. After a $\gamma$ its starting $\gamma$ is impossible. A preceding $C_1$ run is protected in the usual way at interior starts after $\alpha$ or $\gamma$. At $T$ itself the start is admissible by the vertical proof: a $C_1$ here has its transverse 19 along $w$, and $T$ is reachable with the same strict list and at most nine $J$ steps. Thus its last slant cannot fit beside the $\gamma$. After $C_2$ the reversed run starts protected by the remaining $\beta$. At the other end it cannot follow an earlier $C_1$ or $B_1$, since $3\alpha$ or $\alpha$ remains. It cannot begin at $T$ either, since the established adjacent $\alpha$ forbids a matching 90. The adjacent true $\alpha$ and $\beta$ prevent a slant straddle at $T$.
* In fact no $C_2$ occurs. If such a run is followed by $C_1$ or $B_1$, the two $\alpha$ leave $\alpha+2\beta$, giving a protected start in reverse and the same contradiction at the other end. A terminal $C_2$ is impossible when $Z_1$ is straddled on the diagonal, since only $\beta$ remains. If the opposite $\gamma$ is present, $\alpha+2\beta$ remains, so a terminal $\alpha$ would have a $\beta$ neighbor giving protection in reverse.
* The cover thus ends with $C_1$, since the terminal sector cannot contain a $\gamma$. At least one $B_1$ is present. The last such letter gives the claimed strong start: its $\gamma$ leaves $\beta$ across the first transverse 19 of the terminal run.

Apply the strong lemma to this shorter terminal run. If $Z_1$ has the opposite $\gamma$, its last slant is forced to have a reflected match just as in the strong proof, impossible. Otherwise the diagonal continues from $Z_1$, and the strong lemma gives a nonstraddled endpoint without the opposite $\gamma$. This completes the induction and the proof of the proposition.

## Allowing an initial vertical run before the horizontal

In fact the same exclusion holds for every prefix $J^t H J^i$, where $t,i\ge0$, $t+i\le P$, and $H$ again starts with clockwise $\gamma$. Here $V=U+tJ+H$ and $V_i=V+iJ$. We justify the changes, including $t=9$.

Put $U'=U+tJ$. The available vertical line $BU'$ has length $1710+19t$ and a horizontal overhang beyond $B+H$ as before. Use the same column proof measured from $U'$. The first diagonal is clamped at $U'-90z$ by the continuing vertical line and at $V$ because a straddle would give the forbidden strict $-w^2$. The alternative double $\beta$ at its lower endpoint is excluded by the bank of length $1620+19t$, instead of 1620.

More generally, after $j$ cells let $M=U'-90jz$ and $M'=M+H$. The bank on $BM$ now has length $90(19-j)+19t$. By reduction modulo ten its number of short letters is $t+10n$, $n\ge0$. Removing $t$ short letters gives exactly the old bound of nine 100s, and if $j\ge10$ the entire bank consists of $t$ short letters and $19-j$ letters of length 90, by purity. The bank on $M'V_i$ has the unchanged length $90j+19i$. Thus for $j<19$ all arguments of the column proof apply. In particular at a stall $10\le j\le18$, every letter on $BM$ is $A_1$ or $B_1$ and ends with $\gamma$. The final one is $A_1$ as before, and the preceding one, if present, still leaves $\alpha$ opposite the slant. The mismatched diagonal count is unchanged.

At $j=19$ and $t>0$, $BM$ has length $19t$ and consists entirely of short edges. Only $B_1$ occurs. The last of these has a transverse 90 continuing horizontally beyond $M'$, so the bank $M'V_i$ of length $1710+19i$ is still excluded by the vertical calculation. This argument works at $t=9$ as well, even though a further cell of height 90 would fit metrically.

It remains only to check the restrictions at $E_s$ in the all-$C_2$ case. Its label is now
$$
 q_0^{-k}p_0^{-2}q_0^{-t}p_0 q_0^s.
$$
Appending $p_0$ still cannot give a word in the odd factor for $1\le s\le8$: the two positive $p_0$ letters cannot merge, even if $t=9$. For a clockwise $C$ starting with $\alpha$, necessarily $P-t\ge1$. The available $J,R$ steps after this $C$ decrease from $P-1$ to $P-1-t$. This offsets the added height $19t$, so the count $1710-19s-100n$ is unchanged. The other local and vertical tests use only the strict list and the total bound of nine $J$ steps. This proves the claimed extension.
