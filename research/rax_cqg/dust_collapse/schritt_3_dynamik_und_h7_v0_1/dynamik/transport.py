"""Zeitentwicklung, materielle Poissonproben und Lichtkegel unabhängig von der analytischen Empfangsformel."""
import csv
import io
import json
import math
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.stats import binomtest
from scipy.integrate import quad

HERE = Path(__file__).resolve().parent
END = 5*math.sqrt(5)/3
TB = 7*END/16
NORD = np.array([0.,0.,1.])
MASSEN = [('1/4',.25),('1',1.),('4',4.)]


def fluss(r,zeit,m):
    s = r**1.5 - 1.5*math.sqrt(2*m)*zeit
    if np.any(s<=0):
        raise ValueError('Entwicklung ausserhalb des kollabierenden regulären Asts')
    rb = np.cbrt(s)**2
    # Form der Differenz der Kubikwurzeln, ohne Subtraktion naher Radien.
    y0,y = math.sqrt(r),np.sqrt(rb)
    eta = 3*zeit/(y0*y0+y0*y+y*y)
    return rb,eta


def integrierte_rate(r,dt,m,variante=False):
    rb,_ = fluss(r,dt,m)
    if not variante:
        return 256*m*dt
    a = math.sqrt(2*m)/2
    integral_r = (r**2.5-rb**2.5)/(5*a)
    return 256*m*(2*dt - integral_r/10)


def beziehungen(ids,e,x):
    paare=set()
    for i,j in combinations(range(len(ids)),2):
        abstand=np.linalg.norm(x[i]-x[j])
        if abstand<abs(e[i]-e[j]):
            paare.add((int(ids[i]),int(ids[j])) if e[i]<e[j] else (int(ids[j]),int(ids[i])))
    return paare


def eingaenge(e,x,ende,station=NORD):
    return np.linalg.norm(x-station,axis=1)<=ende-e


def anbaubare_eta(u,m,cut,rc):
    erwartet,eta_c=fluss(10.,cut,m)
    if not math.isclose(float(erwartet),float(rc),rel_tol=0,abs_tol=1e-12):
        raise ValueError('Schnittdaten sind mit dem früheren Randradius unvereinbar')
    vor=u<=cut
    eta=np.empty(len(u))
    eta[vor]=fluss(10.,u[vor],m)[1]
    eta[~vor]=eta_c+fluss(rc,u[~vor]-cut,m)[1]
    return eta


def empfangsmass(m,anfang,ende,ziel,variante):
    # Für beide Teilstücke ist derselbe spätere Empfänger das Ziel.
    eta_ziel=fluss(10.,ziel,m)[1]
    def rate(t):
        r,eta=fluss(10.,t,m)
        h=eta_ziel-eta
        anteil=h**3/2-3*h**4/16
        return 256*m*anteil*((2-r/10) if variante else 1)
    return quad(rate,anfang,ende,epsabs=1e-12)[0]


def struktur():
    out={}
    for key,m in MASSEN:
        rand,eta_b=fluss(10.,TB,m)
        zeilen=[]
        for cut_x in [F(1,8),F(1,4),F(3,8)]:
            cut=float(cut_x)*END
            rc,_=fluss(10.,cut,m)
            rneu,_=fluss(rc,TB-cut,m)
            assert abs(rneu-rand)<1e-12
            for v in (False,True):
                gesamt=integrierte_rate(10.,TB,m,v)
                geteilt=integrierte_rate(10.,cut,m,v)+integrierte_rate(rc,TB-cut,m,v)
                assert abs(gesamt-geteilt)<5e-10
            # Entferne den gemeinsamen Exponentialfaktor. Ungeordnete Pois­son-Historien.
            q=cut_x/F(7,16)
            for n in (0,1,2,5,13,32):
                l=sum(q**k*(1-q)**(n-k)/math.factorial(k)/math.factorial(n-k)
                      for k in range(n+1))
                assert l==F(1,math.factorial(n))
            anteile=np.array([.03,.15,.31,.55,.76,.87,.95])
            u=TB*anteile
            x=np.array([[0,0,.90],[0,.001,.901],[.85,0,0],[0,.002,.903],
                        [.83,0,0],[0,.003,.905],[.827,0,.002]])
            ids=np.arange(len(u))
            direkt=fluss(10.,u,m)[1]
            eta=anbaubare_eta(u,m,cut,rc)
            assert np.max(abs(direkt-eta))<2e-15
            relation=beziehungen(ids,direkt,x)
            frueh=u<=cut
            # Getrennter Aufbau: alter Bestand, neue interne Paare und Kreuzpaare.
            zusammengesetzt=beziehungen(ids[frueh],eta[frueh],x[frueh]) | beziehungen(ids[~frueh],eta[~frueh],x[~frueh])
            kreuz=set()
            for i in ids[frueh]:
                for j in ids[~frueh]:
                    if np.linalg.norm(x[i]-x[j])<eta[j]-eta[i]:
                        kreuz.add((int(i),int(j)))
            assert kreuz and zusammengesetzt|kreuz==relation
            assert np.array_equal(eingaenge(direkt,x,eta_b),eingaenge(eta,x,eta_b))
            namen=np.array([51,91,12,88,6,54,7])
            neu={int(i):int(j) for i,j in zip(ids,namen)}
            perm=np.array([3,1,6,2,4,0,5])
            rel2=beziehungen(namen[perm],eta[perm],x[perm])
            assert rel2=={(neu[i],neu[j]) for i,j in relation}
            urteile=eingaenge(eta,x,eta_b)
            assert {int(i) for i in namen[perm][eingaenge(eta[perm],x[perm],eta_b)]}=={int(i) for i in namen[urteile]}
            gedreht=x[:,[2,0,1]]
            assert np.array_equal(urteile,eingaenge(eta,gedreht,eta_b,NORD[[2,0,1]]))
            try: anbaubare_eta(u,m,cut,rc+.001)
            except ValueError: pass
            else: raise AssertionError('Schnittfehler unentdeckt')
            # Ein gleicher unmarkierter Einpunktbestand, gleiche Emissionszeit und gleicher
            # bisheriger Nichtempfang. Erst nach dem Schnitt ist die gespeicherte Lage entscheidend.
            em=cut/3
            eta_em=fluss(10.,em,m)[1];eta_c=fluss(10.,cut,m)[1]
            tief=(max(eta_c-eta_em,eta_em)+eta_b-eta_em)/2
            assert max(eta_c-eta_em,eta_em)<tief<eta_b-eta_em<1
            ort=np.array([[0,0,1-tief],[0,0,0]])
            kontrollzeit=np.array([eta_em,eta_em])
            assert not eingaenge(kontrollzeit,ort,eta_c).any()
            assert eingaenge(kontrollzeit,ort,eta_b).tolist()==[True,False]
            strukturwerte={}
            for variante,label in [(False,'konstant'),(True,'kompressionsabhaengig')]:
                l0=empfangsmass(m,0,cut,TB,variante)
                l1=empfangsmass(m,cut,TB,TB,variante)
                direktmass=empfangsmass(m,0,TB,TB,variante)
                vorher=empfangsmass(m,0,cut,cut,variante)
                assert l0>vorher and abs(direktmass-l0-l1)<1e-12
                p2=1-math.exp(-l0)*math.exp(-l1)
                ziel=json.loads((HERE/'Vorhersage.json').read_bytes())[key]
                assert abs(p2-float(ziel['P_alternativ' if variante else 'P']))<1e-12
                strukturwerte[label]=dict(P_Ende=float(p2),Lambda_alt_noch_unterwegs=float(l0-vorher))
            zeilen.append(dict(x=str(cut_x),Komposition_Randempfang=strukturwerte,Relationen=len(relation),Kreuzrelationen=len(kreuz),
                               Empfangsmarken=ids[urteile].tolist(),Speicherzeugnis_Randabstand=float(tief)))
        out[key]=zeilen
    return out


def stichproben():
    prognose=json.loads((HERE/'Vorhersage.json').read_bytes())
    config=json.loads((HERE/'Vertrag.json').read_bytes())['Monte_Carlo']
    umfang=config['Wiederholungen_je_M']
    out={}
    file=io.StringIO(newline='')
    writer=csv.writer(file,lineterminator='\n')
    writer.writerow(['M','Lauf','Marker','Im_Vergangenheitskegel'])
    for (key,m),seed in zip(MASSEN,config['Seed_je_M'],strict=True):
        rng=np.random.Generator(np.random.PCG64(seed))
        eta_b=fluss(10.,TB,m)[1]
        treffer=alle=gesamt=0
        for i in range(umfang):
            n=int(rng.poisson(256*m*TB))
            u=rng.random((n,4))
            zeit=TB*u[:,0]
            rad=np.cbrt(u[:,1])
            cos=2*u[:,2]-1
            phi=2*np.pi*u[:,3]
            quer=rad*np.sqrt(1-cos*cos)
            ort=np.column_stack((quer*np.cos(phi),quer*np.sin(phi),rad*cos))
            hit=int(np.sum(eingaenge(fluss(10.,zeit,m)[1],ort,eta_b)))
            writer.writerow([key,i,n,hit])
            treffer+=hit>0
            alle+=n
            gesamt+=hit
        test=binomtest(treffer,umfang,float(prognose[key]['P']))
        ci=test.proportion_ci(method='exact')
        out[key]=dict(Realisationen=umfang,Marker=alle,Marker_im_Kegel=gesamt,
                      Mit_Record=treffer,Quote=treffer/umfang,MC95=[ci.low,ci.high],
                      p_exakt=test.pvalue,Test_001_durch_drei=bool(test.pvalue>=.01/3))
    return file.getvalue().encode(),out
