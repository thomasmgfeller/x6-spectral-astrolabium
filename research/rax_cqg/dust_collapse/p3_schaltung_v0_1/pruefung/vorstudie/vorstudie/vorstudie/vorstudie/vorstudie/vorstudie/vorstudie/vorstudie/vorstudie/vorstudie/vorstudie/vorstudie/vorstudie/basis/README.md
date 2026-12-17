# X6 · Messgrenzen am Staubball

CST-DUST · 17. Dezember 2026 · Folgestudie zu [#541](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/541) · P3 bleibt auf HOLD

**Die acht auf 13 Nachkommastellen gerundeten Kräfte und sogar das exakte Gewicht w₄ reichen im Modell nicht für eine allgemeine Entscheidung über das Vorzeichen von w₉−w₈.** Dafür gibt es je ein Gegenpaar in N25 und N26. Im untersuchten Bereich trennt eine weitere Stelle für P₂₂ bei beiden Anregungen zusammen mit zehn Stellen für w₄ die vier betreffenden Fälle.

Der eigenständige HTML-Bericht funktioniert auch offline. Der mathematische Nachweis steht in Nachweis.md. Alle Messungen sind synthetisch und alle Versuche intern. Die Auswahl von Gegenpaaren und Messstufen ist explorativ. Eine externe Replikation, physische Eichung oder Freigabe für den Staubkollaps liegt nicht vor.

## Nachrechnung

Python 3.12.16 und Standardbibliothek, ohne -O. Alle Befehle im entpackten Ordner X6_Messgrenzen ausführen. Der vollständige Lauf schliesst die 19 Ergebnisdateien von #541 ein. Die Option --jobs 1 verringert die Parallelität.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py --jobs 4
python3 -I -B -S verify.py --full --jobs 4
~~~

Die reguläre Prüfung verifiziert das Manifest, die vier ersten Zeugen, die Modellsonde, die vier neuen Zeugen mit exakt vorgegebenem Gewicht, die 66 Bereiche, die 47 Meldungen und die 39 Zuordnungen. Sie schreibt keine Ergebnisdateien um. Die Prüfungen gegen Referenzen aus #541 setzen die Gültigkeit der dortigen Einschlüsse voraus. Der Modus --full berechnet auch diese neu. Die interne Prüfsummenliste dient der Integrität. Für eine Herkunftsprüfung wird ein separat bekanntes Original benötigt.

## Lesefunktion

reader.py akzeptiert die Stellenzahl von w₄ und P₂₂, dann die Kräfte in der Reihenfolge 15, 17, 20, 22 bei W = 2042 und 2054 und zuletzt w₄ bei 2042. Die folgende Messung liegt zunächst in der gemeinsamen N25-Zelle. Der Leser gibt W4 aus, dann P22 und schliesslich +.

~~~sh
python3 -I -B -S reader.py 9 13 -1.48608e-8 -4.13071e-8 -4.13071e-8 8.41805e-8 3.8558e-9 1.28007e-8 1.28007e-8 -2.49135e-8 0.010668979
python3 -I -B -S reader.py 10 13 -1.48608e-8 -4.13071e-8 -4.13071e-8 8.41805e-8 3.8558e-9 1.28007e-8 1.28007e-8 -2.49135e-8 0.0106689790
python3 -I -B -S reader.py 10 14 -1.48608e-8 -4.13071e-8 -4.13071e-8 8.418045e-8 3.8558e-9 1.28007e-8 1.28007e-8 -2.491345e-8 0.0106689790
~~~

Die Tabelle enthält nur die 47 nachgerechneten Kombinationen aus Werten und Auflösungen. Unbekannte Kombinationen erhalten OPEN. W4 fordert eine zehnte Stelle bei w₄, P22 eine vierzehnte Stelle bei P₂₂ an beiden Stellungen an. Jede Verfeinerung kommt aus der ursprünglichen ungerundeten Grösse. Das Anhängen von Nullen an bereits gerundete Werte ist keine Nachmessung. Die Annahme der Zugehörigkeit zum Suchgebiet muss zusätzlich begründet werden.

## Dateien und Herkunft

- old ist das unverändert entpackte [Prüfarchiv zu #541](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/77451e86cc9cb36eb8c6c73848074194baef3551/research/rax_cqg/dust_collapse/p3_randparameter_v0_1/X6_Randparameter_Pruefpaket.zip). Das heruntergeladene ZIP ergab SHA-256 `feb24ca1c65e8e7f0cb53ec519c42795c059861d5c06de2cbfecc09222da43c1`. Sein eigenes Manifest prüft die 49 Nutzdateien. Modell und Definitionen stehen in old/Nachweis.md und old/modell.py.
- pair enthält die beiden Paare mit gleich gerundetem w₄, die Konstruktion und die Einschlussprüfung. caltest dokumentiert die zusätzliche aktive Sonde für die 31 Archivfälle und diese vier Zeugen.
- fixed.py und fixed.json betreffen zwei weitere Paare, für die w₄ exakt übereinstimmt. X enthält dort die Vektoren bei W = 2042, 2054, 2051, 2048. p ist der numerische Vorschlag in Originalparametern. Der garantierte Radius gilt für die transformierten Parameter. Bei old und pair steht 2048 zuerst.
- cells.py berechnet die vollständige quadratische Entwicklung und die äusseren Intervalle. boxen.json enthält die Zentren und Einzelergebnisse. X ist in der Reihenfolge 2042, 2054, 2051 gespeichert. Die fünf ursprünglichen Parameter sind κ, m, a, b, c. In den Intervallfeldern D, theta, linear, nonlinear und gap_floor der neuen Auswertung haben Ganzzahlen die Einheit 10⁻³⁴. Die Dezimalstrings der Messungen und Zentren sind unskaliert.
- intervalle.json fasst alle verbleibenden Bereiche je Meldung zusammen. N25 bzw. N26 sind die gemeinsamen Ausgangsmeldungen. Anhänge − oder + im Text entsprechen ASCII-Minus oder Plus im JSON. RN bezeichnet mögliche Nachbarzellen, N mit Vorzeichen die Verfeinerung bei den ersten Paaren, M die zehnstellige Meldung der Paare mit exakt gleichem Gewicht, F deren Verfeinerung an 22. Die übrigen IDs stammen aus #541.
- audit.py vergleicht das Modell mit allen Koordinatenrichtungen, prüft Referenzen, Messfehler, Gebietszugehörigkeit und die Tabellenentscheidungen. audit.json dokumentiert die Zuordnung. Die Lesefunktion erhält weder Kennung noch Referenzvorzeichen.
