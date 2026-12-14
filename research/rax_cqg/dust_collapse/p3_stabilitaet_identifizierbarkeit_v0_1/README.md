# Etappe 2.15 · Stabilität und Identifizierbarkeit

**CST-DUST · N25 und N26 · 14. Dezember 2026 · P3 bleibt auf HOLD**

[Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_stabilitaet_identifizierbarkeit_v0_1/X6_Etappe_2_15.html) · [Reproduktionspaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_stabilitaet_identifizierbarkeit_v0_1/X6_Etappe_2_15_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Etappe 2.14](../p3_markierte_kausalstrukturen_v0_1/README.md) · [Staubkollaps](../README.md)

## Welche Daten unterscheiden die Fortsetzungen?

Die gemeinsame Auslese von Uhrzeit und Gewicht bei Ereignis 21 trennt N25 und N26 in allen 278’304 Vergleichen des geprüften Modells. Die Endzeit kann dabei mehrdeutig bleiben.

Die 3’210 zulässigen Aufträge der Variante A aus [#522](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/522) bilden 1’070 Familien mit je drei Endzeiten. Die neue Rechnung schliesst für jede Familie die Zwischenwerte über das gesamte Intervall ein. Die Endzeit ist 7 + e/16’384 mit −1 ≤ e ≤ 1. Alle vier Kanalsollzeiten dürfen gleichzeitig und unabhängig voneinander abweichen. Alle Grössen sind dimensionslos.

| Prüfung | Intern abgesichertes Ergebnis |
|---|---|
| Stationäre Lösung | Für Sollzeitfehler bis 1,55 · 10⁻¹¹ je Kanal bleiben Zeitordnung, Gewichtsgrenzen, Zweig und Fensterurteil in allen Familien erhalten. |
| Trennung von N25 und N26 | Der gemeinsame Abstand in der Maximumsnorm liegt über 2,29 · 10⁻⁷. Ablesefehler bis 10⁻⁷ je Grösse lassen die Trennung bestehen. |
| Grenze der Zulässigkeit | In einem gezielt gewählten Fall erreicht das Gewicht bei 16 bei ungefähr 1,59003 · 10⁻¹¹ die Nullgrenze. |
| Endzeit bei vier unbekannten Sollzeiten | In allen 1’070 nominalen Mittellösungen sind die fünf Unbekannten mit t₂₁, w₂₁, t₁₉, w₁₉ und w₁₆ lokal bestimmbar. Ersetzt man hier w₁₆ durch t₁₆, bleibt die Endzeit mehrdeutig. |

Der Leser kennt die Messbereiche der 446 N25- und 624 N26-Familien. Er verwendet keine Kennung des eingegebenen Falls. Bei 18 der 278’304 Kreuzpaare überlappen die getrennten Bereiche für Zeit und Gewicht. Zusätzliche lineare Projektionen der beiden Werte trennen auch diese Paare. Die Projektionen und die gezielten Gegenbeispiele wurden nach Sichtung der ersten Resultate gewählt.

Die lokale Umkehrung ist empfindlich gegenüber Fehlern. Der Nachweis gilt für die stationären Lösungen im betrachteten Modell. Zeitliche Stabilität, eine unabhängige Messung der Gewichte, ein verblindeter Transfer und eine externe Replikation bleiben offen. Die Rechnung gibt keine P3-Prüfpunkte frei.

## Nachrechnung

Im ausgecheckten Studienverzeichnis mit CPython 3.12 oder 3.13 und der Standardbibliothek ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py --quick
python3 -B verify.py --full
```

Der Prüfer vergleicht die öffentlichen Dateien mit den SHA-256-Werten und die Berichtskopie im ZIP mit dem HTML-Bericht. Er entpackt das geprüfte Archiv in ein temporäres Verzeichnis. Der Schnelltest verwendet die gespeicherten Schranken. Der Volltest berechnet zusätzlich die Parameterboxen und die inversen Systeme neu und vergleicht die Ergebnisse byteweise. Er verwendet bis zu vier lokale Prozesse und benötigt keine Netzverbindung.

Für einen zusätzlichen Vergleich mit dem [Originalarchiv aus 2.14](../p3_markierte_kausalstrukturen_v0_1/X6_Etappe_2_14_Pruefpaket.zip) die beiden Archive in denselben Ordner legen und das Paket 2.15 dort entpacken. Im entpackten Ordner X6_Etappe_2_15 ausführen.

```sh
python3 -B verify.py --full --original ../X6_Etappe_2_14_Pruefpaket.zip
```

Die README im Paket erläutert das Intervallverfahren, die zwei Korrekturen aus der Entwicklung, die Einheiten der Tabellen und den optionalen Test der Anzeige. Die Kernresultate im HTML-Bericht sind auch ohne JavaScript lesbar.
