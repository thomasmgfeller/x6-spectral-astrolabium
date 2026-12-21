# SPDX-License-Identifier: Apache-2.0
"""Die sieben überprüfbaren Ergebnisdateien erzeugen."""
import json
import arbeit, kontakt, schreiben, vierstoss, flug

def als_json(d):
    return (json.dumps(d,indent=2,ensure_ascii=False,allow_nan=False,sort_keys=True)+'\n').encode()

def compute(old):
    sr,faelle,c=arbeit.run(old)
    vier=vierstoss.run()
    fl,bahn=flug.run(old)
    return {'Energie.json':als_json(sr),'Entnahme.csv':faelle,'Vierstoesse.json':als_json(vier),
            'Kontakt.json':als_json(kontakt.run()),'Kopie.json':als_json(schreiben.run(*c)),
            'Flug.json':als_json(fl),'Flug.csv':bahn}
