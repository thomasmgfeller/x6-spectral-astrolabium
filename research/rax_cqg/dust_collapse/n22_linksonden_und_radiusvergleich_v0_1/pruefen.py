"""Reproduziert die vier Register und vergleicht die beiden geometrischen Rechnungen."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent

def verify():
    for name in ('SHA256SUMS','Pruefplan.sha256','Ergaenzungsplan.sha256'):
        for line in (ROOT/name).read_text().splitlines():
            digest,path=line.split('  ',1)
            assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,path
    for path,source in json.loads((ROOT/'Herkunft.json').read_bytes())['files'].items():
        assert hashlib.sha256((ROOT/'eingaben'/path).read_bytes()).hexdigest()==source['sha256']
    results=[]
    for script,result in [('linktest.py','Linkvergleich.json'),('uhrtest.py','Uhrvergleich.json'),
                          ('sondenpruefung.py','Sondennachweis.json'),('neufeldtest.py','Neufeldnachweis.json')]:
        raw=subprocess.check_output([sys.executable,'-B',str(ROOT/script)],cwd=ROOT)
        assert raw==(ROOT/result).read_bytes(),result
        results.append(json.loads(raw))
        print('PASS',result)
    base,window,local,refit=results
    for row in base['rows']:
        other=window['preparations'][row['preparation']]['absolute'][row['clock']]['reading']
        assert other['straddling_links']==len(row['links'])
        assert other['p_minus']==[s['negative_X_probability'] for s in row['spheres']]
        assert other['different_links']==row['different_bits']
    assert window['common_separating_cells']==list(range(20,24))
    for p,r in window['preparations'].items():
        for i in window['common_separating_cells']:
            cell=r['cells'][i]
            assert cell['outside']==[2,4] and cell['straddling_links']==8
            assert cell['different_links']==[[17,21],[20,21]]
        for case in local['preparations'][p]:
            assert F(case['old_D21_change'][1])<0
            assert F(case['causal_and_clock_check']['G22'][1])<0
        assert refit[p]['index']==1339 and refit[p]['replayed']=={'Moment-Endbox':1}
    # Exakte X-Messung: Re(rho_01) entscheidet; der Z-Impuls multipliziert sie mit (-1)^b.
    for n,count in ((6,0),(6,2),(8,2),(8,4),(1,0),(1,1)):
        for coherence in (F(0),F(1,2)):
            pminus=sum(F(1,2)-coherence*(-1 if i<count else 1) for i in range(n))/n
            assert pminus==(F(count,n) if coherence else F(1,2))
    assert base['physical_P3']=={'count':60,'status':'NOT_RUN'}
    print('PASS Zweitrechnung, kohärente und dephasierte Kontrolle; physische Pilotradien und P3 NOT_RUN.')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Python ohne -O starten.')
    verify()
