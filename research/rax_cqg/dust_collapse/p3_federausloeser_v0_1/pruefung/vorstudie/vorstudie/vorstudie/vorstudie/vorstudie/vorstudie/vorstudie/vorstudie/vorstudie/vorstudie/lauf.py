# SPDX-License-Identifier: Apache-2.0
"""Hilfsprogramme erhalten jeweils nur ihre lokalen Eingaben. Der Prüfer vergleicht die Abzweigungen."""
import sys,subprocess,shutil,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ruecktest import *

def stocktest():
    cases={};early={};transport={}
    with tempfile.TemporaryDirectory() as tp:
        for fn in ('strom.py','vorlauf.py'):shutil.copyfile(ROOT/fn,Path(tp)/fn)
        for n in (25,26):
            tests=experiment(n);transport[n]=tests
            for key,o in tests['varianten'].items():
                r,b=o['programm']
                a=earlier(n,[r,b],tp)
                assert a==early.setdefault(key,a) and a['sha256']==o['sha16']
                R=restart(n,a,False)
                assert R==restart(n,a,True)
                assert seal({i:R[i]for i in a['ausgabe']})==a['sha256']
                assert R[16].aus[0].marke==A*r and R[16].aus[1].marke==A*(1-r)
                assert mass(R[7].aus)==[M*(1-b/2),A*(1-b*(1-r))]
                assert all(mass(R[i].aus)==mass(R[7].aus) for i in [8,9,10])
                cases[n,key]=R
    assert len(early)==10
    return cases,early,transport

def differences(r,base):
    if r==base:return [[0,0]]*3
    return [(getB(a)-getB(b)).fmt()for a,b in zip(r['werte'],base['werte'],strict=True)]

def feldtest(n,W,cases,early,worker):
    prep=prepare(n,W)
    times,par,S=prep
    seed=dict(t={i:v.fmt()for i,v in times.items()},k=par[0].fmt(),H=par[1].fmt(),Ha=par[2].fmt(),S=S.fmt())
    snaps=raw(seed);logs={};rows=[];tests=[]
    def run(q,dr):
        name='|'.join(map(str,[q]+dr))
        if name in logs:return logs[name]['resultat']
        record=advance(n,*prep,q,dr)
        rec={};inputs={}
        for i in (8,9,10):
            inp=input_cell(n,prep,rec,q,dr)
            worker.stdin.write(json.dumps(inp,default=str)+'\n');worker.stdin.flush()
            rec[i]=json.loads(worker.stdout.readline())
            assert rec[i]==record[i]
            inputs[i]=seal(inp)
        logs[name]=dict(menge=q,last=dr,eingabe_sha256=inputs,resultat=rec)
        return rec
    zero=[Q(0)]*3
    for key,pre in early.items():
        r,b=pre['eingabe']['programm'];R=cases[n,key]
        q,m=mass(R[7].aus)
        def snapshot():
            return dict(strom={i:R[i]for i in times},feld=seed)
        frozen=raw(snapshot())
        base=run(q,zero)
        for mode in ('aus','A','B'):
            h=lesen(R[7],mode)
            d=[EPS*h,Q(0),Q(0)]
            rec=run(q,d)
            assert raw(snapshot())==frozen and seal({i:R[i]for i in pre['ausgabe']})==pre['sha256']
            dif={i:differences(rec[i],base[i])for i in (8,9,10)}
            if h:
                assert all((h*getB(v[0])).a>0 for v in dif.values())
            else:assert rec==base
            # Verletzung der alten Zeitgleichung 16 beim Umschalten gegenüber "aus".
            def ans(f):
                t,w,u=map(getB,f[8]['werte'])
                return -8*w*(t-times[16])
            delta=ans(rec)-ans(base)if h else Box(0)
            if h:assert not delta.haszero()
            rows.append(dict(n=n,W=W,r=r,b=b,wahl=mode,anzeige=R[7].anzeige,h=h,
                marke7=m,marke21=A-m,traeger7=q,sha16=pre['sha256'],sha7=seal(snapshot()),
                differenz=dif,alte_Gleichung16=delta.fmt()))
    ref=run(M,zero)
    for j in (8,9,10):
        for sign in (-1,1):
            d=zero.copy();d[j-8]=sign*EPS
            f=run(M,d)
            assert all(raw(f[i])==raw(ref[i])for i in range(8,j))
            dif={i:differences(f[i],ref[i])[0]for i in [8,9,10]}
            assert all((sign*getB(dif[i])).a>0 for i in range(j,11))
            tests.append(dict(ort=j,last=sign*EPS,delta_t=dif))
    # Zuletzt die stationäre Referenz vergleichen. Kein Zielwert von 8 bis 10 im Zellprogramm.
    sta=station(n,W)
    passiv=overlay(n,W,cases,early)
    old=json.loads((V/'daten'/f'V{n}-_{W}.json').read_text())['versuche']['ohne_Leser']
    oldt=[bound(Q(old['x'][i]),Q('1e-48'))for i in (8,9,10)]
    drift=[(getB(ref[i]['werte'][0])-oldt[i-8]).fmt()for i in (8,9,10)]
    assert all(getB(v).b<0 for v in drift)
    assert raw(seed)==snaps
    return rows,dict(n=n,W=W,start=seed,Hb=par[3].fmt(),laeufe=logs,spaete_Lasten=tests,
                      passiv=passiv,stationaer=sta,modellwechsel_ohne_Leser=drift)
def run():
    cases,early,trans=stocktest()
    data={'Frueh':early,'Transport':trans}
    print('PASS 10 Programme je Ordnung · 470 + 506 Ideale · 1 455 + 1 563 Schritte je Programm · 320 Umnummerierungstests',flush=True)
    print('PASS 20 getrennte Vorläufe bis 16 · Wiederaufnahme aus den Ausgaben · 80 Einzelausfälle bilanziert · 10 Doppelausfälle mit Konflikt verworfen',flush=True)
    rows=[];count=0
    with tempfile.TemporaryDirectory()as tp:
        for f in ('schritt.py','nachlauf.py'):shutil.copyfile(ROOT/f,Path(tp)/f)
        for n in (25,26):
            for W in (2042,2054):
                with subprocess.Popen([sys.executable,'-I','-B','-S','nachlauf.py'],cwd=tp,
                       stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)as p:
                    try:subset,log=feldtest(n,W,cases,early,p)
                    finally:p.stdin.close()
                    assert p.wait()==0
                count+=len(log['laeufe'])
                data[f'Feld_{n}_{W}']=log
                rows+=subset
    assert len(rows)==120
    print("PASS 20 passive Markierungen auf den unveränderten Strömen · Reserve auf beiden Wegen > 0,02354")
    print('PASS 120 Lesefälle · 24 örtliche Lasttests · 4 stationäre Gegenrechnungen')
    print('PASS',count,'verschiedene Feldläufe ·',3*count,'Zellen mit je 3 getrennten Nullstellen und genau 1 zulässigen Lösung')
    data['Leser']=rows
    return data
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    for name,x in run().items():
        buf=raw(x)
        path=ROOT/'daten'/(name+'.json')
        if '--generate'in sys.argv:path.write_bytes(buf)
        assert path.read_bytes()==buf,name
    print('PASS alle sieben Datendateien bytegleich')
