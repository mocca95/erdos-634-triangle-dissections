# How often the alpha gap has no alternative record

Here is the proof of [Theorem 2](README.md). Work throughout with counts congruent to 6 modulo 16. Use exactly the candidate rows and positive constructions in §1 of that note. We prove that apart from $O(X^{5/11-1/200})$ records, each unit alpha record missed by the two specified tests is the **only possible record** at its count, even allowing all other integral scales. Thus the main term in this geometric question cannot be eliminated by switching to another row or another set of parameters.

## 1. Counting the unit records

This step adapts [Paliy's count of alpha triples, §§2–3](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/ALPHA_COUNTS.md) to a residue restriction. Fix coprime $0<e<f$, put $d=f-e$, $b=f^2-e^2$, $n=\lceil e/d\rceil$. For the [notch and band tests](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/THETA_FRAME.md) the two bounds are
$$
 \begin{aligned}
 U&=f\lceil en/b\rceil+\max(\lceil fn/e\rceil,n+\lceil en/f\rceil),\\
 V&=M+\lceil jf/e\rceil,\quad M=m+\mathbf1_{f\mid m},\quad
 m=\max(\lceil fn/e\rceil,e+n),\\
 j&=\begin{cases}
 \lceil he/d\rceil & n=2h,\\
 \lceil(h+1)e/d\rceil-h & n=2h+1.
 \end{cases}
 \end{aligned}
$$
The alpha record at scale one is missed precisely when $f<\min(U,V)$. We always have $U>f$. Its count
$$
 N=(f^2-e^2)(2f^2-e^2)=d(2e+d)(e^2+4ed+2d^2)
$$
is $6\bmod16$ exactly when $e\equiv2\bmod4$ and $d$ is odd, by reduction modulo 16.

For $d\ge e$ and $e\ge3$ we have $n=j=1$, and $q=\lceil f/e\rceil$ satisfies $q\le f/2$ and $q\le d-1$ since $d(e-1)\ge2e$. Hence $V=\max(q,e+1)+q\le f$. The exceptional $e\le2$ here cost $O(X^{1/4})$ pairs. For $d<e$ put $z=e/d$. We have $\lceil fn/e\rceil=n+\lceil n/z\rceil\le n+2\le n+e$, and $j=z^2/2+O(z)$ by the two formulas. Consequently
$$
 V=e+\frac{e^2}{2d^2}+O(e/d).
$$
Factoring $e^2-2d^3$ shows that the test $V>f$ differs from $e>\sqrt2\,d^{3/2}$ only within distance $O(d)$ of this boundary. Also
$$
 2de^3\le N=2de^3+9d^2e^2+8d^3e+2d^4\le 2d(e+2d)^3 .
$$
Thus the upper cutoff is within $O(d)$ of $H d^{-1/3}$ for $H=(X/2)^{1/3}$, in the sense that any discrepancy in testing $N\le X$ lies in that strip. Only $d\ll X^{2/11}$ need be considered in either range for $d<e$.

For odd $d$, the weight for integers $e$ coprime to $d$ and $2\bmod4$ in an interval is $\varphi(d)/(4d)$ times its length with error $O(\tau(d))$ by Möbius inversion. Put $D_0=2^{-5/11}X^{2/11}$ where the two main boundaries meet. Summing the strip widths and divisor errors, we obtain
$$
 \sum_{\substack{d\le D_0\\ d\ {\rm odd}}}
 \frac{\varphi(d)}{4d}(H d^{-1/3}-\sqrt2\, d^{3/2})+O(X^{4/11}).
$$
The weight has partial sums $y/(6\zeta(2))+O(\log(2y))$ through $y\ge1$, by summing $\sum_{m\mid d}\mu(m)/m$ over odd $d$ and using $\prod_{p>2}(1-p^{-2})=4/(3\zeta(2))$. Partial summation replaces the sum by the integral of the bracket from 0 to $D_0$ times this mean, at cost $O(H\log(2X))$. The integral is $(3/2-2/5)H D_0^{2/3}$. Thus the number of records is
$$
 \frac{11}{60\zeta(2)}\,2^{-7/11}X^{5/11}+O(X^{4/11}).
 \tag{1}
$$

## 2. Isolating these records

Set $T=X^{3/11+1/300}$, $D_1=cX^{2/11}$ for a sufficiently large absolute constant $c$, and $J=X^{3/100}$.

First discard unit records from (1) with $f>T$ or $d\ge e$. The second condition costs $O(X^{1/4})$. In fact the **entire** list of alpha records with $f>T$ and arbitrary scale $h$ has size
$$
 \ll \sum_{h\ge1}\sum_{f>T}\frac X{h^2 f^3}\ll X/T^2=X^{5/11-1/150}
$$
by $N\ge h^2 d f^3$. All other quartic rows have height $\ll X^{1/4}$. The retained unit records satisfy $e\le T,d\le D_1$.

We may discard any retained unit records with square part of $N$ exceeding $J$. To see the cost, recall that the three factors of $N$ have pairwise gcds at most two and are coprime to one another in this residue class. Thus one of them must be divisible by $k^2$ with $k>R=J^{1/3}=X^{1/100}$. For $d$ this costs $O(TD_1/R)$ by summing $\lfloor D_1/k^2\rfloor$. For $2e+d$, fixing $d$ and summing up to $k\ll\sqrt T$ costs $O(D_1(T/R+\sqrt T))$. For $e^2+4ed+2d^2$, use the slope lattices from [§4](README.md). The argument applies since the completed square is $(e+2d)^2-2d^2$. A rectangle of sides $T,D_1$ contains $O((1+T/k)(1+D_1/k))$ points per lattice by separation. The total is bounded by
$$
 \ll \sum_{R<k\ll T} k^{1/10}(1+T/k)(1+D_1/k)
 \ll TD_1 R^{-9/10}+T^{11/10}.
$$
Each cost is $O(X^{5/11-1/200})$. The portion of the retained list admitting a classical value $6h^2$ now has $h\le J$ and hence $N\le6J^2$, costing $O(J)$ unit records by the primitive count in §2 of the main proof.

Every competing quartic record has scale $h\le J$ since $h^2\mid N$. For competitors of height $\le T$ apply the smooth quartic argument of §4 there, equating the unit alpha quartic to $h^2$ times the competitor quartic. Each fixed $h$ and row choice, including the two possible F denominators, costs $O(T^{3/2}(\log(2T))^4)$ nonidentical pairs. The argument on the lines is unchanged. The resulting total
$$
 O(J T^{3/2}(\log(2T))^4)=O(X^{5/11-1/200})
$$
also controls collisions **among** retained unit records. After removing all these coincidences, each retained record has a different integer value. Thus competitors of height $>T$ can now affect at most the $O(X/T^2)$ further integers bounded at the start of this section.

Combining with (1) proves Theorem 2. For the last assertion of that theorem, a count missed by all constructions that does not involve one of the isolated records can add at most the error just bounded, plus $O(X^{3/7}+X^{3/8})$ from the higher alpha scales and F3 misses respectively. Conversely each isolated record is missed by the specified constructions. This gives the same leading term for the gap as claimed.
