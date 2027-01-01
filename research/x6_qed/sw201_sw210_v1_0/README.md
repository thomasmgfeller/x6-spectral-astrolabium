# X6-QED · SW201–SW210 · Kann die Zelle ihre Messzeit garantieren?

**SW205 STOP für Z201. SW210 abgeschlossen, experimentelle Vorbereitung HOLD.** Ein einziger Fehler im lokalen Schliesspfad kann die Messung zu spät beenden. Die Zeitreplik meldet weiterhin den Sollwert. Die Zelle kann damit im festgelegten Fehlermodell ihren eigenen Vertrag verletzen, obwohl die Bits der gesamten Serie stimmen.

[Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw201_sw210_v1_0/index.html#de) · [English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw201_sw210_v1_0/index.html#en) · [Kurzbericht](X6_QED_SW201_SW210.pdf) · [Offline-Prüfpaket](X6_QED_SW201_SW210_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

| Schritt | Ergebnis | Nachweis |
|---|---|---|
| SW201 | Zellgrenze und Entscheid vorab fixiert | [Plan](Pruefplan.md) |
| SW202 | Der letzte Widerstand erfasst die lokale Quelle nicht | [Pfadbilanz](SW202.md) |
| SW203 | Punktfehler ≤0,265 nur unter Zusatzannahmen | [Messkette und Quellen](SW203.md) |
| SW204 | Vier falsche Freigaben im Modell, separater Zeitfehler | [Serien](SW204.md) · [Zeit und Veto](Veto.md) · [Gegenprobe](Gegenprobe.md) |
| SW205 | STOP für die Durchsetzungsthese Z | [Entscheid](SW205.md) |
| SW206 | Eine verschobene Schliessflanke genügt | [Isolation](SW206.md) |
| SW207 | Zeitreserve und intakte Nutzung gemeinsam begrenzen | [Anforderungen](SW207.md) |
| SW208 | Alle 16 Fälle unabhängig nachgerechnet | [Regression](SW208.md) |
| SW209 | Aktive Trennung und Halten als offene Hypothese | [Prüfoption](SW209.md) |
| SW210 | Bilanz abgeschlossen, technische Freigabe ausstehend | unten |

## SW210 · Bilanz und Empfehlung

Der [Entwurf G200](../sw191_sw200_v1_0/SW197.md) verlangt bei jeder Verletzung eine rechtzeitige unabhängige Sperre. In der Zelle Z201 zweigt die Zeitreplik vor dem letzten Schliesspfad ab. Dort verursacht eine einzige modellierte Änderung rund 24,95 fs Zusatzverzug. Erlaubt sind 20 fs. Die Breite bleibt mit rund 154,95 fs im Band. Bei START 23 bleibt der Code null. Selbst die gesamte intakte Pflichtserie kann dieselben Meldungen liefern. Dies allein entscheidet SW205.

In einem **anderen Versuch** darf ein einziger C-Fehler nach SW111 zugleich den Eingang und die Schienenwahl beeinflussen. Von 16 gezielten Varianten liefern vier die Meldungen der intakten Serie trotz eines falschen Eingangsbits. Jeweils 36 000 IDs erreichen das strikte SW16. Alle vier nominellen Kontrollserien bleiben technisch nutzbar, einschliesslich der statistisch negativen Serie 6902. Weder die Häufigkeit von Fehlern noch die physische Erzeugbarkeit der extremen Strompulse ist damit bestimmt.

Die frühere Schlusskette bleibt bestehen. [SW185](../sw181_sw190_v1_0/SW185.md) stoppte drei Geräte. [SW195](../sw191_sw200_v1_0/SW195.md) schloss die Klasse F unter ihren Voraussetzungen aus. SW205 betrifft genau den jetzt geprüften Entwurf. Die lokale G200-Rechnung bleibt gültig, wenn ihre Voraussetzungen separat belegt sind. Die unbeschränkte Pflichtnutzung über alle Toleranzen, die physische Durchsetzung, die Unabhängigkeit der Sperren und der reale Messpfad bleiben offen.

**Entwicklungsempfehlung.** Z201 hier beenden. Für eine andere Zelle zuerst prüfen, ob sich der Knoten vor P aktiv isolieren lässt, ohne die elektrische Zuordnung zu verletzen. Jede nach der Trennung verbleibende Quelle und jede Rückwirkung der Bestätigung muss einbezogen werden. Für diese Hypothese gibt es keine Freigabe. Hardware, FPGA und Labor wurden nicht ausgeführt. Keine Photonen- oder QKD-Freigabe.

## Reproduktion

[Ausgangspunkt #720](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/720) · [Vorabplan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/febeb31330baccf093c57cdcbcb5dd2e96317af1) · [Evidenz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/315aa8a748475c6d7d13da4f228553e395fab328) · [Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/767a85025ee4fc6f5c703151f0515bf10ffb0b89)

ZIP vollständig entpacken. Im Unterverzeichnis research/x6_qed/sw201_sw210_v1_0 mit Python 3.12 und Standardbibliothek ausführen. Die Tests sind deterministisch, mit den bestehenden Fällen 6901–6903 und ohne neue Zufallsziehung. [Referenzdateien](reference.json) und alle neuen Daten sind per SHA-256 gebunden. Die äussere Prüfliste enthält zusätzlich das ZIP.

```sh
python3 -IBS verify.py
```

Der Vollmodus erzeugt die alten Regressionen und SW184-Serien sowie die Zusatzmessungen neu. Mit `--quick` werden deren vollständige Serienresultate und die alten aufwendigen Regressionen aus dem Archiv gelesen. Beide Modi prüfen die unabhängigen Rechnungen, alle neuen Entscheidungsfälle und die Prüfsummen. Erwartete Schlusszeile und Ergebnis der Einzelprüfungen sind „SW201–210 OK | Z201 STOP | G200 conditional | preparation HOLD“.
