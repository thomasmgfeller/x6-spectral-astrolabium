# Etappe 2.12 · Woher kommt die Uhr bei Ereignis 21?

**CST-DUST · N25 und N26 · 14. Dezember 2026 · P3 bleibt auf HOLD**

[Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_quelle_21_v0_1/X6_Etappe_2_12.html) · [Reproduktionspaket](X6_Etappe_2_12_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Vorarbeit zur Uhr bei 21](../p3_uhr_21_v0_1/README.md) · [Forschungsübersicht](../README.md)

Kann eine gemeinsame frühe Quelle die vier Zeitmarken bei 15, 17, 20 und 22 und den Lösungszweig bei 21 festlegen? In der ursprünglichen stationären Aufgabe ergeben dieselben deklarierten frühen Daten zwölf lokal eingeschlossene Lösungen. Schon bei unveränderter Endvorgabe stimmen die vier Lösungen in keiner der vier Zeitmarken überein.

Im erweiterten Modell legt eine zusätzliche Regel am gemeinsamen Ursprung 0 die vier Marken fest. Unter den untersuchten Lösungen gibt es 108 Vergleichspaare mit identischen frühen Daten und Marken, bei denen N25 und N26 entgegengesetzte Wurzeln erfordern. Alle diese Zeiten liegen ausserhalb des Fensters. Bei 416 Störvergleichen ändern sich die drei geprüften Gewichte und die vier Randreaktionen.

## Getrennte Grenzprobe

Die gemeinsame Marke bei 17 und 20 wurde nachträglich an die nominelle Fenstergrenze angepasst. An den gefundenen zulässigen Lösungen ergibt sich folgende Verteilung.

| Urteil | Paare |
|---|---:|
| Beide innen | 72 |
| Beide aussen | 57 |
| N25 innen, N26 aussen | 21 |
| Negatives Gewicht bei 16 in N25 | 30 |
| Geplant | 180 |

Die 21 Unterschiede betreffen sieben Kombinationen aus früher Einstellung und Stellwort mit je drei Endwerten. Diese gezielte Gegenprobe schätzt keine natürliche Häufigkeit. Die zulässigen Eingaben bestimmen das Urteil in der untersuchten Klasse nicht eindeutig. Das belegt weder eine physische Rückwirkung noch die Identität aller denkbaren Anfangszustände. Die dynamische Bilanz und eine unabhängige externe Replikation bleiben offen.

## Offline nachrechnen

Im ausgecheckten Studienordner mit Python 3.12 oder 3.13 und dessen Standardbibliothek ausführen. Der vollständige Lauf benötigt bis zu vier lokale Prozesse.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py --full
```

Der Prüfer vergleicht den Bericht mit der Archivkopie, kontrolliert das Paket und startet die mitgelieferte Prüfung in einem temporären Ordner. Mit `--quick` werden Tabellen und Prüfsummen geprüft. Ohne Option werden die beiden Einschlussverfahren an den gespeicherten Zentren wiederholt. Mit `--full` werden alle 1’044 Gleichungssysteme neu gelöst, einschliesslich der Lösungen mit unzulässigem Gewicht. Die Vergleichsdateien stimmten unter Python 3.12.16 und 3.13.5 byteweise überein.

Wer nur das ZIP herunterlädt, kann es entpacken und denselben Python-Befehl im Ordner `X6_Etappe_2_12` verwenden. Der Hinweis zum damaligen Publikationsstatus im Archiv beschreibt den Stand vor dieser Veröffentlichung. Das ursprüngliche Paket einschliesslich der Protokolle zur Fehlerkorrektur blieb unverändert.

Die Vorarbeit stammt aus [#516](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/516) am [verwendeten Quellstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/6cdf2c2fd5f9cfd9abe61a715922a03457d79926/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1). Das Paket enthält die Herkunftshinweise, die Lizenz und den optionalen Abgleich mit der Vorlage.
