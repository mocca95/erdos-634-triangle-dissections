# A local example at height 152

The calculation in [drop.md](drop.md) leaves $k=8,d=19,A=0$ in its most restrictive walk case. Here $h=152$, $D=53.2$, $B=(1520,152)$ and $U=(1520,1862)$. There is an exact local construction with this collar and its lower rows. The [verifier](frontier.py) supplies coordinates for every triangle. The following polygon uses physical coordinates:
$$
 (0,0),(919,0),(1639,152),B,U,(380,1862),(19,152),(19,990),(0,900).
$$

1. Insert the [six-layer exchange](../round3/shell.md) with its lower left corner at $(19,152)$. It gives 2641 triangles either in the ordinary grid or using the 361-piece core.
2. Below this region put eight rows of triangles with $a$ edges horizontal. The bottom width is $10a$, the top width $18a$. These rows use 224 pieces. The last 119 units of their upper bank extend to the right of $B$.
3. Put 21 triangles along the left edge, with the last one reaching $(19,990)$. At $x=19$ there are eleven consecutive $a$ lengths, with the first 152 units facing the eight $b$ lengths of the preceding rows. This step is simply a choice of partial filling.

The verifier uses the squared-length form $x^2+0.9xy+y^2$, checks containment and triangle determinants, and compares oriented boundaries on every line by recording endpoints as in [the exchange proof](../round3/exchange.md). Since the polygon is simple and the triangles are positively oriented in this comparison, winding numbers give multiplicity one inside and zero outside away from edges. Both versions use 2886 tiles. The unfilled area is 3973 tiles. **No completion is possible.** At $(19,152)$ the vertical edge from $(19,90)$ to $(19,180)$ straddles the point. A leftward continuation of the horizontal cut would enter a tile interior, so $A=0$ in any completion. The [terminal obstruction](terminal.md) rules this out. This also applies to the switched version since its inner collar could first be returned to the ordinary grid.

Independently, the **trial chain** on the right would go from $U$ to $(1558,1827.8)$, then $(1558,1846.8)$, then $(1710,1710)$. Its step pattern in the notation of the right cut is $C^2JC^8$. Its signed area after closing as in that proof is 2204 tile units, and its weight is $190\cdot29$. The script checks these values and an admissible count decomposition of the base. The segments of the trial chain from $U$ to the opposite side have not been realized by tiles. The local construction and the algebraic test on that chain are separate checks. In particular no extension of the two banks of the 119-unit overhang or of the narrow angle at $(19,152)$ is asserted.

## What fails in combining the distances alone

For an arbitrary translation the equality $10(d+D)+9h=2090$ gives a necessary positive sum with length coefficients from $10S+9S$, where $S=\langle 19,90,100\rangle$. It has generators $190,900,1000,171,810$. [mixed.py](mixed.py) runs the uncompressed transfer counting multiplicities with this set of coefficients, restricting to indices through 20 for an experiment. Its 95618 coefficient vectors already ignore the choices of which contributions belong to which of three walks. A single fractional example in the relaxation is
$$
 d=19|t_3|=3.61,\qquad h=90|t_3|=17.1,\qquad D=190|t_1|=190.
$$
This exhibits the loss of information in this arithmetic test. It gives no evidence that these walks satisfy the simultaneous endpoint, incidence or tile conditions. A cutoff of 20 is insufficient for an exhaustive negative conclusion.
