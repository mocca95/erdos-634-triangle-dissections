"""Exact overlaps at the second horizontal step. Coordinates relative to U."""
from ha import triangle, ALPHA, BETA, F, overlap
W = F(38),F(0)
M = F(19),F(-90)
A2 = triangle(W,-1,4,BETA,1)
assert A2[1:] == ((F('115.39'), F('-107.1')), (119,-90))
for hand in (0,1):
    alpha = triangle(M,-1,3,ALPHA,hand)
    assert overlap(A2, alpha)
print('Reflected match: both alpha orientations overlap the terminal A2.')
