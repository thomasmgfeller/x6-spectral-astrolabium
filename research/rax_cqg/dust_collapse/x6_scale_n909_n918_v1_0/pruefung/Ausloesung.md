# N914 · Schaltweg mit endlicher Gegenwirkung

Nach dem [Beschluss N913](N913.md). [Rechnung](ausloesung.py) · [Ergebnisse](ausloesung.json)

**Bedingt bestätigt.** Eine Nocke kann unter Last einen festgelegten Schaltweg durchlaufen. Im geprüften Modell bleiben alle drei Impulsentscheidungen robust. Die Übertragung des Schaltvorgangs auf einen realen Messkontakt ist weiter offen.

## Konstruktion

Zu jeder der sechs Marken kommt ein frei drehbarer Mitnehmer mit Trägheit eins. Am ersten Signalrotor sitzen die vier Marken für W und Y, am zweiten die zwei für L. Die Schaltgrösse ist die Kompression einer einseitig wirkenden Feder. Für Rotorwinkel θ, Mitnehmerwinkel ψ und feste Gehäuseorientierung Φ = 0 setzen wir in Modelleinheiten

    r = 0,05       κ = 0,0001
    h = (θ−Φ) − r(ψ−Φ) − 0,075 − δ
    U = κ max(h,0)² / 2
    F = κ max(h,0).

Die verallgemeinerten Drehmomente am Rotor, Mitnehmer und Gehäuse betragen −F, rF und (1−r)F. Die Gehäusereaktion bildet den fehlenden Anteil des Drehimpulses ab. Der äussere Halter kompensiert sie ohne mechanische Arbeit bei festem Φ. Die Gleichung des Mitnehmers lautet ψ″ = rF, zum bisherigen Rotordrehmoment kommen alle −F des betreffenden Rotors. Die Orientierung des Gehäuses und die verlustfreie Übersetzung sind zusätzliche Annahmen.

Die Startphase des Signalrotors und der feste Markenfehler δ sind je bis 10⁻⁶ rad ungenau. Jeder Mitnehmer startet unabhängig mit |ψ| ≤ 10⁻⁶ und |ψ′| ≤ 10⁻⁵. Der Schaltweg beträgt 10⁻⁷ ± 5·10⁻⁸ rad. Nach seinem ersten Erreichen erlauben wir weiterhin einen unabhängigen Nachlauf zwischen 0 und 5·10⁻⁸ Zeiteinheiten. Die Feder bleibt bis zum Versuchsende im Eingriff. Die Schaltmeldung selbst ist ein ideal ausgewertetes Ereignis. Für die Datenübertragung und das Schliessen eines nachfolgenden Kontaktes ist dabei keine zusätzliche Last angesetzt. Die Kraft am Schaltpunkt liegt lediglich zwischen 5·10⁻¹² und 1,5·10⁻¹¹ in Drehmomenteinheiten. Das Modell verlangt somit eine hohe Empfindlichkeit.

## Vollständige Lastgrenze bis 0,010

Wir erlauben pro Feder zunächst eine beliebig zeitveränderliche Last in [0 bis 5·10⁻⁶]. Die [Integralrechnung](Integral.md) schliesst an beiden Rotoren des Signalarms die Summen dieser Lasten in voller Rückwirkung ein. Die Lastintervalle gehen sowohl in die Schrittboxen als auch in alle Bernstein-Koeffizienten der jeweiligen Winkelbeschleunigung ein. Die anderen Kräfte hängen weiterhin vom veränderten Zustand ab. Die Rechnung bestätigt 9,94 < θ′ < 10,01 auf der ganzen Zeitspanne. Alle vorbereiteten Fehler aus N912 bleiben bestehen.

Bis zu einem ersten möglichen Austritt aus der angenommenen Lastgrenze gelten mit τ = 5·10⁻⁶ und H = 0,010

    |ψ′| ≤ 10⁻⁵ + rτH = V
    |ψ|  ≤ 10⁻⁶ + HV = B
    h ≤ 12H + 2·10⁻⁶ − 0,075 + rB < 0,046.

Folglich ist F < 4,6·10⁻⁶. Ein solcher Austritt ist ausgeschlossen. Das Feld mit positiver Teilfunktion ist lokal Lipschitz. Die Einschlüsse erlauben die Fortsetzung der eindeutigen Bewegung bis H ohne Annahme eines festen Einschaltzeitpunkts.

## Zeitpunkt und Impulsentscheidung

Der Weg beginnt vor Berührung mit negativem h und endet mit h > 0,024. Wegen h′ ≥ 9,94 − rV > 9 erreicht die Feder den Schaltweg genau einmal. Setzen wir s = 10⁻⁷, D = 2·10⁻⁶ + rB + 5·10⁻⁸ und λ = 5·10⁻⁸, folgt für den Zeitpunkt nach Nachlauf

    (0,075+s−D)/10,01 ≤ t ≤ (0,075+s+D)/9,94 + λ.

Damit liegen alle Abgriffe in [0,007492307192 bis 0,007545543461]. Die beiden Marken eines Paares verwenden denselben Signalrotor. Der gemeinsame Anfangsphasenfehler entfällt für den Zeitunterschied. Der Phasenabstand beim jeweiligen Schalten ist höchstens 2(10⁻⁶ + rB + 5·10⁻⁸), auch bei verschiedenen Mitnehmerbewegungen. Division durch 9,94 und Addition von λ liefern höchstens 2,72335·10⁻⁷ Zeitversatz.

Für die Auslese prüft das Programm vorsorglich das ganze Intervall [0,00749 bis 0,00755] mit dem bisherigen Versatzbudget von 3·10⁻⁷. Die Vergleichseinheit behält ihre bewegliche Mitte. Die Schwellen bleiben wie in [N911](Norm.md). Das Verfahren umfasst alle 15 Profil- und Betriebsartkombinationen mit unabhängigen Fehlern, die Z-Trennung, den gemeinsamen Zeitvergleich der positiven Vorgaben und die erneute Prüfung aller 296 Graphen aus 55 Matrizen. Alle 232 Nein und 64 Ja sind korrekt. Die Graphkräfte bleiben unter 22 325. Die Lasten der Nocken sind zusätzlich am Gehäuse zu halten.

| Ort | Nullbetrag höchstens | Reserve zur ungünstigsten Grenze mindestens |
|---|---:|---:|
| W | 0,000089395 | 0,000108619 |
| Y | 0,000895871 | 0,000929279 |
| L | 0,005211353 | 0,006332085 |

## Arbeit und verbleibende Information

Für einen Mitnehmer mit Feder gilt exakt

    d(ψ′²/2 + U)/dt = Fθ′.

Die Arbeit entstammt dem jeweiligen Signalrotor. Die Zusatzenergie aller sechs Einheiten einschliesslich ihrer anfänglichen kinetischen Energie bleibt unter 6,07856·10⁻⁷. Jede Feder entnimmt bis H einen Drehimpuls J = ∫ F dt. Dessen obere Grenze ist τH. Unter Verwendung des spätesten Abgriffs t_max ergibt bereits das anschliessende Wegwachstum die untere Grenze κ(9,94−rV)(H−t_max)²/2. Damit gilt 2,994·10⁻⁹ ≤ J ≤ 5·10⁻⁸. Der Mitnehmer übernimmt rJ und das Gehäuse den übrigen Anteil. In diesem Versuch wird keine Kontaktwärme erzeugt. Die Federn und Mitnehmer tragen am Ende Zustandsinformation und Energie. Ein Rücklauf oder das Löschen dieser Information ist nicht enthalten.

N914 erweitert die ideale Zeitwahl um eine mechanische Last. Es handelt sich um einen einzelnen Einschluss mit dem Integralverfahren. Die beiden unabhängigen Nachweise aus N913 beziehen sich auf die frühere ideale Auslösung.
