# Frühe Geburt: Anschluss an alte Staubgleichungen und Skalarquelle

Dieser Teilversuch ergänzt die Wahrscheinlichkeitsrechnung um den bisherigen
stationären Quellenversuch. Er verwendet eine **fest vorgegebene frühe
Präparation**, die vollständig vor der archivierten alten Ordnung liegt. Die
Gewichte und Uhren des neuen Frühteils werden hier nicht als freie
Staubvariablen gelöst.

## Ausgeführte Prüfungen

| Prüfung | Umfang | Befund |
| --- | ---: | --- |
| Ein zulässiger Geburtsausgang je Sechserideal | 11 + 10 + 11 = 32 | Alle Vorgängerideale werden erfasst, einschliesslich Nichttreffern. |
| Neuer Frühteil vor N23, N25 und N26 | 96 Ordnungen | Die neue Geburt liegt jeweils in der Vergangenheit aller 18 bisherigen Stellplätze. Dies ist eine Eigenschaft des gewählten ordinalen Anschlusses. |
| Änderung der alten freien Staubresiduen | 1 088 Kombinationen aus Frühteil und archiviertem Zustand | Die Änderungen verschwinden exakt. |
| Stationäre Skalarquelle bei bekannter Fortsetzung | 672 Kombinationen aus Frühteil, Fortsetzung und Operatorparameter | Für jede Kombination existiert ein Quellen-/Haltekraft-Paar, das beide Empfängeranschlüsse zugleich erfüllt. |
| Gemeinsame Skalarquelle bei unbekannter Fortsetzung | 224 Kombinationen aus vollständig bekanntem Frühteil und Operatorparameter | Keine gemeinsame Quellen-/Haltekraft-Regel; für jeden Fall liegt ein normierter linker Nullzeuge vor. |

Die 34 archivierten Zustände teilen sich in zwei N23- und je 16 N25-/N26-Fälle.
Die sieben übernommenen Operatorparameter sind
`0, 1/2, 1, 33/2, 35/2, 64, 256`. Sie sind keine neu angepassten Parameter.
Die 18 erlaubten Stellplätze sind
`1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 18, 19, 21`.

## Was die Erhaltungsprüfung aussagt

Alle Intervalle zwischen alten Ereignissen behalten ihren Inhalt. Folglich
bleiben auch deren archivierte Intervallkoeffizienten samt bereits vorhandenen
Gerätetermen erhalten. Ein neuer Kreuzterm vom Frühteil zu einem alten Ort
endet bei keinem frei variierten positiven Altgewicht. An allen betroffenen
freien alten Uhren ist das archivierte Gewicht exakt null. Die Änderungen der
alten freien Dichte- und Uhrresiduen verschwinden daher identisch für alle
frühen Uhrwerte. Es handelt sich um einen Nachweis für **Residuenänderungen**,
nicht um eine neue Lösung aller alten und neuen Feldgleichungen.

Die Einschränkung auf feste frühe Präparation ist wesentlich. Im übernommenen
Staubmodell gilt für eine frei variierte positive Dichte die Bedingung
`D = 0`. An der alten Wurzel jedes Frühideals ist jedoch `D = 19`, und an jedem
der ersten direkten Nachfolger ist `D = 19 + (T_j - T_Wurzel)^2 > 0`.
Das Hinzufügen eines maximalen Ereignisses verändert diese Vergangenheiten
nicht. Eine vollständig frei variierte positive Anfangsmaterie wird durch den
vorliegenden Versuch deshalb nicht hergestellt.

## Was die Skalarprüfung voraussetzt

Auf jeder neuen Ordnung wird der bisherige Intervall-Laplace-Operator neu
aufgebaut. Das Skalarfeld ist wie zuvor kausal ab altem Ort 1 gestützt.
Feld und Quelle verschwinden an den sieben früheren Orten. Die Gleichungen
dieser früheren Orte werden mitgeführt. Die Quellen und Haltekräfte dürfen nur
an den 18 übernommenen Stellplätzen wirken. Der bisherige Zielwert 1 und die
beiden Empfängeranschlüsse 11 und 13 bleiben dieselben.

Bei den Einzelproblemen ist die gesamte Fortsetzung N23, N25 oder N26 bekannt.
Bei den gemeinsamen Problemen sind dem Regler das vollständige ursprüngliche
Frühideal, die konkrete neue Vorgängermenge, der Stellplatz und der
Operatorparameter bekannt. Seine Befehle müssen jedoch für alle drei
zugelassenen Fortsetzungen dieselben sein. Diese grosszügige Kenntnis des
gesamten Frühteils genügt in keinem der 224 Fälle. Ein blosses Auftretensbit
oder eine kleinere Zusammenfassung des gleichen Frühteils kann diese
Unmöglichkeit nicht aufheben. Der Nachweis betrifft genau den beschriebenen
Kontrollraum; er ist kein allgemeines Unmöglichkeitstheorem für jede
Materiekopplung oder andere Randbedingungen.

Insbesondere werden die numerischen Befehle vorab allein aus Frühteil,
Stellplatz und Operatorparameter bestimmt. Eine spätere lokale Rückkopplung,
deren Stellwert von einem inzwischen neu gemessenen Feld abhängt, wird durch
diese Gleichsetzung nicht geprüft. Auch eine solche Rückkopplung benötigt
kausal erreichbare, gegebenenfalls spätere Stellereignisse. Die erst nach dem
N23-Stamm entstehenden Staubereignisse liegen vor keinem der 18 alten Orte.

## Offline-Reproduktion

Python ab 3.10 mit SymPy 1.14; geprüft mit Python 3.12 und SymPy 1.14.0.
Das Archiv benötigt keine verschachtelten ZIPs und keinen Netzwerkzugriff.

```sh
python3 -B stationaritaet_pruefen.py
```

Dieser Befehl prüft die Prüfsummen, baut alle Geometrien neu auf und kontrolliert
die gespeicherten Skalarfelder unmittelbar in den Gleichungen beider
Empfänger. Für jedes unlösbare gemeinsame Problem werden die Zeilen unabhängig
vom ursprünglichen `LocalControl`-Assembler erneut aufgestellt und der
gespeicherte rationale Zeuge `y` erfüllt exakt `y^T A = 0`, `y^T b = 1`.
Eine erneute lineare Lösung ist für diese Zertifikatsprüfung nicht erforderlich.

```sh
python3 -B stationaritaet_pruefen.py --solve
python3 -B stationaritaet_pruefen.py --dust-only
```

`--solve` wiederholt zusätzlich alle 896 linearen Rechnungen und vergleicht
die Ergebnisse. `--dust-only` prüft ausschliesslich die 1 088 alten
Staubresiduenänderungen.

## Datenherkunft und Grenzen

`Stationaritaet_Provenienz.json` enthält Quellpfade, SHA-256-Werte und den
verwendeten Repository-Stand
`1428bf6467527818a65dff0b421e0d23e530137b`. `kragen.py` und `steuerung.py`
sind unveränderte Kopien der dokumentierten Repository-Dateien. Die Funktionen
`weights` und `laplace` in `skalar_kern.py` sind ebenfalls unverändert
übernommen; ihre Einzelhashes sowie der Hash der ursprünglichen Datei sind
festgehalten. Der Datensnapshot wurde nach Prüfung der ursprünglichen
Archivmanifeste erzeugt. Er enthält Ordnungen, alte Uhr-/Gewichtsintervalle,
Koeffizienten, Empfängerrelationen und die ursprünglichen Skalarmatrizen.
Letztere werden aus den Relationen nochmals berechnet.

Die Datensätze bleiben endliche, gesteuerte Modellpräparationen. Weder eine
neue dynamische Quellkopplung noch eine physikalische Radius- oder
Flächenmessung wird hier abgeleitet. **P3 bleibt HOLD; acht Pilotradien und
60 P3-Prüfpunkte bleiben NOT_RUN.**
