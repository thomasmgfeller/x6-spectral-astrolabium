# SPDX-License-Identifier: Apache-2.0
"""R+ nach der Zeigerkorrektur. Hauptkontakt und fortgesetzter W-Betrieb.

Profil, Lasten und freie Dynamik aus #588, Lastvorbereitung aus #589,
freier Nachlauf mit Restschritt aus #590. Die Kette übernimmt nach dem
Schreibvorgang alle sechs lokalen Werte ohne Rücksetzen oder Rundung.
"""
import json
from math import isfinite

import flug
import durchgang
import kontakt

N = 2*kontakt.N
# Kennung, Flugtempo c, Flugvorsprung epsilon, Phase delta, Zeigertempo v
STRAHLEN = (
    ('L-', 7/8, -1/16, 1/32, 0.),
    ('L+', 7/8,  1/16, -1/32, 5/4),
    ('H-', 9/8, -1/16, -1/64, 3/4),
    ('H+', 9/8,  1/16, 1/64, -1/2),
    ('M', 1., 0., 0., 1.),
)
KETTE = (('W+', 0), ('W4', 3), ('W-', 1), ('W0', 2))


def zerlegen(q):
    """Neue Ortsrampe. Kappa ist die Ableitung nach dem physischen Ort z."""
    z, pz = q[:2]
    u, v = q[2:8], q[8:]
    a, b, k, dk = flug.profil((32*z-1)/24)
    k, dk = k*(4/3), dk*(16/9)
    Q = tuple(a*i-b*j for i, j in zip(u, v))
    B = tuple(b*i+a*j for i, j in zip(u, v))
    L = sum(u[i]*v[i+3]-v[i]*u[i+3] for i in range(3))
    return u, v, Q, B, a, b, k, dk, L, pz-k*L


def feld(q):
    # Hamiltonfeld von #588 in den 14 physischen Variablen.
    u, v, Q, B, a, b, k, dk, L, dz = zerlegen(q)
    g, f = flug.gradient(Q), flug.gradient(B)
    omega = k*dz
    dpz = dk*dz*L+k*sum(g[i]*B[i]-f[i]*Q[i] for i in range(3))
    du = tuple(m*u[i+3]+omega*v[i] for i, m in enumerate((16, 16, .25)))
    dv = tuple(m*v[i+3]-omega*u[i] for i, m in enumerate((16, 16, .25)))
    pu = tuple(omega*v[i+3]-a*g[i]-b*f[i] for i in range(3))
    pv = tuple(-omega*u[i+3]+b*g[i]-a*f[i] for i in range(3))
    return (dz, dpz) + du + pu + dv + pv


def transport(start, arbeit, C, strahl, w_block, anfangsenergie, n=N):
    """Ab u=0 auf den analytischen Ausgangsdaten der R+-Vorzone."""
    _, c, eps, delta, v = strahl
    ein, aus, lesen = ((z+.125-eps)/c for z in (1/32, 13/32, 5/8))
    assert 1/16 < ein < aus < 11/16 and aus < lesen
    assert abs(flug.energie(start)-anfangsenergie-arbeit) < 1e-8
    eingang = .5*c*c + 2 + 2*v*v
    b0, pb = -4-delta, -4*v
    speicher = pb*pb/8

    q = (-.125+eps, c) + start + flug.SOLL
    ereignisse = [(ein, 1/32), (aus, 13/32)]
    if lesen <= .75:
        ereignisse.append((lesen, .625))
    j = 0
    ortfehler = energiedrift = 0.
    messung = None
    for i in range(3*n//4):
        t, ende = i/n, (i+1)/n
        while j < len(ereignisse) and ereignisse[j][0] <= ende:
            ziel, ort = ereignisse[j]
            assert ziel >= t
            if ziel > t:
                q = flug.schritt(feld, q, ziel-t)
            t = ziel
            tempo = zerlegen(q)[-1]
            ortfehler = max(ortfehler, abs(q[0]-ort), abs(tempo-c))
            if ort == .625:
                messung = q[0], tempo, q[8:]
            j += 1
        if ende > t:
            q = flug.schritt(feld, q, ende-t)
        if (i+1) % 8 == 0:
            _, _, Q, B, _, _, _, _, _, tempo = zerlegen(q)
            E = .5*tempo**2 + flug.energie(Q) + flug.energie(B) + speicher
            energiedrift = max(energiedrift, abs(E-anfangsenergie-eingang-arbeit))
            ortfehler = max(ortfehler, abs(q[0]-(c*ende-.125+eps)), abs(tempo-c))

    assert j == len(ereignisse) and q[0] > 13/32
    lokal = q[2:8]
    if lesen > .75:
        # Lokaler Kopiervorgang und Messung betreffen getrennte Achsen.
        dt = lesen-.75
        messung = q[0]+dt*q[1], q[1], kontakt.frei(q[8:], dt)
    z, tempo, spur = messung
    ausgang = .5*tempo**2 + flug.energie(spur) + speicher
    rueck = kontakt.frei(tuple(-x for x in spur), -lesen)
    b_leser = b0+lesen*pb/4
    v_alt = -pb/4
    delta_alt = -b_leser-4-v_alt*lesen
    eps_alt = .75-tempo*lesen
    fehler = {
        'Ort_und_Tempo': max(ortfehler, abs(z-.625), abs(tempo-c)),
        'Parameter': max(abs(v_alt-v), abs(delta_alt-delta), abs(eps_alt-eps)),
        'Kontaktenergie_Stichprobe': energiedrift,
        'Ruecklesen_sechs_Werte': flug.abstand(start, rueck),
        'Lokaler_Block': flug.abstand(lokal, (0., 0., 4.75, 0., 0., 4.)),
        'Uebertragene_Arbeit': abs(ausgang-eingang-arbeit),
    }
    if w_block:
        lokal = flug.weiterschreiben(lokal, C)
        fehler['Wiederbereit_W'] = flug.abstand(lokal, (C, 0., 5., 0., 0., 4.))
    fehler['Schlussbilanz'] = abs(flug.energie(lokal)+ausgang-anfangsenergie-eingang-arbeit)
    assert all(isfinite(x) and x < 1.e-6 for x in fehler.values()), fehler
    return fehler, lokal, (ein, aus, lesen, b_leser, pb, eingang, arbeit, speicher, ausgang)


def belasten(q, impulse):
    """Neues lokales Zeitfenster 5..9. Tatsächliches R im Anschluss h=g(R−7)."""
    arbeit = 0.
    zeitplan = {round(t*N): p for t, p in impulse}
    assert all(abs(t*N-round(t*N)) < 1e-8 and 6 <= t <= 8 for t, _ in impulse)
    assert len(zeitplan) == len(impulse)
    for i in range(5*N, 9*N):
        if i in zeitplan:
            q, w = flug.last(q, zeitplan[i], False)
            arbeit += w
        q = flug.schritt(flug.frei, q, 1/N)
    return q, arbeit


def grenze(x):
    return next('1e'+str(i) for i in range(-13, 0) if x < 10.**i)


def csv(zeilen):
    return ('\n'.join(zeilen)+'\n').encode('utf-8')


def text(werte):
    return ';'.join(f'{x:.8f}' if abs(x) >= 5e-9 else '0.00000000' for x in werte)


def run(old, channel):
    assert (old/'daten'/'Durchgaenge.json').is_file() and N == 10240
    kopf = ('Last;Strahl;c;epsilon;delta;v;u_Eintritt;u_Austritt;u_Leser;'
            'b_Leser;p_b;Einlauf;Arbeit;Speicherenergie_aus;Auslauf')
    daten, folge = [kopf], ['Kontakt_s;Bereit_s;'+kopf+';Summe_Einlauf;Summe_Arbeit;'
                         'Summe_Auslauf;E_lokal;R_bereit;P_R_bereit']
    max_einzel, max_kette = {}, {}

    def erfasse(speicher, werte):
        for k, x in werte.items():
            speicher[k] = max(x, speicher.get(k, 0.))

    basis = {name: durchgang.belastung(name, channel, N) for name in kontakt.LASTEN}
    for name, (start, arbeit, C) in basis.items():
        for strahl in STRAHLEN:
            fehler, lokal, werte = transport(start, arbeit, C, strahl, name.startswith('W'), 2.)
            erfasse(max_einzel, fehler)
            daten.append(f'{name};{strahl[0]};'+text(strahl[1:]+werte))

    C = basis['W0'][2]
    soll = (C, 0., 5., 0., 0., 4.)
    eingang = ausgang = arbeit_gesamt = 0.
    bereit = soll
    impulse = json.loads((channel/'daten'/'Flug.json').read_bytes())['Beispiele']
    abweichungen = []
    for i, (name, j) in enumerate(KETTE):
        t = 9+5*i
        strahl = STRAHLEN[j]
        # Erst am Anfang der ganzen Kette initialisieren, dann stets weitergeben.
        e0 = flug.energie(bereit)
        start, arbeit = belasten(bereit, impulse[name]['Impulse'])
        fehler, bereit, werte = transport(start, arbeit, C, strahl, True, e0)
        eingang += werte[5]
        arbeit_gesamt += arbeit
        ausgang += werte[8]
        e = flug.energie(bereit)
        fehler['Kettenbilanz'] = abs(2+eingang+arbeit_gesamt-ausgang-e)
        fehler['Arbeit_gegen_Neustart'] = abs(arbeit-basis[name][1])
        erfasse(max_kette, fehler)
        abweichungen.append(grenze(flug.abstand(bereit, soll)))
        summen = (eingang, arbeit_gesamt, ausgang, e, bereit[2], bereit[5])
        folge.append(f'{t};{t+1};{name};{strahl[0]};'+text(strahl[1:]+werte+summen))
    assert max(max_kette.values()) < 1e-6
    info = {
        'Einzelkontakte': len(daten)-1,
        'Kettenkontakte': len(folge)-1,
        'Kette': [f'{a}/{STRAHLEN[j][0]}' for a, j in KETTE],
        'Schritte_pro_Einheit': N,
        'Freier_Nachlauf_und_Ruecklesen_pro_Einheit': kontakt.N,
        'Einzelfehler_unter': {k: grenze(x) for k, x in max_einzel.items()},
        'Kettenfehler_unter': {k: grenze(x) for k, x in max_kette.items()},
        'Bereitschaftsfehler_je_Schritt_unter': abweichungen,
        'Rechnung': '14 kanonische Variablen ab u=0, RK4 mit Teilung an nominellen '
                    'Übertritten. Ort und Energie alle acht Gitterpunkte. Zusatzachse '
                    'frei bis zum Leser. Ab s=5 vier W-Fenster ohne Neuinitialisierung.',
    }
    return info, csv(daten), csv(folge)
