# X6-QED · Versuchserfassung vor Aggregation · SW11–SW20

31. Dezember 2026 · **SW15 PASS im digitalen Modell M. Experimentelle Vorbereitungsreife HOLD.**

Das alte Verfahren konnte durch Umetikettierung von 2013 Fehlern einen scheinbaren Erfolg melden. Nun wird jeder START vor dem Filtern registriert. Zwei Leser rekonstruieren unabhängig denselben ungefilterten digitalen Eingang. Beide Aufzeichnungen müssen in allen Rohbits übereinstimmen. Bei einem Konflikt entfällt die gesamte Aussage. Der Nachweis hängt an einem unverfälschten Abgriff, einem vertrauenswürdigen Takt, START-Plan, Programm und einer externen Verwahrung mit mindestens einem ehrlichen Leser bis zum Abschluss. Prüfsummen allein bezeugen weder Herkunft noch Zeitpunkt.

## SW20 · Abschluss und Nachweisstand

| Schritt | Ergebnis und Grenze |
|---|---|
| [SW11](Pruefplan.md) | Modell, Angreifer, zulässige Ausfälle und Entscheid vorab festgelegt |
| [SW12](SW12.md) | 36 000 IDs je Vollserie. Acht Takte, vier Ports, keine Auflösung innerhalb eines Bits |
| [SW13](SW13.md) | Takt- und Portleser mit getrennter Rekonstruktion, 1060 Statusprüfungen. Physische Trennung offen |
| [SW14](SW14.md) | SW09 reproduziert und abgewehrt. [Angriffe](SW14_Angriffe.md) und Gegenbeispiel an der gemeinsamen Quelle |
| [SW15](SW15.md) | [Bindender PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/454b0dc70fb858945b0ed4183037f39c69dd2727) nur in M |
| [SW16](SW16.md) | Konservative Grenzen je Serie. Die alten 3987 Treffer ergeben nur 0,6405 als Untergrenze |
| [SW17](SW17.md) | Fünf [vorab definierte](Blindplan.md) Blindserien. Ideal und leicht positiv, Null, Gleichstand und stark negativ |
| [SW18](SW18.md) | QEDR0001 als separate FPGA-Byte-Spezifikation geprüft. Keine Synthese |
| [SW19](SW19.md) | Drei Systemserien. Ideal und moderat positiv, stark negativ. Gemeinsame Impulsunterdrückung unerkannt |
| SW20 | Modell für weitere Entwurfsprüfung geeignet. Experimentelle Vorbereitung und Labor bleiben gesperrt |

**Architekturentscheid.** Das START-Register, zwei Rohpfade und der konservative Vergleich gehören gemeinsam in den Entwurf. SGNCv007 bleibt reine Summenkontrolle. Eine valide Aufzeichnung kann immer noch ein physisch falsches Signal zeigen. Vor einem realen Test fehlen unabhängige Evidenz zum Abgriff und zur Verwahrung, Ressourcen- und Timingnachweis sowie eine validierte optische Umsetzung. Keine Aussage über Teleportation oder kausale Nichtseparierbarkeit. CHSH, Decoder C0 und X6-SCALE bleiben getrennt.

**Nächste Forschungsfrage.** Wie lässt sich für jede ID unabhängig belegen, dass ein START physisch stattfand und kein gemeinsamer Fehler zwischen Detektor und Aufteilung einen tatsächlich vorhandenen Impuls unterdrückt hat?

## Offline nachrechnen

[PDF](X6_QED_SW11_SW20.pdf) · [Prüfpaket](X6_QED_SW11_SW20_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

Im entpackten Verzeichnis oder direkt im Studienordner mit Python 3.11 oder neuer `python3 -IBS verify.py` ausführen. Nur Standardbibliothek. Das Programm prüft Dateiinventar und Referenzen, führt neun Programme erneut aus und vergleicht deren JSON-Ausgaben. Das ZIP enthält die früheren öffentlichen Vergleichsdateien unter reference. Seine interne Prüfliste umfasst die Studie ohne das ZIP selbst. Die externe Prüfliste erfasst auch das Archiv. Keine digitale Signatur.

## Grundlagen

- [SW01–10, PR 701](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/e0cdfc16d6758f9b09602cfa339c976312058892/research/x6_qed/sw01_sw10_v1_0) mit SW05, SW07–09, Blindplan und Referenzreplay. SW05 gilt nur für das ideale XY-Modell gegenüber K.
- [SGNCv007](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e0cdfc16d6758f9b09602cfa339c976312058892/experiments/photonic-two-qubit/reference/sagnac_v0_7/docs/TRANSPORT.md) als unveränderte Vergleichsschnittstelle.
- [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830) für unabhängige beschränkte Zufallsvariablen. [Chiribella et al.](https://arxiv.org/abs/1810.10457) für den theoretischen Switch-Hintergrund.
