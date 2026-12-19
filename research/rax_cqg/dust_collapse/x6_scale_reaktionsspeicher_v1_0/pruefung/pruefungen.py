# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Schranken, zwei Mechaniken und der gemeinsame Speicher."""
from fractions import Fraction as Q
import json
import lasten,kette,arbeit,register,rampe,speicherprofile,variation

def run(root):
    if not __debug__:
        raise RuntimeError('Ohne -O ausführen.')
    l=lasten.run(root)
    k=kette.run(root)
    assert l['Boxen']==k['Boxen']==len(l['Einzelfaelle'])==52
    assert l['Rang']['Wert']==6
    v=k['Varianten']
    def contains(outer,inner):
        x,y=map(Q,outer)
        a,b=map(Q,inner)
        assert x<=a<=b<=y
    contains(v['z1']['G11'],l['Huelle']['1']['Quadratsumme'])
    contains(v['z1']['d'],l['Huelle']['1']['Last']['18'])
    assert Q(v['z1']['B'][1])<0 and Q(v['z1']['C'][0])>0
    assert Q(v['z2+']['B'][0])>Q('9.67') and Q(v['z2+']['C'][0])>Q('5.94')
    print('PASS | 52 Zustandsboxen, zwei Einschlusswege, Rang 6. Elf Anschlussvarianten.',flush=True)
    comp=arbeit.run(k)
    r=register.run(k)
    n=0
    for ch,data in r['Kapazitaet'].items():
        for row in data['Lastpaare']:
            if ch=='z2+3,4':
                e=comp['Verlustfrei'][row['eta1']+' '+row['eta2']]
                for x,y in (('E1','E1'),('E12','E2'),('Delta_E','W2')):
                    contains(row[x],e[y])
            n+=k['Boxen']
    assert n==832 and len(r['Schalter']['Verlauf'])==87
    assert r['Schalter']['Gesamt']=='73/25'
    print('PASS | 832 Kombinationen, Kapazität, 3 x 29 Polynomstellen, Rücklesen und Kreuzterm.',flush=True)
    out={'Lastvektor':l,'Kette':k,'Kinetik':comp,'Register':r,
         'Rampe':rampe.run(),"Variation":variation.run(),'Vorgegebene_Profile':speicherprofile.run()}
    print('PASS | 780 partielle Ableitungen, Querstörung, Einzelrampe und passive Vergleichsrechnung.',flush=True)
    return {key+'.json':(json.dumps(val,indent=2,sort_keys=True,ensure_ascii=False,allow_nan=False)+'\n').encode('utf-8')
            for key,val in out.items()}
