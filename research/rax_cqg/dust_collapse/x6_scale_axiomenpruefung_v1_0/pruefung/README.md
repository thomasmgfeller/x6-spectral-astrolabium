# X6-SCALE · Prüfung des vorgelegten Axiomensystems

Interne wissenschaftliche Begutachtung vom 19. Dezember 2026. Die beiden Berichtsfassungen enthalten den vollständigen Befund und die analytischen Argumente. Die Rechenkontrollen decken nur die ausdrücklich aufgeführten endlichen Rechnungen ab. Ein erfolgreicher Prüflauf bestätigt keine der beanstandeten physikalischen Schlussfolgerungen.

## Lesen

Die HTML-Fassung verwendet natives MathML und enthält keine externen Skripte. Die PDF-Fassung umfasst 14 Seiten. Der Paarbeweis steht auf Seite 4. Markdown und die mit XeLaTeX gesetzte Satzquelle sind zusätzlich beigefügt. Die Satzquelle nutzt Latin Modern Roman, Latin Modern Math und Lato.

## Offline nachrechnen

Das Paket vollständig entpacken und im Verzeichnis mit verify.py starten. Geprüft wurde Python 3.12.16 mit Standardbibliothek. Kein Netzwerk, keine GPU, keine Zugangsdaten.

    python3 -IBS verify.py

Dieses Programm liest die Daten direkt aus den drei Archivdateien in originale. Die vierte, das S1-Paket, liegt unverändert im S2-Paket. Der Standardlauf importiert keinen Programmcode aus den Originalarchiven. Er vergleicht die SHA-256-Prüfsummen und prüft folgende Rechnungen.

* Transitive Hülle der Hasse-Daten gegen die archivierten strikten Relationen, Intervallsummen, Quellenzeilen, markenerhaltende Konfliktzeugen und Symmetrie.
* Die 96 Maskenentscheidungen über rekursive Multimengen von Elternsignaturen mit den archivierten Sollwerten. Die Ursprungsrollen selbst werden als Daten verwendet. Die negative Hälfte des Nachweises beruht auf den expliziten Isomorphismen.
* Rationale Schranke für beide Quellzeilen in den 22 Fällen unter den im Bericht genannten Annahmen. Die analytische Abschätzung der Ableitung steht im Bericht. Die Tests der Tanh-Identität verwenden zusätzliche Dezimalstichproben.
* Endliche Gegenproben zur Multiplikatorbedingung und zur lokalen Mehrheit. Die 5’184 Proben betreffen alle Teilmengen der sechs vorwärts gerichteten Kanten auf vier geordnet nummerierten Punkten mit allen 81 ternären Feldbelegungen bei Einheitsgewichten.
* Kettenquotienten, Zweischichtenbeispiele, I3-Stichproben, kosmologisches Zahlenbeispiel, Kopplung bei 10 hoch 30 und Amplitudenidentität.

Der Zusatzlauf führt die Originalprogramme der mitgelieferten Projektarchive in temporären Verzeichnissen aus. S2 prüft dabei auch S1 und Autonomie 7. Er meldet den Vergleich der Konsolenausgabe mit der archivierten Ausgabe getrennt vom Rückgabecode der Programme.

    python3 -IBS verify.py --originale

Die Laufprotokolle befinden sich in protokolle. Das Paket lässt sich im entpackten Hauptverzeichnis mittels sha256sum kontrollieren.

    sha256sum -c SHA256SUMS

## Herkunft und Grenzen

Die Prüfbasis entspricht den in der Begutachtung verwendeten Projektständen S1–S4. Die Archive enthalten ihre ursprünglichen Lizenz- und Herkunftsangaben. Sechs Schlüsseldateien wurden zusätzlich mit dem GitHub-Stand 10bfbc2b408421bafc8ce65fbf148ce514eff1ae verglichen. Die Git-Objektkennungen stehen in Gitvergleich.json. Die erneute Programmausführung ist projektintern. Es liegt weder eine unabhängige Messung noch ein Beweis in einem interaktiven Theorembeweiser vor. Der eigens abgeleitete Ausschluss gilt nur für die im Bericht beschriebene isolierte Änderung an der stationären S1-Wirkung.
