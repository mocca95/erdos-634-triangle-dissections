# A finite vertical side and a forbidden corner

Use $x+zy$, $w=1/z$ as in [the right cut](../round4/drop.md), translating the origin to $U$. The segment $BU$ is then the line of tile edges $x=0$, $-1710\le y\le0$. Use the ordinary filling inside the trapezoid. Denote the two tilted displacements by $A'=-100z^2$ and $R=-90z^2$.

**Lemma.** A tile on the clockwise side of $UV$, with $V=U+A'$, cannot have angle $\alpha$ at $U$ if any of the rays $w$, $-z$, $z^3$ is present at $V$. A ray here may run along an edge straddling its origin.

The reverse ray $z^2$ at $V=(100,-90)$ is followed counterclockwise by $\beta$. The ray after this corner is $-z^5$. If $w$ is present, the remaining angle to it is $3\alpha$. If $-z$ is present, the remaining angle to it is $2\alpha$. The ray $z^3$ alone leaves $\alpha$. In each case these are separate $\alpha$ corners by irrationality. The first is between $-z^5$ and $z^3$. A length 100 on $-z^5$ would end at $x=-7.1$, crossing the open side $BU$. Thus the 100 runs along $z^3$, ending at $G=(10,-109)$. At $G$ this triangle has a $\beta$ starting at $-z^3$ with first length 100.

## The local certificate

Here is a finite test for this last corner, independent of the exterior words. A full fan is a cyclic partition into true tile corners with at most one straight sector. The straight sector can come from an edge straddling the point or from the exterior half-plane.

For a point $p$ with positive first coordinate, reject any segment from $p$ to $q$ crossing the portion $-133<y<0$ of $BU$. Only this much of the wall is needed for the test. For each full fan containing a specified true corner do the following.

* Check both incident edges of every true corner. Try both orientations for each unspecified triangle. If the remaining depth is greater than one, at any endpoint $q$ with $0<q_x<p_x$ repeat the test one level lower using the corner there of the very same triangle. A vertex at $x=0$ is never tested.
* For a straddling edge of length $n$, try every offset $1,\ldots,n-1$ and every possible triangle in its flat half-plane. The offset is integral because both partitions along the maximal straight segment start at a common end and $p$ is a breakpoint on the other bank. Check segments from $p$ to both ends and to the opposite vertex. The last lies in the triangle so it cannot cross $BU$ either. This part of the test does not recurse.

To allow the exterior half-plane at $YO$, the code admits a free flat at any tested point with relative $y\ge-12$, where the right gap might vanish. The other points with relative $x\le10$ have positive gap since $D_U\ge0$. Every tested point differs in $y$ from $G$ by at most $200/\sin\delta<225$, so neither other exterior side can be encountered.

[The verifier](fan.py) uses the [two orientations of each corner](../round3/turned.py) in increasing angular order. It also checks the coordinates of the two vertices of every triangle whose next corner is followed. The fan counts after expanding $\gamma$ and a flat are $(6,4)$ in $\alpha,\beta$. Requiring only that each ray separately pass is a relaxation. The test accepts depths one and two and rejects depth three. Thus the specified corner is impossible.

## Application at the right cut

Take $d=19$ and $h=19k$ with $1\le k\le8$. Suppose $U$ has no ray along $w$. A whole $A'$ on the clockwise side must start with $\alpha$ since $\beta$ requires $w$. Its endpoint $V$ has positive gap $17.1(10-k)$ and from there the [right cut](../round4/drop.md) permits only $J=19z$ and $R$ as strict steps. The lemma forbids both $w$ and $-z$ there.

An $R$ ray at $V$ would require a true corner immediately clockwise of it. A flat there would contain the existing $\beta$ at $V$. The clockwise length can only be 90. Its $\beta$ would give $w$, while $\gamma$ would start at $z^3$, also forbidden by the lemma. With only $J$ as a strict ray the angle from $w$ to $z$ is $2\delta>\gamma$. The clockwise sector at $J$ would be flat, giving $-z$. With no strict ray at all, [the projection walk](../round4/projection.md) requires a parallel flat, giving $w$. This exhausts the possibilities.

At $h=190$, $d=19$, the [apex argument](apex.md) forces an immediate $A'$ and forbids a horizontal continuation. Thus it has to lie on the clockwise side, since $\alpha$ or $\beta$ on the other side would give a horizontal continuation or an unlisted strict direction. Its endpoint lies on $YO$, where $w$ is present. Hence this $A'$ must start with $\beta$ and the ray $w$ is compulsory at $U$.
