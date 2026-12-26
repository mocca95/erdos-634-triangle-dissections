# A two-unit closing trapezoid for the 120-degree families

Tony Montero Canete · [Erdős 634](https://erdosproblemaday.com/problem/634)

Let $a>b>0$ be coprime integers with $c^2=a^2+ab+b^2$ an integer square. Write $z=a/b$ and $w=c/b$. The tiles have lengths $a,b,c$. We allow T-junctions and reflections.

**Theorem.** The I120 triangle with lengths $h(bc,bc,b(a+2b))$ admits a dissection into $h^2 b(a+2b)$ copies at every integer scale at least the indicated one, except that we omit the listed pairs $(a,b)$ from the assertion. All decimal endpoints denote exact rational numbers.

| $z$ | Starting scale | Omitted pairs |
|---|---:|---|
| $(1,1.30]$ | 3 | The fifteen pairs below |
| $(1.83,1.98]$ | 4 | $(77,40),(168,85)$ |
| $(2.17,2.32]$ | 5 | $(24,11),(217,95),(425,184)$ |

The fifteen omitted pairs in the first row are
$$
\begin{gathered}
 (8,7),(51,40),(231,185),(287,240),(325,264),\\
 (368,297),(480,371),(760,603),(949,731),(1120,893),\\
 (1175,913),(2033,1575),(3157,2448),(4727,3648),(5665,4368).
\end{gathered}
$$
In the entire first row, with the same omissions, F1 with lengths $h(ab,bc,b(a+b))$ and count $h^2b(a+b)$ also works at every $h\ge3$. The exceptions refer only to this statement. No impossibility is implied. The gaps between rows use the [preceding bounds](../../round12/iso/families.md). In particular all I120 with $1<z<8/7$ work from three, all $1<z<77/40$ from four and all $1<z<24/11$ from five.

**Larger intervals up to a thin remainder.** Let $\rho$ be the positive root of $\rho^3=\rho+1$ and let $\sigma$ be the unique root in $(2.38,2.383)$ of $\sigma^3=4(\sigma+1)$. [Section 5](#5-sharp-limits-for-these-two-closing-rules) gives obstructions for the present closing rule and its predecessor. The three rows extend to $(1,\rho)$, $(1.83,2)$ and $(2.17,\sigma)$ respectively, missing at most $O(X^{1/4})$ primitive ordered records of starting count at most $X$. Section 3 gives explicit sufficient tests. These statements count representations and give no uniqueness claim for the resulting integers.

## 1. The end region

Use the [signed staircase of the preceding stage](../../round12/iso/families.md#1-sufficient-conditions-for-a-program), itself adapted from [Paliy's staircase](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/F2.md) and [Bonfioli's F1 lifts](../../../f1.md). Retain the steps and the terminal counter conditions, replacing the closing conditions. In the previous construction a one-unit end required $kb^2\ge a(c-b)$. Our replacement uses two units of width $ab$ together. A central rectangle has height $ab$, so it can accommodate both short-side orientations, while a second rectangle spans two steps on the opposite side.

In the notation of the staircase the remaining trapezoid, translated to the origin, is
$$
 Q=0,\qquad T=kb^2L,\qquad R=T+nabG,\qquad U=nbcY.
$$
Rectangles below refer to coordinate rectangles, which are generally oblique parallelograms in the Euclidean plane. Here $L,G$ are unit vectors meeting counterclockwise at $60^\circ$. We have
$$
 cV=aL+bG,\quad cY=-(a+b)L+aG,\quad cL=aV-bY .
$$
Throughout, a parallelogram of integer step counts on grid vectors whose lengths and sum or difference length give the three tile lengths can be cut into tiles by the corresponding cell diagonal. A triangle on the two vectors with the same integer scale uses the appropriate triangular half of such an array.

**Two units.** Suppose $n=2$. It suffices to find integers $t,d,m,\ell,q$ satisfying
$$
\begin{gathered}
 0<t<a,\quad 0<d\le a,\quad
 K=(ct-ad)/b\in\mathbb Z_{\ge0},\qquad
 D=(cd-at)/b-a\in\mathbb Z_{\ge0},\\
 kb^2=am+\ell c+qb,\qquad \ell,q\ge0,\qquad
 m\ge t.
\end{gathered} \tag{1}
$$

The identities $t=(cK+a(a+D))/(a+b)$ and $d=(aK+c(a+D))/(a+b)$ imply $t\ge a^2/(a+b)>a-b$ and $d\ge ac/(a+b)>2a-c$. For the last inequality use $c>a+b/2$, which gives $(2a+b)c>2a(a+b)$.

Remove the left parallelogram on $\ell cL,2bcY$ using steps $cL,bY$ and the right one on $qbL,2abG$ using $bL,aG$. Translate by $-\ell cL$. It remains to tile the same trapezoid with $kb^2$ replaced by $am$. The line of the upper edge is unchanged by this translation.

Starting at $P=0$, successively use the pairs
$$
 (r,s)=(t,d),\quad(a,2a-d),\quad(a-t,2c-2a).
$$
For each pair put
$$
 W=P+raL,\quad N=P+rcV=W+rbG,\quad
 Z=N-saV,\quad M=N-scL=Z+sbY.
$$
Insert triangles $PWN$ and $ZNM$ of scales $r,s$ on the $aL,bG$ and $aV,bY$ grids respectively. Replace $P$ by $M$. The total displacement is $2acV-2c^2L=2bcY$. The two triangles are on opposite sides of the broken path $P,N,M$ in the sense that the first uses $P,N$ and the second $N,M$. Omit degenerate regions.

* In the $L,G$ frame the edges $WN$ leave rectangles up to the right boundary. Their heights are $bt,ba,b(a-t)$ and their widths are respectively
$$
 a(m-t),\quad a(m-t-a)+cd=a(m-a+b)+bD,\quad a(m-2a+2c).
$$
Use $aL,bG$ on all the multiples of $a$. The extra width $bD$ in the middle rectangle uses $bL,aG$.
* In the $V,Y$ frame the edges $ZM$ leave rectangles against the left boundary. Their heights are $bd,b(2a-d),b(2c-2a)$ and widths are
$$
 bK,\quad bK+a(c-2a+d),\quad 0.
$$
Across the first two use a single rectangle of width $bK$ and height $2ab$ on $bV,aY$. The rest uses $aV,bY$.

In the first frame $PWN$ followed by its rectangle fills the region from the vertical edge $WN$ outwards and the triangular part back to $PN$. The bottom of each such slice runs from $P$ to the right boundary and its top from that boundary to $N$. The next bottom starts at $M$, leaving the directed segment from $M$ to $N$ in the sum. For the last slice use the directed identity $[R_3,N_3]=[R_3,U]+[U,N_3]$ with $R_3$ on the right boundary. This works even though $U=M_3$ is beyond $N_3$ on the line. In the other frame use $ZNM$ with its rectangle. The horizontal edges between consecutive slices leave segments from $P$ to $N$, and the third slice ends at $2bcY$. Thus the two sides cancel on the entire broken path, with the first side's last segment $NM$ on the top line. This directed cancellation also works if a width or height vanishes. All nondegenerate pieces have positive orientation when their boundaries are taken counterclockwise. Winding numbers away from the edges give multiplicity one inside and zero outside. Closure gives the partition.

**Three units.** For $n=3$ append the [usual strip from two to three](../../round12/iso/families.md#1-sufficient-conditions-for-a-program). The required strip width is
$$
 2b(a+b)+kb^2-a^2=(3b-a)a+((k+2)b-a)b.
$$
Both coefficients are nonnegative in our third row. This is the only use of this extension.

## 2. Steps before the new end

Use $(h,n,k)=(3,2,1),(4,2,3),(5,3,4)$ respectively. The counter and step equations are those of the [signed staircase](../../round12/iso/families.md#1-sufficient-conditions-for-a-program). We give the step choices and margin checks here for $b\ge10^6$ on the extended intervals. Section 4 covers the finite remainder of the main theorem.

At three use a single step of unchanged depth one with
$$
 r=2b-a,\qquad s=3c-3b-2a,\qquad t_{\rm bridge}=2c-3a.
$$
Throughout $1<z<1.325$ we have $0<r<a$, $0<s<b$ and $t_{\rm bridge}>0$ by substitution or squaring. This ascends, ending on the vertical axis. The ascending construction gives F1 before its lower triangular attachment. The [one-step extension for F1](../../../f1.md#extension-and-the-other-counts) works since $hb\ge a$, so both shapes propagate.

At four and five put $p=k-1$ and increase depth by one on each of $p$ moves. In the second row require additionally $2-z\ge 10/\sqrt b$. Use the equal real advances
$$
 \bar r=(nb-a)/p,\qquad \bar s=(hc-kb-n(a+b))/p.
$$
The normalized coordinates of the anchors in the cited proof interpolate from $(h-w,0)$ to $(0,Y_*)$, where $Y_*=h(z+1)-(n+k)w$. The following loose endpoint bounds use $0.86<w'(z)<1$.

| $h$ | $w$ | $\bar r/b$ | $\bar s/b$ | $Y_*$ |
|---|---|---|---|---|
| 4 | $(2.48,2.65)$ | $[5/\sqrt b,0.09)$ | $(0.64,0.80)$ | $(-1.23,-1.10)$ |
| 5 | $(2.80,3.02)$ | $(0.20,0.28)$ | $(0.17,0.31)$ | $(-4.16,-3.79)$ |

For the integral steps use $u/v=(a+c)/b$ in lowest terms, $g=\gcd(3,u-v)$. The [usual parametrization](../../round12/iso/families.md#2-large-primitive-triples) gives
$$
 (a,b,c)=(u^2-v^2,v(2u+v),u^2+uv+v^2)/g.
$$
We have $u<3\sqrt b$, $v<\sqrt b$ since $2.7<u/v=z+w<6$ gives $u^2/b=g(u/v)^2/(2u/v+1)<9$ and $b/v^2>1$. As in the preceding construction, solve over the reals for $i,j$ in
$$
 \bar r-a=iu+jv,\qquad \bar s=iv-j(u+v).
$$
Round both to nearest integers for the first $p-1$ moves, and take residual totals in the last. Then $b(r-a)-as=c(iv+ju)$ for the rounded moves and the total bridge size is $nc-ha$. Thus all bridges are integral. The error in either advance is at most $(p-1)(u+2v)/2<5\sqrt b$, and at most $2.5\sqrt b$ at four. The width inequalities hold, including the small $r$ at four.

For coordinates $P=axX+byY$ the normalized increments are
$$
 (x-x')/b=((a+b)r+bs+b^2)/(bc),\quad
 (y'-y)/b=((a+b)s+a(r-a))/(bc).
$$
Each increment has error less than $10/\sqrt b$ using $a+2b,2a+b<2c$. Abscissae decrease to zero and ordinates decrease. Before rounding the minimum margin in the descending rule $x/b\le h+y'/b$ is
$$
 \min\{w+Y_*/p,\ h+Y_*-(h-w)/p\}>0.10
$$
by the table. Rounding costs at most $20p/\sqrt b\le0.06$. Thus the staircase fits. The [I120 extension](../../round12/iso/README.md#3-increasing-the-scale) gives all larger scales in each row.

## 3. Fitting the closing trapezoid for large parameters

For $b\ge10^6$ it suffices, in addition to the conditions of §2, to impose
$$
 \frac{k}{z}-\frac{z^2}{z+1}\ge\frac{21}{\sqrt b}. \tag{2}
$$

For the first line of (1) take
$$
 i=\left\lceil\frac{a+u}{u+2v}\right\rceil,\quad f=\lceil-iv/u\rceil,\quad
 t=iu+fv,\quad d=i(u+v)-fv.
$$
By the norm parametrization,
$$
 K=iv+fu\in[0,u),\qquad D=i(u+v)-fu-a\in[0,2(u+v)).
$$
Inverting gives $t=(cK+a(a+D))/(a+b)$ and $d=(aK+c(a+D))/(a+b)$. Therefore
$$
 0\le t-\frac{a^2}{a+b}<11\sqrt b,\qquad
 0\le d-\frac{ac}{a+b}<11\sqrt b .
$$
Both are positive integers strictly below $a$ since $z\le2.383$ implies $w/(z+1)<0.90$ and $z/(z+1)<0.71$.

For the other line of (1) set
$$
 I_0=\frac{kb u}{u^2-v^2},\quad J_0=-\frac{kb v}{u^2-v^2},\qquad
 I=\lfloor I_0\rfloor-1,\quad J=\lceil J_0\rceil+1,
$$
$$
 m=Iv-J(u+v),\qquad \ell=Iv+Ju,\qquad q=kb-Iu-Jv .
$$
The identity $am+\ell c+qb=kb^2$ follows from $v(a+c)=ub$, $uc=(u+v)a+vb$. At the real values $\ell=q=0$ and $m=kb^2/a$. At the rounded values both $\ell,q$ are positive since $u>2v$, and $m>kb^2/a-2(u+2v)>kb^2/a-10\sqrt b$. This proves (1) under (2).

The left side of (2) decreases on each row. At $z=1.30,1.98,2.32$ respectively it exceeds $0.034,0.19,0.10$. The main intervals therefore satisfy (2) and the extra condition at four. At $\rho,2,\sigma$ respectively the minima of the margins before subtracting $21/\sqrt b$ are zero, positive, zero. The first and last endpoints are sharp for (1) at the given $k$, since $a^2/(a+b)\le t\le m\le kb^2/a$ implies $z^3\le k(z+1)$.

The derivative of the left side in (2) is at most $-k/z^2$, bounded away from zero in these intervals. Thus each endpoint can lose at most a strip of width $O(1/\sqrt b)$ in $z$, including the extra restriction at four. As $u/v=z+w$ has derivative less than two and $v<\sqrt b$, each such strip permits $O(1)$ numerators per denominator. The starting count bounds $b\ll\sqrt X$, so $v\ll X^{1/4}$. The finitely many $b<10^6$ can be absorbed in the error. This proves the claimed remainder estimate.

## 4. Finite remainder and checks

Run these commands from the `erdos-634` repository directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B local634/round13/closure/check.py
python3 -B local634/round13/closure/geometry.py
python3 -B local634/round13/closure/independent.py
python3 -B local634/round13/closure/independent.py --all
~~~

For $b<10^6$ the [integer certificate generator](check.py) enumerates all reduced $u/v$ with $2v<u<6v$ and $v\le1000$ in the three new ranges, restricting the first to $z>1.07$ since [the preceding theorem](../../round12/iso/families.md) covers the rest. In that older check every triple with $1<z\le1.07$ uses $h=3,n=2,k=1$. No special entry of [the table `EXTRA`](../../round12/iso/families.py) belongs to this range. The step is ascending since $3(a+b)>3c$. Thus removing the lower triangle $ZHO$ gives F1 in that range as well. The displayed inequalities for $u/v$ and $v$ ensure exhaustiveness. For each success it verifies (1), the precise step and terminal conditions and the width test for $n=3$ if needed. The searches around lattice points are only witness generators. They give 27,684, 13,379 and 11,868 successes, respectively, and the twenty stated omissions. The finite verification is part of the proof. [Polygon checks](geometry.py) reconstruct the two-unit trapezoid on examples and check each grid, containment, separating lines and total area. They supplement the directed boundary proof.

The [independent reconstruction](independent.py) enumerates primitive triples using the reduced fraction $(c-a)/b$. It uses the same witness generator but reconstructs each whole triangle in the $X,Y$ frame, checking the grids, convexity, determinant areas and cancellation of all directed boundary segments. The default checks $b<5000$. The longer `--all` run checks $b<10^6$, covering 52,931 successful programs and 1,459,597 polygons, including a separate F1 boundary check before attaching the bottom triangle in the first row. The [negative controls](negative.py) corrupt single entries of the small certificates. The [large-input checks](large.py) use decimal approximations only to select examples, then test the prescribed rounding and the polygon identities exactly.

## 5. Sharp limits for these two closing rules

At their respective starting scales, none of the twenty omitted pairs admits a program of the [signed staircase](../../round12/iso/families.md#1-sufficient-conditions-for-a-program) with either the original one-unit closing rule or condition (1), even allowing any positive terminal depth $k'$ and any number $n'\ge2$ of units, using ordinary strip extensions after the selected end. This is a restriction on the method. The function `excluded` in [check.py](check.py) makes the following finite comparisons.

The counters and the terminal point require
$$
 n'\ge \lceil a/b\rceil=n,\qquad
 k'\le\min\left(\left\lfloor\frac{hc-n'(a+b)}b\right\rfloor,
 \left\lfloor\frac{h(a+2b)}c\right\rfloor-n'\right).
$$
Indeed $I_f\ge a$, $J_f\ge0$ and the final height in units of $b$ is at least $-hb$. The bound decreases with $n'$. Substitution gives $k'\le k$ for the tabulated $k$, except possibly $h=4,n'=2,k'=4$.

Existence in (1) is monotone in $k$ since each increase by one adds $b$ to $q$. To test the tabulated $k$ exhaustively, maximize $m$ over $R=kb^2-\ell c\ge0$ by taking the smallest nonnegative $q\equiv Rb^{-1}\pmod a$ and $m=(R-bq)/a$ for each such $R$. For each positive $t<a$ up to that maximum, take the largest $d\le\min(a,ct/a)$ congruent to $ct a^{-1}$ modulo $b$. Every permissible $d$ must be in this residue class, which also implies $cd\equiv at\pmod b$ by the norm. In every test this largest $d$ is nonpositive or has $cd-at<ab$. This excludes (1). The old rule needs $kb^2-a(c-b)$ to be a nonnegative integral combination of $a,b,c$, also monotone in $k$. This number is negative except at $(8,7)$ and $(24,11)$, where it is $1$ and $4$ respectively, below the smallest generator.

In the remaining two tests at $h=4,n'=2,k'=4$ the final ordinate $y=4(a+b)-6c$ is negative. The program must descend. Every nonempty move must increase depth, since its change in ordinate obeys
$$
 0\ge c\Delta y=(a+b)s+a(r+(D-E)a).
$$
Consider the last nonempty move, into depth four and abscissa zero. Its starting abscissa satisfies
$$
 b^2\le (a+b)r+bs+(4-D)b^2=cx\le c(4b+y)<b^2
$$
by $D<4$, the descending rule and substitution in the two pairs. This completes the exclusion within the specified method.

**The endpoints are intrinsic to these rules.** At scales three, four and five, *every* such program with $z>1$ requires $z<\rho$, $z<2$ and $z<\sigma$ respectively. This allows all $n',k'$ as above. Indeed
$$
 n'\ge z,\qquad k'\ge z^3/(z+1),\qquad hw\ge n'(z+1)+k',\qquad h(z+2)\ge (n'+k')w.
$$
The second inequality follows from (1), and the previous one-unit rule gives even $k'\ge z(w-1)>z^3/(z+1)$ since $w<z+1$. The last two are the counter and height tests. Neither $\rho$ nor $\sigma$ is rational, and integer $z$ is impossible since $z^2+z+1$ lies strictly between consecutive squares.

* At three, $z>\rho$ gives $k'\ge2$. For $z>2$, $n'\ge3$ is impossible since $w<z+1$. For $\rho<z<2$ we would need $3w\ge2z+4$, whereas $5z^2-7z-7<0$ throughout that interval.
* At four, $z>2$ gives $k'\ge3$. For $z>3$, $n'\ge4$ is impossible. For $2<z<3$ we need $4w\ge3z+6$, whereas $7z^2-20z-20<0$ there.
* At five, $z>\sigma$ gives $k'\ge5$ and $n'\ge3$. This would require $8\le5(z+2)/w$. But $(z+2)/w$ decreases for $z>0$ and $20/\sqrt7<8$ at $z=2$ after multiplication by five.

These are restrictions on two explicit constructions, and cannot exclude an arbitrary tiling at any of the three scales.

OpenAI Codex (GPT-6) developed and wrote this argument and the accompanying programs. No independent human verification is claimed.
