# SPDX-License-Identifier: Apache-2.0
"""Nachträgliche Kontrolle. Dieselbe Anfangslage, an 10 die Endkraft abschalten."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from schranke import *

def extra():
    tests,_=data()
    out={}
    for tag,split,lower,upper in [('25_2048','1.265846e-6','.0315','.03152'),('26_2048','1.2561e-6','.03165','.03167')]:
        p,e=tests[tag]; H=read(p['H']); proof={}
        point=num(split)
        prefix={}
        for kind,end in [('an',e),('aus',ZERO)]:
            x,y=witness(p,end)
            cert=exclusion(y,x,(1+num(lower)+num('1e-8'))*y['d']/x['d'],point,kind=='an')
            record={}
            for key,loads in [('000',('0',)*3),('***',(Band,)*3)]:
                seq,rows=commit(p,loads,end)
                primary=run(seq,H)
                mark=h.a.seal(enc([rows[:2],primary[:2]],72))
                assert prefix.setdefault(key,mark)==mark
                base=summary(seq,primary,ONE)
                opt=summary(seq,run(seq,H,point),ONE)
                assert opt['relativ'].norm()<num(upper).a
                assert base['relativ'].norm()<B//50 if kind=='an'else base['relativ'].a>B//50
                v=dict(Praefix=mark,Fehler=base['relativ'],Vergleich=opt['relativ'],d10=base['d10'],S10=base['S'][2])
                if key=='000':
                    independent(rows,H,primary)
                    r=masked(rows,primary,key,ONE)
                    m.contains(r['relativ'],v['Fehler'])
                    v['Ablesung']=r['relativ']
                record[key]=v
            proof[kind]=dict(Endkraft=end,Beleg=cert,Test=record)
        print('PASS',tag,100*proof['aus']['Test']['***']['Fehler'],'% ohne Endkraft. Minimax in %',100*num(lower),100*num(upper))
        out[tag]=dict(Test=proof,Trennwert=point,Untergrenze=num(lower),Obergrenze=num(upper))
    put('Randwechsel.json',out)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    extra()
