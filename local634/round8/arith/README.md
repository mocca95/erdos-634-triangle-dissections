# A sharp large-prime bound and a membership interval for problem 634

Tony Montero Canete · 23 December 2026

A *count* is a positive integer $N$ for which some Euclidean triangle can be dissected into $N$ congruent triangles. We allow reflections and T-junctions. This note gives a partial criterion, including a sharp asymptotic minimum. It does not decide the unrestricted problem.

## 1. Statement

Assume throughout that $N\equiv6\pmod8$ and that some prime $p\equiv19\pmod{24}$ has odd valuation in $N$. Put

$$
 C=\prod_{\substack{q\mid N\\q\equiv3,5\pmod8}}q^{\nu_q(N)},\qquad
 D=\delta C,\quad \delta\in\{1,3,5,7\},\quad \delta\equiv5C\pmod8 ,
$$

where the product uses odd primes. Thus $D$ is the smallest positive multiple of $C$ congruent to 5 modulo 8. Define

$$
 K_p=(p^2+42p+49)/4,\qquad H_p(x)=p(p+2x)(p^2+4px+x^2)/3.
$$

**Theorem.** A count in this domain satisfies at least one of the following alternatives.

1. $N\ge D K_p$ and some prime $7\pmod8$ has odd valuation in $N$.
2. $N\ge H_p(1)>p^4/3$.

Suppose the first alternative fails and $N<2p^4/3$. A count must then have

$$
 N=H_p(v),\qquad v\equiv1\pmod6,\quad v\in\mathbb Z_{>0}. \tag{1}
$$

There is at most one such $v$. If $4v^2\ge p$, (1) is sufficient. In particular **(1) characterizes membership** when the first alternative fails and

$$
 H_p(\sqrt{p}/2)\le N<2p^4/3.
$$

Below that interval (1) still identifies the only shape pair and scale when the first alternative fails. No negative conclusion follows from $4v^2<p$ alone.

**Higher prime powers.** Write $P_*=p^{\nu_p(N)}$. If the first alternative fails and $3N<P_*^4$, the following elementary test is necessary and sufficient for membership. There must exist positive integers $k,A,B$ satisfying

$$
 N=3p^2 k^2 AB,\quad B<A<2B,\quad \gcd(A,B)=1,\quad A^2-3AB+3B^2\text{ a square}. \tag{3}
$$

Thus the range of this exact test grows with the entire prime power. At valuation one it gives an exclusion. For example (3) decides $N=2p^{2s+1}m^2$ for every $s\ge1$ and odd $m$ coprime to $p$ satisfying $6m^2<p^{3(2s+1)}$.

**Sharpness.** For every sufficiently large prime $p\equiv19\pmod{24}$ there are counts in the domain with $N<DK_p$. The least such count is asymptotic to $p^4/3$ as $p\to\infty$ in this progression. This states sharpness for the indicated arithmetic restriction.

**Consequence for odd multipliers.** Every count $2p m^2$ with $m$ positive and odd satisfies

$$
 m^2\ge (p+2)(p^2+4p+1)/6.
$$

Thus $m>p^{3/2}/\sqrt{6}$. In the other parity, [Theorem 2 of the earlier manuscript](../../../paper.md) gives **every even** $m\ge 3p+5$. The sharpness statement above allows additional primes to odd valuation and makes no optimality claim in this fixed square class.

## 2. Reducing the rows

We use [Paliy's necessary lists and residue tables, §§1–5](https://github.com/DenisUkranian/erdos-634-tilings/blob/732ed993812d36e71bd32a4890e72dccf09dae18/research/uniform-reduction/PROOF.md). The family names and the two constructions used below follow [his December reduction](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/README.md). In particular all residual scales $h$ are positive integers. The classical cases are impossible by the residue modulo eight and the odd valuation of $p$. As $N$ is twice an odd number, $h$ is odd and $N/h^2\equiv6\pmod8$.

For coprime integers $0<e<f$ put $B=f^2-e^2$, $Q=2f^2-e^2$, $P=3f^2-e^2$. The group-one coefficients are $B,Q,P,BQ,QP$, with $B$ appearing for theta and also for double angle, which Paliy lists separately. Neither $B$ nor $P$ has residue 6. The prime $p$ must divide the coefficient, yet cannot divide $Q$ or $P$ because neither 2 nor 3 is a quadratic residue modulo $p$ and $e,f$ are coprime. This leaves only the alpha row $BQ$.

For that row, direct reduction modulo 8 gives $f$ odd and $e\equiv2\pmod4$, so $B\equiv5$ and $Q\equiv6\pmod8$. Each odd prime dividing $Q$ has 2 as a quadratic residue, hence is 1 or 7 modulo 8. Since $Q/2\equiv3\pmod4$, a prime $7\pmod8$ occurs to odd valuation. It retains odd valuation in $N$ because $\gcd(B,Q)=1$. Also $C\mid Bh^2$ and $Bh^2\equiv5\pmod8$, whence $Bh^2\ge D$.

Now $p\mid B$ and $B/p\equiv7\pmod8$, so $B\ge7p$. As $p$ divides $f-e$ or $f+e$, either $f+e=p$ and $f-e\ge7$, or $f+e\ge3p$ when it is a larger odd multiple, or $f>p$. Thus $f\ge(p+7)/2$ in all cases. It follows that $Q=f^2+B\ge K_p$. This proves the first alternative for every alpha realization.

Among the seven norm rows the same residue table leaves only F3,

$$
 N=3h^2(a+2b)(a+b),\qquad c^2=a^2+ab+b^2,\qquad a,b>0,\quad \gcd(a,b)=1.
$$

Here $a$ is divisible by 8 and $b$ is odd. Indeed an even side in a primitive plus norm is divisible by 8 by reduction modulo 4 and 8, and for two odd sides $ab\equiv7\pmod8$ forces $8\mid a+b$. As $c^2\equiv3b^2\pmod{a+2b}$, the prime $p$ can divide only $a+b$ of these two factors.

## 3. The lower bound and the exact interval

Use the coprime numerator and denominator $u,v$ of $(a+c)/b$. The elementary [staircase parametrization](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-20/semiprimes/staircase/SHARP_STAIRCASE.md) holds also when $a<b$. Indeed $c>b$ gives $u>v$, and substitution into the norm gives

$$
 g=\gcd(3,u-v),\qquad (a,b,c)=\frac1g(u^2-v^2,\ v(2u+v),\ u^2+uv+v^2).
$$

The first two numerators have gcd $g$ since $v$ is coprime to $u^2-v^2$ and reducing $4(u^2-v^2)$ modulo $2u+v$ gives $-3v^2$. Both $u,v$ are odd by the side parities. Write $W=u+2v$. Then

$$
 N=\frac{3h^2}{g^2}uW(W^2-3v^2),\qquad p\mid uW. \tag{2}
$$

If $p\mid W$, then $W\ge gp$ because $g\mid W$. As $u>W/3$ and $v<W/3$, (2) gives $N>2p^4/3$. If $p\mid u$, we have $W>u$ and $W^2-3v^2=u^2+4uv+v^2>u^2$, giving $N>3h^2u^4/g^2$. Below $2p^4/3$ we must have $u=p$, $g=3$ and $h=1$. Hence $v$ is odd and congruent to $p$ modulo 3, giving (1). The polynomial is strictly increasing on $x\ge0$, and $3H_p(1)/p^4=1+6/p+9/p^2+2/p^3<2$ for $p\ge19$. Thus all F3 counts in the domain satisfy the second alternative.

For sufficiency in the stated interval, (1) with $N<2p^4/3$ forces $v<p/6$ by the linear term in $3H_p(v)/p^4$. Thus $u=p>6v$, the pair is coprime and $a>b$. The [unit staircase](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-20/semiprimes/staircase/STAIRCASE.md) with its [proved range](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-20/semiprimes/staircase/SHARP_STAIRCASE.md) applies when $p\le4v^2$, since $v\equiv1\pmod3$. It gives F2 at unit scale. The [standard F3 attachment](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/F2.md) adds $(a+2b)^2$ tiles, yielding $3(a+2b)(a+b)=N$, with target sides $c^2,c(a+2b),3b(a+b)$. This proves the assertions including the odd-multiplier corollary, where the only odd prime of odd valuation is $p$.

### The larger interval at higher valuation

Suppose $N$ is a count, the first alternative fails and $3N<P_*^4$. Only F3 is left. If $p\nmid h$, then $P_*\mid uW$ by (2) and $p\nmid a+2b$. Since $u$ and $W$ are coprime at odd primes, $P_*$ divides one of them. The estimates above with $P_*$ in place of $p$ give $3N>P_*^4$ in either case. Hence $h=pk$, giving (3) with $A=a+2b$ and $B=a+b$.

Conversely set $a=2B-A$ and $b=A-B$. These are positive coprime integers by (3), and $a^2+ab+b^2=A^2-3AB+3B^2$. By [Paliy's theorem for both F3 orientations at every scale at least three](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/F2.md), the scale $pk\ge19$ suffices for this pair. Thus (3) produces a dissection. The condition in the example follows on cancelling $p^{2s+1}$ from $3N<P_*^4$, and no prime $7\pmod8$ has odd valuation there.

For instance, take any of the unit F3 instances from the exact interval above with $N<DK_p$. Multiplication by $p^2$ preserves that inequality as $D$ also scales by $p^2$. The new count satisfies $3Np^2<(p^3)^4$, so (3) includes positive examples at arbitrarily large prime bases. This argument uses the scale theorem also when the unit arithmetic candidate has no known construction.

## 4. Sharpness throughout the prime progression

Fix a small $0<\eta<1/20$. For every sufficiently large $p$ choose

$$
 (1+\eta)p<W=9^i25^j<(1+2\eta)p,\qquad i\ge1,\quad j\ge0.
$$

Indeed $\log_9 25$ is irrational by unique factorization. A finite initial segment of its nonnegative multiples is dense enough modulo one to hit the projection of every open interval of length $\log_9((1+2\eta)/(1+\eta))$. To see this, by pigeonholing take a positive multiple within a nonzero distance $s$ of an integer smaller than that length. Its first $\lfloor1/s\rfloor+1$ multiples starting at zero have gaps at most $s$. Thus $j$ can be bounded independently of $p$, leaving a positive integer $i$ for large $p$.

Take $v=(W-p)/2$. It is odd since $W\equiv1\pmod4$ and has residue 1 modulo 3. For large $p$ we have $4v^2\ge p$ because $v>\eta p/2$. Put $N=H_p(v)$, so $3N/p^4<1+6\eta+9\eta^2+2\eta^3<2$. The staircase and attachment give a tiling as above. The even side $a$ is divisible by 8 and $b$ is odd, so $N\equiv6\pmod8$. Since $0<v<p$ and $p\nmid W$, the exponent of $p$ in $N$ equals one.

We have $pW\mid C$ because $N=pW(a+2b)$ and all primes in $pW$ are 3 or 5 modulo 8. Now $pW\equiv3\pmod8$ and $D\equiv5\pmod8$, so $D/(pW)\equiv7\pmod8$. Hence $DK_p\ge7pWK_p>2p^4/3$, excluding the alpha alternative. Letting $\eta$ tend to zero proves the claimed asymptotic by the lower bound. No uniform assertion is made for the smallest $v$ outside the staircase range.

## 5. A further obstruction in the square class of $2p$

For positive odd $m$ the count $N=2pm^2$ actually satisfies
$$
 N\ge H_p(43).
$$
Indeed the alpha alternative fails. In F3, $A=a+2b$ is coprime to $3p(a+b)$, since $3\mid A$ would imply $a\equiv b\pmod3$ and $c^2\equiv3\pmod9$. Thus $A=2x^2$ and $3(a+b)=py^2$ for positive integers $x,y$. The case $g=1$ is impossible since it would give $3\nmid W$ and $A=W^2-3v^2\equiv1\pmod3$. Hence $g=3$, $uW=py^2$, $3\mid W$ and $3\nmid u$. As $u,W$ are coprime odd integers, $9\mid W$.

If $p\mid W$, then $W\ge9p$ and (2) gives $N>2W^4/27\ge486p^4>H_p(43)$ for $p\ge19$. Otherwise $u=p\mu^2$ and $W=9\nu^2$, with $\mu,\nu$ odd and $3\nmid\mu$. Consequently
$$
 v=(9\nu^2-p\mu^2)/2\equiv7\pmod{12},\qquad 2x^2=27\nu^4-v^2.
$$
Here $\gcd(v,\nu)=1$. The candidates 7 and 31 for $v$ would each require 6 to be a quadratic residue modulo that prime. It is a nonresidue in both cases. The candidate 19 would require $2x^2\equiv2\nu^4-1\pmod5$, impossible. Thus $v\ge43$ and $N=h^2 H_u(v)\ge H_p(43)$.

For an example in the exact interval with this square class, take $p=132331$, $v=1915$. Then $4v^2\ge p$, $v\equiv1\pmod6$ and
$$
 H_p(v)=111286054754109497862=2p\cdot20505699^2<2p^4/3.
$$
Thus the odd-multiplier range includes positive cases. The number 43 in the obstruction is only a lower bound.

## 6. Checks and limitations

Run `python3 -B local634/round8/arith/check.py` from the repository root. It tests the two row inequalities directly on bounded parameter boxes, checks the staircase loads in examples, and verifies the arithmetic exclusion of the alpha row there. For example $p=67$, $W=81$, $v=7$ gives $N=11\,602\,926$. The finite checks do not certify the imported classification or prove the asymptotic. The obstruction in the residual thin range is geometric. At $p=19$, $v=1$ the only remaining instance for $N=58\,254$ is the F3 target for $(120,13,127)$. The arithmetic test leaves its feasibility open.

OpenAI Codex (GPT-6) developed this deduction and wrote the checks. The geometric inputs are prior results, including recent AI-assisted manuscripts. No independent human verification is claimed.
