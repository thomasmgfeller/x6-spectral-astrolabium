# Etappe 2.13 · Dynamische Bilanz bei Ereignis 21

**CST-DUST · N25 und N26 · 14. Dezember 2026 · P3 bleibt auf HOLD**

[Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_bilanz_21_v0_1/X6_Etappe_2_13.html) · [Reproduktionspaket herunterladen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_bilanz_21_v0_1/X6_Etappe_2_13_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Etappe 2.12](../p3_quelle_21_v0_1/README.md) · [Staubkollaps](../README.md)

## Was die Quelle leisten muss

In Etappe 2.12 waren die Zeitmarken 15, 17, 20 und 22 festgehalten. Vier zusätzliche Kanäle entlang vorhandener direkter Kausalverbindungen nehmen in der neuen Modellvariante die Reaktionen an diesen Marken auf. Die Quelle bewegt sich relativ zum gehaltenen Ursprung. Der Ursprung trägt weiterhin eine Gegenlast. Die Kanalimpulse sind vorzeichenbehaftete Modellgrössen und keine positiven Staubgewichte.

Unter den 3’210 verschiedenen zulässigen Aufträgen mit endlicher Nachgiebigkeit gibt es 1’070 Gruppen mit je drei Endzeiten. In jeder Gruppe ändern sich alle vier benötigten Anfangsimpulse und ihre Summe. Die Bilanz lässt sich für die ganze Historie schliessen. Eine autonome Vorhersage aus gemeinsamen frühen Daten bleibt offen. Die Rechnung belegt keine physische Rückwirkung aus der Zukunft.

## Gezielte Grenzprobe

Die mittleren Spalten beziehen sich stets auf dieselben 150 bereits in 2.12 beidseitig zulässigen Paare. Die letzte Spalte zählt zusätzlich zulässige Paare aus den damaligen Gewichtsausschlüssen.

| Nachgiebigkeit | Beide innen | Beide aussen | Nur N25 innen | Zusätzliche Paare |
|---|---:|---:|---:|---:|
| Starr, 2.12 | 72 | 57 | 21 | 0 |
| 2⁻⁴⁰ | 72 | 57 | 21 | 0 |
| 2⁻³² | 72 | 57 | 21 | 30 |
| 2⁻²¹ | 63 | 57 | 30 | 30 |

Je 15 der zusätzlichen Paare liegen gemeinsam innen und gemeinsam aussen. Die neun neuen Unterschiede bei der grössten Nachgiebigkeit betreffen drei Kombinationen von Einstellung und Stellwort mit je drei Endzeiten. Die gezielte Auswahl erlaubt keine allgemeine Häufigkeitsschätzung.

Der Anschlussbeweis setzt denselben vollständigen Vorbereich einschliesslich des Seitenarms 3 bis 6, dieselben positiven Terminaldaten, geordnete Zeiten und unveränderte Anschlussgleichungen voraus. Unter diesen Bedingungen verlangen N25 und N26 verschiedene rechte Seiten an Ereignis 21. Gleiche Einstellungen am Ursprung allein erfüllen die Voraussetzungen noch nicht.

## Nachrechnung

Im ausgecheckten Studienordner mit Python 3.12 oder 3.13 und dessen Standardbibliothek ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py --full
```

Der Prüfer kontrolliert die beiden Dateien und die Übereinstimmung der Berichtskopie im ZIP. Er entpackt das Paket in einen temporären Ordner. Der volle Lauf berechnet die 1’044 Ausgangsfälle und die 3’896 neuen Starts erneut und vergleicht die Ergebnisdateien byteweise. Er verwendet bis zu vier lokale Prozesse. Ohne Option werden die gespeicherten Einschlusszertifikate und Tabellen geprüft. Mit `--quick` beschränkt sich der Nachlauf auf Integrität und Auswertung. Wer das ZIP separat herunterlädt, kann es entpacken und denselben Python-Befehl im darin enthaltenen Studienordner ausführen.

Die 3’896 neuen Starts umfassen 28 dokumentierte Newton-Abbrüche. Von 3’868 eingeschlossenen Treffern entfallen 448 auf negative Gewichte und 210 auf zulässige Mehrfachtreffer. Die 3’210 verbleibenden Aufträge enthalten je eine lokal eingeschlossene Lösung. Die globale Eindeutigkeit und eine externe Replikation stehen aus. Im Bericht sind die vier Varianten und drei Endschritte interaktiv vergleichbar. Alle Kernaussagen bleiben ohne JavaScript lesbar.

Das unveränderte Paket aus [#520](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/520) ist als Eingabe enthalten. Das Archiv dokumentiert die Festlegungen, die nachträglichen Kontrollrechnungen, eine Rundungskorrektur, die Lizenz und die Herkunft.
