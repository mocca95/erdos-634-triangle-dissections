from general import *
def sweep(u,v,g,split,forced=(),trap=False):
    prof=(1,1,-1,-1) if trap else (1,1,-2)
    N=0;C=0
    for i,pat in enumerate(generate(u,v,split,prof,False,forced)):
        if trap:pat=pat+(True,)
        C+=1
        x=next(solve(u,v,g,pat),None)
        if x:
            if N<2:print(u,v,g,split,i,x,pat)
            N+=1
    print("done",u,v,g,split,forced,trap,C,N)
if __name__=="__main__":
    for q in wedgeq(9,10):sweep(9,10,19,5,q)
    for u,v,g in [(2,3,7),(9,10,19),(17,21,19)]:
        for split in (0,2,3):sweep(u,v,g,split)
