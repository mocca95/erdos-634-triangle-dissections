# Small scales in the 120-degree families and distinct dissection counts

Tony Montero Canete · 26 December 2026 · [Erdős problem 634](https://www.erdosproblems.com/634)

Which positive integers $N$ occur when some triangle is partitioned into $N$ congruent triangles? We allow reflections and T-junctions. **Partial results.** The classification and $N=6859$ remain open.

## 1. Constructive results

Let $a,b$ be coprime positive integers with $c^2=a^2+ab+b^2$ an integer square. Order matters. Our tiles have lengths $a,b,c$. Each row gives the number of tiles divided by the square of the integral scale $h$. The linked proofs specify all target lengths.

| Ordered case | Coefficient | Every scale starting at |
|---|---|---:|
| [F1](stairs/README.md), $a<b$ | $b(a+b)$ | 3 |
| [I120](stairs/README.md), $a<b$ | $b(a+2b)$ | 3 |
| [F4, with parameters in order $b,a$](stairs/README.md), either order of size | $(a+b)(a+2b)$ | 3 |
| [I120](iso/families.md), $1<a/b\le1.07$ | $b(a+2b)$ | 3 |
| [I120](iso/families.md), $1.07<a/b\le1.83$ | $b(a+2b)$ | 4 |
| [I120](iso/families.md), $1.83<a/b\le2.17$ | $b(a+2b)$ | 5 |

The first proof also covers scale two in explicit ranges. For F4 it leaves at most $O(X^{3/8})$ primitive ordered records up to count $X$ at that scale. The table gives sufficient bounds. Some cases already work at smaller scales. The variable widths adapt earlier ideas of Paliy and Bonfioli cited in the notes. For the larger first leg we allow negative bridge parameters and fill the other side of a descending staircase. The last three rows use rounding for $b\ge10^6$ and a finite proof for 120,241 smaller primitive records. In the large range the first two breakpoints can be raised to 1.10 and 1.90.

## 2. A decision interval for square class 770

Put
$$
 s=112233488256123,\qquad M=1037207964447886478712789733676464068887395.
$$
**Corollary.** For every positive odd $m<M$ except $s,3s$,
$$
 770m^2\text{ is attainable}\quad\Longleftrightarrow\quad s\mid m.
$$
At the two exceptions exactly one ordered tile and shape remains to test, at scale one or three. For every integer $h\ge5$, including even scales and without an upper bound, $770(sh)^2$ is attainable.

**Proof.** By the [class 770 reduction, §§1, 5–6](../round11/class770/README.md), an odd input requires an odd index $n$ such that $s_n\mid m$ and $A_n>B_n$. The square of the index need not exceed the bit length, which is at most 140 for $m<M$. Of the indices $1,3,5,7,9,11$, the first, seventh and ninth multiples of the generating point have $A_n<B_n$. At $n=5$ the multiplier is $M$ and at $n=11$ it exceeds $M$. See the [independent rational recurrence](iso/arithmetic.py) and [exact values](checks.txt). This leaves only index 3, with $s_3=s$. The [explicit dissection](iso/README.md) at scale five and its one-step extension cover every $m=hs$ with $h\ge5$. Since $h$ is odd for the claimed interval, this proves the corollary.

The scale five certificate uses 37 grid regions to represent 242479850808143012673204579233250 pieces. It is independent of the enumeration in the last three rows of §1. The [updated decision procedure](decide770.py) also works beyond the interval, returning an undecided case when the implemented tests do not suffice. It uses the large-$b$ bounds when $1<a/b\le2.17$, since $770s_n^2=b(a+2b)\le4.17 b^2$ and $s_n\ge s$ at eligible indices. Outside the table it uses [Paliy's equilateral bound](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/group2-trapezoids/PROOF.md) with two attachments.

### Two geometric obstructions to pushing this method further

Use the [band notation](stairs/README.md#2-bands-and-the-two-outside-boundaries) and write $z=a/b$, $w=c/b$.

* Even without prescribing the end region, suppose an anchor $P$ on the line $\mathbb RY$ satisfies $P+DabF=habX-IaG-JbL$ with integers $D>0,I\ge a,J\ge0$. Equating the $X$ coordinates gives $Db^2=hbc-I(a+b)-Jb$. Thus $b\mid I$. If $z>2$, then $I/b\ge3$, so $hc=Db+(I/b)(a+b)+J>3c$. Changing only the region above such an anchor cannot reach scale three.
* Even allowing a different start, the [specific closing conditions](iso/families.md#1-sufficient-conditions-for-a-program) force $k\ge z(w-1)$ and positive integers $n,k$. The terminal anchor on the vertical edge has ordinate $b(h(a+b)-(n+k)c)$. To belong to the closed target it must be at least $-hb^2$, hence $n+k\le h(z+2)/w$. The ratio $(z+2)/w$ decreases from 2 with derivative $-3z/(2w^3)$, ruling out scale one. For $z>2$ we have $k\ge4$, whereas $h\le3$ gives $n+k<12/\sqrt7<5$. If also $nb\ge a$, then $n\ge3$ and even $h=4$ fails since $16/\sqrt7<7$.

The index 3 example has $z>2$. A different boundary construction would be needed. Neither obstruction excludes arbitrary tilings.

## 3. From parameters to distinct integers

The [counting theorems](spectrum/README.md) treat residues $r=2,10$ modulo 16 after removing three specified squarefree-kernel tests. The number of actual attainable integers through $X$ in this part is
$$
 C_r\sqrt X\log X+O(\sqrt{X\log X}).
$$
The constants are explicit. The argument separates two rationally equivalent quartics by keeping track of the positive parameter intervals. Apart from $O(\sqrt X)$ integers, each attainable count here has only one possible numerical record and scale.

The subset with a unique I or J record at $h\ge3$ strictly below the old F1 threshold and its two attachments has size
$$
 K\sqrt X+O(\sqrt X\log\log X/\log X),\qquad K>0.
$$
Two enumerations give 933 such integers up to $10^{10}$, 474 in I and 459 in J. This is a finite check of the selection criteria. The asymptotic statements use the proofs in the note, and the comparison is with one specific previous bound.

## 4. The 6859 case

The [concentration theorem](grid/README.md) and [rounding argument](grid/rounding.md) assume that every nonroot owner is terminal and attaches at cyclic distance nine. Then exactly three owners meet the root, and only one has descendants. It has one or two children at distinct labels, each at a single lower index, with at most 589 tiles altogether. Its branch carries at least 10 of the 19 current units in double angle or 11 in theta. Rounding the two axial coordinates independently gives the needed perimeter bound even though the number of short sides on an individual bank need not be divisible by the grid spacing.

The [nested attachment theorem](grid/depth.md) allows arbitrary depths and attachment coordinates. Any two links of cyclic distance nine on the same path require at least seven occupied lower indices across their two parents in double angle, or ten in theta. The proof uses a projection of the terminal chord and exact minimization over rotations. Thus the first result also applies if all links have cyclic distance nine and each nonterminal owner has at most three indices in double angle or four in theta.

Separately, [using the ends of the outside banks](grid/contacts.md) reduces the 76-tile list from 462 to 422 candidates in double angle and from 314 to 294 in theta, **assuming** a sole child at the attachment and eight isolated phases on each side. The numbers count entries of the original enumeration. A successful fit of the test points does not give a dissection.

One barrier to the general case is already visible in the [transfer identity](../round9/tree/transfer.md). In the 38-tile example there, the local data give $M=2,W=1,Z=1$. At coordinate 10 the expression $W+(2r-19)Z$ equals 2. At coordinate 11 the same formal coefficients give 4. Thus the sign argument which forces equality at every link at distance nine does not extend using those local coefficients alone. The substitution is only an algebraic test, with no assertion of geometric feasibility.

## 5. Verification and earlier material

Run from the repository root with Python 3.10 or later, standard library only.

~~~sh
python3 -B local634/round12/replay.py
python3 -B local634/round12/decide770.py 336700464768369
~~~

[Recorded output](checks.txt) · [replay script](replay.py). The scale-five polygon partition and the finite parameter remainder are exact certificates. Supplementary scripts [cancel oriented boundaries](iso/boundary.py), [recompute the primitive set](iso/count.py), [rebuild family polygons](iso/family_boundaries.py), [reconstruct the first staircase](stairs/independent.py) and [expand individual triangles](stairs/tile_boundary.py). The finite sweeps in the first staircase and numerical integrations in the counting note are regression checks. They do not prove the uniform or asymptotic claims.

See also [stage 11](../round11/README.md) for the arithmetic reduction, [stage 10](../round10/README.md) for earlier bounds and the [area correction](../round10/README.md#correction-to-the-preceding-version) to [AERPFQ](https://erdosproblemaday.com/submission/aerpfq). In double angle the normalized doubled area of 361 tiles is 1710, replacing 1539. All 1580 profiles still fail by at least 144.

OpenAI Codex (GPT-6) developed and wrote these arguments and programs. Separate AI agents reviewed the arguments adversarially and repeated computations. No human peer review is claimed. External formalizations have not been rebuilt.
