# SPDX-License-Identifier: Apache-2.0
"""Deterministische Erzeugung der acht Belegdateien."""
import json
import ausgleich, garantie, drift, lastfolge, scherung, zeitreihe

def compute():
    out={}
    for modul in (garantie,drift,ausgleich,scherung,lastfolge,zeitreihe):
        name=modul.__name__.capitalize()
        r=modul.run()
        if isinstance(r,tuple):
            r,csv=r
            out[name+'.csv']=csv
        out[name+'.json']=(json.dumps(r,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
        print('PASS |',name,flush=True)
    return out
