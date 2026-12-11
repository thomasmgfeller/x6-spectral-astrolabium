# P3 · Drei Lichtsignale und die Fortsetzung der Trägeruhr auf N25

Im flachen N25-Modell registriert die zentrale Station die Lichtpulse der Ereignisse 22, 27 und 28 bei 717, 1 338 und 1 362 Takten. Bei gleichförmiger Bewegung von Sonde und Station muss bis Ereignis 27 mindestens der Anteil 124/129 der Sondeneigenzeit vergangen sein. Damit scheiden alle 16 nativen Vorhersagen aus. Eine einzelne Empfangsuhr genügt, und die Endzeit von Ereignis 28 bleibt frei.

- [Interaktiven Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_empfang_und_traegerfortsetzung_v0_1/CST_DUST_P3_Empfang_und_Traegerfortsetzung.html)
- [Reproduktionspaket mit Originalquellen und Ergebnissen](CST_DUST_P3_Empfang_und_Traegerfortsetzung_Pruefpaket.zip)
- [SHA-256-Prüfsummen](SHA256SUMS)

## Aussagekraft und Grenzen

Der Test setzt direkte Lichtsignale und affine Uhren voraus. Die Ankunftszeiten stammen aus einer früheren Simulation. Beschleunigte Bahnen können dieselben Signale mit allen 16 nativen Uhranteilen vereinbaren. Eine unabhängige Beobachtung und eine aus der Dynamik begründete Bewegungsgrenze stehen aus.

Ein zweiter Test untersucht einen späteren Empfangspunkt auf der Trägerbahn. Bei festgelegter Vergangenheit und zusätzlicher Dichtegleichung gelingt die Fortsetzung mit drei untereinander unvergleichbaren Hilfsereignissen. Die native Rohuhr weist dem ersten Abschnitt 19,24 bis 23,15 % zu. Auf der geometrischen Trägeruhr dauert er genau ein Drittel.

**P3 bleibt auf HOLD. Acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.**

## Offline nachrechnen

Das ZIP entpacken und im Verzeichnis `P3_Empfang_und_Traegerfortsetzung` mit Python ab 3.10 ausführen.

```sh
python3 -B verify.py
```

Der Prüfer verwendet die Python-Standardbibliothek. Er berechnet fünf JSON-Dateien neu und vergleicht sie bytegenau. Die Prüfung umfasst 336 simulierte Zeitstempel, 1 792 bedingte Vergleiche, 128 beschleunigte Abschnitte und 8 288 mögliche Kettenanschlüsse. Die Vergleiche verwenden dieselben Modellgeometrien mehrfach.

Der Aufruf `python3 -B entscheid.py < Beispiel.json` prüft ein Empfangstripel mit vorgegebenen Grenzen für Verzögerung und Beschleunigung.

## Vorarbeiten

[Trägeruhr bei 2 und 4](../p3_traegeruhr_2_und_4_v0_1/README.md) · [Sondenbeschleunigung und Trägeruhr](../p3_sondenbeschleunigung_v0_1/README.md) · [Zeitstandard und geometrische Länge](../p3_zeitstandard_und_laenge_v0_1/README.md) · [Ungleiche Takte](../p3_ungleiche_takte_v0_1/README.md) · [Staubkollaps-Übersicht](../README.md)
