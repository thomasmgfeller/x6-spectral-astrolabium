# X6-SCALE N7–N12 · Wie viel verraten drei frühe Radien?

25. Dezember 2026 · **P3 HOLD**

**Drei Messwerte genügen im kurzen klassischen Test, um den späteren Schrumpfweg auf 0,04 % genau zu schätzen.** Eine Parabel erreicht das in zwölf neuen Fällen ohne Kenntnis der Masse. Der entscheidende offene Schritt liegt vor der Rechnung. Wie erkennt X6 früh genug die Oberfläche und misst ihren Radius?

[Studie und Rechner](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/index.html) · [PDF](X6_SCALE_N7_N12.pdf) · [Prüfpaket](X6_SCALE_N7_N12_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

- [N7 · Grenze](pruefung/n7/Herleitung.md) · [Prüfplan](pruefung/n7/Plan.md) · [Code](pruefung/n7/test.py) · [Protokoll](pruefung/n7/Lauf.txt)
- [N8 · Fläche](pruefung/n8/Herleitung.md) · [Prüfplan](pruefung/n8/Plan.md) · [Code](pruefung/n8/test.py) · [Protokoll](pruefung/n8/Lauf.txt)
- [N9 · Eigenzeit](pruefung/n9/Herleitung.md) · [Prüfplan](pruefung/n9/Plan.md) · [Code](pruefung/n9/test.py) · [Protokoll](pruefung/n9/Lauf.txt)
- [N10 · Beschleunigung](pruefung/n10/Herleitung.md) · [Prüfplan](pruefung/n10/Plan.md) · [Code](pruefung/n10/test.py) · [Protokoll](pruefung/n10/Lauf.txt)
- [N11 · Rückkopplung](pruefung/n11/Herleitung.md) · [Prüfplan](pruefung/n11/Plan.md) · [Code](pruefung/n11/test.py) · [Protokoll](pruefung/n11/Lauf.txt)
- [N12 · Verdeckter Vergleich](pruefung/n12/Herleitung.md) · [Prüfplan](pruefung/n12/Plan.md) · [Code](pruefung/n12/test.py) · [Protokoll](pruefung/n12/Lauf.txt)

## Was für die beiden Staubkugeln fehlt

Eine eigene Vorhersage der beiden Radien aus X6 steht aus. Masse, Eigenzeit und Fläche müssten in derselben Entwicklung entstehen. Der nächste Versuch sollte eine mitbewegte Grenzmarke vor der ersten Ablesung und eine unabhängige Messung quer zur radialen Richtung in genau dieser Entwicklung realisieren. Dann muss die Vorhersage auch dort bestehen, wo sich die Bewegung messbar von einer Parabel entfernt.

**P3 bleibt auf HOLD.** Alle 60 physischen Prüfungen einschliesslich der acht Pilotradien stehen aus. Die sechs Untersuchungen sind interne Modellprüfungen. Externe Replikation und experimentelle Bestätigung fehlen.

Nach dem Entpacken im Paketordner mit Python 3.12 ausführen

    python3 -IBS verify.py

[Reproduktion](pruefung/README.md) · [Prognosen vor Zielöffnung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/97f4a153ea9f578864e01c57aff5ced15969a415) · [Ausgangsstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/53257a35b9b6ba513d42927aa0ac84d5cb7a4395/research/rax_cqg/dust_collapse/)
