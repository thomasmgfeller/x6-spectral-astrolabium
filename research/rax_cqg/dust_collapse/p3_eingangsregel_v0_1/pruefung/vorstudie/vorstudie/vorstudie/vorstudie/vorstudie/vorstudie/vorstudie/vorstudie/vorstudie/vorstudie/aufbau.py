# SPDX-License-Identifier: Apache-2.0
"""Quellaufbereitung. Die neuen Referenzen werden mit der vollständigen #549-Wirkung erzeugt."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
V=ROOT/'vorstudie'; O=V/'vorstudie'
sys.path.insert(0,str(ROOT/'kern'))
from rand import *
plan=json.loads((ROOT/'Plan.json').read_text())
RAD=Q('1e-48')
def boxq(x,e):return pack(num(x)+I(-num(e).b,num(e).b))
def params(n):
    f,=V.rglob('t3pair/edge.json')
    k,m,a,b,c=map(Q,json.loads(f.read_bytes())[f'V{n}-']['p'])
    return [boxq(z,Q('1e-62'))for z in (k,k*m,k*m*a,k*m*b)]
def packet(n,z,places=None):
    k,h,a,b=params(n)
    def take(i):
        y=Q(z['x'][i])
        if places is None:return boxq(y,RAD)
        return boxq(round(y,places),Q(1,2*10**places)+RAD)
    return dict(zeit={str(i):take(i)for i in P},k=k,H=h,A=a),b
def extra(n,W,z):
    d=json.loads((O/'daten/Netz.json').read_bytes())['Pfade']
    pairs=sorted({(a,j)for path in d for a,j in path if a in P and j in P})
    values=[]
    for a,j in pairs:
        q=sum(Q(h)for path,h in zip(d,z['wege'])if [a,j]in path)
        values.append([a,j,boxq(q,len(d)*RAD)])
    return dict(zeit=packet(n,z)[0]['zeit'],gewicht={str(i):boxq(Q(z['x'][n+i]),RAD)for i in P},stroeme=values,n=n,W=W)
def geometry():
    g=json.loads(next(V.rglob('leser/struktur.json')).read_bytes())
    sides=json.loads((ROOT/'kern/seiten.json').read_text())
    assert sides['tau']==g['tau'] and num(g['s']).a==S.a and g['K']==K
    for n in (25,26):
        e={(i,j):num(c)for i,j,c in g[str(n)] if i in P+Z and j in P+Z}
        assert {k:pack(x)for k,x in e.items()}=={k:pack(x)for k,x in C.items()}
        side={(a,b):c for a,b,c in sides[str(n)]}
        for i in (3,4,11,12,13,14,15,16,17,18,19,22):
            table={j:c for a,j,c in g[str(n)] if a==i and j not in P}
            if n==26:assert table.pop(24,None)==table.get(23)
            assert table=={b:c for (a,b),c in side.items()if a==i}
    for case in (25,26):
        assert all(j in P+Z for j,l,c in g[str(case)] if l in Z)
def sources():
    geometry()
    sys.path.insert(0,str(O))
    import kopplung as old
    assert old.RAD==RAD
    paths=json.loads((O/'daten/Netz.json').read_bytes())['Pfade']
    assert json.loads(json.dumps(old.P))==paths
    assert all(p[-3:]==[[7,8],[8,9],[9,10]]for p in paths)
    for a,j in [(3,4),(3,5),(3,6),(15,16),(16,19)]:
        assert {b for p in paths for b,l in p if l==j}=={a}
    for y in paths:
        assert ([14,7] in y)==any([3,j]in y for j in [4,5,6])
        assert ([19,7] in y)==([16,19] in y)
        if [15,16] in y:assert [18,7] in y or [19,7]in y
        if [15,16]not in y and [14,7]not in y:assert [22,7] in y or [18,7]in y
    out={}
    for n in plan['Ordnungen']:
        for W in plan['Archiv']+plan['Zusatz']:
            tag=f'{n}_{W}'
            if W in plan['Archiv']:
                z=json.loads((O/'daten'/f'V{n}-_{W}.json').read_bytes())['versuche']['ohne_Leser']
            else:
                # Das frühere Gleichgewicht liefert nur den Newtonstart der unabhängigen Referenzrechnung.
                t=old.Joint(f'V{n}-',2042)
                t.q.W=W
                v=t.approximate(Q(1,2**38),0,0)
                z=json.loads(raw(t.certify(v,Q(1,2**38),0,0)))
            assert z['steller_ok']
            out[tag]=z
    return out
