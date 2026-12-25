# X6-SCALE I1.30 · Wie erreicht die Wahl bei 2 das Ereignis 21?

25. Dezember 2026 · Interne Modellprüfung · **P3 HOLD**

Der einzige direkte Linkpfad führt über 15. Falls nur Orte mit positivem Gewicht weitergeben dürfen, erreicht eine zusätzliche Übertragung von 2 nach 16 alle positiven Nachfolger von 2. Die Wahl bleibt eine Eingabe.

[Bericht](X6_SCALE_I1_30.html) · [Rechner](X6_SCALE_I1_30.html#rechner) · [PDF](X6_SCALE_I1_30.pdf)

## Prüfung

Alle Ordnungszustände der beiden Drei-Enden-Modelle, jede erlaubte Einzelergänzung und 578 Vergleiche der gemeinsamen Prognose.

Im vollständig entpackten Ordner `X6_SCALE_I1_30` mit Python 3.12 und Standardbibliothek ausführen

```sh
python3 -IBS verify.py
```

Der Prüfer vergleicht SHA-256, wiederholt die mitgelieferte Referenzrechnung einschliesslich des Polynomzertifikats, führt den neuen Test aus und vergleicht seine Ausgabe mit dem Protokoll. Ein PASS bestätigt die Reproduktion des Befunds, auch bei einer widerlegten Hypothese. Der Lauf ist deterministisch und benötigt weder Zufallszahlen noch Netzwerkzugriff.

Die Dateien unter `ref/` sind ein unveränderter Auszug des vollständig entpackten [Prüfpakets I1.27](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b22ed26099e037e54458069276851a419948d55c/research/rax_cqg/dust_collapse/x6_scale_i1_27_v1_0) aus Revision `b22ed26099e037e54458069276851a419948d55c`. SHA-256 des Quellarchivs `b8398eb3d657f6ca438620d72c97495a8fd0b4c4863e1605cb227600bc8d2dbb`. Referenztexte können auf frühere Vollarchive verweisen. Die verfügbaren Uhren, Kopplungen und Modellvorgaben sind im jeweiligen Rechenweg ausgewiesen. Externe Replikation und physikalische Bestätigung bleiben offen.

[Prüfpaket](X6_SCALE_I1_30_Pruefpaket.zip) · [Herleitung](pruefung/a30/Herleitung.md) · [Prüfprogramm](pruefung/a30/test.py) · [Protokoll](pruefung/Lauf.txt) · [Prüfsummen](SHA256SUMS)
