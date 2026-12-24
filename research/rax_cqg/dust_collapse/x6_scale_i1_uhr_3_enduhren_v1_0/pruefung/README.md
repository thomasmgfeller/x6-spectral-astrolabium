# X6-SCALE I1.19 · Kausale Entstehung der Uhr bei Ereignis 3 unter beschränkten Enduhren

24. Dezember 2026 · Offene Variante A · Interne mathematische Untersuchung · P3 HOLD

Eine früh gesetzte Uhr ist unter zusätzlichen Annahmen möglich. Eine Obergrenze der Enduhren liefert keine allgemeine Auswahlregel. Die Hilfskonstruktion scheitert an zwei weiteren Präparationen und ersetzt die ursprüngliche Paarregel nicht.

[Bericht und interaktiver Versuch](../X6_SCALE_I1_19.html) · [Druckfassung](../X6_SCALE_I1_19.pdf) · [Laufprotokoll](Lauf.txt)

| Gegenstand | Nachweis | Rechenprogramm |
|---|---|---|
| Bereich von Z und zwingende Ausgangssumme bei 3 | [Schranken](grenze19/Schranken.md) | [zeiten.py](grenze19/zeiten.py) |
| Informationsbedarf bei unveränderter Paarregel | [Original](Original.md) | [original.py](original.py) |
| Lokale Zusatzregel bei drei offenen Enden | [Konstruktion](lokal19/Nachweis.md) | [lokal.py](lokal19/lokal.py) |
| Zwei Ausschlüsse bei unveränderter Übertragung | [Transfer](lokal19/Transfer.md) | [transfer.py](lokal19/transfer.py) |
| Vier Enden mit festen Gewichten und gleichen ungeordneten Uhren | [Vertauschung](Tausch.md) | [tausch.py](tausch.py) |
| Zehn Endpaare und isolierte frühe Rechnung | [Ausgangspunkt I1.16](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c8dcc67a088469c589d8a52f886a59b55f0779ad/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/Abschlussprobe.md) | [kontrolle.py](kontrolle.py) und [geburt.py](geburt.py) |

## Nachrechnung

ZIP vollständig entpacken und im Verzeichnis X6_SCALE_I1_19 mit Python 3.12 und Standardbibliothek ausführen. Der vollständige Lauf benötigt mehrere Minuten. Ausgaben ausserhalb des Prüfverzeichnisses speichern.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer prüft alle SHA-256-Einträge, wiederholt die sechs neuen Untersuchungen und die mitgelieferte Vorgängerrechnung. Er vergleicht die Ausgaben zeilenweise mit [Lauf.txt](Lauf.txt) und [Referenzlauf.txt](Referenzlauf.txt). Die frühere Referenz umfasst die erneute Prüfung der zehn numerischen Intervalldatensätze in der eingebetteten [I1.16-Ansicht](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c8dcc67a088469c589d8a52f886a59b55f0779ad/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/X6_SCALE_I1_16.html). Der Kurzlauf prüft dieselben Dateien und wiederholt nur die neuen Rechnungen. Die PDF- und HTML-Gestaltung wird nicht durch das mathematische Zertifikat bewiesen.

~~~sh
python3 -IBS verify.py --kurz
python3 -IBS geburt.py -1 0.328655
python3 -IBS geburt.py 1 0.388394
~~~

Die letzten beiden Aufrufe verwenden nur die Schalterstellung und die vorgegebene Sollreaktion im Modus L bei W = 2049. Die Eingabe mit Dezimalpunkt ist rational. Die Regel C lehnt Aufrufe ausserhalb ihres Prüfintervalls ab. Nur der getrennte Übertragungstest extrapoliert sie. Die Intervallrechnungen prüfen alle Ungleichungen mit Brüchen. Optimierung und Suchverfahren lieferten lediglich Vorschläge. Diese Studie ist keine unabhängige Replikation, kein experimenteller Befund und keine Freigabe für P3.

## Herkunft

Basis ist [X6-SCALE I1.18 auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c8dcc67a088469c589d8a52f886a59b55f0779ad/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/) vom Stand nach PR 621. Das vollständige Vorgängerpaket liegt im [Prüfarchiv](../X6_SCALE_I1_19_Pruefpaket.zip) unter `ref/`. Die Dateien hier auf GitHub dokumentieren die neuen Untersuchungen. Zum Ausführen bitte das Archiv verwenden.

- I1.18 ZIP SHA-256 `4c01f5436fb74f736b570531a549f4452768f3813eaefef059953ad4294b9dbe`
- SHA-256 von `ref/SHA256SUMS` `75bf63ef13fcda3dfdcd2c9059ea3d9808a68f59202baf1f0b32c3217b2d27d9`
- [Lizenz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c8dcc67a088469c589d8a52f886a59b55f0779ad/LICENSE) und [Hinweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c8dcc67a088469c589d8a52f886a59b55f0779ad/NOTICE)

## Interaktive Ansicht

Optional mit installiertem Node.js prüft `python3 -IBS ansicht.py` alle 3 502 Positionen des Uhrenrechners und 202 Positionen der Gegenprobe. Dazu führt der Prüfer den eingebetteten JavaScript-Code mit einer minimalen Nachbildung der benötigten Eingabe- und Ausgabefelder aus. Es erfolgt kein visueller Browsertest. Die vier Uhrenwerte in der statischen Abbildung beziehen sich immer auf die erste Familie bei u = 1. Die Anzeige verwendet gerundete Koeffizienten. Die Beweise und ihre ganzzahligen Schranken sind separat im Paket enthalten.
