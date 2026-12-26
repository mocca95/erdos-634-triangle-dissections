# Rate of convergence in class 770

Use the [sequence and density](README.md) for odd multipliers. With $\delta$ denoting that relative density,
$$
 \#\{m\le X:\ m\ {\rm odd},\ 770m^2\in\mathcal S\}
 =\delta X/2+O\!\left(\exp(C_1(\log X)^{1/3})\right) .
$$
Here $X\ge2$ and $C_1$ is an absolute constant. This concerns actual dissections. No abc estimate is needed.

Indeed, [the polylogarithmic error bound](../kernel/remaining.md#2-polylogarithmic-error) reduces the question to the union of odd multiples of $s_n$ with $n$ odd and $z_n>1$. These indices are at least three. For a finite nonempty subset $F$ of them put $M_F=\operatorname{lcm}_{n\in F}s_n$ and $w(F)=\sum_{n\in F}n^2$. We claim
$$
 \log M_F\ge0.4 w(F). \tag{1}
$$
Insert terms in increasing order. When adding $n$, the gcd of $s_n$ with the previous lcm is the lcm of its gcds with the previous terms, by taking valuations. Thus it divides the product of $s_j$ over the proper divisors $j$ of $n$ by strong divisibility. The [height bounds](README.md#5-when-two-records-suffice) give $\log s_j\le\lambda j^2+C-\frac12\log770\le\lambda j^2$, and $\log s_n\ge\lambda n^2/2-4.2$. The increase in the log lcm is therefore at least
$$
 \lambda n^2\left(\tfrac12-\sum_{q\ge3,\ q\ {\rm odd}}q^{-2}\right)-4.2
 \ge0.4 n^2
$$
by $\lambda>3.6$, $n\ge3$ and $\sum_{q\ge3,\ q\ {\rm odd}}q^{-2}=\pi^2/8-1$. This proves (1).

Consequently the inclusion-exclusion series $\sum_F(-1)^{|F|+1}/M_F$ converges absolutely and equals $\delta$ by the finite union limit. For $0<t\le1$,
$$
 \sum_F M_F^{-t}
 \le\prod_{n\ge1}(1+\exp(-0.4tn^2))
 \le\exp(O(t^{-1/2}))
$$
by comparison with a Gaussian integral. The count of odd multiples of $M_F$ differs from $X/(2M_F)$ by at most $\min(1,X/M_F)\le (X/M_F)^t$. For each $X$ only finitely many sets have $M_F\le X$, so inclusion-exclusion gives total error bounded by $X^t\exp(O(t^{-1/2}))$. Taking $t=\min(1,(\log X)^{-2/3})$ suffices. The power of a logarithm lost to the remaining geometric tests is absorbed in this error.

## Why the first candidate resists one known geometric approach

At $m=s_3$ let $a,b$ be the I120 legs in [the table](README.md), so $c=4276794295943443$. We tested the arithmetic needed by [Paliy's I120 strip argument, §§1–4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-20/semiprimes/continuation/counting/inputs/I120_THEOREM.md), which treats another family. It uses a common range $1\le n\le k$ in which $na,nb,nc$ have only their homogeneous side decompositions, together with an upper bound of $k$ sides $c$ in a decomposition of $ba$.

No such $k$ works here. In lowest terms $(a+c)/b=u/v=58686319/11811807$. Thus $ub=v(a+c)$ and purity requires $k<u$. Yet taking $Z=v\lfloor a/u\rfloor=665110497019878$ gives
$$
 ba=Za+(a\bmod u)b+Zc,\qquad a\bmod u=16164186.
$$
This has $Z>u$ copies of $c$. Even if one relaxes the purity requirement on $nb$, the other two fail early as well. Indeed $uc=(u+v)a+vb$ and $(u+2v)a=(u-v)(b+c)$ by the norm and ratio, with $u+2v=82309933<Z$. These are scalar partitions, not placements of tiles. The two simultaneous arithmetic properties cannot support that strip proof here. The question left at $s_3$ is whether the specific $(a,b,c)$ tile can fill the triangle with sides $(bc,bc,b(a+2b))$ when moving the interior banks freely.
