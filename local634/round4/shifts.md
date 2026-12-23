# A compulsory parallel shift

Take $d=38$, $h=19k$, $1\le k\le8$ in [the first eight rows](rows.md). By [the right cut](drop.md), $A=38$. Hence the bottom horizontal segment reaches $(0,h)$, the right side is at $x=1539$, and the right corners are
$$
 B=(1539,h),\qquad U=(1539,h+1710).
$$
Every whole-edge descent from $U$ to $YO$ uses $10-k$ strict drops of size $17.1$, with vectors $J=19z$ or $R=-90z^2$. No such descent is strictly decreasing throughout. Moreover, there must be a maximal wall parallel to $YO$ at positive gap, with at least nine length-100 edges on its bank facing $YO$.

## Area and parity

For each parallel step write its displacement as $s_iw$ with $w=1/z$ and $s_i$ an integer of either sign. Let $r_i$ count the strict drops still to come at that step. We claim
$$
 \sum_i r_i s_i\equiv10k\pmod {100}.
$$

Use the chain from $X$ to $Y$, along $YO$ to the end of the walk, backwards along the walk to $U$, down to $B$, left to $(0,h)$ and down to $X$. By [the winding and weight argument](cuts.md) its signed area in tile units must agree modulo two with its weight divided by 29.

For comparison only, take all strict vectors equal to $J$ and no parallel steps. This reaches $(1539,1900)$ on $YO$. Its signed area in tile units is
$$
 \frac2{1710}\left(3249h+1710(1900-h)-0.45\cdot1900^2\right)
 =1900+\frac{171k}{5},
$$
and its weight is $3249+1900+19(10-k)+1710-1539+19k=5510=190\cdot29$.

Still omitting parallel steps, exchanging two neighboring unlike strict vectors changes the area by $\pm2$ tile units, since $|\det(J,R)|=1710$ in $(x,y)$ coordinates. It does not change the weight. Replacing the last $J$ by $R$ when that $J$ is the final step changes the area by one tile up to sign, since $J-R=-100w$ and the two possible endpoints are on $YO$. The weight changes by $90-19-100=-29$. These operations generate every strict sequence of the same length and preserve the difference between signed tile area and weight divided by 29 modulo two.

Now insert the parallel steps. Use $-\int y\,d(x+0.9y)$ for coordinate area. Each step $s_iw$ shifts the remaining part of the outward walk down by $s_i$ in $y$. Parallel segments and the exterior adjustment contribute zero to this integral. In chain order each affected strict segment decreases $x+0.9y$ by $17.1$. Thus the signed area change in tile units is
$$
 -\frac{2\cdot17.1}{1710}\sum_i r_i s_i=-\frac1{50}\sum_i r_i s_i.
$$
The reversed step has weight $s_i$, canceled by the adjustment $-s_i$ on $YO$. Hence $(171k/5)-(\sum_i r_i s_i)/50$ is an even integer, proving the congruence. Its right side is nonzero modulo 100.

## The obstructing wall

Starting at $U$, choose strictly decreasing whole edges for as long as possible. By the congruence this must stop at positive gap. There a parallel outward edge straddles the vertex by [the half-plane argument](projection.md). On its maximal straight wall all breakpoints of both banks can be reached by parallel whole moves, first following the bank having the stopped vertex as a breakpoint to a common end. From every such breakpoint a strict whole edge can be used if present, with the walk then completed to $YO$. Both nonparallel edges of every tile facing the target side on the outward bank strictly decrease the gap. Since $J,R$ are the only strict possibilities, each outward bank edge must be a $c=100$.

If there were at most eight such edges, the [purity calculation](strict.md) would force both banks to agree, contradicting the straddle. Thus the wall has length at least 900. This argument imposes necessary conditions only.

## A limitation of the congruence

For $k=2$, take a formal displacement $190w$ from $U$, followed by eight $J$ steps. The endpoint is $(1710,1710)$. The moment is $8\cdot190=1520\equiv20\pmod {100}$. A length-1000 wall can have ten 100s on one bank and ten 19s followed by nine 90s on the other, reading from the lower endpoint. This puts a breakpoint 190 from that endpoint inside a 100 of the first bank. These lengths and the moment are therefore arithmetically compatible. No compatibility of the incident tile angles or subsequent rows has been established. In particular this is not a construction of the proposed wall.

[shifts.py](shifts.py) computes the oriented area by exact determinants, checks the formula on all 1020 strict sequences for the eight values of $k$ and repeats the check with sample signed shifts. For the formal example the area is 1938 tile units and the weight 5510. The comparison proof above handles arbitrary shifts.
