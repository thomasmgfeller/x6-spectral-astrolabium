# SPDX-License-Identifier: Apache-2.0
"""Transport der scharfen Grenzen aus #594 zur neuen Achse.

Die unabhängige Vierteldrehung endet VOR jeder Ladung. Bei ihrem Ende
ist der an die Ladung übergebene Wert exakt (-l,-m). Die Fehlerbox des
effektiven Eingangs wird bijektiv erreicht, auch auf dem Rand.
"""
import garantie,drift
from fractions import Fraction as Q

def run():
    tabelle=[]
    for k,m in [(14,2),(15,3),(16,6),(17,14),(18,28)]:
        z=garantie.zert(k,m)
        alt=z['Gegenprobe']['Muster']
        assert alt=='-'*(m-1)+'+'
        neu=alt.translate(str.maketrans('+-','-+'))
        assert neu=='+'*(m-1)+'-'
        assert Q(z['Gegenprobe']['Vorlauf'][0])>Q(1,112)>Q(z['Vorlauf_max'])
        tabelle.append(dict(Radius=z['Reserve'],Sicher=z['Sicher'],Zusatzachse=neu,
                             Vorlauf_max_bis_dahin=z['Vorlauf_max'],
                             Vorlauf_im_Folgeeinsatz=z['Gegenprobe']['Vorlauf']))
    d=drift.run()
    for row,t in zip(d['Faelle'],(46,142,36),strict=True):
        row['Zusatzachse_in_r']=[-a for a in row['Fehler_in_r']]
        assert row['Beispiele'][0]['Numerisch']==t
    return dict(Wechsel=tabelle,Drift=d)
