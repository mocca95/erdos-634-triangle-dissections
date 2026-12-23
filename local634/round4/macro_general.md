# A threshold for two arbitrary regions and a similar corner triangle

Use the incidence assumptions of [the double-stack note](double_stacks.md) with $u\ge2$, $v=u+1$, $b=2u+1$ squarefree and coprime to three, $a=u^2$, $c=uv$. The target has legs $tub$ and base $tvb$ for a positive integer $t$. As there, assume all three polygonal regions are unions of whole tiles, with no restriction on the interiors. We keep $2\cos\alpha=v/u$, $\gamma=2\alpha$ and $\beta=\pi-3\alpha$. This is a restriction on [Arifuddin's layout](https://github.com/Foundation-0/incentre-lattices/blob/01df1e4550de07d02b2c9b9880cc0dae9ba8e22d/erdos_634/PROOF.md) even after changing its fills.

**Proposition.** The lengths $OS, OY, YC$ are respectively $ubx,uby,ubz$ with $x,y,z$ positive integers of sum $t$. They satisfy
$$
 x+y\ge v,\qquad y+z\ge v.
$$
If in addition $ORS$ is a union of whole tiles with side lengths $OR,RS,OS$ proportional to $a,b,c$, then $v\mid x$, so $t\ge2v$. In particular the layout cannot realize $b^3$ when $b$ is a prime at least five.

## The short-side calculation for these parameters

The [local proof](double_stacks.md) works with the following substitutions throughout. Transverse lengths $ib$ are pure for $i<u$, since the number of short edges is $i$ modulo $u$. Widths $ic$ for $i<u$ and slant lengths $ia$ for $i\le u$ are pure. Indeed any whole cover uses $um$ short edges for an integer $m\ge0$. With counts $r,s$ of $a,c$ and after dividing lengths by $u$, a cover of $ic$ satisfies
$$
 iv=bm+ur+vs,
$$
so $v\mid m+r$ since $b\equiv u\equiv -1\pmod v$. A positive such multiple would cost at least $uv>iv$. A cover of $ia$ satisfies $iu=bm+ur+vs$, so $u\mid m+s$. A positive such multiple costs at least $uv>iu$ again.

The short-run proof therefore works up to width $u$ whenever its required protection holds, with ordinary interior starts protected to depth $u-1$ and exterior transverse starts protected to all depths. Every time the sector $\alpha+\beta$ occurs it can only be filled by one $\alpha$ and one $\beta$ by irrationality. Two $\gamma$ sectors at a vertex likewise exclude a straddling edge, since $4\alpha$ cannot be part of a straight fan of angle $3\alpha+\beta$. These counting arguments also cover $u=2$, where $2\gamma$ is numerically less than $\pi$. The word proof consequently requires at least $u$ copies of $c$ on a side of a convex tiled polygon between corners $\alpha$ and $\alpha+\beta$.

If the length of that side is $ubn$ with $n$ a positive integer, its counts $r,l,s$ of $a,b,c$ satisfy
$$
 l=u(n-k),\qquad ur+vs=bk,\qquad 0\le k\le n.
$$
For $k<u$ we have $r\equiv k\pmod v$, forcing $r\ge k$ and $s\le k$. Thus if $n\le u$ then $n=k=u$, $l=0$ and $r=s=u$. Indeed $r\ge u$ and $s\ge u$ force equality in $ur+vs=ub$. With no short edges every letter has $\beta$ last by counting junctions. The initial $C_1$ run has width at most $u$, is protected by the exterior, and cannot be followed by $A_2$. But such a successor is necessary since there are $u$ copies of $a$. Hence $n\ge v$.

## The macro lengths

Write $OS=AM=um$, $OY=uh$, $YC=uj$. Then $m+h+j=tb$, $SB=vh$, $MO=vj$. The true corners of the regions give integrality of $uh,vh,uj,vj$, hence $m,h,j$ are integers. The areas in tiles of $OSBY$ and $YCMO$ are
$$
 h(2m+h)/b,\qquad j(2h+j)/b,
$$
which must be integers. For each prime $p\mid b$, the second congruence gives $h^2\equiv m^2\pmod p$. Substituting $h\equiv\pm m$ into the first congruence gives $3m^2\equiv0$ or $-m^2\equiv0$. Thus $p\mid m,h,j$. By squarefreeness, $(m,h,j)=b(x,y,z)$ for positive integers $x,y,z$. The side bounds at $BY,MC$ give the claimed inequalities. The similar triangle $ORS$ has integer scale $\lambda$ by primitivity of its side lengths, so $ubx=uv\lambda$, whence $v\mid x$. This proves the proposition.
