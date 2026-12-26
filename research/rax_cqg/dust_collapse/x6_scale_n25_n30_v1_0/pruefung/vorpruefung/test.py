from fractions import Fraction as Q
from itertools import permutations
def mul(A,B):
    assert len(A[0])==len(B)
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def plus(A,B):
    return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
h=Q(1,2)
K=[[h,h,0],[0,1,0],[0,h,h]]
I=[[1,0,0],[0,1,0],[0,0,1]]
assert mul([[0,0,1],[0,1,0],[1,0,0]],K)==mul(K,[[0,0,1],[0,1,0],[1,0,0]])
assert mul(K,I)==mul(I,K)==K
assert mul(mul(K,K),K)==mul(K,mul(K,K))
for p in permutations(range(3)):
    B=[[I[i][j] for j in p] for i in range(3)]
    V=[[K[i][j] for j in p] for i in p]
    assert mul(B,V)==mul(K,B)
    if p[0]!=0: assert mul([[1,0,0]],B)!=[[1,0,0]]
P=[[1,0],[0,1],[1,0]]
assert mul(K,P)==mul(P,[[h,h],[0,1]])
D=[K[0],K[1],[0,0,1]]
assert mul(D,P)[0]!=mul(D,P)[2]
q=[[1,0,0]]
s=[[0,0,Q(1,7)]]
r=mul(plus(mul(q,K),s),K)
assert r==plus(mul(q,mul(K,K)),mul(s,K)) and sum(r[0])==Q(8,7)
assert sum(mul(q,mul(K,K))[0])!=sum(r[0])
# joint probability of intermediate state and end, marginalise
J=[[K[0][j]*K[j][k] for k in range(3)] for j in range(3)]
assert [sum(c) for c in zip(*J)]==mul(K,K)[0]
assert J[0][0]!=sum(J[0])*sum(row[0] for row in J)
print('PASS | identity, composition, 6 relabellings, joint law, projection, source 1/7, negative controls')
