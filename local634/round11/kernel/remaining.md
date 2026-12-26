# How many I120 and F4 tests can survive together?

We continue the [arithmetic reduction](README.md) with $N=dm^2$, $d$ squarefree. There are two further bounds.

1. For **each** $N$ in the nonsaturated case, the number of I120 and F4 records missed by the general scale bound in §5 there is $O(9^{\omega(d)})$, independently of $m$. If the curve $E_d$ below has rank at most one, at most **one** such record survives for **any** $N$ in this nonsaturated case.
2. For **every** fixed $d$ the number of multipliers $m\le X$ where Paliy's arithmetic test differs from actual existence is $O_d((1+\log X)^{C_d})$ for some finite $C_d$. No bound uniform in $d$ on this exponent is intended. This improves the [subpower error in the earlier arithmetic reduction][fixed]. Neither result requires effective abc.

The first assertion counts records at one input. Unlike [the theorem for $6\bmod8$](shapes.md), it does not bound the number of shapes over all multipliers by the same quantity.

## 1. Common divisors and distances

Work on
$$
 E_d:\quad Y^2=X(X^2-3dX+3d^2),\qquad z=X/d.
$$
This is a twist of the fixed curve at $d=1$ via $(z,Y/(d\sqrt d))$. Each record has $z=A/B>1$, $AB=ds^2$, $s\mid m$, in the notation of [§3](README.md). It corresponds to the two signs of one point with nonzero square $X$, and the converse holds when $z>1$ and $s(Q)\mid m$, excluding the impossible boundary $z=2$. This is the [same elementary parametrization as for 770](../class770/README.md#2-isolating-two-rows-at-every-odd-multiplier). For any point with nonzero square $X$ allow $0<z<1$ too and put $s(Q)=\sqrt{AB/d}$ in reduced coordinates.

If $Q,R$ represent distinct records then
$$
 \gcd(s(Q),s(R))\mid s(Q\pm R). \tag{1}
$$
Indeed square $X$ together with the origin is a subgroup by [2-isogeny descent][sil], and $(0,0)$ maps to the class 3. Neither sum nor difference is the origin. As in [the formal group argument](../class770/README.md#4-strong-divisibility), $p^k\mid s$ is a subgroup condition. For clarity at $p=3$, $3\nmid A$ since $3\mid A$ would give valuation one in $c^2$. Thus $v_3(dA/B)=-2v_3(s)$ even when $3\mid d$, and the translate by $(0,0)$ has coordinate of positive valuation. At other primes the same pair of valuations as in that proof applies.

Use twice the canonical height $\lambda$ and write $C=\log(144)/3$. The [duplication computation](../class770/README.md#3-determining-the-rational-points) is independent of $d$, so
$$
 |\lambda(Q)-\log H|\le C,\qquad H=\max(A,B).
$$
A nonzero point with square $X$ has $H\ge\sqrt d$. The rank is at most $2\omega(d)+O(1)$ by [the subgroup and quotient argument](shapes.md#3-bounding-the-number-of-cosets), since $(0,0)$ is rational. For the packing argument it suffices to project to the free part with its canonical inner product.

Measure sizes relative to $L=\log(m\sqrt d)=\tfrac12\log N$. For each missed record put $M=\max(a,b)$, $l=\min(a,b)$, $u=\log h$, $v=\lambda(Q)$. All additive $O(1)$ terms below are absolute. We have
$$
 3l^2=(2c-2M-l)(2c+2M+l)>4M,
 \quad H=A\le3M,\quad B\ge l>\tfrac23\sqrt H.
$$
Indeed the first factor is a positive integer. Thus $AB\ge(2/3)H^{3/2}$. The general scale test missed the record, so $h<9\sqrt H$ by $M/l<\sqrt M$. As $\sqrt{AB}=e^{L-u}$ and $A\ge B$,
$$
 L-u\le\log H\le\tfrac43(L-u)+O(1),\qquad u\le\tfrac12\log H+O(1).
$$
It follows that
$$
 u\le\tfrac25 L+O(1),\qquad
 \tfrac23 L-O(1)\le v\le\tfrac43 L+O(1).
$$
For two distinct records indexed by $i,j$, (1) gives
$$
 \lambda(Q_i\pm Q_j)\ \ge\ L-u_i-u_j-O(1)
 \ \ge\ \max\left(\tfrac15 L,\ \tfrac34(v_i+v_j)-L\right)-O(1). \tag{2}
$$
In fact the gcd is at least $m/(h_i h_j)$, and $H(Q_i\pm Q_j)\ge\sqrt d\,s(Q_i\pm Q_j)$. In rank at most one, choose signs on the same ray of the free part with norm $\sqrt\lambda$. For large $L$ this is impossible since
$$
 \sqrt{4/3}-\sqrt{2/3}<\sqrt{1/5}.
$$
This gives the asserted uniqueness with an absolute threshold on $N$.

**A cap bound in higher rank.** The maximum in (2) is at least $(v_i+v_j)/8$ by taking a convex combination with weights $5/6,1/6$. For large $L$ group the lengths squared $v$ into intervals of ratio $1.01$ between $L/2$ and $2L$. There are a bounded number of intervals. Within one interval the unit vectors along the points have pairwise inner products at most
$$
 \tfrac78\,\frac{v_i+v_j}{2\sqrt{v_iv_j}}+O(1/L)<0.88 .
$$
Here we used the difference in (2). In an $r$-dimensional real space, $r\ge2$, any spherical cap of directions having inner product at least $\sqrt{0.881}$ with its axis contains at most 1001 of these vectors. After projecting off the axis they have norms at most one and pairwise inner products at most $-0.001$, so apply nonnegativity to the squared norm of their sum.

A uniform random axis captures any fixed vector with probability at least a constant times $(0.118)^{r/2}$. Indeed integrate the coordinate density proportional to $(1-x^2)^{(r-3)/2}$ from $\sqrt{0.881}$ to $\sqrt{0.882}$, with normalizing integral over $[-1,1]$ at most $\pi$ (handle $r=2$ directly). Taking expectations bounds the number per interval by $O((1/0.118)^{r/2})$. Since $1/0.118<9$ and $r\le2\omega(d)+O(1)$, this gives the first assertion. Bounded $L$ means only finitely many inputs.

**Removing the size condition in rank one.** Suppose some I or J record occurs in the nonsaturated case. Then $d\equiv2\bmod8$ and $d\ge42$ by checking $2,10,18,26,34$. Thus $\lambda\ge\frac12\log d-C>0$ on all nonidentity points of the square subgroup. This subgroup has no nontrivial torsion, so in rank at most one it must be cyclic with a generator $P$.

For each nonzero multiple of $P$, $AB=ds^2$ is even and $3\nmid A$. Thus the fraction in the duplication formula is already reduced, since the numerator is odd and prime to 3. Its denominator is divisible by 8. This implies $s(2Q)$ is even, so all candidate indices are odd and $s(P)$ is odd by the subgroup condition. Consequently $A B\equiv2\bmod8$ at $P$. The only coprime pairs $1\le A,B\le16$ with this residue and $A^2-3AB+3B^2$ square are $(2,1),(2,5)$, by the [256 tests](check.py). Neither has the required kernel. Hence $H(P)\ge17$. Since the duplication formula before reduction has maximum at least $H^4/4$,
$$
 \lambda(P)\ge\log17-\tfrac14(\log4+C)>(\log18+2C)/3.
$$
This last inequality can also be checked by raising the positive bases to clear the rational exponents.

For $s_n=s(nP)$ the subgroup condition gives strong divisibility exactly as in [class 770](../class770/README.md#4-strong-divisibility). For two records with odd indices $i<j$, let $g=\gcd(i,j)$. By [the same height comparison](../class770/README.md#5-when-two-records-suffice),
$$
 \log \frac{s_j}{s_g\sqrt{H(iP)}}\ge
 ((j^2-i^2)/2-g^2)\lambda(P)-2C\ge3\lambda(P)-2C>\log18,
$$
since $j\ge i+2g$. Thus $h_i\ge s_j/s_g>18\sqrt{H(iP)}$ suffices for the general scale construction. This rules out two simultaneous misses at any size.

## 2. Polylogarithmic error

For fixed $d$ the cases accepted by saturation cost finitely many possible exceptions. In the nonsaturated cases A and F also cost only finitely many by the effective bounds. S always works. For I and J the rational points have $\lambda\ll_d 1+\log X$ when $m\le X$. In a fixed Mordell–Weil basis of the free part their integer coordinates are $O_d(\sqrt{1+\log X})$ by positive definiteness. Thus there are at most $O_d((1+\log X)^{r/2})$ possible points including torsion translates.

For each there are only polynomially many in $1+\log X$ missed scales. Here are the details of the approximation input. Use [David and Hirata-Kohno, Linear forms in elliptic logarithms](https://doi.org/10.1515/CRELLE.2009.018), in the [form stated in Yap, Theorem 5.1](https://arxiv.org/pdf/2302.01562#page=21). For a fixed finite set of elliptic logarithms of algebraic points on a fixed algebraic elliptic curve, an integer linear form in them with nonzero value with coefficients bounded by $B\ge2$ has absolute value $\gg B^{-C'}$ for a fixed $C'$. The field degree and all point parameters in that theorem are fixed. One may use a fixed short Weierstrass model and periods for its algebraic invariants.

Take the logarithms of the basis, rational torsion points, and points lying over $z=1,2$ and infinity. Omit zero logarithms for the origin and include both half-periods, logarithms of algebraic 2-torsion points. The distance in the complex torus to one of these target points is the absolute value of a linear form after subtracting periods. The required period coefficients are bounded by a constant times one plus the maximum basis coefficient, by using a fixed fundamental domain. None of the indicated differences for actual candidate points is zero. Thus their distances are bounded below by a negative power of $1+\log X$. On the compact curve the function $z$ has a pole of order two at infinity and $z-j$ has only simple zeros over $j=1,2$. Hence
$$
 \max(z,|z-1|^{-1},|z-2|^{-1})\ll_d(1+\log X)^{C''}.
$$
The ratio of the two legs is $z-2$ in I and $(z-1)/(2-z)$ in J. Both the ratio and its reciprocal obey a polynomial bound of this kind. The general construction therefore leaves at most a polynomial in $1+\log X$ scales per point, as required.

For an alternative independent of abc, use the same logarithm argument on [the fixed twists for A and F](shapes.md#2-the-two-fixed-curves). The functions $e/f$ and $v/u$ have degree two. Distances from 0 and 1 are bounded below by a negative power of one plus the log height of the parameter, allowing zeros of order two as well. This follows by the same argument with the algebraic fibers of 0 and 1, omitting exact coincidences. Yet a missed A record requires $e\le2$ or $(f-e)^3\le10 f^2$, and a missed F record requires $u>2v^2$. Either case forces bounded parameter height for fixed $d$. With finitely many primitive parameters the scale constructions leave only finitely many scales. This proves the claimed finiteness by a second route. This version of the argument makes no claim to a computable basis uniform in $d$.

[fixed]: https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/FIXED.md
[sil]: https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf
