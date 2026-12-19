# X6-SCALE · Kausale Auswahl des A7-Zweigs an Ereignis 18

Forschungsbericht und Offlineprüfung vom 19. Dezember 2026. Grundlage ist der [Existenznachweis #578](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/578) mit festem Stand 5f42122e81c9ce957783d8bf2a1b3d30e4ea1ef4. Endliche Variante A. P3 bleibt auf HOLD.

## Forschungsentscheid

Aus einer symmetrischen Präparation folgt für jede eindeutige, umbenennungskovariante Vorwärtsregel Gleichstand. Eine zufällige Orientierung ist als Zusatzgesetz denkbar. Die stationären Gleichungen liefern weder ihre Wahrscheinlichkeit noch eine autonome Erzeugung des passenden Impulsbetrags.

Für beide geprüften Ordnungen bestimmen am Schnitt vor 8 sechs Gleichungen die drei Ausgangszeiten und drei Gewichte an 8, 9 und 10, sofern eine zulässige Fortsetzung existiert. Die vollständige frühere Geschichte kann daher bei einer unabhängigen späteren Einstellung der Uhr 8 nicht unverändert bleiben. Im geprüften Intervall erfordert konkret der A7-Zweig eine streng mit dieser Uhr wachsende absolute Impulsdifferenz. Bei einer vom früheren Zustand bestimmten Uhr 8 gilt die Annahme eines unabhängigen Eingriffs nicht.

## Lesen

Die Hauptdateien X6_SCALE_A7_Zweigwahl.html und X6_SCALE_A7_Zweigwahl.pdf enthalten denselben Bericht. Die HTML-Fassung enthält zusätzlich die fünf Gewichtstripel und aufklappbare Vergleiche der Ableitungen mit den separat überprüften Endpunkten. Sie verwendet MathML ohne externe Skripte. Forschungsbericht.md und Forschungsbericht.tex sind die Textquellen. Für den optionalen Satz mit XeLaTeX werden Latin Modern und Lato verwendet. Die Nachrechnung benötigt keinen TeX-Satz.

## Reproduktion

Archiv vollständig entpacken und im Ordner mit dieser README ausführen.

    python3 -IBS verify.py

Die Referenzumgebung ist CPython 3.12.16 mit Standardbibliothek. Der Prüfer braucht kein Netzwerk und schreibt keine Rechenergebnisse auf die Festplatte. Er kontrolliert zuerst die SHA-256-Werte einschliesslich des eingebetteten Originalmanifests, führt die alte Vollprüfung in einem eigenen Prozess aus und erzeugt sämtliche neuen Ergebnisse im Speicher. Am Ende müssen acht alte und acht neue Ausgaben bytegleich sein. Die Prüfsummen sind eine Integritätskontrolle. Sie belegen keine externe Begutachtung. Ein abweichender Python-Stand kann die Rechenvorschläge beeinflussen. Die Gültigkeitsentscheidungen basieren auf Brüchen und ganzen Zahlen.

## Beweis- und Datenverzeichnis

| Programm | Ergebnis | Prüfaufgabe |
|---|---|---|
| ordnung.py | Ordnung.json | Markierte und unmarkierte Automorphismen, vorgängerabgeschlossene Mengen, Einschränkungen der zusätzlichen Zweierverteilung und Schranken bei Austauschbarkeit |
| praefix.py | Praefix.json | Zertifikate für 22 Archivfälle mit vorgegebenen Impulsen, exakte gemeinsame Felder und streng getrennte Felder für elf Paare |
| randtest.py | Randvergleich.json | Trennung der archivierten frühen Felder für zehn alte Randaufgaben mit je drei Zuständen. Die Treffergrenzen setzen identische Präparationsgesetze in der jeweiligen Eingabeklasse voraus. |
| retardiert.py | Rueckschnitt.json | Zwei Eingriffe in die Quellreaktionen und eine Hilfsiteration bei eingefrorenen Koeffizienten. Keine physikalische Zeitentwicklung. |
| abstand.py | Abstaende.json | Abstandsbeweis auf 76 Sollzeilen und acht Teilintervallen für Uhr 3, mit beiden Wurzeln an 18 und 21 |
| schnitt.py | Rekonstruktion.json | Symbolische Determinante, Strukturprüfung und Rekonstruktion von 180 Anschlussdaten aus den früheren Feldern an den 30 Zentren |
| fortsetzung.py | Fortsetzung.json | Gemeinsame Box um den neutralen Punkt, Kontraktion für jedes Zweigpolynom, Intervallableitungen, Gegenrechnung des quadratischen Tensors und 30 separat zertifizierte Intervallenden |
| verify.py | Ableitungen.csv | Übersicht der 15 geprüften Zweigfamilien und ihrer Schranken |

Die Kennung N_Endzeit_7_s bezeichnet die Ordnung, den gehaltenen Wert der mit 18 unvergleichbaren Enduhr, sieben pro Variation feste Ausgänge und den Aufteilungsparameter. In den neuen Versuchen wird unter diesen sieben Grössen nur die Zeit an 8 zwischen den Variationen verändert. Die drei Aufteilungen +1, 0 und −1 bedeuten volle Abschwächung von 17, beide gleich und volle Abschwächung von 20. Die beiden letzten Spalten eines Wertepaars in der CSV sind untere und obere Schranke. Alle Ableitungen beziehen sich auf t8. Die Sekanten in Fortsetzung.json stehen in der Reihenfolge Betrag der Impulsdifferenz, mittlere Quellzeit, Gewicht an 16.

## Reichweite und Herkunft

Der Ausschluss unter symmetrischen deterministischen Daten ist ein analytischer Satz. Die Matrix am Schnitt verwendet die bekannte Fortsetzungsstruktur, auch für die Prognose aus dem strikten Vergangenheitszustand. Die Aussage zu genau drei Lösungen gilt ausschliesslich in der pro Familie definierten gemeinsamen Suchbox. Gleichverteilung und Messfehlertoleranzen in Abschnitt 06 dienen der Prüfung einer Zusatzhypothese. Es wird keine stochastische Dynamik aus einer Wirkung abgeleitet.

basis enthält alle 30 unveränderten Dateien des entpackten Prüfarchivs aus #578 samt dessen eigener Dokumentation. intervall enthält die unveränderten Dateien Modell.json und zeiten.py aus dem S4-Archiv. Quellen.json dokumentiert die Versionen. Die zusätzlichen Quelltexte und Berichte folgen der beigefügten Lizenz.
