# The terminal side obstruction

Use the central theta placement of [top.md](top.md), with $e=f-1$, $f\ge3$, $L=b=e+f$, $t\ge1$. Suppose the only root owners $F,G,H$ have nonempty index sets contained in $\{-3,0\},\{-2\},\{-1\}$ respectively. Either index of $F$ may be absent, in which case its steps are deleted from the table below.  At the identity label assume every $b$ edge has the equality sign in [current.md](current.md). Initially all three owners may have arbitrary descendants.

**Theorem.** In any such tiling, the side owner supplying the terminal horizontal run must have a strict descendant. More precisely, if the path from $X$ ends horizontally, $H$ has a strict descendant. If the path from $Y$ ends horizontally, $G$ has a strict descendant. In particular these hypotheses are impossible if both $G,H$ are terminal. Only the indicated side owner needs to be terminal for the corresponding contradiction.

## The plateau contains at least f steps

The root proof of [theta §2](theta.md) applies unchanged to the identity label. Indeed endpoint measures balance separately at every lower index, since on an owner's blocks the measures at $j$ and $j-3$ agree and have finite support. No unpaired $b$ edge based at identity can straddle another identity endpoint: their directed separation on that block would be a multiple of $b$. The color rule applies at all true corners at identity. Neither a child coset nor its descendants contain the identity. Thus we get the three paths from $X,Y,O$ to a common full vertex $E$, with the table
$$
\begin{array}{c|c|c}
 &A&B\\ \hline
 X&z,-w^2&1\\
 Y&-1&z^2,-w\\
 O&w&-z
\end{array}
$$
where the vectors are given in units of $b$. There are no cycles. Both $X,Y$ have strictly rising nonhorizontal steps and at most one horizontal direction each, while $O$ descends strictly. All paths end in one common column. In particular exactly one of the $X,Y$ paths ends horizontally. Reflect if needed so this is $X$, and suppose for contradiction that $H$ is terminal. Reflection exchanges $G,H$, preserves the allowed set of indices of $F$, and preserves the asserted identity sign since the tile orientation is restored to counterclockwise.

Call a root branch the union of an owner incident to the identity and all its descendants. Distinct root branches share no label other than identity, by the coset tree. If a block has any non-$b$ edges, all of those edges are in one owner. All true endpoints of its banks have labels in that owner's coset, even at T-junctions. This follows by starting at a common endpoint and integrating along either bank: the only nontrivial steps belong to the owner's factor. Thus on a block owned in one branch, any $b$ edge from another branch has both endpoints at identity and the block owner itself is incident to identity. The crossing $b$ edge belongs to a root owner, and the block owner is a different root owner. This assertion concerns the whole block and allows additional $b$ edges on either bank. On a $b$-only interior block the two words match individually. A matched pair crossing between branches would have identity endpoints and is impossible by the equality sign. On each whole exterior side the non-$b$ edges share a root owner, since its endpoints are at identity, so the same label argument applies there.

Consider the union $U$ of $F$ and its descendants. Its oriented boundary after subdivision has no nonhorizontal contribution except the nonhorizontal steps on the $X,Y$ paths. Indeed the possible non-$b$ axes in $F$ are $-3,0,3$. Neither $G$ nor $H$ can supply a $b$ edge at $-3,3$, and these are not exterior directions. The exterior legs belong to $G,H$. Thus across nonhorizontal blocks only identity $b$ edges of $F$ transfer, and conversely each such edge of $F$ transfers or is exterior. For the converse, a nonhorizontal $b$ edge of $F$ cannot lie on its own axes. On a block owned within its branch another owner would have to contain identity, impossible. On a $b$-only block the opposite aligned edge would have the wrong sign. Together these observations identify all nonhorizontal terms of $U$. The statement concerns the sum on each entire straight block after subdivision, so it remains valid even when pieces of $b$ edges on opposing banks do not align.

Every nonhorizontal step on $X,Y$ is strictly upward. Consequently each generic ordinary horizontal slice of $U$ between heights $0$ and $E$ is the single interval between the two paths. At greater heights it is empty. This follows by taking the oriented jumps of its indicator along the slice from left to right. At heights avoiding all tile vertices there are exactly two opposite jumps below $E$ and none above. Write $P$ for the beginning of the final horizontal run of $X$, of $r\ge1$ steps. The limiting interval from below is exactly $PE$ since the $Y$ path ends with a nonhorizontal step.

The top supporting line of $U$ meets $U$ in exactly $PE$. In fact every point of the finite union of nondegenerate closed triangles $U$ is a limit of interior points at generic heights. Thus the absence of generic slices above $E$ excludes every point above it, and any point at this height must lie in the limiting interval from below. Conversely every point of that interval is a limit of points of $U$ and $U$ is closed. Every nonvertex of $U$ on this supporting line belongs to a whole horizontal side of a tile contained in $U$. An edge cannot protrude beyond $PE$ by the support just proved. No two such edges overlap in positive length since all these tiles are on the same side of the line. This supplies one partition of $PE$ by whole edges. The other bank is the terminal run of $b$ edges of $H$ at identity, on the upper side by its counterclockwise orientation.

In the lower partition supplied by $U$, let $u,v,l$ count the edges of lengths $ef,f^2,b$ respectively, with no restriction on the owners contributing them. Then
$$
 rb=u ef+vf^2+lb,\qquad 0\le l\le r.
$$
Since $b$ is coprime to $f$, we have $f\mid r-l$. If $r<f$, this forces $l=r$ and $u=v=0$. Both partitions then consist solely of $b$ edges and align individually starting from $P$. The opposite $b$ edges share their endpoints with the identity edges of $H$ and thus also have identity label. This is impossible by the equality sign, because both traversals of a $b$ edge of any fixed exponent at identity would have the same direction. Thus $r\ge f$. A possible nonidentity $b$ edge on the opposite bank was allowed throughout.

## The terminal side is impossible

Use coordinates in the basis $p=fz,q=-fw^2$ based at $X$. The only exposed slants of $H$ come from its own steps $1$ on $X$ and $w$ on $O$, respectively $(-e,f),(-f,e)$. Its axis steps along the paths are $z,-z$ horizontally inward on $X,O$ respectively and $-w^2$ vertically upward on $X$. These are all the exposures besides the horizontal exterior $XO$: other owners can transfer to $H$ only at identity, and $H$ has no descendants. Thus $H$ has a single interval at each generic height between its bottom side and $E$. Write $D$ for this height range, $N_x,N_w$ for the numbers of slants of the two kinds. Then $D=eN_w\ge fN_x$.

At the sole index of $H$ put $k=-J_{-1}$. Its nonidentity $b$ edges pair exactly, and at identity the two signed totals are $-N_w,N_x$. Thus
$$
 N_w+N_x=Lk,\qquad |H|=L^2 k,\qquad D\ge efk,\qquad N_x\le ek .
$$
If $r\ge f$, then $k\ge2$. The final slant run on $X$ in these coordinates has $r$ steps, while $O$ ends horizontally. In particular the top interval has positive width $W$. Removing the unpaired half-cells leaves limiting width $W-e$ integral, so $W$ is a positive multiple of $L$, since the terminal horizontal run of $O$ has physical length a multiple of $L$.

The descending rectangle argument of [theta §4](theta.md) gives $W\ge eL$. Indeed suppose $W=Lm$ with $1\le m<e$. The left wall remains consecutive slants to depth $fr\ge f^2>ef$. The other wall consists of slants of height $e$ and horizontal shifts. At depths $fi$, $1\le i\le m$, the remaining width drops by $e$. Up to and including depth $fm$, all starts have depths in the semigroup generated by $e,f$ because all width events in this strip do. Here the $X$ wall has not reached a vertical segment, and all jumps on the $O$ wall are at depths divisible by $e$. Thus no rectangle of height $e$ ends at those depths. The initial width $Lm-e$ allows just $m-1$ rectangles of height $f$, and the count starting drops at least by one at each of these $m$ events, impossible.

The uncut width at depth $u$ from the top is at least $W+(L/ef)u$, because the widening rate is $f/e-e/f=L/(ef)$ on paired slants, is larger when the left side is vertical and all horizontal shifts widen downward. Integration with tile area $ef/2$ gives $L^2k\ge Lk(2e+k)$, impossible for $k\ge2$.
