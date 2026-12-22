# SPDX-License-Identifier: Apache-2.0
"""I1.7, Gegenprobe B. Eingefrorene Felder und globaler Ausschluss aller angebotenen Enden."""
import json
import sys
from collections import Counter
from itertools import permutations
from math import isqrt, lcm
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prognose import R, REF, Q, TOL, hashwert, vorhersage, wachse
from wachstum import RATEN, S, TAU, quelle
from abschluss import MODEL, DIGEST, sende, angebote, eltern
sys.path.insert(0, str(REF/'ref'/'ref'))
from schalter import schalte

C = 10**11
EXTRA = {(15,16):-1, (16,18):-1, (17,18):-1, (18,7):-1,
         (22,7):-89*C//8, (22,21):19969*C//256}
Z = (15,17,20,22)
X = (8,9,10)


def koeff(p):
    """C mal Schichtkern plus feste Korrekturen, nur von null verschiedene Einträge."""
    assert all(i in p[j] for i,j in EXTRA)
    c = {}
    for j,H in p.items():
        assert j not in H and all(p[i] < H for i in H)
        for i in H:
            r = sum(i in p[k] for k in H)
            v = C*(1,-9,16,-8,0)[min(r,4)] + EXTRA.get((i,j),0)
            if v:
                c[i,j] = v
    return c


def faelle(p,s):
    """Gerichtete Zusätze. Die ursprüngliche Vorgeschichte von T ist bereits entfernt."""
    V = [4,5,6,11,12,13,14,18,21,*range(23,len(p))]
    seen = set()
    for x,y in permutations(V,2):
        if x in p[y] or y in p[x]:
            continue
        q = {j:H|p[x]|{x} if j==y or y in H else H for j,H in p.items()}
        key = tuple(q.values())
        assert key not in seen
        seen.add(key)
        meld = [a for j in q if (a:=sende(j,q,{2:s}))]
        ziele = sorted(tuple(sorted(g)) for g in angebote(meld))
        yield x,y,q,ziele


def ende(q,g):
    h = frozenset(g).union(*(q[i] for i in g))
    assert eltern(h,q)==set(g)
    return {**q, len(q):h}


def fstellen(T):
    return (4,5,6,11,12,13,14,16,18,19,21,*range(23,T))


# Ganzzahlige Intervallschranken für jede hypothetische zulässige Lösung.
# Gespeichert sind untere und obere Grenzen mal M. Eine Uhr muss nicht im Raster liegen.
M = 10**34


def intervall(x,d=0):
    return ((x-d)*M//1, -(-(x+d)*M//1))


assert S==2**21 and Q('1.5e-9')+Q(2050,10**17) < 2*S*Q('1e-15')
START = {0:intervall(0), 1:intervall(1), 2:intervall(2+Q(32,S)),
         **{j:intervall(x,Q('1e-15')) for j,x in TAU.items()}}


class Teilen(Exception):
    """Der Nenner der linearen Gleichung ist noch nicht von null getrennt."""


def wurzeln(row,t):
    # A u² - 2 B u + D = 0, u=M*t_j. Alle Vorgängerzeiten sind nichtnegativ.
    A = b = B = 0
    d = D = 19*C*M**2
    for i,v in row:
        l,r = t[i]
        assert 0<=l<=r
        if v<0:
            l,r = r,l
        A += v
        b += v*l
        B += v*r
        d += v*l*l
        D += v*r*r
    if A==0:
        if b<=0<=B:
            raise Teilen
        vals = [(x//(2*y),-(-x//(2*y))) for x in (d,D) for y in (b,B)]
        return [(min(a for a,_ in vals),max(a for _,a in vals))]
    L = (min(b*b,B*B) if b*B>0 else 0) - max(A*d,A*D)
    H = max(b*b,B*B) - min(A*d,A*D)
    if H<0:
        return []
    lo,hi = isqrt(max(L,0)),isqrt(H)+1
    def durch_A(x,y):
        if A<0:
            x,y = y,x
        return x//A,-(-y//A)
    return [durch_A(b-hi,B-lo), durch_A(b+lo,B+hi)]


def vorbereich(p,rows):
    """2.001 < t3 < 4. Algebraische Schritte im Begleittext."""
    b = Q(2)+Q(32,S)
    u = Q('2.001')
    alt = {0:-8*C, 1:16*C, 2:-9*C, 3:C}
    frei = {i for i in (4,5,6) if dict(rows[i])==alt}
    assert frei and 16-9*b+4>0 and 35-9*b*b-8*(16-9*b)-16<0
    assert 35-9*b*b+4>2 and 2*(16-9*b+u)*100<2
    if dict(rows[11])=={2:-8*C,3:16*C,4:C,5:C}:
        assert 19>16*(u-b)**2
    elif dict(rows[13])=={3:-8*C,4:C,5:C,6:C}:
        assert {4,5,6}<=p[13] and 5*2**2>19
    else:
        assert frei & {4,5} and {4,5}<=p[11]
        row = dict(rows[11])
        assert row.pop(4)==row.pop(5)==C
        assert sum(row.values())>=15*C and sum(map(abs,row.values()))<=81*C
        assert 15*100**2-2*81*6*100-81*36>0 and 15*100>81*6
        # Die übrigen Vorgängerzeiten mit nicht verschwindender Kopplung sind <=6.
        t = dict(START)
        for j in (16,19,18,21):
            assert p[j]<=t.keys()
            u0 = max(t[i][0] for i in p[j])
            w = [(max(l,u0),r) for l,r in wurzeln(rows[j],t) if r>u0]
            assert w
            t[j] = min(l for l,r in w),max(r for l,r in w)
        t[3] = intervall(u)
        assert all(t[i][1]<=6*M for i in row)


def schranke7(p,c):
    """Nur für 18 vor 14, unter der zusätzlichen Annahme t23<=100."""
    T = len(p)-1
    assert 1 in p[7] and 14 in p[7]
    def eingang(i):
        return sum(abs(v) for (h,j),v in c.items() if j==i)
    def ausgang(i):
        return {j:v for (h,j),v in c.items() if h==i}
    assert ausgang(23)=={T:C}
    # H[j] >= w_j*t_j/t7. Einschluss des Endprodukts über J23.
    H = dict.fromkeys(p[7]|{7},1)
    H[T] = 100*(1+Q(eingang(23),C))
    for i,j in ((11,8),(12,9),(14,10)):
        assert i in p[7]
        out = ausgang(i)
        v = abs(out.pop(j))
        H[j] = 1+Q(eingang(i)+sum(abs(q)*H[k] for k,q in out.items()),v)
    L = eingang(7)+sum(abs(q)*H[k] for k,q in ausgang(7).items())
    assert 8*L<C*S


def ausschluss(p,c,zusatz):
    T = len(p)-1
    folge = sorted(fstellen(T),key=lambda j:(len(p[j]),j))
    rows = {j:[(i,v) for (i,h),v in c.items() if h==j] for j in folge}
    assert all(p[j]<=START.keys()|{3}|set(folge[:k]) for k,j in enumerate(folge))
    vorbereich(p,rows)
    mit7 = zusatz==(18,14)
    if mit7:
        schranke7(p,c)
    # Nur wenn sämtliche gekoppelten Zeiten bekannt sind, wird J3 ausgewertet.
    links = [(i,abs(v)) for (i,j),v in c.items() if j==3]
    rechts = [(j,abs(v)) for (i,j),v in c.items() if i==3]
    def offen(t,k):
        if k==len(folge):
            if mit7 and t[23][1]<=100*M and t[14][0]>=8*M:
                return False
            if (3,T) not in c:
                l,h = t[3]
                a = sum(q*(h-t[i][0]) for i,q in links)
                a += sum(q*(t[j][1]-l) for j,q in rechts)
                assert a>=0
                if S*max(6*l-19*M,19*M-6*h)*C > 6*(a+2*M*C):
                    return False
            return True
        j = folge[k]
        unten = max(t[i][0] for i in p[j])
        for l,h in wurzeln(rows[j],t):
            if h<=unten:
                continue
            t[j] = max(l,unten),h
            if offen(t,k+1):
                return True
        return False
    def pruefe(l,h,tiefe):
        try:
            if not offen({**START,3:(l,h)},0):
                return 1
        except Teilen:
            pass
        assert tiefe<30, (zusatz,l,h)
        m = (l+h)//2
        return pruefe(l,m,tiefe+1)+pruefe(m,h,tiefe+1)
    return pruefe(2001*M//1000,4*M,0)


# Feldprobe auf dem gesamten Quader und exakte Kontrolle aller festgelegten Punkte.
def huellen(m,s,T):
    t = dict(START)
    for j in (3,7,*fstellen(T),T):
        a = RATEN[m,s]['t'+str(j)]
        b = sum(v for i,k,l,v in a if i+k+l==0)
        r = sum(abs(v) for i,k,l,v in a if i+k+l>0)
        t[j] = intervall(b,r)
    assert RATEN[m,s]['t4']==RATEN[m,s]['t5']==RATEN[m,s]['t6']
    if s==1:
        assert RATEN[m,s]['t23']==RATEN[m,s]['t24']
    return t


def boxprobe(t,c,T,x,y,ziele):
    if t[x]==t[y]:
        assert {x,y}<={4,5,6} or {x,y}=={23,24}
        art = '='
    elif t[x][1]<t[y][0]:
        art = '<'
    else:
        assert t[y][1]<t[x][0]
        art = '>'
    assert all(t[j][1]<t[T][0] for g in ziele for j in g)
    a = {j:[19*C*M**2]*2 for j in fstellen(T)}
    for (i,j),v in c.items():
        if j not in a:
            continue
        l,h = t[j][0]-t[i][1],t[j][1]-t[i][0]
        low = min(l*l,h*h) if l*h>0 else 0
        high = max(l*l,h*h)
        a[j][0] += min(v*low,v*high)
        a[j][1] += max(v*low,v*high)
    return art,max(max(l,-h,0) for l,h in a.values()),max(max(-l,h) for l,h in a.values())


def vorbereiten(d,orig):
    m,s,T = d['Modus'],d['s'],d['N']-1
    D,a,W = (Q(d[k]) for k in ('D','a','W'))
    past,f,_ = wachse(m,D,a,s,W)
    assert all(past[i]==orig[i] for i in range(T)) and past['T']==orig[T]
    f[T] = f.pop('T')
    assert f[16][1]==Q(d['x']) and f[19][1]==Q(d['y'])
    assert all(f[i][0]<f[j][0] for j in orig for i in orig[j])
    assert all(w==0 if j in Z else 0<w<1 for j,(t,w) in f.items())
    t,w = zip(*(f[j] for j in range(T+1)),strict=True)
    rhs = dict(enumerate(schalte(m,D,s,0)[:3]))
    rhs.update({j:quelle(j,D,a) for j in Z})
    rhs[3] = S*(t[3]-Q(19,6))-(W-2048)
    rhs[7] = S*(t[7]-7)
    # X statt t an den drei freien Ausgängen hält die Nenner klein.
    u = [t[j]*w[j] if j in X else t[j] for j in range(T+1)]
    L = lcm(*(v.denominator for v in (*u,*w,*rhs.values())))
    U = [int(v*L) for v in u]
    V = [int(v*L) for v in w]
    F = {j:19*C*L*L for j in fstellen(T)}
    J = {i:-int(rhs.get(i,0)*L)*C*L for i in range(T) if i not in X}
    sq = {(i,j):(U[j]-U[i])**2 for j in F for i in J}
    fl = {(i,j):(U[j]*L if j in X else U[j]*V[j])-U[i]*V[j] for i in J for j in range(T+1)}
    return t,C*L*L,F,J,sq,fl


def reste(d,c,voll):
    _,den,F,J,sq,fl = d
    a,b = F.copy(),J.copy()
    for (i,j),v in c.items():
        if j in a:
            a[j] += v*sq[i,j]
        if voll and i in b:
            f = v*fl[i,j]
            b[i] += f
            if j in b:
                b[j] -= f
        else:
            assert not voll or j not in b
    return Q(max(map(abs,a.values())),den),Q(max(map(abs,b.values())),den) if voll else Q()


def pruefe(n,modell,daten):
    T,s = n-1,2*n-51
    p = {j:frozenset(i for i,k in modell[str(n)]['E'] if k==j) for j in range(T)}
    grund, = angebote([a for j in p if (a:=sende(j,p,{2:s}))])
    orig = ende(p,grund)
    c0 = koeff(orig)
    gitter = [vorbereiten(d,orig) for d in daten if d['s']==s]
    assert len(gitter)==84 and all(max(reste(d,c0,True))<TOL[2] for d in gitter)
    boxen = [huellen(m,s,T) for m in 'LBU']
    statistik = Counter()
    enden = teile = 0
    minimum,maximum = 10**10,0
    fmin,fmax,jmax = Q(10**10),Q(),Q()
    for x,y,q,ziele in faelle(p,s):
        c = koeff(q)
        art = set()
        for t in boxen:
            z,l,h = boxprobe(t,c,T,x,y,ziele)
            minimum,maximum = min(minimum,Q(l,C*M*M)),max(maximum,Q(h,C*M*M))
            art.add(z)
        z, = art
        statistik[len(ziele),z] += 1
        komplett = []
        for g in ziele:
            ganz = ende(q,g)
            cg = koeff(ganz)
            assert c=={(i,j):v for (i,j),v in cg.items() if j!=T}
            teile += ausschluss(ganz,cg,(x,y))
            enden += 1
            komplett.append(cg)
        if (x,y)==(4,18):
            assert {i:Q(c.get((i,18),0)-c0.get((i,18),0),C) for i in range(T)
                    if c.get((i,18),0)!=c0.get((i,18),0)}=={1:8,2:-16,3:-9,4:1}
            t = gitter[0][0]
            f18 = 19+sum(v*(t[j]-t[i])**2 for (i,j),v in c.items() if j==18)/C
            assert Q('-46.259')<f18<Q('-46.258')
            print(f'N{n} | L, D=1941, a=0, W=2049, Zusatz 4<18, F18',float(f18))
        for d in gitter:
            t = d[0]
            assert z==('<' if t[x]<t[y] else '=' if t[x]==t[y] else '>')
            assert all(t[j]<t[T] for g in ziele for j in g)
            f,_ = reste(d,c,False)
            fmin,fmax = min(fmin,f),max(fmax,f)
            for cg in komplett:
                fv,jv = reste(d,cg,True)
                assert f==fv
                jmax = max(jmax,jv)
        if len(ziele)>1 or (ziele and set(ziele[0])!=grund):
            print('N',n,'Zusatz',x,y,'Angebote',ziele)
    soll = ({(0,'<'):8,(0,'='):6,(0,'>'):2,(1,'<'):15,(1,'>'):14,(2,'>'):7} if n==25 else
            {(0,'<'):17,(0,'='):8,(0,'>'):17,(1,'<'):11,(1,'>'):10,(3,'>'):1})
    assert statistik==soll and enden=={25:43,26:24}[n]
    assert TOL[2]<Q('3.594')<minimum<=fmin<=fmax<=maximum<Q('362.502')
    assert (Q('3.7229')<jmax<Q('3.72291') if n==25 else Q('1.87245')<jmax<Q('1.87246'))
    assert teile=={25:292,26:161}[n]
    print(f'N{n} | (Angebote, Zeitvergleich)',sorted(statistik.items()))
    print('max |F|, Quaderhülle',float(minimum),float(maximum),'Raster',float(fmin),float(fmax),
          'Raster max |J-Soll| bei Angeboten',float(jmax))
    print('PASS',sum(statistik.values()),'Zusätze,',enden,'Abschlüsse ausgeschlossen,',
          teile,'Endintervalle,',len(gitter)*sum(statistik.values()),'Feldproben vor T,',
          len(gitter)*enden,'mit T')


if __name__=='__main__':
    assert hashwert(MODEL)==DIGEST
    roh = (R/'Prognosen.json').read_bytes()
    assert roh==vorhersage()
    daten = json.loads(roh)['Prognosen']
    modell,_ = json.loads(MODEL.read_bytes())
    for n in (25,26):
        pruefe(n,modell,daten)
