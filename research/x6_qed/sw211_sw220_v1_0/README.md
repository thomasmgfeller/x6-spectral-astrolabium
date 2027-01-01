# X6-QED · SW211–SW220 · Was garantiert ein offener Schalter?

**SW215 STOP für die aktiv isolierte Haltezelle H211 im Fehlermodell SW111. SW220 abgeschlossen. Experimentelle Vorbereitung HOLD.**

[Deutsch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw211_sw220_v1_0/index.html#de) · [English](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw211_sw220_v1_0/index.html#en) · [Kurzbericht DE/EN](X6_QED_SW211_SW220.pdf) · [Offline-Prüfpaket](X6_QED_SW211_SW220_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

## SW220 · Bilanz

Ein intakter Schalter kann den Treiber abtrennen. Die lokale Störung im Speicherzweig liegt aber auf derselben Seite wie der gehaltene Eingang D. Im Modell kann sie kurzzeitig den Pegel bei der tatsächlichen Anforderung P umkehren und zugleich die bisherige Schiene setzen. Zeit, Leitwert und spätere Rücklesung stimmen mit der intakten Kontrolle überein. Die Freigabe ist falsch.

Vier der 16 gezielt gestörten Serien passieren alle Prüfungen mit einem falschen Eingangsbit. Jede enthält 36 000 IDs und erfüllt strikt SW16. Die zwölf anderen werden gesperrt. Alle vier intakten nominellen Kontrollen bleiben technisch nutzbar, einschliesslich der statistisch negativen 6902. Die Auswahl ergibt keine Fehlerrate. Der Fall narrow dauert insgesamt zwei Attosekunden und würde unter den Modellannahmen bei 1 V etwa 51,53 kA Spitze erfordern. Die physische Erzeugbarkeit dieser Pulse und die Gültigkeit eines konzentrierten Modells in diesem Bereich sind unbelegt.

| Schritt | Ergebnis und Beleg |
|---|---|
| [SW211](Pruefplan.md) | Zellgrenze, Zeitbezug, vorab festgelegte Kriterien |
| [SW212](SW212.md) | Pflichtserien, Änderung bei knappen Flanken, offene Zuordnung |
| [SW213](SW213.md) | Ladung bis P, Rückwirkung, Quellen und 4096 Ecken |
| [SW214](SW214.md) | Vollserien, [Zeitprüfung](Zeitpruefung.md), [separates Dreieck](Gegenprobe.md) |
| [SW215](SW215.md) | Verbindlicher STOP |
| [SW216](SW216.md) | Ein Zweig und eine Adresse reichen |
| [SW217](SW217.md) | Mindestabstand, Ladungsgrenzen und Zeitbudget |
| [SW218](SW218.md) | Unabhängige Regression mit ausgewiesenen geerbten Daten |
| [SW219](SW219.md) | Fehlergrenze zwischen Eingang und Setzpfad prüfen |

Die Pflichtnutzung über sämtliche Toleranzen, enge Folgen, die Unabhängigkeit der Sperre und der tatsächliche Messpfad bleiben offen. Keine Verallgemeinerung auf alle Speicherzellen. SW185 STOP, SW195 PASS nur für den Ausschlusssatz in F, SW205 STOP und SW210 HOLD bleiben bestehen. G200 setzt zusätzliche Annahmen voraus. Kein Bau, kein FPGA-, Labor- oder Photonentest und keine QKD-Freigabe. Vor weiteren Dimensionierungen die gemeinsame Wirkung eines lokalen Fehlers auf Eingang und Schienenwahl prüfen.

## Reproduktion

[Ausgangspunkt #721](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/721) · [Plan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/9fa1a2d7d5e5004245dedc9b4d3b9ed097f6b43b) · [Nachweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/4e552e691aa998d7ab5fbfa8a99ef827b95604a3) · [Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/b531172d2d62f27a6bc57194bc7869ba87d38b14)

ZIP vollständig entpacken. Im Ordner research/x6_qed/sw211_sw220_v1_0 mit Python 3.12.16 und Standardbibliothek ausführen. Deterministische Folgen 6901–6903 ohne neue Zufallsziehung. Der Vollmodus reproduziert die SW210-Kette und die neuen Serien. Der Kurzmodus übernimmt die archivierten Serien und wiederholt die lokalen Rechnungen und die unabhängige Regression. Die innere Prüfliste enthält alle lokalen Dateien ohne das Archiv selbst. Die äussere umfasst auch das ZIP. Die übernommenen Dateien sind in [reference.json](reference.json) gebunden.

```sh
python3 -IBS verify.py
python3 -IBS verify.py --quick
```

Erwartet wird in beiden Fällen die Abschlusszeile „SW211–220 OK | H211 STOP | 4/16 | preparation HOLD“.
