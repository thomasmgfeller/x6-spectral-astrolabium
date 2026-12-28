# N419–458 nachrechnen

Im entpackten Verzeichnis mit Python 3.12 und Node.js 24 ausführen. Keine weitere Bibliothek, kein Netz und kein Zufallsstartwert.

    python3 -IBS verify.py

Der Prüfer verifiziert SHA-256, die 40 Überschriften und die vollständige Tabelle von node test.cjs. Er arbeitet zusätzlich mit dem unveränderten Intervallkern aus [N379–418](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1ffe86ef32cd33b4897711009eea55efe8287f2a/research/rax_cqg/dust_collapse/x6_scale_n379_n418_v1_0/pruefung/). Seine historisch einleitende Beschreibung bezieht sich auf einen früheren Test. Das JavaScript baut die Vorfahrensummen neu auf. Die Python-Gegenrechnung verwendet die geschlossene Formel aus N425 für alle 255 Masken und die Intervallordnung für die zulässigen Beispielrechnungen. Verglichen wird mit absoluter Toleranz 10⁻⁶ gegenüber den auf sieben Nachkommastellen gerundeten Werten. Für die Einteilung der stationären Wurzeln gelten Intervallgrenzen. Gemeinsame Eingabedaten und Modellgleichungen, keine externe Replikation.

## Rohdaten

[Rohdaten.json](Rohdaten.json) enthält die Ergebnisse als Objekt. p und z sind die Stammzeit und die lokale stationäre Zeit. r hat die Spalten Maske, Anzahl Eltern, c, b, Zeitwurzel, gültig hinter der Front, Anzahl beteiligter Orte mit Index modulo 99 unter 77, Masse bei 4,8, Gewichtsprüfung bei 4,8 und Masse an der Wurzel falls hinter der Front. stationary und at48 enthalten die zulässigen lokalen bzw. zeitfixierten Versuche. baseline bedeutet keine Geburt. Die Nullfelder für m und w bezeichnen dort das Fehlen der Spalte. cases enthält die sechs einseitigen und drei gemeinsamen Versuche. changes enthält Index, Name, bisherigen Wert, Änderung und neuen Wert der Reaktion. Die zwei Stämme beginnen bei 0 und 99. Für X bei 198 dient null als Ausgangswert.

multiple enthält i, k, j, ΔS, Gesamtspitze und Lastentscheid. jitter enthält Zeit, Gewinnermaske, besten und zweitbesten Wirkungswert. cross nennt Stammzahl, Zeit in Milliardsteln und ganzzahlige Schranken für |R_X|. symmetry enthält K, Zahl verletzter Umbenennungen, feste Paare bei 0 bis 2 markierten Stämmen und Histogramm nach Zahl fester Paare.

reader.bare ist der verworfene Versuch ohne D. reader.out enthält Sender s (0 für A), Abweichung e, Modus 0 oder 2, Lesezeit t, Masse, Gewicht, Gesamtspitze, Reaktionen X,D,Y und frühere Reaktionen als Index, Ausgangswert, Änderung, Endwert gegenüber dem jeweils präparierten Stamm. alarms enthält Art und ersten und letzten Index je Alarm der vier Testreihen. signal.js aus dem X6 Causal Lab ist unverändert. LICENSE und NOTICE gelten für den Code.

[Entscheid](Entscheidung.md) · [Herleitungen](Herleitung.md)
