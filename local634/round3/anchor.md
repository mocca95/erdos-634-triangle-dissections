# Testing the collar in the actual target

Use the theta tile $(a,b,c)=(90,19,100)$, $z=\exp(i\delta)$, $2\cos\delta=9/10$. Put $B=19$, $A=90z$ as physical vectors and write $(x,y)$ for coordinates in the basis $B,A$. The full triangle is
$$
 x,y\ge0,\qquad 19x+81y\le3249.
$$
The vertices are $X=(0,0)$, $Y=(171,0)$, $O=(0,361/9)$. This is a different coordinate system from the oblique axes used inside [the exchange](shell.md).

Since $|B+A|=100$, a unit square in these coordinates splits along its increasing diagonal into two copies of the tile. The trapezoid for the 361-piece core with $m$ layers on both sides becomes, up to translation, the polygon with vertices
$$
 (0,0),\quad(19+10m,0),\quad(19+10m,19),\quad(19,19).
$$
Indeed $U=-A$, $V=-B-A$ and the map of [the exchange coordinates](exchange.md) is $(u,v)\mapsto(19+10m-v,19+10m-u-v)$. Its ordinary filling uses whole triangles of the square grid.

## No completion through a full corner parallelogram

The rectangle $[0,90]\times[0,19]$ in these coordinates has its far corner on $YO$. It has a filling of $3420$ tiles containing the 361-piece core with either one or seven layers. The exact complementary triangles have areas $1539$ and $1900$ in tile units, corresponding to theta scales $9$ and $10$. **Neither gap can be filled** with this tile. The obstruction applies to every dissection containing that whole parallelogram, regardless of its internal filling.

More generally, no parallelogram at any target corner with its opposite vertex strictly inside the opposite edge can be a union of whole tiles in a dissection of this target. Its two remaining gaps are similar copies of the target whose positive scales sum to $19$. Their interiors are separate and a further tile cannot meet the interiors of both gaps. Each scale $s$ must be rational by the boundary lengths and must have $19s^2$ integral by area. Hence it is integral, by squarefreeness of $19$. In theta [the base-word bound of Bonfioli and its consequence due to Paliy](../../paper.md) require $\lfloor 9s/10\rfloor\ge10$, hence $s\ge12$. This is impossible for both. In double angle the same corner-parallelogram argument works with the weaker necessary condition $s\ge10$ cited in the same source. The calculations require the same tile shape in the gaps.

## Obstruction even to an incomplete row

A horizontal base of the full theta target has a word of side lengths with counts $x_a,x_b,x_c$. Bonfioli's [run theorem for the actual side, SideRunGT.thm_side_theta_angles](https://github.com/ElVec1o/erdos634_primes_and_N200/blob/3680042ed966dd9b1ad052950b1e971fb2236e95/paper/erdos634_primes_and_N200.tex#L249-L257) gives $x_c\ge10$. Write
$$
 90x_a+19x_b+100x_c=3249,\qquad 9x_a+10x_c=19h,\qquad x_b=171-10h .
$$
Here $h$ is integral by coprimality. If $h<10$ then $x_a\equiv h\pmod {10}$ gives $x_a\ge h$ and hence $x_c\le h$, impossible. Thus $x_b\le71$.

An exchangeable trapezoid on that base with its long edge facing the exterior imposes a stronger test than its current word suggests. Replacing it by the ordinary filling makes **all** $19+10m$ sides there of length $19$. Thus $m\ge6$ is impossible in this placement, even if the original word on the long side contained just 19 such edges. More generally the same test counts any disjoint ordinary intervals and exchangeable intervals on the base simultaneously. Completed rows of width over $71$ in the $B,A$ grid are excluded before their far corner reaches the opposite side. These are necessary tests only.

## A patch away from the boundary

The rectangle $[1,72]\times[1,22]$ lies strictly inside the target, since $19\cdot72+81\cdot22=3150<3249$. Insert the single-layer trapezoid with its lower-left vertex at $(8,2)$. This gives $2982$ tiles, including the 361 core, with a surrounding grid on all four sides. The remaining connected region has area $3877$ in tile units. The [gap recurrence at its far corner](offset.md) rules out any completion. Its proof uses the angle fan at a true vertex, without hypotheses on the tile orientations. The same test applies even with a different filling inside the rectangle.

[The verifier](anchor.py) checks the three placements by exact lengths and oriented chains, using [the same criterion](exchange.md) as the basic exchange. It also checks the complementary area counts and the boundary of the two triangular gaps. The impossibility results use the stated arithmetic theorems, not a failure of a search.

## A smaller patch where the gap estimate stops

Use $[16,47]\times[4,25]$ in the unit cell coordinates. The ordinary grid contains the one-layer trapezoid based at $(17,5)$, with positive margins on all sides. Insert the 361-grid and both strips there. The exact checker verifies the resulting $2\cdot31\cdot21=1302$ tiles. The connected remainder has area 5557 in tile units. The minimum normalized gaps from $XO$, $XY$ and $YO$ are $304,360,331$, respectively. For instance the last is $3249-19\cdot47-81\cdot25$. All exceed 300. Thus no vertex in this patch can contradict the capped lower bound proved in [the gap recurrence](offset.md), even if applied to all three sides. There are no contacts with any exterior side and the patch does not separate the target.

This checks the limitation of that test only. The complementary region has a hole. A [later projection theorem](../round4/core.md) excludes this position, even for the 361-core alone. The necessity of this particular patch for a tiling with a 361-core has not been established.
