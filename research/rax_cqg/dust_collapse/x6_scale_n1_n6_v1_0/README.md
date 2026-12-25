# X6-SCALE N1–N6 · Was misst der Staubball?

25. Dezember 2026 · **P3 HOLD**

**Ein unveränderter Radius besteht im kurzen Kontrollversuch die 5-%-Prüfung, obwohl er die gesamte Schrumpfung verfehlt.** Darum vergleichen wir auch die zurückgelegte Strecke der Oberfläche. Unter den klassischen Modellannahmen genügen bereits zwei frühe Radiusanzeigen, um die spätere Bewegung einzugrenzen. Die geprüfte X6-Ordnung allein liefert diese Anzeigen bisher nicht.

[Studie und Rechner](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/index.html) · [PDF](X6_SCALE_N1_N6.pdf) · [Prüfpaket](X6_SCALE_N1_N6_Pruefpaket.zip) · [Teilpaket](X6_SCALE_N5_N6_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

- [N1 · Messbarkeit](pruefung/n1/Herleitung.md) · [Prüfplan](pruefung/n1/Plan.md) · [Code](pruefung/n1/test.py) · [Protokoll](pruefung/n1/Lauf.txt)
- [N2 · Materieerhaltung](pruefung/n2/Herleitung.md) · [Prüfplan](pruefung/n2/Plan.md) · [Code](pruefung/n2/test.py) · [Protokoll](pruefung/n2/Lauf.txt)
- [N3 · Volumen](pruefung/n3/Herleitung.md) · [Prüfplan](pruefung/n3/Plan.md) · [Code](pruefung/n3/test.py) · [Protokoll](pruefung/n3/Lauf.txt)
- [N4 · Bewegung](pruefung/n4/Herleitung.md) · [Prüfplan](pruefung/n4/Plan.md) · [Code](pruefung/n4/test.py) · [Protokoll](pruefung/n4/Lauf.txt)
- [N5 · Rückkopplung](pruefung/n5/Herleitung.md) · [Prüfplan](pruefung/n5/Plan.md) · [Code](pruefung/n5/test.py) · [Protokoll](pruefung/n5/Lauf.txt)
- [N6 · Kollaps](pruefung/n6/Herleitung.md) · [Prüfplan](pruefung/n6/Plan.md) · [Code](pruefung/n6/test.py) · [Protokoll](pruefung/n6/Lauf.txt)

## Konsequenz für X6

Der nächste Versuch braucht eine unabhängig erkennbare Materialgrenze und zwei frühe Messungen ihrer Fläche bei bekannter Eigenzeit. Aus den Flächen folgt der Arealradius. Erst danach lässt sich prüfen, ob X6 mit einem eigenen Bewegungsgesetz den späteren Schrumpfweg vorhersagt. Die Rechnung darf weder die gesuchten Gewichte als Volumenmesser noch die klassische Lösung als X6-Ausgabe einsetzen.

**P3 bleibt auf HOLD.** Alle 60 physischen Prüfungen einschliesslich der acht Pilotradien stehen aus. Dies sind interne Modellrechnungen. Eine externe Replikation und eine experimentelle Bestätigung fehlen.

Nach dem vollständigen Entpacken im Paketordner mit Python 3.12 und Standardbibliothek ausführen

    python3 -IBS verify.py

[Reproduktionshinweise](pruefung/README.md) · [Gegenrechnung N5](pruefung/n5/kontrolle.py) · [Bewegungsdiagnose N6](pruefung/n6/bewegung.py) · [Ausgangsstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5409fff1758a3cc0a5fc31907f1779421f7a6949/research/rax_cqg/dust_collapse/)
