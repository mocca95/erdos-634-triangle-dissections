# A sharp projected perimeter bound for a two-unit child

Use the theta convention of [the component argument](current.md) with $f\ge3$, $e=f-1$, $b=L=e+f$. Consider a nonexterior terminal owner $F$ of a single lower index $j$, with $2L$ tiles and signed hand totals $A=B=1$. Suppose it is the only child branch at that label in the owner tree. Its two unpaired $b$ sides may face any opposite edges. On blocks with non-$b$ edges of $F$, count all the incident outside $b$ edges, with multiplicity. Call this number $P$.

**Claim.** $P\ge 2ef$. In fact, for some integers $m,n$,
$$
 n-m\equiv f+1\pmod L,\qquad
 P\ge f(|m|+|n|+|1+m|+|1-n|).
$$
The estimate is sharp for the boundary calculation. It does not assert that a minimizing polygon can be embedded in the full dissection.

**Proof.** The current of $F$ vanishes. At every nonattachment phase the $b$ edges pair exactly with opposite tiles of the same hand. Thus all forward and backward counts agree there, and zero current forces all counts to equal $1$ since $|F|=2L$. At the attachment the two tiles have one edge of each hand with sign $+1$. Remove the other $b$ edges in opposite pairs from the boundary sum.

Use axes $p=-fw^j,q=fw^{j+3}$. They have negative determinant. The two remaining $b$ vectors in these coordinates are
$$
 A=(f,-e),\qquad B=(e,-f).
$$
In the summed counterclockwise boundary replace all non-$b$ edges of $F$ by negatives of the outside $b$ edges on their blocks. The physical segments cancel after subdivision, preserving the endpoint measure and the area integral. There are exactly $P$ such axis steps, of coordinate length $L/f$. The result is a union of closed walks. Its total signed double area in the coordinates is $-2Lef$.

The two slants belong to one walk since neither alone closes with axis steps. From the end of $A$ to the start of $B$ its axis steps have net displacement $U$. Write $V$ for the axis displacement on the other part of the walk. Thus $U+V=(-L,L)$.

### An integrality point

Both coordinates of $U$ are multiples of $L$, not just of $L/f$. Indeed every original tile contributes integer signed vertical length at each fixed abscissa, as its legs have coordinate lengths $e,f$. The replacement by outside steps preserves this signed total line by line through segment cancellation. The analogous assertion holds on horizontal lines.

Group the abscissae by residue modulo $(L/f)\mathbb Z$. The steps comprising $U$ stay within one such class, different from that of $V$ because the horizontal coordinate of $A$ is $f$ and $L\nmid f^2$. Every additional axis-only closed walk has total vertical displacement zero within its one class. It follows that the vertical displacement of $U$ is integral. Grouping ordinates in exactly the same way, with $L\nmid ef$, proves the horizontal assertion. Since $\gcd(L,f)=1$, the intersection of $\mathbb Z$ and $(L/f)\mathbb Z$ is $L\mathbb Z$. Thus $U=L(m,n)$ as claimed.

### The area congruence

For a closed walk of vectors the signed double area is the sum of determinants of ordered pairs of steps. Replacing the two axis paths by their total vectors changes it by a multiple of $L^2/f^2$, as do the additional axis-only walks. The four vectors $A,U,B,V$ contribute
$$
 \det(A,B)+\det(A-B,U)=-L+L(n-m).
$$
Comparing with $-2Lef$, multiplying by $f^2/L$ and reducing modulo $L$ gives
$$
 n-m\equiv 1-2ef\equiv 1+f\pmod L.
$$
Since $U=L(m,n)$ and $V=L(-1-m,1-n)$, their Manhattan lengths give the stated bound. With $s=n-m$ this is at least $f(|s|+|2-s|)\ge 2ef$, since the two admissible residues nearest $[0,2]$ are $2-f$ and $f+1$.

### Sharpness for the boundary calculation

In these coordinates the pentagon
$$
 (0,0),\ (0,L),\ (f,f),\ ((L-1)e,f),\ (Le,0)
$$
has the two specified slants. Fill the rectangle $[0,(L-1)e]\times[0,f]$ by $L-1$ rectangles of size $e\times f$, each split along its descending diagonal. The two remaining half-cells are the triangles with slants $A,B$. This gives $2L$ tiles, area $Lef$, and $P=2ef$ in the boundary calculation. Indeed the three axis lengths are $L$, $(e-1)L$, and $eL$. Interchanging $e,f$ in this polygon gives $P=2f^2$ and the slants exchange positions relative to the vertical side. This second version matches the pentagon in the current phase countermodel.
