# X6-QED · SW191–SW200 · Grenzen der Prüfung eines Momentanpegels

**SW195 PASS für den Ausschlusssatz T. Die Klasse F ist damit unter ihren Voraussetzungen ausgeschlossen. SW200 ist abgeschlossen. Die experimentelle Vorbereitung bleibt auf HOLD.**

[Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw191_sw200_v1_0/index.html#de) · [English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw191_sw200_v1_0/index.html#en) · [PDF](X6_QED_SW191_SW200.pdf) · [Offline-Prüfpaket](X6_QED_SW191_SW200_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

| Schritt | Ergebnis | Nachweis |
|---|---|---|
| SW191 | Vorab festgelegte Beobachterklasse F | [Plan](Pruefplan.md) |
| SW192 | Konvergenz der Integralwerte | [Beweis](SW192.md) |
| SW193 | Spitzen, Zeitinformation, adaptives Protokoll | [Satz und Grenzen](SW193.md) |
| SW194 | Zwei unabhängige Gegenprüfungen und Vollserien | [Serien](SW194.md) · [Beweis](SW194_Beweis.md) · [Kritik](SW194_Kritik.md) |
| SW195 | PASS für T, technischer Ausschluss von F | [Entscheid](SW195.md) |
| SW196 | Notwendige Trennung der Beobachtungen | [Zusatzannahmen](SW196.md) |
| SW197 | Separater Entwurf G200 neben SW111 | [Systemvertrag](SW197.md) |
| SW198 | Lokale Fehlergrenze 0,265 unter Zusatzannahmen | [Herleitung](SW198.md) · [Daten](grenzen198.json) |
| SW199 | Unabhängige Grenz- und Gegenfälle | [Gegenprüfung](SW199.md) · [Daten](kritik199.json) |
| SW200 | Bilanz abgeschlossen, experimentelle Vorbereitung HOLD | unten |

## SW200 · Bilanz

Das Zielbit ist die Seite der Schwelle am belasteten D-Eingang, wenn die Anforderung eintrifft. Ein einziger erlaubter C-Fehler kann diesen Wert umkehren und zugleich die bisherige Schiene setzen. Die Quittung kann deshalb den Speichervorgang korrekt beschreiben und dennoch keine Gewähr für das Eingangsbit geben.

[SW125](../sw121_sw130_v1_0/SW125.md) betrifft nachgelagerte Leser. [SW172](../sw171_sw180_v1_0/SW172.md) deckt bestimmte lineare passive Zugänge ab. SW195 erweitert die Untersuchung auf die optische Basis mit R und jeweils einem der drei Geräte aus [SW185](../sw181_sw190_v1_0/SW185.md), ergänzt durch feste integrierbare Filter mit nichtlinearer Verarbeitung nach der Filterung. Die Klasse lässt auch bestimmte Spitzenmessungen und adaptive Zeitwahl zu. Die gemeinsam erlaubten Unsicherheiten der zusätzlichen Meldungen müssen einen Quader positiver Breite um null einschliessen. Die beweisentscheidende Tatsache ist die mögliche Gleichheit des gesamten Protokolls bis zur Frist. Die gefilterte Fläche allein reicht dafür nicht.

Für jedes feste Gerät der Klasse gibt es einen passenden Gegenverlauf. Ein bestimmter Puls muss nicht jedem Gerät verborgen bleiben. Eine stark verstärkte Messung erkennt beispielsweise das alte Profil narrow. Die [Widerlegungsversuche](kritik194.json) zeigen auch, dass einige Spitzen ausserhalb der vorgeschriebenen Spitzenklasse sogar anwachsen können. Ideale Rohstromtrennung, direkte Ereigniszeiten, spezielle Fehlerkorrelationen und Eingriffe in die Zelle sind gesondert zu untersuchen. Kein Schluss auf alle Sensoren.

Im [erweiterten Test](filter194.json) bleiben bei A, B und C jeweils vier von 16 gezielt gewählten Fällen mit vollständig gleichen Daten und 36 000 freigegebenen IDs. Alle intakten Serien bleiben auswertbar. Dies sind Modellprüfungen ohne Häufigkeitsaussage. Frühere STOP und NOT_RUN bleiben bestehen. Alle zehn Schritte dieses Blocks wurden durchgeführt.

**Neuer Vertrag.** G200 behält das Punktbit und fordert explizit mehr Physik. Unter den vorgeschlagenen Grenzen für alle wirksamen Ströme, Last, Spannungsabgriff und relativen Zeitbezug kann der Leser einen lokalen Einschluss erzwingen. Das ist ein bedingtes mathematisches Ergebnis. Die vollständige Durchsetzung bei lokaler Einspeisung, gemeinsamer Referenzbewegung, Schutz- und Sensorfehlern sowie die elektrische Zuordnung und Pflichtnutzung im ganzen Toleranzband sind technisch offen. Der Entwurf ersetzt SW111 nicht. Es gibt keinen empirischen Nachweis der Fehlerverteilung, keine Hardware-, FPGA-, Labor-, Photonen- oder QKD-Freigabe.

**Entwicklungsentscheid.** Keine weitere Optimierung innerhalb F. Als Nächstes prüfen, ob sich bei genau definierter physischer Zellgrenze ein lückenloses Strom- und Bezugsbudget auch hinter dem letzten Schutzglied unabhängig nachweisen oder bei dessen Verletzung rechtzeitig sperren lässt. Eine feste Obergrenze für den Treiber allein genügt nicht.

## Offline wiederholen

[Ausgangspunkt #719](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/719) · [Referenzen](reference.json) · [Prüfprogramm](verify.py)

ZIP vollständig entpacken und in research/x6_qed/sw191_sw200_v1_0 mit Python 3.12 und Standardbibliothek ausführen. Die neuen Modellrechnungen verwenden keinen Zufall. Die älteren Versuche nutzen ihre veröffentlichten Daten und Vorgaben.

```sh
python3 -IBS verify.py
```

Die Prüfung kontrolliert die Dateiliste und SHA-256, die 356 Referenzen, alte Entscheide und die Ausgaben der Programme. Der Vollmodus rechnet die früheren Regressionen und die SW184-Serien neu. Mit `--quick` liest er diese zeitaufwendigen Vergleiche aus den archivierten Ergebnissen. Die neuen Gegenrechnungen laufen in beiden Modi. Die externe Prüfliste enthält zusätzlich das ZIP. Die interne Liste enthält das Studienmaterial ohne Selbstbezug. Erwartete Schlussmeldung ist „SW191–200 OK | T PASS in F | G200 conditional | SW200 HOLD | 356 references“.
