# CST-DUST · Gutachten zur Uhr bei 21 und zur Fensterentscheidung

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_gutachten_v0_1/) · [Interaktives Gutachten](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_gutachten_v0_1/X6_Uhr21_Gutachten.html) · [Reproduktionspaket](X6_Uhr21_Audit.zip) · [Mathematischer Nachweis](pruefung/Nachweis.md) · [Prüfsummen](SHA256SUMS)

**18. Dezember 2026 · N25 und N26 · P3 bleibt auf HOLD**

## Wie viele Fälle sind mit den Daten der Uhr entscheidbar?

Die [ursprüngliche Untersuchung](../p3_uhr_21_v0_1/README.md) verwendet vier festgehaltene Zeitmarken und eine vorgegebene Wurzelwahl. Für jedes der 96 Eingabepakete gibt es zwölf Versuche. In 30 Gruppen treten bei identischen Eingaben beide Fensterurteile auf. Wer die tatsächlich zugestellte Stellung bei 3 nicht kennt und jeden Fehler vermeiden will, muss sich in diesen 360 Fällen enthalten.

| Regel für das geprüfte Raster | Richtig | Offen | Falsch |
| --- | ---: | ---: | ---: |
| Stellung verborgen, bisherige Schranke | 780 | 372 | 0 |
| Stellung verborgen, engere Schranke | 792 | 360 | 0 |
| Ungeprüfte Neutralstellung | 993 | 84 | 75 |
| Tatsächliche Stellung mitgeteilt, bisherige Schranke | 1’116 | 36 | 0 |

Die nachträgliche Verschärfung der oberen Grenze für κ(t₃ − a) von 78 auf 14 erlaubt in der Klasse N25_light_24 mit Start zero zwölf zusätzliche sichere Entscheidungen. Bei Antwortpflicht sind auf dem gleich gezählten Raster mindestens 117 Fehler unvermeidlich. Die Rechnung ist eine interne Prüfung im abgeänderten stationären Modell. Die 96 Kalibrierungen sind Entwicklungsdaten.

## Grenzen der physikalischen Aussage

In allen 4’608 geprüften Reaktionsintervallen ist null ausgeschlossen. Die Zeit an 21 bleibt bei festgehaltenen Vorgaben gleich, die Gewichte an 16, 19 und 21 ändern sich. Eine gemeinsame autonome Präparation und die Zuordnung zur Eigenzeit der Staubmaterie bleiben offen. Zur Einordnung dienen die [Prüfung der Quelle](../p3_quelle_21_v0_1/README.md), die [Randbilanz](../p3_bilanz_21_v0_1/README.md) und [Autonomie 5](../p3_autonomie_ereignis_21_v0_1/Nachweis.md).

## Offline prüfen

Das ZIP enthält 16 Dateien. Dieselben Dateien sind unter [pruefung](pruefung/) einzeln verfügbar. Nach dem Entpacken im Ordner X6_Uhr21_Audit oder im Verzeichnis pruefung mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -B verify.py
~~~

Die kurze Gegenrechnung setzt die zertifizierten lokalen Lösungen voraus. Die [Anleitung](pruefung/README.md) beschreibt den Vergleich mit den Originaldaten und die vollständige Reproduktion der vier ursprünglichen Rechnungen.

[Alle 96 Gruppen](pruefung/Gruppen.csv) · [1’152 Einzelentscheidungen](pruefung/Entscheide.csv) · [Bilanz](pruefung/Bilanz.json) · [Protokollauszug](pruefung/Protokoll.txt) · [Herkunft](pruefung/NOTICE) · [Lizenz](pruefung/LICENSE)

~~~text
312ea3cc83d56fca39938e3f80b1019cea2d63e9e610d955c8f9b22b1f6387e0  X6_Uhr21_Audit.zip
~~~
