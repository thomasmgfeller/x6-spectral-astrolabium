# SPDX-License-Identifier: Apache-2.0
"""I1.14. Prüfgerüst. Die beiden Felder bei 21 fehlen im Stamm."""
from pathlib import Path
import sys
from fractions import Fraction as Q
from itertools import product
if not __debug__:raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'ref'/'lauf'),str(ROOT/'ref'/'schluss')]
from ort21 import lese,VOR
from geburt import kind,ausgang,frueh,gamma16,projiziere,S,U,TAU
from schluss import schalte,feld,FENSTER,TAU as QUELLEN,struktur

def wert(p,d,a,W,l,h):
    x=(2*d-l-h)/(h-l)
    y=a/Q('1.5e-9')
    z=100*(W-2049)
    return sum(c*x**(i%32)*y**(i//32%32)*z**(i//1024) for i,c in p.items())

def vorwaerts(P,kinder,tab,s,start,eta):
    assert set(P[21])==VOR
    assert all(int(k[1:])<23 and int(k[1:])!=21 for k in tab)
    t,w,imp={},{},{}
    for j in sorted(P,key=lambda i:(len(P[i]),i)):
        if j==21:
            res=lese({i:t[i] for i in P[j]},w[16],w[19],*start,s)
            t[j],w[j]=res['t21'],res['w21']
        elif j in kinder:
            t[j],w[j],imp[j]=kind({i:P[i] for i in P[j]},{i:t[i] for i in P[j]},w[21],s)
        elif j>=23:
            ((u,b),)=set((t[k],imp[k]) for k in kinder)
            assert kinder<=P[j]
            t[j],w[j]=ausgang(u,b,eta if j==max(kinder)+1 else -eta)
        else:
            w[j]=Q(1,8) if j<4 else Q() if j in QUELLEN else tab[f'w{j}']
            t[j]=Q() if j==0 else tab[f'X{j}']/w[j] if j in (8,9,10) else tab[f't{j}']
    return t,w,res

def lauf(typ,n,netz,d,a,W,eta):
    P,team,kinder,c=netz
    s=2*n-51
    P=dict(P)
    P[n-1]=P[n]=team.union(*(P[i] for i in team))
    alt=feld(typ,s)
    def val(k):
        return wert(alt[k],d,a,W,*FENSTER[typ])
    tab={k:val(k) for k in alt if int(k[1:])<23 and int(k[1:])!=21}
    start=schalte(typ,d,s,0)[:3]
    t,w,out=vorwaerts(P,kinder,tab,s,start[:2],eta)
    assert set(t)==set(w)==set(P)
    assert all(0<w[j]<1 if j not in QUELLEN else w[j]==0 for j in P)
    assert {float(t[i]) for i in (17,20)}=={4.875}
    # Der Vergleich mit den zuvor ausgeschlossenen Werten beginnt erst hier.
    mitte=(t[n-1]+t[n])/2
    diff=abs(w[21]-val('w21'))
    assert diff<Q('2.15e-28') and abs(t[21]-val('t21'))<Q('4.29e-44')
    assert abs(mitte-val(f't{n-1}'))<Q('1.52e-25')
    assert abs(out['z']-t[3])<Q('1.26e-24') and abs(out['v18']-w[18])<Q('3.41e-30')
    assert all(abs(t[j]-val('t'+str(j)))<Q('2.61e-30') and abs(w[j]-val('w'+str(j)))<Q('2.88e-31') for j in kinder)
    soll=dict(enumerate(start))
    soll[3]=S*(t[3]-TAU)-(W-2048)
    soll[7]=S*(t[7]-7)
    for i,v in QUELLEN.items():soll[i]=2*S*(t[i]-v)
    J={i:-soll.get(i,0) for i in range(n-1) if i not in (8,9,10)}
    F={i:Q(19) for i in (4,5,6,11,12,13,14,16,18,19,21,*kinder)}
    assert len(J)+len(F)==2*n-17
    mom=[Q()]*3
    for (i,j),v in c.items():
        assert t[i]<t[j]
        f=v*w[j]*(t[j]-t[i])
        if i in J:J[i]+=f
        if j in J:J[j]-=f
        if j in F:F[j]+=v*(t[j]-t[i])**2
        if i in U and j not in U:
            for k in range(3):mom[k]+=f*t[i]**k
    assert all(J[i]==0 for i in {21}|kinder)
    assert max(map(abs,J.values()))<Q('6.91e-21') and max(map(abs,F.values()))<Q('1.8e-27')
    assert abs(J[20]-J[17])<Q('5.01e-42')
    g=gamma16({i:P[i] for i in P[16]},{i:t[i] for i in P[16]|{16}})
    Qist,Kist=projiziere(mom,g)
    Qs,Ks=frueh(start,W,t[3],w[19])
    assert abs(Qist-Qs)<Q('4.84e-20') and abs(Kist-Ks)<Q('7.74e-19')
    return (t[21],w[21],t[23],w[23],mitte,Qist,Kist,out['det'],diff)

def teste():
    anzahl=zeilen=0
    for n in (25,26):
        netz=struktur(n)
        for typ in 'LBU':
            l,r=FENSTER[typ]
            runs=[]
            for d,a,W in product([l,(l+r)/2,r],[Q('-1.5e-9'),Q(),Q('1.5e-9')],[Q('2048.99'),Q(2049),Q('2049.01')]):
                runs.append(lauf(typ,n,netz,d,a,W,Q(999*(-1)**len(runs),1000)))
            fest=[lauf(typ,n,netz,Q(1941),Q(),Q(2049),e) for e in (Q(),Q(2,3),Q(-1,3))]
            assert len(set(fest))==1
            runs.extend(fest)
            anzahl+=len(runs)
            zeilen+=len(runs)*(2*n-17)
            print(typ,n,'| D=1941, a=0, W=2049 | w21 × 10^16 abgerundet',fest[0][1]*10**16//1,
                  '| max. Differenz zur Tabelle × 10^36 aufgerundet', -(-max(v[-1] for v in runs)*10**36//1),flush=True)
    assert anzahl==180 and zeilen==6120
    print('PASS | 180 Läufe, 6120 Gleichungen, beide Schnittbilanzen. P3 HOLD.')
if __name__=='__main__':teste()
