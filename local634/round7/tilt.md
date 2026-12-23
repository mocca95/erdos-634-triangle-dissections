# The descending parallelogram from a tilted start

Use the [floor argument](floor.md) with $r\le8$ and $\alpha$ inserted beside the left top letter. In particular
$$
 T=M+19r,\qquad p=-90W,\quad q=-19W^2,\quad q-p=-81W^4.
$$
Write $D=T+np$ for the lower end of the maximal wall starting from $T$ in direction $-W$. The upper and lower walls at this abscissa cannot meet, so $1\le n\le k-2\le6$. Both banks of the upper wall are pure 90. On its right bank read downwards the first letter is $C_1$ from the inserted $\alpha$, hence they are all $C_1$ since $C_1 C_2$ is impossible.

**Claim.** An ordinary parallelogram with sides $np$ and $(9-n)q$ from $T$ is supplied by the tiling. More precisely all the elementary cells have their two ordinary triangles along the diagonal $q-p$. When $10-r\le8$ the parallelogram extends to width $(10-n)q$. This argument alone gives no complete obstruction.

## The fan at D

The outward 90 facing the left leg ends with $\beta$ at $D$, by the strict list from the floor calculation. The last inward letter also ends with $\beta$. Thus the fan at $D$ has no straddler, since a straight angle can only contain one $\beta$. The $C_1$ run has the opposing $\beta$ at $T$ across its first $q$, so all its slants match by the [run proof](../round4/double_stacks.md). These matches are ordinary since two $\beta$ cannot meet at the internal junctions and the full fan at $D$ already has both $\beta$. The last down cell therefore has a 19 along $-W^2$ from $D$.

The outward slant from $D$ is $-81W^{-2}$. Its next counterclockwise neighbor must be a $\gamma$. A $\beta$ is impossible by the count and an $\alpha$ would give the forbidden strict direction $-W^{-1}$ toward the left leg. Thus this corner reaches $-1$ with a 19. The gap between $-1$ and $-W^2$ is $\gamma$. If split, its two $\alpha$ would give a continuation along $-W$, impossible by maximality. Hence it is a single $\gamma$. Its ray along $-1$ must have length 19 by the projection and so it supplies an 81 along $-W^2$. The first transverse sides at both $T$ and $D$ consequently face long edges.

## The columns

Set $T_j=T+jq,\ D_j=D+jq$. Column zero, from $T D$ to $T_1D_1$, has just been established. If the preceding columns have been completed, both $T_j,D_j$ for $1\le j\le8$ are straddled along $q$ by purity of $19j$. Thus the next cover of $T_jD_j$ is pure 90 by purity of $90n$. It starts with $\alpha$ since the transverse straddler and the ray $-W$ leave just that angle on the right, so it consists of $C_1$ letters. For $j+n\le8$ the original transverse protection gives the matching 81 on every slant. At $D_j$ the preceding down cell contributes $\alpha$ and the new terminal letter $\beta$, leaving exactly $\gamma$ beside the straddler. Thus all matches are ordinary. This proves the claimed parallelogram through column $8-n$.

## One additional column

When $10-r\le8$, apply the reflected floor argument to the right leg. The 90 from $T$ along $W^{-1}$ in the first $B_1$ toward the right belongs to a wall clamped by that floor. Thus its opposite edge in the inserted $\beta$ is also 90, so the first opposite edge from $T$ along $q$ has length 81.

Consider the next column $j=9-n$. Its start protection suffices for all proper prefixes. If the last slant has no match, it starts opposite a whole edge of length different from 81, since $D_j$ is straddled transversely. In that case the same descent as in [the mixed-word exclusion](mixed.md) forces $n$ diagonal slants from $D_j$ to $T_9$. For detail, each row at $T_l$ has $9-l$ cells, beginning at $l=j$. Its proper prefixes are protected by the first eight transverse steps from $T$, so every internal slant matches ordinarily. Whenever $l<8$, the raised row has length $90(8-l)$ with both ends clamped by the transverse and diagonal straddlers. The diagonal straddles follow from purity through $81n$ and the different initial opposite length. Thus the raised cover is all 90s, starting with $\alpha$ at $T_{l+1}$, and all its letters are $C_1$. This gives the next row.

At $T_9$ the diagonal straddler would clamp the transverse interval $TT_9$ of length 171. As in the mixed-word proof, its opposite bank starts with $\beta$ and has an available terminal angle $\alpha+\beta$ beside that straddler. The auxiliary bank lemma there requires $C_2A_2$, contradicting the first 81. Thus the last slant must match. As before its match is ordinary. This gives the extra column.
