# Distinct counts reached beyond the earlier unit bound

The [direct F3 construction](README.md) reaches an explicit infinite sequence of counts. In each, the necessary lists isolate the same primitive shapes and scale as the construction. This prevents a different row or a larger integer scale from giving these counts via an easier arithmetic witness.

Take the prime and integer pairs
$$
 p\equiv19\pmod{24},\qquad v\equiv1,7\pmod{24},\qquad
 4v^2<p\le 8v^2-2v+1,\qquad v>0 .
$$
Define $N=H_p(v)=p(p+2v)(p^2+4pv+v^2)/3$.

**Proposition.** These pairs give distinct counts. Every realization has the F3 shape pair with $u=p$, the specified $v$, and $h=1$. The number of these counts up to $X$ is asymptotic to
$$
 \frac{3^{3/8}}{36}\left(\frac12-\frac1{\sqrt8}\right)
 \frac{X^{3/8}}{\log X}.
$$
The uniqueness statement concerns the primitive arithmetic data up to similarity, not the disposition of individual tiles.

**Proof.** We have $v<\sqrt p/2$, so $p>6v$, $\gcd(p,v)=1$ and $g=3$. The norm parameters in the construction give $a>b$ and $3(a+b)(a+2b)=N$. The direct threshold applies while the earlier unit bound $p\le4v^2$ fails. Reduction of $3N$ modulo 16 gives 10 for odd $p\equiv3\pmod8$ and $v\equiv\pm1\pmod8$. Thus $N\equiv14\pmod{16}$. The prime $p$ has valuation one, since the two other factors reduce to $2v,v^2$ modulo $p$.

By [Paliy's F3 isolation theorem, §1](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/f3-global-overlap.md), every realization must be F3. Moreover,
$$
 3N/p^4=1+6v/p+9(v/p)^2+2(v/p)^3
 <1+3/\sqrt p+9/(4p)+1/(4p^{3/2})<2
$$
since $p\ge19$. The F3 analysis in [round eight, §3](../../round8/arith/README.md) therefore forces $u=p$, $g=3$, $h=1$, and the unique $v$ by strict monotonicity of $H_p$. That analysis of the F3 row itself is independent of the test used to exclude the alpha row. If two pairs gave equal counts, applying this to the construction for the second pair would identify its parameters with the first.

At fixed $p$ the interval for $v$ runs from $(1+\sqrt{8p-7})/8$ inclusive to $\sqrt p/2$ exclusive. Its two residue classes contribute
$$
 \frac{\sqrt p}{12}\left(\frac12-\frac1{\sqrt8}\right)+O(1)
$$
pairs. Write $Y=(3X)^{1/4}$. Uniformly for these pairs we have $(3N)^{1/4}=p+O(\sqrt p)$ and $(3N)^{1/4}>p$. Replacing $N\le X$ by $p\le Y$ thus affects $O(\sqrt Y)$ possible prime bases, costing $O(Y)$ pairs. By the prime number theorem in the fixed progression $19\pmod{24}$ and partial summation,
$$
 \sum_{p\le Y,\ p\equiv19\bmod24}\sqrt p
 \sim \frac{2}{3\varphi(24)}\frac{Y^{3/2}}{\log Y}
 =\frac{Y^{3/2}}{12\log Y}.
$$
Combining these estimates gives the result. The estimate counts precisely this sequence and gives no asymptotic for the full set in problem 634.
