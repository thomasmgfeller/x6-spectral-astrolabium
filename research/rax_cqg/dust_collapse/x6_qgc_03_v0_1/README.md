# X6-QGC-03 · Was die Wegprobe zeigen kann

**23. Dezember 2026 · MTP-P0 · Entwurf v0.1 · Integration NOT_READY · Hardware und CHSH NOT_RUN · CST-DUST P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/) · [Fehlerrechner](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/X6_QGC_03.html#s6) · [Verlustrechner](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/pruefung/X6_QGC_03.html#s10) · [Forschungsbericht, 11 Seiten](pruefung/X6_QGC_03.pdf) · [Reproduktionspaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_03_v0_1/X6_QGC_03.zip)

Wir prüfen die optischen Toleranzen und zwei Gegenproben für den [Aufbau von X6-QGC-02](../x6_qgc_02_v0_1/). Die berechnete obere Fehlergrenze der untersuchten Teilstrecke beträgt im Referenzfall 2,977 Prozentpunkte. Mit engeren Winkeln, genaueren Platten und höchstens 5 mrad übriger Phase sinkt sie im Spektralmodell auf 0,952 Prozentpunkte. Eine Genauigkeitsgarantie für das Gesamtgerät steht aus.

Die gemeinsame Gegenprobe umfasst 24 Zellen. Bei 20 % und 10 % zusätzlichem Durchlass und den weiteren Modellannahmen erreicht der Plan mit 2 808 000 geeigneten B− eine Teststärke von mindestens 95,67 %. Die [Herleitung](pruefung/Nachweis.md) benennt die geprüften Nullmodelle und Gegenbeispiele. Die räumliche Trennung ist separat nachzuweisen. Alle Prüfungen sind projektintern.

## Offline prüfen

Im Ordner [pruefung](pruefung/) oder nach dem Entpacken im Ordner `X6_QGC_03` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

[50 Prüfsummen](pruefung/SHA256SUMS) · [Quellstand](pruefung/Quellen.json) · [Winkelstellungen](pruefung/Stellungen.csv) · [Prüfplan](pruefung/Pruefplan.json) · [Prüfsummen der Veröffentlichung](SHA256SUMS)

SHA-256 des ZIP-Archivs ist `97e3a259ef4d6a98612aae006c2f08a79a208af3a4e072dbacc44fe5069ac737`.
