# SPDX-License-Identifier: Apache-2.0
"""Sensitivität gegenüber drei nacheinander wählbaren Lasten, zusätzlich ein endlicher Auslöschungstest."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lauf import *
def proof():
    src=read(OLD/'daten/Eingaben.json')
    co=read(D/'Koeffizienten.json');modes=('Quelle','Bilanz')
    z0=read(D/'Leitfall.json')
    d={};off={}
    triples=[(8,16),(9,12),(10,14)]
    for mode in modes:
        Dmin=num('2.52e-13'if mode=='Quelle'else '0.0204')
        d[mode]={}
        for tag,r in sorted(src.items()):
            c=kf.Chain(dict(**r['start'],B=r['endkraft']))
            t=dict(c.p);h=c.h;k=c.k
            mat=[[ZERO]*3 for _ in range(3)]
            for j in (8,9,10):
                q=co[tag][mode][j-8]
                u,w=map(un,q['null']);t[j]=u
                assert u.meet(c.X[(j-8)*3])
                m=[(p,g,u-t[p])for p,i,g in kf.C if i==j]
                P1=sum(g*gap for _,g,gap in m)
                v=w-S*(19+sum(g*gap*gap for _,g,gap in m))/(2*k)
                assert v.meet(c.X[(j-8)*3+1])
                # Separate direkte Differentiation des Restblocks für die neue Last.
                J=c.matrix(j,c.X,mode)
                y,_=kf.interval_inverse(J,[-ONE]+[ZERO]*(len(J)-1))
                for l,(dt,du) in enumerate(q['linear']):
                    dt,du=un(dt),un(du)
                    if l==j-8:assert dt.meet(y[0])and du.meet(y[2])
                    P=sum(g*gap*(dt-(un(co[tag][mode][p-8]['linear'][l][0])if 8<=p<j and l<=p-8 else ZERO)) for p,g,gap in m)
                    dv=du-S*P/k
                    if l==j-8:assert dv.meet(y[1])
                    for line,(last,a)in enumerate(triples):
                        coeff=sum((g for p,g,gap in m if p==a),ZERO)
                        if j==last:assert (coeff+8).zero()
                        if j>last:assert coeff.norm()==0
                        mat[line][l]-=coeff*S*((1+v)*dt+(u-t[a])*dv)
            assert all(mat[a][b].norm()==0 for a in range(3) for b in range(a+1,3))
            determinant=mat[0][0]*mat[1][1]*mat[2][2]
            assert (determinant+Dmin).b<0
            d[mode][tag]=dict(matrix=[[pack(x)for x in row]for row in mat],det=pack(determinant))
    for mode in z0:
        v=z0[mode]
        off[mode]={}
        for key in ('+-0','-+0','+0-','-0+','0+-','0-+'):
            r=delta(v[key]['speicher'],v['000']['speicher'])
            assert sum(r.values(),ZERO).zero()
            a='16'if key[0]!='0'else '12'
            assert not r[a].zero()
            off[mode][key]={i:pack(x)for i,x in r.items()}
    print('PASS 16 Dreiecksmatrizen mit Rang 3 · 42 Lastfolgen mit Summe null und nicht verschwindender lokaler Reaktion')
    return dict(rang=d,ausgleich=off)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    save('Rang.json',proof(),'--generate'in sys.argv)
