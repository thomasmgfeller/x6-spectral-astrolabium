# SW14 · Angriffe auf die Rohdaten und Grenzen der Erkennung

**Ergebnis für [M](Pruefplan.md).** Keine der geprüften Änderungen erzeugte einen akzeptierten veränderten Datensatz. Der Vergleich schützt die Zuordnung ab dem vertrauenswürdigen digitalen Abgriff. Ob dieser Abgriff das physikalische Signal vollständig abbildet, bleibt offen.

## Nachweis für beliebige Änderungen in M

Sei R das Sollregister aus dem extern vorgegebenen Lauf und der festen Länge. Eine vollständige Eingabe W enthält je START das Abbruchbit und 8 × 4 Belegungsbits. Sei T(W) die Tabelle aller unveränderten Rohbits mit IDs, Zeiten und Status. Ein leerer Versuch hat eine eigene Zeile.

1. Leser A speichert die vier Portbits je Takt. Leser B transponiert dieselben Kontakte zu acht Bits je Port. Die Rückabbildung von B liest für Kontakt p im Takt k genau Bit k des Portworts p. Das ist eine Permutation aller 32 Positionen. Beide Codes sind kanonisch, denn Kopf, Länge, Lauf, ID und Startzeit stehen fest, ungenutzte Bits müssen null sein. Abbruchbit und Kontakte werden vollständig verglichen, selbst wenn sich die Statusklasse durch eine Änderung nicht verschiebt.
2. Vor Verwahrung stimmt mindestens einer der beiden Leser mit W überein. Gibt es eine Abweichung vom festen R, eine Lücke, eine unzulässige Kodierung oder einen Unterschied zwischen den dekodierten vollständigen Zeilen, sperrt `close` den Lauf. Bei Annahme muss die Rekonstruktion mit dem unveränderten Leser übereinstimmen. Die eindeutige Prioritätsregel aus SW11 fixiert dann auch den Status. Der Beweis verlangt keine Verteilungsannahme über die Fehler.
3. Nach Verwahrung muss das Tripel aller Exporte bytegleich zu den unabhängig gehaltenen Originalen sein. `audit` rekonstruiert die Tabelle aus diesen Originalen neu und verlangt Gleichheit mit dem vorgelegten Ergebnis. Eine neue lokale Prüfsumme ändert die Originale nicht. Unter einem unveränderlichen Schlüssel und bei ausschliesslicher Verwendung der geprüften Daten ist die Auswertungsfunktion auf derselben Eingabe identisch. Eine vorher negative Entscheidung kann so in M nicht durch Verfälschung positiv werden.

Die Programme setzen die extern festgelegte Zeitfolge und die ehrliche Verwahrung voraus. Die Tatsache, dass ein Aufrufer der Modellfunktion die Originalbytes als Argument übergibt, ist selbst kein Vertrauensbeleg. Eine echte Installation bräuchte eine organisatorisch und technisch unabhängige Übergabe dieser Daten und müsste sämtliche Wiederholungen erfassen. Wer nur erfolgreiche Läufe vorlegt, kann auch bei unveränderlichen Einzeldateien selektieren.

## Ausgeführte Gegenproben

`python3 -IBS angriffe.py` prüft eine kurze Folge mit den Ergebnissen Plus, Minus, leer, Doppel, ausserhalb des Fensters, Abbruch und Plus am anderen Kontrollport. Die folgende Tabelle zählt Prüfaufrufe, keine unabhängigen Stichproben. Einzelfehler werden an jeder Bitposition der jeweiligen Datei erzeugt.

| Geänderte Daten | Vor Verwahrung gesperrt | Nach Verwahrung gesperrt |
|---|---:|---:|
| Register | 576 | 576 |
| Rohstrom A | 1080 | 1080 |
| Rohstrom B | 880 | 880 |
| Ergebnistabelle | entfällt | 2024 |
| Gesamt | 2536 | 4560 |

Hinzu kommen 28 benannte Strukturtests je vor und nach Verwahrung. Darunter sind Ausfall eines Lesers, fehlendes Register, Löschung, Wiederholung, Umordnung, ID- und Zeitverschiebung, anderer Lauf, andere Konfiguration, vertauschte Zuordnung, Kontroll- und Zielfehler, Verschieben innerhalb und aus dem Fenster sowie vorgetäuschter Verlust, Abbruch und Doppelereignis. Die Einzelbit- und Strukturtests können denselben Fehler treffen. Der allgemeine Nachweis beruht auf dem Vergleich vollständiger Datensätze.

## Gegenbeispiel ausserhalb M

Im zweiten START wird das einzige belegte Bit gelöscht. Ein ehrlicher leerer START, ein bereits vor der Aufteilung unterdrückter Impuls und zwei vor der Verwahrung konsistent ersetzte Spuren erzeugen dasselbe Register und dieselben beiden Rohströme. Die dadurch geänderte Tabelle trägt nun `loss` statt `-`. Der Test nimmt diese alternative Eingabe als in sich stimmig an. Keine Funktion der beobachteten Bytes kann die drei Ursachen unterscheiden. Auch zwei Impulse am selben Port im selben Belegungsbit sind vom einzelnen Impuls ununterscheidbar.

Für den gemeinsamen Ersatz **nach** Verwahrung verwendet der Test dieselbe alternative Tabelle und beide geänderten Spuren. Er bildet alle Prüfsummen neu. Bei unveränderten externen Originalen wird der Ersatz abgewiesen. Die JSON-Listen der SHA-256-Werte folgen der Reihenfolge Register, A, B, Tabelle. Keine dieser Prüfungen bescheinigt physische Unabhängigkeit der Erfassungspfade.
