# A short row cannot end in a reversal

Tony Montero Canete · 23 December 2026 · Erdős problem 634

Use the double-angle tile with $a=81,b=19,c=90$, opposite $\alpha,\beta,\gamma$, where $3\alpha+\beta=\pi$, $\gamma=2\alpha$. Set $W=\exp(i\alpha)$ and $J=W^{-1}$, so $W+J=10/9$. Use the [run fact](../round4/double_stacks.md) and its purity tests. Here $19i,90i$ are pure for $i\le8$ and $81i$ for $i\le9$, meaning every whole partition has the indicated lengths. We work in a convex polygon dissected into these tiles. The segments across which we take opposite triangles are internal, allowing endpoints on the boundary.

Write
$$
 Z_i=Z_0-19i,\qquad L_i=Z_i-81W^2=Z_{i+1}+90J .
$$
Allow an arbitrary rigid motion including reflection. A row of size $m$ consists of
$$
 Z_iZ_{i+1}L_i\quad(0\le i<m),\qquad
 Z_{i+1}L_iL_{i+1}\quad(0\le i<m-1).
$$
The angles in each ordered triple are respectively $(\gamma,\alpha,\beta)$ and $(\beta,\alpha,\gamma)$. The second triangles are called the joins. Their horizontal edges run from $L_0$ to $L_{m-1}$.

A line has **opposite starts** if both banks have a whole edge starting at the stated point in the stated direction. A straddle is an edge containing a point in its relative interior. Say a string of 19s is protected for $t$ steps if for every supplied prefix of $1\le i\le t$ such steps there is a straddle at its end on the opposite bank. This is conditional on the triangles actually occurring.

**Row lemma.** Let $1\le m\le8$. Suppose $Z_0L_0$ is the last of $h$ consecutive 81s on its bank in direction $-W^2$, with opposite starts at the beginning of that string and with at least $m$ consecutive 19s supplied there on the opposite bank. Require $h+m-1\le9$. Neither of the following endings at $Z_mL_{m-1}$ is possible.

1. This is the last of $q$ consecutive 90s in direction $J$ on its bank with opposite starts, beginning opposite a length different from 90, where $q+m-1\le8$.
2. There is a whole opposite 90 with $\alpha$ at $Z_m$, so there are two $\beta$ at $L_{m-1}$. On this opposite bank there is a run of $q$ triangles with their 90s along $J$ ending in this triangle, each starting with $\alpha$ and ending with $\beta$. Their short transverse direction is $J^2$. The first transverse is protected for $t\le8$ steps where $t\ge q+m-2$.

## Protection and a run ending at two beta angles

With the start hypothesis, $L_0$ is straddled on the line of the 81s. Moreover a continuation by 19s on the same bank as the 81s is protected through $m-1$. Indeed the first $m$ opposite 19s preclude a common point before their end by purity of short prefixes (our bank contains an 81). For a common point farther on, a partition of $81h+19i$ with $0\le i<m$ would have at least $i+9$ short edges by reduction modulo nine. Deleting $i$ of them contradicts purity of $81h$.

For ending (2), suppose $m\ge2$ and the triangle below the final horizontal 19 (from $L_{m-2}$ to $L_{m-1}$) has $\gamma$ at $L_{m-1}$. Put $B=L_{m-1}$. This lower triangle has an 81 from $B$ in direction $J^2$. We claim that at least $t-q+1$ successive 19s from $B$ are supplied opposite it.

Indeed apply the run fact to the $q$ letters in (2), including each prefix. All the slants have whole opposite starts, the last because the two $\beta$ exclude a flat. All match, and are ordinary down triangles. At internal junctions two $\beta$ cannot lie in a straight angle, and at the last there are already both $\beta$ of the full fan. Hence the last down triangle supplies a 19 from $B$ along $J^2$. If more are needed, the raised side of length $90q$ is clamped by the two transverse straddles, the first by hypothesis and the last by the initial opposite 81. Its cover is pure 90. It starts with $\alpha$ beside the first straddler and is all $C_1$ since $C_1C_2$ would have consecutive $\beta$. At its last point there is an $\alpha$ from the previous down cell and a $\beta$ from this cover, so the opposite slant starts there and a reflected match is impossible. The run fact with one less step of protection again gives all ordinary matches. Repeat while the remaining protection is at least $q$. The last transverse straddles used here follow by purity through eight 19s. This proves the claim.

## Proof of the row lemma

Induct on $m$. In (1) the last $L$ is straddled in direction $J$ by purity of $90q$. In (2) its two $\beta$ preclude any straddle. Both contradict the first straddle at $m=1$.

For $m>1$, both ends of the horizontal line $L_0 L_{m-1}$ are clamped. Every edge below it has length 19 by purity. Read from $L_0$ towards $L_{m-1}$. Write $+$ for a lower triangle with $\gamma$ first and $-$ for one with $\alpha$ first. There can be no $-+$, since two $\gamma$ cannot lie in a straight angle. Write the word as $+^s-^l$ with $s+l=m-1$.

### The initial plus signs

These are the first triangles of a row in the same orientation as the original, with new $Z_i$ equal to $L_i$. Its 81 history increases to $h+1$. Every internal join in the plus segment is forced. Also, if $s,l>0$, the 90 of the last plus must have its ordinary opposite triangle at the change of sign.

To see this take the first failure after $j$ plus signs, $1\le j\le s$, where there is still a following sign. The new row up to this point has size $j$ and all earlier joins. At $L_j$ the straight lower fan contains the terminal $\alpha$ of the preceding plus and the initial $\gamma$ or $\alpha$ of the next letter. If the opposite length on the new 90 differs, ending (1) holds with $q=1$. If it is 90 with $\alpha$ at $L_j$, a following $\gamma$ is impossible. A following $\alpha$ leaves precisely $\beta$ between it and that opposite $\alpha$. Thus the transverse 19 of the opposite triangle faces a long edge, giving ending (2) with $q=1,t=8$. Both contradict induction. The only possible match is therefore $\beta$ at $L_j$, as claimed. At a change of sign the remaining angle beside the minus is $\alpha$.

If $l=0$, apply induction to the entire new row of size $m-1$. In (1) the 90 history extends by one step, since the incoming plus ends with an edge along $J$ continuing the old 90. In (2) both $\beta$ are used at the old endpoint. If the opposite length on the new 90 is different, apply (1) with history one. Otherwise its angle there must be $\alpha$ and the run in (2) extends by one, with unchanged initial protection. The inequalities in both cases are preserved. This excludes $l=0$.

### Reading the final minus signs backwards

If $l>0$, ending (1) of the original row is impossible. The final $L$ would have two $\gamma$, one from a join above and one below, beside a straddler. Thus (2) holds. The preceding run calculation supplies $t-q+1\ge m-1$ opposite 19s on the 81 from the final $L$ in direction $J^2$.

Read the minus segment backwards, reflecting the coordinates across a vertical line. Its first 81 therefore has the required opposite string for size $l$, with $h=1$. Every internal join is forced by the first-failure argument just given, now applied to the reflected row. At its final point $L_s$ the reversed row's final 90 goes along $-W$. Beside it the opposite angle is $\alpha$. For $s>0$ this follows from the ordinary match at the change of sign above. For $s=0$ the straddler parallel to $-W^2$ leaves $2\alpha$ below the leftward horizontal and the minus uses one $\alpha$.

If the length opposite the last 90 is different, ending (1) applies to this row with $q=1$. If equal, the opposite $\alpha$ has its transverse 19 along $-W^2$. For $s>0$ it faces the 81 of the ordinary triangle just forced at the change of sign. For $s=0$ it continues the original $h$ edges of length 81, so has protection through $m-1$ by the initial observation. Either gives (2) with $q=1$ and enough protection. Since $l<m$, both are impossible. This finishes the induction.
