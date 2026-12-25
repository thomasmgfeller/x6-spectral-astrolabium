# SPDX-License-Identifier: Apache-2.0
"""I1.33 · Nullort, Informationswege und zulässige Rückwirkungen."""
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__: raise SystemExit('Ohne Optimierung starten.')
R=Path(__file__).resolve().parents[1]/'ref'/'ref'
sys.path[:0]=[str(R/'ref/ref/bestand22'),str(R/'ref/ref/ref/ref/lokal20')]
from fest import eindeutig
import bestand as b
from fest import (Z,sym,Poly,system,S,schalte,beweis,transform,normiere,propose,
                  metriken,sub,lo,hi)


# Angepasst aus I1.20, lokal20/fest.py, test(s, True).
def fields(s):
    dc, ds = Q('1941.875'), Q('.875')
    D = dc+ds*sym(-1)
    a = Q('1.5e-9')*sym(-2)
    del0 = Q('8.96e-12' if s<0 else '5.05e-12')
    delta = del0+Q('1e-14')*sym(-3)
    M = list(schalte('L',dc,s,0)[:3])
    M[2] += (Q('.00635995')+s*Q('.00004045'))*(D-dc)
    for k in (-1,0,1):
        targets = schalte('L',dc+k*ds,s,0)
        assert targets[-1]==2049
        assert all(sub(Poly(M[i]),{-1:Q(k)})==Poly(targets[i]) for i in range(3))
    # I1.19 enthält die Zeile U+V=16. Bei festem U ist nun auch V fest.
    zz = -3+sym(35+s)
    e,c,f,t,w,h,x,sign = system(s,M,D,a,Q(2049),zz)
    assert h[-1]==t[e+1]+t[e+2]-16 and zz==sym(len(x))-3
    assert t[3]==Q(19,6)+zz/S
    h.append(t[e+1]-(8-delta))
    x.append(Q())
    assert len(h)==len(x)==36+s
    assert h[-2]-h[-1]==t[e+2]-(8+delta)
    h0 = [Poly({k:v for k,v in p.items() if all(i>=0 for i in k)}) for p in h]
    L,_,_,_ = beweis(h0,x,len(x))
    y = [L[i].get((),Q()) for i in range(len(x))]
    U = transform(normiere(h,y))
    center = [Poly(v)+Poly({k:a for k,a in row.items() if len(k)==1 and k[0]<0})
              for v,row in zip(y,U,strict=True)]
    F = transform(normiere(h,center))
    r = propose(F)
    m,q = metriken(F,r)
    assert m<Q('.801') and q<Q('.00028') and 0<min(r)<=max(r)<Q('2.2e-7')
    shift = {i:val+sym(i) for i,val in enumerate(center)}
    t,w = ({i:sub(p,shift) for i,p in v.items()} for v in (t,w))
    z = sub(zz,shift)
    d = {i:w[i] if i in (8,9,10) else Poly(1) for i in t}
    A = z-1+t[3]+(9-t[2])/8
    for i in f:
        assert lo(sign[i]*sum(v*(t[i]-t[j]) for (j,k),v in c.items() if k==i),r)>0
    assert all(w[i]==Poly() for i in Z)
    assert all(Q('1e-7')<lo(v,r)<=hi(v,r)<1 for i,v in w.items() if i not in Z)
    assert eindeutig(s,e,c,f,t,w,F,center,r) < Q('.70')
    assert all(lo(t[j]*d[i]-t[i]*d[j],r)>Q('7e-6') for i,j in c)
    assert e == (24 if s<0 else 25) and sign[21] == s
    assert all(sign[i] == -1 for i in (16,19))
    assert 15 in Z and not b.quelle(15,D,a)
    # Die Gewichte an 15 und die Quelllast dort verschwinden. Prüfe J15
    # symbolisch vor Einsetzen einer Lösung und mit unverändertem X_j.
    row = len(f)+[i for i in range(e) if i not in (8,9,10)].index(15)
    # Die Rohvariablen zum Vergleich erneut einlesen.
    _,_,_,times,weights,*_=system(s,M,D,a,Q(2049),zz)
    J15 = sum(v*(weights[j]*(times[j]-times[15]) if j not in (8,9,10)
                 else times[j]-weights[j]*times[15])
              for (i,j),v in c.items() if i==15)
    assert J15==h[row]
    return c,t,w,r


chain=(2,15,16,19,21)
path=tuple(zip(chain,chain[1:]))
eps=Q(1,10**11)


def check_graph(c,t,w,r):
    pred = {j:{i for i,k in c if k==j} for j in t}
    links = {j:pred[j]-set().union(*(pred[i] for i in pred[j])) for j in t}
    def ways(k):
        if k==2:
            return [(2,)]
        return [v+(k,) for i in sorted(links[k]) for v in ways(i)]
    assert ways(21)==[chain]
    assert all(c[a]==v for a,v in zip(path,(1,1-eps,1,1),strict=True))
    assert c[2,16]==-9 and 2 not in links[16]
    assert all(pred[j]==set(chain[:i])|{0,1} for i,j in enumerate(chain[:4]))
    assert t[15]==Poly(b.B+1) and t[2]==Poly(b.B) and not w[15]
    # Ableitungen vor Identifikation der Zielgewichte mit der Lösung.
    for i,j in (*path,(2,16)):
        a,z,m=b.var(i),b.var(j),b.var(j+100)
        term=-Q(1,2)*c[i,j]*m*b.quadrat(z-a)
        assert term.d(i).d(j)==term.d(j).d(i)==c[i,j]*m
        assert term.d(i).d(j).d(j+100)==b.P(c[i,j])
        assert not term.d(i+100)
        assert (not w[j])==((i,j)==(2,15))
    assert lo(t[16]-t[15],r)>1 and lo(t[16]-t[2],r)>2
    assert lo(t[19]-t[16],r)>Q('.999')
    assert lo(t[21]-t[2],r)>Q('3.227') and hi(t[21]-t[2],r)<Q('3.228')
    # Dichtezeilen vor 21. Die Ableitung am ausgewählten Ast ist negativ.
    return tuple((j,tuple(sorted((i,v) for (i,k),v in c.items() if k==j))) for j in (16,19))


def registers():
    old = None
    for s in (-1,1):
        b.zweig(s)
        c,t,w,r=fields(s)
        eq=check_graph(c,t,w,r)
        if s<0:
            old=eq
        else:
            assert eq==old
        for j,decision,pair in (
            (16,'0.044',('0.04729','0.04886') if s<0 else ('0.03930','0.04089')),
            (19,'0.00658',('0.006631','0.006671') if s<0 else ('0.006495','0.006534'))):
            a,h=map(Q,pair)
            assert a<lo(w[j],r)<=hi(w[j],r)<h
            assert min(s*(Q(decision)-v) for v in (a,h))>Q('0.0031' if j==16 else '0.000045')
            print('N'+str(25+(s+1)//2),'| w'+str(j),'in',*pair,'| Schwelle',decision)
    # Gleiche Frühdaten, gleiche Uhren auf beiden Ästen bis 19.
    diff=Q('.04729')-Q('.04089')
    assert diff*(1-eps)>Q('.00639') and diff*9*2==Q('.1152')
    print('PASS | 2 Pfade geprueft, je 5 Paare, 4 Gewichtsintervalle | Antwortabstaende > 0.00639 und > 0.1152')


def free_axis():
    # Die vier Impulse werden zuerst unabhängig variiert.
    times={i:b.var(i) for i in chain}
    reg={i:b.var(i+100) for i in chain}
    moment={k:b.var(k+200) for k in range(4)}
    p=b.var(300)
    trials=0
    for m in (Q(1),Q(2),Q(7,4)):
        E=(p*p)*(1/(2*m))
        act=sum(moment[k]*(reg[j]-reg[i])-moment[k]*moment[k]*(times[j]-times[i])*(1/(2*m))
                for k,(i,j) in enumerate(path))
        for q0 in (0,b.var(301)):
            sol={**{k+200:p for k in moment},
                 **{i+100:q0+p*(times[i]-times[2])*(1/m) for i in chain}}
            assert all(not act.d(k+200).setze(sol) for k in moment)
            assert [act.d(i).setze(sol) for i in chain]==[E,b.P(),b.P(),b.P(),-E]
            assert [act.d(i+100).setze(sol) for i in chain]==[-p,b.P(),b.P(),b.P(),p]
            assert act.setze(sol)==E*(times[21]-times[2])
            for s in (-1,1):
                for nu in (Q(0),Q(1,1024),Q(1)):
                    x={300:s*m*nu,301:s}
                    assert E.setze(x)==b.P(m*nu**2/2)
                    assert sol[121].setze(x)==b.P(s if q0 else 0)+s*nu*(times[21]-times[2])
                    trials+=1
    assert trials==36
    print('PASS | Zusatzachse, 3 Massen, 36 Kontrollen | Uhrantworten (+E,0,0,0,-E)')


if __name__=='__main__':
    registers()
    free_axis()
    print('PASS I1.33 | stationaere Unterscheidung, bedingter Zusatztraeger | P3 HOLD')
