# X6-SCALE I1.11 · Physikalische Voraussetzungen für die Erhaltung von Uhr 3 und Gewicht 19

**22. Dezember 2026 · Offene Variante A · Interner Modelltest · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/) · [Vier Uhren ausprobieren](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/X6_SCALE_I1_Randdynamik.html) · [Bericht](X6_SCALE_I1_Randdynamik.pdf) · [Prüfpaket](X6_SCALE_I1_Randdynamik_Pruefpaket.zip) · [Beweise und Prüfprogramme](pruefung/) · [SHA-256](SHA256SUMS)

## Wann schützt ein Teiler die frühen Werte?

[I1.10](../x6_scale_i1_kausale_erhaltung_v1_0/) setzt eine freie späte Wahl und vollständige Fortsetzungen ohne nachträgliche Auswahl voraus. I1.11 untersucht, was ein klassisches Randgerät dafür leisten kann. Die Regel für den einzelnen Ausgang aus [I1.6](../x6_scale_i1_wachstumsregel_v1_0/) bleibt fest. Die Eltern der zwei neuen Ausgänge sind zunächst frei.

Wenn der Teiler nur die veränderliche Randreaktion des Einzelabschlusses empfängt und beide Ausgänge darauf reagieren, müssen deren Kopplungsvektoren zum ursprünglichen Vektor parallel sein. [Die vollständige Prüfung](pruefung/rand.md) lässt je Stamm genau ein Elternpaar zu. Bei gleicher Aufteilung des Gewichts ergibt das Zusammenfassen beider Enden mit ihrer mittleren Uhrzeit wieder die eindeutige Einzellösung. Deshalb bleiben Uhr 3 und Gewicht 19 erhalten.

| Stamm | Geprüfte Paare | Eltern jedes Endes | Kleinster relativer Abstand im Vier-Uhren-Test |
| --- | ---: | --- | ---: |
| N25 | 102 378 | 23 | 5/162 |
| N26 | 119 316 | 11, 13, 23 und 24 | 1/8 |

Im verlustfreien Gerät genügt ein gemeinsamer Versuch an den Uhren 6, 11, 13 und 18 im Verhältnis 1, 6, 4, 4. Der [Test](pruefung/vier.py) vergleicht die quadratische Energie einer kleinen Antwort bei festen Endzeiten. Alle 2 325 gemeinsamen Auswahlen von höchstens drei Uhren unter 0 bis 23 lassen in mindestens einem Stamm eine Verwechslung zu. Die Aussage gilt für den Vergleich über alle möglichen Vorgängermengen.

## Grenzen und Gegenprobe

Die [Ordnung](pruefung/orte/schalterorte.md) erlaubt die Wahl bei 23, in N26 auch bei 24. Der Teiler kann jeden vorbereiteten Referenzfall ohne Aussortierung fortsetzen. Ein zusätzlicher [Zeiger](pruefung/leser/leser.md) unterscheidet mit einem Bit die ursprüngliche Verknüpfung von Abweichungen. Sein Einsatz erfordert eine eigene Wechselwirkung und die vorab kalibrierte Referenz.

Das [Gegenbeispiel](pruefung/mass/endmass.md) zeigt, dass Stationarität, Vertauschungssymmetrie und eine gemeinsame Normierung allein die frühen Werte offenlassen. Die Entstehung des einzelnen Eingangs, die freie Bedienung und die Kalibrierung bleiben physikalische Zusatzannahmen. Der Vier-Uhren-Test wurde am Modell entworfen. Eine reale Messung steht aus.

## Nachrechnen

Für 168 Eingaben und 1 008 Abschlüsse bleiben alle 34 272 rational verglichenen Gleichungsreste unverändert. Die [Rechnung](pruefung/Lauf.txt) verwendet die zertifizierten Polynomwerte der Vorstufen. Der exakte Satz beruht auf der algebraischen Identität und der Eindeutigkeit der Einzelregel.

Das [Prüfpaket](X6_SCALE_I1_Randdynamik_Pruefpaket.zip) vollständig entpacken und im Verzeichnis **X6_SCALE_I1_Randdynamik** mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Offline-Prüfung verwendet nur die Standardbibliothek. Sie kontrolliert 269 SHA-256-Werte und vergleicht beide Läufe mit den archivierten Protokollen. Der optionale Anzeigetest mit **python3 -IBS anzeige_test.py** benötigt zusätzlich Node.js und prüft alle 4 802 Kombinationen aus Stamm und Reglerstellung.

SHA-256 des vollständigen Archivs

~~~text
17a3db541c68c46b019b855e2369fcb3316cd73fa6fa90667a3794f1ec664cc8
~~~
