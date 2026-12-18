# SPDX-License-Identifier: Apache-2.0
"""Alte freie Zeit- und Materialzeilen nach zwei rein eingehenden Schritten.

Vorausgesetzt sind die Kontakte aus #561 mit B8=B9=0 und unveränderten
eingehenden Zeit- und Gewichtszeilen an 10. Die Endkraft B10 bleibt beliebig.
Die Schranken gelten für jede kausale Lösung mit positivem Gewicht. Sie
setzen keinen gelösten Schlusskontakt voraus. Ein freier Kontakt dient
zusätzlich der Vorzeichenkontrolle. Es werden keine Uhren ausgewertet.
"""
from pathlib import Path
import sys

V = Path(__file__).resolve().parent / 'vorstudie'
sys.path.insert(0, str(V))
import versuche as v
from versuche import num, read, total, sq, h, I, B, Band

S = h.a.S
EPS = num('1e-6')
assert Band.a == -EPS.b and Band.b == EPS.b


def inputs():
    # #561 schnitt.py. Die stationären Zustände verwenden nur die Projektion
    # auf die 19 frühen Zeiten und die drei Eingangsparameter.
    times, _ = v.early(2048)
    for name, u in (('P', '-17/500'), ('Z', '0')):
        yield name, times, v.state(times, num(106), num(424), num(u)), True
    src = v.f.load(V / 'daten/Stationaer.json')
    assert sorted(src) == ['25_2048', '26_2048']
    for name, obj in sorted(src.items()):
        p = obj['start']
        H = read(p['H'])
        yield 'N'+name[:2], p['zeit'], v.state(p['zeit'], read(p['k']), H, read(p['A'])/H), False


def incoming7(t, local):
    # #551 Nachweis §§2–3. Die alte freie Zeitzeile wäre -R7+T7=0.
    # Bei hartem t7 ist R7 lediglich die probeweise Auswertung dieser Zeile.
    if local:
        flow = total(num(v.g*q)*(t[7]-t[i]) for (i,j),q in v.q.items() if j == 7)
    else:
        # Die stationären Wege durchlaufen genau eine der vier letzten Kanten
        # nach 7. Nichtnegative Mengen mit Summe M implizieren die Hülle.
        dt = [t[7]-t[i] for i in v.parents[7]]
        assert all(x.a > 0 for x in dt)
        flow = num(v.g*v.M)*I(min(x.a for x in dt), max(x.b for x in dt))
    return v.K*(t[7]-7) + S*(total(num(c)*(t[7]-t[i])
                                  for (i,j),c in v.C.items() if j == 7) + flow)


def case(times, st, local):
    k,H = read(st['k']),read(st['H'])
    t = {int(i):read(x) for i,x in times.items()}
    seq, rows = v.commit(st, (Band,)*2, None)
    t[8],t[9] = (z[0] for z in seq)
    u9 = read(rows[1]['x'][2])
    assert all(read(row[field]).zero() for row in rows for field in ('T','V'))
    assert all(t[7].a > t[i].b for i in (14,18,19,22))
    assert t[9].a > t[8].b and t[8].a > t[7].b
    assert k.a > 0 and H.a > 0 and S.a > 0

    # #553 Nachweis §4. Das gemeldete F des Vorgängers ist die Reaktion
    # -c*w*(t_i-t_a)+delta*p. Für die alte Zeitzeile ist es zu negieren.
    ell = 1+h.a.gM
    R7 = incoming7(t,local)
    A7 = -total(read(r['F']['7']) for r in rows)
    w8,w9 = [S*(1+read(r['x'][1])) for r in rows]
    p8 = k*(read(rows[0]['x'][2])+1-t[8]+t[7])
    assert (A7-(ell*w8*(t[8]-t[7])-p8-9*w9*(t[9]-t[7]))).zero()
    # T7-R7 = A7-R7+16*w10*(t10-t7) > A7-R7.
    if local:
        assert (A7-R7).a > num('0.15307').b

    # #552 Nachweis §5. Direkt an 10 gelten c9=ell und die übrigen
    # Koeffizienten c. Zähler der noch aktiven Orte seit 8 um zwei erhöhen.
    c = {int(i):h.a.degree(n+2) for i,_,n in st['active'] if n+2 <= 3}
    c[8] = h.a.degree(1)
    assert c == {7:16,8:-9,14:-8,18:-8,19:-8,22:-8}
    assert sum(c.values()) == -25 and B < ell.a <= ell.b < 2*B
    q0 = -total(a*(t[9]-t[i]) for i,a in c.items())
    p20 = total(a*sq(t[9]-t[i]) for i,a in c.items())
    assert q0.a > 91*B and p20.b < -363*B

    # Q ist hier eine Hilfsgrösse der alten Zeitzeile, kein Federspeicher.
    # d=t10-t9>0, Q=q0+25*d, P1=-Q+ell*d, P2=p20-2*q0*d-(25-ell)*d².
    # Durch Elimination von U10 in Zeit- und Gewichtszeile folgt
    # w10*(k/S-P1)=k*d-L10-S*(19+P2)/2 > z0 > 0.
    # T9=L10+w10*Q und Q/(k/S-P1)>q0/(k/S+q0). Keine Energieschranke.
    z0 = -EPS-S*(19+p20)/2
    assert z0.a > 0
    floor9 = -EPS + q0*z0/(k/S+q0)
    assert floor9.a > num('0.002286').b

    def bounds(mu_max):
        # #551 §§3–4. Vor 10 ist h9=0. Die alte freie Materialzeile an 9
        # würde h9+H(U9-U10)=0, also mu10=0 verlangen. Alternativ liefert
        # #554 §§2–4 auf der Einheitsbank |mu10|<=sqrt(128), weil u9 vor
        # Kontakt 10 leer ist. Beide Voraussetzungen sind getrennt zu lesen.
        # P2<p20 macht die untere Schranke für w10 strikt.
        u = u9-mu_max/H
        w = S*(1+u-S*(19+p20)/(2*k))
        assert w.a > num('.003721').b
        # Q>q0 und t10>t9
        t9 = -EPS+w*q0
        t7 = A7-R7+16*w*(t[9]-t[7])
        assert t9.a > num('.34064').b and t7.a > num('.08731').b
        if mu_max.norm() == 0:
            assert t9.a > num('.35034').b and t7.a > num('.09058').b
        return dict(BetragMuHoechstens=mu_max, U10Untergrenze=u,
                    w10Untergrenze=w, T9Untergrenze=t9, T7minusR7Untergrenze=t7)

    # Separate Vorzeichenprobe für den freien Abschluss B10=0 mit dem
    # gesamten Lastwürfel. Kein Eingang der vorausgehenden Ausschlüsse.
    _, test = v.commit(st,(Band,)*3,num(0))
    assert rows == test[:2]
    last = test[2]
    t10,v10,u10 = map(read,last['x'])
    d = t10-t[9]
    Q = q0+25*d
    P1 = -Q+ell*d
    P2 = p20-2*q0*d-(25-ell)*sq(d)
    p = k*(u10+1-d)
    w = S*(1+v10)
    mu = H*(u10-u9)
    T9 = ell*w*d-p
    T7 = A7+16*w*(t10-t[7])
    assert d.a > 0 and w.a > 0
    assert (T7+total(read(r['F']['7']) for r in test)).zero()
    assert (T9+read(last['F']['9'])).zero() and (T9-Band-w*Q).zero()
    assert (w*(k/S-P1)-k*d+Band+S*(19+P2)/2).zero()
    assert (mu-read(last['U'])).zero() and (mu-p-k*(u10-v10)).zero()
    assert not mu.zero()
    assert T9.a > floor9.b and (T7-R7).a > 0
    return dict(R7=R7,A7=A7,A7minusR7=A7-R7,U9=u9,Q0=q0,P20=p20,
                T9Untergrenze=floor9,Materialzeile=bounds(num(0)),
                Einheitsbank=bounds(num(128).sqrt()),
                FreieProbe=dict(T7minusR7=T7-R7,T9=T9,V9=-mu,mu10=mu))


def check():
    if not __debug__:
        raise SystemExit('Aktive Assertions erforderlich')
    return {name:case(times,st,local) for name,times,st,local in inputs()}


if __name__ == '__main__':
    for name,r in check().items():
        print('PASS',name,'A7-R7',r['A7minusR7'],'T9 >',r['T9Untergrenze'].a/B,
              'T7-R7 (Bank) >',r['Einheitsbank']['T7minusR7Untergrenze'].a/B,
              'V9 (B10=0)',r['FreieProbe']['V9'])
