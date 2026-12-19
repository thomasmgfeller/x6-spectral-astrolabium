# X6-SCALE · Ein Kraftstoss an Speicheradresse 18

Interne Modellprüfung vom 19. Dezember 2026, Fassung 1.0. P3 bleibt auf HOLD.

Der Speicher aus [#582](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/582) kompensiert die Feldreaktion zweier Geburten auf seiner Sollbahn. Eine Verschiebung allein an der Adresse 18 stört diese Kompensation. Die neue Konstruktion führt zwei zusätzliche skalare Freiheitsgrade und eine Haltestufe ein. Ein geschützter Kern trägt die Feldkopplung. Ein Puffer übernimmt die Abweichung und ihre Energie.

Der Schutz gilt für eine Störung des exponierten Anschlusses im Halt bei unveränderten früheren Feldern. Ein idealer Einzelstoss auf der ungestörten Bahn während der offenen Übergabe verletzt die Bedingung für eine solche Fortsetzung. Im Halt gilt das Gleiche für den direkten Stoss auf den Kern. Abschnitt 08 gibt das notwendige Kriterium an. Die Arbeit setzt eine erweiterte Mechanik voraus. Die Ableitung aus S1, eine Energiebilanz der Erzeugung der Ordnung und die Rückstellung des Puffers bleiben offen.

## Lesen und nachrechnen

* **X6_SCALE_Stoerung18.html** enthält einen Offline-Versuch. Der Impulsregler variiert den glatten Puls aus Abschnitt 07. Die Schalterstellung verschiebt den Ablesezeitpunkt. Die orange hinterlegte Gegenprobe betrifft einen anderen Versuch mit einem späteren Einzelstoss. Die interaktive Anzeige verwendet gerundete Zahlen und benötigt JavaScript und MathML.
* **X6_SCALE_Stoerung18.pdf** ist die zehnseitige Lesefassung. Die Quellen stehen in Forschungsbericht.md und Forschungsbericht.tex.
* Für die vollständige Nachrechnung das Paket entpacken und im Ordner X6_SCALE_Stoerung18 ausführen.

```sh
python3 -IBS verify.py
```

Getestet mit Python 3.12 und der Standardbibliothek. Der Lauf benötigt ein beschreibbares temporäres Verzeichnis. Er läuft ohne Netzwerk und kann je nach Gerät mehrere Minuten dauern. Der Prüfer kontrolliert zuerst alle SHA-256-Werte und das eingebettete Archiv. Er startet anschliessend den vollständigen Prüfer aus #582 und berechnet die vier neuen JSON-Dateien zum byteweisen Vergleich erneut. Ein erfolgreicher Lauf endet mit PASS und P3 HOLD. Python-Optimierung mit -O ist unzulässig, da die Prüfungen Zusicherungen verwenden.

```sh
python3 -IBS verify.py --kurz
```

Der Kurzlauf lässt nur die vollständige Neuberechnung des Vorgängers mit seinen Vorarbeiten aus. Die Integritätskontrollen bleiben aktiv. Ein reiner Dateivergleich ist mit `sha256sum -c SHA256SUMS` möglich. Die Prüfsummen sichern die Integrität im Verhältnis zum vorliegenden Verzeichnis. Sie ersetzen keine unabhängige Bestätigung der Herkunft.

## Was der Rechner prüft

| Datei | Inhalt |
| --- | --- |
| daten/Grenzen.json | Aus der Vorarbeit übernommene Eingangsschranken, Energiereserve, kinetische Schranke und zugelassener Impuls |
| daten/Uebergabe.json | 520 Koordinatenproben, 198 Bahnproben und 17 exakte Tabellenwerte für den glatten Puls mit Impuls 1/128 |
| daten/Gegenproben.json | Beide Lasten und Impulsvorzeichen, Vergleich mit ständig gekoppeltem Anschluss und Stoss in der Übergabemitte |
| daten/Variation.json | 288 erste Variationen, fehlender Kraftterm als Negativkontrolle, 49 Massenmatrizen und 98 Einheitsimpulse |

`rechnung.py` verwendet rationale Arithmetik. `variation.py` differenziert die Zusatzmechanik in den äusseren Koordinaten s, c, x und b. Es rekonstruiert ausserdem die Massenmatrix durch Polarisation und löst die Impulsbilanz für zwei Anschlüsse durch rationale Elimination. Die Impulsproben verwenden 49 Stellen von 1 bis 3 einschliesslich der Übergangsstellen. An allen 23 inneren Proben der Übergabe ist die berechnete Empfindlichkeit positiv.

Die 832 Kombinationen folgen aus 52 Ausgangsboxen, vier zweiten Anschlüssen und vier Lastpaaren. Sie sind keine unabhängigen Experimente. Die neuen Punktprüfungen verwenden rationale Stellvertreter für den Kern. Die Aussagen für ganze Intervalle folgen aus den analytischen Argumenten im Bericht und den Ergebnissen des Vorgängers. Die Prüfung ist projektintern. Eine externe Replikation und eine vollständige Formalisierung in Lean liegen für diese Ergänzung noch aus.

## Herkunft

Das Archiv X6_SCALE_Reaktionsspeicher_Pruefpaket.zip ist unverändert enthalten. Sein Register.md legt die Ausgangsmechanik, die Lastwahl, die Rücklesung und die Feldableitungen fest.

[Projektstand zu #582](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/425bf0c78bd2f9ba7f186e6c6b94879d673e3902/research/rax_cqg/dust_collapse/x6_scale_reaktionsspeicher_v1_0)

SHA-256 des eingebetteten Archivs

```
d0400afb2baa5553c1064a7685384ce6cce9ac903ba32acee3a2b1f7ba3175fd
```

Die Ergänzungen folgen der Apache-Lizenz 2.0. Die Lizenz- und Herkunftshinweise im Vorarchiv bleiben erhalten. Siehe LICENSE und NOTICE.
