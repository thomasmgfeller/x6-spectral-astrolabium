# SW184 · Unabhängige Prüfung der Richtungsintegrale

[Prüfplan](Pruefplan.md) · [Gegenrechnung](gegen184.py) · [Rasterdaten](gegen184.json) · [Vorgänger SW174](../sw171_sw180_v1_0/SW174_Beweis.md)

Alle Zeiten in ps relativ zur ankommenden P-Anforderung, auch bei ausgefallenem Schreiben. Spannung in Anteilen des Hubs U, Ladung in Einheiten C_D U, konstante gesamte Knotenkapazität je Versuch. Der Nachweis bezieht sich auf die drei Messmodelle des Plans.

## 1 · Was ideale Richtungsintegrale leisten

Für einen absolut stetigen Verlauf auf [L,H] liefern die positiven und negativen Anteile von v′

    q⁺ − q⁻ = v(H) − v(L)
    q⁺ + q⁻ = TV(v).

Die Differenz hält die Verschiebung fest, die Summe die gesamte Variation. Einzelpfade erst gleichzurichten zählt auch gegenläufige Ströme, die sich am Knoten aufheben. Den Port allein zu messen lässt lokale Quellen und bewegte Gegenelektroden aus. Im Folgenden erhält der ideale Beobachter sogar den gesamten resultierenden Nettostrom. Ein bekannter Endwert bestimmt bei exakten Ladungen den Anfangswert und umgekehrt. Ohne beide bleibt ein additiver Spielraum, soweit ihn die Versorgungsschienen zulassen.

Bei bekanntem Anfang l liegt v(s) für jedes s zwischen l−q⁻ und l+q⁺. Vom Ende h zurückgerechnet gelten h−q⁺ und h+q⁻. Im exakten Fall fallen die entsprechenden Grenzen zusammen. Bei unsicheren Enden und oberen Ladungsgrenzen schneidet man die beiden erweiterten Intervalle mit [0,1]. Genau das ist die Formel C, sofern die Endfehler wirklich höchstens 0,02 betragen und jede tatsächliche Richtungsladung höchstens um 0,03 über ihrem Code liegt. Berührt die Hülle ½, reicht sie für einen eindeutigen Nachweis nicht aus. Ein Veto auf einem Pflichtversuch würde zugleich die Nutzbarkeit verletzen.

Auch bei beiden bekannten Enden verrät die Gesamtvariation die Lage der Abweichung nicht. Auf Basis null verschiebe ein Dreieck mit Höhe 0,52 und Halbbreite 0,001 von −0,01 nach 0. Beide Paare betragen (0,52, 0,52), die Pegel bei 0 sind 0 und 0,52. Bei M = 0,02 liegen sogar beide Spitzen im ersten Teilfenster mit identischen Teilintegralen. Das ist ein Beispiel zur Rekonstruktion, noch kein Konflikt mit einer Pflichtfreigabe. Bei idealem Schnitt M = 0 und bekanntem Anfang ergibt sich dagegen exakt v(0) = l + q⁺_vor − q⁻_vor. Unter einer zusätzlichen Steigungsgrenze S käme bei verschobenem Schnitt höchstens S |δ| zu den Messfehlern hinzu. Eine solche Grenze des lokalen Fehlers fehlt. Auch eine reguläre Flanke kann der Schwelle beliebig nahe sein, falls ihre Lage nicht weiter eingeschränkt ist.

## 2 · Vor und nach der Gleichrichtung

Wird zunächst ideal getrennt, bleibt das Integral jedes Kanals bei anschliessender normierter Mittelung und vollständiger Erfassung aller Nachläufe erhalten. Bei Fensterteilung kann ein Nachlauf die Grenze überschreiten. Im konkreten Modell wird zuerst gemittelt. Hier ist j die Ableitung des kausalen Spannungsmittels über τ. Das Richtungsintegral vor Totzone erfasst deshalb die Variation dieses Mittels je Richtung. Bei τ = 0,20 passen dazu auch die beiden Referenzmittel von C. Das Ziel ist jedoch der momentane belastete Pegel.

Die Totzone kostet höchstens 0,008 je Richtung im ganzen Fenster bzw. 0,004 je Teil. Messfehler und Rundung kosten zusammen höchstens weitere 0,007. Ab |v(s)−v(s−τ)| ≥ 5τ sperrt der Sättigungsalarm, ab einem Integral von 2 der Überlauf. Schon beim Referenzabgriff allein ist die Reserve offen. Mit |v′| ≤ S kann der Mittelungsfehler 0,10 S erreichen, dazu kommen 0,005 Messfehler und 0,005 Rundung. S ≤ 0,10 würde hier genügen. Eine lineare Rampe von 0,95 auf 1 in den letzten 0,20 vor L liefert Mittel 0,975 und bei Messfehler −0,001 den Code 0,97. Dieser lokale Test widerlegt eine generelle Endfehlergrenze von 0,02. Für den folgenden Gegenfall sind die Referenzen sogar ruhig.

## 3 · Ein Vergleich mit der zwingend nutzbaren Serie

Verwende den Arbeitspunkt von SW174 mit allen STARTs bei 5 ns, 36 000 IDs, gesamter Last 40/ln 2 fF bei 25 Ω und ruhenden Gegenelektroden. An Adresse 23 ist b = 0, an 26 ist b = 1. Im gesamten benötigten Nahbereich ±4,24 gilt |v₀−b| ≤ ε = 2⁻⁵⁰⁰. Die vorherige reguläre Flanke fehlt oder liegt selbst am linken Rand mehr als 500 ps zurück, die Zeitkonstante ist 1/ln 2. Die zusätzliche Messlast ist im Arbeitspunkt enthalten.

Setze v₁ = v₀ + Δ mit Δ = (1−2v₀)p. Dazu genügt am unveränderten Treiber die lokale Differenzquelle U(C_D Δ′ + Δ/R) in SI-Einheiten. Im selben defekten C-Zweig bleiben Schienenwahl b und Q wie im intakten Lauf. Alle unabhängigen Messgeräte arbeiten korrekt. Die Mischung hält die Spannung innerhalb der Schienen, der Zustand kehrt exakt zurück. Für die folgenden beiden Profile überschreitet p(0) die Hälfte, also wechselt das Eingangsbit in beiden Polaritäten.

| Profil | p auf [−d,d], ausserhalb null | d | Fläche F |
|---|---|---:|---:|
| SW155_short | 0,75 (1−abs(s)/d) | 0,0000015 | 0,000001125 |
| narrow | 0,52 (1−(s/d)²)³ | 0,000001 | 0,52 d · 32/35 |

Es gilt v₁ = b + (1−2b)p + r mit |r| ≤ ε. Der positive Teil von p(s)−p(s−τ) ist höchstens p(s), der negative dem Betrag nach höchstens p(s−τ). Vertauschen der Polarität vertauscht diese Schranken. Über **jedes** der vorgesehenen Fenster folgt daher

    Integral je Richtung ≤ (F + 16 ε) / 0,18 < 0,00000626
    |j| ≤ (0,75 + 2 ε) / 0,18 < 5.

Weder Überlauf noch Sättigung treten auf. Selbst mit +0,002 bleibt jeder Richtungscode null. Das gilt bei jedem zulässigen Schnitt und jeder zugelassenen Bandbreite. Die ideal getrennten Ladungen wären am Grenzplateau je 0,75 bzw. 0,52. Der Fehler der physischen Ladungsschätzung übersteigt die Reserve 0,03 deutlich.

Für beide Vergleichsläufe wähle identisch nominelle Messfehler null. Die unberührten Referenzen sind l = h = b nach Rundung. A und B bleiben ruhig. C liefert [0, 0,05] bei b = 0 bzw. [0,95, 1] bei b = 1, jeweils auf der gespeicherten Seite und ohne den tatsächlichen gestörten Pegel. Die neuen Codes, Alarmzustände und Ausgabezeiten stimmen überein. Für R aus SW174 genügt die Schranke F/0,24 + 2ε + 0,005 < 0,006. Die übrigen alten Wächter bleiben wie dort unbeeinflusst. Alle anderen Proben und die nachgelagerte Kette erhalten identische Eingaben. Das Argument verwendet den intakten Lauf nur im Beweis. Bei identischen Aufzeichnungen kann auch ein Leser mit Rücklesung und striktem SW16 keine unterschiedliche Entscheidung treffen.

Die Schranken bleiben für immer kleinere d gültig. Der nötige lokale Spitzenstrom kann wachsen. Für dieses Modell gibt es keine vertragliche Obergrenze dafür. Die Konstruktion belegt keine bauliche Realisierbarkeit einer solchen Quelle und keinen Ausschluss anderer Sensoren.

## 4 · Numerische Gegenprobe

Das eigenständige Programm legt die Stützstellen an die Impulsknicke, deren verzögerte Kopien und die Fenstergrenzen. Direkte Mittelpunktsquadratur auf jedem aktiven Stück mit 256 und 1024 Unterteilungen ergibt für die Teilintegrale eine maximale Änderung unter 0,00000018. Das ist ein Konvergenzvergleich. Für die kurzen Fälle trägt die analytische Schranke den Beweis. Je Profil ergeben drei τ, drei Schnitte, drei gleichgerichtete Fehlerwerte und beide Polaritäten 54 Rasterfälle. Für jede Komponente liegen die beiden Fehlerecken wegen Monotonie auch bei unabhängig wählbaren Fehlern an den Extremen.

Nenncodes in Hundertsteln auf dem Grenzplateau bei 23. Die jeweils zwei Werte sind positiv und negativ, bei 26 in umgekehrter Reihenfolge. Die Gesamtwerte werden vor der Rundung zusammengeführt.

| Profil | Ideal je Richtung | Gesamt | Vor | Nach |
|---|---:|---:|---:|---:|
| SW155 | 0,75 | 35 / 35 | 18 / 0 | 18 / 35 |
| SW155_short | 0,75 | 0 / 0 | 0 / 0 | 0 / 0 |
| smooth155 | 0,75 | 34 / 34 | 17 / 0 | 17 / 34 |
| small | 0,52 | 16 / 16 | 8 / 0 | 8 / 16 |
| smooth | 0,52 | 14 / 14 | 7 / 0 | 7 / 14 |
| narrow | 0,52 | 0 / 0 | 0 / 0 | 0 / 0 |
| central | 0,53 | 26 / 26 | 13 / 0 | 13 / 26 |
| triple | 1,1925 | 53 / 53 | 26 / 13 | 26 / 40 |

Bei den Einzelspitzen überlappen die beiden zeitversetzten Stützen bei τ = 0,20 im Inneren nicht. Die ideale Fläche geteilt durch 0,20 abzüglich höchstens 0,002 d liefert eine direkte untere Kontrolle der Gesamtwerte vor Rundung. Die Dreiergruppe hat Variation 2,385 und überlappende Nachläufe. Die Tabelle betrifft die lokalen Messwerte. Alte Sperren bleiben zusätzlich wirksam.

## 5 · Last und Zeit

Die Lasten aus [SW162](../sw161_sw170_v1_0/SW162_Gegenrechnung.md) enthalten die Kopplung bereits. 4096 Eckkombinationen mit dem neuen Abgriff ergeben 21,35 bis 140 fF und bei 20 bis 30 Ω eine Zeitkonstante von 0,427 bis 4,2 ps. Der kapazitive Durchgriff eines Hubs beträgt bei 0,10 fF höchstens 0,004684. Für die neue Last allein wächst die Halbwertszeit um 0,00069315 bis 0,00311917 ps. Gegenüber SW131 beträgt der grösste Zuschlag einschliesslich Transportrest 30 · 1 · ln 2 / 1000 + 0,01 ps. Beim isolierten Sprung ergibt das bedingt 49,98079442 ps. Bei der alten Treiberlücke von 2,891 ps ergeben exp(−2,891/T) mit T = 4,17 und 4,2 dagegen 0,49993091 und 0,50241273. Eine Querung entfällt. Die isolierte Zeitrechnung deckt enge Folgen folglich nicht ab. Auf 5-ns-Kontrollen mit mindestens 330 ps Einschwingen vor den Messfenstern liegt der reguläre Rest unter exp(−330/4,2) und löst lokal keine Ladungssperre aus.

Der Betrag des gemeinsamen Phasenfehlers ist vom Anfang mit 16 + s/10⁶ und von der nächstgelegenen Referenz mit 22 + Abstand/10⁶ begrenzt. Das Minimum gilt auch bei beliebiger Driftumkehr. Bei 32 µs Abstand folgen stetig höchstens 35 zu Beginn, 38 innen und 22,03 im letzten Abschnitt von 60 ns. Mit bedingt 12 lokal ergeben 2 880 060 Rasterproben bei 750 + 1000 k maximal 49,99975 ps und keine Überschreitung. Eine einzelne ID erreicht 28,13975 ps. Die SW75-Gegenkontrolle mit 40 µs und lokal 9 erreicht 50,99975 ps mit 142 000 Überschreitungen. Die gemeinsame Phase fällt im relativen Schnitt weg.

Die kleinste Probenfolgezeit ist 1000 − 0,001 − 24 = 975,999. Bei entgegengesetzten Schnittfehlern bleiben 975,959 und damit mehr als 900. Ab dem spätesten Fensterende bleiben bis zur frühesten Ausgabe nach Transport 190 − 4,02 − 64 = 121,98. Von Reset und Erholung bis zur nächsten frühesten Leerprüfung bleiben 975,999 − 610 − 150 − 110 = 105,999. Zum Anfang bleiben 750 − 50 − 4,24 und zum Ende 250 − 50 − 4,02. Die Abschlusssperre von mindestens 2 µs bleibt erforderlich.

Reproduktion mit Python und Standardbibliothek im Studienverzeichnis.

```sh
python3 -IBS gegen184.py | cmp - gegen184.json
```
