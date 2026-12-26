# Independent rounding of the two axes

Tony Montero Canete · [Erdős 634](https://erdosproblemaday.com/problem/634)

**Corollary of the [concentration theorem](README.md) with an additional geometric argument.** Under its hypotheses there is exactly **one** root owner with descendants, in either family. It has at most two children, at distinct labels. Its branch has current at least 10 in double angle and 11 in theta.

## A projected perimeter bound with floors

Take one of the children $F$, at its unique index. Let $p_1,p_2$ count positive short sides on blocks owned by $F$, separately on its two axes. Use the notation $D,m,J$ of the theorem. Then
$$
 \lfloor p_1/D\rfloor+\lfloor p_2/D\rfloor
 \ \ge\ 9-\frac{m-2}{38}-\frac J2.                           \tag{1}
$$
In particular the sum of floors is at least nine for $J=0$ and $m\le32$. This gives a joint bound even if neither count is divisible by $D$.

Take coordinates in the two unit axial directions $d_j,d_{j+3}$ at acute angle $\beta$, with a tile vertex as origin. All tile vertices of $F$ have integral coordinates. Indeed the three vertices of a tile differ by coordinate multiples of $D$. To pass between two tiles along a block that joins them, the bank endpoints are at integral distances from a common start on this axial line, since all the edges there have integral lengths. This also covers both ends of each outside short on these blocks.

On one coordinate define $r_s(x)$ as the representative of $19^{-1}x\pmod D$ in $[s,s+D-1]$, and put $f_s(x)=x-19r_s(x)$. Here $s$ ranges from 0 to $D-1$. Differences divisible by $D$ are preserved. For a step of 19 the image step is zero or $19D$, with the latter occurring at exactly one choice of $s$. Apply this operation independently on the two coordinates. Each tile of $F$ undergoes a translation, preserving both its shape and its orientation. On a given axis choose the parameter that minimizes the total image length of positive outside shorts parallel to it. In units of 19 this length is a multiple of $D$, at most $D\lfloor p_i/D\rfloor$ by averaging. Both choices work at once, as the length uses only the coordinate parallel to the edge.

Consider the formal sum of all the translated, counterclockwise tile boundaries of $F$. Collinear cancellation on each original block still holds after including the transformed outside shorts there. Each bank telescopes to the same image endpoints on one line. This uses only whole edges and does not require the coordinate map to be monotone on arbitrary integers. Inside $F$ every short pair from a nonattachment label still cancels since the endpoints still agree. The translated union can have overlapping tiles. The boundary sum with multiplicities is nevertheless represented by at most $m$ translated short sides of $F$ and the negatives of all transformed outside shorts. If $p'$ counts the total positive outside length in units of 19 after the changes, its negative counterpart is $p'+DJ$ by the unchanged signed axial sums.

Use the sum of the two physical coordinates as projection. The increasing path of the [single-index perimeter proof](../../perimeter.md) has projection length at least $172D$ and consists of whole axial edges joined at genuine common vertices. After the translations their common endpoints persist and their changes in projection are identical. At every generic level across this span there is a positive-length slice of at least one translated triangle. The sum of slice indicators is a nonnegative integer function of compact support on the slicing line, positive somewhere. Its total jump variation is at least two. Each jump is the signed crossing multiplicity of the summed boundary, up to a global sign. Integrating gives at least $344D$ in total projected variation of any representative of this boundary. Each of the $m$ translated short sides has projected variation $D$, and every transformed axial length projects in full. Thus
$$
 344D\le mD+19(2p'+DJ).
$$
Together with $p'\le D(\lfloor p_1/D\rfloor+\lfloor p_2/D\rfloor)$ this proves (1).

## Current cost

The only remaining case in which two root owners could have descendants has both branch currents nine and one child of current zero on each. In fact for a sole child at one label with $J=0$ write $u,v$ for the floors in (1), ordered by the $G,H$ indices. Indeed the shorts facing axes $j,j+3$ come from parent indices $k-3,k$ respectively since $k=j+l$ with $l=1,2$. Besides the $Du,Dv$ mandatory positive slots, the parent supplies $B\ge1$ positive matches to the negative child shorts. By the coefficient pairs of [§1](README.md#1-splitting-the-signed-counts-at-one-link), these matches are at the $G$ index for $D=9$ and the $H$ index for $D=10$. Moreover $u\ge B\ge1$. Indeed the axis contributing $-D(B+9J)$ in §3 of the concentration proof is the one at the $G$ index, as is seen by taking $l=1,2$ in its coefficient pairs. Thus the parent needs at least
$$
 \begin{cases}
 \lceil(9u+B)/9\rceil+\lceil9v/10\rceil \ge10 & (D=9),\\
 \lceil10u/9\rceil+\lceil(10v+B)/10\rceil \ge11 & (D=10).
 \end{cases}
$$
Here $u+v\ge9$, and in the first case $v\le9$ or $v\ge10$ suffice separately. In theta a branch of current ten cannot have two labels by the singleton test at effective current nine in §4 of the concentration theorem. If instead it has one child of nonzero current the lower bound follows from (3) there. This proves the current bounds and excludes two such branches.

## Siblings

Only double angle remains to check. Two siblings would each have current zero and consume a total of 17 parent current units. Write $u_i,v_i$ for their floors as above. If the two $H$ indices differ then the three or four involved indices already require at least
$$
 u_1+u_2+\lceil9v_1/10\rceil+\lceil9v_2/10\rceil\ge18.
$$
This uses the separation of $G,H$ by parity at a fixed label. If the two $H$ indices coincide, no negative child short can be on a sibling's axial block. Children of the same residue class cannot do so. At common $H$ index $k$ the two possibilities for their lower indices are $k+2$ at $l=1$ and $k-2$ at $l=2$. Their nonparent short exponents are $k+4$ and $k-1$, respectively, neither an axis of the other. There is also no opposite positive child short in these directions. Thus at least one extra positive parent slot is needed on a $G$ index to match negative child shorts. This costs at least $u_1+u_2+1$ units of current there. The shared $H$ index requires $\lceil9(v_1+v_2)/10\rceil$, bringing the total to at least 18. Both cases are impossible.
