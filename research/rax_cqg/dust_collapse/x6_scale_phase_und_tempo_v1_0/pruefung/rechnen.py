# SPDX-License-Identifier: Apache-2.0
"""Deterministische Ausgaben für die Prüfung nach #589."""
import json
import raum,anflug,reserve,auslesen,kontakt

def daten(x):
    return (json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True,allow_nan=False)+'\n').encode('utf-8')

def compute(old,channel):
    f,z,r=raum.run(),anflug.run(),reserve.run()
    lokal=[sum(d[k] for d in [f,z,r]) for k in ('Zustaende','EL_Zeilen','Impulse','Energien')]
    assert lokal==[1515,5475,5475,1515],lokal
    g,l,h,rays=auslesen.run()
    k,a=kontakt.run(old,channel,rays)
    assert k['Durchgaenge']==49
    assert sum(g['Leseraster'].values())==5491
    return {'Raum.json':daten(f),'Anflug.json':daten(z),'Reserve.json':daten(r),
            'Grenzen.json':daten(g),'Leser.csv':l,'Verlauf.csv':h,
            'Kontakt.json':daten(k),'Kontakt.csv':a}

