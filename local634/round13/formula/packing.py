"""Arithmetic identities in packing.md, checked against explicit small arrays."""
def G(x,k):
    return (x**k-1)//(x-1)


def J(x,k):
    return ((k-1)*x**(k+1)+x-k*x**k)//(x-1)**2


class Pack:
    def __init__(self,width,L,r,s):
        self.T=1<<width
        self.L=L
        self.M=L**r
        self.B=1<<s
        self.size=self.T*self.M
        self.U=G(self.B,self.size)
        self.words=G(self.B,self.M)*J(self.B**self.M,self.T)

    def coord(self,j,power=False):
        B,L,H=self.B,self.L,self.L**j
        return G(B,H)*(G(2*B**H,L) if power else J(B**H,L))*G(B**(H*L),self.size//(H*L))

    def ge(self,x,y):
        mask=(self.B//2)*self.U
        return ((mask+x-y)&mask)//(self.B//2)

    def query(self,j):
        return self.ge(self.words & self.coord(j,True),self.U)

    def total(self,a,j):
        B,L,H=self.B,self.L,self.L**j
        P=G(B**H,L)
        power=B**((L-1)*H)
        Z=(B-1)*power*G(B,H)*G(B**(L*H),self.size//(L*H))
        return (((a*P)&Z)//power)*P

    def result(self,a):
        return (a%(self.B-1))//self.M


def check():
    for width,L,r in [(3,4,3),(5,5,2),(7,4,2)]:
        s=18+width+L
        p=Pack(width,L,r,s)
        a=p.ge(p.coord(0),p.coord(1)) & p.query(0)
        b=p.total(a,0)
        c=p.total(b,1)
        yes=p.ge(c,4*p.U)
        masks=[p.words,a,b,c,yes]
        answer=0
        for t in range(p.T):
            total=sum((i+1)*((t>>i)&1) for i in range(L))
            answer+=int(total>=4)
            for h in range(p.M):
                i,j=h%L,(h//L)%L
                expected=[t,(i>=j)*((t>>i)&1),sum((t>>k)&1 for k in range(j,L)),
                          total,int(total>=4)]
                assert [x>>(s*(t*p.M+h)) & (p.B-1) for x in masks]==expected
        assert p.result(yes)==answer
        print("word bits, side length, dimensions, matches",width,L,r,answer)


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    check()
