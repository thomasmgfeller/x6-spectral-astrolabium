# Anschlussvertrag: mathematische Randantwort und unabhängige frühe Daten

**Status: NEXT_CONTRACT_NOT_RUN.** Stand: 8. Dezember 2026, Europe/Zurich.

## 1. Ausgangspunkt und Frage

Der abgeschlossene endliche Kovektortest zeigt für die 16 benannten N25/N26-Paare bei gemeinsamen gehaltenen Parametern und gleicher positiver Skala: Die vier frühen Gewichtskovektoren sind exakt gleich; die vier frühen Uhrkovektoren sind jeweils uniform getrennt. Die Differenz N26 minus N25 hat durchgehend die Vorzeichenfolge (−,+,−,+). Das gilt ausschließlich auf den 32 zertifizierten stationären Archivzweigen von `archived_pairs` und für die acht diskreten Terminalgewichte.

Der folgende begrenzte Auftrag untersucht deshalb nicht nochmals dieselben Werte, sondern den lokalen mathematischen Zusammenhang zwischen gehaltenen Randargumenten und ihren stationären Reaktionen: **Welche frühen Uhrreaktionen können auf unabhängige Änderungen später Randargumente reagieren, und welchen Rang besitzt der festgelegte gemischte Antwortblock?**

Die ursprünglichen Argumentplätze bleiben formal unabhängig. Ein archiviertes einelementiges Parameterintervall erhält dadurch keinen zusätzlichen zulässigen Wertebereich. Die Untersuchung ist keine physikalische Präparation und kein kausales Evolutionsgesetz.

## 2. Formaler Operator aus der vollständigen Wirkung

Sei z der volle freie Vektor (28 Komponenten für N25, 30 für N26) und b der geordnete Vektor der 18 bisher benannten Randargumente. Die vier festen Nullgewichte bleiben Stratumdaten. Alle H-Blöcke sind zweite Ableitungen der vollständigen skalierten Wirkung Q, vor dem Einsetzen gleicher Archivwerte wie τ=y7.

Auf dem zertifizierten freien stationären Zweig mit invertierbarem H_zz gilt:

```text
dz_star/db = −H_zz^(-1) H_zb,
R = dp_b/db = [H_bb − H_bz H_zz^(-1) H_zb]/38.
```

Der erste Auftrag ist die Herleitung dieser Gleichung mit der vollständigen bisherigen Normierung. Die schon geprüfte Relation zwischen dem ursprünglichen Residuen-Jacobian und H_zz muss einschließlich Zeilenpermutation, Vorzeichen und Faktoren explizit übernommen werden. Keine neue Residuenordnung darf stillschweigend eingesetzt werden.

Exakt zu prüfen sind:

- Symmetrie von R als Hesse-Matrix von Q_on/38.
- Der gemeinsame Uhrverschiebungs-Nullvektor: Einsen in den neun gehaltenen Uhrplätzen einschließlich τ, Nullen in allen Gewichtsplätzen. Er folgt aus der vollständigen Verschiebungsidentität und den freien Gleichungen.
- Die vier frühen Gewichtskovektoren hängen ausschließlich von frühen Uhren ab. Ihre Ableitungen nach sämtlichen zehn späten/terminalen Argumenten verschwinden daher exakt.
- Die Variationen von τ und y7 bleiben getrennt. Keine zusätzliche Variation der vier festen Nullgewichte.

Diese Ableitungen existieren lokal in der formalen offenen Fortsetzung des vollständigen Wirkungsproblems. Die zertifizierten Wertebehauptungen bleiben auf die ursprünglichen Parameterboxen beschränkt.

## 3. Festgelegtes endliches Rechenbudget

1. Genau dieselben 32 stationären Archivfälle, ursprünglichen Zentren und Vorkonditionierer. Die fünf bereits festgelegten Bildschnitte werden nicht erweitert. Keine neuen Nullstellen, Terminalgewichte, Boxen oder Parameterpunkte.
2. Die vollständigen symbolischen Rand- und Innenblöcke sowie die Operatorformel herleiten. Numerisch wird ausschließlich der 4×10-Block mit Zeilen p_y0,...,p_y3 und Spalten `(y7,y8,y9,y10,w7,w8,w9,w10,τ,W)` eingeschlossen: insgesamt 1.280 Komponentenintervalle.
3. Die Inverseneinschließung verwendet den ursprünglichen rationalen Vorkonditionierer und die schon zertifizierte radiusgewichtete Kontraktionsnorm. Für den ursprünglichen Residuen-Jacobian J setze E=I−A J und D=diag(ursprüngliche Radien). Verwende genau die neun Neumann-Terme E^0,...,E^8. Die Multiplikationsreihenfolge lautet `J^(-1)=D[Σ_(k=0)^8 (D^(-1) E D)^k + R_E]D^(-1)A`, mit A rechts und `||R_E||_∞ ≤ q^9/(1−q)`. Originalradien und Normtransformationen bleiben dokumentiert. Falls eine benötigte Einschließung nicht zustande kommt, bleibt sie offen; die Termzahl wird nicht nach Ergebnis erhöht.
4. Genau ein vorab festgelegter 4×4-Minor je Fall: die vier frühen Uhrzeilen und die vier späten Uhrspalten `(y7,y8,y9,y10)`. Seine 32 Determinanten werden mit exakter rationaler Intervallarithmetik eingeschlossen. Keine Suche nach einem günstigeren Minor nach Sichtung des Ergebnisses.
5. Ein streng nullfreier Determinantenbereich zertifiziert Rang vier dieses Blocks für jeden gehaltenen Parameter-Tupel des betreffenden Falls. Ein nullhaltiger Bereich ist `OPEN`, kein Rangdefekt. Ein exakter Rangdefekt verlangt einen separaten algebraischen Identitätsbeweis; Stichproben oder kleine Zahlen genügen nicht.
6. Theorie, Intervallrechnung und unabhängige Kontrolle führen die festgelegten Block-, Skalen- und Normtests getrennt. Ein neues vollständiges Paket und ein lesender Wiederholungslauf dokumentieren auch offene Fälle.

## 4. Zulässige Schlussfolgerungen

Ein Rang-vier-Nachweis würde eine lokale mathematische Unabhängigkeit von vier Reaktionen gegenüber den festgelegten vier späteren Uhrargumenten zeigen. Aussagen über Niveauflächen verlangen zusätzlich einen passenden offenen zulässigen Parameterbereich und die Voraussetzungen des Rangsatzes. Aus zehn Argumenten und vier Reaktionen allein wird keine sechsdimensionale physikalische Lösungsfamilie gefolgert.

Symmetrie und ein Uhrverschiebungs-Nullvektor sind Strukturkontrollen des stationären Randproblems. Sie beweisen weder ein physikalisches Skalarprodukt noch Retardierung oder eine kausale Anfangswerttheorie. Der modifizierte Kern bleibt eine gesondert zu begründende Modellannahme; die reinen BD-Ausschlüsse werden nicht umgedeutet.

**Dieser Auftrag wurde noch nicht ausgeführt. NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls und Materietransfer NOT_DERIVED.**
