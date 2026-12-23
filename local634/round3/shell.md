# A removable mixed layer around the extremal grid

Use the conventions of [the height argument](../height_minus2.md). Put $e=f-1\ge2$, $L=b=e+f$, $a=ef$, $c=f^2$, $p=fz$, $q=-fw^2$. Introduce grid coordinates $(u,v)$ on the physical basis $(-ep,-fq)=(-az,cw^2)$. Thus a positive $B_{-1}$ triangle has vertices $(0,0),(1,0),(0,1)$, and a vector of length $b$ in physical direction $+1$ has coordinates $(1,-1)$. Write $R=(1,-1)$.

Fix integers $n\ge1$ and $1\le m\le e$. Set $N=nL$, $s=mf$, and take the trapezoid
$$
 Q=\{u,v\ge0,\quad s\le u+v\le s+N\}.
$$
It admits two exact fillings. The first is the ordinary grid of $B_{-1}$ triangles, obtained by dividing the unit squares along diagonals parallel to $R$ and retaining the part in $Q$. This gives
$$
 (N+s)^2-s^2=N^2+2mfN.
$$

## An alternative filling

Put $C=(mc/L,ma/L)$, so $C_u+C_v=s$. Use the ordinary $B_{-1}$ grid translated by $C$ in
$$
 U=C+\{u,v\ge0,\ u+v\le N\}.
$$
In $Q$ the two remaining strips are
$$
 D_{-3}=C+[0,N](1,0)+[0,ma/L]R,\qquad
 D_0=C+[0,N](0,1)-[0,mc/L]R .
$$
Indeed on $u+v=s+\lambda$, $0\le\lambda\le N$, the intervals in $u$ are respectively
$[C_u+\lambda,s+\lambda]$ and $[0,C_u]$, leaving the interval $[C_u,C_u+\lambda]$ of $U$. The strips have disjoint interiors, including at the short end where the two strips meet just at $C$.

Divide the first strip into $m$ layers by shifting along $R$ in steps $a/L$, physically $+a$. Across each layer divide the long edge into $ne f$ steps of size $L/a$, physically $-bz$. Each resulting parallelogram has sides parallel to $a$ and $bz$. Split it using the diagonal $cw^{-3}=-a-bz$, producing two $A_{-3}$ triangles of opposite signs. The outer $b$ side of each layer has positive tile sign, and the inner side has negative sign. For the other strip shift by $-c/L$ times $R$ per layer and divide the long edge into $nf^2$ steps of size $L/c$, physically $bw^2$. Use the diagonal $aw^3=-c-bw^2$ to produce opposite $A_0$ triangles with the same outer and inner sign rule. Hence the total is $N^2+2mn(ef+f^2)=N^2+2mfN$ as required.

All interfaces now have explicit bank words. On the two outer axial sides and again on the sides against $U$ these are $b^{nef}$ against $a^N$ and $b^{nf^2}$ against $c^N$, whenever the exterior uses the ordinary surrounding grid. Along the outer slanted edges the words, read in order of decreasing $u$, are
$$
 a^m b^N c^m\ \text{against}\ b^{N+s},
 \qquad a^m c^m\ \text{against}\ b^s .
$$
Each has no interior common breakpoint. Indeed $a,c$ are units modulo $L$, $m<L$, and $ma+ic$ is divisible by $L$ for $0\le i\le m$ only if $i=m$, since $a+c=fL$. In particular the $N$ slants of $U$ encounter no requirement to meet a common endpoint at either end of their run. The ordinary grid outside $Q$ supplies all corners and all boundary sectors because $Q$ is a union of grid triangles. This verifies simultaneous contact along both slants and both axes.

## A finite collar with explicit owners

For clarity take a rectangle $[-K,2K]\times[-K,3K]$ in grid coordinates, with $K$ a multiple of $L$ greater than $N+s$. Use the ordinary grid everywhere outside $Q$. Impose the usual whole-side joins on its four exterior sides. This is a local model, with the rectangle serving only to exhibit the owner and label behavior. It makes no claim to tile the required isosceles triangle.

All the exterior grid tiles belong to one owner $H$ of index $-1$. Indeed the bands $j<u+v<j+1$ split into components outside $Q$. Each component meets a rectangle side along a positive interval. Within it a generic segment of constant $u+v$ crosses only shared axial sides, and encounters every triangle of that component since each triangle spans the whole band. For a band cut by $Q$, each surviving interval reaches its respective rectangle side. The exterior side joins unite the sides meeting at $(-K,-K)$ and those meeting at $(2K,3K)$ by the corner triangles. A band with $N+s<j$ and $j+1<2K$ connects the opposite $u$ sides whenever $j>K$. For instance take $j=K+1$.

For $n=1$, all $N^2$ triangles inside $U$ belong to a second owner $I$. Indeed each band reaches the horizontal side, where all $L$ long edges lie on a single block against $b^{ef}$, since $\gcd(a,L)=1$. For general $n$ there are $n$ such owners in $U$, one per $L$ consecutive bands starting at $C$. Both axial sides are cut into blocks of exactly $L$ grid edges, and axial joins within the grid never change bands. Their axes cannot join the outer grid owner across the strips, and their slants have length $b$.

The strips form precisely one mixed owner $D$. Within each layer, all triangle pairs are joined along the separating diagonal and all successive parallelograms are joined along their shared exponent-zero edges. At the two slanted ends the single block joins every layer and both indices. No other axis joins to $D$ are possible in this grid.

The $H$ phase at exterior grid vertices is $u+v$ modulo $L$, starting at the bottom left of the rectangle. The steps in the positive grid directions are $+1,+1$. Thus the attachment of $D$ in $H$ has phase $s$ modulo $L$, nonzero since $0<m<L$ and $\gcd(f,L)=1$. Along the two slanted blocks the $a$ steps directed toward $C$ are $+1$ in the $D$ factor and the $c$ steps away from $C$ are $-1$. Thus $D$ uses the lifted phases $0,\ldots,m$ and the inner grid is attached at $m$. In particular for $m=n=1$ the three owners form a chain $H,D,I$, with the mixed owner at phase $f$ of $H$ and $I$ at phase one of $D$. The signed totals of $D$ at phase one are
$$
 (A_{-3,1},B_{-3,1})=(-ef,0),\qquad (A_{0,1},B_{0,1})=(-f^2,0).
$$
The opposite signs occur at zero. The inner owner has $A=0,B=L$, exactly the extremal data $k=1,\rho=e$ of [the short branch argument](../deep.md).

## Scope

Replacing this filling by the ordinary grid preserves the boundary polygon, the number of tiles and the restriction to indices $[-3,0]$. It strictly decreases the number of tiles with index different from $-1$. Consequently among all tilings minimizing that count without extra sign or owner restrictions this configuration is impossible, with no restriction on the surrounding tiles. The replacement need not preserve hypotheses on identity signs. The [new central theorem](central.md) allows paired sides at identity. A replacement can still alter the owner tree and the labels, and gives no conclusion about unpaired sides elsewhere.

For $f=10$, $m=n=1$ the inner grid has $361$ tiles, the two strips have $180$ and $200$, the two outer slants have lengths $29b$ and $10b$, and $Q$ has $741$ tiles. The span in the original $q$ coordinate equals $f(N+s)=290$, far below $e^2 f=810$.
