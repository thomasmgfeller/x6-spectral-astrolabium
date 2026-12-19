# SPDX-License-Identifier: Apache-2.0
"""Ergänzende S1-Prüfung, Ziel an 18, exakte Randfamilie und Intervention."""
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
import kompensation as c
import doppel as d
import json

def sr(q, digits=30, up=False):
    # gerichtete Dezimalrundung, keine Gleitkommaarithmetik
    m = 10**digits
    a = -((-q*m)//1) if up else (q*m)//1
    return ('-' if a<0 else '') + str(abs(a)//m)+'.'+str(abs(a)%m).zfill(digits)

def stufen(root):
    model = c.read(root/'Modell.json',c.MODELL)[0]
    rows = c.read(root/'Zeugen.json',c.ZEUGEN)
    res = {}
    for n in (25,26):
        E = set(map(tuple,model[str(n)]['E']))
        early,pairs,struct = d._graph(n,E)
        kinds,terms = Counter(),Counter()
        nr = pos = cases = 0
        lower = []
        for a in rows:
            if a['n'] != n:
                continue
            cases += 1
            t = [v*10**8 for v in a['center'][:n]]
            assert d.M==10**80 and d.R==10**22
            # Einhüllung der alten S1-Würfel in einen Radius von 10^-58.
            assert all(t[i]+2*d.R < t[j] for i,j in E)
            up = {}
            for S,beta in early.items():
                kind,count,up[S],low = d._roots(beta,t)
                kinds[kind] += 1
                nr += count
                pos += up[S]
                if low:
                    lower.append(low)
            for S,T,late in pairs:
                assert up[S]==0
                terms[d._terminal(late,t)]+=1
        assert cases == 11 and sum(terms.values()) == 440
        res[str(n)] = dict(Boxen=cases,Ideale=len(early),Pruefungen=sum(kinds.values()),
            Klassen=dict(kinds),Strikte_Wurzeln=nr,Davon_steigend=pos,
            Kleinste_D_Untergrenze=str(Q(min(lower),d.M**2)),
            Paarstruktur=dict(struct),Spaeterer_frei=dict(terms))
    return res

def familie(root):
    x = c.basis(root)
    t,I,R,r,q = [x[k] for k in ('t','I','R','r','q')]
    assert I==[i for i in range(26) if i not in {0,1,2,8,9,10,25}]
    S = x['past'][18] | {18}
    b = c.coefficients(S,x['fut'])
    assert b == {0:0,1:0,2:-8,15:16,16:-9,17:-9,18:1,20:-9}
    z = c.isolate(S,b,[int(a*c.U) for a in t],5177211)
    h = sum(b[i]*(z-t[i]) for i in S)
    dh = sum(map(abs,b.values()))*(R+r)
    assert h+dh < -Q(6458,1000) and h-dh > -Q(6459,1000)
    assert Q(1567876,10**7) < z-t[18]-r-R < z-t[18]+r+R < Q(1567877,10**7)
    assert S not in x['S'] and len(set(map(frozenset,x['S']))) == 20
    f = [b.get(i,0)*(z-t[i]) for i in I]+[Q(1)]
    ef = [abs(b.get(i,0))*(r+R) for i in I]+[Q(0)]
    slope = [sum(a*y for a,y in zip(row,f)) for row in x['A']]
    df = max(sum(abs(a)*y for a,y in zip(row,ef)) for row in x['A'])
    ds = (df+q*max(map(abs,slope)))/(1-q)
    assert q < Q(3,10**36) and x['dw'] < Q(3,10**36) and ds < Q(1,10**33)
    assert min(map(abs,slope))-ds>Q(8,10**6)
    # Die Normierung entscheidet nur über die Gesamtskala.
    # Test ohne Normierung der Summe: 19 freie Zeilen lassen höchstens
    # eine gemeinsame Verschiebung parallel zum bisherigen Gewichtsvektor.
    a=x['w']
    assert sum(a)==1 and sum(slope)==1
    for j,row in enumerate(x['M']):
        assert sum(m*v for m,v in zip(row,slope))==f[j]
        assert sum(m*w for m,w in zip(row,a))==int(j==19)
    dw=x['dw']
    quot=[((u-dw)/(v+ds),(u+dw)/(v-ds),i)
          for i,(u,v) in enumerate(zip(a,slope)) if v>0]
    L,H,k=min(quot)
    assert all(H<lo for lo,hi,i in quot if i!=k) and k==17
    assert Q(90578205,10**12)<L<H<Q(90578206,10**12)
    # Ohne Skalenvorgabe fällt die feste Summe weg. Wie viele
    # Hilfsgewichte können bei Änderung von eta unverändert bleiben?
    ratios=[(v/u,(ds+abs(v/u)*dw)/(u-dw)) for u,v in zip(a,slope)]
    # Vier Quotienten sind sogar identisch: Zeilen 7,14,24 sind
    # homogen und binden je zwei der vier Gewichte im festen Verhältnis.
    group={13,17,19,20}
    for i,cols in [(7,{19,20}),(14,{13,20}),(24,{17,20})]:
        assert {j+1 for j,col in enumerate(x['b']) if col.get(i,0)} == cols
        assert not b.get(i,0)
    for j,(v,e) in enumerate(ratios,1):
        for m,(w,g) in enumerate(ratios[:j-1],1):
            if {j,m}<=group:
                assert abs(v-w)<=e+g  # Identität folgt aus den drei Zeilen.
            else:
                assert abs(v-w)>e+g
    v,e=ratios[19]
    assert -2394 < v-e < v+e < -2393
    # W(eta)=1+eta*v_exakt. Vier Gewichte bleiben exakt konstant.
    for j in range(20):
        assert (1+Q(1,10**5)*(v-e))*(a[j]-dw) - Q(1,10**5)*(slope[j]+ds)>0
    assert max(a)+dw<1
    # Scharfer Übergang vom Bedarf 16 zum Bedarf 19, W(0)=1.
    # v_j=s_j/a_j und v_max=v_18, W=1+eta*v. Positivität aller
    # Hilfsgewichte ist äquivalent zu eta*(v_max-v)<1.
    vmax,em=ratios[17]
    assert all(vmax-em>y+dy for idx,(y,dy) in enumerate(ratios) if idx!=17)
    low=1/(vmax+em-v+e)
    high=1/(vmax-em-v-e)
    assert Q(7443859,10**11)<low<high<Q(7443860,10**11)
    v1,e1=ratios[0]
    assert 22<v1-e1<v1+e1<23 and (vmax+em-v1+e1)*Q(9,10**5)<1
    assert 1+(v1+e1-1)*Q(9,10**5)-(a[0]-dw)<Q(61,1000)
    assert [j+1 for j,Tj in enumerate(x['T']) if Tj+r<z-r]==[1,2,5,6,8]
    assert all(abs(Tj-z)>Q(69649,10**8)+2*r for Tj in x['T'])
    # Unabhängige Gegenprüfung des Reaktionsmoments für jede Mittelpunkts-
    # spalte einschliesslich aller offenen Zeitreaktionen.
    bound=Q(9,10**5)
    out=[]
    for j,(T,bj,ideal) in enumerate(zip(x['T']+[z],x['b']+[b],x['S']+[S])):
        G=sum(val*(T-t[i]) for i,val in bj.items())
        F=19+sum(val*(T-t[i])**2 for i,val in bj.items())
        assert sum(t[i]*val*(T-t[i]) for i,val in bj.items())-T*G==19-F
        assert abs(G)>sum(map(abs,bj.values()))*(R+r)
        w0,sl,ew,es=(a[j],slope[j],dw,ds) if j<20 else (Q(0),Q(-1),Q(0),Q(0))
        if j<20:
            assert min(w0-ew,w0-ew-bound*(sl+es))>0
            assert max(w0+ew,w0+ew-bound*(sl-es))<1
        top=sorted(i for i in ideal if not x['fut'][i]&ideal)
        out.append(dict(Nr=j+1,Maximum=top,Zeitmitte=str(T),
                    Gewicht_bei_Null=[sr(w0-ew),sr(w0+ew,up=True)],
                    Abzugsfaktor=[sr(sl-es),sr(sl+es,up=True)],
                    J_durch_w_Vorzeichen=-1 if G>0 else 1))
    return dict(Zustand='S1_26_2001/1000000',Hilfsorte=20,Zeit_Radius=str(r),
                Normfehler_oben=sr(q,44,True),Gewichtsfehler_oben=sr(dw,44,True),
                Steigungsfehler_oben=sr(ds,44,True),
                erste_Null_Nr=k+1,Grenze_eta=[sr(L),sr(H,up=True)],
                eta_gesichert_bis=str(bound),Alle_Steigungen_ungleich_Null=True,
                Quotientenklassen=17,Gruppe=sorted(group),Minimale_Aenderungen=16,
                Grenze_vier_fest_offen=[sr(low),sr(high,up=True)],
                Danach_bis_9e_5_minimal=19,
                Abstand_18=[sr(z-t[18]-r-R),sr(z-t[18]+r+R,up=True)],Spalten=out)
