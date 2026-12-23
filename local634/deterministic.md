# Nearly all the digits must be retained by a deterministic one-pass test

Let $S$ denote the possible triangle counts. Fix a positional base $k\ge 2$, put $X=k^d$, and consider just the canonical $d$-digit inputs. We require an exact deterministic test that reads the digits once, in order from most to least significant. The transitions may depend arbitrarily on $d$ and on the position.

**Theorem.** Immediately before the last $\lceil11\log_k\log X\rceil$ digits the test needs at least
$$
\gg_k X/(\log X)^{11}
$$
distinct states. In particular it must retain at least $d\log_2 k-O_k(\log d)$ bits in the worst case. The bound is for this model only. The proof uses the necessary coefficient rows for triangle tilings and the classical two-square construction.

## Distinguishing prefixes

Let $H=k^{\lceil11\log_k\log X\rceil}$, and consider the intervals $I_a=[aH,(a+1)H)$ contained in $[0.6X,0.8X]$. They share one fixed length for their base-$k$ prefixes. Call $E$ the union of the nine product families in [Paliy's necessary list](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/uniform-reduction/PROOF.md). By the elementary estimate in [limits.md](limits.md), $|E\cap[1,X]|\ll X^{2/3}$, so deleting every interval meeting $E$ costs $o(X/H)$ intervals. For every integer $n$ in a remaining interval we have
$$
n\equiv 2\pmod4,\qquad v_p(n)=1\text{ for some prime }p\equiv19\pmod{24}
\quad\Longrightarrow\quad n\notin S.
$$
Indeed $-1,2,3$ are then all nonsquares modulo $p$, excluding sums of two squares, W and beta coefficients times squares. The same valuation excludes three and six times squares. A difference of squares times a square is never two modulo four.

Take all primes $p\equiv19\pmod{24}$ below $20\log X$ not dividing $k$. Their product exceeds $X$ for large $X$ by the prime number theorem in the fixed progression. For each of these primes and each unit $u\bmod p^2$, fix one pair of odd residues $c=(c_1,c_2)\bmod 2p^2$ such that $c_1^2+c_2^2\equiv u\pmod{p^2}$. These exist because modulo $p$ two translates of the set of squares, one reflected, intersect by cardinality. A nonzero coordinate can be adjusted by a multiple of $p$ to lift the representation, and parity follows by the Chinese remainder theorem.

We show below that, apart from $o(X/H)$ more intervals, each of these $O((\log X)^3)$ chosen pairs occurs as $(x,y)$ with $x^2+y^2\in I_a$. For any two of the surviving prefixes $a\ne b$, choose a prime from the list missing $(a-b)H$ and use the pair for $u=(a-b)H+p\bmod p^2$. The value $x^2+y^2=aH+s$ belongs to $S$ and $0\le s<H$. But $bH+s$ has valuation one at $p$ and is two modulo four once $4\mid(a-b)H$. To ensure this last requirement in odd bases, retain a largest class of prefixes modulo four before distinguishing them. This costs a factor of at most four. The common suffix $s$ separates the two prefixes. All retained prefixes therefore reach different states.

## A short-interval lattice estimate

Write $R=\sqrt X$, $t=H/(100R)$. Uniformly for $1\le m\ll (\log X)^2$ and $c\in\mathbb Z^2$, the fraction of these intervals containing no squared norm of $c+m\mathbb Z^2$ is
$$
\ll \frac{m^2(\log X)^3}{H}.
$$
Summing over the chosen pairs with $m=2p^2$ costs $O((\log X)^{10}/H)=o(1)$ as required.

Take a fixed nonnegative smooth function $\phi$ supported in $(-1,1)$ of positive integral. Put
$$
F_r(v)=\phi((|v|-r)/t),\qquad
D(r)=\sum_{v\in c+m\mathbb Z^2} F_r(v)-m^{-2}\int_{\mathbb R^2}F_r(v)\,dv .
$$
For $R/2<r<R$ the integral is comparable to $H$. If an interval is empty, the sum is zero whenever $r^2$ lies in its middle half. These radii occupy length $\gg H/R$ per empty interval. It suffices to show
$$
\frac1R\int_{R/2}^R |D(r)|^2\,dr\ll \frac{H}{m^2}(\log X)^3 . \tag{1}
$$

Use the Fourier convention $e(u)=\exp(2\pi i u)$, with the negative sign in the transform. Poisson summation gives
$$
D(r)=\frac1{m^2}\sum_{n\in\mathbb Z^2\setminus\{0\}}
 e(n\cdot c/m)\widehat F_r(n/m).
$$
For $\nu=|n|/m$, the Fourier transform of the disk of radius $s$ at this frequency is $sJ_1(2\pi s\nu)/\nu$, by polar coordinates and the [Bessel derivative identity](https://dlmf.nist.gov/10.6.E6). We have
$$
F_r(v)=-\int\phi'(u)\mathbf1_{|v|\le r+tu}\,du .
$$
The [fixed-order Bessel expansion](https://dlmf.nist.gov/10.17.E3) gives for $s\asymp R$
$$
\frac{s}{\nu}J_1(2\pi s\nu)
=\sqrt{s}\,\nu^{-3/2}\sum_{\pm} C_\pm e(\pm s\nu)
+O(R^{-1/2}\nu^{-5/2}).
$$
Here $R\nu\ge R/m\to\infty$. Insert this in the disk integral, replace $\sqrt{r+tu}$ by $\sqrt r$, and integrate by parts once on $\phi'$. The main terms in $\widehat F_r(n/m)$ have the form
$$
t\sqrt r\,\nu^{-1/2} e(\pm r\nu)\Psi_\pm(t\nu),
$$
where $\Psi_\pm$ are fixed rapidly decreasing functions. For any fixed $A$ the total error per frequency is
$$
\ll R^{-1/2}\nu^{-5/2}+tR^{-1/2}\nu^{-3/2}(1+t\nu)^{-A}.
$$
The second term follows by integration by parts on the amplitude difference, whose derivatives of every fixed order are $O(tR^{-1/2})$ on the support. Summing absolutely with weight $m^{-2}$ costs $O(\sqrt{m/R}+\sqrt{t/R})$ for $A\ge 2$, negligible in (1).

Group each sign's main terms by $q=|n|^2$ and then by dyadic blocks $L\le\sqrt q<2L$. After factoring out $\sqrt{r/R}$ the coefficient at frequency $\sqrt q/m$ is bounded by
$$
\ll_A t\sqrt R\, m^{-3/2} q^{-1/4}(1+tL/m)^{-A}\tau(q).
$$
We used $r_2(q)\le4\tau(q)$. Since $\tau(q)^2\le\tau_4(q)$ prime by prime, summing over ordered factor quadruples gives $\sum_{q\le Y}\tau(q)^2\ll Y\log^3(2Y)$. Thus the squared coefficient sum on the block is
$$
\ll_A Rt^2m^{-3}L(1+tL/m)^{-2A}\log^3(2L).
$$
The frequencies are separated by at least $1/(4mL)$. Their mean square on $[R/2,R]$ is bounded by this sum times $O(1+mL/R)$. Indeed majorize the interval by a fixed nonnegative smooth cutoff in $r/R$, expand the square and sum the resulting kernel $O((1+R|\nu-\nu'|)^{-2})$ by rows.

Finally sum the block norms by the triangle inequality. Below $L=m/t$ the factors $1+mL/R$ are bounded since $m^2/(Rt)\ll1$, and the square roots grow geometrically up to the logarithm. Above $m/t$, taking $A=4$ absorbs the extra factor and the logarithm. The full squared norm is $O(Rt\,m^{-2}\log^3 X)$, proving (1).
