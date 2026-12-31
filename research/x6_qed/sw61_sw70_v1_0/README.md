# X6-QED SW61–SW70 · Dritter Messweg bei gemeinsamem Ausfall

**SW65 PASS im elektrischen Modell E. SW70 HOLD für Hardware und Labor.** Die unabhängige C-Aufzeichnung sperrt den Doppel-START und den Datenfall auch nach gemeinsamem Austausch von A und B. Ein zusätzlicher stiller Ersatz von C kann die Fehlfreigabe wiederherstellen. Es gibt keine Hardware-, Experiment- oder QKD-Freigabe.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw61_sw70_v1_0/index.html#de) · [Bericht](X6_QED_SW61_SW70.pdf) · [Offline-Paket](X6_QED_SW61_SW70_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS) · [Status](status.json)

| Schritt | Nachweis |
|---|---|
| [SW61](Pruefplan.md) | [Fixierter Plan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/78b0ddf0b70dc8dbab2395baa8d3b08309f4fb68) nach #706 |
| [SW62](SW62.md) | Neuer Anschluss mit 11 pF, unabhängiger Messweg C im Modell, 1 ns Raster und 50 ps Fehlerbudget |
| [SW63](SW63.md) | Vier Klassen erhalten die lokalen A-Regeln. 2264 veränderte Bitpositionen verworfen. Rohdaten bleiben gebunden |
| [SW64](SW64.md) | [Kontinuumsbeweis](SW64_Beweis.md), [unabhängige Suche](SW64_Kritik.md) und vollständige Serien. [Nachweise vor Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/3b8eedd1389bba6dfe377e937b095cdf85ca5e31) |
| [SW65](SW65.md) | [Verbindlicher PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/e51467cce2eaa21dfb32380ebad04ba1fde71504) für E. Ein Zweig defekt oder A/B gemeinsam ersetzt |
| [SW66](SW66_SW67.md) | 8192 Einzelkontrollen und 8192 gemeinsame Ersetzungen. Temperatur und Versorgung nur hypothetisch parametrisiert |
| [SW67](SW66_SW67.md) | 77 500 950 Byte je Kopie ohne Zusatzfelder, separates Modell für quittierte Übertragung |
| [SW68](SW68.md) | Tatsächliche Teilsynthese für ECP5, 176 LUT4 und 3200 Vergleiche an der Netzliste |
| [SW69](SW69.md) | [Vorabplan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/23eed0cd6c5c0d1f6e564f8f451b7605b7febe0a) erfüllt. 108 000 Einzelwerte und 43 200 900 C-Bits stimmen, alle vier Gegenproben sperren |
| SW70 | Modellabschluss. Die Umsetzung bleibt auf HOLD |

## SW70 · Nächste Forschungsfrage

Wie kann eine eigene, überwachte Zeitbasis über 2,88 ms trotz Drift und gemeinsamer Störungen innerhalb 50 ps bleiben und wie lassen sich Lücken im Übergang zum Speicher vor Freigabe erkennen? Bei freilaufender Uhr und 1 ppm entstünden bereits 2880 ps Abweichung. Ohne Nachweis der physischen Fehlertrennung, Zeitreserve und externen Originalverwahrung bleibt der gemeinsame Ausfall aller drei Aufzeichnungen offen. Auch die feste Quellform und Last brauchen unabhängige Prüfung. SW05, SW15, SGNCv007, QEDR0001, C0, CHSH und X6-SCALE bleiben unverändert. Weder optische Emission noch Detektion werden durch den elektrischen Nachweis belegt.

## Reproduktion

Im Studienverzeichnis oder entpackten Archiv Python ab 3.11 mit Standardbibliothek verwenden (geprüft mit 3.12.16). Alle generierten Prüfvektoren sind deterministisch, die Laufnummern stehen in den Programmen. Der Vergleich ist bytegenau nach Vereinheitlichung der Zeilenenden.

- `python3 -IBS verify.py --history` wiederholt zusätzlich die historischen Serien unter ihren ursprünglichen Lasten.
- `python3 -IBS verify.py` wiederholt den neuen Block inklusive der Netzlistenprüfung. Die separate Neusynthese ist in SW68 beschrieben.
- `python3 -IBS verify.py --quick` prüft das Paket, die lokalen Rechnungen und die archivierten Resultate der aufwendigen Serien und Eckfälle, ohne diese langen Läufe zu starten.

Das ZIP enthält unter reference die in [reference.json](reference.json) ausgewiesenen Quellen vom Stand 16add8db. Die äussere Liste umfasst zusätzlich das ZIP. Prüfsummen setzen einen vertrauenswürdigen Vergleichsstand voraus.
