# SPDX-License-Identifier: Apache-2.0
"""X6 N101-103. Two N68 arms, exact static and initial-value variations."""
from fractions import Fraction as F

C = (1, -9, 16, -8)
H = (F(7308), F(-9767, 2), F(3315, 2), F(-760), F(332))


def fields(n):
    # Last four vertices of each arm are fixed in the static experiment.
    names = ['L0','L1','L2','L3','F']
    times = [F(-5,4), F(0), F(1), F(2), F(3)]
    parent = [None,0,1,2,3]
    for arm in 'AB':
        for i in range(1,n+5):
            names.append(arm+str(i))
            parent.append(4 if i == 1 else len(times)-1)
            times.append(F(3+i))
    free = [4]+[names.index(a+str(i)) for a in 'AB' for i in range(1,n+1)]
    size = len(times)
    Hfull = [[F(0)]*size for _ in times]
    grad = [F(0)]*size
    dU = []
    for j in range(4,size):
        U = F(137,2)
        g = {j:F(0)}
        edges = []
        i = j
        for c in C:
            i = parent[i]
            d = times[j]-times[i]
            g[i] = -c*d
            g[j] += c*d
            U += c*d*d
            edges.append((i,c))
        assert U == (33 if j == 4 else F(99,2))
        dU.append(g)
        for i,c in edges:
            Hfull[i][j] -= U*c
            Hfull[j][i] -= U*c
            Hfull[i][i] += U*c
            Hfull[j][j] += U*c
        for i,s in g.items():
            grad[i] += U*s
            for k,t in g.items():
                Hfull[i][k] += 2*s*t
    assert sum(grad) == 0 and all(grad[i] == 0 for i in free)
    assert all(sum(row)==0 for row in Hfull)
    assert Hfull[4][4]==14630
    for i in free[1:]:
        for j in range(4,size):
            gap = abs(times[i]-times[j])
            same = j==4 or names[j][0]==names[i][0]
            assert Hfull[i][j]==(H[int(gap)] if same and gap<=4 else 0)
    return names, free, Hfull, dU


def static(free, matrix, source):
    a = [[matrix[i][j] for j in free]+[F(i==source)] for i in free]
    m = len(a)
    for i in range(m):
        assert a[i][i] != 0
        for j in range(i+1,m):
            if a[j][i]:
                r = a[j][i]/a[i][i]
                for k in range(i,m+1):
                    a[j][k] -= r*a[i][k]
    n = (m-1)//2
    assert sum(a[i][i]<0 for i in range(m)) == int(n>=22)+int(n>=23)
    x = [F(0)]*len(matrix)
    for i in reversed(range(m)):
        x[free[i]] = (a[i][-1]-sum(a[i][j]*x[free[j]] for j in range(i+1,m)))/a[i][i]
    return x


def reactions(free, matrix, source, x):
    load = [sum(t*u for t,u in zip(row,x)) for row in matrix]
    assert sum(load)==0
    assert all(load[i]==int(i==source) for i in free)
    assert sum(load[i] for i in range(len(load)) if i not in free)==-1
    return load


def initial(names, n):
    x = [F(0)]*len(names)
    for i in range(1,n+1):
        # Indices 1..4 on A start unperturbed, as do F and L.
        j = names.index('A'+str(i))
        x[j+4] = (int(i==1)-sum(H[abs(k)]*x[j+k] for k in range(-4,4)))/H[4]
    return x


def run(n):
    names, free, matrix, dU = fields(n)
    src = names.index('A'+str(n))
    end = names.index('B'+str(n))
    stat = static(free,matrix,src)
    loads = reactions(free,matrix,src,stat)
    held = [sum(loads[i] for i,name in enumerate(names)
                if name.startswith(a) and i not in free) for a in 'LAB']
    if n == 1:
        assert held == [F(-35538804,118437791),F(-284235765,473751164),F(-47360183,473751164)]
        print('n=1 static held L, A, B:',*held)
    assert stat[4] and stat[end]
    assert static(free,matrix,4)[src]==stat[4]
    assert static(free,matrix,end)[src]==stat[end]
    if n == 1:
        assert stat[4]==F(9767,118437791)
        assert stat[end]==F(95394289,1731086753256)
        print('n=1 static F, A1, B1:',stat[4],stat[src],stat[end])
    iv = initial(names,n)
    loads = reactions(free,matrix,names.index('A1'),iv)
    assert iv[names.index('A5')]==F(1,332)
    assert all(loads[i]==0 for i,name in enumerate(names) if name.startswith(('L','B')))
    assert 2*sum(t*iv[i] for i,t in dU[names.index('A5')-4].items())==F(-1,166)
    assert any(iv[names.index('A'+str(n+i))] for i in range(1,5))
    if n in (1,2,4,8,16,21,22,23,32):
        print(f'{n:2d} {float(stat[4]):+.8e} {float(stat[end]):+.8e} {float(max(map(abs,iv))):.8e}')


def flux(x,j):
    return sum(H[k-i]*(x[i]*x[k+1]-x[i+1]*x[k])
               for i in range(j-3,j+1) for k in range(j+1,i+5))


def check_flux():
    for start, value in [((3,), H[1]*(-1)), ((1,5), H[3]), ((),F(0))]:
        x = [F(i in start) for i in range(8)]
        p = [F(0)]*25
        p[13] = F(1)
        for j in range(4,25):
            x.append((p[j]-sum(H[abs(k)]*x[j+k] for k in range(-4,4)))/H[4])
        assert flux(x,3) == value
        for j in range(4,24):
            assert flux(x,j)-flux(x,j-1)==x[j]*p[j+1]-x[j+1]*p[j]
        if not start:
            assert x[17]==F(1,332) and all(flux(x,j)==0 for j in range(3,24))
    print('shift bilinear invariant: +9767/2, -760, 0 | forced balance PASS')


def polynomial():
    def q(y):
        return 664*y**3-192*y**2+275*y-4657
    for i in range(1,10):
        x = F(i)
        y = x+1/x
        assert 2*sum(H[abs(k)]*x**k for k in range(-4,5)) == (y-2)*q(y)
    assert 384**2 < 4*1992*275 and q(1)<0<q(2)
    print('2H(x)=(y-2)(664y^3-192y^2+275y-4657), y=x+1/x')


if __name__ == '__main__':
    polynomial()
    check_flux()
    print('n   static F<-An    static Bn<-An    max |initial response to A1|')
    for count in range(1,33):
        run(count)
    print('negative pivots H: 0 (1..21), 1 (22), 2 (23..32)')
    print('PASS N101-103 | exact first variations, held loads, reciprocal response and forward growth | no physical energy calibration')
