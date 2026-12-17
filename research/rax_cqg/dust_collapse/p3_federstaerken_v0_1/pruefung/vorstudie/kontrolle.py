# SPDX-License-Identifier: Apache-2.0
"""Freiheit ohne die Materialgleichungen. Zweiter Test mit gesperrter Feldauswertung."""
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'leser')]
from messung import make,refs,raw,B,Q,BASE
import zeiten as z
from path import Model,K,controls,S
def run():
    assert (ROOT/'leser/struktur.json').read_bytes()==(BASE/'eichung/struktur.json').read_bytes()
    cases={};gaps=[];steps=[];weak=[]
    for n in (25,26):
        g=Model(n)
        assert all(z.num(c).width()==0 for _,_,c in g.r)
        assert [(a,j,z.num(c).a) for a,j,c in g.r]==[(a,j,c.a)for a,j,c in z.graph(n)[0]]
        assert g.E==tuple(sorted(z.graph(n)[1]))
        assert all((a not in (8,9,10))for a,j,c in g.r if j in (21,23))
        channels={i:{j:c for a,j,c in g.r if a==i} for i in (17,20)}
        assert {j:channels[20].get(j,0)-channels[17].get(j,0) for j in set(channels[20])|set(channels[17])if channels[20].get(j,0)!=channels[17].get(j,0)}=={18:Q('1e-11')}
    for k,n,X,_,r,_ in refs():
        q=Model(n);x=list(map(Q,X[1]))
        total=sum(c*x[n+j]for a,j,c in q.r if a==20)
        assert abs((x[17]-x[20])*(K+total)+Q('1e-11')*x[n+18]*(x[18]-x[17]))<Q('1e-65')
        base,dt,W=z.parse(make(X[1],r,'A47'))
        def matching(t,j):
            hits=[v for sg,v in z.roots(n,t,j)if v.a<=(x[j]-r)*z.B and (x[j]+r)*z.B<=v.b]
            assert len(hits)==1
            return hits[0]
        base[21]=matching(base,21)
        base[23]=matching(base,23)
        a,d,err=z.system(n,base,dt,W,None)
        vals=[]
        middle=round(x[n+10],7)
        for sign in (-1,1):
            # Zentrierung nur zur Konstruktion zweier Zeugen nach Abschluss der Messung.
            u=middle+sign*Q('1e-5')
            v=z.state(a,d,z.num(u))
            assert all(0<p.a<=p.b<z.B for p in v[:15])
            tm={**base,n-1:v[-1]}
            for i in z.CHAIN:tm[i]=v[15+i-8]/v[12+i-8]
            assert all(tm[i].b<tm[j].a for i,j in q.E)
            vals.append(v)
        gap={str(i):(vals[1][z.COL.index(i)]-vals[0][z.COL.index(i)])for i in z.TARGET}
        assert all(not h.zero()for h in gap.values())
        gaps.append(min(min(abs(h.a),abs(h.b))for h in gap.values()))
        steps.append(min(abs(gap['4'].a),abs(gap['4'].b)))
        cases[k]={'w10':[(middle.numerator*10**7)//middle.denominator-100,(middle.numerator*10**7)//middle.denominator+100],
                  'differenz':{i:h.pack()for i,h in gap.items()}}
    def blocked(*args,**kwargs):raise AssertionError('Feldgleichung in der Federprobe')
    z.calc=z.bracket=blocked
    f=json.loads((ROOT/'Federn.json').read_bytes())
    final=json.loads((ROOT/'Einzelfaelle.json').read_bytes())
    for k,m in f.items():
        y=make(m['X'],Q(m['radius']),'F46')
        res=z.read(y)
        entry=final[k]['proben']['F46']
        assert res=={a:entry[a]for a in res}
        assert res['kappa'] is None and res['anzahl']==1
    assert len(f)==len(cases)==63
    return dict(min_differenz_1e48=min(gaps)//10**24,min_w4_1e48=min(steps)//10**24,paare=cases)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    s=raw(run());f=ROOT/'Freiheit.json'
    if '--generate'in sys.argv:f.write_text(s)
    assert f.read_bytes()==s.encode()
    print('PASS 63 Zeugenpaare im reduzierten System · 63 Federproben mit gesperrter Feldauswertung')
