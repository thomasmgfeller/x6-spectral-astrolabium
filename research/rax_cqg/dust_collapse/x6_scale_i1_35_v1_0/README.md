# X6-SCALE I1.35 · Wann muss sich die X6-Wirkung ändern?

25. Dezember 2026 · Interne Modellprüfung · **P3 HOLD**

Die Referenz mit festen Randgewichten bleibt bestehen. Für unabhängig stationäre Gewichte braucht es eine Änderung. Ein kubischer Paarterm löst das statische Teilproblem und setzt beide Zieluhren voraus. Eine autonome lokale Dynamik bleibt offen.

[Bericht](X6_SCALE_I1_35.html) · [Rechner](X6_SCALE_I1_35.html#rechner) · [PDF](X6_SCALE_I1_35.pdf)

## Prüfung

Polynomidentitäten und 9 248 Gitterwerte mit Rollentausch. Die minimale Gradzahl gilt nur unter den genannten vier Bedingungen. Interne Prüfung, keine externe Replikation.

Im vollständig entpackten Ordner `X6_SCALE_I1_35` mit Python 3.12 und Standardbibliothek ausführen

```sh
python3 -IBS verify.py
```

Der Prüfer vergleicht SHA-256, wiederholt die mitgelieferte Referenzrechnung einschliesslich des Polynomzertifikats, führt den neuen Test aus und vergleicht seine Ausgabe mit dem Protokoll. Ein PASS bestätigt die Reproduktion des Befunds, auch bei einer widerlegten Hypothese. Der Lauf ist deterministisch und benötigt weder Zufallszahlen noch Netzwerkzugriff.

Die Dateien unter `ref/` sind die unveränderten Dateien des entpackten [Prüfpakets I1.31](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb/research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0) aus Revision `63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb`. SHA-256 des Quellarchivs `ba977be97180b97d876c29eec616c9999edac099ee620365867f34fd258daa81`. Referenztexte können auf frühere Vollarchive verweisen. Die verfügbaren Uhren, Kopplungen und Modellvorgaben sind im jeweiligen Rechenweg ausgewiesen. Externe Replikation und physikalische Bestätigung bleiben offen.

Dieses Archiv wiederholt auch die drei vorhergehenden Prüfungen I1.32 bis I1.34. Die vier Herleitungen und Einzelprotokolle sind separat einsehbar.

[Prüfpaket](X6_SCALE_I1_35_Pruefpaket.zip) · [Herleitung](pruefung/a35/Herleitung.md) · [Prüfprogramm](pruefung/a35/test.py) · [Protokoll](pruefung/Lauf.txt) · [Prüfsummen](SHA256SUMS)
