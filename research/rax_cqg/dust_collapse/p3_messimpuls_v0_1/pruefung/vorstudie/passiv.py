# SPDX-License-Identifier: Apache-2.0
"""Rückstellung um U7 im unveränderten Kraftanschluss von #561.

An 8 und 9 wirkt keine Endkraft. An 10 wird lediglich B*(U10-U7)<=0
gefordert. Stetigkeit, Eindeutigkeit und eine Federkennlinie werden nicht
vorausgesetzt. Die Uhrenrechnung gilt für die frühere Impulsbank ohne
zusätzlichen Federweg und ohne Rückgabe an einen mitbewegten Anker.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from abschluss import setup, v, f, h, num, read, sq, I, B as SCALE, Band, S

EPS = num('1e-6')
CAP = num('0.858')
assert Band.a == -EPS.b and Band.b == EPS.b and CAP.a == CAP.b


def force_bounds(st):
    k,H,u7 = map(read,(st['k'],st['H'],st['u']))
    seq,rows = v.commit(st,(Band,)*2,None)
    assert all(read(r[field]).zero() for r in rows for field in ('T','V'))
    u9 = read(rows[1]['x'][2])
    t = {int(i):read(ti) for i,ti,_ in st['active']}
    t[8],t[9] = (z[0] for z in seq)
    c = {int(i):h.a.degree(n+2) for i,_,n in st['active'] if n+2 <= 3}
    c[8] = h.a.degree(1)
    assert c == {7:16,8:-9,14:-8,18:-8,19:-8,22:-8}
    q0 = -sum(z*(t[9]-t[i]) for i,z in c.items())
    p20 = sum(z*sq(t[9]-t[i]) for i,z in c.items())
    a = 24-h.a.gM
    assert q0.a > 91*SCALE and p20.b < -363*SCALE and 0 < a.a <= a.b < k.a
    assert H.a > 0 and S.a > 0 and (1+u7).a > 0

    # d=t10-t9, U=U10, w=w10, p=k*(U+1-d).
    # P1=-q0-a*d, m=k*(U-v10)=S*(19+P2)/2 fällt streng für d>0.
    # p=-w*(q0+a*d)-L, B=H*(U-u9)-p-m(d).
    def m(d):
        assert d.a > 0
        return S*(19+p20-2*q0*d-a*sq(d))/2

    # Feldbeweis ohne Energievoraussetzung. Wäre U>=u7, dann p<eps
    # und d>ell. B wäre strikt positiv, auch im Grenzfall U=u7.
    ell = 1+u7-EPS/k
    min_positive = H*(u7-u9)-EPS-m(ell)
    assert min_positive.a > num('.3839').b
    # B*(U-u7)<=0 schliesst damit U>u7 aus und verlangt B>=0.
    # Bei 0<w<=z gilt d*(k-a*w)=k*(1+U)+w*q0+L.
    # Der Nenner ist positiv. D ist eine obere Schranke für d.
    # Die Gewichtszeile liefert die nächste Schranke z für w.
    stages = []
    z = num(1)
    for _ in range(3):
        assert z.a > 0 and (k-a*z).a > 0
        D = (k*(1+u7)+z*q0+EPS)/(k-a*z)
        end_max = H*(u7-u9)+z*(q0+a*D)+EPS-m(D)
        stages.append(dict(wMax=z,dMax=D,BMax=end_max))
        z = S*(1+u7-m(D)/k)
    assert end_max.b < num('.857924').a < CAP.a and D.b < 2*SCALE

    # Zweiter, unabhängiger Einschluss unter der Energiebilanz von #554.
    # Vor 10 sind die Kanäle t9 und u9 leer. Bei Einheitsmassen und
    # Gesamtenergie 64 gilt |mu10|, |F9,10| <= sqrt(128).
    # F9,10=p-(1+gM)*w*d < p < eps. Schreibe B=H*(U-u7)+X.
    # Dann B*(B-X)<=0. Ein positives X erzwingt 0<=B<=X.
    R = num(128).sqrt()
    U = u9+I(-R.b,R.b)/H
    d = 1+U-I(-R.b,EPS.b)/k
    w = S*(1+U-m(d)/k)
    p = -w*(q0+a*d)-Band
    X = H*(u7-u9)-p-m(d)
    assert X.a > num('.798').b and X.b < num('.946').a
    return dict(U7=u7,U9=u9,Q0=q0,P20=p20,a=a,ell=ell,
                BMinimumFallsUabU7=min_positive,Stufen=stages,Bereich=I(0,end_max.b),
                Bank=dict(U10=U,d10=d,w10=w,p10=p,X=X))


def source(st, end, loads):
    # Die unveränderte Eingangsregel von #561 isoliert je eine Wurzel
    # in (-5000,0),(0,2),(2,5000). Nur die mittlere ist zulässig.
    # Schon der Feldbeweis begrenzt d für rückstellende Lösungen auf (0,2).
    seq,rows = v.commit(st,loads,end)
    assert (read(rows[-1]['V'])+end).zero()
    records = v.run(seq,read(st['H']))
    t,u,x = (s[0] for s in seq)
    d9,d10 = u-t,x-u
    s9,s10 = records[1]['S'],records[2]['S']
    assert d9.a > 0 and d10.a > 0 and s9.a > 0 and s10.a > 0
    err = d9*s10/(d10*s9)-1
    assert err.a > num('.03209').b
    return dict(B10=end,d10=d10,S10=s10,Fehler=err)


def check():
    if not __debug__:
        raise SystemExit('Aktive Assertions erforderlich')
    # Eine Obermenge aller zulässigen Kräfte. Geschlossene Nachbarintervalle
    # teilen ihren Rand ohne Lücke. Jede Rechnung umfasst den ganzen Lastwürfel.
    knots = [0]+[CAP.b//(2**j) for j in range(15,-1,-1)]
    assert knots[-1] == CAP.b and all(x < y for x,y in zip(knots,knots[1:]))
    out = {}
    for tag,st in setup().items():
        bound = force_bounds(st)
        cells = [source(st,I(x,y),(Band,)*3) for x,y in zip(knots,knots[1:])]
        hull = f.hull(c['Fehler'] for c in cells)
        witness = source(st,num(0),('0',)*3)
        out[tag] = dict(Kraft=bound,Streifen=cells,Fehler=hull,
                        FreieNulllast=witness['Fehler'])
    assert set(out) == {'P','Z','W2047','W2049','N25','N26'}
    assert out['Z']['FreieNulllast'].b < num('.032101').a
    return out


if __name__ == '__main__':
    for tag,row in check().items():
        print('PASS',tag,'B10 in',row['Kraft']['Bereich'],
              'Streifen',len(row['Streifen']),'Fehler >',
              (row['Fehler'].a*100000//SCALE)/1000,'%')
