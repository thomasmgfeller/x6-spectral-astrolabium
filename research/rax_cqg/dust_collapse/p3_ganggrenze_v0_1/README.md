# CST-DUST · Ganggrenze und unterscheidbare Feldzeiten

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_ganggrenze_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_ganggrenze_v0_1/X6_Ganggrenze.html) · [Prüfpaket, 9,77 MB](X6_Ganggrenze_Pruefpaket.zip) · [Anleitung](pruefung/README.md)

**18. Dezember 2026 · Anschluss an [#566](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/566) · P3 offen**

## Welchen Beitrag leisten die Messungen nach der Eichung?

Die korrigierte Radmessung bleibt in allen 63 Modellfällen bis X₄₈ innerhalb von ±2 %. Dasselbe gelingt, wenn man einfach den bei Kontakt 9 bekannten Zeitabstand wiederholt. Bei Kontakt 10 ist die korrigierte Messung in allen 63 Fällen genauer. Von X₁ bis X₄₈ gewinnt die Wiederholung an allen 3 024 Vergleichen. Ihr absoluter Fehler ist dort um mehr als 1,0089 Prozentpunkte kleiner.

| Schätzung | Obere Fehlergrenze von 10 bis X₄₈ | Obere Fehlergrenze von X₁ bis X₄₈ |
| --- | ---: | ---: |
| Rad ohne Korrektur | 2,175 % | 2,175 % |
| Rad mit Korrektur der Messrückwirkung | 1,725 % | 1,725 % |
| Eichabstand wiederholt | 0,685 % | 0,215 % |

Alle Obergrenzen sind auf drei Dezimalstellen aufgerundet. Die Vergleichsregel erkennt selbst keinen Kontakt. Sie zeigt, wie wenig der bisherige Toleranztest bei fast gleichmässigen Feldabständen über den Nutzen neuer Messungen aussagt.

## Reichweite der Winkelmessung

Bei festem K = 1/512 müsste der Abgriff in 58 Fällen an X₄₁ und in fünf Fällen an X₄₂ unterbleiben, um eine Umkehr der Zeiger zu verhindern. Die Winkelregel hält beide Zeigerpaare bis X₄₈ in Bewegung. Sie bestätigt alle 63 Zeitfolgen bis X₃₂. Bis zum Ziel X₄₂ bestehen sechs Folgen, bei 57 bleibt der Nachweis offen. Eine offene Fehlerhülle belegt keine sichere Überschreitung.

## Unterschiedliche Zeiten bei gleichen Anzeigen

Die Paarprobe vergleicht an X₁, X₂₄ und X₄₈ je zwei Fortsetzungen derselben unbelasteten Vorgeschichte. Allein die letzte Last ändert sich zwischen −10⁻⁶ und +10⁻⁶. In allen 189 Paaren unterscheiden sich die tatsächlichen Feldspannen.

| Raster der Radimpulse | Exakt gleiche Anzeigen | Getrennte Lesebereiche bei ±1 Schritt |
| --- | ---: | ---: |
| 10⁻¹¹ | 72 | 0 von 189 |
| 10⁻¹² | 0 | 165 von 189 |
| 10⁻¹³ | 0 | 189 von 189 |

Der Auflösungsvergleich ist eine nachträgliche Untersuchung der sieben letzten Radimpulse. Die Trennung der vorgegebenen Alternativen belegt weder eine allgemeine Rekonstruktion der Feldzeit noch die Erreichbarkeit dieser Präzision mit einem realen Gerät. Eine unabhängige Eigenzeitmessung des kollabierenden Staubballs bleibt offen.

## Reproduktion

Das Archiv umfasst 189 Dateien, darunter die 159 unveränderten Dateien aus der [Vorstudie](../p3_winkelregel_v0_1/). Im entpackten Ordner X6_Ganggrenze oder in [pruefung](pruefung/) mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py
~~~

Der vollständige Lauf prüft die Modellverläufe, die zweite mechanische Rechnung, 8 762 Vergleichskontakte in 189 isoliert gelesenen Folgen, die separate Paarprobe und den HTML-Bericht.

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Paarplan](pruefung/Paarplan.json) · [Auflösungsvergleich](pruefung/Aufloesung.json)
- [Rechnung](pruefung/gangtest.py) · [Leser](pruefung/gangleser.py) · [Numerische Kontrolle](pruefung/langquadratur.py) · [Paarprobe](pruefung/paarprobe.py) · [Isolierte Prüfung](pruefung/isoliert.py)
- [Bilanz](pruefung/daten/Bilanz.json) · [Paardaten](pruefung/daten/Paarprobe.json) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des ZIP

~~~text
1354b7fbc1ecafb68332a9427daae4083aa1378c5cfd1523f8c1923d3783986c  X6_Ganggrenze_Pruefpaket.zip
~~~
