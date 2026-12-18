# SPDX-License-Identifier: Apache-2.0
"""Endliche Reichweite. Keine Rücksetzung zwischen den Kontakten."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rechnung import *
def horizon(live,spans):
    # Die untere Vergleichsfolge wird nur bis zur ersten Schranke berechnet.
    z=(1+f.beta)*live/(1-2*f.K*live)
    trial=[]
    for dt in spans:
        y=z+dt
        trial.append(y)
        if y.a>=16*B:break
        assert y.b<16*B and y.a>0
        z=y/(1-2*f.K*y)
    assert trial[-1].a>16*B
    return trial
def run():
    m=num(128).sqrt()
    assert h.bit(f.K)==h.bit(num('1/32')) and h.bit(f.beta)==h.bit(num('1/16'))
    global_bound=horizon(3/(2*m),[3/m]*12)
    assert len(global_bound)==12
    span={};reads={};caps={}
    for name,p in {**setup(),**extra()}.items():
        H=read(p['H'])
        seq,rows,r,z=weiter(p,Band,False)
        assert len(z)==8 and z[7]['Sperre']
        assert all(k.b<0 for k in z[7]['Danach'])
        assert all(x['Fehler'].norm()<B//50 for x in z[:6])
        if name=='Z':
            assert z[6]['Fehler'].a>B//50
            cert=universal(seq[:-1],H)
            assert cert['Fehlergrenze'].a>num('.02005').b
        else:assert z[6]['Fehler'].norm()<B//50
        assert z[7]['Reserve'].a>58*B
        T=projected(seq)
        R=f.release(ONE,H,ZERO)[0]
        # Für Kontakt 8 hängt die aktive Beladungsdauer nicht vom Beginn
        # des anschliessenden freien Rücklaufs ab. S0 ist die effektive Zeit.
        low=horizon(r[0]['S0'],[x+R for x,q in T])
        assert len(low)==10
        caps[name]=low
        span[name]=z
        u,rr,out,zz=weiter(p,ZERO,False)
        assert zz[-1]['Sperre']
        for a,b in zip(z,zz,strict=True):
            v.m.contains(a['S'],b['S'])
            if not a.get('Sperre'):v.m.contains(a['Fehler'],b['Fehler'])
        numerik.pruefe(u[:-1],out,H,ZERO)
        reads[name]=reading(rr[:-1],out)
        for j,report in enumerate(reads[name]['Test'][1:]):
            assert (report['Fehler'].a>B//50)==(name=='Z' and j==6)
        # Übereinstimmung zweier verschiedener X-Löser.
        ref=extend(p,(Band,)*4,0,ZERO)
        f.meet(span[name][0]['Fehler'],ref[-1]['FehlerX'])
        for a,b in zip(rows[3]['x'],ref[1][3]['x'],strict=True):f.meet(read(a),read(b))
    save('Reichweite.json',span)
    save('Reichweite_Anzeigen.json',reads)
    save('Zeigergrenze.json',dict(Alle=global_bound,Einzeln=caps,Z=cert))
    print('PASS 15 Ketten, Zeitband durch X6, 14 bis X7, beide Winkelpaare an X8 gesperrt')
    print('PASS absolute Schranke',len(global_bound),'Folgekontakte, Z an X7 über 2,005 %')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()
