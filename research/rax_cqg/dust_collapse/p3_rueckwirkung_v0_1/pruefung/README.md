# X6 · Randlasten unter vollständiger stationärer Rückwirkung

X6_Rueckwirkung.html ist der eigenständige interaktive Prüfbericht. Nachweis.md enthält die Textfassung. Die sechs Kettenlasten und die Reaktion am Nebenast folgen aus einer gemeinsamen Lösung mit dem Feld aus #536. Die Wahl des Feldgesetzes und der Materialparameter bleibt eine Voraussetzung. Der Test bei −0,09 aus #539 ist bei freier Rückwirkung in den geprüften Modellen unzulässig. P3 bleibt auf HOLD.

## Reproduktion

Im entpackten Ordner X6_Rueckwirkung mit Python 3.12 und der Standardbibliothek starten. Keine Python-Optimierung einschalten. Die numerische Prüfung funktioniert offline.

~~~sh
python3 -I -B -S verify.py --data-only
~~~

Für Lean 4.24.0 und Mathlib in einer neuen Umgebung mit Git und Elan zunächst die Abhängigkeiten einrichten. Der erste Abruf benötigt Internet.

~~~sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
~~~

Mit lean im PATH und Mathlib im LEAN_PATH kann lake env entfallen. Der Referenzlauf verwendet das Quellarchiv des Mathlib-Commits f897ebcf72cd16f89ab4577d0c826cd14afaafc7 ohne Git-Metadaten. Der Prüfer kontrolliert Lean-Version, Lean-Commit und Abhängigkeitsmanifest von Mathlib, bei einem Git-Checkout auch den Mathlib-Commit. Bei knappem Arbeitsspeicher --jobs 1 verwenden.

Der reguläre Lauf prüft die drei Ergebnisdateien, übersetzt alle fünf Lean-Module in einem leeren Verzeichnis und vergleicht den Axiomenbericht. Warnungen führen zum Abbruch. Zulässig sind propext, Classical.choice und Quot.sound. --full wiederholt zusätzlich die numerischen Prüfungen von #539 und dessen Vorstudien. Prueflauf.txt enthält das Protokoll des vollständigen Referenzlaufs mit 23 Dateien vor Ergänzung von Bericht, Text, Anleitung und Protokoll. SHA256SUMS erfasst alle 27 Nutzdateien ausser sich selbst.

## Inhalt und Leseschlüssel

- paket.py prüft und entpackt das unveränderte [Prüfarchiv von #539](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/539) mit SHA-256 3404bbd54faa14b80626db8a8e8da6d10a86c2eb33428dba39776f629ab59762. Die archivierten älteren Programme und Zustände liegen in der Vorgängerkette.
- gleichgewicht.py löst die reduzierte Ausgangsaufgabe ohne übergebene späte Zielwerte. Die Wahl der Startschätzungen nutzt die bereits bekannte innere Lösungslage. Die ersten drei Anfangszeiten und vorgeschriebenen Gewichte bleiben fest. κ und m werden vorgegeben.
- lasten.py benutzt die quadratische Entwicklung aus #537, prüft die Lastintervalle und vergleicht mit dem vollständigen Modell aus #536. Die Auslese aus 26 früheren Zahlen ist eine nachgelagerte Kontrolle. Die Vergleichsrechnung mit gehaltenen Vorgängern verwendet die sechs aus der freien Lösung gewonnenen Laständerungen und den Leser aus #539.
- grenze.py setzt die ursprünglichen Reaktionen aus #539 als konstante Lasten an und prüft das Lösen der Halterungen. Das ist eine eigene Fragestellung. rechnen.py trennt die beiden Tests und führt die Zusatzproben im Feldmodell aus. Die von Hand gewählte Steifigkeit 105 prüft die Nähe zu einem Vorzeichenwechsel.
- Lastprognose.json ist nach N und κ gruppiert. coefficients sind die auf 30 Stellen festgeschriebenen a,b,c. initial_solution enthält den Ausgangszustand vor Rundung der Präparation. tube enthält die Kurvenkoeffizienten und Komponentenfehler. schur_defects enthält die Defektschranken für den inneren Block, den Block der sechs Variablen und das Gesamtsystem. forecast enthält die Prognosen für W. Die Intervallpaare bei values und changes sind in der Reihenfolge f₈, f₉, f₁₀, g₈, g₉, g₁₀, L_T′ angeordnet. contrast bezeichnet w₉−w₈.
- Rueckprobe.json enthält unter models alle Vergleichsrechnungen. solution enthält erst die N Zeiten, dann die N Gewichte, dann q₈, q₉, q₁₀, q_T. response ist die Änderung von w₉−w₈, same_loads_held der Wert bei denselben Laständerungen mit gehaltenen Vorgängern, factor ihr Quotient gehalten / frei. controls folgt der Reihenfolge 15, 17, 20, 22. early_packet und early_loads dokumentieren die Kontrolle aus den frühen Daten. current misst die Summe der Zeitreaktionen bei 7 bis 10 einschliesslich des Stellers. direct enthält die vier Zusatzproben mit direkter Linklast im Feldmodell.
- Halterungen.json enthält den getrennten Versuch mit den alten Lasten. Der konstante Anker an 7 ist unter anchor angegeben. Die Schlüssel der Einzelproben sind Brüche. Die Lösung besteht hier nur aus N Zeiten und N Gewichten. OUT bedeutet Verletzung der Stellgrenze. Negative Gewichte sind zusätzlich als Ereignisnummern ausgewiesen.
- ziffern.py erzeugt die ganzzahlige Zweitprüfung X6Rueck/Zahlen.lean. Zahlenwerte werden mit 10^15 multipliziert und gerundet. Die strengeren Intervallprüfungen erfolgen in Python.

Die Studie gibt synthetische Modellwerte wieder. Es werden keine externen Messdaten erhoben. Lizenz und Herkunft stehen in LICENSE und NOTICE.
