# A direct F3 staircase at scales one and two

A *count* is a positive integer $N$ for which a Euclidean triangle can be dissected into $N$ congruent triangles. We allow reflections and T-junctions. This note treats the F3 family of Erdős problem 634.

## Result

Let $a,b$ be positive coprime integers such that $c=\sqrt{a^2+ab+b^2}$ is an integer. Put $p=a+2b$, $q=2a+b$. At scale $h$ the F3 target has sides
$$
 h(c^2,cp,3b(a+b)).
$$
The tile is $(a,b,c)$, with angle $120^\circ$ opposite $c$.

**Theorem.** Every integer $h\ge2$ works for every ordered pair $a,b$. At $h=1$ all $a<b$ work. For $a>b$ write $u/v=(a+c)/b$ in lowest terms, $g=\gcd(3,u-v)$. Then $h=1$ works whenever
$$
u\le T(v,g)=
\begin{cases}
8v^2+2v & g=1,\\
8v^2-2v+1 & g=3,\ v\equiv1\pmod3,\\
8v^2+2v-1 & g=3,\ v\equiv2\pmod3 .
\end{cases}
$$
In each case the dissection has $3h^2(a+b)(a+2b)$ tiles. Thus the F3 row requires further work only at unit scale beyond the displayed range. We do not assert necessity at unit scale.

**Prior results and change of construction.** The $a<b$ orientation follows from [Paliy's five-region dissection](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/best-move-oct7/hexagon/F3_SMALL_A.md). For $a>b$, [Paliy's F2 staircase with changing depth](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/F2.md) gives all $h\ge3$ and every $h=2$ except possibly $g=3,v=1,u\ge28$. His [unit staircase](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-20/semiprimes/staircase/SHARP_STAIRCASE.md) gives $u\le4v^2$, reduced to $4v^2-4v$ for $g=3$ and $v\equiv2\pmod3$. These constructions first tile F2, then attach a triangular grid along its vertical side. Here we slice the attachment and the bottom of the staircase together. This allows its anchors to pass across the old vertical side, including at the first step. We retain Paliy's bands, bridges and upper grid. The conclusion concerns F3. The remaining F2 scales are unaffected.

## 1. Slicing the whole target

Use oblique coordinates $(x,y)=x+y\exp(i\pi/3)$. Set
$$
 Z=(-hbp,0),\quad H=(hbq,0),\quad V=(0,hap).
$$
These are the F3 vertices. In particular $|H-V|=hc^2$, by expanding the norm $x^2+xy+y^2$. The side $ZV$ has abscissa $\ell(y)=b(y/a-hp)$. Its former attachment line is $x=0$.

Here are the full rules for the version we use. Write
$$
 U=(b(a+b),-ab)/c,\quad W=(ab,-a(a+b))/c,\quad
 A=(a^2,ab)/c,\quad B=(ab,b^2)/c .
$$
Their lengths are $b,a,a,b$ respectively, with $U+A=(c,0)$, $B-W=(0,c)$, $bA=aB$ and $H-V=hc(U+W)$.

Start at positive integral depth $D_0$ with
$$
 P=H-(D_0bc,0),\qquad (I,J)=(D_0b,0).
$$
A step between positive integer depths $D,D'$ has $\delta=D'-D$, positive integral advances $r,s$ and an integer $t\ge0$. Require
$$
 R=r-\delta b,\quad aR-bs=ct,\quad r\le D'b,\quad s\le Da,\quad J+s\le I.
$$
Set
$$
 P'=P+(-rc+ta,sc+tb),\qquad I'=I+r,\qquad J'=J+s.
$$
Require the final values $D_f=1$, $(I_f,J_f)=(hc,hc-a)$ and, on each step,
$$
 P_x\ge\ell(P'_y). \tag{1}
$$
We assume the steps have $P_x/b$ and $P_y/a$ integral, as will follow directly from the formulas below.

### Why these rules tile the triangle

At every anchor,
$$
 P+DbA=P+DaB=H-IU-JW.
$$
This follows at the start and is preserved by $aR-bs=ct$. In particular $P_f=V-(0,ac)$. Thus all ordinates are between zero and $hap$ since they increase on each step.

At each anchor put two bands. A band on vectors $E,F$ with scale $n$ and width $k$ comprises $P+xE+yF$ for $x,y\ge0$, $x+y\le n$, $x\le k$. This is an $n$-grid triangle with its far $(n-k)$-grid corner omitted. The horizontal band has vectors $(c,0),A$, scale $Db$, and width the previous $r$ or initially $D_0b$. The vertical band has vectors $(0,c),B$, scale $Da$, and width $s$ or finally $a$. They share $[P,P+DbA]$.

For a nonterminal step put
$$
 X=P+(0,sc),\qquad Y=X+(0,tb),\qquad L=X+t(a,b)=P'+(rc,0).
$$
Insert the $t$-grid triangle $XYL$, omitted for $t=0$. The segment on the far face of the vertical band from $X$ to $P+DaB-sW$ splits into $XL$ and the remaining side of the next horizontal band, since
$$
 (Da-s)B=t(a,b)+(D'b-r)A .
$$

**Lower slice.** Between ordinates $P_y,P'_y$ fill the region
$$
 \ell(y)\le x\le P_x .
$$
By (1) this is a trapezoid or triangle. For $G=(P'_y-P_y)/a$ cut at $x=\ell(P'_y)$. The left part is a scale-$G$ triangle on vectors $(b,0),(b,a)$ starting at $(\ell(P_y),P_y)$. The right part has a rectangular array on $(b,0),(0,a)$ cut along the sum diagonals, since $P_x-\ell(P'_y)$ is a nonnegative multiple of $b$. At the end put the single scale-$c$ triangle between $P_f$ and $V$ to the left of $x=0$, with its third vertex $(\ell(P_{f,y}),P_{f,y})$. On each step the top of the lower slice followed by $YL$ goes from the left side to $L$. This is exactly the bottom of the following slice followed by the baseline from $P'$ to $L$ of the next horizontal band. The two vertical edges from $P$ to $X$ and from $X$ to $Y$ meet the right side of the slice.

**Upper grid.** In coordinates $H-IU-JW$ the remaining part lies between $I=J$ and the path taking an initial horizontal advance $D_0b$, then advances $s$ vertically and $r$ horizontally for each step, finally $a$ vertically. In each vertical advance from $J$ to $J+s$ at fixed $I$, the condition $J+s\le I$ gives a triangle of scale $s$ on $-U,-(U+W)$ and a grid parallelogram of width $I-J-s$ on $-U,-W$. The last advance uses $s=a$. These pieces fill the path up to $HV$ and the bands trace the other side of the path.

All elementary triangles have lengths $a,b,c$ by the vector identities. For coverage, orient each polygon counterclockwise. The common sides just described cancel as directed segments, including sides split between different grids. The initial bases together run along $ZH$, the lower slices trace $ZV$, and the upper grid traces $HV$. Thus the sum of the boundaries is the oriented target boundary. Taking winding numbers off the edges proves disjointness of interiors and coverage there. Closure gives coverage everywhere. Dividing areas gives $3h^2(a+b)p$.

## 2. Room for a drop in depth

As in the cited parametrization,
$$
 (a,b,c)=(u^2-v^2,\ v(2u+v),\ u^2+uv+v^2)/g .
$$
Use a list of $(h-1)u+2hv$ entries $j$, of sum $hu-(h+1)v$. Require $1\le j<u/v$ and $j\equiv1\pmod g$. Each entry gives
$$
 R=\frac{v+(u+v)j}{g},\qquad
 s=\frac{u-vj}{g},\qquad
 t=\frac{uj-v}{g}.
$$
These satisfy $aR-bs=ct$, $0<s<b$, $R>s$, $t>0$. Summing gives $\sum R=hc-b$, $\sum s=hc-a$, so finishing at depth one gives precisely the final advances required above. We choose nonincreasing depths and require
$$
 (D-D')b<R\le Db. \tag{2}
$$
Then $r=R+\delta b$ is positive and at most $D'b$. Since $I-J$ starts at $D_0b$ and increases by $R-s+\delta b$ on each step, it stays at least $Db$ at depth $D$. This implies $J+s\le I$.

Put
$$
 F(j)=\frac{u+(u+v)j}{g},\qquad G(j)=\frac{u+v+vj}{g},\qquad C(j)=F(j)+G(j).
$$
All three are positive integers. Substitution gives $P'_x=P_x-b(F(j)+\delta c)$ and $P'_y=P_y+aG(j)$. At depth $D$ after a prefix the available width in units of $b$ equals
$$
 \frac{P_x-\ell(P_y)}b=3h(a+b)-Dc-\sum_{\rm prefix}C(j).
$$
Thus the precise requirement (1) is that this width be at least $G(j)$ for the next entry. The final width is $c$, so
$$
 \sum_{\rm all}C(j)=3h(a+b)-2c.
$$
**Consequently (1) holds automatically at every step starting at depth one or two.** For greater depths we check it directly.

## 3. Scale two

Only $v=1$, $g=3$, $u\ge28$ remains from the cited theorem. Take $u+4$ entries, first $k=(u-7)/3$ copies of 4 and then ones. They have sum $2u-3$. Start at depth three and drop to one on the last 4. We have $R(4)=2b+1$, $R(1)=(u+2)/3\le b$, giving (2). The entire cost of the fours is
$$
 k C(4)=\frac{(u-7)(2u+3)}3 < u^2+3u-1=6(a+b)-3c .
$$
As $G\le C$ this verifies (1) through the drop. All subsequent steps start at depth one. This proves the scale-two assertion.

## 4. Unit scale

We need cover only $u$ strictly beyond the cited unit staircase range and $u\le T(v,g)$. In particular $u>4v$ and $u\ge2v^2$, also when $g=3$ and $v\equiv2\pmod3$ because $v\ge2$. Let $J_2,J_3$ be the largest integers congruent to 1 modulo $g$ and at most $4v-1,6v-1$ respectively. Then
$$
 T(v,g)=2v(J_2+1)+J_3-J_2.
$$
For $1\le j\le J_2$ we have $R(j)\le2b$ by $u\ge2v^2$. Take $2v$ entries of sum $u-2v$ as follows.

* If $u\le2v(J_2+1)$, balance the entries between the two allowed values bracketing $(u-2v)/(2v)$, using that value alone when allowed. This is possible because $u-4v$ is a multiple of $g$. They are at most $J_2$ and strictly less than $u/(2v)-1+g\le u/v$.
* Otherwise take $2v-1$ copies of $J_2$ and one larger entry $j_*=J_2+u-2v(J_2+1)\le J_3$. This entry is allowed by the same divisibility. We have $j_*\ge4v$ by maximality of $J_2$. Also $u>2v(J_2+1)\ge 8v^2-4v$, which implies $u\ge3v^2$, $j_*<u/v$ for $v\ge2$. At $v=1$ the second case has $u\ge9$ for $g=1$ or $u=7$ for $g=3$, and both inequalities still hold. Thus $2b<R(j_*)\le3b$ using $j_*\le6v-1$.

Sort in nonincreasing order. For each entry use starting depth $D=\lceil R(j)/b\rceil$, ending at the starting depth of the next entry or finally at one. This gives (2) since $(D-1)b<R$. Only the possible first entry $j_*$ starts at depth three. Its width requirement is
$$
 gG(j_*)\le u+6v^2\le3v(u-v)=3g(a+b-c),
$$
where the middle inequality follows from $(3v-1)u\ge9v^2$ by the bounds just proved. This proves (1) and the theorem.

## 5. Arithmetic application

In this section $p$ denotes a prime as in the earlier arithmetic criterion. The side parameter $a+2b$ of the construction is no longer denoted by $p$.

In the [large-prime criterion of round eight](../../round8/arith/README.md), replace the unit sufficient hypothesis $4v^2\ge p$ by
$$
 p\le8v^2-2v+1.
$$
Indeed the remaining unit pairs in its interval have $u=p$, $g=3$ and $v\equiv1\pmod6$. Thus, when the first alternative there fails, the same polynomial test characterizes membership throughout the larger interval
$$
 H_p\!\left(\frac{1+\sqrt{8p-7}}8\right)\le N<2p^4/3.
$$
For example $p=211$, $v=7$ gives $(a,b,c)=(14824,1001,15349)$ and $N=798814350$. Here $4v^2=196<211$ while $T(7,3)=379$. We have $W=p+2v=225=9\cdot25$ so the argument in §4 of the earlier note gives $D\ge7pW$, excluding the alpha alternative. This example falls in the upper cutoff by direct substitution. The construction also works at equality $u=379$, $v=7$. The instance $p=19$, $v=1$, $N=58254$ remains beyond the bound.

Run `python3 -B local634/round9/arith/check.py` from the repository root for finite parameter checks and exact geometry in selected examples. The proof for all parameters is algebraic. OpenAI Codex (GPT-6) developed this extension and its checks using the cited constructions. No independent human verification is claimed.

The [profile bound](limit.md) proves optimality within a relaxation of this staircase. The [counting argument](counts.md) gives an explicit sequence of distinct counts with unique primitive data in the added unit range.
