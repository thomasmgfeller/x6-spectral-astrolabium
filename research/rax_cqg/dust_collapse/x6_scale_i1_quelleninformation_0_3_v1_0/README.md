# X6-SCALE I1.21 · Kausale Übertragung der Quelleninformation von Ereignis 0 zu Ereignis 3

24. Dezember 2026 · Offene Variante A · Interne Modellprüfung · **P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/) · [18 und 19 Bit vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/X6_SCALE_I1_21.html#rechner) · [Bericht als PDF](X6_SCALE_I1_21.pdf) · [Prüfpaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/X6_SCALE_I1_21_Pruefpaket.zip)

In [I1.20](../x6_scale_i1_ausgangssumme_3_v1_0/) führten gleiche Schalterdaten und feste Hilfsuhren zu unterschiedlichen Ausgangssummen A₃. Wir prüfen, wie der fehlende Quellenanteil a rechtzeitig bei 3 vorliegen kann.

- **Zeitliche Reihenfolge.** Kennt Ereignis 0 den Wert bei der Präparation, reicht die bestehende Folge 0 → 1 → 2 → 3. Vor der Schalterwahl liegt die Meldung bei 2 vor. Nach der Wahl erhält 3 die ergänzte Nachricht. Keine neue Verbindung ist nötig. Eine freie Wahl erst an 17, 20 oder 22 könnte 3 nicht erreichen.
- **Informationsbedarf.** Wir verlangen einen absoluten Fehler in A₃ unter 10⁻¹¹. N25 benötigt mindestens 484 997 Meldungen, N26 mindestens 510 554. Dieselbe Einteilung in 510 554 Abschnitte genügt beiden Zweigen. Bei fester Wortlänge sind das 19 zusätzliche Bit. Nutzt der Sender alle 524 288 Codes, bleibt der Fehler unter 9,739 · 10⁻¹².
- **Reichweite.** Dies gilt in L mit W = 2049, 1941 ≤ D ≤ 1942,75, |a| ≤ 1,5 · 10⁻⁹, exakten Schalterdaten und den festen mittleren Hilfsuhrenpaaren aus I1.20. Die Bitzahl betrifft allein die zusätzliche Meldung über a. Die digitale Rechnung schätzt die stationäre Lösung. Sie verändert die Quellenimpulse nicht.
- **Offene Physik.** Der Vorwärtslauf aus I1.6 setzt eine kopierbare Nachricht voraus. Die frühen Uhren, Gewichte und unveränderten Flussbeiträge allein tragen die Information nicht. Wie ein physikalischer Zustand sie speichert und weitergibt, mit welchem Energiebedarf und welcher Rückwirkung, bleibt offen. Eine unabhängige Replikation steht aus.

## Nachrechnung

Das [vollständige Prüfarchiv](X6_SCALE_I1_21_Pruefpaket.zip) entpacken und im Verzeichnis `X6_SCALE_I1_21` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Lauf kontrolliert 498 SHA-256-Einträge und wiederholt die neuen Untersuchungen sowie die Referenzrechnung I1.20 mit der Python-Standardbibliothek. Optional vergleicht `python3 -IBS ansicht.py` mit Node.js die Anzeigen für 42 210 Einstellungen mit einer rationalen Rechnung und prüft die Rückstellung.

[Beweise und Programme](pruefung/) · [Protokoll](pruefung/Lauf.txt) · [Referenzlauf](pruefung/Referenzlauf.txt) · [Prüfsummen der Studie](SHA256SUMS) · [Prüfsummen der Einzeldateien](pruefung/SHA256SUMS)
