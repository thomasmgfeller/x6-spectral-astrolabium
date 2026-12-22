# SPDX-License-Identifier: Apache-2.0
"""Festlegung und Erzeugung der Vorhersagen. Kein Lösungsverfahren für neue Ordnungen."""
from pathlib import Path
import sys,json,hashlib,itertools
R=Path(__file__).resolve().parent
REF=R/'ref'
def hashwert(p):return hashlib.sha256(p.read_bytes()).hexdigest()
PIN={'Felder.json':'03133e1f5b91f35c7022ce5174fdef4339f98b725754175a78381f6eb8a6deb8',
     'wachstum.py':'46bea47a6651a533ad84f8281e109d7243d0fc1bbfe5f2315a44dcc52af8c150',
     'abschluss.py':'7baf264b8ecfb36e02ad81bf421e42dd159f4718ce402e3ea0e824dfd412db86',
     'SHA256SUMS':'75a4f73c39d2ac3599e396a65d348afcdf4dd1f31f88cdb464704089d2c6ee2b'}
if not __debug__:raise SystemExit('Ohne -O starten.')
for name,h in PIN.items():assert hashwert(REF/name)==h
sys.path.insert(0,str(REF))
from wachstum import Q,wachse,FENSTER,A,fmt,ausgabe
TOL=(Q('2.2e-9'),Q('5.3e-11'),Q('7e-21'))
def raster(m):
    l,h=FENSTER[m]
    yield Q(1941),Q(),Q(2049)
    yield from itertools.product((l,(l+h)/2,h),(-A,Q(),A),map(Q,('2048.99','2049','2049.01')))
def vorhersage():
    daten=[]
    for m,s in itertools.product('LBU',(-1,1)):
        for k,(D,a,W) in enumerate(raster(m)):
            info=(m,D,a,s,W)
            x,y=[ausgabe(info,i) for i in ('w16','w19')]
            if k==0:
                past,f,emp=wachse(*info)
                assert (x,y)==(f[16][1],f[19][1])
            daten.append(dict(Modus=m,s=s,N=25+int(s>0),k=k,D=str(D),a=str(a),W=str(W),
                              x=str(x),y=str(y),w16=fmt(x),w19=fmt(y)))
    assert len(daten)==168
    return (json.dumps({'I1.6':PIN,'Plan':hashwert(R/'Plan.md'),'Toleranzen':list(map(str,TOL)),'Prognosen':daten},indent=1,ensure_ascii=False)+'\n').encode()
if __name__=='__main__':
    data=vorhersage()
    assert (R/'Prognosen.json').read_bytes()==data
    print('PASS 168 Prognosen',hashlib.sha256(data).hexdigest())
