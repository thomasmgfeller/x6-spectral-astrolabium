# X6-QGC-01 · Was lässt sich mit Licht über X6 prüfen?

**23. Dezember 2026 · Interne Modell- und Softwareprüfung · Hardware NOT_RUN · CST-DUST P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/) · [Interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_Pruefung.html) · [Forschungsbericht, 7 Seiten](X6_QGC_Pruefung.pdf) · [Reproduktionspaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_Pruefung.zip) · [SHA-256](SHA256SUMS)

## Resultat

Die fünf idealen Zählkurvenpunkte des Zweiwegeversuchs und die Mischkontrolle lassen zwei konkrete Fehler durch. Bei 90° trennt eine zusätzliche kalibrierte Y-Messung die Solloperation, die Phasenumkehr und die Ausgangsdephasierung. Die idealen Erwartungswerte sind −1, +1 und 0.

Für die [endliche Randauslese](../boundary_readout_v0_1/) lassen sich die untersuchten Effekte auf drei Eingangsmoden darstellen. Die Rechnung verwendet die Gewichte und Phasen dieses archivierten Modells. Die 921 Datensätze sind von den [Geburtsfolgen in I1.18](../x6_scale_i1_wachstum_2_delta_v1_0/) zu unterscheiden.

| Gegenprobe | Befund |
|---|---|
| Zwei getrennte Rechenwege | 12 Fälle, 60 ideale Netze, 192 Effekte, 1’728 Testwahrscheinlichkeiten |
| Grösste numerische Differenz | 9,44 × 10⁻¹⁶ im internen Vergleich |
| Gemeinsame direkte Auslese von A und B | 7 Signalmoden in 10 Fällen, 5 bei Nullphase |
| Vorab vereinbarte zufällige Zuordnung | 4 bzw. 3 Signalmoden für dieselben binären Fragen |
| B mit fünf einzelnen Endzahlen und Misserfolg | 8 bzw. 7 Signalmoden, separate Einstellung gegenüber A |

Die Minima gelten für eine feste verlustfreie Einphotonen-Isometrie je Einstellung, die auf dem gesamten dreidimensionalen Eingangsraum stimmen muss. Die beiden kompletten Versuchsreihen und der Geltungsbereich stehen in [Abbildung.md](pruefung/modell/Abbildung.md). Die Elektronik und das [Zwei-Qubit-Referenzsystem](../../../../experiments/photonic-two-qubit/) bleiben eigene Prüfgegenstände. Es gibt keine Hardwarefreigabe, externe Replikation oder experimentelle Bestätigung der Quantengravitation.

## Reproduktion

Das [ZIP](X6_QGC_Pruefung.zip) entpacken und im Ordner `X6_QGC_Pruefung` mit CPython 3.12 ausführen. Alternativ direkt in das identische Verzeichnis [pruefung](pruefung/) dieses Git-Stands wechseln.

```sh
python3 -IBS verify.py
```

Der Hauptlauf benötigt nur die Standardbibliothek. Die zusätzlichen Prüfer verwenden NumPy und Node.js. Versionen, Herleitungen und Quellen stehen in der [Anleitung](pruefung/README.md). Die 37 Nutzdateien sind durch das [innere Prüfsummenverzeichnis](pruefung/SHA256SUMS) gebunden. Das [äussere Verzeichnis](SHA256SUMS) erfasst die Veröffentlichung einschliesslich ZIP und innerem Verzeichnis.

- [Messvertrag und Schnittstellen](pruefung/vertrag/ICD-001.md) und [Technikprüfung](pruefung/technik/Technik.md)
- [Optische Gegenproben](pruefung/optik/Optik.md) und [Ordnungstheorie](pruefung/ordnung/Ordnung.md)
- [Prüflauf](pruefung/Lauf.txt), [numerische Kontrolle](pruefung/review/Numerik.txt) und [Quellenstand](pruefung/Quellen.json)

Die drei Downloads sind unverändert. Die Aussage zur fehlenden Browserprüfung in der ursprünglichen Anleitung beschreibt den Stand vor der Publikation. Die Tests der Webseite prüfen zusätzlich die Bedienelemente und die Prüfsummen der Downloads.
