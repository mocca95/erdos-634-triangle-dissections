# Powerful integers in the triangle dissection problem

Tony Montero Canete · 23 December 2026

We study Erdős problem 634 [1]. Write S for the set of positive integers N for which some nondegenerate Euclidean triangle is a union of N congruent closed triangles with disjoint interiors. Reflections and vertices in the interiors of other edges are allowed. Both shapes can vary.

## 1. Main results

Call a positive integer powerful if each prime dividing it occurs at least twice. For example, 200 = 2³·5² is powerful. The convention includes 1.

**Theorem 1.** Every powerful integer belongs to S with the following possible exceptions, where p is prime.

> p³ for p ≡ 19 (mod 24), and (2p)³ for p ≥ 19 with p ≡ 3 (mod 8).

For each of those counts, membership is equivalent to the feasibility of at least one of two explicit dissection problems specified in §5. In particular every powerful integer that is not a cube occurs, and the number of powerful integers up to X outside S is O(X^(1/3)/log X). No lower bound on the number of failures is asserted.

**Theorem 2.** For odd r ≥ 7, put T(r) = 2r + 4 + 4⌈(r−2)/4⌉. Every count 2r·t² with even t ≥ T(r) occurs. Thus T(r) is 3r+3 or 3r+5 according as r is 1 or 3 modulo 4. The complementary parity can behave quite differently.

**Proposition 3 (known results combined).** Let p be prime and k ≥ 1. If k is even, p is 2 or 3, or p ≡ 1 (mod 4), then 2pᵏ belongs to S. In all other cases

> 2pᵏ ∈ S if and only if k ≥ 3 and p ≡ 7 (mod 8).

Also, for every prime p we have 8p ∈ S if and only if p is 2, 3 or 11, or p ≡ 1 (mod 4). In particular 22³ is attained by refining an 88-piece tiling.

**Prior work.** Paliy [2] treated higher powers and many cubes. Arifuddin [3] obtained every cube of composite base apart from the class of twice-prime bases, which his corollary leaves aside. Theorem 2 uses another factorization in his construction. His sufficient bound at 2r is 8r+2. The shorter even tail and its consequence for all powerful numbers are the proposed deductions. At (2p)³m² the earlier bound applies for m ≥ 5 and Theorem 2 reaches m = 2,3,4 as well for primes p ≥ 7.

**Attribution for Proposition 3.** Paliy proved the 8p assertion [11]. Bonfioli treats 2p [12]. For 2pᵏ, odd k, the other negative cases also follow from Paliy’s Theorem A [13], and the positive W case follows from [7, §6, (13)]. We give a joint proof because the same restrictions on products with a prime power will be needed for 8p³. The norm reduction follows [7,13] and the work of Beeson cited there.

The general set S remains unclassified. The deductions depend on the geometric results below, several of which are recent manuscripts. Our computations are checks only.

## 2. Geometric inputs

Membership is preserved by multiplication by a positive square. Subdivide each piece by the parallel grid of the given order. S contains sums of two integer squares, allowing zero, and 3 and 6 times squares. For positive legs x,y, the altitude to the hypotenuse of a right triangle gives two similar triangles with scale ratio x:y. Grids of orders x,y give x²+y² congruent pieces. Joining the centre of an equilateral triangle to the vertices gives three pieces, and bisecting those symmetrically gives six.

**Necessary list.** We use the thirteen-family reduction in Paliy [4, §§1–4 and §6, Theorem D], including its cited classification and rationality results. For N outside the preceding classical set, each dissection gives N = Dt² with t a positive integer. Its row is one of the following. We use necessary conditions only.

For coprime 0 < e < f write b = f²−e², Q = 2f²−e² and P = 3f²−e². The six coefficients are

> W gives Q, beta gives P, theta and double angle each give b, and the other two give bQ and QP.

Double angle also requires f < 2e. For the other seven take coprime positive a,b with c² = a²+ab+b² an integer square. Include both orders of the parameters. The six coefficients are

> ab, b(a+b), b(a+2b), (a+2b)(2a+b), 3(a+2b)(a+b), (2a+b)(a+b).

The last coefficient is ab with c² = a²−ab+b². Here b is local to this second list. The integer scales are essential. In particular the two difference rows use the signed direction and parity conditions of [4], beyond the area equation.

**Additional restrictions.** In W we need te ≥ f and t(f−e) ≥ f for e ≥ 2. The first is input I1 in [5]. Given the first, the second is Bonfioli’s W-gap theorem [6]. Conversely either W or beta gives its stated count at every t ≥ f by [7].

In either difference row a necessary condition is

> t(f−e) ≥ f.     (1)

For double angle this is Bonfioli’s Theorem F [8], including his scale-one remark. For theta we recall Paliy’s deduction [9]. Bonfioli’s base lemma [10] gives nonnegative integers x,y,z with z ≥ f and teb = xef + yb + zf². As b is coprime to f we have te−y = hf for a positive integer h, so xe+zf = hb. Reduction modulo f gives x ≡ h(f−e) (mod f). If h(f−e) < f then x ≥ h(f−e), implying z ≤ h(f−e) < f. Thus h(f−e) ≥ f, and h ≤ te/f < t.

**Constructions and small cases.** Arifuddin’s strip construction [3] gives

> (v²−u²)g² ∈ S whenever 0 < u < v < 2u, gcd(u,v) = 1 and g ≥ v + 2⌈u/(v−u)⌉.     (2)

We use the entries 56, 88 and 184 of Bonfioli’s classification through 200 [8]. Of these only 88 occurs. Its realization uses the triangle of sides 21,55,56 and tile 3,5,7, credited to J. P. Harries. The two negative entries are computer-assisted inputs. We have not rebuilt the external Lean developments.

## 3. The arithmetic obstruction

Fix p > 3 with p ≡ 3 (mod 4) and odd k. For N = 2pᵏ or 8pᵏ, the odd exponent of p excludes a sum of two squares. Since 3 does not divide N, neither of the other classical families is available. Every coefficient in §2 would have to be

> D = hR,   R = pʲ,   j positive and odd,   h ∈ {2,8},

where h = 2 is compulsory for N = 2pᵏ.

**Lemma 4.** For the nine product rows (the last two of the first list and all seven of the second), h = 2 is impossible. If h = 8, necessarily R ∈ {7,11,23}.

**Proof.** The row with the leading factor 3 is impossible. In all other products the two factors are coprime. For bQ and QP use the difference f². For (a+2b)(2a+b) a common prime would have to be 3 and force a ≡ b (mod 3), giving c² ≡ 3 (mod 9). The other cases follow by subtraction. Each factor exceeds one. In either norm equation a side 1 gives no square by consecutive squares, apart from a = b = 1 in the minus equation, which gives D = 1. Hence the two factors are h,R in some order.

For bQ and QP we have b ≥ 3, Q ≥ 7, P ≥ 11. Neither Q nor P can equal 8, since Q = 8 would force f = 2 and then Q = 7. If b = 8 then (e,f) = (1,3) and Q = 17, contrary to R ≡ 3 (mod 4).

For the two products (a+2b)(2a+b) and (2a+b)(a+b) the factors have ratio strictly between 1/2 and 2. Neither factor can be 2, and h = 8 forces 4 < R < 16. The possible R are 7 and 11.

It remains to consider ab with either sign, b(a+b), and b(a+2b). No primitive norm pair has side 2. In fact with side 2 one has c² = (a±1)²+3, forcing |a±1| = 1 and leaving no positive coprime pair. Thus h = 2 is impossible. At h = 8 either one side is 8, or a+b or a+2b equals 8 and R = b < 8, giving only R = 7. With side 8 the norm equation reads

> (c−|a±4|)(c+|a±4|) = 48.

The positive factor pairs of equal parity are (2,24), (4,12), (6,8), giving |a±4| = 11,4,1. With the plus sign the only positive coprime choice is a = 7. The possible other factors are 7,15,23. With the minus sign a is 3,5 or 15 and the other factor is a itself. Imposing R = pʲ proves the lemma.

**Lemma 5.** The beta row is impossible. W is possible only for p ≡ 7 (mod 8) and k ≥ 3.

**Proof.** Even P requires e,f both odd and then P ≡ 2 (mod 8). But 8R ≡ 0 and 2R ≡ 6 (mod 8). In W, even Q forces e even and f odd, so Q ≡ 2 (mod 4) and h = 2. Since p divides Q and cannot divide f, 2 is a quadratic residue modulo p. This gives p ≡ 7 (mod 8) by the supplementary law. For k = 1 the scale would be 1 or 2. The two W inequalities force 2e ≥ f and 2(f−e) ≥ f, hence f = 2e, impossible for odd f.

**Positive W counts.** If p ≡ 7 (mod 8), then 2p = 2f²−e² with 0 < e < f coprime. Indeed the ring of integers ℤ[√2] is norm-Euclidean by rounding the two coefficients (the absolute norm of the error is at most 1/2). Since 2 is a square modulo p, evaluation at a square root gives a kernel ideal of index p. A generator has absolute norm p. Multiplication by 1+√2 if needed makes its norm positive. Choose the overall sign so both embeddings are positive.

Multiply by a power of 3+2√2 to put the first embedding divided by √p between (1+√2)⁻¹ and 1+√2. Conjugate if necessary to put it in [1,1+√2]. Writing the element as f+y√2 gives 0 ≤ y/f ≤ 1/2 by taking the sum and difference of the embeddings. Equality at the lower end would make p a square and equality at the upper end would give p = 2y². Take e = 2y. Coprimality follows from squarefreeness of 2p. Now f < √(2p) < p, so [7] at t = p gives 2p³. Grid refinement gives every larger odd exponent.

**Proof of Proposition 3.** The initial cases follow from classical constructions and the two-squares theorem. Every power of two is a square or twice a square. At p = 3 an odd exponent gives six times a square for 2pᵏ. Otherwise take p > 3, p ≡ 3 (mod 4), and k odd. For 2pᵏ, a difference of squares cannot equal 2R modulo 4. Lemmas 4 and 5 and the W construction finish this case. For 8p the only scales are 1 and 2. A difference of squares forces D = 8p and t = 1, contradicting (1). Lemmas 4 and 5 leave only p = 7,11,23. The entries 56,88,184 quoted in §2 give precisely p = 11.

## 4. Construction and powerful numbers

**Proof of Theorem 2.** In (2) put u = r−2 and v = r+2. They are coprime because both are odd and their difference is four. The condition r > 6 makes v < 2u. We have v²−u² = 8r, so the required scale is g = t/2. Twice the threshold in (2) is exactly T(r). The two expressions follow by reducing r modulo four. In particular (2r)³m² occurs for every m ≥ 2 because then t = 2rm ≥ 4r ≥ T(r).

**Proof of Theorem 1, positive part.** Each powerful N has a unique expression d³m² with d squarefree. Indeed take in d precisely the primes of odd exponent. Each of these exponents is at least three. If d = 1,2,3 or 6 the result is classical.

Suppose m ≥ 2. For odd d ≥ 5 take u = (d−1)/2 and v = (d+1)/2 in (2), as in [3]. Then v²−u² = d and the scale dm exceeds (3d−1)/2. For even d = 2r with r odd, r = 5 is classical by 10 = 1²+3², and r ≥ 7 is covered by Theorem 2.

There remains m = 1. Use Arifuddin’s composite-base corollary [3] unless d is prime or twice a prime. For primes p, the only open possibility in Paliy’s power reduction [2, §3] is p ≡ 19 (mod 24). For d = 2p, the two-squares theorem or the six-piece construction works for p ≡ 1 (mod 4) or p = 3. If p ≡ 7 (mod 8), multiply 2p³ by four using §3. If p = 11 use 8p times p² by Proposition 3. This leaves exactly the stated candidates. The bound follows from the prime counting estimate π(Y) = O(Y/log Y) with Y = X^(1/3).

## 5. Two tests per remaining cube

For each candidate the table specifies a single triple (e,f,t). Put b = f²−e².

| Count | e | f | t |
| --- | --- | --- | --- |
| p³, p ≡ 19 (mod 24) | (p−1)/2 | (p+1)/2 | p |
| 8p³, p ≥ 19, p ≡ 3 (mod 8) | p−2 | p+2 | p |

Membership is equivalent to at least one of the following two targets admitting the indicated tile. Entries are side lengths and each triple may be permuted.

| Family | Target | Tile |
| --- | --- | --- |
| Theta | (tfb, tfb, teb) | (ef, b, f²) |
| Double angle | (teb, teb, tfb) | (e², b, ef) |

For p³ this is Paliy’s reduction [2]. For 8p³ neither classical construction can apply and Lemmas 4 and 5 exclude all but the difference rows. Again the coefficient has to be 8R, with R = p or p³. Scale one fails by (1), so R = p and t = p. Both parameters are odd and the coprime factors (f−e)/2 and (f+e)/2 multiply to 2p. Their ordered splits are (1,2p) and (2,p). The first gives e = 2p−1, f = 2p+1, violating (1) by one. The second gives exactly the displayed pair. Conversely the area ratios for either shape in [4, §§3–4] equal bt², the required count. This finishes the reduction.

For example, 38³ leaves (e,f,t) = (17,21,19), so b = 152. The double-angle construction starts at g = 31 here. The necessary lower bound (1) only forces g ≥ 6. The gap between these bounds is a geometric problem. For 19³ the corresponding pair is (9,10), b = 19. Neither gap has been decided in this work.

## 6. An obstruction allowing multiples of nine

Paliy’s sector [13, Theorem A] assumes 3 does not divide N. We combine his residue table [14] and split-prime test [15] with a restriction on the other factor B. The hypotheses here include primes in the square part.

**Proposition 6.** Suppose N ≡ 6 (mod 8), N is not six times a square, and each odd prime factor of N is 3 or 5 modulo 8. If N belongs to S then 3 divides N, there are at least three distinct odd prime divisors of N and some prime divisor is 11 or 13 modulo 24.

**Proof.** The classical cases are excluded by the hypotheses. In any row N = Dt² the scale is odd and D ≡ 6 (mod 8). Neither a difference of squares nor P has this residue. All rows containing Q are impossible. Indeed Q ≥ 7 is odd or twice an odd number. Any odd prime divisor q of Q would make 2 a square modulo q by coprimality.

For the other rows recall the residue argument of [4, §5]. An even side in a primitive plus or minus norm pair must be divisible by 8. Valuation one gives a nonsquare modulo 4 and valuation two gives 5 modulo 8. For two odd sides the plus norm gives ab ≡ 7 (mod 8), so 8 divides a+b. Substitution leaves only D = 3AB with A = a+2b and B = a+b. In this case 8 divides a, b is odd, A is twice an odd number, B is odd and gcd(A,B) = 1.

The norm gives c² = A²−3AB+3B². No factor 3 divides A, since then the right side is divisible by 3 exactly once. As A > 2, it has an odd prime divisor q. Then 3 is a square modulo q, so q ≡ ±1 (mod 12). The hypothesis modulo 8 gives q ≡ 11 or 13 (mod 24).

Finally B > 1 cannot be a prime power. Otherwise c² ≡ A² (mod B) would imply c ≡ ±A (mod B), since B is an odd prime power and coprime to A. From 0 < c < B < A < 2B one gets c = A−B = b or c = 2B−A = a. Neither holds. Thus B contributes at least two other odd primes, proving the assertion.

In particular 2·3^(2m)·pʲ is impossible for m ≥ 0, j positive odd and p > 3 prime with p ≡ 3 (mod 8). At p = 19, [15, §4] already gives a stronger result. The lower bound of three odd primes in Proposition 6 is sharp since 990 = 2·3²·5·11 occurs [16].

**Corollary 7.** Let k,j be nonnegative integers. For a prime p ≡ 5 (mod 8), the count 2·3ᵏ·pʲ occurs exactly when k or j is even. For a prime p ≡ 19 (mod 24), it occurs exactly when j is even.

**Proof.** An even j gives twice or six times a square. In the first class an even k gives a sum of squares. If both exponents are odd in that class, Proposition 6 applies because N ≡ 6 (mod 8), yet there are only two odd prime factors. For p ≡ 19 (mod 24), odd j and even k were treated just above.

Suppose then p ≡ 19 (mod 24) and k,j odd. We have N ≡ 2 (mod 8). The classical cases and both difference rows are impossible. The argument for Q above still applies. In the P row p divides P, so 3 would be a square modulo p, contrary to p ≡ 7 (mod 12). In the norm rows, substitution of the same side residues as above leaves only b(a+2b), (a+2b)(2a+b), (2a+b)(a+b). In each surviving even product a factor A = a+2b is even, after exchanging the sides if necessary. As above, A has an odd prime divisor other than 3 at which 3 is a square. The only possible prime would be p, a contradiction.

## References and verification

[1] Thomas Bloom, [Erdős problem 634](https://www.erdosproblems.com/634). See also the [tracker](https://erdosproblemaday.com/problem/634) for the existence formulation.

[2] Denis Paliy, [Powers in Erdős Problem 634](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-19/nov19/powers/POWERS.md), §3, 19 November 2026.

[3] Ahraz Arifuddin, [Three directions for the same strip](https://github.com/Foundation-0/incentre-lattices/blob/01df1e4550de07d02b2c9b9880cc0dae9ba8e22d/erdos_634/PROOF.md), theorem and corollary on cubes, 18 December 2026. See [pull request 136](https://github.com/Foundation-0/incentre-lattices/pull/136).

[4] Denis Paliy, [Square-class obstructions and a uniform finite reduction for triangle tilings](https://github.com/DenisUkranian/erdos-634-tilings/blob/732ed993812d36e71bd32a4890e72dccf09dae18/research/uniform-reduction/PROOF.md), §§1–4, 30 September 2026. For rationality see Beeson and Zhang, [arXiv:2604.01314](https://arxiv.org/abs/2604.01314), Theorem 1.2.

[5] Vico Bonfioli, [Tilings of W and T below the threshold scale](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/paper/erdos634_v3W2.tex#L125-L141), imported facts.

[6] Vico Bonfioli, [W-gap theorem](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/paper/erdos634_v6_main.tex#L188-L224), version 6.

[7] Denis Paliy, [W and beta construction](https://github.com/DenisUkranian/erdos-634-tilings/blob/732ed993812d36e71bd32a4890e72dccf09dae18/research/updates-2026-10-10/w-beta/UNRESTRICTED_CONSTRUCTION.md), scales at least f.

[8] Vico Bonfioli, [Congruent dissections of a triangle](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/paper/erdos634_primes_and_N200.tex), the table through 200 and Theorem F with its scale-one remark.

[9] Denis Paliy, [Reducing the W and equal-coefficient cases](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/EXTERNAL.md), threshold lemma, December 2026.

[10] Vico Bonfioli, [ThetaKill.lean](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/lean/Erdos634/Draft/ThetaKill.lean#L119-L147), theta_word and S5WordF.

[11] Denis Paliy, [The 8p criterion](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-11-19/next/global/EIGHT_P.md), 19 November 2026.

[12] Vico Bonfioli, [Twice a prime](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/README.md#L188).

[13] Denis Paliy, [Uniform arithmetic sectors](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/uniform-sectors/PROOF.md#L25-L53), Theorem A, and [square-class saturation](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/square-class-saturation/PROOF.md#L194-L225).

[14] Denis Paliy, [F3 and the global branches](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/docs/f3-global-overlap.md#L80-L101).

[15] Denis Paliy, [F3 with fixed split part](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/arithmetic-continuation/F3_SPLIT_PART_REDUCTION.md), §§2,4.

[16] Denis Paliy, [Nested corners and the 990-piece construction](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/group2-nested-corners/PROOF.md).

**Disclosure.** OpenAI Codex (GPT-6) developed the argument, wrote the manuscript and code, and performed internal checks at the submitter’s request. There is no claim of independent human verification or of a full solution of problem 634.
