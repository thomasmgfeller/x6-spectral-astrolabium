# SPDX-License-Identifier: Apache-2.0
"""Vergleich mit dem vorher festgelegten Feldsatz. Alle Entscheidungen mit Brüchen."""
from pathlib import Path
import sys,json
from collections import Counter
from decimal import Decimal
sys.path.insert(0,str(Path(__file__).resolve().parent))
from grenze import *
from prognose import vorhersage,R,fmt
def kurz(q):
    return format(Decimal(q.numerator)/Decimal(q.denominator),'f')
def key(x):return(kurz(x) if isinstance(x,Q)else x)
def wert(pair,u,v,z):
    a,e=pair
    return sum(c*u**i*v**j*z**k for l,c in a.items()for i,j,k in [potenz(l)]),e
def bewertung(m,s,j,plan):
    n=25+(s+1)//2
    dat=dbox(m,s,j)
    T,r,q,eq,b,free,E,t,w,origin,status,krit=dat
    assert q<Q('.06') and stern(n,t,r)
    assert w[-1]==Poly(Q(1,2**20)) and all(w[i]==Poly() for i in Z)
    # Bei festem positivem Gewicht ist die Ordnung der Zeiten eine Polynomungleichung.
    schwelle=None
    if status=='?':
        ok,schwelle=kritischer_wert(m,s,j,dat)
    else:
        ok=lambda *args:status=='OK'
        if status!='OK':assert hi(krit[status],r)<0
    # Vergleiche nur bei möglichen Lösungen.
    if status in ('OK','?'):
        _,p,qp=analyse(m,s,j,dat)
        bounds=[band(v)for v in p]
        for k,row in enumerate(bounds):
            a1,b1=row
            if j!=4:
                assert -TOL[k]<a1<=b1<TOL[k]
            elif s==-1:
                assert b1<-TOL[k]
            elif k==0:
                assert a1>TOL[k]
            else:
                assert -TOL[k]<a1<=b1<TOL[k]
    else:bounds=None
    l,h=FENSTER[m]
    results=[]
    for k,(D,a,W) in enumerate(raster(m)):
        ref=plan[m,s,k]
        assert (D,a,W)==tuple(map(Q,[ref[x]for x in ('D','a','W')]))
        row=dict(N=n,m=m,k=k,D=kurz(D),a=kurz(a),W=kurz(W),j=j,x=ref['w16'],y=ref['w19'],
                 ok=ok(D,a,W),dx=None,dy=None)
        if row['ok']:
            for i,hyp in enumerate(('dx','dy')):
                z,e=wert(p[i],(2*D-l-h)/(h-l),a/A,100*(W-2049))
                assert e<Q('1e-20')
                assert abs(z)+e<TOL[i] or abs(z)-e>TOL[i]
                d=fmt(z*10**9,8)
                assert abs(z-Q(d)/10**9)+e<Q('5.01e-18')
                row[hyp]=d
        results.append(row)
    print('D',n,m,j,status,'gültig',sum(h['ok'] for h in results),'von 28',
          [(format(float(a*10**9),'.9g'),format(float(b*10**9),'.9g'))for a,b in bounds] if bounds else '–',flush=True)
    return results,bounds,schwelle

def main(write):
    raw=(R/'Prognosen.json').read_bytes()
    assert raw==vorhersage()
    plan={(v['Modus'],v['s'],v['k']):v for v in json.loads(raw)['Prognosen']}
    allrows=[]; limits={}; gr={}
    for n in (26,25):
        for m in 'LBU':
            for j in range(1,8):
                cache=1 if n==25 and j in (2,5)else j
                if cache!=j:
                    assert teilen(n,j)==teilen(n,cache)
                    subset=[r|{'j':j}for r in allrows if (r['N'],r['m'],r['j'])==(n,m,cache)]
                    assert len(subset)==28
                    allrows.extend(subset)
                    continue
                rows,bd,schw=bewertung(m,2*n-51,j,plan)
                allrows.extend(rows)
                if bd:limits[n,m,j]=bd
                if schw:gr[f'{n}-{m}-D{j}']=schw
    assert len(allrows)==1176 and len(gr)==3
    a,e=teilen(26,2)
    b,f=teilen(26,4)
    assert f-e=={(13,26)} and not e-f
    assert {i:d0 for i in range(25) if (d0:=b.get(i,0)-a.get(i,0))}=={4:-24,5:-24,6:-24,13:1}
    for m in 'LBU':
        c=limits[26,m,2]; d=limits[26,m,4]
        assert -Q('.825e-9')<c[0][0] and c[0][1]<-Q('.798e-9')
        assert Q('3.688e-9')<d[0][0] and d[0][1]<Q('3.874e-9')
        z={'L':'4.5069e-9','B':'4.6009e-9','U':'4.5301e-9'}
        assert d[0][0]-c[0][1]>Q(z[m])>Q('4.5e-9')>2*TOL[0]
        assert c[1][0]>-Q('.0186e-9') and d[1][1]<Q('.0445e-9')
        print('N26',m,'Trennung D2/D4 im gemeinsamen Bereich >',float((d[0][0]-c[0][1])*10**9),'e-9')
    assert limits[25,'U',4][0][1]<-Q('7.059e-9') and limits[25,'U',4][1][1]<-Q('.0915e-9')
    # Unterscheide Doppelungen, identische Spalten und neue Geometrien.
    def status(row):
        if not row['ok']:return 'ausgeschlossen'
        return ('x' if abs(Q(row['dx']))>TOL[0]*10**9 else '')+('y' if abs(Q(row['dy']))>TOL[1]*10**9 else '') or 'beide ok'
    neu=[r for r in allrows if teilen(r['N'],r['j'])[0]]
    assert len(neu)==840 and Counter(map(status,neu))=={'beide ok':160,'x':75,'xy':7,'ausgeschlossen':598}
    for n in (25,26):
        for j in range(1,8):
            a=Counter(status(r)for r in allrows if r['N']==n and r['j']==j)
            print('Stamm',n,'D'+str(j),dict(a))
    for name,data in [('Transfer.json',allrows),('Grenzen.json',gr)]:
        b=(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n').encode()
        if write:(R/name).write_bytes(b)
        else:assert (R/name).read_bytes()==b
    print('PASS D. 1176 Rastervergleiche einschliesslich Kontrollen und Mehrfachnennungen.')
if __name__=='__main__':main(sys.argv[1:]==['--erzeugen'])
