# X6 · Randprognose aus der frühen Antwort

X6_Randprognose.html enthält den eigenständigen Bericht und einen interaktiven Vergleich. Nachweis.md ist die Textfassung. Die [Randdynamik aus #536](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/536) erlaubt keine positive Fortsetzung der unveränderten frühen Daten aus #527. Bei neu berechneten stationären Ausgangszuständen gelingt eine bedingte Übertragung auf andere W. Die autonome Anfangsdynamik bleibt offen. Alle Messpakete wurden rechnerisch erzeugt.

## Reproduktion

Im entpackten Ordner X6_Randprognose mit Python 3.12 und der Standardbibliothek arbeiten. Ohne Python-Optimierung starten. Die numerischen Prüfungen laufen offline.

~~~sh
python3 -I -B -S verify.py --data-only
~~~

Für die Formalisierung Lean 4.24.0 und Mathlib verwenden. In einer neuen Umgebung mit Elan und Git die Abhängigkeiten einrichten. Der erste Abruf benötigt Internet.

~~~sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
~~~

Bei lean im PATH und Mathlib im LEAN_PATH kann lake env entfallen. So wurde der Referenzlauf ausgeführt. Die lokale Mathlib-Kopie stammt aus dem Quellarchiv des Commits f897ebcf72cd16f89ab4577d0c826cd14afaafc7 und enthält keine Git-Metadaten. Der Prüfer kontrolliert Lean-Version, Lean-Commit und Abhängigkeitsmanifest von Mathlib, bei einem Git-Checkout auch den Mathlib-Commit. Bei knappem Arbeitsspeicher --jobs 1 wählen.

Ohne Optionen prüft verify.py alle neuen Daten und übersetzt die aktuellen Lean-Dateien in einem leeren Verzeichnis. Warnungen gelten als Fehler. Der Axiomtest erlaubt nur propext, Classical.choice und Quot.sound. --full wiederholt zusätzlich die numerischen Tests der archivierten Vorgänger. Prueflauf.txt protokolliert den vollständigen Referenzlauf mit 31 Eingabe- und Prüfdateien vor Ergänzung der vier Begleitdateien Prueflauf.txt, README.md, Nachweis.md und X6_Randprognose.html. SHA256SUMS enthält alle 35 Nutzdateien ausser sich selbst.

## Herkunft und Ablauf

- archiv.py prüft das Originalarchiv X6_Randdynamik_Pruefpaket.zip per SHA-256 mit 9ca6af674334251064e6da1719f69a69b37c7e1e7a225d8a036eeba3bf63a363 und entpackt die Vorgängerkette in temporäre Ordner.
- Plan.json und Kontrolle.json unterscheiden Hauptstudie und Zusatztest. Vorstudie.json enthält die Ausschlussrechnung für die älteren Daten aus #527. original umfasst den archivierten Radius und wide zusätzlich 9,5 · 10⁻⁸ je veränderlicher früher Koordinate. forced gibt die Intervallgrenzen für w₈, w₉, w₁₀ unter der notwendigen Bilanz an.
- schnitt.py prüft beide Ordnungen und trennt die Eingaben ab. Fruehdaten.json enthält 12 Pakete, identifiziert durch den SHA-256-Wert des formatierten Einzelpakets. versuch.enc legt die Kodierung fest. t und w sind die 16 Zeiten und 10 Gewichte mit 30 Nachkommastellen. Die festen Grössen stehen in frueh.py.
- frueh.py rekonstruiert die Hauptkette, den Nebenast und die Parameter. transfer.py berechnet die quadratische Prognose und prüft die Existenz auf den lokalen Lösungszweigen. Die Eingabemaske enthält beide möglichen Graphen. public verwirft die alten Startwerte. gleich.py bereitet die beiden zusätzlichen Anfangszustände mit w₈ = w₉ vor.
- versuch.py berechnet zunächst die Ausgangszustände und trennt die Messpakete von den versteckten Zuständen. predict erhält die Messpakete, die Gleichungen und die öffentlichen Vorgaben. Der Hash von Prognosen.json wird vor dem Aufruf von compare berechnet und danach erneut geprüft. compare löst bei den Zielvorgaben mit den wahren Quellparametern. Diese Trennung ist eine interne Reproduktionskontrolle.
- Prognosen.json enthält pro Paket die Intervalle theta in der Reihenfolge κ, m, a, b, c. tag ist η/H. precision dokumentiert die Nachrundung. curve enthält die gerundeten Koeffizienten x, V, Y für 1, λ, λ² mit λ = (W−2048)/13. Die Koordinaten sind N Zeiten, N Gewichte und die vier Felder an 8, 9, 10, T. sweep enthält 27 Werte von W einschliesslich 2048. bounds gibt obere Schranken für die gesamte Kurve an.
- Quellen.json und Kontrollwerte.json enthalten die vollständigen Zustände. Vergleich.json dokumentiert alle 28 Einzelvergleiche und die unteren Fehlerschranken der Gegenbeispiele. PASS und OUT beziehen sich auf die Grenze der vier Stellerkräfte. OUT bleibt als verworfene Kontrolle in der Tabelle.
- kernel.py erzeugt aus der gerundeten Prognose und den Kontrollen den Quelltext von X6Prognose/Zertifikat.lean. Die übrigen vier Module enthalten die analytischen Beweise. Die beiden Module unter X6Dynamik sind unverändert aus #536 übernommen. Audit.lean und Axiome.txt kontrollieren alle 58 neuen Sätze.

Lizenz und Übernahmen sind in LICENSE und NOTICE ausgewiesen.
