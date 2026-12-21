# X6-SCALE · Reservefehler im Auslauf

**21. Dezember 2026 · Version 1.0 · CST-DUST · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/) · [Neun Versuche vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reserveabfluss_v1_0/X6_SCALE_Reserveabfluss.html#versuch) · [PDF, 15 Seiten](X6_SCALE_Reserveabfluss.pdf) · [Prüfpaket](X6_SCALE_Reserveabfluss_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

Eine zusätzliche Achse führt den Lage- und Tempofehler der Reserve vollständig ab. Ihre Lage und ihr Impuls erlauben die Rückrechnung am Auslauf. Zwei Konstruktionen ersetzen die stellenweise singuläre Impulskopplung aus [#594](../x6_scale_reserveachse_v1_0/) durch eine Drehung mit überall positiver, regulärer Kinetik.

| Vorbereitung des Zusatzkanals | Ergebnis im Modell |
|---|---|
| A · Exakt geparkte Achse, Archivuhr anfangs genau | Schalterphase und Tempo sind nach jedem Tausch exakt. |
| A · Parkfehler bis je 1/16’384, Archivuhr anfangs genau | Zwei vollständige Freigaben sind sicher. Die dritte kann zu kurz sein. Für beliebig viele Freigaben reicht eine hinreichend kleine Summe der Parkfehler. |
| B · Neue laufende Referenz mit Fehlern bis je 1/1’024 | Vollständige Freigabe für beliebig viele Einsätze. Der Schalter übernimmt die Fehler der frischen Referenz. |

Die ursprünglichen Reservefehler dürfen bis je 1/256 reichen. Die Kraftgrenze von 42’523 normierten Einheiten je Komponente genügt weiterhin. In 48 abgeschlossenen Einsätzen mit 164 Lastpulsen bleibt der Energiefehler einschliesslich der Arbeit am Anschluss unter 10⁻⁸. Die Umkehr des gesamten Ablaufs setzt bekannte Lasten, Flugtypen und geeichte Durchgangszeiten voraus.

Dauerhafte Freigabe setzt pro Träger einen neuen vorbereiteten Eingang und einen freien Ausgang voraus. Die Bilanz endet am freien Auslauf. Wiederaufbereitung, technische Realisierung und externe Replikation bleiben offen.

## Offline nachrechnen

Die 28 [entpackten Dateien](pruefung/) stimmen byteweise mit dem ZIP-Inhalt überein. Im Verzeichnis `pruefung/` oder im entpackten Ordner `X6_SCALE_Reserveabfluss/` mit CPython 3.12 starten.

~~~sh
python3 -IBS verify.py
~~~

Der [Standardlauf](pruefung/README.md) prüft die Vorarbeiten bis einschliesslich #594 und vergleicht zehn neu berechnete Datendateien byteweise.

- [Drehung A](pruefung/daten/Drehkontakt.json) · [Drehung B](pruefung/daten/Laufkontakt.json)
- [Fehlerschranken](pruefung/daten/Budget.json) · [Gegenbeispiele](pruefung/daten/Gegenprobe.json)
- [Lastfolgen A](pruefung/daten/Ketten.csv) · [Auswertung A](pruefung/daten/Ketten.json)
- [Lastfolgen B](pruefung/daten/Laufketten.csv) · [Auswertung B](pruefung/daten/Laufketten.json)
- [4’327 Einträge](pruefung/daten/Verlauf.csv) · [Neun Reihen](pruefung/daten/Verlauf.json)

**SHA-256 des Prüfpakets**

~~~
b44f8e1ff354f93cf38e7b2f14abc18349733d78ea3e904515cebe930a84ea77
~~~

[Beweise](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Prüfsummen im Paket](pruefung/SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)
