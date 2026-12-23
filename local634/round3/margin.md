# The largest collar in the base-facing orientation cannot occur

Take the theta family with $f=e+1$, $e\ge3$, $t=L=b=e+f$, $a=ef$, $c=f^2$, $2\cos\delta=e/f$ and $z=\exp(i\delta)$. Use **physical** coordinates $x+zy$, so the target has $x,y\ge0$, $x+(e/f)y\le teb$. These coordinates differ from the [unit cell coordinates](anchor.md) by the factors $b,a$. For an integer $m\ge1$ put $n=b+mf$. The translated [collar](shell.md) with its long base below the short one has vertices
$$
 (d,h),\quad(d+nb,h),\quad(d+nb,h+ab),\quad(d+b^2,h+ab).
$$
The following test requires only that the polygon be a union of whole tiles. In particular its interior can be changed to the ordinary grid, even if it originally had an entirely different dissection.

**Proposition.** Such a polygon cannot occur for $m\ge f-3$, at any translation. This includes every placement of the seven-layer trapezoid in this orientation for $e=9$. Reflection of the entire configuration in the symmetry axis gives the same conclusion. Nothing in the proof requires an index bound.

## A vertex gap bound

For any of the three target sides, normalize perpendicular distance by dividing by $\sin\delta$. Every tile vertex off that side has normalized distance at least
$$
 b\sin\beta/\sin\delta=b^2/f^2,\qquad \beta=3\delta-\pi .
$$
Indeed, choose a vertex minimizing strictly positive distance and, among ties, minimizing a linear coordinate parallel to the side. There must be a whole tile edge from it to a smaller distance. To see this, if there were none, each incident true corner would lie wholly in the closed half-plane away from the side. The true sectors at an interior vertex have total angle $2\pi$ or $\pi$, including the possibility of a T-junction, and on an open target edge they have total angle $\pi$. They would therefore fill that half-plane, giving two opposite true rays along the line, contrary to the tie break. The only other possibility is the opposite target vertex, where an edge along the boundary decreases the distance.

The lower endpoint must be on the side itself. At this endpoint the angle between the edge and either direction of the line is at least the smallest tile angle $\beta$. This holds also at target corners, where the edge makes an angle at most the target corner angle $\delta$ or $\pi-2\delta$ with the incident side. Every edge length is at least $b$. The sine rule gives $\sin\beta/\sin\delta=b/c$, proving the claim. In the coordinates above the three normalized distances are $x,y,teb-x-(e/f)y$.

## Proof of the proposition

Write $D$ for the last normalized distance at the upper right vertex. Necessarily
$$
 d+D+(e/f)h=b(eL-f^2-mf)=b(1+f(f-3-m)).
$$
Thus $m>f-3$ is impossible even without the tiling. For $m=f-3$ the right side is $b$.

If $h=0$, use the ordinary grid filling on the collar. It gives $n$ edges of length $b$ on the target base. As in the [base word proof](anchor.md), Bonfioli's run theorem gives at least $f$ sides of length $c$. If $u,v,r$ count the sides of lengths $a,c,b$ there, write $eu+fv=bk$, $r=te-fk$ by coprimality. If $k<f$, then $u\equiv k\bmod f$ gives $u\ge k$, so $v\le k$, impossible. Thus $r\le te-f^2=1+f(f-3)<n$.

Suppose $h>0$. At an interior point of the long lower side choose a tile on the outside sharing a positive-length interval with that side. The opposite vertex of this tile must lie between that line and the target base. Its altitude is at least $ab\sin\delta/c$, the least altitude of the tile. Thus $h\ge be/f$. It follows that
$$
 0\le d+D\le b(1-e^2/f^2)=b^2/f^2 .
$$
Both $d$ and $D$ are normalized distances at tile vertices, so at least one must vanish. If $d=0$ the lower left corner is on $XO$ at distance $h$ from $X$. If $D=0$ the upper right corner is on $YO$ at distance $h+ab$ from $Y$. In either case $h$ is integral, because a true vertex on an exterior side is a breakpoint of its edge partition and the side lengths are integers.

If both vanish, the slack equality gives $h=bf/e$, impossible since $e>1$ and $b,f$ are units modulo $e$. If exactly one vanishes the other must equal $b^2/f^2$, giving $h=be/f$, again nonintegral. This proves the proposition.
