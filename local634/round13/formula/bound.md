# An exponential upper bound for finite dissection counts

Tony Montero Canete · [Erdős 634](https://erdosproblemaday.com/problem/634)

Use the normalization, functions and bracket representation of the [counting theorem](README.md).

**Theorem.** For every $n\ge1$,
$$
 F(n)+I(n)<687^n .
$$
In particular whenever there are finitely many normalized dissections into $n$ pieces, there are fewer than $687^n$. The bound on successful terms does not bound the number of unsuccessful words in the arithmetic expression.

## 1. Saving labels at seams

For each marked map and type, count label assignments having at least one valid shape. This gives an upper bound on the contribution to $F+I$ after multiplying by two. With ties the three trivial bounds are $3^n,3^n,1$.

Suppose the lengths are strictly ordered. At each black node choose one of the six permutations independently and uniformly. Each nonroot white node meets distinct triangles, since in a realization it represents one straight seam and a triangle cannot have two collinear sides. This can also be checked before development. Two sides at one black node are consecutive there, and at their common site the simplicity of the white polygon forces the reverse darts to be consecutive there in reverse order. Then the site has just two darts, one true corner and no root. A single angle smaller than $\pi$ cannot fill the required sector. Discard maps failing this condition. Thus the labels on the $d$ sides of one seam are independent uniform choices from three values.

The following necessary events use only these labels and the two marks. They allow the lengths to vary. Write $p_d$ for an upper bound on the probability of the event at degree $d$.

* At two the labels have to match, so $p_2=1/3$.
* When one bank is a singleton at degree $d>2$, the other bank must be all shortest sides. Otherwise its sum is at least $a+b>c$. The singleton must be a longer side. In particular $p_3=2/27$ suffices.
* At four, two sides against two require unequal labels at both matched ends, by minimality. With the two lists read from a common end, equality of total lengths requires the difference at one end to cancel the other. The positive gaps are $b-a,c-b,c-a$. The largest can match only itself. Either smaller gap can in principle match either smaller gap. Thus at most $2(1+2^2)=10$ assignments work. With a singleton there are at most two. Take $p_4=10/81$.
* From five on, two nonsingleton banks again need inequalities at both ends. These four labels are independent, so $p_d=4/9$ suffices, also covering the singleton case.

Although the events at different seams need not be independent, the probability of passing all is at most the product of $p_d^{1/3}$ over the seams. Indeed each independent permutation enters at most three event indicators. Integrate over one permutation at a time, applying Hölder with exponent three to the factors depending on that permutation, padding by ones. Replace each affected factor by the cube root of its averaged cube. Each factor still depends only on its original remaining variables and the successive cube averages compose. At the end this gives the stated product.

Use upper weights $\delta_2=0.694,\ \delta_3=0.420,\ \delta_4=0.498,\ \delta_d=0.764$ for $d\ge5$, each with $\delta_d^3\ge p_d$. Thus for strictly ordered sides we can charge $6^n$ times the product of the seam weights. For the other three types take every weight equal to one. All decimals below are exact rationals.

## 2. A majorant for the marked maps

Write a node's letters in visit order, omitting the return 1 to its parent. A letter 0 has a child attached. The letters 2 and 3 open and close a square pair. Give them weights $x$ and $1/x$, respectively, so they cancel on every valid word. Give each black node weight $z$ and each white letter, including returns, weight $y$. True words then have weight $z^ny^{3n}$ before the seam factors.

No 3 can occur before a first child in this local list. The corresponding opening must be at a descendant. Also 3 cannot follow 2 in the list since the square stack would then pair two letters of the same node. Call a nonroot node eligible if its list does **not** end in 2. At a nonroot node, a run of one or more 3's after a child requires that child to be eligible. Otherwise the top square opening is on that very child. Its match would be a second edge to the child, impossible since the white node here is a seam. At the root we do not impose this last restriction.

Ignore all other matching constraints. Use $u,v$ as upper bounds for the total weights of black subtrees and of eligible black subtrees, respectively. For a nonroot white node the local list is a sequence of the following blocks.

* A single 2.
* One child with no following 3.
* One eligible child followed by a positive run of 3's.

With $q$ marking list length, the series for lists is bounded coefficientwise by
$$
 L(q)=\frac{1}{1-(x+u)q-v q^2/(x-q)}.
$$
Write $L_j=[q^j]L(q)$, with $L_{-1}=0$. A list ending in 2 has majorant $xqL(q)$, and for lists **not** ending in 2 use $(1-xq)L(q)$, by the last-block decomposition. These are separate majorants obtained by enumerating the allowed last blocks. In particular $(1-xq)L(q)=1+(uq+v q^2/(x-q))L(q)$ has nonnegative coefficients.

A white node of degree $d$ has $d-1$ listed letters and $\binom d2$ choices for its marks. Put
$$
 W=\sum_{d\ge2}\binom d2\delta_d y^d L_{d-1},\qquad
 E=\sum_{d\ge2}\binom d2\delta_d y^d(L_{d-1}-xL_{d-2}).
$$
They bound all and eligible nonroot white subtrees. A black list can be only $22,20,02,00,03$. The eligible ones are $20,00,03$. Thus sufficient inequalities for the bounds $u,v$ are
$$
 z(x^2+2xW+W^2+E/x)\le u,\qquad
 z(xW+W^2+E/x)\le v.                                      \tag{1}
$$
This is an induction on tree height, starting with empty collections, using the white bounds between black levels. All coefficients in the block descriptions are nonnegative, so finite heights suffice for the bound on all finite trees.

The root must start with a marked 0. Later letters can be only 0 or 3 as the root has no ancestor. With two more marks, the total weight is bounded by
$$
 R=\sum_{d\ge3}\binom{d-1}{2}y^du(u+1/x)^{d-1}
  =\frac{y^3u(u+1/x)^2}{(1-y(u+1/x))^3}.
$$
The lists and their attached ordered children recover the word and marks. Invalid strings merely increase the bound.

## 3. Rational certificates

Here are choices satisfying (1). See [bound.py](bound.py) for exact arithmetic. The series converge since $y<x$, $(x+u)y+vy^2/(x-y)<1$ and $y(u+1/x)<1$.

| Weights | $x$ | $y$ | $z$ | $u$ | $v$ | Upper bound on $R$ | Upper bound on $6/(zy^3)$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Section 1 | .54 | .206 | 1 | .52 | .17 | .192 | 687 |
| All one | .54 | .19 | .9 | .56 | .23 | .141 | 972 |

For a direct substitution with constant weight one, $W=y^2 L'(y)+y^3 L''(y)/2$. For $E$ use $(1-xq)L(q)$ in place of $L(q)$. To handle Section 1 multiply these values by .764 and correct the terms for $d=2,3,4$.

Dividing the majorants by $z^ny^{3n}$ and restoring the label factors proves
$$
 F(n)+I(n)\le 2\big(.192\cdot687^n + .141(2\cdot486^n+162^n)\big)<687^n
$$
since $2(.192+3\cdot .141)$ alone exceeds one but $2(.192+.141(2\cdot486+162)/687)<1$. This bound uses only necessary conditions at each node and does not predict the true exponential rate.
