# A broken path from the apex

Use the central theta framework, $e\ge3$, $f=e+1$, $L=b=e+f$, $1\le t\le L$ integral. Consider the three-out case of [the single reversal classification](../round3/single.md) with $VE$ horizontal. Reflect so $E=V+1$ in units of $b$. Assume the **other** sink $P$ has the terminal step $1$ on $X$. This last choice is an extra hypothesis. The two sources of class $O$ give positive paths $O_0$ from $O$ to $E$ and $O_1$ from $V$ to $P$. Write $W,Z$ for the total numbers of $w,-z$ on these two pieces and $u$ for the number of $w$ on $O_1$.

**Proposition.** If $u>0$ then
$$
 W+Z\le f^2+e-1,\qquad W\le ef-2,\qquad u<\left\lfloor\frac{WL}{2f^2}\right\rfloor\le e-1.
$$
In particular for $e=9$ the only possibilities left by this test are $u=0$ or $1\le u\le7$, in the latter case with $W\le88$. The test does not address the other terminal orientation at $P$.

## Boundaries

Assume $u\ge1$. The upper sink $E$ has the same fan as in the [two-in horizontal case](horizontal.md), so $O_0$ ends in $-z$. At $P$, $Y$ ends in $z^2$ or $-w$ and $O_1$ ends in $-z$. These are ordinary positive sink sectors. The joined path from $O$ to $P$ follows $O_0$, the extra segment $EV$ in direction $-1$, then $O_1$. It is a boundary between the two side branches, since $VE$ pairs a positive $B_{-1}$ of $H$ and a reversed $A_{-2}$ of $G$. No base sector meets $E$. At $V$ the two departing edges on $VE$ and the remaining $O$ step are all in the two side heads. If any base sector is present there after removal of paired sides, the grouped boundary calculation is still the following: the intersections of the base boundary with the side branches take place only on the ordinary $X,Y$ paths, since the double segment belongs wholly to the two side branches. In particular $V,E$ are both stopping points for ascents in these branches. All other transfers are unchanged by [the grouped argument](../round3/central.md).

The final $-z$ run of each of $O_0,O_1$ has at least $f$ steps. Each is preceded by a $w$ since $E$ is interior and $u>0$. At the turn from $w$ to $-z$, the relevant $A_{-1}$ incoming $\gamma$ ends on $w^2$ and the outgoing $B_{-2}$ starts on $-z$. The intervening gap is $\beta$, so there is a whole opposite edge starting on this $-z$ ray. At either sink there is no straddle. Both banks over the entire run are therefore whole-edge partitions. A run of fewer than $f$ steps would force the opposing sides all of length $b$ aligned individually, impossible since the only cross match is horizontal. In particular $Z\ge2f$. The final $1$ run of $X$ has length $R\ge f$ by the ordinary base support argument.

Let $N,n$ count $1,-1$ on $X,Y$ respectively and $d_X,d,B$ count $-w^2,z^2,-w$ on $X,Y,Y$ respectively. Transmission and displacements give
$$
 N+1+W=Lk,\qquad n-1+Z=Lg,\qquad
 eW=f(N+1)+(L/f)d_X,\qquad eZ=f(n-1)+(L/f)d.
$$
Thus $W\ge2f$. The base has height $D_F=f(tf-W-Z)>0$. The reflected $G$ wall is height monotone, including the extra slant from $E$ to $V$ of rise $f$, and its span is $eZ+f$. In $H$ the extra step $EV$ has rise $-f$. The depths of $E,V$ measured from $P$ are respectively $eu-f,eu$. The span is at most $eW$: the two possible maxima are $P$ at height $eW-f$ and $E$ at height $e(W-u)$. The branch has no boundary beyond its walls and the exterior. No single-interval description for this branch is used below.

## Short terminal branch

Suppose $W\le ef+1$. By [sharp height](../round3/sharp_height.md) and [the side exclusion](../round3/no_minus2.md) there is a lift of $H$ with no index $-2$. On each horizontal line the signed count of $z,-z$ steps is divisible by $f$ as in [the lifted width proof](../round3/deform.md). At depth zero from $P$ the only horizontal run is the final one of $O_1$, since $O_0$ has depths $ej-f$ with $j\ge u$ integral. Write its length $fm$, $m\ge1$.

For an owner $D$ in the lift with indices among $-3,0$, every step changing its projection costs at least $\lambda=ef^2/L$ in ordinary height. Indeed $B_{-3}$ is absent by [transport](../round3/transport.md), removing the only cheaper step in [the height table](../round3/sharp_height.md). For the exponent-three $a$ edge use $(2-e^2/f^2)e/f>1$, equivalent to $e^2-e-1>0$. Thus the ascending and descending walks to zero give
$$
 |\phi_D|\le eW/(2\lambda)=WL/(2f^2)<e .
$$

For the moment suppose $u\ge\lfloor WL/(2f^2)\rfloor$. Write $h=L/f$, $\mathcal S=\langle e,f,h\rangle$ and use lifted depth from $P$. Each true depth is in
$$
 \mathcal S\cup (eu-f+\mathcal S).
$$
Indeed $X$ and $O_1$ supply depths in the first set, $O_0$ in the second, and [the ascent proof](../round3/lift.md) adds only nonnegative terms of $\mathcal S$. This holds even for $u=1$ when $E$ has depth $-1$. At $fi$ for $0\le i\le e-2$ the second set cannot contribute: otherwise $f(i+1)$ would be a sum including a positive $e$ term, impossible by reduction modulo $e$ after grouping each $f$ copies of $h$. This also excludes all predecessors of those depths from the second set.

We check the one additional exclusion in the depth-zero argument of the lifted width proof. No positive $A_0$ traverse can start at zero. The initial phase of its exponent-three block is nonnegative since all possible ascent gains at zero vanish, and every such move preserves or decreases the projected phase. The other bank must have an $a$ edge by extreme-axis balance. Its first such edge would require a negative $A_0$ with upper depth $ve-h$, where $v$ is the number of preceding $c$ edges. Each raises the phase by one, so
$$
 v\le\lfloor WL/(2f^2)\rfloor\le u,\qquad v\le e-1 .
$$
But $ve-h$ is outside $\mathcal S$ by the same grouping argument, and outside $eu-f+\mathcal S$ since $(v-u)e+f-h$ is either negative or $f-h\notin\mathcal S$.

Consequently equations (1)–(4) and the descent of [the lifted width proof](../round3/deform.md) hold unchanged through $i=e-2$. Indeed the entire formal predecessor set has only depths $fj$ with $0\le j\le i$ available. The exceptional exposed $B_{-1}$ side at $VE$ has upper depth $eu-f$ in the excluded set. All $X$ slants required by the argument are supplied by the last $R$ steps. Horizontal shifts and ordinary $O_1$ slant starts below zero depth are multiples of $e$ on that right wall, and $X$ shifts cannot occur before depth $f^2$. Hence $m\ge e-1$. Combining with the final $O_0$ run gives $Z\ge ef$.

Now $D_F<e^2f$. We show more generally that $D_F<f(e^2+1)$ is impossible whenever $W\le ef+1$ and $u\ge1$, without needing the extra lower bound on $u$. Indeed, by sharp height, the [short base theorem](../round3/short_base.md) and synchronization give a pure base with band heights $efp,ef\ell$ and top run $R=fa$. The count formulas are
$$
 d=fp,\quad d_X=f\ell,\quad B=e\ell,\quad \#_X z=ep,
 \quad W=fk+\ell,\quad N=ek-\ell-1,
 \quad Z=fg+p,\quad n=eg-p+1,\quad k+g+p+\ell=t.
$$
If $a<e$, the [horizontal two-in descent](horizontal.md) applies with the following details. In a $(-w^2,-w)$ band the $G$ wall has its usual top supporting run of at least $f$ steps because $O_1$ ends in $-z$. In a $(z,z^2)$ band the last $X$ run of $z$ is at depth $f^2 a$ in $H$. For $a<e-1$ this meets neither an $O_1$ horizontal level nor an $O_0$ level, by reduction modulo $e$. The latter levels are $ej-f$, including the bottom. Thus this $z$ run has at least $f$ steps. For $a=e-1$ we have $N+1\ge e^2$, forcing $k=e,\ell=0$ and all $X$ horizontal steps terminal. So there are at least $e$ consecutive $z$ steps. The rectangle descent gives $a\ge e$, contradicting $eW\ge f(N+1)$ and $W\le ef+1$. Thus the proposed short-branch configuration cannot occur. This proves both $u<\lfloor WL/(2f^2)\rfloor$ and $W+Z\le Lf-e^2-1=f^2+e-1$. Since $Z\ge2f$, it also gives $W\le ef-2$.

## Large terminal branch

Suppose $W\ge ef+2$, with no further bound on $u\ge1$. Since $Z\ge2f$, we have $D_F<e^2 f$. The same count formulas hold with $1\le p+\ell\le e-1$. Thus $Z\le ef-1$, $g\le e-1$, $n\ge1$, and $g+p\le e$ since $k\ge e$ and $k=e$ requires $\ell\ge2$. The reflected $G$ branch has span $eZ+f\le e^2 f+1$, so again sharp height and the side exclusion supply a lift without reflected index $-2$. By the improved projection bound above in this reflected setting,
$$
 |\phi_D|\le(eZ+f)/(2\lambda)
 =\frac{L}{2f}g+\frac{Lp}{2f^2}+\frac{L}{2ef}<g+1.
$$
Here $p\le e-1$ and $(e-1)/f+1/e<1$.

Measure depth in $G$ from $P$. Read $Y$ backwards. If a positive run of $s$ steps $z^2$ is followed by $-1$, apply the predecessor proof of [the long-side argument](../round3/long_general.md) at $D_*=sh$. All depths have the same semigroup restriction. In the predecessor set the only pure multiples of $e$ are $ej$ with $0\le j\le\lfloor s/f\rfloor\le p<e$. The $O_1$ wall begins with at least $f$ ordinary slants. The new slant $VE$ has upper depth $eZ_1$ where $Z_1\ge f$ counts $-z$ on $O_1$. It cannot belong to that predecessor set, and neither can any subsequent $O_0$ event, since its depth minus $eZ_1$ is in the semigroup. All equations and the positive-$A_0$ exclusion therefore apply unchanged, ruling out this turn.

Consequently the first $-w$ band occurs before the first $-1$. It starts after $fm$ steps $z^2$ for some $0\le m\le p$ and contains $e\ell'$ horizontal steps in $G$, $1\le\ell'\le\ell<e$. In that band suppose the number $i$ of intervening $-1$ steps thus far is divisible by $f$. Every $-w$ run starting at this point is isolated at its level $Lm+fi$:

* An $O_1$ shift would require $m+i\equiv0\pmod e$. At zero there is no shift, and otherwise $i\ge f(e-m)$, impossible since $i\le eg-p+1<f(e-m)$.
* An $O_0$ shift would require $m+i\equiv1\pmod e$. If $m\ge2$ then $i\ge f(e+1-m)$, impossible. If $m=1$ only $i=0$ can occur, and if $m=0$ only $i=f$ can occur. The levels would be $L$ or $f^2$, both strictly smaller than $f+e(Z_1+f)$, the first possible $O_0$ shift.

Horizontal divisibility in $G$ now forces each such run length divisible by $f$. At any intervening $-1$ run the cumulative number $q$ of $-w$ steps is therefore a positive multiple of $f$ below $ef$. The base depth $efm+fq$ is not divisible by $e$, so this shift is isolated from $X$ and its length divisible by $f$ by axial lengths. Starting at $i=0$ this proves divisibility throughout the band, contradicting $f\nmid e\ell'$. This excludes large $W$ and completes the proof.
