# X6-SCALE I1.7 · Übertragbarkeit der Wachstumsregel ohne Neukalibrierung

**22. Dezember 2026 · Offene Variante A · Interner mathematischer Modelltest · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/) · [Interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/X6_SCALE_I1_Transfer.html) · [Forschungsbericht](X6_SCALE_I1_Transfer.pdf) · [LaTeX](X6_SCALE_I1_Transfer.tex) · [Prüfpaket](X6_SCALE_I1_Transfer_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

Die Gewichte bei 16 und 19 wurden mit den [Koeffizienten von I1.6 aus #603](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/Felder.json) vorhergesagt. Die [168 Vorhersagepaare](pruefung/Prognosen.json) und die Fehlergrenzen bleiben für sämtliche Eingriffe gleich. I1.6 erzeugt die neuen Ordnungen nicht von selbst. Wir geben die Änderungen von aussen vor und prüfen, welche Folgen sie für die stationären Gleichungen haben.

## Wann ist ein Vergleich möglich?

[Versuch A](pruefung/eindeutig.md) schliesst 48 neue Kontaktmuster mit der Kette von 7 bis 10 aus. Bei [Versuch B](pruefung/innen.md) ergeben sich aus 116 gerichteten Ergänzungen im Innern 67 angebotene Abschlüsse. Keiner ist zulässig. Auch das [dritte gemeinsame Kind in C](pruefung/drittes.md) führt zu einem Widerspruch. Ohne zulässige stationäre Lösung gibt es keinen Zielwert für eine Gewichtsprognose.

In der [getrennt festgelegten Zusatzprobe D](pruefung/Zusatzplan.md) teilt sich das Endgewicht gleichmässig auf zwei unvergleichbare Endereignisse mit gemeinsamer Uhr auf. Der bisherige Ausgang behält seine Eltern. Die Bezeichnungen N25 und N26 beziehen sich auf den Stamm vor der Teilung.

| Vergleich im Raster bei geänderter Endverknüpfung | Anzahl |
| --- | ---: |
| Beide Gewichte innerhalb der Toleranz | 160 |
| Nur das Gewicht bei 19 innerhalb der Toleranz | 75 |
| Beide Gewichte ausserhalb der Toleranz | 7 |
| Keine zulässige Lösung | 598 |

Das sind 840 Rasterfälle. Die [Ergebnisdatei](pruefung/Transfer.json) enthält zusätzlich 336 identische Kontrollen einschliesslich Wiederholungen. Die Zählung ist keine Wahrscheinlichkeitsaussage. In keiner der tatsächlich geänderten Varianten bleiben alle alten Felder innerhalb der Gleichungstoleranz.

## Warum die Information über 13 zählt

Im Stamm N26 hat der zweite Ausgang in D2 die direkten Eltern 23 und 24. In D4 kommt 13 hinzu. Bei denselben frühen Eingaben und überall, wo beide Varianten zulässig sind, unterscheiden sich die Zielwerte für das Gewicht bei 16 um mehr als 4,50 · 10⁻⁹. Jede gemeinsame Schätzung verfehlt daher mindestens einen Zielwert um mehr als 2,25 · 10⁻⁹. Erlaubt sind 2,20 · 10⁻⁹. Für 19 trifft I1.6 bei diesem Paar beide Ziele.

Der [Ausschluss](pruefung/teilung.md) setzt die gemeinsame Endzeit, die Lastteilung und die fehlende frühe Unterscheidung der beiden Abschlüsse voraus. Ob eine kausale Regel schon vor 16 einen der beiden Abschlüsse festlegt, bleibt offen. Der Befund belegt keine Rückwirkung aus der Zukunft.

## Nachrechnen

Das [Prüfpaket](X6_SCALE_I1_Transfer_Pruefpaket.zip) enthält die Referenz I1.6 und alle Vorstufen. Nach dem vollständigen Entpacken im Ordner **X6_SCALE_I1_Transfer** mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer kontrolliert 181 Prüfsummen und vergleicht beide neu berechneten Protokolle. Er braucht nur die Standardbibliothek. Die [Leseansicht](pruefung/) bietet Zugriff auf einzelne Nachweise und Programme. Für den optionalen Test der interaktiven Ansicht steht im Paket **anzeige_test.py** mit Node.js bereit.

SHA-256 des vollständigen ZIP-Archivs

~~~text
2909e1499a67c518d8d3bf63851dd3ae111cfef2ec975bbf9e834c93a6928732
~~~
