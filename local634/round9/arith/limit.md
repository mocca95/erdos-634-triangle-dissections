# Why the unit staircase stops at this bound

Use the notation of the [direct F3 construction](README.md), at $h=1$ and $a>b$. Its threshold $T(v,g)$ is exact even for the following relaxation of the staircase. This result is **restricted to profiles**. It does not exclude other F3 dissections.

Allow arbitrary positive integral depths, nonnegative integral advances $r,s$ and signed integral bridge sizes $t$. Keep the initialization, step equations and final values of §1, except that we can allow any final positive depth $D_f$ with $(I_f,J_f)=(c,c-D_fa)$. Require
$$
 r\le D'b,\quad P_x\ge\ell(P_y)
$$
at each applicable step or vertex. We drop $J+s\le I$, $s\le Da$ and even monotonicity of $P_y$. The width test uses the ordinate at the current vertex, which weakens (1) for the original construction where the ordinates increase. At the final vertex we also impose $P_x\ge\ell(P_y)$.

**Proposition.** Such a profile exists exactly when $u\le T(v,g)$.

For sufficiency use the direct construction in the added range. In the older unit range [Paliy's staircase](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-20/semiprimes/staircase/STAIRCASE.md) has depth one and nonnegative anchor abscissae, so the width condition follows from $P_y\le ap$. The following necessity argument uses the lattice coordinates of [his unit analysis](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-20/semiprimes/staircase/SHARP_STAIRCASE.md) and the prefix method of [his scale-two analysis for F2](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-20/semiprimes/continuation/dilations/SCALE_TWO.md).

Suppose $u>T(v,g)$. Then $u>6v^2$ and $u/v\ge10$. Indeed for $v\ge2$ the ratio is greater than 14, and for $v=1$ the only thresholds are 10 or 7, the latter with $u\equiv1\pmod3$. In particular $c>3vb$, directly from the formulas. The terminal depth must be one since $D_fa\le c<2a$.

The anchor identity in §1 gives
$$
 \frac{P_x-\ell(P_y)}b
 =3(a+b)-\frac{pI+qJ+D(a^2-b^2)}c.
$$
Since $I\ge D_0b\ge b$ and $J\ge0$, any depth at least four requires $4(a^2-b^2)+pb\le3(a+b)c$. For $x=u/v\ge10$ this is impossible, since
$$
 \frac{g^2}{v^4}\big(4(a^2-b^2)+pb-3(a+b)c\big)
 = x^2\big((x-10)(x+3)+6\big)-16x+1>0 .
$$
Thus the depth never exceeds three.

Write $R=r-(D'-D)b$ and
$$
 n=\frac{(u+v)s+vR}c=\frac{us+vt}a,\qquad
 m=\frac{uR-vs}c=\frac{vs+ut}a.
$$
These are integers because $aR-bs=ct$ gives the equal expressions and $a,c$ are coprime. Inverting,
$$
 gR=vn+(u+v)m,\qquad gs=un-vm,\qquad gt=um-vn.
$$
For $g=3$ we have $m\equiv n\pmod3$ by the first relation. Since $R\ge-3b$, we have $n>-1$, hence $n\ge0$. If $n=0$, then $s\ge0$ implies $m\le0$. The endpoint conditions give $\sum R=c-b$, $\sum s=c-a$, and thus
$$
 \sum n=2v,\qquad \sum m=u-2v. \tag{1}
$$

For any prefix write $N=\sum n$, $M=\sum m$ over just that prefix. Substituting the advances into the width formula at its endpoint yields
$$
 (2u+v)N+(u+2v)M\le g(3(a+b)-Dc). \tag{2}
$$
This is the width computation of §2 with the general pair $(n,m)$ replacing $(1,j)$. Also any move starting at depth $D$ has $R\le Db$, so
$$
 m\le 2Dv-1 \tag{3}
$$
by $n\ge0$ and $g b=v(2u+v)$.

Recall $J_2,J_3$ from §4, the largest integers congruent to 1 modulo $g$ and at most $4v-1,6v-1$ respectively. For $n\ge1$ a step at depth at most $k\in\{2,3\}$ has
$$
 m-nJ_2\le 2kv-1-J_2.
$$
Since this excess is a multiple of $g$, it is at most $J_k-J_2$. This also holds for $n=0$ by the sign of $m$.

If there is a vertex of depth three, take the last one. At that vertex the prefix obeys $M\le NJ_2$. In fact $N=0$ gives $M\le0$, while for $N\ge1$ equation (2) gives
$$
 M\le\frac{3v(u-v)-(2u+v)}{u+2v}<3v-2.
$$
Now $J_2\ge4v-3$. The single move leaving this vertex contributes excess at most $J_3-J_2$. Every later move starts at depth at most two.

Summing the bounds, even if depth three never occurred, gives
$$
 u-2v\le2vJ_2+J_3-J_2,
$$
contradicting $u>T(v,g)$. In particular the profile relaxation cannot reach $(u,v)=(19,1)$. No restriction on an unrelated geometric layout follows.
