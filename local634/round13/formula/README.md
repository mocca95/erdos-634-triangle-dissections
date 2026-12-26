# An arithmetic expression for the whole set, with exact multiplicities

Tony Montero Canete · 26 December 2026 · [Erdős 634](https://erdosproblemaday.com/problem/634)

Which positive integers are numbers of congruent triangular pieces in a dissection of a triangle? The triangle and piece may both vary. Allow reflections, subdivisions of edges and arbitrary T-junctions.

Here is an answer in the form of a **uniform arithmetic criterion**. It also gives a counting function. It does not settle the stronger objective of simple parameter ranges for the classical families. In particular the sizes of integers in this expression make it unsuitable for computing the answer at 6859.

## 1. Statement

Use the following two nonnegative integer functions of $n$. Sections 2–3 and the [short numerical tables](angles.md) define four indicator bits $b_j$ from an integer $t$ in $[0,2^{18n})$ and a type $e$ in a list of four. The indicators $b_0,b_1,b_2,b_\infty$ specify one output class, with 0 the default on any failed test. Write
$$
 F(n)=\sum_{t,e}(b_1+2b_2),\qquad
 I(n)=\sum_{t,e} b_\infty .
$$
The [integer formulas](packing.md) evaluate these two sums in parallel. They specify how to write them as fixed expressions using only natural number constants, $n$, addition, nonnegative subtraction, multiplication, integer quotient, powers of two and binary AND. No operation count in the resulting expression depends on $n$. Every integer in it has **at most $2^{18n}(n+1)^{O(1)}$ bits**. The sums here are the unpacked specification, often easier to use.

**Theorem.** A description of the set in the problem is
$$
 \boxed{\quad\{n\ge1:F(n)+I(n)>0\}.\quad}                   \tag{1}
$$
Normalize a chosen outer side to run from $(0,0)$ to $(1,0)$ with the interior above it. Count the resulting distinct pairs of a triangle and an unordered collection of pieces. This number is exactly
$$
 \begin{cases}
 F(n)& I(n)=0,\\
 |\mathbb R|& I(n)>0 .
 \end{cases}                                                \tag{2}
$$
The word count alone gives $F(n)+I(n)\le 8\cdot 2^{18n}$. A [sharper counting argument](bound.md) gives $F(n)+I(n)<687^n$. In particular this bounds the number of normalized dissections whenever it is finite. The proof includes the needed shape arguments. All tests defining the bits are on integers. For a fixed shape only finitely many words are possible. Thus by [Paliy's theorem on infinite shape sets](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/INFINITE.md), $I(n)>0$ holds precisely for square and twice-square counts. Elsewhere the single test $F(n)>0$ suffices.

**Context.** Decidability and arithmetic characterizations of the support were already known. Paliy gives a [pairing formula](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/POLYNOMIAL.md), a [separator algorithm](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/SEPARATOR.md) with much better decision time, and an [integer criterion and shape theorems](https://github.com/DenisUkranian/erdos-634-tilings). The balanced angle inventory, its seven one-dimensional cases, the 48-entry list, the minimum angle for rank two and the two-shape bound are due to [Paliy, §§1 and 4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/INFINITE.md). We give derivations and use them to bound the number of steps needed at a site. Our [earlier signed recurrence](../../weighted.md) counts outside a classical set. Even the existence of some fixed arithmetic term for the decision follows abstractly from elementary time and [bases for the elementary functions](https://arxiv.org/abs/2505.23787). The content here is an explicit size-controlled construction for the **exact count**, using a single canonical coding for *all* cases. We make no claim of external acceptance of (1) as the intended form of solution.

## 2. Numerical rule

Take the $18n$ bits of $t$ from low to high, including leading zeroes. A failed requirement gives output 0. Indices start at zero.

**First $12n$ bits.** Make $6n$ letters by reading pairs as digits $0,1,2,3$ (low bit first). These mean an opening and closing round bracket, then an opening and closing square bracket. Require each kind separately to be balanced with all prefix balances nonnegative. Let $\alpha$ pair matching brackets of the same kind. Thus $i<j$ match if they have opposite opening and closing types of that kind, the balances before $i$ and after $j$ agree and all intervening balances are strictly higher.

Assign the symbol $*$ or an opening round position to each letter, using the last opening round bracket still open **before** the letter, or $*$ if there is none. Write $v(i)$ for the assigned symbol, called a node. Its depth is the round balance. Even depth is white and odd depth is black. There must be exactly $n$ black nodes, and partners under $\alpha$ must have different colors. At a square opening $i$ require $v(\alpha i)$ to be a strict ancestor of $v(i)$. An ancestor is $*$ or an opening round bracket whose matched interval contains the node's interval. At $*$ itself there is no strict ancestor.

Define the permutation
$$
 \sigma(i)=
 \begin{cases}
 1+\alpha(i)&i\text{ round},\\
 1+i&i\text{ square}
 \end{cases}\pmod{6n}.
$$
Each node has one cycle of $\sigma$. Its cyclic order is increasing index order, with the return to its parent, if present, last. Require three letters at each black node. Call each orbit of $\sigma\alpha$ a site, with $\alpha$ applied first. Require every orbit to close in at most 84 steps, and the letters of any one node to have distinct sites.

**Next $3n$ bits.** In order of increasing opening round position for the black nodes, use three bits per node, low bit first. The digit must be in $0,\ldots,5$. Use the corresponding permutation of $(1,2,3)$ in lexicographic order, as labels of the three letters in increasing position order. For the type $e$ choose one of the four patterns
$$
 a<b<c,\quad a=b<c,\quad a<b=c,\quad a=b=c.
$$
At each **black** node, labels of tied lengths must be in increasing order of letter position. Each white letter simply copies the label of its partner, with no tie rule on white nodes.

**Final $3n$ bits.** Use one mark bit per white letter in order of increasing position. Node $*$ must have three marked letters, including position zero. Every other white node must have exactly two. A mark belongs to the site of its letter.

**Rows.** At each site count the black letters there, each in the bin given by the label of its **successor** under $\sigma$. These three counts form a vector $v$. A nonroot white letter at that site contributes one flat if unmarked and zero otherwise.

* At a site without a root letter require that the number of flats is 0 or 1. Make a record $(v,s)$ with $s=2$ minus that number.
* At a site with a root letter require no flats. If unmarked make a record $(v,1)$. For the three marked root sites make a **single** record $(\sum v,1)$, requiring each of their $v$ to be nonzero.

For all records require $\sum v_i\le42$ individually and $\sum_{\rm records}(v-s\mathbf1)=0$. These are the angle data.

At each nonroot white node split its cyclic list at its marks into two lists, each starting with its own mark. Reverse the second list. For these two lists subtract the three label counts of the second from those of the first, giving a length row. Do the same for every pair of nonempty **proper** prefixes, giving forbidden rows. Either mark can be used first.

Apply the [angle and length tests](angles.md) to these data and the type $e$. The output is the number of admissible ratios in that rule, with an infinite set recorded by $\infty$. This ends the definition. It requires no list of admissible counts or previously solved inputs.

## 3. Why the rule counts exactly

### The two brackets

Use an oriented sphere. Take the graph with nodes as vertices, letter positions as outgoing half-edges (darts), $\alpha$ as edge reversal and $\sigma$ as cyclic successor. The round brackets describe the contour of a rooted plane tree, visiting a child at the opening and returning at the closing. A square letter inserts a half-edge without taking a tree step. The thickened tree is a disk. Join the square partners in its complementary disk, which is possible disjointly because their brackets are properly nested after removing the round letters. This constructs a connected sphere map, allowing parallel edges. Its rotations have the stated formula, since the next position after traversing a tree edge follows the reverse dart, and after skipping a nontree edge follows that dart itself. The starting dart belongs to $*$. This is the tree and complementary tree representation of planar maps, as in [succinct planar encodings](https://arxiv.org/abs/1911.09498). See also [Paliy, §4](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/SEPARATOR.md) for a two-parenthesis representation of the graphs along separators. Here the starting dart and ancestor rule select one tree, without minimization.

Conversely use depth-first search in cyclic order from a given starting dart at the root. At each newly discovered node begin just after the dart back to its parent and process that return last. A nontree edge first seen leads to a strict ancestor. Indeed an unseen endpoint would have been discovered, and a finished endpoint would already have processed this edge. The first occurrence is the square opening. The embedding ensures nested or disjoint square pairs by the disk argument. The ancestor test also suffices for this to be the prescribed search. All skipped square edges lead either to active ancestors on first encounter or to already discovered descendants on second encounter. Round openings alone lead to new vertices. Consequently the word is unique for a rooted oriented map.

In the dual cell decomposition each node is now a polygon whose boundary order is $\sigma$, with sides glued in reverse via $\alpha$. The site of dart $i$ is its starting corner, since this equals the end of $\alpha i$, the start of $\sigma\alpha i$. Each polygon is simple by the distinct-site test. Take the orientation convention in which the black polygons run counterclockwise in the disk obtained by deleting the interior of the root polygon. The root boundary then runs clockwise.

### Encoding a given dissection

Use a black triangle for each tile. As in [Paliy's whole-side construction](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/SHAPES.md), open each straight internal interface into two banks between successive common endpoints of the partitions on its two sides. There is a common endpoint at a termination of an interface, since continuation of a whole edge past that point would continue the interface. At a T-junction only one bank has a breakpoint. Opening these blocks inserts white polygons with their two ends marked, including digons at exact side matches. Equivalently separate the banks in a thin strip, in the cyclic sectors of the incident edges at the ends. Attach the white root polygon along the entire outer boundary, marking its three actual corners. Use as first dart the first root edge along the marked base, in clockwise traversal from $(1,0)$ toward $(0,0)$. Each of the $3n$ black sides now meets a white side, and these are all edges of the sphere map. All polygon boundaries are simple, including a two-bank polygon since there are no common internal cuts.

Use the canonical word just described. Order the side lengths and resolve ties by position. The angle at a black dart is opposite the side **following** it because the preceding side also touches the corner. A white interior polygon contributes a straight angle at each unmarked point, and zero at its ends. There cannot be two straight contributions at a site with a true corner. The three exceptional angles sum to $\pi$. The [inventory bound](angles.md) shows at most 42 true corners per site, so at most 84 letters by alternation. All rows and the minimality test hold. This gives a counted ratio.

### Developing a counted word

Remove the open root face. Flatten each other white polygon by identifying the two paths starting at the same end, using the prescribed lengths. They have equal lengths. There is no common interior breakpoint because of the forbidden rows. To see the resulting topology, in a polygon with banks of $u,v$ edges each interior cut on one side becomes a subdivision point strictly inside an edge of the opposite side. More explicitly, start with the disjoint black triangles, subdivide their edges at these prescribed cuts and glue the corresponding subintervals with opposite boundary orientations. At each old vertex the cyclic link (an interval at a boundary vertex) contracts each white end sector to a point and replaces an unmarked inner white sector by the straight sector in the triangle across it. Each link has true black corners. The result is again a circle or interval even if one triangle has several incidences. No two old vertices are identified. The polygon is replaced by $u+v-1$ edges in place of $u+v$, and one face is lost. Each black edge participates just once. The surface is connected and orientable, with one simple boundary and unchanged Euler characteristic one, hence a disk.

Give the black triangles their Euclidean metrics with the prescribed ratios at one common scale. The rows give total angle $2\pi$ at every interior vertex, and $\pi$ on the boundary except at the three marked points. At these points the true angles are positive and add to $\pi$. Develop this disk into the oriented plane. For clarity, place one triangle and continue across subedges with the next triangle on the opposite side. Around any interior vertex the placements return to their starting position because the rotations sum to one turn. These walks generate all relations on interior dual walks, by simple connectivity of the disk, or by contracting loops across the interior vertices. This gives a consistent development, locally one-to-one at every interior point.

The boundary runs along three straight segments with three positive angles of sum $\pi$. It is a positively oriented nondegenerate triangle in disk orientation. For a point off the edges the winding number of this boundary is the sum of the winding numbers of all placed triangles, by cancellation of internal subedges. The multiplicity is one inside and zero outside. This excludes protrusion and overlap of interiors. Closure gives coverage. Moreover, two preimages at interior points would give an open overlap by the local charts, and an interior point cannot map to the boundary by the same reasoning. The boundary itself runs injectively. The development is thus a homeomorphism of closed disks, so no additional edge or point contacts alter the map.

Finally every common breakpoint in the resulting straight interfaces separates the same blocks as in the word, since the only subdivisions within a flattened block are one-sided. Opening all minimal blocks recovers the same map. It determines the same depth-first word, including its initial dart and tie choices. Conversely a word with a ratio fixes the normalized development uniquely. This proves (1) and (2), even in the presence of symmetries.

## 4. Reproduction and limits

[words.py](words.py) implements the unpacked test at one word, using [ratios.py](ratios.py) for the shape step. The latter uses exact polynomial gcd and adaptive Sturm subdivision for root tests. In the linear case strict inequalities in the homogeneous variables may be scaled simultaneously to have right side one. In place of testing all strict inequalities explicitly it suffices to impose $a>0$, the prescribed sorted order and $a+b>c$.

[small.py](small.py) generates the sums with early rejection. In a prefix, each active nonroot node still owes a return, and each pending square opening owes a closing. A black node needs exactly two darts before its return. A nonroot white node needs at least one, and together these nodes use at most $3n-3$ white darts. A pending square from even depth must close at an odd ancestor, so cannot survive the return from depth one. Closing squares are provisionally tried at shallower depths of opposite parity, with the full ancestor test at the end. Mark and label choices use only legal digits. A record for $s$ needs more than $s$ true corners since each angle is strictly less than $\pi$. A nonzero equality row without both signs is impossible. These shortcuts remove no contribution.

| $n$ | Simple maps | After marks and local angle sizes | $F$ | $I$ | Normalized count |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 12 | continuum |
| 2 | 5 | 3 | 3 | 6 | continuum |
| 3 | 61 | 19 | 7 | 0 | 7 |
| 4 | 985 | 162 | 16 | 18 | continuum |

For a geometric check on the seven at $n=3$, one is the partition of an equilateral triangle by joining its centre to its vertices. For the other six write $(x,y)$ for Euclidean coordinates $(x,\sqrt{3}y)$. Take $O=(0,0)$, $P=(6,0)$, $Q=(0,2)$, $X=(2,0)$ and $M=(3,1)$. The pieces $XPM,QOX,QXM$ have sides $2,2\sqrt{3},4$ and fill $OPQ$, as $X$ is on $OP$ and $M$ on $PQ$. The three bases and their reflections give six distinct normalized outer triangles because $OPQ$ is scalene.

Here “simple” refers to the distinct sites around each polygon. [checkmaps.py](checkmaps.py) gets the same table directly from cycles on the white sides. It shares the final shape tests only. [checkroots.py](checkroots.py) compares the root tests with known factorizations and exercises exclusions in a two-ratio example. [examples.py](examples.py) tests single words for five larger constructions, with bracket, label and mark corruptions as negative controls. These are individual witnesses, not evaluations of the full sums. The [packing checks](packing.py) test the arithmetic substitutions on small arrays. The fixed expression is specified by substitutions, and its general correctness rests on the proofs above and in [packing.md](packing.md). No large packed evaluation is claimed.
