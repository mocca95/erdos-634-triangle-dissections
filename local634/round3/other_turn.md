# A horizontal reversal on the opposite path

Take the axial case of [the single reversal classification](single.md), in the central theta setting with $e=9$, $f=10$, $L=b=t=19$. Reflect to make the $X$ path end with its positive horizontal run. Suppose the only reversed unpaired side at identity is an $A_{-2}$ on $Y$. It is a single $+1$ step flanked by steps in $\{z^2,-w\}$. Write $E$ for the common sink, distinct from the notation for the reversed endpoint in the fan classification. Write $W,Z$ for the numbers of $w,-z$ on $O$, respectively. The signed count $n$ on $Y$ counts $-1$ positively and this unique $+1$ negatively.

## The terminal side

As in [the grouped argument](central.md), there are three paths, and no whole match between groups. The base is still height monotone and so is the $H$ side, since $Y$ does not bound $H$. The final runs of $1$ on $X$ and $-z$ on $O$ again have at least ten steps. The side heights on $O$ are $9W,9Z$. The second is the height of $E$ above $YO$, not necessarily the total span of $G$. On the other wall of $G$ only the exceptional step can decrease height, by ten. Hence its full span is at most $9Z+10$, by the boundary crossing argument and containment in the target.

If $W\le91$, the sharp bound gives a lifted $H$ without index $-2$, hence $Z\ge90$ by [the width bound](deform.md). As in the central proof $W\ge20$, the base branch has span at most $800$, and it is pure in indices $-3,0$. The synchronized top band argument of [the short base calculation](short_base.md) goes through with the following clarification.

In a $z,z^2$ band the test of $z$ runs in $H$ does not involve $Y$, and any $Y$ shift is at a multiple of nine in base depth. In a $-w^2,-w$ band suppose the last $-w$ run has length $j<9$. The band has height at least $90$ so its preceding shift has depth $10j$ in base coordinates. There is no $X$ shift on this line. Axial base lengths are multiples of ten, so the step count of the shift is a multiple of ten. It must be an ordinary $-1$ run of length at least ten, since the reversed step is isolated. In reflected $G$ coordinates that much descent from $E$ in reverse order more than offsets the sole possible subsequent increase of ten. Thus the last $-w$ run is the top supporting interval and must have at least ten steps by the usual opposite-bank argument, a contradiction. This gives the nine steps needed in the top base band. Hence the final $1$ run on $X$ has at least $90$ steps and $W\ge100$, impossible. We conclude $W\ge92$.

## When $Z\le19$

In this case $G$ has span at most $181$. The [projection](sharp_height.md) and [side exclusion](no_minus2.md) apply after reflection. To use the terminality proof of [the small opposite side](opposite.md) we require span less than $95+1620/19$, just below $181$. We only need that proof when $Z\le18$. If $Z=19$, the base height is at most $10(190-92-19)=790$, so it is covered by the short-base case below. Assume henceforth $Z\le18$. The span at most $172$ forces terminality, and the branch uses only the single reflected index. The head imbalance and displacements give
$$
 Z+n=19g,\qquad 9Z=10n+(19/10)d,
$$
where $d$ counts $z^2$. Since $n\ge-1$ and $Z\ge10$, $1\le g\le Z/10<2$. Thus
$$
 Z=10+q,\qquad n=9-q,\qquad d=10q,\qquad 0\le q\le8.
$$
Write $B$ for the number of $-w$ steps on $Y$. Comparing the base height with $O$ gives $B=90-10q-(W-90)<10n$.

## The vertical runs are whole groups of ten

Read $Y$ backwards from $E$ in the reflected side coordinates of [the small opposite side](opposite.md), with depth increasing toward the base $YO$. Left slants have displacement $(9,10)$, with the single reversal $(-9,-10)$. Horizontal shifts have displacement $(-19/10,0)$ and vertical steps $(0,19/10)$. Every vertical line has a total number of vertical steps divisible by ten, by axial length balance in the single-index filling. No such line returns across a horizontal shift. Indeed a return would require $9i=(19/10)m$ for the intervening signed slant count $i$ and horizontal count $m$. Since $|i|\le n+1\le10$, this forces $i=m=0$. Hence before each horizontal shift the **cumulative** number of vertical steps is divisible by ten. Thus horizontal shifts occur at integral depths.

Remove the half-cells along the ordinary and reversed slants. For a reversed slant the half-cell lies on the other side of the directed line, with its vertical cutoff at the shallow endpoint. In the signed width of the remainder the ordinary left slant causes a drop of nine at its shallow depth, and the reversed left slant a gain of nine at its **deep** depth. These formulas follow by replacing the oriented diagonal by its two axial legs in the boundary. All other jumps are at integral depths, including the right wall events and the bottom. The remainder is a disjoint union of $9\times10$ and $10\times9$ rectangles as before.

In each nonintegral depth class modulo ten, the sum of the jumps of this width is zero modulo ten. Indeed width-nine rectangles start and end within the same class and width-ten rectangles contribute zero modulo ten. If $q=0$ there is nothing to prove. Otherwise $n+1\le9$, so the number of ordinary slants at a nonintegral class equals the number of reversed ones there. If such a class exists, an ordinary and the reversed slant must have the same number of preceding vertical steps: congruence of the two jump depths modulo ten (a slant's endpoints differ by ten) forces the difference of the step counts divisible by $100$, while $d\le80$. No vertical step then lies between these slants. No horizontal shift can intervene either, since the preceding vertical count is not divisible by ten. But the reversed step is flanked by nonslant steps. This contradiction proves all shallow depths integral. Thus all vertical runs are in groups of ten, since the count before every slant and horizontal shift and the total are divisible by ten.

## Counting the remaining rectangles

Use the finite set of depths
$$
 \mathcal B=\{9p+10j:0\le p\le q,\ 0\le j<9\}.
$$
First exclude a horizontal shift at depth $-10$. By [the parity argument](parity.md), at each nonzero height residue modulo nine the total number of horizontal $-w$ steps on $Y$ is divisible by nine. The proof is unchanged by an inverse even letter, since it is the signed number of preceding even steps that gives the residue. The terminal height $9Z$ is zero modulo nine, so the test works for depth as well. On each such line the total is also divisible by ten by horizontal axial length balance, even for several collinear shifts, because $O$ has no horizontal steps there. Thus it is zero since $B<90$.

Every ordinary left slant starts at depth $19p+10i$ where $10p$ vertical steps and a signed count $i$ of slants precede it. Its $j=p+i$ lies in $[0,8]$. Indeed $i\ge-1$ and the only negative possibility would require depth $-10$ before an ordinary slant. Between the reversed and this ordinary slant there would have to be a nonslant step. With $p=0$ it must be a horizontal shift at depth $-10$, already excluded. At the other end $i\le n$ since one of the $n+1$ ordinary slants is still to come. Equality $p+i=9$ would require $p=q,i=n$, so that the ordinary slant would start at the bottom, impossible.

The reversed slant contributes at its deep endpoint, at depth $19p+10i$ with $0\le i\le n+1$ the count before that step. This depth is nonnegative. Every left shift is at a depth of the displayed form with $i\ge-1$. If $p+i\ge9$ its depth is at least $90$. Such an event cannot be a predecessor of a member of $\mathcal B$ in the semigroup of $9,10$: the representation of a member has both coefficients unique and smaller than $10,9$ respectively. Right wall events that could be predecessors have depths $9j$ with $0\le j\le q$, and there are no right shifts there. The bottom is not a predecessor either.

All width events thus occur at nonnegative semigroup depths. By induction the same holds for all rectangle starts, so every end in the test set comes from a start in the set. Sum all the left horizontal shift lengths in $\mathcal B$ in step units as $10M$. Their total on each such line is divisible by ten because there are no right shifts there. Thus $M\le B/10<n$.

The available inventory for a first exchange of rectangle widths, exactly as in [the opposite-side proof](opposite.md), is at most $q+M<9$ units of width ten and $M+1\le n<10$ units of width nine, the extra unit coming from the reversal. Consequently no exchange is possible. There are $n+1$ ordinary left slants to charge against only $M+1<n+1$ supplies of width nine. This contradiction proves $Z\ge19$.

## Remaining heights

Now $D_F/10=190-W-Z\le79$ and the base branch is pure by [the short base lemma](short_base.md). Its synchronized bands give $D_F\ge90$, so $Z\le89$. The span of $G$ is at most $9\cdot89+10=811<820$. It therefore satisfies the sharp projection bound and, after reflection, the exclusion of index $-2$. We now have all the hypotheses of [the pure-base exclusion](yturn.md), including $W\ge90$ and $Z<90$. Its contradiction proves that the sole reversed unpaired side in the axial alternative cannot be a horizontal step on $Y$.
