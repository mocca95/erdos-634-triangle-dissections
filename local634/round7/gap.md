# A compulsory gap in the next column

Use the [transition estimates](transition.md) and [the fan at the bottom of the descending wall](tilt.md). With the inserted $\alpha$ on the left we have
$$
 5\le r\le8,\qquad k+r\ge12,\qquad
 k+r=12\ \Longrightarrow\ k\le7.
$$
This strengthens the bounds obtained by propagating the two widths independently.

## The vertex immediately to the left

Let $W=\exp(i\alpha)$. At the point $D=T-90nW$ of the descending wall calculation, put
$$
 X=D-19,\quad F=D-81W^2=X+90W^{-1}.
$$
The fan at $D$ includes the triangle $DXF$ with angles $\gamma,\alpha,\beta$, and a 19 facing the 81 on $DF$. Thus $F$ is straddled along this line, since 81 has no partition beginning with 19. The same fan gives an upward ray at $X$ along $W$, from the triangle on the other side of $DX$.

**There cannot be a vertical wall through $X$ whose right bank just below $X$ has an upward $C_1$ ending there.** Suppose there is one. On the side of $XF$ opposite $D$, the angle between $-W$ and $W^{-1}$ is $\alpha+\beta$. A whole opposite start on $XF$ is necessary, since extending $FX$ through $X$ would cross the continuing wall. Its other end $F$ is clamped by the straddler on $DF$. Hence it must be a whole 90. Its angle at $F$ cannot be $\beta$, since there is already one $\beta$ at that point beside the flat sector. Thus the angle is $\alpha$ at $F$ and $\beta$ at $X$.

But the final $C_1$ below $X$ already gives $\beta$ next to $-W$ on that side. The two sectors would be distinct since $\alpha+\beta>\beta$. The available angle $\alpha+\beta$ cannot contain both. A ray $-W$ alone without the bank orientation would not establish this contradiction.

## Applying the column calculation

Suppose $k+r=11$. By [the column calculation](transition.md) all columns through $i=r-2$ are complete, so at abscissa $19(r-1)$ there is a full wall from the horizontal chain to the top, with right bank $C_1^k$ read upwards. Since $1\le n\le k-2$, $X$ is an interior junction in this bank. This contradicts the preceding argument.

Now suppose $k+r=12$ and $k=8$, so $r=4$. Columns zero and one are complete by the same calculation. In column two the only proper prefix whose protection might fail has length seven. A failure at that slant would have total transverse and prefix length $2+7=9$ in steps, hence would give exactly the first descent to $P_9$ of [the transition proof](transition.md) starting with column two. The conclusion there requires nine consecutive preceding $B_1$, impossible for $k=8$. Thus column two is complete as well, and the same full wall contradiction at $X$ applies.

With $k\le8$ these exclusions give the stated bounds.
