# X6-QGC-02 · Zwei Wege hinter einer Faser

**23. Dezember 2026 · MTP-P0 · Entwurf v0.1 · Integration NOT_READY · Hardware und CHSH NOT_RUN · CST-DUST P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/) · [Wegprobe](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/X6_QGC_02.html#weg) · [Forschungsbericht, 11 Seiten](pruefung/X6_QGC_02.pdf) · [Reproduktionspaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/X6_QGC_02.zip) · [Stellprobe 1:1](pruefung/X6_QGC_02_Stellprobe.pdf)

Zwei gleichgerichtete Strahlversetzer und drei gemeinsame Wellenplatten bilden im Idealmodell die 15 Einstellungen des [vorherigen Versuchsplans](../x6_qgc_01_v0_1/mtp-p0/) nach. Die Kodierung verwendet Ort und Polarisation gemeinsam. In 2 166 Gegenproben blieben die Endsignale beim Entfernen beider Strahlversetzer gleich. Der Entwurf fordert deshalb unabhängige Ortsbilder, vier Maskenstellungen und eine absolute Lichtbilanz.

Der Trägerbedarf von 680 × 195 mm gilt im Platzmodell einschliesslich Pilotkoppler. Die Öffnung von BD2, die reale Stabilität und die Übertragung des Pilotlichts sind offen. Die [Stückliste](pruefung/Stueckliste.json) enthält drei Preiszeilen für neun Optiken und 16 offene Positionen. Es besteht keine Freigabe für Beschaffung, Fertigung oder Laborbetrieb.

## Offline prüfen

Im Ordner [pruefung](pruefung/) oder nach dem Entpacken im Ordner `X6_QGC_02` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

[49 Prüfsummen](pruefung/SHA256SUMS) · [Quellstand](pruefung/Quellen.json) · [Winkel](pruefung/Winkel.csv) · [Prüfplan](pruefung/Pruefplan.json) · [Prüfsummen der Veröffentlichung](SHA256SUMS)

SHA-256 des ZIP-Archivs ist `f4e1d6eb3511ee9812bda83a1321a104add01d935f2a8df51cb95b0e3ba4e9d1`.
