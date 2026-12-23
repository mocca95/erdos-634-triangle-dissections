# Two successive realignments in the 1881-piece trapezoid

Use the [trapezoid](../round4/trapezoid.md) in the double-angle setting. The upper side $MO$, of length 190, cannot contain one edge of each of the lengths $a=81,b=19,c=90$. Thus only the all-short upper side remains possible.

Put $W=\exp(i\alpha)$, $W+W^{-1}=10/9$, with $MO$ in direction 1 and the left leg directed upwards along $W$. Write
$$
 p=90W,\qquad q=19,\qquad q-p=81W^{-2},\qquad 90-19W=-81W^3.
$$
We use the letters and [run proof](../round4/double_stacks.md). In either direction of reading a bank, subscript 1 means
$$
 A_1=(81;\beta,\gamma),\quad B_1=(19;\alpha,\gamma),\quad C_1=(90;\alpha,\beta).
$$
Subscript 2 reverses the order.

## An auxiliary bank of length 171

Consider a straight bank with whole partitions, of length $171=9\cdot19=81+90$, beginning with angle $\beta$. Suppose the available sector at its other endpoint is $\alpha+\beta$, bounded by the bank and a line straddling this endpoint. Then its word is $C_2A_2$.

Indeed the partition must be $81+90$ in one order or the other. The only other partition, all 19s, cannot start with $\beta$. If the first letter is $A_1$, there are two cases. In $A_1C_2$ the $\gamma,\beta$ at the junction leave an $\alpha$ neighbor at the slant of the $C_2$. Read backwards from the available terminal sector, this $C_2$ starts protected by the remaining $\beta$, so its slant must match an 81 at the junction, impossible against $\alpha$. In $A_1C_1$ the first transverse 19 of the $C_1$ faces the intervening $\beta$, giving protection. At the endpoint its $\beta$ would leave only $\alpha$, again impossible against the matching 81. In both tests the ongoing bank or the specified straddler prevents a straddle on the slant. If the first letter is $C_2$, the second cannot be $A_1$ since a terminal $\gamma$ is too large. This proves the assertion.

## Extending the failed match to the floor

By the [upper-word calculation](../round4/trapezoid.md), up to reflection the mixed word is $B_2A_2C_1$. The upper eight letters on the left leg are $C_1^8$, preceded by eight $A_1$ and nine $B_1$ in some order. Put $P=M-8p$, $P_i=P+iq$. At $P$ the first transverse 19 of the terminal run faces a whole 81 or 90 since the preceding $\gamma$ leaves $\beta$. Its slants have their ordinary down triangles, up to and including the last by the initial $B_2$ on the top. On the right bank from $P_1$ to $M+q$ the same calculation gives eight $C_1$ in succession. At $M+q$ the $A_2$ of the top word supplies a 19 along the last slant, which has length 81.

Set
$$
 Z_t=M+q+t(q-p)\qquad(0\le t\le8).
$$
Every supplied string of $t$ consecutive slants along this diagonal starting at $Z_0$ ends at a straddler on the opposite bank, by purity of $81t$ and the initial 19. We show that all eight slants are supplied even though the start of the row is only protected to depth seven.

At stage $i$ we have a row of $9-i$ up cells from $P_i$ to $Z_{i-1}$, with the $i$ short steps from $P$ supplied. This holds for $i=1$. If $i\le7$, all proper prefixes have protected starts since the total required number of transverse steps from $P$ is at most eight. Hence every internal slant has its ordinary down triangle, by the run proof. Their raised line runs from $P_{i+1}$ to $Z_i$ and has length $90(8-i)$. Neither end permits a straddle on that line. At $P_{i+1}$ the horizontal bank straddles the point by purity of $19(i+1)$, and $Z_i$ is straddled on the diagonal. Thus the opposite cover uses just 90s by purity. At $P_{i+1}$ the horizontal straddler and the upward ray in direction $W$ leave angle $\alpha$ on the right, so the first letter is $C_1$. All letters are $C_1$ since two $\beta$ cannot meet. This gives the next stage. Stage eight supplies the last slant.

Consequently $P_9=Z_8$ is straddled on this diagonal. The horizontal segment from $P$ to $P_9$ therefore has both ends clamped. Its lower bank starts with $\beta$. At $P_9$ its available angle between $-1$ and $W^{-2}$ is $\alpha+\beta$. By the auxiliary assertion the word on this bank is $C_2A_2$.

## The second forced realignment

Write
$$
 J=P+90,\qquad H_j=P-19jW,\qquad S_j=J-19jW.
$$
At $J$, between the $\alpha$ of the $C_2$ and the $\gamma$ of the $A_2$, there is a $\beta$ triangle with rays $-W$ and $W^{-2}$. Its two sides face 19s. The $C_2$ just proved gives the triangle $H_0 S_0 S_1$.

We show that $H_{j-1}S_{j-1}S_j$ is present for $1\le j\le9$. It has angles $\beta,\alpha,\gamma$ respectively. Given this triangle for $j\le8$, the opposite bank along $JS_j$ straddles $S_j$ by purity of $19j$. Thus the 81 from $H_{j-1}$ to $S_j$ must match, being clamped by the leg and this straddler. At $H_{j-1}$ it faces the $\gamma$ of the preceding leg letter. Hence that letter is $B_1$, with the other leg endpoint $H_j$ and opposite vertex $S_j$. This supplies $H_jS_j$ of length 90, which must also match since the endpoints are clamped. The two triangles now at $S_j$ have angles $\gamma$ and $\beta$ there, leaving precisely $\alpha$ beside the vertical straddler. Its horizontal side has the required length 90, so its vertical side has length 19, giving the induction.

Thus the eight leg letters immediately before $P$ are $B_1$. The first leg letter at the lower corner must also be $B_1$ since its angle is $\alpha$ and all 90s are already used. There are exactly nine $B_1$ in total, so the leg letter ending at $H_8$ is $A_1$. At $H_8$ its transverse 19 opposes the 81 along $H_8S_9$. This forces a straddle at $S_9$ along the slant, by purity of 81. The line $JS_9$ is therefore clamped at both ends. Its right bank starts with $\beta$ at $J$, with available angle $\alpha+\beta$ at $S_9$ between the rays $-W^3$ and $W$. The auxiliary assertion applies again. This second word is $C_2A_2$.

## Two straddles at one point

The intervening $\beta$ at $J$ therefore has its 90 along $-W$ and its 81 along $W^{-2}$. Its other two vertices are
$$
 J_2=J-90W,\qquad D=J+81W^{-2}=J_2+19.
$$
On $JD$ the opposite 19 from the first $A_2$ forces a straddle at $D$, since 81 has only its trivial partition. But $J_2$ is the junction of the second $C_2A_2$. Its intermediate $\beta$ faces the 19 on $J_2D$ and supplies an 81 or 90 there, straddling $D$ on a second line. Distinct straddling edges cannot cross. This contradiction proves the claim.
