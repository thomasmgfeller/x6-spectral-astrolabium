# X6-SCALE I1.31 · Die Uhrregel scheitert an zwei N22-Fällen

25. Dezember 2026 · Interne Modellprüfung · **P3 HOLD**

Der unveränderte Test gibt bei N22 beiden Zielen das Gewicht 1/8. Damit verdoppelt sich die archivierte Summe. Bei N23 stimmt die Zuordnung auch über die geprüften Parameterbereiche. Die Regel gilt nicht für alle geprüften Modelle.

[Bericht](X6_SCALE_I1_31.html) · [Rechner](X6_SCALE_I1_31.html#rechner) · [PDF](X6_SCALE_I1_31.pdf)

## Prüfung

Zwei N22-Fälle, vier N23-Einschliessungen und fünf Erweiterungen. Die älteren Existenznachweise werden übernommen. Der Prüfer reproduziert ausdrücklich die Fehlentscheidungen.

Im vollständig entpackten Ordner `X6_SCALE_I1_31` mit Python 3.12 und Standardbibliothek ausführen

```sh
python3 -IBS verify.py
```

Der Prüfer vergleicht SHA-256, wiederholt die mitgelieferte Referenzrechnung einschliesslich des Polynomzertifikats, führt den neuen Test aus und vergleicht seine Ausgabe mit dem Protokoll. Ein PASS bestätigt die Reproduktion des Befunds, auch bei einer widerlegten Hypothese. Der Lauf ist deterministisch und benötigt weder Zufallszahlen noch Netzwerkzugriff.

Die Dateien unter `ref/` sind ein unveränderter Auszug des vollständig entpackten [Prüfpakets I1.27](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b22ed26099e037e54458069276851a419948d55c/research/rax_cqg/dust_collapse/x6_scale_i1_27_v1_0) aus Revision `b22ed26099e037e54458069276851a419948d55c`. SHA-256 des Quellarchivs `b8398eb3d657f6ca438620d72c97495a8fd0b4c4863e1605cb227600bc8d2dbb`. Referenztexte können auf frühere Vollarchive verweisen. Die verfügbaren Uhren, Kopplungen und Modellvorgaben sind im jeweiligen Rechenweg ausgewiesen. Externe Replikation und physikalische Bestätigung bleiben offen.

I1.31 führt die unveränderte Regel aus I1.28 und zwei archivierte Datendateien für N22 und N23 mit. Die älteren Einschliessungen sind Eingangsdaten für die Gegenprobe.

[Prüfpaket](X6_SCALE_I1_31_Pruefpaket.zip) · [Herleitung](pruefung/a31/Herleitung.md) · [Prüfprogramm](pruefung/a31/test.py) · [Protokoll](pruefung/Lauf.txt) · [Prüfsummen](SHA256SUMS)
