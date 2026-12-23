# The opposite side at small $N_z$

Use the central theta assumptions, $e=f-1\ge3$, $L=b=e+f$, $t\le L$, indices in $[-3,0]$, with identity signs as in [the terminal side](../terminal.md). The path $X$ ends horizontally. Put
$$
 W=N_w=\#(w\text{ on }O),\qquad Z=N_z=\#(-z\text{ on }O).
$$

**Proposition.** If $Z\le L$, the owner $G$ at $YO$ is terminal and $W\le tf-f^2\le ef$. This includes the case where $Y$ ends in a vertical step in the side coordinates and the case where it ends horizontally there.

## Terminality

Reflect to make $G$ the side of index $-1$. Use its coordinates $(fz,-fw^2)$ and write $y$ for height. Its branch has height span $eZ$ by the path boundary calculation, now with the $Z$ steps supplying the slants of rise $e$. For $Z\le L$ this is less than $e^2 f$.

Suppose $G$ has descendants. The argument for a [compulsory mixed owner](../deep.md) uses no terminal-horizontal-run assumption once existence of descendants is given. To spell this out, if all indices in the branch were $-1$, a terminal descendant would have neither axis exposed, since no other tile at the attachment could supply an axial direction. The final row of [the height table](../span.md) applies even with siblings here. Its proof only uses the absence of exposed axes and the terminal count $M=|D|/L$. This would require span $Lef$. Otherwise select a deepest owner $D$ with a different index. The [projected height bound](../height.md) and [the side-index exclusion](no_minus2.md) give the mixed case or a subset of $\{-3,0\}$, with no central transition. Use the normalization in [the mixed calculation](../deep.md) and its equations (1) at a nonzero extremal phase. There is a forest $U$ of index $-1$ with
$$
 |U|\ge L^2 k,\qquad k>0,\qquad 0\le \rho\le ek.
$$
Every exposed horizontal portion of $U$ is upper, facing a negative $A_{-3}$ term of $D$. Thus the total width has only nonpositive jumps going upward. The derivative estimate used for $\rho=0$ in that calculation now gives
$$
 \operatorname{width}_U(y)\le (e/f)L(\rho+k)\le eLk .
$$
Indeed the total downward vertical variation is $L(\rho+k)$ by its $f(\rho+k)$ opposite $A_0$ steps. The descending $A_{-1}$ slants have nonpositive derivative contribution relative to the $B_{-1}$ slope. Integrating upward from below the support gives the bound. Hence the span of $U$ is at least $efL^2 k/(2eLk)=fL/2$.

Every true vertex of $U$ has the same nonzero projection to the factor of $D$. The upward and downward paths of [the projected height argument](../height.md), from the highest and lowest vertices respectively, each require at least one axial edge of $D$, costing $e^2f/L$ in height. Therefore the full branch span is at least
$$
 fL/2+2e^2 f/L>eL\ge eZ .
$$
The strict inequality follows after multiplication by $2L$ from $fL^2+4e^2 f-2eL^2=4e^2+3e+1>0$. This proves terminality.

## The two walls

Continue in the reflected system and measure depth downward from $E$. Use original names for steps. On the left wall, read backward from $E$ towards $Y$, write $n,B,d$ for the numbers of original $-1,-w,z^2$ steps, respectively. Their displacements in (horizontal coordinate, depth) are
$$
 (e,f),\qquad (-L/f,0),\qquad (0,L/f).
$$
The right wall goes from $E$ towards $O$ with slants $(f,e)$ from the original $-z$ steps and horizontal outward shifts from $w$. It begins with at least $f$ successive slants. In fact the upper supporting line of the **original** side branch of $H$ is its final horizontal run of $O$. Its length in steps is at least $f$ by the same supporting-line argument as for the final run of $X$ in [the terminal side](../terminal.md). The upper line is precisely the limiting interval from below, with the opposite terminal path ending in a slant. Both banks partition the interval by whole edges. For a run shorter than $f$, the bank opposite the identity steps would have only $b$ edges by reduction modulo $f$, contradicting the common sign at identity. No purity assumption on $H$ is needed.

At $G$ only identity $b$ edges are unpaired. Its two signed totals give $n+Z=Lg$ with $g>0$ integral. Also $eZ=fn+(L/f)d$. Thus
$$
 Z=fg+q,\qquad n=eg-q,\qquad d=fq,\qquad q\ge0.
$$
Since $Z\le L<2f$, necessarily $g=1$ and $0\le q\le e$. Finally
$$
 B=tf-W-fZ+ef .
$$
For instance, the height of $E$ in the original base coordinates $(f,-fz^3)$ is both $f(tf-W-Z)$, by the steps on $O$, and $e d+f B$ by the steps on $Y$. If $q=e$, then $n=0$, and $B\ge0$ already gives $W\le tf-f^2$. Assume $0\le q<e$.

## An integer count of rectangle starts

All nonidentity slants in $G$ match in whole pairs. The resulting rectangles have width $e$ and height $f$, or width $f$ and height $e$. The only exposed slants are the prescribed wall steps. Every vertical run on the left wall has length divisible by $f$ in steps. Indeed no other vertical run is on that line: a return would require $e n'=(L/f)m'$ with $n'\le n\le e$ slants and $m'$ horizontal steps in between. Coprimality forces $L\mid n'$, whence $n'=m'=0$. That is the same run. The signed sum of the actual axial edges of $G$ on this line has physical length divisible by $f$. After cancellation its sole contribution is the run, proving the assertion. This argument allows the wall to turn horizontally before the first slant.

Let
$$
 \mathcal B=\{pe+jf:0\le p\le q,\quad 0\le j<e\}.
$$
Coordinates $(p,j)$ are unique within this set by coprimality. The depth of the left slant preceded by $i$ slants, $0\le i<n$, is
$$
 q_i L+if=q_i e+(q_i+i)f,
$$
where $fq_i$ vertical steps precede it. Thus **every left slant starts in $\mathcal B$**. Every horizontal shift of the left wall has depth of this same form with $0\le i\le n$, allowing $j=q_i+i=e$ at the end. Right slant endpoints and horizontal shifts have depths divisible by $e$. Within $\mathcal B$ these depths have $j=0$ and $p\le q<e$. Therefore no right horizontal shift occurs in this set by the initial $f$ slants. The bottom depth $eZ$ is outside it. Each left horizontal shift here has length $fm'$ steps for an integer $m'$ by summing signed axial lengths on its horizontal line, since it is the only shift there. Let $M$ be the sum of these integers.

Remove the half-cells on both slant walls. At depths in $\mathcal B$ every left shift of $fm'$ steps gives a width increase $Lm'$, every left slant start a decrease $e$, and every completed right slant an increase $f$. These rules also hold at zero starting from zero width. Indeed on a left slant the vertical cutoff of the removed triangle is at its lower endpoint, while a vertical wall has no half-cell. On the right slants the cutoff is at the upper endpoint. Thus the remaining width changes by exactly the stated amounts. There are $q$ completed right slants in $\mathcal B$.

All rectangle starts belong to the semigroup generated by $e,f$. The width events above, including the other wall events outside $\mathcal B$, are at such depths. Any start away from a width event requires a simultaneous end, so the claim follows by induction. Moreover every representation of a member of $\mathcal B$ as a nonnegative combination of $e,f$ has the displayed coefficients, since $p<f,\ j<e$. Thus every end in $\mathcal B$ comes from a start in $\mathcal B$.

Suppose $M<n=e-q$. At each event in this finite set, count ends and starts of rectangles of both widths. An increase $Lm'$ supplies $m'$ units of each width. A completed right slant supplies one unit of width $f$, and a left slant start consumes one of width $e$. Equality of total widths permits exchanging $e$ units of width $f$ against $f$ units of width $e$, in either direction and in integral multiples. But up through the first nonzero exchange there have been at most $q+M<e$ supplied units of width $f$ and at most $M<f$ of width $e$. Ends simply return previously started units, and no ends enter from outside the set. Thus neither kind of exchange is possible even at the first one. Formally, sum the two separate balances over the earlier events. Unreturned units are nonnegative in each width, and all current ends are among these. Both available counts, after the current supplies and before consumption, are below the corresponding exchange amounts.

Consequently $n$ units of width $e$ have to be consumed from at most $M<n$ supplied, a contradiction. This proves $B\ge fM\ge f(e-q)=fn$, including $q=0$. Substituting $B=tf-W-fZ+ef$ and $n=L-Z$ gives the asserted $W\le tf-f^2$.
