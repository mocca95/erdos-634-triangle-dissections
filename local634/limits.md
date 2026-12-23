# What sort of recurrence could give all the counts?

Let S be the triangle counts and A those congruent to 2 modulo 4. We give two restrictions on possible formulas. They apply to the actual question with no conjecture on small scales.

**Proposition.** No sequence of complex numbers supported exactly on S is P-recursive. In particular no univariate D-finite generating function has exactly that support. Nor can any fixed finite-dimensional linear representation of the base-k digits over a field have exactly that support, for any base k ≥ 2. These statements allow arbitrary weights on the nonzero terms in the first assertion. They do not rule out nonlinear recurrences, arithmetic criteria with divisors or recurrences with growing state spaces.

Only two bounds on the counting function A(X) are required. They also follow from the much stronger [three-term estimates by Paliy](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/SPECTRUM.md). Here is a shorter route for these two bounds. It uses the [thirteen necessary coefficient rows](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/uniform-reduction/PROOF.md) including the geometric inputs there.

1. A(X) = o(X).
2. For every ε > 0, A(X) is at least a positive constant times X^(1−ε) for all sufficiently large X.

For the first bound, the difference coefficients f²−e² times a square cannot be 2 modulo 4. For sums of two squares and either of (2f²−e²)t² and (3f²−e²)t², there is a fixed progression of primes that cannot occur to valuation one in the given family. For the first take primes 3 modulo 4, for the second 3 modulo 8, for the third 5 modulo 12. This follows by reduction modulo the prime and the quadratic residue laws. The set left by avoiding valuation one at every prime in that progression has upper density at most the product over any finite set of those primes of 1−1/p+1/p² by the Chinese remainder theorem. The products tend to zero by the divergence of the sum of reciprocal primes in a reduced arithmetic progression. Three and six times squares are sparse.

For completeness the nine product rows are sparse even without restricting the residue. Write Y for an upper bound on the unscaled coefficient. For the two products involving Q = 2f²−e², both products are at least f³(f−e), since Q ≥ f² and f²−e² ≥ f(f−e). The number of pairs is at most the sum over f of min(f,Y/f³), which is O(√Y) by splitting at the fourth root of Y. For either primitive norm c² = a² ± ab+b² the seven products are at least ab. Assume for this estimate that a ≤ b and count both orders. Since

    (2c−2b∓a)(2c+2b±a) = 3a²,

the number of b for each a is at most the divisor count of 3a². Summing over a ≤ √Y gives O_ε(Y^(1/2+ε)) by the elementary divisor bound. Taking any fixed ε > 0 and summing over residual scales t with Y = X/t² proves an O_ε(X^(1/2+ε)) estimate for all products. This gives the first bound.

For the second bound take x,y odd positive and at most √(X/2). Every x²+y² belongs to A. There are at least a constant times X such pairs and the number of representations per integer is at most four times its divisor count. This proves the claimed lower bound.

Suppose a sequence c_n has exactly support S and a nonzero homogeneous linear recurrence with polynomial coefficients for all large n. Outside finitely many indices its leading and trailing nonzero coefficients do not vanish. If the order is h, each of c_(4n+2), c_(4n+6), ..., c_(4n+2+4h) is therefore a linear combination of h successive terms starting at c_(4n+2), with coefficients rational functions of n. Linear dependence over the field of rational functions gives such a recurrence for the subsequence as well. After the last singular index, a string of zeros of length equal to its order forces the whole subsequent tail to vanish. The first bound implies arbitrarily long zero runs and the second ensures infinitely many nonzero terms. This is a contradiction.

Suppose a base-k word w with a nonzero first digit is tested by a fixed scalar product u M_w v over a field, using one matrix per digit and multiplying in word order. Encode the residue modulo four by a four-state deterministic automaton. Taking tensor products with its matrices and initial and final vectors restricts the support to A. This works over every field since each word gives exactly one run. Let d be the resulting dimension.

For every legitimate prefix w, representing a positive integer a, some continuation gives a member of A. Indeed the interval [a k^r,(a+1)k^r) contains twice an odd square for all sufficiently large r. The span of M_z v for words z of length at most l must stabilize by l = d−1, since equality at two successive stages implies invariance under all the matrices and the initial span is nonzero. Thus some continuation of length at most d−1 works for every prefix. Distinct m-digit prefixes give distinct accepted integers by extending them this way. Consequently A(k^(m+d−1)) ≥ (k−1)k^(m−1), contradicting the first bound. In particular S is not automatic in any base.

These restrictions explain why one cannot compress the word recurrence into a fixed linear recurrence of the kind above. They do not imply that the current exponential cost is necessary.

## A quantitative obstruction even at a finite cutoff

Fix a base k ≥ 2. At each digit length d, allow arbitrary matrices over any field, varying with the digit position and even with d. For each d-digit word with no leading zero, multiply a row, those digit matrices in order, and a column. Assume the answer is nonzero exactly for members of S. The maximum width of the intermediate spaces is at least

    k^((1/4−o(1))d).

Equivalently, for each fixed η > 0 the width exceeds k^((1/4−η)d) for all sufficiently large d. The same lower bound holds for the number of states at a cut of a nondeterministic one-pass digit automaton.

**Proof.** Write X = k^d. Take a fixed 0 < ε < 1/4 and P = X^(1/4−ε). Let B be the union of the nine product families including all their square multiples ≤ X. We just proved |B| ≤ X^(1/2+o(1)). By the prime number theorem in arithmetic progressions there are P^(1−o(1)) primes p in [P,2P] congruent to 19 modulo 24. Each element of B has O_ε(1) such prime factors. Thus we can choose such a p, coprime to k, dividing at most X^(1/2+o(1))/P members of B.

Take all distinct values N = 2p²(a²+b²) with a odd and b even in the interval [0.39√X/p,0.41√X/p]. Each is a sum of two squares, is 2 modulo 4 and belongs to [0.60X,0.70X]. The divisor bound for representations gives at least X^(1−o(1))/p² distinct N. Delete every N for which N+4pl lies in B for some integer l with 1 ≤ |l| ≤ p. This deletes at most 2p·X^(1/2+o(1))/P values, negligible since ε is fixed.

Let T = k^r be the largest power of k not exceeding p². For each of the remaining N form the suffix y = N mod T in [0,T), including leading zeros in the suffix. For a fixed suffix there are at most 1+X/(p²T) such integers by the Chinese remainder theorem. As p⁴ = o(X), we obtain at least T·X^(−o(1)) distinct suffixes. Keep one N per suffix and take a largest subcollection with identical y modulo 4p. There are at least p·X^(−o(1)) members.

Write the chosen numbers as N_i = T x_i+y_i. All words with prefix x_i and suffix y_j have d digits, since their values differ from N_i by at most T. If i ≠ j, then y_j−y_i = 4pl with 0 < |l| < p. Consequently the mixed word is still 2 modulo 4 and has p-adic valuation one. It avoids B by deletion. Neither difference row can apply. As p is 19 modulo 24, all three of −1, 2 and 3 are nonsquares modulo p. This excludes the two-squares family and both single norms. The other classical forms fail at the same valuation. The mixed integer is therefore outside S.

The matrix of answers on these prefixes and suffixes is diagonal with nonzero diagonal. Its rank cannot exceed the width at the cut after d−r digits, over any field. For a nondeterministic test choose an accepting path for every diagonal. Two paths sharing a state at the cut would splice to accept a mixed word. The bound follows since ε can be chosen arbitrarily small. This is a lower bound for these specified models, with no inference about general decision time.
