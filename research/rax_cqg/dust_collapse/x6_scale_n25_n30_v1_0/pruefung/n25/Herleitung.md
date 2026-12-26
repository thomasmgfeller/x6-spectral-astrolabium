# N25 · Kann ein Träger die eigene Portion gezielt weiterleiten?

**Bei Kenntnis der gemeinsamen Elternschaft genügt eine einzige vorab festgelegte Regel für alle vollständig paarbaren Fälle.** Jeder so verfolgten Probe bleibt ihr ganzer Anteil erhalten. Die gleiche lokale Situation kommt auch dort vor, wo der Rand abbricht. Die vorhandene stationäre Wirkung legt diese Weiterleitung nicht fest.

[Plan](Plan.md) · [Rechnung](test.py) · [Protokoll](Lauf.txt) · [Vorprüfung](../vorpruefung/Plan.md) · [getrennte Gegenprobe](../gegenprobe/Herleitung.md)

## 1 · Was aus der Wirkung folgt

In [S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md) hängt der Staubterm über −Σⱼ wⱼ Fⱼ/2 von den Gewichten ab. Die Zeitableitungen enthalten die Beiträge cᵢⱼ wⱼ (tⱼ−tᵢ) mit beiden möglichen Vorzeichen. Ein Gewicht ist die über ein Vierervolumen integrierte Wirkungsdichte in Einheiten von S*. [N2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/pruefung/n2/Herleitung.md) prüft zwei direkte Identifikationen am stationären Referenzpaar. Für die Reaktionen misslingen beide Vorzeichen einer nichtnegativen Flussdeutung unter den dortigen Randbedingungen. Für einen erhaltenen Durchsatz aus einer Quelle verletzt bereits die Antikette aus 3 und 16 die obere Schranke w₀.

Ein zusätzlicher Kern K für eine markierte Probe kommt in S1 nicht vor. Ersetzt man bei festem C, t, w, π einen ungekoppelten K durch einen anderen, bleiben die Wirkung und alle ursprünglichen Variationen identisch. Auch die Bedingung der Erhaltung unterscheidet die unten geprüften Kerne nicht. Eine Ableitung würde eine begründete Identifikation mit vorhandenen Feldern oder eine zusätzliche Kopplung verlangen. Ein allgemeiner Ausschluss jeder denkbaren Feldkonstruktion folgt daraus nicht. Die folgenden Ordnungen sind die Wachstumstests aus N15, keine ausgewiesenen stationären S1-Lösungen.

## 2 · Welche Daten einen Ausgang unterscheiden

Aus einem Kreis mit m−d Orten und einem angehängten Weg der Länge d entsteht für jede Kante ein Kind. Zwei Kinder sind benachbart, wenn sie einen direkten Elternort teilen. Wir übernehmen aus [N20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/pruefung/n20/Herleitung.md) die beiden Definitionen des Inneren. Eine Randkante verbindet innen mit aussen. Jeder erste Randträger erhält eine eigene Testportion der Grösse eins. Die Portionen werden einzeln verfolgt. Diese Präparation unterscheidet sich von der normierten Gesamtladung in N19.

Sei x das Kind der bisherigen Randkante {u,v}, mit u innen und v aussen. Für einen Partner z von x entsteht als nächstes Kind die Kante {x,z}. Genau ein direkter Elternort p ist x und z gemeinsam. Alle Partner mit demselben p bilden eine Gruppe. Aus dem Geburtsgesetz folgt

    Anzahl über u = Grad(u) − 1,    Anzahl über v = Grad(v) − 1.

Der Grund ist, dass jede weitere alte Kante an p genau einen Partner liefert. Die gerade benutzte Kante fällt weg. Für den Rand Grad ≠ 2 hat v Grad zwei. Für Grad > 2 ist auch ein Blatt möglich. Die beiden Gruppen lassen sich aus der bereits vorhandenen Schicht vor der nächsten Geburt konstruieren. Der Träger allein sieht in seiner kausalen Vergangenheit weder z noch die übrigen Kinder seiner Eltern.

**Neue Auswahl S.** Ist genau eine Gruppe einelementig, erhält deren einziger Ausgang die ganze Portion. In allen anderen Fällen gilt Gleichteilung. Die Wahl verwendet weder die Innenseite noch die künftige Randzuordnung. Sie lässt sich für jeden Träger auf der aktuellen Schicht berechnen. Zum Vergleich verwenden wir die Gleichteilung U und die Gewichtung H proportional zum Grad des Partners z aus [N19](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/pruefung/n19/Herleitung.md). Auch H nutzt zusätzliche Nachbarschaftsdaten.

## 3 · Was eine lokale Regel garantieren kann

Für den Vergleich markieren wir am betrachteten x den Herkunftselternort u. In der vollständigen Vergangenheit von x markieren wir die Wurzeln mit dem doppelten N19-Startwert (Grad−2)². Auf einem später neu angetroffenen Rand wird u zu Prüfzwecken aus der erzeugenden Randkante gesetzt. Auf jeder ab Start erfolgreich verfolgten Spur ist u tatsächlich der vorherige Träger. Die Klassifikation gewährt diese Information auch in gescheiterten Fällen. Der Auswahlalgorithmus S braucht sie nicht.

Die kanonische Darstellung nummeriert x, u und v zuerst. Für jeden Ort schreibt sie seine beiden Elternnummern ungeordnet auf, an Wurzeln die Markierung. Treffen zwei bisher ungesehene Eltern zusammen, prüft das Programm beide möglichen Nummerierungen und nimmt das lexikographische Minimum. Bereits bekannte Nummern bleiben fest. Damit werden alle Mehrfachverwendungen desselben Vorfahren erhalten. Gleiche Darstellungen liefern einen Isomorphismus durch Ablesen der Nummern. Jeder Isomorphismus erhält die Menge der so möglichen Darstellungen.

Wir vergleichen zwei Informationsstände. Bei A ist zusätzlich die Gesamtzahl der Ausgänge bekannt. Alle Permutationen der losen Anschlüsse erhalten die Beobachtung. Bei B ist jeder Anschluss einer der beiden Elterngruppen zugeordnet. Innerhalb jeder Gruppe sind alle Permutationen möglich. Dieses Modell betrachtet die Ausgänge als Anschlüsse ohne weitere individuelle Merkmale. Es behauptet keine entsprechende Symmetrie der gesamten gewachsenen Ordnung.

Ein natürlicher deterministischer Ausgang muss eine Bahn der Grösse eins sein. Jede invariante Verteilung ist innerhalb einer Bahn konstant. Eine Bahn ist sicher, wenn **alle** ihre Ausgänge in **jedem** Vorkommen der Klasse eine nächste Randkante liefern. Schon eine Fortsetzung ohne Anschluss macht jede Garantie unmöglich. Das Programm prüft diese Bedingung auch durch explizite Permutation der Gruppen und Schnitt aller erlaubten Mengen. Wir zählen lokale Entscheidungen auf den Höhen 1 bis 4, einschliesslich späterer Randträger in gescheiterten Geschichten. Die Sicherheit bezieht sich jeweils auf den nächsten Schritt im geprüften Raster.

| Inneres | Eingabe | Beobachtungen | Klassen | Mit Fixpunkt | Sichere deterministische Wahl | Sicherer stochastischer Kern |
|---|---|---:|---:|---:|---:|---:|
| Grad ≠ 2 | A | 2 560 | 11 | 4 | 0 | 0 |
| Grad ≠ 2 | B | 2 560 | 11 | 11 | 0 | 0 |
| Grad > 2 | A | 1 960 | 11 | 0 | 0 | 4 |
| Grad > 2 | B | 1 960 | 11 | 7 | 2 | 6 |

In jeder sicheren Klasse ist der sichere invariante Kern eindeutig. Die vier Fälle mit sicherem Kern ohne Fixpunkt bei Grad > 2 und B haben je zwei gleichwertige Ausgänge, beide treffen den Rand. Sie erlauben die Verteilung 1/2 und 1/2. Das stellt keine eindeutige Einzelbahn und keine globale Paarung her. In allen elf Klassen bei Grad ≠ 2 und in fünf Klassen bei Grad > 2 tritt ein leerer Zielbereich auf. Die gleiche Zahl der Klassen für A und B entsteht, weil die Gruppengrössen im Raster aus dem jeweiligen Typ erschliessbar sind. Erst B ordnet die konkreten Ausgänge zu.

**Kleinstes Beispiel im Raster.** Bei m = 12 und d = 2 ist der erste Träger vom Verzweigungspunkt zum mittleren Ort des Anhangs lokal wie der Träger vom Verzweigungspunkt zum nächsten Kreisort markiert. Beide haben ein Paar und einen Einzelanschluss. Im Anhang führt der Einzelanschluss zum Kind der Blattkante. Dieses hat Grad eins. Beim Kriterium Grad ≠ 2 liegen beide Enden der neuen Verbindung innen. Die anderen beiden Partner liegen ebenfalls innen. Auf der Kreisseite hat der einzelne Partner Grad zwei und die Verbindung bleibt am Rand. Die lokale Markierung und Gruppierung stimmen überein, die Möglichkeit einer Randfortsetzung wechselt.

## 4 · Vollständige Folgen und Ausfälle

Für m in {12, 24, 48, 96} und 0 ≤ d ≤ m−4 ergeben sich 164 Defekte und vier leere Kreise. Aus sechs Schnitten folgen fünf geometrische Paarungen. Nur die ersten fünf Schnitte haben bereits geborene Träger, daher gibt es vier messbare Weiterleitungen. Wir prüfen sämtliche Bijektionen. Eine erfolgreiche Paarung hat in diesem Raster pro altem Träger genau eine Option. Die vier Kreise enthalten keine Randprobe.

| Inneres | Erste vier Paarungen gelingen | Alle fünf gelingen | Mindestens eine der fünf fehlt | Einzelspuren bei fünf Erfolgen |
|---|---:|---:|---:|---:|
| Grad ≠ 2 | 136 | 129 | 35 | 516 |
| Grad > 2 | 140 | 132 | 32 | 396 |

Die Regel S trifft auf jeder über die ersten vier Paarungen verfolgbaren Spur alle vier Ziele. Dabei liegt der Partner jeweils in der Gruppe des anderen Elternorts v. Der alte Träger x wird zum Herkunftselternort des nächsten Trägers. Auf diesen Spuren lässt sich also vorab die Richtung «über den jeweils anderen Elternort» festlegen. Eine Umsetzung am neu geborenen Kind bräuchte ein erkennbares gemeinsames Elternmerkmal und eine Garantie für genau einen solchen Abnehmer. Bei allen lokalen Beobachtungen zusammen hat diese Richtung 2 560 bzw. 1 944 Mal genau einen Abnehmer. Bei Grad > 2 ist sie 16 Mal leer. Der eindeutige Abnehmer trifft 2 488 bzw. 1 904 Mal den Rand. Die Gleichteilungsreserve von S hält in den zusätzlichen 16 Beobachtungen beide Teile auf dem Rand.

| Durchgehend auf der zugeordneten Spur nach vier Schritten, nur bei fünf Paarungen | U | H | S |
|---|---:|---:|---:|
| Grad ≠ 2, 129 Blattspuren | 1 | 1 | 1 |
| Grad ≠ 2, 387 weitere Spuren | 1/81 | 1/840 | 1 |
| Grad > 2, 396 Spuren | 1/81 | 1/840 | 1 |

Die Zahlen sind Produkte der vier Einzelanteile. Abgewanderte Anteile verbleiben im Netz. Eine spätere Rückkehr zählt nicht als durchgehender Verbleib. Die letzten sieben bzw. acht Ausfälle erst bei der fünften Paarung zeigen, warum die erste Tabelle getrennt nötig ist. Die günstige Teilmenge kann ein Träger nicht vorab aus seiner lokalen Beobachtung auswählen.

## 5 · Bilanz und Kosten

Jede Zeile der drei Kerne summiert sich zu eins. Mit J(x,y) = q(x) K(x,y) folgt die lokale Bilanz bei Addition aller Eingänge und der expliziten Anfangsportion. Der letzte Träger gibt sein Guthaben als Terminalausgang ab. Summation über ein beliebiges Ordnungsideal kürzt alle inneren Ströme. Daher ist auf jedem solchen Schnitt genau die bereits eingesetzte Menge erfasst. Zusätzlich prüft das Programm die Front direkt entlang einer topologischen Reihenfolge, auch bei Mischung der Schichten. Es zählt nur Schritte an positiv belegten Orten. Die 648 bzw. 492 Einzelproben der beiden Lesarten liefern zusammen 295 088 Schnittprüfungen mit Wiederholungen. Alle 3 420 Gegenproben mit einem entfernten positiven Strom werden erkannt. Eine injektive Umbenennung mit umgekehrter Eingabereihenfolge reproduziert die Zuordnungen, lokalen Klassen und Randentscheidungen.

Bei drei ungegliederten Ausgängen verlangt die externe Benennung eines beliebigen von drei Zielen mindestens drei unterscheidbare Nachrichten, also zwei Bit bei binärer Festlänge. Für den eingeschränkten Vergleich von zwei schon identifizierten Elternrichtungen reicht ein binäres Merkmal. Diese Zählungen setzen einen gemeinsam bekannten Bezug voraus. Ein blosses Bit ohne Bezug zu einem Ausgang bricht dessen Symmetrie nicht. Bei bereits verfügbarer Gruppierung braucht S keine zusätzliche Zieldurchsage. Die physische Bereitstellung der Anschlussdaten, Übertragung, Schaltarbeit und Rückwirkung sind offen. Die Zahl der Bits bestimmt keine mechanische Energie.

**Entscheidung.** S löst die bedingte Weiterleitung in der bekannten Schicht. Eine universelle Garantie aus der markierten Vergangenheit und eine Herleitung aus der Wirkung fehlen. Der Befund ist eine interne kombinatorische Prüfung. P3 bleibt auf HOLD.

Im entpackten Paket reproduziert `python3 -IBS n25/test.py` die Ausgabe. Im [Protokoll](Lauf.txt) bezeichnet k = 0 den Rand Grad ≠ 2 und k = 1 den Rand Grad > 2. Die fünf Ziffern stehen für vorhandene Paarungen. Die Ausdrücke Anteil × Häufigkeit beziehen sich auf vier tatsächlich geborene Übergänge. Die Klassenzeilen kodieren die Vergangenheit, Gruppengrössen und Trefferzahlen, getrennt nach vollständiger Paarbarkeit. Modus 0 bezeichnet A und Modus 1 bezeichnet B.
