# The two fractional left gaps at height 171

Take $d=17.1$ or $36.1$ in the long-bottom orientation at height 171. Write $B=(b,171)$, $U=(b,1881)$, $b=1501+d$. We prove that the maximal horizontal line of tile edges containing the bottom of the trapezoid continues strictly to the right of $B$. We then exclude $d=36.1$.

## A cut to the base if there is no extension on the right

Reflect the bottom bank as in [the ninth row](seam.md). Its breakpoints now have integral first coordinates. Without a right extension in the original coordinates the bank has length 1501 or 1520, since the added length on the left belongs to $S=\langle 19,90,100\rangle$ and does not exceed 36.1. The bank contains at most one 19. Reduction modulo ten excludes 1501. At length 1520 the counts must be eight 90s and eight 100s, since $9a+10c=152$ implies $a\equiv8\pmod {10}$ and $a\le16$. Thus some change of letter supplies the [straight diagonal to the base](seam.md).

Return to the original coordinates. Write $D=(b-r,171)$ for the change, where $r$ is a multiple of ten. The foot of its diagonal is $F=(b-r+963.9,0)$ and $FD$ has vector $900w^3$. Indeed reflection changes the first coordinate at height $y$ to $3249-0.9y-x$.

## Area on the right

The gap from $U$ to $YO$ is 38 or 19 respectively. Use the [short cuts](../round4/cuts.md) at these integral-height points. At each step take an immediate strict drop if available. Otherwise follow the straddling outward 90 down by an **integral** offset $l$, $0<l<90$, and take the horizontal 19 there. Both banks on the whole maximal wall have integral lengths from a common end, proving integrality. Write $x,y$ for the first and second offsets respectively, with zero for an immediate step or a missing second step.

Consider the chain $F,D,B,U$, along this cut to $YO$, down to $Y$ and back to $F$. As in the short cuts, the signed area in tile units must agree modulo two with the total weight divided by 29. An immediate tilted strict step $-100z^2$ may be replaced for the arithmetic by a horizontal 19 followed by a shift of 90 along $w$. The triangle changes the area by one and the weight by 29 up to signs. The extra shift in turn changes the area by an even number, since each remaining drop contributes $2\cdot19\cdot90/1710=2$, and the weight change cancels with the exterior adjustment. Thus compare only horizontal drops.

At $r=x=y=0$ the determinant sums divided by 1710 are $-9247/5$ and $-9038/5$, respectively, for the two values of $d$. The weight in both cases is $-5220$, obtained by adding the contributions $-900,-1710,19m,-1881,b+963.9-3249$ with $m=2,1$ respectively. Increasing $r$ changes the area by $-r/5$ and leaves weight unchanged. Shifting down by $l$ with $j$ drops still to make adds $jl/45$ to this signed area: the cut runs in the direction of increasing $x+0.9y$, each drop covering length 19 in that coordinate. The weight does not change. The two necessary congruences are therefore
$$
 2x+y\equiv63\pmod {90}\qquad(d=17.1),\qquad
 x\equiv72\pmod {90}\qquad(d=36.1).
$$

## The left comparison when $d=17.1$

Here $L=(17.1,171)$ has normalized gap $17.1$ from $XO$. By reflection of the [right-cut list](../round4/drop.md), the strict options are $-19w$ or $90w^2$. The computation includes the single gap $17.1$. If neither is available, a vertical outward edge straddles $L$. Every outward edge of this wall is a 100, since both slants must be strict. Its lower endpoint supplies the step $-19w$. Slide to this lower endpoint by the integer offset $s$ with $0<s<100$ or put $s=0$ for an immediate step.

Use the whole chain starting at $X$, going to $Y$, up to the end of the right cut, backwards to $U$, down to $B$, left to $L$, along the left cut and back on $XO$. At zero offsets with horizontal drops on the right and $-19w$ on the left the area and weight are $11248/5$ and $5510$. The alternative left step changes the area by one and the weight by 29 up to sign, since the endpoints on $XO$ differ by 100. Using the offsets, the parity condition becomes
$$
 11248/5-(2x+y)/45-s/50\equiv0\pmod2.
$$
The last coefficient is $2\cdot17.1/1710$. The sign is negative since the leftward drop loses height $s$.

Substituting the right-side congruence gives $s\equiv10\pmod {100}$. But a straddler with $s=10$ would put the common lower end of its maximal vertical wall either 10 or 110 below $L$, since a further 100 does not fit. Neither distance is in $S$, contrary to the inward bank starting at the breakpoint $L$.

## The upper comparison when $d=36.1$

Here $x=72$, giving an outward 90 on the wall at gap 19 from height 1809 to 1899. Its consecutive upward continuation has at least nine such edges including this one. Indeed if it ends after $j$ edges, the opposite partition from $U$ up to the common end needs $90j-72\in S$, impossible for $1\le j\le8$.

The lower tips on $YO$ thus give eight consecutive exterior 90s starting at height 1809. As in [the apex calculation](apex.md), the $\alpha$ fillers are forced since the wrong order of the lengths would cross $YO$. At height 1809 there is also a horizontal ray to the left, so the suffix of length 1801 requires ten 100s as well. This is impossible since $90a+19b'+100c=1801$ forces $b'\equiv9\pmod {10}$, whereas $8\cdot90+9\cdot19+10\cdot100>1801$.

## Consequence

This proves the right extension in both cases. For $d=36.1$ the remaining gap at $U$ is 19. The [vertical argument](vertical.md) needs only the right extension, the side $BU$ of length 1710 and the allowed strict steps. Here these are $H=19$ and $A'=-100z^2$ by the short cuts, so the argument applies without any vertical strict steps. It excludes $w$ at $U$. A horizontal drop would reach $YO$ at height 1881, impossible by [the apex argument](apex.md). A tilt must have a clockwise true corner because $-z$ is present, and that corner must be $\alpha$ since $\beta$ gives $w$. Its endpoint is on $YO$ and has the ray $w$, contradicting [the finite-side lemma](fan.md). With no strict ray the projection argument would force $w$ at $U$ as well. This excludes $d=36.1$.
