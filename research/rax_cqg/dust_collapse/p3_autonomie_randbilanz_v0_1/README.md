# Autonomie 2 · Randbilanz und lokale Eindeutigkeit

**CST-DUST · N25 und N26 · 14. Dezember 2026 · P3 bleibt auf HOLD**

[Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_randbilanz_v0_1/X6_Autonomie_Schritt_2.html) · [Mathematischer Nachweis](Nachweis.md) · [Prüfpaket](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_autonomie_randbilanz_v0_1/X6_Autonomie_Schritt_2_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Staubkollaps](../README.md)

## Was legt die Endzeit fest?

Bei denselben vier Kanalimpulsen können verschiedene Endzeiten auftreten. Entscheidend ist, welche Randgewichte vorgegeben sind. Die Aussagen zur lokalen Eindeutigkeit gelten jeweils nahe den 1’070 mittleren Referenzlösungen bei fester Ordnung, festen Quelleneinstellungen und nominellen Sollzeiten.

| Vorgaben am offenen Schnitt 8, 9, 10 und T | Ergebnis für die vier unbekannten Zeiten |
|---|---|
| Vier Kanalimpulse und vier Randgewichte | Die Lösung ist lokal eindeutig. |
| Vier Kanalimpulse und nur das Gewicht bei T | Drei Gewichte sind lokal frei. Eine explizite Kurve verändert die Zeit bei 10 trotz unveränderter Innenzeiten. |
| Vier Kanalimpulse, das Gewicht bei T und die drei Kantenreaktionen an 0, 1, 2 | Die Lösung ist wieder lokal eindeutig. Die drei Reaktionen enthalten in ihrer bisherigen Definition Beiträge von Nachfolgern. |

Ein engerer Schnitt, der die Zeitreaktionen bei 8 und 9 gleichzeitig auf null setzt, scheitert bei den untersuchten früheren Daten und ursprünglichen Gewichten. Dagegen legen vollständig bekannte Innenzustände alle vier Zeiten und Gewichte am offenen Schnitt fest. Die Kontrolle umfasst 3’210 Anker in 446 N25- und 624 N26-Familien. Die Daten stammen aus stationären Lösungen. Die eigenständige Präparation der Impulse, die Wahl der Ordnung und eine kausale Fortschreibung bleiben offen.

Die zusätzliche Prüfung der drei Kantenreaktionen erfolgte nach Sichtung des Gegenversuchs. Der im Paket enthaltene Zusatz dokumentiert die Korrektur eines Skalierungsfehlers beim ersten Export der Reaktionsänderungen. Die Endfassung kontrolliert die Änderung zusätzlich durch direkt berechnete Kantenflüsse. Interne Modellprüfung ohne unabhängige externe Replikation.

## Reproduktion

Im ausgecheckten Studienordner mit CPython 3.12 oder 3.13 und der Standardbibliothek ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py --quick
python3 -B verify.py
python3 -B verify.py --full
```

Der Schnelltest prüft die drei veröffentlichten SHA-256-Werte und vergleicht Bericht und Nachweis byteweise mit den Kopien im ZIP. Der Standardlauf rechnet Autonomie 2 nach. Der Volltest wiederholt zusätzlich Autonomie 1 und [Etappe 2.15](../p3_stabilitaet_identifizierbarkeit_v0_1/README.md). Die Rechnung verwendet bis zu vier lokale Prozesse und benötigt keine Netzverbindung.

Das unveränderte Archiv enthält alle Eingaben, Prüfer, Falltabellen und Lizenzen, einschliesslich des Originalpakets von Schritt 1. Im entpackten Ordner `X6_Autonomie_Schritt_2` testet `node test_anzeige.cjs` optional alle 1’070 Fälle mit je 201 Reglerstellungen. Die Anzeige verwendet gerundete Intervallmitten. Die exakten Zähler und Nenner stehen in den Datendateien des Archivs.
