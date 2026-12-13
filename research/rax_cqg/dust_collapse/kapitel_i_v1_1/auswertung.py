"""Neue Prüfung der eingefrorenen Intervalle, Python 3.12+, Standardbibliothek."""
from fractions import Fraction as F
from itertools import product,combinations
from math import ceil, floor, factorial
from pathlib import Path
from collections import Counter
from functools import lru_cache
import csv, hashlib, io, json, sys, tempfile, zipfile, subprocess
R=Path(__file__).resolve().parent
ARCHIV=R/'X6_Randbindung_Pruefpaket.zip'
HASH='cdbef31fcc283f9f5bfa4238ed2d2c0bbd6072bb6caed9179d422f6b49c19e55'
if not __debug__:raise RuntimeError('Bitte ohne -O ausführen.')
def einlesen(t,full):
    assert hashlib.sha256(ARCHIV.read_bytes()).hexdigest()==HASH
    with zipfile.ZipFile(ARCHIV) as z:
        assert all(Path(f).parent==Path('X6_Randbindung') for f in z.namelist())
        z.extractall(t)
    d=Path(t)/'X6_Randbindung'
    for s in (d/'SHA256SUMS').read_text().splitlines():
        h,p=s.split('  ')
        assert hashlib.sha256((d/p).read_bytes()).hexdigest()==h
    if full:subprocess.run([sys.executable,'-B','verify.py','--full'],cwd=d,check=True)
    sys.path.insert(0,str(d))
    import basis27 as b
    assert Path(b.__file__).resolve().parent==d
    return d,b

def kette(P,E):
    assert E=={(i,j) for i,j in E if i in P and j in P and i!=j}
    assert {(x,z) for x,y in E for u,z in E if u==y}<=E
    @lru_cache(None)
    def L(i,j):
        if i==j:return 0
        assert (i,j) in E
        return 1+max(L(i,k) for k,q in E if q==j and (i==k or (i,k) in E))
    return L

def theorem():
    # a=0,b=1,x=2,z=3,O1=4,O2=5,T=6.
    daten=[];faktoren=[]
    for zusatz in (False,True):
        E={(0,1),(1,2),(2,4),(4,6),(1,3),(3,4),(2,5),(5,6)}
        if zusatz:E.add((2,3))
        for _ in range(7):E |= {(i,j) for i,m in E for p,j in E if m==p}
        L=kette(set(range(7)),E)
        daten.append([{i for i,j in E if j==o}|{o} for o in [4,5,6]])
        d=[L(0,o)-L(0,1) for o in [4,5]]
        assert d==[L(1,o) for o in [4,5]] and L(0,2)-L(0,1)==1
        faktoren.append(F(*d))
    assert daten[0]==daten[1] and faktoren==[1,F(3,2)]
    # NQK-Gegenkontrolle. Berechne Statistiken aus zwei gleich wahrscheinlichen U.
    def ausgabe(modell,u,x=None,y=None):
        if modell=='xy':
            x=u if x is None else x
            y=x if y is None else y
        elif modell=='yx':
            y=u if y is None else y
            x=y if x is None else x
        else:
            x=u if x is None else x
            y=u if y is None else y
        return x,y
    tests=[]
    for m in ['xy','yx','gemeinsam']:
        assert [ausgabe(m,u) for u in (0,1)]==[(0,0),(1,1)]
        tests.append([F(sum(ausgabe(m,u,x=1)[1] for u in (0,1)),2),
                      F(sum(ausgabe(m,u,y=1)[0] for u in (0,1)),2)])
    assert tests==[[1,F(1,2)],[F(1,2),1],[F(1,2)]*2]
    # Formale Potenzreihen in h=H*tau bis h^8. g=cosh(h/2)-1.
    def mul(a,b):return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(9)]
    g=[F(1,2**k*factorial(k)) if k>0 and k%2==0 else F(0) for k in range(9)]
    r=[F(0)]*9;p=[F(1)]+[F(0)]*8
    for k in range(1,5):
        p=mul(p,g)
        c=(-1)**k*(k+1-F(2,k))
        r=[u+c*v for u,v in zip(r,p)]
    assert [32*x for x in r]==[0,0,0,0,1,0,F(-1,6),0,F(11,480)]
    return dict(quotienten=faktoren,eingriffe=tests,deSitter=[32*r[k] for k in [4,6,8]])

def fenster(v,h):
    # y0 hebt sich exakt weg. Alle Margen werden mit rationalen Intervallen geprüft.
    assert v[3]+h[3]<v[7]-h[7]
    unten=32*v[21]-17*v[3]-15*v[7]; ru=32*h[21]+17*h[3]+15*h[7]
    oben=15*v[3]+17*v[7]-32*v[21]; ro=15*h[3]+17*h[7]+32*h[21]
    assert unten-ru>0 and abs(oben)>ro
    return '+' if oben>0 else '-'

def daten(n,E,v,h):
    assert len(v)==len(h)==n*2
    assert all(v[i]+h[i]<v[j]-h[j] for i,j in E)
    P={i for i in range(n) if v[n+i]>h[n+i]}
    assert set(range(n))-P=={15,17,20,22}
    assert all(v[n+i]==h[n+i]==0 for i in set(range(n))-P)
    U={i for i,j in E if j==21}|{21}
    assert U & P=={0,1,2,16,19,21} and not U&{3,7}
    B=frozenset((i,j) for i,j in E if i in P and j in P)
    return v,h,fenster(v,h), (frozenset(P),B),n

def abstand(a,b,idx):
    v,h,_,_,n=a
    w,r,_,_,m=b
    return max(abs(v[n+i]-w[m+i])-h[n+i]-r[m+i] for i in idx)

def anzeigen(a):
    v,h,*_=a
    t=v[21]-v[0];e=h[21]+h[0];G=2**27
    assert t-e>1
    def innen(d):return ((ceil((G-4)*(t+d)),floor((G+4)*(t-d))),
                          (ceil(G*(t+d)-2),floor(G*(t-d)+2)),round(G*(t+d)))
    assert innen(e)==innen(-e)
    return innen(e)
def schnitt(i,j):return max(i[0],j[0])<=min(i[1],j[1])

def messung(d,b):
    roh=[json.loads(line) for line in (d/'Zusatzfelder.jsonl').read_text().splitlines()]
    liste=list(csv.DictReader((d/'Achsenpaare.csv').read_text().splitlines()))
    assert len(roh)==192 and len(liste)==96
    assert sorted(int(p[k]) for p in liste for k in ['i','j'])==list(range(192))
    states=[]
    for r in roh:
        n,E,_,X,v0,_,_,_=b.base(r['k'],'zero')
        assert r['status']=='OK' and r['p']==21 and r['d'] in range(13,19)
        v=v0.copy();h=[F(0)]*(2*n)
        for j,x in zip(X+[3,7],r['coords'],strict=True):
            v[j]=F(x,10**68);h[j]=F(1,10**49)
        states.append(daten(n,E,v,h))
    ordnungen={s[3] for s in states}
    assert len(ordnungen)==2
    vierer=0
    for P,E in ordnungen:
        L=kette(P,E)
        for a,b1 in E:
            for x,o in E:
                if (b1,x) in E:
                    assert 0<L(a,x)-L(a,b1)<L(a,o)-L(a,b1)
                    vierer+=1
    assert vierer==2553
    zaehler=Counter();stufen={};paare=[];grenzen=[]
    for z in liste:
        i,j=map(int,(z['i'],z['j']));step=int(z['step'])
        assert roh[i]['k']==roh[j]['k']==z['case']
        assert roh[i]['d']=={1:13,2:15,4:17}[step] and roh[j]['d']==roh[i]['d']+1
        a,bb=states[i],states[j]
        assert a[3]==bb[3] and (a[2],bb[2])==(z['left'],z['right'])
        A,B=anzeigen(a),anzeigen(bb)
        gap=[abstand(a,bb,[k]) for k in [16,19,21]]
        assert all(g>0 for g in gap)
        tags={'opposite':a[2]!=bb[2],'affine':schnitt(A[0],B[0]),'fixed':schnitt(A[1],B[1]),'same_rounded':A[2]==B[2]}
        for key,val in tags.items():assert int(z[key])==val
        zaehler['paare']+=1
        if tags['opposite']:
            zaehler.update(tags);stufen.setdefault(step,Counter()).update(tags)
            grenzen.append((max(gap[1:]),i,j))
        paare.append(dict(Fall=z['case'],Stufe=step,i=i,j=j,W_i=a[2],W_j=bb[2],**{k:int(vv) for k,vv in tags.items()},
                          **{'gap_w'+str(k):v for k,v in zip([16,19,21],gap)}))
    assert [zaehler[k] for k in ['paare','opposite','affine','fixed','same_rounded']]==[96,66,43,22,3]
    # Alle Paare mit verschiedenem W, ohne Verwendung einer Hintergrundkennung.
    cross=[(abstand(a,q,[19,21]),i,j) for (i,a),(j,q) in combinations(enumerate(states),2) if a[2]!=q[2]]
    g,i,j=min(cross)
    assert g>2*F(76,10**13)
    min19=min((abstand(a,q,[19]),i,j) for (i,a),(j,q) in combinations(enumerate(states),2) if a[2]!=q[2])
    assert min19[0]>F(14403,10**15)
    assert min19[0]>2*F(72,10**13)
    # Gleichheit ist sogar bis auf beliebige Umbenennung der Knoten ausgeschlossen.
    for p in paare:
        a,q=states[p['i']],states[p['j']]
        for k in [19,21]:
            l=a[4]+k
            for j in q[3][0]:
                m=q[4]+j
                assert abs(a[0][l]-q[0][m])>a[1][l]+q[1][m]
    zeuge=[]
    for i in (7,39):
        a=states[i]
        assert roh[i]['k']=='N25_heavy_27'
        zeuge.append(dict(id=i,W=a[2],z21=anzeigen(a)[2],w19=a[0][a[4]+19],w21=a[0][a[4]+21]))
    assert zeuge[0]['z21']==zeuge[1]['z21'] and zeuge[0]['W']!=zeuge[1]['W']
    # Historische Kontrollpaare. Gleichheit lokal durch gemeinsam fixierte Anker,
    # nicht aus der numerischen Überlappung der Boxen erschliessen.
    history=[]
    for s in b.g.load(b.g.PRE/'Paare.json'):
        n,E,_,X,_,_,_,_=b.base(s['case'],'zero')
        U={i for i,j in E if j==21}|{21}; cols=set(s['columns'])
        assert all(l%n not in U for l in cols)
        anchor=list(map(F,s['anchor'])); h=[F(s['radius']) if l in cols else F(s['anchor_radius']) if l in X else F(0) for l in range(2*n)]
        hs=[]
        for typ in ['minus','plus']:
            assert s[typ]['status']=='OK'
            w=list(map(F,s[typ]['center']))
            assert all(w[l]==anchor[l] for l in range(2*n) if l%n in U)
            hs.append(daten(n,E,w,h))
        r,t=hs
        assert r[2]!=t[2] and r[3]==t[3] and r[3] in ordnungen
        separat=[k for k in sorted(r[3][0]) if abstand(r,t,[k])>0]
        assert separat and not U.intersection(separat)
        history.append(dict(Fall=s['case'],W_minus=r[2],W_plus=t[2],gleicher_lokaler_Anker=1,
                            getrennte_Gewichte=' '.join(map(str,separat))))
    assert len({item['Fall'] for item in history})==len(history)==32
    res=dict(ordnungen=len(ordnungen),vierer=vierer,auswertung=zaehler,stufen=stufen,
             W=Counter(s[2] for s in states),gegen_vergleiche=len(cross),
             mindestabstand_19_21_alle=list(min(cross)),mindestabstand_19_alle=list(min19),zeuge=zeuge,mindestabstand_19_21_innerhalb_66=min(grenzen),
             einzelabstaende_min={k:min(p[k] for p in paare) for k in ['gap_w16','gap_w19','gap_w21']},
             kontrollpaare=len(history),global_verschieden_auch_historisch=len(history))
    return res,paare,history

def endwerte(b):
    # Archivdaten von Etappe 2.4.5, Zuordnung nach 2.11.
    p=R/'Endwert.csv'
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='5989dd9338b3920b09bc617294b402bbae66983ea8b3882094246b02d6e637e3'
    rows=list(csv.DictReader(p.read_text().splitlines()))
    lib=b.g.b
    trial=lib.read('Felder.json')
    assert len(rows)==640 and {(z['Fall'],z['Variante'],z['Aenderung']) for z in rows}==set(product(b.keys,lib.seq,['T12-','T12+','T14-','T14+']))
    margins=[]
    for z in rows:
        k,s,t=(z[x] for x in ['Fall','Variante','Aenderung'])
        n,E,_,X,x,h,_,_=b.base(k,s)
        assert lib.ticket(k,s,'ref')==z['Referenz'] and lib.ticket(k,s,t)==z['Alternative']
        assert (21,n-1) in E and n-1 not in X and lib.changes[t]==(0,F(z['deltaT']),0)
        y,r=b.g.old.fields(trial,k,s,t)
        for i in set(range(2*n))-set(X):
            assert y[i]-x[i]==(F(z['deltaT']) if i==n-1 else 0) and r[i]==h[i]
        sep=[abs(x[n+j]-y[n+j])-h[n+j]-r[n+j] for j in (19,21)]
        assert min(sep)>0 and max(sep)>F(7,10**13)
        assert all(int(z[f'Luecke{j}_1e48'])>0 for j in (19,21))
        margins.append(max(sep))
    return dict(beide_getrennt=len(margins),min_max_untere_Schranke=min(margins))

def auswerten(full=False):
    with tempfile.TemporaryDirectory() as tmp:
        d,b=einlesen(tmp,full)
        r,paare,hist=messung(d,b)
        r["Endwert"]=endwerte(b)
    r['elementare_Kontrollen']=theorem()
    def tabelle(rows):
        buff=io.StringIO()
        f=csv.DictWriter(buff,fieldnames=list(rows[0]),lineterminator='\n')
        f.writeheader();f.writerows(rows)
        return buff.getvalue().encode('utf8')
    return {'Ergebnis.json':(json.dumps(r,ensure_ascii=False,default=str,indent=2)+'\n').encode('utf8'),
            'Paare_96.csv':tabelle(paare),'Kontrolle_32.csv':tabelle(hist)}
