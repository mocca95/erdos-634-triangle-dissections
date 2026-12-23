# A second word invariant, with one factor per exponent parity

Take the theta conventions of [the current estimate](../current.md), with $e=f-1\ge2$, $L=b=e+f$, $a=ef$ and $c=f^2$. The integration is the same whole-bank mechanism as in [Paliy, FIBERS §2](https://github.com/DenisUkranian/erdos-634-tilings/blob/d5f1ec7bed4e368297166d347e19590dc2bb9b24/research/2026-12-13/beta2/FIBERS.md). The labels below use two factors of order $e$ and kill the $a$ edges. They are separate from the owner labels of order $L$.

Let $\Gamma=\langle p,q\mid p^e=q^e=1\rangle=C_e*C_e$, with $p$ for even exponents and $q$ for odd. On an edge of physical length $\ell$ in direction $\sigma w^j$, multiply the label on the right by
$$
 g_j^{\sigma\ell},\qquad (g_0,g_1,g_2,g_3)=(p,q,p^{-1},q^{-1}),\qquad g_{j+4}=g_j.
$$
In either hand the $a$ edge has trivial increment. The $b,c$ increments have exponents differing by two and the same direction sign. Since $b\equiv c\equiv1\bmod e$, they are mutual inverses. Thus every tile closes. Both banks of a block give the same total by length, as all increments there are in a single factor. Subdividing using the cumulative increments on the banks preserves each whole-edge increment. Integration on the disk defines consistent labels in $\Gamma$, allowing arbitrary T-junctions.

Set the label of $X$ to one. The base has length $teb$, so the label of $Y$ is also one. The vector $XO$ is $tfbz$, with $z=w^{-1}$, so $O$ has label $q^{-t}$.

## Application to the three paths

Under the conditions giving [the root paths](../terminal.md), the increments on the directed steps are

| Path | Steps | Increments in the same order |
|---|---|---|
| $X$ | $z,\ -w^2,\ 1$ | $q^{-1},\ p,\ p$ |
| $Y$ | $-1,\ z^2,\ -w$ | $p^{-1},\ p^{-1},\ q^{-1}$ |
| $O$ | $w,\ -z$ | $q,\ q$ |

Consequently each of the $X,Y$ step words must reduce to the same pure odd word $q^{N_w+N_z-t}$, where $N_w,N_z$ are the respective counts of $w,-z$ on $O$. Equivalently, on each word successively delete runs of $e$ identical letters and merge neighboring runs of the same generator. No even letter may remain after full reduction. This follows from the normal form in a free product. All letters of either generator have the same sign on a fixed path.

There is a useful stronger accounting at intermediate stages. Each occurrence of $q^{\pm1}$ on one path begins at a label in some left coset of $\langle q\rangle$. **For each such coset different from $\langle q\rangle$ itself, the number of these occurrences is a multiple of $e$.** Indeed append a pure odd return path from the terminal label to one. For each fixed coset, record the signed count of $q$ letters starting there modulo $e$. Cancellation of inverse letters and deletion of a power $q^{\pm e}$ preserve this count, as does deletion of $p^{\pm e}$. The closed word reduces to the empty word, and the appended path uses just the base coset. The same proof gives a multiple of $e$ for the number of $p$ letters in every $\langle p\rangle$ coset. In the abelian projection this implies, for every nonzero residue of the preceding number of even steps, that the total number of odd steps taken there is divisible by $e$.

## Interaction with the side width calculation

In the reflected $G$ coordinates the $Y$ step heights are $f,L/f,0$ in the order of the table. The height multiplied by $f$ is integral and its residue modulo $e$ counts the preceding even steps. The $O$ steps have heights $e,0$, so all their endpoints have residue zero. Suppose the signed number of steps parallel to $w$ on each line is divisible by $f$, as in the lifted side calculation for a short $G$ branch. At nonzero height residue all steps on that line come from a single $Y$ run, so its count is divisible by $f$. By the preceding paragraph all such runs in any one nonzero residue class have total divisible by $ef$. If the total number of $-w$ steps on $Y$ is less than $ef$, **every $-w$ step therefore lies at height residue zero**. This uses no purity or matching hypothesis on individual tiles of the side branch beyond the stated signed-line condition.

One can strengthen the last conclusion from the abelian projection to the full group. Every horizontal line of $O$ has an odd-coset label $\langle q\rangle$ on the path. On a given horizontal bank in $G$ all true endpoints share an odd coset, since the increments there are odd. Even without any information about separated components on the same line, the abelian conclusion above already forces the full label at every $Y$ odd step to be in $\langle q\rangle$. Start at one and observe that every intervening stretch of even steps between odd letters then has length divisible by $e$, including the stretch before the first odd letter.

## Optional finer factors

Alternatively form components by joining all tiles carrying $b$ or $c$ on a common block, and likewise on each whole exterior side. Such a component has one exponent parity on its $b,c$ edges. Give each component its own factor of order $e$, using the rule above in that factor. Tile closure and bank integration are unchanged. The labels of $X,Y$ agree, and the two words from $X,Y$ end in the subgroup generated by odd factors since $XO$ and the $O$ steps use only odd directions. Identifying all generators of each parity gives the two-factor statement.
