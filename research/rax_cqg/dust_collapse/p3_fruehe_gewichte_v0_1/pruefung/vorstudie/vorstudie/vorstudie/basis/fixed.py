# SPDX-License-Identifier: Apache-2.0
"""Kollisionen bei mathematisch identischem w4. Einschluss in vier Zuständen."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cells import *
RAD=Q('1e-38')
def target(n,sign):
    v=words()['N'+str(n)][:]
    s=Q(sign)*Q('0.499')*Q('1e-13')
    v[1]+=Q('-0.06' if n==25 else '-0.10')*Q('1e-13')+Q('0.71')*s
    v[3]-=s
    v[7]+=s
    return v
def prove(task):
    n,sign=task
    v=target(n,sign)
    q,p,X=fit(n,v)
    # Unabhängige Zustände für alle vier W, zwei Materialkonstanten,
    # drei Quellen und fünf EXAKTE Messvorgaben.
    X.append(list(map(Q,q.solve(list(map(dec,p)),2048)[0])))
    m=len(q.idx);r=4*m+5
    zp=zparam(p)
    g=[];L=[]
    for t,(x,w) in enumerate(zip(X,(*W,2048),strict=True)):
        f,A,B=basic(q,x,p,w)
        g+=f
        for a,b in zip(A,B,strict=True):
            row=[Q(0)]*r
            row[t*m:(t+1)*m]=a
            row[-5:]=b
            L.append(row)
    y=controls(X[0])+controls(X[1])+[X[0][n+4]]
    for a in USE:
        u=[Q(0)]*r
        if a==8:u[q.idx.index(n+4)]=Q(1)
        else:
            for j,t in enumerate(Z):
                u[(a//4)*m+q.idx.index(t)]=Q(K)*((j==a%4)-Q(1,5))
        L.append(u);g.append(y[a]-v[a])
    # Exakte Prüfung des Newton-Vorschlags und rationaler Defekt.
    R=[[round(Q(x)*V) for x in row] for row in inv([list(map(dec,u)) for u in L])]
    H=lcm(*(e.denominator for row in L for e in row))
    cols=[[(i,e.numerator*(H//e.denominator)) for i,e in enumerate(c) if e] for c in trans(L)]
    defect=Q(max(sum(abs((V*H if i==j else 0)-sum(a[k]*e for k,e in c)) for j,c in enumerate(cols)) for i,a in enumerate(R)),V*H)
    Y=lcm(*(e.denominator for e in g))
    g0=[e.numerator*(Y//e.denominator) for e in g]
    beta=Q(max(abs(dot(a,g0))for a in R),Y*V)
    amp=Q(max(sum(map(abs,row))for row in R),V)
    # L_F <= 10^6. Volumen wie #541, dazu 2·Summe der absoluten
    # Koeffizienten aller Mischprodukte mit k und h pro Zeile.
    assert 1/S<255 and q.L<640
    assert 640+2*4*(2**2+3**2+256**2)<10**6
    c=defect+amp*10**6*RAD
    assert defect<Q('1e-45') and c<Q('1e-12') and beta+c*RAD<RAD
    k,h=zp[:2]
    assert 50<k-RAD<k+RAD<160 and 2*(k+RAD)<h-RAD and h+RAD<6*(k-RAD)
    base=words()['N'+str(n)]
    for x in X:
        assert all(x[i]==Q(u) for i,u in enumerate(q.seed()) if i not in q.idx)
        assert all(x[j]-x[i]>2*RAD for i,j in q.E)
        assert all(RAD<x[n+i]<1-RAD for i in range(n) if i not in Z)
        assert norm(controls(x))+2*K*RAD<Q('1e-7')
    margin=Q('5e-14')-norm(sub(y[:8],base[:8]))-2*K*RAD
    assert margin>Q('9.99e-17')
    d=X[2][n+9]-X[2][n+8]
    assert sign*d>Q('3.712e-12')+2*RAD
    assert abs(X[0][n+4]-v[8])<=RAD and v[8]==base[8]
    # Feineres P22-Raster, eindeutige Rundung. Gewichtsfehler inklusive Eichbudget.
    z=[round(y[i]*10**14)for i in (3,7)]
    assert all(abs(y[i]-Q(u,10**14))+2*K*RAD<Q('5e-15') for i,u in zip((3,7),z))
    assert ERR<Q('5e-11') and (v[8]*10**10).denominator==1
    return dict(n=n,sign=sign,p=list(map(num,p)),X=[list(map(num,x))for x in X],
         exact_five=[num(v[i]) for i in USE],D_center=num(d),P22_14=z,
         radius=str(RAD),contraction_lt='1e-12',beta_lt='1e-38',defect_lt='1e-45',
         cell_margin_gt='9.99e-17',w4_exact=num(v[8]))
def run(pool):
    out=pool.map(prove,[(n,a) for n in (25,26) for a in (-1,1)])
    result={'F'+str(r['n'])+('+'if r['sign']>0 else '-'):r for r in out}
    for n in ('25','26'):
        a,b=[result['F'+n+s] for s in ('-','+')]
        assert a['w4_exact']==b['w4_exact'] and a['P22_14']!=b['P22_14']
    return result
if __name__=='__main__':
    from multiprocessing import Pool
    if not __debug__:raise SystemExit('Optimierung deaktivieren.')
    with Pool(3) as pool:data=run(pool)
    print([(k,d["D_center"],d['w4_exact'],d['P22_14']) for k,d in data.items()])
    if '--generate' in sys.argv:(ROOT/'fixed.json').write_text(raw(data))
    else:assert raw(data).encode()==(ROOT/'fixed.json').read_bytes()
