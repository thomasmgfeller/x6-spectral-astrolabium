# X6-SCALE · Kausalmengen und Skalierung

19. Dezember 2026 · Forschungsprüfung 1.0 · Variante A · P3 HOLD

Der eigenständig lesbare Bericht liegt als HTML und PDF vor. Die ausführliche Herleitung der 2D-Rekursion und des Hindernisses für eine Einbettung der Gesamtordnungen steht in [motiv2d/Beweis.md](motiv2d/Beweis.md). Diese Studie überprüft einen Datenaustausch und ein eng umrissenes Erweiterungsgesetz. Eine physikalische Skalierung oder autonome Wahl des A7-Zweiges ist daraus nicht abgeleitet.

## Reproduzieren

Das Archiv vollständig entpacken. Im Verzeichnis dieser Anleitung führt der folgende Befehl mit Python 3.12 den Offline-Kern einschliesslich des unveränderten Nachweises aus #579 aus.

    python3 -IBS verify.py

Der zweite Aufruf wiederholt zusätzlich die Tests mit NumPy, SymPy und einem C++17-Compiler. Diese müssen bereits installiert sein. In der Referenzumgebung waren CPython 3.12.16 mit binary64, NumPy 2.3.5, SymPy 1.14.0 und g++ 14.2.0 verfügbar. Die Probeberechnung verwendet einen temporären Ordner. Es gibt keine Netzwerkzugriffe, Installationsschritte, externen Rechenaufträge oder Zugriffe auf Zugangsdaten.

    python3 -IBS verify.py --extra

Die Option --kurz überspringt nur die Neuberechnung der Vorstudie und wird im Protokoll als solche ausgewiesen. Der externe Hash für die ZIP-Datei ist separat vom internen SHA256SUMS zu vergleichen. Der Prüfer verifiziert die Dateiliste, die einzelnen Prüfsummen und den eingebetteten Archivstand. Integritätsprüfungen belegen keine unabhängige fachliche Replikation.

## Bezug und Status

- Das [Archiv aus #579](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/4f50b536013195fc31130b2bc244c9be05ecac4c/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0) ist bytegleich eingebettet. SHA-256 lautet 51767054543bd5c47c59a192f9fd5c93223acf93bba3affb6f019f5cb8834a41. Der darin enthaltene Existenznachweis aus #578 liefert die Lösungseinschlüsse. Verwendet werden basis/quellen/Modell.json, basis/Zentren_neu.json und Ordnung.json.
- [python_causets/Quelle.json](python_causets/Quelle.json) identifiziert die zwei Originalmodule von Christoph Minz und die separat geltende BSD-Lizenz. Die Bibliothek wird ohne ihren Paketstarter und ohne Installation lokal geladen. Die Dateien behalten die Original-Zeilenenden. Ein weiteres regulär installiertes Paket namens causets kann den optionalen NumPy-Test blockieren.
- Die Julia- und Cunningham-Projekte wurden im Quelltext geprüft. Keines ist eingebunden oder ausgeführt worden. typentest.cpp untersucht allein den eigenen Subtraktionsfall. Die Spalten in Typentest.txt sind Ereignisse, Links, unsigned-Differenz, signed-Differenz.
- Die Dateien formal/A7.lean und formal/A7Six.lean sind Entwürfe ohne Kompiliernachweis. Bei vorhandener Lean-Installation sind die Aufrufe «lean A7.lean» sowie in einer passenden Mathlib-Umgebung «lake env lean A7Six.lean» auszuführen und die Ausgaben von #print axioms zu prüfen. Der zusätzliche Python-Test kontrolliert nur die zugrunde liegenden algebraischen Identitäten. Keine Aussage über ein bestandenes Lean-Verfahren.
- X6-Code und eigene Texte folgen der beiliegenden Projektlizenz. Die ausführlichen Quellenlinks zu den übrigen Projekten und Facharbeiten stehen im Bericht.

## Daten und Vergleich

| Datei oder Programm | Inhalt |
|---|---|
| bruecke.py | Rekonstruktion, Ideale, Reaktionen, rationale Intervalle und Präzisionsprüfung |
| daten/N25_C.csv und N26_C.csv | Ganze strikte Ordnung, Quelle in Zeile und Ziel in Spalte, Positionen ab null, ohne Kopfzeile |
| daten/N25_L.csv und N26_L.csv | Hasse-Matrix mit derselben Belegung der Positionen |
| daten/N25_Index.csv und N26_Index.csv | Umkehrung der topologischen Sortierung. Ereignisnummern dürfen nicht als Geburtsrang interpretiert werden. |
| rueckweg.py | Lädt die erzeugten CSV-Matrizen in Python-causets und prüft die ursprünglichen Paare |
| daten/N25_Erweiterungen.csv und N26_Erweiterungen.csv | Für jede mögliche neue Vergangenheit eine Zeile. Im Fall old_J_changed sind eine betroffene innere Zeile und ihr Koeffizient angegeben. no_root bedeutet keine zeitlich zulässige Nullstelle für das neue Gewicht. boundary_root ist die zusätzliche feste Randzeit. |
| daten/Praezision.csv | Einträge der 31 Lösungsboxen, als Brüche gespeicherte Zentren, Gleitkomma-Gegenprobe und Grenzen für die positive Wurzel des Kontrollfalls oberhalb von 18. Leere Kontrollfelder betreffen den ausgeschiedenen Fall. |
| daten/Befunde.json | Zählungen, Vorzeichen und Werte der exakten Familie mit parallelen Randkopien. Dieser Vergleich ändert die Randlasten. |
| motiv2d/motiv.py | Exakte Permutationszählung, Kontrollweg über die Hasse-Datei und Rekursion bis 4’096 |
| skalen.py und daten/Treffer.json | Gerichtete Rundung auf der Skala 10^32 bis 100’000. Für jede Grösse stehen zwei Integergrenzen im Datensatz, beide durch Nenner teilen. Dies sind Anteile, Prozentwerte benötigen den Faktor 100. |

Das Kriterium für einen zusätzlichen Leser verwendet exakt sieben strikte Vorgänger. Der Kontrollfall mit einem neuen Nachfolger von 18 verwendet acht. Seine beiden Koeffizienten für das unbekannte Zeitintervall werden auf dem vollständigen Koordinateneinschluss geprüft. Wegen des Leitkoeffizienten −18 und negativer Steigung bei null legen die beiden rational geprüften Randvorzeichen dort eine eindeutige positive Nullstelle fest. Gleichförmige, paarweise unvergleichbare Kopien beim Sonderfall mit zwei Vorgängern werden analytisch gezählt. Kein übertragbares Wachstumsmass, kein 4D-Ensemble und keine physikalische Renormierung werden vorausgesetzt.

Die beiden vorigen Prüfarchive erzeugen je acht bytegleiche Ergebnisdateien. Die aktuelle Studie ergänzt elf in daten/. Die Testausgaben der Bibliothek, die direkte Permutationszählung und die separate C++-Probe stehen bei den jeweiligen Programmen. Das temporäre Arbeitsverzeichnis wird nach dem Test entfernt.
