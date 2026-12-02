# Vier mitgeführte Materialmarken mit fehlerbehafteter Radarvermessung

**Schritt 1 nach PR #429 · 2. Dezember 2026.** Ein endliches Modell mit vier identifizierten, mitbewegten Marken liefert jetzt die Daten für die Kappenprüfung. Sechs Paare werden an zwei Sendeepochen per Lichtlaufzeit vermessen. Alle vier Auslösungen und der Abschluss jedes Empfangsfensters erreichen denselben späteren Sammler. Die geprüfte Kappe umfasst p = 0,6404996091208457 des Raumwinkels. Aus dem Register lässt sich unter den unten angegebenen Bedingungen entscheiden, ob diese einzelne ideale Kappe oder volle Sicht vorliegt.

## Was bei Messunsicherheit gelingt

Drei Anordnungen (regulär, Verzerrungsparameter 1/20 und 1/10 nach PR #429) wurden je auf einer ruhenden und einer schrumpfenden runden Schale aufgebaut. Pro Anordnung und Bewegung gab es volle Sicht und drei verschiedene Kappenorientierungen. Die Geometrievermessung erfolgt über einen eigenen beidseitig funktionsfähigen Radarkanal; die spätere Maske wirkt im Nutzkanal.

| Taktbreite der Umlaufzeit | Getrennte primäre Kontrollfälle | Zusatzkontrolle mit stärkerer Verzerrung 1/5 |
|---|---:|---|
| 1/1 048 576 | 24 von 24 | In beiden Bewegungsfällen kann eine Kappe alle vier Marken enthalten. |
| 1/4 096 | 24 von 24 | In beiden Bewegungsfällen kann eine Kappe alle vier Marken enthalten. |
| 4 | Bei allen sechs primären Geometrien bleibt das Geometriezertifikat offen. Ein bestätigter Nichttreffer schliesst volle Sicht weiterhin aus. | In beiden Bewegungsfällen bleibt die Geometrie offen. |

Das sind deterministische Versuche mit sechs Geometrie-/Bewegungskombinationen und vier Maskenbedingungen. Die 24 Fälle einer Zeile sind keine unabhängige Zufallsstichprobe. Jeder positive Geometrienachweis gilt für *alle* zusammen mit den zwölf Taktmeldungen vereinbaren Konfigurationen im Kontrollmodell. Keine Auswertung verwendet den eingesetzten Radius, die Ortskoordinaten, die Kontraktionsgeschwindigkeit oder die Maskenachse als Messdaten. Form und Gültigkeitsbereich des Bewegungsgesetzes sowie die Identität der vier materiellen Weltlinien sind vorausgesetzt.

Für die stärker der Schwelle angenäherte positive Geometrie (1/10, schrumpfend) ergibt der Leser am Takt 1/4 096 die Einschliessung **0,08214836 ≤ k² ≤ 0,08504966** (nach aussen gerundet). Die erforderliche Schwelle (2p−1)² beträgt etwa 0,07896056. k ist der zentrierte Innenradius des Tetraeders geteilt durch seinen Umradius. Auch die gemeinsamen Zeit- und Sehnenunsicherheiten lassen genügend Abstand zur Schwelle. Die genaue Berechnung verwendet rationale Intervallenden.

## Ein tatsächlicher Fall unentscheidbarer Messungen

Auf dem groben Raster liefert eine reguläre ruhende Schale unter Vollsicht exakt dieselben anonymisierten zwölf Radarzeitintervalle und dieselben vier abgeschlossenen Trefferregister wie die gezielt orientierte Einzelkappe beim verzerrten ruhenden Tetraeder mit Parameter 1/5. Sämtliche beobachteten Felder der Fälle 009 und 075 in Meldungen.json sind bytegleich, wenn sie einzeln mit derselben JSON-Kodierung ausgegeben werden. Die wahren Formen haben k² = 1/9 und 2/33. Damit belegt dieses Paar eine echte Mehrdeutigkeit der Daten. Bei den zwei feineren Auflösungen kann der Leser beide Geometrien unterscheiden. Bei der stärkeren Verzerrung bleiben vier Treffer mit beiden Sichtmodellen vereinbar.

## Register und kausales Modell

Die vier geraden zeitartigen Weltlinien auf der runden Kontrollschale behalten ihre Richtungen. Ein Lichtblitz aus dem Zentrum setzt den gemeinsamen Nulltakt. Die sechs Sender-Spiegel-Paare werden zu den Bordzeiten 0 und 2 aktiviert. Die vier materialgebundenen Nutzpulse werden bei 10 lokal ausgelöst. Acht aufeinanderfolgende Abtastfenster decken (10, 11] ab. Im idealen lokalen Kanal fällt eine sichtbare Antwort in das erste Fenster. Die leeren Fenster werden mitgeschrieben. Je Marke werden Auslösung und Abschluss unabhängig vom Treffer über einen zuverlässigen Meldekanal weitergegeben. Ein ausgebliebener oder lückenhafter Abschluss ist unbekannt. Die Geräte verbuchen einen Nichttreffer erst nach bestätigter Auslösung und acht vollständigen Fenstern ohne Antwort. Die Zuverlässigkeit der Hardware ist eine Modellvoraussetzung. Ein unerkannter gemeinsamer Defekt kann einen echten Nichttreffer vortäuschen.

Die gespeicherte Kontrollordnung umfasst 50 Ereignisse, nämlich 12 ausgewiesene Uhren- bzw. Protokollereignisse je Weltlinie sowie Synchronisationsblitz und gemeinsame Sammlung. Die Lichtlaufzeiten von Hinweg, Reflexion und Rückweg der separaten Radarpulse werden als zusätzliche Kanalbelege berechnet; die einzelnen Reflexionen sind in dieser 50-Ereignis-Projektion nicht als Knoten gespeichert. Der Generator löst die Lichtkegelgleichungen für bewegte Endpunkte in 3+1 Dimensionen. Er prüft für jeden Auslöse- und Abschlussbericht, dass der direkte Lichtweg vor dem Sammlertermin im Zentrum endet. Die Leser-Eingabe enthält nur die benannten Rollen, Uhren, Kanäle und Meldungen. Die zugehörigen eingebetteten Abläufe können im Nachgang mit dem Generator kontrolliert werden.

Die Gegenprüfung umfasst alle 24 Umbenennungen an einer verzerrten schrumpfenden Kontrolle, eine Verdreifachung der Zeiteinheit, drei Ausfälle beim einzigen Nichttreffer, vier Nullmeldungen trotz gesichertem Innenzentrum und 13 ungültige Eingaben. Die vier vollständig bestätigten Nullmeldungen widersprechen beiden zugelassenen Modellen bei zertifizierter Tetraedergeometrie. Das Register klassifiziert allgemein geformte oder zeitlich driftende Masken nicht.

## Anschluss an das alte Fenster und an P3

Das unveränderte Offline-Paket zu PR #429 wird nachgerechnet. Bei N23 fehlt ein späterer alter Sammler beider früher Fensterereignisse. Die sechs N35-Nahkontaktkontrollen besitzen spätere Sammelorte; ihre Kontakte belegen jeweils nur einen sehr kleinen Richtungsbereich. Unsere vier neuen Weltlinien, der Synchronisationsblitz und der unabhängige Radarkanal sind zusätzlich präparierte Apparatur in einem separaten flachen Kontrollmodell. Die Austauschbarkeit der Uhren mit der physischen Staubuhr wurde nicht nachgewiesen.

Eine ergänzende analytische Gegenprüfung wendet die nötige Laufzeit auf die konkreten flachen Radiusfamilien aus PR #423 an. Für R=1024 bzw. 2048 bei der Halbuhr und Schrumpfrate 1/8 müsste wenigstens eine der sechs Umlaufzeiten in der Laborkoordinate mehr als 3 278 bzw. 6 556 betragen, wenn die ganze Kalibrierung bis 17/32 abgeschlossen sein soll. Vom ersten alten Ereignis bis zu diesem Termin stehen höchstens 1,358 zur Verfügung. Die neu gewählte Sechspaar-Radarkalibrierung kann also im alten Frühfenster dieser beiden grossen Kontrollkugeln nicht nachgeholt werden. Eine Vorpräparation mit früherer Datenaufnahme oder eine unabhängige räumliche Eichmethode ist eine eigene physikalische Voraussetzung.

P3 bleibt auf HOLD. Acht physische Pilotradien und 60 P3-Prüfpunkte stehen auf NOT_RUN. Schritt 1 prüft die Winkelabdeckung. Es wurde kein P3-Radius und keine physische Masse aus den synthetischen Borduhren gewonnen.

## Offline-Wiederholung

Python 3.10 oder neuer und die Standardbibliothek genügen. Ohne Optimierungsflag aus dem entpackten Verzeichnis ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py
python3 -B lesen.py Meldungen.json > zweite-auslese.json
cmp Auslese.json zweite-auslese.json
```

Pruefvertrag.md dokumentiert die vor dem neuen Zahlenlauf lokal festgelegten Fälle und Kriterien. Die zweite Intervallformel wurde nach einer ersten Auswertung ergänzt, um unnötig breite Schranken zu verengen. Der Laufzeitvergleich mit den beiden grossen N23-Radien ist eine ergänzende Nachauswertung. Beide Ergänzungen sind vollständig mit Code und Rechnung belegt. Herleitung.md enthält die mathematischen Voraussetzungen.
