# SPDX-License-Identifier: Apache-2.0
"""Fresh results are constructed in memory. No changes to stored evidence."""
import json
import grenzen, mechanik, rang, verlauf

def encode(v):
    return (json.dumps(v,ensure_ascii=False,sort_keys=True,indent=2,default=str)+'\n').encode()

def compute(old):
    src=json.loads((old/'daten/Grenzen.json').read_bytes())
    assert src['Kombinationen']==832 and src['Grundenergie']=='342/25'
    g,rows=grenzen.geometry(old)
    summary,curve=verlauf.run(rows)
    return {'Faelle.csv':rows,'Grenzen.json':encode({**g,**grenzen.limits()}),
            'Rang.json':encode(rang.run(g)), 'Variation.json':encode(mechanik.run()),
            'Belastung.json':encode(summary),'Verlauf.csv':curve}
