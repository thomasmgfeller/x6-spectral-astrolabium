# X6-QED · SW171–SW180 · Stromrichtung bei der ersten Bitübernahme

1. Januar 2027 · [Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw171_sw180_v1_0/index.html#de) · [English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw171_sw180_v1_0/index.html#en) · [PDF](X6_QED_SW171_SW180.pdf) · [Offline-Prüfpaket](X6_QED_SW171_SW180_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

**SW175 STOP für R. SW180 abgeschlossen, experimentelle Vorbereitung HOLD.** Auf dem bereits optisch getrennten Aufbau B misst R den gewichteten Nettostrom vor und nach der Anforderung. Der neue Zugang erkennt den alten 0,0625-ps-Fall. Bei kürzeren Verläufen kommt es weiterhin zu Fehlfreigaben.

## SW180 · Bilanz

In der intakten Variante der Serie 6901 beginnt jeder START bei 5 ns. Ein einziger lokaler Defekt nach der Trennung kann bei START 23 eine Eins am belasteten Eingang erzeugen und trotzdem die ursprüngliche Null speichern. Bei 26 geht es umgekehrt. Reset, Quittung und Rücklesung sind echt. Der Leser sieht dieselbe vollständige Aufzeichnung einschliesslich aller zugänglichen Zeiten. Er lässt sämtliche 36 000 Ergebnisse zu. Die externe elektrische Zuordnung und die statistische Auswertung bleiben korrekt.

| Schritt | Ergebnis |
|---|---|
| [SW171](Pruefplan.md) | Klasse und Entscheidung vorab veröffentlicht |
| [SW172](SW172.md) | Ausschluss für die definierte endliche Fensterklasse bewiesen |
| [SW173](SW173.md) | Kriterium für rechtzeitige Trennung, zwei Richtungswerte modelliert |
| [SW174](SW174.md) | Vier intakte Serien auswertbar. Zehn Fehlfreigaben und sechs Vetos bei 16 gezielten Störungen |
| [SW175](SW175.md) | STOP für R, mathematischer Satz separat bestätigt |
| SW176 | NOT_RUN · Physikalische Realisierbarkeit |
| SW177 | NOT_RUN · Temperatur, Unsicherheit, Rauschen und Fehlalarme |
| SW178 | NOT_RUN · Zeit, Datenrate und Integration |
| SW179 | NOT_RUN · Abnahme und neuer Blindtest |
| SW180 | HOLD für experimentelle Vorbereitung |

Die [unabhängige Rechnung](SW174_Beweis.md) vergleicht direkte Stromintegration und analytische Grenzen. Die [Gegenprobe](SW174_Kritik.md) zeigt mehr als die Wirkung einer kurzen Störung. Ein Hauptimpuls allein löst ein Veto aus. Zwei geringere Ausschläge können seine beiden Messbeiträge vollständig ausgleichen. Die Nennwerte ändern sich im additiven Modell exakt um null. Auch mit dem im Serienprogramm verwendeten winzigen Pegelrest bleiben die Codes ruhig. Die beiden Varianten ergänzen die zwölf früheren Fälle jeweils in beiden Polaritäten. Die gezielte Auswahl misst keine Ausfallrate.

**Reichweite.** [SW125](../sw121_sw130_v1_0/SW125.md) betrifft rein nachgelagerte Verarbeitung. Hier werden auch passive Messungen vor dem Speicher erfasst, bei denen die gerichteten Stromgewichte stetig auslaufen und begrenzte Steigung haben. Die Beweisschranke benötigt keine Mindeststörungsdauer. Die vorausgesetzte gleichzeitige Messunsicherheit ist im Plan ausgewiesen. Eine echte physikalische Begrenzung aller lokalen Ströme, andere Messgrössen oder aktive Eingriffe bedürfen eigener Nachweise. Das Modell belegt keine realen Störquellen dieser Geschwindigkeit. Die bedingte Reserve von rund 22,3 fs für einen isolierten Sprung ist keine allgemeine Zeitgarantie. Keine FPGA-, Hardware-, Labor-, Photonen- oder QKD-Freigabe.

**Nächste Frage.** Unter welchen physikalisch begründeten Bedingungen können getrennte positive und negative Ladungsmengen vor der Gewichtung zusammen mit einer Zeitreferenz am tatsächlichen Eingang eine Pflichtserie von jeder verbotenen Freigabe trennen? Schon beim Dreifachverlauf erfasst eine ideale Betragsmessung eine Variation von rund 2,385 Hüben. Das kurze niedrige SW165-Profil blieb hingegen unter der Quote. Beide Fälle wären Pflichtprüfungen. Ein anderer Zielwert über ein stabiles Zeitintervall erfordert einen eigenen Vertrag.

## Reproduzieren

Basis [#717](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/717) · [Plan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/39845e8968ff7a83dd925af3eaed4b2e52637d28) · [Nachweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/7d5c58163b56cc480a465caf4b790dce83b3cac7) · [Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/459fea9b584619e39bed2e9c90ce82e86f5a95c2)

ZIP vollständig entpacken. Im Unterordner research/x6_qed/sw171_sw180_v1_0 mit Python 3.12.16 und Standardbibliothek ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

Die Vollprüfung benötigt mehrere Minuten. Erwartet werden SW174 OK, 6 Vetos, 10 Fehlfreigaben, SW175 STOP und SW180 HOLD. Die Option --quick verwendet archivierte Vollserien und frühere Regressionen. Beide Varianten prüfen die lokalen Berechnungen, [315 Referenzen](reference.json) und die Bindung an alte Entscheidungen. Die äussere Prüfliste erfasst zusätzlich das ZIP. Das Webangebot enthält die Downloads und die zweisprachige Kurzstudie. Die wissenschaftlichen Quellen stehen im Repository und im Paket.
