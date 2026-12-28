# NS16–NS18 · Welche Beobachtung trennt die verbleibenden Erklärungen?

Dieser Plan gilt für einen bereits gemeldeten Impuls oder eine gemeldete anhaltende Lageänderung. Der Signalverlauf allein identifiziert die Ursache nicht. Das Labor stellt deshalb sieben mögliche Erklärungen nebeneinander und wählt einen Vergleich aus vorhandenen Aufzeichnungen. Ein Modell liefert nur Aussagen unter seinen Annahmen. Weitere Ursachen und Mehrfachfehler bleiben offen.

## NS16 · Prüfaufbau und Vorhersagen

Angenommen werden eine überwachte Quelle, ein Messort hinter dem Quellenmonitor und zwei gleich empfindliche Sensoren am selben Ort. Die Sensoren haben getrennte Leitungen und Vorverstärker. Ihre Signale erreichen denselben Wandler. Ein dritter Eingang dieses Wandlers erhält ein bekanntes konstantes Referenzsignal. Der Quellenmonitor zeichnet separat auf. Die gespeicherten Rohspuren stehen vor der untersuchten digitalen Auswertung zur Verfügung.

**Wichtig für einen Vergleich.** Die Messung muss dieselbe Episode und denselben Betriebszustand abdecken. Vergleichszeit, erlaubte Verzögerung, Richtung, Nachweisgrenze und Fenster sind vor dem jeweiligen Vergleich zu bestimmen. Bei schwachen Änderungen kann eine Detektormeldung deutlich später als der Beginn eintreffen. Ein brauchbares Nein setzt voraus, dass der Vergleichskanal den erwarteten Effekt sicher hätte zeigen können. Fehlen diese Voraussetzungen, ist der Vergleich als nicht auswertbar einzutragen. Einzelne hochgeladene Reihen enthalten die zusätzlichen Kanäle im Allgemeinen nicht.

| ID | Aufwandspunkte | Beobachtung für Ja |
|---|---:|---|
| `raw` | 1 | Der Effekt ist bereits in den ursprünglichen Messwerten der Primärspur erkennbar. |
| `twin` | 2 | Auch die Rohspur des unabhängigen zweiten Sensors am selben Ort zeigt ihn. |
| `source` | 3 | Der unabhängig erfasste Quellenmonitor zeigt den zeitlich passenden Effekt. |
| `blank` | 2 | Auch der konstante Referenzeingang des Wandlers zeigt ihn. |
| `replay` | 3 | Nur die damalige Auswertung erzeugt den Effekt auch auf einem geeigneten unauffälligen Kontrollsignal. |

Der letzte Test ist ein kontrollierter **Offline-Vergleich**. Derselbe geprüfte Kontrollvektor wird mit der damaligen Software und einer unabhängig geprüften Referenzauswertung verglichen. Zeitstempel, Ausgangszustand und alle übrigen Bedingungen bleiben gleich. Die Hypothese umfasst hier nur einen reproduzierbaren, an den Zeitpunkt gebundenen Fehler. Eingabeabhängige Softwarefehler können andere Muster ergeben. Das Labor startet weder die Software einer Anlage noch eine Messung.

Die folgenden Muster sind explizite Modellannahmen. Sie wurden weder aus den Lagerdaten noch aus den Hanford-Fenstern gelernt. 1 bedeutet Ja, 0 bedeutet Nein.

| Hypothese | Rohspur | Zweiter Sensor | Quelle | Referenz | Offline-Vergleich |
|---|---:|---:|---:|---:|---:|
| Signal von der Quelle | 1 | 1 | 1 | 0 | 0 |
| Lokale physische Änderung am Messort | 1 | 1 | 0 | 0 | 0 |
| Primärsensor | 1 | 0 | 0 | 0 | 0 |
| Primäre Signalleitung | 1 | 0 | 0 | 0 | 0 |
| Gemeinsamer additiver Wandlerfehler | 1 | 1 | 0 | 1 | 0 |
| Reproduzierbarer Auswertefehler | 0 | 0 | 0 | 0 | 1 |
| Einmaliger Fehler im exportierten Datenprodukt | 0 | 0 | 0 | 0 | 0 |

**Beispiel.** Die Primärrohspur zeigt den Impuls, der zweite Sensor zeigt ihn trotz gesicherter Empfindlichkeit nicht. Sensor und primäre Signalleitung bleiben ununterscheidbar. Selbst fünf vollständige Antworten lösen diese Verwechslung nicht. Eine zusätzliche unabhängige Aufzeichnung vor der Leitung könnte helfen. Sie gehört nicht zu den fünf Tests.

## NS17 · Auswahl nach grösstem verbleibendem Aufwand

Jeder Vergleich hat vier mögliche Eingabestände. Ein nicht angegebenes Feld ist noch prüfbar. Die Zeichen `1` und `0` legen belastbare Beobachtungen fest. Das Zeichen `?` macht den Vergleich unverfügbar, ohne eine Hypothese auszuschliessen. Eine unklare Beobachtung gehört zu `?`. Die Punkte sind angenommene Kosten, keine gemessenen Zeiten, Risiken oder Preise. Die Spalten können in beliebiger Reihenfolge und ohne gegenseitige Beeinflussung ausgewertet werden.

Seien H die kompatiblen Hypothesen, T die noch verfügbaren Tests und H(t,b) der Teil mit Antwort b auf Test t. Ein Test ist trennend, wenn beide Antworten in H vorkommen. Ohne solchen Test beträgt der verbleibende Aufwand null. Sonst berechnet [planner.js](planner.js) den Wert

    C(H,T) = min über trennende t aus T von
             Kosten(t) + max über b aus {0,1} von C(H(t,b), T ohne t).

Jede Verzweigung entfernt einen Test. Induktion über die Anzahl verbleibender Tests liefert den minimalen maximalen Aufwand bis alle verbleibenden Hypothesen auf den verfügbaren Spalten übereinstimmen. Bei Kostengleichheit bevorzugt die Implementierung die kleinere Tiefe der bereits kostenoptimal berechneten Teilpläne, danach die Tabellenreihenfolge. `depth` misst die maximale Fragetiefe des gewählten Plans. Die Kostenprognose setzt verlässliche Ja-Nein-Ergebnisse der noch verfügbaren Tests voraus. Wird ein Test nachträglich unbrauchbar, beginnt die Planung mit den verbleibenden Spalten neu. Vergeblich aufgewendete Punkte sind im Restaufwand nicht enthalten.

| Ergebnis | Aussage |
|---|---|
| `open` | Ein weiterer Vergleich kann mindestens zwei Kandidaten trennen. |
| `single` | Genau eine der sieben Hypothesen passt. Andere Ursachen ausserhalb des Modells bleiben möglich. |
| `tied` | Die verbleibenden Hypothesen besitzen dieselben vollständigen Muster. |
| `blocked` | Unterschiede bestehen nur noch bei nicht auswertbaren Vergleichen. |
| `conflict` | Kein Muster passt. Angezeigt wird eine Teilmenge widersprüchlicher Angaben mit kleinster Anzahl. |

Eine Beobachtung verändert die Liste der Kandidaten. Welche physische Ursache tatsächlich vorliegt, bleibt eine eigene Forschungsfrage. Das Ausbleiben eines Widerspruchs beweist weder die Zuverlässigkeit der Beobachtungen noch die Vollständigkeit der Liste. Zusätzliche Kontrollmessungen können auch bei `single` sinnvoll sein.

## NS18 · Vollständige Gegenprobe

Der Aufruf `node test_planner.js` prüft alle 4⁵ = 1 024 Eingaben für jede der zwei Alarmarten. Beide verwenden dieselbe logische Struktur. Die zwei Durchläufe sind keine unabhängigen Stichproben. Das zweite Rechenverfahren projiziert auf die noch verfügbaren Spalten, fasst gleiche Muster zusammen und prüft, ab welchem ganzzahligen Budget ein vollständiger Entscheidungsbaum möglich ist. Alle Werte stimmen überein. Alle ausgegebenen Konflikte haben minimale Grösse.

| Ergebnis je Alarmart | Eingaben |
|---|---:|
| Weiterer Vergleich möglich | 250 |
| Ein Modellkandidat | 279 |
| Identische vollständige Muster | 27 |
| Durch fehlende Vergleiche blockiert | 92 |
| Widerspruch | 376 |

**Kostenvergleich.** Eine feste Reihenfolge überspringt ebenfalls bereits erledigte, unbrauchbare und nicht mehr trennende Tests. In der Reihenfolge der Tabelle benötigt sie zu Beginn höchstens acht Punkte. Der berechnete Plan beginnt mit dem zweiten Sensor und benötigt höchstens sieben Punkte in höchstens drei Schritten. In elf der 250 offenen Ausgangslagen spart er gegenüber der Tabellenreihenfolge jeweils einen Punkt. Bei den übrigen 239 ergibt sich Gleichstand.

Unter allen 120 festen Reihenfolgen erreichen 24 schon zu Beginn den gleichen Bestwert von sieben Punkten. Für jede einzelne offene Ausgangslage existiert eine feste Reihenfolge mit gleicher optimaler Leistung. **Keine einzelne feste Reihenfolge ist für alle 250 Ausgangslagen optimal.** Das lässt sich an den erzwungenen ersten Vergleichen zeigen. Jede Zahl setzt danach eine kostenoptimale Fortsetzung voraus.

| Vorwissen | Rohspur zuerst | Zweiter Sensor zuerst | Quelle zuerst | Referenz zuerst | Offline-Vergleich zuerst |
|---|---:|---:|---:|---:|---:|
| Keines | 8 | **7** | 8 | 8 | 10 |
| Quellenmonitor zeigt keinen Effekt | **5** | 6 | entfällt | 6 | 7 |

Beide Anfangstests sind in beiden Fällen trennend. Die beste Wahl wechselt mit dem Vorwissen. Die Zählungen sind weder Wahrscheinlichkeiten noch eine reale Arbeitszeitersparnis.

**Fehlerprobe.** Für jedes der sechs verschiedenen vollständigen Muster wurde jeweils genau eine der fünf Antworten vertauscht. Bei 20 von 30 Änderungen ergab sich ein Widerspruch, bei acht ein falscher Einzelkandidat und bei zwei eine falsche untrennbare Zweiergruppe. Beispielsweise wird eine tatsächliche Quellenänderung bei einem falsch negativen Quellenmonitor als lokale Änderung eingeordnet. Aus diesem Grund darf eine unsichere Antwort nie stillschweigend als Nein behandelt werden.
