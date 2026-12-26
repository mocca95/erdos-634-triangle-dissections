# Using the ends of the outside banks

Tony Montero Canete · [Erdős 634](https://erdosproblemaday.com/problem/634)

Use the [outside-bank hypotheses and geometry](../../round11/banks/README.md) at 6859. Consider its 1,488 connected-transition candidates for a terminal owner $F$ of 76 tiles. Suppose it is the only child at its attachment $\lambda$, with parent $P$, and that the first eight labels in **both** senses from $\lambda$ are isolated in $P$. As in that argument, each bank facing $F$ is a row of translates, and the same hand applies to every bank. Under these assumptions the test below leaves **422** candidates in double angle and **294** in theta, down from 462 and 314 respectively. The counts include multiplicities of the original enumeration. None of the survivors is a certified extension. The [tree result](README.md) has different hypotheses and is not used here.

## A support point at an end

Starting at either end $A$ read a bank of $n$ short sides so its first tile has vertices $A,A+q-p,A+q$. Thus $|q-p|=19$, $|p|,|q|$ are $9D,10D$ in some order, and $p,q$ enclose the least tile angle $\beta$. A ray of length $l$ here means a whole tile side of that length starting at the specified point. We use any of the following **anchors**.

1. Another ray from $A$ along $q$ has length different from $|q|$.
2. A ray from $A$ along $p$ has length different from $|p|$.
3. An exposed short side of $F$ goes from $B$ to $A$ along $p$, and a long ray from $B$ runs in this same direction across $A$, from $P$.

**Lemma.** For $1\le k\le9$ and $n\ge2k-1$, an anchor implies that the target contains $A+kq$. This is a convexity test. The point need not be an actual grid tip.

Use the [constrained-row proof](../../round11/banks/README.md#a-bank-lemma). A mismatch on the $q$ slant starts a constraint. A translated row with remaining scale $k$ having both ends constrained has at least $k$ tiles. A row of at least $k$ constrained at its first end has an ordinary grid of scale $k$ there, with tip $A+kq$. The history limit in that proof is $9-k$. These facts give case 1 immediately.

In case 2 the gap between $p,q$ is on the outside of the first triangle, and contains exactly one $\beta$ corner since this is the least angle. In case 3 the line through $B,A$ continues beyond $A$ by the straddler, giving the same gap. The straddler occupies the side away from the first tile. If the triangle filling this gap uses a different length along $q$, case 1 applies. Otherwise it has vertices $A,A+p,A+q$.

As long as this choice repeats we claim the successive points $A+ip$ for $1\le i\le k-1$ reached this way are straddled on this slant. In case 2 this follows from purity of $i|p|$ for $1\le i\le8$ and the different initial opposite length, as in the bank lemma. In case 3 suppose a first common endpoint occurs after $i$ steps. The two partitions from $B$ have length $19+i|p|$. The opposite one starts long. Its short count is 1 modulo $D$, so removing one short gives the pure length $i|p|$. Thus its short must start after $r$ consecutive sides of length $|p|$ with $1\le r\le i$. These advance the phase from $\lambda$ by $r$ identical unit increments. At that isolated label only $P$ can supply a short, impossible on a line axial in $P$. Here $B$ has label $\lambda$, and the segment up to the first common endpoint is on a block of $P$. This proves the claim. In case 2 a different whole opposite length on $p$ really is opposite when the gap triangle uses $p$ itself, since two whole sides from the same point on the same side of the line cannot overlap.

More explicitly, after $i$ repeated choices, the current row starts at $S=A+ip$, with remaining scale $k-i$. It has at least $k-i$ tiles **or** its right end is constrained with history at most $i$. Initially the length suffices. If the next gap triangle mismatches $q$, the left end becomes constrained and the ordinary grid theorem quoted above applies even in the second alternative. We obtain the tip $S+(k-i)q$.

Otherwise take the prefix through the tile before the first interchanged internal join, or the full row if all joins are usual. A truncation gives the prefix a fresh right constraint. Across the extra gap triangle at $S$ and every usual join of this prefix there is a half-turn partner. Indeed the short sides are at the next isolated label, their tips just before the step being at the current label. The resulting translated row starts at $S+p$, has the same length as the prefix, and inherits a right constraint when present because the outermost right slant continues the old one. The straddle just proved leaves precisely the next $\beta$ gap between $p,q$ there. This iteration is needed only while $k-i\ge2$. At remaining scale one the first tile itself supplies the tip.

Consequently the target contains $A+kq-i(q-p)$ for some $0\le i\le k-1$. The original bank lemma applied to the first $2k-1$ tiles supplies a tip $A+kq+j(q-p)$ with $0\le j\le k-1$. The segment between them contains $A+kq$.

## Identifying anchors and testing fit

Use the positive acute basis of the earlier enumeration and $h=1$ when each outside triangle begins with the long side $10D$ along a bank traversed with $F$ on the left. Otherwise $h=-1$. The two terminal short directions are parallel to $(10,-9)$ and $(9,-10)$. The first is axial in $P$ if $h=1$, the second if $h=-1$. For example, on a positively directed first-axis bank the first slant for $h=1$ is parallel to $(10,-9)$ and the first slant for $h=-1$ is parallel to $(9,-10)$ by the [tip formula](../../round11/banks/README.md#a-geometric-filter-for-a-sole-child). Both directions of exposed bank need not occur. On a second-axis bank the same formula gives the same respective directions, using the second slant for both hands. These two possible short exponents of $F$ are in different classes modulo three.

Every exposed nonaxial short of $F$ at $\lambda$ therefore has a matching short of $P$. It is on a short-only block since neither owner has that axis. A half-turn would keep the same lower index and hence the same axial class, which is impossible. The matching tile is its reflection in the short side. For the terminal triangle with tip $o$ and ordered short endpoints $p_0,q_0$ as in the enumeration, its reflected tip is
$$
 2p_0-o+\frac{361-19hD^2}{361}(q_0-p_0).
$$
This follows by orthogonal projection, since the nonaxial type has $|p_0-o|=9D$ when $h=1$ and $10D$ otherwise. Coincident terminal short pairs are skipped.

Run `python3 -B local634/round12/grid/anchors.py` from the repository root. The [verifier](anchors.py) retains the uniform choices passing the previous first and last triangle contact test. It adds the reflected tips and uses the long rays of these tiles and the first and last bank tiles, together with the exposed axial-in-$P$ shorts of $F$, for tests 1 and 2. For test 3 it uses a long ray certified at the other end of the short. That ray is either an actual first slant or the side of the forced $\beta$ triangle from test 2 there. That triangle is in $P$ by its shared long slant, and either of its possible lengths exceeds 19.

At each end use the lemma when applicable. Otherwise retain the earlier support point $A+kq+(k-1)(q-p)$ for $n\ge3k-2$. All these points are tested simultaneously for translation and rotation into the target by the [exact integer hull test](../../round11/banks/README.md#exact-fitting-in-a-triangle). Passing only confirms fit of the test points. In particular it leaves open the higher rows at the unanchored ends and the compatibility of the surrounding tiles.
