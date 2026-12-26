"""Inject single +1 errors into every supported small-program witness."""
from collections import Counter
from independent import candidate,board,triples
if not __debug__: raise RuntimeError("Enable assertions")
tests=Counter()
for u,v,a,b,c,h,n,k in triples(5000):
    cap=candidate.closure(u,v,a,b,c,k)
    if cap is None: continue
    seq=candidate.moves(u,v,a,b,c,h,n,k)
    for i in range(len(cap)):
        badcap=list(cap)
        badcap[i]+=1
        try: board(a,b,c,h,n,k,seq,badcap)
        except AssertionError: tests['cap']+=1
        else: raise ValueError((a,b,c,h,n,k,seq,cap,badcap))
    for j in range(len(seq)):
        for i in range(4):
            badseq=[list(row) for row in seq]
            badseq[j][i]+=1
            try: board(a,b,c,h,n,k,badseq,cap)
            except AssertionError: tests['step']+=1
            else: raise ValueError((a,b,c,h,n,k,seq,cap,badseq))
assert tests == {"cap": 1185, "step": 1612}
print("Rejected corrupted boards", sorted(tests.items()))
