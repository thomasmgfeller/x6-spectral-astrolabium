# SPDX-License-Identifier: Apache-2.0
"""Zusatzversuch. Ein Wechsel nach der Eichung, ohne Rücksetzung."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from winkeltest import *
assert hashlib.sha256((D/'Zusatz.json').read_bytes()).hexdigest()==(D/'Zusatz.sha256').read_text().split()[0]
goals=load(D/'Zusatz.json')['Ziele']
main=load(D/'daten/Vergleich.json')
assert goals==[24,30]
def go(t):
    ref=main[t]['Regel-32768']
    s,g,H=runfield(cases[t],Band,30)
    prefix=[(f.initial(),128)]
    base=[]
    for i,(_,j,C) in enumerate(s):
        start,n=prefix[-1]
        eta=ONE/32768
        state=advance(start,j,C,H,ONE/n,eta)
        z=state['records'][-1]
        a=check(z,i,n,prefix[-1][1] if not i else prefix[-2][1],eta)
        if i==1:
            rate=(g[1]+2*FEHL)/a['A']
            assert rate.pack(24)==ref['Gang']
        if i>=2:
            err=rate*a['B']/(g[i]+2*FEHL)-1
            assert err.pack(24)==ref['Kontakte'][i]['Anzeige'] and n==ref['Kontakte'][i]['N']
            base.append(err)
        if i<32:prefix.append((state,n*branch(z,i)[0]))
    out=[]
    for b in range(1,31):
        state,n=prefix[b+2]
        prev=prefix[b+1][1]
        errs=base[:b]
        ns=[v[1]for v in prefix[:b+2]]
        for i in range(b+2,33):
            _,j,C=s[i]
            eta=ONE/65536
            state=advance(state,j,C,H,ONE/n,eta)
            assert 'Sperre' not in state
            z=state['records'][-1]
            a=check(z,i,n,prev,eta)
            assert a['Positiv'] and z['S'].b<B//2 and min(x.a for x in z['O'])>0
            for v,x,y in zip(z['Vorher'],z['J'],state['records'][-2]['J'],strict=True):
                f.meet(n*x-prev*y,v*z['S'])
            err=rate*a['B']/(g[i]+2*FEHL)-1
            m.contains(err,g[1]*z['S']/(state['records'][1]['S']*g[i])-1)
            errs.append(err)
            ns.append(n)
            if i<32:prev,n=n,n*branch(z,i)[0]
        assert len(errs)==31 and len(ns)==33
        assert all(x.a>0 for x in errs)
        out.append(dict(Ab=b,N=ns,Fehler=errs))
    return t,out

def summarize(runs):
    report={}
    for goal in goals:
        values=[]
        for b in range(1,goal+1):
            allvals={key:seq[b-1]['Fehler'][:goal+1] for key,seq in runs.items()}
            upper,key,index=max((v.b,k,i)for k,vals in allvals.items()for i,v in enumerate(vals))
            ok=sum(max(x.b for x in vv)<=B//50 for vv in allvals.values())
            bad=sum(max(x.a for x in vv)>B//50 for vv in allvals.values())
            values.append(dict(Ab=b,ImBand=ok,Ausserhalb=bad,Offen=len(runs)-ok-bad,MaxFall=key,Ort=contact(index+2),Maximum=allvals[key][index]))
        latest=max(v['Ab']for v in values if v['ImBand']==len(runs))
        report[str(goal)]=dict(Spaetester=latest,Vergleich=values)
        print('Ziel',goal,latest,values[latest-1:latest+1],flush=True)
    return report

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    from concurrent.futures import ProcessPoolExecutor
    jobs=int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 4
    with ProcessPoolExecutor(jobs) as pool:rr=dict(pool.map(go,cases))
    result=summarize(rr)
    save('Eingriffe',rr)
    save('Zeitpunkt',result)
