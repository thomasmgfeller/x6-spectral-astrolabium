# SPDX-License-Identifier: Apache-2.0
"""N25/N26. Vergleich der echten S1-Lösungen bei je identischem A7-Impuls.

Das gemeinsame Ideal besteht aus den Archivorten 0 bis 23. Die Namen werden
nur zur Zuordnung benutzt. Der Test schliesst abweichende Zuordnungen über
disjunkte Zeitintervalle aus. Er betrifft die 22 Zeugenboxen, keine anderen
Lösungen. Die verschiedenen offenen Zeiten t9,t10 sind keine Vorwärtsdaten.
"""
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Für die Prüfung sind aktive Assertions erforderlich.")
BASIS = Path(__file__).resolve().parent / "basis"
R = Q(1, 10**64)
K = 2**22
EPS = Q(1, 10**11)
Z = (15, 17, 20, 22)
V = set(range(24))
FIX_W = {0, 1, 2, 3, 7, 16, *Z}
FIX_T = {0, 1, 2, 9, 10}
F_INNEN = {4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, 23}


def _basis():
    path = BASIS / "trennung.py"
    assert sha256(path.read_bytes()).hexdigest() == "99e09bcad28199ed81f1fc493f1a6bed6a5e519619e9beb38864c0acf4d83327"
    spec = spec_from_file_location("_praefix_kontrolle", path)
    tr = module_from_spec(spec)
    spec.loader.exec_module(tr)
    kw = tr._modul()
    assert (kw.Z, kw.EPS, kw.R) == (Z, EPS, R)
    model, table = tr._quelle("Modell.json", kw.MODELL)
    rows = tr._quelle("Zeugen.json", kw.ZEUGEN)
    tau = list(map(Q, table["H"]["32"]))
    assert tau[1] == tau[2] == Q(39, 8)
    return tr, kw, model, rows, tau


def _real(tr, kw, row, c, tau):
    """Zertifiziere die alte Box und schliesse F und J auf ihr ein."""
    n = row["n"]
    T = n-1
    assert (row["g"],row["k"],row["W"],row["K"]) == ("H",32,2049,K)
    dp = EPS*Q(row["d"])
    p = [Q(0), -dp/2, dp/2, Q(0)]
    y = [Q(k,10**72) for k in row["center"]] + p
    assert len(y) == 2*n+4
    t,w = y[:n],y[n:2*n]
    assert t[:3]==[0,1,2+Q(32,2**21)]
    assert w[:4]==[Q(1,8)]*4 and w[T]==Q(1,2**20)
    assert w[7]==Q(786361718748578919257229775609,2*10**32)
    assert w[16]==Q(row["x"]) and all(w[z]==0 for z in Z)
    assert all(R<w[i]<1-R for i in range(n) if i not in Z)
    assert min(t[j]-t[i] for i,j in c)>2*R
    assert c[20,18]-c[17,18]==EPS and dp>0
    eq = [*range(2*n,2*n+4)] + [n+i for i in sorted(F_INNEN | set(range(23,T)))]
    eq += [i for i in range(3,T) if i not in (8,9,10)]
    free = [i for i in range(n) if i not in FIX_T]
    free += [n+i for i in range(n) if i not in FIX_W|{T}]
    assert len(eq)==len(set(eq))==len(free)==len(set(free))==2*n-16
    poly = kw.wirkung(n,c,tau,2049,K)
    val,g,H,L,it,e,eta,q = tr._nachweis(kw,poly,y,eq,free,R)
    assert it==0 and e+q*R<R and q<1
    F,J = kw.direkt(n,y,tau,2049,K,c,val,g)
    # Aus den Impulsableitungen folgen die vier angegebenen Zeiten exakt.
    for i,z in enumerate(Z):
        source = tau[i]+(p[i]+sum(p))/K
        assert abs(t[z]-source) <= R
        t[z] = source
    assert t[20]-t[17]==dp/K
    rt = [Q(0) if i in FIX_T|set(Z) else R for i in range(n)]
    rw = [Q(0) if i in FIX_W|{T} else R for i in range(n)]
    # Für F, J werden die alten Mittelpunkte vor Ersetzung von t_Z benutzt.
    # |Delta u| <= 2R, |Delta w| <= R. Jede Schranke ist nach oben sicher.
    rf,rj = [Q(0)]*n,[Q(0)]*n
    for (i,j),a in c.items():
        u=abs(y[j]-y[i])
        rf[j] += abs(a)*4*R*(u+R)
        err=abs(a)*(2*R*abs(w[j])+R*(u+2*R))
        rj[i]+=err
        rj[j]+=err
    assert all(abs(F[i])<=rf[i] for i in F_INNEN)
    assert all(abs(J[i])<=rj[i] for i in V-{0,1,2,3,7,8,9,10,*Z})
    assert all(abs(J[i]-b)<=rj[i] for i,b in zip(Z,p))
    return {"t":t,"w":w,"F":F,"J":J}, {"t":rt,"w":rw,"F":rf,"J":rj}, (e,eta,q)


def _ableitung(c,j,a,b):
    """Einschluss der Ableitung F'_j auf beiden Boxen samt Verbindungsintervall."""
    t = [r[0]["t"] for r in (a,b)]
    lo,hi = min(v[j] for v in t)-R, max(v[j] for v in t)+R
    low,high=Q(0),Q(0)
    for (i,k),v in c.items():
        if k!=j:
            continue
        p=2*v*(lo-max(z[i] for z in t)-R)
        q=2*v*(hi-min(z[i] for z in t)+R)
        low+=min(p,q)
        high+=max(p,q)
    return low,high


def _gleich(c,past,a,b):
    """Keine Gleichheit aus überlappenden Intervallen ableiten."""
    t25,t26=a[0]["t"],b[0]["t"]
    teq={i for i in FIX_T|set(Z) if t25[i]==t26[i]}
    assert teq >= {0,1,2,*Z}
    weq={i for i in FIX_W if a[0]["w"][i]==b[0]["w"][i]}
    assert weq==FIX_W
    # Gleiche Vergangenheitszeiten und dieselbe streng fallende Funktion
    # F_j mit einer Nullstelle in beiden Boxen implizieren exakt gleiches t_j.
    for j in (16,18,19):
        assert past[j]<=teq and j in F_INNEN
        assert _ableitung(c,j,a,b)[1] < -1
        teq.add(j)
    assert past[21]<=teq and 21 in F_INNEN
    # Bei 21 sind die Lösungen verschiedene Nullstellen desselben Polynoms.
    assert sum(v for (i,j),v in c.items() if j==21)==Q(15617,256)
    assert _ableitung(c,21,a,a)[1]<0<_ableitung(c,21,b,b)[0]
    feq = F_INNEN|{j for j in V if j in teq and past[j]<=teq}
    jeq = V-{0,1,2,3,7,8,9,10}
    return {"t":teq,"w":weq,"F":feq,"J":jeq}


def _ideale(past):
    ideals={frozenset()}
    for j in sorted(V,key=lambda v:len(past[v])):
        ideals |= {I|{j} for I in ideals if past[j]<=I}
    assert len(ideals)==452
    return ideals


def _feldvergleich(a,b,eq):
    """Trennung durch strikte Intervalle, Orientierung N26 minus N25."""
    out={}
    for f in eq:
        out[f]={}
        for i in sorted(V):
            d=b[0][f][i]-a[0][f][i]
            r=b[1][f][i]+a[1][f][i]
            if i in eq[f]:
                assert abs(d)<=r
                out[f][i]=(Q(0),Q(0))
            else:
                assert abs(d)>r
                out[f][i]=(d-r,d+r)
    return out


def run():
    tr,kw,m,rows,tau = _basis()
    def dyad(interval):
        return [tr._ab(interval[0]),tr._auf(interval[1])]
    c = {n:kw.kopplungen(n,m[str(n)]["E"]) for n in (25,26)}
    assert {k:v for k,v in c[25].items() if k[1] in V}=={k:v for k,v in c[26].items() if k[1] in V}
    past = {i:{u for u,v in c[25] if v==i} for i in V}
    assert all(p<=V for p in past.values()) and (23,24) in c[25] and (23,24) not in c[26]
    ideals=_ideale(past)
    cases = {(r["n"],Q(r["d"])):_real(tr,kw,r,c[r["n"]],tau) for r in rows}
    ds = sorted(set(d for n,d in cases))
    assert len(rows)==len(cases)==22 and len(ds)==11
    assert {d*10**6 for d in ds}=={1901,2099,*range(1941,2022,10)}
    results=[]
    ranges={}
    for d in ds:
        a,b=cases[25,d],cases[26,d]
        # Einschliesslich der unterschiedlichen Enden. Eine andere Zuordnung
        # kommt wegen paarweise disjunkter Uhrenintervalle nicht infrage.
        assert all(abs(a[0]["t"][i]-b[0]["t"][j])>a[1]["t"][i]+b[1]["t"][j]
                   for i in range(25) for j in range(26) if i!=j)
        assert abs(a[0]["t"][24]-b[0]["t"][24])>2*R
        eq=_gleich(c[25],past,a,b)
        assert (9 in eq["t"]) == (d==Q(1971,10**6))
        assert (10 in eq["t"]) == (d==Q(1901,10**6))
        intervals=_feldvergleich(a,b,eq)
        for f,table in intervals.items():
            for j,pair in table.items():
                ranges.setdefault((f,j),[]).append(pair)
        tw=eq["t"] & eq["w"]
        assert tw=={0,1,2,15,16,17,20,22}
        valid={I for I in ideals if I<=tw}
        tvalid={I for I in ideals if I<=eq["t"]}
        assert len(valid)==25 and tw in valid
        assert len(tvalid)==34 and (tw|{18,19}) in tvalid
        assert all(I<=tw|{18,19} for I in tvalid)
        assert {i for i in V-tw if past[i]<=tw}=={3,18,19}
        assert past[3]=={0,1,2} and past[18]==tw-{22} and past[19]=={0,1,2,15,16}
        assert min((len(I),sorted(I)) for I in ideals if I not in valid)==(4,[0,1,2,3])
        assert all(0 in I for I in ideals if I)
        assert 0 not in eq["J"]
        # D Delta w18 = (d/K) Delta L, L gewichtete mittlere Ausgangszeile.
        # D > 0 und Delta w18 < 0 erzwingen auch Delta L < 0.
        lo,hi=intervals["w"][18]
        assert Q("-2.512e-13")<lo<=hi<Q("-2.225e-13")
        assert Q("6.230e-5")<intervals["w"][19][0]<=intervals["w"][19][1]<Q("6.390e-5")
        assert min(map(abs,intervals["t"][3]))>Q("4.175e-9")
        assert Q("0.0001280655695716206")<intervals["t"][21][0]<=intervals["t"][21][1]<Q("0.0001280655695716207")
        assert abs(a[0]["t"][18]-b[0]["t"][18])<=2*R
        D=a[0]["t"][18]-(a[0]["t"][17]+a[0]["t"][20])/2
        assert D>R
        lbound=((D+R)*lo*K/d,(D-R)*hi*K/d)
        def L(n,sol):
            coeff={j:(v+c[n][17,j])/2 for (i,j),v in c[n].items() if i==20}
            assert {j for i,j in c[n] if i==17}==set(coeff)
            return sum(v*sol[0]["w"][j] for j,v in coeff.items()),sum(abs(v)*sol[1]["w"][j] for j,v in coeff.items())
        l25,r25=L(25,a)
        l26,r26=L(26,b)
        assert l26-l25+r25+r26<0
        assert max(lbound[0],l26-l25-r25-r26)<=min(lbound[1],l26-l25+r25+r26)
        results.append(dict(d_millionstel=int(d*10**6),w16=str(a[0]["w"][16]),
                            t9_t10_N25=list(map(str,a[0]["t"][9:11])),
                            t9_t10_N26=list(map(str,b[0]["t"][9:11])),
                            delta_L=dyad(lbound),
                            delta={f+str(j):dyad(intervals[f][j]) for f,j in
                                   [("t",3),("w",18),("w",19),("t",21),("J",0),("J",1),("J",2)]}))
    fields={}
    for (f,j),p in sorted(ranges.items()):
        nz=[(lo,hi) for lo,hi in p if (lo,hi)!=(0,0)]
        v={"exakt_gleich":len(ds)-len(nz),"getrennt":len(nz)}
        if nz:
            v["kleinster_absoluter_Abstand_unten"]=tr._ab(min(min(abs(lo),abs(hi)) for lo,hi in nz))
            v["groesster_absoluter_Abstand_oben"]=tr._auf(max(max(abs(lo),abs(hi)) for lo,hi in nz))
            v["Spanne_Delta_getrennt"]=dyad((min(p[0] for p in nz),max(p[1] for p in nz)))
        fields[f+str(j)]=v
    e,eta,q=[tr._auf(max(u)) for u in zip(*(r[2] for r in cases.values()))]
    return dict(Vergleich="N26 minus N25 bei gleichem d und festen p",
                Referenzboxen=22,Boxradius="1e-64",e_max=e,eta_max=eta,q_max=q,
                gemeinsames_Ordnungsideal=sorted(V),Anzahl_Ideale_mit_leerem=452,
                gemeinsame_Ideale_mit_leerem={"t_w":25,"t":34,"t_w_J":1},
                groesstes_Ideal_t_w=sorted(tw),groesstes_Ideal_t=sorted(tw|{18,19}),
                minimale_Konflikte_t_w=["t3","w18","w19"],
                identische_Quellwerte_p_tau_pi=sorted(Z),
                identische_c_auf_gemeinsamem_Ordnungsideal=sum(j in V for _,j in c[25]),
                Leservergangenheit=sorted(past[18]),
                kleinster_Konflikt_nach_Idealgroesse=sorted(past[3]|{3}),
                stationaere_Gesamtreaktionen_sind_keine_Vorwaertsdaten=True,
                Felder=fields,Paare=results)


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True,ensure_ascii=False))
