# SPDX-License-Identifier: Apache-2.0
"""Mechanische Geberprobe. Das Programm legt nur die freien Winkelwege fest."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from versuch import *
import rad
def run():
    dirs=load(ROOT/'Zusatz.json')['FreieWinkel']
    assert hashlib.sha256((ROOT/'Zusatz.json').read_bytes()).hexdigest()==(ROOT/'Zusatz.sha256').read_text().split()[0]
    registered=load(h.ROOT/'daten/Raster.json')
    out={};mx=ZERO
    for tag,mode,H,series in h.cases():
        for word in h.WORDS:
            states=[series[word[:j]]for j in (1,2,3)]
            times=[read(z[0]['x'][0])for z in states]
            ids=[h.a.seal(list(z)) for z in states]
            v=speed({'t'+k:read(z)for k,z in states[0][2]['t'].items()})
            P={};heat=ZERO
            for i,(row,_,_) in enumerate(states):
                j,C=h.request(h.stripped(row),H,str(i+8))
                j['t*']=num(h.L[word[i]])
                e=energy(P);f=energy(add(P,j));mid=energy(add(P,h.mul(j,ONE/2)))
                assert (f-read(registered[tag][mode][word[:i+1]]['E'])).zero()
                pre=64-e-heat;post=64-f-heat-C
                # Echte Vorwärtsformeln der kinetischen und elastischen Energien bei u=0,1/2,1.
                V=[pre,pre-C/4,pre-C,64-heat-C-mid,post,post+45*C/64,post+15*C/16]
                q=[(2*z).sqrt()for z in V]
                P=add(P,j);heat+=C/16
                if not i:continue
                step=['8-9','9-10'][i-1]
                dt=times[i]-times[i-1]
                omega=v[i-1]
                active=h.total(arc(q[ix],q[ix+2],w2) for ix,w2 in zip([0,2,4],[2*C,2*energy(j),15*C/8]))
                base=dict(Lauf=tag+'/'+mode+'/'+word[:2],Weg=step,Start=ids[i-1],Ende=ids[i],Feld=ticks(dt))
                assert rad.measure(dict(base,Rad=None,Frei=None))is None
                for a,b in dirs:
                    # Mechanik zuerst. Keine vorgegebene Umrechnung und keine spätere Uhr.
                    duration=active+a/q[0]+b/q[6]
                    phase=duration*omega
                    rate=dt/duration
                    wheel=dict(base,Rad=list(map(ticks,q)),Frei=[a*N,b*N])
                    sense=dict(base,Paar=list(map(int,PAIRS[i-1])),Impuls=ticks(omega),Phase=ticks(phase))
                    z=rad.measure(wheel)
                    assert z.a<=rate.a<=rate.b<=z.b
                    normal=asI(leser.read(sense,i-1))
                    assert normal.a<=rate.a and normal.b>=rate.b
                    biased=asI(leser.read(dict(sense,Impuls=ticks(omega*num('1.01'))),i-1))
                    assert biased.a>z.b
                    rel=z/rate-1
                    mx=I(0,max(mx.b,rel.norm()))
                    key=step+'/'+str(a)+'-'+str(b)
                    out.setdefault(key,[]).append(z)
                    if (tag,mode,word,i,a,b)==('26_2042','Quelle','000',1,1,2):
                        write('RadSimulation',wheel)
                        write('RadVergleich',dict(Paar=sense,RadErgebnis=z.pack(24),PaarErgebnis=normal.pack(24),MitFehler=biased.pack(24)))
    print('PASS',sum(map(len,out.values())),'mechanische Radproben samt Fehlerkontrolle, grösste relative Fehlerschranke',mx.b/B)
    assert len(out)==10 and all(len(x)==1512 for x in out.values())and mx.b<B//1000000
    write('Radtest',dict(Spannen={k:span(v).pack(24)for k,v in out.items()},RelativeGrenze=mx.pack(24)[1],Proben=15120))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    run()
