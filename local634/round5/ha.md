# The first two steps cannot be a horizontal and a long tilt

Take $d=0$ in [the right cut](../round4/drop.md), with $1\le k\le8$. Here $Q=2$, $P=10-k$. From the upper right corner $U$ translate the physical coordinates so that $U=(0,0)$ and the vertical collar side $BU$ runs from $(0,-1710)$ to $(0,0)$. Write $H=19$, $A'=-100z^2$.

**Claim.** Neither $H,A'$ nor $A',H$ can be the first two consecutive steps if the chosen clockwise triangles start with $\gamma$ at the horizontal step and $\alpha$ at the tilted step.

The order $A',H$ would give the ray $-z$ at $U+A'$ from the second tile. This contradicts [the finite-side lemma](fan.md). Its proof uses only the vertical side and $D_U\ge0$, with both other exterior sides out of range here as well.

Suppose the order is $H,A'$, reaching $V=(19,0)$ then $W=(119,-90)$. The first triangle has vertices $U,(0,-90),V$. At $V$ it ends in $\alpha$, on the sector from $-1$ to $w^2$. The next tile starts with $\alpha$ between $z^4$ and $-z^2$. The remaining angle between $w^2$ and $z^4$ is $2\beta$, forcing two separate $\beta$ corners. In particular there is a $\beta$ from $-z$ to $z^4$.

At $W$ the reverse ray $z^2$ is followed by $\beta$, then the ray $-z^5$. Since $H$ and $A'$ consumed the two drops of 19, only $19z$ or $-90z^2$ can strictly decrease the remaining positive gap $17.1P$. As in [the finite-side argument](fan.md), one of $w,-z,z^3$ must occur. Indeed an edge in direction $-z^2$ must have a true clockwise neighbor since a flat sector would cover the existing $\beta$. Its length 90 forces an adjacent $w$ or $z^3$. With only $z$ as strict ray the clockwise sector there must be flat since the angle from $w$ to $z$ exceeds $\gamma$, giving $-z$. With no strict ray the usual half-plane argument gives $w$. Thus the first corner after $-z^5$ is a single $\alpha$ ending at $z^3$, since the three candidate angles are multiples of $\alpha$ alone.

## A bounded corner check

[ha.py](ha.py) uses the two hands of the corner lists in [turned.py](../round3/turned.py) with rational arithmetic. The orientation of the last $\alpha$ with 100 on $-z^5$ overlaps the first triangle. Hence the other orientation occurs; call the resulting triangle $M$. Its vertex on $z^3$ is $G=(29,-109)$. For the $\beta$ from $-z$ to $z^4$ at $V$, putting a 100 on $z^4$ overlaps $M$. Therefore there is a 90 there, ending at
$$
 T=(36.1,-96.39).
$$
This is its $\gamma$ corner, from $-z^4$ to $z^3$.

The point $T$ is interior. In particular its normalized gap exceeds that at $U$, since $36.1-0.9\cdot96.39<0$. Test the next sector counterclockwise from $z^3$ at $T$. For a true corner try each angle in both hands. For a flat, use the same six choices for the triangle carrying the straddling side of length $n$, with starting point $T-a z^3$, $1\le a<n$. The offset is integral by the common ends of the two banks. For each of these 418 possibilities at least one segment from $T$ to a vertex crosses the open $BU$, or the triangle overlaps the interior of $M$. The candidate cannot equal $M$ since $T$ is not on $M$. The segments are contained in the candidate triangle and cannot cross $BU$ in the tiling. For the overlap test two counterclockwise triangles have disjoint interiors exactly when some side of one has the entire other triangle in the closed outer half-plane. This is the convex polygon separating-axis test. Thus no next sector exists.
