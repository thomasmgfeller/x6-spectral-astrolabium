# X6-QED · SW181–SW190 · Getrennte Ladung und sichere Pegelgrenzen

**SW185 STOP für A, B und C. SW190 abgeschlossen, experimentelle Vorbereitung HOLD.** Die zusätzliche Ladungsmessung erkennt die Dreiergruppe aus SW175. Sie verfehlt kurze Gegenpegel. In vier gezielten Fällen pro Gerät bleiben sogar alle lesbaren Informationen gleich wie in der intakten Pflichtserie.

[Studie DE](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw181_sw190_v1_0/index.html#de) · [English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw181_sw190_v1_0/index.html#en) · [PDF](X6_QED_SW181_SW190.pdf) · [Prüfpaket](X6_QED_SW181_SW190_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

| Schritt | Befund | Nachweis |
|---|---|---|
| SW181 | Prüfplan vor Auswertung veröffentlicht | [Plan](Pruefplan.md) |
| SW182 | Spannungsgrenzen bedingt, isolierter Sprung 49,9808 ps | [Ableitung](SW182.md) |
| SW183 | Drei getrennte Modellketten simuliert | [Versuche](SW183.md) · [Daten](versuch183.json) |
| SW184 | Vollständige Überlappung in beiden Polaritäten | [Serien](SW184.md) · [Daten](serien184.json) · [Gegenrechnung](SW184_Beweis.md) · [Kritik](SW184_Kritik.md) |
| SW185 | A STOP, B STOP, C STOP, Block STOP | [Entscheid](SW185.md) |
| SW186 | NOT_RUN | Realisierbarkeit und Toleranzen |
| SW187 | NOT_RUN | Rauschen, Temperatur und Fehlalarme |
| SW188 | NOT_RUN | Zeitbudget, Datenrate und Integration |
| SW189 | NOT_RUN | Neuer Blindtest |
| SW190 | Abschluss erfolgt, experimentelle Vorbereitung HOLD | Bilanz unten |

## SW190 · Bilanz und weitere Richtung

In der 5-ns-Kontrolle von 6901 können ein lokaler Gegenpegel am belasteten D-Eingang und die Schienenwahl im selben gestörten C-Zweig auseinanderfallen. Die neuen Geräte mitteln den Nettostrom vor der Vorzeichentrennung. Die Messung liefert dann die Richtungswege eines geglätteten Signals. Beim glatten Profil narrow schrumpft der Wert je Richtung von ideal 0,52 auf rund 0,00000238 in Einheiten der Kapazität mal Spannungshub. Die Codes sind null. Die Grenzen von C schliessen die tatsächliche Spannung aus. Alle alten Sperren bleiben in Kraft. Dennoch stimmen Rücklesung, Zeiten, Alarmzustände, Quittungen und das positive SW16-Ergebnis über 36 000 IDs mit der Pflichtkontrolle überein.

Die unabhängige Gegenrechnung prüft 432 Rasterfälle und 4096 Lastecken. Die kritische Prüfung konstruiert zusätzlich 40 schmale Spitzen mit rund 20,14 Ladungseinheiten **je Richtung** und ruhigen Codes. Das ist ein lokaler, analytisch auf die Serie übertragener Fall. Die 16 tatsächlich ausgeführten Varianten pro Gerät sind gezielt gewählt. Die Fehlfreigaben A 4, B 4 und C 8 sind keine empirische Rangliste für Bauteile.

**Reichweite.** Der [SW125-Satz](../sw121_sw130_v1_0/SW125.md) betrifft nachgelagerte Beobachter. [SW172](../sw171_sw180_v1_0/SW172.md) betrifft die dort definierten passiven Kerne. Die nichtlinearen Messungen hier haben eigene Gegenbeispiele. [SW175](../sw171_sw180_v1_0/SW175.md) und sämtliche früheren STOP und NOT_RUN bleiben bestehen. Die Rechnungen setzen keine allgemeine Obergrenze für lokale Fehlerströme. Die Erzeugbarkeit solcher Störungen in einem realen Gerät bleibt offen. Es gibt keine FPGA-, Hardware-, Labor-, Photonen- oder QKD-Freigabe.

**Nächste Forschungsfrage.** Wann kann eine endliche, kausale Messkette einen momentanen Pegel überhaupt sicher bezeugen? Ein möglicher Satz müsste aus überprüfbaren Eingangsfiltern und Fehlergrenzen ableiten, dass die Messausgaben für eine Folge schmaler Gegenpegel gegen die intakte Aufnahme konvergieren. Zusätzlich braucht es eine Pflichtaufnahme mit gemeinsamer erreichbarer Codefolge bis zur Frist. Bloss kleine analoge Unterschiede beweisen diese Überlappung bei exakten Ereigniszeiten oder scharfen Schaltschwellen noch nicht. Aktive Eingriffe, direkt beobachtbare unabhängige Ereignisse oder eine ideale Trennung vor dem Filter verlangen eigene Analysen.

**Entwicklungsentscheid.** Keine weitere Optimierung derselben Zählschwellen. Zuerst die Reichweite eines solchen Satzes klären. Als gesonderten Vertrag prüfen, ob sich eine obere Schranke der ungefilterten Richtungsvariation über das gesamte Referenz- und Messfenster physikalisch erzwingen lässt. Eine geschützte Zone mit begrenzten lokalen Quellen oder ein über ein Zeitintervall definiertes Zielbit wären ausdrücklich neue Systemgrenzen. Weder Änderung ist hier vorausgesetzt oder freigegeben.

## Reproduktion

Das ZIP vollständig entpacken. Im Unterordner research/x6_qed/sw181_sw190_v1_0 mit Python 3.12 und Standardbibliothek ausführen.

```sh
python3 -IBS verify.py
```

Die Standardprüfung prüft die lokalen Prüfsummen und 335 Referenzdateien, rechnet die unabhängigen Programme, ältere Regressionen und die vollständigen Serien erneut und vergleicht die erzeugten JSON-Dateien byteweise. Dies dauert mehrere Minuten. Mit `--quick` werden die Serien und alten Regressionen aus den gespeicherten Ergebnissen gelesen. Die äussere SHA256SUMS enthält zusätzlich das ZIP. Die interne Liste erfasst die Studieninhalte ohne Selbstbezug.

[Vorarbeit #718](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/718) · [Programm](pruefung184.py) · [Leser](ladung183.py) · [Referenzen](reference.json)
