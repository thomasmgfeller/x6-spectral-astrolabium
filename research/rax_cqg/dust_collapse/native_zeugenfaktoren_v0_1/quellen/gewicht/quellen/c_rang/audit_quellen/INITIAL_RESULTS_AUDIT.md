# Lesender Audit der ersten vollständigen C-Rangrechnung

**Status: PASS. Keine Blocker.**

Geprüft wurde der gespeicherte Stand in
`native_c_rang_y4gleichy5_v0_1` nach Abschluss der ersten symbolischen
Rechnungen, der ersten Intervallbewertungen und ihrer Vergleiche.
Der Audit liest Aufzeichnungen, prüft SHA-256, Chronologie, Schemata und
Referenzen und vergleicht die vollständigen unabhängigen Register.
Er erzeugt keine Polynome, führt keine Polynomoperation, neue
Intervallbewertung oder wissenschaftliche Wiederholung aus.

## Quellen, Siegel und echte Erstprozesse

Das Plan-Siegel bindet 461 Dateien; sein SHA-256 lautet
`35ff8ee9f933f590a5fea149afbfd5c84655e0728d1f2f26d39ccaaea24b2643`.
Alle vier Siegel stimmen mit ihren aktuellen Mitgliedsbytes überein.

| Phase | Gebundene Dateien | Erstellungszeit UTC |
| --- | ---: | --- |
| Plan | 461 | 2026-12-09 15:24:03.662657 |
| Getrennte symbolische Erstresultate | 7 | 2026-12-09 15:24:59.324581 |
| Symbolresultate einschliesslich Vergleich | 11 | 2026-12-09 15:25:01.392643 |
| Getrennte Intervall-Erstresultate | 8 | 2026-12-09 15:26:10.916060 |

Alle sechs tatsächlichen wissenschaftlichen und vergleichenden Erstprozesse
sind PASS, Exitcode 0, ohne Zeitabbruch oder stderr. Ihre exklusiven
Startmarker, Befehle, Beobachter- und Planpins, stdout-Hashes sowie die
Hashes der tatsächlich erzeugten Register stimmen überein.

Die zeitliche Folge ist vollständig geprüft: Plan vor beiden symbolischen
Läufen; getrennte Symbolversiegelung vor dem Symbolvergleich; gemeinsames
Symbol-Siegel vor beiden Intervallläufen; getrennte Intervallversiegelung
vor der Integration. Interne Zeitstempel stellen keine externe
Präregistrierung dar.

Die 462 in jedem Erstprozess beobachteten Plan- und Quelldateien stimmen
noch in Inhalt, Änderungszeit und Modus mit diesen Prozess-Snapshots überein.
Während dieses Audits bleiben alle 483 geschützten Dateien einschliesslich
Erstbelegen und Ergebnissen in diesen Eigenschaften unverändert. Die
Prüfung umfasst sämtliche 428 übernommenen Quellen und alle 117
Python-Dateien. Die 423 Dateien der ursprünglichen Dichtestudie wurden
ebenfalls unverändert vorgefunden. Das zusätzliche Quellengate bestand
rein lesend.

## Vollständige Register und Bindungen

Die beiden symbolischen Familien-Payloads sind vollständig identisch,
einschliesslich Original- und eingeschränkter C-Matrizen, sämtlicher
Polynomtabellen, Kandidatenlisten, Zeilentausche, Pivots, Update-Referenzen,
Identitätsreferenzen, Rest-Nullreferenzen, Endmatrizen und des vollständigen
verbleibenden Nullblocks. Alle Tabellenhashes und kanonischen Termfolgen
wurden geprüft. Die im Register gespeicherten Identitäten wurden anhand
der vollständigen referenzierten Termlisten verglichen; ihre Polynome
wurden in diesem Audit nicht erneut multipliziert oder dividiert.

| Gespeicherter Vergleich | N25 | N26 | Gesamt |
| --- | ---: | ---: | ---: |
| Original-C-Zellen | 192 | 204 | 396 |
| Eingeschränkte C-Zellen | 192 | 204 | 396 |
| Eliminationsidentitäten | 445 | 475 | 920 |
| Eindeutige Polynomtabelleneinträge | 281 | 287 | 568 |
| Koeffizientenzellen der Tabellen | 14.083 | 13.552 | 27.635 |
| Vollständige nachlaufende Nullzellen | 156 | 168 | 324 |
| Terme des einen festen Zeugen | 48 | 48 | 96 |

Die festgelegten Zeilenlabels des Zeugen lauten in beiden Familien
`flow_y6, flow_y11, flow_y12, flow_y14, flow_y4, flow_y13`;
die Spaltenfolge ist unverändert `w7,w8,w9,w10,tau,W`.
Die gespeicherten maximalen expliziten Polynom-Dictionaries umfassen in
beiden Implementierungen je Familie 1.389 Monome. Die vorgegebenen
Grenzen sind 200.000 Monome und 240 Sekunden je Familie; eine Grenze für
den gesamten Prozessspeicher wird nicht behauptet.

Alle 32 vollständigen Intervall-Payloads stimmen zwischen den unabhängigen
Implementierungen überein. Nachgezählt wurden 32 Zeugenbewertungen,
1.536 Termaufzeichnungen, 9.216 Potenzschritte, 32.288 Intervallfeld-Vorkommen
und 64.576 Endpunkt-Vorkommen. **Null Unterschiede.** Alle Eingangsintervalle
stammen unverändert aus den gebundenen Originalboxen. Jede Fallbindung
führt über denselben Originalzustandshash zur geerbten Existenz,
M-Regularität und bereits bewiesenen Gleichheit y4=y5.

## Zulässiger Schluss

Der gespeicherte und unabhängig bestätigte Rang über dem Bruchkörper
des eingeschränkten Polynomrings beträgt **sechs für N25 und N26**.
Die alleinige Relation y4=y5 erzwingt in diesen vollständigen gebundenen
C-Matrizen daher keinen globalen polynomialen Oberrang unter sechs.

Alle 32 festgelegten Zeugenintervalle enthalten strikt sowohl negative
als auch positive Werte. Damit ist in keinem dieser Fälle ein exakter
stationärer Rang durch diesen Zeugen zertifiziert: **32 OPEN**.
Ein nullhaltiges Intervall beweist weder einen stationären Rangverlust
noch das Verschwinden des ausgewählten Zeugen auf der stationären Menge.
Aus dem generischen eingeschränkten Rang sechs folgt ebenfalls kein
stationärer Rang sechs.

Das geerbte Verschwinden des alten festen 6×6-Minors bleibt separat
erhalten. Weder w4=w5 noch eine physikalische oder eichreduzierte
Freiheitsgradzahl wird vorausgesetzt oder behauptet.

**P3 HOLD; acht Pilotradien und 60 Checkpoints NOT_RUN.**

Der abschliessende vollständige Paket-/ZIP-Audit und die Prüfung zweier
tatsächlich beobachteter finaler Replays sind nicht Bestandteil dieses
Zwischenaudits und erfolgen erst am festgelegten finalen Lieferpaket.
