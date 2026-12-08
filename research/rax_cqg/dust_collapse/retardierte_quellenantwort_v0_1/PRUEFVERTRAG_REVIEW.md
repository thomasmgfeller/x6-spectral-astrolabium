# Kritische Gegenprüfung des Prüfvertrags

Stand: 8. Dezember 2026. Gegenstand ist der lokal fixierte
[`Pruefvertrag.md`](Pruefvertrag.md), vor Auswertung des integrierten
Hauptlaufs. Dieses Review ändert den Vertrag nicht und nimmt dessen
Ergebnis nicht vorweg.

**Urteil: Der Umfang ist für den deklarierten endlichen Skalarversuch
hinreichend klar. Es wurde kein blockierender Widerspruch zwischen
Prüfaufgabe und wissenschaftlicher Statusangabe gefunden. Eine Freigabe
der bestehenden gemeinsamen Staubdynamik folgt daraus nicht.**

## 1. Fixierung und Herkunft

Die drei Einträge in `VORAB.sha256` wurden unabhängig durch erneutes
Einlesen und SHA-256-Berechnung geprüft:

| Eingabe | Ergebnis |
| --- | --- |
| `Pruefvertrag.md` | PASS |
| `eingaben/modell.json` | PASS |
| `archiv/Stationaritaetsdaten.json.gz` | PASS |

Der geprüfte Vertrag hat SHA-256
`cb09ad99660770ea2d3553c85a09a8c4e93ee4e05274029b082a66870251c9cc`.
Die Übereinstimmung dokumentiert die lokale Unverändertheit gegenüber
dieser Liste. Sie beglaubigt weder den Fixierungszeitpunkt extern noch
macht sie die vorbekannte algebraische Diagnose zu einem Blindtest.
Diese Grenze steht im Vertrag korrekt. Ein vollständiges abschließendes
Reproduktionsmanifest muss zusätzlich den tatsächlich ausgeführten Code
und seine Ergebnisdateien erfassen.

## 2. Neues Skalarmodell und alte Staubbedingungen

Der Vertrag nennt den Wechsel zum normierten retardierten Operator und
den Wechsel der skalaren Randaufgabe ausdrücklich. Frühere skalare
Randorte werden im neuen Versuch freie Entwicklungsvariablen; die
ausgewählten Sollwerte bleiben zusätzliche Kontrollziele. Dieser
Unterschied ist wesentlich: Ein Quellenzeuge des neuen Problems wäre
kein Lösungszeuge für die vollständige alte stationäre Gleichungsmenge.

Die 34 Staubzustände bleiben archivierte Hintergründe. Ihre Uhr- und
Dichtewerte müssen zwischen Endtypen nicht übereinstimmen. Deshalb
dürfen sie auch bei erfolgreicher Feldrechnung nicht als Ausschnitte
einer dadurch bereits erzeugten gemeinsamen Anfangswertentwicklung
bezeichnet werden. Die direkte Staub-Skalar-Kopplung bleibt null.

Die offene Aufgabe des [bisherigen Anschlussvertrags](archiv/Anschlussvertrag_bisher.md)
bleibt damit bestehen: die vorhandene gemeinsame Wirkung einschließlich
aller alten und neu freien Gleichungen und ihrer Anfangs-/Randdaten zu
prüfen. Der jetzige Versuch liefert dafür eine gesonderte Kontrolle.
Diese Abgrenzung ist im neuen Vertrag ausreichend deutlich.

## 3. Nullpräfix und Zahl der Fälle

Für zwei alte Ereignisse \(y\prec x\) liegen die ordinal vorgeschalteten
Präfixereignisse vor \(y\), also außerhalb des offenen Intervalls
\((y,x)\). Daher verändern sie den alten Block \(\mathcal A_{FF}\)
nicht. Der einzige mögliche Eingabeterm aus dem Präfix,
\(\mathcal A_{FI}f\), verschwindet bei \(f=0\).

Die verschiedenen Frühgeburten können in dieser Festlegung somit keine
unterschiedlichen alten Feldantworten erzeugen. Das ist eine strukturelle
Degenerierung, kein statistisch entdecktes Scheitern einer Klassifikation.
Der Vertrag deklariert dies korrekt und bezeichnet die 192 Feldprobleme
nicht als unabhängige empirische Stichproben. Unterschiedliche frei
gewählte Quellenvektoren pro Präfix würden Präparationsunterschiede
einführen, aber diese Degenerierung des passiven Antwortoperators nicht
aufheben.

## 4. Einheiten und Operatorbedeutung

Die angegebenen Konventionen sind untereinander konsistent:

\[
B=\frac{4}{\sqrt6\,\ell^2}\mathcal A,
\qquad
\jmath=\frac{\sqrt6\,\ell^2}{4}J,
\qquad
\phi=\mathcal A^{-1}\jmath.
\]

Die im Lauf gemessenen inversen Einträge beziehen sich auf die normierte
Quelle \(\jmath\). Die Antwort auf \(J\) enthält zusätzlich den Faktor
\(\sqrt6\,\ell^2/4\). Eine Deutung als Kontinuums-Greenkern mit
Volumenintegration erfordert zudem eine ausdrücklich festgelegte
Volumen- und Deltafunktionskonvention. Das ist nicht Gegenstand des
Vertrags.

Die Sollzahl 1 legt eine gemeinsame Feldeinheit des Kontrollversuchs
fest. »Masselos« bedeutet hier, dass kein expliziter zusätzlicher
Massenterm eingeführt wird. Daraus folgen weder eine nachgewiesene
vierdimensionale Mannigfaltigkeitsapproximation noch die Behauptung
eines minimal gekoppelten Kontinuumsfeldes. Die normierten Zeilensummen
und inversen Beträge sind endliche algebraische Sensitivitätsdiagnosen.

## 5. Variation ist keine Gleichsetzung mit dem Gesamtmodell

Die Gleichung

\[
\partial_a\left[a^{\mathsf T}W
(\mathcal A_{FF}r+\mathcal A_{FI}f-\jmath)\right]
=W(\mathcal A_{FF}r+\mathcal A_{FI}f-\jmath)
\]

ist für die neu definierte Feldaufgabe korrekt. Sie leitet deren Wahl
nicht aus der alten Staubwirkung her. Auch eine identische endliche
Lösungsmenge verschiedener Variationsansätze würde diese physikalische
Herleitung nicht ersetzen.

Die notwendigen Grenzen werden im Vertrag und in
[`VARIATION.md`](VARIATION.md) ausdrücklich benannt: kein mikroskopischer
In-In-Nachweis, keine neue Staubgleichung, keine Geometrieentwicklung.
Insbesondere verschwindet der physikalische Wert der Antwortwirkung;
sein Exponential liefert kein nichttriviales Geburtsgewicht.

## 6. Zulässige Interpretation der angekündigten Ergebnisse

Die Entfernung ausschließlich des Ziels \(\phi(v11)=1\) ist als eigene
Diagnose vor dem integrierten Lauf festgehalten. Ein dort gefundener
Zeuge muss getrennt von einem Fehlschlag des unveränderten Primärziels
berichtet werden. Falls das vollständige Ziel unmöglich und die
Einzelentfernung erfolgreich ist, belegt dies die Hinlänglichkeit einer
gelöschten skalaren Zielbedingung innerhalb dieses Versuchs; es ist keine
physikalische Begründung ihrer Aufgabe.

Eine geprüfte Umbenennung ist eine konkrete Implementierungskontrolle.
Die allgemeine Kovarianzbegründung beruht auf der Definition über die
Halbordnung und die offenen Intervallzahlen sowie dem gemeinsamen
Transport aller Quellen, Anfangsdaten und Zielrollen. Transportierbare
Namen sind noch keine physikalische Herleitung der 18 Quellenorte.

Materielle Erreichbarkeit muss zustands- und anschlussbezogen aus dem
Archiv ausgewiesen werden. Ein fehlender kausaler Pfad ist für den
festgelegten Ereignissatz ein genaues Hindernis, kein universeller
Unmöglichkeitssatz für jede künftige Empfängerarchitektur.

**Freigegebener Aussagebereich dieses Reviews:** Durchführung und
Auswertung des deklarierten endlichen Skalar-Kontrollversuchs.
Gemeinsame kausale Staubentwicklung, Rückwirkung, materielle Fläche und
P3 bleiben nach dem Vertrag offen.
