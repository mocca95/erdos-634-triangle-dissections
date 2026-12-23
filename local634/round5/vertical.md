# The vertical side cannot turn toward the lower end

Take $h=19k$, $1\le k\le8$, $d=A\in\{0,19\}$ in [the first eight rows](../round4/rows.md). Use physical coordinates $x+zy$, $w=1/z$, the ordinary collar, $B=(d+1501,h)$, $U=B+1710z$. Write $P=10-k$ and $J=19z$.

**Proposition.** Suppose a nonincreasing whole-edge walk toward $YO$ from $U$ begins with $i$ consecutive $J$ steps, allowing $i=0$. Then at $V=U+iJ$ there is no ray of tile edges in direction $w$, even as part of a straddling edge.

Every point reached on this walk has the [right-cut list](../round4/drop.md) of possible strict steps, since one can always complete by the projection walk. The same holds after parallel whole steps in either direction and even with retracing. In particular at most $P\le9$ steps in direction $z$ occur on a walk, all of length 19. The gap at $V$ is still positive, since even $P$ such steps leave $19(2-d/19)>0$.

## The bank from B to V

Suppose such a ray exists. The vertical segment from $B$ to $V$ lies on tile edges. At $B$ there is a continuation in direction $1$ along the horizontal cut, since its full width from $XO$ is at least $18\cdot90>1501+d$ by the rows argument. At $V$ the ray $w$ points into the half-plane to the right of that vertical segment. Therefore on its right bank neither endpoint permits a vertical straddler. The bank consists of whole edges with available initial angle $\delta=\alpha+\beta$ at $B$ and terminal angle $\alpha$ at $V$, from $-z$ to $w$. In particular these sectors have true corners. The number of lengths 100 in the word is at most nine. Indeed in
$$
 90u+19v+100r=1710+19i
$$
one has $v=i+10n$, $n\ge0$, as $0\le i\le9$. Then $9u+10r+19n=171$, so $r+n$ is a multiple of nine no greater than 17.

We apply the word proof of [the terminal obstruction](../round4/terminal.md). The only new issue is the protection of a terminal $C_2$ run when read backwards from $V$. We give the run argument allowing an extension, as in [Paliy's BAND §1](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/BAND.md).

## The run argument with an extension

Use steps $p=100D$ along a straight bank and $q=19F$ into the chosen half-plane, with unit directions $D,F$ at angle $\alpha$. An up cell has vertices $S,S+p,S+q$ with respective angles $\alpha,\beta,\gamma$ and slant of length 90 joining the last two. The down cell completes the parallelogram. For an admissible start to depth $j\ge1$ require:

1. At $E=S+q$ there is no straddle on a line parallel to the slant. If a straddle occurs parallel to $p$, there is a chain of at most nine whole edges of length 19 from $E$ in direction $-D$ on the bank toward $-F$, ending at an endpoint not straddled on this line.
2. If $j>1$ and the down cell and the next up cell at $S+q$ are both supplied, this next start is admissible to depth $j-1$.

The usual protected starts are admissible with no extension. In particular a transverse line on the exterior, an opposing 90 or 100 on $q$ from its start, or an opposing $\alpha$ or $\beta$ corner gives this through depth nine. In the nonmatching case the endpoints of supplied $19i$ chains for $i\le9$ are straddled along that chain by purity. If the opposite edge has length 19 with $\alpha$ at the start, there are two $\gamma$ at the other end. When the down and next up cells are present their $\beta+\alpha$ leaves $\alpha+\beta$, giving the criterion again. These are the standard cases of the terminal proof.

For $j\le9$ up cells in a row with an admissible start to depth $j$, the last slant has a whole opposite match of length 90 if the opposite bank begins there with a whole edge. Here all raised lines in use have an opposite bank. Indeed each is parallel to $BU$, strictly to its right, so it cannot be on the only parallel exterior side $XO$.

For details, put $Z_t=S+(j-t)p+tq$. As in the terminal proof, rule out the following obstruction by induction: whenever the consecutive slants up to $Z_t$ on the run side have been supplied, $1\le t\le j$, the opposite edge straddles $Z_t$. A nonmatching opposite start gives this obstruction by purity of $90t$ through nine. For $j=1$ the obstruction violates condition 1. At each earlier junction of a longer row, the shorter-prefix assertion forces a match since the bank continues. A reflected match would put a second $\beta$ beside the preceding $\beta$ and following $\alpha$, leaving $2\alpha$ and hence protection at the next up cell. That suffix inherits the obstruction, impossible. Thus all these matches are the standard down cells.

Their tops form the segment from $E$ to $Z_1$ of length $100(j-1)$. At $Z_1$ the diagonal straddler precludes a straddle on the top line. At $E$ use condition 1 to extend backwards by $l\le9$ short edges if needed, taking $l=0$ otherwise. Both ends are now clamped. Its upper bank has exactly $l$ edges of length 19 and $j-1$ of length 100. Indeed the number of short edges is $l$ modulo ten and hence at least $l$. Removing these leaves $100(j-1)$, pure through $j-1\le8$ by [the strict calculation](../round4/strict.md). The cover ends with $C_1$ since only $\beta$ remains next to the diagonal straddler. Take the maximal terminal $C_1$ run. If it is the entire cover then $l=0$ and condition 2 applies. Otherwise the preceding letter is $C_2,B_1$ or $B_2$, leaving a gap $\beta$ or $\alpha+2\beta$ and hence a protected start. In all cases the shorter run inherits the obstruction along the continuation of $Z_0 Z_1$, a contradiction.

## Starting the terminal run

Read the terminal run backwards, so $D=-z$, $F=w$. The first $q$ starts at $V$. Follow the test of condition 2 through the supplied up cells on this line, until the first common endpoint of the two banks after $V$, if any. At earlier endpoints the opposite bank straddles along $w$, so condition 1 holds. Every supplied point of this chain is reachable from $U$ by whole steps, since $w$ is parallel to $YO$. All breakpoints on both banks of the same maximal wall are reachable by taking a common endpoint first.

On the opposite bank, facing $YO$, the edges are 90 or 100. Indeed a 19 along that direction would require an unlisted strict step: at the lower end its $\alpha$ would use $100z$ and its $\gamma$ would use 90 along $1$. A 90 edge has at its lower end $\gamma$ with strict side 19 along $1$; a 100 has $\alpha$ with strict side $J$. This follows also from the right-cut list by inspecting the lower angle $\alpha$, $\beta$ or $\gamma$ from the ray $-w$ into the outward half-plane.

At the first common endpoint $E$ the supplied up cell has $\gamma$ between $-w$ and $w^2$. If the arriving opposite edge is a 90, there are two $\gamma$, precluding a flat. If it is a 100, there is an $\alpha$ between $z$ and $-w$ and a true $J$ from $E$. A slant straddle would have to leave precisely $\beta$ between $-w^2$ and $z$. Its true corner would supply a strict step of length 90 or 100 along $z$, impossible. If the straddle is instead vertical, follow the $J$ edge from $E$ on the bank toward $-w$. As long as its endpoint is still straddled vertically, take the next whole edge on this bank in direction $z$. Every such step is strict and thus is another $J$. There are at most nine before reaching a clamped endpoint, by the walk count. This is precisely the extension in condition 1. If further cells in condition 2 are present, the next whole edge of the opposite bank along $w$ has length 90 or 100. This supplies ordinary protection for all remaining steps. The start is admissible to depth nine.

## Conclusion

For clarity, read the whole right bank from $B$ to $V$ with the usual letters $A_1=(90;\beta,\gamma)$, $B_1=(19;\alpha,\gamma)$, $C_1=(100;\alpha,\beta)$ and subscript 2 for the reversals. There is no first $A_2$ or $B_2$. Its $\gamma$ cannot start at $B$ or follow a $\gamma$. After $C_1$ the preceding maximal run starts protected by the $\beta$ at $B$ or after an earlier $\alpha$ or $\gamma$ by the usual gaps. Its last $\beta$ cannot meet a $\gamma$, since only $\alpha$ remains and cannot supply a matching 90. After $C_2$ read that run backwards, protected by the proposed $\gamma$ leaving $\beta$. It can neither reach $B$ with only $\alpha$ remaining nor meet an earlier $A_1,B_1,C_1$ because these end with $\gamma$ or $\beta$, leaving $\alpha$ or $3\alpha$. At internal points the continuing bank prevents a slant straddle; at $B$ the slant is strictly inside the available angle so its other bank starts there too.

Hence the required last $\alpha$ forces $C_2$. Its reversed run is admissible by the preceding calculation and has length at most nine. It gives the same contradiction at the other end. This proves the proposition.
