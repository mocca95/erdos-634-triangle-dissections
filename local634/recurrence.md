# Four fixed recurrences for triangle counts

Local working paper, 23 December 2026. No publication or submission.

## The question and the distinction

Let S consist of those positive integers n for which some closed nondegenerate Euclidean triangle can be partitioned into n congruent closed triangles, with disjoint interiors. Allow reflections and partial contacts along edges. We give an exact description by four fixed sequences and a test involving at most quadratic roots. This is a recursive characterization of all counts. The nonzero support is determined by the four families without any residual geometric oracle. Its cost and its distinction from an explicit arithmetic classification by parameter ranges are discussed at the end.

## 1. Numerical definition

Use the following four rows independently. The six weights used in the recurrences are given by the ordered triple p of positive integers and the ordered triple v of polynomials. Write K for the sum of p. The variable x is formal.

| Row | p | v(x) | interval I |
| --- | --- | --- | --- |
| 1 | (5,7,17) | (x,1−x²,1) | (0,1) |
| 2 | (3,7,6) | (1,x²−1,x) | (1,2) |
| 3 | (7,9,8) | (1−x²,2x+1,1+x+x²) | (−1/2,1) |
| 4 | (7,8,30) | (1−x²,2x−1,1−x+x²) | (1/2,1) |

The alphabet has letters F(i,a) and G(i,a) for 0 ≤ i < K and a in {1,2,3}. Each state (r,w,H) consists of a permanent integer r from 1 to K−2, a nonempty word w and five integers, written as the coefficients of a polynomial H of degree at most four. The following recurrence uses union of sets, so duplicate states are discarded. It involves neither a prescribed n nor a list of candidate parameters for n.

For m = 1,2,..., define B_m from smaller indices by these rules. Indices below 1 refer to the empty set. Each rule replaces a consecutive block in place. All letters not involved are preserved.

* Include in B_m every word of m letters F(r,a), with a single common r satisfying 0 < r < K−1 and independently chosen a. Take H = 0. Carry r as a permanent index in all rules.
* For every permutation (a,b,c) of (1,2,3) and i < h < j with j−h = p_a and h−i = p_b, use the following two replacements leaving H unchanged.

        B_(m−2) → B_m     F(h,c)                 → G(j,b) G(i,a)
        B_(m−1) → B_m     F(i,a) F(j,b)          → G(h,c)

* For any k ≥ 1 and any nonempty block of letters G(i,a) all with the same i, replace that block in B_(m−k) by any k letters F(i,b) with that i. If R is the sum of the v_a over the old block minus the sum of the v_b over the new block, replace H by H+R².

In the split, the left and right endpoint weights are j−h = p_a and h−i = p_b. In the merge they are interchanged. The first incoming letter in a merge is opposite the right endpoint, of weight p_a.

Read a state precisely when its word consists of a nonempty block of G(j,a) followed by a nonempty block of G(i,b), with i = 0 < r < j. Types within either block may vary. Record its H in U_m.

For an integer polynomial H of degree at most four obtained here, let d(H) be 1 if it vanishes somewhere in the indicated open interval, 0 otherwise. One may use the following purely rational rule. Accept H = 0. For nonconstant H compute gcd(H,H') over the rationals. Since H is a sum of squares of quadratics, every real zero is a multiple zero. When the gcd has degree 3, H is a fourth power of a linear polynomial times a constant. Otherwise the gcd has degree at most two. Check its real roots for strict inclusion by rational comparisons and squaring. Reject a nonzero constant.

**Recurrence theorem.** With C the positive sums of two integral squares (zero summands allowed), three times a positive square or six times a positive square, we have

    S = C ∪ { n ≥ 1 : ∑ over the four rows ∑ over H in U_(3n) of d(H) > 0 }.

The alphabet has at most 270 letters. For any one state at m, the sum of absolute values of the coefficients of H is at most 9m². In particular at most (18m²+1)^5 different H occur in U_m for any row. This bound is for the output and does not bound the number of intermediate words by a polynomial.

## 2. Why four rows suffice

Every count in the classical set occurs. For a square use a triangular grid of that order's square root. If both $a,b$ are positive, the altitude to the hypotenuse of a right triangle of legs $a,b$ gives two similar triangles with scale ratio $a:b$. Subdivide them with the grids of orders $a,b$ to get $a^2+b^2$ congruent pieces. Cutting an equilateral triangle from its centre to the vertices gives three congruent pieces. Bisecting those symmetrically gives six. Grids give their square multiples.

The classical similar, right and commensurable restrictions [1,2] imply that outside the classical set the tile is not similar to the target, is not right-angled, and its three angles are not all rational multiples of π. We give the remaining reduction for clarity, following the inventory argument of Paliy [6, §§2–4]. The same angle list follows from Laczkovich’s classification as reproduced in [3, Table 1].

Order the tile angles A,B,C' by decreasing total multiplicity at the three target corners. These totals have the form (u,v,0) with u ≥ v and u+v ≥ 3. Otherwise each angle occurs exactly once and the target is similar. Subtract (1,1,1) from these totals to obtain a nonzero homogeneous relation d = (u−1,v−1,−1). All rational homogeneous relations are multiples of d, since two independent ones would give rational ratios among the angles. At any other vertex the angles of actual tile corners sum to sπ with s = 1 or 2. At a T-junction the straight-through angle is omitted. Hence the multiplicities there are s(1,1,1)+k d with integer k by the third coordinate. Summing over vertices gives n(1,1,1), and so 1+∑ k = 0 by independence of d and (1,1,1). A negative k exists, forcing u,v ≤ 3.

The possibilities (2,1) and (2,2) respectively give similarity and a right tile. For (2,1) the relation makes A = C' and the three corners are single angles. For (2,2) one has C' = π/2. For (3,0) the angle A is π/3, and we relabel it as C'. Thus (3,2), (3,1), (3,0), (3,3) respectively give the four rows

    2A+B = C',     2A = C',     A+B = 2C',     2A+2B = C'.

No rationality theorem for the side lengths is needed.

As in Paliy [6, §4], up to scaling the sides opposite these three angles range precisely over v(x) on I. In the first row write δ = (π−A)/2. Then C' = π−δ and x = 2 cos δ = 2 sin(A/2) lies in (0,1). The sine law gives (x,1−x²,1) and conversely every such x arises. In the second row take x = 2 cos A, so the sine law gives the second triple. In the last two rows normalize b = 1 and set x = c−a. From c² = a² ∓ a + 1 we have a = (1−x²)/(2x±1). The strict triangle inequalities give |x| < 1 and positivity gives the stated intervals. Conversely the positive triples have angle C' equal to π/3 or 2π/3 by the cosine rule.

Replace the three true angles by p_a π/K. This substitution preserves every sum equal to π or 2π on the original tile, by linearity and the unique relation. The reverse implication holds for all nonnegative sums equal to either π or 2π on the substitute, for all shapes in the row. Here is a small exhaustive proof. For each row and each integer u from 0 to floor(2K/p_1), take v from 0 to floor((2K−u p_1)/p_2). If w = (2K−u p_1−v p_2)/p_3 is integral, (u−2,v−2,w−2) is a multiple of the row relation. Here are the complete lists, also checked by [recurrence.py](recurrence.py).

| Row | Nonnegative triples giving 2K |
| --- | --- |
| 1 | (0,1,3), (2,2,2), (4,3,1), (6,4,0) |
| 2 | (0,2,3), (2,2,2), (4,2,1), (6,2,0) |
| 3 | (0,0,6), (1,1,4), (2,2,2), (3,3,0) |
| 4 | (0,0,3), (2,2,2), (4,4,1), (6,6,0) |

A sum of π is covered by adding one copy of each angle. We need the reverse implication even at shapes with extra relations.

## 3. From an actual dissection to a word computation

Expand each straight internal interface into a two-bank polygon, as in Paliy [4]. More precisely split the interface at each common endpoint of the two partitions of the interface by whole tile sides. A remaining block has one list of sides on one bank and another on the other bank. Separate the two lists topologically, retaining their endpoints in common, and put in a face with angle 0 at the two ends and π at all intervening bank vertices. Even two matching individual sides receive such a digon. Outer sides are left alone. This is a cell decomposition of a disk. Every tile side is one edge. The new faces will be called seams. A straight-through contribution at an original T-junction is now the flat contribution of the seam. The prescribed interior sums remain 2π and the boundary sums remain π away from the three corners.

Make the angle substitution of §2 on this disk. All interior sums and straight boundary sums are unchanged. The three boundary corners have positive substituted angles summing to π. We can assign directed edge arguments, integral multiples of π/K, consistently on the disk. Transport directions by the prescribed turns around each face and by reversing an edge when crossing it. The product of turns around a face is trivial since its exterior turns sum to 2π, also on a seam. The same holds around an interior vertex by its angle sum. These elementary cycles generate all relations on the disk, as one also sees by following paths through the dual faces and contracting them across interior vertices.

Choose a base of the outer triangle. In the substituted directions take the base running from left to right with code r. Choose the top path running from the same left end to the right end, in two successive directions j and i, where i = 0. Thus h = r is the substituted angle at the right endpoint measured in units π/K, and j−r the substituted angle at the left endpoint.  Rotate the cut for selecting the forward semicircle so its codes are 0,...,K−1, with no edge on its boundary. Orient every edge forward. The lower and upper paths on every face now run from the same start to the same finish. A seam has its two paths in one direction. An ordinary triangle has a one-edge path of code h and a two-edge path with codes i,j or j,i, i<h<j.

Direct the dual from the lower path to the upper path through each face, splitting the outside into the input and output. This directed dual is acyclic. Here are details to avoid assuming that substituted directions are the true directions of any metric embedding. No simple directed primal cycle can exist. The region inside would have interior angle sums 2π and face angle sums (degree−2)π, so by Euler its boundary turn has absolute value 2π. At each boundary vertex the signed turn has absolute value less than π because all forward directions lie in one open semicircle and a sector of 0 or 2π would require opposite forward directions. Thus the turns are literal differences of successive forward arguments, which telescope to zero. Each interior primal vertex has incoming and outgoing edges since the full turn has no gap greater than π and no edge lies on the cut. A simple directed cycle in the internal dual would enclose primal vertices and all edges across it would point consistently in or out. Following incoming or outgoing edges in that finite interior would give a primal directed cycle. This proves acyclicity.

Process the faces in a topological order from the base. The exposed edges form one forward path. Here a side is exposed from the moment its lower incident face is processed until its upper incident face is processed. Treat the base as initially exposed and the two upper sides as never consumed. Indeed at each step all lower edges of the next face are exposed and consecutive since they form a directed path and a forward path cannot repeat vertices. Replacing the lower path by the upper one preserves that property. Every exposed side going to a tile is F, every side coming from a tile is G. A seam changes G to F and conserves its true length, so its contribution to H vanishes at the common x. A tile changes F to G according to the displayed rules. Each tile contributes exactly three to m since every fresh letter used and every spent letter produced is counted once. This gives a reading at 3n.

## 4. From a reading to a dissection

Fix a reading and a common root x in I. Every F is consumed by a tile and every G is produced by a tile. Hence m = 3n with n the number of tile operations. The condition H(x) = 0 makes the two banks of every seam have equal positive total lengths. It remains to realize these abstract steps by actual vectors. Crucially, one need not assume the actual vectors stay in the forward semicircle.

Lay out the initial letters consecutively on a straight line in direction 0, using the true lengths v_a(x). Keep a continuous polygonal path with the same endpoints. At each internal point of the path between letters of codes l and q, keep a list of true angles with sum Θ. Give the point the two invariants

    encoded sum of its list = K + q − l,
    direction of outgoing vector − direction of incoming vector = Θ − π  (mod 2π).

Allow π with weight K in a list. Initially each point has a singleton π list. Use separate lists at the two moving end directions of the path, initially empty. As the first direction code rises, the actual first direction rises by the added angles. As the last code drops, the last actual direction drops by the angles added there.

* At a split, build a true tile on the left of the old directed segment. Replace that segment by the other two sides in order. The new peak has a singleton angle of code p_c = K+i−j. At the left and right endpoints append respectively the angles of weights p_a and p_b. These are precisely the changes in outgoing direction and the negative change in incoming direction. The two invariants are preserved.
* At a merge the deleted point has encoded sum K+j−i = 2K−p_c. Appending the angle of weight p_c gives a sum of 2K. By §2 the true sum after appending is 2π. Thus before the merge the true turn was π minus the angle opposite side c. The two consecutive sides form exactly the required triangle with positive orientation. Replace them by the straight chord of length v_c(x). At the left and right endpoints append the angles of weights p_b and p_a respectively.
* In a seam operation every deleted point has encoded sum K and hence true sum π. Consecutive vectors have identical direction. The new letters subdivide exactly this straight segment into the new prescribed lengths. Give all newly created internal points singleton π lists. Endpoint directions and lists are unchanged.

If a point has a π in its inventory, the transfer at 2K uses the K test on the remaining angles, or just two π terms. No topological embedding of an intermediate path has been assumed.

In the final word, internal points within either block have true sum π, so each block runs straight. There are three remaining lists, those at the left endpoint, at the break between the blocks and at the right endpoint. Their weights j−r, K+i−j and r−i are positive and sum to K. Their true totals are therefore positive angles summing to π. In particular the first final direction lies strictly between 0 and π and the last lies between −π and 0. Together the initial path and the reversed final path trace one positively oriented nondegenerate triangle.

Each old path minus its replacement represents the positively oriented boundary of one true tile or the zero chain after subdivision. Sum over the operations and telescope. At every point off the finite set of segments the winding number of the target equals the number of tile interiors containing that point. Overlap or protrusion would persist off the segments and coverage follows by closure. This proves sufficiency even with arbitrary partial contacts.

## 5. Scope

Each letter inserted is charged to m. At most m letters occur in a word. The total number of seam letters, both entering and leaving the seams, is at most m since each letter belongs to at most one seam. Each polynomial in v has coefficient absolute sum at most 3. Hence the sum of absolute values of the coefficients of H is bounded by 9m². The recurrence terminates at every index. Positivity rather than multiplicity is used throughout.

Earlier exact arithmetic algorithms include Paliy’s local pairing sum [5] and his whole-side systems [4]. The proposed distinction is the use of fixed direction codes, a single forward recursion without an input target, and just five scalar length statistics for all shapes and counts at once. There is still an exponential set of intermediate words. The method does not give simple ranges for the familiar norm families or an efficient test at large n.

One can keep at most three coefficients instead of five. Store the primitive gcd over the rationals of all nonzero seam differences R, with a fixed leading sign. Use 0 if all are zero. On adding a seam take another gcd. Right away discard a nonzero constant or a polynomial with no real zero in the specified interval. At degree two the gcd is the primitive normalization of one R. At degree one its two coefficients are bounded by the rational root theorem applied to one R after factoring off any powers of x. Thus this variant uses at most (6m+1)³ different polynomial values at grade m. It does not bound the number of words by this estimate.

### Growth even among successful words

For each row, choose $r=p_2$. The gate with $i=0$, $j=p_1+p_2$ splits a fresh letter of type 3. Thus the literal implementation at cutoff $N$ constructs at least $3^N-2^N$ distinct initial states for that single value of $r$, counting all initial words of length $N$ with this letter. These states alone would number more than $10^{3272}$ for $N=6859$. Most need not extend to readings. This explains a limitation of that implementation only.

Even restricting to states that do extend to readings, the word set can be large. Take the 480-piece example in §6, and refine each tile by the grid of order $k$. The new count $480k^2$ is outside the classical set by the odd valuations at 3 and 5. Fix a marked base and an initial face in a topological ordering of the original dissection. It is a tile with a single input edge on the base, since no other edges are yet available, and a merge would require different directions. In the refinement the $k$ small triangles along this input edge preserve its angles and codes and each is initially enabled. These are $k$ disjoint splits. The substituted directions are the same as for the original tile, by parallelism in the triangular grid and uniqueness of transport. Any subset can be processed first and the order completed, since these are all minimal dual elements. Taking exactly $\lfloor k/2\rfloor$ of them gives at least $\binom{k}{\lfloor k/2\rfloor}$ different words at a single grade, all with the same letter counts and $H=0$. The selected positions are recovered by reading the original block from left to right, each unselected position giving an F and each selected one two G letters. Every one of these words extends to a reading. This result gives no lower bound for methods that can work directly with collections of words.

## 6. Computational controls

[recurrence.py](recurrence.py) computes the finite angle lists and small initial terms. To reduce work up to N, after each insertion let F be the number of unspent letters. The number of tiles already used is (m−F)/3 since the remaining letters have been paid for. With R tiles left there can be at most 2R fresh letters, at most R at any one direction and at most R new same-direction letters including the current ones there. The initial word needs a possible split. At a vertex of positive bend d, meaning an increase in direction across the vertex, the filled sector K+d is greater than K. Thus the point must disappear and the required total remaining angle K−d must be in the additive semigroup of the three tile weights. The endpoint increments, both used and remaining, lie in the same semigroup. Any spent code strictly between 0 and r inclusive must be recycled before the end. Every such distinct direction requires a new fresh letter. A partial H with no permissible zero can be discarded since it can only increase pointwise.

[replay.py](replay.py) independently extracts a sequence of replacements from integer-coordinate examples, then replays it by the abstract rules alone. The examples include 480 tiles, which is outside the classical set, and the strip construction at 16,200 tiles. See [computations](computations.txt). These are checks on the translation, separate from the proof for all n.

## References

[1] Beeson, No triangle can be cut into seven congruent triangles, [arXiv:1811.09723v5](https://arxiv.org/html/1811.09723v5), Theorems 1, 3 and 4, classical cases only.

[2] Beeson, Tilings of an Isosceles Triangle, [arXiv:1206.1974v7](https://arxiv.org/html/1206.1974v7), Theorem 7.10, right-tile case.

[3] Beeson and Zhang, Rationality of certain triangle tilings, arXiv:2604.01314v1, Table 1.

[4] Paliy, Four equations per dissection scheme, https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/SHAPES.md

[5] Paliy, One coefficient test across the thirteen rows, https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/global/POLYNOMIAL.md

[6] Denis Paliy, Deciding congruent triangle dissections with a quadratic list of shape pairs, https://github.com/DenisUkranian/erdos-634-tilings/blob/732ed993812d36e71bd32a4890e72dccf09dae18/paper/EP634_Angle_Classification.tex .
