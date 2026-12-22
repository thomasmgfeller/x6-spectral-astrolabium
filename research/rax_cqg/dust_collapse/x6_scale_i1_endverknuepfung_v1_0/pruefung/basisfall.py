# SPDX-License-Identifier: Apache-2.0
"""I1.5. Test auf affine Projektionen über der unveränderten Basisfamilie."""
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Ohne -O oder -OO ausführen.')
ROOT = Path(__file__).resolve().parent
REF = ROOT/'ref'/'old'
if not REF.is_dir():
    REF = ROOT.parent/'old'
sys.path.insert(0, str(REF))
from reihe import aufbau, transform, spez, propose, bounds, werk, P, relation, C, M as MODEL, I, roots
from basis import vorschlag, B

M = 34
U = 10**340


def vektor(H):
    """Vorschlag. Bestimme die Koeffizienten nacheinander in H=0.
    Die anschliessende Zertifizierung ist von der Wahl des Vorschlags unabhängig.
    """
    N = len(H)
    D = lcm(*(c.denominator for row in H for c in row.values()))
    terms = [[(k,int(c*D)) for k,c in row.items()] for row in H]
    u = [[0]*(M+1) for _ in H] + [[0,U]+[0]*(M-1)]
    unit = [U]+[0]*M
    def jacobi():
        # Ganze Zahlen für DH(0,u_0), Skala D*U.
        A = [[0]*N for _ in H]
        for i,row in enumerate(terms):
            for key,c in row:
                for k,j in enumerate(key):
                    if j >= 0:
                        A[i][j] += c*(U if len(key)==1 else u[key[1-k]][0])
        return A
    def defekt(k):
        # k-ter Koeffizient auf Skala D*U^2.
        pr = {():unit[k]*U}
        for row in terms:
            for key,c in row:
                if key in pr: continue
                if len(key)==1:
                    pr[key] = u[key[0]][k]*U
                else:
                    a,b = (u[j] for j in key)
                    pr[key] = sum(a[i]*b[k-i] for i in range(k+1))
        return [sum(c*pr[key] for key,c in row) for row in terms]
    den = 2*B*D*U
    for k in range(M+1):
        for step in range(12 if k==0 else 6):
            if k==0 or (k==1 and step==0):
                inv = vorschlag(jacobi(), D*U)
            f = defekt(k)
            delta = [(2*sum(a*b for a,b in zip(row,f,strict=True))+den//2)//den
                     for row in inv]
            if not any(delta):break
            for a,b in zip(u[:-1],delta,strict=True):
                a[k] -= b
    return u[:-1]


def rangprobe(u, v, ex, ey):
    """Die Spalten sind z^j x, z^j y für j=0,...,10 im Reihenparameter z.
    Eingaben u und v sind die skalierten Koeffizientenvektoren für x,y.
    """
    N = 22
    rows = [[a[k-j] for a in (u,v) for j in range(11)] for k in range(13,35)]
    assert M == 34 and len(rows) == N and all(len(r)==N for r in rows)
    # Ganzzahlige Näherung einer Inversen. Die Genauigkeit der Vorschlags-
    # rechnung geht als Voraussetzung nirgends in die Prüfung ein.
    scale = 10**420
    A = [[x*scale//U for x in row] + [scale*int(i==j) for j in range(N)]
         for i,row in enumerate(rows)]
    for i in range(N):
        h = max(range(i,N),key=lambda j:abs(A[j][i]))
        A[i],A[h] = A[h],A[i]
        p = A[i][i]
        assert p
        A[i] = [a*scale//p for a in A[i]]
        for j in range(N):
            if j!=i:
                a = A[j][i]
                A[j] = [x-a*y//scale for x,y in zip(A[j],A[i],strict=True)]
    inv = [row[N:] for row in A]
    # Exakte Zeilensummennorm für I - Y V mit Y = inv/scale, V = rows/U.
    diff = max(sum(abs(scale*U*int(i==j)-sum(x*y for x,y in zip(r,c,strict=True)))
                   for j,c in enumerate(zip(*rows,strict=True))) for i,r in enumerate(inv))
    h = max(sum(map(abs,r)) for r in inv)
    # Pro Zeile kommt jeder Koeffizient von x und y höchstens einmal vor.
    assert Q(diff,scale*U) + Q(h,scale)*(ex+ey) < Q('1e-30')


def transfer(n, b):
    """Die lokale Aufteilung erfordert keine Werte der beiden Gewichte."""
    E,edges = relation(n,MODEL)
    t = {k:I(b[k]) for k in (0,1,2,15)}
    G = {}
    for j,ind,coeff in ((16,(0,1,2,15),(-8,16,-9,1-Q(1,C))),
                        (19,(1,2,15,16),(-8,16,-9,1))):
        row = {i:Q(v,C) for i,k,v in edges if k==j}
        assert row==dict(zip(ind,coeff,strict=True))
        past = {i for i,k in E if k==j}
        assert past <= t.keys()
        vals = roots(row,t)
        ok = [z for z in vals if all(z.l>t[i].h for i in past)]
        assert all(z in ok or any(z.h<t[i].l for i in past) for z in vals)
        t[j], = ok
        G[j] = sum(v*(t[j]-t[i]) for i,v in row.items())
    q = t[19]-t[16]
    theta = q/(q-G[19])
    assert G[16].h<0 and G[19].h<0 and q.l>0 and (G[16]*G[19]).l>1
    assert Q('.499664255431') < theta.l <= theta.h < Q('.499664255432')
    print('PASS N%d  0.499664255431 < theta < 0.499664255432' % n)


def pruefe(typ,s,H,T,free,n):
    # Ab jetzt nur bewiesene Ungleichungen. Die Norm auf dem Quotienten
    # modulo u^(M+1) ist die Summe der Koeffizientenbeträge.
    r = propose(T)
    assert len(T)==len(H)==len(free)==len(r) and min(r)>0
    q = Q(1,2)
    for row,x in zip(T,r,strict=True):
        a,b,c = bounds(row,r)
        assert a+b+c < Q('.801')*x and b+2*c < q*x
    u = vektor(H)
    assert all(Q(sum(map(abs,v)),U)<x for v,x in zip(u,r,strict=True))
    bild,_,rest = werk(T,M,U)
    defekt = rest(u,[v[:M+1] for v in bild(u)])
    loss = max(v/x for v,x in zip(defekt,r,strict=True))/(1-q)
    j,k = (free.index(n+i) for i in (16,19))
    x,y = ([Q(v,U) for v in u[i]] for i in (j,k))
    ex,ey = loss*r[j],loss*r[k]
    d = x[M-1]*y[M]-x[M]*y[M-1]
    e = (abs(x[M-1])+abs(x[M]))*ey + (abs(y[M])+abs(y[M-1]))*ex + 2*ex*ey
    assert max(ex,ey) < Q('1e-307')
    assert e>0 and abs(d)>10**53*e
    rangprobe(u[j],u[k],ex,ey)
    print('PASS %s N%d  Grad 32, Faktor > 10^53, Rang 22, Norm < 10^-30' % (typ,n))


def main():
    for s in (-1,1):
        eq,b,free,_ = aufbau(s)
        n = len(b)//2
        assert b[n+16]==b[n+19]==0
        transfer(n,b)
        TT = transform(eq)
        for typ in P:
            pruefe(typ,s,spez(eq,typ,s),spez(TT,typ,s),free,n)


if __name__=='__main__':
    main()
