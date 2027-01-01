# X6-QED · SW151–SW160 · Schutz bei der ersten Bitübernahme

1. Januar 2027 · **SW155 STOP** für alle vier Varianten · **SW160 HOLD** für die experimentelle Vorbereitung

[Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw151_sw160_v1_0/index.html#de) · [English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw151_sw160_v1_0/index.html#en) · [Studie als PDF](X6_QED_SW151_SW160.pdf) · [Offline-Prüfpaket](X6_QED_SW151_SW160_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS) · [Status](status.json)

## SW160 · Wissenschaftliche Bilanz

Der Schwellenwächter W erkennt in unserer Simulation alle untersuchten einzelnen Einpolstörungen einschliesslich eines Gegenpegels von nur 0,000001 ps. Die Dauer des logischen Wechsels allein erklärt das nicht. Im Einpolmodell klingt die Spannung lange genug ab, um ein Veto auszulösen. Ein innerer Strompfad kann die Ladung dagegen rasch zurückführen. Ein gleich langer Gegenpegel mit dieser Rückkehr bleibt unsichtbar. Der unabhängige Einwand, eine glatte Spannung müsse stets genügend lange nachwirken, scheitert ebenfalls.

Der präzise positive Befund ist bedingt. Bleibt der Betrag der Steigung der tatsächlichen normierten D-Spannung stets unter 5(√5−1)/4 ≈ 1,545085 pro ps mit einheitlichem Abstand, setzt W bei einem falsch übernommenen Bit lokal ein Veto. Eine zweite Herleitung nutzt den intakten Ausgangswiderstand, eine begrenzte Treiberspannung und höchstens 1,6556 mA je Volt zusätzlichen Gesamtstörstrom. Der gegenwärtige Vertrag garantiert keine dieser Voraussetzungen. Der Serienwiderstand begrenzt nur seinen eigenen Pfad. Ein Kondensator erzwingt Ladungsbewegung, deren Dauer ohne weitere Beschränkung offen bleibt.

Die maximale Zusatzverzögerung im Verbund beträgt am isolierten regulären Sprung 0,04543580 ps. Das ergibt bedingt 49,99543580 ps. Eine getrennte Gegenprobe zeigt eine enge Folge, bei der die zusätzliche Last eine D-Querung beseitigt. Die Rechnung zum isolierten Sprung beweist keine Zeitgrenze für alle Folgen. Schon die Fehlfreigabe bei isolierten Impulsen erzwingt den Entscheid.

| Schritt | Ergebnis | Nachweis |
|---|---|---|
| SW151 | Prüfplan vorab festgelegt | [Quantoren und vier Varianten](Pruefplan.md) |
| SW152 | Bedingte Grenzen | [Beweis](SW152.md), [unabhängige Gegenrechnung](SW152_Gegenrechnung.md) |
| SW153 | Simulation und Kontrollen abgeschlossen | [Wächter und Leser](SW153.md), [Daten](kontrolle153.json) |
| SW154 | Identische Beobachtungen bei verschiedenen Eingangsbits in beiden Richtungen | [Vollserie](SW154.md), [Gegenprobe](SW154_Kritik.md), [Daten](serien154.json) |
| SW155 | **STOP** für Rₛ, Cₛ, W und RCW | [Harter Entscheid](SW155.md) |
| SW156 | NOT_RUN | Bauteiltoleranzen, Temperatur und Alterung |
| SW157 | NOT_RUN | Schutzausfall und gemeinsame Störungen |
| SW158 | NOT_RUN | Integration und Zeitprüfung |
| SW159 | NOT_RUN | Neuer synthetischer Blindtest |
| SW160 | **HOLD** | Experimentelle Vorbereitung bleibt gesperrt |

Bei 16 gezielten Änderungen des Eingangsbits treten mit Rₛ und Cₛ je zwölf, mit W und RCW je vier Fehlfreigaben auf. Zwei weitere Fälle ändern das Bit nicht. Die Fallzahlen sind keine Fehlerraten. Die 5-ns-Kontrolle und die öffentlichen Serien 6901–6903 bleiben vollständig auswertbar. Alle zugänglichen Aufzeichnungen bis zum strikten SW16 stimmen in den kritischen Paaren überein. Kein Schluss auf andere Sensoren oder konkrete physikalische Ausfallhäufigkeiten. SW85, SW95, SW105, SW115, SW135, SW145 und ihre jeweiligen Auslassungen bleiben bestehen. SW125 PASS bleibt auf den Unmöglichkeitssatz für den nachgelagerten Zugang beschränkt.

**Nächste Forschungsfrage.** Lässt sich die Summe aller Lade- und Entladeströme am tatsächlichen Eingang unabhängig begrenzen, auch wenn der C-Treiber kurzgeschlossen ist oder ein Strom hinter dem Schutzteil eintritt? Dazu wäre zuerst eine nachprüfbare Abgrenzung der Strompfade einschliesslich Rückwirkung, Versorgung und des Ausfalls der Begrenzung selbst erforderlich. Eine zusätzliche Annahme über den defekten Zweig wäre eine Änderung des Vertrags und müsste gesondert ausgewiesen werden. Keine FPGA-, Hardware-, Labor-, Photonen- oder QKD-Freigabe.

## Reproduktion und Reihenfolge

[Plan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/e8f8d9493c2080c6707728d8d588c3ea77d66bd5) → [Beweise, Programme, Agentengegenproben und Vollserien](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/82dd40e9a241646448d23aabf43229deb89b970d) → [Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/202eba7c9709c7f6e60f8329777ce6a43d4b48bb). Grundlage [#715](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/715).

Das ZIP vollständig entpacken. Im Unterverzeichnis research/x6_qed/sw151_sw160_v1_0 des entpackten Pakets mit Python 3.12.16 und der Standardbibliothek ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

Die Vollprüfung berechnet die Serien neu und benötigt mehrere Minuten. Die Kurzprüfung mit `--quick` verwendet gespeicherte alte Regressionen und Vollserien, wiederholt die lokalen Rechnungen und prüft alle Hashwerte. Die [267 Referenzen](reference.json) sind im Paket enthalten. Die äussere Prüfliste umfasst auch das ZIP. Die innere Liste prüft den Studienordner ohne das ZIP selbst. Die beiden eigenständigen Gegenprogramme [gegenrechnung152.py](gegenrechnung152.py) und [kritik154.py](kritik154.py) importieren keine anderen Studienprogramme. Alle Angaben sind analytische oder synthetische Modellergebnisse.
