# X6 · Die dritte Messgrösse an 8, 9 und 10

X6_Drittgroesse.html enthält den eigenständigen Bericht und den interaktiven Lastversuch. Nachweis.md enthält die Textfassung. Der gemischte Ableitungswert h ist aus Vorgängerzeiten und lokaler Uhr bestimmbar. Die Lastantwort ist bedingt auf die gehaltene Umgebung. Eine physikalische Quelle der absoluten Lasten bleibt offen. P3 bleibt auf HOLD.

## Reproduktion

Im entpackten Ordner X6_Drittgroesse mit Python 3.12 und der Standardbibliothek starten. Keine Python-Optimierung einschalten. Die numerische Prüfung funktioniert offline.

~~~sh
python3 -I -B -S verify.py --data-only
python3 -I -B -S trennprobe.py
~~~

Für Lean 4.24.0 und Mathlib in einer neuen Umgebung mit Git und Elan zunächst die Abhängigkeiten einrichten. Der erste Abruf benötigt Internet.

~~~sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
python3 -I -B -S trennprobe.py
~~~

Mit lean im PATH und Mathlib im LEAN_PATH kann lake env entfallen. Der Referenzlauf verwendet das Quellarchiv des Mathlib-Commits f897ebcf72cd16f89ab4577d0c826cd14afaafc7 ohne Git-Metadaten. Der Prüfer kontrolliert Lean-Version, Lean-Commit und Abhängigkeitsmanifest von Mathlib, bei einem Git-Checkout auch den Mathlib-Commit. Bei knappem Arbeitsspeicher --jobs 1 verwenden.

Der reguläre Lauf prüft die drei Ergebnisdateien, übersetzt alle fünf Lean-Module in einem leeren Verzeichnis und vergleicht den Axiomenbericht. Warnungen führen zum Abbruch. Zulässig sind propext, Classical.choice und Quot.sound. --full wiederholt zusätzlich die numerischen Prüfungen von #538 und dessen Vorstudien. Prueflauf.txt enthält das Protokoll des vollständigen Referenzlaufs mit 22 Dateien vor Ergänzung von Bericht, Text, Anleitung, Protokoll und Zusatzprobe. SHA256SUMS erfasst alle 27 Nutzdateien ausser sich selbst.

## Rechenweg und Daten

- ursprung.py kontrolliert das unveränderte [Prüfpaket aus #538](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/538) mit SHA-256 b5f06534cbe2662b5e99e6b21bfc05ccd518df8747185e46842717588d5d5631. Die älteren Archive sind rekursiv enthalten.
- versuch.py führt Messungen an der Originalwirkung, die Rotation zweier Vorgängerabstände und eine getrennte Newton-Kontrolle aus. Die Steigung wird zusätzlich allein aus den Uhren berechnet. Die Laständerungen beziehen sich auf festgehaltene Vorgänger.
- antwort.py enthält die Auslese und den Lastplan. Eingaben sind p,f,g,h aus Impulse.json sowie die Laständerungen. Die Reihenfolge der Zahlen ist 8,9,10. Intervalle sind Paare dezimaler Zeichenketten mit eingeschlossenen Grenzen.
- studie.py bildet alle Eingaben aus den Quellen, berechnet die Antworten, bildet den SHA-256-Wert von Prognosen.json und vergleicht danach mit den ursprünglichen Zuständen und den 28 gesonderten Lösungen. Alle drei JSON-Dateien werden bytegenau reproduziert. Der Hash belegt keine zeitliche Vorregistrierung.
- Prognosen.json enthält für die 52 Zustände unter base und die 28 neuen Eingriffe unter loads die Zeitänderungen u, Linkdauern p, normierten Gewichte y, Abweichungen d, neuen g und h sowie contrast = w₉−w₈. Der Fallbezeichner ist der SHA-256-Schlüssel aus #538. F8- steht für ΔF₈ = −1/8, G9+ für ΔG₉ = +1/32. FG+ und FG- sind die simultanen Änderungen aus Abschnitt 6.
- Pruefung.json enthält keys für die beiden Referenzen und checks für alle 52 Quellen mit control, target für d, det für [f,g,h], old für [f,g,d], den drei Zweierdeterminanten pivots und der Determinante jacobian. OUT bleibt ausgeschlossen. Unter loads folgen Lasten, Kontraste und Newton-Zertifikate in der Reihenfolge t₈,t₉,t₁₀,w₈,w₉,w₁₀. error ist die grösste Intervallabweichung über die verglichenen Ausgangsgrössen. linear.dual.rows zählt ab null, zuerst N25 und dann N26. switches gibt die Laständerung ΔF₈ am Gleichstand an.
- trennprobe.py prüft die zwei zusätzlichen Fälle bei ΔF₈ = −0,09 durch Intervallrechnung und erneute Newton-Lösung. Dieser separate Lauf folgt auf die Ermittlung der Schwellen. Die Zusatzprobe ist im Abschnitt 6 dokumentiert.
- zert.py erzeugt X6Drei/Zahlen.lean aus gerundeten Mittelpunkten. Die strengeren ungerundeten Schranken und die Kontraktionsprüfung erfolgen in Python. Die fünf Module, X6Drei.lean und Audit.lean werden ohne vorhandene lokale Objektdateien neu übersetzt.

Das interaktive Diagramm verwendet gerundete Werte. Für den überprüfbaren Zahlenvergleich gelten die JSON-Intervalle. Alle Daten sind Modellwerte. Lizenz und Herkunft stehen in LICENSE und NOTICE.
