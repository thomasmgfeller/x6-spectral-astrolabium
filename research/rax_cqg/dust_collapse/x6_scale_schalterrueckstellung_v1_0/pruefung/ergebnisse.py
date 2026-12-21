# SPDX-License-Identifier: Apache-2.0
"""Ergebnisse aus allen Prüfwegen zusammentragen."""
import json
import archiv, zyklus, tausch, variationen, vertrag, vergleich, folgen, krafttakt

def js(daten):
    return (json.dumps(daten,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()

def compute():
    out={}
    for name,modul in [('Vertrag',vertrag),('Archiv',archiv),('Zyklus',zyklus),
                      ('Kraefte',krafttakt),('Variation',variationen),('Hamilton',tausch)]:
        out[name+'.json']=js(modul.run())
    for name,modul in [('Vergleich',vergleich),('Folgen',folgen)]:
        summen,csv=modul.run()
        out[name+'.json']=js(summen)
        out[name+'.csv']=csv
    return out
