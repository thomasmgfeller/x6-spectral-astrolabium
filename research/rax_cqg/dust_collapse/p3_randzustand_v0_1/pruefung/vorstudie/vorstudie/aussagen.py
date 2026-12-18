# SPDX-License-Identifier: Apache-2.0
"""Die zentralen Zahlen des Berichts aus den neu erzeugten Intervallen kontrollieren."""
from pathlib import Path
import json
from fractions import Fraction
p=Path(__file__).resolve().parent/'daten'
def read(n):return json.loads((p/(n+'.json')).read_bytes())
def q(z):return Fraction(str(z))*10**24
def inside(x,a,b):assert q(a)<x[0]<=x[1]<q(b)
def check():
    old=read('Bereiche')
    bounds={'Quelle':[(.00909,.00936),(.08816,.08867)],'Bilanz':[(.00521,.01338),(.08471,.09223)],
            'Eingang':[(.22912,.23164),(-.50057,-.49945)]}
    assert len(old)==56
    for name,v in old.items():
        g=name.split('/')[1].rstrip('12')
        assert v['Weggrenze'][0]>q(.00717)
        for label,limits in zip(('einzeln','gekoppelt'),bounds[g],strict=True):
            inside(v[label]['Fehler'],*limits)
            assert min(t['kleinsteReserve'][0]for t in v[label]['Abschluesse'])>q(19.88)
    adj=read('Anpassung')
    assert len(adj)==224
    for x in adj.values():inside(x['angepasst'],.01458,.01940)
    assert adj['25_2042/Eingang']['Schnitt'][0]>q(.01704)
    assert adj['26_2042/Quelle']['Schnitt'][0]>q(.01704)
    for k,w in read('Zeugen').items():
        if k.endswith('/Eingang'):assert w['Differenz'][0]>q(3.02e-8)
        else:
            assert w['fallend']['Abstand'][0]>q(.0000041)
            assert w['steigend']['Abstand'][0]>q(.0000103)
    transfer=read('Transfer')
    assert sorted(map(int,transfer))==[2,4,8,16,32]
    for f,r in transfer.items():
        assert len(r)==448
        for k,v in r.items():
            out=f=='32' and '/Bilanz'in k and k.endswith('--')
            assert v['Status']==('aussen'if out else 'innen')
            for a in ('Fehler','Direkt'):
                inside(v[a],.02 if out else 0,.02254 if out else .02)
    print('PASS 224 Teilbereiche, 2240 Eckfälle, 48 Überschreitungen bei Faktor 32')
    g=read('Verfeinerung')
    for f,a,b in [('17',0,0),('18',12,0),('19',24,12)]:
        assert len(g[f])==448
        for u,number in [('fest',a),('nachtraeglich',b)]:
            assert sum(v[u][0]>q(.02) for v in g[f].values())==number
            assert sum(0<v[u][0]<=v[u][1]<q(.02) for v in g[f].values())==448-number
    for f,n,cut,x,y in [('19','25',1.4e-6,.02027,.02007),('20','26',1.38e-6,.02116,.02015),('32','26',1.38e-6,.02117,.02223)]:
        a=g[f][n+'_2042/Eingang/---'];b=g[f]['26_2042/Bilanz/---']
        assert a['I']==b['I']==[q(cut)]*2
        assert a['Schnitt'][0]>q(x) and b['Schnitt'][0]>q(y)
        assert a['r'][1]<q(1)<b['r'][0]
        assert a['Test'][1]<0<b['Test'][0]
    print('PASS 1344 weitere Eckfälle, Gegenbeispiele bei Faktor 19, 20 und 32')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    check()
