# X6-QGC-01 · Was lässt sich mit Licht über X6 prüfen?

**23. Dezember 2026 · Interne Modell- und Softwareprüfung · Hardware NOT_RUN · CST-DUST P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/) · [Interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_Pruefung.html) · [Forschungsbericht, 7 Seiten](X6_QGC_Pruefung.pdf) · [Reproduktionspaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_Pruefung.zip) · [SHA-256](SHA256SUMS)

## MTP-P0 · Vom Polarisationsversuch zu zwei Pfaden

Der Entwurf nutzt für die Vorprüfung die vier geplanten Wellenplatten. Ein Zusatzmodul hinter FC_A+ erzeugt anschliessend zwei räumliche Wege. Die X-Messung unterscheidet im Modell eine zusätzliche Viertelphase von vollständiger Ausgangsdephasierung. Die 15 Messstellungen wurden mit synthetischen Zeitmarken geprüft. **Integration NOT_READY · Hardware und CHSH NOT_RUN · P3 HOLD.**

[Studienabschnitt](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/index.html#mtp-p0) · [Interferenzrechner](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0/X6_QGC_01_MTP_P0.html#s5) · [Forschungsbericht, 11 Seiten](mtp-p0/X6_QGC_01_MTP_P0.pdf) · [Reproduktionspaket](X6_QGC_01_MTP_P0.zip) · [Quelltexte und Anleitung](mtp-p0/) · [Messplan](mtp-p0/Messplan.json) · [15 Stellungen](mtp-p0/Stellungen.csv)

Im Verzeichnis `mtp-p0` oder im entpackten Ordner `X6_QGC_01_MTP_P0` mit Python 3.12 ausführen.

```sh
python3 -IBS verify.py
```

Die [68 Prüfsummen](mtp-p0/SHA256SUMS) beziehen sich auf den Inhalt des Pakets. SHA-256 des ZIP-Archivs ist `c83d47513df4da7bf548eb2eeb97c6eeffd67aba557a0c1afddf13db31a30a6b`.

## Bildatlas

[Galerie mit sieben Tafeln](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/index.html#bildatlas) · [Bildatlas, 9 Seiten, PDF, 7,08 MB](X6_QGC_01_Bildatlas.pdf) · [Bildpaket, ZIP, 21,81 MB](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_01_Visualisierungen.zip)

Die Tafeln 01 und 02 sind KI-generierte Gehäusestudien. Die technischen Tafeln 03 bis 07 zeigen die optischen Bezugspunkte, das Geschwistermodell I1.17, den Messvertrag, den Zweiwegeversuch MTP-P0 und eine gemeinsame Randauslese. Die sechs Enden von I1.17 sind Ereignisse des stationären Modells. Die sieben Signalausgänge auf Tafel 07 ergeben sich aus den Rängen der drei Messeffekte für die gewählte direkte Auslese.

Das Bildpaket enthält den Atlas, sieben PNG-Dateien, fünf technische Tafeln als SVG und Einzel-PDF, Quelldaten und Prüfcode. Im entpackten Ordner `X6_QGC_01_Visualisierungen` mit Python 3 **und NumPy** ausführen.

```sh
python3 -IB pruefung/verify.py
```

Der Prüfer kontrolliert unter anderem die 35 optischen Bezugspunkte, die Gewichtsanteile, die 181 Kurvenpunkte des Zweiwegeversuchs und das Netz aus zwölf Gattern.

<details>
<summary>Bildpaket aus dem Repository zusammensetzen und SHA-256 prüfen</summary>

Auf der Webseite steht das ZIP als einzelner Download bereit. Bei einer lokalen Kopie dieses Verzeichnisses lassen sich die drei Teile in derselben Reihenfolge wie bei der Veröffentlichung zusammensetzen.

```sh
sha256sum -c SHA256SUMS
cat X6_QGC_01_Visualisierungen.zip.00[123] > X6_QGC_01_Visualisierungen.zip
sha256sum X6_QGC_01_Visualisierungen.zip
```

| Datei | SHA-256 |
|---|---|
| [X6_QGC_01_Bildatlas.pdf](X6_QGC_01_Bildatlas.pdf) | `5ed9709ef7cd09bf68becacf5603516b342ef071af822c72a0a3b430b8645763` |
| [X6_QGC_01_Visualisierungen.zip](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/X6_QGC_01_Visualisierungen.zip) | `f612e3b93c438cd0598483313518886e7d9af2b538854b86502d412a40e9b3df` |

</details>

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

Der ursprüngliche Forschungsbericht, der interaktive Vergleich und das Reproduktionspaket der Studie sind unverändert. Die Aussage zur fehlenden Browserprüfung in der ursprünglichen Anleitung beschreibt den Stand vor der Publikation. Die Tests der Webseite prüfen zusätzlich die Bedienelemente und die Prüfsummen der Downloads.
