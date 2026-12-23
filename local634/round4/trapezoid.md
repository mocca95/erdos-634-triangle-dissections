# The lower trapezoid when the two upper stacks are standard

The [macro obstruction](double_stacks.md) leaves $x,y,z$ with sum 19. If the upper two pieces $OSBY$ and $YCMO$ are the usual strips of [Arifuddin's construction](https://github.com/Foundation-0/incentre-lattices/blob/01df1e4550de07d02b2c9b9880cc0dae9ba8e22d/erdos_634/PROOF.md), their initial indices $x,y$ are both at least nine. Thus $(x,y,z)=(9,9,1)$. The missing piece is the isosceles trapezoid $AMOS$ with legs $1539$, short base $MO=190$, long base $AS=1900$ and base angles $\alpha$. Its area in tile units is $19(10^2-1)=1881$. Filling it by the same tile, in any orientations, would yield the double-angle candidate for 6859. There is no claim of such a filling.

Here is an obstruction to short upper-corner runs. Use the letters and protection argument of [the macro note](double_stacks.md). Read the legs from their lower to upper endpoints, and the short base from $M$ to $O$.

* On each leg the only possible letters are $A_1,B_1,C_1,C_2$. The counts of 81 and 90 agree and are at most eight. Each leg ends in $A_1,B_1$ or $C_1$.
* On the short base the word of lengths is either one of each length, or ten sides of length 19. In the latter case its letters are $B_2^r B_1^{r'}$ with $r,r'>0$. The left leg ends with a maximal $C_1$ run of length $k$, and the right leg with one of length $k'$. At least one of the following holds:
$$
 r\ge9,\qquad r'\ge9,\qquad r+k\ge11,\qquad r'+k'\ge11 .
$$

Indeed $1539=9\cdot171$ forces equal counts $i$ of 81 and 90, $0\le i\le8$, with one apparent additional case $i=9$ and a second case of 19 edges of length 81. In the latter case no $\alpha$ can start the side. In the former, every side edge contributes a $\beta$, every junction takes at most one, and the upper terminal corner $\pi-\alpha=2\alpha+\beta$ takes at most one. Thus all edges are directed with $\beta$ last. The first $C_1$ run is protected even through length nine, and the required following $A_2$ is impossible. The no-first-$A_2,B_2$ proof from the macro note now applies along the leg since it uses only the first corner. A final $C_2$ run read backwards starts protected since its initial $\alpha$ at the upper corner leaves $\alpha+\beta$. It cannot terminate at the lower end or meet a previous $A_1,B_1,C_1$.

The options on the short base follow by length. Suppose all ten edges are short. At $M$ the leg cannot end with $\gamma$, since only $\beta$ would remain. Hence it ends in a $C_1$ run. This run starts at $P$ after an angle $\gamma$ or $\alpha$ or on the exterior. In fact the $\alpha$ predecessor could only be $C_2$. In that case $C_2$ read backwards starts protected by the same $\alpha,\alpha$ gap, and its terminal $\beta$ would meet an earlier $A_1,B_1,C_1$ or the lower corner. Thus no $C_2$ immediately precedes this run. There is an exterior transverse edge at $P$ or an opposite $\beta$ neighbor. The run fact forces standard down triangles at every junction and at $M$, since a second $\beta$ cannot fit. In particular the top edge begins with $B_2$. Symmetrically it ends with $B_1$. Two consecutive $\gamma$ cannot meet, so there is just one change, at a point $T$.

## Propagating the two widths

Assume $r\le8$ and $r+k\le10$. Let $p=90W$, $q=19E$, so $M=P+kp$, and put $P_i=P+iq$, $M_i=M+iq$. We show that at $T=M_r$ the exposed sector adjacent to the last $B_2$ on the left has angle $\beta$.

For $1\le i\le r$ the first $i$ completed layers up to $P_i M_i$ will be supplied by standard down triangles. More precisely layer zero has been completed above. Suppose the first $i$ layers are complete. At $P_i$ the horizontal line either is exterior or has a straddling edge opposite the supplied $q$ steps by purity through length eight. At $M_i$ the top line is exterior. Consequently the opposite bank of $P_i M_i$ consists entirely of $k$ sides of length 90 by purity. Read it upwards. Since $C_1 C_2$ would have two $\beta$ at a straight junction, its word is $C_2^a C_1^{k-a}$.

If $a>0$, read the $C_2$ part backwards. Its start is protected. At an interior $C_2 C_1$ junction the two $\alpha$ leave $\alpha+\beta$. If $a=k$, the previous $B_2$ on the top already has its terminal $\alpha$ at $M_i$. The next top letter is $B_2$ or $B_1$. With the new $\alpha$ this is impossible for a $B_2$ and leaves exactly $\beta$ for a $B_1$. Thus protection to depth eight holds here too. At $P_i$ the previous layer has a $\gamma$ at the upper end of its first $q$ edge. The terminal $\beta$ of the reversed run therefore faces only $\alpha$ beside the horizontal exterior or straddle. The opposite slant starts there with a non-81, contrary to the run fact.

This proves the whole cover is $C_1^k$. For $i=r$, its last $\beta$ at $T$ is the desired assertion. For $i<r$, the continuing $B_2$ supplies the final down triangle geometrically, since its $\gamma$ uses the horizontal 19 and the other leg of length 81 at that vertex. All earlier slants match by the run fact applied to prefixes of length at most $k-1$, because $i+k-1\le r+k-2\le8$ and the original $q$ chain is protected for eight steps. The matches are standard. This completes the inductive step.

The right leg has the same result under $r'\le8$ and $r'+k'\le10$. If all four inequalities held, then both copies of $\beta$ would occur at the straight point $T$ in addition to the two $\alpha$ endpoints of the top letters. They are distinct sectors: the two rays of the arriving layers into the trapezoid are inclined to the horizontal by $\alpha$ on opposite sides, leaving $\pi-2\alpha=\alpha+\beta>\beta$ between them. The two $\beta$ angles are impossible in a straight fan, proving the obstruction.

This proof does not address a wide run that encounters the first possible horizontal realignment, or a short base with one edge of each length.

## The other upper word

If the top consists of one each of 81,19,90 then, up to reflection, the word must be
$$
 B_2 A_2 C_1.
$$
Moreover the left leg ends with all eight of its 90s consecutively. These are preceded by eight 81s and nine 19s in some order. The right leg ends with a 19. At the interior junction between $A_2$ and $C_1$ the remaining angle $\gamma$ must be split into two $\alpha$.

To check this, at the left endpoint the choices are $A_1,C_2,B_2$. Indeed an arriving $\gamma$ leaves $\beta$, and a terminal $C_1$ run forces $B_2$ as before. At the right endpoint reverse the choices. Using that neither $\beta\beta$ nor $\gamma\gamma$ can occur at a straight junction leaves just the following five words up to reflection:
$$
 A_1B_1C_1,\quad A_1C_1B_1,\quad A_1C_2B_1,\quad
 B_2A_1C_1,\quad B_2A_2C_1 .
$$

In the first two, the $A_1$ at $M$ has a 90 slant against a terminal $\gamma$ on the left leg and a transverse 19 at its other endpoint against $\beta$ (the next angle is $\alpha$). Both are therefore opposed by a different length, making their common tip a double straddle by purity, impossible. In the third case the reversed $C_2$ run is protected because the $\alpha,\alpha$ junction leaves $\alpha+\beta$. Its slant cannot match against the $\gamma$ of $A_1$.

In the last two words $M$ starts with a single $B_2$. Apply the first-layer argument for $P_1 M_1$ above. The only possible change there is that after the initial $B_2$ the next top letter has angle $\beta$ or $\gamma$. At $M_1$ the putative final $C_2$ would have $\alpha$ alongside the preceding top $\alpha$, leaving $\alpha+\beta$. Thus the $\gamma$ is impossible, and a $\beta$ would give an $\alpha$ neighbor at this $C_2$. The same reverse-run argument excludes every $C_2$ in this cover. The cover therefore ends with $\beta$, excluding $B_2A_1C_1$. For $B_2A_2C_1$ the $\gamma$ of $A_2$ must supply the entire gap from this $\beta$ to the outgoing top ray. Its transverse side has length 19, so the last slant of the cover has no matching 81. A cover of length $k\le7$ would be protected for all $k$ steps by the original eight-step protection, impossible. Hence $k=8$.

At the next top junction, the remaining $\gamma$ between $A_2$'s $\beta$ and $C_1$'s $\alpha$ cannot be a single $\gamma$ tile. Otherwise the slant of length 90 at this $\beta$ and the 19 side of $A_2$ at the preceding junction (opposed by the 81 just identified) both face different lengths, making their common tip a double straddle. Thus the split is compulsory. The rightmost $C_1$ now starts protected by the $\alpha$ across its transverse 19. Its slant of length 81 matches at $O$, where only $\gamma$ is left on the right leg. That leg must therefore end with $B_1$.
