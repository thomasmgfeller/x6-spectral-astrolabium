# SPDX-License-Identifier: Apache-2.0
"""Gegenrechnung des Hauptkontakts mit veränderlichem Flugimpuls.

#589 liefert die Lasten, #588 das 14-dimensionale Hamilton-Feld. Der
Zulauf setzt an den analytischen Enddaten der Synchronisierung an.
Freie Zusatzachsen gehen mit ihrer Energie in sämtliche Bilanzen ein.
"""
from math import isfinite
import durchgang
import flug as vor

LASTEN = ('A0', 'A+', 'A-', 'W0', 'W+', 'W-', 'W4')
N = 5120


def frei(q, dauer):
    """Freier Fluss über die angegebene Dauer mit Restschritt."""
    n = int(abs(dauer)*N)
    h = (1 if dauer >= 0 else -1)/N
    for _ in range(n):
        q = vor.schritt(vor.frei, q, h)
    rest = dauer-n*h
    return vor.schritt(vor.frei, q, rest) if rest else q


def versuch(start, arbeit, c, ray, weiter):
    w, eta, v, reserve = (float(ray[k]) for k in ('w', 'eta', 'v', 'reserve'))
    bereit = .75
    assert w > 0 and reserve in (0., 2.)
    speicher = 2*v*v if reserve == 2. else 0.
    einlauf = .5 + 2*v*v + reserve
    assert abs(.5*w*w+2+speicher-einlauf) < 1e-11
    ein, aus, lesen = ((z+.125-eta)/w for z in (0., .5, .625))
    assert .0625-1e-14 <= ein < aus <= .6875+1e-14 and lesen > aus
    assert abs(vor.energie(start)-2-arbeit) < 1e-9

    # Zwischen zwei normalen Zeitschritten kann eine Ereigniszeit liegen.
    # Die Rechnung setzt dort weder den Ort noch die Geschwindigkeit zurück.
    q = (-.125+eta, w) + start + vor.SOLL
    lesezustand = None
    messfehler = energiefehler = 0.
    ereignisse = [(ein, 0.), (aus, .5)]
    if lesen <= bereit:
        ereignisse.append((lesen, .625))
    j = 0
    for i in range(3*N//4):
        t, ende = i/N, (i+1)/N
        while j < len(ereignisse) and ereignisse[j][0] <= ende:
            ziel, ort = ereignisse[j]
            assert ziel >= t
            if ziel > t:
                q = vor.schritt(vor.feld, q, ziel-t)
            t = ziel
            tempo = vor.gemischt(q)[-1]
            messfehler = max(messfehler, abs(q[0]-ort), abs(tempo-w))
            if ort == .625:
                lesezustand = (q[0], tempo, q[8:])
            j += 1
        if ende > t:
            q = vor.schritt(vor.feld, q, ende-t)
        if (i+1) % 8 == 0:
            _, _, Q, B, _, _, _, _, _, tempo = vor.gemischt(q)
            energie = .5*tempo**2 + vor.energie(Q) + vor.energie(B) + speicher
            energiefehler = max(energiefehler, abs(energie-2-einlauf-arbeit))
    assert j == len(ereignisse) and q[0] > .5
    lokal = q[2:8]
    if lesen > bereit:
        # Der örtliche Kopiervorgang kann bereits begonnen haben.
        # Den abgetrennten Träger frei bis zur Messung fortsetzen.
        dt = lesen-bereit
        lesezustand = (q[0]+dt*q[1], q[1], frei(q[8:], dt))
    z, tempo, spur = lesezustand
    auslauf = .5*tempo**2 + vor.energie(spur) + speicher
    rueck = frei(tuple(-x for x in spur), -lesen)
    fehler = {
        'Messflaechen_und_Tempo': max(messfehler, abs(z-.625), abs(tempo-w)),
        'Kontaktenergie_Stichprobe': energiefehler,
        'Ausgangsbilanz': abs(auslauf-einlauf-arbeit),
        'Ruecklesen_sechs_Werte': vor.abstand(start, rueck),
        'Lokaler_Block': vor.abstand(lokal, (0., 0., 4.75, 0., 0., 4.)),
    }
    if weiter:
        fehler['Wiederbereit_W'] = vor.abstand(
            vor.weiterschreiben(lokal, c), (c, 0., 5., 0., 0., 4.))
    assert all(isfinite(x) and x < 1.e-7 for x in fehler.values()), fehler
    return fehler, (ein, aus, lesen, einlauf, arbeit, speicher, auslauf)


def run(old, channel, rays):
    """Eingabeverzeichnisse #589, #588 und Liste der Anflugparameter."""
    assert (old/'daten'/'Durchgaenge.json').is_file()
    assert len(rays) > 0 and len({r['name'] for r in rays}) == len(rays)
    spalten = ('delta', 'v', 'eps', 'reserve', 'w', 'eta')
    daten = ['Last;Strahl;delta;v;epsilon;Reserve;w;eta;u_Eintritt;u_Austritt;'
             'u_Leser;Einlauf;Arbeit;Speicherenergie_aus;Auslauf']
    maximal = {}
    for name in LASTEN:
        basis = durchgang.belastung(name, channel, N)
        for ray in rays:
            fehler, ergebnis = versuch(*basis, ray, name.startswith('W'))
            for k, x in fehler.items():
                maximal[k] = max(maximal.get(k, 0.), x)
            werte = tuple(float(ray[k]) for k in spalten)+ergebnis
            daten.append(';'.join((name, ray['name'])+tuple(
                f'{x:.8f}' if abs(x)>=5e-9 else '0.00000000' for x in werte)))

    def grenze(x):
        return next('1e'+str(i) for i in range(-13, 0) if x < 10.**i)
    info = {
        'Durchgaenge': len(daten)-1,
        'Schritte_pro_Einheit': N,
        'Lasten': list(LASTEN),
        'Strahlen': [r['name'] for r in rays],
        'Maximalfehler_unter': {k: grenze(x) for k, x in maximal.items()},
        'Rechnung': 'RK4 in 14 kanonischen Variablen ab u=0. Teilung an den '
                    'nominellen Messzeiten. Energieprobe alle acht Gitterpunkte. '
                    'Lokale Folgebereitschaft nur bei Lasten W.',
    }
    return info, ('\n'.join(daten)+'\n').encode('utf-8')
