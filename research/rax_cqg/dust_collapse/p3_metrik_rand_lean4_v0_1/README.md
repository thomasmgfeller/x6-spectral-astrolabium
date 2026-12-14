# Metrik und Rand 1 · Benincasa–Dowker und Lean 4

[Beide Berichte online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_metrik_rand_lean4_v0_1/) · [Studie](Bericht.md) · [92 Beweise durchsuchen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_metrik_rand_lean4_v0_1/X6_Lean4_Rand.html#beweise) · [Lean-Quellen](lean/X6) · [Axiomprotokoll](lean/Axiome.txt) · [Staubkollaps](../README.md)

**Was misst die Schnittstelle?** Werden die Zwischenereignisse eines Intervalls an einer künstlichen zeitartigen Ebene getrennt gezählt, divergiert in den reduzierten vierdimensionalen Integralen die Zeitkomponente gegen −∞ und die Normalkomponente gegen +∞. Die vollständigen Integrale konvergieren gegen −1 und +1. Im flachen radialen Kontrollversuch bei r = 10 geht die scheinbare Masse gegen 5/2 statt gegen 0.

Die formale Prüfung beginnt bei den angegebenen Integralen und Schichtgewichten. Sie umfasst auch die algebraischen Massengleichungen und eine exakte Nachzählung gespeicherter Dezimalwerte. Der Weg vom stochastischen Prozess zu sämtlichen Integralformeln, die Erzeugung der Messwerte, eine physikalische Grenzschicht und der dynamische Oppenheimer–Snyder-Grenzwert bleiben ausserhalb der Formalisierung. **P3 bleibt auf HOLD.**

## Originale und Herkunft

- [Versuchsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_metrik_rand_lean4_v0_1/X6_Metrik_Rand_1.html) und [Versuchspaket](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_metrik_rand_lean4_v0_1/X6_Metrik_Rand_1_Pruefpaket.zip) mit Prüfplänen, Generator, Messdaten, Auswertung und der unveränderten [Vorstudie #528](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/09e7346f6655ebe0564e0c0f2d2b107583173957/research/rax_cqg/dust_collapse/p3_emergente_metrik_bd_randterme_v0_1).
- [Formaler Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_metrik_rand_lean4_v0_1/X6_Lean4_Rand.html) und [Lean-Prüfpaket](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_metrik_rand_lean4_v0_1/X6_Lean4_Rand_Pruefpaket.zip) mit Eingabedaten, Dezimalexport und vollständigem Prüfprogramm. Die direkt einsehbaren Dateien unter [lean](lean) stimmen mit dem Archiv überein.
- [SHA-256](SHA256SUMS) für Berichte, Archive und Quellen. Die archivierten README-Dateien beschreiben die internen Prüflisten, die Umgebung und die feste Wahl der Zufallsfolgen. Beide Pakete enthalten die zugehörigen Lizenz- und Herkunftsangaben.

Die Webansicht entpackt die 92 Beweise im Browser. Die Prüfung vergleicht das entpackte Verzeichnis bytegenau mit der Originalfassung. Im Lean-Prüfpaket ist der vollständige Bericht auch ohne diese Browserfunktion lesbar.

## Wiederholung

Im Ordner dieser Veröffentlichung prüfen die ersten beiden Befehle die Dateien, die Herkunft der Eingaben und den Dezimalexport. Der dritte Befehl simuliert die Streuungen erneut und kontrolliert den interaktiven Bericht.

~~~sh
sha256sum -c SHA256SUMS
python3 -B verify.py
OMP_NUM_THREADS=4 python3 -B verify.py --full
~~~

Der vollständige numerische Lauf verwendet Python 3.12, NumPy, SciPy, g++ mit OpenMP und Node.js. Die Hauptserie umfasst 6’144 Realisierungen. Die formale Nachzählung prüft davon die vier Hauptfälle bei N = 32’768 und L = 32 sowie zwei eigenständige Zusatzserien. In diesen sechs Serien mit je 512 Fällen bleiben alle 16 untersuchten Trefferquoten unter 95 %. Die Fallzahlen liefern keine Garantie für künftige Stichproben.

## Formale Prüfung

Das Unterverzeichnis lean enthält ein direkt verwendbares Lake-Projekt. Lean und Mathlib sind auf 4.24.0 festgelegt. Mit Elan und Git werden die Abhängigkeiten beim ersten Start bezogen. Der letzte Befehl startet den Neuaufbau im temporär entpackten Projekt und vergleicht das Axiomprotokoll.

~~~sh
cd lean
lake update
lake exe cache get
lake env python3 -B ../verify.py --lean
~~~

Bei bereits eingerichtetem PATH und LEAN_PATH genügt aus dem Veröffentlichungsordner `python3 -B verify.py --lean`. Die [Protokolldatei](lean/Prueflauf.txt) dokumentiert diesen direkten Aufbau. Die [Axiomprüfung](lean/Audit.lean) weist für neun öffentliche Sätze keine Axiome und für 83 nur die üblichen Grundlagen von Lean aus. Die sechs Listen enthalten die transkribierten Eingaben. Die Auszählung erfolgt im Lean-Kernel.

Für den Nachvollzug eignen sich besonders die [Differenzintegrale](lean/X6/Boundary.lean), die [Vollrechnung](lean/X6/Uncut.lean), die [radiale Gegenprobe](lean/X6/Flat.lean) und der [Schwellentest](lean/X6/Decision.lean).
