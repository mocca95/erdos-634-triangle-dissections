# Consequences for an arbitrary realization of 6859

Use [Paliy's prime cube reduction](../round7/relaxation.md) to the two isosceles candidates. The [theta](extreme/theta.md) and [double-angle](extreme/README.md) proofs exclude every dissection in which all owners are incident to the root. Hence at least one last attachment as defined in the [local bound](tree/README.md) exists.

## A negative traversal at scalar phase zero

At least one short edge at **scalar phase zero** has negative traversal. In fact at least $k$ such negative traversals have nonidentity labels, where $k$ is the number of last attachments.

Indeed, choose a last attachment. If its scalar phase is zero, the local bound already gives at least 42 such edges in theta or 36 in double angle. Otherwise choose a terminal child and one of its occupied indices. The coordinate in its coset mapping to scalar phase zero is different from the attachment. By [the terminal recurrence](../round8/theta/README.md#2-component-counts), at each such coordinate both signs occur. In detail the common count at local phase $i\ne0$ after reversal if necessary is $Q_0+(19-i)J$. This is positive for $J>0$, equals $P_0-iJ>0$ for $J<0$, and for $J=0$ it is positive by occupancy. The label of the resulting pair is a leaf distinct from the identity. Different last attachments provide distinct witnesses since their terminal children are disjoint and their nonattachment labels are leaves.

## An imbalance at another scalar phase

At some nonzero scalar phase and some lower index the two short traversal counts differ, even pooling both hands. In particular at least one short side away from phase zero fails to pair by a half-turn with a tile of the same hand and index.

Otherwise apply [the endpoint calculation](../round8/theta/README.md#2-component-counts) over the whole dissection in scalar phase at each lower index, reversing phase at odd indices. Its telescoping along every exponent still holds, since exterior sides have equal endpoint phases. With $P_i,Q_i$ the positive and negative short counts, $P_i=Q_i$ off zero by assumption. Hence the number at this index is $19^2|J_j|+38\min(P_0,Q_0)$, where $19J_j=P_0-Q_0$ is its signed population. The boundary polynomial of the full triangle gives $\sum J_j=19$. Saturation by 6859 forces positive signs at zero, a contradiction.

Quantitatively at least $\lceil19k/18\rceil$ positive traversals away from zero cannot be paired at the same index. Indeed, retaining both signs at each index, the recurrence $P_{j,i}-Q_{j,i+1}=J_j$ gives
$$
 \sum_{j,i}i(P_{j,i}-Q_{j,i})
 =171\sum_j J_j+19\sum_jQ_{j,0}-\sum_{j,i}Q_{j,i}
 =19\sum_j Q_{j,0}\ge19k.
$$
Here $0\le i\le18$, and the total negative count is $(6859-361)/2=3249$. Each positive excess away from zero contributes at most 18 per traversal.

## Interior T-junctions

Let $k$ count distinct last attachments, so $k\ge1$. By (10) of [the local bound](tree/README.md) the number of distinct interior T-junctions is at least
$$
 \begin{cases}
 705+84k\ge789 &\text{in theta},\\
 694+72k\ge766 &\text{in double angle}.
 \end{cases}
$$
This strengthens the earlier theta estimate of 785 obtained without the root exclusion. Neither the finite enumeration in §§4–5 of the local bound nor any upper bound on the number of directions is required for this deduction.
