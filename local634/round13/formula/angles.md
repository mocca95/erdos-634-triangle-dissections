# A short list of angle and length tests

Tony Montero Canete · [Erdős 634](https://erdosproblemaday.com/problem/634)

**Attribution.** [Paliy, §§1 and 4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/INFINITE.md) already gives the balanced inventory for all targets, the seven rank-one relations, the 48 necessary triples of denominator at most 33, the minimum $1/21$ in rank two and the two-shape bound. See also his [finite table check](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/angle_catalog.py). Below we give the details used here, including a direct denominator estimate before the sieve, polynomial charts, ties and the excluded partial sums.

Use the [word rule](README.md). Write the three angles in units of $\pi$ as a column $\theta>0$ with $\mathbf1\cdot\theta=1$. The three corresponding lengths are $a,b,c$. For each ordinary vertex the counts $v$ of true tile corners there must satisfy $v\cdot\theta=s$, with $s=1$ or $2$ according to whether the available sector is a half or full turn. The three exceptional vertices together give a single record with $s=1$. Write $p=v-s\mathbf1$, so $p\cdot\theta=0$. Each seam gives a signed difference of side counts $l$, requiring $l\cdot(a,b,c)=0$. These are the only two lists used at this step.

## 1. Balance and a 42-corner bound

For an actual dissection $\sum p=0$. There are $n$ copies of each corner and the sum of all the $s$ is $n$ by total angle. We also explicitly require this balance on input. Rank means the rational rank of the rows $p$. See also [Paliy's inventory argument, §2](https://github.com/DenisUkranian/erdos-634-tilings/blob/732ed993812d36e71bd32a4890e72dccf09dae18/paper/EP634_Angle_Classification.tex). Here we include **all** records, also when the outer triangle is similar to the tile.

In rank zero each record has $3s$ corners. In rank one take a primitive generator. Both signs occur, and every entry of every row is at least $-2$. Thus each entry of the generator has absolute value at most two. It has both signs, and the absolute multiplier in any row is at most two. There are at most 18 corners per record.

In rank two the angles are proportional to a positive integral triple. If all rows sum to zero individually, this is the equal triple. Otherwise choose a row $p$ with negative sum. Up to permutation the table lists every possibility, since $p_i\ge-2$ and some component is positive. For each choose the indicated positive integral vector $w$ with $w\cdot p=0$. Put $W=\sum w_i$, $D=\mathbf1\times p$.

| $p$ | $w$ | $\max_i(2W-1)\lvert D_i\rvert/w_i$ |
|---|---|---:|
| $(-2,-2,1)$ | $(1,1,4)$ | 33 |
| $(-2,-2,2)$ | $(2,2,4)$ | 30 |
| $(-2,-2,3)$ | $(3,3,4)$ | $95/3$ |
| $(-2,-1,1)$ | $(1,1,3)$ | 27 |
| $(-2,-1,2)$ | $(2,2,3)$ | 26 |
| $(-2,0,1)$ | $(1,1,2)$ | 21 |
| $(-1,-1,1)$ | $(1,1,2)$ | 14 |

If all rows annihilate $w$, their positive null direction has denominator at most $W\le10$. Otherwise by balance there is a row $q$ with $w\cdot q<0$, independent of $p$. The sum of the entries of $p\times q$, up to sign, is
$$
 |D\cdot(q+2\mathbf1)|\le 33\,w\cdot(q+2\mathbf1)/(2W-1)\le33.
$$
This bounds the primitive angle denominator.

There is a further small finite test. For a sorted positive primitive triple $(A,B,C)$ of sum $d\le33$, form all nonzero $(i,j,k)$ with entries at least $-2$ and $Ai+Bj+Ck=0$. Project onto the first two coordinates. For every vector in this list there must be vectors on **both** open sides of its line through zero. Indeed the projection is injective on the plane. The actual rows span it and sum to zero, so every nonzero linear functional on the plane has both signs on those rows. This works even when testing a vector absent from the actual rows.

The [enumeration](angles.py) leaves 48 sorted triples and the smallest $A/d$ among them is $1/21$. Thus every rank-two record has at most 42 corners. This is a necessary list. It does not assert existence for each triple. For an alternative with no finite calculation use 66 everywhere instead of 42 and all primitive triples of sum at most 33.

## 2. Selecting side ratios by integer operations

Reject rank three. Impose strict positivity, all strict triangle inequalities, the prescribed ordering and any prescribed ties. The order and ties can be fixed in advance in one of the four patterns $a<b<c$, $a=b<c$, $a<b=c$, $a=b=c$. All accepted ratios must satisfy the length rows. For the canonical count also forbid equality of the two proper partial sums at every pair of opposite internal cuts, measured from the same end of a seam. Each test is just the nonvanishing of another integer linear form. The hyperplanes from these last tests are called forbidden.

**Rank zero.** Adjoin tie equalities to the length rows, taking a basis, and normalize by $a+b+c=1$. The strict linear inequalities in this affine space can be tested by eliminating at most three variables. To eliminate a free variable require every lower bound to be less than every upper bound and keep the independent constraints. With one kind of bound missing there are no pair comparisons. This is ordinary elimination over the rationals. A nonempty relatively open set survives finitely many forbidden hyperplanes unless one contains the entire affine space. Rank two among the homogeneous equalities gives one ratio, lower rank gives a continuum if feasible. An inconsistent system contributes zero.

**Rank one.** Permute the variables to the stated order and change the sign of the generator if needed. The lexicographically first valid permutation suffices. For each row the lengths in the table are proportional to the lengths opposite angles $\alpha,\beta,\gamma$ in the relation. Use radian angles in the parameter column.

| Relation | Length triple | Parameter | Interval |
|---|---|---|---|
| $\alpha=\beta$ | $(1,1,x)$ | $c/a$ | $(0,2)$ |
| $2\alpha=\beta$ | $(1,x,x^2-1)$ | $2\cos\alpha$ | $(1,2)$ |
| $\alpha+\beta=\gamma$ | $(1-x^2,2x,1+x^2)$ | $\tan(\beta/2)$ | $(0,1)$ |
| $\alpha+\beta=2\gamma$ | $(1-x^2,2x+1,1+x+x^2)$ | $(c-a)/b$ | $(-1/2,1)$ |
| $2\alpha+\beta=\gamma$ | $(x,1-x^2,1)$ | $2\sin(\alpha/2)$ | $(0,1)$ |
| $2\alpha+2\beta=\gamma$ | $(1-x^2,2x-1,1-x+x^2)$ | $(c-a)/b$ | $(1/2,1)$ |
| $2\alpha+\beta=2\gamma$ | $(1-x^2,2x-x^3,1)$ | $2\cos\gamma$ | $(0,1)$ |

These are all primitive signed triples with entries of magnitude at most two having both signs, up to permutation and sign. For the last row $\alpha=3\gamma-\pi$, $\beta=2\pi-4\gamma$, $\pi/3<\gamma<\pi/2$, giving the displayed ratios by the sine law. For $2\alpha+\beta=\gamma$, $\beta=(\pi-3\alpha)/2$, $\gamma=(\pi+\alpha)/2$. For the two constant-angle norm rows solve $c^2=a^2\mp ab+b^2$ with $b$ normalized to one, $x=c-a$. In these rows $a/b$ decreases from infinity to zero, so the intervals are exact. The other entries follow by the sine law. All parametrizations are one-to-one.

Each equality, strict comparison and forbidden form now has degree at most three. If some equality is nonzero as a polynomial, count its distinct roots satisfying all tests, using one such polynomial only. Otherwise reject an identically zero forbidden form. The remaining strict conditions define an open set. If nonempty it gives a continuum of acceptable parameters after deleting finitely many points. Only the fixed set of positivity, order, interval and triangle inequalities enter this open-set test.

Here are explicit arithmetic details for root comparisons. Take squarefree parts by polynomial gcd. The signed Euclidean sequence starting with a squarefree polynomial and its derivative, each next polynomial the negative remainder, gives the number of roots in an interval by the drop in sign variations (Sturm's theorem). Use one-sided limits at endpoints, determined by the first nonzero derivative. To test a root of $f$ against a polynomial $g$, order the roots of $fg$ after removing repetitions, using the root counts for $f,g$ on separating intervals. The sign of $g$ between its roots follows by evaluating at an interior rational point. For an open-set test use the product of the fixed list of nonzero polynomials and try the gaps. A strict positivity requirement on a zero polynomial fails.

All root operations have bounded degree and coefficients of size polynomial in $n+1$, even after clearing denominators in the squarefree part by boundedly many Euclidean steps. A uniform polynomial mesh therefore suffices. For example for an integral squarefree polynomial of degree $d\ge2$ and coefficient bound $H\ge1$, all complex roots have modulus at most $1+H$, and any two distinct ones have separation at least
$$
 H^{1-d}(2+2H)^{1-d(d-1)/2}
$$
by bounding every other factor in its nonzero integral discriminant. Include grid points that are roots as singletons. Alternatively the fixed-degree root-sign questions with a specified root ordinal are fixed semialgebraic predicates in a bounded list of coefficients, hence fixed Boolean combinations of polynomial signs by real quantifier elimination. No elimination with a growing number of real variables is needed.

**Rank two.** Take the positive primitive normal $(A,B,C)$ to two independent rows, ordered as prescribed. Reject when there is no such normal. Let $d=A+B+C$. Use the ratios
$$
 (\sin(A\pi/d),\sin(B\pi/d),\sin(C\pi/d)).
$$
The strict triangle inequalities are automatic. To test any length equality with weights $l_i$, check whether $\sum_i l_i(z^{A_i}-z^{2d-A_i})$ vanishes modulo the cyclotomic polynomial $\Phi_{2d}(z)$, where $A_i=A,B,C$. Indeed evaluation at the primitive root $\exp(i\pi/d)$ gives $2i$ times the required sum. The order of sides is the order of the angles. The number of ratios is zero or one.

In the last relation the cubic from a length equation is $A(1-x^2)+B(2x-x^3)+C$. If $B\ne0$ the first and third entries of the coefficient list $-B,-A,2B,A+C$ have opposite signs. Thus there are at most two sign changes and at most two positive roots. If $B=0$ the degree is at most two. In all ranks the count is zero, one, two or continuum. Use a separate continuum flag. To test just existence the forbidden forms can be omitted if nonminimal seam encodings are allowed, but the canonical count uses all of them.
