# A strong divisibility sequence for dissections in square class 770

Tony Montero Canete · 26 December 2026

Let $d=770=2\cdot5\cdot7\cdot11$. We consider all **odd** positive integers $m$. Which $dm^2$ are numbers of congruent triangular pieces in a dissection of a triangle? Reflections and T-junctions are allowed. The following results do not use abc.

## 1. Statement

On the elliptic curve
$$
 E:\ Y^2=X(X^2-3dX+3d^2)
$$
take $P=(484,20812)$. For every $n\ge1$ put
$$
 z_n=X(nP)/d=A_n/B_n,\qquad
 s_n=\sqrt{A_nB_n/d},\qquad H_n=\max(A_n,B_n),
$$
using lowest positive terms. These are positive integer $s_n$, with $s_1=1$, and
$$
 \gcd(s_i,s_j)=s_{\gcd(i,j)},\qquad s_n\equiv n\bmod2. \tag{1}
$$

Form the following list for the input $m$. Include each odd $n\ge3$ such that $s_n\mid m$ and $z_n>1$. One need only test $n^2\le\log m$ with natural logarithms, or use the bit length of $m$ instead. For each index abbreviate $A=A_n,B=B_n$.

| List | Result for $770m^2$ |
|---|---|
| Empty | Impossible |
| At least two indices | Attainable |
| Only one, $1<z_n<3/2$ | Attainable |
| Only one, $3/2<z_n<2$ | Exactly the F4 problem with $(a,b)=(A-B,2B-A)$ at scale $m/s_n$ |
| Only one, $z_n>2$ | Exactly the I120 problem with $(a,b)=(A-2B,B)$ at scale $m/s_n$ |

The last two rows are positive whenever the scale is at least $3(\lfloor\max(a,b)/\min(a,b)\rfloor+2)$. They leave one fixed shape pair each at smaller scales. No geometric obstruction at these smaller scales is claimed.

In particular **every odd $m<112233488256123$ is excluded**. At that endpoint, the one remaining case is I120 with
$$
 a=3304565253164512,\quad b=1525901731742115,\quad h=1.
$$
Every odd multiple of this multiplier by a factor at least 12 works. Section 6 gives infinite sequences with distinct, pairwise coprime odd multipliers both for existence and for nonexistence, and a narrow interval for the density.

The antecedents are [Paliy's general arithmetic test][tails], his [elliptic method for odd F3 multipliers][odd] and [earlier divisibility work in class 38][minimal]. We use I120 and F4 together, a particular rank-one group, and a comparison of the scale provided by two different records to the scale needed for construction. We have not made an exhaustive search for priority.

## 2. Isolating two rows at every odd multiplier

Use [the elementary reduction in §2](../kernel/README.md#2-arithmetic-inputs-and-test), independent of any last-exception bound. The factor 7 excludes the classical cases here and 5 rules out W, beta and F2. We have $N\equiv2\bmod16$, excluding F3. The other scalene row is impossible as neither 2 nor 3 is a square modulo 5.

In alpha write $D=(f^2-e^2)Q$, $Q=2f^2-e^2$. The residue forces $4\mid e$ and $f$ odd. Then $Q/2\equiv1\bmod8$. Each odd prime dividing $Q$ splits for 2 since $e,f$ are coprime. Also $Q$ is coprime to $f^2-e^2$. As $D=770s^2$, the squarefree kernel of $Q/2$ is 1 or 7, and its residue leaves only 1. But $5\mid f^2-e^2$ implies $Q\equiv f^2\not\equiv0\bmod5$, incompatible with twice a square.

Thus all possible primitive records are precisely
$$
 A>B>0,\quad\gcd(A,B)=1,\quad c^2=A^2-3AB+3B^2,\quad AB=ds^2,\qquad s\mid m. \tag{2}
$$
Indeed $A>2B$ gives I120 via the table, with target sides $h(bc,bc,b(a+2b))$. For $B<A<2B$ the table gives F4 with target $h(ac,b(2a+b),c(a+b))$. Both use the tile $(a,b,c)$ with $c^2=a^2+ab+b^2$ and $h=m/s$. Equality $A=2B$ gives $AB=2$, impossible, and $2A=3B$ would give equal legs in the plus norm. In $1<A/B<3/2$ we have $a<b$ and [Paliy's unit F4 construction][f4] works. The [general transfers][tails] give the claimed larger scales in both rows.

For the arithmetic parametrization allow also $0<A<B$ temporarily. Then $X=dA/B$ is a rational square by $AB=ds^2$, and $Y=d\sqrt X\,c/B$ gives a point of $E$. Conversely for a point with nonzero square $X$, put $X/d=A/B$ in lowest terms. Then $AB/d$ is a rational square, and $AB=ds^2$ for an integer $s$ by squarefreeness. Also $YB/(d\sqrt X)$ squares to $A^2-3AB+3B^2$, hence is integral.

## 3. Determining the rational points

Here are details and a [short exact certificate](check.py). Use the usual descent with a rational point of order two, see [Silverman, The Arithmetic of Elliptic Curves, X.4.9][sil] and [this description of the homogeneous spaces][iso]. For a curve $Y^2=X(X^2+aX+b)$ the descent homomorphism sends an ordinary point to the square class of $X$, the origin to 1 and $(0,0)$ to the class of $b$. Its image has signed squarefree representatives $u\mid b$ satisfying
$$
 w^2=u l^4+a l^2 k^2+(b/u) k^4
$$
for relatively prime integers $l,k$. This follows also by writing $X=u(l/k)^2$ for ordinary points and using the equation. For the two distinguished points permit a zero coordinate. The partner has parameters $(-2a,a^2-4b)$. The product of the two image sizes is $2^{r+2}$, where $r$ is the rank. Indeed the maps have kernels the images of the dual isogenies. Their composition as isogenies is doubling and the nontrivial point of the partner kernel is not an image of rational 2-torsion since $E$ has only one rational point of order two.

Trial division uses only $2,3,5,7,11$. On $E$ all $u$ are positive. At each modulus in the table keep $u$ if the right hand side is a square residue with one variable a unit. Scale that variable to 1, which changes a square by a fourth power. These are **necessary** tests.

| $(a,b)$ | Start | 128 | 243 | 125 | 343 | 1331 | Final list |
|---|---:|---:|---:|---:|---:|---:|---|
| $(-2310,1778700)$ | 32 | 8 | 4 | 2 | 2 | 2 | $1,3$ |
| $(4620,-1778700)$ | 64 | 32 | 16 | 8 | 4 | 4 | $-66,-3,1,22$ |

Thus $r\le1$. In particular every point lies either in the square class 1 or in its translate by $T=(0,0)$, whose class is 3.

**Height and generation.** Use $z=X/d$ and $\lambda(Q)=\lim_{k\to\infty}4^{-k}h(z(2^k Q))$ with $h$ logarithmic projective height. By [canonical height theory, VIII.9][sil] this is twice the canonical height, since scaling $X$ changes height by a bounded amount. Put $C=\log(144)/3$. We have
$$
 |\lambda(Q)-h(z(Q))|\le C . \tag{3}
$$
Indeed the doubling formula at $z=A/B$ gives the numerator and denominator
$$
 (A^2-3B^2)^2,\qquad 4AB(A^2-3AB+3B^2).
$$
Their gcd divides 36. A prime $p>3$ dividing both would require $A^2\equiv3B^2$ and $A\equiv2B$, impossible. At 3 the numerator has valuation at most 2, and at 2 the only even case has $A,B$ odd and valuation 2 in the numerator. The maximum is at most $12H^4$, $H=\max(A,B)$, and at least $H^4/4$. For $A\le B$ the numerator suffices. For $A>B$ write $t=B/A$ and use the numerator for $t\le1/4$, otherwise the denominator since $1-3t+3t^2\ge1/4$. Telescoping proves (3), including $O,T$ by inspection.

Any point outside $O,T$ can be translated by $T$ if needed to have square $X$, preserving height $\lambda$. Its translated $H$ is at least $\sqrt{770}$ by (2) without the order restriction. Thus $\lambda\ge\frac12\log770-C>0$, proving that the only torsion is $O,T$. In particular $P$ has infinite order, so the rank is one. Now $\lambda(P)\le\log35+C<4(\frac12\log770-C)$, ruling out divisibility of $P$ modulo torsion by any integer at least two. Consequently the points with nonzero square $X$ are exactly $\pm nP$, $n\ge1$.

## 4. Strong divisibility

For each prime $p$ and $k\ge1$, the subgroup of points at the origin of formal parameter valuation at least $k$ consists of $O$ and the points with $v_p(X)\le-2k$. This is the usual formal group filtration on an integral Weierstrass equation, valid also at bad primes. See [Silverman, IV and VII.2][sil]. The parameter $-X/Y$ has valuation $-v_p(X)/2$ when $v_p(X)<0$. Add to this subgroup its translate by $T$, obtaining a subgroup since $2T=O$.

For $Q=nP$ the two coordinates to test are $dA_n/B_n$ and $3dB_n/A_n$ by the addition law. For $p\ne3$ their valuations, in either order, are
$$
 -2v_p(s_n),\quad 2v_p(d)+2v_p(s_n).
$$
For $p=3$, $3\nmid A_n$ since otherwise the equation for $c^2$ would have valuation one. Thus the valuations are $-2v_3(s_n)$ and $1+2v_3(s_n)$. So $p^k\mid s_n$ holds exactly when $nP$ belongs to that subgroup. Its inverse image in the integer indices is a subgroup of $\mathbb Z$. Membership of both $i$ and $j$ is equivalent to membership of their gcd, proving (1) at all primes. Since $z_1=22/35$ and $z_2=10182481/5694920$, we have $s_1=1$ and $2\mid s_2$. The subgroup for divisibility by 2 is therefore exactly $2\mathbb Z$.

## 5. When two records suffice

The value of $z_2$ and (3) give
$$
 \lambda=\lambda(P)\ge (\log10182481-C)/4>3.6.
$$
Hence for $n\ge3$,
$$
 \log s_n\ge\tfrac12(\lambda n^2-C-\log d)>1.8n^2-4.2>n^2,
$$
proving the finite search limit.

Suppose two entries $i<j$ occur. Write $g=\gcd(i,j)$. The scale at the smaller index is at least $s_j/s_g$ by (1). From $\sqrt{H_n/d}\le s_n\le H_n/\sqrt d$ and (3),
$$
 \log \frac{s_j}{s_g\sqrt{H_i}}
 \ge \left(\frac{j^2-i^2}{2}-g^2\right)\lambda-2C>\log18 ,
$$
since $j\ge i+2g$ by oddness. For either tile let $M=\max(a,b)$ and $l=\min(a,b)$. The positive integer product
$$
 (2c-2M-l)(2c+2M+l)=3l^2
$$
gives $3l^2>4M$, hence $M/l<\sqrt M\le\sqrt{H_i}$. Thus the available scale exceeds $3(\lfloor M/l\rfloor+2)$. This proves the table. In fact the estimate only requires that $i$ be eligible and $s_j$ divide $m$ for some $j>i$.

## 6. Consequences and the unresolved unit targets

The exact initial records are
$$
 (s_3,A_3,B_3)=(112233488256123,6356368716648742,1525901731742115),
 \qquad s_5=1037207964447886478712789733676464068887395.
$$
The lower bound of §5 puts all indices from 5 on above $s_3$. Thus the first candidate is as stated. At index 3 we have $2<a/b<3$, giving the sufficient scale 12.

At an odd prime index $p$, the multiplier $m=s_p$ cannot have any eligible index other than $p$. In fact $s_i\mid s_p$ forces $s_i=s_{\gcd(i,p)}$. If $p\nmid i$ this is 1, and for $i>p$ divisible by $p$ the strict growth along multiples follows from the estimate of §5. Thus $z_p<1$ proves impossibility and $1<z_p<3/2$ proves existence. For example $p=7$ and $p=23$ give these respective outcomes. Both happen infinitely often. The cubic has only one real root, so $E(\mathbb R)$ is a circle group and $P$ gives an irrational rotation. By [Vinogradov's theorem on prime multiples][vin] the $pP$ are equidistributed on this circle. Every open interval of positive $z$ has a nonempty open preimage. This also supplies infinitely many distinct single-candidate unit problems of **each** of the two remaining types. Different primes give coprime multipliers by (1). This uniqueness concerns arithmetic records, not geometric arrangements.

**Density among odd multipliers.** Put $U$ equal to the union of odd multiples of $s_n$ for odd $n$ with $z_n>1$. The density relative to odd integers exists since each finite union is periodic and the upper relative density of the remaining union is at most $2\sum 1/s_n$ over the tail, by counting multiples up to any bound. The true spectrum has the same relative density $\delta$. For each finite union only finitely many of its members can fail, by the scale construction, and then one passes to the limit. The calculation is effective for the density itself. Indices 7 and 9 both have $z_n<1$, so by (1) and the tail bound,
$$
 0\le \delta-\left(\frac1{s_3}+\frac1{s_5}-\frac1{s_3s_5}\right)
 \le \sum_{n\ge11}\exp(4.2-1.8 n^2)<10^{-92}.
$$
The sharper factor one in this sum follows by taking finite unions first and then passing to the limit. The computation of the density does not decide the small scales, even at the first positive candidate.

[check.py](check.py) reproduces the finite descent and sample records. Its further gcd and scale tests through index 51 are regression checks. The universal statements use the proofs above.

[tails]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/square-class-tails.md
[odd]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/f3-odd-multipliers.md
[minimal]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/infinite-minimal-multipliers.md
[f4]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/group2-f4/PROOF.md
[sil]: https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf
[iso]: https://arxiv.org/pdf/1109.2207#page=6
[vin]: https://arxiv.org/abs/1702.07365
