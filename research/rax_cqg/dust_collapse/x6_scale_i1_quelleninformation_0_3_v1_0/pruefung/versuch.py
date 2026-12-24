# SPDX-License-Identifier: Apache-2.0
"""Vergleich der Meldungen, Schalterbilanzen und Fehlerschranken mit I1.20."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil, subprocess, sys
if not __debug__:raise SystemExit("Ohne Optimierung starten.")
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root), str(root/'ref'/'lokal20'),str(root.joinpath(*['ref']*18))]
from kanal import Q, A, S, C, sende0, relais1, schalter2, vorhersage3, Plan
from schalter import schalte
from frueh import regel
assert Path(sys.modules["schalter"].__file__).parent==root.joinpath(*['ref']*18)
assert Q('1e-11')/(S+1)<Q('4.769e-18')
anzahl=0
for d in range(21):
    D=1941+Q(d*7,80)
    for K in (1,2**18,484997,510554,2**19,None):
        for k in range(-10,11):
            a=A*k/10
            p=sende0(D,a,K)
            e=relais1(p)
            assert p==e and e.D==D and p.stufen==K
            if K is not None:
                assert 0<=e.inhalt<K
                u=Q(2*e.inhalt+1-K,K)
                assert abs(u-a/A)<=Q(1,K)
            else:
                assert e.inhalt==a
            for s in (-1,1):
                plan=schalter2(e,s)
                j0,j1,j2,P,R,W=schalte('L',D,s,0)
                assert (j0,j1,W)==(Q('-.187'),Q('3.465'),2049)
                assert R>0 and (j2-P)**2/4+R==Q('.001')
                assert plan==Plan(s,j2,p.inhalt,K)
                f,t,E=vorhersage3(plan)
                assert f==t+(9-2-Q(32,S))/8+S*(t-Q(19,6))-1
                y,dy,v,dv=regel(s,j2,a)
                assert abs(f-y)<E+dy and abs(t-v)<E/(S+1)+dv
                if K is None:assert E==Q('1e-18')
                if K in (510554,2**19,None) or (s==-1 and K==484997):assert E<Q('1e-11')
                anzahl+=1
# Zellenränder, beide Endpunkte und Störungen der Meldung.
for K in [1,2,2**18,484997,510554,2**19]:
    for k in sorted({0,1,K//2,K-1,K}):
        a=A*(2*k-K)/K
        assert sende0(1941,a,K).inhalt==min(k,K-1)
        for sign in (-1,1):
            y=a+sign*A/(3*K)
            if abs(y)<=A:assert sende0(1941,y,K).inhalt==(k if sign>0 else k-1)
for s in (-1,1):
    j2=schalte('L',Q(1941),s,0)[2]
    # Mit verlorener Meldung muss ein Empfänger beide Präparationen unterscheiden.
    plans=[schalter2(relais1(sende0(1941,a)),s) for a in (-A,A)]
    assert plans[0][:2]==plans[1][:2]==(s,j2)
    assert vorhersage3(plans[1])[0]-vorhersage3(plans[0])[0]-Q('2e-18')>Q('9.6995e-6' if s<0 else '10.2110e-6')
    # Zwei konkrete Nachbarzellen im 18-Bit-Test sind nicht nötig.
    # Die äusserste Zelle allein liefert ein Gegenbeispiel für die implementierte Regel.
    betr=[]
    for K in (2**18,2**19):
        f,t,E=vorhersage3(schalter2(relais1(sende0(1941,-A,K)),s))
        e=abs(f-vorhersage3(plans[0])[0])
        assert e<=E
        betr.append((e-Q('1e-18'),e+Q('1e-18')))
    assert betr[0][0]>Q('1e-11')>betr[1][1]
    assert all(int(l*10**15)==int(h*10**15) for l,h in betr)
    print('PASS N'+str(25+(1+s)//2),'| D 1941, a negativ am Rand | Fehler x 10^15, ganzzahlig abgerundet',*[int(l*10**15) for l,h in betr if int(l*10**15)==int(h*10**15)])
for f,args in [(sende0,(1940,0)),(sende0,(1941,2*A)),(sende0,(1941,0,0)),
               (schalter2,(p,0)),(vorhersage3,(Plan(-1,j2,1,1),)),(vorhersage3,(Plan(1,j2,2,2),)),
               (vorhersage3,(Plan(1,j2,-1,1),)),(vorhersage3,(Plan(1,j2,2*A,None),))]:
    try:f(*args)
    except ValueError:pass
    else:raise AssertionError(args)
with TemporaryDirectory() as folder:
    shutil.copyfile(root/'kanal.py',Path(folder)/'kanal.py')
    for s in (-1,1):
        cmd=[sys.executable,'-IBS','kanal.py','1941','-1.5e-9',str(s),'510554']
        output=subprocess.check_output(cmd,cwd=folder).decode('utf8')
        f,t,E=vorhersage3(schalter2(sende0(1941,-A,510554),s))
        assert all(str(x) in output for x in (f,t,E))
assert anzahl==5292
print('PASS | 5292 Vergleiche, Schalterbilanz, Ausfall, Zellgrenzen und isolierter Aufruf.')
