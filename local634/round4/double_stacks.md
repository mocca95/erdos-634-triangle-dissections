# A macro obstruction at 6859 in the double-angle setting

Use the double-angle tile with side lengths $a=81,b=19,c=90$, opposite angles $\alpha,\beta,\gamma$ where $\beta=\pi-3\alpha,\gamma=2\alpha$, and $2\cos\alpha=10/9$. Write $W=\exp(i\alpha)$, $J=1/W$, $E=1$. The target has base $AB$ of length 3610 directed along $E$ and legs $AC,CB$ of length 3249 directed along $W,J$. All decimal quantities, if any, are exact.

Consider the following three-region dissection of the target, with **arbitrary** further tilings by whole tiles. The boundaries describe two of the stacks in [Arifuddin's construction](https://github.com/Foundation-0/incentre-lattices/blob/01df1e4550de07d02b2c9b9880cc0dae9ba8e22d/erdos_634/PROOF.md). We assume nothing about the stacks' interior layouts, layer counts, initial lengths or tiling directions. Every named segment follows the edges of tiles.

* $M$ is on $AC$, $Y$ on $CB$, $S$ on $AB$, and $O$ is interior.
* $MO$ is parallel and codirected with $AB$, $OY$ with $AC$, and $OS$ with $CB$.
* The three regions are $OSBY$, $YCMO$ and $AMOS$, with positive sides.

**Proposition.** The lengths $OS, OY, YC$ are respectively $171x,171y,171z$ with positive integers $x+y+z=19$ and $x,z\le9$. It is impossible to have in addition the core of Arifuddin's construction, namely a subtriangle $ORS$ tiled by whole tiles, with $R$ on $AS$ and $OS, OR, RS$ respectively proportional to $c,a,b$. This includes every possible positive scale of the core and uses no orientation assumptions. The three-region dissection alone is not ruled out here.

## A short side with an acute start

The following local argument uses the double-angle specialization of Bonfioli's run method and the descent of [BAND §1](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/BAND.md). Its purpose here is to specify precisely which endpoints suffice, including arbitrary fillings of the three regions.

Suppose a convex polygon tiled with this tile has an exterior side of length $171s$, $s\ge1$ integral, whose endpoint angles are $\alpha,\alpha+\beta$. We claim $s\ge10$. Read the side from its $\alpha$ end. Use letters
$$
 A_1=(81;\beta,\gamma),\quad B_1=(19;\alpha,\gamma),\quad C_1=(90;\alpha,\beta)
$$
and subscript 2 for reversed angles. The angle pair identifies a letter uniquely. At every straight junction the angles are either $(\alpha,\beta,\gamma)$ or $(\alpha,\alpha,\alpha,\beta)$ in some order, by irrationality of $\alpha/\pi$.

Here is the local fact in either direction of reading. An up triangle is given by $P,P+p,P+q$ with $|p|=90$ along the side and $|q|=19$ going inward at angle $\alpha$. Its slant is the edge of length 81 from $P+p$ to $P+q$. Call the start protected to depth $k$ if no edge straddles $P+q$ along either the slant or the horizontal (parallel to $p$), and if the same test applies to depth $k-1$ at the start $P+q$, provided the parallelogram down triangle and that next up triangle are supplied. Depth zero needs no test.

* A transverse $q$ lying on the exterior gives protection at all depths: no transverse endpoint permits a crossing straddle, even at a corner. An opposite edge starting with 81 or 90 along $q$ gives protection through depth eight. Every supplied prefix of $j\le8$ short edges has an opposite straddle there, since $19j$ has only one representation as a sum of the three lengths. Indeed reducing modulo nine forces exactly $j$ short edges.
* An opposite neighbor with angle $\alpha$ or $\beta$ gives protection to depth eight. The only other case to check is a facing short edge with $\alpha$ at its start. At its far end two $\gamma$ leave less than a straight sector. If the down triangle and next up triangle are supplied they consume $\alpha+\beta$ of the remaining $2\alpha+2\beta$. Thus the next neighbor starts with $\alpha$ or $\beta$, and induction applies.

**Run fact.** For $k\le9$ consecutive up cells with a protected first start to depth $k$, the final slant must have an opposite match of length 81 whenever the opposite bank begins there with a whole edge.

To verify it, let $Z_i=P+(k-i)p+iq$. A nonmatching opposite start gives a diagonal obstruction: whenever consecutive near-bank slants up to $Z_i$ are supplied, $1\le i\le k$, the opposite edge straddles $Z_i$. Indeed $81i$ for $i\le9$ is pure. A representation has $9m$ short edges and $81i=171m+81r+90t$, forcing $9\mid m+t$, impossible unless $m=t=0$.

Rule out this obstruction by induction. At $k=1$ it violates protection. At earlier junctions the prefix assertion forces an opposite match because the horizontal bank continues. This match must be the standard down triangle: the two consecutive cells use $\beta+\alpha$ at that junction, leaving $2\alpha=\gamma$, which cannot include a second $\beta$. The tops of the down triangles form a horizontal segment from $P+q$ to $Z_1$. Its endpoints have no horizontal straddle by protection and the diagonal obstruction. Its upper bank therefore consists of $k-1$ edges of length 90, since $90i$ is pure for $i\le8$. In fact $90i=171m+81r+90t$ forces $10\mid m+r$, and $10\cdot81>8\cdot90$. This upper bank exists even in the case of a parallel side of the polygon. If the raised segment were exterior, the diagonal straddler at $Z_1$ would cross the supporting line, which is impossible.

At $Z_1$ the old $\gamma$ and down cell's $\alpha$ leave $\beta$ beside the straight sector. The upper cover thus ends with $C_1$. Its maximal final run of $C_1$ is protected to its length: either the entire cover uses $C_1$, invoking the original protection, or it starts immediately after a $C_2$, leaving $\alpha+\beta$ and hence an $\alpha$ or $\beta$ neighbor. This run has length at most eight. It inherits the obstruction along the continuation of the diagonal from $Z_1$, contradicting the shorter assertion.

Suppose the side contains at most eight occurrences of $c$. A maximal $C_1$ run is protected when starting at the $\alpha$ corner, or after a letter ending with $\gamma$ or $\alpha$. The respective reasons are the exterior transverse side, a remaining $\beta$, and a remaining $\alpha+\beta$. At a protected run's last $\beta$ the next letter cannot start with $\gamma$ (only $\alpha$ remaining, so no opposite 81) or with $\beta$ (two such angles cannot meet on a straight bank). It cannot terminate at the $\alpha+\beta$ end either since the opposite $\alpha$ cannot face the slant.

There is no first $A_2$ or $B_2$. Its starting $\gamma$ cannot occur at the first corner or after another $\gamma$. After $C_1$ the preceding maximal run would be protected, as the letter before that run can end only with $\gamma$ or $\alpha$. After $C_2$ read that maximal run backwards. The $\gamma$ gives protection, and the reverse run cannot reach the first corner or meet a previous $A_1,B_1,C_1$ since these end with $\gamma$ or $\beta$. Finally the terminal letter cannot end in $\gamma$, a terminal $C_1$ run is protected, and a terminal $C_2$ run read backwards is protected by the remaining $\beta$. This proves that at least nine occurrences of $c$ are necessary.

Write side counts $r,l,t$ for $a,b,c$. Then
$$
 l=9(s-k),\qquad 9r+10t=19k,\qquad 0\le k\le s.
$$
For $k<9$, reduction modulo ten forces $r\ge k$, so $t\le k$. Thus if $s\le9$, necessarily $s=k=9$, $l=0$ and $r=t=9$. Every edge now contributes a $\beta$ endpoint. Consequently all edges point with $\beta$ last: none is available at the first corner and each internal junction can take at most one. The side starts with $C_1$ and has a first run of at most nine $C_1$ followed by $A_2$. The transverse edge is exterior, so protection holds even to depth nine. This contradicts the run fact and proves $s\ge10$.

## Application to the macro regions

Write $OS=AM=9m$, $OY=9h$, $YC=9j$. Here $m,h,j$ are initially real. The other lengths are
$$
 SB=10h,\qquad MO=10j,\qquad MC=9(h+j),\qquad YB=9(m+h).
$$
They follow by $W+J=(10/9)E$. Each region has sides that are sums of whole tile edges because it is a union of whole tiles and has strict corners. In particular $h,j$ are integers, and $m$ is integral since $m+h+j=361$.

The respective areas of $OSBY$ and $YCMO$ in tile units are
$$
 h(2m+h)/19,\qquad j(2h+j)/19,
$$
by $\sin(2\alpha)=(10/9)\sin\alpha$. Thus $h^2\equiv m^2\pmod{19}$ from the second area and $m+h+j=361$. Substitution into the first congruence gives $m\equiv h\equiv0\pmod{19}$, hence also $j\equiv0$. Put $(m,h,j)=19(x,y,z)$.

On $MC$ the upper region $YCMO$ has angles $\alpha,\alpha+\beta$ at $M,C$. On $BY$ the region $OSBY$ has the same angles at $B,Y$. Thus $y+z\ge10$, $x+y\ge10$, so $x,z\le9$. For a triangle $ORS$ of the stated shape its scale $\lambda$ satisfies $90\lambda=171x$. All sides of that triangle are integral, hence $\lambda$ is integral by primitivity. But then $10\mid x$, impossible.
