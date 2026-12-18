# SPDX-License-Identifier: Apache-2.0
"""Zählung aus den nach aussen gerundeten Datensätzen, ohne Modellimporte."""
import json,sys,collections
from pathlib import Path
D=Path(__file__).resolve().parent/'daten'
def read(name):return json.loads((D/(name+'.json')).read_bytes())
def verdict(c,field='Anzeige',local=True):
    if local and not all(t['Positiv'] for t in c):return 'Rad_offen'
    q=[t[field] for t in c if field in t]
    b=2*10**22
    if any(lo>b or hi< -b for lo,hi in q):return 'Ausserhalb'
    if any(hi>b or lo< -b for lo,hi in q):return 'Zeit_offen'
    return 'Im_Band'

def series(x,a,t,e):
    v=x[t]['Versuch'][e]['Kontakte'][:]
    if e in a[t]['Verlauf']:v+=a[t]['Verlauf'][e]['Rest']
    return v

def summary():
    x,a,y,g=map(read,['Reihen','Anschluss','Signale','Anker'])
    out={}
    for e in ['16384','32768','65536','131072']:
        R={t:series(x,a,t,e) for t in x}
        vals=[z for v in R.values() for z in v]
        L=min(map(len,R.values()))
        def count(n,field,local,grp=None):
            return dict(collections.Counter(verdict(v[:n+2],field,local) for t,v in R.items() if not grp or x[t]['Gruppe']==grp))
        item=dict(Cmin=min(v['C'][0]for v in vals),Mmin=min(v['Mitte'][0]for v in vals),
            Abstand=min(v['Abstand'][0]for v in vals),
            Zeitmax=max(max(map(abs,v['Anzeige']))for v in vals if 'Anzeige'in v),
            Festmax=max(max(map(abs,v['Fest']))for v in vals if 'Fest'in v),
            Positiv_bis_X17=sum(all(k['Positiv']for k in v[e]['Lesung'])for v in y.values()),
            Positiv_Fenster_bis_X17=sum(k['Positiv']for v in y.values()for k in v[e]['Lesung']),
            Staende={'X'+str(i):{grp:count(i,'Anzeige',True,grp) for grp in ['Basis','Transfer','Neu']} for i in range(1,L-1)},
            Zeit_allein=count(17,'Anzeige',False),Fest_allein=count(17,'Fest',False))
        if e in ('32768','65536'):
            assert all(verdict(v)=='Im_Band' and verdict(v,'Fest')=='Im_Band'for v in R.values())
            item['Sperre']=dict(collections.Counter(u['Verlauf'][e]['Sperre']for u in a.values()))
            item['Vorwarnung_max']=max(k[1]for u in a.values()for k in u['Verlauf'][e]['Zeiger'][-1]['Grenze'])
            assert item['Vorwarnung_max']<0 and item['Sperre']=={'X19':38,'X20':1}
        out[e]=item
    assert out['32768']['Zeitmax']<19114*10**18 and out['65536']['Zeitmax']<17378*10**18
    assert out['131072']['Positiv_bis_X17']==17 and out['131072']['Positiv_Fenster_bis_X17']==665
    assert out['131072']['Zeit_allein']=={'Im_Band':39}
    base=out['16384']['Staende']
    for i,(yes,no,amb) in zip(range(12,18),[(38,1,0),(34,5,0),(27,12,0),(23,16,0),(22,17,0),(19,19,1)],strict=True):
        vals=sum((collections.Counter(u)for u in base['X'+str(i)].values()),collections.Counter())
        assert [vals[p]for p in ('Im_Band','Ausserhalb','Zeit_offen')]==[yes,no,amb]
    logs=[v for rec in x.values()for v in rec['Altarchiv'].values()]
    assert len(logs)==60 and sum(v['AltStop'] is not None for v in logs)==57
    assert sum(v['Fenster']for v in logs)==765 and min(v['Cmin']for v in logs)>0
    out['Archiv']=dict(Anzahl=len(logs),AltVoll=3,NeuVoll=60,Fenster=765,
                         Sperre=dict(collections.Counter(str(v['Sperre'])for v in logs)))
    for key,v in a.items():
        if v['Wechsel']:
            last='X11' if '31/8'in key else 'X12'
            r=v['Wechsel']
            assert all(t['Maximum'][1]<=2*10**22 or t['Anzeige'][0]>2*10**22 for t in r)
            assert all(u['Anzeige'][1]<z['Anzeige'][0] for u,z in zip(r,r[1:]))
            assert [t['Ab'] for t in r if t['Maximum'][1]<=2*10**22][-1]==last
            out[key]=last
    out['Hmax']=max(v['Hmax']for v in g.values())
    out['Cmin_Anker']=min(min(v['Cmin'])for v in g.values())
    return out

if __name__=='__main__':
    assert __debug__
    out=summary()
    raw=(json.dumps(out,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
    path=D/'Bilanz.json'
    if '--generate'in sys.argv:path.write_bytes(raw)
    else:assert raw==path.read_bytes()
    print('PASS Bestände, Wechselgrenzen, Vorwarnung und Eichkontrollen')
