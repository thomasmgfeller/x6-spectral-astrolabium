# SW74 · Eine ausgelassene Übernahme vor der Wortnummer

[Programm](kritik.py) · [Datensatz](kritik.json) · [Prüfplan](Pruefplan.md)

## Zwei Verläufe, dasselbe gespeicherte Ergebnis

Eine ID, ein START-Rechteck ab 4,56 ns, vier ruhende Datenports, feste 250 mV. Alle Zeitfehler sind null bis auf die unten genannte mögliche Apertur. Referenzmeldungen sind pünktlich, Versorgung nominell, kein Reset. Die beiden Marken am Anfang und Ende melden null. Nach dem Schieberegister arbeiten beide Speicherwege fehlerfrei, quittieren fristgerecht und erhalten alle 35 Wörter. Eine solche Bedienung ist ohne Rückstau möglich, da ein Wort je 4 ns eintrifft und 3,2 ns Bedienzeit genügen.

| Verlauf | C bei Adresse 24 | Komparatorbits 24 bis 27 | Eingang beider Kopien |
|---|---|---|---|
| intakt | 4,750 ns | 0110 | 0110 |
| verpasste Übernahme | 4,754 ns | 1110 | 0110 |

Adresse 24 zählt ab −20 ns und ist die erste Position von Wort 6, jeweils ab null. Im zweiten Verlauf liefert der Komparator eine Eins. Das Eingangsregister hält noch den Wert null der vorigen Probe. Die übrigen vier Leitungen bleiben dabei ohnehin null. Die Apertur von +4 ps ist zulässig und der Abstand zur nächsten Probe beträgt 996 ps. Der Fehler liegt vor der Indexvergabe. Es gibt keinen fehlenden Schreibvorgang.

**Gegenrechnung.** Für t in ps nach Pulsbeginn ist V(t) = U(1 − exp(−min(t,3000)/T)) exp(−max(t−3000,0)/T), mit U = 2 000 000 000/4023 µV und T = 1 100 000/4023 ps. Für x ≥ 0 begrenzt die Summe für exp(x) bis Grad 31 den Wert von unten. Addiert man den letzten Summanden mal x/(32−x), erhält man für x < 32 eine obere Schranke durch die geometrische Reihe. Die Kehrwerte und Produkte in Bruchrechnung liefern diese nach aussen gerundeten Intervalle.

| Zeit seit START in ps | Spannung in µV |
|---:|---:|
| 190 | 249001 bis 249002 |
| 194 | 252605 bis 252606 |
| 1190 | 490738 bis 490739 |
| 2190 | 496976 bis 496977 |
| 3190 | 248135 bis 248136 |

Beide Zweierläufe passieren die echte SW62-Prüfung einschließlich Bindung und Rücklesung. Alle neun Felder stimmen überein. Die Ausgabe `loss` bedeutet eine gültig erfasste ID ohne Datentreffer. Der elektrische START bleibt korrekt zugeordnet. Verletzt ist die zusätzliche Pflicht aus SW71, die tatsächlich erfassten C-Bits vollständig zu speichern. Die beiden Fälle haben identische sichtbare Eingaben für jeden nachgelagerten Prüfer. Ein solcher Prüfer kann sie nur gemeinsam zulassen oder gemeinsam verwerfen.

## Gegenkontrollen

Für die beiden Pulsanfänge 4,56 und 5 ns und jeweils −4, 0 und +4 ps Apertur an Adresse 24 prüft das Programm alle 139 Positionen mit Vorgänger. Von zwölf bitändernden Fällen passieren sechs, sechs scheitern an der Lauflänge. Das ist eine konstruktive Suche und keine Schätzung einer Fehlerwahrscheinlichkeit. Bei zwei STARTs um 4,25 und 7,45 ns und gemeinsamem Ersatz der A/B-Aufnahmen sperrt C wie in SW64.

Zwei weitere Kontrollen liegen **ausserhalb** der Schranken von F. Ersetzt man auch C vor Bindung, stimmen alle Felder mit dem Einzelpuls überein. Versetzt man bei einem START um 5 ns den C-Takt und die Messreferenz gemeinsam um 100 ps, bleiben Differenzanzeige und C-Bits nominal, solange die Meldungen fristgerecht eintreffen. Weder ein Vergleich gebundener Kopien noch eine relative Anzeige belegt eine unabhängige Beobachtung des Ursprungs.

Reproduktion mit Python ab 3.11 im Studienordner mit Geschwisterstudien wie im Paket.

```sh
python3 -IBS kritik.py | cmp - kritik.json
```
