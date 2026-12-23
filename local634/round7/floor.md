# A compulsory horizontal chain behind each upper leg run

Keep the notation of [the double trapezoid](../round4/trapezoid.md). Measure positions as $M+x-dW$ with $W=\exp(i\alpha)$, $W+W^{-1}=10/9$. The upper side is at depth $d=0$ and the left leg at $x=0$. The right leg satisfies $x=190+10d/9$. Put $p=90W$, $q=19$. By a wall we mean a maximal contiguous interval of tile edges on a line, with whole partitions on its two banks. The word letters are as in [the mixed-word exclusion](mixed.md).

**Claim.** If the left leg ends in $C_1^k$, a maximal run written upwards, then at $P=M-kp$ a chain of nine horizontal 19s extends to the right. Every endpoint $P_i=P+iq$ for $1\le i\le8$ is straddled horizontally and has a whole 90 pointing up along $W$ on each bank of the $W$-parallel wall there. This holds irrespective of the upper word.

## The projection used

For any true vertex with $x=19i$, $1\le i\le8$, every whole edge toward strictly smaller $x$ has length 19 or 81. More precisely, if $d$ is integral the only possible decreasing vectors are
$$
 -19,\qquad -81W^{-2}.
$$
Indeed start a decreasing walk with any prescribed whole decreasing edge. Use the [short-depth computation](../round4/short_depth.md) with its first list of distances, but apply it to the left leg. The same monotone walk works. In the interior, if necessary, one first follows a line parallel to the leg to its endpoint. On each other side away from the left leg one can take a whole edge decreasing $x$. All angles are unchanged for the turn bound. Thus the absolute relative indices and lengths are $(1,19),(3,81)$ throughout such a walk, with each step using a drop of 19. Besides the displayed choices, the vectors could be $19W^2$ or $81W^4$. These two each change $d$ by $-1/9$ modulo one. Since any parallel shifts change depth by integers and the walk ends at integral depth on the leg and has at most eight strict steps, neither can occur from integral depth.

It follows that any wall along $W$ at $x=19i$ has only 90s on the bank toward the leg. Both nonparallel edges of each triangle on this bank decrease $x$ starting from the wall, so neither has length 90. If the total wall length is at most 720, the other bank consists of 90s also by purity through eight. At integral depth the slants toward the leg from the upper and lower end of each of these outward 90s must be $-19$ and $-81W^{-2}$ respectively.

## The horizontal chain

By the [upper leg argument](../round4/trapezoid.md), $1\le k\le8$, and the terminal run begins after a $\gamma$. Its first horizontal 19 from $P$ faces a whole 81 or 90. Whenever the first $i\le8$ horizontal steps have been supplied, $P_i$ is straddled along this line by purity of $19i$.

Inductively assume the last horizontal step is the transverse edge of the triangle $P_{i-1},P_{i-1}+p,P_i$, as for $i=1$. At $P_i$ its $\gamma$ leaves an angle $\alpha+\beta$ between $1$ and the slant $-W^{-2}$. The corner adjacent to this slant must have an 81 there by the projection, so it is $\beta$, followed by $\alpha$ toward the positive horizontal. Thus the new wall along $W$ starts here with 90 on its bank facing the leg. It cannot extend below $P_i$ through the horizontal straddler and has depth at most $90k$ above it. Hence both banks are pure 90. The remaining $\alpha$ therefore supplies the next horizontal 19 and precisely the next triangle required in the induction. This proves the claim.

## Consequences at a short-word transition

Suppose the upper word is $B_2^r B_1^{10-r}$. At $T=M+rq$ the two upper $\alpha$ corners leave a sector $\alpha+\beta$. Reflect the entire setup if necessary so the inserted $\alpha$ is next to the left letter. If $r\le8$, this inserted triangle necessarily uses a 90 along $-W$ and a 19 along $-W^2$. Indeed the wall along $W$ from the top to the left of the inserted triangle contains a 90 from the preceding $B_2$. It cannot cross the horizontal straddler at $P_r$, so its length is at most $90k$, forcing both banks to be pure. The downward wall from $T$ cannot meet the upward wall from $P_r$. Otherwise on its right bank read downwards the first letter is $C_1$ and the last $C_2$, requiring consecutive $\beta$ at some junction. In particular $k\ge3$.

There is a further tilted chain. Write $T_j=T-19jW^2$. For $1\le j\le8-r$ the ray from $T_j$ along $-W^2$ continues with a whole 19. Indeed
$$
 x(T_j)=19(r+j),\qquad d(T_j)=190j/9 .
$$
Each such point is above the floor, since $k\ge3$, and is straddled along this tilted line by purity and the $\beta$ opposite at $T$. The arriving triangle gives angle $\gamma$ from $W^2$ to $W^4$ and the remaining sector between $W^4$ and $-W^2$ is $\alpha+\beta$. The direction $W^4$ decreases $x$ and forces length 81 by the projection with nonintegral depth allowed. Thus the adjacent tile has angle $\beta$, supplying a 90 on $-W$. This wall lies above the floor because the floor is horizontally straddled at its abscissa. Both banks are pure 90 again. The adjacent $\alpha$ gives the next short side on $-W^2$ and the next arriving triangle, as claimed.

The result does not force the two walls on a fixed line $x=19i$ to meet. At the ninth horizontal step the opposite bank can align using $81+90$, and at $x=171$ the short projection list no longer holds. The [mixed-word argument](mixed.md) controls one special instance of these alignments.
