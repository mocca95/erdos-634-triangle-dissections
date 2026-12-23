# A reversal on the opposite path when the base is pure

Use [the single-edge classification](single.md), in the alternative with an axial edge opposite the unique reversed unpaired side at identity. Choose the reflection so $X$ ends with a positive $1$ step. Suppose the reversed unpaired side is $A_{-2}$ on $Y$, giving one $+1$ step on this path. Its two neighbors are among $z^2,-w$, so it is isolated. Let $f=e+1$, $e\ge3$, $L=b=e+f$, $1\le t\le L$ integral.

**Proposition.** Suppose $W=N_w\ge ef$, $Z=N_z<ef$, and the base branch uses only indices $-3,0$ with height below $e^2 f$. This configuration is impossible.

## Lift and positions of the horizontal runs

Use [the long-side proof](long_general.md), with $N_y$ the signed count of $-1$ on $Y$. The two paths from $X,O$ are unchanged in type, so the last $-z$ run of $O$ has at least $f$ steps. The Y reversal is horizontal in the base, so the synchronized bands, their heights $efp,ef\ell$ and the counts are unchanged:
$$
 N_z=fg+p,\quad N_y=eg-p,\quad N_w=fk+\ell,\quad k+g+p+\ell=t,
 \quad p+\ell\le e-1,\quad g+p+\ell\le f .
$$
Here $g\ge1$, $N_y\ge1$, $g\le e-1$, $\#_Y z^2=fp$ and $\#_Y(-w)=e\ell$. In particular $g\le e-1$ follows from $Z=fg+p<ef$.

Use reflected $G$ coordinates and read $Y$ backwards from $E$. The steps $z^2,-w,-1,+1$ give ordinary depth changes $\eta=L/f,0,f,-f$. The wall from $O$ stays as before. Thus the whole $G$ branch has ordinary height span at most $eZ+f\le e^2 f+1$. Indeed the branch has no boundary beyond its prescribed paths and bottom side, so its support cannot extend above their greatest height, and the target gives the lower supporting line. The one signed drop can raise the maximum by at most $f$. Therefore [sharp height](sharp_height.md) and [the side exclusion](no_minus2.md) still remove index $-2$ in these reflected coordinates, and the projected lifts have no wrap.

Horizontal divisibility from [DEFORM](deform.md) holds on every line even if horizontal runs repeat. That argument uses the signed sum of the horizontal lengths, the lift and cancellation on each block, with no monotonicity needed. By [the parity argument](parity.md), all $-w$ steps on $Y$ occur at depths satisfying
$$
 f d\equiv0\pmod e.
$$
Indeed the $+1$ exception reverses an even letter, while every odd letter on $Y$ retains its sign. The number of odd letters at any one nonzero residue of the signed number of preceding even letters is still divisible by $e$. This residue up to sign is the residue of $fd$, since the endpoint heights are $0,eZ$ in the side coordinates. The opposite path has no horizontal steps there. Summing the line divisibilities in this residue gives divisibility by $f$ as well, even with repeated runs. There are fewer than $ef$ such steps in total.

There is in fact no repeated horizontal level on $Y$. A repetition would require $s\eta+nf=0$ between distinct runs, with $0\le s\le fp<f^2$ vertical steps and $n$ signed ordinary slants. Coprimality gives $s=n=0$. Thus exactly one ordinary slant and the reversal separate the two runs, with an intervening $-w$ step since the reversal is isolated. Its depth differs from theirs by $f$, contrary to the residue just proved.

## The first ordinary slant cannot precede every $-w$ step

Suppose first that, in backward order, the first $-1$ is reached before any $-w$. The path starts with at least one $z^2$ because $X$ ends physically horizontally, and $Y$ does not. Write $s=fM+r$, $0\le r<f$, for the number of $z^2$ steps preceding the first ordinary slant, and $\epsilon=1$ if the reversal precedes this slant, $0$ otherwise. If $\epsilon=1$, the reversal occurs just after $fm$ vertical steps, for $1\le m\le M$. Indeed at its base depth $e s_0$ it is an isolated horizontal shift, so it requires a simultaneous $X$ shift by horizontal length divisibility of the pure base. The other wall in this first band shifts only at multiples of $f$. At a band end the same divisibility of $s_0$ follows directly from synchronization. The reversal is followed by at least one more vertical step in the case under consideration.

All wall depths are now in $\mathcal S=\langle e,f,\eta\rangle$. In the case $\epsilon=0$ every initial segment read from $E$ containing the reversal already includes the first ordinary slant, which cancels its depth contribution. In the case $\epsilon=1$ the first drop ends at $d_0=Lm-f=me+(m-1)f$. Subsequent changes are nonnegative. Every endpoint on $O$ has depth divisible by $e$, and the exterior bottom has depth $eZ$. Thus in this part the height span is exactly $eZ$. The [ascent lemma](lift.md) with the grouped-head clarification applies with the same stopping depths. In particular $|\phi_D|\le g$, as in the long-side proof.

Put
$$
 D=s\eta-\epsilon f=Me+(M-\epsilon)f+r\eta,\qquad
 \mathcal P=\{d\in\mathcal S:D-d\in\mathcal S\}.
$$
Every normalized representation on $\mathcal P$ uses at most $M\le p\le e-1$ copies of $e$, at most $M-\epsilon$ copies of $f$, and fewer than $f$ copies of $\eta$. This is the same grouping and uniqueness argument as in the long-side proof. No $K=f^2-\eta$ increment can occur. The only pure multiples of $e$ in $\mathcal P$ are $ej$ for $0\le j\le M$. There is no horizontal wall or bottom at any of these predecessor depths, indeed none anywhere in $\mathcal P$. The right horizontal shifts and bottom are at multiples of $e$ no smaller than $ef$. On the left, no $-w$ occurred before the first ordinary slant. No later $-w$ can be at depth at most $D$, unless the reversal is later, with just $-w$ steps between this slant and the reversal and then another $-w$ immediately after the reversal. That would give two horizontal levels differing by $f$, which the residue forbids. A later reversal can have upper depth $D$ itself if only $-w$ steps intervene, but it cannot have upper depth smaller than $D$. Only equation (1) at $D$ will be used, so another slant there makes no difference. Finally $D$ itself is not a multiple of $e$: integrality would require $r=0$, and reduction modulo $e$ would then give $M=\epsilon$, impossible since $s>0$ and a preceding reversal requires $s>fm\ge f$.

Keep the counts $U,V,T,S,A,R,P,Q$ and equations (1)–(4) of [the long-side proof](long_general.md). For $d<D$ equation (2) now has right side $-1$ if $\epsilon=1$ and $d=d_0$, and zero otherwise. The actual reversed $B_{-1}$ in reflected coordinates supplies $V(d_0)\ge1$. At $D$ itself the first ordinary slant requires $U(D)\ge1$. All other equations have unchanged signs. At pure multiples $ej$ the same ban on $A(ej)$ holds since $M+g\le f$. In particular $T(ej)=j$, $S(ej)=j+1$ in the absence of the defect, while at all other predecessors the unperturbed counts vanish, except that only the difference $P-Q$ is asserted to vanish. When $\epsilon=0$ the original induction immediately gives $U(D)=0$.

### The extra negative slant

Take $\epsilon=1$. At the ordinary-slant test we now have
$$
 D-d_0=ue+uf+r\eta,\qquad u=M-m,\qquad 0\le u\le e-2,\quad u+r>0.
$$
Before $d_0$ the original induction applies. At $d_0$ it gives the same values except that $V(d_0)=1$: equation (2) gives $V+R=1$, and the reversed slant is present. This holds also if $m=1$ and $d_0=e$. We follow the extra count at
$$
 d_j=d_0+jf,\qquad 1\le j\le u.
$$
These are exactly the later predecessors on this progression. At each, the extra $V$ from the preceding slot supplies $e$ in equation (1), hence $U=1,T=0$. These slots are not multiples of $e$, since $1\le m-1+j\le M-1<e$. Until the first slot where $R=1$, equations (3) and (4) yield $A=S=P-Q=0$, and (2) gives $V+R=1$. All off-progression counts are as before by increasing induction. Indeed the only changed term from a preceding slot with $R=0$ is the single $V$ in (1) one $f$ later.

A first slot with $R=1$ cannot have $j<u$. At $d_j+f$, no intervening affected argument can contribute, since the only representation of $f$ in the semigroup is the single generator $f$. Thus $V(d_j)=0$ leaves $U=T=0$, and (3),(4) still give $A=S=P-Q=0$. Equation (2) would demand $V+R=-1$ from the preceding $R(d_j)=1$, impossible. If there is no split at the last slot $d_u$, or if $u=0$, then equation (1) gives $U(D)=0$: $D$ is not on the progression since $(s-fm)\eta$ is not a multiple of $f$ for $0<s-fm<f^2$.

Suppose then $u\ge1$ and $R(d_u)=1$. All subsequently affected predecessors are of the form
$$
 d=d_u+ze+w\eta,\qquad 0\le z\le u,\quad 0\le w\le r.
$$
Indeed $D-d_u=ue+r\eta$ admits no representation with an $f$ term. None of these depths is a pure multiple of $e$, since its normalized number of $f$ terms is $M-1\ge1$. At $w=0,z>0$ the counts are zero as before, since neither the $R(d_u)$ term in (4) nor a later multiple of $f$ can reach that row. When $r=0$ this already gives the contradiction at $D$.

For $1\le w\le r$ induct by increasing $z$, handling all $w$ in increasing order for a fixed $z$. No changed $f$ predecessor is available, so (1) gives $U(d)=0$ and $T(d)=S(d-e)$ whenever $S(d-e)<e$. This holds initially with $S(d-e)=0$. To continue, abbreviate the arguments by subscripts $z,w$. At all these points except $D$, (2) gives $V_{z,w}+R_{z,w}=A_{z,w}$ since earlier changes cannot arrive by increments of $f$. Equation (4) gives
$$
 \sum_{w=1}^r(P-Q)_{z,w}
 \le \sum_{w=1}^r(P-Q)_{z-1,w}+R_{z,0}
$$
by $R_{z,w}\le A_{z,w}$. Only $R_{0,0}=1$ is nonzero on this lower boundary. Thus the sum of $P-Q$ at fixed $z$ is at most one. By (3) the sum of $S_{z,w}$ over $w$ is at most the preceding sum plus one, hence at most $z+1$. For all $z<u$ this is less than $e$, justifying the induction and the use of (1) at $D$. We again obtain $U(D)=0$, a contradiction.

## The first $-w$ band

It follows that a $-w$ step occurs before the first ordinary slant. The preceding $z^2$ steps, if any, then number $fm$ by band synchronization. A preceding reversal requires $m\ge1$ by the initial $Y$ direction and synchronization, or by the isolated-shift argument above. Hence the first $-w$ run has depth $Lm-\epsilon f$, with $\epsilon\in\{0,1\}$ indicating such a reversal. The residue rule forces $m-\epsilon\equiv0\pmod e$. Since $0\le m<e$ this is $m=\epsilon$. The depth is therefore zero or $e$, with no horizontal shift of $O$. No other $Y$ run has that depth either, so this run has length divisible by $f$.

The $-w$ band must have more than one such run, since it contains $e\ell'$ steps with $1\le\ell'\le e-1$. Write $q$ for the length of the initial run. At the intervening horizontal step in the base its depth is $efm+fq$, not divisible by $e$ as $f\mid q$ and $0<q<ef$. Thus it is isolated from $X$ and the intervening run is a multiple of $f$. It cannot be the single reversal. Hence it consists of ordinary slants, positive in signed count. Since the next $-w$ run must have the same zero residue, their number must also be divisible by $e$. This would require at least $ef$ ordinary slants, but there are just $eg-p+1\le e(e-1)+1<ef$. This final contradiction proves the proposition.
