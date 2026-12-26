"""Reconstruct the F1 and reversed F4 seeds in exact oblique coordinates."""
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from f1_theorem import (add, mul, sub, norm, area, point, expand, edges, partition, require)


def data(u, v):
    g = gcd(u-v, 3)
    a, b, c = v*(2*u+v)//g, (u*u-v*v)//g, (u*u+u*v+v*v)//g
    require(0 < a < b and a*a+a*b+b*b == c*c and gcd(a, b) == 1)
    return a, b, c, g


def bound(v, g, depth):
    limit = 2*depth*v-1
    return v*(3+limit-(limit-1) % g)


def profile(u, v, h, extra=False):
    a, b, c, g = data(u, v)
    if h == 3:
        require(b > 4*a and not extra)
        terms = [(4, 1)]*(2*v)+[(1, 1)]*(u-6*v)
    else:
        require(h == 2 and b > 2*a and u <= bound(v, g, 1+2*extra))
        q, w = divmod((u-4*v)//g, v)
        terms = [(1, 1+g*(q+(i<w))) for i in range(v)]
    values = []
    for n, j in terms:
        R, s, t = [(v*n+(u+v)*j)//g, (u*n-v*j)//g, (u*j-v*n)//g]
        D = (R+a-1)//a
        require(1 <= D <= 1+2*extra and 0 < s <= b and t > 0 and b*R-a*s == c*t)
        values.append((D, R, s, t))
    require(tuple(map(sum, zip(*(p[1:] for p in values)))) ==
            (b-a, h*c-2*b-a, c-h*a))
    x, y = a*(h*b-values[0][0]*c), 0
    I, J = values[0][0]*a, 0
    moves = []
    for i, (D, R, s, t) in enumerate(values):
        E = values[i+1][0] if i+1 < len(values) else 1
        r = R+(E-D)*a
        require(1 <= r <= E*a and E <= D)
        X, Y = x-r*c+t*b, y+s*c+t*a
        require(X % a == Y % b == 0 and Y > y)
        require(x >= (a*(Y//b-h*(a+b)) if extra else 0), 'width', u, v, h, i, x, Y)
        I, J = I+r, J+s
        moves.append((D, r, s, t))
        x, y = X, Y
    require((x, y, I, J) == (0, b*(h*(a+b)-2*c), b, h*c-2*b-a))
    return (a, b, c), moves


def geometry(u, v, h, extra=False, full=False):
    (a,b,c), moves = profile(u, v, h, extra)
    X,Y = (c,0),(0,c)
    V = sub(X,Y)
    L,F,G = (a,-a-b),(b,a),(a+b,-b)
    Z,H,U = mul(-h*a*(a+b)*extra,X),mul(h*a*b,X),mul(h*b*(a+b),Y)
    board = [Z,H,U]
    N = h*h*(a+b)*(b+extra*(a+b))
    require([norm(sub(q,p)) for p,q in edges(board[1:]+board[:1])] ==
            [(h*a*(b+extra*(a+b))*c)**2,(h*b*c*c)**2,
             (h*(a+b)*c*(c if extra else b))**2])
    expected = sorted((i*c)**2 for i in (a,b,c))
    pieces, tiles = [], []

    def grid(O, A, B, coords, diag=1):
        require(sorted((norm(A),norm(B),norm(add(A,mul(diag,B))))) == expected)
        for p,q in edges(coords):
            i,j = sub(p,q)
            require(i == 0 or j == 0 or i == diag*j)
        poly = [point(O,A,B,p) for p in coords]
        require(area(poly) != 0 and area(poly) % (a*b*c*c) == 0)
        if area(poly) < 0:
            poly = [poly[0]] + poly[:0:-1]
        pieces.append(poly)
        if full:
            local = list(expand(poly,A,B,coords,diag))
            require(sum(map(area,local)) == area(poly))
            tiles.extend(local)

    def rect(O, A, B, m, n):
        require(m >= 0 and n > 0)
        if m:
            grid(O, A, B, [(0,0),(m,0),(m,n),(0,n)])

    def band(O, A, B, n, k):
        require(0 < k <= n)
        grid(O,A,B,[(0,0),(k,0)]+([(k,n-k)] if k<n else [])+[(0,n)],-1)

    I,J = moves[0][0]*a,0
    prev = I
    P = sub(H,mul(c*I,X))
    for D,r,s,t in moves+[(1,0,b,0)]:
        T = add(P,mul(D*a*b,F))
        require(T == sub(sub(H,mul(I*a,G)),mul(J*b,L)))
        band(P,mul(c,X),mul(b,F),D*a,prev)
        band(P,mul(c,Y),mul(a,F),D*b,s)
        if t:
            band(add(P,mul(s*c,Y)),mul(a,Y),mul(c,F),t,t)
            rect(sub(T,mul(s*b,L)),mul(a,G),mul(b,L),I,s)
        nxt = add(P,((t*b-r*c)*c,(s*c+t*a)*c))
        height, rem = divmod(nxt[1]-P[1],b*c)
        require(not rem and not P[1] % (b*c))
        ex,ey = mul(a,X),mul(b,Y)
        base = (0,P[1])
        if extra:
            base = add(Z,mul(P[1]//(b*c),add(ex,ey)))
            band(base,ex,add(ex,ey),height,height)
            base = add(base,mul(height,ex))
        width, rem = divmod(P[0]-base[0],a*c)
        require(not rem)
        rect(base,ex,ey,width,height)
        P,I,J,prev = nxt,I+r,J+s,r
    Q = P
    require(Q == sub(U,mul(b*c,Y)))
    d,r = a+b-c,c-b
    K = add(Q,mul(d*b,V))
    M = add(K,mul(a*a,V))
    W = add(Q,mul(a*r,L))
    W1 = add(W,mul(a*(2*b-c),L))
    grid(Q,mul(a,L),mul(b,G),[(0,0),(r,0),(r,r)])
    grid(M,mul(a,L),mul(b,G),[(0,0),(0,d),(d-c,d),(-c,0)])
    rect(K,mul(-b,V),mul(a,Y),d,b)
    band(K,mul(a,V),mul(b,Y),a,a)
    band(add(Q,mul(a*b,Y)),mul(a,V),mul(b,Y),c-a,c-a)
    rect(W,mul(a,L),mul(b,G),2*b-c,a)
    rect(W1,mul(b,L),mul(a,G),b-a,b)
    if extra:
        band(add(Z,mul(h*(a+b)-c,add(mul(a,X),mul(b,Y)))),
             mul(a,X),mul(c,(a,b)),c,c)
    partition(board,pieces)
    require(area(board) == N*a*b*c*c)
    if full:
        require(len(tiles) == N)
        for poly in tiles:
            require(sorted(norm(sub(p,q)) for p,q in edges(poly)) == expected)
    print('F4' if extra else 'F1', (u,v,h), (a,b,c), 'N', N,
          'pieces',len(pieces),'expanded',len(tiles))


if __name__ == '__main__':
    for u,v,h in [(10,1,3),(13,1,3),(16,3,2),(17,3,2),(25,4,2)]:
        geometry(u,v,h,False,u in (10,))
    for u,v in [(5,1),(7,1),(17,2),(31,3),(37,4),(43,4),(25,2),(55,3)]:
        geometry(u,v,2,True,v==1)
    counts = [0]*5
    for v in range(1,32):
        for u in range(4*v+1, max(300,6*v*v+2*v)+1):
            if gcd(u, v) != 1:
                continue
            a,b,c,g = data(u,v)
            if b <= 2*a:
                continue
            if u <= bound(v, g, 1):
                profile(u,v,2)
                counts[0] += 1
            if u <= bound(v, g, 3):
                _, steps = profile(u,v,2,True)
                counts[steps[0][0]] += 1
            if b > 4*a and u <= 300:
                profile(u,v,3)
                counts[4] += 1
    print('F1 at 2, F4 at 2 by first depth 1-3, F1 at 3', counts)
