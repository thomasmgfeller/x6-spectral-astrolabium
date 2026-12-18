# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Ganzzahlvergleiche an den archivierten Intervallen."""
import sys,json,collections
from pathlib import Path
D=Path(__file__).resolve().parent
def read(file):return json.loads((D/'daten'/(file+'.json')).read_bytes())
def write(name,s):
    f=D/name
    if '--generate'in sys.argv:f.write_bytes(s.encode())
    else:assert f.read_bytes()==s.encode(),f
def dumps(v):return json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':'))
A={k:read(k)for k in ('Fest','Regel','Rad')}
pairs=read('Paarprobe')
tags=sorted(pairs,key=lambda t:(t.startswith('W2053'),t))
methods=['Regel','Fest','Gemessen','Korrigiert','Konstant','Direkt']
edge=2*10**22
def intervals(t,k):
    mode=k if k in ('Regel','Fest') else 'Regel' if k=='Direkt'else 'Rad'
    key='Anzeige'if k in ('Regel','Fest')else k
    lists=[seq['Folge']for seq in A[mode][t]]
    return [[min(v[key][0] for v in row),max(v[key][1] for v in row)]for row in zip(*lists,strict=True)]
def verdict(seq,i):
    if len(seq)<=i:return 'Gesperrt'
    if any(x>edge or y< -edge for x,y in seq[:i+1]):return 'Ausserhalb'
    if any(x< -edge or y>edge for x,y in seq[:i+1]):return 'Offen'
    return 'Bestanden'
def totals(rows):
    return [dict(collections.Counter(verdict(v,i)for v in rows))for i in range(49)]
def magnitude(z):return max(-z[0],z[1])
def evaluate():
    assert len(tags)==63 and sum(t.startswith('W2053')for t in tags)==12
    vs={t:{k:intervals(t,k)for k in methods}for t in tags}
    res={}
    for k in methods:
        allrows=[v[k]for v in vs.values()]
        res[k]=dict(Alle=totals(allrows),Bekannt=totals(allrows[:51]),Neu=totals(allrows[51:]),
                    Maximum=max(magnitude(x)for rr in allrows for x in rr))
    assert [max(i for i,row in enumerate(res[k]['Alle'])if row.get('Bestanden')==63)for k in methods]==[32,35,35,48,48,35]
    assert res['Regel']['Alle'][42]==dict(Bestanden=6,Offen=57)
    assert res['Regel']['Alle'][48]==dict(Offen=63)
    assert res['Direkt']['Alle'][48]==dict(Ausserhalb=28,Bestanden=35)
    assert res['Fest']['Alle'][40]==dict(Bestanden=50,Offen=8,Ausserhalb=5)
    assert res['Gemessen']['Alle'][48]==dict(Bestanden=35,Ausserhalb=28)
    assert collections.Counter(v[0]['Sperre']['Ort'] for v in A['Fest'].values())=={'X41':58,'X42':5}
    assert all(all(q[1]<0 for q in v[0]['Sperre']['Tempo']) for v in A['Fest'].values())
    assert all(len(v)==1+(t=='98 | 61/16 | 0')for t,v in A['Regel'].items())
    diff=[];first=[];gain=[];precision=[]
    for t,r in vs.items():
        for a in A['Rad'][t][0]['Folge']:
            x,y=a['Frei']
            q,p=a['Dauer']
            assert q<=x<=y<=p
            precision.append(-(-10**12*max(p-x,y-q)//x))
        for i,(x,y,z) in enumerate(zip(r['Konstant'],r['Korrigiert'],r['Gemessen'],strict=True)):
            assert x[1]<0<y[0] and y[1]<z[0]
            if i:diff.append(y[0]+x[0])
            else:first.append(-x[1]-y[1])
            gain.append(z[0]-y[1])
    assert len(diff)==3024 and min(diff)>10089*10**18 and min(first)>0 and max(precision)<3800000
    assert max(magnitude(v)for t in tags for v in vs[t]['Konstant'][1:])<21425*10**17
    details=dict(Mindestvorteil_Konstant=min(diff),Mindestvorteil_Korrektur_an_10=min(first),Vorteil_gegen_Rad_roh=min(gain),
                 Relative_Freidauer_Obergrenze_1e12=max(precision),Kontakte=len(diff))
    flat=[x for t in tags for x in pairs[t]]
    assert len(flat)==189 and all(x['Minus'][1]<x['Plus'][0]for x in flat)
    for a in flat:
        assert (a['MinusSignal']==a['PlusSignal'])==(a['Abstand']==0)
        assert a['Raster'][0][0]==a['MinusSignal']['rad'] and a['Raster'][1][0]==a['PlusSignal']['rad']
        assert a['MinusSignal']['vorher']==a['PlusSignal']['vorher']==a['Praefix']
        assert a['Minimax'][0]>0
    grids=[]
    for i in range(6):
        ds=[[a-b for a,b in zip(x['Raster'][0][i],x['Raster'][1][i],strict=True)]for x in flat]
        spans=[max(map(abs,row))for row in ds]
        grids.append(dict(Stellen=11+i,Gleich=spans.count(0),Getrennt=sum(v>2 for v in spans),
                          Ueberlappend=sum(v<=2 for v in spans),Kanal=[[min(d),max(d)] for d in zip(*ds)]))
    assert [x['Gleich']for x in grids]==[72,0,0,0,0,0] and [x['Getrennt']for x in grids]==[0,165,189,189,189,189]
    assert grids[2]['Kanal'][4]==[23,32]
    assert [sum(pairs[t][i]['Abstand']==0 for t in tags)for i in range(3)]==[30,20,22]
    out=dict(Verfahren=res,Vergleich=details,Raster=grids)
    return out
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    doc=evaluate()
    write('daten/Bilanz.json',dumps(doc)+'\n')
    print('PASS 3024 X-Kontakte, 63 Erstkontakte an 10, 189 Paare und sechs Raster')
