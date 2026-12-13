"""Model-independent coefficient bound for fork/chain and the exact percolation maximum."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
from hashlib import sha256
import json,sys

ROOT=Path(__file__).resolve().parent

def coeff(r,m,i):
    return comb(r-m,i-m) if m<=i<=r else 0

def pair(r1,m1,r2,m2,i,j):
    a=coeff(r1,m1,i)*coeff(r2,m2,j)
    if i!=j:
        a+=coeff(r1,m1,j)*coeff(r2,m2,i)
    return a

def run():
    source=json.loads((ROOT/'Pruefregister.json').read_bytes())
    top=Q(0); best=[]; terms=0
    for i,j in combinations_with_replacement(range(32),2):
        a=pair(20,4,22,2,i,j)
        b=pair(21,1,31,0,i,j)
        assert b or not a
        if not b:
            continue
        terms+=1
        ratio=Q(a,b)
        if ratio>top:
            top=ratio;best=[]
        if ratio==top:
            best.append([i,j])
    # The unique maximizing monomial is diagonal. Let t_10 grow and keep
    # every other t_i=1; the ratio tends to the leading coefficient ratio.
    assert best==[[10,10]]
    assert Q(pair(20,4,22,2,10,10),pair(21,1,31,0,10,10))==top
    # t_0=1 forces a positive, strictly lower term when t_10>0.
    assert pair(20,4,22,2,0,10)==0 and pair(21,1,31,0,0,10)>0
    def along_ray(r,m,L):
        return sum(coeff(r,m,i)*(L if i==10 else 1) for i in range(r+1))
    checks={}
    for L in (1,10**6,10**12):
        ratio=Q(along_ray(20,4,L)*along_ray(22,2,L),along_ray(21,1,L)*along_ray(31,0,L))
        assert 0<ratio<top
        checks[str(L)]=str(ratio)
    percol=Q(2**10,3**15)
    for code in source['ergebnis'].values():
        for marking in ['markiert','unmarkiert']:
            groups=code['faelle']
            for label,y in groups['25'][marking]['gewichte'].items():
                ratio=Q(groups['26'][marking]['gewichte'][label]['mit_Stopp'])/Q(y['mit_Stopp'])
                assert ratio<=top
                if label.startswith('p='):
                    p=Q(label[2:])
                    assert ratio==p**5*(1-p)**10<=percol
                    if p==Q(1,3):
                        assert ratio==percol
    return dict(kontrollierte_monompaare=528,monompaare_mit_positivem_nenner=terms,
                schrankennachweis=str(top),maximale_indexpaare=best,
                supremumsfamilie_t10=checks,
                perkolation_scharfes_maximum=str(percol),perkolation_maximum_bei='1/3')

if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--erzeugen']):
        raise SystemExit('Ohne -O, optional --erzeugen.')
    for line in (ROOT/'QUOTIENTENPLAN.sha256').read_text().splitlines():
        h,p=line.split(maxsplit=1)
        assert sha256((ROOT/p).read_bytes()).hexdigest()==h
    out=run()
    data=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode()
    path=ROOT/'Quotientenregister.json'
    if sys.argv[1:]:
        path.write_bytes(data)
    else:
        assert data==path.read_bytes()
    print(out)
