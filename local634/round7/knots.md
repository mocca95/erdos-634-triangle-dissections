# A lower bound for interior T-junctions in both families

Use the notation of [the compulsory grid theorem](grids.md), with $e\ge2$, $f=e+1$, $b=e+f$, $a=eD$, $c=fD$. In theta $D=f$, and in double angle $D=e$.

**Corollary.** Any such dissection has at least $3D$ distinct interior T-junctions. In particular at $e=9$ there are at least 30 in theta and at least 27 in double angle.

Take one grid from Theorem 2 for each of the three target sides. Each grid supplies a straight interval whose two banks of whole edges share their endpoints, have different first lengths and have no common internal breakpoint. Call this interval a block. One bank is a side of the grid, consisting of $k$ whole edges of equal length $b$ or $a$.

If the other bank contains $l$ edges, then the block gives $k+l-2$ distinct interior T-junctions. Indeed every internal breakpoint of either bank is straddled by the other. It lies in the interior of the target because both banks contain tiles. No two different blocks can count the same T-junction. Its straddling edge determines the line uniquely, and on this line the two neighboring common endpoints, one on either side, determine the block uniquely.

On a transverse block $k\ge D$. Its length is at least $Db=(e+f)D>c$, so $l\ge2$ and the block gives at least $D$ junctions. On a diagonal block $k\ge f$ and its length is at least $fa=ec$, so $l\ge e$. Thus this block gives at least $f+e-2\ge D$ junctions.

The three grids have pairwise disjoint tile sets because the direction of their small $c$ edges distinguishes them. If a block occurs for two of the grids, their sides must occupy opposite banks. Thus a block can occur at most twice. If both banks used the same length then the partitions would coincide. Hence a shared block has one bank made entirely of $a$ edges and the other entirely of $b$ edges. Since $\gcd(a,b)=1$ and there is no internal common endpoint, the length is $ab$. Its contribution is $a+b-2\ge 2D$, as $a=eD$ with $e\ge2$. Summing over the distinct blocks now proves the corollary.

For $e=9,t=19$, sharing is in fact impossible. A shared block would require the grid with side on the $b$ bank to have scale $a\ge81$. Yet by Theorem 2 its scale is at most the number of $c$ edges on an exterior side, at most $\lfloor3610/90\rfloor=40$.
