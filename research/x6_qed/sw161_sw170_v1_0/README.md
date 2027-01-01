# X6-QED · SW161–SW170 · Strompfade am Speichereingang

1. Januar 2027 · **SW165 STOP** für A, B und C · **SW170 HOLD** für die experimentelle Vorbereitung

[Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw161_sw170_v1_0/index.html#de) · [English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw161_sw170_v1_0/index.html#en) · [PDF](X6_QED_SW161_SW170.pdf) · [Offline-Prüfpaket](X6_QED_SW161_SW170_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

## SW170 · Bilanz

**Der stärkste Befund ist die getrennte Prüfung von Höhe, Dauer und Ladung.** Die Ladungsbegrenzung C sperrt den alten SW155-Gegenpuls mit 0,75 Hub. Ein glatter Puls mit 0,51 Hub kann für dieselben 0,0625 ps das Bit ändern und weniger als 1,077 Einheiten Ladung benötigen. Die kleinste Quote ist 1,10. Eine Einheit ist die Ladung C_D U für einen vollen Spannungshub am belasteten Knoten. Die unabhängige Rechnung zählt auch Rückkehr und lokale Pfade. Die Strombegrenzung A schützt den vorgesehenen Port, die galvanische Trennung B unterbricht den leitenden Durchgriff von der Quelle. Beide lassen die örtliche Einspeisung hinter der Schutzstufe offen.

Für jeden Aufbau existiert eine zulässige Fehlfreigabe mit vollständiger Übereinstimmung zur intakten Kontrollserie. Dasselbe gilt bei umgekehrter Polarität. Die Quittung belegt die gespeicherte Schiene. Sie garantiert nicht, dass diese dem Pegel bei der Anforderung entspricht. Der äussere Anschluss, sämtliche zugänglichen Zeiten, Alarme, Abzüge und die 36 000 Einzelergebnisse bleiben im Vergleichspaar gleich.

| Schritt | Ergebnis | Beleg |
|---|---|---|
| SW161 | Vorab festgelegt | [Prüfplan](Pruefplan.md) |
| SW162 | Engere bedingte Stromgrenze | [Herleitung](SW162.md) · [Gegenrechnung](SW162_Gegenrechnung.md) |
| SW163 | Drei Modelle simuliert | [Pfadprüfungen](SW163.md) · [Daten](versuch163.json) |
| SW164 | Fehlfreigaben in beiden Richtungen | [Serien](SW164.md) · [Kritik](SW164_Kritik.md) · [Daten](serien164.json) |
| SW165 | **STOP** für A, B und C | [Entscheid](SW165.md) |
| SW166 | NOT_RUN | Bauteiltoleranzen und Temperatur |
| SW167 | NOT_RUN | Gemeinsame Störungen und Schutzausfall |
| SW168 | NOT_RUN | Integration und Zeitprüfung |
| SW169 | NOT_RUN | Neuer synthetischer Blindtest |
| SW170 | **HOLD** | Experimentelle Vorbereitung bleibt gesperrt |

Je zwölf gezielte Bitänderungen führten bei A und B zu je zwölf und bei C zu sechs Fehlfreigaben. Keine Schätzung von Fehlerhäufigkeiten. Die vier intakten Serien einschliesslich der Negativkontrolle 6902 blieben nutzbar. Die bedingte Hülle beim isolierten Sprung beträgt 49,9676753 ps für A und C sowie 49,9776753 ps für B. Enge Folgen können eine Querung verlieren. Eine allgemeine Zeitfreigabe ist offen.

**Positives Teilergebnis.** Im linearen Modell mit intaktem 20–30-Ω-Pfad, begrenztem Treiber und mindestens 21,3 fF genügen 10,315 mA/V als durchgehende Schranke des zusätzlichen Summenstroms für das lokale Veto von W. Bei 10,316 mA/V gibt es bereits einen Gegenverlauf für W. Die engere Rechnung berücksichtigt die Kopplung von Strom und Zeitkonstante. Eine unabhängige Quadratur bestätigt die Grenzen. Die drei Schaltungen garantieren die nötigen Voraussetzungen im Fehlerfall nicht.

## Was wäre für einen allgemeinen Satz nötig?

Die drei Gegenbeispiele entscheiden diese Modelle. Eine mögliche Verallgemeinerung müsste aus den zugelassenen Messstellen, Zeitauflösungen, Energiequellen und Fehlerdomänen für jede Architektur einen zulässigen Stromverlauf und eine zwingend nutzbare Kontrolle herleiten. Insbesondere können absolute Ladungszähler bei verengten Pulsen einen endlichen Beitrag sehen, selbst wenn die Spannungszeitfläche verschwindet. Ein reiner Verweis auf SW145 genügt deshalb nicht.

Als nächste Frage bietet sich an, unter welchen Bedingungen die Ladung eines kurzen Fehlers mit Rückkehr beliebig nahe an die Ladung einer regulären Vollflanke herankommt und welche Beobachter beide trotzdem unterscheiden können. Getrennt zu prüfen wären Messungen von Richtung und Reihenfolge, anders gelegte Zeitfenster sowie eine Architektur, in der ein lokaler Defekt nicht zugleich D und Schienenwahl beeinflussen kann. Der letzte Punkt verändert die Fehlerdomäne und bedarf einer eigenen physikalischen Begründung. Die bisherigen Entscheide einschliesslich SW125 bleiben unverändert.

Die Konstruktionen sind mathematische Modelle. Bei Verkürzung wachsen die benötigten Stromspitzen. Die Erreichbarkeit in einem konkreten Bauteil ist unbekannt. Keine FPGA-, Hardware-, Photonen-, Labor- oder QKD-Freigabe.

## Offline wiederholen

[Grundlage #716](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/716) → [Plan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/9ae9fd3379a1b80e7ec98d0d76cee8d2d1933478) → [Belege und Agentengegenproben](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/c3c896d0b7dea05130d488da22c91f8632d722c9) → [Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/acbf908470ffd76f38a55e294efb8d19064efea4).

ZIP vollständig entpacken. Im Studienordner research/x6_qed/sw161_sw170_v1_0 mit Python 3.12.16 und Standardbibliothek ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

Erwartet werden SW164 OK, A 12 B 12 C 6 sowie SW165 STOP und SW170 HOLD gemäss [Status](status.json). Die Vollprüfung erzeugt sämtliche neuen Daten erneut. Sie benötigt mehrere Minuten. Mit `--quick` bleiben die Vollserien und älteren Regressionen archiviert. Die Prüfung verwendet keine Zufallsauswahl. [290 Referenzen](reference.json) sind im Paket enthalten und mit SHA-256 gebunden. Die äussere Prüfliste umfasst zusätzlich das ZIP. Die eigenständigen Programme [gegenrechnung162.py](gegenrechnung162.py) und [kritik164.py](kritik164.py) verwenden keine Studienimporte.
