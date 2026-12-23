"""Finite arithmetic checks for the large-prime criterion. No packages needed."""

from math import gcd, isqrt


def require(ok, message):
    if not ok:
        raise ValueError(message)


def factors(n):
    d = 2
    while d * d <= n:
        if n % d == 0:
            j = 0
            while n % d == 0:
                n //= d
                j += 1
            yield d, j
        d += 1 if d == 2 else 2
    if n > 1:
        yield n, 1


def data(n):
    C = 1
    ps = []
    seven = False
    for p, j in factors(n):
        if p % 8 in (3, 5):
            C *= p**j
        if j % 2:
            seven |= (p % 8 == 7)
            if p % 24 == 19:
                ps.append(p)
    return C * (5*C % 8), seven, ps


def hpoly(p, v):
    n3 = p * (p+2*v) * (p*p + 4*p*v + v*v)
    require(n3 % 3 == 0, 'not an integer')
    return n3 // 3


def alpha_possible(n, D, seven, p):
    return seven and 4*n >= D*(p*p + 42*p + 49)


def arithmetic_test(n, p):
    """Equation (3), applicable only under its stated hypotheses."""
    if n % (3*p*p):
        return False
    n //= 3*p*p
    for k in range(1, isqrt(n)+1):
        if n % (k*k):
            continue
        product = n // (k*k)
        for B in range(1, isqrt(product)+1):
            A, rem = divmod(product, B)
            if rem or not B < A < 2*B or gcd(A, B) > 1:
                continue
            square = A*A - 3*A*B + 3*B*B
            if isqrt(square)**2 == square:
                return True
    return False


def rows():
    alpha = f3 = exact = 0
    for f in range(2, 251):
        for e in range(1, f):
            if gcd(e, f) != 1:
                continue
            B, Q = f*f - e*e, 2*f*f - e*e
            if B*Q % 8 == 6:
                for h in (1, 3, 5):
                    n = B*Q*h*h
                    D, seven, ps = data(n)
                    for p in ps:
                        require(alpha_possible(n, D, seven, p), (e, f, h, p))
                        alpha += 1
            u, v = f, e
            g = gcd(3, u-v)
            a = (u*u-v*v)//g
            b = v*(2*u+v)//g
            c = (u*u+u*v+v*v)//g
            require(c*c == a*a+a*b+b*b and gcd(a, b) == 1, (a, b, c))
            D0 = 3*(a+b)*(a+2*b)
            if D0 % 8 == 6:
                for h in (1, 3, 5):
                    n = D0*h*h
                    for p in data(n)[2]:
                        require(n >= hpoly(p, 1), (a, b, p))
                        if 3*n < 2*p**4:
                            require((u, g, h, v % 6) == (p, 3, 1, 1), (u, v, p))
                            require(n == hpoly(p, v), (n, p, v))
                            exact += 1
                        f3 += 1
    print('Incidences at f,u <= 250 and scales 1,3,5', alpha, 'alpha,',
          f3, 'F3,', exact, 'F3 below the upper cutoff')


def staircase(p, v):
    """Paliy's balanced unit loads. Check the original geometric hypotheses."""
    require(p > 6*v and 4*v*v >= p and v % 6 == 1, (p, v))
    a, b, c = (p*p-v*v)//3, v*(2*p+v)//3, (p*p+p*v+v*v)//3
    require(c*c == a*a+a*b+b*b and a > b, (a, b, c))
    q, rem = divmod((p-4*v)//3, 2*v)
    R = S = T = 0
    for i in range(2*v):
        j = 1 + 3*(q + (i < rem))
        r, s, t = (v + (p+v)*j)//3, (p - v*j)//3, (p*j - v)//3
        require(0 < r <= b and 0 < s <= a and t >= 0, (r, s, t))
        require(a*r-b*s == c*t, 'load')
        R, S, T = R+r, S+s, T+t
    require((R, S, T) == (c-b, c-a, a-b), 'load sum')
    return (a+2*b)*(2*a+b) + (a+2*b)**2


def examples():
    for q in (7, 31):
        require(pow(6, (q-1)//2, q) == q-1, q)
    require(not any((2*x*x-2*y**4+1) % 5 == 0 for x in range(5) for y in range(5)), 19)
    p, v, m = 132331, 1915, 20505699
    n = hpoly(p, v)
    require(list(factors(p)) == [(p, 1)] and p % 24 == 19, p)
    require(3*n < 2*p**4 and n == 2*p*m*m == staircase(p, v) == 111286054754109497862, n)
    print('Odd multiplier example', p, v, m, n)
    n = hpoly(19, 1)
    D, seven, ps = data(n)
    require(n == 58254 and ps == [19] and not alpha_possible(n, D, seven, 19), n)
    for m, want in ((n, True), (n-24*19, False), (n+24*19, False)):
        N = m*19**2
        D, seven, ps = data(N)
        require(19 in ps and N % 8 == 6 and N % (19**4), N)
        require(3*N < 19**12 and not alpha_possible(N, D, seven, 19), N)
        require(arithmetic_test(N, 19) == want, N)
        print('Higher power criterion', N, want)
    for p, W in ((67, 81), (691, 729), (1867, 2025), (6451, 6561), (58771, 59049)):
        v = (W-p)//2
        n = staircase(p, v)
        D, seven, ps = data(n)
        require(n == hpoly(p, v) and n % 8 == 6 and p in ps, (p, W))
        require(D >= 7*p*W and 3*n < 2*p**4 and 4*n < D*(p*p+42*p+49), n)
        require(not alpha_possible(n, D, seven, p), n)
        print('Staircase and attachment', p, W, v, n)


if __name__ == '__main__':
    rows()
    examples()
