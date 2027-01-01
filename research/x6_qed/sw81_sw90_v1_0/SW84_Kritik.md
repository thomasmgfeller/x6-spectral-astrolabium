# SW84 · Der Vergleich kann beide Flanken verfehlen

[Vorabplan G](Pruefplan.md) · [Unabhängige Rechnung](kritik84.py) · [Intervallgrenzen und Suche](kritik84.json) · [Prüfung mit Leser](register83.py)

Die Gegenprobe berechnet die Schwellzeiten unabhängig von den Signalprogrammen. Sie prüft zuerst nur den Informationsgehalt der beiden Register. Die Entscheidung über vollständige Aufzeichnungen prüft SW83 separat. Alle Zahlen sind Modellwerte.

## Zwei offene Spielräume zwischen den Proben

Eine ID, ein 3-ns-START ab S, ruhende Datenleitungen, Schwelle 250 mV. Alle Zeiten im Folgenden in ps. Gemäss SW81 bleibt der Eingang mit 11 pF und 0,04023 S belastet. Der Einpol hat Endwert U = 2000/4023 V und Zeitkonstante T = 1100000/4023 ps. Aus Laden und Entladen ab Ruhe ergeben sich die beiden Querungen relativ zu S. U ist hier als Zahlenwert in Volt eingesetzt.

| Flanke | Verzögerung | Nach aussen gerundetes Intervall in ps |
|---|---|---|
| Anstieg | −T ln(1 − 0,25/U) | 191,102449 bis 191,102450 |
| Abfall | 3000 + T ln(4U (1 − exp(−3000/T))) | 3187,953297 bis 3187,953298 |

Die Rechnung verwendet Brüche. Für exp(x) bei x = 3000/T wird die positive Reihe bis Grad 64 addiert. Vom ersten ausgelassenen Term an beträgt das Verhältnis des nächsten zum aktuellen Term höchstens x/66, also begrenzt die geometrische Reihe den Rest. Die Kehrwerte schliessen exp(−x) ein. Für y ≥ 1 und z = (y−1)/(y+1) ist ln(y) die Summe von 2 z^k/k über positive ungerade k. Nach k = 31 ist der Rest höchstens 2 z^33 / (33 (1−z²)). Die Grenzen gehen mit der jeweiligen Monotonierichtung in die Formeln ein.

## Einzelnes Halten in P

Q liest bei 4750, 5750, 6750 und 7750 ps. Im intakten Vergleichsfall liest P gleichzeitig. Im gestörten Fall liegt nur die angegebene P-Probe durch die Apertur um 4 ps später. Das Register P behält an dieser Stelle einmal den vorigen Wert. Die Abstände der Proben betragen mindestens 996 ps bei sonst nominellem Takt. Taktmeldungen, Plan und die übrigen Beobachtungen bleiben je Paar gleich.

| S in ps, einschliesslich beider Grenzen | Adresse | P vor dem Halten | P danach | Q und intaktes P |
|---|---:|---|---|---|
| 4559 bis 4562 | 24 | 1110 | 0110 | 0110 |
| 4563 bis 4566 | 27 | 0110 | 0111 | 0111 |

Im ersten Intervall steigt das Signal frühestens bei 4750,102449 und spätestens bei 4753,102450 ps. Es fällt spätestens bei 7749,953298 ps. Im zweiten Intervall steigt es frühestens bei 4754,102449 ps und fällt zwischen 7750,953297 und 7753,953298 ps. Damit liegen die kritischen Querungen jeweils streng zwischen den beiden Beobachtungszeiten. Auch eine zusätzliche Verschiebung jeder Probe um bis zu ±0,020 ps erhält die Tabelle. Alle übrigen Proben sind tief. Es braucht weder Gleichheit mit der Schwelle noch einen zweiten Fehler. Der Haltefehler kann eine Eins unterdrücken oder um eine Position verlängern.

Die Intervallrechnung deckt kontinuierliche START-Bereiche für die **Register** ab. Zusätzlich untersucht die diskrete Suche 101 Anfänge von 4500 bis 4600 ps, vier Adressen und neun ganzzahlige P-Verschiebungen von −4 bis +4 ps. In 20 von 3636 Konstruktionen ändert ein einzelnes Halten den Wert von P und ergibt genau Q. Diese Anzahl ist keine Ausfallrate. SW83 verwendet als Vertreter 4560 und 4564 ps und prüft auch die anderen Felder und den Leser.

## Zusatzlast und gemeinsame Fehler

Für einen isolierten Sprung aus dem eingependelten Zustand liegt die Zeit bis zur halben Höhe bei RC ln(2). SW81 erlaubt RC von 0 bis 3 ps. Nach Abzug von 1 ps liegt die Restlaufzeit zwischen −1 und +1,079442 ps. Das Vorzeichen kehrt sich bei Umrechnung einer Signalverzögerung in eine effektive Abtastverschiebung um.

Ein konkreter Fall mit positiver Last ist 25 Ω und 58 fF je Ausgang, also RC = 1,45 ps. Für den betrachteten Einzelpuls beträgt die Hochdauer am Komparator mehr als 2000 solcher Zeitkonstanten. Der relative Rest zum Endwert vor dem Abfall liegt unter exp(−2000) < 10⁻¹⁸. Setzt man den relativen Spitzenwert h in RC ln(2h) ein, liegen beide kompensierten Flankenverzögerungen zwischen 0,005063 und 0,005064 ps. Sie passen in den oben geprüften Spielraum. Die zusätzliche Last kann also positiv sein, ohne den Befund zu beseitigen. Bei beliebig kurzen Tiefphasen kann die Ausgangsstufe unvollständig entladen. Aus der Sprungrechnung folgt deshalb keine allgemeine ±2-ps-Garantie für alle Datenfolgen. Rückwirkungsfreiheit bleibt eine Annahme.

Bei gleichem Abtastzeitpunkt und eindeutigem Komparatorwert bewirkt ein einzelnes bitänderndes Halten eine Differenz. Gleichzeitiges Halten beider Register kann dagegen selbst bei Gleichlauf unentdeckt bleiben. Für S = 5000 ps und Adresse 25 wird in beiden Registern aus 0111 die Folge 0011. Diese gemeinsame Störung ist eine separate Kontrolle. Die beiden Einzelbeispiele oben brauchen sie nicht. Ein gemeinsamer Taktanteil hebt sich im relativen Versatz auf. Nach dem gemeinsamen Abgriff können die beiden Wege um bis zu 2 × (2 + 3 + 4 + 2) = 22 ps auseinanderliegen. Die Beispiele benötigen davon 4 ps.

Reproduktion unter Python 3.12.16 ohne Zufall und ohne Fremdpakete im Studienordner mit `python3 -IBS kritik84.py | cmp - kritik84.json`. Die Erwartung ist Bytegleichheit.
