# SPDX-License-Identifier: Apache-2.0
"""Gleiche Zeitangaben, Vorzeichen und Fehlerschwellen."""
import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from path import Q,raw,ref,json,show,norm,diff,K
def run():
    data=json.loads((HERE/'antwort.json').read_text())
    assert data['time_error']=='1e-44'
    eps=Q(data['time_error']);a=data['results']
    assert set(ref())==set(a)
    results={}
    for k,r in a.items():
        u,v=[Q(r['delta_'+s]) for s in ('W','L4')]
        assert Q('7.45057e-9')+4*eps<u<Q('7.45058e-9')-4*eps
        assert Q('-4.48755e-9')+4*eps<v<Q('-4.48754e-9')-4*eps
        assert Q('-.602310')<Q(r['secant'])<Q('-.6023091')
        assert all(Q(t['minweight'])>Q('9.28e-8') and Q(t['mingap'])>Q('.0927') and
                   Q(t['maxforce'])<Q('9.18e-8') and Q(t['beta'])<Q('1.16e-19') and Q(t['c'])<Q('.00575')
                   for t in r['branches'].values())
    for n in (25,26):
        for kind in ('N','F','T','U','V'):
            name=kind+str(n)
            x,y=[[Q(z['t3']) for h in ('L4','W')for z in a[name+s]['branches'][h]['endpoints']]
                    for s in ('-','+')]
            d=norm(diff(x,y));split=[]
            for i in range(1,35):
                for t in x+y:assert abs(t*10**i-round(t*10**i))+eps*10**i<Q(1,2)
                if any(round(t*10**i)!=round(u*10**i) for t,u in zip(x,y)):split.append(i)
            first=split[0] if split else None
            assert first==dict(N=15,F=15,T=32,U=34,V=None)[kind]
            if kind=='V':assert Q('3e-38')<d-2*eps<d+2*eps<Q('6e-38')
            if kind=='U':assert Q('1.42e-34')<d-2*eps<d+2*eps<Q('2.08e-34')
            if kind=='T':assert Q('4.20e-33')<d-2*eps<d+2*eps<Q('5.89e-33')
            if kind in ('T','U'):
                assert d+2*eps<Q('1e-32')
            results[name]=dict(max_gap_approx=show(d),max_gap_lower_1e44=int((d-2*eps)*10**44),
                    max_gap_upper_1e44=int((d+2*eps)*10**44)+1,first_distinct_places=first,
                    distinct_places_through_34=split)
    return results
if __name__=='__main__':
    if not __debug__:raise SystemExit('Optimierung deaktivieren.')
    data=run()
    if '--generate'in sys.argv:(HERE/'vergleich.json').write_text(raw(data))
    else:assert (HERE/'vergleich.json').read_bytes()==raw(data).encode()
    print('PASS 10 Paare · vier Zeitwerte · 1 bis 34 Nachkommastellen')
