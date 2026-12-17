# SPDX-License-Identifier: Apache-2.0
"""Vergleich erst nach Fixierung der neuen Daten. Die Zielwerte stammen aus #552."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lauf import *
def compare(data):
    target=read(V/'daten/Abgleich.json')
    single=data['Einzellasten'];reports=data['Pruefwerte']
    assert set(target)==set(single)
    count=0;times=0;material=0
    full={}
    for mode in ['Quelle','Bilanz','Eingang','Quelle1','Bilanz1','Quelle2','Bilanz2']:
        name='Quelle'if mode=='Eingang'else mode.rstrip('12')
        mx=0;peak=0;lower=B
        for tag,r in sorted(single.items()):
            m=r[mode]
            u,v=[un(m['8'+s]['d16'])for s in '+-']
            assert u.b<0<v.a
            lower=min(lower,((v-u)/2).a)
            for key,a in m.items():
                j=int(key[:-1]);y=target[tag][name][key]
                old=y['halten']
                assert set(a['zeit'])==set(old['zeit'])
                delta0=[]
                for i,h in old['zeit'].items():
                    x=un(a['zeit'][i]);z=un(h)
                    delta0.append((x-z).norm())
                    if mode==name:
                        assert x.meet(z)
                        times+=1
                if j>8:
                    f=un(a['material']);g=un(old['material'])
                    if mode==name:
                        assert f.meet(g)
                        material+=1
                if mode==name:
                    count+=1
                    assert un(a['dt']).meet(un(y['dx'][0]))
                    assert un(a['dB']).meet(un(y['dB']))
                    assert a['rest']<10**45
                if mode=='Eingang'and j==8:
                    assert not un(a['d16']).meet(un(old['zeit']['16']))
                error=max(delta0)
                mx=max(mx,error)
                peak=max(peak,a['rest'])
        over={k:max(d[mode][k]for d in reports.values())for k in reports['25_2042'][mode]}
        full[mode]=dict(einzelfehler=mx,offen=peak,vorab_untergrenze=lower,**over)
        if mode==name:assert mx<10**44 and lower>num('7.23e-11'if mode=='Quelle'else '1.2789e-7').b
        assert over['auslenkung']<num('0.00803').a
    assert (count,times,material)==(96,832,64)
    for mode in ['Quelle','Bilanz']:
        a,b=full[mode+'1'],full[mode+'2']
        # Untergrenze aus einem erreichten Beispiel, Obergrenze über das gesamte Raster.
        def minimum(z):return 0 if z.zero()else min(abs(z.a),abs(z.b))
        lead=data['Leitfall']
        lt=lp=0
        for key,c in lead[mode].items():
            u=lead[mode+'1'][key]
            lt=max(lt,minimum(un(c['messung']['x'][0])-un(u['messung']['x'][0])))
            lp=max(lp,max(map(minimum,delta(c['speicher'],u['speicher']).values())))
        assert a['fehler_t']>=lt>100000*b['fehler_t']
        assert a['fehler_p']>=lp>100000*b['fehler_p']
        a['zeuge_t']=lt;a['zeuge_p']=lp
    print('PASS',count,'Reaktionsvektoren ·',times,'Zeitkomponenten ·',material,'Materialkomponenten · Vorzeichenwechsel an 16')
    return full
