# X6 · Frühe Messung der Randparameter

CST-DUST · 15. Dezember 2026 · Anschluss an [#540](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/540) · Interne Modellstudie · P3 HOLD

Der Bericht X6_Randparameter.html funktioniert ohne Netz. Unter Nachweis.md stehen die Gleichungen, Quantoren und Prüfschranken. Der Ordner daten enthält alle 19 maschinenlesbaren Ergebnisdateien. Sämtliche Messungen sind synthetisch. Der Zusatztest mit w₄ folgte auf die Öffnung der ersten Ergebnisse.

## Reproduktion

Im entpackten Ordner X6_Randparameter mit Python 3.12, Standardbibliothek und ohne Optimierung starten. Referenzsystem Linux, CPython 3.12.16. Keine Downloads oder Paketinstallation. Die SHA-Prüfung deckt alle im Hauptmanifest aufgeführten Dateien ab. Für eine unabhängige Authentizitätsprüfung braucht es einen separat vertrauenswürdigen Hash.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py --jobs 3
~~~

Der vollständige Lauf arbeitet in temporären Verzeichnissen, prüft die ausgewählten Originaldateien gegen die übernommenen Manifeste und vergleicht alle 19 neu erzeugten Dateien byteweise. Das Argument --jobs 1 reduziert die Parallelität. Die Rechenprogramme verwenden Assertions. Keine Option -O verwenden. Die einzelnen Studienmodule direkt aufzurufen ist nur für eine neue Studie sinnvoll, da sie dann ihre eigenen Ausgaben unter daten schreiben.

## Leseführung

1. Plan.json und Zusatzplan.json dokumentieren die Regeln vor dem jeweiligen Hauptlauf. Die Ausgabeordner enthalten die dazu berechneten Hashes. Die beiden Nachtests sind explorativ. Es liegt kein externer Zeitstempel vor.
2. modell.py implementiert Kraftgleichungen, Hesse-Matrix und Materialableitungen. grenze.py und erzeugen.py bilden Präparationen und Messpakete. ablauf.py kopiert in den Arbeitsordner des ersten Lesers nur den Rechenkern, das Lean-Quelldokument, die Lesersoftware und die acht gerundeten Werte je Fall mit Kennung. Die Kennung dient ausschliesslich zum Zuordnen. Die Trennung ist ein Test der Ein- und Ausgaben im gleichen Projekt. Sie ist keine externe Verblindung. Das Quelldokument enthält alte Zeugenzahlen. Der Parser liest ausschliesslich die Skalierung, Sollzeitkontrollen und Kanten aus den Kraftgleichungen.
3. inverse.py und lesen.py passen beide Ordnungen lokal an. auswertung.py öffnet danach die Referenz. nachtest.py bildet aus dem Fehlentscheid den zweiten Kollisionszeugen und testet feinere Raster. zusatz.py prüft das frühe Gewicht und acht weitere Grenzfälle.
4. zertifikat.py verwendet exakte Brüche für Einschluss- und Rangprüfungen. kontrolle.py verifiziert Rundungszellen und Gegenpaare. differenzen.py prüft die Ableitungen mit exakten zentralen Differenzen. Die Referenzlösungen sind eingeschlossen. Der nichtlineare Fit an gerundete Daten ist eine numerische Vorhersage.
5. daten/Referenz.json, Kollision.json und Zusatzreferenz.json enthalten die 22 + 1 + 8 Referenzen. Je Fall ist X nach W = 2048, 2042, 2054, 2051 geordnet. Die Vektoren enthalten alle Zeiten, alle Gewichte und q₈, q₉, q₁₀, q_T. params ist (κ,m,a,b,c). Die Einträge unter D bezeichnen w₉−w₈ bei W = 2051. Kraftreihenfolge 15,17,20,22, je zuerst W = 2042 und dann W = 2054. Alle Werte in Modelleinheiten.
6. In Vergleich.json beziehen sich k,m,D und check auf den jeweils bestpassenden Kandidaten, auch bei einer Enthaltung. Ein solcher Wert begründet dann keine Freigabe. In Zusatzvergleich.json stehen base für die acht Kräfte und 8 bzw. 9 für die Nachkommastellen des Zusatzgewichts. N und both zählen korrekte Ordnung bzw. korrekte Ordnung und Gewichtsvorzeichen. Den Rang bei fester Ordnung dokumentiert Zertifikate.json. Alle in den Rangprüfungen gespeicherten Zeilenindizes beginnen bei null.

## Rückverfolgung

Stand auf main [6d4889119de37d646fbb4d560ff63ddfe2a27b5e](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/6d4889119de37d646fbb4d560ff63ddfe2a27b5e). Unveränderte Quellauszüge im Verzeichnis quellen, jeweils unter research/rax_cqg/dust_collapse im Repository.

- p3_randdynamik_v0_1/pruefung/X6Dynamik/Zertifikat.lean und p3_randdynamik_v0_1/SHA256SUMS (hier SHA256_536).
- p3_rueckwirkung_v0_1/pruefung mit den Dateien Rueckprobe.json, Lastprognose.json, gleichgewicht.py, Nachweis.md, LICENSE, NOTICE und SHA256SUMS.

Alte Manifeste listen auch nicht übernommene Dateien. Es wird kein früheres Gesamtarchiv nachgebaut. Die neue numerische Rechnung ist in Python implementiert. Lean und Mathlib sind für diese Reproduktion nicht erforderlich. Die Lean-Datei liefert die veröffentlichten Koeffizienten, keine neuen Lean-Beweise.
