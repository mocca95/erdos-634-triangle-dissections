# A straddled 90 at the right end of the last row

Use the long-bottom configuration, with $h=17.1$ and $d\in\{3.61,22.61,93.61,112.61\}$. We show that all four translations are impossible. We use $x+zy$ coordinates, $w=1/z$ and the ordinary filling of the collar, with lower corners $L=(d,h)$, $B=(d+1501,h)$.

## The two horizontal banks

Let $PE$ be the maximal horizontal interval of tile edges containing $LB$, with $P$ at its left end. Write $A=|PL|$ and $R=|BE|$. The [bank calculation](bank.md) gives $|PE|=100m$, $m\ge17$. Its lower bank consists entirely of 100s with $\beta$ at the left and $\alpha$ at the right, and all internal junctions are ordinarily matched. In particular if
$$
 F=P-90w^3,\qquad Q=E+19w^2,
$$
the exterior base interval $FQ$ consists of $m-1$ whole edges of length 100. Here $F=(d-A+96.39,0)$ and $Q=F+100(m-1)$.

Both $A,R$ belong to $S=\langle19,90,100\rangle$ by the whole upper bank. On the whole exterior base there can be at most 26 edges of length 100. Indeed if
$$
 90u+19v+100r=3249
$$
then $v=1+10j$ and $9u+19j+10r=323$. Reduction modulo nine gives $j+r\equiv8\pmod 9$, and $10(j+r)\le323$. Thus $r\le26$. When $r=26$, $j$ is divisible by nine and $j\le6$, hence $v=1$.

We record a consequence if $r=26$ and $XF$ contains no 100s. In that case necessarily $A=100$. Indeed
$$
 A+|XF|\in\{100,119,190,209\},
 \qquad |XF|=90a+19b,\quad b\le1,
$$
and $0\le A\le112.61$ gives
$A\in\{0,19,38,57,76,90,95,100,109\}$.
Trying $a=0,1,2$ leaves only the stated value.

Hence there are at most nine 100s on $QY$. For $m\ge18$ this follows from $m-1$ on $FQ$. For $m=17$, ten more on $QY$ would give $r=26$ with none in $XF$. Then $A=100$, so $R=1700-1501-100=99$, impossible since $99\notin S$.

We use the [depth-nine word argument](../round4/terminal.md), with
$$
 A_1=(90;\beta,\gamma),\quad B_1=(19;\alpha,\gamma),\quad C_1=(100;\alpha,\beta)
$$
and subscript 2 for the reversals. In particular a bank starting at an available angle $\delta=\alpha+\beta$, with at most nine 100s, has no first $A_2$ or $B_2$. For the banks below, a slant pointing strictly inside the initial angle meets a whole opposite start there, and every raised interval in the proof is parallel to $XY$ strictly above it. At internal bank junctions the straight bank prevents a slant straddle. These give exactly the starting and covering hypotheses of that argument.

Read the exterior bank from $Y$ back to $Q$. Its length exceeds 100 since $m-1\le26$ and $|XF|\le209$. It starts at the angle $\delta$. At $Q$ the angle from $1$ to the known ray $-w^2$ toward $E$ is $\alpha$. Thus the last letter must be $C_2$. In particular $m\le26$, and this last triangle has vertices $Q,N=Q+100,E$ with respective angles $\alpha,\beta,\gamma$. The side from $E$ to $N$ is $-90w^3$.

Since $R=100m-1501-A>0$, there is an upper bank on $BE$. It has at most eight 100s. For $m\le25$, nine 100s would imply $99=(R-900)+A+100(25-m)\in S$. For $m=26$, there are 25 on $FQ$ and one on $QY$, so $r=26$ and none occur in $XF$. Hence $A=100$, giving $R=999$ and again ruling out nine 100s. This bank starts at an available $\delta$ at $B$, between the positive horizontal and the collar ray $z$.

## The remaining angle at E

From the ray $EN$ to the ray $EB$ counterclockwise the angle is $\pi+\beta$. Examine its first sector.

* A true $\beta$ supplies the ray $1$, contrary to maximality of $PE$.
* Any true sector must match the 90 along $EN$, because its other endpoint $N$ is on the exterior and 90 has no nontrivial partition. This rules out $\alpha$.
* A true $\gamma$ puts a second $\beta$ at $N$, leaving $\pi-2\beta=3\alpha$ available toward $Y$. The bank from $Y$ to $N$ has at most eight 100s. The available sector $3\alpha$ consists of three true $\alpha$ corners. Consequently the bank again ends in $C_2$, but this time its transverse 19 at $N$ has an adjacent true $\alpha$. Its reversed terminal run is therefore protected through depth eight. By the same word argument this is impossible. Explicitly, this reversed run cannot reach $Y$ since its final $\beta$ would leave only $\alpha$ for the matching 90. At an internal end it meets an earlier letter ending in $\beta$ or $\gamma$, leaving $3\alpha$ or $\alpha$, again incompatible with a 90.

There remains a flat sector. Its edge straddles $E$ along $NE$, so the opposite bank along this slant from $N$ starts with a length different from 90. The remaining angle at $E$ is $\beta$ on the upper bank of $BE$.

## The obstruction along the extended slant

Read the upper bank of $BE$ from $B$ to $E$. It has no first $A_2$ or $B_2$, so it ends with a $C_1$ run of length $k$, $1\le k\le8$. This run is protected. If it starts at $B$, its first transverse 19 faces a true $\beta$. After a preceding letter ending in $\alpha$ or $\gamma$ the available gap is $\alpha+2\beta$ or $\beta$, giving the same protection by an $\alpha$ or $\beta$ neighbor.

Use the obstruction formulation of the [short-run proof](../round3/topword.md). Here the row direction is $p=100$ and its transverse direction is $q=-19w^2$, so the last diagonal points along $q-p=90w^3$ from $E$. The two supplied sides $NE$ and the first slant starting at $E$ lie on this same line. Their triangles are on the same side of it, since $NQ$ and the bank from $E$ towards $B$ both point horizontally left, counterclockwise from $w^3$. Whenever $j$ consecutive slants along this diagonal are supplied on the run side, $1\le j\le k$, the opposite side must straddle their last endpoint. Indeed a common endpoint there would give a partition from $N$ of length $90(j+1)$ starting with a length different from 90, impossible by purity of $90t$ through $t=9$. This is precisely the diagonal obstruction excluded for a protected run. The proof of that exclusion uses the straddle at each supplied endpoint and never requires a whole opposite start at $E$ once these straddles are known. This last contradiction proves the claim.
