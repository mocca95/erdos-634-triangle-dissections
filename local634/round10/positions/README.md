# Position constraints on interfaces and on terminal triangles

Tony Montero Canete · Partial result on [Erdős 634](https://erdosproblemaday.com/problem/634)

Use either isosceles candidate, with $p=19$, $e=9$, $f=10$, $D=f$ in theta and $D=e$ in double angle. The arguments in §§1–3 also work with odd primes $p=e+f$, $f=e+1$, $e\ge2$ in the same [geometric setup](../../current.md) at scale $p$. We use the [owner and label tree](../../current.md). Call the $p$-side short by convention, even at $p=5$. Orient the boundaries counterclockwise. The positive directions are $d_i=(-w)^i$, so
$$
 d_{i+2}=-(p-D)d_{i+1}/D-d_i .
$$

## 1. A separate count at each transverse residue

Fix an owner $P$ and any occupied label $\lambda$ in its coset. Choose a lower index $m$ of $P$. Measure positions in units of the short side $p$ from a target corner. For an endpoint $v$ of a short side at $\lambda$, take its second coordinate in the basis $d_m,d_{m+1}$, reduced modulo $p$. Denote this residue by $c(v)$.

For the coordinate definition, every true vertex in physical units has both coordinates in $\mathbb Z[1/D]$ by connectedness of the graph of whole edges, the direction recurrence and the integral lengths. Division by $p$ might make a coordinate nonintegral at $p$. For full generality use the following convention **before** reducing it. Group positions by their second coordinate modulo $\mathbb Z[1/D]$ in short-side units. Subtract a common representative for each group. All reductions below are then defined. The result holds separately in each group.

In fact for a fixed label one group suffices. Map each free-product generator, using the [whole-edge convention](../../current.md) of increment $\epsilon(-1)^i\ell/D^2$ along $d_i$ in physical units, to $\epsilon D^2(-1)^j d_j$ modulo $p$ for any lower index $j$ in that owner. This is well defined since $d_{j+3}\equiv-d_j$. Thus the reduced physical displacement on every whole edge equals the image of its increment. For short sides both are zero. By whole-edge connectivity, vertices of a fixed label have the same reduced physical coordinates.

For a short side in $P$ at this label with lower index $j=m+3k$, let $s=\pm1$ be its traversal sign relative to its positive direction. Count it as a forward crossing of the link $x\to x+1$ if $(-1)^k s=1$ and it starts at residue $x$. Otherwise count it as a backward crossing of the link if it ends at $x$.

**Theorem.** Within each group, the forward count minus the backward count is identical on every one of the $p$ links. The same holds separately in each connected component of the closed interface graph constructed below. In particular at $p=19$, at the attachment guaranteed by the [mixed-parent theorem](../../round9/tree/transfer.md), for $P$ its parent, at least one such component visits **every** residue. If one adds over groups and components, the difference on each link is $(-1)^m Z$ in the notation there.

**Proof.** Remove the incidence edge between $P$ and $\lambda$ in the tree. Take the tiles on the side containing $P$ if that side does not contain the root. Otherwise take the other side and reverse all its boundary vectors. Either choice omits the root. At this cut the only owner on the $P$ side that can meet a label on the opposite side is $P$, and the label must be $\lambda$.

Sum the directed boundaries of the chosen tiles. On a block whose axial owner is in the chosen set replace the terms by the negatives of the complementary terms. For this purpose complete the exterior bank by an opposite artificial word of short sides, possible since each exterior length is a multiple of $p$. Every artificial endpoint has the identity label. The axial owner of an exterior side is incident to the root and hence outside the chosen set. Thus the replacement is only needed on interior blocks. On other owned blocks retain the chosen terms. On a short-only block cancel pairs in the same set. All these operations preserve zero endpoint measure at **physical points** since either bank telescopes to the block endpoints.

The resulting graph consists of the short sides of $P$ at $\lambda$, traversed as in their tiles, and segments of length one in axial directions of $P$. Indeed a crossing on an owned block involves a short side with a label common to the axial and short-side owners. If $P$ supplies the axial sides, the complementary shorts are axial in its frame. If $P$ supplies the short side, we retain that side with its own sign. On a short-only match across the cut use the copy belonging to $P$. Any short side of $P$ at $\lambda$ on an axial block belongs to this accounting since its direction cannot itself be an axis of $P$ and the block owner's coset contains $\lambda$. On short-only blocks, reinsert internally cancelled pairs of $P$ at this label if needed. No other owner on the $P$ side can contain this label. This also covers a cut leaving no tiles on the other side.

The recurrence gives $d_{i+2}\equiv d_{i+1}-d_i$ and $d_{i+3}\equiv-d_i$ modulo $p$ in our basis. Axial steps have zero transverse increment modulo $p$. Steps from $P$ have transverse increment $(-1)^k s$, since their exponents are $j+1$ or $j+2$. Each graph edge stays in a single coordinate group. Projecting the zero endpoint measure of any connected component to the residue cycle proves equal signed counts on consecutive links. The total signed count before dividing by $p$ is $\sum_j(-1)^{j-m} b_j$, giving the assertion about $Z$. In particular the residue constraint applies to the actual positions of the transfers, even when the signed sum vanishes. $\square$

## 2. Interpolation between two labels

Fix a lower index $j$ in any owner. In the [rectangle coordinates](../small/README.md#1-matching-the-corners-separately-by-index), both in physical units of $D$, take the ordered axes $-\epsilon w^j,\epsilon w^{j+3}$. Use the sign of the local phase so that the two steps
$$
 (f,0),(0,e)\qquad\text{or}\qquad(-e,0),(0,-f)
$$
increase it by one. Call these two steps $X,Y$ for a particular hand. A rectangle with short diagonal at phase $i$ has a low corner $L$ at phase $i-1$, endpoints $L+X,L+Y$ and a high corner $H=L+X+Y$ at phase $i+1$. A lone triangle is the low or high half of such a rectangle. Its missing corners can be completed virtually without placing any tiles.

Take any interval of consecutive phases $a,\ldots,b$ with $1\le b-a\le p$, allowing $a,b$ to be the same phase after a full turn. Suppose no other owner meets an interior label of the interval. Use all high halves at $a$, low halves at $b$, and paired rectangles at the interior levels. We may partition these objects by their two coordinates modulo $\mathbb Z^2$ since all coordinate steps are integral. Within each part subtract a common origin, scale coordinates by $f^{-1},e^{-1}$ respectively modulo $p$, and write $(x,y)$ for the resulting coordinates of a low corner. Both hands now have increments $(1,0),(0,1)$.

Let $n_i(x)$ count objects of level $i$ at first coordinate $x$ of the low corner, using the virtual one when necessary. We may refine the partition further by the residue $x+y-i$ of that corner. This is preserved in each of the matchings below. Write $Tn(x)=n(x-1)$ for translation on $\mathbb Z/p$.

**Proposition.** There is an integral vector $v$ such that
$$
 n_{a+t}=n_a+(1+T+\dots+T^{t-1})v\quad (1\le t\le b-a).       \tag{1}
$$
For $b-a<p$ the two endpoint distributions determine all intermediate distributions uniquely. In particular they must interpolate to nonnegative integers at every position.

At each interior label, all short sides pair by half-turn, and the [pointwise matching rule](../small/README.md#1-matching-the-corners-separately-by-index) applies. It needs only that label's isolation. Thus the two endpoints of the diagonals at level $i$, as a multiset, equal the highs from $i-1$ and lows from $i+1$ together. Matching preserves the indicated residue because the endpoint coordinate sum is one more than that of the low and the high sum is two more. In the first coordinate this gives
$$
 (1+T)n_i=Tn_{i-1}+n_{i+1}.
$$
Hence consecutive differences translate by $T$, proving (1). For $l=b-a<p$, the kernel of $1+\dots+T^{l-1}$ over the rationals is zero. Multiplying by $1-T$ gives invariance under $T^l$, so a kernel vector is constant by primality and hence zero.

## 3. Complete turns at a terminal owner

For a terminal take $a=0,b=p$, with the attachment at zero. Work within each part just defined. Then
$$
 n_0(x)-n_p(x)=J\quad\text{for all }x,
 \qquad J=-\sum_x v(x).
$$
This strengthens a count of the total difference by recording each low-corner residue separately. There are $p(2m+p|J|)$ actual tiles in the part, where $m=\min(\sum n_0,\sum n_p)$. Indeed the level totals form an arithmetic progression and internal levels stand for two tiles each.

For $J=0$ the entire array has the form
$$
 n_i(x)=A(x)+B(x-i), \qquad A,B\ge0 \text{ integral},\qquad
 \sum A+\sum B=m.                                                \tag{2}
$$
In fact take $v=(T-1)B$ by zero sum and choose the additive constant so that $\min B=0$. Now $A=n_0-B$ is nonnegative by (1), taking $i$ with $B(x-i)=0$. This represents the positions as rows and columns **on the residue grid**, allowing multiple occupation. It does not force straight arrays in the plane.

When $|J|=1$ and $m=0$, assume $J=1$ by negating both physical coordinates and phase if necessary. Then $n_0=1$, $n_p=0$ pointwise. Since $n_1$ has total $p-1$ and $n_{p-1}$ has total one, (1) gives $T^{p-1}v=-n_{p-1}$. Thus $v$ is a single negative unit mass. Up to translation the low corners at level $i$ occupy exactly $p-i$ successive residues, each once. To relate signs, a low triangle of the first hand has its lower edge directed oppositely to the first axis used in §2. For the other hand the lower edge reverses but is the shorter axial side, reversing its sign relative to the short traversal as well. In either hand a high half therefore has short traversal sign $-\epsilon(-1)^j$, and a low half the opposite. Thus at fixed index the sum of the $J$ over its parts is $-\epsilon(-1)^j$ times its signed traversal current. This applies in particular to a terminal of 361 tiles with nonzero current at $p=19$, as a single nonzero part of that size exhausts the population.

## 4. Verification and limit

Run `python3 -B local634/round10/positions/torus.py`. Of the 1,488 connected-transition candidates of the [small-terminal calculation](../small/README.md), 1,344 give two parallel residue lines in (2) and 144 give one of each direction. One can keep even the hands along with the two residues. For each normalized skeleton record at each internal level the multiset of low corners modulo 19 with hands. For each end record the two actual acute corners opposite the short sides, modulo 19 and with hands, keeping the high and low ends separate. These data determine every corner modulo 19, and thus also all the distributions of (1). The 1,488 candidates give 818 distinct records. For each of six records there are **18 distinct triples** of longest exposed axial run and the two junction costs. Each of these six records permits nine distinct junction costs in each family even after fixing the maximum run to one of its possible values. In particular these residue data do not determine the junction cost even with the hands retained. The code counts candidates before any embedding test. It also checks the staircase identities on explicit arrays. Neither the distribution nor the inventory determines how lifts of a residue to different physical points can be joined.
