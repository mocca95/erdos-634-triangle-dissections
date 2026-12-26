# The geometry and junction cost of 38- and 76-tile terminals

Tony Montero Canete · Partial result on [Erdős 634](https://erdosproblemaday.com/problem/634)

In either of the remaining isosceles families at 6859, let $F$ be a terminal owner not incident to the root. Use physical lengths $9D,19,10D$ with $D=9$ for double angle, $D=10$ for theta. A short edge has length 19. The others are called axial.

**Theorem.** If $|F|=38$ or $76$, the blocks owned by $F$ contain at least $18D+34$ distinct interior T-junctions. There is also a straight interval on which $F$ faces a bank of at least $8D$ consecutive outside short edges for 38 tiles, or at least $7D$ for 76 tiles. These shorts are all at the attachment label. There is no sign restriction and other children at that label are allowed.

In particular the [junction accounting](../area/README.md#3-charging-positive-block-imbalances) gives $T\ge890$ in double angle or $T\ge919$ in theta if there is even one such owner. Indeed the baseline on the owned blocks sums to zero here, as explained below. The result gives necessary conditions only.

## 1. Matching the corners separately by index

Use the [direction and phase conventions](../../current.md) and [terminal counts](../../round8/theta/README.md#2-component-counts). Write $j$ for a lower index, so the two axes have exponents $j,j+3$. Distinct occupied indices in $F$ differ by multiples of three. An owner is terminal when it has no descendant owner in the rooted label and owner tree. Its attachment label $\lambda$ has coordinate zero in its cyclic factor of order 19.

At each index $j$ the current $J_j$ is zero, since otherwise that index costs at least 361 tiles by the terminal count. Thus at every phase there are $m_j$ tiles of each departure sign, counted by the phase of the short edge, with $\sum_j m_j=|F|/38$. In particular the signed tile total vanishes at each index, and so do the signed totals for each of the three lengths summed over all directions. Hence the block parameters satisfy $\sum x=\sum y=0$ on the blocks owned by $F$, by summing $A=-x+10y$ and $C=-x-9y$ there. All axial edges of $F$ lie on those interior blocks. Their baseline $\sum(Dx-17y)$ vanishes. The actual number of T-junctions there can therefore be used in full as an excess over the global baseline.

At a true vertex with nonzero phase all true corners belong to $F$. Each incident short edge pairs exactly with a short edge of a half-turned tile of the same index and hand, giving a parallelogram. Let $\beta$ be the angle opposite the short side. Replace each pair of corners at a diagonal endpoint by its single sector of angle $\pi-\beta$. The other sectors have angle $\beta$. The fan totals $\pi$ or $2\pi$, since the vertex is not a target corner. Irrationality of $\beta/\pi$ gives one or two sectors of each type, respectively.

**Matching rule.** At any such point the two types occur equally often *at each individual index*. Indeed two adjacent supplementary sectors have the same unordered pair of unoriented axes, which determines the index. In the full fan, cyclically alternating sectors can be paired consecutively. In the other cyclic order, pair sectors across the two changes of type. This is a pointwise version of the [continuation argument](../area/README.md#1-continuing-an-axial-edge).

Use coordinates separately for each $j$ in the basis
$$
 p=-\epsilon D w^j,\qquad q=\epsilon D w^{j+3}
$$
of the [tile lists](../../current.md). The angle between the vectors is $\beta$, and each has length $D$. A paired parallelogram becomes an axis-parallel rectangle. Choose the phase sign at this index so that $(10,0),(0,9)$ both increase it by one. This is possible since the two axis unit steps have opposite increments and $9\equiv-10\pmod{19}$. Define
$$
 (X_+,Y_+)=((10,0),(0,9)),\qquad (X_-,Y_-)=((-9,0),(0,-10)).
$$
The sign here selects the shape of the rectangle. Both steps in either pair increase the phase by one. A rectangle with short diagonal at phase $i$ has a corner $L$ at phase $i-1$, endpoints $L+X,L+Y$ of that diagonal, and opposite corner $H=L+X+Y$ at phase $i+1$. The ordered pair $(X,Y)$ is one of the two above.

At fixed $j$, the levels $1,\ldots,18$ each consist of $m_j$ rectangles. At level zero keep the $2m_j$ tiles as individual triangles, whether paired or not. There are $m_j$ supplying a corner $H$ at phase 1 and $m_j$ supplying $L$ at phase 18, since the two lower-edge departure counts agree. Write $E_i,L_i,H_i$ for the multisets of diagonal endpoints, low corners and high corners at level $i$ respectively. The matching rule gives the pointwise identities
$$
 E_i=H_{i-1}\uplus L_{i+1}\qquad(1\le i\le18),                         \tag{1}
$$
with $L_{19}=L_0$. Choose bijections realizing all these multiset equalities.

Every exposed axial length of $F$ is faced by whole outside short edges at $\lambda$, by the [terminal block argument](../../round9/tree/README.md#1-terminal-owners). In particular opposite short edges cannot overlap in positive length on a block owned by $F$. Each outside short edge there faces axial edges throughout its length. Thus a maximal contiguous interval of exposed axial sides with the same bank orientation has physical length divisible by 19, even if a point contact occurs along it.

## 2. Straight arrays

Between levels $i$ and $i+1$ for $1\le i\le17$ join the rectangles matched by (1), using both $H_i$ and $L_{i+1}$. Each rectangle has one outgoing edge across that transition. If $m_j=1$, the two rectangles match reciprocally. For $m_j=2$, any disconnected transition consists of two reciprocal pairs, since each component meets both levels.

In a reciprocal pair one has $L'=L+X$ or $L+Y$ and $H=L'+X'$ or $L'+Y'$. Subtracting shows that the hands are equal and that the step from $L$ to $L'$ is one of the two axial vectors. At the middle of any three successive reciprocally matched rectangles the step cannot switch axes. The incoming and outgoing neighbor must use distinct endpoint occurrences of this rectangle by the bijection in (1). Thus if there is no connected transition with $m_j=2$, all rectangles form one or two straight arrays, each with its two end triangles from (1). This includes the case of two distinct indices.

After interchanging axes and reversing both if needed, an array consists of 18 rectangles of width $r$, height $h$, placed side by side from $(0,0)$ to $(18r,h)$, where $\{r,h\}=\{9,10\}$. The first triangle has its $\beta$ corner at $(0,h)$, the last at $(18r,0)$. At the first end the other vertices are either
$$
 (-r,h),(0,0)\quad\text{or}\quad (h,h),(0,19).
$$
The other end has the half-turned choices about the center of the row. This follows by assigning either hand to the unmatched $H_0$ or $L_{19}$.

Consequently, in coordinate lengths, the array by itself has two long exposed banks parallel to the row. Each has length $19r$ or $18r-h=19(r-1)$. Each shortening contributes a transverse bank of length 19 at that end. Its total axial boundary in physical units is $2r\cdot19D$.

For two arrays, at least two long banks on distinct lines remain wholly exposed in their union, up to isolated point contacts.

* If the rows are parallel, take the uppermost upper bank and the lowermost lower bank in a common normal direction. Only the two long banks of each array are parallel to its row. No opposite lower bank can reach the uppermost upper bank, and conversely.
* If the indices differ and the rows are nonparallel, at most one axis direction is shared. At least one row direction is unshared, leaving both its long banks exposed.
* For nonparallel rows at the same index, one array's long banks can only meet the other's transverse banks along intervals. The two long lines are $h$ apart in the transverse coordinate, while the possible transverse lines of the other array are $18r'$ apart in that same coordinate, where $r'$ is the other width. At least one long bank survives from each array.

There are at least $18D$ outside shorts in total on the owned blocks. For one array this follows from its boundary. For two arrays at the same index it follows from the [single-index perimeter inequality and parity](../../perimeter.md), giving an even number at least $18D-2D/19$. For distinct indices the total before cancellation is $2D(r+r')$ in units of 19. Only a shared axis permits cancellation. If it is the row direction for both, at most one pair of oppositely facing long banks overlaps, removing at most $2D\min(r,r')$. Otherwise at most two transverse banks of one array can cancel, removing at most $4D$. These bounds suffice.

Both ends of each wholly exposed long bank have attachment phase. Indeed they are either short endpoints of the end triangles or the extreme rectangle corners $L_1,H_{18}$. An opposite short edge on the line has this phase too, so it cannot straddle either end. The distance between these positions from a common block start would have to be a multiple of 19 by scalar phase. This also applies if a second array touches the endpoint or extends its line. Each wholly exposed long bank gives one block with at least 19 axial edges. For length $19r$ the 19 equal axial steps have no interior common breakpoint with the opposite short steps, by coprimality. For length $18r-h$ the 18 equal steps on the row face the end triangle's axial step of length $h$ at one end and the outside short steps along the rest. The two partitions of this longer interval of coordinate length $18r$ have no interior common breakpoint. Indeed, measuring from the exposed end, none of $krD$, $1\le k<18$, is divisible by 19, and the terminal step has no interior breakpoint. The end triangle contributes the nineteenth axial edge.

Every owned block has at least two axial edges, by the equations for $A,C$ above. The junction count on each block is the number of short edges plus the number of axial edges minus two. The two distinct long blocks therefore add at least 34 to the count of outside shorts. This proves both conclusions for the arrays.

## 3. Connected transition at one index

The remaining case has $m_j=2$ at a single index. The following finite exhaustion uses only integer arithmetic. Run `python3 -B local634/round10/small/check.py` from the repository root. The [verifier](check.py) implements these steps.

1. For a connected transition try the $2^4$ hand assignments. Inject the two occurrences $H_i$ into four endpoints $E_{i+1}$ and the two $L_{i+1}$ into four $E_i$, independently, giving $12^2$ choices. Each equality determines a difference between two rectangle origins $L$. Set one origin to zero, propagate through the four vertices, require connectivity and consistency, and discard interior overlaps. Sort within each level and translate the first origin to zero. This gives **48** seeds.
2. Place the seed at any of the 17 transitions. Given two successive levels, the lows of the next are forced by subtracting the first level's highs from the second's endpoints. Try all four hand assignments, require disjoint interiors and that the new endpoints contain the preceding highs. Extend backwards by reversing level order and negating coordinates, which exchanges $L$ with $-H$ and preserves hands. Deduplicating gives **176** sequences of 18 levels.
3. At either end subtract the already assigned corners in (1). For each remaining $H_0$ or $L_{19}$ choose either hand. Test disjoint interiors by projections onto the normals of all polygon edges. To recover exposed axial intervals sum the oriented unit segments of the 36 rectangles and four triangles in coordinate order. Interior matches cancel. All coordinates are integers by connected propagation and (1). Thus the divisibility of physical lengths by 19, with $\gcd(D,19)=1$, requires each oriented run to have coordinate length divisible by 19. This leaves **1488** candidates. These are geometric filters only.
4. Insert outside short steps along each such run after scaling axial units by $D$. On each line group all axial and inserted edges by connected components of positive-length interval overlap. These are precisely the blocks, since a common endpoint of the two partitions cuts the interval exactly when no edge straddles it. Count the edges in each block minus two.

The smallest longest run is $7\cdot19D$ in physical length, attained by eight candidates. The smallest total junction counts are 196 at $D=9$ and 214 at $D=10$, each attained by eight candidates before any further embedding constraints. In the eight cases attaining the shortest maximum the two costs are 200 and 218 respectively, so in either family a terminal as in the theorem must have a run of at least $8D$ or at least $18D+38$ junctions on its blocks. This finishes the finite case. $\square$
