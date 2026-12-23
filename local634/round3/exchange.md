# An exchange for every triangle with commensurable sides

Let $U,V$ be independent planar vectors of lengths $a,c$ and write $B=U-V$, of length $b$. Choose the unit of length so $a,b,c$ are positive integers. Consider the triangle with vertices $0,U,V$. No angle identity is needed.

Take positive integers $m,i,j$ such that $b$ divides $ma,mc$ and $ic+ja$. Put
$$
 r=(ic+ja)/b,\qquad C=(ic/b,ja/b).
$$
Use coordinates on $U,V$. The trapezoid $Q$ given by $u,v\ge0$, $r\le u+v\le m+r$ has two fillings of size $m^2+2mr$ by congruent copies of the triangle.

1. Cut the ordinary integer grid along the lines $u+v\in\mathbb Z$ and retain the cells of $Q$. This removes $r^2$ triangles from $(m+r)^2$.
2. Place an ordinary scale-$m$ grid with vertex at $C$. Along its $U$ edge put $j$ layers translated successively by $(a/b)B$ and along its $V$ edge $i$ layers translated by $-(c/b)B$. Split each long edge into intervals of physical length $b$. In a $U$ layer the parallelogram sides are $(b/a)U$ and $(a/b)B$. Their difference has length $c$, since these steps interchange the lengths of $U,B$ without changing the angle and $U-B=V$. For a $V$ layer use $V,-B$ in the same argument. The diagonal between the ends of the two steps gives two copies of the triangle.

At level $u+v=r+x$, $0\le x\le m$, the three parts, from low to high $u$, are
$$
 [0,C_u],\quad [C_u,C_u+x],\quad [C_u+x,r+x].
$$
They partition the level exactly. Adding the missing tip restores a larger similar triangle in both fillings. Substitution works inside any larger dissection with this polygon as a union of whole pieces, since T-junctions are permitted. At $m=b$ there is always a choice of positive layers, for instance $i=j=b$. For $(a,b,c)=(90,19,100)$ or $(81,19,90)$, $m=19$ and $i=j=1$ give $r=10$ or $9$. See [the more specific orientation and collar calculation](shell.md).

## Exact check

[The program](shell.py) works in the $U,V$ basis scaled by a common denominator. For each of the two lists it verifies the three squared side lengths using the Gram form and the absolute determinant. It compares oriented boundaries on every supporting line, recording the signed starts and ends of the directed segments. Equality of those records is sufficient because a finite linear combination of interval indicators is determined almost everywhere by its jumps. Thus the sum of the oriented triangle boundaries equals the polygon boundary. Winding numbers at all points off the edges give multiplicity one inside and zero outside. Closedness and nondegeneracy then give the claimed dissection, including the boundary. The program checks specific inputs. The general assertion follows from the construction above.
