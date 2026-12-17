# SPDX-License-Identifier: Apache-2.0
"""Gemeinsame Kontrollen der Uhrenverfahren, zwei unabhängige Fehlerbudgets."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from math import ceil,floor
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from lokal import kette as l
from rekonstruktion import leser as f
from last.antwort import interval, raw
def read(name):return json.loads((ROOT/name).read_bytes())
def run():
    ref=read('last/antwort.json')
    local=read('lokal/kette.json')
    full=read('rekonstruktion/leser.json')
    assert ref['summary']['zeros']==20 and ref['summary']['sign']==29
    assert full['signs_A_D']=={'++':25,'--':4,'+-':22,'-+':0}
    lo,hi=Q('44.62'),Q('46.36')
    for r in ref['paths'].values():
        a,b=map(Q,r['ratio'])
        assert lo<a<=b<hi
    table={}
    for digits in range(8,23):
        e=Q(1,2*10**digits)
        zeros=[rec['zero']for rec in ref['paths'].values()if rec['zero']]
        certainly=sum(Q(z['A_distance'][0])>8*e for z in zeros)
        overlap=sum(Q(z['A_distance'][1])<=8*e for z in zeros)
        assert certainly+overlap==20
        certified=sum(Q(z['A_distance'][0])>16*e for z in zeros)
        table[str(digits)]=dict(epsilon=str(e),overlap_up_to=interval(8*e/hi,8*e/hi),
                separate_above=interval(8*e/lo,8*e/lo),certify_above=interval(16*e/lo,16*e/lo),
                separated=certainly,overlap=overlap,guaranteed_certificates=certified)
    assert table['17']['separated']==16
    # Wiederhole die lineare Auslese an den vier neuen Geschichten.
    C={};Cf={str(d):0 for d in f.DIGITS}
    controls={};allcases=list(l.cases())
    for k,n,x,kappa,r,kr in allcases:
        truth=x[n+9]-x[n+8]
        if k.startswith('C'):
            checks={}
            for d in f.DIGITS:
                err=Q(1,2*10**d)
                t=[round(a,d) for a in x[3:n]]
                assert max(abs(a-b)for a,b in zip(x[3:n],t))+r<err
                est,g,s=f.lesen(t,err)
                assert abs(est-truth)+2*r<=err*g
                assert s=='?' or (s=='+')==(truth>0)
                checks[str(d)]=f.result(est,g,s,err)
                Cf[str(d)]+=int(s!='?')
            C[k]=checks
        else:
            v=ref['paths'][k]
            assert (Q(v['D'][0])>0)==(truth>0)
            assert full['cases'][k]['D_sign']==('+' if truth>0 else '-')
        # Für die direkt begrenzte Störung: Die Auswertungszelle um
        # die gestörte Messung liegt in der doppelt erweiterten Zelle.
        for d,h in [(12,12),(15,15),(17,15),(18,15),(19,15),(19,16),(20,15),(20,16)]:
            tag=f'{d}/{h}'
            u=controls.setdefault(tag,dict(n51=0,nC=0,error_1e_minus35=0))
            nodes=l.mask()[1]
            ts=[l.cell(x[i],r+Q(1,10**d))for i in nodes]
            w,diags=l.lesen(ts,l.cell(kappa,kr+Q(1,10**h)))
            bound=w[9]-w[8]
            assert bound.a<=truth-2*r<truth+2*r<=bound.b
            u['nC' if k.startswith('C')else 'n51']+=int(bound.a>0 or bound.b<0)
            u['error_1e_minus35']=max(u['error_1e_minus35'],ceil(10**35*(max(truth-bound.a,bound.b-truth)+2*r)))
    assert Cf['26']==4 and len(C)==4
    assert local['counts']['19/15']=={'51':51,'C':4}
    assert full['counts']['26']['?']==0
    return dict(reference_steps=table,full_C=C,full_C_counts=Cf,local_uniform=controls)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich.')
    o=run()
    dst=ROOT/'vergleich.json'
    if '--generate'in sys.argv:dst.write_text(raw(o))
    assert dst.read_bytes()==raw(o).encode()
    print(o['full_C_counts'],o['local_uniform'])
    print('PASS 55 Modellfälle, Kalibriergrenzen und unabhängige Fehler')
