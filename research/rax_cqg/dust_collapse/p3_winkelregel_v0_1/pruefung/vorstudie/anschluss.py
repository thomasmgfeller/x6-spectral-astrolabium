# SPDX-License-Identifier: Apache-2.0
"""Anschlussversuch, Zeitpunkt des Eingriffs, lokaler Zeigerbeweis."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from reihen import *
from gegenlauf import _simulate,_mid
from math import isfinite
from zeuge import zeuge

for name in ['Fortsetzung','Zusatz']:
    assert hashlib.sha256((ROOT/(name+'.json')).read_bytes()).hexdigest()==(ROOT/(name+'.sha256')).read_text().split()[0]
extent=load(ROOT/'Fortsetzung.json')['Grenze']

def independent(s,H,n,e,rec,cut):
    # Die unabhängige Quadratur von #563, mit erweitertem Vergleich
    # einschliesslich des Vorzeichens des letzten, verbotenen Stosses.
    contacts=[({k:_mid(a) for k,a in j.items()},_mid(C)) for _,j,C in s[:len(rec)+1]]
    for mesh in (128,256):
        pts=_simulate(contacts,_mid(H),1/n,1/e,mesh)
        for r,p in zip(rec,pts[:-1],strict=True):
            expected=(r['q'],*r['Y'],*r['O'],r['S'],r['C']+r['D'],r['M'],r['Nachlauf'])
            assert all(isfinite(b) and abs(_mid(a)-b)<1e-8 for a,b in zip(expected,p,strict=True))
        # Nur hypothetische Differenzgeschwindigkeiten, keine Fortsetzung.
        assert all(b<0 and abs(_mid(a)-b)<1e-8 for a,b in zip(cut['Danach'],pts[-1][3:5],strict=True))

def before(r,i):
    # P hat Faktor 32, J_9 bis J_i haben Faktor -2,
    # J_i ein zweites Mal als Mindestimpuls am Nachfolger.
    return [o-2*j+FEHL*(32+2*i+2) for o,j in zip(r['O'],r['J'],strict=True)]

def norm_check(s,H,ref):
    assert 0<H.a<=H.b<=500*B
    result=[]
    for (_,j,C),a in zip(s[1:20],ref,strict=True):
        assert j['t*'].norm()<=B//10**6
        w=2*old.energy(j)
        assert w.b<=(8*H*C+num('1e-12')).a
        lo=(I(a['Mitte'][0]*10**48,a['Mitte'][1]*10**48)-num('1e-12'))/4000
        assert 0<lo.a<=C.a and C.b<=a['C'][1]*10**48
        result.append(I(lo.a,lo.a))
    return result

def switching(s,d,H,tag,ref):
    default=ref['16384']
    rate=I(*(x*10**48 for x in default['Gang']))
    results=[]
    for start in range(1,16):
        z=f.initial()
        for i,(_,j,C) in enumerate(s[:16]):
            z=advance(z,j,C,H,ONE/128,ONE/(32768 if i>=start else 16384))
        rec=z['records'];prefix=0;peak=0
        for i,r in enumerate(rec[1:],1):
            a=proof(r,i,ONE/128,ONE/(32768 if i>=start else 16384))
            assert a['Positiv']
            if i==1:
                g=(d[1]+2*FEHL)/a['A']
                if start>1:assert g.pack(24)==default['Gang']
            else:
                show=g*a['B']/(d[i]+2*FEHL)-1
                fixed=rate*a['B']/(d[i]+2*FEHL)-1
                if i<start:assert show.pack(24)==default['Kontakte'][i-1]['Anzeige']
                if i<15:
                    prefix=max(prefix,show.norm())
                    assert fixed.norm()<=B//50
                peak=max(peak,show.norm())
        assert prefix<=B//50
        results.append(dict(Ab=contact(start),Anzeige=show,Fest=fixed,Maximum=I(peak,peak)))
    assert results[0]['Anzeige'].pack(24)==ref['32768']['Kontakte'][14]['Anzeige']
    return results

def run(tag):
    base=source[tag]
    ref=base['Versuch']
    s,d,H=runfield(cases[tag],Band,extent)
    s0,d0,H0=runfield(cases[tag],ZERO,extent)
    proof_rows={};signals={}
    for e in (32768,65536):
        rr,cut=clock(s,H,128,e)
        r0,c0=clock(s0,H0,128,e)
        assert len(rr)==len(r0) and len(rr)>=21 and cut and c0
        assert all(v.b<0 for v in cut['Danach'])
        independent(s0,H0,128,e,r0,c0)
        frozen=evaluate(s,d,clock(s[:2],H,128,16384)[0],128,16384)[0]
        g,cert=evaluate(s,d,rr,128,e,frozen)
        assert enc(cert[:19],24)==ref[str(e)]['Kontakte']
        raw=measure(s0,d0,r0,128,e,tag,cert)
        assert all(a['Positiv'] for a in cert)
        # Die Vorhersage erhält allein die bis dahin sichtbaren Winkel.
        tests=[]
        for i in range(19,len(rr)):
            now=before(rr[i],i)
            data=raw['Messung']
            p=readout.forecast(data[0]['tempo'],[x['winkel']for x in data[1:i+1]])
            for a,b in zip(now,p,strict=True):m.contains(a,b)
            if i<len(rr)-1:assert all(v.a>0 for v in now)
            else:
                assert all(0<v.a for v in rr[i]['O'])
                assert all(v.b<0 for v in now)
                # Punktweise Identität. Die Lastintervalle zweier Werte dürfen sich überschneiden.
                for v,u,o,j in zip(cut['Danach'],now,rr[i]['O'],rr[i]['J'],strict=True):
                    loss=o*cut['S']/64
                    assert loss.a>0 and v.b<u.b
                    f.meet(v,o-2*j-loss)
            tests.append(dict(Ort=contact(i),Grenze=now,Abgelesen=p))
        out=cert[19]
        assert out['Ort']=='X18' and out['Anzeige'].norm()<=B//50
        assert all(t['Anzeige'].norm()<=B//50 for t in cert[1:])
        proof_rows[str(e)]=dict(Rest=cert[19:],Zeiger=tests,Letzte_Omega=rr[-1]['O'],Versuch=cut['Danach'],Sperre=contact(len(rr)),
                               Davor=cut['Davor'],Reserve=cut['Reserve'])
        signals[str(e)]=dict(Messung=raw['Messung'][20:],Lesung=raw['Lesung'][19:],Ziele=raw['Ziele'][18:])
    sw=None
    if base['Einzelwechsel']:
        sw=switching(s,d,H,tag,ref)
        assert sw[-1]['Anzeige'].pack(24)==base['Einzelwechsel']['Anzeige']
    return tag,dict(Verlauf=proof_rows,Wechsel=sw,Material=norm_check(s,H,ref['131072']['Kontakte']),H=H,Signale=signals)

source=load(ROOT/'daten/Reihen.json')
if __name__=='__main__':
    assert __debug__
    from concurrent.futures import ProcessPoolExecutor
    jobs=int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs' in sys.argv else 4
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        a=dict(pool.map(run,cases))
    write('Anschluss',a)
    t=load(ROOT/'daten/Signale.json')['116_17/4']['131072']['Messung'][3]
    assert t['n']==11
    z=zeuge(t['rad'])
    write('Lokale_Grenze',dict(Fall='116_17/4',Ort='X1',Rad=t['rad'],Zeuge=z))
    print('PASS Anschluss, 78 Folgen, 30 Wechsel, 741 Materialgrenzen, lokale Gegenfamilie')
