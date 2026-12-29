# N499–N538 nachrechnen

Im entpackten Verzeichnis X6_SCALE_N499_N538 ausführen. Getestet mit Python 3.12, nur Standardbibliothek, kein Netz und keine Zufallszahlen.

    python3 -IBS verify.py

[Entscheidung](Entscheidung.md) · [40 Schritte](Herleitung.md) · [Prüfplan](Pruefplan.md)

Der Prüfer kontrolliert SHA-256, die Schrittfolge, die Kettenrechnung und vier neu erzeugte Datensätze. Er gleicht auch die ungerundeten Intervalle der lokalen Lösung mit den auf acht Nachkommastellen gerundeten Ergebnissen des vollständigen Kerns ab. Die analytischen Beweise sind im Text nachzuvollziehen.

* ketten.py prüft N506 und den gemischten Hesse-Eintrag mit exakter Extrapolation.
* gegenprobe.py berechnet die zwei neuen Spalten in rationalen Intervallen. Datenfelder siehe N518.
* familie.py liest die geprüften Zeitintervalle aus gegenprobe.json und berechnet alle 45 Ordnungen neu. Jede Zeile nennt die zwei X-Eltern, zusätzliche Y-Eltern, geänderte alte Orte und die vorzeichenbehaftete grösste Absolutreaktion. Indizes ab null.
* bilanz.py halbiert separat mit dem vollständigen Kern für vier Zusatzeltern. In bilanz.json ist sender 0 für A, 1 für B. on ist eins bei Kopplung, delta ist die Eingabe in Tausendsteln. fixed hält die neuen Zeiten am jeweiligen Nullwert, adjusted bestimmt sie erneut. x, y, mx, my, dm, rx, ry, p und peak geben Zeiten, Modellmassen, Änderung von m_Y, Reaktionen X, Y, am ersten p und am betragsgrössten Ort an. changes enthält Ort, Rolle und Differenz zur gleich präparierten Ausgangsordnung, net deren Summe vor Rundung. reactions und weights enthalten die 200 Ortswerte.
* regel.py prüft den gesonderten Schichtversuch in Bruchrechnung. regel.json nennt die Bahngrössen, unter low und high die Gesetze A und B, ihre lokalen Einsatzprofile, Wahrscheinlichkeiten und die Erfolgsrate win. Die Referenzschranken beziehen sich auf eine einzelne neue Spalte.

Der [Kern von N498](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/e5ae89a99a159ffb38bf09429ca3acb3e5768d20/research/rax_cqg/dust_collapse/x6_scale_n459_n498_v1_0/pruefung) ist unverändert. Sein einleitender Kommentar beschreibt die Erstverwendung. Der alte Prüfer wurde separat ausgeführt. Die beiden Vollrechnungen teilen den Kern. Die rationale Gegenrechnung verwendet eigene Arithmetik und eigene Vorfahrenmengen, aber dieselben Modellparameter. Alle Tests sind projektintern. Code unter Apache-2.0 gemäss LICENSE und NOTICE.
