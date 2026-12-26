# SPDX-License-Identifier: Apache-2.0
"""N60 cross-check in original time coordinates on full orders."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parents[1]
graph = run_path(str(root/'n56/test.py'))['graph']
C = [1,-9,16,-8]
vectors = {'sync':[0]*9,'A':[7,-5,2,-3,9,1,-8,4,-6],'B':[-11,6,3,8,-7,-2,12,-4,5]}


def right_inverse(groups):
    mat = [[F(sum(i in g and j in g for g in groups)) for j in range(25,34)]
           + [F(i==j) for j in range(25,34)] for i in range(25,34)]
    for k,row in enumerate(mat):
        assert row[k]>0
        mat[k] = [r/row[k] for r in row]
        for i,r in enumerate(mat):
            if k!=i:
                mat[i] = [a-r[k]*b for a,b in zip(r,mat[k])]
    Q = [[sum(mat[j-25][k] for j in g) for k in range(9,18)] for g in groups]
    for i in range(9):
        for j in range(9):
            assert sum(r[j] for r,g in zip(Q,groups) if 25+i in g)==int(i==j)
    return Q


def evaluate(groups,past,cols,Q,vector):
    H = D(19)/3528
    z = D('1e-30')
    tol = D('1e-50')
    Qd = [[D(x.numerator)/x.denominator for x in row] for row in Q]
    t = [D(0)]+list(map(D,[17,32,48,56]))*6+[64+D(v)/100000 for v in vector]
    n = len(cols)-len(groups)
    first = range(34,n,4)
    for g,j in zip(groups,first):
        m = sum(t[i] for i in g)/5
        u = sum(c*t[i] for i,c in cols[j])/sum(c for i,c in cols[j])
        t.extend([u,2*u-m,3*u-2*m,None])

    def Fcol(j,x):
        return 19+H*sum(c*(x-t[i])**2 for i,c in cols[j])

    def weight(j,x):
        return D(1)/8 + (Fcol(j,x)/4096 if j>=25 else 0)

    def add(p,j):
        w = weight(j,t[j])
        assert 0<w<1 and all(t[i]<t[j] for i in past[j])
        for i,c in cols[j]:
            r = c*(t[j]-t[i])*w
            p[i]+=r
            p[j]-=r
        return w

    prefix = [D(0)]*n
    for j in range(n):
        if j<34 or (j-34)%4!=3:
            add(prefix,j)
    start = D('85.658828888435')
    a = [D(0)]*9
    for it in range(31):
        p = prefix.copy()
        for r,j in zip(Qd,first):
            t[j+3] = start+sum(x*y for x,y in zip(r,a))
            add(p,j+3)
        R = p[25:34]
        if max(map(abs,R)) < z:
            break
        assert it<30
        a = [b+v/D('0.558') for b,v in zip(a,R)]
    shift = max(abs(t[j+3]-start) for j in first)
    assert shift<D('0.05')

    def full():
        p = [D(0)]*len(t)
        mom = D(0)
        for j,x in enumerate(t):
            w = add(p,j)
            f = Fcol(j,x)
            if j>=25:
                assert abs(-f/2+2048*(w-D(1)/8))<tol
            mom+=w*(19-f)
        assert abs(sum(p))<tol
        assert abs(H*sum(x*r for x,r in zip(t,p))-mom)<tol
        return p

    q = full()
    assert max(abs(u-v) for u,v in zip(q,p))<tol
    assert max(map(abs,q[25:34]))<z
    t[37]+=D('0.01')
    bad = max(map(abs,full()[25:34]))
    assert bad>D('0.0001')
    t[37]-=D('0.01')
    for j in first:
        k = len(t)
        assert dict(cols[k])==dict(zip(range(j,j+4),C[::-1]))
        def f(x):
            return q[j]-8*(x-t[j])*weight(k,x)
        # Sign bracket for an early solution. Strict decrease up to 89
        # follows from the linear derivative of this quadratic.
        l,r = D(88),D(89)
        assert t[j+3]<l and f(l)>0>f(r)
        slope = weight(k,D(1))-weight(k,D(0))
        assert slope<0 and weight(k,r)+(r-t[j])*slope>0
        x = (l+r)/2
        for _ in range(8):
            x+=f(x)/(8*(weight(k,x)+(x-t[j])*slope))
        assert l<x<r and abs(f(x))<tol
        t.append(x)
    new = full()
    assert new[:34]==q[:34]
    assert max(abs(new[j]) for j in first)<tol
    for j,k in zip(first,range(n,len(t))):
        assert abs(sum(new[j+1:j+4])+new[k]-sum(q[j:j+4]))<tol
    assert all(abs(v)>z for v in q[34:])
    opened = [v for j,v in enumerate(new) if j>=34 and j not in first]
    assert len(opened)==4*len(groups) and all(abs(v)>z for v in opened)
    return [it,shift,max(map(abs,R)),bad,sum(q[:25]),sum(q[34:]),sum(opened),min(t[n:]),max(t[n:])]


def main():
    rows = (root/'Arme.txt').read_text().splitlines()
    print('case class steps maxShift maxR error input open4 open5 minU5 maxU5')
    for num,line in enumerate(rows,1):
        groups,past,cols = graph(line.split())
        Q = right_inverse(groups)
        for j in range(34,len(past),4):
            S = past[j+3]|{j+3}
            past.append(S)
            count = Counter(i for k in S for i in past[k])
            cols.append([(i,C[count[i]]) for i in sorted(S) if count[i]<4])
        for name,v in vectors.items():
            with localcontext() as ctx:
                ctx.prec=78
                a = evaluate(groups,past,cols,Q,v)
                ctx.prec=116
                b = evaluate(groups,past,cols,Q,v)
                assert max(abs(x-y) for x,y in zip(a,b))<D('1e-60')
                print(name,num,a[0],*(f'{x:.11e}' for x in a[1:]))
    print('PASS N60 whole orders | synchronous, A, B | four and five layers | 78 & 116 digits')


if __name__=='__main__':
    main()
