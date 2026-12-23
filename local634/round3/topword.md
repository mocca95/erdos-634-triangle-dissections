# A short horizontal wall ending at the straddler

Use the last case of [the turned collar](turned.md). Write $A=(0,1710)$. The upper bank of $CA$ consists of whole edges. Indeed $A$ is on $XO$ and the straddling edge at $C$ lies on $CP$, so no edge straddles either endpoint horizontally. At $A$ the available angle above the wall is $\delta=\alpha+\beta$. At $C$ the available angle between the wall toward $A$ and the continuation of $PC$ is $\alpha$. The upper bank tile there must show $\alpha$. The opposite tile along that continuation straddles $C$ and extends exactly 80 or 90 beyond $C$, by the last case of the cut analysis.

**Claim.** This wall requires at least nine edges of length 100 on its upper bank.

We use the short-run method of [Bonfioli](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/paper/erdos634_primes_and_N200.tex#L424-L515) and the version for internal banks in [Paliy, BAND §1](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/BAND.md). For clarity the precise local argument needed here is included below. A straight line on the other side of a bank can supply the same obstruction to continuing a slant as an exterior side.

## The local run argument

Read a bank in either direction and take the tiles on one fixed side. Use the six letters for length and ordered angles
$$
 A_1=(90;\beta,\gamma),\quad B_1=(19;\alpha,\gamma),\quad C_1=(100;\alpha,\beta),
$$
with subscript 2 denoting the reverse. Write $p,q$ for the vectors of lengths $100,19$ from the $\alpha$ vertex of a $C_1$ tile, so $p$ runs along the bank. The triangle with vertices $R,R+p,R+q$ is called an up cell. Its slant from $R+p$ to $R+q$ has length 90. The down cell completes the parallelogram.

Say an up cell is protected to depth $k$ when

1. no edge straddles $R+q$ on a line parallel to $p$ or to the slant,
2. if $k>1$ and the down cell and the up cell at $R+q$ are present, this last up cell is protected to depth $k-1$.

This is the zero-extension special case of the admissible starts in BAND. A straddle means a tile edge containing the point in its relative interior. Different straight lines of edges cannot both straddle a given point. A chain of up cells giving steps $q$ from $R$ is protected for $k\le8$ if the opposite bank begins there with a whole 90 or 100. Indeed each supplied prefix of $j\le k$ steps has length $19j$, represented only by $j$ short edges. Thus its endpoint is straddled on the line of $q$, giving both requirements recursively. At $C$ the same conclusion holds when the first $q$ is along the straddler. In this case none of $19j$, $1\le j\le8$, belongs to
$$
 (80+S)\cup(90+S),\qquad S=\langle 19,90,100\rangle_{\mathbb N_0}.
$$
Indeed $19j\le152$ and neither 80 nor 90 is divisible by 19, so the remaining distance cannot be a sum of edges.

Another protected start occurs when the opposite true corner along the first $q$ at $R$ shows $\alpha$ or $\beta$. Only the case of another 19 needs checking. Then two $\gamma$ angles meet at $R+q$, leaving less than $\pi$. If the down cell and the next up cell are present they use $\beta+\alpha$ there, leaving $\alpha+\beta$ for the other neighbors. Thus the start test repeats with a true $\alpha$ or $\beta$ opposite the next $q$, proving protection by induction.

**Short-run lemma.** Suppose a run of $k\le8$ consecutive $C_1$ begins protected to depth $k$. At its last $\beta$ point suppose the bank opposite the last slant begins with a whole edge there. That edge must have length 90.

Here are details of the descent. In lattice coordinates $R+ip+jq$ put $Z_t=(k-t,t)$. We rule out by induction on $k$ the following obstruction. Whenever the consecutive slants from $Z_0$ to $Z_t$ for $1\le t\le k$ are present on the run side, $Z_t$ is straddled by an opposite edge on this diagonal. A first opposite length different from 90 would give exactly this obstruction. Indeed for $t\le8$ the only representation of $90t$ uses $t$ edges of length 90. The number of 19s would be a multiple of ten, and $90t=190m+90x+100y$ implies $m+y$ divisible by nine, which is impossible for a positive $m+y$ at these sizes. Similarly $100t=190m+90x+100y$ with $t\le8$ forces $10\mid m+x$ and hence $m=x=0$.

For $k=1$ the obstruction violates protection. At each earlier junction of a longer run the preceding slant must have a matching 90 by the shorter-prefix assertion, since the continuing bank prevents a slant straddle at its start. Such a match has either $\gamma$ or $\beta$ at the junction. In the latter case the two $\beta$ angles and the next $\alpha$ leave $2\alpha$ in this half-plane, giving a protected start for the next up cell. This shorter suffix would have the same diagonal obstruction. Thus all these matches are the standard down cells.

Their tops give a segment of length $100(k-1)$ from $R+q$ to $Z_1$. Neither end permits a horizontal straddle, by protection at the first and the diagonal straddle at the last. Every such raised segment is parallel to $XY$ strictly above it, hence has an opposite cover in the ambient triangle. That cover is all 100s by uniqueness. At $Z_1$ the old $\gamma$ and down cell's $\alpha$ leave $\beta$ beside the straight sector. The cover therefore ends with $C_1$. Take its terminal $C_1$ run. If it is the whole cover, protection follows from condition 2. Otherwise the preceding $C_2$ leaves $\alpha+2\beta$ between its $\alpha$ and the new $\alpha$, giving an $\alpha$ or $\beta$ neighbor opposite the first $q$. Thus in either case this shorter run is protected and inherits the diagonal obstruction, since every prefix of its diagonal extends the supplied slant $Z_0 Z_1$, inheriting the obstruction at $Z_2,Z_3,\ldots$. This proves the lemma.

## Reading the wall from $C$ to $A$

Suppose the number of 100s is at most eight. Every run of $C_1$ starting at $C$ is protected as shown above. A run starting after an angle $\gamma$ is protected by the remaining $\beta$ across its first $q$. A run starting after an angle $\alpha$ is protected because the remaining angle is $\alpha+2\beta$, smaller than $\gamma$.

Such a run cannot end at $A$: the remaining angle would be $\alpha$, whereas the slant match needs $\beta$ or $\gamma$. At an internal end its next letter cannot start with $\gamma$ or $\beta$, since the angle left between that and the final $\beta$ is respectively $\alpha$ or $3\alpha$. Neither contains a $\beta$ or $\gamma$ sector in the angle counts. The same argument holds in reverse for a protected run of $C_2$. It cannot terminate at $C$ in that reading since only $\alpha$ is available there. The slant match test is applicable at internal junctions because the horizontal bank continues on both sides. At $A$ the required match would start inside the target corner, so its opposite edge also starts there.

There is no first occurrence of $A_2$ or $B_2$. Its starting $\gamma$ cannot occur at $C$ or after another $\gamma$. After $C_1$ the preceding maximal run would be protected, since no $A_2,B_2$ precedes it and the preceding letter, if any, ends with $\alpha$ or $\gamma$. After $C_2$ read that maximal run in reverse. The $\gamma$ at the junction gives protection. The run cannot reach $C$ or meet an earlier $A_1,B_1,C_1$ since these end with $\gamma$ or $\beta$.

Finally the last letter at $A$ cannot end with $\gamma$. A terminal $C_1$ run is protected and has already been excluded. A terminal $C_2$ run read backwards starts protected by the remaining $\beta$ at $A$ and leads to the same contradiction as before. This exhausts the letters.

In fact $|CA|=1691=89\cdot19$ and
$$
 90u+19r+100v=1691
$$
implies $9u+10v=19m$ with $m\le8$, hence $u=v=m$. This contradicts the preceding argument and excludes the remaining position.
