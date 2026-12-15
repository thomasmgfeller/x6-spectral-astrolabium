# CST-DUST · Randlasten unter vollständiger Rückwirkung

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_rueckwirkung_v0_1/) · [Interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_rueckwirkung_v0_1/pruefung/X6_Rueckwirkung.html) · [Herleitung](pruefung/Nachweis.md) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_rueckwirkung_v0_1/X6_Rueckwirkung_Pruefpaket.zip)

**15. Dezember 2026.** Die [Vorstudie #539](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/539) untersuchte die Antwort an 8, 9 und 10 bei festgehaltener Vorgeschichte. Hier lösen wir alle 41 beziehungsweise 43 freien Variablen im [Feldmodell aus #536](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/536) gemeinsam. Nur die frühere Anregung W an Ereignis 3 wird verändert. Die sechs Lasten auf der Kette und die Zeitreaktion am Nebenast folgen aus demselben stationären Gleichgewicht.

## Rückwirkung bei gleicher Laständerung

Für κ = 128 und m = 4 ändern wir W von 2048 auf 2060. Anschliessend übertragen wir die sechs berechneten Laständerungen auf den Ausgangszustand mit festgehaltenen Vorgängern.

| Änderung von w₉−w₈ | N25 | N26 |
|---|---:|---:|
| Vorgänger festgehalten | +8,68162 · 10⁻¹⁰ | +8,68959 · 10⁻¹⁰ |
| Alle freien Variablen neu gelöst | +2,70654 · 10⁻¹⁰ | +2,70664 · 10⁻¹⁰ |
| Quotient gehalten / frei | 3,20764 | 3,21047 |

**Grenze der Trennprobe aus #539.** Bei der direkten Zusatzlast −0,09 überschreiten beide Ordnungen die Stellgrenze. Mit den früheren Ausgangslasten werden zudem die Gewichte an 6, 11, 12 und 13 negativ. Mit dem dynamischen Randfeld bleiben die Gewichte positiv, doch die Stellgrenze wird weiterhin verletzt.

**Reichweite.** Die drei Bedingungen an die Steller bei W = 2048, das Randfeld und die Materialparameter sind Voraussetzungen. In den sechs Präparationen werden die Randdaten vor Änderung von W festgelegt. Eine andere Wahl der Steifigkeit kann das Vorzeichen des Gewichtsunterschieds verändern. P3 bleibt auf HOLD.

## Prüfung

Lean 4.24.0 und Mathlib prüfen 58 Sätze. Die numerische Prüfung umfasst 30 Gleichgewichte mit getrennten Vorhersagen und Vergleichsrechnungen. 22 halten die Stellgrenze ein. Die acht ausgeschlossenen Fälle betreffen W = 2036 oder 2060 bei κ = 64 oder 105. Die direkten Eingriffe stehen separat im Bericht. Python prüft die konkreten Graphen und die ungerundeten Einschliessungen mit rationaler Arithmetik.

- [Bilanz](pruefung/X6Rueck/Schnitt.lean) · [Feld](pruefung/X6Rueck/Feld.lean) · [Stellerbedingungen](pruefung/X6Rueck/Start.lean) · [Rückwirkung](pruefung/X6Rueck/Rueckwirkung.lean) · [Zahlenprüfung](pruefung/X6Rueck/Zahlen.lean)
- [Prognosen](pruefung/Lastprognose.json) · [Gegenrechnungen](pruefung/Rueckprobe.json) · [Trennprobe](pruefung/Halterungen.json)
- [Anleitung](pruefung/README.md) · [Prüflauf](pruefung/Prueflauf.txt) · [Axiome](pruefung/Axiome.txt) · [Prüfsummen der Veröffentlichung](SHA256SUMS) · [Prüfsummen im Paket](pruefung/SHA256SUMS)

Im Ordner `pruefung/` oder nach dem Entpacken in `X6_Rueckwirkung/` mit Elan, Git und Python 3.12 ausführen.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
```

SHA-256 des Archivs `f835d89b4174a8d939ef7b23410f26a38777956c5e74026e58df9007f5ff1dd7`
