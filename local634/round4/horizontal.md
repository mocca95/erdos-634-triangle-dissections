# A shared horizontal terminal edge with two incoming paths is impossible

Take the central theta conventions of [the single reversal classification](../round3/single.md), with $e\ge3$, $f=e+1$, $L=b=e+f$, $1\le t\le L$ integral. Assume its two-in, two-out alternative. This note excludes a horizontal final edge shared by $X,Y$. The shared edge need not be treated as an axial contact.

## Which boundaries contain the edge

Reflect so that the shared segment points in direction $1$, in units of $b$. Write it as $VE$, so $E=V+1$ in these units. The positive copy is $B_{-1}$ of class $X$ and the reversed copy is $A_{-2}$ of class $Y$. The endpoint fans give

* $X$ arrives at $V$ along $1$, $Y$ along $z^2$ or $-w$,
* $O$ arrives at $E$ along $-z$.

These facts hold for every $e$ here. They can be checked by the fan enumeration in [single.py](../round3/single.py), restricting the negative sector to $A_{-2}$, its partner to a cross, and the multiplicities to $(m,r)=(2,2),(2,3)$. For clarity the unpaired sectors in cyclic order are
$$
\begin{array}{c|c}
V & \alpha(A_{-2}^-),\alpha(B_{-1}^+),\gamma(B_{-1}^+),\gamma(B_{-3}^+\text{ or }B_0^-)\\
E & \gamma(A_{-2}^-),\gamma(B_{-2}^-),\gamma(B_{-1}^+).
\end{array}
$$
Here superscripts are the actual signs $\sigma$.

Use the three grouped branches $F,H,G$ of [the central proof](../round3/central.md), over the base, $XO$, $YO$ respectively. For boundary cancellation only the single double segment requires a change. The two sides of $VE$ belong to $H$ and $G$ and thus cancel out of the boundary of $F$. All other contacts obey the original block rule. Even on a longer block containing $VE$ the change is local, since both endpoints are common breakpoints. The boundaries, apart from the exterior sides, are therefore as follows.

* $F$ has its original positive $X,Y$ paths up to $V$. Its top interval is the last horizontal run of $X$ ending at $V$. Write $R$ for the number of its steps.
* $H$ has the original positive $X,O$ paths to $E$, so the terminal $X$ run has $R+1$ steps. Write $W,Z$ for the numbers of $w,-z$ on $O$.
* In the reflected coordinates of $G$ the two walls begin at $V$. Reading back from the top, the left wall is the positive $Y$ path backwards from $V$, and the right wall is $VE$ followed by $O$ backwards from $E$. The segment $VE$ descends by $f$ in these coordinates. It is the exposed slant of an actual negative $B_{-1}$ of reflected $G$. No extra axial side is introduced there.

In particular all three pairs of walls are height monotone. The only modified endpoints in the ascent argument of the central proof are $V,E$, and both are on the indicated side paths whenever used for that side. At $E$ the $F$ branch has no incident sector. Indeed the three $\gamma$ corners lie in $H,G$ and the remaining $\beta$ has axes of $G$. The height and horizontal line arguments apply also to $VE$ itself, since its endpoints are identity labels and its two complete banks there consist of one side each.

The lengths in steps of the final $X$ run to $V$ and the final $-z$ run of $O$ to $E$ are each at least $f$, by the [supporting interval argument](../terminal.md) in $F,H$ respectively. Neither interval has a cross match on its interior. In $G$, if the last step into $V$ was $-w$, its run has at least $f$ steps for the same reason. Let $N$ count all $1$ steps on $X$ including $VE$, and $n$ count $-1$ on $Y$ with the final reversed step counted as $-1$ in this count. Let $d$ count $z^2$ on $Y$, $B$ count $-w$, and $d_X$ count $-w^2$ on $X$. Put $h=L/f$. As in the central proof, transmission on the two single-index heads and path displacements give
$$
\begin{aligned}
N+W&=Lk,&eW&=fN+h d_X,\\
n+Z&=Lg,&eZ&=fn+h d.
\end{aligned}
$$
All head signed counts are unchanged by canceled pairs. The spans are
$$
 D_F=f(tf-W-Z)>0,\qquad D_H=eW,\qquad D_G=eZ+f.
$$
Since $N\ge f+1$ and $N\le ek$, we have $k\ge2$, $W\ge2f$.

## The terminal side is tall

Suppose $W\le ef+1$. Then $D_H<f(e^2+1)$, so [sharp height](../round3/sharp_height.md), [the exclusion lemma](../round3/no_minus2.md) and [the lifted width proof](../round3/deform.md) apply in $H$. Its terminal $X$ run has at least $f$ steps and the unpaired contributions at $VE$ are exactly the usual ones on this branch. Thus $Z\ge ef$ and horizontal line divisibility holds in $H$. We obtain $D_F<e^2 f$, so [the short base lemma](../round3/short_base.md) and synchronization give a pure base, with total heights $efp,ef\ell$ in the two band types $(z,z^2),(-w^2,-w)$. Then
$$
 d=fp,\quad d_X=f\ell,\quad B=e\ell,\quad \#_X z=ep,
 \qquad W=fk+\ell,\quad N=ek-\ell .
$$
The base top width is $LR/f$, hence $R=fm$ with $m\ge1$ by integrality after removing the half cells.

Suppose $m<e$. In a $(-w^2,-w)$ top band the last $-w$ run has at least $f$ steps by the supporting interval in $G$. In a $(z,z^2)$ top band the last $z$ run lies at $H$ depth $f(R+1)$ below $E$. If $m<e-1$ this depth is not divisible by $e$, so the run has at least $f$ steps by horizontal divisibility in $H$. If $m=e-1$ then $N\ge R+1=e^2$. Since $W\le ef+1$ we must have $k=e$, $\ell=0$ and $N=e^2$. Thus **every** $1$ on $X$ is in the terminal run, so the preceding $z$ run has $ep\ge e$ steps. In all cases the wall with slant height $f$ has no horizontal shift at depths $fi$, $1\le i\le m$. The other wall shifts only at multiples of $e$. The [top band descent](../round3/short_base.md) now gives the same contradiction as before. Hence $R\ge ef$ and $N\ge ef+1$, incompatible with $eW\ge fN$. This proves $W\ge ef+2$.

## Small opposite side

If $Z\le L-1$, $D_G\le 2e^2+f$. This is strictly less than $fL/2+2e^2f/L$, the minimum span for a nonterminal opposite branch in [the opposite-side proof](../round3/opposite.md). Indeed the difference multiplied by $2L$ is $4e^2-e-1>0$. The span also satisfies the short height bound there. Thus $G$ uses only its one reflected index. With $n\ge-1$ and $Z\ge f$, the counts give $1\le g\le Z/f<2$, so
$$
 Z=f+q,\quad n=e-q,\quad d=fq,\quad 0\le q\le e-1,
 \qquad B=tf-W-fZ+ef<fn.
$$

Here is the rectangle argument with the extra slant at the beginning. Measure depth from $E$ in reflected $G$ coordinates. Backwards on $Y$, first take the reversed slant $EV$ to depth $-f$. The further steps have changes $(e,f),(-h,0),(0,h)$ in horizontal position and depth for $-1,-w,z^2$. Vertical runs have lengths divisible by $f$. Indeed no two such runs are on the same line, since a return would require $ei=hm$ for $0\le i\le n+1\le f$ ordinary slants and $m$ shifts, forcing $i=m=0$. Axial line balance now gives divisibility. The signed shift count on each horizontal line is also divisible by $f$. The [parity proof](../round3/parity.md) applies since the one change to the $Y$ path is an inverse even letter. The odd $-w$ letters on $Y$ at any nonzero residue of $f$ times depth modulo $e$ therefore occur in multiples of $e$, and in multiples of $f$ by horizontal divisibility since $O$ has no shift there. As $B<ef$, there is no such shift. In particular no shift can occur at depth $-f$, so $Y$ backwards from $V$ starts with a vertical run of length at least $f$.

Remove the boundary half cells as in [the opposite-path calculation](../round3/other_turn.md). The reversed slant gives an extra width $e$ at depth zero (its deep endpoint). All subsequent ordinary left slants consume width $e$ at their shallow endpoints. The only other events are the usual right slants, horizontal shifts and bottom. Every left event after the reversal has depth
$$
 La+fi=ea+f(a+i),\qquad 1\le a\le q,\quad i\ge-1,
$$
where $fa$ vertical steps and $i$ signed slants precede it. Thus all events and rectangle starts are at nonnegative semigroup depths. All $n+1$ ordinary left slants start in
$$
 \mathcal B=\{ea+fj:0\le a\le q,\ 0\le j<e\}.
$$
Indeed $i\le n$, and equality $a+i=e$ would put the start at the bottom. Each predecessor of a member in the semigroup belongs to the same set by uniqueness. The only right events in the set are $q$ completed slants, since the initial $-z$ run has at least $f$ steps. Let the left shifts there total $fM$ steps by horizontal divisibility. Then $M<n$. As in the opposite-side proof, the supplies before any first exchange of rectangle widths are at most $q+M<e$ units of width $f$ and $M+1\le n<f$ units of width $e$, including the reversed slant's unit at zero. No exchange is possible and $n+1$ units of width $e$ cannot be consumed. This proves $Z\ge L$.

## Large opposite side and the first band

Now $D_F/f\le Lf-(ef+2)-L=e^2-2$, so the base is pure. Its band heights and counts give
$$
 1\le p+\ell\le e-1,\quad
 W=fk+\ell,\quad N=ek-\ell,\quad
 Z=fg+p,\quad n=eg-p,\quad k+g+p+\ell=t.
$$
In particular $Z\le Lf-(ef+2)-e=ef-1$, $1\le g\le e-1$, $n\ge1$. Since $W\ge ef+2$ we have $k\ge e$, and if $k=e$ then $\ell\ge2$. Hence $g+p\le e$. The reflected $G$ branch has span $eZ+f\le e^2 f+1$, so by the sharp height and side exclusion lemmas it contains no reflected $-2$.

Use ordinary depths measured from $V$ with $E$ at depth $f$. By horizontal divisibility in [the lifted width proof](../round3/deform.md) and parity as above, every $-w$ on $Y$ must occur at depth congruent to $f$ after multiplying the difference from $f$ by $f$ and reducing modulo $e$. In symbols $f(d_{\rm ord}-f)\equiv0\pmod e$. Here $B=e\ell<ef$. Thus reading $Y$ backwards from $V$ it begins with at least one vertical $z^2$ step.

Suppose a $-w$ occurs before any ordinary $-1$. Then the preceding vertical steps number $fm$ by band synchronization. The depth at the turn is $Lm$, so $m\equiv1\pmod e$, hence $m=1$. The first $-w$ run is isolated on its horizontal level, since $O$ has no horizontal shift at depth $L=f+e$. Thus its length is divisible by $f$. This is impossible by the [interlocking argument](../round3/yturn.md) on the first $-w$ band. In detail the band contains $e\ell'$ steps of that type, $1\le\ell'<e$. There must be a second run. After an initial run of length $q'$ the intervening ordinary $-1$ steps lie at base depth $ef+fq'$ not divisible by $e$, hence isolated from $X$ shifts. Their number must be divisible by $f$ by axial lengths in the pure base. The parity condition on both horizontal runs also requires their number divisible by $e$, exceeding $n+1\le e(e-1)+1$.

It remains to exclude an initial $s$ vertical steps followed by an ordinary $-1$. This requires a shifted version of the lifted calculation.

## Shifted lifted calculation

Take the reflected $G$ system and all counts from [the long-side proof](../round3/long_general.md). In this section $d$ denotes lifted depth from $V$, so
$$
 d=y(V)-y-\lambda\sum_D\phi_D,\qquad \lambda=ef^2/L,
 \qquad \mathcal S=\langle e,f,h\rangle,\qquad K=f^2-h=e^2+eh .
$$
Here $D$ in the sum ranges over strict descendants with indices among $-3,0$. Every vertex has $d\in\mathcal S$ by [lifted ascent](../round3/lift.md). Indeed the root paths and exterior now have depths generated by $e,f,h$, including the shared step of depth $f$ from $V$ down to $E$. Each projection satisfies
$$
 |\phi_D|\le \frac{L(eZ+f)}{2e^2 f}
 =g+\frac{fg+Lp}{2ef}+\frac{L}{2e^2}<g+2
$$
by the two walks in [the height argument](../height.md). The last inequality uses $g+p\le e$. Thus $|\phi_D|\le g+1$. At every depth $d<ef$ all $\phi_D$ are nonnegative. Every upward whole step in this part has lifted gain $0,e,f$ or $h$, and each such step either preserves the projections or decreases one by one. This follows directly from the lift table with index $-2$ removed. The ascent ends at projections zero.

For notational clarity write $V_b$ for the count denoted by $V$ in the long-side proof, and $J=P-Q$ there. Thus $U,V_b$ count positive and negative $B_{-1}$, $T,S$ count positive and negative $A_{-1}$ at shallowest depth. $A,R_0$ count positive and negative $A_0$ at the upper end of their exponent-zero axis, and $J$ is the signed count of $B_0$ at the upper end of their exponent-three axis. All functions vanish off $\mathcal S$. Put $I(d)=1$ at the upper depth of an $O$ slant, zero elsewhere. The equations needed away from horizontal shifts and bottom are
$$
\begin{aligned}
 eU(d)+fT(d)&=eV_b(d-f)+fS(d-e), &(1)\\
 U(d)-V_b(d)+\sum_{i=0}^{f-1}(A-R_0)(d-fi)&=-\mathbf1_{d=0}, &(2)\\
 T(d)-S(d)+J(d)&=-I(d), &(3)\\
 J(d)+A(d)-R_0(d-h)&=J(d-e). &(4)
\end{aligned}
$$
Equation (2) is used only away from ordinary left slant starts. Its extra term at zero is the reversed slant $VE$, which gives $V_b(0)\ge1$. Equation (4) is used only when $d-K\notin\mathcal S$, or at $K$ when $A(0)=0$ and $R_0(-h)=0$ so that no length-$K$ traverse ends there. These are precisely the exponent equations of the long-side proof, retaining the actual negative exposed $B_{-1}$ at depth zero rather than an axial boundary term.

Write
$$
 s=fM+r,\qquad 0\le r<f,\quad M\le p\le e-1,
 \qquad D_*=sh=Me+Mf+rh .
$$
The first ordinary left slant requires $U(D_*)\ge1$. For each predecessor $d$ of $D_*$, meaning $d,D_*-d\in\mathcal S$, we can write uniquely
$$
 d=ae+bf+ch,\qquad 0\le a,b\le M,\quad0\le c<f .
$$
Here $a,b,c$ are coefficient variables. Indeed grouping $f$ copies of $h$ into $e+f$ gives the unique pair $(M,M)$ at the target, since $M<e$. No $K$ term is possible. There is no horizontal shift or bottom in this set. On the left all shifts follow the first ordinary slant. On the right these events have depth $f+je$ with $j\ge f$, which cannot be a predecessor. The right slant sources in the set are exactly $d=f+je$ for $0\le j\le M$ when $M\ge1$. If $M=0$, equation (1) at $D_*=rh$ already gives $U(D_*)=0$, since neither $e$ nor $f$ can be subtracted. Take $M\ge1$.

### A strip free of sources

At all the depths
$$
 d=ae+ch,\qquad 0\le a\le e,\quad 0\le c<f
$$
the seven counts $U,V_b,T,S,A,R_0,J$ vanish except $V_b(0)=1$. Indeed the normalized representation of each such depth is unique because $a<f$. It has no $f$ term. This excludes every right-wall event, every ordinary left slant, every horizontal shift and bottom, since any left event after the initial vertical run has a representation with at least one $f$ after grouping. All predecessors stay in the set. In increasing order (1) gives $U=T=0$, (4) and (3) give $S=-A$ and hence $S=A=J=0$, and (2) now gives the assertion using $V_b(0)\ge1$. At $d=K$ the earlier zero statement at the origin justifies (4).

It follows that
$$
 A(f+je)=0\qquad(0\le j\le M).
$$
Otherwise consider the exponent-three block containing this positive $A_0$ traverse. Its initial depth must be $f+j'e$ for $0\le j'\le j$ because only steps of size $e$ can precede this traverse. The other bank must contain an $a$ edge by [extreme-axis balance](../round3/transport.md). Its initial $v$ edges of length $c$ each raise the projected phase by one. The initial depth is at most $f+e(e-1)<ef$, so the initial phase is nonnegative, giving $v\le g+1$. The first negative $A_0$ on this bank has upper depth
$$
 f+(j'+v)e-h=(j'+v-1)e+(f-1)h.
$$
This is outside the semigroup if $j'+v=0$, and otherwise in the strip just proved empty, since $j'+v\le M+g+1\le f$.

### Propagating the single extra count

On the predecessor set, apart from the source at zero, the unperturbed solution has only
$$
 T(f+je)=j,\qquad S(f+je)=j+1,
$$
with all other counts zero. Here and below these formulas are used only before $D_*$. To see this directly, whenever no earlier perturbation reaches the equations at a depth, at $f+je$ equation (1) reads $eU+fT=fj$. As $j<e$, $U=0,T=j$. Equation (2) and the absence of $A$ there imply $V_b=R_0=0$, and then (4),(3) give $J=0,S=j+1$. At other depths the right side of (1) vanishes, and (4),(3) give $S=-A$, finishing by (2).

The effect of $V_b(0)=1$ first reaches $d=f$. Follow the progression $d_i=if$, $1\le i\le M$. At each slot reached with the preceding $V_b=1$ the input to (1) is $e$, hence $U=1,T=0$. At $i=1$ the source $I=1$ and $A=0$ give $J=0,S=1$ as before. At $i>1$ the usual zero argument gives $A=S=J=0$. Then (2) gives $V_b+R_0=1$. Until $R_0=1$ occurs all other counts remain unperturbed off this progression, as only the term $V_b(d-f)$ carries any change forward. This is induction in increasing predecessor depth.

A first $R_0(d_i)=1$ with $i<M$ is impossible. At $d_i+f$ no affected intermediate argument can enter, since $f$ admits just its single-term expression in $\mathcal S$. With $V_b(d_i)=0$, (1),(4),(3) give $U=T=A=S=J=0$, after which (2) demands $V_b+R_0=-1$. If the last slot has no split either, (1) gives $U(D_*)=0$. Indeed $D_*$ is not on the progression, and the unperturbed input there is zero or $fj$ with $j<e$.

Finally suppose $R_0(Mf)=1$. The subsequent affected predecessors are confined to
$$
 d=Mf+ze+wh,\qquad 0\le z\le M,\quad 0\le w\le r
$$
since $D_*-Mf=Me+rh$ has no representation with an $f$ term. In particular no further affected $f$ predecessor is available. The row $w=0$, $z>0$ stays unperturbed, since the changed $R_0$ can enter only by increments $h$ or positive multiples of $f$. If $r=0$ this already excludes $U(D_*)$.

For $1\le w\le r$ induct by increasing $z$, handling $w$ in increasing order for each $z$. No right source lies here. Use subscripts $z,w$ and zero for negative $z$. Until $D_*$, (1) gives $U_{z,w}=0$ and $T_{z,w}=S_{z-1,w}$ provided $S_{z-1,w}<e$. This holds initially. To continue, (2) gives $V_{b;z,w}+R_{0;z,w}=A_{z,w}$. Summing (4) across $w$ gives
$$
 \sum_{w=1}^r J_{z,w}\le\sum_{w=1}^r J_{z-1,w}+R_{0;z,0}.
$$
Only $R_{0;0,0}=1$ is nonzero on this lower boundary, so each sum of $J$ is at most one. By (3) the corresponding sum of $S$ is at most the preceding sum plus one, hence at most $z+1$. For every $z<M$ this is less than $e$, justifying the induction and the use of (1) at $D_*$. Again $U(D_*)=0$. This last argument is the extra-slant descent of [the reversed opposite path](../round3/yturn.md), with the ordinary sources shifted by $f$.

All possibilities have led to a contradiction. This excludes a horizontal double terminal segment with two incoming paths.
