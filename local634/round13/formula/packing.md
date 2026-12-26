# Evaluating the rule by a fixed arithmetic expression

Tony Montero Canete · [Statement and numerical rule](README.md)

Here are substitution formulas for $F,I$. They use no recursion on $n$. The goal is to specify the integer expressions compactly, **not** to recommend evaluating them literally. Even a single bit for every candidate number takes $2^{18n}$ bits. The [small arithmetic tests](packing.py) illustrate the substitutions.

## 1. Which sums will be packed?

Use Boolean formulas on index variables, with bounded counting. For instance "the number of positions before $i$ with property $U$" means $\#j\, [j<i]\,[U(j)]$, where brackets denote 0 or 1. A quantified variable ranges over a polynomial-size interval starting at zero. Use the same length $L$ for every such interval, restricting by comparisons. One extra coordinate $t$ ranges over $0,\ldots,T-1$, $T=2^{18n}$, and is accessed **only at individual bit positions**. All ordinary variables, counts and values computed separately for each $t$ are polynomially bounded. Use distinct coordinates for bound variables, even when shadowing a name. The four types are four copies of the expression.

For precision the following details specify how to read §2 of the rule as a fixed formula of this kind.

1. Round and square balances are differences of two prefix counts. The matching test uses two balances and a universal comparison between positions. An open round position is active at $i$ if its position is smaller and its mate at least $i$. Use the largest active position, or the extra symbol for none, to give the node. Its depth is the number of active positions. Ancestors are tested by containment. The assignment of extra digits to nodes and to white positions uses the count of earlier qualifying positions. A position's index inside its node uses an earlier-position count as well. Any requested value of a function defined by a relation can be read by testing for a position satisfying that relation. When a value is missing the corresponding requirement fails.
2. The relation $\sigma\alpha$ uses one intermediate position. For sites use equality or its first through eighty-third powers, and explicitly require return in the first through eighty-fourth. These are **constant** lists of compositions. Use the least position of each site as representative. For any record, all three angle counts use counting over positions. Sums over several sites can use the union of their position sets. For total balance one may count the records with each of $s=1,2$ and use the known $n$ copies of each label.
3. At a white node use either comparison of cyclic indices or two ordinary intervals split at the wrap. For a reversal use the opposite order. Thus each bank, or prefix of a bank, is described by the node, its two marks and the cut position. Its three label counts are single counts. An equality or forbidden row is indexed by a fixed tuple of these positions. All tests are universal over these tuples.
4. Rank and row-span membership use minors of order at most three. Choose any required basis or distinguished row by taking the lexicographically first valid tuple, testing all smaller tuples. For rank one the relation is in a seven-row table up to sign and permutation. For rank two the normal is in the finite list from the [angle tests](angles.md), and reduction of the three monomials per sign modulo a fixed cyclotomic polynomial uses constant coefficients. For rank zero only the chosen basis enters the feasibility test. Check each forbidden row separately for containment. Any sign of a rational expression can be tested using polynomial signs and nonzero denominator checks.
5. For rank one use the root tests in the angle note with, for example, the following choice of grids. The nonzero equality $f$ chosen there has degree at most three. To test its $i$th distinct real root against another polynomial $g$ use the same ordinal in that comparison alone. On a rational grid in $[-R,R]$ count roots of $f$ at grid points and in open cells by Sturm variations. Select the singleton or open cell with that ordinal by the root count from $-R$. If $g$ is nonzero and the selected cell is open, test whether $g$ has a root in the cell, in which case the two roots coincide by separation for the squarefree part of $fg$. Otherwise read the sign at the midpoint. For a singleton read $g$ there. A zero $g$ needs no grid. With no nonzero equality use the open-set test of the note on the product of the fixed list defining the interval and inequalities. Once identically zero factors have been handled, existence means a grid point or an open cell midpoint meets all strict inequalities. In both tests the degrees are bounded by absolute constants. To choose a uniform $H$ for the squarefree parts one may bound each input coefficient by $100(n+1)$ for the individual length, interval or order polynomials, expand products, and propagate upper bounds through the fixed-degree Euclidean algorithms. For rational operands with numerator and denominator bounded by $U,V$ use $2UV$ for any sum, product or permitted quotient, then clear the denominators by multiplication. Take the sum of the bounds over the finitely many degree branches. With $d$ an upper degree bound take $R=2+H$ and mesh $1/(2+2H)^{2(d+1)^2}$. The discriminant bound in the note applies. All counts over grid indices have polynomial ranges. Polynomial divisions and one-sided sign variations have a bounded number of steps. For rank one the number of accepted ordinals is a sum of at most three bits.

These instructions yield a fixed expression with comparisons, Boolean connectives, counts, bit queries, and polynomial arithmetic. In particular there is no transitive closure on a varying number of positions. The 84-step bound is important here. Signed small values can be represented as differences of nonnegative values throughout. Products of such differences are expanded into their two parts. To eliminate a product $xy$ of nonnegative small values use
$$
 xy=\sum_{i=0}^{L-1}\sum_{j=0}^{L-1}[i<x]\,[j<y]
$$
where this notation means a count of **pairs** satisfying both comparisons, implemented by the sum of the inner counts, gated by the first comparison. Alternatively first form the indicator $[i<x]\,[j<y]$ and sum out $j$ and $i$ in turn. No products of packed integers are interpreted as coordinatewise products.

Take $L$ larger than $18n+1$ and all genuine polynomial index and operand bounds needed for this expansion. One can add these bounds instead of taking their maximum. For an index $i$ with domain length $D$ use $\#j\, [j<i\ \land\ i<D]$ wherever its value enters polynomial arithmetic. This makes unused inputs zero. Branches with a zero denominator are dealt with by checking numerator and denominator signs and discarding the invalid branch, so no division by zero is performed. Parity of $d$ can be read by testing for a $u$ with $2u=d$. In particular auxiliary indices that implement products appear only in comparisons, so their size does not feed back into the choice of $L$. Equivalently give each bound variable its own length and use mixed radix below. A bound on packed intermediate entries can be larger than $L$.

## 2. Arithmetic substitutions

Let $r$ be the fixed number of index coordinates after expansion. Set $M=L^r$, $B=2^s$. Choose $s$ larger than $18n+10$ plus a polynomial bound for all nonnegative small entries, including their intermediate sums. Such a bound can be taken by summing input bounds for addition, multiplying by $L$ for a summation and using 1 for a test. Increase $s$ by $L+10$ to allow copied bits of $t$. Encode an array $a$ by the natural number
$$
 \langle a\rangle=\sum_{t=0}^{T-1}\sum_{h=0}^{M-1}a(t,h)B^{tM+h},
 \qquad h=\sum_{j=0}^{r-1} i_jL^j .
$$
The following identities remove the displayed sums. For $X$ a positive power of two greater than one write
$$
 G(X,k)=\frac{X^k-1}{X-1},\qquad
 J(X,k)=\frac{(k-1)X^{k+1}+X-kX^k}{(X-1)^2}.
$$
They give geometric sums with weights 1 and with weights $0,1,\ldots,k-1$ respectively. All powers with variable exponents here and below are powers of two with their exponents computed directly. Set $U=G(B,TM)$. Constants are multiplied by $U$. For the coordinate $i_j$ put $H=L^j$ and use
$$
 G(B,H)\ J(B^H,L)\ G(B^{HL},TM/(HL)).
$$
The entire word $t$ repeated in each of its slots is $G(B,M)J(B^M,T)$. To query bit $i_j$ use the coordinate formula with $J(B^H,L)$ replaced by $G(2B^H,L)$. Binary AND of this mask with the repeated words, followed by a positive test, supplies that bit. A position given by a small expression rather than a coordinate is read by existentially matching an extra coordinate to it.

Boolean AND is ordinary binary AND on packed bits. To gate a small value by a condition, AND it with the packed condition multiplied by $B-1$. Negation is subtraction from $U$, and OR follows. For small nonnegative entries $x,y<B/2$ the indicator of $x\ge y$ is
$$
 \left\lfloor\frac{((B/2)U+\langle x\rangle-\langle y\rangle)
                 \ \mathrm{AND}\ ((B/2)U)}{B/2}\right\rfloor .
$$
The guard prevents any borrow between slots. Equality needs two comparisons. Addition is ordinary addition. All slots representing small entries that are compared satisfy the guard bound.

To sum out $i_j$, again use $H=L^j$, put $P=G(B^H,L)$ and
$$
 Z=(B-1) B^{(L-1)H} G(B,H)G(B^{LH},TM/(LH)).
$$
Use the single substitution
$$
 \left\lfloor\frac{(\langle a\rangle P)\ \mathrm{AND}\ Z}{B^{(L-1)H}}\right\rfloor P .
$$
Indeed at the last slot of the coordinate the convolution includes exactly its $L$ entries with the other coordinates fixed. Only those slots pass the mask. No intervening coefficient can exceed $L$ times the maximum entry, so the guard size may simply include this bound at every summation. The final multiplication repeats the result in all its slots. Testing a count against zero gives existential quantification.

Each output bit now occupies all $M$ slots for its $t$. Reduce its packed value modulo $B-1$ by integer quotient and subtraction, and divide by $M$. For this final instruction increase $s$ initially by $M+1$, so $TM<B-1$. The result is the exact number of words with that bit, as $B\equiv1\bmod(B-1)$. Take the fixed linear combinations in the statement.

All formulas above use ordinary integers. For example $X^{k+1}$ in $J$ is $2^{u(k+1)}$ for $X=2^u$. The fixed powers defining $M$ require only a fixed number of multiplications. The greatest bit length in these substitutions is $O(sTM)$ up to polynomial factors from the fixed construction. This proves the claimed bound, including the arithmetic used to make the masks. Neither iterating through $T$ words nor computing an entry of a matrix of dimension depending on $n$ is an operation in the final expression. Parallel storage of the entries is precisely the reason for the exponential bit cost.
