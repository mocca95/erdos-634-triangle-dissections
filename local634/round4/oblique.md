# The two oblique shared terminal edges

Keep the notation and hypotheses of [the horizontal case](horizontal.md), still in the two-in, two-out alternative of [the fan classification](../round3/single.md). Here we exclude every remaining direction of the shared edge. The two-in, two-out case is therefore impossible under these hypotheses for all $e\ge3$, $f=e+1$, $1\le t\le L=b=e+f$.

By reflecting as needed, the reversed side has hand $A$. Two cases remain. Table entries are unpaired sectors in cyclic order, the signs being $\sigma$ from the oriented lists. They follow from the same exact fan enumeration as in the horizontal case. The shorthand $D$ inside this table denotes either $B_{-3}^+$ or $B_0^-$.
$$
\begin{array}{c|l|l}
VE & V & E\\
-z & \alpha(A_{-3}^+),\alpha(B_{-2}^-),\gamma(B_{-2}^-),\gamma(B_{-1}^+)
   & \gamma(A_{-3}^+),\gamma(D),\gamma(B_{-2}^-)\\
-w & \alpha(A_{-1}^+),\alpha(B_0^-),\gamma(D),\gamma(B_{-2}^-)
   & \gamma(A_{-1}^+),\gamma(B_{-1}^+),\gamma(B_0^-)
\end{array}
$$

Use the grouped heads $F,H,G$ and their branches. As before the two copies of $VE$ are a common whole edge between exactly two branches. The third branch has no boundary contribution on $VE$. In both cases this third branch has no tile sector at $E$, since the three $\gamma$ sectors and the remaining $\beta$ there involve just the two branches meeting across $VE$. Indeed the $\beta$ rays in the first case have exponents $-3,0$ or $-2,1$, and in the second case have exponents $-1,2$. All other contacts follow the original block rule, and the ascent conditions at any exceptional identity endpoint are checked on the actual branch walls below. We use $D_F,D_H,D_G$ for spans in their usual systems. Let $N,n$ count $1,-1$ on $X,Y$, $W,Z$ count $w,-z$ on $O$, and $d_X,d,B$ count $-w^2,z^2,-w$ on $X,Y,Y$ respectively. All counts are **signed**, including the reversed step. Put $h=L/f$.

In both cases transmission on $H,G$ and displacement to $E$ give
$$
 N+W=Lk,\qquad eW=fN+h d_X,\qquad
 n+Z=Lg,\qquad eZ=fn+h d .
$$
The base height at $E$ is $f(tf-W-Z)>0$. The $X$ path has a final horizontal run of $R$ steps at the top of the base branch, ending at $V$ in the first case and $E$ in the second. In the $H$ system the top horizontal interval is an $O$ run of $-z$ ending at $V$ in both cases. Both lengths are at least $f$ by the [supporting interval proof](../terminal.md), since no shared step is on their interiors and both banks partition each supporting interval in whole edges. The wall descriptions justifying the support claims are given below. Thus $Z\ge f$, $N\ge f$, $k\ge2$, $W\ge2f$.

## 1. The shared direction $-z$

The paths $X,O$ arrive at $V$ along $1,-z$ and follow the common edge to $E$. The last step of $Y$ into $E$ is $z^2$ or $-w$. The branch of $H$ has its original positive $X,O$ walls up to $V$. The branch of $G$ has the original positive $Y,O$ walls to $E$, including that last $-z$ slant. In the base $F$ the $X$ wall ends at $V$. The other wall consists of $Y$ to $E$ and then the extra $z$ segment $EV$ to $V$. Thus each pair of walls is height monotone. The upper portion of this last wall is supplied by the actual reversed $A_{-3}$ tile. We obtain
$$
 D_H=eW,\qquad D_G=eZ,\qquad D_F=f(tf-W-Z+1).
$$

Whenever $F$ is pure in indices $-3,0$, the [synchronization argument](../four.md) gives one initial strip of height $f$ from $V$ to $E$ with both slants of type $z$, followed below $E$ by the usual synchronized bands. Indeed in this first strip the extra right slant has index $-3$, so the left slant must have index $-3$ as well, hence spans exactly the same height $f$. An interior horizontal shift on this left slant is impossible. From the height of $E$ downwards the usual two types have totals $efp,ef\ell$ respectively, with $p+\ell\ge1$. Consequently
$$
 d=fp,\quad d_X=f\ell,\quad B=e\ell,\quad \#_X(z)_{\rm signed}=ep,\quad
 W=fk+\ell,\quad N=ek-\ell,\quad Z=fg+p,\quad n=eg-p,
 \qquad k+g+p+\ell=t.
$$
The $X$ wall up to $V$ has one extra positive $z$.

### Short $H$

If $W\le ef+1$, [sharp height](../round3/sharp_height.md), [the side exclusion](../round3/no_minus2.md) and [the lifted width theorem](../round3/deform.md) apply unchanged to $H$ with top point $V$. This gives $Z-1\ge ef$ and horizontal divisibility there. Thus $D_F/f\le Lf-2f-ef<e^2$ and the base is pure by [the short base lemma](../round3/short_base.md).

We give the change to its top descent. In the basis $(f,-fz^3)$ the two initial slants rise with displacement $(-e,f)$. On removing their boundary half cells the limiting width at the top is $LR/f-e$. Indeed the left vertical cutoff is at the lower endpoint's horizontal coordinate and the right cutoff at the upper endpoint's. This forces $R=fm$ by integrality. Suppose $m<e$. The terminal $z$ run of the $X$ wall before this horizontal run is at depth $fR=f^2m$ in $H$. This is neither the bottom nor an $O$ shift depth, by reduction modulo $e$. Hence the run is divisible by $f$ in steps. It includes the first slant above $E$, so the ordinary top band below $E$ must have type $(z,z^2)$. There is no $X$ shift down to base depth $ef$ from $V$.

In the top strip and this ordinary band the tiling after removing boundary half cells is by rectangles of width and height $e,f$ or $f,e$. The signed jumps of its width through depth $ef$ are as follows.

* At positive depths $fi$ the left slants give $-e$.
* At $f$ the right wall changes from the extra slant to an ordinary $z^2$ slant, with no horizontal step there. The cutoff moves right by $e$, canceling the first drop. Further right jumps are only at $f+je$, $j\ge1$, including any shifts.

All these depths are in the semigroup generated by $e,f$, so starts up to that level are also in it. At zero the counts of rectangles of widths $e,f$ are $m-1,m$ uniquely, as the total width is $Lm-e$. At each $fi$ for $1\le i<e$ only rectangles of width $e$ can end, since $fi$ has no representation with an $e$ term. Therefore width-$e$ starts number at most $m-1$ at $f$, and drop by at least one at each subsequent $fi$. This is impossible at $i=m+1$ unless $m=e-1$. In that case at $ef$ no width-$e$ rectangle can end. At positive depths $je<ef$ there are no jumps and only width-$f$ rectangles can end, so at most the initial $m=e-1$ such rectangles can end at $ef$. A width drop $e$ using only $m$ or fewer width-$f$ ends is impossible. Indeed if $l\le m$ end, then $fl-e=e u+f v$ with nonnegative integers $u,v$ requires $f\mid u+1$, hence $l\ge e$.

Thus $R\ge ef$, giving $W\ge f^2$, contradicting $W\le ef+1$. We conclude $W\ge ef+2$.

### Large $H$

The [small opposite branch proof](../round3/opposite.md) applied to $G$ rules out $Z\le L$. All wall data in that proof are unchanged, including the first $f$ slants of $O$ read backwards. Its base height identity concerns the height at $E$, and is unchanged. The shared slant is a regular exposed $G$ slant in this calculation. Thus $Z\ge L+1$ and
$$
 D_F/f\le Lf-(ef+2)-(L+1)+1=e^2-2.
$$
The base is pure, with $1\le p+\ell\le e-1$, giving $Z\le ef-1$. Hence $G$ has no reflected $-2$.

Now the [long-side proof](../round3/long_general.md) applies using the synchronized bands **below $E$**. Its lifted calculation uses only $G$, which has the original walls. The interlocking step uses $X$ only to check isolation of $Y$ shifts in a $(-w^2,-w)$ band. In each such band the $X$ shifts again lie at multiples of $e$ measured down from its top. This holds also if that band starts at the height of $E$, where the extra strip ends. The counts above give exactly the same contradiction.

## 2. The shared direction $-w$

The $Y,O$ paths arrive at $V$ along $z^2$ or $-w$, and $-z$, respectively, then follow $VE$. The $X$ path arrives at $E$ along $1$. Thus the base is bounded by the usual positive $X,Y$ paths up to $E$, while $G$ has the usual positive $Y,O$ paths only up to $V$. Its $Y$ wall omits the final $-w$. In $H$ the right wall follows $O$ to $V$. Its other wall follows $X$ to $E$ and then $EV$ to $V$, rising a further $e$. In particular all these walls are height monotone and
$$
 D_F=f(tf-W-Z),\qquad D_G=eZ,\qquad D_H=e(W+1).
$$

### Short $H$

Suppose $W\le ef$. Sharp height and the side exclusion give a lifted $H$ without index $-2$. In its system measure lifted depth from $V$, as in [the width proof](../round3/deform.md). Its ascent lemma applies because all path depths belong to $\langle e,f,h\rangle$ including $E$ at depth $e$. Horizontal divisibility gives the top length in steps equal to $fm$, $m\ge1$. Let the next horizontal shift on the right, if it is at depth $e$, have $fm'$ steps by horizontal divisibility. Put $m'=0$ if absent. We claim $m+m'\ge e$.

Use the counts $U,V_b,T,S,A,J$ of [the shifted calculation](horizontal.md), now in $H$. At zero the horizontal equation becomes
$$
 eU(0)+fT(0)=Lm .
$$
The supplied horizontal length is the top interval, and no starts are available from negative depth. On exponent one the extra slant of the negative traversal $A_{-1}$ has $\sigma=+1$. Thus
$$
 T(0)-S(0)+J(0)=1-I(0),\qquad I(0)\le1,
$$
where $I(0)$ counts the first ordinary right slant. Also $J(0)=-A(0)\le0$ by extreme block starts, as in equation (4) of the shifted calculation. If $m<e$, the first equation forces $U(0)=T(0)=m$, and then $S(0)\le m$.

Suppose $m+m'<e$ and set $n_*=m+m'$. Use equations (1)–(4) of the shifted calculation with the following boundary terms.

* At $d_{i,j}=if+jh$, $0\le i\le n_*$, $0\le j\le e$, the only horizontal or slant events are the ones just described at zero.
* At $d_i'=e+if$, $0\le i\le n_*$, equation (2) has right side $+1$ from the positive $X$ slant, so $U(d_i')\ge1$. Equation (1) has an extra term $Lm'$ on the right at $i=0$. At $i>0$ there is no right slant start at this level.

Indeed these depths are less than $e+f^2$, reached by the first $f$ steps on $X$ read backwards from $E$. The only pure multiples of $e$ are zero and $e$, by coprimality. Each normalized semigroup representation $ae+bf+ch$ with $c<f$ is unique at these points since $a=0,1<f$ and $b=i<e$. In particular no $K$ term is possible. At $d_{i,j}$ there is no $e$ predecessor. Its $h$ predecessor exists exactly for $j>0$. At $d_i'$ the $e$ predecessor is $d_{i,0}$ and the $h$ predecessor, if any, is $d_{i-1,e}$ for $i>0$.

Write $R_0$ for the negative $A_0$ count as before. On the first array use subscripts $i,j$ and put $V_{i,j}=V_b(d_{i,j})$. We prove
$$
 \sum_{j=0}^e V_{i,j}
 \le m-\sum_{k=0}^i(i-k+1)R_{0;k,e}.                         \tag{5}
$$
Off zero the horizontal equation gives $U_{i,j}=V_{i-1,j}$ and $T_{i,j}=0$, with negative indices zero. Indeed $V_{i-1,j}\le m<f$ by induction, so the input $eV_{i-1,j}$ cannot produce a positive multiple of $f$ on the left compatible modulo $e$. At zero use $U_{0,0}=T_{0,0}=m$. For $j=0$ we have $A_{i,0}=0$ and $J_{i,0}=0$. At the origin this is the depth-zero extreme-start argument of [the lifted width proof](../round3/deform.md). At $i>0$ equations (3),(4) give $S_{i,0}=J_{i,0}=-A_{i,0}$. For $j>0$ the same equations give $A_{i,j}\le R_{0;i,j-1}$ by nonnegativity of $S$. Equation (2), iterated along $i$, gives
$$
 V_{i,j}=m\mathbf1_{j=0}+
 \sum_{k=0}^i(i-k+1)(A_{k,j}-R_{0;k,j}).
$$
Summing over $j$ telescopes the inequalities, proving (5) and completing the induction. In particular $S_{i,0}=0$ for $i>0$.

We also have $A(e)=0$. Otherwise a positive $A_0$ traverse would occur on an exponent-three block starting at zero or $e$. Its projected phase there is nonnegative by the ascent argument, since the only gains at these depths are zero or $e$. The opposite bank has an $a$ edge by extreme-axis balance. At most $e$ initial $c$ edges precede it, since each raises the phase by one. The negative $A_0$ would therefore have upper depth $le-h$ for $0\le l\le e+1$. This is outside the semigroup. Adding $h$ and grouping $f$ copies of $h$ would give an expression of $le$ using both $e$ and $f$, requiring at least $e$ copies of $f$ and one additional $e$.

At the shifted depths $d_i'$ use primes and $V_i'=V_b(d_i')$. Equation (1) at $e$ gives $U_0'=m'$ since
$$
 eU_0'+fT_0'=Lm'+fS_{0,0},\qquad S_{0,0}+m'<e .
$$
For $i>0$ equation (1) similarly gives $U_i'=V_{i-1}'$, $T_i'=0$ using $S_{i,0}=0$ and the inductive bound $V_{i-1}'<f$ below. Equations (3),(4) now give $A_i'\le R_{0;i-1,e}$ for $i>0$ by $J_{i,0}=0$. As $A_0'=0$, equation (2) yields
$$
 V_i'=m'-(i+1)+\sum_{k=0}^i(i-k+1)(A_k'-R_{0;k}')
 \le m'-(i+1)+\sum_{k=0}^{i-1}(i-k)R_{0;k,e}
 \le m'+m-(i+1),
$$
by (5). This is negative at $i=n_*$. We have proved $m+m'\ge e$ and thus $Z\ge ef$.

Now the base is pure as $W\ge2f$. Its top band has type $(-w^2,-w)$, since $Y$ ends with the shared $-w$ step. The arrival of $Y$ at $V$ cannot be $z^2$, since that would give a band containing just one $-w$ step instead of a positive multiple of $e$. Thus its final $-w$ run up to $V$ is a supporting interval of $G$ of length at least $f$ steps. The [ordinary top band descent](../round3/short_base.md) in the base applies unchanged and gives $R\ge ef$, whence $W\ge f^2$. This contradicts $W\le ef$.

### Large $H$

Thus $W\ge ef+1$. The [small opposite branch argument](../round3/opposite.md) applied to $G$ has $B-1$ horizontal $Y$ steps and $W+1$ steps $w$ on $O$, with all steps positive before the shared segment. When $Z\le L$ its counting proof gives $B-1\ge fn$ as before. But $B=tf-W-fZ+ef$ and $n=L-Z$, so this is impossible. Hence $Z\ge L+1$.

It follows that $D_F/f\le Lf-(ef+1)-(L+1)=e^2-2$, the base is pure, and
$$
 1\le p+\ell\le e-1,\quad W=fk+\ell,\quad N=ek-\ell,\quad
 Z=fg+p,\quad n=eg-p,\quad B=e\ell,\quad k+g+p+\ell=t.
$$
Here $\ell\ge1$ by the final $-w$ step. Thus $Z\le Lf-(ef+1)-e=ef$, so $g\le e$ and $n<ef$. Sharp height and the side exclusion apply in reflected $G$ with $D_G=eZ$. By the line divisibility of [the lifted width proof](../round3/deform.md) and [parity](../round3/parity.md), every $-w$ on $Y$ before the shared segment has depth of residue zero in $G$, since $B-1<ef$. Here residue means $f$ times depth modulo $e$, and the $Y,O$ paths end together at $V$ with pure odd label.

The last $-w$ run on $Y$, now **including** the shared step, has length $q\equiv1\pmod f$. Indeed the first $q-1$ steps are the only horizontal steps at the top of $G$, possibly absent. We cannot have $e\mid q$, since $q=e j$ with $1\le j<e$ gives $q\not\equiv1\pmod f$. Hence the top base band must contain a second $-w$ run when read backwards, because the total in that band is a multiple of $e$. This also rules out $q=1$ since $Y$ arrives at $V$ only along $z^2$ or $-w$. The intervening $-1$ steps have base depth $fq$, not divisible by $e$. They are isolated from $X$ shifts and hence their number is divisible by $f$ by axial lengths in the pure base. The residue rule on the two runs also forces their number divisible by $e$, contradicting $n<ef$. This completes both oblique cases.
