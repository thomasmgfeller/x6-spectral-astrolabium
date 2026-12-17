# SPDX-License-Identifier: Apache-2.0
"""Gezielter Grenzversuch mit zwei zulässigen, unterschiedlich präparierten Geschichten."""
from inverse import *
def make(n):
    q=Model(n)
    k=D(105)
    for i in range(6):
        x,p=q.solve([k,4],cal=True)
        T=q.deriv(x,p,2048,True)[1]
        k-=(x[n+9]-x[n+8])/(T[q.idx.index(n+9)][0]-T[q.idx.index(n+8)][0])
    assert abs(x[n+9]-x[n+8])<D('1e-50')
    G=q.deriv(x,p,2048)[0]
    M=q.deriv(q.solve(p,2042,x)[0],p,2042)[0]
    rows=[[a-b for a,b in zip(M[i],G[i])] for i in (0,1,3)]+[G[1]]
    tangent=[D(1)]+[a[0] for a in solve([r[1:] for r in rows],[[-r[0]] for r in rows])]
    states=[]
    for sign in [-1,1]:
        par=[(a+sign*D('0.000008')*b).quantize(D('1e-50')) for a,b in zip(p,tangent)]
        X=[q.solve(par,w,x)[0] for w in (2048,2042,2054,2051)]
        P=[controls(z)for z in X]
        f=[v-u for l in P[1:3] for v,u in zip(l,P[0])]
        states.append((par,X,P,f))
    return k,tangent,states
if __name__=='__main__':
 for n in (25,26):
    k,tangent,states=make(n)
    print(n,float(k),list(map(float,tangent)))
    for par,X,P,f in states:
        print('D',list(map(float,[z[n+9]-z[n+8] for z in X])),'Pmax',float(norm(sum(P,[]))))
    for ind in (2,3):
        a,b=[s[ind] for s in states]
        if ind==2:a,b=sum(a[1:3],[]),sum(b[1:3],[])
        print('difference',float(norm([i-j for i,j in zip(a,b)])),'rounds',[(t,[round(i,t)for i in a]==[round(i,t)for i in b])for t in [13,16,17,18,19,20]])
