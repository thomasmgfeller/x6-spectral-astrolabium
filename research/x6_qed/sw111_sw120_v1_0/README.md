# X6-QED · SW111–SW120 · Was beweist eine Schreibquittung?

1. Januar 2027 · [Studie DE / EN](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw111_sw120_v1_0/index.html#de) · [PDF](X6_QED_SW111_SW120.pdf) · [Prüfpaket](X6_QED_SW111_SW120_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Einzelstatus](status.json)

**SW115 STOP für die Zweischienenzelle. SW120 HOLD für die experimentelle Vorbereitung.** Die Studie beginnt beim [Merge von #711](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/76bb7ee25c2cd5ef81055edaf049642e33a81972). SW85, SW95 und SW105 bleiben STOP. Die jeweils vier ausgelassenen Folgeschritte bleiben NOT_RUN.

## Die Entscheidung in drei Schritten

1. [SW111 vor der Auswertung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/0ca70d9d506692e84d966bce15a63a4420efc76a) · Der [Prüfplan](Pruefplan.md) bindet die Bitpflicht an den Zeitpunkt der P-Anforderung, auch wenn das Schreiben scheitert. Je Probe muss sich eine leere Zelle neu auf 01 für Null oder 10 für Eins festlegen.
2. [SW112–114 vor dem Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/0477280dd42ffeb58b6d0c34d2b16f94dc3b409c) · [Zeit und Last](SW112.md), [Implementierung und Protokoll](SW113.md), [unabhängige Gegenrechnung](SW114_Kritik.md) und [vollständige Serien](SW114.md) wurden getrennt erarbeitet und zusammen geprüft.
3. [SW115 als eigener Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/e64504346caa3077eb2e8b50c5b23ab12b46b2fa) · Der [Entscheid](SW115.md) stützt sich auf einen zulässigen Verlauf, in dem die Zelle nach sauberem Reset eine falsche Schiene setzt und der Beobachter E diese Schiene korrekt quittiert.

| Schritt | Status und Reichweite |
|---|---|
| SW111 | Vorabplan verbindlich festgelegt |
| SW112 | Bedingte Zeitgrenze 49,75 ps bei 32 µs Referenzabstand |
| SW113 | Zweischienenzelle und unabhängiger Leser implementiert |
| SW114 | Identische Aufzeichnungen bei unterschiedlichem D-Bit in beiden Richtungen reproduziert |
| SW115 | STOP |
| SW116 | NOT_RUN · Bauteiltoleranzen und Robustheit |
| SW117 | NOT_RUN · Durchsatz, Speicher und Rückstau |
| SW118 | NOT_RUN · FPGA-Teilsynthese |
| SW119 | NOT_RUN · Neuer synthetischer Blindtest |
| SW120 | HOLD · Bilanz abgeschlossen, keine experimentelle Freigabe |

## SW120 · Bilanz

Die Zweischienenzelle erkennt im Modell einen stehen gebliebenen alten Zustand und einen nach der Rückstellung fehlenden Schreibvorgang. Auch bei einem wiederholten Wert ist ein neuer Übergang aus 00 erforderlich. Das schützt gegen zwei konkrete Fehlerarten aus der bisherigen Entwicklung.

Die Grenze liegt bereits bei der Wahl der Schiene. Bei der ersten START-Probe an Adresse 26 liegt D in einer Variante für 20 ps tief. Zum massgeblichen Zeitpunkt 6750 ps ist D null. Die Schiene für Eins wird neu gesetzt. E sieht die erfolgte Übergabe und quittiert die Eins bei 7175 ps. J tastet den Eingang bei 6766 ps ab, nach Ende des Einbruchs. Ein zweiter Versuch an Adresse 23 bestätigt eine Null bei anliegender Eins. Die D-Störung und die falsche Auswahl liegen im selben beliebig gestörten C-Zweig. Für den Nachweis ist kein zusätzlicher Beobachterdefekt erforderlich.

In der eigens abgeleiteten intakten Pflichtkontrolle beginnen alle STARTs bei Offset 5 ns. Die Einzelvarianten verändern je ein D-Bit bei unveränderten sichtbaren Daten, einschliesslich der vollständigen Belege. Alle 36 000 Ergebnisse und SW16 bleiben gleich. Eine Sperre aufgrund dieser Daten allein würde auch die intakte Pflichtkontrolle sperren. Die elektrische Zuordnung war in diesen Versuchen korrekt. Verletzt ist die lückenlose Bitübernahme. Die öffentlichen Vergleichsläufe mit insgesamt 108 000 IDs ergeben weiterhin positiv, negativ, positiv. Die zusätzlichen Varianten sind keine neuen unabhängigen Versuche.

Die Modellzeiten lassen 0,25 ps Reserve am P-Eingang und 46,499 ps über der verlangten Erholungszeit vor der nächsten Leerprüfung. Die Zeitmarken allein beweisen die lokalen Fristen nicht. Weder die Schaltung mit ihren Lastannahmen noch ihre Fehlerunabhängigkeit wurde an Hardware gemessen. Die Studie liefert keine Hardware-, Labor-, Photonen- oder QKD-Freigabe.

**Nächste Forschungsfrage.** Für welche Klasse von Beobachtern lässt sich beweisen, dass eine zusätzliche Quittung hinter der Schienenwahl keine Information über den früheren D-Pegel liefert? Eine solche Aussage müsste die zulässigen Fehler, die verfügbare zeitliche Auflösung und jede unabhängige Information vor der Schienenwahl ausdrücklich benennen. Der vorliegende STOP gilt für SW111.

## Offline wiederholen

ZIP entpacken und unter X6_QED_SW111_SW120 in den Ordner research/x6_qed/sw111_sw120_v1_0 wechseln. Python 3.12.16, nur Standardbibliothek.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

[verify.py](verify.py) prüft die Studieninhalte und die [178 referenzierten Dateien](reference.json). Es erzeugt sechs JSON-Ausgaben erneut und vergleicht sie byteweise. Mit `--quick` wird nur die lange Vollserienrechnung aus dem Archiv übernommen. Die äussere Liste enthält auch die Prüfsumme des ZIP. Die innere Liste erfasst die entpackte Studie. Für die separaten Vorgängertests im vollständigen Checkout siehe [SW114](SW114.md).
