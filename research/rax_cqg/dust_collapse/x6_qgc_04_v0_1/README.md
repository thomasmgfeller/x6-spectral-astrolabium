# X6-QGC-04 · Vom Lichtweg zur Faserphase

**23. Dezember 2026 · MTP-P0 · Entwurf v0.1 · Integration NOT_READY · Montage HOLD · Hardware und CHSH NOT_RUN · CST-DUST P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/) · [Interaktiver Rechner](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/pruefung/X6_QGC_04.html#s10) · [Forschungsbericht, 11 Seiten](pruefung/X6_QGC_04.pdf) · [Stellprobe 1:1, vier Seiten](pruefung/X6_QGC_04_Stellprobe.pdf) · [Reproduktionspaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_04_v0_1/X6_QGC_04.zip)

Die Studie ergänzt die [Wegprobe von X6-QGC-03](../x6_qgc_03_v0_1/) um einen Trägerentwurf mit 19 Feldern, 44 räumliche Prüfgruppen und eine vom Pilot unabhängige Phasenreferenz. Ein bewegter Einzelfleck kann ein Doppelbild erzeugen. Die [Ortsprüfung](pruefung/q04_ort/) gibt eine Bedingung an, unter der eine unabhängig begrenzte Bewegung diese Erklärung ausschliesst.

Ein Pilot mit 99,782 % Kontrast und null Phasenabweichung kann im Modell mit 5,818 mrad Fehler an einer seitlich versetzten Faser vereinbar sein. Deshalb werden beide Ausgangsmoden getrennt geprüft. Unter engeren Annahmen liegen die Obergrenzen bei 4,4043 mrad Mittenphase und 0,7565 Prozentpunkten optischem Teilfehler. Die [Herleitung](pruefung/Moden.md) nennt die Voraussetzungen und offenen Beiträge. Alle Zahlen sind Entwurfsrechnungen.

## Reproduktion

Im Verzeichnis [pruefung](pruefung/) oder nach dem Entpacken im Ordner `X6_QGC_04` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

[Prüfplan](pruefung/Pruefplan.json) · [24 Quelldateien](pruefung/Quellen.json) · [56 Prüfsummen](pruefung/SHA256SUMS) · [Prüfsummen der Veröffentlichung](SHA256SUMS)

SHA-256 des ZIP-Archivs ist `07834cd91dba49b0a5b3fb3c1f8f1b74e531e1965b246b31dd583ac7796d9982`.
