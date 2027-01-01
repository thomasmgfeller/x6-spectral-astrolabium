# X6-QED · SW101–SW110 · Überwachung am Speichereingang

1. Januar 2027 · [Studie DE / EN](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw101_sw110_v1_0/index.html#de) · [PDF](X6_QED_SW101_SW110.pdf) · [Offline-Prüfpaket](X6_QED_SW101_SW110_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

**SW105 STOP für Entwurf I. SW110 HOLD für die experimentelle Vorbereitung.** Basis ist der [Merge von #710](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/43b457b1e6de9a5231fc4d35f341e7fc41157208). SW85 und SW95 bleiben STOP. Die Schritte SW86–89 und SW96–99 bleiben NOT_RUN.

## Ablauf und Befunde

| Schritt | Ergebnis |
|---|---|
| [SW101](Pruefplan.md) | [Vorabplan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/886a165f563fa461ff19f7aed6248cd18430b7b9) für den Wächter J unmittelbar am Eingang D des P-Registers |
| [SW102](SW102.md) | 49,5 ps bedingte Zeitgrenze für P bei 32 µs Referenzabstand. 0,5 ps Reserve unter der angenommenen Zusatzlast |
| [SW103](SW103.md) | Zusätzlicher Pegelpfad und 40-ps-Flankenbestätigung mit Sperrfenster ±120 ps für die ganze Serie implementiert |
| [SW104](SW104.md) | [Unabhängige Gegenrechnung](SW104_Kritik.md) und [vollständige Nachweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/39a587bfa55deeda29c377c6718b2d71e5edba3b) vor Entscheid gesichert |
| [SW105](SW105.md) | [Verbindlicher STOP](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/7ac9ede5e4d3ddb76fac618e25019436fc66f57b) wegen zweier ununterscheidbarer Verläufe |
| SW106 | NOT_RUN · Robustheit und Bauteiltoleranzen |
| SW107 | NOT_RUN · Durchsatz, Speicher und Rückstau |
| SW108 | NOT_RUN · FPGA-Teilsynthese |
| SW109 | NOT_RUN · Neuer synthetischer Blindtest |
| SW110 | HOLD · Bilanz abgeschlossen, experimentelle Vorbereitung bleibt gesperrt |

## SW110 · Reichweite des Befunds

Der externe Komparator R aus H beobachtet den Anschluss. I ergänzt einen davon getrennten Wächter J direkt am belasteten Dateneingang. J erkennt die 93 gezielten Fehlerfälle von SW95 einschliesslich START 4,735 ns und alle 20 Fälle von SW85. Die intakten isolierten 5-ns-Kontrollen bleiben nutzbar. Die drei öffentlichen Serien 6901–6903 mit insgesamt 108 000 IDs reproduzieren die früheren SW16-Entscheidungen positiv, negativ, positiv. Es wurden öffentliche synthetische Daten wiederholt.

Der entscheidende Test ist [eine gesonderte Kontrollserie](serien104.json) mit allen STARTs bei 5 ns und mindestens 47 ns Ruhe je Leitung. An Adresse 26 fällt D für 20 ps ab. P soll bei 6750 ps eine Null übernehmen und hält die alte Eins. J prüft den Pegel 16 ps später. Die Flankenstufe braucht 40 ps Gegenpegel. Ohne jeden Fehler in J entsteht dieselbe Beobachtung wie bei der intakten Serie. Eine zweite Variante zeigt die Gegenrichtung an Adresse 23. Es genügt ein beliebig gestörter C-Zweig mit zwei internen Wirkungen. Die Annahme eines einzelnen elementaren Bauteilfehlers wäre enger.

Damit sind drei Fragen getrennt beantwortet. Die elektrische Zuordnung blieb in den Beispielserien korrekt. Die vollständige Übernahme der Bits ist widerlegt. Die statistische Wertung aller 36 000 IDs blieb in beiden Varianten unverändert. Gleichheit der Wertung kann die Richtigkeit des einzelnen Bits daher nicht bescheinigen. Ein Leser, der ausschliesslich diese Beobachtungen auswertet, müsste auch die zwingend nutzbare Kontrolle sperren, um das Gegenbeispiel sicher auszuschliessen.

Das Ergebnis gilt für den definierten Entwurf und Fehlerumfang. Es begründet keine Unmöglichkeit für sämtliche physikalischen Beobachter. Die Lastrechnung für kurze Impulse zeigt die Modellabhängigkeit der zeitlichen Garantie. Reale Erholungszeiten, Störungen, gemeinsame Ursachen und elektrische Rückwirkung sind experimentell offen. Keine neue Synthese, keine Bauteilmessung, keine Freigabe für Hardware, Photonenversuche oder QKD.

**Nächste Forschungsfrage.** Lässt sich direkt beim Übernahmeereignis ein unabhängig prüfbarer Beleg des anliegenden Pegels erzeugen, der auch bei einem verpassten Schreibvorgang erhalten bleibt? Ein solcher Vorschlag müsste vorab zeigen, wie er eine gemeinsame Störung von Probe und Beleg ausschliesst oder erkennt. Die bisherige Aufgabe erlaubt weiterhin beliebig kurze interne Störungen.

## Reproduktion

Das ZIP entpacken. Im Ordner X6_QED_SW101_SW110 nach research/x6_qed/sw101_sw110_v1_0 wechseln. Getestet mit Python 3.12.16 und Standardbibliothek.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

[verify.py](verify.py) kontrolliert den Studieninhalt und die [156 eingebundenen Vorgängerdateien](reference.json). Es erzeugt sechs Ausgaben neu und vergleicht sie byteweise. Die Option `--quick` übernimmt nur die Vollserien aus dem Ergebnisarchiv. Das äussere Verzeichnis enthält auch die ZIP-Prüfsumme. Die innere Liste erfasst die Studienquellen ohne das ZIP selbst. Für vollständige frühere Studien siehe den Original-Checkout und die Befehle in [SW104](SW104.md).
