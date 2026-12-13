# Dichte und Materialkanal im selben N23-Radiusvergleich

Schritt 2 der Prüfung der sechs Forschungsprioritäten, 2. Dezember 2026. In einer kontrollierten Poisson-Erweiterung desselben flachen N23-Beispiels wurden die Halbuhr-Radien 1024 und 2048 verglichen. Jede Realisation speist zwei Leser. Beide erhalten die identische Ordnung und die 23 alten Seitenmarken. Der erweiterte Leser erhält zusätzlich eine vollständige Innen-/Aussenmeldung für jedes neue Ereignis. 36 856 unabhängige Punktkonfigurationen lieferten insgesamt 1 623 291 zusätzliche Ereignisse. Es wurden keine Beobachtungen am physischen Staubball erhoben.

| Erwartete zusätzliche Ereignisse μ | Paare mit verändertem Bit | Richtiger erzwungener Punktentscheid | Nur der richtige Radius in der 95-%-Kandidatenmenge | Überdeckung für R=1024 / R=2048 |
|---:|---:|---:|---:|---:|
| 4 | 1273/2048 | 70,85 % | 12,04 % | 96,48 % / 100,00 % |
| 12 | 1940/2048 | 81,76 % | 45,78 % | 98,05 % / 95,61 % |
| 32 | 2048/2048 | 93,36 % | 89,36 % | 96,09 % / 96,24 % |
| 128 | 2048/2048 | 99,80 % | 99,80 % | 99,95 % / 99,66 % |

Die Paarspalte benutzt je Stufe 2048 gekoppelte Paare. Die letzten drei Spalten beruhen auf anderen Läufen mit je 2048 unabhängigen Fällen pro wahrem Radius. Für die beiden mittleren Spalten werden die Radien gleich gewichtet. „Überdeckung“ zählt auch eine Meldung beider Kandidaten. Bei μ=12 blieben beide in 2091 von 4096 Einzelfällen zulässig. Bei μ=128 wurden 4088 von 4096 richtig entschieden. Ein Fehler entfiel auf R=1024 und sieben auf R=2048. Die exakten zweiseitigen 95-%-Monte-Carlo-Intervalle für die Fehlerhäufigkeit betragen dabei etwa 0,0012–0,272 % bzw. 0,138–0,703 %. Ergebnisse.json enthält Zähler, Nenner und Intervalle je Stufe und Radius.

## Was mehr Dichte hier leisten kann

Die alten archivierten Seitenbits und alle fixierten alten Daten stimmen für beide Radien überein. Beim unmarkierten homogenen Poissonprozess im gleichen Fenster hängen auch die neuen Ereignisorte und ihre zeitartigen Relationen zu anderen Ereignissen ausschliesslich von den gemeinsamen Raumzeitpunkten ab. Im Paar ist daher das ganze unmarkierte Register identisch. Für eine einzelne Realisation haben diese Daten bei beiden Hypothesen dasselbe Gesetz. Bei gleichen Priorwahrscheinlichkeiten hat jede erzwungene Entscheidung aus diesem alten Kanal im Mittel 50 % Fehler. Sie kann immer beide Kandidaten angeben und erreicht dann triviale 100 % Überdeckung. Dieses Argument gilt bei jeder Dichte unter der hier festgelegten passiven Probenahme. Radiusabhängige Ereignisentstehung wäre ein anderes Modell.

Die neuen idealen Seitenmeldungen haben unterschiedliche Häufigkeiten in beiden Welten. Eine binäre Klassifikation wird dadurch möglich. Die simulierte Apparatur erfasst auch die Aussenmeldungen vollständig, gibt jeder Probe eine eindeutige ID und erlaubt eine spätere Sammlung. Fehlende Seitenmeldungen gelten beim erweiterten Leser als ungültiges Register. Bei null neuen Ereignissen enthält die Kandidatenmenge beide Radien. Unbekannte Ausfälle, falsche Materialbits, andere Präparationen und ein unbekannter kontinuierlicher Radius sind mit diesem Lauf nicht kalibriert.

## Was vorbereitet und was dem Leser gegeben wurde

Die Kontrollschale hat Zentrum (0,0,−R) und Radius R−(t−1/2)/8. Aus PR #423 dient der schwere Zeuge mit unverändertem Seitenbit und Sondenbahn 17 als festes Archiv. Ereignis 22 wird am Mittelpunkt seiner Zeitbox entlang der dokumentierten Bahn berechnet. Die verwendeten Uhrenmittelpunkte bilden eine numerische Kontrollkonfiguration innerhalb der archivierten Intervalle. Damit wird keine weitere stationäre Lösung am Mittelpunkt behauptet. Der Generator reproduziert alle 161 Archivrelationen und die 23 Seitenbits. Alte Bits sind wie in #423 als Aussenbits codiert, neue Meldungen explizit als Innenbits. Die sonstigen unveränderten Altgrössen wären für beide Hypothesen identisch; insbesondere wird kein früheres Gewichts- oder Dichtemass neu geschätzt.

Das räumlich begrenzte Laborfenster wird vor dem Lauf eigens relativ zur gemeinsamen Tangentialebene ausgerichtet. Die Querausdehnung 64 und die Tiefe 1 sind in Modell-Längeneinheiten vorgegeben. Die Dauer beträgt 1/16. Es handelt sich um zusätzliche Apparatur ausserhalb des ursprünglichen Ereignisbestands. Die Proben erhalten einen lokalen Materialmarker, dessen Ereignisrate über beide Medien hinweg gleich vorausgesetzt wird. Jeder neue Bericht kann einen idealen zentralen Empfänger zur Laborkoordinatenzeit 66 erreichen. Die Erreichbarkeit wird für jede simulierte Probe geprüft. Ein realer Übertragungskanal oder eine intrinsisch abgeleitete Staubuhr wurde dadurch nicht nachgewiesen.

Die beiden Leser erhalten jeweils neue IDs, die gerichteten zeitartigen Relationen und die unveränderlichen alten Seitenbits. Für den erweiterten Leser kommen neue Seitenmeldungen hinzu. Seine Statistik verwendet nur die Anzahl N neuer Proben und die Anzahl K der Innenmeldungen. Die Referenzhäufigkeiten werden aus eigenen beschrifteten Trainingswelten gelernt. Ort, Zeit, Kugelzentrum, wahre Radiusklasse und Paarpartner gehören nicht zur Leser-Eingabe. Keine Raumzeitkoordinaten sind in den vier veröffentlichten Beispielregistern enthalten. Im vollständigen Zählregister bezeichnen Welt, Rolle, μ und Lauf die Auswerteschichten. Sie dienen der Zuordnung durch den Versuchsleiter. Das Feld K_partner wird nur zur nachträglichen Paarkontrolle verwendet.

## Genauigkeit, Kontrollen und Gültigkeitsbereich

Im kurzen und räumlich breiten Fenster gab es über alle Realisationen 2246 zeitartige Beziehungen zwischen alten und neuen Ereignissen und keine zwischen zwei neuen Ereignissen. Eine separate deterministische Positivkontrolle mit drei zeitartig aufeinanderfolgenden neuen Ereignissen prüft den Zweig des Ordnungscodes. 112 Simulationsordnungen wurden mit einer vollständigen quadratischen Paarprüfung verglichen. Die stabile lokale Seitenformel und die direkte Kugelabstandsformel wurden für jede simulierte Probe in beiden Hypothesen verglichen. Die Vorwärtsrechnung benutzt Gleitkommazahlen. Der Vergleich erfasst keine unbekannten Fehler realer Geräte. Die vier exakten p-Werte lagen zwischen 0,3245 und 1 und damit über der Bonferroni-Schwelle 0,0025.

Die 95-%-Kandidatenmenge ist klassenweise per getrenntem Kalibriersatz abgesichert. Ihr Überdeckungsversprechen ist marginal über neue austauschbare Kalibrier- und Testziehungen unter gleicher Präparation. Die veröffentlichte Abdeckung eines festen Testsatzes ist ein eigener Messwert. Ein eindeutiger richtiger Kandidat ist strenger als Überdeckung. Die 95-%-Kandidatenmenge betrifft genau die vorgegebenen Radien. Ein Intervall von [1024,2048] kann hier für Unentschiedenheit stehen. Auch ein Singleton liefert keine 5-%-Garantie für dazwischenliegende Radien.

Die analytische Nachrechnung der Einzelweltfehler und der deterministische positive Neu-Neu-Ordnungstest wurden ergänzend aufgenommen. Sie verändern weder Messfenster noch trainierte Schwelle noch Kalibrier- oder Testfälle. Der SHA-256-Wert des vor der ersten Auswertung lokal festgehaltenen Prüfvertrags steht in pruefen.py.

## Reproduktion

Python 3.11+ mit NumPy und SciPy. Der Referenzlauf nutzte NumPy 2.3.5 und SciPy 1.17.0. Für die dokumentierte bytegenaue Nachrechnung sind die Referenzversionen massgebend. Der ausgepackte Kurzbericht und alle Eingaben sind enthalten.

```sh
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python3 -B pruefen.py
python3 -B auswerten.py Zaehlregister.csv > zweite-auslese.json
cmp Ergebnisse.json zweite-auslese.json
python3 -B gegenrechnung.py Ergebnisse.json > zweite-kontrolle.json
cmp Fehlerkontrolle.json zweite-kontrolle.json
```

Herleitung.md gibt Volumenrechnung, Klassifikationsregel und Überdeckungsargument an. Registerbeispiele.json enthält je Dichte den vollständigen ersten Paarbefund. Das Zählregister enthält sämtliche für die vorab festgelegte Statistik erforderlichen Zählwerte. Die vollen Einzelordnungen lassen sich aus Seeds und Generator reproduzieren. quellen/PR423.zip ist das unveränderte Offline-Archiv mit Herkunft und Lizenzhinweisen. Das Archiv stammt aus dem Repository am [publizierten Stand von Schritt 1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c1f207ff55c87965ee5bad5b39df1a9de0cd16ba/research/rax_cqg/dust_collapse); die [Radiusfamilie wurde in PR #423 veröffentlicht](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/423).

P3 bleibt auf HOLD. Acht physische Pilotradien und 60 P3-Prüfpunkte stehen auf NOT_RUN.
