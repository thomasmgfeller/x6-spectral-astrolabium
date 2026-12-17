# X6 · Federstärken, Messgenauigkeit und Rückwirkung

CST-DUST · 17. Dezember 2026 · Modellversuch mit synthetischen Daten im Anschluss an [#546](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/546) · P3 HOLD

X6_Federstaerken.html enthält einen offline lesbaren Bericht mit interaktivem Vergleich. Nachweis.md beschreibt die Gleichungen, den Nachweis der Gleichgewichte und die Grenzen der Interpretation.

## Hauptbefund

Je 104 Paare × 63 Fälle bei W = 2042 und W = 2054 ergeben 13 104 Gleichgewichte. Über alle Zustände sind 104 832 einzelne Referenzgewichte von ihren jeweiligen Intervallen eingeschlossen. Die grösste Änderung betrifft immer Gewicht 16, das breiteste Intervall immer Gewicht 4. Alle bisherigen Steller bleiben unter 9,143 · 10⁻⁸ bei einer Grenze von 10⁻⁷.

41 Paare senken in allen 126 Vergleichen je Paar die grösste Gewichtsänderung R und die grösste Breite U gegenüber der Basis. Keines der 13 gleich starken Paare erreicht beides. Sieben Paare senken zusätzlich bei der ursprünglichen Rundung den grössten Fehler E der Intervallmitten bei beiden Lasten. Für kein Federpaar sinkt dieser Fehler in jedem Einzelfall.

Unter diesen sieben wurde das Paar mit dem kleinsten lastübergreifenden Höchstwert von R gewählt. Seine Konstanten sind Λ₁ = 144115188075855872 und Λ₂ = 11437713339353641, entsprechend 2 und rund 0,15873016 in Einheiten von 2⁵⁶. Der Vergleich bezieht sich auf die Basis mit zwei Federn der Stärke 2⁵⁶. Die Tabellenwerte sind gerundete Maxima über jeweils 63 Fälle.

| W | Aufbau | R in 10⁻¹² | U in 10⁻²⁶ | E in 10⁻²⁷ | Fälle mit kleinerem E |
|---:|---|---:|---:|---:|---:|
| 2042 | Basis | 96,23393 | 1,2985924 | 6,45515 | – |
| 2042 | Auswahl | 6,48177 | 1,2984617 | 5,28409 | 32 / 63 |
| 2054 | Basis | 96,23315 | 1,2985134 | 5,55163 | – |
| 2054 | Auswahl | 6,48030 | 1,2983827 | 5,34276 | 31 / 63 |

Die unabhängige Bestimmung der acht Gewichte aus den 18 frühen Zeitmarken betrifft den veränderten Zustand. Der grösste Unterschied zum eingespannten Aufbau übertrifft die Intervallbreite weiterhin um etwa den Faktor 5 · 10¹⁴. Eine Messung ohne Rückwirkung ist damit nicht belegt.

## Reproduktion

Das Archiv vollständig entpacken. Die folgenden Befehle werden im Ordner X6_Federstaerken ausgeführt. Verwendet wurden Linux und CPython 3.12.16 mit Standardbibliothek. Die Berechnung benötigt weder Netzwerk noch kostenpflichtige Dienste.

    python3 -I -B -S verify.py --jobs 4
    python3 -I -B -S verify.py --with-base --jobs 4
    python3 -I -B -S verify.py --hash-only

Der erste Aufruf prüft die Integrität und berechnet die neue Studie vollständig nach. Der zweite wiederholt zusätzlich die Berechnungen von #546. Ältere Vorarbeiten sind über Prüfsummen abgedeckt. Der dritte Aufruf prüft nur die Integrität. Die Zahl der Prozesse darf zwischen 1 und 8 liegen. Keine Ausgaben im entpackten Ordner anlegen. SHA256SUMS umfasst alle Dateien ausser sich selbst.

Für eine einzelne Messung genügen die vier Dateien in leser und eine Eingabedatei. Unter beispiele liegen fünf Eingaben und die zugehörigen erwarteten Antworten für den Fall V25− an W = 2042.

    python3 -I -B -S leser/zeiten.py < beispiele/Kandidat.json

Das Feld feder enthält zwei ganze Zahlen. Die Zeitmarken sind als Dezimalzeichenfolgen gespeichert. Die Intervallenden in der Ausgabe sind ganze Zahlen in Einheiten von 10⁻⁴⁸, das Feld kappa bleibt leer. Die Wahl der Prüffälle und des Gitters erfolgte an bekannten synthetischen Daten. Es gibt keine externe Verblindung.

## Quellen und Daten

- vorstudie enthält alle 179 unverändert entpackten Dateien des [Prüfarchivs aus #546](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3855491395971ed731a0c89692b5717902cef306/research/rax_cqg/dust_collapse/p3_fruehe_gewichte_v0_1/X6_Fruehe_Gewichte_Pruefpaket.zip). Die SHA-256-Prüfsumme des ursprünglichen ZIP-Archivs lautet d42938c9a2da547ad5210686dd917d072991153a440e65fae3367e99628acf50.
- raster.py definiert den Suchbereich. A, B und C haben das Verhältnis 12,8 und als erste Stärke das Ein-, Zwei- und Dreifache von 2⁵⁶. Die übrigen Paare werden über die beiden ganzen Zahlen identifiziert. Die Gruppe nennt bei Überschneidungen den ersten Eintrag.
- modellversuch.py berechnet die Gleichgewichte. varianten.py führt die getrennte Zeitinversion und die Kontrollen aus. Für die Basis bei W = 2042 stimmen alle 63 Antworten mit F46 aus #546 überein.
- daten/Faelle.csv enthält je Zustand die Last W, die beiden Federkonstanten L1 und L2, die Fallkennung, die Anzahl N der Ereignisse, die Maxima R, U, E und P sowie die Ereignisse i_R und i_U. P ist die grösste absolute Kraft an den vier bisherigen Stellern.
- daten/Raster.csv fasst je Last und Paar die Maxima und die Anzahl der Verbesserungen gegenüber der Basis zusammen. RU_besser verlangt die gemeinsame Verbesserung beider Grössen im selben Fall.
- daten/Kontrollen.json enthält die Prüfgrenzen sowie Medianwerte, Einzelgewichte, die nachgelagerte κ-Eichung und die Vorzeichenkontrolle für Basis, A, B und C. Die Reihenfolge der Dreierlisten ist R, U, E. Die Skalen für α, β und den linearen Defekt sind in den Schlüsseln angegeben.
- ergaenzung.py erzeugt daten/Empfindlichkeit.csv mit gerundeten Ableitungen für Gewicht 16, den mit 10⁹ multiplizierten Verhältnisgrenzen und oberen Schranken für den linearen Rest über alle acht Gewichte. daten/Zusatz.csv enthält die Zusatzmessungen und die Empfindlichkeit gegenüber ungenau bekannten Federn für die dort ausgewiesenen Paare.
- vergleich.py rekonstruiert alle Maxima und Vergleichszahlen aus den Einzelfällen. daten/Vergleich.json enthält die Listen der günstigeren Paare, die Minima im Raster und die lineare Ausgleichsrechnung. RU und RUE beziehen sich auf die Maxima je Last.
- kandidat.py prüft die ausgewählte Einstellung. daten/Kandidat.json enthält die Ergebnisse für die Phasen, die zusätzliche Differenzuhr und die unsicheren Federstärken. phasen.py vergleicht in daten/Phasen.json alle sieben Paare mit der Basis. U0 und E0 bezeichnen die Basis bei gleicher Rundungsphase.
- R, U, E, P, κ-Breiten, Ableitungen und Restschranken sind in den maschinenlesbaren Daten ganzzahlige Vielfache von 10⁻⁴⁸. Ziel zählt κ-Breiten bis einschliesslich 10⁻¹⁵ und Zeichen die korrekt bestimmten Vorzeichen am separaten Zielzustand. Prueflauf.txt dokumentiert die interne Nachrechnung.
