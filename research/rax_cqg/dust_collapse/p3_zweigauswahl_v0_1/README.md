# P3 · Zweigauswahl auf N25 und N26

**CST-DUST · Etappe 2.4.3 · 11. Dezember 2026**

Acht lokale Uhranzeigen, die lokale Kausalordnung und die bekannte Kopplung reichen bei den untersuchten Randänderungen nicht aus, um das bisherige Messfenster zu erkennen. In 32 konstruierten Paaren stimmen die Anzeigen exakt überein. Nur eine der beiden Lösungen liegt im Fenster. Die Referenzuhr 3 und vier späte Randgewichte unterscheiden sich zwischen den beiden Varianten.

[Interaktiver Bericht mit Fallauswahl](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zweigauswahl_v0_1/X6_Zweigauswahl.html) · [Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zweigauswahl_v0_1/) · [Mathematischer Nachweis](Nachweis.md) · [Prüfpaket](X6_Zweigauswahl_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Welche Fälle verglichen werden

| Vergleich | Randbedingungen je Paar | Ergebnis |
|---|---|---|
| 224 Archivpaare, davon 111 auf N25 und 113 auf N26 | Alle 18 Randwerte und λ identisch | Beide Lösungen sind Sattelpunkte. Die Lösung mit kleinerer Wirkung S liegt ausserhalb des Fensters. |
| 48 neue Transferpaare | Je Paar identischer Rand, gegenüber dem Archiv geänderte Werte von W, y₂ und y₃ | Das Muster wiederholt sich bei λ = 65 und 95. Die Startwerte stammen aus dem Archiv. |
| 32 Belastungstests | Identischer Rand und identische Kopplung je Paar | Beide nachgewiesenen Lösungen liegen oberhalb der Fenstergrenze. Weitere Wurzeln bleiben möglich. |
| 32 Paare mit identischen lokalen Anzeigen | Gleiche Ordnung und Kopplung, veränderte Randdaten ausserhalb der lokalen Vergangenheit | Die Fensterentscheidungen sind verschieden. |

Bei veränderlicher Kopplung verbinden 32 stetige Kurven die Lösungen der 224 Archivpaare. Die Rechnung prüft 768 Abschnitte und 736 Übergänge. Die skalierte Wirkung ist Q = −38 S. Die Messgrenze ist ein regulärer Punkt der stationären Gleichungen. Eine physikalische Auswahl des Zweigs und eine unabhängige Zeitreferenz bleiben offen.

[304 Paarvergleiche](X6_Paarvergleich.csv) · [32 Zeitgrenzen und lokale Gegenbeispiele](X6_Zeitgrenzen.csv) · [Ergebnisübersicht](Bilanz.json) · [Fehlergrenzen](Referenz.json) · [Entwurf für den nächsten Uhrenversuch](Anschluss.md)

## Offline nachrechnen

Das [Original-ZIP](X6_Zweigauswahl_Pruefpaket.zip) entpacken und im Verzeichnis `X6_Zweigauswahl` mit Python 3.12 und aktivierten Prüfungen ausführen. Das Paket enthält die Vorstudie, die Eingaben, den Quellcode und die exakten Ergebnisse. Es verwendet die Standardbibliothek und bis zu vier lokale Prozesse.

```sh
python3 -B verify.py --full
```

Der Volltest prüft 37 Dateihashes im Paket und reproduziert die Berechnungen und Tabellen bytegenau. Ein zweiter interner Rechenweg prüft 672 eingeschränkte Krümmungsformen an den Lösungszentren. Eine externe Replikation und ein verblindeter Versuch mit einer eigenständig erzeugten Referenz stehen aus.

**P3 bleibt auf HOLD. Acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.**

Die [DOI 10.5281/zenodo.25094604](https://doi.org/10.5281/zenodo.25094604) gehört allein zur [Vorstudie 2.4.1 und 2.4.2](../p3_lokale_uhren_und_kopplung_v0_1/README.md). [Forschungsübersicht](../README.md)
