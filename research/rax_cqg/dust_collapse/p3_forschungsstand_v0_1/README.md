# P3 · Wissenschaftlicher Gesamtbericht und Abhängigkeiten

Erste Konsolidierung des P3-Korrespondenztests im Forschungsprogramm CST-DUST. Die fachliche Grundlage ist der [fixierte GitHub-Stand 087c5cdd56](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/087c5cdd5619cf9230006d974f63b20249ef5aa1/research/rax_cqg/dust_collapse/). P3 bleibt auf HOLD. Die acht frühen Radiuswerte sind Teil der 60 noch nicht ausgeführten Prüfpunkte. Der Gesamtbericht verbindet 43 Einträge und zeigt, welche Voraussetzungen fehlen.

[Gesamtbericht öffnen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_forschungsstand_v0_1/) · [Abhängigkeiten erkunden](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_forschungsstand_v0_1/index.html#inventar) · [Zirkelprüfung](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_forschungsstand_v0_1/index.html#audit)

## Forschungsfrage

Wie gross sind zwei anfangs gleich grosse Staubkugeln verschiedener Masse nach derselben Staubeigenzeit? Die klassischen Zielradien liegen bei 9,578868 und 8,254818. Für die diskrete Vorhersage müssen Masse, Eigenzeit und Oberfläche auf derselben Historie bestimmt werden. Dabei bezeichnet der Arealradius die aus der Fläche A abgeleitete Grösse √(A/4π). Die klassischen Zielwerte am Schnitt T* = 5√5/6 sind ausschliesslich Vergleichsgrössen.

## Zentrale Ergebnisse

- **Belastbare Aussage zum Vorzeichen.** Die 128 entschiedenen Fälle der Uhrenstudie bilden 64 Paare mit gleichem Vorzeichen und entgegengesetztem vollständigem Fensterurteil. Jede feste binäre Auswertung des Vorzeichens allein trifft darauf genau 64-mal zu. Auf allen 160 Fällen lautet die beste Trefferzahl 85. Dieselbe Zahl erreicht die konstante Entscheidung «innen». Das ist eine neue Auswertung bestehender Fälle.
- **Zusammenhang der Quellen.** Sämtliche 224 Archivpaare der Zweigstudie sind Einträge des vorherigen Kopplungsrasters. Beide Zeitwerte stimmen im Rahmen der Rundung überein. Die 864 Meldungen des späteren Uhrenversuchs stammen aus 160 Zuständen. Es handelt sich nicht um 864 unabhängige Wiederholungen.
- **Kausale Verfügbarkeit.** Jeder Weg von einem gemeinsamen Vorgänger von 3, 7 und 21 nach 21 über unmittelbare Verbindungen durchläuft 15 oder 22 mit Gewicht null. Die späte Prüfung setzt die Gleichheit zweier Enduhren voraus. Es gibt in N25 und N26 keinen gemeinsamen Nachfolger von 7 und 21.
- **Offene physische Messung.** Die bisherigen Teilergebnisse betreffen unterschiedliche Klassen. Für einen belastbaren Transfer müssen Masse, Uhr, Materialoberfläche und Geometrie zur selben Historie gehören. Die Bedingungen D1 bis D7 des Vertrags bleiben für den vollständigen Test relevant.

## Daten zum Weiterarbeiten

- [43 Einträge](Inventar.csv) mit Befund, Aussageart, Geltungsgrenze und Quellen-IDs.
- [75 Verbindungen](Abhaengigkeiten.csv) mit typisierter Begründung. Der Pfeil zeigt von der relevanten Eingabe oder Vorarbeit zur betrachteten Aussage. Nur der Typ Pflicht bezeichnet eine notwendige Voraussetzung.
- [Neun kritische Schlussketten](Zirkelpruefung.csv) mit Gegenproben.
- [Gesamtdaten](Inventar.json), [52 Quelldateien mit Prüfsummen und permanenten Links](Quellen.json), [Nachrechnung](Pruefergebnis.json).
- [Paket zur Offline-Prüfung](X6_P3_Konsolidierung_Pruefpaket.zip) und [SHA-256](SHA256SUMS).

Die Studie deckt alle 19 Ordner mit Präfix p3_ des genannten Stands und ausgewählte notwendige Vorarbeiten ab. Die IDs dienen zur Navigation in diesem Bericht. Der Graph beschreibt Begründungen und Datennutzung. Die Kausalordnung der Modellereignisse wird separat berechnet. Ein azyklischer Graph kann unausgesprochene Annahmen nicht ausschliessen.

Nach dem Entpacken im Verzeichnis P3_Konsolidierung mit Python 3.12 ausführen.

```sh
python3 -B pruefen.py
```

Die Nachrechnung prüft Quellenhashes, Zuordnungen, Vergleichszahlen, die beiden kausalen Ordnungen und die neue Vorzeichenauswertung. Sie ist keine externe Replikation aller Einzelstudien. Der physische Lauf bleibt NOT_RUN.
