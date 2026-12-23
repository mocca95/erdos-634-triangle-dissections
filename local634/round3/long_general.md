# A long terminal side when the base uses only the extreme indices

Take the central theta assumptions of [the terminal-side calculation](../terminal.md), including the identity signs. Let $e\ge3$, $f=e+1$, $b=L=e+f$, $1\le t\le L$ integral and all lower indices belong to $[-3,0]$. Choose the reflection so that the path from $X$ ends with $1$. Thus $O$ ends with $-z$, while $Y$ ends with $z^2$ or $-w$. A branch includes the owner and all its descendants.

**Proposition.** The following conditions cannot hold together.

* The terminal side $H$ has $N_w\ge ef$, where $N_w,N_z$ count $w,-z$ respectively on $O$.
* The opposite side $G$ has $N_z<ef$ and its branch contains no index $-1$.
* The base branch of $F$ has height less than $e^2 f$ in the basis $(f,-fz^3)$ and uses only $-3,0$.

The two index restrictions in the last two conditions also follow from the corresponding strict height bounds by [the side exclusion](no_minus2.md) after reflection and [the base exclusion](short_base.md). No restriction on lower indices of the $H$ branch beyond the global range is needed.

## Counts

Recall the step table in units of $b$:
$$
 X:\ z,-w^2,1,\qquad Y:\ z^2,-w,-1,\qquad O:\ w,-z.
$$
Write $N_x,N_y$ for the respective numbers of $1,-1$ on $X,Y$. The last $-z$ run of $O$ has at least $f$ steps. Indeed in $H$ coordinates it forms the whole limiting horizontal interval at the upper supporting line, while $X$ ends with a slant. The [plateau argument](../terminal.md) applies as for the final $1$ run of $X$. With fewer than $f$ steps the opposite partition, by whole edges in the branch, would consist of $b$ edges alone by reduction modulo $f$. Those would align individually, contradicting the common sign at the identity. This uses the branch as a whole and requires no terminality of $H$.

By [synchronization](../four.md) the two path types for the base occur in bands of either $(z,z^2)$ or $(-w^2,-w)$, of heights divisible by $ef$. Indeed in this pure base branch all nonhorizontal interior slant contributions cancel separately by index. The exposed nonhorizontal steps are precisely those on $X,Y$, since no outside step or exterior side is parallel to an extreme axis. In each band the height increments on the two paths are $f,e$ in one order. Write $efp,ef\ell$ for the total heights of these two types. Then
$$
 1\le p+\ell\le e-1,\qquad
 \#_X z=ep,\quad \#_Y z^2=fp,\quad
 \#_X(-w^2)=f\ell,\quad \#_Y(-w)=e\ell .
$$

As in [the short base calculation](short_base.md), the identity departures give $N_x+N_w=Lk$ and $N_y+N_z=Lg$ for integers $k,g$. This follows also from the one-index transmission formula at each of the two side heads, since the nonidentity differences are multiples of $L$. Matching boundary heights at $E$ in the two side systems gives
$$
 eN_w=fN_x+L\ell,\qquad eN_z=fN_y+Lp.
$$
The base height from $O$ is $f(tf-N_w-N_z)$. Consequently
$$
 N_w=fk+\ell,\quad N_x=ek-\ell,\qquad
 N_z=fg+p,\quad N_y=eg-p,\qquad k+g+p+\ell=t .
$$
Thus $k\ge e$, $g\ge1$, $N_y\ge1$, $g+p+\ell\le f$. In particular $g+p\le e$ if $\ell>0$.

## The lifted equations in the opposite side

Reflect $G$ into the orientation used in [DEFORM.md](deform.md), retaining the original path names. Its head now has index $-1$ and the reflected branch lacks $-2$. In the coordinates $(fz,-fw^2)$ measure depth from $E$. The left wall, read backwards from $E$ to $Y$, has ordinary depth increments $\eta=L/f$, $0$, $f$ for $z^2,-w,-1$ respectively. The right wall to $O$ has increments $e,0$ for $-z,w$ and starts with at least $f$ slants. Its horizontal shifts are at multiples of $e$ no smaller than $ef$. The bottom depth is $eN_z\ge ef$, also a multiple of $e$. By horizontal divisibility in DEFORM, at each ordinary depth the signed number of steps of the two horizontal types is a multiple of $f$. This part of DEFORM uses only the branch and its path transfers, and does not require the left wall to begin in any prescribed direction.

For true vertices use lifted depths
$$
 d=y(E)-y-\lambda\sum_D\phi_D,\qquad \lambda=ef^2/L,
$$
where $D$ ranges over the reflected owners containing $-3$ or $0$. Each coordinate $\phi_D$ has the integer lift of [the height argument](../height.md). By [the ascent lemma](lift.md), every such $d$ belongs to the semigroup
$$
 \mathcal S=\langle e,f,\eta\rangle_{\mathbb N_0}.
$$
Indeed the remaining allowed generator $K=f^2-\eta$ equals $e^2+e\eta$. Neither the ascent nor the lift uses the last-step choice on the two paths. At identity vertices the relevant paths are now $Y,O$ and their depths back from $E$ have exactly the increments just listed.

At every vertex of the branch
$$
 |\phi_D|\le g .
$$
For a nonzero projection, following strictly ascending and descending paths to projection zero costs at least $2(e^2f/L)|\phi_D|$ in ordinary height, by the height argument. Thus $|\phi_D|\le L(fg+p)/(2ef)=g+(fg+Lp)/(2ef)<g+1$ since $g+p\le f$ and $fg+Lp\le f^2+e(e-1)<2ef$. Also, at lifted depths $ej$ for $0\le j\le e-1$ each $\phi_D\ge0$. Every ascent to the root paths then uses only gains zero and $e$, since these are the only summands possible in a representation of $ej$. Each such ascent either preserves all projections or decreases one of them by one. In addition to the zero-gain cases of the ascent lemma, an ascending $c$ of exponent $3$ decreases its projection by one.

Use counts at any lifted depth $d$ as in DEFORM. Write $U,V$ for positive and negative $B_{-1}$, $T,S$ for positive and negative $A_{-1}$, counted at their shallowest depth. Write $A,R$ for positive and negative $A_0$, counted at the upper endpoint of their exponent-zero side. Write $P,Q$ for positive and negative $B_0$, counted at the shallower endpoint of their exponent-three side, also the upper endpoint of their exponent-one slant. Arguments outside $\mathcal S$ give zero counts.

At depths with no horizontal wall or bottom the horizontal equation is
$$
 eU(d)+fT(d)=eV(d-f)+fS(d-e).                               \tag{1}
$$
This is signed horizontal length in units of $f$. All $A_{-3}$ horizontal sides cancel by equal lifted depths and matched extreme legs, and $B_{-3}$ is absent by [transport](transport.md). If there is no left slant with upper depth $d$, the exponent-zero equation is
$$
 U(d)-V(d)+\sum_{a=0}^{f-1}\big(A(d-fa)-R(d-fa)\big)=0.          \tag{2}
$$
Indeed positive exponent-zero slants rise $f$ and an $A_0$ side rises $f^2$ in absolute lifted change. Subdivide into $f$ steps and telescope across whole blocks. The other axial lengths on these blocks have zero lifted change.

At exponent one the upper-end equation is
$$
 T(d)-S(d)+P(d)-Q(d)=-I(d),                                      \tag{3}
$$
where $I(d)$ indicates a right slant with upper depth $d$. These are all whole $b$ sides, with the negative exterior orientation supplied by $O$. At exponent three compare the starts and ends on the two banks of each block, with both banks read in the direction $+w^3$. Their depth increments are $e$ on $B_0$ and $K$ on $A_0$. An $A_0$ traverse starts at its counted depth in the positive sign, or $\eta$ deeper in the negative sign. Thus whenever $d-K\notin\mathcal S$,
$$
 P(d)-Q(d)+A(d)-R(d-\eta)=P(d-e)-Q(d-e).                        \tag{4}
$$
No individual matching of the two words is asserted.

## No physical horizontal step directly after the initial vertical run

Read $Y$ backwards. Suppose it begins with $s\ge1$ steps $z^2$ and then takes a $-1$. Put $s=fm+r$, $0\le r\le e$. We have $m\le p\le e-1$. The first left slant in the reflected side has upper depth
$$
 D_*=s\eta=em+fm+r\eta .
$$
Consider the finite set of predecessors
$$
 \mathcal P=\{d\in\mathcal S:D_*-d\in\mathcal S\}.
$$
In a representation of $D_*$ the number of copies of $\eta$ is $r$ modulo $f$. Replacing $f$ copies by $e+f$ leaves the unique nonnegative pair $(m,m)$, since $m\le e-1$. Hence for any predecessor $d$ the normalized representation $ea+fb+c\eta$, $0\le c<f$, has $a,b\le m$. In particular no $d-K$ lies in $\mathcal S$, since $K=e^2+e\eta$ already uses $e$ copies of $e$. The only pure multiples of $e$ among the predecessors are $ej$, $0\le j\le m$. Indeed an alternative representation of a larger such multiple with $b\le m$ would force $e\mid b$, hence $b=0$. Thus neither a horizontal wall nor the bottom occurs at a predecessor. The right slant indicator is one exactly at these $ej$. The only left slant under consideration occurs at $D_*$, which is not a multiple of $e$ since $1\le s\le f(e-1)$.

**No positive $A_0$ start at $ej$, $j\le m$.** Suppose it occurs. The block of exponent three starts at $ej'$ with $0\le j'\le j$, as all preceding increments must be $e$. By [extreme-axis balance](transport.md) the other bank contains an $a$ edge as well. If it starts with $v$ edges of length $c$, the initial phase is nonnegative, so $v\le g$ by the projection bound. The first negative $A_0$ on this bank has upper depth
$$
 e(j'+v)-\eta,\qquad j'+v\le m+g\le f.
$$
This is impossible. Adding $\eta$ to a representation would express $e(j'+v)$ using at least $f$ copies of $\eta$, hence at least one $e$ and one $f$ after grouping. Reduction modulo $e$ requires at least $e$ copies of $f$, exceeding the available total once an $e$ is also present.

Now induct over $\mathcal P$ in increasing order. Before $D_*$ the only nonzero values among $U,V,T,S,A,R,P-Q$ are
$$
 T(ej)=j,\qquad S(ej)=j+1 .
$$
Indeed at $ej$ equation (1) gives $eU+fT=fj$. Since $j<e$ this forces $U=0,T=j$. The preceding paragraph gives $A=0$, so (2) forces $V=R=0$, as $ej-fa$ is outside the semigroup for $a\ge1$. Equations (4) and (3) give $P-Q=0$ and $S=j+1$. At every other predecessor the right side of (1) is zero, so $U=T=0$. Equations (4) and (3) now give $S=-A$, hence $S=A=0$. Then (2) forces $V=R=0$. Every earlier argument of these equations either belongs to $\mathcal P$ or lies outside the semigroup. At $D_*$ itself equation (1) still gives $U=T=0$. But the first $-1$ step on $Y$ is a positive $B_{-1}$ in the reflected coordinates, so $U(D_*)\ge1$. This contradiction excludes the stated turn.

## Interlocking horizontal runs

There is at least one $-1$ step on $Y$ since $N_y\ge1$. If $Y$ starts backwards with a nonempty run of $z^2$, it must therefore turn to $-w$ instead. This changes the type of the synchronized base band, so the first run consists of $fm$ steps, $1\le m\le p$. If $Y$ starts backwards with $-w$, take $m=0$. In either case the next band has a total of $e\ell'$ steps $-w$ with $1\le\ell'\le\ell\le e-1$. In particular $g+p\le e$.

Within this band read $Y$ backwards and count cumulatively $q$ steps of type $-w$ and $n$ steps of type $-1$, starting both counts at zero. We claim every $-w$ run and every intervening $-1$ run has length divisible by $f$.

* Just before a $-w$ run, assume $f\mid n$. Its horizontal level in the reflected side is $Lm+fn$. This cannot be a multiple of $e$ unless $m=n=0$. Indeed a positive solution requires $n\ge f(e-m)$, whereas $n\le N_y=eg-p<f(e-m)$ by $g+m\le e$. At zero the opposite wall has no horizontal run. Thus the run is isolated on its line, and the horizontal divisibility in DEFORM proves the claim for it.
* Before an intervening $-1$ run, the count $q$ is a positive multiple of $f$ and less than $ef$. Its depth in the base is $efm+fq$, not divisible by $e$. All $X$ shifts within this band have depths divisible by $e$, since their slants rise by $e$. Therefore this run is isolated on its base horizontal line. All horizontal lengths on the base side are physical multiples of $f$, since only indices $-3,0$ occur in the branch. Cancellation on the line shows the run length in $b$ steps is divisible by $f$.

Induction proves the claim, but then $f\mid e\ell'$, impossible for $1\le\ell'\le e-1$. This proves the proposition.
