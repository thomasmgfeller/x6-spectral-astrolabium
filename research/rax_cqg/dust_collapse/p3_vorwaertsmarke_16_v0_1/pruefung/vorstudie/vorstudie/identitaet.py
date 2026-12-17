# SPDX-License-Identifier: Apache-2.0
"""Konservative Testströme, zulässige Alternativen und getrennte Zeitmarke."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pfade import topology, rules, hasse, A, B
from station import read, SRC, ROOT, F, raw, sha
from collections import defaultdict
from math import floor,ceil
import h_modern as modern

def pathdata(routes,edges):
    f=defaultdict(F);balance=defaultdict(F)
    for path,t in routes:
        assert t>=0
        for e in zip(path,path[1:]):
            assert e in edges,e
            f[e]+=t;balance[e[0]]-=t;balance[e[1]]+=t
    return ({f'{i}>{j}':t for (i,j),t in sorted(f.items())if t},
            {i:t for i,t in sorted(balance.items())if t})

def sideflows(sol):
    # Gleichheit der Transportbilanzen symbolisch für jedes B>S>0.
    E,P=topology(25)
    reduced=rules(25,E,P)['reduziert']
    a=(2,16,19,21,23,24);b=(2,16,19,7);c=(3,4,11,12,14,7);d=(3,4,23,24)
    assert all(row['B'][0]>row['S'][1]>0 for row in sol.values() if row['n']==25)
    # Basisvektoren der nichtnegativen Kegelkoordinaten B-S und S.
    examples={}
    for M,S in [(1,0),(1,1)]:
        test=[]
        for z in (0,S):
            flows,end=pathdata([(a,z),(b,S-z),(c,M-S+z),(d,S-z)],reduced)
            assert end=={i:t for i,t in [(2,-S),(3,-M),(7,M),(24,S)]if t}
            assert flows.get('19>21',0)==flows.get('21>23',0)==z
            assert flows.get('2>16',0)==S and flows.get('3>4',0)==M
            test.append(flows)
        examples[f'{M},{S}']=test
    # Alle kausalen Wege, die 21 treffen, enden im Seitenzweig.
    assert {j for i,j in E if i==21}=={23,24}
    return dict(pfade=[a,b,c,d],basis=examples)
def histories(n,E,P):
    # Test einer rein ordnungsbasierten Unterscheidung ohne spätere Ereignisse.
    branches={18,19}
    past={j:{i for i,h in E if h==j} for j in branches}
    assert past[18]&P==past[19]&P=={0,1,2,16}
    assert past[18]-past[19]=={17,20} and not past[19]-past[18]
    assert not any((a,b) in E or (b,a) in E for a in (17,20) for b in (16,))
    local=set.union(branches,*past.values())
    def symmetric(V):
        g={(a,b) for a,b in E if a in V and b in V}
        swap=lambda i:37-i if i in branches else i
        return {(swap(a),swap(b))for a,b in g}==g
    assert symmetric(local&P) and not symmetric(local)
    assert symmetric(local-{17,20}) and not symmetric(local-{17}) and not symmetric(local-{20})
    skeleton=hasse(E,set(range(n)))
    zero={j:sorted(i for i,h in skeleton if h==j and i not in P)for j in branches}
    assert zero=={18:[17,20],19:[]}
    # Auswertung nur unter der Zusatzannahme, dass eine Marke an den Orten messbar ist.
    # Unmarkiert bleibt die Summe 1. Bei halber Markierung auf einem Weg folgen 1 bzw. 0.
    k=[len(zero[j])for j in (18,19)]
    def display(a,b):return a*k[0]+b*k[1]
    assert display(F(1,2),F(1,2))==1
    assert display(F(1,2),0)==1 and display(0,F(1,2))==0
    return dict(vergangenheit={j:sorted(v)for j,v in past.items()},
                positiv=sorted(local&P),tausch_auf_positiver_ordnung=True,
                tausch_auf_voller_vergangenheit=False,links_von_nullorten=zero,
                unmarkierte_summe=1,markierte_summen=[1,0])

def testmarker(n):
    E,P=topology(n)
    e=rules(n,E,P)
    assert e['reduziert']-e['streng']=={(2,16)} and not e['streng']-e['reduziert']
    assert not any((a,b) in E for a,b in ((18,19),(19,18)))
    assert {j for i,j in E if i==18}==B
    assert {j for i,j in E if i==19}==B|set(range(21,n))-{22}
    assert {j for i,j in E if i==16 and j in (18,19)}=={18,19}
    sides=[(2,16,i,7,8,9,10)for i in (18,19)]
    Y=F(1,2)
    f,b=pathdata([(p,Y)for p in sides],e['reduziert'])
    assert b=={2:-1,10:1}
    labels=[]
    for p in sides:
        g,net=pathdata([(p,Y)],e['reduziert'])
        assert net=={2:-Y,10:Y}
        labels.append(g)
    assert all(labels[0].get(k,0)+labels[1].get(k,0)==v for k,v in f.items())
    assert labels[0]['2>16']==labels[1]['2>16']==labels[0]['7>8']==labels[1]['7>8']==Y
    # Bedingter Rang bei den vier markierten/unmarkierten Teilströmen.
    # Zeilen sind zwei Summen je Ast und zwei Summen je Stoffart.
    C=[[1,0,1,0],[0,1,0,1],[1,1,0,0],[0,0,1,1]]
    null=[1,-1,-1,1]
    assert all(sum(a*b for a,b in zip(r,null))==0 for r in C)
    def rank(matrix):
        M=[list(map(F,row))for row in matrix]
        r=0
        for j in range(4):
            cand=[i for i in range(r,len(M))if M[i][j]]
            if not cand:continue
            M[r],M[cand[0]]=M[cand[0]],M[r]
            for i in range(r+1,len(M)):
                u=M[i][j]/M[r][j]
                M[i]=[a-u*b for a,b in zip(M[i],M[r])]
            r+=1
        return r
    assert rank(C)==3 and rank(C+[[1,-1,0,0]])==4
    assert rank(C+[[2,0,0,0]])==4
    return dict(pfade=sides,gesamt=f,beide_markierungen=labels,rand=b,
                vergangenheitstest=histories(n,E,P),
                matrix=C,kern=null,rang=3,rang_mit_kontrast=4)
def single():
    # Gleiches Modell und Messpaket wie das publizierte Beispiel in #547.
    k='V25-';q=modern.Versuch(k,2042)
    x,alpha,beta=q.state(modern.PICK)
    packet=q.packet(x,modern.PICK)
    original=ROOT/'vorstudie/beispiele/Kandidat.json'
    assert read(original)==packet and q.n==25
    v=modern.measure(q.n,x,modern.RAD)
    c={(i,j):F(a)for i,j,a in modern.DATA['25']}
    pairs=((2,16),(16,18),(16,19),(18,7),(19,7))
    assert c[2,16]<0 and all(c[e]>0 for e in pairs[1:])
    assert all(x[j]-x[i]>2*modern.RAD and x[q.n+j]>modern.RAD for i,j in pairs)
    # Kleine Kontrollrechnung mit fest eingefrorenen Modellzeiten.
    duration=[sum(x[b]-x[a]for a,b in zip(p,p[1:]))for p in ((2,16,18,7),(2,16,19,7))]
    assert duration[0]==duration[1]==x[7]-x[2]
    return dict(kennung=k,n=q.n,W=q.W,federn=modern.PICK,quelle_sha256=sha(original.read_bytes()),
            zentrum=x,radius=modern.RAD,alpha_oben_1e12=ceil(alpha*10**12),
            beta_oben_1e60=ceil(beta*10**60),messung_1e15=v[3],
            koeffizienten={f'{i}>{j}':c[i,j]for i,j in pairs},laufzeit_zentren=duration,
            physische_masse=None,staubeigenzeit=None,flaeche=None,arealradius=None)
def run():
    sol=read(ROOT/'daten/Stationaer.json')
    modern_data=read(ROOT/'daten/Neu.json')
    records=[modern_data[k]['grenzen']for k in ('eingespannt','alle_federn_inkl_auswahl')]
    a=min(k['x18'][0]for k in records);b=max(k['x19'][1]for k in records)
    gap=F(a-b,modern.SCALE)
    assert gap>F('0.005514')
    # Die Schranke am gerundeten Schwellenwert gilt für einen separat markierten Zeitstempel.
    threshold=F(481,1000)
    margin=min(F(a,modern.SCALE)-threshold,threshold-F(b,modern.SCALE))
    assert margin>F(1,512)
    n15=read(SRC/'N15_Radien.json');r,s=map(F,[n15['radii'][k]for k in 'AB'])
    assert (s-r)/(s+r)==F(n15['minimax_relative'])==F(7,92)>F(1,20)
    assert 2*r*s/(r+s)==F(n15['minimax_estimate'])
    return dict(P3='HOLD',fall=single(),seitenstrom=sideflows(sol),markierung={str(n):testmarker(n)for n in (25,26)},
                zeitkontrolle=dict(luecke_unten=gap,schwelle=threshold,reserve=margin,gepruefter_fehler=F(1,512)),
                N15=dict(r=r,s=s,minimax=F(7,92)))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    data=raw(run());p=ROOT/'daten/Identitaet.json'
    if '--generate'in sys.argv:p.write_bytes(data)
    assert p.read_bytes()==data
    print('PASS V25−, Flussgrenzen, beide Tauschzeugen, lokale Vergangenheiten, Rang, Modellzeiten und N15-Fehler')
