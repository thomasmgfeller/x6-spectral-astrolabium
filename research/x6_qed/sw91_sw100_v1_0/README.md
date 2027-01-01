# X6-QED · SW91–SW100 · Was sieht der zweite Komparator?

1. Januar 2027 · [Studie DE / EN](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw91_sw100_v1_0/index.html#de) · [PDF](X6_QED_SW91_SW100.pdf) · [Prüfpaket](X6_QED_SW91_SW100_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

**SW95 STOP für Entwurf H. SW100 HOLD für die experimentelle Vorbereitung.** Grundlage ist der [Merge von #709](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/1cc59cffaf294d0e910ca44cf465670fc62a3676). SW85 bleibt der bindende STOP für G. SW86–89 bleiben einzeln NOT_RUN. Der zusätzliche Entscheid SW95 gilt nur für den neuen Entwurf H.

## Wie der Entscheid zustande kam

1. [SW91 vorab festgelegt](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/2aadc42a15d08d377c8e1ab17d020eb70fe46a7d) · [Prüfplan](Pruefplan.md) mit eigenem Flankendetektor R am Anschluss und Fehlergrenze um den ganzen C-Zweig.
2. [Nachweise vor Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/06144cf9a71e84872cd03bd361dda2bb9ba5ea33) · [SW92 Zeit und unabhängiges Raster](SW92.md), [SW93 Veto vor Freigabe](SW93.md), [SW94 integrierte Prüfung](SW94.md) und [unabhängige rationale Fehlersuche](SW94_Kritik.md). Zeitrechnung, Fehlersuche und Integration wurden getrennt bearbeitet.
3. [Entscheid festgeschrieben](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/e457335585cf504733d736600404452eb49c0072) · [SW95 STOP](SW95.md). SW96 Robustheit, SW97 Durchsatz, SW98 FPGA und SW99 Blindtest haben jeweils den Status NOT_RUN.

Im Modell hält die bedingte Zeitgrenze von 49 ps bei 32 µs Referenzabstand. R bestätigt beide Flankenrichtungen nach 100 ps. Bei intakter Zuordnung genügt ein Radius von 150 ps auf dem 10-ps-Raster. Der Leser sperrt bis einschliesslich 180 ps. Er verwirft alle 20 alten Fälle und auch die zugehörigen unverfälschten Grenzverläufe. Die geforderten isolierten Kontrollimpulse bei 5 ns bleiben nutzbar.

Der Anschluss kann sich im intakten und gestörten Fall exakt gleich verhalten. Ein Fehler innerhalb von C kann zugleich die Schwelle verschieben und die Übernahme stören. Bei START 4,735 ns fällt C zwischen Q und P. An Adresse 27 wird 1 gespeichert, obwohl 0 anliegt. Die 467 mV gehören ausdrücklich zum Defekt. Das intakte Band bleibt 225–275 mV. In einer zweiten, direkt injizierten Variante bei normalem START stimmen sämtliche sichtbaren Daten einer positiven Serie trotz eines falschen Bits überein. Selbst ein fehlerfreier nachgeschalteter Leser dieser Daten kann die beiden Verläufe nicht unterscheiden. Der Befund betrifft die Bitübernahme. Er belegt weder eine falsche elektrische Belegung noch eine geänderte statistische Entscheidung. Eine Häufigkeit realer Ausfälle lässt sich daraus nicht schätzen.

## SW100 · Bilanz der zehn Entscheidungen

[Alle 100 Einzelstatus](bilanz100.json) stammen aus zehn versionierten Statusdateien. [bilanz100.py](bilanz100.py) übernimmt die Felder unverändert und prüft die Liste der 24 ausgelassenen Schritte. Frühere PASS gelten jeweils unter ihren eigenen Voraussetzungen. Die Zeilen beschreiben unterschiedliche Fragen und Fehlermodelle.

| Entscheid | Ergebnis und Reichweite | NOT_RUN |
|---|---|---|
| [SW05](../sw01_sw10_v1_0/SW05.md) | PASS im idealen XY-Modell gegen Vergleichsklasse K. Korrigierte Identität, Güte 1 gegenüber höchstens 2/3 in K. SW09 zeigt das Risiko selektiver Auswertung. | – |
| [SW15](../sw11_sw20_v1_0/SW15.md) | PASS bei vertrauenswürdiger Erfassung vor Filterung. Vollständige Rohdaten und fester Nenner ermöglichen die konservative SW16-Wertung. | – |
| [SW25](../sw21_sw30_v1_0/SW25.md) | STOP für Doppelabgriff. Totzeiten von 8 und 9 ns können denselben Puls verbergen. | SW26–29 |
| [SW35](../sw31_sw40_v1_0/SW35.md) | STOP für Zähler. Eine kurze Pause kann ohne Zählung bleiben. | SW36–39 |
| [SW45](../sw41_sw50_v1_0/SW45.md) | STOP für Minimumspeicher. Zwei Pulse können wie einer aussehen. | SW46–49 |
| [SW55](../sw51_sw60_v1_0/SW55.md) | PASS für D unter SW51 mit mindestens einem intakten A/B-Pfad. | – |
| [SW65](../sw61_sw70_v1_0/SW65.md) | PASS für E unter SW61. C schützt auch bei gemeinsamem Ersatz von A und B. Der Nachweis setzt verlässliche Proben im intakten Pfad voraus. | – |
| [SW75](../sw71_sw80_v1_0/SW75.md) | STOP für F. Zeitgrenze verletzt und Haltefehler vor der Wortnummer. | SW76–79 |
| [SW85](../sw81_sw90_v1_0/SW85.md) | STOP für G. Ein Übergang zwischen zwei Proben verdeckt einen Haltefehler. | SW86–89 |
| [SW95](SW95.md) | STOP für H. R beobachtet den Anschluss, ein interner C-Fehler bleibt unsichtbar. | SW96–99 |

SW59 und SW69 waren synthetische Prüfungen. Die drei öffentlichen SW69-Serien wurden unter H mit allen 108 000 IDs wiederholt. Die Vorzeichen bleiben positiv, negativ, positiv. SW68 war eine ECP5-Teilsynthese für E mit 176 LUT4 und 3200 Netzlistenvergleichen. Für H liegen Modell und Simulation vor. Tragfähigkeit der Lastannahmen, kurze Pulse, Zeitfehler, unabhängige Fehlerdomänen und Fristen sind im Labor offen. Keine Hardware-, Photonen- oder QKD-Freigabe.

**Nächste Forschungsfrage.** Kann man den realen Pegel unmittelbar vor dem P-Speicher ausserhalb der Fehlerdomäne C unabhängig und rechtzeitig bezeugen? Dazu wären der physische Abgriff, seine Rückwirkung, die Zeitauflösung für kurze Störungen sowie der Schutz seiner eigenen Speicherung vor gemeinsamen Fehlern vorab zu begründen. Falls zwei zulässige Verläufe auch dann identisch sichtbar bleiben, ist die geforderte Unterscheidung an dieser Messstelle unmöglich.

## Offline wiederholen

ZIP entpacken, im Ordner X6_QED_SW91_SW100 nach research/x6_qed/sw91_sw100_v1_0 wechseln. Getestet mit Python 3.12.16 und Standardbibliothek.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

Die vollständige Prüfung erzeugt die sechs JSON-Ausgaben neu im Speicher und vergleicht sie byteweise. Mit `--quick` werden nur die langen Vollserien aus dem Archiv übernommen. [reference.json](reference.json) bindet die mitgelieferten älteren Quellen. Das äussere Prüfsummenverzeichnis erfasst auch das ZIP, das innere dessen Studieninhalt. Das Paket enthält die benötigten Abhängigkeiten. Für die eigenständige Wiederholung ganzer Vorgängerblöcke siehe [SW94](SW94.md) im vollständigen Repository.
