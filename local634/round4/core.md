# The 361-piece core at the test position

In the physical coordinates of [the walk](projection.md), the lower left corner of the one-layer trapezoid in the [1302-tile rectangle](../round3/anchor.md) is $(323,450)$. Write $(u,v)$ for coordinates in the basis used to generate [the local exchange](../round3/shell.md). The conversion is
$$
 x=19(46-v),\qquad y=90(34-u-v).
$$
The core in that exchange is the translate by $(100/19,90/19)$ of the triangle with vertices $(0,0),(19,0),(0,19)$. Thus its physical corners are $(423,450),(784,450),(784,2160)$.

**Proposition.** Even this triangle alone cannot be a union of whole tiles in the theta target at this location, irrespective of how either region is filled. A corner of a polygon tiled by whole triangles is a true vertex. At its upper corner
$$
 D=3249-784-9\cdot2160/10=521.
$$
This has residue 8 modulo 19. The least member of [the theta projection monoid](monoids.md) with this residue is $540=6\cdot90$ (direct enumeration through 540). Hence this vertex is impossible. The corresponding gaps at the top right of the trapezoid and the test rectangle are 431 and 331. Both are also excluded. Indeed, adding 90 to 431 or ten copies of 19 to 331 would produce 521.

The same exclusion holds for every translate reducing that corner's gap by any element of the theta monoid. More generally the reduction may be any nonnegative projection sum on indices through 1498, even a noninteger sum. Indeed a putative vertex with gap at most 521 gives a positive sum on these indices by the walk. Adding the reduction would represent 521 on the same indices, contradicting the monoid theorem. This includes all shifts of the core right and up by nonnegative integral grid amounts, since one column and one row decrease the gap by 19 and 81 respectively.

For the rectangle with top at row 25, the gap at the right column $j$ is $1224-19j$. It too has residue 8, so $j\le36$ is necessary. For $j=36$ the rectangle is $[5,36]\times[4,25]$ in grid coordinates. The [check](core.py) verifies both fillings and tests all integer normalized distances at their vertices. They all pass the monoid test. This is a limitation of that test, with no inference about extendibility. The apex of the translated core now has gap 730.
