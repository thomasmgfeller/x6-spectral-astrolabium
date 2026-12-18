# SPDX-License-Identifier: Apache-2.0
"""Lokale Gegenprobe bei η = 1/131072 für 116_17/4, X1, ±1 Anzeigeschritt.

Die sieben Radintervalle und ihre Energiebilanzen erlauben ein ganzes
Band beliebig kleiner positiver C. Damit erhalten weder 2C noch 15C/8
eine strikt positive Untergrenze. C = 0 dient nur als Grenzpunkt.
Die Probe verwendet die Leserintervalle, keine engeren Rundungszellen.
Sie konstruiert weder ein zweites vollständiges Feld noch eine passende
Vorgeschichte der Bank oder der Winkelmessungen.
"""
from fractions import Fraction as F
import json


def zeuge(ticks):
    """Liefert rationale Grenzen und zwei Endpunkte einer affinen Zeugenfamilie."""
    assert isinstance(ticks, list) and len(ticks) == 7
    assert all(type(n) is int and n > 1 for n in ticks)
    eta = F(1, 131072)
    lam = (1 + eta)**2
    skala = F(1, 10**11) / eta
    # Z_i ist das Intervall der Radenergie unmittelbar nach dem Abgriff.
    Z = [(((n-1)*skala)**2/2, ((n+1)*skala)**2/2) for n in ticks]

    def schnitt(intervalle):
        lo = max(a for a, b in intervalle)
        hi = min(b for a, b in intervalle)
        assert lo < hi
        return lo, hi

    def projektion(start, steigungen):
        # Ein gemeinsames Anfangsniveau muss in drei Intervallen
        # lam**i Z_(start+i) + steigungen[i] C liegen. Paarweiser
        # Schnitt ist für Intervalle notwendig und hinreichend.
        grenzen = []
        for i, j in ((0, 1), (1, 2), (0, 2)):
            a, b = Z[start+i]
            c, d = Z[start+j]
            delta = steigungen[j] - steigungen[i]
            x = (lam**i*a - lam**j*d) / delta
            y = (lam**i*b - lam**j*c) / delta
            grenzen.append((min(x, y), max(x, y)))
        return schnitt(grenzen)

    links = (0, F(1, 4), (1+3*lam)/4)
    rechts = (0, -F(45, 64), -(45+15*lam)/64)
    bereich = schnitt([projektion(0, links), projektion(4, rechts)])
    grenze = F(1, 10**7)
    assert bereich[0] < 0 < grenze < bereich[1]

    def mitte(start):
        null = schnitt([(lam**i*a, lam**i*b)
                        for i, (a, b) in enumerate(Z[start:start+3])])
        return sum(null)/2

    z0, z3, z4 = mitte(0), sum(Z[3])/2, mitte(4)
    frei = 64 - lam*z0
    bank = F(1)
    altlast = frei - bank
    assert altlast > 0

    def rand(C):
        z = [(z0-s*C)/lam**i for i, s in enumerate(links)] + [z3]
        z += [(z4-s*C)/lam**i for i, s in enumerate(rechts)]
        assert all(a < v < b for v, (a, b) in zip(z, Z, strict=True))
        assert min(z) > 60 and lam*max(z) < 64
        # Mittlere Halbhübe verbrauchen p/2 + E/4 und p/2 + 3E/4.
        # E = ||j||²/2, p = <P,j> für einen lokalen Bankzustand P.
        A, B = z[2]-lam*z[3], z[3]-lam*z[4]
        E, p = 2*(B-A), 3*A-B
        assert E > 0 and A == p/2+E/4 and B == p/2+3*E/4
        assert z[0]-lam*z[1] == C/4 and z[1]-lam*z[2] == 3*C/4
        assert lam*z[5]-z[4] == 45*C/64 and lam*z[6]-z[5] == 15*C/64
        verlust = F(0)
        for i, v in enumerate(z):
            anteil = F(min(2, max(0, i-2)), 2)
            kinetisch = bank + anteil*p + anteil**2*E
            feder = C*i*i/4 if i <= 2 else C*(1-F(15*max(0, i-4)*(8-i), 64))
            assert kinetisch > 0 and feder >= 0
            verlust += (lam-1)*v
            assert v + kinetisch + feder + verlust + altlast == 64
        return z, E, p

    # Alle Energien und p sind affin in C. Die beiden Endpunkte genügen
    # für jeden Zwischenwert. Die Cauchy-Schranke gilt gleichmässig.
    a, b = rand(F(0)), rand(grenze)
    emin, emax = sorted((a[1], b[1]))
    pmin, pmax = sorted((a[2], b[2]))
    bedarf = max(abs(pmin), abs(pmax))**2/(4*emin)
    assert bedarf < bank < frei
    return {
        'C_Schnitt': list(map(str, bereich)),
        'C_Zeugenband': ['0', str(grenze)],
        'z_bei_Null': list(map(str, a[0])),
        'z_bei_Obergrenze': list(map(str, b[0])),
        'Impulsenergie': [str(emin), str(emax)],
        'Skalarprodukt': [str(pmin), str(pmax)],
        'Bankbedarf_hoechstens': str(bedarf),
        'Bankenergie': str(bank),
        'Frei_vor_erstem_Abgriff': str(frei),
        'Radreserve_mindestens': str(min(*a[0], *b[0])),
    }


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions erforderlich')
    ergebnis = zeuge([8375463, 8375399, 8375334, 8381638, 8387077, 8387014, 8386951])
    print(json.dumps(ergebnis, ensure_ascii=False, indent=2))
