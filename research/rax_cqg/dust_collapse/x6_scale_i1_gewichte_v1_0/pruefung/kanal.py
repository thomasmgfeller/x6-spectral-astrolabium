# SPDX-License-Identifier: Apache-2.0
"""Informationsgehalt des einzelnen Ausgangs nach 15. Alle Rechnungen exakt."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from empfaenger import Q,TAFEL,signal,antwort

def port(typ,d,s):
    mu,delta=signal(typ,d)
    return mu-s*delta

def dekodiere(typ,p,s=None):
    """Alle verträglichen d und Vorzeichen bei L, B."""
    if typ not in ('L','B'):raise ValueError('Keine affine Inversion für U')
    l,r=[Q(v)/10**6 for v in TAFEL['regeln'][typ]['D']]
    for sig in (-1,1):
        if s is not None and sig!=s:continue
        a,b=[port(typ,d,sig) for d in (l,r)]
        assert a!=b
        d=l+(r-l)*(p-a)/(b-a)
        if l<=d<=r:
            assert port(typ,d,sig)==p
            yield sig,d

if __name__=='__main__':
    for t in ('L','B','U'):
        l,r=[Q(v)/10**6 for v in TAFEL['regeln'][t]['D']]
        intervals={}
        for s in (-1,1):
            a,b=sorted([port(t,d,s) for d in (l,r)])
            intervals[s]=(a,b)
            print(t,s,'P(2->15)',a,b)
            if t=='U':
                assert a==b
                left,right=antwort(t,l,a),antwort(t,r,b)
                assert left[0][0]-right[0][1]>Q('2.2e-6')
                assert left[1][0]-right[1][1]>Q('5.4e-8')
            else:
                assert a<b
                for d in (l,r,(l+r)/2):
                    assert list(dekodiere(t,port(t,d,s),s))==[(s,d)]
        if t=='L':
            assert intervals[1][1]<intervals[-1][0]
            assert intervals[1]==(Q('.314815295'),Q('.373333865'))
            assert intervals[-1]==(Q('.374377124'),Q('.433644828'))
        if t=='B':
            treffer=list(dekodiere(t,Q(0)))
            assert len(treffer)==2
            p=[antwort(t,d,Q(0))for s,d in treffer]
            assert treffer[0][1]!=treffer[1][1]
            assert all(p[0][j][1]<p[1][j][0] or p[1][j][1]<p[0][j][0] for j in (0,1))
            print('D bei gleichem P=0',*(10**6*d for s,d in treffer))
    print('PASS Kanal ohne d. L eindeutig, B Kollision bei P=0, U Kollision sogar bei gleichem Zweig.')

