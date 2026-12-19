# SPDX-License-Identifier: Apache-2.0
"""S4. Rationale Obergrenze für w18, alle vier Wurzelkombinationen.

Vorausgesetzt ist die offene Variante A, H, k=32, W=2049, K>=2**21,
|p_i|<=1e-7. Beide Eingänge 17,20 -> 18 dürfen unabhängig im
Intervall [1-1e-11, 1] liegen. Die Vektoren in Dual.json sind nur
Beweiszeugen, ihre Herkunft ist für die Gültigkeit nicht erforderlich.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json, sys
if not __debug__:
    raise RuntimeError("Ohne Optimierung prüfen.")
ROOT=Path(__file__).resolve().parent
S,D,C=2**21,6*10**40,10**11
EPS=Q(1,C)

def boxes(z,n,model,tau,branch21):
    assert (z.S,z.D,z.C,z.Z)==(S,D,C,(15,17,20,22))
    P,F,O=z.graph(n,model)
    z.struktur(n,P,F,O)  # Referenz, vor den beiden Änderungen
    assert F[18][17]==C-1 and F[18][20]==C
    assert sum(abs(a) for a in O[20].values())<=67*C
    assert not any(i in (8,9,10,n-1) and j not in (8,9,10,n-1)
                   for i,j in model[str(n)]['E'])
    # Die Zulässigkeit der Zeiten an 16,19 und 21 ist vom Paar unabhängig.
    assert all(18 not in P[i] for i in (16,19,21,*z.INNER))
    v,rr=z.vorlauf('H',32,tau,P,F)
    # Beide neuen Wurzeln von F18 mit Störung <=2 epsilon.
    assert sum(F[18].values())>2
    bounds=[]
    for a,b,sg in [(502042329,502042330,-1),(572994294,572994295,1)]:
        l,h=a*(D//10**8),b*(D//10**8)
        assert all(v[i][1]<l for i in P[18])
        assert all(h-v[i][0]<D for i in (17,20))
        assert min(-sg*u for u in z.Fwerte(v,F[18],l))>2*D**2
        assert min( sg*u for u in z.Fwerte(v,F[18],h))>2*D**2
        bounds.append((l,h))
    # Die grobe J3-Schranke wird vor der engen Einschliessung verwendet.
    # F4 verbietet t3>=4, F13 ergibt t4..6,t13<6.
    b=v[2][0]
    assert 1999*D<1000*b<2001*D
    assert 35*D**2<9*(4*D-b)**2 and 18*b-32*D<8*D
    assert 19<5*(6-4)**2
    u=v|{3:(D,4*D),4:(D,6*D),5:(D,6*D),6:(D,6*D)}
    for j,h in [(11,25),(23,30)]:
        assert sum(F[j].values())>0 and z.Fwerte(u,F[j],h*D)[0]>0
        assert z.G(u|{j:(h*D,h*D)},F,j)[0]>0
    assert 3*6+16*25+8*6+16*30+26*4==1050
    assert all(18 not in P[j] for j in z.INNER)
    cuts=[19*D//6+(263*k-1052)*(D//S) for k in range(9)]
    assert cuts[0]<19*D//6+(1-1050)*(D//S)<19*D//6+(1+1050)*(D//S)<cuts[-1]
    v[21]=rr[21][branch21]
    vv=[z.innen(v,P,F,(a,b)) for a,b in zip(cuts,cuts[1:])]
    intervals={i:(min(row[i][0] for row in vv),max(row[i][1] for row in vv))
               for i in vv[0]}
    assert intervals[23][0]>635*D//100
    if n==26: intervals[24]=intervals[23]
    # |J7|<1000*t7 aus den Zeilen 11,12,14,7. Siehe struktur() und Beweis.
    intervals[7]=(69966*D//10000,70034*D//10000)
    for j in (8,9,10):intervals[j]=(69966*D//10000,)*2
    intervals[n-1]=(635*D//100,)*2
    assert set(intervals)==set(range(n))
    return F,intervals,bounds,rr[21]

def pruefe(n,F,v,y):
    assert len(y)==n and all(type(a) is int for a in y)
    y=[Q(a,10**18) for a in y]
    aus=(8,9,10,n-1)
    assert all(y[j]==0 for j in (0,1,2,3,*aus))
    w={0:Q(1,8),1:Q(1,8),2:Q(1,8),3:Q(1,8),7:Q(786361718748578919257229775609,2*10**32),n-1:Q(1,2**20)}
    Z=(15,17,20,22)
    for j in Z:w[j]=Q(0)
    def minimum(row):
        return sum(q*Q(v[i][int(q<0)],D) for i,q in enumerate(row))
    # 0 = sum y_i (J_i - Soll_i). Untere Schranke für diese Summe minus w18.
    fest=[Q(0)]*n
    fest[7]=-S*y[7]
    lower=S*7*y[7]-sum(abs(y[i]) for i in Z)*Q(1,10**7)
    for j in range(n):
        row=[Q(0)]*n
        for i,c in F[j].items():
            a=(y[i]-y[j])*Q(c,C)
            row[j]+=a
            row[i]-=a
        if j in aus:assert row[j]>0
        assert all(i==j or not row[i] for i in aus)
        if j in w:
            fest=[a+w[j]*b for a,b in zip(fest,row)]
        else:
            L=minimum(row)
            if j==18:
                # |t18-ti|<1 und |delta c|<=epsilon für beide Eingänge.
                L-=1+EPS*(abs(y[17]-y[18])+abs(y[20]-y[18]))
            lower+=min(0,L) # 0 < w_j < 1
    return -(lower+minimum(fest))

def check(src=None):
    src=Path(src) if src else ROOT/'quellen'
    assert sha256((src/'zeiten.py').read_bytes()).hexdigest()=='f62eabbdeac922077c6766c418479b9d51c46be4642dd4265fae25d1bb73a2e7'
    raw=(src/'Modell.json').read_bytes()
    assert sha256(raw).hexdigest()=='785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
    sys.path.insert(0,str(src))
    import zeiten as z
    assert Path(z.__file__).resolve()==(src/'zeiten.py').resolve()
    model,tau=json.loads(raw)
    rows=json.loads((ROOT/'Dual.json').read_text())
    certs={(r['n'],r['z18'],r['z21']):r['y'] for r in rows}
    assert len(certs)==len(rows)==8
    result=[]
    for n in (25,26):
        for a,b in [(0,0),(0,1),(1,0),(1,1)]:
            F,v,A,B=boxes(z,n,model,tau["H"]["32"],b)
            vv=v|{18:A[a],21:B[b]}
            U=pruefe(n,F,vv,certs[n,a,b])
            if a==1:assert U<0
            else:
                assert vv[18][1]-v[17][0]<Q(145424,10**6)*D
                assert U<{25:Q('0.014646'),26:Q('0.014565')}[n]
            result.append((n,a,b,-((-U*10**12)//1)))
        du={25:Q('0.014646'),26:Q('0.014565')}[n]*Q('0.145424')
        assert Q('0.002099')*(1-Q(67,S))/du>{25:Q('0.985'),26:Q('0.990')}[n]
    return result

if __name__=='__main__':
    for n,a,b,u in check():
        print('N',n,'Zweig 18/21',a,b,'Obergrenze w18 in 10^-12',u)
    print('PASS | d=2099/10^6 erfordert lambda>0.985 in N25 und lambda>0.990 in N26.')
