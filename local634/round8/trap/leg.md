# Nine short edges immediately below each upper run

Use the [1881-tile trapezoid](../../round4/trapezoid.md), the [upper words](../../round7/mixed.md), and the [bounds on their transition](../../round7/gap.md). Put $W=\exp(i\alpha)$. Read the left leg upwards and the short base from left to right. We may reflect the picture to treat either leg. We use the [run lemma](../../round4/double_stacks.md) and its terminology. Letter 1 denotes the indicated angle pair, letter 2 its reversal.

$$
 A_1=(81;\beta,\gamma),\quad B_1=(19;\alpha,\gamma),
 \quad C_1=(90;\alpha,\beta).
$$

**Claim.** On each leg, at least nine consecutive $B_1$ letters immediately precede the terminal $C_1^k$. In particular $k\le7$. In the orientation of the [transition proof](../../round7/transition.md), the possible parameters satisfy
$$
 5\le r\le8,\qquad 12-r\le k\le7,\qquad r-1\le k'\le7 .
$$
We will also locate a specific segment facing a different partition behind each leg.

## The first common point

Use $p=90W$, $q=19$, $P=M-kp$ and $P_i=P+iq$. The [horizontal chain](../../round7/floor.md) starts at $P$ opposite a whole side with angle $\beta$. We claim that for some $9\le h\le14$ the upper bank of $PP_h$ consists of $h$ consecutive 19s and the lower bank has the form
$$
 C_2 B_2^u A_2 B_2^v,\qquad u+v=h-9 .
$$
All its internal junctions are straddled horizontally.

First obtain a failed slant match in a column rising from $P_i$. Let $w$ be the number of short base letters on this side of the transition. In this frame the first $w$ letters are $B_2$. We have $w\le8$, and $w\le5$ for the side where the inserted $\beta$ is adjacent to the top letter. In column zero the upward $k$ letters are $C_1$. Whenever the whole column is completed by ordinary down cells, the next vertical interval from $P_{i+1}$ to the top is clamped by the horizontal straddler and the exterior. It carries $k$ upward $C_1$ on its new bank. Indeed its length is pure, its initial angle is $\alpha$, and $C_1 C_2$ is forbidden by consecutive $\beta$ at a straight junction. For $i<w$ the last down cell is supplied geometrically by the next top $B_2$. Thus either an internal slant fails first or we reach column $w$. Reaching this column on the side of the inserted $\alpha$ is impossible since the upward $C_1$ run would end with $\beta$ there. On the other side the final slant at the transition faces the inserted $\alpha$, which cannot supply 81.

At a first failure in column $i$, retain only the prefix through that slant, say $l$ letters. At an internal failure the bank continues and two $\beta$ cannot meet, so there is a different whole opposite length, as there is at a top failure. We have $i+l\le14$ since $i<w$ implies $i+l\le7+7$ and $i=w$ implies $i+l\le5+8$.

Raise the row by $q$. The ordinary down cells of this prefix supply the side from $P_{i+1}$ to
$$
 Z=P_i+lp+(q-p)=P_{i+1}+(l-1)p.
$$
The new horizontal 19 leading to $P_{i+1}$ has also been supplied by the first up cell. The point $Z$ is straddled on the failed diagonal. When the failure is inherited on successive rows of the descent, every further endpoint on that diagonal remains straddled, since the total number of supplied slants from its first failure is at most eight and all such multiples of 81 are pure.

Stop at the first common horizontal endpoint $P_h$ after $P$. If $P_{i+1}$ is not common, it is straddled horizontally. Then $l>1$, since two straddles cannot cross. The raised side has both ends clamped, so its upward cover is all $C_1$ as before. Its terminal $\beta$ at $Z$ lies on the continuation of the failed diagonal. Indeed the old $\gamma$ and the ordinary down cell's $\alpha$ leave precisely $\beta$ beside that straddler. Shorten this raised run to its first failure if an earlier match fails, starting the diagonal count anew in that case. Replace $i,l$ by the new column and shortened length. The sum $i+l$ never increases and $l$ decreases. This proves termination. Purity gives $h\ge9$. No earlier endpoint was common, so every interior junction on the lower bank is horizontally straddled.

## Restrictions at the stop

The lower bank starts with $\beta$ and contains one 81, one 90, and $h-9$ short edges. This follows by reducing its length modulo nine and using $h<18$. We give the endpoint details, since the first common point need not be the end of the diagonal.

Whenever a vertical cover terminates at the diagonal straddler $Z$ above, its final upward $C_1$ run cannot start protected to its length. This is the diagonal obstruction in the [run lemma](../../round4/double_stacks.md). In the inherited case, its proof applies unchanged: the already supplied diagonal followed by all prospective steps of the final run has at most eight slants, so purity keeps all intermediate endpoints straddled. The final run has at most $l-1$ letters in the applications below, where $l$ is the length just before the stop. This gives the stated total since along each inherited step the row length drops by at least one.

We exclude lower words ending with $\gamma$, with $C_1$, or with $C_2$ preceded by $\gamma$.

* If the last step has $l=1$, the point $P_h=Z$ is diagonally straddled and the terminal sector below the horizontal is $\alpha+\beta$. Thus $\gamma$ cannot fit. A final $C_1$ starts protected by the preceding $\gamma$ (there is only one $C$ and the word starts with $\beta$). Its slant cannot match the remaining $\alpha$ at the endpoint. A final $C_2$ read backwards starts protected by the remaining $\beta$, and its slant cannot match against the $\alpha$ left beside the preceding $\gamma$.
* Suppose $l>1$ and there is no vertical straddler at $P_h$. The new vertical side up to $Z$ has a pure cover by 90s ending in $C_1$. If there were any $C_2$, the last $C_1$ run would start protected by the $\alpha,\alpha$ junction, impossible. Thus the whole bank is $C_1$. Its first transverse 19 goes horizontally right from $P_h$. The lower neighbor must have angle $\gamma$ since $\alpha$ or $\beta$ would protect this run. A preceding $\gamma$ is impossible. A preceding $C_1$ has a protected start and its slant faces only $\alpha$. A preceding $C_2$ read backwards starts protected by the $\beta$ gap beside that new $\gamma$, and its slant cannot match against $\alpha$ beside the preceding $\gamma$.
* Finally suppose $l>1$ and $P_h$ is vertically straddled. The last up cell's $\gamma$ and down cell's $\beta$ leave exactly $\alpha$ for the lower bank. Suppose it ends with $C_2$ preceded by $\gamma$. At the preceding junction its 81 faces only $\alpha$, so its far tip $U=P_h-19W$ is straddled on the slant. Now $UZ$ is clamped at both ends. Its length $19+90(l-1)$ forces exactly one short edge and $l-1$ edges of length 90, by reduction modulo nine and purity. Its available initial angle on the right is $\alpha+\beta$, since the tip at $U$ contributes $\gamma$ beside the straddler. Its cover ends with $C_1$ at $Z$. That final run starts protected, either by the remaining $\beta$ at $U$, or by a preceding letter ending in $\alpha$ or $\gamma$. This again contradicts the inherited diagonal obstruction.

To finish the word check, an initial $A_1$ can only be followed by $B_1$ letters until the sole $C$. An internal $C_2$ after $\gamma$ is impossible, since in reverse it starts protected by the next junction and its slant faces $\alpha$. A $C_1$ there is protected and cannot be followed by $B_2$. All possible endings are therefore excluded. Starting instead with $C_2$, if the later $A$ is $A_1$ the word must end with $\gamma$. For $A_2$ all intervening $B$ letters must be $B_2$, as must all following ones to avoid a terminal $\gamma$. This proves the claimed form.

## The second realignment with intervening short letters

Put $J=P+90$, $H_j=P-19jW$, $S_j=J-19jW$. At $J$ the first $C_2$ ends in $\alpha$ and the next letter starts in $\gamma$. The intervening $\beta$ supplies a long edge opposite the 19 towards $S_1$. Apply [the second realignment](../../round7/mixed.md#the-second-forced-realignment). For clarity, $H_{j-1}S_{j-1}S_j$ is present at $j=1$ by the $C_2$. For $j\le8$, $S_j$ is vertically straddled by purity. The 81 from $H_{j-1}$ must match because the other end is on the leg. The available angle toward the lower corner on the leg is $\gamma$ and cannot split into two $\alpha$ against an 81. Thus it gives $B_1$ with other endpoint $H_j$. The resulting 90 from $H_j$ to $S_j$ must match too. The available angle at $S_j$ is $\alpha$, giving the next triangle. This forces eight preceding $B_1$ and supplies the ninth triangle. The leg has length at least 819 below $P$.

At step nine the same 81 either matches, giving the ninth $B_1$, or $S_9$ is straddled on the slant. In the latter case the right bank of $JS_9$ starts with $\beta$ and the available terminal sector is $\alpha+\beta$ beside the straddler. The [auxiliary bank lemma](../../round7/mixed.md#an-auxiliary-bank-of-length-171) forces $C_2 A_2$ there.

Suppose this second word occurs. Set
$$
 K_j=J+19j,\qquad L_j=K_j-90W.
$$
The intervening $\beta$ at $L_0$ supplies a long edge horizontally right, while the first $\beta$ at $K_0=J$ supplies a 90 towards $L_0$. We show inductively that the latter 90 propagates as $K_j L_j$ for $0\le j\le u$, with angle $\beta$ at $K_j$ on the right. From any such 90 its triangle has third vertex
$$
 L_{j+1}=K_j+81W^{-2}.
$$
Hence $L_j L_{j+1}$ is a horizontal 19. All these points $L_{j+1}$ are horizontally straddled, by purity and the first long opposite edge at $L_0$, since $u+1\le6$. For $j<u$ the next letter $B_2$ on the horizontal at $K_j$ has third vertex $L_{j+1}$. Its 90 from $K_{j+1}$ must match, by the horizontal lines at both ends. The angle there between that $B_2$ and the next $B_2$ or $A_2$ is $\beta$, giving the induction. But at $K_u$ the $A_2$ has a 19 opposite the 81 to $L_{u+1}$. This would straddle $L_{u+1}$ on a second line, impossible.

Thus nine preceding $B_1$ are necessary. If $k=8$ the leg has exactly eight 90s, eight 81s and nine 19s. It must start with $B_1$ at the lower corner, whereas all nine are required immediately below the upper run and the eight 81s would have to come first. Hence $k\le7$ on each leg. The stated parameter bounds follow.
