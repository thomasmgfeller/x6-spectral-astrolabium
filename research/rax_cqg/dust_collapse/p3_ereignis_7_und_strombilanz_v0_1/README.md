# P3 · Ereignis 7 und die Strombilanz auf N25 und N26

Ist das Signal von Ereignis 7 schon angekommen, wenn seit dem Empfang des Startpulses 839 Takte vergangen sind? Auf der N25-Hauptkarte trifft es nach 821,30 Takten ein. Eine affine Umrechnung der nativen Uhr von 7 bis R erfordert in allen 16 Fällen mehr als 884,48 Takte. Damit könnte eine einzige Ja-Nein-Meldung die beiden Zeitzuordnungen unterscheiden.

- [Interaktiven Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_ereignis_7_und_strombilanz_v0_1/CST_DUST_P3_Ereignis_7_und_Strombilanz.html)
- [Reproduktionspaket mit Originalquellen und Ergebnissen](CST_DUST_P3_Ereignis_7_und_Strombilanz_Pruefpaket.zip)
- [SHA-256-Prüfsummen](SHA256SUMS)

## Aussagekraft und Grenzen

Der Test setzt eine ruhende, unabhängig geeichte Station im Abstand 3 L, gleiche Lichtlaufzeiten und eine zuverlässige Registrierung voraus. Bei fester Geometrie darf der Prüfzeitpunkt um bis zu neun Takte abweichen. Die Anordnung wurde anhand der bekannten Modellkarten gewählt. Eine unabhängige Messung bei 7 steht noch aus.

Die bilanzierte Ladung am seitlichen Ende wechselt zwischen N25 und N26 das Vorzeichen. Fasst man die frühen und späten Randereignisse jeweils zusammen und hält das seitliche Ende separat, ist ein nichtnegativer Vorwärtsstrom in 16 von 16 N25-Fällen und in keinem der 16 N26-Fälle möglich. Die bisherige Zielregel wählt auf N26 nach dem Einbau den Empfänger, obwohl seine native Bilanz null ist. Die physikalische Masseneichung bleibt offen.

**P3 bleibt auf HOLD. Acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.**

## Offline nachrechnen

Das ZIP entpacken und im Verzeichnis `P3_Ereignis_7_und_Strombilanz` mit Python ab 3.10 ausführen.

```sh
python3 -B verify.py
```

Der Prüfer verwendet die Python-Standardbibliothek. Er berechnet fünf JSON-Dateien neu und vergleicht sie bytegenau. Die Kontrollen umfassen 18 Ordnungen, 176 Dichtegleichungen, 384 umgerechnete Uhrtripel und 32 Randbilanzen.

Mit `python3 -B leser.py < Beispiel.json` lässt sich ein synthetisches Uhrtripel auswerten. Der Rechner im Bericht prüft den Quotienten bei einer angenommenen absoluten Fehlerschranke von 1/512. Damit bleiben sechs Klassen getrennt. Für die Unterscheidung aller 48 Einzelwerte reicht diese Genauigkeit nicht.

## Vorarbeiten

[Staubtransport und Trägerzeit auf N25](../p3_transport_und_traegerzeit_v0_1/README.md) · [Drei Lichtsignale und die Fortsetzung der Trägeruhr](../p3_empfang_und_traegerfortsetzung_v0_1/README.md) · [Trägeruhr bei 2 und 4](../p3_traegeruhr_2_und_4_v0_1/README.md) · [Sondenbeschleunigung und Trägeruhr](../p3_sondenbeschleunigung_v0_1/README.md) · [Zeitstandard und geometrische Länge](../p3_zeitstandard_und_laenge_v0_1/README.md) · [Ungleiche Takte](../p3_ungleiche_takte_v0_1/README.md) · [Staubkollaps-Übersicht](../README.md)
