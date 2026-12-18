# SPDX-License-Identifier: Apache-2.0
"""Zwölf zusätzliche, vor ihrer Rechnung festgehaltene lokale Präparationen."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from messreihe import *
def run():
    config=plan('Uebertragung.json','Uebertragung.sha256')
    v=alt.v
    times,_=v.early(config['W'])
    n,e=config['Winkelnenner'],config['Radnenner']
    assert (n,e)==(128,16384)
    out={};obs={}
    for k in config['k']:
        for mult in config['m']:
            for u in config['U']:
                p=v.state(times,num(k),num(mult)*k,num(u))
                tag=f'{k} | {mult} | {u}'
                seq,d,H=runfield(p,Band,17)
                oldrec,_=clock(seq[:3],H,32,8192)
                rec,st=clock(seq,H,n,e)
                assert not st and len(rec)==20
                result=attest(seq,d,H,rec,n,e,safe_old(d,oldrec))
                seq0,d0,H0=runfield(p,ZERO,17)
                rec0,st0=clock(seq0,H0,n,e)
                assert not st0 and len(rec0)==20
                for a,b in zip(rec,rec0,strict=True):m.contains(a['S'],b['S'])
                pruefe(seq0,rec0,H0,ONE/n,ONE/e)
                obs[tag]=readpoint(seq0,d0,rec0,n,e,tag,result)
                out[tag]=dict(k=k,m=mult,U=u,Feld=d,Reihe=result)
                prefix=next((r['Ort']for r in result['Test']if 'Anzeige'not in r or r['Anzeige'].norm()>B//50),'bis X17')
                print(tag,prefix,'X14',100*result['Test'][14]['Anzeige']if 'Anzeige'in result['Test'][14]else result['Offen'],flush=True)
    assert len(out)==12
    write('Transfer',out);write('Transfer_Signale',obs)
    print('PASS 12 Anschlussfälle und unabhängige numerische Kontrolle bei Nulllast')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()
