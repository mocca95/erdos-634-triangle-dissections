"""Rational bounds for nested perimeters and the three side distances."""
from fractions import Fraction as Q
from math import ceil, isqrt
from gaps import reserve

PI = Q(314159,100000)
ROOT2 = Q(141421,100000)
assert ROOT2**2 < 2


def perimeter(d):
    sine2 = 1-Q(19-d,2*d)**2
    beta_cos = Q(715,729) if d==9 else Q(1971,2000)
    chord = Q(172*d,19)*(Q(995,1000) if d==9 else Q(996,1000))
    assert chord**2 < Q(172*d,19)**2*(1+beta_cos)/2
    t = Q(3741,100) if d==9 else Q(4018,100)
    assert t*t < 45**2*sine2 < (t+Q(1,10))**2
    u = PI*t
    upper = Q(22,7)*(t+Q(1,10))
    per = 19*(19+d)
    q = Q((19+d)**2,4)-u
    p=ceil(2*chord)
    assert p==(163 if d==9 else 181)
    off_path=reserve(p)[0]
    spent=36
    levels=[]
    while spent<=6859-off_path:
        m=max(2,ceil(Q(spent,19)))
        bound=max(ceil(2*chord),1+isqrt(int(4*u*m)))
        if 4*t*m <= PI*chord**2:
            bound=max(bound,ceil(PI*chord/2+2*t*m/chord),
                      ceil(ROOT2*(chord*(PI/4+Q(1,2))+t*m/chord)))
        for k in range(1,140):
            z=Q(k,100)
            if per*z<=722 and upper*z*z<=m:
                bound=max(bound,ceil(per-(361-m)/z-q*z))
        spent+=bound
        levels.append(spent)
    print('D, cumulative charges from deepest:',d,levels)
    assert len(levels)==(21 if d==9 else 19)


def spans(D):
    L=19-D
    d={-1:(-Q(L,D),1),0:(1,0),1:(0,-1)}
    for sign in [1,-1]:
        for j in range(2,21):
            d[sign*j]=tuple(-Q(L,D)*a-b for a,b in zip(d[sign*(j-1)],d[sign*(j-2)]))
    def det(a,b):
        return a[0]*b[1]-a[1]*b[0]
    def normal(j):
        return [det(d[i],d[j])*(D if i!=0 else L) for i in [-1,0,1]]
    def cost(axes):
        rates=[]
        # Direction chosen to decrease inward distance. Reversing all
        # three normals just interchanges phases r and 19-r.
        for i in range(3):
            values=[(-1 if j%2 else 1)*normal(j)[i] for j in axes]
            plus=min(abs(x)*(10 if x>0 else 9) for x in values)
            minus=min(abs(x)*(10 if x<0 else 9) for x in values)
            rates.append((plus,minus))
        return Q(1,361*L*9)*min(sum(min(r*m,(19-r)*p) for p,m in rates)
                                 for r in (9,10))
    def length(j):
        a,b=normal(j),normal(j+3)
        vals=[Q(0),Q(1)]+[Q(x,x-y) for x,y in zip(a,b) if x*y<0]
        return min(sum(max(x*t+y*(1-t),0) for x,y in zip(a,b)) for t in vals)*Q(172,361*L)
    caps=[]
    for width in range(7,17):
        bounds=[]
        for s in range(2-width,0): # s <= -1 and s+width-1 >=1
            c=min(cost(range(i,s+width,3)) for i in range(s,s+3))
            l=min(length(j) for j in range(s,s+width-3))
            bounds.append(int((1-l)//c))
        caps.append(max(bounds))
    print('D, weighted bounds at exponent spans 7..16:',D,caps)
    return caps


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    for D in (9,10):
        perimeter(D)
        caps = spans(D)
        assert caps == ([14,14,14,16,17,17,18,20,20,23] if D==9 else
                        [11,11,11,13,13,13,14,14,15,17])
