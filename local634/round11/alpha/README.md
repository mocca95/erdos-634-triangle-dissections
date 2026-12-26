# An exact obstruction to rearranging the theta frame

Let $0<e<f$ be coprime integers, $d=f-e$, $a=ef$, $b=f^2-e^2$, $c=f^2$, $A=e/f$. Use oblique physical coordinates $(X,Y)$ whose unit vectors make angle $\alpha$ with $2\cos\alpha=1+b/c$. The model triangle has sides $(a,b,c)$. The theta target at positive integer scale $t$ is
$$
 X,Y\ge0,\qquad X+Y\le tfb.
$$
It takes $bt^2$ tiles if realizable. At $t=f$ one can adjoin a scale-$b$ model triangle on the diagonal, with third vertex $((c+b)b,0)$, to obtain the unit alpha target of count $b(c+b)$.

We study the [notch and band constructions of Bonfioli](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/paper/erdos634_v6_main.tex#L392-L475). [Paliy](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/THETA_FRAME.md) optimizes their arithmetic hypotheses. Here we permit arbitrary rearrangements in the two cut regions subject to direction conditions, including T-junctions. The upper obstruction is a direct application of [Paliy's W criterion](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/W_NOTCH.md).

## 1. Cuts and statement

Take positive integers $k,M,n,w$ with $M+k=t$, $d(M-w)\ge e$, and
$$
 \rho=eM-fn\ge0,\qquad p=wf\ge en,\qquad H=kb/f\ge en .
$$
Retain the ordinary $k$ unit strips on $Y\le kfb$, $X+Y\le(t-w)fb$. This uses the [two trapezoids of the unit step](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/lean/Erdos634/Draft/ThetaUnitStep.lean#L1-L18) successively at inner scales $M-w$ through $t-w-1$. Here is that strip calculation. At scale $u$ put the origin on the left at the strip's lower level. The bottom and top widths are $(u+1)fb$ and $ufb$, with height $fb$. Write $j=(u+1)d\ge f$ and cut from $(jc,0)$ to $((j-f)c,fb)$. The left trapezoid is the scale-$j$ model triangle on the horizontal and vertical axes with its top scale-$(j-f)$ corner removed. On the right the bases have lengths $ja,(j+e)a$, and the cut and outer side have lengths $fa=ec,eb$ respectively. This is another model triangle of scale $j+e$ with its scale-$j$ corner removed, by extending its two nonparallel sides. Use ordinary grids in both.

Write $T=(Mfb,kfb)$ and $C=(0,kfb)$. The rest of the lower part is the box $[0,p]\times[0,H]$ in chart
$$
 (X,Y)=T+(-bx+cy,-cy).
$$
Cut out its corner $x+y\le en$, with endpoints $U=T+(-ben,0)$ and $V=T+(cen,-cen)$. Form the triangle $UVP$ with
$$
 P=T+(-bc n/e,bc n/e).
$$
The side lengths $UV,UP,VP$ are $fn$ times $a,b,c$ respectively. Use the ordinary triangular grid there. Its part below the level of $T$ is the cut corner. The two remaining regions are as follows.

* In the upper quadrilateral $CUPS$, where $S=(0,tfb)$, require each tile to have its sides $a,c$ along $(-b,c)$ and $(0,c)$ in either order. The side $PS$ can vanish.
* In the lower pentagon $R$ consisting of the box with the corner removed, call a tile red if it has side $b$ parallel to the chart $y$-axis. Require each red tile to have side $a$ parallel to the chart $x$-axis and its $c$ edge parallel to $(a/b,-b/a)$ in the chart. Require **no nonred edge** parallel to that last direction. No other restrictions are imposed inside $R$.

**Theorem.** Under these conditions a filling exists if and only if
$$
 \boxed{dn\ge e,\quad (f\mid k\text{ or }e\mid w),\quad
 a(H-en)\in a\mathbb N_0+b\mathbb N_0+c\mathbb N_0.} \tag{1}
$$
In particular at $t=f$ such a filling for some parameters exists precisely when $V_{\rm band}\le f$ in the [previous counting note](../../round10/arith/alpha.md). Thus the unit alpha records missed there cannot be recovered by those rearrangements. Other cuts, directions or tilings of the entire alpha target remain possible.

## 2. Upper quadrilateral

Use coordinates $(u,q)$ by $(X,Y)=C+(bu,c(q-u))$. The coordinate steps have lengths $a,c$. Put
$$
 L=fM-en,\quad r=\rho/A,\quad D=bM/f=L-A\rho .
$$
The quadrilateral becomes
$$
 0\le u\le q,\qquad q\le\min(L,D+A^2u).
$$
Under $(x',y')=(f(L-q),eu)$ this is precisely Paliy's $H_L$ minus $V_\rho$, with boundary included. Thus §2 is his criterion in these coordinates. We give the direct calculation to make explicit its role together with the separate flux obstruction in §3.

Its two oblique sides lie on $q=u$ and $q=D+A^2u$, meeting their upper endpoints at $u=L,r$ respectively. Here $L-r=bn/e$. By the direction condition the two cell types have sizes $1\times1$ and $1/A\times A$, each split on its positive-slope diagonal.

Each internal diagonal pairs completely. On each maximal connected straight segment of such edges the partitions on both sides use the same length $b$ and thus agree from one end. The outer oblique sides are supporting lines, so these pairings leave just their forced half-cells. On $q=u$ these occupy the halves above the diagonal in successive unit squares. On the other side they occupy the halves below the diagonal of cells starting at $(j/A,D+Aj)$ for $0\le j<\rho$.

Suppose $dn<e$. Then $\rho=e(M-n)-dn>0$. Just below $q=L$, above all lower endpoints strictly below this level, the free horizontal interval between the forced half-cells runs from $r$ to $L-1$. The number $m$ of full cells of width $1/A$ on this interval satisfies $m\equiv-\rho\equiv dn\pmod e$. Thus these cells occupy total width at least $dn/A$.

Every such cell must lie entirely to the left of $u=L-e$. Indeed at a generic abscissa $u>r$ through that cell the available vertical interval after removing the unit half-cell is $[\lceil u\rceil,L]$. Its integral length requires the number of cells of height $A$ to be a multiple of $f$. One such cell therefore requires at least $e$ units of height. Consequently $r+dn/A\le L-e$, impossible since $L-r-dn/A=dn<e$.

Conversely suppose $dn\ge e$. For each $0\le i<\lceil\rho/f\rceil$ take the layer
$$
 L-(i+1)e\le q\le L-ie,\qquad
 B_i=f\left\lceil(\rho-if)/e\right\rceil .
$$
Here $B_0=f(M-n-\lfloor dn/e\rfloor)\le L-e$, and the $B_i$ decrease by at least $f$. Thus $B_i\le L-(i+1)e$. Fill to the left of $u=B_i$ within that layer by the $1/A\times A$ grid anchored at $(0,D)$, taking half-cells at its sloping boundary. The horizontal levels are on this grid since $e=fA$, and $B_i A$ is integral. The sloping boundary, wherever active, is at $u\le(\rho-if)/A\le B_i$. The remaining part of that layer to the right, and any part below all layers, has integral horizontal and vertical cuts and slope-one edge $q=u$. Use the unit grid there. This includes $\rho=0$ by using no layers.

## 3. Lower pentagon

The wall $x=0$ has physical length $a(H-en)$, proving the last necessary condition. For the other one attach the missing corner with its ordinary unit grid. For each oriented polygon sum
$$
 \int \exp\big(2\pi i(bx/a+ey)\big)\,dy
$$
over **vertical** edges only, with the polygon oriented counterclockwise. This quantity is additive even at T-junctions. Every nonred tile contributes zero because a vertical edge of length $a$ or $c$ has chart height $1$ or $f/e$. The corner tiles are nonred and do not have the red diagonal direction, since $a\ne b$. Red tiles pair on their $c$ edges into rectangles by the same equal-edge argument. Their diagonal cannot occur on the outer box. The two vertical edges of each pair cancel because their horizontal separation is $a/b$.

The full box therefore gives
$$
 (\exp(2\pi i bp/a)-1)(\exp(2\pi i eH)-1)=0 .
$$
As $bp/a=bw/e$ and $eH=ekb/f$, coprimality gives the stated disjunction.

For sufficiency if $f\mid k$ simply use the unit grid. Otherwise $e\mid w$ and write $H=en+x_0+\mu+rb/a$ where $\mu=mf/e$, with $x_0,m,r$ nonnegative integers from the wall condition. Fill the top $rb/a$ with red rectangles, since $p b/a$ is integral. Divide the remaining part into columns of width $en$ first, then widths $e$. In local coordinates with each column starting at abscissa zero, write $l$ for its width. Fill as follows.

1. Below $x+y=l$ use the unit grid in all but the first column, whose corner is missing.
2. In $l\le x+y\le l+\mu$ use a parallelogram grid on $(-A,A)$ and $(0,1/A)$, with $l/A$ and $m$ steps starting at $(l,0)$. Split along the differences of these vectors. Their lengths are $a,c$ and the difference has length $b$.
3. Above this sloping band up to $y=l+\mu$ use the unit triangular grid, then unit squares to the common height $en+x_0+\mu$.

These are [Bonfioli's column pieces](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/lean/Erdos634/Draft/ThetaOddECol.lean#L35-L92). Their nonred slants have slope $-1$ or positive slope, as required.

## 4. Unit alpha consequence

Here $0<k<f$, so (1) forces $e\mid w$. We also have $0<M<f$, so $f\nmid eM$. With $s=t-w$, all of Bonfioli's band hypotheses now hold. Conversely the band hypotheses are exactly the geometric inequalities of §1 and (1) in this range. Paliy's optimization therefore gives the assertion. This establishes a limitation on the indicated family of attempts even if the two interiors are rearranged independently.

Run `python3 -B local634/round11/alpha/check.py` at the repository root for finite checks. The program compares the arithmetic thresholds for all tested pairs and checks geometric lengths and areas for the first successful frame of each admitted pair. The universal statement follows from the proof. Developed with OpenAI Codex (GPT-6).
