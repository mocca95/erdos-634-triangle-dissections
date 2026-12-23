# A straddled transverse edge prevents reflected matches

Use the notation of [the short-run proof](../round3/topword.md). In particular $C_1$ has side 100 in direction $p$ and its first transverse edge $q$ of length 19 enters the selected half-plane, where here $|p|=100$. An up cell has vertices $S,S+p,S+q$. Its slant joins $S+p$ to $S+q$. We use the [depth-nine version](../round4/terminal.md). The raised segments in this note have opposite covers, as they do for a bank on the right of $BU$.

**Lemma.** Take $k\le9$ consecutive $C_1$ in a row from $S$. Assume the opposite bank along the first $q$ starts at $S$ with a whole 90 or 100. Put $Z_0=S+kp$. The last slant $Z_0Z_1$ points along $q-p$, ending at $Z_1=S+(k-1)p+q$. Then:

* At any internal junction the preceding slant has its ordinary down cell.
* Whenever the consecutive diagonal slants $Z_{t-1}Z_t$, $Z_t=S+(k-t)p+tq$, are supplied on this side up to the **first** $Z_j$ not straddled along the diagonal, the opposite bank cannot have a $\gamma$ at that endpoint on the arriving diagonal. Such a nonstraddled endpoint must occur by the $k$th slant.

In particular, at a joint where the opposite bank to one slant starts with a matching 90, it cannot put $\beta$ next to $\beta$. We call such a match reflected.

## Forcing the ordinary matches

Prove both assertions by induction on $k$. The opposite start along $q$ ensures every supplied initial string of $t\le k$ transverse edges of length 19 on that line ends at a straddler by purity of $19t$. Thus for $k=1$ the first diagonal ends on a transverse straddler, where a second $\gamma$ cannot fit.

For any proper prefix of a longer row, its last slant has a whole opposite match of length 90 by the usual short-run proof. Its start is an internal junction, so the continuing bank prevents a slant straddle there. If that match is reflected, both corners at the other end are $\gamma$. The second assertion for this shorter prefix excludes just that. Hence all internal matches are ordinary down cells.

## The endpoint of the diagonal

The down cells now supply the raised segment from $E=S+q$ to $Z_1$ of length $100(k-1)$. Suppose first that $Z_1$ is straddled on the diagonal, or has a $\gamma$ on the opposite bank adjacent to the incoming slant. In either case no straddler is possible there parallel to $p$, since two $\gamma$ exceed $\pi$. At $E$ the transverse straddler gives the same conclusion. Thus the opposite cover is all 100s by purity through eight. At $E$ only the angle $\alpha$ is available between the continuation of $q$ and the raised segment. The first letter is $C_1$. This raised start inherits the same transverse straddles: a supplied chain of $t$ short edges extends the original one to $t+1\le k$. A first $C_2$ would have to meet a protected $C_1$ run at two $\beta$ angles, leaving $3\alpha$ which cannot supply the required matching 90. Therefore the entire cover is $C_1$.

If the opposite $\gamma$ occurs at $Z_1$, the old up cell, its opposite neighbor and the final down cell use $2\gamma+\alpha$ there. The last raised $C_1$ uses $\beta$, leaving $\alpha+\beta$. Its slant must have a matching 90 by the ordinary short-run proof. Indeed no straddle there is possible given the two $\gamma$. The match must start with $\beta$ in that remaining angle, so is reflected. This is impossible by induction for the shorter raised row.

If $Z_1$ is straddled diagonally, the shorter raised row supplies the continuation starting there. By induction the diagonal encounters a nonstraddled endpoint by $Z_k$, and cannot have the claimed opposite $\gamma$ at that endpoint. This proves both assertions. In this induction, the initial transverse hypothesis at a raised row means that the chain already supplied on this line starts at the **original** common endpoint and its total length in steps, including the remaining depth, is at most nine. These are precisely the straddles used above.

## Application to a column

Consider the [first possible failure to add a column](stall.md). Use its notation $M,M',N,V_i$ and $j$ for the number of completed cells. Suppose the first run $C_2$ on the right bank from $M'$ to $V_i$ is followed by $A_2$ or $B_2$. Their $\gamma$ leaves $\beta$ facing the first transverse 19 of this run read in reverse. The opposite bank there starts with a whole 90 or 100. Thus the lemma applies.

The same applies when this first run fills the entire bank, provided the opposite transverse bank at $V_i$ starts with a whole 90 or 100. In either case there is a first nonstraddled point after $q$ slants from $M'$ along $-w^2$, $1\le q\le9$. But the mismatched diagonal computation shows its opposite bank ends with $\gamma$. This contradiction eliminates each such case.
