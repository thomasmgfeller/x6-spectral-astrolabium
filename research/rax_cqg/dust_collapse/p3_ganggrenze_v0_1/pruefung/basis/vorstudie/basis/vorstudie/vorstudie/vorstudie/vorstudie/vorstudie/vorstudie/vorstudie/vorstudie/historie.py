# SPDX-License-Identifier: Apache-2.0
"""Aus den Eingaben von #553 jedes Präfix rekonstruieren und am ursprünglichen Siegel prüfen."""
import sys,itertools,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE/'vorstudie'
V=ROOT/'vorstudie'
sys.path[:0]=[str(HERE),str(ROOT),str(ROOT/'kern'),str(V)]
from speicher import *
import aufbau as a
from hashlib import sha256
assert a.I is I
def load(p):return json.loads(p.read_bytes())
PLAN=load(ROOT/'Plan.json')
L=dict(zip('-0+',PLAN['Lasten'],strict=True))
MODES=load(V/'Plan.json')['Verfahren']
TAGS=sorted(load(V/'daten/Praefixe.json'))
WORDS=[''.join(y) for y in itertools.product(L,repeat=3)]
KEYS=[''.join(y) for i in (1,2,3)for y in itertools.product(L,repeat=i)]
def stripped(row):return {k:row[k] for k in ('F','T','U','V','s','parent')}
def cases():
    seals=load(V/'daten/Praefixe.json')
    tables=load(V/'daten/Koeffizienten.json')
    src=load(a.OLD/'daten/Eingaben.json')
    assert len(src)==8 and len(MODES)==7 and len(WORDS)==27
    for tag in TAGS:
        s=src[tag];m=dict(start=s['start'],endkraft=s['endkraft'])
        h=read(m['start']['H'])
        for mode in MODES:
            base=a.init(int(tag[:2]),m)
            states={'':(base,{'t':{},'u':{}},[])}
            result={}
            for key in KEYS:
                old,carr,seq=states[key[:-1]]
                i=len(key)-1;lab=str(i+8)
                cmd=dict(id=lab,L=L[key[-1]])
                if mode in ['Quelle','Bilanz']:
                    rec=a.evaluate(m,mode,seq,cmd['L'])
                    seq=seq+[rec];cmd['x']=rec['x']
                elif mode=='Eingang':
                    cmd['last']=m['endkraft']if i==2 else [0,0]
                else:
                    p=tables[tag][mode[:-1]][i]
                    if mode[-1]=='1':p=dict(p,paar=[[[0,0],[0,0]]for _ in p['paar']])
                    cmd['poly']=p
                row,nxt,stock=a.transition(old,cmd,carr)
                assert a.seal([row,nxt,stock])==seals[tag][mode][key]
                states[key]=(nxt,stock,seq)
                result[key]=(row,nxt,stock)
            yield tag,mode,h,result
