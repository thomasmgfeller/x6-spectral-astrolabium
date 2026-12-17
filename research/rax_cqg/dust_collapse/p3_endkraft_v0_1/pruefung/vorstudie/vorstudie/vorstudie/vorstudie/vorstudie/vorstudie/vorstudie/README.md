# X6 · Lässt sich κ vor Ereignis 8 eichen?

CST-DUST · 17. Dezember 2026 · Interne Modellstudie im Anschluss an [#544](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/544) · P3 HOLD

X6_Kappa.html ist der vollständige, offline nutzbare Bericht. Nachweis.md gibt die Herleitung und die Grenzen der Aussage an. Alle Daten stammen aus synthetischen stationären Gleichgewichten. Es gibt keinen einzigen universellen Messwert von κ für alle Materialien.

## Ergebnis und Vergleich

Im vollständigen Gleichgewicht reichen bei W = 2042 Messungen an strikten Vorgängern von 8. Bei allen 63 Fällen enthält das Eichintervall den vorgegebenen Referenzwert einschliesslich seiner Unsicherheit. Für das Genauigkeitsziel aus der gerundeten κ-Vorgabe von #544 verwenden wir eine Intervallbreite von höchstens 10⁻¹⁵. Der Mittelpunkt hat damit einen Fehler von höchstens 5 · 10⁻¹⁶. Das Vorzeichen von w₉ − w₈ wird gesondert bei W = 2051 mit 14 Zielzeiten geprüft.

| Frühe Meldung | Grösste κ-Breite, obere Grenze | Zielbreite erreicht | Vorzeichen entschieden |
|---|---|---|---|
| Nur κ in [50,160] | 110 | 0/63 | 2/63 |
| A17 | 2,662 · 10⁻³ | 0/63 | 26/63 |
| B17 | 4,121 · 10⁻⁷ | 0/63 | 47/63 |
| A29 | 2,599 · 10⁻¹⁵ | 5/63 | 63/63 |
| A30 | 2,511 · 10⁻¹⁶ | 63/63 | 63/63 |
| B25 | 4,121 · 10⁻¹⁵ | 2/63 | 61/63 |
| B26 | 4,121 · 10⁻¹⁶ | 63/63 | 63/63 |

A verwendet 16 Zeiten und acht Gewichte. B ergänzt drei separat gerundete simulierte Kraftwerte. Die Zahl nach dem Buchstaben gibt die Nachkommastellen der frühen Anzeigen an. Kein gemeldetes Vorzeichen war falsch. Der Genauigkeitsvergleich ist eine hinreichende Zielgrösse, keine notwendige Schwelle. Für A30 und B26 erreicht die gesonderte Kontrolle bei W = 2054 ebenfalls jeweils beide Ziele in 63 Fällen. Die frühere Studie musste κ aus den Referenzparametern vorgeben. Jetzt werden die Intervalle allein aus den erlaubten Messwerten berechnet. Die Rückwirkung und das vorgegebene Endgewicht bleiben unverzichtbare Annahmen der Herleitung.

## Herkunft und Versuchsablauf

- Der Ordner vorstudie enthält alle 125 Dateien aus dem [Archiv in #544](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/64270e4c890aaf1372f925c1c0da94c3ea5c0533/research/rax_cqg/dust_collapse/p3_gewicht_und_uhr_v0_1/X6_Gewicht_und_Uhr_Pruefpaket.zip) unter einem kürzeren Ordnernamen. Die Originaldateien wurden byteweise verglichen. SHA-256 des Quellarchivs ist 1a045d69ac744469526e4136c191a9033632daf89c6b459b9a1cc5c8406cb664.
- S51 bezeichnet die 51 bisherigen Fälle, C4 die vier Gegenbeispiele aus #544 und H8 acht weitere interne Fälle. Die 63 Geschichten umfassen 31 Fälle N25 und 32 Fälle N26. Die κ-Zentren liegen zwischen 64 und 134,5. Es gibt 31 positive und 32 negative Zielunterschiede.
- Die Auswertung wurde an bekannten Fällen entwickelt. Methodenstand.sha256 hält die drei Auswertedateien und Plan.json vor der Erzeugung von H8 fest. Diese interne Festlegung ist keine externe Verblindung oder unabhängige Zeitstempelung. Die zusätzlichen Untersuchungen in schnitt.py und spielraum.py erfolgten nach der Auswahl der Hauptverfahren.
- zusatz.py berechnet vier weitere Materialpaare in beiden Ordnungen. Zur nominalen Präparation bei W = 2048 kommen die in Plan.json angegebenen kleinen Quellenverschiebungen. Danach bleiben alle Parameter über vier Lasten fest. Die numerischen Zentren werden mit 108 Dezimalstellen Rechenpräzision erzeugt. Für alle 32 Gleichgewichte prüft das Programm mit rationalen Zahlen den Radius r = 10⁻⁷⁰. Bei Rest F, Jacobi-Matrix J, Näherungsinverser R und Lipschitz-Schranke L aus dem Modell gilt in der Maximumsnorm α = ‖I−RJ‖ + ‖R‖Lr < 10⁻³⁵ und ‖RF‖ + αr < r. Die Abbildung x ↦ x−RF(x) ist in der jeweiligen Box kontrahierend und selbstabbildend. Positivität der freien Gewichte, kausale Reihenfolge und die Kraftgrenze 10⁻⁷ werden einschliesslich des Radius geprüft.
- struktur.py exportiert die beiden Kantenlisten und gemeinsame Konstanten. versuch.py bildet die Messpakete, entfernt Wiederholungen und übergibt 1 478 verschiedene Meldungen in Hash-Reihenfolge. Die 1 512 Auswertungen ergeben sich aus 63 Fällen mit je 22 Haupt- und zwei Kontrollmessungen. Ein gesonderter Python-Prozess erhält im Arbeitsordner nur die drei Dateien aus eichung und über die Standardeingabe nur die Messungen. Er liest keine Falltabellen. Dies ist eine Trennung des Datenflusses innerhalb desselben Rechners.
- Erst nach Rückgabe der Eichintervalle werden die Referenzen verglichen und die Zielzeiten verwendet. Acht negative Eingabetests prüfen, dass unerlaubte Felder zurückgewiesen werden.

## Reproduktion und Einzelabfragen

Im entpackten Ordner X6_Kappa mit CPython 3.12 und Standardbibliothek ausführen. Getestet mit CPython 3.12.16 unter Linux. Der Rechner benötigt keinen Netzzugang. Ausgaben ausserhalb des geprüften Ordners speichern.

    python3 -I -B -S verify.py --jobs 4

Der Lauf prüft alle Dateien gegen SHA256SUMS, verifiziert den Vorgänger über seine Prüfsummen und berechnet die neue Studie erneut. Mit der folgenden Option werden zusätzlich die Berechnungen aus #544 wiederholt. Die noch älteren Archive prüft der Lauf über ihre gespeicherten Inhalte. Die Zahl der Prozesse ist von 1 bis 8 einstellbar.

    python3 -I -B -S verify.py --with-base --jobs 4

Für die reine Integritätsprüfung und für ein einzelnes Beispiel sind diese Aufrufe vorgesehen.

    python3 -I -B -S verify.py --hash-only
    python3 -I -B -S eichung/lesen.py < beispiele/A30.json

Die Beispiele A17, A30 und B26 gehören zu V25−. Dezimalwerte als Zeichenketten übergeben. Die beiden ausgegebenen ganzen Zahlen sind mit 10⁻³⁷ zu multiplizieren. Einheiten und absolute Fehlerradien der Eingabe müssen zu den Modellgrössen passen. Der Status Ordnung bedeutet, dass die betreffende Alternative die Kausalbedingung am Ende verletzt. Kandidat bezeichnet eine verbleibende Möglichkeit.

Ergebnisse.json enthält die Intervalle, Zielvorzeichen und identischen Meldungen. Ein vorangestelltes R kennzeichnet die separate Last 2054. Das Fragezeichen steht für ein nicht entschiedenes Vorzeichen. Schnitt.json fasst die direkten Kontrollen zusammen. Spielraum.json umfasst die nachträglichen Fehlerprüfungen. Dort bedeutet d_force = 0 eine Auswertung ohne separate Kraftanzeige. Prueflauf.txt dokumentiert einen Lauf aus einem frisch entpackten Archiv. Das Manifest umfasst alle Paketdateien ausser sich selbst.
