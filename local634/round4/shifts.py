"""Cross-check the signed area and weight identities in shifts.md."""
from fractions import Fraction as F
from itertools import product


def check(k,word,shifts):
    h=19*k
    x,y=1539,1710+h
    cut=[(x,y)]
    weight=3249+1710-1539+h
    moment=0
    assert len(shifts)==len(word)==10-k
    for i,(letter,s) in enumerate(zip(word,shifts)):
        moment+=(len(word)-i)*s
        x,y=x+F(9,10)*s,y-s
        cut.append((x,y))
        if letter=='J':
            y+=19
            weight+=19
        else:
            assert letter=='R'
            x+=90
            y-=81
            weight+=90
        weight+=s
        cut.append((x,y))
    assert 10*x+9*y==32490
    weight+=y
    poly=[(0,0),(3249,0),*reversed(cut),(1539,h),(0,h)]
    area=F(sum(p*r-q*t for (p,q),(t,r) in zip(poly,poly[1:]+poly[:1])),1710)
    assert weight%29==0
    assert (area-weight//29-F(171*k,5)+F(moment,50))%2==0
    return area,weight,moment


if __name__=='__main__':
    count=0
    for k in range(1,9):
        for word in product('JR',repeat=10-k):
            a,w,m=check(k,word,[0]*len(word))
            assert (a-w//29)%2
            check(k,word,[(-1)**i*(19,90,100)[i%3] for i in range(len(word))])
            count+=1
    print('strict sequences, each also checked with signed shifts',count)
    area,weight,moment=check(2,'J'*8,[190]+[0]*7)
    assert (area-weight//29)%2==0 and moment%100==20
    assert 10*100==10*19+9*90 and 190%100
    print('formal example, area weight moment',area,weight,moment)
