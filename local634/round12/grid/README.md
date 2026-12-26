# Concentration of attachments at cyclic distance nine

Tony Montero Canete · [Erdős 634](https://erdosproblemaday.com/problem/634)

Use either isosceles candidate at 6859. The sides of the tile are $9D,19,10D$ with $D=9$ in double angle and $D=10$ in theta. Use the [owner tree](../../current.md) and [signed conventions](../../round9/tree/README.md#1-terminal-owners). A root owner is an owner incident to the identity label. Its branch includes all owners farther down through it. The current is the signed number of short sides divided by 19, with positive traversal in direction $d_i=(-w)^i$.

**Theorem.** Suppose every nonroot owner is terminal and attaches to its parent at coordinate 9 or 10 in the parent's cyclic factor of order 19. Then the following hold.

* Exactly three root owners occur and every short side at the identity has positive traversal. Each child has just one lower index.
* In theta exactly one root owner has descendants. It has at most two children, at distinct labels. Its branch carries at least 10 units of current out of 19.
* In double angle there are at most two nonroot owners in total. If two root owners have descendants the three branch currents are $9,9,1$. If there are siblings the currents are $17,1,1$.
* Across all children there are at most $19\cdot31$ tiles in either family. At most one child can have nonzero current, and then its current is $1$ or $-1$.

The [axis rounding argument](rounding.md) strengthens this conclusion. It rules out siblings and two branches with descendants in both families, and raises the minimum branch current by one.

No assumption about the number of siblings, the number of indices, the number of T-junctions or signs at the identity is required. The theorem leaves open both the remaining trees under the hypothesis and other attachment distances and depths. The [end support test](contacts.md) gives separate bounds for a specific type of 76-tile child with two long gaps.

## 1. Splitting the signed counts at one link

Fix a nonidentity attachment of coordinate $r$ in a parent of axial class $p$ modulo three. Sum the children's directed boundaries in units of 19, encoding a directed length along $d_i$ by the coefficient at exponent $i$. Use the [two exact transfer identities](../../round9/tree/transfer.md). Write $b_k$ for the signed short count of the parent at the attachment in lower index $k$. The coefficients at $k+1,k+2$, for $k\equiv p$, add to $-b_k$. Thus **each child index contributes individually** to the list $b_k$ by taking these negative coefficient sums. Let $G$ denote the sum of those $b_k$ with $(-1)^k(2r-19)=1$ and $H$ the sum of the others. Indices in $G$ have the attachment at phase 10 in the order reversed at odd indices. From there the forward gap to the root is nine. Indices in $H$ have phase 9.

Define $S$ to be the sum of the child currents. Set
$$
 W=G+H+19S,\qquad R=(G-H)/19.
$$
These are exactly $W$ and $(2r-19)Z$ in the transfer identities. If $Q$ counts negative short sides at the identity, the two identities at the root give
$$
 2Q+\sum_{\lambda}(M_\lambda-W_\lambda-R_\lambda)=0,              \tag{1}
$$
where $19M_\lambda$ counts the children at that label in tiles.

At child index $j$ write $U,V$ for the signed counts in the hands with the $10D$ side on the lower and upper axes respectively. Set
$$
 J=(U+V)/19,\quad \rho=U-9J,\quad \tau=V-9J.
$$
The [terminal count](../../round9/tree/README.md#1-terminal-owners) gives integral $J$ and $19m$ tiles at this index, where $m$ counts the short sides at the attachment. By pairing at other labels $|U|+|V|\le m$. The coefficients at $j,j+1,j+2,j+3$ are
$$
 (D\rho,V,U,D\tau)\quad(D=10),\qquad (D\rho,U,V,D\tau)\quad(D=9).
$$
For $j\equiv p$ this index contributes $-19J$ to $b_j$ alone, hence zero to $W$ and at most $|J|<m$ to $R$ at an occupied index.

Otherwise the parent's two relevant indices are $k,k-3$ with $k=j+l$ and $l\in\{1,2\}$ chosen so $k\equiv p$. Write $a$ for the signed count in the hand with its short side at exponent $k$, and $b$ for the other. The contribution to $W$ is $a-DJ$. The two exact magnitudes are
$$
 |W_j|=|a-DJ|,\qquad |R_j|=|b-DJ|.
$$
Indeed at $l=1$ the contributions to $b_{k-3},b_k$ are $-D\rho,-b-D\tau$ respectively. At $l=2$ they are $-b-D\rho,-D\tau$. Taking the difference and dividing by 19 gives the second magnitude, since $U+V=19J$.

The two magnitudes are $|\rho|,|\tau|$ in some order. Thus
$$
 W_j+R_j\le |\rho|+|\tau|=\max(|J|,|U-V|)\le m.
$$
By (1) equality is necessary at every occupied index, and $Q=0$. This excludes children of class $p$. At every remaining child index all attachment shorts parallel to a parent axis are positive and all others negative. Indeed $|U-V|=m$ requires opposite signs with no cancellation, and $W_j\ge0$ selects the positive hand since $a-DJ=((19-D)a-Db)/19$. Put
$$
 A=a\ge0,\qquad B=-b\ge0,\quad A+B=m,\quad A-B=19J.
$$
Both $W_j=A-DJ$ and $R_j=B+DJ$ are strictly positive. In the two relevant parent indices the signed totals contributed by this child index are
$$
 G_j=\begin{cases}10B+81J&D=9,\\10B+90J&D=10,\end{cases}
 \qquad H_j=W_j-19J-G_j.                                  \tag{2}
$$
These follow by adding and subtracting the two transfer equations. In particular $G_j>0$, $H_j<0$ by $B\ge\max(0,-19J)$. For $l=1$ the positive term is at $k$ when $D=9$ and at $k-3$ when $D=10$, using the coefficient pairs above. At $l=2$ these assignments reverse. Since each next child index would increase $k$ by three, the positive term would switch parity, which is impossible at a fixed attachment. Each child has consecutive occupied indices in steps of three by the definition of ownership, so it has just one. We henceforth sum (2) over children.

## 2. Two capacities in the parent

In a root owner $P$ let $I_k$ be its current at lower index $k$. Work at this index with phases reversed for odd $k$, and write $P_i,Q_i$ for the unsigned positive and negative departures at phase $i$. The [phase recurrence](../../round9/tree/transfer.md#two-exact-identities) is $P_i-Q_{i+1}=I_k$. Now $Q_0=0$ and all nonzero phases except 9 and 10 have opposite pairing. Thus
$$
 P_{10}=9 I_k,\qquad P_9=10 I_k-(P_{10}-Q_{10}).
$$
The term subtracted is nonnegative by (2), even if both labels occur. It follows that $I_k\ge0$. At an attachment positive departures have capacity $9I_k$ on the $G$ indices and at most $10I_k$ on the $H$ indices. Writing $I=\sum I_k$ gives
$$
 9I\ge\sum G_j,
$$
where the sum includes both possible labels since each $k$ contributes to $G$ at just one. For the entire branch current $L=I+\sum J$ we have
$$
 9L\ge\sum (G_j+9J)
 =\begin{cases}\sum(10B+90J)& D=9,\\ \sum(10B+99J)& D=10.\end{cases}       \tag{3}
$$
For $J>0$ the summand is at least $90J$ or $99J$. For $J<0$ it is at least $100|J|$ or $91|J|$. For $J=0$ it is $10B\ge10$. Hence every branch has positive current, including a terminal root owner by the terminal count with $Q=0$. Three different exterior root owners are required. The global sum 19 gives $L\le17$ for each branch. Consequently at most one child in this branch can have nonzero current, of magnitude one. In terms of $m$ the summand in (3) is $5m-5J$ or $5m+4J$. Thus $\sum m\le31$ in either family in that branch.

## 3. Accounting for the two banks of a child

Let $p_F$ be the number of positive shorts on the blocks owned by a child $F$. All come from its parent, even with siblings, because every positive child short at this label is parallel to an axis of the parent and cannot be on a child's axial block. There is no assumption that the positive count on an individual block is divisible by $D$. For example, the two words of lengths $(19,90,81)$ and $(81,90,19)$ pass the length and phase tests in double angle and have one short on each bank.

The [single-index perimeter inequality](../../perimeter.md) and signed axial sum give
$$
 p_F\ge D\bigg(9-\frac{m-2}{38}-\frac J2\bigg).
$$
Indeed the positive minus negative count on the blocks is $-DJ$. Also $p_F\ge D(B+9J)$. On one of the child axes the signed axial total in short units is $-D(B+9J)$, since the hand count $-B$ contributes $-B-9J$ to one of $\rho,\tau$. Its cancellation requires at least that many positive shorts.

For a **sole** child at its label the parent must supply another $B$ positive shorts. The child's negatives have an exponent axial in neither owner, so pair exactly across a short-only block. No such partner is available inside the child, where the shorts of that hand at this label are all negative. These $B$ partners are distinct from the $p_F$ shorts.

At one label let $G$ be the sum of its $G_j$ and write $G'$ for the sum at the other possible outgoing label of this parent. Positive capacity at the first is at most $10I-\lceil G/9\rceil-G'$. Indeed the indices supplying $G$ use at least $\lceil G/9\rceil$ units of current and have capacity $9I_k$ instead of $10I_k$. The $P_9$ formula subtracts the other label's $G'$ from the remaining capacity.

Thus for the group of children at the first label, write $K=L-\sum_{\rm group}J-u$, where $u=1$ if the other label has children and zero otherwise. We must have
$$
 G\le9K,\qquad
 \sum_{\rm group}p_F+\mathbf1_{\{\text{sole}\}}B
 \le10K-\lceil G/9\rceil.                                       \tag{4}
$$
In the second formula include the $B$ term only for a singleton group. These follow because each omitted child has $G_j+9J\ge10$ and $G_j+10J\ge10$ by (2).

## 4. Small integer check and conclusion

Run `python3 -B local634/round12/grid/check.py` from the repository root. The [check](check.py) lists the possible $1\le m\le32$, $J=0,\pm1$ with $19|J|\le m$, $m\equiv J\pmod2$ and $G_j+9J\le153$. For each it rounds up the maximum of the two lower bounds for $p_F$ above. The minimum over all entries is at least 78, so three siblings exceed $10I\le180$. Inequality (4) is monotone in $L-u$. For one or two children at one label the following are all outcomes needed, allowing even pairs with excessive total $m$.

| Test | Double angle | Theta |
|---|---|---|
| Singleton with $L-u\le8$ | none | none |
| Singleton with $L-u\le9$ | $m=2,4,6,8$, all $J=0$ | none |
| Siblings with $L-u\le16$ | none | none |
| Siblings with $L-u\le17$ | 20 unordered pairs, $J=0$ each, sum of $m$ at most 18 | none |

Every terminal root owner must own an exterior side. Its signed axial sum is $D$ times its strictly positive current, while interior blocks can contribute only nonpositively since all shorts on them are at identity and positive. A root owner with descendants must also own an exterior side. Its signed axial sum is $DI>0$ and any short on its own blocks away from identity belongs to a child with the positive hand there. Thus exactly three root owners occur.

At least one branch has descendants by the [root exclusions](../../round9/consequences.md). The three positive branch currents sum to 19. In theta two branches with descendants would already require 20. In double angle two would require the distribution $9,9,1$, with $u=0$ in both branches. Then both children have zero current and $m\le8$. In either family siblings require $L=17$ and $u=0$. Otherwise one branch with descendants has at most two children. These conclusions and the bound in §2 give the theorem.
