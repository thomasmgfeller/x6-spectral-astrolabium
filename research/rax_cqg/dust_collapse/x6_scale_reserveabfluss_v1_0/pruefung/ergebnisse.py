# SPDX-License-Identifier: Apache-2.0
"""Belegdateien aus den Rechnungen, keine archivspezifischen Pfade."""
import json,importlib

def compute(names=('drehkontakt','laufkontakt','budget','ketten','laufketten','verlauf','gegenprobe')):
    out={}
    for name in names:
        r=importlib.import_module(name).run()
        title=name.capitalize()
        if isinstance(r,tuple):
            r,csv=r
            out[title+'.csv']=csv
        out[title+'.json']=(json.dumps(r,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
        print('PASS |',title,flush=True)
    return out
