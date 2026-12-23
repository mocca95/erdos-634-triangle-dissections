# A compulsory strip at a ten-step transverse side

Use local coordinates $x+zy$, with $z=\exp(i\delta)$, $w=1/z$, $2\cos\delta=0.9$. The exterior side lies on $y=0$ and the triangle on $y\ge0$. Either sense along that side can be taken as positive, reflecting the coordinates if necessary. Put
$$
 Q=-w^2=(0.19,0.9),\quad Z=z,\quad \alpha=\pi-2\delta,\quad \beta=3\delta-\pi,\quad \gamma=\pi-\delta.
$$
The angle from $1$ to $Q$ is $\alpha$, that from $Q$ to $Z$ is $\beta$. Edge lengths are $a=90,b=19,c=100$. As in the [run argument](../round3/topword.md), write
$$
 A_1=(90;\beta,\gamma),\quad B_1=(19;\alpha,\gamma),\quad C_1=(100;\alpha,\beta)
$$
with subscript 2 for the reversal.

Take a point $P$ on the exterior side at the start of a $C_1$ run. Suppose the line from $P$ to $T=P+190Q$ has ten 19s on its right bank, facing the positive exterior direction. Suppose that on the other bank it has two whole edges of lengths $m,n$ in order, where $(m,n)$ is $(90,100)$ or $(100,90)$. We require either that $P$ is the initial target corner of angle $\delta$, or that the letter preceding the run ends in $\alpha$ or $\gamma$. This includes runs beginning at either base corner and the maximal runs on the base which begin before the first $A_2$ or $B_2$ in the given reading direction.

**Claim.** The first of the two opposite edges starts with $\beta$ at $P$, so there is a whole edge $PN$ with $N=P+nZ$. Put $M=P+mQ$. If the edge $PN$ is exterior or the other bank on this edge straddles $N$, there is a compulsory strip on the left of the original line. Write
$$
 P_j=P+jnZ,\qquad M_j=M+jnZ .
$$
The following triangles are all supplied, with the entries counting consecutive triangles of each kind, starting at $j=0$.

| $(m,n)$ | Condition | $P_j M_j P_{j+1}$ | $M_j P_{j+1} M_{j+1}$ |
|---|---|---:|---:|
| $(90,100)$ | opposite $PN$ starts with a 90 | 9 | 8 |
| $(90,100)$ | opposite $PN$ starts with a 19 or $PN$ exterior | 9 | 9 |
| $(100,90)$ | opposite $PN$ starts with a 19 or $PN$ exterior | 10 | 10 |
| $(100,90)$ | opposite $PN$ starts with a 100 | 10 | 9 |

Here the opposite bank, when present, starts with a whole edge at $P$ because $P$ is on the exterior. In particular a preceding $A_1$ gives the strip in either order. A preceding $B_1$ gives the strip for $m=90$, whereas for $m=100$ it matches $PN$ exactly. We treat a restriction in that last case below.

## The first angle

The sector available immediately counterclockwise from $Q$ is $\beta$ at the target corner, or $\beta$ after a preceding $\gamma$, or $\alpha+2\beta$ after a preceding $\alpha$. Thus it cannot contain $\gamma$. If $m=90$ the initial angle is necessarily $\beta$.

Suppose $m=100$ and its first angle is $\alpha$. At $M$ it then has angle $\beta$. The point $M$ is straddled along $Q$ since $19$ does not divide 100. In the half-plane of true corners, the second edge along $Q$, of length 90, starts with $\gamma$ or $\beta$. This leaves $\alpha$ or $3\alpha$ between the two corners, necessarily one or three separate $\alpha$ angles. But the first 100 has a 90 from $M$ along $-w^5$ adjacent to this gap. It descends toward the exterior from height 90. The neighboring $\alpha$ would use 19 or 100 in that direction. Both are impossible by the [projection test](../round4/drop.py) at height 90, where index 5 permits only 90. The [check](rail.py) repeats this test. Accordingly the first angle is $\beta$ in both orders.

This gives the triangle $PMN$. Its short side $MN$ has length 19, with $N-M=-19w$ if $m=90$ and $N-M=-19$ if $m=100$. In particular the middle vertex $M$ has height 81 or 90 respectively.

## Starting the strip

Assume now that $PN$ is exterior or $N$ is straddled along $Z$. Since $M$ is straddled along $Q$, neither endpoint admits a straddler on $MN$. Thus its other bank consists of a single 19. At whichever endpoint of $MN$ the first triangle has $\gamma$, the opposite triangle cannot also have $\gamma$, since only a half-plane is available. The mate is the ordinary triangle $MNM_1$.

At $M$ the two angles across $MN$ now use $\alpha+\gamma$, leaving exactly $\beta$ from $Q$ to $Z$. This tile on $MT$ has length $n$ on $Q$ and $m$ on $Z$. Hence on the line $M+\lambda Z$, the bank facing away from the strip starts at $M$ with a whole edge of length $m$, opposite $MM_1$ of length $n$. In particular when $m=90$ the second triangle on $PT$ gives an edge of length 19 between $M+90Z$ and $T$ at height 171.

## Persistence of the two lines

Recall the [purity bounds](../round4/terminal.md). A partition of $100j$ for $j\le8$ uses just 100s, and a partition of $90j$ for $j\le9$ just 90s. The additional sum 900 admits no 19. Indeed the count of shorts must be $10u$, so $19u+9v+10r=90$ and $u+r$ is divisible by nine. For $u>0$ this gives $19u+10r>90$.

On each of the lines $P+\lambda Z,M+\lambda Z$, every supplied chain of length $jn$ therefore ends at a straddler whenever that total cannot have the known different first length. If the first line is exterior, it gives the same half-plane and clamping conclusions without a straddler. Thus both lines are so controlled through $j=8$ for $n=100$ and through $j=9$ for $n=90$. The first line remains controlled at length 900 whenever it is exterior or its opposite bank starts with 19.

Suppose the strip reaches $P_jM_j$ for $j\ge1$ with these controls at both endpoints. At $P_j$ the preceding pair leaves exactly $\beta$ between $Q$ and $Z$. The opposite match of $P_jM_j$ is forced by clamping on both lines and the trivial partition of $m$. Thus the next triangle $P_jM_jP_{j+1}$ is supplied, of length $n$ along $Z$. Whenever $P_{j+1}$ remains controlled, the short side facing $M_j$ is clamped at both ends. Again two $\gamma$ cannot meet, giving its ordinary mate $M_jP_{j+1}M_{j+1}$. These steps prove all four rows of the claim.

## An exception with a long preceding run

Suppose $m=100$ and a preceding $B_1$ supplies the matching 90 on $PN$. If the bank opposite $MN$ from $M$ starts with a length different from 19, then immediately before $P$ there are at least nine consecutive $B_1$ on the exterior. Indeed $MN$ is now horizontal at height 90 and $M$ is a clamped endpoint. The lower bank of the maximal line consists entirely of 19s by [the parallel test](../round4/parallel.md). All have the same ordering with $\gamma$ at the left, and the intervening triangles match. To verify the last assertion, at each junction enumerate the true sectors in the lower half-plane, retaining only those whose downward edges pass the projection test at height 90. The two results in [rail.py](rail.py) have matching lengths at both interfaces with the intervening $\beta$. Each uses the same ordering in both neighboring letters. At the endpoint $M$ we know the ordering by $PMN$.

Since the opposing bank starts differently and was clamped at $M$, at least ten such lower letters are required by purity of $19j$ through nine. Their successive tips on the base therefore give at least nine consecutive ordinary 19s ending at $P$, all $B_1$. This last argument does not address the matching 19 on $MN$.
