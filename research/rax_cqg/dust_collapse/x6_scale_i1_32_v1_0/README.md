# X6-SCALE I1.32 · Wie teilen sich 3 und 15 das Gewicht?

25. Dezember 2026 · Interne Modellprüfung · **P3 HOLD**

Bei vorliegenden Zieluhren und einem gemeinsamen Höchstgewicht von 1/8 gibt das Minimum der negativen Staubwirkung das gesamte Gewicht an 3. Das gilt auch für beide N22-Gegenbeispiele. Die Begrenzung und der gemeinsame Zugriff auf beide Uhren sind Zusatzannahmen.

[Bericht](X6_SCALE_I1_32.html) · [Rechner](X6_SCALE_I1_32.html#rechner) · [PDF](X6_SCALE_I1_32.pdf)

## Prüfung

Acht Intervallprüfungen, 120 Gitterpunkte und 20 Empfängerkontrollen ohne Neukalibrierung. Die Identität begründet die Aussage für das ganze Dreieck.

Im vollständig entpackten Ordner `X6_SCALE_I1_32` mit Python 3.12 und Standardbibliothek ausführen

```sh
python3 -IBS verify.py
```

Der Prüfer vergleicht SHA-256, wiederholt die mitgelieferte Referenzrechnung einschliesslich des Polynomzertifikats, führt den neuen Test aus und vergleicht seine Ausgabe mit dem Protokoll. Ein PASS bestätigt die Reproduktion des Befunds, auch bei einer widerlegten Hypothese. Der Lauf ist deterministisch und benötigt weder Zufallszahlen noch Netzwerkzugriff.

Die Dateien unter `ref/` sind die unveränderten Dateien des entpackten [Prüfpakets I1.31](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb/research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0) aus Revision `63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb`. SHA-256 des Quellarchivs `ba977be97180b97d876c29eec616c9999edac099ee620365867f34fd258daa81`. Referenztexte können auf frühere Vollarchive verweisen. Die verfügbaren Uhren, Kopplungen und Modellvorgaben sind im jeweiligen Rechenweg ausgewiesen. Externe Replikation und physikalische Bestätigung bleiben offen.

[Prüfpaket](X6_SCALE_I1_32_Pruefpaket.zip) · [Herleitung](pruefung/a32/Herleitung.md) · [Prüfprogramm](pruefung/a32/test.py) · [Protokoll](pruefung/Lauf.txt) · [Prüfsummen](SHA256SUMS)
